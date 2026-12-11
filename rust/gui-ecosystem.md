# Rust GUI 생태계 지도

## 소개

Rust로 화면을 그리는 도구는 많고,
이름이 비슷해서 서로 다른 층의 것을 섞어 부르기 쉽다.
그래서 이 문서는 도구를 한 줄에 세워 순위를 매기지 않고,
먼저 하는 일의 층으로 가른 뒤 같은 층 안에서 접근 방식과 렌더링 기반으로 묶는다.
자료는 각 프로젝트의 저장소와 문서, crates.io 지표,
Linebender의 Raph Levien이 2026년 11월에 쓴 글,
2026년 8월의 실사용 설문 글, GPUI 상태 모델 비판 글, HN 토론이다.
지표는 모두 2026년 12월 11일 기준이다.

핵심은 세 가지다.
하층 부품(wgpu, Vello, winit, Parley, AccessKit 등)과 UI 프레임워크(egui,
Slint, GPUI 등)는 대체 관계가 아니라 의존 관계다.
프레임워크가 부품을 골라 쓰고, 같은 부품을 여러 프레임워크가 공유한다.
프레임워크끼리의 비교는 접근 방식이 같은 묶음 안에서 할 때 의미가 있다.
그리고 Rust GUI에는 아직 모두가 합의한 “지루한 기본 선택”이 없어서,
2026년 시점에는 목적에 따라 egui, Slint, GPUI(와 컴포넌트 키트),
Tauri나 Dioxus가 각자의 자리에서 쓸 만하다.

## 목차

