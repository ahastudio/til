# Kyber PostgreSQL 실시간 쿼리 확장

<https://kybersql.com/>

<https://github.com/reylosql/kyber>

HN 토론: <https://news.ycombinator.com/item?id=50907117> (65점, 20개 댓글)

GN 토론: <https://news.hada.io/topic?id=39651>

## 소개

Kyber는 PostgreSQL의 `SELECT` 결과를 구독하게 해 주는 확장이다.
쿼리를 한 번 등록하면 처음에는 전체 결과를 받고, 그 뒤로는 추가(added),
변경(changed), 삭제(removed)된 행만 받는다.
Zod를 만든 Colin McDonnell이 2026년 12월 14일에 첫 버전을 공개했고,
MIT 라이선스이며 PostgreSQL 14부터 19까지 지원한다.

별도의 동기화 서버, 주기적인 재조회, `LISTEN`/`NOTIFY` 트리거가 필요 없다.
변경 감지와 비교는 모두 PostgreSQL 안에서 실행되는 background worker가 맡는다.
조인, 집계, CTE, 윈도 함수가 들어간 쿼리도 구독할 수 있다.

프로젝트는 스스로를 preview라고 부른다.
공식 문서의 첫 문장도 대부분의 앱에는
live query가 필요하지 않다고 말한다.[^should]

## 동작 방식

### 읽은 범위의 기록

핵심은 쿼리가 실제로 무엇을 읽었는지 기록하는 것이다.
쿼리가 실행되는 동안 Kyber는 실행기에 끼어들어 훑은
인덱스 범위와 돌려준 행의 키를 모은다.
`where owner = 'ada'`라면 “owner가 ada인 범위”와 결과에 나온 행들의 키가 남는다.

쿼리 결과가 달라지려면 기록된 범위에 새 행이 들어오거나,
이미 돌려준 행이 바뀌거나 지워져야 한다.
worker는 write-ahead log(WAL)를 읽으며 이 두 조건에 맞는 commit만 골라낸다.
SQL 문장을 미리 분석하는 방식과 달리,
row-level security 정책이나 함수 안에 숨은 읽기까지 잡아낸다.[^whitepaper]

### 다시 계산하는 두 경로

영향받은 쿼리는 두 방법 가운데 하나로 갱신된다.

- 바뀐 키만 조회해 이전 결과에 끼워 넣는 delta path
- 쿼리를 전부 다시 실행하고 행마다 비교하는 full rerun

delta path에서도 바뀐 행은 구독자의 권한으로 PostgreSQL이 직접 계산한다.
delta path의 결과는 full rerun과 계속 대조하며,
어긋나면 결과를 고친 뒤 그 쿼리에는 delta path를 쓰지 않는다.
1,000행짜리 목록에서 한 행이 바뀔 때 worker가 쓰는
CPU는 full rerun의 약 10분의 1이다.[^whitepaper]

### 거절하는 쿼리

commit 없이도 결과가 달라지는 쿼리는 등록할 때 오류로 거절한다.
`now()`나 `random()`을 쓰는 쿼리,
임시 테이블과 외부 테이블을 읽는 쿼리가 여기에 든다.
만료 시각을 비교하는 조건은 고정된 시각을 매개변수로 넘기고
주기적으로 다시 구독하는 식으로 바꿔야 한다.[^whitepaper]

### 구독 만료 시각

0.3.0에서는 구독 자체에 끝나는 시각을 줄 수 있게 되었다.
`sql.as()`나 `.watch()`의 `expiresAt`에 토큰 만료 시각을
넘기면 PostgreSQL 서버의 시계를 기준으로,
commit이 없어도 그 시각에 구독이 오류 상태로 끝난다.[^release-030]

## 사용법

Docker 이미지에는 확장이 설치되어 있다.

```sh
docker run -d --name kyber -p 5432:5432 \
  -e POSTGRES_PASSWORD=postgres \
  ghcr.io/reylosql/kyber:18
npm install kybersql
```

