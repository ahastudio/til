# Declare: UI 전용 언어

<https://davidtemkin.github.io/declarelang/>

<https://github.com/davidtemkin/declarelang>

HN 토론: <https://news.ycombinator.com/item?id=50622854> (127점, 98개 댓글)

## 소개

Declare는 사용자 인터페이스를 위한 DSL이다.
제작자 David Temkin은 SQL이 데이터 질의를
위한 DSL인 것처럼 Declare는 UI를 위한 DSL이라고 소개한다.
Temkin은 OpenLaszlo를 만든 Laszlo Systems의 공동 창업자이며,
Declare를 OpenLaszlo의 직계 후손이지만
포트가 아니라 처음부터 다시 설계한 언어라고 설명한다.
정적 타입이고, 오늘의 웹에 맞춰 다시 만들었으며,
처음부터 LLM이 쓰는 것을 염두에 두고 형태를 잡았다는 것이다.

프로젝트 사이트(davidtemkin.github.io/declarelang)는 저장소의
homepage로 등록되어 있고, 사이트 자체가 Declare로 쓰인 앱이다.
사이트는 Declare를 “you and your AI”를 위한 UI 언어라고 부르고,
캘린더, 데스크톱, 트래커 같은 완결된 앱을 예시로 보여 준다.
저장소는 MIT 라이선스이고 언어는 JavaScript로 분류되며, 2026-07-08에 만들어졌다.
2026-12-07 기준 별 166개, 포크 14개, 열린 이슈 21개다.
최신 릴리스는 같은 날 나온 v0.7.2이고 바로 앞은 11월 19일의 v0.7.1이다.

전체 모델은 프로그램 하나로 보인다.

```declare
App [ width = 400, height = 140, fill = darkslategray, textColor = whitesmoke,

    count: number = 0,                               // reactive state

    onClick() { count = count + 1 },                 // click anywhere

    Text [ x = center, y = center,                   // stays centered as the window resizes
        text = { `Clicked ${count} times` }         // re-runs whenever count changes
        ]
    ]
```

README는 이 프로그램에 re-render, diffing,
dependency array, hook이 없다고 말한다.

## 언어 모델

### 두 종류의 괄호

문법은 두 괄호가 전부다.
`[ … ]`는 view tree로, 노드의 속성과 선언, 메서드, 자식이 들어간다.
`{ … }`는 TypeScript이며 값이나 핸들러 본문이 된다.
값 자리에 `{ }` 없이 적은 것은 한 번만 설정되는 literal이고,
`:`로 시작하는 경로는 바인딩된 데이터를 읽는 datapath다.
사이트의 언어 문서는 이 네 가지 값 형태를 표로 구분하고,
괄호 안에서는 Declare의 literal 어휘(`100%`, `navy`)가 사라진다고 적는다.
`width = { 100% }`는 문법 오류이고
`width = { parent.width - 40 }`처럼 계산해야 한다.

### constraint

`{ }` 안의 식은 constraint, 곧 런타임이 계속 참으로 유지하는 관계다.
값을 읽으면 그 값을 구독하게 되고, 값을 대입하면 그것을 읽는 모든 곳이 갱신된다.
사이트는 `setState`나 `setAttribute` 없이 대입이 갱신 모델의 전부라고 말한다.
의존성은 컴파일러가 뽑아내며, 따라갈 수 없는 것은 컴파일러가 거부한다고 한다.
언어 문서는 이것을 익숙한 반응형 시스템들과
가장 크게 갈라지는 지점이라고 부른다.

### 일곱 가지 차이

언어 문서는 React나 CSS와 다른 점 일곱 가지를 먼저 적는다.
`{ }`는 TypeScript뿐이다.
대입이 곧 갱신이다.
자식은 코드가 아니라 데이터에서 나오며,
`items.map(…)`이나 `cond && …`에 해당하는 것이 트리 안에 없고
datapath 위의 replication과 `visible`이 그 일을 한다.
CSS와 직접 다루는 DOM이 없고 스타일은 속성이며 쌓임 순서는 선언 순서다.
이벤트는 버블링하지 않는다.
아무것도 기다리지 않으며, 폴링 대신 준비 상태를 constraint로 건다.

