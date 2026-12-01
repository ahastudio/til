# LiteFS Cloud

원문: [LiteFS Cloud: Distributed SQLite with Managed Backups](https://fly.io/blog/litefs-cloud/)

HN 토론: <https://news.ycombinator.com/item?id=36602970> (238점, 90개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/qqp1cu/litefs_cloud_distributed_sqlite_with> (12점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=9671>

## 요약

Fly.io의 Darla Magdalene Shockley와 Ben Johnson이 2023년 7월 5일에 쓴 발표
글이다.
LiteFS Cloud는 [LiteFS](./litefs.md)용 관리형 백업과 시점 복구 서비스로,
Fly.io에서 돌든 다른 곳에서 돌든 쓸 수 있다고 소개되었다.
글머리에는 2024년 10월 15일 갱신 문구가 붙어 있다.
LiteFS Cloud는 종료되었고 LiteFS 자체는 오픈소스로 영향이 없으며, SQLite 백업은
[Litestream](./litestream.md)을 보라는 안내다.

글은 배경으로 LiteFS에 재해 복구 장치가 없다는 점을 든다.
LiteFS 클러스터는 앱 로컬에 있어서 관리를 맡길 수 없고, 사용자가 스냅숏 주기와
보관 정책을 직접 만들어야 했다.
LiteFS Cloud는 5분마다 스냅숏을 찍는 것과 같은 효과를 주고, 최근 30일 안의 어느
시점으로든 5분 단위로 거의 즉시 복원한다고 한다.

시작 절차는 세 단계다.
LiteFS를 0.5.1 이상으로 올리고, Fly.io 대시보드의 LiteFS Cloud 메뉴에서
클러스터를 만들고, 인증 토큰을 LiteFS에 넘긴다.
복원은 대시보드에서 날짜와 시각을 고르면 그 이전의 가장 가까운 스냅숏으로 몇 초
안에 이루어진다.
가격은 몇 달 안에 정하겠다며 당분간 미리보기로 무료였다.

기술 설명은 LTX(Lite Transaction File) 형식에 집중한다.
LTX 파일은 한 트랜잭션에서 바뀐 페이지(기본 4KB)를 번호순으로 정렬한 목록이다.
연속한 LTX 파일은 하나로 합칠 수 있고 이를 컴팩션(compaction)이라 한다.
같은 페이지를 여러 번 덮어쓴 트랜잭션들은 합친 파일에 마지막 버전만 남는다.

컴팩션은 여러 단계로 쌓인다.
L3는 하루에 한 번 찍는 전체 스냅숏이고, L2는 한 시간 구간의 변경, L1은 5분
구간의 변경을 담는다.
1월 10일 오전 8시 15분으로 복원한다면 그날의 스냅숏, 자정부터 8시까지의 시간
단위 파일 8개, 8시부터 8시 15분까지의 5분 단위 파일 3개를 가져와 스트리밍으로
합친다.

내구성 측면에서 글은 LiteFS가 비동기 복제를 기본으로 택했다고 설명한다.
합의 알고리즘은 안정적인 구성원을 전제하는데 요즘 인프라는 동적이고 일회용이어서
운영이 어렵기 때문이다.
기본 노드는 변경을 1초 단위로 모아 하나의 컴팩션된 LTX 파일로 LiteFS Cloud에
보내고, 서비스는 이를 모아 주기적으로 S3에 쓴다.
저장이 끝난 마지막 트랜잭션 번호를 high water mark(HWM)로 추적해 노드들에
내려보내며, 객체 저장소에 안전하게 남기 전에는 어느 노드도 그 트랜잭션 파일을
지우지 않는다.

앞으로의 계획으로는 대시보드에서 데이터베이스 업로드와 시점 스냅숏 내려받기,
클러스터 복제, Vercel과 Google Cloud Run 같은 서버리스 플랫폼 지원이 있다.

## 분석

### 스냅숏을 늘리는 대신 변경분을 단계별로 접는다

5분마다 전체 스냅숏을 저장하면 저장 용량이 크게 늘어난다.
글은 전체 스냅숏은 하루에 하나만 두고 그 사이를 시간 단위와 5분 단위의 변경
파일로 채운다.
HN에서 NicoJuicy가 30일치 5분 스냅숏이 S3에 얼마나 쌓이느냐고 묻자 Ben Johnson이
같은 구조로 답했다.[^nicojuicy][^benbjohnson-snapshot]
복원할 때 읽어야 할 파일은 스냅숏 하나에 최대 수십 개 정도로 줄어든다.

### 쓰기 경로에 클라우드를 직접 두지 않는다

기본 노드는 1초 단위로 모은 변경을 보내고, 서비스는 그것을 다시 모아 저장소에
쓴다.
저장소의 지연과 비용이 트랜잭션마다 쓰기를 막기 때문이다.
HWM으로 노드가 로그를 지우는 시점을 묶어, LiteFS Cloud나 S3와 연결이 끊겨도
노드에 사본이 남게 한다.
이 방식에서 내구성의 한계는 비동기 복제의 한계와 같고, 글도 그 절충을 숨기지
않는다.

### LTX가 복제와 복구를 같은 형식으로 묶는다

복제에도 복구에도 같은 LTX 파일을 쓴다.
정렬된 페이지 목록이라 스트리밍 병합이 되고, 병합한 결과가 곧 특정 시점의
데이터베이스다.
형식을 하나로 두어 노드 사이의 복제 코드와 클라우드의 복구 코드가 같은 조각을
공유한다.

## 비평

### 종료되었다는 사실이 글의 약속을 바꾼다

글은 관리형 백업을 LiteFS의 빠진 조각이라고 소개하지만, 서비스는 1년 조금 지나
종료되었다.
갱신 문구는 종료 이유를 적지 않는다.
이 글을 근거로 LiteFS Cloud를 선택 기준으로 삼을 수는 없고, 남는 것은 LTX
컴팩션의 설계와 비동기 복제의 절충 설명이다.

### 손실 범위가 말보다 크게 읽힐 수 있다

5분 단위 복원이 눈에 띄는 약속이지만, 이것은 복원 시점의 해상도이지 손실이
없다는 약속이 아니다.
HN의 gregwebs는 기본 노드가 죽으면 1초치 데이터 손실이 예상되는 비동기 복제라고
짚었고, Ben Johnson은 LiteFS 자체가 분산 데이터베이스라 클러스터 안에 중복이
있다고 답했다.[^gregwebs][^benbjohnson-redundancy]
같은 지역에 후보 노드 둘을 두는 구성에서는 커밋 직후 복제되므로 클라우드가 받기
전의 손실이 줄어든다.
글만 읽어서는 그 구성이 전제인지 알 수 없다.

### 성능 비용이 글에 나오지 않는다

LiteFS는 FUSE로 파일 시스템 호출을 가로채는데, 글은 이 비용을 다루지 않는다.
HN에서 dmw_ng가 읽기 경로의 FUSE 오버헤드를 걱정하자 Ben Johnson은 영향이 주로
쓰기 성능에 있고 쓰기가 많은 앱에는 지금은 맞지 않을 수 있다고
답했다.[^dmw_ng][^benbjohnson-fuse]
관리형 백업이 붙는다고 해서 이 제약이 사라지지는 않는다.

### 가격과 서버리스 지원이 미정이었다

가격은 몇 달 안에 정한다고만 적혔고, 서버리스 지원은 앞으로 개발할 기능으로
적혔다.
HN의 lbotos는 요금 구조를 찾기 어렵다고 물었고 tptacek는 글의 해당 문장을
가리켰다.[^lbotos][^tptacek-pricing]
도입 판단에 필요한 비용 정보가 글에 없었다.

## 인사이트

### 기본 설계의 약점을 서비스가 메운다는 구조가 제품의 정체성이었다

LiteFS는 비동기 복제를 택해 운영을 단순하게 했고, LiteFS Cloud는 그 대가인
내구성 부족을 객체 저장소로 메웠다.
단순한 핵심과 그 약점을 막는 유료 서비스를 짝지은 구성은 오픈소스 인프라
제품에서 자주 보이는 모양이다.
서비스가 종료되었을 때 사용자에게 남는 것은 핵심 도구와 대체 백업 도구의
조합이다.
이는 글에 없는 해석이다.

### 시점 복구는 시간 단위 계층으로 구현할 수 있다

일 단위, 시간 단위, 5분 단위로 구간을 나누어 합치는 방식은 LiteFS가 아니어도 쓸
수 있는 설계다.
복원 시점에 읽는 파일 수가 시점의 위치에 비례해 늘고 상한이 정해져 있어서, 복원
시간을 예측하기 쉽다.
로그 기반 백업을 직접 설계하는 사람에게는 이 계층 구조가 참고 지점이 된다.

### 인접한 도구가 같은 문제를 다른 모양으로 푼다

HN에서 rsync는 Litestream이 SFTP 같은 일반 저장소를 지원하는지 물었고, Ben
Johnson은 Litestream이 SFTP를 지원하지만 느릴 수 있고 LiteFS는 실시간 읽기
복제를 더한 것이라고 답했다.[^rsync][^benbjohnson-litestream]
단일 노드의 백업이면 Litestream, 여러 노드의 실시간 복제와 읽기 확장이면
LiteFS라는 구분이다.
LiteFS를 실제 서비스에 옮긴 사례는 [Kent C. Dodds의 이전
글](./postgres-to-litefs-migration.md)에 있다.

---

[^nicojuicy]: <https://news.ycombinator.com/item?id=36604451>

[^benbjohnson-snapshot]: <https://news.ycombinator.com/item?id=36604599>

[^gregwebs]: <https://news.ycombinator.com/item?id=36608999>

[^benbjohnson-redundancy]: <https://news.ycombinator.com/item?id=36609318>

[^dmw_ng]: <https://news.ycombinator.com/item?id=36605633>

[^benbjohnson-fuse]: <https://news.ycombinator.com/item?id=36605792>

[^lbotos]: <https://news.ycombinator.com/item?id=36607579>

[^tptacek-pricing]: <https://news.ycombinator.com/item?id=36607735>

[^rsync]: <https://news.ycombinator.com/item?id=36605494>

[^benbjohnson-litestream]: <https://news.ycombinator.com/item?id=36605689>