TypeScript 드라이버 `kybersql`은 postgres.js를 대신해 쓸 수 있다.

```ts
import { postgres } from "kybersql";

const sql = postgres(process.env.DATABASE_URL!);

await using live = await sql.watch`
  select id, title, done from todos
  where owner = ${owner} order by id
`;

for await (const event of live) {
  console.log(event.kind, event.row);
}
```

다른 언어에서는 `kyber.subscribe()`와 `kyber.next()`를 일반 SQL로 호출한다.
브라우저가 데이터베이스에 바로 붙는 구조는 아니다.
애플리케이션 서버가 구독을 들고 WebSocket이나 SSE로 화면에 전달한다.

`kybersql/drizzle`과 `kybersql/kysely`를 쓰면 ORM의 쿼리를 그대로 구독하고,
`kybersql/effect`는 Effect SQL의 결과를 stream으로 내보낸다.
읽기를 복제본으로 보내는 `replicas`와, 실시간 쿼리의 재실행을
PostgreSQL 16 이상의 standby로 옮기는 `watchUrl` 선택지도 있다.
홈페이지는 그림판에서 획과 커서를 모두 PostgreSQL 19에
저장하는 공개 데모를 보여 준다.

## 도입 조건

| 항목             | 내용                                                   |
| ---------------- | ------------------------------------------------------ |
| 설치 권한        | C 확장을 설치할 수 있는 서버와 superuser               |
| PostgreSQL 14–18 | `wal_level = logical` 설정과 재시작                    |
| PostgreSQL 19    | 첫 구독 때 자동으로 설정                               |
| 결과 하나의 한도 | 기본 100,000행, 8MB                                    |
| 데이터베이스마다 | background worker 하나와 logical replication slot 하나 |

RDS, Cloud SQL, Supabase, Neon 같은 관리형 서비스는 허용된 확장만
설치하게 하므로 지금은 직접 운영하는 PostgreSQL이 필요하다.[^should]

## 분석

### 무효화를 데이터베이스 안으로 옮긴 선택

화면을 최신으로 유지하는 일은 결국 언제 다시 읽을지를 정하는 일이다.
재조회 방식은 시계로 정하고,
`NOTIFY` 방식은 개발자가 트리거에 적은 규칙으로 정한다.
Kyber는 쿼리가 지난번에 읽은 범위로 정한다.

이 정보를 정확히 아는 곳은 쿼리를 실행한 데이터베이스뿐이다.
바깥의 동기화 서버는 같은 판단을 하려고
SQL의 일부를 다시 구현하거나 자기만의 쿼리 언어를 요구한다.
HN에서 McDonnell은 Convex와 비슷한 범위 기반 방식을
PostgreSQL 안에서 구현한 것이라고 설명했다.[^colinmcd]

### Materialize와의 차이

HN의 polskibus가 오래된 스트리밍 데이터베이스인
Materialize와의 차이를 물었다.[^polskibus]
McDonnell은 둘 다 WAL을 읽지만, Materialize는 데이터베이스 바깥에 자기 상태를
따로 유지하므로 더 무겁고 지연도 생긴다고 답했다.[^colinmcd-materialize]

반대로 말하면 Kyber는 계산을 운영 데이터베이스에 남겨 둔다.
큰 집계를 많은 쓰기 속에서 유지해야 한다면 공식 문서도
Materialize나 Feldera를 권한다.[^should]
무엇이 더 빠른지보다, 추가 계산을 어느 서버가 감당할지가 둘을 가른다.

### 사건이 아니라 상태의 전달

HN의 pcthrowaway는 전달이 보장되는지 물었다.[^pcthrowaway]
McDonnell은 연결이 끊겼다 돌아오면 최신 결과로 따라잡지만,
그사이의 변경을 하나씩 다시 들려주지는 않는다고 답했다.[^colinmcd-delivery]
여러 commit이 짧은 시간에 몰리면 마지막 상태만 도착한다.

