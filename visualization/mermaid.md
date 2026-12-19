# Mermaid

<https://mermaid.js.org/>

<https://github.com/mermaid-js/mermaid>

HN 토론: <https://news.ycombinator.com/item?id=17652318> (43점, 16개 댓글)

GN 토론: <https://news.hada.io/topic?id=792>

## 소개

Mermaid는 마크다운과 비슷한 문법의 텍스트로
다이어그램을 그려 주는 JavaScript 라이브러리다.
저장소 설명은 “플로차트나 시퀀스 다이어그램을
마크다운처럼 텍스트에서 생성한다”이고, 라이선스는 MIT다.
2014년 11월에 만들어졌고 별표는 9만 1천 개를 넘는다.
프로젝트 사이트의 표어는 “어디서든 렌더링되는 코드로서의
다이어그램(Diagrams as code, rendered anywhere)”이다.

저장소는 2026년 12월 16일에 `mermaid@13.0.0`을 냈다.
README는 v13을 처음부터 다시 쓴 판이라고 알린다.
문법은 v12와 같고, 브라우저 DOM 없이 렌더링하므로 Node, Deno, 웹 워커,
브라우저에서 모두 돌며 같은 입력이 항상 같은 출력을 낸다고 설명한다.
옛 버전의 포크, 브랜치, 열린 풀 리퀘스트가 건드리는 파일은
옮겨졌으므로 저장소 구성 문서와 이전 안내 문서가 따로 있다.
풀 리퀘스트는 이전처럼 `develop` 브랜치로 보낸다.

## 구성

### 지원하는 다이어그램

사이트는 플로차트, 시퀀스, 클래스, 상태, 엔티티 관계, 간트,
마인드맵을 앞에 내세우고 그 밖에 28가지를 더 있다고 안내한다.
릴리스 노트는 1차 제공 다이어그램 종류가 34가지라고 적는다.
Mermaid 문법으로 쓴 텍스트 파일은 `.mmd` 확장자를 쓰고,
사이트 첫 화면은 `deploy.mmd` 예제를 SVG와 ASCII 두 형식으로 보여 준다.

### v13의 배포 형태

릴리스 노트는 세 가지 배포 단위를 든다.

| 패키지                     | 내용                                                                                                                  |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `mermaid`                  | 표준 빌드. 34개 다이어그램 종류를 처음 쓸 때 불러오고, CLI와 `mermaid/slim`이 들어 있다                               |
| `@mermaid-js/mermaid-base` | 최소 코어 API. 필요한 `@mermaid-js/diagram-*` 패키지만 골라 번들한다                                                  |
| `@mermaid-js/mermaid-max`  | `mermaid`에 손글씨 스타일, HTML 라벨, 아이콘, 상호작용, 수식 플러그인과 레이아웃 엔진(ELK, 트리, 격자)을 모두 얹은 것 |

처리 흐름은 아래 순서이고, DOM 보조 코드 없이 Node, 웹 워커, 브라우저에서 돈다.

```text
text → preprocess → detect → parse → layout → render → SVG/text
```

사이트는 렌더링이 최대 100배 빨라지고,
코어는 의존성이 0이며, gzip 압축한 코어가 111kB라고 소개한다.
`npx mermaid render deploy.mmd --format ascii`처럼 터미널에서
텍스트 다이어그램으로 그리는 CLI도 있다.
v13 전체 변경 기록은 GitHub 릴리스 본문 길이 한도(12만 5천 자)를 넘어서
`packages/mermaid/CHANGELOG.md`에 따로 있다.

### 쓰이는 곳

사이트는 GitHub, GitLab, VS Code, Notion, Obsidian, Linear,
Azure DevOps가 Mermaid를 기본으로 지원하고, Confluence,
JetBrains, Google Docs, Docusaurus는 플러그인으로 쓴다고 소개한다.
플러그인과 도구까지 합치면 100개 이상이다.
Live Editor로 문법을 바로 시험할 수 있고,
개발 브랜치와 다음 버전의 미리보기 편집기도 있다.
코어 팀은 Knut Sveidqvist, Sidharth Vinod, Ashish Jain, Per Brolin으로 소개된다.

