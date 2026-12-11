# Rust 게임 개발 1년 뒤 노트

원문: [Game dev in Rust, a year later](https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522)

HN 토론: <https://news.ycombinator.com/item?id=42600192> (96점, 68개 댓글)

## 목차

- [요약](#요약)
- [분석](#분석)
  - [포기 보고는 왜 같은 이유를 반복하는가](#포기-보고는-왜-같은-이유를-반복하는가)
  - [이벤트 루프를 누가 쥐는가](#이벤트-루프를-누가-쥐는가)
  - [렌더링 스택에서 병목은 누구의 것인가](#렌더링-스택에서-병목은-누구의-것인가)
  - [안전한 추상화는 어디까지 내려가야 하는가](#안전한-추상화는-어디까지-내려가야-하는가)
  - [2026년 12월에 다시 보면: 도구의 지형](#2026년-12월에-다시-보면-도구의-지형)
  - [Rend3가 멈춘 뒤의 선택지](#rend3가-멈춘-뒤의-선택지)
  - [성공한 쪽은 무엇을 직접 소유했는가](#성공한-쪽은-무엇을-직접-소유했는가)
- [비평](#비평)
  - [사실 주장에 대한 정정이 따라왔다](#사실-주장에-대한-정정이-따라왔다)
  - [개인 병목이 생태계 진단이 되는 구조](#개인-병목이-생태계-진단이-되는-구조)
  - [원인 진단이 열린 채 끝난다](#원인-진단이-열린-채-끝난다)
- [인사이트](#인사이트)
  - [질문을 층으로 나누면 답이 달라진다](#질문을-층으로-나누면-답이-달라진다)
  - [직접 소유할 층을 먼저 정한다](#직접-소유할-층을-먼저-정한다)
  - [결론을 바꿀 관찰](#결론을-바꿀-관찰)

## 요약

2025년 1월 5일 John_Nagle이 Rust 사용자 포럼에 올린 글로,
[1년 전 글](rust-game-dev-notes.md)의 후속이다.
작성자는 여전히 Rend3, wgpu, Vulkan 스택으로 메타버스 뷰어(Sharpview)를 만들고
있고, 이제는 대체로 쓸 만하게 돈다고 한다.
다만 상황이 크게 나아지지는 않았다고 본다.

작성자가 든 변화는 다섯 가지다.
2024년에 여러 주요 게임 프로젝트가 Rust를 포기했고,
소유권이 너무 제한적이라는 불만과 컴파일 시간 불만이 이유였다는 것이다.
Are We Game Yet이 지난 7월 이후 갱신을 멈췄다고 한다.
렌더러 Rend3가 방치되어 `rend3-hp`라는 이름으로 직접 유지하고 있다.
창 관리 crate winit이 라이브러리에서 프레임워크 방식으로
바뀌어 이벤트 루프의 주도권이 충돌한다.
복잡한 장면에서는 콘텐츠를 불러오는 동안 프레임레이트가
40~60에서 10 안팎으로 떨어진다는 수치도 든다.

글은 60개 글로 이어졌고 HN에서도 별도 토론이 열렸다.

## 분석

### 포기 보고는 왜 같은 이유를 반복하는가

작성자가 말한 “2024년의 포기”에는 구체적인 사례가 있다.
2인 인디 스튜디오 LogLog Games는 Rust로 10만 줄 넘게 쓴 뒤 Unity로 돌아가면서
리팩터링을 미룰 수 없게 하는 컴파일러, 컴파일 시간, 프로시저럴 매크로,
리플렉션 부재, 불안정한 핫 리로드를 이유로 꼽았다.[^loglog]
반면 6년 걸려 Way of Rhea를 출시한 Mason Remaley는 같은
컴파일 시간을 가장 큰 불만으로 말하면서도 직접 만든 엔진,
파일 감시 기반 핫 스와핑, 레벨 에디터로 이를 감당했다.[^wor]
세 사례(작성자, LogLog, Remaley)의 불만은 렌더링 라이브러리의
성숙도, 반복 속도, 컴파일 시간으로 서로 다르다.
공통점은 “게임을 만드는 시간보다 도구를 다루는 시간이 길다”는 느낌이다.

### 이벤트 루프를 누가 쥐는가

작성자는 winit이 이벤트 루프를 소유하는 프레임워크가 되고
Rend3도 이미 그랬으니 둘이 서로 주도권을 가지려 한다고 설명한다.
parasyte는 winit이 모든 플랫폼에 공통인 최소 공약수 API를 위해 늘 이렇게 해
왔다고 지적했고,[^parasyte] simonbuchan은 외부 이벤트 루프에 끼워 넣는
용도의 `pump_app_events`가 있다고 알려 주었다.[^simonbuchan]
작성자는 모두가 루프를 갖고 싶어 하는데, 3D와 게임에서는
렌더러나 게임이 프레임 주기를 쥐어야 한다고 정리했다.[^nagle-13]
이 충돌은 게임에만 있는 문제가 아니다.
창과 입력을 윈도우 시스템에 묶는 모든 도구, 곧 GUI 프레임워크도 같은
winit 위에 서 있어서 [Rust GUI 생태계 지도](gui-ecosystem.md)가 짚은
“공통 의존성 위험”과 같은 뿌리다.

### 렌더링 스택에서 병목은 누구의 것인가

작성자는 wgpu가 브라우저를 우선하는 WebGPU의
부분집합이라 큐가 하나이고 bindless가 없다고 썼다.
wgpu 메인테이너 cwfitzgerald는 이를 거의 모든 점에서 정확하지 않다고 반박했다.
관리자 7명 가운데 4명이 Mozilla 소속, 3명이 커뮤니티이고, bindless는
0.6 무렵부터 있었으며 지금은 그 구현을 개선하는 중이라는 것이다.[^cwfitzgerald]
Vulkan은 큐 제출에 외부 동기화를 요구하고 wgpu에는 제출 순서 추적도
필요해서 내부 잠금이 있다고도 설명했다.[^cwfitzgerald-23]
simonbuchan은 병목이 큐가 아니라 Rend3의 명령 스트림과
소수의 큰 `Mutex`이며, Manager 타입들이 멀티스레드를 표방하지만
실제로는 그렇지 않다고 분석했다.[^simonbuchan-53]
정리하면 한 층의 한계로 보였던 문제가
실제로는 그 위 중간 층(Rend3)의 구조 문제였다.
이후 wgpu 30.0.0(2026-07-01)은 다른 스레드가 장치를 폴링하는 동안에도 큐 제출이
진행되도록 잠금을 완화했고, 31.0.0(2026-12-04)은 `Surface::configure`와
큐 연산 사이의 경쟁 상태를 고치고 CI에 잠금 순서 검사를 넣었다.[^wgpu-changelog]
렌더러 Rend3는 crates.io의 마지막 버전이 2022년 2월의
0.3.0이고 최근 내려받기는 770이다.[^cr-rend3]

### 안전한 추상화는 어디까지 내려가야 하는가

Eliah-Lakhin은 wgpu 계열의 고수준 그래픽스 crate가
드라이버가 소유한 객체의 소유권을 모델링하려 하고,
그것이 필수 검증 계층과 성능 손실로 이어진다고 썼다.[^eliah]
2e71828은 Rust 사용자는 `unsafe` 없이 결정적 동작을 기대하므로
Vulkan 오용이 Rust 관점에서 무결한지가 문제라고 되물었다.[^2e71828]
작성자는 Ash 수준에서는 원시 포인터를 GPU에
넘기므로 본질적으로 안전하지 않고, GPU 메모리 할당과
bindless 슬롯이 안전 경계 안에 있어야 한다고 보았다.[^nagle-45]
이 논의는 렌더링뿐 아니라 “어디까지를 라이브러리의 안전 계약으로 삼을
것인가”라는 Rust 시스템 프로그래밍 전체의 문제다.

### 2026년 12월에 다시 보면: 도구의 지형

1년 전 글이 말한 “엔진이 약하다”는 판단은 도구별로 다르게 읽힌다.

| 도구      | 2026년 12월의 상태                                                                                                                                                              |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bevy      | 0.20이 2026년 10월에 나왔고 최근 내려받기 약 246만. 실시간 경로 추적, 메시 셰이더, BSN 문법 정리가 들어갔고 셰이더 언어 전환 같은 호환 변경도 함께 들어갔다[^bevy020][^cr-bevy] |
| Fyrox     | 7년 만에 1.0을 내고(2026년 3월) 에디터, PC와 웹과 Android 내보내기를 갖췄으나 팀은 작고 후원이 적다고 밝힌다[^fyrox]                                                            |
| macroquad | 0.4.16, 최근 내려받기 약 45만. 단순한 2D용[^cr-macroquad]                                                                                                                       |
| Rend3     | 마지막 릴리스 2022년 2월[^cr-rend3]                                                                                                                                             |
| wgpu      | 31.0.1. 잠금 완화와 bindless 일부(Metal의 버퍼 binding array), 실험적 레이 트레이싱 파이프라인[^wgpu-changelog]                                                                 |

작성자의 병목(동시 콘텐츠 로딩 중 프레임 저하)이 지금 어떤지는 같은
장면으로 다시 잰 자료가 없어 알 수 없다.
그러나 그가 의존한 중간 층 하나(Rend3)가 사라졌다는
점이 이 스택 선택의 가장 큰 위험이었다는 것은 확인된다.

### Rend3가 멈춘 뒤의 선택지

작성자가 의존한 Rend3의 상태는 이 글 뒤에 확정되었다.
저장소는 2025년 6월 7일 소유자가 보관(archive) 처리해 읽기 전용이 되었고
설명에는 “유지보수 모드”라고 적혀 있다.
README에는 여전히 “활발히 개발 중”이라는 옛 문구가 남아 있다.
저장소의 별은 약 1,200개, 열린 이슈는 38개,
열린 풀 리퀘스트는 12개로 더는 처리되지 않는다.[^rend3-gh]
작성자가 유지하는 포크 `rend3-hp`는 같은 이유로 만들어졌다고
설명하지만 별 21개, 포크 3개 규모다.[^rend3-hp]
대안으로 작성자가 격려한 Renderling은 Rust로 쓴 셰이더(rust-gpu)로 장면 데이터를
GPU 버퍼에 두고 거의 모든 렌더링을 GPU에서 하는 렌더러다.
wgpu 위에 있고 웹을 겨냥하며 전방 플러스(forward+) 방식,
PBR, 이미지 기반 조명, 그림자 맵, glTF 로딩을 갖췄다.
스스로 알파 단계라고 밝히며 NLnet의 NGI Zero Commons Fund,
곧 유럽 위원회의 지원을 받고 별은 254개다.[^renderling]
이 구도는 중간 층 렌더러 시장이 작다는 점을 보여 준다.
Bevy의 렌더러를 그대로 쓰거나 렌더링을 직접 짓는 것 외의
“라이브러리로서의 렌더러” 선택지는 모두 소규모 프로젝트다.

### 성공한 쪽은 무엇을 직접 소유했는가

erlend_sh는 Bevy와 맞춤 렌더링으로 만든 게임이 그해 베스트셀러가
되었다며 Tiny Glade를 들었다.[^erlend]
위키백과에 따르면 이 게임은 2024년 9월 23일 Windows와 Linux로 출시되었고
출시 전 위시리스트가 80만 개를 넘었으며, Metacritic 74점으로 평가는 엇갈렸지만
2025년 BAFTA 기술 성취상 후보에 올랐다.[^tiny-glade-wiki]
Pounce Light 개발자들은 80.lv 인터뷰에서 Bevy가 가장 시작하기 쉬운 엔진이어서
첫 시제품을 Bevy로 만들었고 지금도 수정한 Bevy를 쓰지만,
렌더링과 GPU 쪽 절차적 생성은 Bevy의 한계를 넘었다고 말한다.
당시 Bevy에는 그들이 필요한 컴퓨트 셰이더 지원이 없었고
OpenGL은 GPU마다 안정적이지 않아 출시에 쓸 수 없었으며,
Vulkan으로 옮겨 텍스처와 에셋 제작부터 최종 렌더링 패스와 CPU와
GPU 생성까지 파이프라인 전체를 직접 통제한다는 것이다.[^tiny-glade]
Way of Rhea도 엔진을 직접 짰다.
성공 사례의 구조는 “ECS와 도구는 기존 엔진,
렌더링은 필요한 만큼 직접”이거나 “엔진 전체를 직접”이고,
작성자가 택한 “렌더러 라이브러리를 얹어 쓰기”와는 다르다.
Godot가 GDExtension으로 Rust를 지원한다는 점도 HN에서 언급되었고,[^galleywest]
바인딩 gdext는 별 약 5,500개에 MPL-2.0이며
핫 리로드를 CI에서 시험한다고 밝힌다.[^gdext]
Are We Game Yet의 엔진 목록은 2026년 12월 기준
63개 중 58개를 활동 중으로 표시한다.[^awgy-engines]

## 비평

### 사실 주장에 대한 정정이 따라왔다

“Are We Game Yet 갱신이 멈췄다”는 서술은
관리자인 17cupsofcoffee가 직접 반박했다.
새 제출이 지난주에도 병합되었고 오래된 crate를 정리하는 중이며
PR에 크게 의존한다는 것이다.[^17cups]
작성자가 가리킨 gamedev.rs 블로그는 사실상 휴면 상태인
Rust 게임 개발 워킹 그룹의 것이었다.[^17cups-33]
Ygg01은 이런 사실 오류가 글의 설득력을 해친다고 지적했다.[^ygg01]
작성자가 Bevy가 winit 0.30.0에 머물렀다고 쓴 것도 cwfitzgerald가 바로잡았다.
`0.30.0`은 `^0.30.0`이라 Cargo가 0.30.8로
해석하므로 이미 최신이라는 것이다.[^cwfitzgerald-38]

### 개인 병목이 생태계 진단이 되는 구조

erlend_sh와 HN의 indy는 Tiny Glade를 성공 사례로 들었고
indy는 나머지는 게임보다 어설픈 crate 공개에 가깝다고 평했다.[^indy]
이 상반된 두 평가는 모두 사실 일부를 말한다.
작성자의 성능 한계는 사용자 제작 콘텐츠를
계속 올렸다 내리는 대형 월드라는 특수한 부하에 관한 것이고,
indy의 평가는 출시된 게임의 수가 적다는 인상에 기댄다.
어느 쪽도 Rust 게임 개발 전반을 대표하는 표본이 아니다.

### 원인 진단이 열린 채 끝난다

작성자는 Tracy로 CPU 시간이 바인딩, 투명 재질 깊이 정렬,
그림자 패스에 쓰인다고 밝혔다.
원인이 큐 구조인지 Rend3의 잠금인지는 댓글에서도 계속 엇갈렸고,
샘플링 프로파일러로 좁히는 작업이 끝나기 전에 쓰인 글이다.
글의 마지막 결론(“그래픽스 스택은 세게 쓰면 프레임레이트가
무너진다”)은 이 미완의 진단 위에 서 있다.

## 인사이트

### 질문을 층으로 나누면 답이 달라진다

“Rust로 게임을 만들 만한가”는 무엇을 만드느냐,
어느 층을 직접 소유하느냐에 따라 답이 갈린다.

| 접근                           | 맞는 경우                                             | 위험                                                   |
| ------------------------------ | ----------------------------------------------------- | ------------------------------------------------------ |
| Bevy                           | 일반적인 2D와 3D 게임, ECS를 받아들일 때              | 0.x 호환 변경이 잦고 렌더링이 특수해지면 한계에 닿는다 |
| Fyrox                          | 에디터를 갖춘 엔진이 필요하고 장면 중심 작업일 때     | 팀이 작고 후원이 적다는 점                             |
| macroquad 같은 소형 라이브러리 | 2D 소규모, 빠른 컴파일이 중요한 작업, 학습            | 3D와 대형 월드에는 맞지 않는다                         |
| 엔진 전체 직접                 | Way of Rhea처럼 콘텐츠가 핵심이고 엔진을 장기간 쓸 때 | 엔진에 개발 시간의 20~30%                              |
| 기존 엔진에 Rust(예: Godot)    | 출시가 목표이고 게임플레이 반복 속도가 중요할 때      | 엔진 경계의 연동 마찰                                  |
| 렌더링을 직접(Tiny Glade 방식) | 렌더링이 제품의 핵심일 때                             | 파이프라인 전체의 구현과 유지 비용                     |

이 표는 이 글과 댓글, 인터뷰와 변경 기록,
지표를 엮은 정리이고 접근별 성공 확률을 측정한 자료는 아니다.
작성자의 요구(사용자 제작 콘텐츠로 가득한 대형 월드)는 표의 마지막 줄에
해당하는 드문 경우라서 그의 결론을 일반 게임 개발에 그대로 옮기면 과장이 된다.

### 직접 소유할 층을 먼저 정한다

성공 사례들은 도구를 고르기보다 소유할 층을 먼저 정했다.
Tiny Glade는 렌더링을, Way of Rhea는 엔진을,
LogLog는 반복 속도를 우선해 언어까지 바꿨다.
작성자는 그래픽스 스택의 중간 층 하나를
의존하다가 그것이 사라진 뒤 유지 비용을 떠안았다.
어떤 층이 제품의 차별점이고 어떤 층을 남에게
맡겨도 되는지 정하는 일이 도구 선택보다 앞선다.
배우려는 사람은
[그래픽스 프로그래머 학습 안내](../graphics/graphics-programmer-roadmap.md)처럼
한 층씩 올라가며, 작은 프로젝트로 업그레이드 비용과 컴파일 시간을
직접 경험해 보는 편이 이 글들의 교훈을 가장 빨리 확인하는 방법이다.

### 결론을 바꿀 관찰

같은 장면으로 다시 잰 렌더링 성능,
Bevy의 안정판 주기, 핫 리로드 도구의 신뢰도, 그리고
Steam에서 Rust로 만든 게임의 수가 공개 통계로 쌓이는 것이 이 평가를 바꾼다.

---

[^loglog]: LogLog Games, [Leaving Rust gamedev after 3 years](https://loglog.games/blog/leaving-rust-gamedev/), 2024-04-26

[^wor]: Games by Mason, [Highlights from “I spent 6 years developing a game in Rust and it just shipped, AMA”](https://gamesbymason.com/2024/06/01/wor-ama/), 2024-06-01

[^parasyte]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/11>

[^simonbuchan]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/12>

[^nagle-13]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/13>

[^cwfitzgerald]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/24>

[^cwfitzgerald-23]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/23>

[^simonbuchan-53]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/53>

[^wgpu-changelog]: GitHub, [wgpu CHANGELOG](https://github.com/gfx-rs/wgpu/blob/trunk/CHANGELOG.md), 2026-12-11

[^cr-rend3]: crates.io, [rend3](https://crates.io/crates/rend3), 2026-12-11

[^eliah]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/40>

[^2e71828]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/41>

[^nagle-45]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/45>

[^bevy020]: Bevy, [Bevy 0.20](https://bevy.org/news/bevy-0-20/), 2026-10-08

[^cr-bevy]: crates.io, [bevy](https://crates.io/crates/bevy), 2026-12-11

[^fyrox]: Fyrox, [Fyrox Game Engine 1.0.0](https://fyrox.rs/blog/post/fyrox-game-engine-1-0-0/), 2026-03

[^cr-macroquad]: crates.io, [macroquad](https://crates.io/crates/macroquad), 2026-12-11

[^erlend]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/22>

[^tiny-glade]: 80.lv, [Exclusive: Tiny Glade developers discuss Bevy, proceduralism, publishers, cozy games](https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games), 2026-12-11

[^galleywest]: <https://news.ycombinator.com/item?id=42604055>

[^17cups]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/31>

[^17cups-33]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/33>

[^ygg01]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/32>

[^cwfitzgerald-38]: <https://users.rust-lang.org/t/game-dev-in-rust-a-year-later/123522/38>

[^indy]: <https://news.ycombinator.com/item?id=42600749>

[^rend3-gh]: GitHub, [BVE-Reborn/rend3](https://github.com/BVE-Reborn/rend3), 2026-12-11

[^rend3-hp]: GitHub, [John-Nagle/rend3-hp](https://github.com/John-Nagle/rend3-hp), 2026-12-11

[^renderling]: GitHub, [schell/renderling](https://github.com/schell/renderling), 2026-12-11

[^tiny-glade-wiki]: Wikipedia, [Tiny Glade](https://en.wikipedia.org/wiki/Tiny_Glade), 2026-12-11

[^gdext]: GitHub, [godot-rust/gdext](https://github.com/godot-rust/gdext), 2026-12-11

[^awgy-engines]: Are We Game Yet, [Engines](https://arewegameyet.rs/ecosystem/engines/), 2026-12-11