### 렌더링과 실행

같은 트리가 DOM이나 canvas에 직접 그려진다.
README는 WebGPU를 워커에서 쓰는 경로와 네이티브 Mac 앱을 실험적 기능으로 든다.
컴파일러는 Node에서도 브라우저에서도 돌아서 빌드 단계가 없고,
`.declare` 파일의 URL이 곧 앱의 주소가 된다.
컴파일러가 빌드 시점에 프로그램을 부팅해 의미 있는 HTML로 직렬화하므로, 서버
사이드 렌더링이나 하이드레이션(hydration) 없이 크롤러가 같은 내용을 본다고 한다.
그래서 사이트를 GitHub Pages에서 돌린다는 설명이다.

## 도구

README와 사이트는 AI가 쓴 코드를 믿을 수 있게 하는 도구를 따로 묶어 소개한다.

| 도구             | 역할                                                                                                  |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| 컴파일러         | 모든 진단에 깨진 규칙과 고치는 방법이 붙는다                                                          |
| `declare-verify` | 구조, 이름 해석, 타입 검사, 부팅, 실제 입력 동작, 화면 기준선의 여섯 단계를 거치며 첫 문제에서 멈춘다 |
| Inspector        | 값 하나가 어떤 식에서 나왔고 무엇을 읽었는지, 지금 값이 무엇인지 보여 준다                            |
| `declare-help`   | 클래스나 오류 코드를 이름으로 물으면 답한다                                                           |
| skill            | 언어, 라이브러리, 관례, 작업 순서를 담은 설치형 에이전트 스킬                                         |

앞의 네 단계는 몇 초 안에 돌고, 뒤의 두 단계는
헤드리스 Chromium에서 실제 입력과 픽셀을 본다고 README는 적는다.
Inspector는 모든 페이지에서 단축키로 열리고 그 자체가 Declare 앱이다.

## 시작하기

저장소를 받아 의존성을 설치하고 개발 서버를 띄운다.

```bash
git clone https://github.com/davidtemkin/declarelang.git && cd declarelang
npm install
npm start
```

서버가 주소를 출력하며(기본 `http://127.0.0.1:8200/`),
`my-apps/hello.declare`에 프로그램을 쓰면 그 URL로 바로 실행된다.
미리 빌드된 상태로 배포되므로 첫 실행에 별도 빌드가 필요 없다.
에이전트에게는 `skill/SKILL.md`를 먼저 읽히라고 안내하며, README는
Declare가 학습 데이터에 없으니 React나 HTML에서 온 가정을 버리라고 말한다.

## 사이트가 내놓는 수치

사이트는 캘린더 앱이 570줄이고 주석이 따로 237줄이며
gzip 전송 크기가 179KB라고 소개한다.
데스크톱은 3549줄에 271KB, 트래커는 1543줄에 197KB이며
백만 개의 이슈를 검색하고 편집하는 예시다.
세 앱 모두 사람이 설계하고 지시했으며 코드는 AI가 썼다고 한다.

비교 실험도 하나 적혀 있다.
같은 지시서로 같은 에이전트가 티켓 구매 앱을 두 번 만들었는데,
Declare 앱은 1,279줄이고 React 앱은 2,666줄이었다.
Declare 앱은 처음 실행되는 빌드에서 숨겨진 검사 열한 개를 모두 통과했고
React 앱은 여섯 개를 통과했다.
제작 시간은 48분에서 24분으로,
빌드당 컴파일러 오류는 32개에서 6개로 줄었다고 한다.
사이트는 이 수치가 단일 실행이며 아직 벤치마크가 아니라고
스스로 밝히고, 모든 실행 기록이 저장소에 있다고 적는다.

