# CSS Wrapped 2026

원문: [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/)

## 요약

Chrome 팀이 한 해 동안 Chrome에 들어간 웹 UI 기능을 모아 놓은 연말 페이지다.
CSS 컴포넌트와 애니메이션, HTML을 스트리밍하고 렌더링하는
새 방식까지 더 풍부하고 빠르며 접근성 좋은 경험을 만들 수 있다고 소개한다.
기능은 다섯 묶음, 33개이며 각 항목에 라이브 데모,
CodePen, 참고 자료 링크가 붙는다.

| 묶음                    | 기능 수 | 성격                                                  |
| ----------------------- | ------- | ----------------------------------------------------- |
| 기초 UI 컴포넌트        | 2       | 양식 컨트롤을 포함한 상호작용과 레이어 UI의 구성 요소 |
| 동적 상호작용           | 11      | 호출자, 전환, 스크롤 기반 효과를 선언적으로           |
| 레이아웃과 타이포그래피 | 11      | 텍스트 렌더링과 레이아웃, 반응형 제어                 |
| CSS 생산성              | 6       | CSS의 표현력과 성능                                   |
| 진화하는 차세대 API     | 3       | 웹사이트를 만들고 전달하는 방식의 변화                |

### 기초 UI 컴포넌트

`focusgroup` 속성은 도구 모음, 탭 목록, 메뉴 같은 복합 위젯의
“roving tabindex” 패턴을 JavaScript 없이 선언적으로 구현한다.
컨테이너에 `toolbar`, `tablist`, `radiogroup`, `listbox`, `menu`, `menubar` 중
하나와 `inline`, `block`, `wrap`, `nowrap`, `nomemory` 같은 수정어를 붙이면,
브라우저가 자손의 포커스 가능한 요소를 그룹당 하나의 Tab 정지점으로 묶고
화살표 키 이동과 마지막 포커스 복원, 최소한의 ARIA 역할 추론을 맡는다.
지원하지 않는 브라우저에서는 버튼에 Tab으로 닿을 수는 있으나 화살표 이동과 단일
Tab 정지점, 추론된 역할이 사라지므로 `'focusGroup' in HTMLElement.prototype`으로
감지해 JavaScript 대체 코드를 쓰라고 안내하며 폴리필도 있다고 한다.

Customizable Select Listbox는 `appearance: base-select`로 꾸미는
`<select>`를 `multiple`이나 `size` 2 이상의 리스트박스 모드까지 넓힌다.
리스트박스는 트리거 버튼이나 떠 있는 팝업이 없어 `::picker(select)`,
`::picker-icon`, `<selectedcontent>` 없이 더 간단히 꾸밀 수 있다.

### 동적 상호작용

| 기능                             | 설명                                                                                                                                                             | 버전       |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| overscroll-behavior 확대         | 오버플로가 없는 스크롤 컨테이너에서도 스크롤 체인을 막는다. 모달 `<dialog>`가 열린 동안 배경 스크롤을 루트에 `overflow: hidden` 없이 막는 오랜 문제를 푼다       | Chrome 144 |
| Scroll-Triggered Animations      | 스크롤 범위에 들어오고 나갈 때 시간 기반 애니메이션을 시작하고 멈춘다. `timeline-trigger`와 `animation-trigger`를 쓰며 이 용도의 IntersectionObserver를 대체한다 | 표기 없음  |
| `@scroll-state` scrolled         | 최근 스크롤 방향으로 하위 요소를 꾸민다. 아래로 스크롤하면 헤더를 숨기는 “Hidey Bar” 패턴을 만든다                                                               | Chrome 144 |
| 요소 범위 View Transitions       | 어느 HTML 요소에서나 `startViewTransition()`을 호출해 그 하위 트리에 한정된 전환을 동시에, 중첩해 돌린다                                                         | Chrome 147 |
| CSSPseudoElement 객체            | JavaScript에서 의사 요소에 접근한다                                                                                                                              | Chrome 147 |
| 이름 붙은 타임라인 범위 `scroll` | 뷰 진행 타임라인이 정의된 스크롤 컨테이너 전체 범위를 겨냥한다                                                                                                   | Chrome 147 |
| `scroll-axis-lock`               | 스크롤 제스처를 한 축에 고정할지 정한다                                                                                                                          | Chrome 153 |
| `scroll-marker-group` 모드       | 스크롤 마커가 링크처럼 동작할지 탭처럼 동작할지 정한다                                                                                                           | Chrome 154 |
| `:navigation-source`             | 내비게이션을 시작한 요소를 고른다                                                                                                                                | Chrome 156 |
| 미디어 요소 상태 의사 클래스     | `<audio>`와 `<video>`를 재생 상태로 고른다                                                                                                                       | Chrome 158 |
| 단일 축 스크롤 컨테이너          | 한 축만 스크롤하는 컨테이너를 허용하고 `position: sticky`도 바로잡는다                                                                                           | Chrome 156 |

요소 범위 View Transitions는 문서 전체에 걸친 기존
`document.startViewTransition()`이 한 번에 하나만 돌고,
페이지 전체의 상호작용을 멈추며, 조상의 오버플로 잘라내기를 깨고
팝오버 같은 최상위 레이어 요소를 가린다는 한계를 해결한다고 설명한다.

### 레이아웃과 타이포그래피

