# SpannerCG: 팀이 함께 쓰는 code graph

<https://docs.cloud.google.com/spanner/docs/graph/overview>

<https://github.com/cloudspannerecosystem/spannercg>

HN 토론: <https://news.ycombinator.com/item?id=50967147> (117점, 34개 댓글)

GN 토론: <https://news.hada.io/topic?id=39385>

## 소개

SpannerCG(Spanner Code Graph)는 저장소의 함수,
클래스, 호출 관계를 미리 분석해 Google Cloud Spanner에 올려 두고,
팀의 코딩 에이전트가 함께 조회하게 하는 도구이다.
플랫폼 팀이 저장소마다 한 번 색인하면
다른 엔지니어는 각자 색인하지 않고 같은 code graph를 쓴다.
내려받지 않은 저장소에 대해서도 물을 수 있다.

에이전트는 `spannercg_explore`라는 MCP 도구 하나로 질문한다.
한 번의 호출로 관련 코드, 심볼 사이의 호출 경로,
바꾸면 영향을 받는 곳(blast radius)을 받는다.
여러 파일을 차례로 검색하고 읽는 과정을 줄이려는 설계이다.

Google은 2026년 12월 19일 이 도구를 발표하면서 사내 시험에서
토큰을 최대 50%, 도구 호출을 최대 65% 줄였다고 밝혔다.[^blog]
코드는 로컬 도구인 CodeGraph를 바탕으로 만들었고,
공유 저장소와 팀 운영 기능을 더했다.

저장소는 2026년 11월 30일에 만들어졌고 주 언어는 TypeScript, 라이선스는 MIT이다.
2026년 12월 24일 GitHub API 기준으로 별은 3,073개,
포크는 145개, 열린 이슈는 44개이다.
등록된 홈페이지는 별도 제품 사이트가 아니라 Spanner Graph의 공식 문서이다.
Spanner Graph는 관계형 표를 그래프로도 조회하게 해 주는 기능이며,
Enterprise와 Enterprise Plus 에디션에서 제공된다.

## 동작 방식

### 두 역할

| 구분      | 플랫폼 팀                               | 개별 엔지니어                      |
| --------- | --------------------------------------- | ---------------------------------- |
| 하는 일   | 저장소를 색인하고 최신 상태로 유지      | 에이전트에게 코드에 관해 질문      |
| 처음 설정 | `setup`으로 Spanner 인스턴스 준비       | 플러그인 설치 또는 `connect` 한 번 |
| 저장소별  | `census`, `index`, 병합할 때마다 `sync` | 없음                               |
| 권한      | 데이터베이스 쓰기와 생성                | 읽기                               |

저장소에는 `spannercg.json`이 커밋된다.
여기에는 저장소 ID와 색인 설정만 들어가고,
클라우드 프로젝트나 인스턴스 이름은 각 컴퓨터의 설정 파일에 남는다.

### 색인과 저장

소스는 색인을 실행하는 컴퓨터나 CI에서 분석한다.
저장소마다 데이터베이스 하나가 만들어지고,
심볼은 노드, 호출·참조·상속은 엣지로 저장된다.
별도의 작은 목록 데이터베이스가 어떤 저장소가 어디에 있는지 알려 준다.

참조 관계는 두 가지 정확도로 만들어진다.
기본은 이름을 맞춰 추정하는 방식이다.
CI에서 만든 SCIP 파일을 `--scip`으로 넘기면 컴파일러가 해석한 참조를 쓴다.
SCIP은 TypeScript/JavaScript, Python, Java, Kotlin, C#, Go, Rust,
Ruby, C/C++에서 쓸 수 있고, 나머지 언어는 추정 방식만 지원한다.

### 조회

코드의 관계를 따라가는 질문은 노드 하나마다 여러 번 조회해야 한다.
소스의 설명에 따르면 파일 147개짜리 저장소에서 이를 네트워크로
하나씩 처리하자 `explore` 한 번에 14.7초가 걸렸고, 로컬 SQLite에서는 36ms였다.
그래서 저장소에 연결할 때 그래프의 뼈대를 메모리로 한 번에 읽고,
탐색은 엔지니어의 컴퓨터에서 처리한다.
노드와 엣지가 기본 한도인 50만 행을 넘으면 이 방식을 끄고 원격에서 직접 읽는다.

## 시작하기

### 플랫폼 팀

Node.js 22.16 이상과 Google Cloud 인증이 필요하다.
`setup`은 Spanner 인스턴스를 만들기 때문에 이때부터 비용이 발생한다.

