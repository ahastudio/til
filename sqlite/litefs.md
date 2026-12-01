# LiteFS - Distributed SQLite

> FUSE-based file system for replicating SQLite databases across a cluster of
> machines

<https://docs.fly.io/litefs/>

<https://github.com/superfly/litefs>

[Introducing LiteFS · The Fly Blog](https://fly.io/blog/introducing-litefs/) \
→ 한국어 요약:
[LiteFS - SQLite를 위한 오픈소스 분산 파일 시스템 | GeekNews](https://news.hada.io/topic?id=7482)

HN 토론: <https://news.ycombinator.com/item?id=32240230> (241점, 65개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=33675439> (17점, 6개 댓글)

GN 토론: <https://news.hada.io/topic?id=7058>

## 소개

LiteFS는 SQLite 데이터베이스를 투명하게 복제하는 분산 파일 시스템이다.
Fly.io 문서의 첫 페이지는 애플리케이션이 로컬 디스크의 SQLite를 쓰는 것처럼
돌고, 뒤에서는 데이터베이스가 클러스터의 모든 노드로 복제된다고 소개한다.
데이터베이스를 애플리케이션 바로 옆, 곧 엣지에서 돌릴 수 있고 Fly.io가
아니어도 어디서든 돌릴 수 있다고 한다.

문서는 처음부터 두 가지 경고를 앞세운다.
첫째는 LiteFS가 Fly.io의 지원 범위 밖이라는 것이다.
지원이나 안내를 제공하지 않으니 주의해서 쓰라고 적혀 있다.
둘째는 Fly Machines의 자동 중지·자동 시작(autostop/autostart)과 함께 쓰지
말라는 것이다.
Fly Proxy가 어느 Machine이 LiteFS 리스를 쥐고 있는지, 누가 최신 데이터를
가졌는지 모른 채 Machine을 멈췄다 되살릴 수 있고, 그러면 오래된 데이터를 가진
Machine이 리스를 얻어 더 새로운 변경과 LTX 파일을 버리게 된다.
결과는 데이터베이스 롤백과 영구적인 데이터 손실이라고 문서는 쓴다.

프로젝트 상태는 안정적이고 프로덕션에서 돌고 있지만 아직 1.0 이전이어서 API가
바뀌거나 기능이 빠질 수 있다고 한다.
버그나 디스크 손상에 대비해 정기적인 외부 백업을 권한다.
GitHub 저장소는 별 4,900여 개를 얻었고 가장 최근 푸시는 2026년 10월 30일이다.

## 작동 방식

### 트랜잭션 포착

SQLite는 트랜잭션마다 데이터베이스 파일의 일부 페이지를 갱신한다.
LiteFS는 이 파일 시스템 호출을 가로채는 통과형 파일 시스템으로, 트랜잭션별
페이지 묶음을 복사해 LTX라는 내부 형식으로 저장한다.
LTX 파일은 정합성 검사를 폭넓게 하고, 순서대로 적용하면 어느 시점의
데이터베이스 상태든 복원할 수 있으며 다른 노드로 복사하면 실시간 복제가
된다.[^how]

롤백 저널(DELETE, PERSIST, TRUNCATE 모드)에서는 write(2) 호출로 바뀐 더티
페이지 집합을 유지하다가, 저널 파일이 무효화되는 순간 그 페이지를 순서대로
LTX 파일로 복사한다.[^how]
WAL 모드에서는 모든 변경이 로그에 있으므로 더티 페이지 집합이 필요 없고, 이전
끝 오프셋부터 로그 끝까지 읽어 변경 페이지를 LTX 파일에 담는다.[^how]

### 복제 위치

데이터베이스마다 복제 위치가 있고, 이는 트랜잭션 ID(TXID)와 데이터베이스
내용의 롤링 체크섬을 합친 값이다.
TXID는 쓰기 트랜잭션마다 1씩 늘어나는 정수다.
마운트 디렉터리의 `-pos` 파일을 읽으면 노드 사이의 상대 위치를 볼 수 있다.
예를 들어 `/mnt/db`라는 데이터베이스는 `/mnt/db-pos`에서 16진수 TXID, 슬래시,
체크섬 순으로 읽힌다.[^how]

### 리스와 스플릿 브레인

SQLite는 한 번에 한 트랜잭션만 쓰는 단일 작성자 데이터베이스다.
그래서 LiteFS는 리스로 한 노드를 primary로 정하고 모든 쓰기를 그 노드로
보낸다.
노드가 시작하면 Consul의 키에서 현재 primary를 찾고, 없으면 리스를 얻어
스스로 primary가 되며 자신의 API URL을 키에 올린다.[^how]

복제는 비동기여서 다른 노드의 커밋을 기다리지 않고 다음 트랜잭션으로 간다.
쓰기 처리량을 얻는 대신 내구성 일부를 내놓는 선택이라고 문서는 설명한다.
primary가 갑자기 죽으면 복제되지 않은 쓰기가 남을 수 있고, 새 primary가 뽑힌 뒤
옛 primary가 새 트랜잭션을 적용하려 하면 데이터가 깨질 수 있다.
LiteFS는 전체 내용의 롤링 체크섬으로 이 갈림을 감지해 새 primary에서 어긋난
노드로 스냅샷을 자동으로 보낸다.[^how]
동기 복제와 시간 제한이 있는 비동기 복제는 앞으로 개발할 기능으로 적혀
있다.[^how]

## 시작하기

세 가지 안내가 있다.

| 안내            | 대상                                  | 리스 방식 |
| --------------- | ------------------------------------- | --------- |
| Speedrun        | Dockerfile이 있는 앱을 Fly.io에 올림  | Consul    |
| Getting Started | 기존 앱에 LiteFS를 넣고 Fly.io에 배포 | Consul    |
| Docker          | Fly.io 밖의 Docker나 Linux 서버       | static    |

Fly.io 안내는 컨테이너에 `fuse3`와 `ca-certificates`, `sqlite`를 설치하고
공식 이미지(`flyio/litefs:0.5`)에서 `litefs` 바이너리를 복사하라고 한다.
Docker에서는 `USER`로 사용자를 바꾸지 말고 root로 돌리며, 다른 사용자가 필요하면
`su`로 애플리케이션만 낮추라고 권한다.[^fly-start]

설정은 `litefs.yml`에 쓴다.
`fuse.dir`은 애플리케이션이 데이터베이스에 접근하는 디렉터리이고 `data.dir`은
LiteFS의 내부 데이터를 두는 곳이며, 후자는 영구 볼륨이어야 한다.
Fly.io에서는 `fly volumes create litefs --size 10`으로 볼륨을 만들고
`fly.toml`의 `[mounts]`에 연결한다.[^fly-start]

리스는 `fly consul attach`로 `FLY_CONSUL_URL` 비밀 값을 붙인 뒤 `lease` 절에
`type: "consul"`을 쓴다.
`candidate`는 primary가 될 수 있는 노드를 정하는 식이고, 예시는 primary 리전의
노드만 후보로 두고 다른 리전은 읽기 전용 복제본으로 둔다.[^fly-start]
`promote: true`면 클러스터에 붙어 동기화된 뒤 자동으로 primary가 되므로 시작할
때 마이그레이션을 돌리기 쉽다.[^fly-start]

모든 쓰기는 primary에서 일어나야 하므로, LiteFS 안에 내장된 얇은 프록시가 쓰기
요청을 primary로 돌리는 일을 맡는다.[^fly-start]
`exec` 절을 쓰면 LiteFS가 감독 프로세스가 되어 클러스터에 붙은 뒤에 앱을
시작하고,
`if-candidate: true`를 걸어 후보 노드에서만 마이그레이션을 돌릴 수
있다.[^docker]

Docker 안내는 리스를 static으로 둔다.
primary 노드 설정은 `lease.candidate: true`, 복제본은 `false`이고 나머지는
같다.[^docker]
Speedrun은 예제 `litefs.yml`을 복사해 포트와 실행 명령만 고친 뒤
`fly volumes create`, `fly launch`, `fly consul attach`, `fly deploy` 순으로
진행하고, 리전을 늘리려면 `fly m clone --select --region`을 쓰라고
한다.[^speedrun]

## 백업

문서는 LiteFS가 노드 사이의 복제와 failover는 하지만 클러스터 전체를 잃었을 때의
재해 복구 장치는 아직 없다고 밝힌다.[^backup]
두 방법을 든다.

주기 백업은 `litefs export -name my.db <경로>`로 스냅샷을 받아 압축한 뒤 S3
같은 장기 저장소에 올리는 방식이다.
`export`는 동작 중인 데이터베이스에서 써도 안전하고 `-url`로 원격에서도 돌릴 수
있다.
시·일·월 단위로 파일 이름을 돌려 쓰는 롤링 백업을 권하고, 여러 노드에서 돌리면
저장 위치를 다르게 해 서로 덮어쓰지 않게 하라고 한다.[^backup]

연속 백업은 Litestream으로 S3 호환 저장소(예시는 Tigris)에 증분 백업을
스트리밍해
특정 시점으로 복구하는 방식이다.
이 방식은 static 리스일 때만 동작한다.
Litestream은 LiteFS가 초기화된 뒤 `exec: "litestream replicate -exec myapp"`로
띄우고, 쓰기 권한이 필요하므로 primary에서만 돈다.
복구는 `litestream restore`로 파일을 만든 뒤 `litefs import`로 클러스터에 넣어야
하며 Litestream이 LiteFS 마운트에 직접 복원할 수는 없다.[^backup]

## 한계와 쓰임새

FAQ는 한계를 숫자로 적는다.[^faq]
데이터베이스 크기에 하드 한도는 없지만 네트워크와 디스크 I/O, FUSE의 쓰기
처리량이 제약이고 대체로 10GB 이하를 대상으로 시험한다.
볼륨에는 임시 트랜잭션 파일용으로 20~50%의 여유가 필요해 10GB 데이터베이스에는
12~15GB 볼륨을 권한다.
데이터베이스는 수십~수백 개까지는 문제가 없고 수천~수십만 개는 시험이 부족하다.
FUSE 때문에 쓰기 처리량은 초당 약 100 트랜잭션으로 제한되어 쓰기 부하가 큰
애플리케이션은 맞지 않을 수 있고, FUSE를 거치지 않는 SQLite VFS 구현을 앞으로
만들겠다고 한다.
읽기는 운영체제의 페이지 캐시 덕분에 다른 파일 시스템과 큰 차이가 없다.

배포는 롤링으로 하면 읽기 가용성 손실이 없고 쓰기 가용성이 몇 밀리초 끊길 수
있다.
primary가 갑자기 죽으면 Consul 리스의 기본 TTL인 10초 동안 쓰기가 끊길 수 있지만
그동안에도 모든 노드에서 읽을 수 있다.[^faq]

쓰임새로는 사용자 가까이에 데이터를 복제해 읽기 지연을 줄이는 일과, 설정이나
지리 정보 조회 같은 보조 데이터베이스를 서버 무리에 복제하는 일을 든다.
Postgres나 MySQL의 스트리밍 복제와 비슷한 역할이라 SQLite의 읽기가 빨라서
Redis나 memcached가 필요 없어지는 경우도 있다고 한다.[^faq]
Litestream과의 구분은 단일 서버의 재해 복구는 Litestream, 여러 서버의 실시간
복제와 failover는 LiteFS라는 것이다.
LiteFS는 원래 Litestream에서 갈라져 나왔다.[^faq]

## 분석

### 파일 시스템 계층에서 복제하는 선택

LiteFS는 SQLite 라이브러리나 SQL 계층이 아니라 파일 시스템 호출을 가로채
복제한다.
애플리케이션 코드는 그대로이고 `fuse.dir` 아래의 파일을 평범한 SQLite로 열면
된다.
그 값은 FAQ의 쓰기 처리량 한계에 그대로 나타난다.
쓰기가 FUSE를 거치므로 초당 100 트랜잭션 안팎이 상한이고, 문서가 로드맵으로
내건 VFS 구현은 이 한계를 없애려는 계획이다.
이 해석은 문서의 두 대목을 이은 것이며 문서가 인과를 직접 쓴 것은 아니다.

저자 Ben Johnson은 HN 스레드에서 Litestream의 실시간 복제를 떼어 낸 것이 지금
보면 옳았다고 썼다.
쓰기 경로를 직접 통제해야 복제본 사이의 롤링 체크섬으로 무결성을 검증하는 일이
가능한데, 별도 프로세스로 도는 Litestream으로는 거의 불가능하다는
이유다.[^benbjohnson-fuse]
그는 FUSE에 성능 비용이 있지만 운영체제의 페이지 캐시가 FUSE를 거치지 않고
커널에서 처리하므로 읽기는 영향을 덜 받는다고 했다.[^benbjohnson-fuse]
같은 스레드에서 SQLite는 프로세스 안에 있어 쿼리당 지연이 10~20µs인 반면
자신의 벤치마크에서 같은 리전의 Postgres 노드까지도 1ms에 이르렀다고 들며,
그래서 N+1 쿼리를 덜 걱정해도 된다고 했다.[^benbjohnson-latency]
사용자 가까이 두는 이유로는 미국과 유럽의 왕복이 약 100ms, 미국과 아시아가 약
250ms라는 점과, 쿠버네티스처럼 포드가 교체되는 환경에서 다운타임 없이 배포할 수
있다는 점을 들었다.[^benbjohnson-deploy]
FUSE를 거치지 않는 VFS 방식도 지원할 계획이며, WASM과 결합해 Vercel이나 Deno
같은
서버리스 함수에 올리는 가능성을 보고 있다고 답했다.[^benbjohnson-vfs]

### 비동기 복제와 리스

복제가 비동기이므로 primary가 죽을 때 아직 복제되지 않은 쓰기를 잃을 수 있다.
문서는 이를 처리량과 맞바꾼 선택이라고 밝힌다.
체크섬 기반의 스플릿 브레인 감지는 어긋난 노드를 새 primary의 스냅샷으로
되돌리는
방식이므로, 어긋난 쪽에만 있던 쓰기는 사라진다.
10초의 리스 TTL은 쓰기 중단 시간의 상한이면서 failover가 즉시 되지 않는다는
뜻이다.

### 복제와 백업의 분리

LiteFS의 복제는 같은 오류도 함께 복제한다.
문서도 백업을 별도 절로 두고 재해 복구 장치가 아직 없다고 쓴다.
Litestream과 합치면 지점 복구가 되지만 복구 경로가 `litestream restore`로 파일을
만든 뒤 `litefs import`를 거치는 두 단계라서 복구 훈련이 필요한 구조다.

## 비평

### 지원 범위 밖이라는 표기

Fly.io의 공식 문서가 매 페이지 상단에서 이 소프트웨어를 지원하지 않는다고
적는다.
도입을 검토하는 쪽에서는 문제가 생겼을 때 기댈 곳이 커뮤니티와 소스뿐이라는
뜻이다.
같은 문서의 시작 안내는 Fly.io 위의 배포를 전제로 쓰였고, 가장 위험하다고 적은
조합(자동 중지·자동 시작)이 Fly.io의 기본 기능이라는 점이 모순처럼 읽힌다.
문서는 이 조합에서 롤백과 영구 손실이 날 수 있다고 직접 쓰므로, 사용자가 그
설정을 끄는 것이 전제 조건이다.

### 자동 failover와 연속 백업의 양립 문제

Fly.io 안내는 primary가 자동으로 failover되도록 Consul 리스를 쓴다.
백업 문서는 Litestream 연속 백업이 static 리스에서만 동작한다고 쓴다.
static 리스는 어느 노드가 primary인지 설정 파일로 정하는 방식이므로, 두 문서를
이으면 자동 failover와 Litestream 연속 백업을 함께 쓰는 구성은 문서가 제시하지
않는다.
이는 두 문서의 문장을 이은 추론이며, 문서가 이 제약을 한곳에 모아 적지는
않는다.
Consul 리스 구성에서는 `litefs export` 기반 주기 백업이 문서가 제시하는
방법이다.

### FUSE에 대한 거부감

HN 반응에는 FUSE 계층을 껄끄러워하는 의견이 있다.
fmajid는 Fly.io의 인수 이후 방향이 바뀐 뒤로 이 FUSE 파일 시스템 위에
데이터베이스를
올릴 생각이 없다고 했다.[^fmajid]
ctur는 FUSE로 SQLite를 복제하는 해법이 다른 곳에서 나왔다면 회의적이었겠지만
Fly.io와 저자의 이력을 믿는다면서도, 추상화 계층을 뚫는 해킹처럼 느껴진다고
했다.[^ctur]
ThinkBeat는 SQLite가 이런 엔터프라이즈 기능에 능해지길 원하지 않는다고
했다.[^ThinkBeat]
gmemstr는 파드를 하나만 돌리면 Litestream이 오프사이트 저장과 복원을 모두
해결하므로
갈아탈 이유가 없다고 보았다.[^gmemstr]
이 의견들은 LiteFS가 다중 노드 복제를 필요로 하는 경우에만 맞는 도구라는 FAQ의
구분과 맞닿아 있다.

### 로드맵에 의존하는 약점

동기 복제, 시간 제한 비동기 복제, FUSE를 거치지 않는 VFS는 모두 앞으로 할 일로
적혀 있다.
문서가 가리키는 이미지 태그는 0.5이고 프로젝트는 1.0 이전이다.
FAQ가 인정하는 두 약점(쓰기 처리량, 비동기 복제의 손실 구간)이 로드맵의 해결
대상이라는 점에서, 지금의 한계는 일시적이라기보다 현재 설계의 한계로 읽는 편이
안전하다.

## 인사이트

### 쓰기 중단 허용 시간으로 고르기

LiteFS를 고를지는 읽기 지연이 줄어드는 이득과 쓰기 중단 구간을 견딜 수 있는가로
정해진다.
롤링 배포의 몇 밀리초, 장애 때 최대 10초의 쓰기 중단, 비동기 복제의 손실 구간을
받아들일 수 있고 쓰기가 초당 100 트랜잭션 안팎이라면 맞는다.
이를 넘는 쓰기나 무손실 요구가 있으면 문서가 로드맵으로 돌린 기능이 나오기를
기다리거나 다른 도구를 써야 한다.

GN의 galadbran은 단순해서 쓰기 좋지만 일이 커지면 어느 시점에는 다른
데이터베이스로
갈아타야 할 것 같다고 했다.[^galadbran]
FAQ가 적은 쓰기 처리량과 10GB 안팎이라는 크기 한계를 넘는 시점이 그 갈림길이다.

### 도입 전 점검

문서에서 바로 뽑을 수 있는 점검 항목이 있다.
자동 중지·자동 시작이 꺼져 있는지, 볼륨이 데이터베이스 크기보다 20~50% 큰지,
Fly.io 밖의 정기 백업이 있고 복구를 한 번이라도 돌려 보았는지다.
이 목록은 이 글이 문서의 경고와 권고를 모은 것이다.
복구 시험에 실패하는 조건은 `litefs import` 단계에서 나타날 가능성이 크므로
백업을 만든 날이 아니라 복구를 시험한 날을 기준으로 삼는 편이 안전하다.

---

[^how]: Fly.io Docs, [How LiteFS Works](https://docs.fly.io/litefs/how-it-works)

[^fly-start]: Fly.io Docs, [Getting Started with LiteFS on Fly.io](https://docs.fly.io/litefs/getting-started-fly)

[^docker]: Fly.io Docs, [Getting Started with LiteFS in Docker](https://docs.fly.io/litefs/getting-started-docker)

[^speedrun]: Fly.io Docs, [Speedrun: Add LiteFS to your app](https://docs.fly.io/litefs/speedrun)

[^backup]: Fly.io Docs, [Backing up your LiteFS cluster](https://docs.fly.io/litefs/backup)

[^faq]: Fly.io Docs, [LiteFS FAQ](https://docs.fly.io/litefs/faq)

[^benbjohnson-fuse]: <https://news.ycombinator.com/item?id=32241992>

[^benbjohnson-latency]: <https://news.ycombinator.com/item?id=32241886>

[^benbjohnson-deploy]: <https://news.ycombinator.com/item?id=32243683>

[^benbjohnson-vfs]: <https://news.ycombinator.com/item?id=32243151>

[^fmajid]: <https://news.ycombinator.com/item?id=33710071>

[^ctur]: <https://news.ycombinator.com/item?id=32243126>

[^ThinkBeat]: <https://news.ycombinator.com/item?id=32245454>

[^gmemstr]: <https://news.ycombinator.com/item?id=32244514>

[^galadbran]: <https://news.hada.io/topic?id=7058#cid11526>
