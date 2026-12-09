# Peat: Neon 포크 서버리스 Postgres

<https://peat.zabaca.com/>

<https://github.com/Zabaca/peat>

Show HN: [Peat, a fork of Neon's serverless Postgres, on Postgres 18 and 19](https://news.ycombinator.com/item?id=50682897) (92점, 19개 댓글)

GN 토론: <https://news.hada.io/topic?id=38499>

## 소개

Peat는 Neon의 오픈소스 서버리스 Postgres를 포크한 프로젝트다.
Neon의 스토리지 엔진을 최신 Postgres 릴리스(18과 19)에서 계속 돌리고,
설치와 운영을 맡는 Kubernetes operator를 더했다.
Zabaca가 만들고 유지하며, 프로젝트 사이트와 저장소가 같은 내용을 소개한다.
Peat는 Neon이나 Databricks와 제휴하거나 보증을 받은
프로젝트가 아니라고 스스로 밝힌다.

Zabaca는 이 포크를 만든 이유를 이렇게 설명한다.
Neon의 설계에서는 스토리지 계층 하나가 데이터베이스의 전체 이력을 담기 때문에,
branch, 임의 시점으로의 복원, 쓰지 않는 동안 비용이 들지 않는
scale to zero가 모두 같은 곳에서 나온다.
같은 기능을 표준 Postgres로 얻으려고 CloudNativePG, branch용 ZFS 스냅샷,
잠들고 깨는 일을 맡는 자체 gateway를 조합해 보았지만,
기능마다 따로 운영하고 업그레이드하고 지켜봐야 했다고 한다.
같은 장비에서 측정하면 branch 만들기는 16초 대 3초 미만,
복원은 20초 이상 대 약 1초였다고 한다.
다른 오픈소스 선택지는 같은 구조이거나 기능이 모자랐다는 것이 Zabaca의 평가다.
한편 Neon의 오픈소스 저장소는 2025년에 새 Postgres 릴리스를
받아들이지 않게 되었고, Peat가 이를 이어 최신으로 유지한다고 Zabaca는 설명한다.

## 제공하는 기능

Peat가 제공하는 기능은 네 가지다.

- scale to zero
- 즉시 만드는 branch
- point-in-time recovery
- read replica

scale to zero는 아무도 쓰지 않는 데이터베이스를
멈추되 데이터는 남기고, 다음 연결이 들어오면 수 초 안에 깨운다.
branch는 copy-on-write여서 데이터를 복사하지 않고
이후에 바뀐 만큼만 비용이 든다.
point-in-time recovery는 데이터베이스 이력의 임의 시점으로
데이터베이스를 복원하거나 그 시점에서 branch를 만든다.
기본 보존 기간은 7일이다.
read replica는 원본을 따라가는 읽기 전용 복사본이며,
객체 하나로 만들고 연결이 올 때까지 잠들어 있다.

## Kubernetes operator

Peat가 Neon 위에 더한 것은 제어 평면과 Kubernetes operator다.
사용자가 `Platform` 객체 하나(bucket과 기계 몇 대)를 선언하면 operator가
스토리지, 제어 평면, 데이터베이스에 접속하는 앞단을 설치하고 운영한다.
각 데이터베이스는 Kubernetes 객체이고, branch는 부모를 가진 데이터베이스,
replica는 다른 데이터베이스를 따라가는 데이터베이스다.
`Platform`의 릴리스를 바꾸면 한 번에 한 부분씩 순서를 지켜 검사하며
옮기고, 데이터베이스는 필드 하나를 바꿔 더 새로운 Postgres 버전으로 옮긴다.

아래는 `orders` 데이터베이스의 branch를 선언하는 예다.

```yaml
apiVersion: peat.zabaca.com/v1alpha1
kind: Database
metadata:
  name: orders-dev
spec:
  parent: orders
```

노트북에서 약 2분이면 써 볼 수 있다고 한다.
Docker(실행 중), kind, `kubectl`, Bun, `psql`이 필요하고 아래 두 줄이 전부다.

```bash
git clone --depth 1 --branch release-2026-11-29.3 https://github.com/Zabaca/peat
peat/control/examples/try-it.sh
```

스크립트는 일회용 kind 클러스터를 만들고 Peat를 설치한 뒤 데이터베이스를
만들어 `psql`로 읽고 쓰고, 재웠다가 연결로 깨운다.

## 상태와 검증

Peat는 알파 단계(`peat.zabaca.com/v1alpha1`)다.
Zabaca는 자사 운영 데이터베이스에 쓴다.
데이터 레이크와 내부 저장소를 2026년 11월 20일부터 Kubernetes 클러스터에서
돌렸고, 2026년 11월 27일부터는 Peat 자체 operator로 운영한다.
Postgres 19는 2026년 11월 26일부터 기본값이고, 18(18.7)도 계속 지원한다.

FORK.md는 검증 결과를 자세히 적는다.
Neon의 Python 회귀 테스트 묶음 838개를 Postgres 19에서 돌려 799개가 통과하고
35개를 건너뛰었으며 예상된 실패가 4개, 실패는 없었다고 한다.
GitHub 저장소는 Rust로 작성됐고 Apache-2.0 라이선스이며,
2026년 12월 8일 기준 별이 212개, 포크가 10개다.
라이선스는 Neon의 Apache License 2.0, 그리고 `vendor/` 아래 PostgreSQL 트리의
PostgreSQL 라이선스를 그대로 따르고, Peat의 변경도 같은 라이선스를 쓴다.

### 빠른 시작

README의 빠른 시작은 노트북에서 약 2분 걸린다고 한다.
Docker(실행 중), kind, `kubectl`, Bun, `psql`이 필요하고,
저장소를 얕게 복제한 뒤 `peat/control/examples/try-it.sh`를 실행한다.
이 스크립트는 일회용 kind 클러스터를 만들고
최신 릴리스(`release-2026-11-29.3`)를 설치해 데이터베이스를 만든 다음,
`psql`로 쓰고 읽고, 재웠다가 연결하면 깨우는 것까지 보여 준다.
실제 클러스터에 설치하는 방법은 빈 클러스터에서 접속 가능한
데이터베이스까지 단계별로 안내하는 설치 가이드가 따로 있다.

## 분석

### 스토리지 계층 하나가 기능 셋을 함께 준다

Peat의 출발점은 기능을 하나씩 붙이는 것보다 한 스토리지 계층이
이력을 모두 가진 구조가 낫다는 판단이다.
이력이 한곳에 있으면 branch는 그 이력의 한 지점에서 갈라진 새 가지이고,
복원은 한 지점으로 돌아가는 일이며, scale to zero는
compute를 끄는 일이어서 같은 저장소 위에서 모두 해결된다.

표준 Postgres로 같은 일을 하려던 시도에서는 CloudNativePG에
ZFS 스냅샷과 자체 gateway가 각각 별도 구성 요소가 되었다.
Zabaca는 이것이 느리기도 했다고 한다.
branch 16초 대 3초 미만, 복원 20초 이상 대 약 1초라는 수치가 그 근거로 제시된다.

### 포크의 계보와 유지 범위

FORK.md가 밝히는 계보는 세 겹이다.
첫째 층은 2026년 8월 31일 시점의 Neon 저장소 `main`이고, 둘째 층은 Neon의 CI와
테스트를 외부 인프라 없이 돌리도록 고친 커뮤니티 포크 `jclab-oss/neon`이다.
이 포크의 Postgres 17.8 지원(pull request 11)과
18.2 지원(pull request 14)은 아직 Neon 본가에 합쳐지지 않은 상태이고,
Peat는 그 18.2 지원의 선두에서 역사를 시작한다.

셋째 층이 Peat 자신의 작업이다.
Postgres 18.7을 Neon의 `REL_18_STABLE_neon`에 합치면서
상류 커밋 806개를 병합했고 파일 열 개의 22곳이 충돌했다.
Postgres 19.0은 Neon이 Postgres 18에 가한 변경 전체(153개 파일, 7,500줄 추가와
630줄 삭제)를 `REL_19_0`에 적용하면서 파일 37개의 81곳을 손으로 풀었다.

HN의 Show HN 스레드에서는 이 포크가 채우는 수요가 드러난다.
abijahkaj는 Neon 비용을 계속 낼 수 없어 Postgres를 직접 운영해 왔다고
밝히고, Peat로 Neon이 제공하는 HTTP 전송을 쓰면서
열린 TCP 연결 걱정을 덜 수 있을 것 같다고 적었다.[^abijahkaj]
커뮤니티 포크 `jclab-oss/neon`의 작성자 joseph2024도 스레드에 나와,
Neon 인프라와 무관하게 돌아가는 자동 테스트를 만들고 PG18 지원을 추가했지만
워크플로 비용이 너무 커져 그 작업을 멈춘 상태이며 더 많은 사람이 Neon의
오픈소스 개발에 관심을 갖고 기여하기를 바란다고 밝혔다.[^joseph2024]

### 운영 단위를 Kubernetes 객체로 바꾼다

operator는 `Platform`과 `Database` 두 객체 종류로 운영을 표현한다.
branch를 부모 필드가 있는 `Database`로, replica를 다른 `Database`를 따라가는
`Database`로 선언하는 방식이어서 이력 관리 기능이 선언형 설정으로 옮겨진다.

업그레이드도 같은 틀 안에 있다.
`Platform`의 릴리스를 바꾸면 한 번에 한 부분씩 순서를 지키며
옮기고, 데이터베이스의 Postgres 버전은 필드 하나로 바꾼다.
다만 18에서 19로는 제자리 업그레이드가
아니라 복사로 옮긴다는 것이 FORK.md의 설명이다.

## 비평

### 비교 수치의 조건

branch 16초 대 3초 미만, 복원 20초 이상 대 약 1초는
Zabaca가 자기 장비에서 잰 값이다.
비교 대상은 CloudNativePG와 ZFS를 조합한 구성 하나이고, 장비 사양,
데이터 크기, 측정 횟수는 사이트와 README에 적혀 있지 않다.
다른 오픈소스 선택지도 같은 구조이거나 기능이 모자랐다는
평가에도 어떤 프로젝트를 보았는지는 나와 있지 않다.
수치는 방향을 보여 주는 자료이지 일반적인 성능 비교로 읽기는 어렵다.

### 계보의 의존과 유지 체계

Peat가 이어받은 Postgres 17.8과 18.2 지원은 커뮤니티 포크의
pull request 둘이며 둘 다 아직 열려 있고 Neon 본가에 합쳐지지 않았다.
상류인 Neon 저장소가 새 Postgres 릴리스를 받아들이지 않게 되었다는 것이
Peat의 존재 이유이므로, 이 포크는 상류의 도움 없이 릴리스를 따라가야 한다.

유지 체계도 특이하다.
FORK.md에 따르면 Peat의 변경은 Zabaca를 위해 일하는 AI 코딩 에이전트(Anthropic의
Claude)가 쓰고, 별도의 검토 에이전트가 병합 전에 검토하며,
프로젝트 방향은 Zabaca의 창업자가 정한다.
커밋마다 `Co-Authored-By: Claude` 표시가 붙는다고 한다.
이 사실을 숨기지 않고 적었다는 점은 평가할 만하다.
그러나 Postgres 내부의 B-트리 검색과 WAL 재생 보조 함수를 바꾸는 C 코드 수정을
이런 체계가 계속 맡을 수 있는지는 운영 이력이 더 쌓여야 판단할 수 있다.

HN 스레드의 반응은 이 대목에서 갈렸다.
fwip은 이 프로젝트에 가치를 둔다면 README를
직접 쓰는 편이 좋겠다고 적었다.[^fwip]
asdfsa32는 operator를 얹은 포크와 README를 모두 AI가
만든 결과물로 보고 강하게 반대했다.[^asdfsa32]
HN의 운영을 맡은 dang은 작성자의 일부 댓글이 생성형 AI가 쓴 글로
분류되어 HN에서 삭제 처리되었다고 알리면서, AI 도구를 쓰는 것은 괜찮지만
사람이 읽을 글을 생성하거나 고치는 데 쓰지는 말아 달라고 요청했다.[^dang]
변경 이력의 AI 작성은 공개돼 있지만, 소개 글과
스레드 댓글까지 AI가 쓰는 것에 대한 반응은 이와 별개의 문제로 나타났다.

### 기능 소개에 나오지 않는 한계

사이트의 기능 소개에는 read replica와 branch가 장점으로만 나오고,
한계는 FORK.md에 따로 적혀 있다.
Neon에서 물려받은 한계로, read replica가
재생한 unlogged 테이블은 그 복제본이 제자리에서 승격된 뒤 읽을 수 없다.
Peat의 제어 평면은 복제본을 제자리에서 승격하지 않고
새 compute를 띄워 대체하므로 이 한계를 피한다고 한다.

Postgres 19에서는 일반 `SELECT`가 pageserver에
visibility map이나 free space map 페이지를 요청할 수 있어서,
safekeeper가 모두 멈춘 compute에서는 읽기가 기다릴 수 있다.
이 동작에 기대는 테스트 두 개는 19에서
예상된 실패로 표시됐고, 비용은 측정되지 않았다.
18에서 19로 옮길 때는 `pg_dump`로 새 timeline에
복원하므로 새 데이터베이스의 이력이 복사가 끝난 시점에서 다시 시작하고
branch는 부모와 저장소를 공유하지 않는 독립 데이터베이스가 된다.

HN 스레드에서 자체 호스팅 Neon 클러스터를 쓰는 ChocolateGod가
옮겨 갈 때 알아 둘 변경이 있는지 묻자, 작성자 uptownhr는 이렇게 답했다.
Peat는 Postgres 18과 19용 compute 이미지만 내놓고 operator는 자신이 설치한
환경만 운영하므로, 기존 Neon 클러스터의 테넌트를 제자리에서 넘겨받을 수 없고
지금은 dump와 restore로 Peat 데이터베이스에 옮기는 길뿐이라는 것이다.[^uptownhr]

### 분리 구조가 필요한 규모

Onavo는 스토리지와 compute를 나누는 설계가 좋지만
규모에 따른 비용 곡선이 맞는지 따져야 한다고 적었다.[^Onavo]
최근까지 메모리가 매우 쌌고 노드 하나로도 멀리 갈 수 있었으며,
10TB 미만은 로컬 장비에서 돌리는 쪽이 더 쌌다는 것이다.
그는 SQLite와 Litestream으로 운영에서 아주 멀리 왔다고 덧붙였다.

Zabaca가 이 구조를 고른 이유는 데이터 규모가 아니라 branch, 복원,
scale to zero 같은 기능이어서 이 반론과 직접 겹치지는 않는다.
다만 이 기능이 필요하지 않은 작은 워크로드에서는
Peat가 더하는 구성 요소(스토리지 구성 요소, 제어 평면,
operator)가 노드 하나보다 운영 부담이 클 수 있다는 점은 남는다.

## 인사이트

### 서버리스 Postgres의 유지비는 상류를 따라가는 데서 나온다

FORK.md의 숫자를 보면 이 프로젝트가 치르는 유지비의 모양이 드러난다.
18.7 병합에서는 열 개 파일의 22곳이,
19 이식에서는 37개 파일의 81곳이 충돌했고 모두 손으로 풀어야 했다.
Postgres는 해마다 주 버전을 내므로 이 일은 한 번으로 끝나지 않는다.

이 프로젝트를 쓰려는 팀이 살펴볼 것은
기능 목록보다 이 이식 작업이 얼마나 빨리 반복되는가다.
Zabaca가 Postgres 19를 2026년 11월 16일 릴리스 이후 열흘 만에
기본값으로 올렸다는 기록은 지금까지는 빠르다는 증거이지만,
이 속도가 몇 해 동안 이어질지는 알 수 없다.

### 통과한 테스트와 맞는 코드의 거리

FORK.md는 변경마다 시험한 것과 시험하지 못한 것을 나누어 적는다.
가장 눈에 띄는 대목은 빌드 실패를 처음 고칠 때 `NULL`을 넘겨 컴파일도 되고
테스트도 통과했지만, 18.7의 새 경로에서 스캔의 부모 변수가 값 없이 남은 사례다.
직렬화 격리 수준에서 빈 B-트리 인덱스의 첫 삽입과 경합하면 임의의 블록 번호에서
미리 읽기를 시작할 수 있었고, 검토에서 발견되어 게시된 커밋은 이를 고쳤다.

그 경로를 건드리는 테스트는 지금도 없으며 FORK.md는 이를 해야 할 일로 남긴다.
테스트가 통과했다는 사실이 코드가 맞다는 증거가 아니라는 것을 이 사례가 보여
주고, 도입을 고려하는 팀은 시험하지 못한 항목을 위험 목록처럼 읽는 편이 낫다.
변경의 다수를 AI 에이전트가 쓴다는 점은
이런 공개와 별도 검토를 더 중요하게 만든다.

### branch 비용이 낮아질 때 달라지는 일

branch가 데이터를 복사하지 않고 이후에 바뀐 만큼만 비용이 든다면,
데이터베이스 사본을 만드는 일이 부담에서 습관으로 바뀐다.
테스트마다, pull request마다,
실험마다 branch 하나씩을 만드는 사용 방식이 가능해진다.

그러나 이 이점에는 조건이 붙는다.
복원과 branch는 이력 보존 기간(기본 7일) 안에서만 가능하고,
branch가 바꾼 양만큼 bucket의 저장 비용이 늘어난다.
18에서 19로 옮기면 branch가 독립 데이터베이스가 되어 저장소 공유가 끊기므로,
branch를 많이 쓰는 환경일수록 주 버전 이동의 비용이 커진다.

---

[^abijahkaj]: <https://news.ycombinator.com/item?id=50693118>

[^joseph2024]: <https://news.ycombinator.com/item?id=50693489>

[^fwip]: <https://news.ycombinator.com/item?id=50683630>

[^asdfsa32]: <https://news.ycombinator.com/item?id=50685083>

[^dang]: <https://news.ycombinator.com/item?id=50684309>

[^uptownhr]: <https://news.ycombinator.com/item?id=50684094>

[^Onavo]: <https://news.ycombinator.com/item?id=50685561>