화면에는 알맞은 성질이다.
반면 결제 알림이나 감사 기록처럼 사건 하나하나가 중요한 일에 쓰면,
빠진 사건이 있어도 아무 오류가 나지 않는다.

## 비평

### 첫 화면의 비교 방식

저장소의 벤치마크 문서는 직접 운영한 시스템과 클라우드 서비스의
수치를 한 표에 섞지 않는다는 원칙을 세운다.[^bench]
홈페이지의 그래프는 둘을 한 줄에 세운다.
초당 갱신 수에서 Kyber 1,667, Neon Realtime 326 옆에
직접 운영한 Supabase 60과 Convex 48이 함께 놓인다.

빠진 항목도 있다.
같은 벤치마크에서 Supabase의 다른 방식인 Broadcast는 한 번에
하나씩 쓸 때 중앙값 2.40ms로 Kyber의 1.78ms에 가깝다.
홈페이지에는 491.74ms가 걸린 Postgres Changes만 나온다.[^bench]
Supabase가 대부분의 업무에 권하는 쪽이 Broadcast라는
사실은 Kyber의 문서도 적고 있다.[^should]

Broadcast는 트리거와 화면 쪽 코드를 직접 써야 하므로
편의에서는 Kyber가 분명히 앞선다.
그 장점을 말하는 데에는 200배가 넘는 차이보다 1.35배의
차이와 줄어든 코드가 더 정확한 근거다.

### 내구성이 다른 비교 대상

클라우드 비교에서 Kyber는 한 가용 영역의 디스크에 기록하고 commit을 마친다.
Neon, Cloud Firestore, Convex Cloud는 여러 영역에 기록한 뒤에 응답한다.
Kyber의 시간은 백엔드에서 멈추고, 다른 시스템의
시간은 각자의 클라이언트 SDK에서 멈춘다.[^bench]

벤치마크 문서는 이 차이를 모두 밝히고 전달 시간만 따로 보여 준다.
전달 시간만 비교하면 Neon Realtime도 4.89ms다.
홈페이지의 배수만 읽은 사람은 서로
다른 안전 수준을 같은 조건으로 오해할 수 있다.

### 데이터베이스와 함께 멈추는 worker

worker가 비정상 종료되면 PostgreSQL은 모든 연결을 끊고
복구에 들어간다.[^production]
화면을 실시간으로 갱신하는 기능의 버그가 주문과 결제까지 멈출 수 있다는 뜻이다.
PostgreSQL 16부터는 worker를 읽기 전용 standby로
옮겨 이 위험을 주 서버에서 떼어 낼 수 있다.

첫 공개 뒤 엿새 만에 0.3.0이 나왔고,
버전을 올릴 때마다 PostgreSQL을 재시작해야 한다.
빠른 개선은 반갑지만, 재시작이 점검 시간을 뜻하는 서비스에는 그대로 부담이 된다.

### 차이가 뒤집히는 측정

같은 벤치마크의 채팅방 시험에서 작성자 이름을 바꾸고 세 방이 갱신되기까지의
시간은 Supabase Broadcast가 1.92ms로, Kyber보다 0.09ms 빨랐다.[^bench]
client가 방의 조인을 메모리에서 직접 유지하는
조건이어서 구현 부담은 Broadcast 쪽이 크다.
홈페이지는 이 항목에서 Broadcast를 빼고
직접 운영한 Convex의 26.39ms를 기준으로 “12.2배”를 내세운다.
어느 방식이 빠른지는 읽기 모양에 따라 달라진다.

## 인사이트

### 권한 설계가 정하는 비용

Kyber는 SQL, 매개변수, 역할, 설정이 같은 구독을 하나로 합친다.
같은 방을 보는 천 명은 메시지 하나에 쿼리 한 번이면 된다.
사용자마다 row-level security를 적용하면 이 합치기가 깨진다.

