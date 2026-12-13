# Evangelion UI

<https://www.ff.bio/ui/evangelion>

HN 토론: <https://news.ycombinator.com/item?id=50842081> (846점, 149개 댓글)

GN 토론: <https://news.hada.io/topic?id=38775>

## 목차

- [소개](#소개)
  - [구성](#구성)
  - [설치와 테마](#설치와-테마)
  - [움직임과 소리의 규칙](#움직임과-소리의-규칙)
  - [만든 사람과 라이선스](#만든-사람과-라이선스)
- [분석](#분석)
  - [복제한 것은 화면이 아니라 어휘다](#복제한-것은-화면이-아니라-어휘다)
  - [접근성은 규칙으로 정해져 있다](#접근성은-규칙으로-정해져-있다)
  - [행동은 빌려 오고 겉모습만 만든다](#행동은-빌려-오고-겉모습만-만든다)
  - [복사해 소유하는 배포](#복사해-소유하는-배포)
- [비평](#비평)
  - [접근성 주장에는 수치가 없다](#접근성-주장에는-수치가-없다)
  - [라이선스는 있다고 하지만 받은 소스에는 없다](#라이선스는-있다고-하지만-받은-소스에는-없다)
  - [AI가 만들었다는 의심은 판단 기준이 되지 못한다](#ai가-만들었다는-의심은-판단-기준이-되지-못한다)
  - [원작과 닮은 정도는 의도적으로 낮췄다](#원작과-닮은-정도는-의도적으로-낮췄다)
  - [쓸 곳이 좁다](#쓸-곳이-좁다)
- [인사이트](#인사이트)
  - [허구의 화면은 이야기를 위한 것이었다](#허구의-화면은-이야기를-위한-것이었다)
  - [남는 것은 코드가 아니라 규칙이다](#남는-것은-코드가-아니라-규칙이다)
  - [장식이 정보가 되는 조건](#장식이-정보가-되는-조건)

## 소개

Evangelion UI는 1990년대 애니메이션 「신세기 에반게리온」의
지휘소 화면에서 영감을 받은 React 컴포넌트 모음이다.
제작자는 이를 알람과 텔레메트리와 관제실을 위한 접근 가능한
컴포넌트 41개로 소개하고, 세 가지 테마를 제공하며, 복사해서
가져다 고쳐 쓰는 MIT 라이선스 프로젝트라고 설명한다.
사이트의 제목 「新世紀部品体系」는
작품명 「新世紀エヴァンゲリオン」을 비튼 말로 읽힌다.

첫 화면 자체가 시연이다.
가상의 기체 「UNIT KESTREL-04」의 전술 판이 열려 있고, 싱크로율 73.4%,
플러그 깊이, 독성 67%와 LCL 99.98%, 시냅스 커넥터 62/95 같은 수치가 카운트다운과
위험 단계 표시, 파형, 부위별 온도 표, 출격 전 확인 목록과 함께 놓여 있다.
수치는 모두 시연용 샘플이다.

### 구성

제작자는 컴포넌트를 41개의 개별 항목과 하나의 블록(Sync Block)으로 나눠 놓았다.
기능으로 묶어 보면 다음과 같다.

| 묶음          | 컴포넌트                                                                                                 |
| ------------- | -------------------------------------------------------------------------------------------------------- |
| 경보와 긴급   | Alert, Alert Dialog, Alert Flash, Emergency, Emergency Hex, Countdown, Toast                             |
| 계측과 시각화 | Area Chart, Bar Chart, Line Chart, Meter, Level Bars, Waveform, Scope, Phase Plot, Offset Strips         |
| 상태 표시     | Badge, Stat Tile, Status Plate, Progress, Hex Field, Connectors, Logic Flow, System Map                  |
| 입력과 선택   | Button, Checkbox, Input & Textarea, Radio Group, Segmented Control, Select, Slider, Switch, Toggle Group |
| 구조와 안내   | Accordion, Card, Collapsible, Dialog, Popover, Tabs, Table, Tooltip                                      |

이 묶음은 사이트의 분류가 아니라 이름을 보고 정리한 것이다.
Sync Block은 여섯 채널의 위상 차이와 동기율, 최대 편차,
이탈한 채널 수를 한 화면에 보여 주는 감시 판이다.

### 설치와 테마

사이트는 shadcn CLI로 설치하라고 안내한다.
컴포넌트 하나만 받을 수도 있고 전체를 받을 수도 있다.[^eva-install]

```bash
pnpm dlx shadcn@latest add https://www.ff.bio/r/eva-progress.json   # 컴포넌트 하나
pnpm dlx shadcn@latest add https://www.ff.bio/r/eva-all.json        # 컴포넌트와 블록 전체
pnpm dlx shadcn@latest add https://www.ff.bio/r/eva-post.json       # 선택 후처리 레이어
```

`components.json`에 `@eva` 별칭을 넣으면
`add @eva/hex-field`처럼 쓸 수 있다.[^eva-install]
컴포넌트는 React 19와 일반 CSS로 만들어졌다.
테마는 `EvaShell`의 `theme` 속성으로 고르고, 셸이 `data-theme`와
`data-fui`와 `data-halation` 속성을 설정한다.[^eva-install]

| 테마     | 성격                                                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Original | 1995년 방송 화면을 본뜬 모양. 호박색 값, 주홍색 경보, 박하색 정상 표시를 어두운 바탕에 올리고 헐레이션(halation) 발광을 준다 |
| Modern   | Geist 글꼴과 아주 어두운 아연 바탕, 각진 카드, 대문자 라벨. 값은 노란 금색, 경보는 빨강, 보조 계열은 흐린 파랑               |
| Mono     | Modern에서 색을 뺀 형태. 색조 없는 회색만 쓰고 헐레이션이 없으며 경보는 흰색으로 나온다                                      |

테마는 마크업과 도형을 바꾸지 않고 색과 글꼴과 마감만 바꾼다.[^eva-intro]
색은 `--eu-bg`, `--eu-accent`, `--eu-alert` 같은 CSS 사용자 정의 속성으로
정의되어 있어 새 테마는 속성 묶음을 하나 더 얹는 방식으로 만든다.[^eva-theming]
Modern과 Mono에는 선택 사항인 WebGPU 후처리 레이어가 있다.
블룸(bloom)과 필름 그레인(film grain)과 비네팅을 더하고,
페이지에서 `P` 키로 켜고 끈다.
Original은 이 레이어를 쓰지 않는다.[^eva-theming]
레이어를 쓰려면 `next.config.ts`에 WGSL 로더를 따로 설정해야 한다.[^eva-install]

### 움직임과 소리의 규칙

사이트는 움직임에 대해 숫자로 된 규칙을 문서화해 두었다.[^eva-motion]

| 항목        | 규칙                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------------- |
| 점멸        | 모든 깜빡임은 500ms 박자(`--eu-beat`) 하나에 맞추고, 함께 뜬 경보는 같은 시계를 쓴다              |
| 깜빡임 상한 | 초당 3번을 넘기지 않는다. Alert Flash는 `ALERT_FLASH_MAX_RATE`로 3Hz를 강제한다                   |
| 이징        | 입력에 반응하는 움직임은 `cubic-bezier(0.23, 1, 0.32, 1)`로 100~200ms                             |
| 누름        | 컨트롤은 0.97배, 줄과 넓은 트리거는 0.99배로 줄어든다                                             |
| 호버        | `(hover: hover) and (pointer: fine)`에서만 적용해 터치 기기에 호버가 남지 않게 한다               |
| 움직임 줄임 | 모든 애니메이션에 `prefers-reduced-motion: reduce` 분기가 있고, 색 전환은 남겨 상태가 보이게 한다 |

소리는 기본으로 꺼져 있다.
Web Audio API로 합성하므로 오디오 파일이 없고, `setSfxEnabled(true)`로 켠다.
소리는 모두 200ms 안쪽의 작은 소리이며 종류는 클릭,
선택, 확인, 경보, 상태 전환 다섯 가지다.[^eva-motion]

### 만든 사람과 라이선스

사이트는 만든 사람을 이름으로 밝히지 않는다.
첫 화면에는 Twitter 계정 @spaces_sc로 가는 링크가 있고,
설치 안내 페이지도 저자나 소스 저장소를 적지 않는다.[^eva-install]
라이선스는 첫 화면과 설치 안내에서 MIT라고 적혀 있다.[^eva-install]
MrMorden은 받은 컴포넌트에 라이선스 정보가 없었다고
했고,[^mrmorden] hadlock은 라이선스 파일이 없는 것 같다고
적었으며,[^hadlock] BowBun은 GitHub 저장소를 달라고 했다.[^bowbun]

## 분석

### 복제한 것은 화면이 아니라 어휘다

컴포넌트 이름은 작품과 무관하다.
Alert, Countdown, Status Plate, Phase Plot, Offset Strips처럼 기능을
설명하는 말이고, 에반게리온의 용어는 시연 화면의 문구와 수치에만 나온다.
LCL, A.T. 필드, GeoFront의 격벽, 제약 해제 볼트,
세 층의 합의 판 (THALAMUS, CORTEX, MEDULLA)이 그 예다.
따라서 이 라이브러리를 가져다 쓰는 사람이 얻는 것은
작품의 화면이 아니라 작품이 쓴 화면의 문법이다.
촘촘한 수치 판, 단계가 있는 경보, 카운트다운, 육각형 무늬,
이중 이상으로 겹친 확인 같은 문법을 컴포넌트로 바꿔 놓은 것이다.
작품의 문구는 쓰는 사람이 자기 도메인의 말로 갈아 끼워야 하는 소품에 가깝다.

### 접근성은 규칙으로 정해져 있다

장식 위주로 보이는 프로젝트가 접근성을 앞세운다는 점이 눈에 띈다.
깜빡임은 초당 3번을 넘기지 않고,
움직임 줄이기 설정을 따르고, 호버는 포인터 기기에만 쓴다.
초당 3번이라는 숫자는 WCAG 성공 기준 2.3.1의 문구와 같다.
이 기준은 웹 페이지에 어떤 것도 1초 안에 3번을 넘겨 번쩍이지 않아야 한다고
하고, 광과민성 발작을 일으킬 수 있는 사용자를 보호하려는 규칙이다.[^wcag]
경보를 번쩍이는 화면이 핵심 어휘인 라이브러리가 이 선을 컴포넌트 안에
상수로 넣어 두었다는 것은, 쓰는 사람이 실수로 어기기 어렵게 만든 설계다.
Mono 테마의 설명도 같은 태도를 보인다.
색을 뺀 테마에서는 경보가 흰색으로 나오므로 상태가 모양과 글자로도
전달되어야 한다고 사이트가 직접 적어 두었다.[^eva-theming]

### 행동은 빌려 오고 겉모습만 만든다

레지스트리의 컴포넌트는 `@ui-sdk/react`와
`@ui-sdk/core`에 의존한다.[^eva-registry]
소개 페이지는 포커스와 키보드 조작과 ARIA 역할과 상태를 이 구성품이 맡고,
Evangelion UI는 마크업과 CSS와 그리기만 더한다고 설명한다.[^eva-intro]
UI SDK는 사이트가 에이전트가 다음 세대 인터페이스를 만들고
다루기 위한 행동(behavior)의 라이브러리라고 소개하는 프로젝트이고,[^ui-sdk]
npm 정보에서는 저장소가 `vercel-labs/ui`이고 라이선스가 Apache-2.0이며
2026년 11월 12일에 처음 올라와 12월 10일에 0.1.0-beta.25가 나왔다.[^ui-sdk-npm]
이 구조는 분업으로 깔끔하다.
접근성에 가장 손이 많이 가는 키보드와 포커스 로직은
이미 검증된 쪽에 두고, 이 프로젝트는 시각 표현에 집중한다.
대신 접근성이 이 프로젝트의 규칙이 아니라 베타 단계 의존성의 품질에 달려 있다.

### 복사해 소유하는 배포

shadcn 방식은 패키지를 설치하지 않고 소스를 내 프로젝트로 복사한다.
소개 페이지의 말로는 소스를 복사하므로 소유권이 내게 있다.[^eva-intro]
고쳐 쓰기에는 가장 자유로운 방식이다.
반면 원본이 개선되어도 내 사본에는 흘러들지 않고,
원본 저장소가 없으면 변경 이력을 볼 곳도 줄어든다.
HN에서 BowBun은 설치 안내에 도달하기 어렵고 소스가 거대한 JSON이라며 GitHub
링크를 달라고 했고,[^bowbun] tiborsaas는 shadcn 방식이 기존 프로젝트에는 시작할
수 없는 조건이라서 CSS와 DOM 명세를 배포하는 편이 낫겠다고 썼다.[^tiborsaas]
TheCapeGreek은 이런 키트가 왜 항상 React뿐이냐고 물었고,
rpastuszak은 LLM이 JSX에 능숙해서 생긴 현상이며 웹 표준 위주 페이지도
LLM과 쉽게 쓸 수 있다고 답했다.[^thecapegreek][^rpastuszak]

## 비평

### 접근성 주장에는 수치가 없다

사이트는 컴포넌트가 접근 가능하다고
소개하지만 테마 페이지는 색 대비 값을 하나도 적지 않는다.
접근성 안내의 전부는 Mono 테마에서 상태를 모양과 글자로도 전하라는 권고와,
`--eu-alert`를 쓰는 모든 곳에서 경보 색을 확인하라는 말이다.[^eva-theming]
어두운 바탕 위의 호박색과 주홍색과 박하색은 이 장르의 매력이지만
대비가 모자라기 쉬운 조합이다.
깜빡임 상한과 움직임 줄이기는 규칙이어서 검증할 수 있는 반면,
색 대비는 수치가 없고, 화면 읽기 프로그램에서의 동작은 자동 갱신 값을
정중하게 알린다는 원칙만 있을 뿐 시험 결과가 없다.
접근 가능하다는 말을 받아들이려면 대비 측정과 도구 시험의 결과가 필요하다.

### 라이선스는 있다고 하지만 받은 소스에는 없다

설치 안내에는 MIT 라이선스라는 문구가 있다.
그런데 레지스트리의 전체 묶음(`eva-all`)과 컴포넌트 항목(`eva-progress`)이
내려 주는 JSON에는 라이선스 필드가 없고,[^eva-registry][^eva-registry-all]
HN에서 MrMorden은 설치한 컴포넌트에도 라이선스 정보가 없었다고 했다.[^mrmorden]
Natsu는 첫 화면에 MIT가 적혀 있다고 반박했고 phoghed는 설치 페이지 하단에서
라이선스를 곧바로 찾았다고 했다.[^natsu][^phoghed]
두 말은 모순되지 않는다.
사이트에는 적혀 있고, 복사된 소스 안에는 없다는 것이다.
복사해 소유하는 방식에서 소스에 라이선스가 따라오지 않으면
몇 달 뒤 프로젝트를 열어 본 사람은 이 코드의 조건을 알 수 없다.
라이선스 파일을 배포 내용에 넣는 것이 가장 간단한 해결이다.

### AI가 만들었다는 의심은 판단 기준이 되지 못한다

HN 댓글의 큰 갈래는 이 프로젝트가 AI의 산물이라는 의심이었다.
MrMorden은 전부 「Claudespeak」라서 라이선스도 저장소도 없고 쓰기 어렵다고
했고,[^mrmorden] micromacrofoot은 모두 대문자인 소제목, 제목마다 따로
둔 헤딩 블록, 지나치게 균일한 여백을 LLM의 흔적으로 꼽았다.[^micromacrofoot]
cautiouscat도 같은 인상을 적었고,[^cautiouscat] andai는 크기가
들쑥날쑥하게 뛰는 점을 지적하며 「LLM UI smells」 목록을 소개했다.[^andai]
Computer0은 테마를 얹어도 AI가 선호하는 글꼴이 보인다고 했다.[^computer0]

이에 colordrops는 코드베이스를 AI 사용 여부로 기각하지 말고
무엇이 문제인지 구체적으로 말하라고 반박했다.[^colordrops]
사이트는 제작 방식을 밝히지 않으므로 의심은 추정이다.
더 중요한 것은 의심이 맞더라도 판단 기준이 되지 못한다는 점이다.
라이선스 누락, 저장소 부재, 대비 수치 부재, 글꼴 선택은 만든 방식과
무관하게 확인할 수 있는 항목이고, 이것들이 쓸지 말지를 정한다.
JumpCrisscross는 저자가 프롬프트와 화면 캡처를 공개하는 편이 낫다고
했고, 자기라면 AI에게 이 페이지를 보여 주고
비슷한 것을 만들게 하겠다고 썼다.[^jumpcrisscross]
이 말은 뒤의 인사이트에서 다시 다룬다.

### 원작과 닮은 정도는 의도적으로 낮췄다

somesortofthing은 원작의 블룸이 없어서 어색해 보인다고
했고,[^somesortofthing] micromacrofoot은 지나치게 현대적이고
일관되다고 했으며,[^micromacrofoot] pndy는 작품에서 드물게 비친 화면을
그대로 따라 한 것이 아니라 「강하게 영감을 받은」 수준이라고 했다.[^pndy]
이 불만은 설계와 어긋나지 않는다.
사이트의 Original 테마는 헐레이션으로 번짐을 흉내 내지만
WebGPU 블룸은 Modern과 Mono에만 쓰고, 블룸은 선택 설치다.[^eva-theming]
접근성 규칙, 움직임의 박자, 일관된 박스 모델은 모두 원작에 없던 제약이다.
원작의 충실한 재현과 쓸 수 있는 라이브러리 사이에서 제작자는 후자를 택했다.
충실도를 기대하고 온 사람에게는 실망이고,
제품에 가져다 쓰려는 사람에게는 이득이다.

### 쓸 곳이 좁다

allenu는 원작이 의도한 듯 보기에 스트레스가 큰 화면이라고 했고,[^allenu]
saltysugar는 애니메이션에서는 멋져도 눈이 아프고, 대시보드는
엔지니어 한 명이 아니라 대부분의 사람이 이해해야 한다고 했다.[^saltysugar]
ssernikk는 위성 지상국 소프트웨어의 프런트엔드에 쓰겠다면서도
노이즈가 너무 많아서 평소 운영이 아니라 시연용이라고 선을 그었다.[^ssernikk]
댓글에 나온 용도는 스마트홈 화면, 자동차 대시보드,
미디어 서버, NAS 관리 화면처럼 개인 프로젝트와 시연이
대부분이다.[^postepowanieadm][^plunderbunny][^dbg31415][^acherion]
정보 밀도가 높고 경보가 많은 화면이 실제 관제에서 도움이 되는지는 별개의
문제이고, 첫 화면과 소개 페이지에는 그것을 검증했다는 근거가 나오지 않는다.

## 인사이트

### 허구의 화면은 이야기를 위한 것이었다

HN에서 totetsu는 이런 화면이 인간의 인지와 심리를 시각적 은유로 표현했다고
썼고, 3RTB297은 이런 UI가 우리의 집단 상상 속에 강하게 남는 까닭이 UI가
아니라 이야기를 하려고 설계되었기 때문이라고 이었다.[^totetsu][^3rtb297]
이 관점에서 Evangelion UI는
이야기를 위한 장치를 기능 컴포넌트로 번역한 작업이다.
번역에서 살아남는 것은 단계가 있는 경보, 한눈에 읽는 계측, 중요한 순간의
카운트다운 같은 정보 구조이고, 사라지는 것은 화면이 담던 긴장과 서사다.
관제 화면이 아닌 곳에 쓰면 컴포넌트는 남지만 이야기는 남지 않는다.
이 프로젝트의 가치는 이야기 없이도 읽히는 문법이 어디까지인지 시험해 본 데 있다.

### 남는 것은 코드가 아니라 규칙이다

JumpCrisscross는 누가 만든 코드를 읽기보다 AI에게 페이지를 보여 주고
같은 느낌을 새로 만들게 하겠다고 했다.[^jumpcrisscross]
이 접근이 일반화된다면 라이브러리의 소스는 곧바로 대체할 수 있는 부분이고,
대체하기 어려운 것은 문서화된 규칙이다.
500ms 박자 하나에 모든 점멸을 묶는 것, 3Hz 상한, 입력에 반응하는 움직임만 이징을
쓰고 큰 연출은 박자를 따르는 구분, 누르면 0.97배라는 수치가 그런 규칙이다.
사이트도 이 규칙을 코드와 별개로 서술해 두었다.[^eva-motion]
UI SDK가 에이전트를 위한 행동의 라이브러리를
내세우는 것과 같은 방향이다.[^ui-sdk]
에이전트가 소스를 그때그때 만들어 내는 환경에서 좋은 디자인 시스템은
컴포넌트 코드의 묶음보다 에이전트가 지킬 규칙의 묶음에 가까워진다.

### 장식이 정보가 되는 조건

이 프로젝트에서 가장 쓸모 있는 생각은 장식을 정보로 바꾸는 조건이다.
깜빡임은 박자에 맞추고 횟수를 제한하며, 색을 뺀 테마에서는
모양과 글자가 경보를 대신 전하고, 소리는 꺼 둔 채 시작한다.
화려한 표현을 쓰되 상태 전달이 색과 움직임 하나에 달리지 않게 하는 원칙이다.
화려한 UI가 불편한 이유는 대개 장식이 많아서가
아니라 장식이 정보의 유일한 통로가 되기 때문이다.
이 조건을 지키면 같은 라이브러리를 장난감으로도,
진지한 경보 화면의 출발점으로도 쓸 수 있다.

---

[^eva-intro]: ff.bio, [Introduction](https://www.ff.bio/ui/evangelion/docs), 2026-12-11

[^eva-install]: ff.bio, [Installation](https://www.ff.bio/ui/evangelion/docs/installation), 2026-12-11

[^eva-theming]: ff.bio, [Theming](https://www.ff.bio/ui/evangelion/docs/theming), 2026-12-11

[^eva-motion]: ff.bio, [Motion and Sound](https://www.ff.bio/ui/evangelion/docs/motion-and-sound), 2026-12-11

[^eva-registry]: ff.bio, [eva-progress 레지스트리 항목](https://www.ff.bio/r/eva-progress.json), 2026-12-11

[^eva-registry-all]: ff.bio, [eva-all 레지스트리 항목](https://www.ff.bio/r/eva-all.json), 2026-12-11

[^ui-sdk]: UI SDK, [UI SDK](https://ui-sdk.dev), 2026-12-11

[^ui-sdk-npm]: npm, [@ui-sdk/react](https://www.npmjs.com/package/@ui-sdk/react), 2026-12-11

[^wcag]: W3C, [Understanding SC 2.3.1: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html), 2026-12-11

[^mrmorden]: <https://news.ycombinator.com/item?id=50845979>

[^hadlock]: <https://news.ycombinator.com/item?id=50846032>

[^natsu]: <https://news.ycombinator.com/item?id=50846928>

[^phoghed]: <https://news.ycombinator.com/item?id=50846906>

[^colordrops]: <https://news.ycombinator.com/item?id=50846408>

[^jumpcrisscross]: <https://news.ycombinator.com/item?id=50846587>

[^bowbun]: <https://news.ycombinator.com/item?id=50846033>

[^tiborsaas]: <https://news.ycombinator.com/item?id=50847983>

[^thecapegreek]: <https://news.ycombinator.com/item?id=50851179>

[^rpastuszak]: <https://news.ycombinator.com/item?id=50851516>

[^micromacrofoot]: <https://news.ycombinator.com/item?id=50847016>

[^cautiouscat]: <https://news.ycombinator.com/item?id=50848564>

[^andai]: <https://news.ycombinator.com/item?id=50850426>

[^computer0]: <https://news.ycombinator.com/item?id=50845725>

[^somesortofthing]: <https://news.ycombinator.com/item?id=50846632>

[^pndy]: <https://news.ycombinator.com/item?id=50850854>

[^allenu]: <https://news.ycombinator.com/item?id=50847249>

[^saltysugar]: <https://news.ycombinator.com/item?id=50851144>

[^ssernikk]: <https://news.ycombinator.com/item?id=50850762>

[^postepowanieadm]: <https://news.ycombinator.com/item?id=50845504>

[^plunderbunny]: <https://news.ycombinator.com/item?id=50845571>

[^dbg31415]: <https://news.ycombinator.com/item?id=50845977>

[^acherion]: <https://news.ycombinator.com/item?id=50845860>

[^totetsu]: <https://news.ycombinator.com/item?id=50849187>

[^3rtb297]: <https://news.ycombinator.com/item?id=50849464>