## 비평

### 근거는 단일 실행의 비교다

React 대비 줄 수와 검사 통과 수는 한 번씩의 실행에서 나왔다.
사이트가 직접 벤치마크가 아니라고 밝히지만, 제작 시간 절반과 오류 수 감소는
언어를 개선하는 과정에서 같은 사람이 같은 지시서로 반복 평가하며 얻은 값이다.
언어가 그 평가에 맞춰 다듬어졌다면 이 지시서에서
유리한 것과 일반적으로 유리한 것은 구분되지 않는다.
React 쪽 구현이 얼마나 관용적인지, 줄 수가 포맷과 주석 규칙에
얼마나 좌우되는지도 수치만으로는 알 수 없다.

### 학습 데이터에 없다는 전제의 비용

사이트는 새 언어를 통째로 컨텍스트에 넣을 수 있다는 점을 강점으로 든다.
그 뒷면은 모델이 이 언어의 대규모 코퍼스를 본 적이 없다는 점이다.
컴파일러 진단이 고치는 방법을 알려 주어 이 간극을 메운다는 구상인데,
사이트가 인용하는 연구는 작은 언어를 컨텍스트로
주었을 때와 오류 설명이 복구를 개선했을 때의 결과다.
프로젝트가 커져 컨텍스트에 다 들어가지 않는 라이브러리나 외부 패키지가
끼어들 때 같은 이점이 유지되는지는 저장소의 예시 앱 범위 밖이다.

### 생태계와 이식성은 선언에 머문다

README는 모바일 런타임 같은 목표가 손이 닿는 거리에 있다고
쓰고, WebGPU와 네이티브 Mac 호스트를 실험적이라고 표시한다.
현재 주된 경로는 브라우저의 DOM과 canvas다.
`.declare`의 컴포넌트 라이브러리는 작은 표준 라이브러리 하나이며,
기존 npm 컴포넌트나 접근성 도구와의 접점은 TypeScript 블록 안으로 한정된다.
CSS와 DOM을 의도적으로 노출하지 않는 설계는 일관성을 주지만,
그 바깥의 기존 웹 자산을 재사용하는 길이 좁아진다.

### 사이트 문체에 대한 HN의 반응

HN 토론에서 가장 많이 나온 반응은 언어가 아니라 사이트의 글투였다.
abrookewood는 “Say what you mean. Exactly”나 코드 주석의 “One value,
v, and three things that follow it” 같은 문장이 LLM 문체라서
거슬린다고 적었다.[^abrookewood]
그 아래 댓글들은 문단마다 극적인 한 줄로
끝나는 이 구성을 두고 말을 보탰다.[^bensyverson]
mtford는 첫인상을 주는 마케팅 페이지와 핵심 문서는 사람이 써야 한다며
AI 냄새를 감지하자마자 눈이 흐려졌다고 썼고,[^mtford]
skybrian도 사이트에 마케팅식 글이 많아 더 읽고 싶지 않다고 했다.[^skybrian]
저자 davidtemkin은 같은 스레드에서 홍보성 문장과 일부 AI 문체가 있다는 지적을
받아들이면서, 얇은 React 래퍼가 아니라 디자인 표현력과 자체 호스팅 컴포넌트
라이브러리, 접근성, DOM 없이 실행되는 경로가 있다고 답했다.[^davidtemkin]
언어의 장점을 설명하는 글이 AI가 쓴 글로 읽히면 독자가
내용을 보기 전에 떠난다는 점은, 이 프로젝트가 AI와 함께 쓰는
언어를 내세우는 만큼 사이트 자체가 겪는 문제이기도 하다.

### 선언형 UI의 선례에 대한 이의

