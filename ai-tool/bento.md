# Bento: 코드 학습 Mac 앱

<https://takeitapart.app/>

<https://github.com/lhz56/bento>

HN 토론: <https://news.ycombinator.com/item?id=50796407> (160점, 59개 댓글)

Show HN: [Show HN: Bento – Run coding lessons and take apart GitHub repos](https://news.ycombinator.com/item?id=50700864)

GN 토론: <https://news.hada.io/topic?id=38567>

## 소개

Bento는 소프트웨어가 어떻게 만들어졌는지
배우게 해 주는 무료 오픈소스 Mac 앱이다.
제작자는 질문을 하면 직접 실행하고 고쳐 볼 수 있는 수업이 나오고, 공개 GitHub
저장소 주소를 붙여 넣으면 앱 전체가 한 장의 그림으로 나온다고 소개한다.
수업의 코드는 한 줄씩 쉬운 말로 설명되고,
저장소 그림에서는 부분을 눌러 실제 코드와 쓰인 도구를 볼 수 있다고 한다.
사이트의 문구는 “소프트웨어를 분해하라(Take software apart)”이고,
별도 API 키도 계정도 추가 요금도 없이 이미 쓰고 있는 Claude,
ChatGPT, Gemini, Copilot 요금제를 그대로 쓴다고 내세운다.

저장소는 MIT 라이선스이고 주 언어는 JavaScript다.
GitHub에는 2026년 11월 9일에 만들어졌고 가장 최근 푸시는
2026년 12월 8일이며, 별은 203개, 포크는 14개, 열린 이슈는 1개다.[^api]
저장소의 홈페이지 필드가 이 사이트를 가리킨다.
사이트는 Product Hunt에 소개되었다고 적고, Haplo 창업자의 후기를 인용한다.

제작자 Lin Zaw는 HN의 Show HN 글에서 사람들이 코드를 더 잘 이해하고
시각화하도록 Bento를 만들었다고 소개했다.[^LinZaw-show]

## 주요 기능

사이트와 README가 내세우는 기능은 다음과 같다.

| 기능          | 내용                                                                             |
| ------------- | -------------------------------------------------------------------------------- |
| 실행되는 수업 | 질문에 답하는 수업을 쓰고, 실제 아이디어를 돌려 보며 줄마다 쉬운 말로 설명한다   |
| 저장소 분해   | 공개 저장소를 한 장의 그림으로 만들고, 부분을 눌러 요청이 지나가는 길을 따라간다 |
| 도구 상자     | 앱이 쓰는 도구와 그것을 고른 이유, 대안을 보여 준다                              |
| 약점 지점     | 어디가 깨지기 쉬운지 파일 단위까지 쉬운 말로 알려 준다                           |
| 모든 파일     | 하는 일별로 정렬한 전체 파일 목록과 검색을 제공한다                              |
| 학습 경로     | 입문부터 실제 앱까지 순서대로 가는 경로가 일곱 개 있다                           |
| 퍼즐          | 면접 퍼즐 34개를 열 개에서 10억 개까지 키워 실시간으로 경주시킨다                |
| 기본 수업     | Uber, Discord, Google의 공학 기법 32가지를 다룬다                                |

README는 이 가운데 수업과 퍼즐 수를 위 숫자로 적는다.[^readme]
사이트는 React, Redis, Git 같은 인기 프로젝트의 구조,
느린 방법에서 빠른 방법까지의 알고리즘, 단순하게 시작해 일부러 망가뜨리고
고치는 시스템 설계 수업도 따로 소개한다.

### 쓰는 방법

Mac 앱은 macOS 13 이상의 Apple Silicon과 Intel을 지원하고,
Apple이 서명하고 공증했으며 스스로 갱신한다고 한다.
설치 없이 `takeitapart.app/try`에서 브라우저로 써 볼 수도 있고,
이 경우 기본 수업과 공개 저장소 분해는 AI 없이 동작한다.
Mac 앱은 여기에 사용자 자신의 질문, 비공개 프로젝트, 컴퓨터 안의 폴더를 더한다.
iPhone과 iPad용 앱은 준비 중이라고 README는 적는다.[^readme]

저장소 분해는 JavaScript, TypeScript, Python,
Go에서는 파일 사이의 import를 따라가고, 다른 언어는 폴더 구조로 지도를 만든다.
사이트는 작은 스크립트부터 Linux 커널까지 어떤 공개
저장소든 분해할 수 있다고 말한다.

## 동작 방식

Bento의 구조 문서가 설명하는 동작은 다음과 같다.
앱은 Electron으로 만들었고, 창 밖의 일(AI 명령줄 도구,
git과 GitHub, 파일, 웹사이트)은 메인 프로세스가 맡는다.
화면을 그리는 React 렌더러는 셸을 직접 건드리지 않고
IPC로만 메인 프로세스와 이야기한다.[^arch]

### API 키 없이 AI와 대화하기

Bento는 사용자가 이미 로그인해 둔 공식 명령줄 도구를 실행한다.
Claude Code는 `claude -p`, Codex는 `codex exec`,
Gemini는 `gemini`, Copilot은 `copilot -p`로 부르며,
각 도구의 도구 사용 기능을 꺼서 모델이 글만 쓰게 만든다고 한다.[^arch]
Google의 Antigravity(`agy`)는 한 번의 실행에서 도구를 끌 수 없어서
규칙 거부와 또 하나의 잠금을 이중으로 건다고 문서는 설명한다.[^arch]
테스트용 가짜 AI는 이 옵션이 빠지면 실행을 거부하도록 만들어서,
옵션이 사라지면 테스트가 곧바로 실패한다고 한다.[^arch]

### 수업은 스트리밍되는 블록이다

모델은 한 줄에 JSON 객체 하나씩(NDJSON) 수업을 쓴다.
제목, 문단, 코드, 의사코드, 용어,
퀴즈, 단계 같은 블록이 도착하는 대로 해석되어 화면에 나타난다.
설명, 코드, 기능, 도전, 사례, 비교,
만들기 같은 모드는 프롬프트만 바꾸고 형식은 바꾸지 않는다.[^arch]

### 코드를 돌리는 곳

Python은 Web Worker 안의 Pyodide(WebAssembly 위의 CPython)에서 실행한다.
JavaScript는 계측된 Worker에서 돌고 최대 20초까지 기다리며,
TypeScript는 Sucrase로 타입을 벗겨 JavaScript로 돌리고
별도 Worker가 진짜 컴파일러로 타입 오류를 찾는다.
HTML은 별도 출처에서 제공한다.
같은 계측이 단계 수를 세어 큰 O 표기 차트를 그리고 무한 루프를 멈춘다.[^arch]

### 저장소를 분해하는 과정

저장소는 먼저 사용자의
`~/Library/Application Support/bento/repos`에 얕은 복제로 내려받는다.
그 다음 모델 없이 정적 분석만으로 파일별 언어와 크기,
계층(`ui`, `server`, `logic`, `data`, `support`)을 가려낸다.
쓰인 도구는 190개가 넘는 도구 목록과 맞춰 찾고,
AI가 설명하기 전에 사실만으로 그림을 먼저 그린다.[^arch]

## 개인정보와 접근 범위

사이트는 수업과 프로젝트가 사용자의 컴퓨터에 머물고,
계정과 앱 안의 추적이 없다고 말한다.
README는 이를 더 구체적으로 적는다.
코드는 Mac에서 돌고, 분해하는 앱은 읽기만 하며 실행하지 않고, 밖으로 나가는 것은
사용자의 질문이 사용자 자신의 AI에게 가는 것과 요청한 페이지뿐이라고 한다.
웹사이트와 `/try`는 방문을 익명으로 센다고 README는 밝히는데,
한 이벤트당 한 줄이고 쿠키와 IP와 식별자가 없다고 한다.[^readme]

## 비교

사이트에는 DeepWiki, GitDiagram, Google Code Wiki와의 비교 페이지가 있다.
제작자는 그 세 도구가 이미 코드를 아는 개발자를 위해 문서를
쓰거나 다이어그램을 그리는 반면 Bento는 학습용이라고 설명한다.[^compare]
제작자의 비교표에서 Bento만 수업을 페이지 안에서 실행하고
고칠 수 있고, 초보자를 위해 쉬운 말을 먼저 쓴다고 한다.
오픈소스 여부는 Bento(MIT)와 GitDiagram이 열려 있고
DeepWiki와 Google Code Wiki는 닫혀 있다고 표에 적혀 있다.
다른 도구의 내용은 각 도구의 웹사이트에서
가져온 2026년 12월 기준이라고 페이지가 밝힌다.[^compare]

## 비평

### 비용이 사라지는 것이 아니라 요금제로 옮겨 간다

사이트는 추가 요금이 없다고 말하지만,
모델 호출 비용은 사용자의 기존 요금제 사용량에서 나간다.
구조 문서는 사용량 한도, 로그아웃, 미설치 같은 오류를 쉬운 조언으로
바꿔 보여 주는 함수가 있다고 적어, 한도가 사용 흐름의 일부임을 보여 준다.[^arch]
수업 하나가 요금제 한도를 얼마나 쓰는지는
사이트와 README 어디에도 나오지 않는다.
사용량이 적은 요금제라면 질문 몇 번에 한도가 찰 수 있으므로,
추가 요금이 없다는 말은 요금제가 넉넉할 때만 이득이 된다.

HN의 flakiness는 추가 요금이 없다는 말이 공급자가
알아차리면 차단될 수 있다는 뜻이냐고 물었다.
toddmorey는 데스크톱 앱이 로컬에 있는 Codex나 Claude 같은 도구를 찾아 쓰므로
키가 필요 없고 사용량이 현재 구독에서 청구되는 것이라고 답했다.[^flakiness]
mcotton은 쓰고 싶은 로컬 모델 서버와 쓰고 싶지 않은 회사 Claude 계정이
있어서 설정 과정을 마치지 못했다고 적었다.[^mcotton]

### 배우는 효과에 대한 근거가 없다

사이트는 코드를 직접 돌리며 배우는 방식이 낫다고
전제하지만, 학습 효과를 보여 주는 자료는 없다.
제시된 근거는 Product Hunt에서 온 창업자 한 명의 후기와 기능 목록이다.
저장소의 별 203개는 관심의 크기이지 학습 효과의 증거가 아니다.
쉬운 말로 풀어 쓴 설명이 정확한지, 모델이 저장소의 구조를 잘못 설명했을
때 초보자가 그것을 알아차릴 수 있는지도 다루어지지 않는다.

HN의 donchuru는 이런 도구가 사람을 더 멍하게 만들까 걱정했다.
이해는 문제를 직접 풀어 보며 지식의 빈틈을 메우는 과정에서 생기므로,
소프트웨어가 어떻게 동작하는지 알려면 먼저 스스로 설계해 보고
모자란 곳만 코드로 메우는 편이 가장 빠르다는 것이다.[^donchuru]

### 분해의 깊이는 언어에 따라 달라진다

사이트는 Linux 커널까지 어떤 공개 저장소든 분해한다고 말하지만,
import를 따라가는 언어는 JavaScript, TypeScript, Python, Go 네 개뿐이다.
나머지 언어는 폴더 구조로 지도를 만든다고 같은 FAQ가 적는다.
C로 쓰인 커널 같은 저장소의 그림은 파일 사이의 호출 관계가
아니라 폴더 배치에 가까울 것이다.
두 문장을 함께 읽어야 “분해한다”가 어느 깊이를 뜻하는지 알 수 있다.

HN 댓글에서는 이 한계가 실제 저장소에서 어떻게 드러나는지 여러 보고가 나왔다.
archargelod는 Nim 컴파일러 저장소를 넣었더니 CSS로 만들었다고
하고 언어 목록도 HTML, C, Python으로 나왔으며,
1,208줄짜리 `linenoise.c`가 너무 길다는 경고가 붙었다고 적었다.
그 파일은 한 가지 일만 하는 라이브러리라는 것이다.[^archargelod]
제작자 LinZaw는 이것이 모델이 지어낸 결과가 아니라고 답했다.
브라우저 버전은 고정 규칙을 쓰고 규칙이 아는 언어가 15개 안팎이라 Nim 파일을
건너뛰고 남은 문서와 C와 Python만 설명했으며, 450줄이 넘는 파일을 경고하는
규칙은 외부 라이브러리와 직접 쓴 코드를 구분하지 못한다고 했다.[^LinZaw-nim]
모르는 언어는 모른다고 말해야 하는데
추측했다는 점을 인정하고 고치고 있다고 했다.
buster도 자기 공개 저장소에서 CLI 앱의 `.html` 파일이 '화면에 보이는 것'으로
분류되고 없는 frontend와 server 구조가 만들어졌다고 보고했고,[^buster]
LinZaw는 브라우저 버전은 AI를 쓰지 않고 파일 이름과 폴더로 계층을 추측하며
근거 없는 계층은 보여 주지 않도록 고치겠다고 답했다.[^LinZaw-buster]
adammarples는 어떤 파일이 어떤 파일을 import하는지만
나올 뿐 파일이 하는 일은 알려 주지 않는다고 했고,[^adammarples] mrtesthah는
Objective-C 프로젝트에서 소스 파일이 모두 무시되었다고 적었다.[^mrtesthah]
사이트의 설명대로 이 동작은 AI 없이 규칙만 쓰는 브라우저 버전의 것이지만,
제작자도 이 점을 더 분명히 알렸어야 했다고 인정했다.[^LinZaw-intro]

### 로컬이라는 말의 범위

수업과 프로젝트가 컴퓨터에 머문다는 사이트 문구는 사용자의
질문이 AI 제공자에게 전송된다는 사실과 함께 읽어야 한다.
README는 이 점을 밝히지만 홈페이지의 문구만 읽으면 놓치기 쉽다.
비공개 프로젝트를 Mac 앱에서 다룰 때 코드 일부가 질문에 실려 제공자에게
가는지는 사이트와 README의 문구가 따로 구분하지 않는다.

## 인사이트

### 사실은 정적 분석이, 해설은 모델이 맡는다

Bento는 저장소를 분해할 때 구조 파악을 모델 없이 정적 분석으로 먼저 끝내고
모델에게는 그림 위의 설명만 맡긴다.
계층, 언어, 쓰인 도구 같은 사실이 결정적 코드에서 나오므로,
모델이 지어낼 수 있는 면적이 설명 문장으로 줄어든다.
AI가 만든 학습 자료의 신뢰 문제를 모델을 더 믿는 방식이
아니라 모델이 말할 수 있는 범위를 줄이는 방식으로 다루는 설계다.

### 구독을 실행 환경으로 빌려 쓰는 배포 모델

개발자는 추론 비용을 부담하지 않고
사용자가 이미 낸 요금제를 실행 환경으로 빌려 쓴다.
그래서 무료이고 계정도 필요 없는 앱이 가능하다.
대가는 공급자 명령줄 도구의 옵션과 동작 변화에 대한 의존이다.
Bento가 도구마다 어댑터를 두고, 옵션이 빠지면 실패하는 가짜 AI로
테스트하는 것은 이 의존이 구조적 위험임을 인정한 장치로 읽힌다.

### 앱이 제공하는 것과 프롬프트가 제공하는 것

HN에서는 이 앱이 주는 가치가 어디까지인지 묻는 댓글이 나왔다.
quibono는 원본 프롬프트를 묶어 배포하는 편이 더 쉽고 빠르며 좋다고 보았다.
그러면 자기가 쓰는 하네스(harness)와 모델에
그대로 붙일 수 있기 때문이다.[^quibono]
antiloper는 이것이 200단어짜리 `SKILL.md`일 수 있다고 적었다.[^antiloper]
cantalopes는 사용자가 직접 에이전트를 돌려 소스를 분석하기 어렵다는 점에
기대는 사업 구상인데 그 장벽이 날마다 낮아진다고 지적했다.[^cantalopes]

세 댓글은 수업 블록을 만드는
프롬프트와 그 위의 실행 환경, 시각화를 분리해서 본다.
Bento의 구조 문서가 설명하는 수업 형식과 모드는 프롬프트에 가깝고, 코드를
단계별로 돌리는 Worker와 저장소 그림은 프롬프트로 대신하기 어려운 부분이다.
앞의 것은 복사되기 쉽고 뒤의 것이 이 앱의 실제 몫이라는 구분이 가능하다.

---

[^api]: GitHub, [lhz56/bento](https://api.github.com/repos/lhz56/bento), 2026-12-08

[^readme]: GitHub, [lhz56/bento README.md](https://github.com/lhz56/bento/blob/main/README.md), 2026-12-08

[^arch]: GitHub, [How Bento works](https://github.com/lhz56/bento/blob/main/docs/ARCHITECTURE.md), 2026-12-08

[^compare]: Bento, [Bento vs DeepWiki, GitDiagram and Code Wiki](https://takeitapart.app/compare/), 2026-12-08

[^LinZaw-show]: <https://news.ycombinator.com/item?id=50701075>

[^archargelod]: <https://news.ycombinator.com/item?id=50797204>

[^LinZaw-nim]: <https://news.ycombinator.com/item?id=50797339>

[^buster]: <https://news.ycombinator.com/item?id=50796964>

[^LinZaw-buster]: <https://news.ycombinator.com/item?id=50797368>

[^adammarples]: <https://news.ycombinator.com/item?id=50797313>

[^mrtesthah]: <https://news.ycombinator.com/item?id=50802171>

[^LinZaw-intro]: <https://news.ycombinator.com/item?id=50797320>

[^flakiness]: <https://news.ycombinator.com/item?id=50798830>

[^mcotton]: <https://news.ycombinator.com/item?id=50797338>

[^donchuru]: <https://news.ycombinator.com/item?id=50796888>

[^quibono]: <https://news.ycombinator.com/item?id=50797327>

[^antiloper]: <https://news.ycombinator.com/item?id=50799003>

[^cantalopes]: <https://news.ycombinator.com/item?id=50797345>