```bash
npm i -g @google-cloud/spannercg
gcloud auth application-default login
spannercg setup

cd your-project
# 정확도를 떨어뜨리는 시험용 데이터 파일을 제외한다
spannercg census
# 언어별 SCIP 파일을 함께 넘긴다
spannercg index --scip ci-artifacts/scip-java.scip --scip ci-artifacts/scip-python.scip

git add spannercg.json
git commit -m "spannercg: onboard to shared graph"
```

색인한 뒤에는 병합할 때마다 CI에서 바뀐 파일만 다시 올린다.
SCIP 파일은 동기화하려는 커밋에서 만든 것이어야 한다.

```bash
spannercg sync --scip ci-artifacts/index.scip
```

인스턴스, 권한, CI 계정, 예약 동기화를 코드로
관리하려면 저장소의 Terraform 구성을 쓸 수 있다.

### 엔지니어

Claude Code에서는 플러그인을 설치한 뒤 에이전트에게
“Set up SpannerCG”라고 요청한다.
Antigravity와 Codex용 플러그인도 있고, 다른 MCP 지원 에이전트는 CLI로 연결한다.

```bash
claude plugin marketplace add cloudspannerecosystem/spannercg
claude plugin install spannercg@spannercg
```

연결은 터미널에서 먼저 확인할 수 있다.
첫 명령이 실패하면 인증이나 권한 문제이고, 둘째 명령까지 되는데
에이전트만 답하지 못하면 에이전트 설정 문제이다.

```bash
spannercg repos
spannercg explore "how does a stock reservation get released" --repo inventory
```

### 클라우드 없이 써 보기

Docker로 Spanner Omni를 띄우면 Google
Cloud 계정 없이 한 컴퓨터에서 시험할 수 있다.
다음은 Linux x86_64 기준이며, macOS에서는
Docker Desktop의 호스트 네트워크 설정이 추가로 필요하다.

```bash
docker run -d --name spannercg-omni --network host --cpus=4 \
  -v spannercg-omni:/spanner \
  us-docker.pkg.dev/spanner-omni/images/spanner-omni:2026.r4-lts.1 \
  start-single-server
spannercg setup --backend omni
cd your-project
spannercg census
spannercg index --store-source
```

발표 글은 개인 개발자가 Omni를 90일 동안 쓸 수 있다고 적었고,
HN에서는 이 제한이 저장소에 설명되어 있지 않다는 지적이 나왔다.[^blog][^devsda]
Omni 문서에 따르면 vCPU 4개 이하의 단일 서버는 만료되지 않는다.[^omni]
그보다 크게 구성하면 90일 뒤 쓰기가 막히며,
무료 영구 라이선스 키를 신청할 수 있다.[^omni]
위 명령의 `--cpus=4`는 만료되지 않는 범위에 있다.
다만 Developer 에디션은 운영 환경용이 아니다.[^omni]

## 트레이드오프

### 공유의 이득과 고정비

공유 방식의 이득은 저장소와 사람이 많을수록 커진다.
같은 저장소를 백 명이 각자 색인하는 대신 한 번만 색인하고,
새로 온 사람도 바로 질문할 수 있다.
다른 팀의 저장소를 내려받지 않고 살펴보는 일은 로컬 도구가 대신하기 어렵다.

대신 쓰지 않는 시간에도 비용이 든다.
`setup`이 만드는 인스턴스는 Enterprise 에디션이고
최소 1노드, 최대 3노드로 조절된다.
가격표의 Enterprise 요금은 노드당 시간당 1.23달러이다.[^pricing]
한 달을 730시간으로 보면 최소 1노드만으로 약 898달러이고, 저장 비용은 별도이다.
이미 운영 중인 Enterprise 인스턴스를 함께 쓰거나 Terraform에서 자동 조절을 끄고
1노드보다 작은 용량을 고정하면 부담은 줄어든다.

HN의 siliconc0w는 큰 프로젝트도 색인이 15MB 정도라면 Spanner까지 쓸 이유가
약하다며, SQLite 파일을 S3로 나눠 주는 포크를 공개했다.[^siliconc0w]
색인 크기는 프로젝트마다 다르다.
코드 249만 줄짜리 저장소를 색인한 외부 시험에서는
SQLite 파일이 1.37GB였다.[^benchmark]
작은 팀이라면 파일을 나눠 주는 방식이 단순하고, 저장소가 많고
접근 권한과 동시 갱신을 관리해야 한다면 데이터베이스의 장점이 살아난다.

### 정확도와 빌드 작업

SCIP은 이름이 같은 함수들을 컴파일러 수준으로 구분해 준다.
그 대신 언어마다 SCIP 파일을 만드는 빌드 단계를
플랫폼 팀이 준비하고 유지해야 한다.
SpannerCG는 빌드를 대신 실행하지 않는다.