etchalon은 선언형 UI가 여러 번 시도되었지만 독창적인 UI를 내지 못하고
새로운 문제에 이상한 우회를 요구했다며 XAML을 예로 들었다.[^etchalon]
mapcars는 새 문법에 LLM 학습 데이터가 없고,
선언형을 표방하면서도 `onClick() { v = (v + 20) % 100 }` 같은
명령형 핸들러가 필요하다는 점을 짚었다.[^mapcars]
이 대목은 사이트가 말하는 constraint와 대입 모델의 경계에서 나온 질문이다.
saidinesh5는 예제를 Qt/QML로 쓴 것과 나란히 놓고,
QML이 UI 기술에서 가장 마음에 든 지점이었다고 적었다.[^saidinesh5]
mllev15는 이것을 REBOL의 웹 버전이라고 불렀다.[^mllev15]
DeathArrow는 HTML이 이미 UI를 위한 DSL이 아니냐고 물었다.[^DeathArrow]
cryptos는 아이디어는 마음에 들지만
Vue.js나 Compose 같은 실제 UI 프레임워크보다 단순해 보이지 않으며,
실제 프레임워크가 AI에게도 더 낫다고 짐작한다고 썼다.[^cryptos]
silok은 Google의 A2UI Express와
OpenUI의 언어 규격과 매우 닮았다고 짚었다.[^silok]

## 인사이트

### 신뢰는 코드가 아니라 언어가 맡는다

README의 핵심 논거는 코드 작성 비용이 거의
0이 되었지만 신뢰 비용은 그대로라는 것이다.
사람이 읽는 코드가 줄어들면 매번 존재하는 검토자는 컴파일러와 도구뿐이므로,
언어가 규칙을 더 많이 알수록 AI가 낸 코드를 거를 수 있는 범위가 넓어진다.
이 논리를 따르면 새 언어를 평가하는 기준은 표현력만이
아니라 컴파일러가 얼마나 많은 오류를 이름 붙여 거부하느냐가 된다.

### 진단 메시지의 독자가 바뀌었다

사이트는 모든 오류가 고치는 방법을 이름으로 말하는 이유를,
메시지를 읽는 쪽이 이제 다음 행동을 정하는 모델이기 때문이라고 설명한다.
컴파일러 오류를 사람의 눈으로 최적화하던 관행과 다르게,
기계가 바로 적용할 수 있는 재작성 지시가 진단의 주된 내용이 된다.
이런 진단은 사람에게도 유용하므로, AI 친화적인 설계가 사람의
가독성과 충돌하지 않는다는 저자의 주장이 가장 쉽게 검증되는 부분이다.

### OpenLaszlo의 재등장이 보여 주는 것

OpenLaszlo는 2002년에 선언형 UI 언어를 내놓은 프로젝트다.
Temkin은 원래 컴파일러를 LLM에게 넘겨 현대적 포트를 받았고,
그 경험이 새 언어를 만드는 계기가 되었다고 적는다.
LLM이 옛 컴파일러를 몇 주 만에 옮기고 언어 설계의 평가자가 되는
방식은 언어가 해마다가 아니라 몇 주 단위로 바뀔 수 있음을 시사한다.
다만 이 속도가 언어의 안정성과 어떻게 양립하는지는 앞으로 드러날 문제다.

---

[^abrookewood]: <https://news.ycombinator.com/item?id=50624469>

[^bensyverson]: <https://news.ycombinator.com/item?id=50627829>

[^davidtemkin]: <https://news.ycombinator.com/item?id=50632469>

[^etchalon]: <https://news.ycombinator.com/item?id=50624692>

[^mapcars]: <https://news.ycombinator.com/item?id=50628957>

[^saidinesh5]: <https://news.ycombinator.com/item?id=50624498>

[^mllev15]: <https://news.ycombinator.com/item?id=50624573>

[^mtford]: <https://news.ycombinator.com/item?id=50624171>

[^skybrian]: <https://news.ycombinator.com/item?id=50623917>

[^DeathArrow]: <https://news.ycombinator.com/item?id=50624425>

[^cryptos]: <https://news.ycombinator.com/item?id=50625166>

[^silok]: <https://news.ycombinator.com/item?id=50625568>
