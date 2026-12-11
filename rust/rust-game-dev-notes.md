# Rust 게임 개발 생태계 노트

원문: [Game dev in Rust - some notes on the mess](https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939)

## 목차

- [요약](#요약)
  - [작성자가 만드는 것](#작성자가-만드는-것)
- [분석](#분석)
  - [게임 산업은 원래 천천히 움직인다](#게임-산업은-원래-천천히-움직인다)
  - [안전성은 게임에서 무엇을 사는가](#안전성은-게임에서-무엇을-사는가)
  - [이탈 보고와 완성 보고가 같은 해에 나왔다](#이탈-보고와-완성-보고가-같은-해에-나왔다)
  - [엔진 지형](#엔진-지형)
  - [컴파일 시간과 핫 리로드가 가장 큰 마찰이다](#컴파일-시간과-핫-리로드가-가장-큰-마찰이다)
  - [상용 출시는 어떻게 이뤄졌나](#상용-출시는-어떻게-이뤄졌나)
  - [작성자의 요구는 일반 게임과 다르다](#작성자의-요구는-일반-게임과-다르다)
- [비평](#비평)
  - [하나의 프로젝트가 게임 개발 전체의 진단이 된다](#하나의-프로젝트가-게임-개발-전체의-진단이-된다)
  - [열기 감소를 가리키는 지표가 약하다](#열기-감소를-가리키는-지표가-약하다)
  - [“성공 아니면 실패”라는 이분법](#성공-아니면-실패라는-이분법)
  - [기술적 대안 질문에 대한 답이 부분적이다](#기술적-대안-질문에-대한-답이-부분적이다)
- [인사이트](#인사이트)
  - [“Rust로 게임을 만든다”는 질문을 쪼개야 한다](#rust로-게임을-만든다는-질문을-쪼개야-한다)
  - [결합도가 비용이다](#결합도가-비용이다)
  - [결론을 바꿀 관찰](#결론을-바꿀-관찰)

## 요약

2024년 1월 6일 Rust 사용자 포럼에 John_Nagle이 올린 글이다.
작성자는 3년째 Rust로 Second Life와
OpenSimulator용 메타버스 클라이언트를 만들고 있다.
고정밀 대형 월드, 높은 동시성, 높은 프레임레이트가
필요한 3D 그래픽이라 Rust가 잘 맞아야 할 영역인데 그래픽스
crate 생태계가 아직 준비되지 않았다는 것이 글의 요지다.

세 가지를 주장한다.
2020년보다 Rust 게임 개발에 대한 열기가 줄었고
Rust game dev 웹사이트의 마지막 월간 소식이 2023년 7월이다.
작업 시간의 절반 넘게를 생태계의 버그를 재현하고
이슈를 올리고 개발자와 대화하는 데 쓴다.
진지한 3D 프로젝트가 더 생기지 않으면
Rust의 3D 게임 작업은 실패였다고 인정해야 한다.

이 글은 58개 글로 이어진 토론이 되었다.
댓글에서는 게임 산업의 보수성, 게임에 안전성이 필요한가,
엔진과 언어의 선택, 사용자 제작 콘텐츠 월드가 가능한가가 갈래로 갈렸다.

### 작성자가 만드는 것

작성자는 한 댓글에서 자신의 문제를 네 조건으로 설명한다.
고정밀 공유 가상 세계, 포털로 나뉘지 않는 이음매 없는 큰 세계,
라이브 세계에서 바뀌는 사용자 제작 콘텐츠, 60FPS 이상의 일관된 프레임레이트다.
사용자 제작 콘텐츠는 인스턴싱이 적어 상용
게임보다 GPU 메모리가 약 3배 필요하다고 본다.
Unreal은 에디터에서 콘텐츠를 미리 가공하는 데 의존해 이 요구와 맞지 않고,
Unity는 동시성 문제에 팀이 여러 해를 썼다는 것이 작성자의 설명이다.

작성자의 스택은 Vulkan과 Metal 위의 wgpu,
그 위의 렌더러 Rend3, 창 관리의 winit, 2D 오버레이의 egui다.
이 crate들이 서로 단단히 묶여 같은 속도로 버전이 올라가서
한두 달마다 큰 업그레이드와 API 변경 대응이 생긴다고 한다.

## 분석

### 게임 산업은 원래 천천히 움직인다

khimru는 지금이 환멸의 골짜기이고,
게임 산업은 가장 보수적인 산업의 하나라고 했다.
Quake와 Grand Theft Auto가 MS-DOS 게임으로 나왔다는 예를 들며 게임은
윈도우가 더 좋아서가 아니라 3D 카드가 DOS를 지원하지 않아서 옮겼다고 본다.
Rust에는 업계를 움직일 “채찍”이 없고, C++ 엔진에 쌓인 투자를 버리는
일이라 수년에서 수십 년이 걸리지만 실패는 아니라는 것이다.[^khimru]
ZiCog는 DOS 시대에 게임이 윈도우로 옮겨 가지 않은
이유가 메모리 가격과 가속 하드웨어였다고 바로잡으면서
방대한 C++ 엔진을 Rust로 서둘러 뒤집을 가능성은 낮다고 했다.[^zicog]
이 논의에서 얻을 것은 역사 해석의 정확도가 아니라, 게임 개발의 언어 선택이
기술 우열보다 이미 쌓인 도구와 인력의 관성에 좌우된다는 점이다.

### 안전성은 게임에서 무엇을 사는가

jonnyso는 게임 개발자들이 Rust를 비웃으며 게임에서는 성능과 출시 속도를
위해 안전을 느슨하게 다뤄야 한다고 말한다고 전했다.[^jonnyso]
parasyte는 Ark: Survival Ascended가 한 번의 플레이에서 세 번 충돌하고
RTX 3090에서 1440p로 45FPS 정도밖에 못 내는 것을 들어 “느슨한 메모리 관리”가
성능을 보장하지도 않는다고 반박했고,[^parasyte] erelde는 이 글을 읽은
며칠 뒤 Cyberpunk 2077이 접근 위반 예외로 충돌했다며 비꼬았다.[^erelde]
반대편에서 같은 시기에 나온 LogLog Games의 「Leaving Rust gamedev after 3
years」는 2인 인디 스튜디오가 Rust로 10만 줄 넘게 쓰고 나서 유지보수하기 좋은
코드보다 아이디어를 빨리 시험하는 속도가 인디 게임에는 더 중요하다고 결론지었다.
Rust 컴파일러가 리팩터링을 미룰 수 없게 강제하는 점, 이벤트와 명령 버퍼로
로직이 여러 곳에 흩어지는 점, 프로시저럴 매크로의 컴파일 시간, 리플렉션 부재,
핫 리로드의 불안정성을 이유로 들며 Unity로 돌아간다고 했다.[^loglog]
게임에서 메모리 안전은 이득이지만, 개발 속도와
바꿔야 하는 이득이라는 인식이 양쪽에 모두 있다.

### 이탈 보고와 완성 보고가 같은 해에 나왔다

같은 2024년에 Mason Remaley는
6년 걸린 퍼즐 플랫포머 Way of Rhea를 Rust로 출시했다.
엔진은 직접 짜서 OpenGL과 `gl` crate, 파일 감시 기반 핫 스와핑,
레벨 에디터를 갖췄고 엔진 작업은 개발 시간의 20~30% 정도였다고 한다.
그가 꼽은 가장 큰 불만도 컴파일 시간이었다.
Rust를 고른 이유는 내장 빌드 시스템과 테스트, 대수적 데이터 타입, 예외 없는
오류 처리였고 메모리 안전은 싱글 플레이 게임에서는 덜 중요했다고 말한다.[^wor]
LogLog와 Way of Rhea는 반대 결론처럼 보이지만 공통점이 크다.
둘 다 컴파일 시간을 가장 큰 마찰로 꼽았고, 둘 다 핫 리로드를 생산성의
핵심으로 보았으며, Rust에서 잘 돌아간 부분은 “엔진에 가까운 코드”이고
불편한 부분은 “게임플레이를 빨리 고치는 코드”라는 점이다.

### 엔진 지형

Are We Game Yet의 엔진 목록에는 2D와 3D 엔진과
프레임워크 63개가 올라 있고 활동 중인 것이 58개, 보관된 것이 5개다.
별 수 기준으로 Bevy가 약 5만 개로 압도적이고 Fyrox(약 9,700),
Godot 바인딩(약 5,500), macroquad(약 4,800), ggez(약 4,700) 등이 이어진다.
보관된 쪽에는 한때 대표 엔진이던 Amethyst(마지막 활동 2021년 12월),
Ambient, Godot의 옛 바인딩 gdnative가 있다.[^awgy-engines]
목록의 뒤쪽은 별이 한 자릿수인 개인 프로젝트가 대부분이라서,
숫자 63은 선택지의 폭이기도 하고 분산의 증거이기도 하다.

Bevy는 스스로를 “데이터 중심의 단순한 게임 엔진”이라 부르고 ECS를 중심에 둔다.
README는 초기 개발 단계이며 약 석 달마다 API가 깨지는 새 버전이 나오고
이전 안내서가 제공되지만 쉽지 않을 수 있다고 적는다.
MIT와 Apache-2.0 이중 라이선스이고, 빠른 반복 빌드는 기본 설정이
아니라 별도 설정이 필요하다고 한다.[^bevy-readme]
LogLog는 ECS에 비판적이었다.
ECS가 준다고 알려진 이점의 상당수는 세대 인덱스 아레나(`thunderdome` 같은
자료구조)에서 오고, 모든 것을 작은 컴포넌트로 쪼개라는 압력이 게임 로직에는
맞지 않으며, Bevy가 UI까지 ECS로 다루는 방식도 불편하다는 것이다.[^loglog]
Bevy는 그 뒤에도 빠르게 움직였다.
2026년 10월 8일 나온 0.20은 817개의 풀 리퀘스트와 227명의 기여자로 만들어졌고,
실시간 경로 추적기 Solari, 메시 셰이더 초기 지원,
장면 표기 BSN의 문법 정리, 에디터 UI 도구 Feathers 확장을 담았다.
동시에 셰이더를 WESL로 옮기고 BSN 문법을 바꾸는 호환 변경이 들어 있어서
업그레이드가 곧 코드 수정이다.[^bevy020]
crates.io 기준 Bevy의 최근 내려받기는 약 246만으로 macroquad(약 45만), ggez(약
5만), Fyrox(약 8천)보다 훨씬 크다.[^cr-bevy][^cr-macroquad][^cr-ggez][^cr-fyrox]

에디터를 갖춘 대안 Fyrox는 7년 만에 2026년 3월 1.0을 냈다.
PC와 WebAssembly, Android로 내보내는 `export-cli`와
비동기 장면 로딩을 넣었으나 팀은 작고 후원이 거의 없다고 밝히며,
README는 Boosty와 Patreon 후원을 요청한다.[^fyrox][^fyrox-gh]
macroquad는 raylib에서 영감을 받은 단순한 라이브러리로, 모든 플랫폼에서 같은
코드를 쓰게 하고 의존성을 최소로 두어 `cargo clean` 뒤 빌드가 16초라고
README가 자랑한다(약 6년 된 노트북 기준).
웹에서 블로킹 루프가 불가능하다는 이유로
`async/await` 메인 루프를 쓴다.[^macroquad-gh]
Godot에서는 gdext로 Rust를 쓸 수 있다.
README는 gdext를 “쓸 만하다”고 평가하면서 가끔 사소한 호환 변경이 있고,
핫 리로드가 CI에서 시험되며, Wasm과 Android와 iOS는 실험적이라고 밝힌다.
라이선스는 MPL-2.0이어서 게임 코드를 닫아 두어도 되지만
gdext 자체의 변경은 공개해야 한다.[^gdext]
Godot가 GDExtension으로 Rust를 지원한다는 점은 HN에서도 언급되었다.[^godot]

### 컴파일 시간과 핫 리로드가 가장 큰 마찰이다

LogLog가 든 컴파일 시간 불만은 구체적이다.
약 1만 줄 규모의 코드베이스는 Linux에서 증분 빌드가 견딜 만하지만
Windows는 3~5배 느리고, 프로시저럴 매크로가 이를
악화시켜 serde 기반 1,600줄 모듈 하나가 증분 빌드를 2초에서 약 10초로 늘렸다.
핫 리로드는 반복 속도의 핵심인데 `hot-lib-reloader`는 안정적이지 않았고,
Unity의 hotreload.net은 약 4개월 동안 잘 동작해 이것이
Unity로 돌아가는 가장 큰 이유가 되었다.[^loglog]
Way of Rhea의 Mason Remaley도 컴파일 시간을 첫째 불만으로 꼽고
핫 스와핑과 레벨 에디터가 생산성의 중심이었다고 말했다.[^wor]
그 뒤 상황은 일부 바뀌었다.
Dioxus 0.7이 내놓은 핫 패칭 엔진 Subsecond는
`dx serve`로 어떤 Rust 프로젝트에도 쓸 수 있고,[^subsecond]
Bevy 0.17(2025년 9월 30일)이 이를 `hotpatching` 기능으로 통합했다.
다만 실험적이고 바이너리 crate에서만 작동하며 Wasm에서는 지원하지 않고
시스템 매개변수의 변경은 반영되지 않는다.[^bevy017]
Bevy의 README가 빠른 컴파일을 설계 목표로 내세우면서도 별도 설정을
요구한다는 점은 이 불만이 공식적으로 인지된 문제임을 보여 준다.[^bevy-readme]

### 상용 출시는 어떻게 이뤄졌나

가장 눈에 띄는 Rust 상용 사례는 Pounce Light의 Tiny Glade다.
두 사람의 스웨덴 스튜디오가 만든 이 게임은 2024년 6월 Steam Next Fest 데모로
80만 개가 넘는 위시리스트를 모았고 9월 23일 Windows와 Linux로
출시되었으며(macOS는 2026년 5월 13일), 수정한 Bevy를 쓴다.
Metacritic 74점으로 평가는 엇갈렸고
2025년 BAFTA 기술 성취상 후보에 올랐다.[^tiny-glade-wiki]
개발자들은 인터뷰에서 Bevy가 가장 시작하기 쉬운 엔진이어서
선택했고 첫 시제품이 주말 프로젝트였다고 말한다.
그러나 필요한 컴퓨트 셰이더와 GPU 절차적 생성이
Bevy 범위를 넘어 렌더링은 Vulkan으로 직접 통제하게 되었다.[^tiny-glade]
Way of Rhea는 6년 동안 직접 짠 엔진으로 출시되었고
엔진 작업은 전체의 20~30%였다.[^wor]
두 사례 모두 “ECS와 도구는 기존 엔진,
렌더링은 직접” 혹은 “엔진 전체 직접”이었다.

### 작성자의 요구는 일반 게임과 다르다

scottmcm은 누구나 고정밀 구조물을 세웠다 허무는 세계에서 LOD와 컬링을 하며
프레임레이트를 지키는 것이 가능한지 의심했다.
포털로 나뉜 영역이 논리적인 해법이고, 모두가 공유하는 변경 가능한 영속 세계는
공유 자원 문제 때문에 MMO에서 늘 잘 안 되었다는 것이다.[^scottmcm]
derspiny는 작성자의 기술적 성취를 높이 평가하면서도,
Unity가 하나의 기업이 사업 논리로 만든 제품이라는 점을
들어 오픈 소스 생태계에서 같은 방식의 옹호가 통하는지 짚었다.[^derspiny]
작성자는 한 댓글에서 자신이 그래픽스 프로그래머가 아니고
crate가 3D 그래픽을 해 주는 것에 의존한다고 말했고,[^nagle-41] 후속 글에서는
“3D in Rust, the missing intro”를 써 진입 장벽을 낮추려 했다.[^nagle-intro]

## 비평

### 하나의 프로젝트가 게임 개발 전체의 진단이 된다

글의 증거는 3년짜리 한 프로젝트의 경험이다.
“절반의 시간”은 작성자의 추정이고 측정이 아니다.
작성자 스스로 대부분의 Rust 게임 개발은 단순한 2D 작업이라고
말하므로, 사용자 제작 콘텐츠로 가득한 대형 월드라는 드문 요구에서
나온 불만을 일반 게임 개발로 확장하는 데는 한계가 있다.
같은 시기에 나온 LogLog의 불만(컴파일 시간, 핫 리로드,
ECS)은 규모와 목적이 전혀 다른 프로젝트에서 나왔는데도 겹치는 부분이 적다.
작성자는 렌더링 스택의 결합과 버전 churn을,
LogLog는 반복 속도와 언어의 엄격함을 말한다.
두 증언을 합쳐 “Rust 게임 개발은 준비가 안 됐다”로 요약하면
서로 다른 문제를 한 문장에 넣게 된다.

### 열기 감소를 가리키는 지표가 약하다

“2020년보다 열기가 줄었다”는 판단은
웹사이트 월간 소식 날짜와 Reddit 글 수에 기댄다.
공식 월간 소식의 중단이 커뮤니티 활동 전체의 감소와 같지 않다는 점은
1년 뒤 후속 글 댓글에서 Are We Game Yet 관리자가 직접 반박한다.
이후 지표를 보면 Bevy는 2026년에도 큰 릴리스를 내고
Fyrox는 1.0에 도달했으니 “열기 감소”는 도구마다 다르게 읽힌다.
엔진 목록에서 활동 중인 엔진 58개 가운데 상당수가 2026년 안에
갱신되었고(Bevy 2026-12-07, Fyrox 2026-12-06, Godot 바인딩 2026-12-03),
반대로 Amethyst는 2021년 12월 이후 멈췄다.[^awgy-engines]
한 덩어리로 말한 “생태계”가 실제로는
활발한 소수와 정체한 다수로 갈린다는 뜻이다.

### “성공 아니면 실패”라는 이분법

작성자는 진지한 3D 프로젝트가 늘지 않으면
실패였다고 인정하라는 양자택일을 제시한다.
khimru가 지적했듯 업계는 원래 늦게 움직이고,
Way of Rhea 같은 완성 사례와 LogLog 같은 이탈 사례가 같은 해에 나온 것은
성패보다 적합한 용도와 팀 규모의 문제임을 보여 준다.

### 기술적 대안 질문에 대한 답이 부분적이다

wgpu를 직접 쓰면 되지 않느냐는 질문에 작성자는 필요한 것이
셰이더가 아니라 네트워크에서 GPU로 콘텐츠가 렌더링 스레드를
방해하지 않고 가는 안전한 동시 갱신이라고 답한다.
wgpu 팀이 잠금을 바로잡는 데 9개월이 걸렸다고도 적는다.[^nagle-11]
이는 문제를 정확히 말하지만 해법은 아니며,
후속 글에서 같은 병목이 다시 논의된다.

## 인사이트

### “Rust로 게임을 만든다”는 질문을 쪼개야 한다

이 글과 같은 해의 보고들을 겹쳐 보면 “Rust가
게임에 맞는가”는 하나의 질문이 아니다.
엔진 코어와 도구, 게임플레이 로직, UI,
렌더링 스택은 각각 다른 성격의 문제이고 Rust가 주는 것도 다르다.
메모리 안전과 동시성은 엔진 코어와 콘텐츠 스트리밍 같은 곳에서 이득이 크고,
게임플레이를 매일 고치는 곳에서는 컴파일 시간과 핫 리로드 부재가 비용이다.
그래서 Godot에 Rust를 붙이거나 Bevy ECS에 자체 렌더러를 얹는 혼합 구조, 또는
엔진은 Rust로 짓고 게임플레이는 스크립트로 두는 구조가 현실적인 선택으로 남는다.
[1년 뒤 후속 글](rust-game-dev-a-year-later.md)은
이 혼합 구조를 Tiny Glade 사례로 더 구체적으로 본다.

### 결합도가 비용이다

wgpu, Rend3, winit, egui가 같은 속도로 버전을 올리는
구조에서 한 프로젝트가 업그레이드 대응에 쓰는 시간이 개발 시간을 잠식한다.
이 문제는 [Rust GUI 생태계 지도](gui-ecosystem.md)의
공통 의존성 위험과 같은 모양이고, 게임이든 GUI든 “어느 층을
직접 소유할지”의 결정이 곧 유지 비용의 결정이 된다.

### 결론을 바꿀 관찰

Bevy와 Fyrox의 안정판 주기와 호환 변경의 빈도, 핫 리로드 도구의 신뢰도,
Rust 게임이 Steam에서 거둔 성과가 공개 통계로 쌓이는 것이 이 평가를 바꾼다.

---

[^khimru]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/2>

[^zicog]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/6>

[^jonnyso]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/7>

[^parasyte]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/22>

[^erelde]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/28>

[^scottmcm]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/13>

[^derspiny]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/20>

[^nagle-41]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/41>

[^nagle-intro]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/21>

[^nagle-11]: <https://users.rust-lang.org/t/game-dev-in-rust-some-notes-on-the-mess/104939/11>

[^loglog]: LogLog Games, [Leaving Rust gamedev after 3 years](https://loglog.games/blog/leaving-rust-gamedev/), 2024-04-26

[^wor]: Games by Mason, [Highlights from “I spent 6 years developing a game in Rust and it just shipped, AMA”](https://gamesbymason.com/2024/06/01/wor-ama/), 2024-06-01

[^bevy020]: Bevy, [Bevy 0.20](https://bevy.org/news/bevy-0-20/), 2026-10-08

[^cr-bevy]: crates.io, [bevy](https://crates.io/crates/bevy), 2026-12-11

[^cr-ggez]: crates.io, [ggez](https://crates.io/crates/ggez), 2026-12-11

[^fyrox]: Fyrox, [Fyrox Game Engine 1.0.0](https://fyrox.rs/blog/post/fyrox-game-engine-1-0-0/), 2026-03

[^cr-macroquad]: crates.io, [macroquad](https://crates.io/crates/macroquad), 2026-12-11

[^godot]: <https://news.ycombinator.com/item?id=42604055>

[^awgy-engines]: Are We Game Yet, [Engines](https://arewegameyet.rs/ecosystem/engines/), 2026-12-11

[^bevy-readme]: GitHub, [bevyengine/bevy](https://github.com/bevyengine/bevy), 2026-12-11

[^fyrox-gh]: GitHub, [FyroxEngine/Fyrox](https://github.com/FyroxEngine/Fyrox), 2026-12-11

[^macroquad-gh]: GitHub, [not-fl3/macroquad](https://github.com/not-fl3/macroquad), 2026-12-11

[^gdext]: GitHub, [godot-rust/gdext](https://github.com/godot-rust/gdext), 2026-12-11

[^subsecond]: Dioxus, [Subsecond hot-patching](https://docs.rs/subsecond/), 2026-12-11

[^bevy017]: Bevy, [Bevy 0.17](https://bevy.org/news/bevy-0-17/), 2025-09-30

[^tiny-glade-wiki]: Wikipedia, [Tiny Glade](https://en.wikipedia.org/wiki/Tiny_Glade), 2026-12-11

[^tiny-glade]: 80.lv, [Exclusive: Tiny Glade developers discuss Bevy, proceduralism, publishers, cozy games](https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games), 2026-12-11

[^cr-fyrox]: crates.io, [fyrox](https://crates.io/crates/fyrox), 2026-12-11