한 번 SCIP으로 색인한 저장소는 SCIP 없이 동기화하려 하면 거부된다.
정확한 참조가 추정한 참조로 조용히 바뀌는 일을 막는 장치이다.
CI의 SCIP 생성이 깨지면 그래프 갱신도 함께 멈추므로,
이 단계의 실패를 알아챌 알림이 필요하다.

## 함정

### 기본으로 저장되지 않는 소스 본문

README는 내려받지 않은 저장소에서도 정확한 소스를 받는다고 소개한다.
실제 설정에서 소스 본문 저장은 기본으로 꺼져 있다.
`index`를 대화형으로 실행하면 저장 여부를 묻고,
명시적으로 켜지 않으면 심볼의 서명, 위치, 호출 관계만 저장한다.

| 상황                        | 소스 저장 끔(기본)                   | 소스 저장 켬(`--store-source`) |
| --------------------------- | ------------------------------------ | ------------------------------ |
| 내려받았고 색인과 같은 파일 | 로컬 파일의 코드를 반환              | 로컬 파일의 코드를 반환        |
| 내려받은 뒤 수정한 파일     | 로컬 파일을 주되 줄 번호를 믿지 않음 | 저장된 이전 코드를 반환        |
| 내려받지 않은 경우          | 서명, 위치, 호출 관계만              | 저장된 코드까지 반환           |
| Spanner에 올라가는 내용     | 심볼, 서명, 주석, 경로               | 왼쪽 내용과 파일 전체          |

보안 검토에서는 이 선택을 저장소별로 정해 두어야 한다.
소스 저장을 꺼도 함수 서명과 문서 주석은 올라가므로,
주석에 적힌 민감한 내용은 함께 저장될 수 있다.

### 인스턴스 전체의 읽기 권한

안내 문서와 Terraform 구성은 엔지니어에게 인스턴스 수준의 읽기 권한을 준다.
이 권한이 있으면 그 인스턴스에 올라온 모든 저장소의 그래프를 읽을 수 있다.
GitHub에서 일부 사람에게만 공개한 저장소도 색인하는 순간 더 넓게 보일 수 있다.
접근 범위가 다른 저장소는 인스턴스를
나누거나 데이터베이스별 권한을 따로 설계해야 한다.

### 커밋하지 않은 변경

공유 그래프는 플랫폼 팀이 마지막으로 색인한 커밋을 보여 준다.
내 컴퓨터에서 새로 추가한 호출은 들어 있지 않다.
HN의 Nezhinsky는 커밋하지 않은 호출을 하나 추가한 뒤 함수 서명을 바꾸게 하고,
놓친 호출을 고치는 토큰까지 재 보자고 제안했다.[^Nezhinsky]

코드에는 일부 대비책이 있다.
로컬 파일이 색인 당시와 다르면 해시로 차이를 알아낸다.
소스 본문을 저장하지 않았다면 색인된 줄 번호를 그대로 믿지 않고,
저장했다면 그래프와 맞는 이전 코드를 돌려준다.
따라서 소스 저장을 켠 저장소에서는 내가 방금 고친 코드가
아니라 색인된 커밋의 코드가 답에 나올 수 있다.
또 이 처리는 응답에 등장한 파일에만 적용된다.
그래프에 아직 없는 새 호출 관계까지 찾아 주지는 않는다.
함수의 서명을 바꾸는 작업이라면 `git diff`에 나온 파일과
새 파일을 일반 검색으로 한 번 더 확인하는 절차가 필요하다.

## 비평

### 최대치로 제시된 절감 효과

발표 글의 50%와 65%는 모두 “최대” 수치이다.
비교 대상 저장소의 이름, 과제, 모델, 반복 횟수,
중앙값은 발표 글과 README에 나오지 않는다.
글도 코드 구조, 언어, 추론 수준,
에이전트의 출력 제한에 따라 결과가 달랐다고 밝힌다.[^blog]
절감이 전혀 없거나 오히려 늘어난 경우가 있었는지는 알 수 없다.

토큰이 줄어도 답이 틀리면 고치는 비용이 더해진다.
필요한 비교는 같은 과제를 같은 모델로 풀고
성공률, 전체 토큰, 걸린 시간을 함께 보는 것이다.
HN에 이 글을 올린 preethamrangu도 일반 파일만 쓰는 에이전트와 그래프를 쓰는
에이전트에게 같은 과제를 풀게 한 결과를 보고 싶다고 적었다.[^preethamrangu]
unitedfirmware는 비슷한 도구를 몇 가지 써 봤지만 결과가 좋아지지 않았고,
새 모델일수록 도구를 줄이는 쪽이 낫다고 했다.[^unitedfirmware]