| 기능                       | 설명                                                        | 버전       |
| -------------------------- | ----------------------------------------------------------- | ---------- |
| 변형이 있는 앵커 위치 지정 | 변형된 요소까지 논리적 연결을 유지한다                      | Chrome 144 |
| 다단 열 줄바꿈             | 열을 블록 방향의 새 행으로 감싼다                           | Chrome 145 |
| `<meta name="text-scale">` | 운영체제의 글꼴 크기 설정을 웹에서도 존중한다               | Chrome 146 |
| `border-shape`             | 요소 테두리의 모양을 다시 정의한다                          | 표기 없음  |
| `contrast-color`           | 배경에 맞는 가장 읽기 쉬운 대비색을 자동으로 고른다         | Chrome 147 |
| Gap Decorations            | Grid, Flexbox, 다단의 간격을 꾸민다                         | Chrome 149 |
| `text-fit`                 | 글줄이 컨테이너 폭에 딱 맞도록 글꼴 크기를 조정한다         | Chrome 150 |
| `flex-wrap: balance`       | 줄바꿈된 flex 항목을 줄마다 고르게 나눠 외톨이를 막는다     | Chrome 150 |
| 색상 `alpha()` 함수        | 원 색의 채널을 다시 쓰지 않고 투명도만 바꾼다               | Chrome 152 |
| 반응형 크기 iframe         | 높이가 달라지는 댓글 위젯이나 소셜 임베드를 매끄럽게 넣는다 | 표기 없음  |
| `margin-trim`              | 자식 여백을 컨테이너 가장자리에서 잘라낸다                  | Chrome 155 |

### CSS 생산성

`at-rule()`과 `named-feature()`는 `@function` 같은
at-rule이나 감지하기 어려운 기능의 지원 여부를 더 잘 판별한다.
이미지 값을 받는 `light-dark()`, 애니메이션과 전환 이벤트에서 `Animation` 객체를
돌려주는 `AnimationEvent.animation`, `<input>`과 `<textarea>`에 사용자 지정
하이라이트를 더하는 `OpaqueRange`, 전역이나 요소별로 키를 줄 수 있는 `random()`,
캐스케이드를 이전 규칙으로 되돌리는 `revert-rule`이 이어진다.

### 진화하는 차세대 API

| 기능                           | 설명                                                                         |
| ------------------------------ | ---------------------------------------------------------------------------- |
| 순서 무관 스트리밍             | `<template for>`로 JavaScript 없이 HTML을 덧댄다                             |
| 새 HTML 삽입과 스트리밍 메서드 | 새니타이징, 스크립트, 스트리밍을 지원하며 HTML을 동적으로 주입한다           |
| HTML-in-Canvas                 | 살아 있는 DOM 하위 트리를 2D, WebGL, WebGPU 캔버스에 직접 그린다(Chrome 157) |

## 분석

### 흐름은 JavaScript가 맡던 패턴의 선언적 이전이다

`focusgroup`, 스크롤 트리거 애니메이션,
`@scroll-state`, 순서 무관 스트리밍 모두 오랫동안 스크립트와
IntersectionObserver로 짜던 패턴을 속성과 CSS 규칙으로 옮긴다.
브라우저가 접근성 역할과 포커스 복원 같은 세부를 맡으면
개발자가 틀리기 쉬운 부분이 줄어든다는 점이 각 항목 설명의 공통 근거다.

### 지원 여부 감지와 대체 경로가 항목마다 따라붙는다

`focusgroup`은 기능 감지와 폴리필, Customizable Select Listbox는
JavaScript 조건 분기, 요소 범위 View Transitions는
`'startViewTransition' in Element.prototype` 검사를 안내한다.
기능이 Chrome 144에서 158까지 여러 버전에 흩어져 있어,
다른 엔진에서의 지원은 개별로 따져야 한다.

## 비평

### Chrome에 들어간 기능의 목록이라는 성격을 가진다

페이지는 올해 Chrome에 나온 기능을 고른 것이며
다른 브라우저의 지원 현황은 항목마다 링크된 MDN과 명세에서 확인하는 구성이다.
Chrome 팀이 소개하는 페이지여서
표준화 과정의 논쟁이나 다른 엔진의 입장은 다루지 않는다.

### 일부 항목의 버전 표기가 없다

`border-shape`, 반응형 크기 iframe, 스크롤 트리거 애니메이션 등은 출시 버전이
본문에 적혀 있지 않아 어느 시점부터 쓸 수 있는지 한눈에 알 수 없다.
Scroll-Triggered Animations는 Scroll-Driven Animations가
2026년 기준선에 올랐다는 문장과 나란히 설명된다.

## 인사이트

### 접근성과 사용자 설정이 CSS와 HTML의 기본 기능이 되어 간다

`focusgroup`의 역할 추론, `<meta name="text-scale">`의 운영체제 글꼴 크기 존중,
`contrast-color`의 자동 대비색은 모두 개발자가
일일이 맞추던 접근성 작업을 플랫폼이 맡는 사례다.
개발자의 관심이 구현 세부에서 어느 기능을 쓸지 고르는 일로 옮겨 가는 흐름이다.

### 스트리밍과 캔버스 통합이 웹 렌더링의 경계를 넓힌다

`<template for>`로 순서와 무관하게 HTML을 덧대는 스트리밍과,
살아 있는 DOM을 캔버스에 그리는 HTML-in-Canvas는 서버 렌더링과
그래픽 영역에서 스크립트의 역할을 줄이는 방향을 가리킨다.