- [소개](#소개)
- [GUI의 층](#gui의-층)
- [묶음으로 보는 지도](#묶음으로-보는-지도)
  - [세 가지 묶음](#세-가지-묶음)
  - [프레임워크의 접근 방식](#프레임워크의-접근-방식)
  - [렌더링 기반으로 묶기](#렌더링-기반으로-묶기)
  - [렌더링 기반이 플랫폼마다 다른 사례: GPUI](#렌더링-기반이-플랫폼마다-다른-사례-gpui)
- [프레임워크 하나씩 보기](#프레임워크-하나씩-보기)
  - [한눈에 보기](#한눈에-보기)
  - [egui](#egui)
  - [iced](#iced)
  - [Slint](#slint)
  - [Dioxus와 Blitz](#dioxus와-blitz)
  - [Tauri](#tauri)
  - [GPUI와 gpui-component](#gpui와-gpui-component)
  - [Xilem, Masonry, Vello, Parley](#xilem-masonry-vello-parley)
  - [Freya, Floem, Vizia, zgui](#freya-floem-vizia-zgui)
  - [libcosmic과 Makepad](#libcosmic과-makepad)
- [접근성과 입력기](#접근성과-입력기)
- [성능 논쟁: 갱신의 단위](#성능-논쟁-갱신의-단위)
- [공통 의존성과 위험](#공통-의존성과-위험)
- [선택 가이드](#선택-가이드)
- [비평](#비평)
  - [하나의 설문과 하나의 벤치마크에 기댄 비교](#하나의-설문과-하나의-벤치마크에-기댄-비교)
  - [별과 내려받기는 다른 것을 잰다](#별과-내려받기는-다른-것을-잰다)
  - [묶음의 경계는 흐리다](#묶음의-경계는-흐리다)
  - [빠르게 낡는 스냅숏](#빠르게-낡는-스냅숏)
- [인사이트](#인사이트)
  - [합의된 선택이 없는 것 자체가 현재 상태다](#합의된-선택이-없는-것-자체가-현재-상태다)
  - [공유 부품이 합의의 모양이다](#공유-부품이-합의의-모양이다)
  - [접근성이 사실상의 시험지다](#접근성이-사실상의-시험지다)
  - [결론을 바꿀 관찰](#결론을-바꿀-관찰)

## GUI의 층

GUI 도구 하나가 하는 일은 여러 층으로 나뉜다.
Linebender의 Xilem README는 이 층을 그대로 보여 준다.
Xilem과 Masonry는 창 생성에 winit, 2D 그래픽에 Vello와 wgpu,
글자에 Parley와 Fontique, 접근성에 AccessKit을 쓴다.[^xilem-gh]
위에 위젯 트리와 상태 관리(reactive 층)가 얹힌다.
그래서 도구를 고를 때는 어느 층의 무엇인지를 먼저 가려야 한다.
렌더링 도구를 고르는 일과 프레임워크를 고르는 일은 서로 다른 질문이다.

| 층               | 하는 일                              | 대표 crate                          |
| ---------------- | ------------------------------------ | ----------------------------------- |
| 창과 입력        | 창을 만들고 키보드와 마우스를 받는다 | winit                               |
| 그래픽스 API     | GPU에 명령을 보낸다                  | wgpu                                |
| 2D 렌더러        | 도형, 글자, 그라디언트를 그린다      | Vello, tiny-skia, Skia(`skia-safe`) |
| 글자 배치        | 글꼴 선택, 줄 나누기, 쌍방향 글자    | Parley, cosmic-text                 |
| 레이아웃         | 요소의 크기와 위치를 정한다          | taffy                               |
| 접근성           | 화면 낭독기에 요소 정보를 넘긴다     | AccessKit                           |
| 위젯과 상태 관리 | 버튼, 목록, 상태가 바뀔 때의 갱신    | egui, iced, Slint, GPUI, Xilem 등   |

아래 표는 이 층에 있는 crate의 최근 내려받기 수다.

| crate                        | 최신 버전     | 누적 내려받기 | 최근 내려받기 |
| ---------------------------- | ------------- | ------------- | ------------- |
| winit                        | 0.31.0-beta.5 | 7,424만       | 2,132만       |
| wgpu[^cr-wgpu]               | 31.0.1        | 6,123만       | 2,624만       |
| tiny-skia[^cr-tiny-skia]     | 0.12.0        | 8,792만       | 4,106만       |
| taffy[^cr-taffy]             | 0.16.1        | 2,519만       | 1,216만       |
| accesskit[^cr-accesskit]     | 0.25.2        | 4,306만       | 1,760만       |
| cosmic-text[^cr-cosmic-text] | 0.19.0        | 1,525만       | 695만         |
| parley[^cr-parley]           | 0.14.0        | 830만         | 533만         |
| skia-safe[^cr-skia-safe]     | 0.158.0       | 613만         | 234만         |
| vello[^cr-vello]             | 0.12.1        | 143만         | 58만          |

winit는 아직 0.31 베타다.[^cr-winit]
wgpu, taffy, accesskit, tiny-skia 같은 하층 crate가 많이
내려받히는 것은 상위 프레임워크 대부분이 이 부품을 공유한다는 뜻이다.
Raph Levien은 글자 배치(Parley)와 접근성(AccessKit)이 “사실상 해결된 기반”이
되었고 새 Rust UI 도구킷의 다수가 Parley를 쓴다고 썼다.[^next100]

## 묶음으로 보는 지도

### 세 가지 묶음

| 묶음                 | 하는 일                                         | 프로젝트                                                                          | 서로의 관계                                               |
| -------------------- | ----------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 하층 부품            | 창, 그래픽스, 2D 렌더링, 글자, 레이아웃, 접근성 | winit, wgpu, Vello, tiny-skia, Skia, Parley, cosmic-text, taffy, AccessKit        | 같은 층에서는 대안(Vello와 tiny-skia), 층 사이에서는 조합 |
| UI 프레임워크        | 위젯, 상태, 이벤트를 묶어 앱 화면을 만든다      | egui, iced, Slint, Dioxus, Tauri, GPUI, Xilem, Freya, Floem, Vizia, zgui, Makepad | 접근 방식이 같은 것끼리 직접 대안                         |
| 프레임워크 위의 키트 | 특정 프레임워크나 플랫폼 위의 컴포넌트와 규약   | gpui-component, libcosmic                                                         | 해당 프레임워크에 종속                                    |

wgpu는 이 가운데 하층 부품이다.
WebGPU 표준을 바탕으로 한 순수 Rust 그래픽스 API로, Vulkan, Metal,
Direct3D 12, OpenGL, WebGL2, WebGPU 위에서 GPU 자원과 셰이더를 다룬다.
Firefox, Servo, Deno의 WebGPU 통합에도 쓰인다.[^wgpu-gh]
wgpu 자체는 [wgpu](wgpu.md) 문서에서 따로 다뤘다.
GPUI는 UI 프레임워크 묶음에 들고, 아래 렌더링 기반 표에서 wgpu와 만난다.

### 프레임워크의 접근 방식

| 접근 방식             | 설명                                   | 프로젝트                               |
| --------------------- | -------------------------------------- | -------------------------------------- |
| 즉시 모드             | 프레임마다 UI를 처음부터 다시 구성한다 | egui                                   |
| Elm 구조              | 상태, 메시지, view, update로 나눈다    | iced, libcosmic                        |
| 선언형 DSL            | 별도 언어로 UI를 적는다                | Slint, Makepad                         |
| 웹 기술 하이브리드    | 웹 UI에 Rust 백엔드를 붙인다           | Tauri, Dioxus(웹뷰)                    |
| GPU 네이티브 retained | 유지하는 요소 트리를 GPU로 그린다      | GPUI, Floem, Xilem, Freya, Vizia, zgui |

직접 비교할 수 있는 것은 같은 줄 안의 프로젝트다.
예를 들어 GPUI의 대안은 wgpu가 아니라 Floem,
Xilem, Freya 같은 GPU 네이티브 retained 계열이다.
Masonry, Vello, Blitz는 프레임워크를 만들 재료로,
하층 부품과 프레임워크 사이에 걸친다.

### 렌더링 기반으로 묶기

| 렌더링 기반        | 프로젝트                                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| wgpu               | egui(`eframe` 기본), iced(`iced_wgpu`), Xilem와 Masonry(Vello), Floem, zgui, GPUI(Linux와 웹), libcosmic(iced 경유) |
| Skia               | Slint(선택), Freya, Vizia, Floem(선택)                                                                              |
| 자체 플랫폼 렌더러 | GPUI(macOS의 Metal, Windows의 Direct3D 11), Makepad                                                                 |
| 시스템 웹뷰        | Tauri, Dioxus(기본)                                                                                                 |
| 소프트웨어         | iced(`tiny-skia`), Slint                                                                                            |

wgpu를 쓰는 프로젝트가 가장 많지만 한 프로젝트가 한 기반만 쓰는 것은 아니다.
렌더링 기반을 고르는 방식이 프레임워크마다 달라서, GPUI가 좋은 사례가 된다.

### 렌더링 기반이 플랫폼마다 다른 사례: GPUI

GPUI README는 각 플랫폼의 그래픽 API(`Metal`, `DirectX 11`,
`wgpu`, WebAssembly)에 직접 그린다고 밝힌다.[^gpui-gh]
공식 문서의 플랫폼 장도 같은 그림이다.
macOS는 Metal로 그리고, Windows는 Win32 창과 Direct3D 11과
DirectWrite를 쓴다.[^gpui-macos][^gpui-windows]
Linux는 호환되는 Vulkan이나 OpenGL 어댑터를 주는 드라이버가 필요하고,
웹은 WebGPU나 WebGL2를 지원하는 브라우저가 필요하다.[^gpui-linux][^gpui-web]
Zed 저장소의 풀 리퀘스트 “gpui: Remove blade,
reimplement linux renderer with wgpu”는 2026년 2월 13일
병합되어 Linux 렌더러를 blade에서 wgpu로 바꿨다.[^zed-pr]
GPUI 저장소의 crate 이름에도 `gpui_renderer_wgpu`와 `gpui_renderer_d3d11`이 따로
있고, 저장소의 안내문서는 버그가 wgpu, Swash, cosmic-text 같은 의존성에 있으면
GPUI에서 우회하지 말고 상류에서 고치라고 적는다.[^gpui-agents]
Vello, tiny-skia, Skia 같은 다른 2D 렌더러를 쓰는 프레임워크와 달리,
GPUI는 자기 2D 장면 렌더러를 직접 갖는다.
Raph Levien은 GPUI의 2D 렌더링 엔진이 텍스트 편집기에는 잘 맞지만
Vello나 Skia급 렌더러에서 기대하는 전체 그라디언트,
블렌딩, 필터는 부족하다고 평했다.[^next100]
변경의 배경과 논의는
[GPUI Linux 렌더러의 wgpu 전환](../gpui/gpui-linux-wgpu-renderer.md)에,
플랫폼별 렌더러 구성은 [GPUI](../gpui/gpui.md)의 플랫폼 장에 있다.
wgpu의 주 버전 주기는 이런 프레임워크에 호환 변경으로 전파된다.
예를 들어 GPUI의 Unreleased 변경 목록에는
렌더러 crate 이름 바꾸기가 들어 있다.[^gpui-release-notes]

## 프레임워크 하나씩 보기

### 한눈에 보기

| 프로젝트                     | 모델                       | 그리기                    | 라이선스                 | 별     | 최근 릴리스           |
| ---------------------------- | -------------------------- | ------------------------- | ------------------------ | ------ | --------------------- |
| egui[^egui-gh]               | 즉시 모드                  | wgpu(`eframe` 기본)       | Apache-2.0, MIT          | 32.8k  | 0.38.0 (2026-12-01)   |
| iced[^iced-gh]               | Elm 구조                   | wgpu, tiny-skia           | MIT                      | 32.3k  | 0.14.0 (2025-12-07)   |
| Slint[^slint-gh]             | 선언형 DSL                 | femtovg, Skia, 소프트웨어 | GPLv3, 로열티 무료, 상용 | 24.9k  | v1.19.1 (2026-11-24)  |
| Dioxus[^dioxus-gh]           | React식 신호               | 웹뷰, 실험적 Blitz(Vello) | Apache-2.0               | 40.1k  | v0.7.12 (2026-12-10)  |
| Tauri[^tauri-gh]             | 웹 프런트엔드 + Rust       | 시스템 웹뷰               | Apache-2.0(GitHub)       | 113.6k | 3.0.0-alpha.6         |
| GPUI                         | entity와 view              | Metal, D3D11, wgpu        | Apache-2.0               | 4.6k   | 0.3.0 (2026-12-09)    |
| gpui-component[^gpuicomp-gh] | GPUI 위의 컴포넌트 키트    | GPUI                      | 표기 없음                | 22.3k  | v0.13.0 (2026-12-07)  |
| Xilem[^xilem-gh]             | 반응형 + Masonry 위젯 트리 | Vello, wgpu               | Apache-2.0               | 5.6k   | v0.5.0 (2026-12-03)   |
| Freya[^freya-gh]             | 자체 선언형 모델           | Skia                      | MIT                      | 3.5k   | v0.5.4 (2026-11-22)   |
| Floem[^floem-gh]             | 세밀한 신호                | wgpu(vger, Vello), Skia   | MIT                      | 4.4k   | v0.2.0 (2024-11-15)   |
| Vizia[^vizia-gh]             | 선언형 + 신호              | Skia                      | MIT                      | 2.4k   | 0.4.0 (2026-04-23)    |
| zgui[^zgui-gh]               | 신호 + CSS                 | wgpu                      | Apache-2.0               | 0.6k   | v0.1.0 (2026-10-15)   |
| Makepad[^makepad-gh]         | 자체 DSL                   | 자체 GPU 렌더링           | MIT                      | 7.7k   | crate 1.0.0 (2025-05) |
| libcosmic[^libcosmic-gh]     | iced 기반 COSMIC 도구킷    | iced(wgpu)                | MPL-2.0                  | 1.0k   | crates.io 미게시      |

저장소 지표는 각 프로젝트의 GitHub 페이지 기준이다.
iced의 최근 릴리스가 2025년 12월이고
Floem의 최근 릴리스가 2024년 11월이라는 점은 눈여겨볼 만하다.
Dioxus 0.8.0-alpha.4, Tauri 3.0.0-alpha.6,
Freya 0.6.0-alpha.4가 crates.io에 올라 있어 세 프로젝트 모두 다음 주
버전을 준비 중이다.[^cr-dioxus][^cr-tauri][^cr-freya]

### egui

egui는 즉시 모드 GUI 라이브러리이고 웹과 네이티브에서 모두 돌며
게임 엔진에도 끼워 넣을 수 있다고 README가 밝힌다.[^egui-gh]
공식 프레임워크 `eframe`은 웹, Linux, Mac, Windows, Android용 앱을 지원한다.
README의 예제는 이 모델이 얼마나 짧은지 보여 준다.

```rust
ui.heading("My egui Application");
ui.horizontal(|ui| {
    ui.label("Your name: ");
    ui.text_edit_singleline(&mut name);
});
ui.add(egui::Slider::new(&mut age, 0..=120).text("age"));
if ui.button("Increment").clicked() {
    age += 1;
}
ui.label(format!("Hello '{name}', age {age}"));
```

2026년 설문 글에 따르면 `eframe`의 기본 렌더링 backend가
0.34에서 glow에서 `egui-wgpu`로 바뀌었다.[^survey]
같은 설문 글은 egui를 입력기와 접근성이 모두 제대로
돌아가는 소수의 선택지로 평가했다.[^survey]
Tritium은 한 법률 문서 편집기를 egui에서 Slint로 옮기다가 4주 뒤 중단하고,
egui를 유지하며 UI를 얇은 클라이언트로 바꾸기로 했다.[^tritium]

### iced

iced는 Elm에서 영감을 받은 단순함과 타입 안전을 앞세운 GUI 라이브러리다.
상태(State), 메시지(Messages), 화면 논리(View logic), 갱신 논리(Update
logic) 네 개념으로 UI를 나누고, 렌더러는 `iced_wgpu`(Vulkan, Metal,
DX12)와 소프트웨어 대안 `iced_tiny_skia` 두 가지를 기본 제공한다.[^iced-gh]
README는 iced가 아직 실험적 소프트웨어라고 적는다.
Raph Levien은 mainline iced가 아직 접근성을 지원하지 않는다고
썼고,[^next100] 설문 글도 iced에서 입력기는 되지만
화면 낭독기는 창의 내용을 읽지 못한다고 보고했다.[^survey]

### Slint

Slint는 `.slint`라는 선언형 마크업 언어로 UI를 적고 Rust,
C++, JavaScript, Python의 로직과 이어 붙이는 도구킷이다.
데스크톱에서 Android와 iOS로, 임베디드 Linux와 STM32, ESP32,
RP2040 같은 마이크로컨트롤러까지 확장한다고 README가 밝힌다.[^slint-gh]
렌더러는 OpenGL ES 2.0의 femtovg, Skia,
소프트웨어 렌더러 중 고를 수 있다.[^slint-gh]
라이선스는 로열티 무료 라이선스로 독점 소프트웨어를 만드는 길, GPLv3로 오픈
소스를 만드는 길, 상용 라이선스를 사는 길 세 가지 중 하나를 고른다.[^slint-gh]
설문 글은 Slint를 입력기와 화면 낭독기가
모두 동작하는 두 승자 중 하나로 꼽았다.[^survey]
HN에서 dafelst는 Slint가 Qt 출신이 만든 자금 있는 팀의 프로젝트이고
DSL 방식이 레이아웃과 데이터 바인딩을 쉽게 하며
데스크톱에서 Skia를 바로 쓴다고 장점을 들었다.[^dafelst]

### Dioxus와 Blitz

Dioxus는 웹, 데스크톱, 모바일을 하나의 코드베이스로
만드는 풀스택 앱 프레임워크다.[^dioxus-gh]

```rust
fn app() -> Element {
    let mut count = use_signal(|| 0);
    rsx! {
        h1 { "High-Five counter: {count}" }
        button { onclick: move |_| count += 1, "Up high!" }
        button { onclick: move |_| count -= 1, "Down low!" }
    }
}
```

데스크톱 화면은 기본적으로 웹뷰가 그리고, 같은 조직의 Blitz가
HTML과 CSS를 렌더링하는 모듈형 엔진으로서 Vello 렌더러 위에서
`dioxus-native`로 네이티브 렌더링을 제공한다.[^dioxus-gh][^blitz-gh]
Blitz는 베타이고, 잘 알려진 JS 없는 웹사이트를 상당수 그릴 수 있지만
버그와 빠진 기능도 많다고 README가 밝힌다.[^blitz-gh]
설문 글은 Dioxus의 개발 속도가 늦어진 듯하고 팀이 Blitz로
무게를 옮긴 것으로 보인다는 보고가 있다고 적었다.[^survey]
Raph Levien은 Dioxus의 글자 배치 투자가
Parley 발전에 기여했다고 언급했다.[^next100]

### Tauri

Tauri는 어떤 프런트엔드 프레임워크든 HTML, JS,
CSS로 컴파일되면 UI로 쓰고 백엔드는 Rust 바이너리로 만드는 방식이다.
창은 `tao`, 웹 렌더링은 WRY가 맡아 시스템 웹뷰를 쓰고, 앱 번들러, 자동 업데이터,
시스템 트레이, 알림이 내장되어 있다고 README가 설명한다.[^tauri-gh]
Windows 10 이상, macOS 10.15 이상, Linux(webkit2gtk),
iOS, Android를 지원한다.[^tauri-gh]
설문 글은 Tauri가 Electron보다 작지만 웹뷰의 높은 메모리와
프런트엔드와 백엔드 사이 IPC 마찰을 그대로 물려받는다고
지적했고, 타입 안전 IPC를 위해 tauri-specta를 소개했다.[^survey]
Tauri는 Rust GUI 프레임워크와 같은 줄에 두면 위험하다는 것이 설문 글의 입장이다.
웹 UI를 고르는 것은 상태 관리를 프런트엔드에
두기로 하는 근본적인 갈림길이기 때문이다.[^survey]
관련 문서는 [Tauri](tauri.md)에 있다.

### GPUI와 gpui-component

GPUI는 [GPUI](../gpui/gpui.md) 문서에서 따로 다뤘다.
요약하면 entity와 view와 `cx.notify()`로 상태를 다루고
Tailwind식 메서드로 스타일하는 프레임워크이며,
2026년 12월 9일 독립 저장소로 옮기고 0.3.0이 나왔다.[^gpui-gh]
기본 텍스트 입력이 없어서 설문 글의 필자는 780줄짜리 입력 예제를
복사해 써야 했고, 입력기에서 글자를 쓰고 지우고
다시 쓰면 배열 범위 오류로 종료되는 문제를 겪었다고 보고했다.[^survey]
같은 글은 gpui-component를 붙이면 입력기와 화면 낭독기가 모두 동작한다고
추가했고, 이 키트를 GPUI를 Zed 밖에서 쓰는
사실상 올바른 방법으로 본 커뮤니티 반응도 전했다.[^survey]
gpui-component는 75개 이상의 컴포넌트, WebAssembly,
AccessKit 접근성, UI 통합 테스트, 가상 스크롤 데이터 테이블,
코드 편집기, 도킹 레이아웃을 제공한다고 한다.[^gpuicomp-gh]
GPUI Kit 쪽 이야기는 [GPUI Kit](../gpui/gpui-kit.md)에 있다.

### Xilem, Masonry, Vello, Parley

Linebender 프로젝트는 “하나의 큰 프레임워크”보다 분리된 부품을 지향한다.
Masonry는 유지되는 위젯 트리와 이벤트와 갱신 처리를
제공하는 기반 crate이고, Xilem은 그 위에 React, SwiftUI,
Elm에서 영감을 받은 반응형 층을 얹은 프레임워크다.[^xilem-gh]
Xilem의 반응형 층은 어느 요소를 제어하는지와
독립적으로 설계되어 DOM용과 Masonry용 두 구현이 있고,
Masonry는 위의 반응형 층과 언어에 독립적이다.[^next100]
Vello는 고성능 2D 벡터 렌더러이고 CPU 전용인 Vello CPU,
GPU를 쓰되 compute 셰이더가 필요 없는 Vello GPU,
원래의 compute 중심 렌더러 세 가지 구현을 갖는다.[^vello-gh]
설문 글은 Masonry에서 입력기와 화면 낭독기가 모두 동작한다고
보고했고, Xilem은 Masonry의 글꼴 지정을 노출하지 않아 입력창에서
CJK 글자가 안 나온다고 지적했다.[^survey]
Xilem README는 이를 실험적 아키텍처로 소개한다.[^xilem-gh]

### Freya, Floem, Vizia, zgui

이 네 프로젝트는 GPU로 그리는 선언형 retained 계열이다.
Freya는 Dioxus의 네이티브 렌더링 틈새에서 출발했지만
지금은 자체 GUI 모델을 쓰고 렌더링은 Skia가 맡는다.[^freya-gh][^survey]
Floem은 Lapce 편집기의 UI 프레임워크이고 `RwSignal`과 같은
세밀한 신호로 갱신하며 wgpu(vger나 Vello)나 Skia로 그린다.
README는 v1까지 호환이 깨지는 변경이 있을 수 있다고 한다.[^floem-gh]

```rust
use floem::prelude::*;

fn main() {
    floem::launch(counter_view);
}

fn counter_view() -> impl IntoView {
    let mut counter = RwSignal::new(0);
    Stack::horizontal((
        Button::new("Increment").action(move || counter += 1),
        Label::derived(move || format!("Value: {counter}")),
        Button::new("Decrement").action(move || counter -= 1),
    ))
    .style(|s| s.size_full().items_center().justify_center().gap(10))
}
```

Vizia는 순수 Rust로 선언하고 Skia로 그리며
AccessKit 접근성과 fluent 번역을 갖춘다.[^vizia-gh]
zgui는 2026년 8월에 시작한 실험적 프레임워크로,
Leptos의 `reactive_graph` 신호와 Stylo의 실제 CSS와 wgpu 렌더링을 결합하고
웹뷰나 HTML이나 JavaScript는 쓰지 않는다고 소개한다.[^zgui-gh]
설문 글은 Freya에서 입력기는 되지만 화면 낭독기가 안 되고,
Floem에서는 둘 다 안 되며, Vizia에서는 화면 낭독기를 켜면 프로그램이
종료되는 문제를 겪었다고 보고했다.[^survey]

### libcosmic과 Makepad

libcosmic은 COSMIC 데스크톱의 앱과 애플릿을
만들기 위한 iced 기반 도구킷이고 MPL-2.0이다.[^libcosmic-gh]
템플릿, Flatpak 식별자 규칙,
COSMIC 상표 정책까지 갖춘 플랫폼 전용 도구킷이라서 범용 선택지는 아니다.
Makepad는 자체 DSL과 GPU 렌더링으로 네이티브와 웹(wasm)을 겨냥하고,
README는 AI 가속 개발 환경이자 3D 렌더러와
AI 백엔드까지 갖춘 플랫폼이라고 소개한다.[^makepad-gh]
설문 글은 Makepad의 예제와 crates.io 버전이 어긋나 있고
문서가 없다고 보고했다.[^survey]

## 접근성과 입력기

화면 낭독기와 한중일 입력기는 GUI 프레임워크의 숨은 난이도다.
2026년 8월 설문 글은 같은 작업(입력창에서 QR 코드를 만드는 앱)을
macOS에서 각 라이브러리로 구현하고 입력기와 접근성을 표로 정리했다.
아래는 이 문서에서 다루는 프로젝트의 결과다.

| 프로젝트       | 입력기                     | 접근성(화면 낭독기)       |
| -------------- | -------------------------- | ------------------------- |
| egui           | 정상(CJK 글꼴 직접 설정)   | 정상                      |
| Slint          | 정상                       | 정상                      |
| GPUI Component | 정상                       | 정상(`text!` 매크로 필요) |
| Dioxus(웹뷰)   | 정상                       | 정상                      |
| Tauri          | 정상                       | 정상                      |
| Masonry        | 정상(CJK 글꼴 직접 지정)   | 정상                      |
| Xilem          | 정상(글꼴 지정 불가)       | 정상                      |
| iced           | 정상                       | 없음                      |
| Freya          | 정상                       | 없음                      |
| Floem          | 없음                       | 없음                      |
| Vizia          | 정상                       | 켜면 종료                 |
| GPUI           | 일부(종료 사례)            | 연결 방법을 못 찾음       |
| Makepad        | 일부(조합 중 글자 안 보임) | 없음                      |

표는 한 사람이 한 작업을 한 컴퓨터(macOS)에서 시험한 주관적 평가이고
필자도 복잡한 앱에서 같은 결과가 나온다는 보장은 없다고 말한다.[^survey]
필자의 결론은 Slint와 egui(그리고 추가로 GPUI Component)를
쓰겠다는 것이고, Cushy, Freya, Floem, iced, Relm4,
Xilem은 입력기나 접근성의 부족으로 우승권 바로 아래에 두었다.[^survey]
Raph Levien은 AccessKit이 이제 단단한 기반이지만 “좋은 통합과 체크박스 채우기는
다르다”고 경고했고, egui는 접근성을 켜면 매 프레임 트리를 만들고
비교해야 해서 즉시 모드의 장점이 줄어드는 문제가 있다고 지적했다.[^next100]

## 성능 논쟁: 갱신의 단위

Zortax의 글 「A Critique of GPUI」는
UI를 값 하나가 바뀔 때 무엇이 다시 실행되느냐로 나눈다.
즉시 모드(egui)는 다음 프레임에 모든 UI 코드를, Elm(iced)은 view 전체와 비교를,
뷰 기반(GPUI)은 캐시 없는 모든 view를, 신호 기반(Freya, Floem,
zgui)은 값을 읽은 컴포넌트나 클로저만 다시 실행한다.[^zortax]
같은 글의 측정은 3,000행에서 라벨 하나를 바꾸는 데 GPUI(행마다 캐시 view)가
8.4ms, iced가 7.3ms, egui는 작은 편집 하나에 약 32ms(접근성을 끄면 약 19ms),
Slint는 약 3만 개 항목을 순회하며 172ms,
필자의 zgui는 0.69ms가 걸렸다는 것이다.[^zortax]
다만 필자는 GPUI의 Linux 렌더러를 wgpu로 옮긴 기여자이고
벤치마크 하네스를 만들었으며 zgui를 개발한다고 밝혔고, 측정은 한 대의
컴퓨터에서 한 것이며 각 프레임워크 관리자가 검토하지 않았다.[^zortax]
HN에서는 x-complexity가 이 글을 비평의 모양을 한 홍보로 읽었고,[^zortax-hn]
virtualritz는 대부분의 앱에는 복잡한 UI가 없고
egui로 만든 50만 줄 규모의 자기 앱도 잘 돌아간다고 했다.[^virtualritz]
Raph Levien의 글도 즉시 모드가 “처음 90%는 쉽지만
나머지 90%를 어렵게 한다”고 걱정하면서, egui를 쓰는
ArtCraft 앱이 매우 빠르다는 반론이 HN에 있다.[^next100][^raincole]

## 공통 의존성과 위험

프레임워크를 바꿔도 하층의 문제는 따라온다.
Tritium은 egui에서 Slint로 옮기려 했지만, 웹뷰를 쓰지 않는
프레임워크는 모두 winit에 기댄다고 보았고 macOS에서 파일 열기 위임을 못 받는
문제의 수정이 winit 0.31에 들어 있다는 점 때문에 이전을 중단했다.[^tritium]
GPUI는 자체 플랫폼 계층을 쓰므로 이 목록에서 예외다.[^gpui-macos]
winit 0.31은 2026년 12월에도 베타다.[^cr-winit]
이처럼 윈도잉(winit), 그래픽스(wgpu), 글자(Parley, cosmic-text),
접근성(AccessKit)의 변화가 여러 프레임워크에 동시에 전파된다.
GPUI의 Unreleased 변경에 AccessKit 0.24에서 0.25로의 갱신과
렌더러 crate 이름 변경이 같이 들어 있는 것도 그 사례다.[^gpui-release-notes]

## 선택 가이드

아래 표는 위 근거를 용도별로 정리한 것이고, 순위가 아니라 출발점이다.

| 만들려는 것                                        | 먼저 볼 후보                      | 근거와 조건                                                              |
| -------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------ |
| 개발 도구, 디버그 화면, 게임 안의 UI               | egui                              | 가장 많이 쓰이고 입력기와 접근성이 되며 게임 엔진에 끼워 넣을 수 있다    |
| 디자이너와 협업하는 상용 앱, 임베디드, 모바일      | Slint                             | DSL과 미리보기 도구, 데스크톱에서 마이크로컨트롤러까지, 세 가지 라이선스 |
| 편집기급 데스크톱 앱, 앱 로직이 이미 Rust          | GPUI와 gpui-component             | 큰 목록과 사용자 지정 레이아웃이 검증되어 있다. 호환이 깨지는 0.x        |
| Rust만으로 Elm식 데스크톱 앱, 접근성이 필수가 아님 | iced                              | 단순한 구조와 `wgpu`, `tiny-skia`. 접근성이 없다                         |
| 웹 기술과 Rust를 함께, 작은 설치 파일              | Tauri 또는 Dioxus                 | 웹뷰의 메모리와 IPC 마찰을 받아들일 때. 둘 다 다음 주 버전을 준비 중     |
| 프레임워크나 렌더러를 직접 만듦                    | Masonry, Vello, Parley, AccessKit | 부품이 분리되어 있고 입력기와 접근성이 기본 제공이다                     |
| Linux COSMIC 앱                                    | libcosmic                         | iced 기반이며 COSMIC 전용                                                |
| 프레임워크 없이 그래픽스를 직접 다룸               | wgpu(하층 부품)                   | UI가 필요하면 위의 프레임워크를 조합하거나 자체 렌더러를 만든다          |

HN에서 nicoburns는 egui, iced, Slint, Dioxus Native, Freya,
Floem, Vizia를 crates.io 내려받기 수와 함께 열거하고,
GPUI는 Zed의 쓰임새에 좁게 맞춰진 프레임워크라고 평했다.[^nicoburns]
slopinthebag는 GPUI가 빠르지도 접근 가능하지도 않다고 했고,[^slopinthebag]
swiftcoder는 UI 안에 3D 렌더링 컨텍스트를 넣는 일을 지원하는
Rust 도구킷이 없어 Tauri와 HTML 캔버스와 WebGL을 썼다고 했다.[^swiftcoder]

## 비평

### 하나의 설문과 하나의 벤치마크에 기댄 비교

이 문서의 접근성 표는 한 사람의 macOS 시험이고,
성능 숫자는 경쟁 프레임워크 개발자의 자체 측정이다.
두 자료 모두 필자가 한계를 밝히고 있지만, 그 한계는 결론의 확신에도 적용된다.
예를 들어 GPUI의 입력기 종료 사례는 개별 버그일 수 있고,
같은 글은 GPUI Component를 붙이면 해소된다고 적었다.
이 문서가 쓰는 설문은 macOS 한 환경이다.

### 별과 내려받기는 다른 것을 잰다

Tauri의 별 11만 3천 개는 Rust GUI 프레임워크가
아니라 웹 기반 앱 도구가 받는 관심을 포함한다.
crates.io 내려받기에서 egui(최근 1,268만)가 iced(105만)와 Slint(150만)의 열 배
안팎인 것은 egui가 `eframe` 외에 게임 엔진과 도구에 끼워 쓰이기 때문일 수 있고,
내려받기가 곧 데스크톱 앱 수는 아니다.[^cr-egui][^cr-iced][^cr-slint]
gpui-component의 최근 내려받기 104만은 GPUI 자체의
44만보다 크다.[^cr-gpui][^cr-gpui-component]
이는 키트가 GPUI를 가리키는 의존성이거나 CI에서 반복 내려받는
경우일 수 있으므로, 사용자 수로 읽으면 과대평가가 될 수 있다.

### 묶음의 경계는 흐리다

이 문서의 묶음은 이해를 돕는 분류이고 프로젝트의 경계가 늘 분명하지는 않다.
Dioxus는 웹뷰 하이브리드이면서 Blitz로 네이티브 렌더링을 시도하고,
Freya는 Dioxus에서 출발했지만 자체 모델로 갈라졌다.
GPUI는 프레임워크이면서 gpui-component 같은 키트 없이는 기본 텍스트 입력이 없다.
묶음은 비교의 출발점이지 선택의 규칙이 아니다.

### 빠르게 낡는 스냅숏

2026년 2월의 Tritium 글은 GPUI를 Zed가 오픈 소스 활동으로서 포기했다고
서술했지만, 12월 9일 독립 저장소가 생겼다.[^tritium][^gpui-gh]
설문 글이 쓰인 8월에서 다섯 달 사이에도 Dioxus와
Tauri와 Freya가 새 주 버전 알파에 들어갔다.
이 문서의 표도 몇 달 안에 달라질 것이다.

## 인사이트

### 합의된 선택이 없는 것 자체가 현재 상태다

설문 글은 “아직 보편적으로 합의된 지루한 선택은 없다”고 결론을 맺고, Raph
Levien은 앞으로 여러 시도가 폭발적으로 늘 것이라고 예측했다.[^survey][^next100]
이 시점의 선택은 최선의 하나를 찾는 일이 아니라 앱의 성격(편집기인가,
도구인가, 제품 UI인가)에 맞는 한 자리를 고르는 일이다.

### 공유 부품이 합의의 모양이다

프레임워크는 갈라지지만 winit, wgpu,
AccessKit, Parley, taffy 같은 부품은 공유된다.
GPUI가 Linux에 wgpu를 도입하고, eframe이 기본을 wgpu로 바꾸고, Xilem과 Blitz가
Vello를 쓰는 것은 같은 방향이다.[^zed-pr][^survey][^xilem-gh][^blitz-gh]
고르는 프레임워크가 어떤 부품에 기대는지를 알면,
하층의 한 번의 변경이 어디까지 번지는지를 예측할 수 있다.

### 접근성이 사실상의 시험지다

입력기와 화면 낭독기는 데모에 보이지 않는 곳에서 프레임워크의 완성도를 가른다.
같은 작업에서 egui, Slint, GPUI Component, Masonry가 통과하고 iced,
Freya, Floem이 걸린다는 보고는 기능 목록보다 더 믿을 만한 구분선이다.
접근성을 처음부터 넣은 구조(Masonry, AccessKit 연동)와
나중에 붙인 구조의 차이는 도입 뒤에 비용으로 돌아온다.

### 결론을 바꿀 관찰

GPUI가 안정판 1.0과 기본 텍스트 입력을 내놓는지, iced가 접근성을 지원하는지,
Dioxus의 네이티브(Blitz) 렌더링이 베타를 벗어나는지,
winit 0.31이 정식으로 나오는지가 다음 관찰 지점이다.
접근성과 입력기를 Windows와 Linux에서도 같은 작업으로
비교하는 독립 설문이 나오면 이 문서의 표를 가장 크게 바꿀 것이다.

---

[^wgpu-gh]: GitHub, [gfx-rs/wgpu](https://github.com/gfx-rs/wgpu), 2026-12-11

[^gpui-gh]: GitHub, [zed-industries/gpui](https://github.com/zed-industries/gpui), 2026-12-11

[^gpui-macos]: GitHub, [macOS (zed-industries/gpui docs)](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/macos.md), 2026-12-11

[^gpui-windows]: GitHub, [Windows (zed-industries/gpui docs)](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/windows.md), 2026-12-11

[^gpui-linux]: GitHub, [Linux (zed-industries/gpui docs)](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/linux.md), 2026-12-11

[^gpui-web]: GitHub, [Web (zed-industries/gpui docs)](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/web.md), 2026-12-11

[^gpui-agents]: GitHub, [Working on GPUI](https://github.com/zed-industries/gpui/blob/main/AGENTS.md), 2026-12-11

[^gpui-release-notes]: GitHub, [Release Notes (zed-industries/gpui)](https://github.com/zed-industries/gpui/blob/main/RELEASE_NOTES.md), 2026-12-11

[^zed-pr]: GitHub, [gpui: Remove blade, reimplement linux renderer with wgpu (zed-industries/zed #46758)](https://github.com/zed-industries/zed/pull/46758), 2026-02-13

[^egui-gh]: GitHub, [emilk/egui](https://github.com/emilk/egui), 2026-12-11

[^iced-gh]: GitHub, [iced-rs/iced](https://github.com/iced-rs/iced), 2026-12-11

[^slint-gh]: GitHub, [slint-ui/slint](https://github.com/slint-ui/slint), 2026-12-11

[^dioxus-gh]: GitHub, [DioxusLabs/dioxus](https://github.com/DioxusLabs/dioxus), 2026-12-11

[^blitz-gh]: GitHub, [DioxusLabs/blitz](https://github.com/DioxusLabs/blitz), 2026-12-11

[^tauri-gh]: GitHub, [tauri-apps/tauri](https://github.com/tauri-apps/tauri), 2026-12-11

[^gpuicomp-gh]: GitHub, [longbridge/gpui-component](https://github.com/longbridge/gpui-component), 2026-12-11

[^xilem-gh]: GitHub, [linebender/xilem](https://github.com/linebender/xilem), 2026-12-11

[^vello-gh]: GitHub, [linebender/vello](https://github.com/linebender/vello), 2026-12-11

[^freya-gh]: GitHub, [marc2332/freya](https://github.com/marc2332/freya), 2026-12-11

[^floem-gh]: GitHub, [lapce/floem](https://github.com/lapce/floem), 2026-12-11

[^vizia-gh]: GitHub, [vizia/vizia](https://github.com/vizia/vizia), 2026-12-11

[^zgui-gh]: GitHub, [zortax/zgui](https://github.com/zortax/zgui), 2026-12-11

[^makepad-gh]: GitHub, [makepad/makepad](https://github.com/makepad/makepad), 2026-12-11

[^libcosmic-gh]: GitHub, [pop-os/libcosmic](https://github.com/pop-os/libcosmic), 2026-12-11

[^survey]: wybxc, [A 2026 Survey of Rust GUI Libraries](https://blog.wybxc.cc/blog/rust-gui-survey-2026/), 2026-08-22

[^next100]: Linebender, [Advice for the next 100 Rust GUIs](https://linebender.org/blog/next-100-guis/), 2026-11-21

[^zortax]: Zortax Blog, [A Critique of GPUI](https://blog.zortax.de/posts/a-critique-of-gpui), 2026-11-08

[^tritium]: Tritium, [Thanks for All the Frames: Rust GUI Observations](https://tritium.legal/blog/desktop), 2026-02-12

[^cr-winit]: crates.io, [winit](https://crates.io/crates/winit), 2026-12-11

[^cr-wgpu]: crates.io, [wgpu](https://crates.io/crates/wgpu), 2026-12-11

[^cr-taffy]: crates.io, [taffy](https://crates.io/crates/taffy), 2026-12-11

[^cr-accesskit]: crates.io, [accesskit](https://crates.io/crates/accesskit), 2026-12-11

[^cr-tiny-skia]: crates.io, [tiny-skia](https://crates.io/crates/tiny-skia), 2026-12-11

[^cr-cosmic-text]: crates.io, [cosmic-text](https://crates.io/crates/cosmic-text), 2026-12-11

[^cr-parley]: crates.io, [parley](https://crates.io/crates/parley), 2026-12-11

[^cr-skia-safe]: crates.io, [skia-safe](https://crates.io/crates/skia-safe), 2026-12-11

[^cr-vello]: crates.io, [vello](https://crates.io/crates/vello), 2026-12-11

[^cr-egui]: crates.io, [egui](https://crates.io/crates/egui), 2026-12-11

[^cr-iced]: crates.io, [iced](https://crates.io/crates/iced), 2026-12-11

[^cr-slint]: crates.io, [slint](https://crates.io/crates/slint), 2026-12-11

[^cr-dioxus]: crates.io, [dioxus](https://crates.io/crates/dioxus), 2026-12-11

[^cr-tauri]: crates.io, [tauri](https://crates.io/crates/tauri), 2026-12-11

[^cr-freya]: crates.io, [freya](https://crates.io/crates/freya), 2026-12-11

[^cr-gpui]: crates.io, [gpui](https://crates.io/crates/gpui), 2026-12-11

[^cr-gpui-component]: crates.io, [gpui-component](https://crates.io/crates/gpui-component), 2026-12-11

[^dafelst]: <https://news.ycombinator.com/item?id=50595927>

[^nicoburns]: <https://news.ycombinator.com/item?id=50621681>

[^slopinthebag]: <https://news.ycombinator.com/item?id=50621267>

[^swiftcoder]: <https://news.ycombinator.com/item?id=50597328>

[^raincole]: <https://news.ycombinator.com/item?id=50597221>

[^zortax-hn]: <https://news.ycombinator.com/item?id=50422111>

[^virtualritz]: <https://news.ycombinator.com/item?id=50423361>