### 새로움보다 큰 배포 방식의 차이

HN에서는 Sourcegraph가 오래전부터 같은 일을 해 왔다는 비판이 나왔다.[^lacoolj]
SpannerCG가 쓰는 SCIP 역시 Sourcegraph가
만든 형식이라는 답이 이어졌다.[^mrchumbastic]
README도 CodeGraph에서 파생됐다고 밝히므로,
code graph로 에이전트의 탐색을 줄인다는 발상 자체는 새롭지 않다.

이 도구의 고유한 부분은 여러 저장소를 한곳에 올리고 갱신하는 운영 방식이다.
발표 글이 토큰 절감보다 이 차이와 기존 도구와의
비교를 앞세웠다면 도입 여부를 판단하기 쉬웠을 것이다.

### 오픈소스의 경계

SpannerCG의 코드는 MIT 라이선스이지만,
안내하는 저장 장소는 Google의 상용 데이터베이스이다.
smcleod는 이를 닫힌 서비스에 연결하는 클라이언트일 뿐이라고 평가했다.[^smcleod]
로컬용 Spanner Omni도 라이선스 조건이 붙은 제품이다.

코드에는 내장 SQLite만으로 동작하는 경로도 남아 있다.
CodeExplorer를 만든 Viacheslav Mikhailov는 이 방식으로
SpannerCG 0.1.19를 시험했다.[^benchmark]
README가 이 경로를 설명하지 않아, 클라우드 없이 쓰려는
사람은 Spanner Omni가 유일한 방법이라고 이해하기 쉽다.

### 경쟁 도구의 측정 결과

같은 시험에서 SpannerCG는 함수 호출 관계 32개를 모두 찾았지만,
클래스 상속은 40개 중 16개를 찾았다.[^benchmark]
SCIP을 쓰지 않은 결과이며, 외부 라이브러리의 부모 클래스가
그래프에 연결되지 않은 것이 주된 이유로 설명됐다.[^benchmark]
249만 줄 저장소의 첫 색인은 193.66초, `explore` 응답은 4.54초였다.[^benchmark]

이 수치는 경쟁 도구를 만든 사람이 로컬 SQLite 방식으로 잰 것이다.
작성자도 이해관계를 먼저 밝혔고,
Cloud Spanner를 여러 명이 쓰는 환경의 성능은 아니다.
그래도 상속이 많은 코드베이스라면 도입 전에 부모 클래스와
구현체를 묻는 질문을 따로 시험할 이유는 된다.

## 기억할 원칙

### 도입 전의 작은 비교

도입 여부는 기능 목록보다 실제 과제로 정하는 편이 정확하다.
최근에 끝낸 변경 가운데 여러 파일이나 저장소를 오간 것을 열 개쯤 고른다.
같은 모델로 그래프가 있을 때와 없을 때를 비교하고,
성공 여부, 전체 토큰, 빠뜨린 호출 수를 기록한다.
Omni로 색인 품질을 먼저 확인하면 클라우드 고정비를 들이기 전에 중단할 수 있다.

### 그래프가 답하는 질문의 범위

그래프는 이미 색인된 코드의 관계를 빠르게 알려 준다.
지금 고치고 있는 파일, 설정 파일,
실행 중에만 정해지는 연결은 다른 방법으로 확인해야 한다.
그래프로 후보를 좁히고, 현재 파일과 테스트로
확정하는 순서가 두 방법의 장점을 함께 살린다.

---

[^blog]: Google Cloud Blog, [Cut AI coding agent token costs with code graphs on Spanner](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner), 2026-12-19

[^omni]: Google Cloud Documentation, [Spanner Omni editions overview](https://docs.cloud.google.com/spanner-omni/editions-overview)

[^pricing]: Google Cloud, [Spanner pricing](https://cloud.google.com/spanner/pricing)

[^benchmark]: CodeExplorer, [I Benchmarked My Local Rust Code Graph Against Google Cloud's SpannerCG](https://code-explorer.app/blog/engineering/benchmarking-google-cloud-spannercg), 2026-12-22

[^devsda]: <https://news.ycombinator.com/item?id=50968263>

[^siliconc0w]: <https://news.ycombinator.com/item?id=50967979>

[^Nezhinsky]: <https://news.ycombinator.com/item?id=50974468>

[^preethamrangu]: <https://news.ycombinator.com/item?id=50973285>

[^unitedfirmware]: <https://news.ycombinator.com/item?id=50968188>

[^lacoolj]: <https://news.ycombinator.com/item?id=50968003>

[^mrchumbastic]: <https://news.ycombinator.com/item?id=50968566>

[^smcleod]: <https://news.ycombinator.com/item?id=50970136>