공식 문서의 계산으로는 한 방에 10만 명이 각자의 권한으로 구독하면
메시지 하나마다 worker 시간이 약 1.8초 든다.[^many]
그래서 문서는 입장할 때 회원인지 한 번 확인하고,
방 단위의 공용 역할로 구독하는 방법을 권한다.
보안 규칙을 가장 촘촘하게 거는 설계가 실시간 기능에서는 가장 비싼 설계가 된다.
테이블을 설계할 때 “같은 결과를 보는 사람들의 단위”를 먼저 정해야 하는 이유다.

### 더 자주보다 덜 자주

HN의 sambstudio는 셀 수천 개가 움직이는 대시보드를 만들어 본 경험을 전했다.
어려운 문제는 데이터를 받는 속도보다 화면이
얼마나 자주 다시 그려지느냐였다고 한다.[^sambstudio]
McDonnell은 이 의견을 받아 갱신 간격을 제한하는 `throttle` 선택지를 넣겠다고
했고, 0.1.2에 들어갔다.[^colinmcd-throttle][^release]

사람의 눈은 초당 1,667번의 갱신을 구별하지 못한다.
상태만 전달하는 방식에서는 중간 상태를 건너뛰어도
마지막 화면이 맞으므로, 간격을 늘려도 정확성을 잃지 않는다.
처음 붙일 때 가장 빠른 값이 아니라 사용자가 불편을
느끼지 않는 가장 느린 값에서 시작하는 편이 데이터베이스에 이롭다.

### 도입 순서

구독이 필요한지는 화면마다 다르게 답해야 한다.
몇 초 늦어도 되는 화면은 재조회로 충분하다.
여러 사람이 같은 자료를 동시에 고치고, 그 결과가
조인이나 집계를 거쳐야 하는 화면에서 Kyber의 장점이 커진다.

이미 PostgreSQL을 직접 운영하고
standby가 있다면 standby에서 화면 하나로 시작하는 길이 가장 안전하다.
관리형 서비스를 쓴다면 이 확장 하나를 위해 데이터베이스 운영을 떠안게 된다.
그때 견주어야 할 비용은 동기화 서버 한 대가 아니라 백업,
장애 조치, 보안 패치를 맡을 사람이다.

---

[^should]: GitHub, [Should I use this?](https://github.com/reylosql/kyber/blob/main/docs/should-i-use-this.md)

[^whitepaper]: Kyber, [Kyber — a reactivity engine for live queries in Postgres](https://kybersql.com/whitepaper), 2026-12

[^bench]: GitHub, [Kyber benchmarks](https://github.com/reylosql/kyber/tree/main/benchmarks)

[^production]: GitHub, [Running Kyber in production](https://github.com/reylosql/kyber/blob/main/docs/production.md)

[^many]: GitHub, [Many subscribers and games](https://github.com/reylosql/kyber/blob/main/docs/many-subscribers.md)

[^release]: GitHub, [v0.1.2](https://github.com/reylosql/kyber/releases/tag/v0.1.2), 2026-12-16

[^release-030]: GitHub, [v0.3.0](https://github.com/reylosql/kyber/releases/tag/v0.3.0), 2026-12-20

[^colinmcd]: <https://news.ycombinator.com/item?id=50908649>

[^polskibus]: <https://news.ycombinator.com/item?id=50911041>

[^colinmcd-materialize]: <https://news.ycombinator.com/item?id=50911754>

[^pcthrowaway]: <https://news.ycombinator.com/item?id=50908687>

[^colinmcd-delivery]: <https://news.ycombinator.com/item?id=50909129>

[^sambstudio]: <https://news.ycombinator.com/item?id=50910149>

[^colinmcd-throttle]: <https://news.ycombinator.com/item?id=50913562>
