# R2R RAG 시스템

<https://github.com/SciPhi-AI/R2R>

Show HN: [Show HN: R2R – Open-source framework for production-grade RAG](https://news.ycombinator.com/item?id=39510874) (167점, 57개 댓글)

Show HN: [Show HN: R2R V2 – A open source RAG engine with prod features](https://news.ycombinator.com/item?id=40799791) (251점, 71개 댓글)

## 소개

R2R은 SciPhi가 만든 오픈소스 AI 검색 시스템이다.
저장소 설명은 최고 수준의 운영 환경용 AI 검색 시스템이자 RESTful API를
갖춘 에이전트형 RAG(Retrieval-Augmented Generation)라고 소개한다.
README는 멀티모달 콘텐츠 수집과 하이브리드 검색(hybrid search),
지식 그래프, 포괄적인 문서 관리를 갖춘 시스템이라고 설명한다.
저장소는 2024년 2월 12일에 만들어졌고 MIT 라이선스에 Python으로 쓰였다.
2026년 12월 7일 기준 별은 8,124개, fork는 663개이고 열린 이슈는 133개다.
마지막 릴리스는 2025년 6월 6일의 v3.6.5이고 마지막 푸시는 2025년 11월 7일이다.
프로젝트 사이트는 따로 없다.
저장소의 홈페이지 항목이 비어 있고
README가 가리키는 문서 사이트 주소는 배포가 사라진 상태다.

### 기능

README가 꼽는 핵심 기능은 다섯 가지다.

| 기능               | 설명                                                        |
| ------------------ | ----------------------------------------------------------- |
| 멀티모달 수집      | `.txt`, `.pdf`, `.json`, `.png`, `.mp3` 등을 파싱한다       |
| 하이브리드 검색    | 의미 검색과 키워드 검색을 reciprocal rank fusion으로 합친다 |
| 지식 그래프        | 개체와 관계를 자동으로 추출한다                             |
| 에이전트형 RAG     | 검색과 통합된 추론 에이전트가 있다                          |
| 사용자와 접근 관리 | 인증과 컬렉션 체계를 갖춘다                                 |

여기에 Deep Research API가 더해진다.
지식 베이스와 인터넷에서 관련 자료를 가져와 복잡한 질문에 더 풍부하고
맥락에 맞는 답을 내는 여러 단계의 추론 시스템이라고 한다.
사용 예시는 `client.retrieval.search`로 검색하고
`client.retrieval.rag`로 인용이 붙은 RAG 답을 얻으며
`client.retrieval.agent`로 Deep Research RAG 에이전트를 부르는 것이다.
에이전트 호출 예시는 Anthropic의 claude-3-7-sonnet 모델에
확장 사고(extended thinking)를 켜고 사고 예산 4,096토큰을 주는 설정을 보인다.

### 시작 방법

가벼운 방식은 `pip install r2r` 뒤에 `OPENAI_API_KEY`를 설정하고
`python -m r2r.serve`를 실행하는 것이다.
전체 방식은 저장소를 받아 `R2R_CONFIG_NAME=full`을 주고
Docker Compose의 `compose.full.yaml`을 Postgres 프로필로 띄우는 것이다.
SDK는 Python(`pip install r2r`)과 JavaScript(`npm i r2r-js`)가 있고,
클라이언트는 `http://localhost:7272`를 가리키며
`documents.create`와 `documents.list`로 문서를 다룬다.
저장소에는 개발자를 위한 AI 도구를 AGI 이전에
최선을 다해 만들겠다는 한 줄짜리 `MANIFEST.md`도 있다.
`llms.txt`는 설치, 애플리케이션 수명 주기,
`r2r.toml` 구성, 데이터 수집을 다루는 내부 구조 문서다.

### 해커 뉴스 두 번의 출시

2024년 2월 26일에 올라온 첫 Show HN은 운영 환경용 RAG를
위한 오픈소스 프레임워크라는 제목이고 2024년 6월 26일의
R2R V2는 운영 기능을 갖춘 오픈소스 RAG 엔진이라는 제목이다.
둘 다 같은 저장소를 가리키며 제목의 표현이 프레임워크에서 엔진으로 바뀌었다.

## 분석

### 검색의 여러 방식을 하나의 API 뒤에 묶는다

검색과 RAG 답변과 에이전트가 모두 `client.retrieval` 아래에 있다.
호출하는 쪽은 단순 검색에서 인용 붙은 답,
여러 단계 조사까지 같은 클라이언트로 올라갈 수 있다.
이 구성은 검색을 정보 조회에서 에이전트의 도구로 넓히려는 방향을 보여 준다.
하이브리드 검색과 지식 그래프와 접근 관리를 한 서버에 두므로
이들을 따로 모아 붙이는 수고를 줄이는 쪽에 가치를 둔 설계다.

### 가벼운 모드와 전체 모드를 나눈다

`pip install r2r`와 `python -m r2r.serve`로 시작하는 가벼운 모드와
Docker Compose로 Postgres까지 띄우는 전체 모드가 있다.
처음 써 보는 문턱을 낮추면서 운영 환경에서는
데이터베이스와 구성을 갖춘 형태로 가는 경로를 둔 것이다.
`r2r.toml`이 서버 쪽 구성을 맡고
실행할 때 덮어쓸 수 있다는 점이 내부 문서의 목차에 나온다.

## 비평

### 홍보 문구가 근거 없이 최상급이다

README는 가장 앞선 AI 검색 시스템이라고 말하고
저장소 설명은 최고 수준(SoTA)이라고 쓴다.
어떤 벤치마크에서 무엇과 비교했는지는 README에 없다.
첫 Show HN에서 joshring은 이 도구를 운영 환경의
핵심 문제를 푸는 강력한 도구라고 부르기 어렵다고 했다.
그가 보기에는 가장 기본적인 RAG 튜토리얼의 방식에 화려한 인터페이스를 얹은
것이고, 텍스트 외 형식의 문서 처리와 문서 종류에 맞는
조각 나누기 같은 실제 어려움을 다루지 않는다는 것이다.[^joshring]
README는 지금 이미지와 오디오 수집을 기능으로 꼽지만,
조각 나누기 방식은 설명하지 않는다.

### 운영 환경용이라는 이름의 근거가 부족하다는 지적이 나왔다

Dave_Rosenthal은 제목의 운영 환경용이라는 말을 보고 확장성, 장애 허용,
계속 바뀌는 데이터 갱신, 모델 새 버전의 A/B 시험, 점진 배포,
로깅과 분석, 작업 우선순위 같은 내용을 기대했다고 했다.
이런 기능이 빠진 데모 수준의 스택이 많다는 것이다.[^Dave_Rosenthal]
README의 기능 목록에는 인증과 컬렉션 관리가 있고 이 항목들에 대한 설명은 없다.

### 수집과 시작의 어려움이 두 번 지적되었다

V2 Show HN에서 davedx는 많은 RAG 프로젝트가 수집을 풀지 못했다며
HTML 문서 1만 개를 일괄로 넣으려면 어떻게 하느냐고 물었다.[^davedx]
hubraumhugo는 복잡한 PDF를 정확히 변환하지 못하면
쓰레기가 들어가 쓰레기가 나온다며 수집이 핵심 과제인지 물었다.[^hubraumhugo]
vanillax는 빠른 시작이 빠르지 않고 대시보드를 쓰려면 다른 저장소를
받아야 한다며 도커 컴포즈 하나로 되게 하라고 했고,[^vanillax]
vintagedave도 빠른 시작 안내가 길다고 했다.[^vintagedave]
현재 README가 가벼운 모드와 전체 모드를 나눈 것은
이 지적과 같은 문제를 겨냥한 구성으로 읽을 수 있다.

### 유지 상태가 불확실하다

마지막 푸시가 2025년 11월 7일이고 마지막 릴리스는 2025년 6월이다.
열린 이슈는 133개이고 README의 문서 사이트 주소는 배포가 사라져 열리지 않는다.
별 8천 개 규모의 프로젝트가 한 해 넘게 푸시가 없고 문서 사이트가 없는
상태라는 것은 쓰려는 쪽이 유지 여부를 먼저 따져야 한다는 뜻이다.
README와 저장소만으로는 개발이 중단되었는지 다른 곳으로 옮겨 갔는지 알 수 없다.

### 지식 그래프의 자원 부담이 지적되었다

V2 Show HN에서 jhoechtl은 neo4j를 빼면 쓰겠다며
자원을 많이 쓴다고 했다.[^jhoechtl]
SubiculumCode는 학술 프로젝트라서
재순위화와 조각 나누기까지 비싼 API에 기대는 RAG는 쓰기 어렵다며
모든 처리를 로컬의 공개 모델로 돌릴 수 있는지 물었다.[^SubiculumCode]
저장소의 최근 커밋 하나는 임베딩 구성에 `api_base`와 `api_key`를
넣을 수 있게 했지만 로컬 모델만으로 구성하는 방법은 README에 없다.

## 인사이트

### RAG 프레임워크의 가치는 수집 이후가 아니라 수집에서 갈린다

두 Show HN 모두 가장 많은 질문이 문서를 어떻게 넣느냐였다.
조각 나누기와 라벨링, 대량 일괄 수집, 복잡한 PDF 변환이 그 내용이다.
검색 API는 비슷해 보여도 입력이 나쁘면 결과가 나쁘므로, RAG 도구를 고를 때는
검색 기능 목록보다 자기 문서를 얼마나 잘 받아들이는지를 먼저 시험하는 편이 낫다.
이는 글에 없는 해석이다.

### 긴 컨텍스트 시대에 RAG가 남는 이유를 묻는 질문은 계속 열려 있다

첫 Show HN에서 isoprophlex는 컨텍스트 윈도우가 백만 토큰을 넘고 비용이 GPT-3.5
수준이 되면 대부분의 쓰임에서 RAG에 투자할 이유가 있느냐고 물었다.[^isoprophlex]
이 질문은 이후 에이전트형 RAG와 Deep Research로
방향을 넓힌 R2R의 변화와 맞물려 읽을 수 있다.
검색이 윈도우의 한계를 메우는 장치에서 에이전트가
조사하는 도구로 쓰임이 옮겨 갔다는 해석이다.
이는 글에 없는 해석이다.

### 오픈소스의 활동 지표가 도입 결정의 일부가 된다

별과 fork 수는 관심의 크기를, 마지막 푸시와 릴리스 날짜는 유지 상태를 말해 준다.
R2R처럼 기능 목록이 넓은 프로젝트는 유지가
멈추면 의존하는 쪽이 감당할 범위도 넓다.
도입 전에 최근 커밋과 열린 이슈의 처리,
문서 사이트의 상태를 함께 보는 것이 도입 위험을 줄인다.
이는 글에 없는 해석이다.

---

[^joshring]: <https://news.ycombinator.com/item?id=39513753>

[^Dave_Rosenthal]: <https://news.ycombinator.com/item?id=39515451>

[^davedx]: <https://news.ycombinator.com/item?id=40801011>

[^hubraumhugo]: <https://news.ycombinator.com/item?id=40801583>

[^vanillax]: <https://news.ycombinator.com/item?id=40804688>

[^vintagedave]: <https://news.ycombinator.com/item?id=40801453>

[^jhoechtl]: <https://news.ycombinator.com/item?id=40803596>

[^SubiculumCode]: <https://news.ycombinator.com/item?id=40802101>

[^isoprophlex]: <https://news.ycombinator.com/item?id=39513019>