## 비평

### 자동 배치 품질이 오래된 불만이다

HN의 초기 토론에서 한 사용자는 노드 위치를 정하는 알고리즘이 형편없어서
거대한 스파게티 그림이 나온다고 했다.[^_salmon]
이에 대해 코드 순서가 결과에 크게 영향을
미치니 순서를 바꿔 보라는 답이 달렸다.[^BrandoElFollito]
텍스트로 쓰는 편의의 대가는 위치를 직접 통제하지 못하는 것이다.
v13이 ELK, 트리, 격자 레이아웃 엔진을 플러그인으로
분리한 것은 이 약점에 대한 구조적 대응으로 읽을 수 있다.

### 가벼운 편의와 다른 도구 사이의 경계가 모호하다

같은 토론에서 Graphviz나 TikZ 대신 왜 이것을 쓰느냐는 질문이 나왔다.[^nerdponx]
답은 LaTeX 설정이 무겁고 Windows에서 잘 안 되며,
git 저장소에 텍스트로 넣고 싶을 뿐이라는 것이었다.[^ozim]
PlantUML의 상위 호환이 되느냐는 질문도 있었는데,[^yoz-y]
두 문법은 비슷하지만 같지 않다.
선택 기준은 기능이 아니라 환경이다.
Markdown 렌더러가 이미 Mermaid를 내장하면
이쪽이 이기고, 정밀한 배치가 필요하면 다른 도구가 낫다.

### 대규모 재작성의 이행 비용

v13은 한 패키지를 수십 개로 쪼갰고, 옛 포크와 PR이 건드린 파일이 모두 옮겨졌다.
README가 이전 안내와 에이전트용 `migrate-pr-v13` 스킬까지 따로
제공하는 것은 비용이 실제로 크다는 뜻이다.
문법이 같다고 해도 플러그인, 확장,
테마를 직접 다루던 사용자는 새 패키지 구조에 맞춰 다시 연결해야 한다.

## 인사이트

### 다이어그램을 코드와 같은 저장소에 둔다

다이어그램이 텍스트이므로 코드 리뷰와 diff에 들어가고,
이 점이 이미지 파일로 저장한 그림과의 결정적 차이다.
HN에서도 이진 형식으로 저장하기 싫고 git에 넣고
싶다는 이유가 핵심으로 나왔다.[^ozim]
플랫폼이 Mermaid를 직접 렌더링하는 곳(GitHub, GitLab,
Notion 등)에서는 별도 변환 단계가 없다는 점이 도입 기준이 된다.

### 문서 도구에서 렌더링할지 빌드에서 렌더링할지 정한다

v13은 DOM 없이 Node에서 같은 출력을 낸다.
브라우저에서 그리는 방식은 설치가 쉽지만 렌더링 결과가
환경에 따라 다를 수 있고, 빌드 시 SVG로 미리 그려 두면 결과가 고정된다.
문서 사이트라면 CLI로 SVG를 만들어 넣는 쪽을 먼저 검토할 만하다.

### 한 번에 복잡한 그림을 그리지 말고 쪼갠다

위치를 통제하기 어려우므로 큰 그림 하나보다 작은
그림 여러 개로 나누는 편이 결과가 안정적이다.
중첩 다이어그램 기능으로 한 단계 안의 세부를 다른 종류의
다이어그램으로 보여 주는 것이 v13 사이트가 내세우는 쓰임새다.

---

[^_salmon]: <https://news.ycombinator.com/item?id=17652840>

[^BrandoElFollito]: <https://news.ycombinator.com/item?id=17684092>

[^nerdponx]: <https://news.ycombinator.com/item?id=17652916>

[^ozim]: <https://news.ycombinator.com/item?id=17652851>

[^yoz-y]: <https://news.ycombinator.com/item?id=17652908>
