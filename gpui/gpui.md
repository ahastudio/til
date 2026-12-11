# GPUI: Rust용 GPU 가속 UI 프레임워크

<https://gpui.rs/>

<https://docs.rs/gpui/latest/gpui/>

<https://github.com/zed-industries/gpui>

HN 토론: <https://news.ycombinator.com/item?id=50619103> (391점, 146개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50827147> (294점, 98개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50420857> (140점, 101개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=39119953> (50점, 8개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=46611940> (4점, 0개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=45530819> (2점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=38715>

GN 토론: <https://news.hada.io/topic?id=37752>

GN 토론: <https://news.hada.io/topic?id=36879>

## 소개

GPUI는 Rust로 데스크톱 앱과 웹 앱의 화면을 그리는 UI 프레임워크다.
Zed 편집기와 후속 제품 Delta를 만든 팀이 만들었고,
두 제품의 화면은 모두 GPUI가 그린다.[^blog]
프로젝트 홈페이지는 “8밀리초마다 새 프레임을 그린다”는 목표를 내걸고,
이 프레임워크를 “GPU에서 그리는 빠르고 가벼운 Rust 앱”의 도구로 소개한다.
README는 macOS, Windows, Linux에서 네이티브로 돌고
WebAssembly로 브라우저에서도 돌며 iOS는 실험적으로 지원한다고 적는다.

React와 Tailwind를 써 본 사람이라면 모양이 낯설지 않다.
화면은 상태에서 만든 element 트리로 선언하고,
이벤트 처리 코드는 같은 `render` 안에 둔다.
다만 가상 DOM(virtual DOM)과 훅(hook)은 없다.
상태는 평범한 Rust 구조체이고, 값을 바꾼 뒤 `cx.notify()`를
부르면 GPUI가 다음 프레임을 그린다.
스타일은 `div().flex().gap_3().px_3()`처럼 Tailwind 클래스와
비슷한 이름의 메서드를 이어 붙여 쓴다.

GPUI는 2026년 12월 9일에 Zed 저장소의 `crates/gpui`를
떠나 `zed-industries/gpui`라는 독립 저장소로 옮겼다.[^blog]
라이선스는 Apache-2.0이다.
2026년 12월 11일 기준으로 별 4,559개, 포크 146개, 열린 이슈와
풀 리퀘스트 266건이며, 커밋 6,137개와 기여자 458명(익명 포함)의 기록이 있다.
crates.io의 최신 버전은 2026년 12월 9일에 나온 0.3.0이고
누적 내려받기는 71만 회다.[^crates]
1.0 이전이라 릴리스마다 호환을 깨는 변경이 있을 수 있다.

처음 접하는 사람은 소개, 설치, 첫 앱, 핵심 개념,
테스트, 생태계 순으로 따라 읽을 수 있다.
이전의 경위와 Zed 쪽의 설명은
[GPUI 독립 저장소 이전](gpui-own-repository.md)에 따로 있다.

## 목차

- [소개](#소개)
- [한눈에 보기](#한눈에-보기)
  - [용어 사전](#용어-사전)
- [역사와 독립 저장소](#역사와-독립-저장소)
- [설치](#설치)
  - [요구 사항](#요구-사항)
  - [운영체제별 준비](#운영체제별-준비)
  - [crate 추가](#crate-추가)
- [첫 앱 만들기](#첫-앱-만들기)
  - [Hello, World](#hello-world)
  - [클릭하는 카운터](#클릭하는-카운터)
  - [실행 중 막힐 때](#실행-중-막힐-때)
- [핵심 개념](#핵심-개념)
  - [entity와 데이터 흐름](#entity와-데이터-흐름)
  - [context 고르기](#context-고르기)
  - [view와 element](#view와-element)
  - [스타일과 레이아웃](#스타일과-레이아웃)
  - [action과 key binding](#action과-key-binding)
  - [focus](#focus)
  - [비동기 작업](#비동기-작업)
- [테스트](#테스트)
- [접근성](#접근성)
- [플랫폼별 메모](#플랫폼별-메모)
  - [렌더러와 wgpu](#렌더러와-wgpu)
  - [macOS](#macos)
  - [Windows](#windows)
  - [Linux](#linux)
  - [웹](#웹)
  - [iOS와 그 밖의 플랫폼](#ios와-그-밖의-플랫폼)
- [예제 갤러리](#예제-갤러리)
  - [레이아웃과 글자](#레이아웃과-글자)
  - [입력과 focus](#입력과-focus)
  - [그리기, 이미지, 애니메이션](#그리기-이미지-애니메이션)
  - [창과 앱 동작](#창과-앱-동작)
- [생태계](#생태계)
  - [앱](#앱)
  - [라이브러리](#라이브러리)
  - [도구와 자료](#도구와-자료)
  - [함께 볼 문서](#함께-볼-문서)
- [버전 관리와 업그레이드](#버전-관리와-업그레이드)
- [기여와 커뮤니티](#기여와-커뮤니티)
- [비평](#비평)
  - [아직 1.0이 아니고 호환 변경이 잦다](#아직-10이-아니고-호환-변경이-잦다)
  - [접근성은 갖춰 가고 있지만 증명할 일이 남았다](#접근성은-갖춰-가고-있지만-증명할-일이-남았다)
  - [다른 Rust UI 프레임워크와의 비교](#다른-rust-ui-프레임워크와의-비교)
  - [wgpu 도입의 양면](#wgpu-도입의-양면)
  - [갱신 비용은 notify의 정밀도에 달려 있다](#갱신-비용은-notify의-정밀도에-달려-있다)
  - [컴포넌트의 라이선스는 프레임워크와 다를 수 있다](#컴포넌트의-라이선스는-프레임워크와-다를-수-있다)
  - [릴리스 간격과 문서의 시차](#릴리스-간격과-문서의-시차)
  - [메서드 체이닝 API는 호불호가 갈린다](#메서드-체이닝-api는-호불호가-갈린다)
- [인사이트](#인사이트)
  - [가장 큰 이용자가 만든 도구라는 점이 장점이자 위험이다](#가장-큰-이용자가-만든-도구라는-점이-장점이자-위험이다)
  - [선택의 기준은 UI의 종류가 아니라 앱 로직이 어디에 있느냐다](#선택의-기준은-ui의-종류가-아니라-앱-로직이-어디에-있느냐다)
  - [앱을 만드는 도구에서 에이전트가 읽는 도구로](#앱을-만드는-도구에서-에이전트가-읽는-도구로)
  - [결론을 바꿀 관찰](#결론을-바꿀-관찰)

## 한눈에 보기

| 항목        | 내용                                                                                                          |
| ----------- | ------------------------------------------------------------------------------------------------------------- |
| 플랫폼      | macOS, Windows, Linux, 웹. iOS는 실험적이다.[^doc-intro]                                                      |
| 라이선스    | Apache-2.0.[^doc-intro]                                                                                       |
| 버전        | 1.0 이전. 릴리스에 호환을 깨는 변경이 들어갈 수 있다. 최신은 0.3.0.[^doc-intro][^crates]                      |
| Rust        | 최신 stable. 최소 지원 버전(MSRV)은 보장하지 않는다.                                                          |
| 그리는 방식 | 플랫폼마다 다르다. macOS는 Metal, Windows는 Direct3D 11, Linux와 웹은 [wgpu](../rust/wgpu.md). 목표는 120fps. |
| 레이아웃    | flexbox와 grid. 스타일은 Tailwind식 메서드 호출.[^doc-examples]                                               |
| 상태        | entity와 `cx.notify()`. 가상 DOM과 훅은 없다.                                                                 |
| 접근성      | AccessKit으로 macOS, Windows UI Automation, Linux AT-SPI에 연결.[^doc-a11y]                                   |
| 테스트      | `#[gpui::test]`와 시뮬레이션 입력, 시드로 재현하는 무작위 테스트.[^doc-testing]                               |
| 제작자      | Zed와 Delta를 만든 팀. Zed와 Delta의 화면을 그린다.[^blog]                                                    |

### 용어 사전

처음 읽을 때 가장 걸리는 말들이다.
각 말은 아래 해당 절에서 풀어 쓴다.

| 용어        | 뜻                                                                         |
| ----------- | -------------------------------------------------------------------------- |
| entity      | GPUI가 소유하는 값 하나. `Entity<T>`라는 핸들로 접근한다                   |
| view        | `Render`를 구현한 entity. 프레임마다 element 트리를 만든다                 |
| element     | 화면을 이루는 노드. `div()` 같은 기본 element와 직접 만드는 element가 있다 |
| context     | 상태와 서비스에 접근하는 통로. `App`, `Context<T>`, `Window` 등            |
| action      | 이름 붙은 명령. 키 입력, 메뉴, 코드에서 같은 action을 낼 수 있다           |
| key binding | 키 입력과 action을 잇는 대응                                               |
| focus       | 키보드 입력이 시작되는 element. 한 창에 하나만 있다                        |
| executor    | 포그라운드와 백그라운드 task를 돌리는 스케줄러                             |

## 역사와 독립 저장소

| 날짜          | 일                                                                                           |
| ------------- | -------------------------------------------------------------------------------------------- |
| 2024-01-24    | HN에 GPUI 홈페이지가 올라와 50점을 받았다.                                                   |
| 2025-05-11    | Zed 저장소 토론에서 GPUI를 따로 떼어 달라는 요청이 열렸다.[^discussion]                      |
| 2025-10-09~22 | crates.io에 0.2.0, 0.2.1, 0.2.2가 나왔다.[^crates-versions]                                  |
| 2026-11-23    | “GPUI is getting its own repository”가 HN에 올라 391점을 받았다.                             |
| 2026-12-09    | 독립 저장소로 이전, 0.3.0 게시, Apache-2.0, 새 사이트 gpui.rs 공개.[^blog][^crates-versions] |

Zed 저장소의 토론에서 한 사용자는 GPUI를 따로 떼면 이슈가
Zed 저장소를 어지럽히지 않고, 별을 받아 인기를 보여 주며,
초기 버전도 크레이트로 낼 수 있다고 제안했다.[^discussion]
다른 사용자는 팀에 GPUI를 Zed의 목적 밖에서 유지할 자원이 없을 것이라고
추측하며 커뮤니티 포크 gpui-ce를 알렸다.[^discussion]
HN 이전 발표 스레드에서 nixosbestos는 예전에 별도 저장소였다가 Zed에 흡수되었고
커뮤니티 포크가 생겼는데 어떻게 되느냐고 물었다.[^nixosbestos]
Ciantic은 포크는 관리되지 않았고 `gpui-kit`과 `gpui-unofficial` 같은
프로젝트가 공식 저장소 위에서 만들어졌으므로 공식 저장소가
하나 생기면 상황이 분명해진다고 답했다.[^ciantic]
guipsp는 GPUI가 몇 달 전 별도 구성 요소로 존재하지 않게 되어 커뮤니티 포크가
필요했던 것이 아니냐고 물었고, TheCoreh는 이번 발표가 그 결정을
되돌려 독립 프로젝트로 만드는 것이라고 답했다.[^guipsp][^thecoreh]

Zed의 설명은 [GPUI 독립 저장소 이전](gpui-own-repository.md)에 있다.
요지는 Zed와 Delta도 외부 사용자처럼 새 저장소에서 GPUI를 가져다 쓰고,
Zed가 핵심의 병합 권한을 가지며, 버그 수정과 문서와 예제는 언제든 받고
새 핵심 기능은 토론부터 시작해야 한다는 것이다.[^blog]

## 설치

### 요구 사항

[rustup](https://rustup.rs/)으로 최신 stable Rust를 설치하고
기본값으로 둔다.[^doc-install]

```sh
rustup update stable
rustup default stable
```

### 운영체제별 준비

| 운영체제 | 준비할 것                                                                             |
| -------- | ------------------------------------------------------------------------------------- |
| macOS    | 전체 Xcode(Metal 셰이더 도구용)와 명령줄 도구를 설치하고 Xcode를 선택한다.            |
| Windows  | Visual Studio의 C++ 데스크톱 개발 워크로드(MSVC)와 Windows 10/11 SDK                  |
| Linux    | 배포판의 개발 패키지, Fontconfig, Wayland와 X11 라이브러리, Vulkan 로더, GPU 드라이버 |

macOS에서는 다음 명령으로 Xcode가
Metal 컴파일러를 찾을 수 있는지 확인한다.[^doc-macos]

```sh
sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer
sudo xcodebuild -license accept
xcrun --sdk macosx metal --version
xcrun --sdk macosx --find metallib
```

Linux의 Debian과 Ubuntu에서는 다음 패키지를 설치한다.
Fedora의 `dnf`와 Arch의 `pacman`용 명령도 문서에 있다.[^doc-linux]

```sh
sudo apt update
sudo apt install build-essential pkg-config libfontconfig-dev \
  libwayland-dev libxkbcommon-dev libxcb1-dev libxkbcommon-x11-dev libvulkan1
```

Windows에서는 개발자 PowerShell에서 `rustc -vV`의 `host`가
`x86_64-pc-windows-msvc`나 `aarch64-pc-windows-msvc`인지 보고,
`where.exe link.exe`의 첫 결과가 Visual Studio나
Build Tools 아래에 있는지 확인한다.[^doc-windows]

### crate 추가

프로젝트 폴더에서 다음 명령으로 두 crate를 추가한다.[^doc-install]

```sh
cargo add gpui gpui_platform --features gpui_platform/font-kit,gpui_platform/wayland,gpui_platform/x11
```

`gpui`는 UI 타입을, `gpui_platform`은 그 타입을 운영체제에 연결한다.
독립 실행 앱은 `gpui_platform::application()`으로
운영체제에 맞는 backend를 고른다.
앱 시작을 호출하는 쪽에 맡기는 라이브러리를
만든다면 `gpui`에만 의존하면 된다.[^doc-install]

| 운영체제 | `gpui_platform` 기능          | 메모                                                                                          |
| -------- | ----------------------------- | --------------------------------------------------------------------------------------------- |
| macOS    | `font-kit`                    | 글자를 그리는 데 필요하다. 없으면 자리만 차지하고 글자가 보이지 않는다.[^doc-troubleshooting] |
| Windows  | 없음                          | Win32와 DirectWrite를 쓴다.                                                                   |
| Linux    | `wayland`, `x11` 중 하나 이상 | 창을 열려면 필요하다. `font-kit`은 필요 없다.[^doc-linux]                                     |

선택 기능으로 화면 캡처 API인 `screen-capture`, element 검사기인 `inspector`,
테스트 API인 `test-support`가 있다.[^doc-install]
macOS에서 `runtime_shaders`를 켜면 빌드 때가
아니라 렌더러가 시작할 때 셰이더를 컴파일한다.[^doc-macos]

로컬 소스를 쓰려면 `gpui` 체크아웃을 앱 옆에 두고
경로 의존성으로 지정한다.[^doc-quickstart]

```toml
[dependencies]
gpui = { path = "../gpui/crates/gpui" }
gpui_platform = { path = "../gpui/crates/gpui_platform", features = ["font-kit", "wayland", "x11"] }
```

## 첫 앱 만들기

### Hello, World

새 프로젝트를 만들고 위 설치 단계를 마친 뒤 `src/main.rs`를 다음으로 바꾼다.
공식 빠른 시작의 예제다.[^doc-quickstart]

```rust
use gpui::{
    App, AppContext, Bounds, Context, IntoElement, ParentElement, QuitMode, Render, SharedString,
    Styled, TaskExt, Window, WindowBounds, WindowOptions, div, px, rgb, size,
};
use gpui_platform::application;

struct HelloWorld {
    text: SharedString,
}

impl Render for HelloWorld {
    fn render(&mut self, _window: &mut Window, _cx: &mut Context<Self>) -> impl IntoElement {
        div()
            .size_full()
            .flex()
            .justify_center()
            .items_center()
            .bg(rgb(0x505050))
            .border_1()
            .border_color(rgb(0x0000ff))
            .text_xl()
            .text_color(rgb(0xffffff))
            .child(format!("Hello, {}!", self.text))
    }
}

fn main() {
    application()
        .with_quit_mode(QuitMode::LastWindowClosed)
        .run(|cx: &mut App| {
            let bounds = Bounds::centered(None, size(px(500.0), px(500.0)), cx);
            cx.open_window(
                WindowOptions {
                    window_bounds: Some(WindowBounds::Windowed(bounds)),
                    ..Default::default()
                },
                |_, cx| {
                    cx.new(|_| HelloWorld {
                        text: "World".into(),
                    })
                },
            )
            .detach_and_log_err(cx);
            cx.activate(true);
        });
}
```

`cargo run`으로 실행하면 회색 바탕 가운데에 인사말이 보이는 창이 열린다.

| 코드                      | 하는 일                                                        |
| ------------------------- | -------------------------------------------------------------- |
| `application()`           | 운영체제에 맞는 GPUI 앱을 만든다.                              |
| `.run(...)`               | 이벤트 루프를 시작하고 시작 클로저에 `App` context를 넘긴다.   |
| `cx.open_window(...)`     | 창을 열기 시작하고 task를 돌려준다. 콜백이 루트 view를 만든다. |
| `cx.new(...)`             | entity를 만들어 루트 view로 쓴다.                              |
| `impl Render`             | view가 화면에 무엇을 그릴지 정한다.                            |
| `.detach_and_log_err(cx)` | task가 알아서 끝나게 두고, 창을 못 열면 오류를 기록한다.       |

### 클릭하는 카운터

다음 예제는 상태를 가진 view와 클릭 처리를 보여 준다.
같은 `main.rs`에서 `HelloWorld` 부분을 이 코드로
통째로 바꿔 실행한다.[^doc-quickstart]

```rust
use gpui::{
    App, AppContext, Bounds, Context, InteractiveElement, IntoElement, ParentElement, QuitMode,
    Render, StatefulInteractiveElement, Styled, TaskExt, Window, WindowBounds, WindowOptions, div,
    px, rgb, size,
};
use gpui_platform::application;

struct Counter {
    count: i32,
}

impl Render for Counter {
    fn render(&mut self, _window: &mut Window, cx: &mut Context<Self>) -> impl IntoElement {
        div()
            .flex()
            .flex_col()
            .gap_4()
            .bg(rgb(0x1e1e2e))
            .size_full()
            .justify_center()
            .items_center()
            .child(
                div()
                    .text_3xl()
                    .text_color(rgb(0xcdd6f4))
                    .child(self.count.to_string()),
            )
            .child(
                div()
                    .flex()
                    .gap_2()
                    .child(
                        div()
                            .id("decrement")
                            .px_4()
                            .py_2()
                            .bg(rgb(0x313244))
                            .hover(|style| style.bg(rgb(0x45475a)))
                            .rounded_md()
                            .cursor_pointer()
                            .text_color(rgb(0xcdd6f4))
                            .on_click(cx.listener(|counter, _, _, cx| {
                                counter.count -= 1;
                                cx.notify();
                            }))
                            .child("−"),
                    )
                    .child(
                        div()
                            .id("increment")
                            .px_4()
                            .py_2()
                            .bg(rgb(0x313244))
                            .hover(|style| style.bg(rgb(0x45475a)))
                            .rounded_md()
                            .cursor_pointer()
                            .text_color(rgb(0xcdd6f4))
                            .on_click(cx.listener(|counter, _, _, cx| {
                                counter.count += 1;
                                cx.notify();
                            }))
                            .child("+"),
                    ),
            )
    }
}

fn main() {
    application()
        .with_quit_mode(QuitMode::LastWindowClosed)
        .run(|cx: &mut App| {
            let bounds = Bounds::centered(None, size(px(300.0), px(200.0)), cx);
            cx.open_window(
                WindowOptions {
                    window_bounds: Some(WindowBounds::Windowed(bounds)),
                    ..Default::default()
                },
                |_, cx| cx.new(|_| Counter { count: 0 }),
            )
            .detach_and_log_err(cx);
            cx.activate(true);
        });
}
```

`count`는 `Counter` entity가 가지고 있어서 다시 그려도 값이 유지된다.
버튼은 ID가 있어야 클릭을 받을 수 있고,
`cx.listener`가 핸들러에 `&mut Counter`와 `Context`를 넘긴다.
값을 바꾼 뒤 `cx.notify()`를 불러야 화면이 다시 그려진다.[^doc-quickstart]

### 실행 중 막힐 때

공식 문서가 꼽는 대표 문제는 세 가지다.[^doc-troubleshooting]

| 증상                            | 원인과 조치                                                                                                                                           |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS에서 글자 자리만 비어 있다 | `gpui_platform`의 `font-kit`을 켠다.                                                                                                                  |
| Linux에서 창이 뜨지 않는다      | `wayland`나 `x11` 기능을 켜고, 해당 패키지를 설치하고, 데스크톱 세션의 터미널에서 실행한다. 쓸 수 있는 디스플레이가 없으면 headless로 시작할 수 있다. |
| macOS에서 Metal이나 Xcode 오류  | `xcode-select --print-path`가 전체 Xcode를 가리키는지 보고, 필요하면 `xcodebuild -downloadComponent MetalToolchain`을 실행한다.                       |

Linux에서 Wayland와 X11을 둘 다 켜면 `WAYLAND_DISPLAY`가
비어 있지 않을 때 Wayland를, 아니면 `DISPLAY`가 있을 때 X11을 고르고,
고른 쪽에 접속하지 못해도 다른 쪽으로 다시 시도하지 않는다.[^doc-linux]

## 핵심 개념

공식 문서는 개념을 일곱 장으로 나눈다.[^doc-concepts]
아래는 그 순서를 따라 하나씩 풀어 쓴 것이다.

### entity와 데이터 흐름

entity는 GPUI가 앱의 한 부분으로 관리하는 `T` 값 하나다.
문서일 수도, `Render`를 구현한 view일 수도,
다른 entity의 이벤트를 듣는 리스너일 수도 있다.
`Entity<T>`는 그 값에 대한 핸들이라서, 핸들을 복제하면
앱의 두 곳이 같은 entity를 함께 쓴다.[^doc-entities]

| 하고 싶은 일               | 방법                                                                                      |
| -------------------------- | ----------------------------------------------------------------------------------------- |
| 만들기                     | `cx.new(...)`로 `Entity<T>`를 얻는다.                                                     |
| 읽기                       | `entity.read(cx)`로 `&T`를 빌리거나 `read_with(...)`로 결과를 돌려받는다.                 |
| 바꾸기                     | `entity.update(...)`. 클로저 안에서 같은 entity를 핸들로 다시 읽거나 바꾸면 panic이 난다. |
| 창이 필요한 변경           | `update_in`                                                                               |
| 통째로 교체                | `write(cx, value)`                                                                        |
| 순환 참조 끊기             | `entity.downgrade()`로 `WeakEntity<T>`를 얻고 `upgrade()`로 살아 있는지 확인한다.         |
| view 안에서 쓰는 작은 상태 | `window.use_state(cx, ...)`. 같은 위치의 호출은 프레임이 달라도 같은 entity를 돌려준다.   |

`window.use_state`는 드롭다운이 열려 있는지처럼 부모 view의
필드로 두기 싫은 상태에 쓴다.
목록의 행처럼 한 호출 위치에서 여러 번 부를 때는
안정적인 키를 주는 `use_keyed_state`를 쓴다.[^doc-entities]

entity 사이의 소통은 두 가지다.
`cx.observe`는 상대가 `cx.notify()`를 부를 때, `cx.subscribe`는 상대가
`cx.emit(event)`로 보낸 타입이 있는 이벤트를 받을 때 콜백을 부른다.
이벤트를 내려면 보내는 타입이 `EventEmitter<Event>`를 구현해야 한다.
두 호출 모두 콜백을 바로 부르지 않고 가장 바깥의 앱 업데이트가
끝난 뒤에 전달하며, 둘 다 `Subscription`을 돌려준다.
`Subscription`을 필드에 두면 그 값이 사라질 때 콜백이 해제되고,
`.detach()`를 부르면 두 entity가 살아 있는 동안 콜백이 유지된다.[^doc-entities]

공식 예제 `ownership_post`는 `Counter` entity 둘을
만들어 첫째가 보낸 변화를 둘째가 두 배로 받게 한다.[^doc-entities]

```rust
let counter: Entity<Counter> = cx.new(|_cx| Counter { count: 0 });
let subscriber = cx.new(|cx: &mut Context<Counter>| {
    cx.subscribe(&counter, |subscriber, _emitter, event, _cx| {
        subscriber.count += event.increment * 2;
    })
    .detach();

    Counter {
        count: counter.read(cx).count * 2,
    }
});

counter.update(cx, |counter, cx| {
    counter.count += 2;
    cx.notify();
    cx.emit(Change { increment: 2 });
});

assert_eq!(subscriber.read(cx).count, 4);
```

`cx.emit`은 `cx.notify()`를 대신하지 않는다.
두 호출은 각각 entity의 observer와 이벤트 타입의
subscriber라는 다른 듣는 쪽을 깨운다.[^doc-entities]

### context 고르기

콜백이 받는 `cx` 인자로 entity와 앱 서비스에 접근한다.
창을 다루는 콜백은 보통 `window`도 함께 받는다.[^doc-contexts]

| context 또는 인자    | 얻는 곳                                     | 할 수 있는 일                                  |
| -------------------- | ------------------------------------------- | ---------------------------------------------- |
| `App`                | 앱 시작과 앱 수준 콜백                      | 창 열기, entity 읽고 바꾸기, 앱 전체 상태 접근 |
| `Context<T>`         | entity 생성, 업데이트, 렌더링               | `App`에 접근, observer 알림, 이벤트 내보내기   |
| `Window`             | 렌더링, 입력 콜백, 창 업데이트              | 창 상태와 focus 관리. context는 아니다         |
| `AsyncApp`           | `cx.spawn`                                  | `.await` 뒤에 앱 상태로 돌아오기               |
| `AsyncWindowContext` | `Context<T>`에서 `cx.spawn_in(window, ...)` | `.await` 뒤에 앱과 창 상태로 돌아오기          |

`Context<T>`는 `App`으로 역참조되므로 `&App`을 받는 함수에 그대로 넘길 수 있다.
`entity.update(cx, |state, cx| ...)` 안에서는 바깥 `cx`가
이미 빌려져 있으므로 클로저로 들어온 안쪽 `cx`를 써야 하고,
두 이름을 같게 짓는 것이 그래서 관례다.[^doc-contexts]

### view와 element

view는 `Render`를 구현한 entity다.
GPUI는 프레임마다 창의 루트 view에서 시작해 `render`를 부르고,
그 안에서 만든 element 트리를 배치하고 그린다.
`render`는 `&mut self`와 `&mut Window`와
`&mut Context<Self>`를 받는다.[^doc-views]

기본 element는 `div()`다.
`.flex()`, `.flex_row()`, `.px_2()` 같은 메서드로 배치와 간격을 정하고,
`.child(...)`나 `.children(...)`로 자식을 붙인다.
`.when(조건, ...)`과 `.when_some(Option, ...)`은
조건이 맞을 때만 빌더 변경을 적용한다.[^doc-views]

클릭 같은 입력 핸들러는 원래 이벤트와 `&mut Window`와 `&mut App`을 받는다.
`cx.listener(...)`로 감싸면 view의 `&mut T`와 `&mut Context<T>`를 받는다.
`.on_click(...)`을 쓰려면 `div`에 `.id(...)`를 먼저 주고,
화면에 영향을 주는 변경 뒤에는 `cx.notify()`를 부른다.[^doc-views]

재사용 컴포넌트는 `RenderOnce`로 만든다.
`render`가 `self`를 소비하고 `&mut App`을 받으며,
`IntoElement`를 derive하면 `.child(...)`에 바로 넘길 수 있다.
컴포넌트가 가지는 상태는 view나 다른 entity에 두고
필요한 값만 필드로 넘긴다.[^doc-views]

기본 element와 `RenderOnce` 컴포넌트로 안 되는 레이아웃이나 그리기가
필요할 때만 `Element` 트레이트를 직접 구현한다.
`input` 예제의 `TextElement`가 글자를 배치하고
선택 영역과 커서를 그리는 사례다.[^doc-views]

### 스타일과 레이아웃

스타일은 CSS 속성이 아니라 메서드로 쓴다.
프로젝트 사이트는 같은 카드를 CSS와 나란히 보여 준다.

| GPUI                 | CSS                                   |
| -------------------- | ------------------------------------- |
| `.flex()`            | `display: flex`                       |
| `.gap_3()`           | `gap: 12px`                           |
| `.px_3().py_2()`     | `padding: 8px 12px`                   |
| `.bg(rgb(0x1e1e2e))` | `background: #1e1e2e`                 |
| `.rounded_md()`      | `border-radius: 6px`                  |
| `.hover(...)`        | `.card:hover { background: #313244 }` |

예제 갤러리에는 flexbox 말고 `grid_layout`(행과 열 배치),
`uniform_list`(보이는 행만 그리는 긴 목록), `text_wrapper`, `scrollable`,
`anchor`, `popover` 같은 레이아웃 예제가 있다.[^doc-examples]

### action과 key binding

action은 `editor::Save`나 `text_input::Backspace`처럼
이름이 붙은 명령이며 Rust 타입으로 나타낸다.
무엇을 요청했는지, 어떻게 요청했는지,
누가 처리하는지를 떼어 놓는 장치다.[^doc-actions]

key binding이 키 입력을 action에 잇는다.
같은 action을 메뉴나 커맨드 팔레트나 코드에서도 낼 수 있다.
핸들러는 element에 달려서 action의 뜻을 정하고,
같은 action을 다른 element가 다르게 처리할 수 있다.
focus가 어느 핸들러가 후보인지 정한다.
Backspace가 창의 모든 텍스트 입력이
아니라 입력 중인 칸만 고치는 이유다.[^doc-actions]

데이터가 없는 action은 `actions!` 매크로로 선언한다.
`input` 예제는 다음처럼 네임스페이스 아래에
여러 action을 한꺼번에 만든다.[^doc-actions]

```rust
actions!(
    text_input,
    [
        Backspace,
        Delete,
        Left,
        Right,
        SelectLeft,
        SelectRight,
        SelectAll,
        Home,
        End,
        ShowCharacterPalette,
        Paste,
        Cut,
        Copy,
        Quit,
    ]
);
```

데이터를 담는 action은 구조체를 직접 정의하고
`Action`을 derive한다.[^doc-actions]

```rust
#[derive(Clone, PartialEq, serde::Deserialize, schemars::JsonSchema, Action)]
#[action(namespace = editor)]
pub struct SelectNext {
    pub replace_newest: bool,
}
```

필드가 있으면 JSON 키맵이 데이터를 줄 수 있도록
`serde::Deserialize`와 `schemars::JsonSchema`가 필요하고, Rust 코드에서만 쓰는
action이면 `#[action(no_json)]`로 이 요구를 없앤다.[^doc-actions]

핸들러는 element에 `.on_action(cx.listener(Self::backspace))`처럼 단다.
핸들러가 키보드 action을 받으려면 그 element가 focus 경로에
있어야 하므로 `.track_focus(...)`도 함께 붙인다.
키는 `cx.bind_keys`로 묶는다.[^doc-actions]

```rust
cx.bind_keys([
    KeyBinding::new("backspace", Backspace, None),
    KeyBinding::new("delete", Delete, None),
    KeyBinding::new("left", Left, None),
    KeyBinding::new("right", Right, None),
    KeyBinding::new("shift-left", SelectLeft, None),
    KeyBinding::new("shift-right", SelectRight, None),
    KeyBinding::new("cmd-a", SelectAll, None),
    KeyBinding::new("cmd-v", Paste, None),
    KeyBinding::new("cmd-c", Copy, None),
    KeyBinding::new("cmd-x", Cut, None),
    KeyBinding::new("home", Home, None),
    KeyBinding::new("end", End, None),
]);
```

`KeyBinding::new`의 세 번째 인자가 key context다.
`None`이면 focus가 어디에 있든 적용되고, `Some("Counter")`로 묶은 키는
`.key_context("Counter")`를 단 element가 focus 경로에 있을 때만 맞는다.
같은 키가 폼에서는 제출이고
편집기에서는 줄 바꿈이 되게 하는 장치다.[^doc-actions]

여러 binding이 맞으면 key context가 focus 경로에서 가장 깊은 쪽이 이기고,
깊이가 같으면 나중에 추가된 것이 이긴다.
action은 focus 경로를 따라 두 단계로 전달된다.[^doc-actions]

| 단계    | 등록              | 핸들러 뒤의 동작 | 바꾸는 법               |
| ------- | ----------------- | ---------------- | ----------------------- |
| capture | `.capture_action` | 전달이 계속된다  | `cx.stop_propagation()` |
| bubble  | `.on_action`      | 전달이 멈춘다    | `cx.propagate()`        |

어떤 element에 focus가 있든 받아야 하는 앱 전체 명령(종료 등)은
`cx.on_action(...)`으로 `App`에 등록한다.
이 전역 핸들러는 focus 경로의 핸들러가 처리하지 않았을 때만 돈다.
코드에서 사용자가 키를 누른 것처럼 action을
내려면 `window.dispatch_action(Backspace.boxed_clone(), cx)`나 특정 element의
`FocusHandle`에서 `handle.dispatch_action(&action, window, cx)`를 부르는데,
이 둘은 key binding을 찾지 않으므로 key context가 적용되지 않는다.[^doc-actions]

### focus

한 창에는 focus가 있는 element가 최대 하나다.
타이핑, 키 입력, key binding, 거기서 나오는 action이 모두 그 element에서
시작하고, 아무것도 focus가 없으면 창의 루트에서 시작한다.[^doc-focus]

focus는 `FocusHandle`로 다룬다.
타입이 focus를 받아야 하면 `cx.focus_handle()`로 핸들을 만들어 필드에 두고,
렌더링 때 `.track_focus(&handle)`로 element에 붙인다.
`Focusable` 트레이트를 구현하면 `entity.focus_handle(cx)`처럼 필드를
모르고도 핸들을 얻을 수 있다.[^doc-focus]

| 하고 싶은 일        | 방법                                                                                                    |
| ------------------- | ------------------------------------------------------------------------------------------------------- |
| focus 옮기기        | `window.focus(&handle, cx)` 또는 `handle.focus(window, cx)`                                             |
| 다음, 이전 tab stop | `window.focus_next(cx)`, `window.focus_prev(cx)`. 순서는 `.tab_stop(true)`와 `.tab_index(...)`가 정한다 |
| focus 해제          | `window.blur(cx)`                                                                                       |
| 상태 확인           | `handle.is_focused(window)`, `contains_focused`, `within_focused`                                       |
| 변화 구독           | `cx.on_focus`, `cx.on_blur`, `cx.on_focus_in`, `cx.on_focus_out`, `cx.on_focus_lost`                    |

GPUI는 Tab 키를 대신 묶어 주지 않으므로, Tab과 Shift-Tab에
`focus_next`와 `focus_prev`를 부르는 binding을 직접 만든다.[^doc-focus]

### 비동기 작업

블로킹 I/O나 무거운 계산은 백그라운드 executor에서 돌리고,
결과를 포그라운드 task에서 기다려 view를 갱신한다.[^doc-async]

`cx.spawn(async move |this, cx| ...)`는 렌더링과
entity 접근을 하는 포그라운드 스레드에서 task를 돌린다.
`Context<T>`에서 부르면 `this: WeakEntity<T>`와 `cx: &mut AsyncApp`을 받고,
창이 필요하면 `cx.spawn_in(window, ...)`으로 `AsyncWindowContext`를 받는다.

`cx.background_spawn(...)`은 백그라운드 executor에서 돌린다.
future와 결과가 `Send + 'static`이어야 하므로 UI 대신 소유한 값을 넘긴다.
결과를 쓸 때는 포그라운드 쪽에서
`this.update(...)`로 반영하고 `cx.notify()`를 부른다.
entity가 사라졌으면 업데이트가 오류를 돌려준다.[^doc-async]

보통 Rust future와 달리 GPUI task는 spawn하는
즉시 돌기 시작하므로 결과가 필요할 때만 `.await`하면 된다.
반환값 `Task<T>`는 수명도 정한다.[^doc-async]

| 하는 일                   | 의미                                                                             |
| ------------------------- | -------------------------------------------------------------------------------- |
| `.await`                  | 끝났는지, 결과가 무엇인지 알아야 할 때                                           |
| 필드에 저장               | 소유한 entity가 수명을 정한다. 필드를 바꾸거나 entity가 사라지면 task가 취소된다 |
| `.detach()`               | 결과가 필요 없고 계속 돌게 둔다                                                  |
| `.detach_and_log_err(cx)` | `Task<Result<..>>`의 실패를 기록한다. `gpui::TaskExt`를 가져와야 한다            |
| drop                      | 취소. 그러나 `.await`에 도달해야 적용되고, 이미 한 부수 효과는 되돌리지 않는다   |

기다릴 때는 `cx.background_executor().timer(duration).await`를 쓴다.
`std::thread::sleep`을 포그라운드에서
부르면 입력과 그리기가 모두 멈춘다.[^doc-async]

## 테스트

창을 열지 않고도 entity와 창 동작을 시험할 수 있다.
앱과 같은 버전의 `gpui`를 dev-dependency로 두고 `test-support` 기능을 켠 뒤,
`#[gpui::test]`를 단 함수가 테스트 context를 받는다.
`fn`과 `async fn` 모두 가능하고 `cargo test`로 돌린다.[^doc-testing]

```rust
#[gpui::test]
fn basic_testing(cx: &mut TestAppContext) {
    let counter = cx.new(|cx| Counter::new(cx));

    counter.update(cx, |counter, _| {
        counter.count = 42;
    });

    let updated = counter.read_with(cx, |counter, _| counter.count);
    assert_eq!(updated, 42);

    counter.update(cx, |_, cx| {
        cx.emit(CounterEvent);
    });

    let count_after_update = counter.read_with(cx, |counter, _| counter.count);
    assert_eq!(count_after_update, 999);
}
```

| 필요한 것               | 쓰는 것                                                               |
| ----------------------- | --------------------------------------------------------------------- |
| 창이 필요 없는 코드     | `TestAppContext`                                                      |
| 창이나 렌더링된 element | `VisualTestContext::from_window(window.into(), cx)`                   |
| 클릭                    | `simulate_click`. 히트 테스트와 클릭 핸들러를 함께 시험한다           |
| 키 입력                 | `simulate_keystrokes("enter escape")`. key binding과 focus를 시험한다 |
| 텍스트 입력             | `simulate_input`                                                      |
| 대기 중인 task 돌리기   | `cx.run_until_parked()`                                               |
| 타이머                  | `cx.executor().advance_clock(duration)`로 테스트 시계를 앞으로 돌린다 |

이 시뮬레이션은 GPUI 내부에서 일어나는 일이라 운영체제의
입력 방식이나 화면 낭독기와의 통합은 시험하지 못한다.[^doc-testing]

실패를 재현하는 방법도 있다.
`#[gpui::test(iterations = 10)]`는 시드를 바꿔 열 번 돈다.
실패하면 `failing seed: 7`처럼 시드가 보고되고,
다음처럼 그 시드 하나로 다시 돌린다.[^doc-testing]

```sh
SEED=7 ITERATIONS=1 cargo test --manifest-path crates/gpui/Cargo.toml \
  --example testing --features test-support test_counter_random_operations -- --nocapture
```

`Parking forbidden` 오류는 GPUI 스케줄러가 돌릴 수 없는
일(실제 네트워크 I/O 등)을 기다리는 future가 있다는 뜻이다.
외부 시스템은 테스트용 대역으로 바꾸고,
어쩔 수 없다면 `cx.executor().allow_parking()`을 부른다.[^doc-testing]

그 밖에 entity 누수를 잡는 `leak-detection`(`GPUI_LEAK_DETECTION=1`)과
입력을 생성해 한계를 시험하는 `#[gpui::property_test]`가 있다.
후자는 proptest로 인자를 만들고 실패하면 가장 단순한 입력으로 줄여서 보고한다.
`StdRng` 인자는 받지 않는다.[^doc-testing]

## 접근성

GPUI는 컨트롤의 role, 이름, 상태, action을 AccessKit으로 운영체제에 넘긴다.
macOS의 네이티브 접근성, Windows UI Automation, Linux AT-SPI 어댑터가 있고,
Linux 어댑터는 Wayland와 X11 backend 모두에 연결되어 있다.[^doc-a11y]

컨트롤에는 프레임이 바뀌어도 변하지 않는 `.id(...)`를 준다.
순서가 바뀌는 목록은 위치가 아니라 데이터의 ID를 쓴다.
`div`가 컨트롤을 나타내면 `.role(Role::Button)`처럼 role을 붙이고
`.aria_label("Reset counter")`로 접근 가능한 이름을 준다.
상태는 이름과 따로 노출하는데, 스위치는 `.aria_toggled()`를, 스핀 버튼은
`.aria_numeric_value()`와 `.aria_min_numeric_value()`를 쓴다.[^doc-a11y]

보조 기술이 보내는 `AccessibleAction`은 key binding의 GPUI action과 다르다.
포인터와 보조 기술의 클릭은 `.on_click()`으로,
그 밖의 것은 `.on_a11y_action()`으로 받는다.
반복하는 텍스트는 `text!(id = item_id, label)`처럼 ID를 명시한다.[^doc-a11y]

role을 준다고 키보드 동작과 focus 관리가 생기지는 않는다.
Tab 이동, 보이는 focus 표시, 포인터와 같은 동작의 키보드 입력은 직접 구현한다.
`a11y` 예제는 `.tab_stop(true)`와 루트의 Tab, Shift-Tab 처리를 보여 준다.
공식 문서는 출시할 각 플랫폼에서 VoiceOver,
Narrator, Orca로 직접 확인하라고 권한다.[^doc-a11y]

## 플랫폼별 메모

### 렌더러와 wgpu

GPUI는 하나의 그래픽스 API 위에 서지 않고 플랫폼마다 렌더러를 고른다.
wgpu는 그 가운데 Linux와 웹 쪽 선택지이고, GPUI 안에 들어 있는 하층 부품이다.
wgpu 자체는 [wgpu](../rust/wgpu.md)에서 다루고,
두 프로젝트의 만남은 아래와 같다.

| 플랫폼  | 렌더러                               | 근거           |
| ------- | ------------------------------------ | -------------- |
| macOS   | Metal                                | [^doc-macos]   |
| Windows | Direct3D 11, DirectWrite             | [^doc-windows] |
| Linux   | wgpu (Vulkan이나 OpenGL 어댑터 필요) | [^doc-linux]   |
| 웹      | wgpu를 통한 WebGPU 또는 WebGL2       | [^doc-web]     |

Linux는 원래 blade 그래픽스 라이브러리를 썼다.
외부 기여자 zortax가 2026년 1월 14일 blade를 없애고 wgpu로 다시 구현하는
풀 리퀘스트를 올렸고, 2026년 2월 13일 병합되었다(커밋 27개).
작성자는 blade가 Zed 사용자와 GPUI를 쓰는 서드파티 앱 모두에게 문제를 일으킨다고
설명했고, Nvidia와 Smithay 기반 Wayland 컴포지터에서의
화면 멈춤 등 여러 이슈가 이 변경으로 닫혔다.
메인테이너는 Windows와 macOS의 렌더러는 바꿀 계획이 없다고 답했다.
Windows에서는 DirectX 12가 없는 일부 GPU도 지원해야 하고,
Khronos API의 네이티브 드라이버는 D3D보다 버그가 많고 지연이 길며, GPUI의 작업이
단순해서 번역 계층을 여러 겹 두지 않는 DirectX 11 렌더러가 낫다는 이유였다.
세부 논의는 [GPUI Linux 렌더러의 wgpu 전환](gpui-linux-wgpu-renderer.md)에
있다.[^zed-pr]

저장소의 crate 이름에도 이 구분이 보인다.
`gpui_renderer_wgpu`와 `gpui_renderer_d3d11`이 따로 있고, 저장소의
`AGENTS.md`는 버그의 원인이 wgpu, Swash, cosmic-text 같은 의존성에 있으면
GPUI에서 우회하지 말고 상류에서 고치라고 적는다.[^gpui-agents]
따라서 wgpu의 주 버전 변경은 GPUI의 호환 변경으로 이어진다.

### macOS

Metal로 그린다.
셰이더 빌드는 macOS 12.0을 대상으로 하지만,
그것이 독립 배포본의 최소 macOS 버전을 정하는 것은 아니다.
`font-kit` 기능이 있어야 글자가 그려진다.[^doc-macos]

### Windows

Win32 창, Direct3D 11, DirectWrite를 쓰며 별도 기능이 필요 없다.
`--release` 빌드는 Windows SDK의 `fxc.exe`로 셰이더를 컴파일해 넣고,
찾지 못하면 환경 변수 `GPUI_FXC_PATH`에 경로를 준다.
기본 디버그 빌드는 빌드 때 `fxc.exe`를 쓰지 않는다.[^doc-windows]

### Linux

Wayland와 X11을 지원한다.
호환되는 Vulkan이나 OpenGL 어댑터를 주는 드라이버가 필요하고,
Wayland 컴포지터는 `xdg-shell`을 지원해야 한다.
분수 배율 같은 기능은 컴포지터마다 지원이 다르고, 네이티브 파일 대화상자를
쓰려면 `xdg-desktop-portal`과 파일 선택기를 가진 포털 backend가 필요하다.
GPUI는 최소 배포판, 커널, glibc 버전을 문서화하지 않는다.[^doc-linux]

### 웹

WebAssembly로 돌고 WebGPU나 WebGL2를 지원하는 브라우저가 필요하다.
저장소의 `crates/gpui_platform_web/examples/hello_web`에서
Trunk로 예제 갤러리를 띄울 수 있다.
멀티스레드 빌드는 `SharedArrayBuffer`를 쓰므로
HTTPS와 두 응답 헤더(`Cross-Origin-Opener-Policy: same-origin`,
`Cross-Origin-Embedder-Policy: require-corp`)가 필요하다.
워커가 안 뜨면 브라우저 콘솔에서
`window.crossOriginIsolated`가 `true`인지 먼저 본다.[^doc-web]

### iOS와 그 밖의 플랫폼

iOS는 실험적이다.
저장소에는 `gpui_platform_ios`와 `gpui_platform_web` 등 플랫폼별 crate가 있다.
awesome-gpui 목록에는 iOS와 Android에서 `wgpu`로 GPUI를 돌리는
`gpui-mobile`과 OpenHarmony backend인 `gpui-ohos`가 올라 있다.[^awesome]

## 예제 갤러리

저장소 루트에서 다음처럼 돌린다.[^doc-examples]

```sh
cargo run --manifest-path crates/gpui/Cargo.toml --example hello_world
cargo run --manifest-path crates/gpui/Cargo.toml --example testing
```

`crates/gpui` 폴더 안에서는
`cargo run --example uniform_list`처럼 이름만 주면 된다.
브라우저 갤러리에서는 데스크톱 앱을 빌드하지 않고
일부 예제를 시험할 수 있다.[^doc-examples]

### 레이아웃과 글자

| 예제           | 하는 일                                         |
| -------------- | ----------------------------------------------- |
| `hello_world`  | 인사말을 꾸미고 색 사각형을 한 줄로 배치한다    |
| `grid_layout`  | grid 레이아웃으로 행과 열에 놓는다              |
| `text`         | 텍스트에 스타일을 적용한다                      |
| `text_layout`  | 정렬, 굵기, 장식을 비교한다                     |
| `text_wrapper` | 컨테이너 너비에 따라 줄 바꿈이 바뀌는 곳을 본다 |
| `uniform_list` | 긴 목록에서 보이는 행만 그린다                  |
| `data_table`   | 가상화한 행, 열, 사용자 지정 스크롤바를 합친다  |
| `list_example` | 내용이 바뀌어도 목록을 맨 아래에 맞춘다         |
| `tree`         | 깊게 중첩한 element 트리를 그린다               |

### 입력과 focus

| 예제               | 하는 일                                       |
| ------------------ | --------------------------------------------- |
| `input`            | 텍스트 편집, 선택, 클립보드 action을 구현한다 |
| `focus_visible`    | 키보드 탐색용 focus 표시를 그린다             |
| `tab_stop`         | `Tab`으로 컨트롤 사이를 이동한다              |
| `drag_drop`        | 끌기 원본에서 놓을 곳으로 항목을 옮긴다       |
| `mouse_pressure`   | 압력을 보고하는 장치에서 압력을 읽는다        |
| `scrollable`       | 한정된 영역 안에서 스크롤한다                 |
| `anchor`           | 한 element를 기준 element 옆에 놓는다         |
| `popover`          | 다른 내용 위에 떠 있는 층을 놓는다            |
| `a11y`             | 컨트롤과 action을 보조 기술에 노출한다        |
| `testing`          | 창 테스트에서 focus와 action을 시험한다       |
| `view_example`     | 텍스트 입력과 편집기 view를 한 창에 구성한다  |
| `active_state_bug` | 버튼의 hover와 눌림 스타일을 따로 떼어 본다   |

### 그리기, 이미지, 애니메이션

| 예제            | 하는 일                                         |
| --------------- | ----------------------------------------------- |
| `painting`      | 캔버스에 path를 그린다                          |
| `paths_bench`   | path 렌더링을 측정한다                          |
| `gradient`      | 색 공간별 그라디언트를 비교한다                 |
| `pattern`       | 반복 무늬로 배경을 채운다                       |
| `opacity`       | element를 얼마나 투과해 보이게 할지 바꾼다      |
| `shadow`        | 상자 그림자를 비교한다                          |
| `image`         | 로컬과 원격 이미지를 불러와 크기를 정한다       |
| `image_gallery` | 캐시한 이미지를 갤러리에서 공유한다             |
| `image_loading` | 이미지가 준비되는 동안 로딩 상태를 보여 준다    |
| `gif_viewer`    | 움직이는 GIF를 보여 준다                        |
| `svg`           | 벡터 자산을 그린다                              |
| `animation`     | element를 시간에 따라 움직이고 변형한다         |
| `svg_animation` | SVG를 움직이는 방법을 비교하고 렌더 횟수를 본다 |

### 창과 앱 동작

| 예제                          | 하는 일                                                    |
| ----------------------------- | ---------------------------------------------------------- |
| `window`                      | 일반, 대화상자, 팝업, 떠 있는 창을 연다                    |
| `window_positioning`          | 창이 열리는 위치를 바꾼다                                  |
| `window_movable`              | 끌 수 있는 제목 표시줄이 있는 창과 없는 창을 비교한다      |
| `window_shadow`               | 창 그림자를 꾸민다                                         |
| `on_window_close_quit`        | 창이 닫히면 앱을 끝낸다                                    |
| `move_entity_between_windows` | 같은 view를 다른 창에 보여 준다                            |
| `set_menus`                   | 앱 메뉴를 action에 잇는다                                  |
| `system_notifications`        | 운영체제 알림을 올리고 바꾸고 닫는다                       |
| `layer_shell`                 | 호환되는 Linux 컴포지터에 layer-shell 표면을 연다          |
| `toggle_headless`             | 앱 상태를 잃지 않고 Linux 디스플레이를 붙이고 뗀다         |
| `native_view`                 | macOS 창 안에 네이티브 웹뷰를 넣는다                       |
| `native_view_appkit_field`    | GPUI와 macOS 네이티브 컨트롤 사이에서 키보드 입력을 옮긴다 |
| `ownership_post`              | entity가 상태를 공유하는 흐름을 따라간다                   |

## 생태계

Zed 조직이 관리하는 awesome-gpui 목록에는 2026년 12월 11일 기준으로 앱 211개,
라이브러리 36개, 도구 8개, 자료 3개가 올라 있다.
앱은 개발 도구 102개, 생산성 51개, 미디어 31개,
시스템 유틸리티 24개, 데모와 예제 3개로 나뉜다.[^awesome]

### 앱

표의 별 수는 목록이 표시하는 값이다.[^awesome]

| 앱                                            | 하는 일                                     | 별        |
| --------------------------------------------- | ------------------------------------------- | --------- |
| Zed ([문서](../developer-tools/zed.md))       | 고성능 멀티플레이어 코드 편집기             | 96.7k     |
| OpenLogi ([문서](../open-source/openlogi.md)) | Logitech Options+의 로컬 우선 대체품        | 26.8k     |
| Cap                                           | 오픈 소스 화면 녹화기. Loom 대체품          | 26.2k     |
| Argus                                         | Windows 작업 관리자                         | 12.7k     |
| Arke                                          | 멈추지 않는 Windows 파일 탐색기             | 8k        |
| Athas                                         | 가벼운 코드 편집기                          | 3.3k      |
| DBDelve ([문서](../database/dbdelve.md))      | 데이터베이스 클라이언트                     | 2.4k      |
| GitComet ([문서](../git/gitcomet.md))         | Git GUI                                     | 1.1k      |
| Loungy                                        | Spotlight, Alfred, Raycast 계열의 앱 실행기 | 1.7k      |
| Delta                                         | 에이전트와 함께 코딩하는 멀티플레이어 환경  | 표시 없음 |

개발 도구에는 코딩 에이전트를 병렬로 돌리는 작업 공간이 눈에 띄게 많다.
목록에는 Arbor, Zeron, Waku, Farcaster, Blackholes 같은 이름이 있고,
[Krill](../agentic-coding/krill.md)도 같은 계열이다.[^awesome]

### 라이브러리

| 라이브러리        | 하는 일                                                      | 별    |
| ----------------- | ------------------------------------------------------------ | ----- |
| gpui-component    | 데스크톱 앱용 UI 컴포넌트 모음                               | 22.2k |
| GPUIX             | GPUI에 쓰는 React 바인딩                                     | 3.1k  |
| gpui-mobile       | iOS와 Android에서 `wgpu`로 GPUI를 돌리는 플랫폼 계층         | 600   |
| adabraka-ui       | UI 컴포넌트                                                  | 503   |
| Bezel             | SwiftUI처럼 환경으로 스타일을 흘려보내는 컴포넌트 라이브러리 | 215   |
| gpui-router       | 라우터                                                       | 107   |
| gpui-video-player | 비디오 플레이어                                              | 106   |
| gpui-pdf          | 페이지 가상화 PDF 뷰어                                       | 104   |
| gpui-whiteboard   | 무한 캔버스 화이트보드                                       | 104   |
| plotters-gpui     | `plotters`의 GPUI backend                                    | 56    |
| gpui-hooks        | React식 훅                                                   | 20    |

[GPUI Kit](gpui-kit.md)도 이 계열의 컴포넌트 키트이고,
HN 이전 발표 스레드에서 chubs는 gpui-kit의 컴포넌트가 풍부해서
iced로 앱을 만든 뒤 부러워졌다고 썼다.[^chubs]

### 도구와 자료

| 이름              | 하는 일                                                                |
| ----------------- | ---------------------------------------------------------------------- |
| create-gpui-app   | 명령 한 번으로 새 GPUI 앱을 만든다 (별 400)                            |
| gpui-devtools     | element 선택기, 레이아웃 정보, 소스 위치로 GPUI 앱을 검사한다          |
| gpui-scan         | 다시 그린 영역 윤곽선과 FPS를 보여 주는 오버레이                       |
| gpui-agent        | 코딩 에이전트가 계측된 GPUI 앱을 보고 조작하는 CLI와 MCP 서버          |
| Rake              | 한 Rust 코드베이스에서 네이티브와 브라우저 GPUI 앱을 만드는 프레임워크 |
| React Native GPUI | React Native 데스크톱용 out-of-tree 플랫폼                             |
| gpui-book         | GPUI 앱을 만드는 데 필요한 개념을 가르치는 책 (별 295)                 |
| Rust Streams      | GPUI 앱 개발을 다루는 YouTube 방송                                     |

저장소의 `.agents/skills`에는 `gpui-test`,
`gpui-bench`, `gpui-bench-contributing`, `merge`가 있다.
코딩 에이전트가 읽는 작업 안내다.

### 함께 볼 문서

| 문서                                               | 내용                                             |
| -------------------------------------------------- | ------------------------------------------------ |
| [GPUI 독립 저장소 이전](gpui-own-repository.md)    | 이전 발표 글과 HN 반응                           |
| [GPUI Kit](gpui-kit.md)                            | Longbridge의 컴포넌트 키트                       |
| [Discord의 Rust 전환 발표](discord-rust-client.md) | Discord 클라이언트를 Rust와 GPUI로 옮긴다는 보도 |
| [Zed](../developer-tools/zed.md)                   | GPUI를 만든 편집기                               |
| [Zed 1.0](../agentic-coding/zed-1-0.md)            | Zed 1.0 발표                                     |
| [DBDelve](../database/dbdelve.md)                  | GPUI로 만든 데이터베이스 클라이언트              |
| [OpenLogi](../open-source/openlogi.md)             | GPUI로 만든 마우스 설정 앱                       |
| [GitComet](../git/gitcomet.md)                     | GPUI로 만든 Git GUI                              |
| [VisiGrid](../tool/visigrid.md)                    | 코드 에디터처럼 만든 스프레드시트                |
| [Krill](../agentic-coding/krill.md)                | Rust로 만든 병렬 코딩 에이전트 작업 공간         |

## 버전 관리와 업그레이드

1.0 이전의 Cargo는 0이 아닌 서로 다른 minor 버전을 호환되지 않는 것으로 본다.
`Cargo.toml`에 `0.2`라고 쓰면 `0.2.x`는 받지만 `0.3.0`은 받지 않는다.
업그레이드 전에는 릴리스 노트에서 앱이 쓰는 API의 변경을 확인하고,
docs.rs에서는 `Cargo.lock`에 있는 버전을 골라 읽는다.[^doc-versioning]

`gpui`는 `App`, `Window` 같은 타입을,
`gpui_platform`은 운영체제용 앱을 돌려준다.
두 crate는 릴리스가 지정한 쌍으로 함께 올리며,
서로 다른 버전이 섞이면 같은 이름 `App`이 두 타입으로
존재할 수 있으므로 `cargo tree -d`로 중복을 본다.[^doc-versioning]

crates.io의 버전은 다음과 같다.[^crates-versions]

| 버전  | 게시일     |
| ----- | ---------- |
| 0.2.0 | 2025-10-09 |
| 0.2.1 | 2025-10-14 |
| 0.2.2 | 2025-10-22 |
| 0.3.0 | 2026-12-09 |

0.2.2에서 0.3.0까지 413일이 걸렸다.
다음 릴리스의 변경은 `RELEASE_NOTES.md`의 Unreleased 항목에서 볼 수 있고,
2026년 12월 11일 기준 호환을 깨는 항목이 다섯 건 있다.[^release-notes]

| 변경                                                                                                                  | 이주 방법                                                                                             |
| --------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 플랫폼 backend와 렌더러 crate 이름 변경 (`gpui_macos`는 `gpui_platform_macos`, `gpui_wgpu`는 `gpui_renderer_wgpu` 등) | 직접 의존하거나 `use`하는 crate 이름을 바꾼다                                                         |
| 다시 내보내는 `accesskit`이 0.24에서 0.25로                                                                           | `accesskit` 값을 직접 만들면 0.25 변경 기록을 따른다. `accesskit::Tree`는 `TreeInfo`의 폐기 예정 별칭 |
| `#[gpui::test]`와 `#[gpui::property_test]`가 `env_logger`를 설치                                                      | 테스트 본문에서 `env_logger::init()`을 부르면 panic이므로 `try_init()`을 쓴다                         |
| Linux와 FreeBSD의 `guess_compositor` 제거                                                                             | `App::compositor_name`을 쓴다                                                                         |
| `WindowParams::bounds`가 `window_bounds: WindowBounds`로 대체                                                         | 저장소 밖 backend는 `window_bounds.get_bounds()`로 읽고 최대화와 전체 화면을 직접 처리한다            |

변경은 항목마다 crate 접두어와 풀 리퀘스트 링크가 붙고,
공개 API의 추가와 제거와 서명 변경, 플랫폼별 동작 변화, 관찰 가능한 버그 수정,
시스템 요구 사항 변경을 기록한다.[^release-notes]

## 기여와 커뮤니티

기여 안내는 새 기능을 쓰기 전에 먼저 이야기하라는 말로 시작한다.
관리자가 확인한 이슈가 없으면 PR이나 새 이슈가
아니라 GitHub Discussions를 열어야 하고, 특히 공개 API 변경이 그렇다.
큰 기능은 GPUI Feature Process 문서의 맥락, 연동 지점,
설계 결정 항목을 먼저 읽도록 한다.[^contributing]

| 대체로 받지 않는 것                 | 환영하는 것                                                           |
| ----------------------------------- | --------------------------------------------------------------------- |
| 토론 없는 공개 API 변경             | 문서와 예제의 수정과 보강                                             |
| 복잡도가 이점을 넘는 기능           | 재현 절차가 확실한 버그 수정                                          |
| 거대한 리팩터링                     | 플랫폼 지원, 접근성, 입력 처리를 더 많은 사람에게 되게 하는 작은 개선 |
| 테스트 없는 사소하지 않은 변경      | 기여를 명시적으로 청한 기능                                           |
| 동작을 바꾸지 않는 스타일 변경      |                                                                       |
| 작성자가 이해하지 못하는 LLM 산출물 |                                                                       |

AI 정책도 분명하다.
LLM을 코딩에 쓰는 것은 환영하지만 결과물을 진정으로 이해하는
사람이 반드시 개입해야 하고, 자율 에이전트의 기여는 받지 않는다.
관리자와의 대화(댓글, PR 설명)를 모델에게 전부 쓰게 하지 말고,
번역에 쓴다면 원문을 함께 적으라고 한다.[^contributing]
PR은 하나의 일만 다루고, 시각 변경은 화면 캡처나 영상을,
비시각 변경은 벤치마크 같은 산출물을 붙이고,
앱이 알아챌 변경이면 `RELEASE_NOTES.md`에 항목을 넣고, CLA에 서명해야 한다.
제목은 `gpui_platform_windows:`처럼 중심이 되는
crate나 디렉터리 접두어로 시작한다.[^contributing]

저장소의 `AGENTS.md`는 과거 변경이 빠졌던 함정을 모은 것이다.
플랫폼 기능은 모든 backend에 구현하거나 빠진 backend를 밝히고,
OS 콜백 안에서 `App`이나 창을 동기적으로 갱신하지 말고
포그라운드 executor로 미루고, 포그라운드 스레드에서 블로킹 OS 호출을 하지 말고,
`std::thread` 대신 GPUI executor를 쓰라는 것이 대표 항목이다.[^agents-md]

질문과 소통은 Discord `#gpui` 채널과 GitHub Discussions에서 한다.
도움을 구할 때는 운영체제, crate 버전,
문제를 보이는 가장 작은 프로그램을 함께 올리라고 안내한다.[^doc-intro]

## 비평

### 아직 1.0이 아니고 호환 변경이 잦다

README는 1.0 이전이라 릴리스마다 호환을 깨는 변경이 있을 수 있다고 밝힌다.
이전 뒤에도 병합 권한은 Zed가 가지고,
새 핵심 기능은 토론부터 시작해야 한다.[^blog]
외부 사용자는 프레임워크의 진행 방향을 Zed의 필요에 크게 맡기는 셈이다.
HN의 the__alchemist는 몇 달 전 유지보수가 불확실해질 수 있다는 공지를 보고
GPUI를 써 보려다 물러섰다고 적었고,[^the__alchemist] eviks는 공개된 프레임워크가
방치되어 있어 접근성에 도달하지 못할 수도 있다고 했다.[^eviks]
독립 저장소로 옮긴 것은 이 우려의 한 부분에 답한 것이지만,
위 릴리스 간격과 Unreleased의 호환 변경 다섯 건이
보여 주듯 안정성은 아직 약속이 아니라 진행 중인 일이다.

### 접근성은 갖춰 가고 있지만 증명할 일이 남았다

Zed 저장소 시절의 README는 접근성 문서가 있다고만 적었고,[^readme]
Discord 클라이언트 전환 발표가 나왔을 때 Daedren은 접근성과
제대로 된 CJK 글자 표시를 보장하는지 물었다.[^Daedren]
mintflow는 받아들일 만한 중국어 글자가 그려지고 검색창에서 입력기가 작동한다고
답했고,[^mintflow] tensor는 접근성이 저장소 안에는 없지만
`gpui-kit` 같은 프로젝트가 통합해 준다고 했다.[^tensor]
독립 저장소의 공식 문서는 이제 AccessKit 연동과
`a11y` 예제를 갖추고 있다.[^doc-a11y]
이전 발표 스레드에서 slopinthebag는 GPUI가 빠르지도 접근 가능하지도 않다고
했고,[^slopinthebag] rubyn00bie는 접근성이 있지만 완전하지 않아 Claude로
빠진 부분을 일주일에 걸쳐 직접 구현했다고 했다.[^rubyn00bie]
그 뒤 자신을 Zed 직원이라고 밝힌 cameron1024는 GPUI의 접근성 지원을
자신이 구현했으며 빠진 기능의 패치를 환영한다고 답했다.[^cameron1024]
공식 문서도 role과 이름을 붙인다고 키보드 동작과 focus 관리가
생기지는 않고 각 플랫폼의 화면 낭독기로 직접 확인해야 한다고
말하는 만큼, 기능의 유무와 완성도는 다른 문제다.
접근성의 현재 수준은 이 프레임워크로 만든 독립 앱이
화면 낭독기로 확인된 사례가 나와야 판단할 수 있다.

### 다른 Rust UI 프레임워크와의 비교

같은 스레드에서 slopinthebag는 더 성숙한 선택지가 있다며
egui를 가장 성숙한 것으로, iced를 COSMIC 데스크톱이 쓰는 좋은 대안으로,
웹뷰 사용을 감수하면 Dioxus를 꼽았다.[^slopinthebag]
nicoburns는 crates.io 내려받기 수와 함께 egui, Iced,
Slint, Dioxus Native, Freya, Floem, Vizia를 열거하고,
자신의 주관으로 모두 GPUI보다 기술적으로 낫다고 했다.
GPUI는 Zed의 쓰임새에 좁게 맞춰져 있다고도 평했다.[^nicoburns]
반대 의견도 있었다.
skohan은 널리 쓰이는 앱이 실제 운영에서 쓴다는 점이 복잡한 경계 사례를
처리한다는 신뢰의 근거라고 했고,[^skohan] echelon은 egui를 포크해 쓰는
ArtCraft에서도 egui로 안 되는 작업에 GPUI가 필수라고 했다.[^echelon]
이 논쟁은 어느 쪽이 맞는지 가리지 못하고, 어떤 기준(성숙도, 접근성,
편집기급 요구)을 앞세우느냐에 따라 답이 갈린다는 점만 보여 준다.

### 갱신 비용은 notify의 정밀도에 달려 있다

2026년 11월 8일 Zortax 블로그의 글 「A Critique of GPUI」는 GPUI와 egui의 상태
모델이 복잡한 데스크톱 앱에서는 막다른 길에 이를 수 있다고 주장했다.[^zortax]
논지는 값 하나가 바뀔 때 무엇이 다시 실행되느냐다.
GPUI에서는 `cx.notify()`가 entity의 ID만 전하고
어느 필드가 바뀌었는지는 알리지 못하므로, 유효한 `.cached()` 경계 뒤에
있지 않은 모든 view를 다시 렌더링한다고 글은 설명한다.[^zortax]
행마다 캐시된 view를 둔 3,000행 UI에서 라벨 하나를
바꾸는 데 8.4ms가 걸렸고, 행을 일반 element로 쓰면 92ms가 걸렸으며,
Longbridge의 `gpui-fast`는 이를 3.4ms로 줄였다는 측정치도 있다.[^zortax]

글은 이해관계를 밝힌다.
필자는 GPUI의 Linux 렌더러를 `wgpu`로 옮긴 기여자이고, 벤치마크 하네스를 직접
만들었으며, 비교 차트에 나오는 신호(signal) 기반 프레임워크 zgui를 개발한다.
측정은 한 대의 컴퓨터(i9-13900K, RTX 3080 Ti, Vulkan,
Linux)에서 했고, 각 프레임워크 관리자는 어댑터를 검토하지 않았다.[^zortax]
글의 결론도 GPUI가 전체 프레임을 비교적 싸게 처리해서 많은 쓰임에는 충분하고,
비싼 화면 영역을 직접 구현한 편집기에는 특히 알맞을 수 있다는 것이다.[^zortax]

HN에서 x-complexity는 이 글이 비평의
모양을 한 zgui 홍보라고 평했다.[^x-complexity]
rramon은 상태 모델이 막다른 길이라면 복잡한 Adobe 복제 앱들이 어떻게 잘
돌아가느냐고 물었고,[^rramon] virtualritz는 대부분의 앱에는 복잡한 UI가 없으며
egui로 만든 자신의 50만 줄 3D 모델링 앱도 잘 돌아간다고 했다.[^virtualritz]
koolala는 entity를 500개씩 묶어 나누면 규모 문제를
풀 수 있지 않느냐고 물었다.[^koolala]
이 논쟁은 측정이 틀렸는지가
아니라 어느 규모부터 이 비용이 문제가 되느냐로 모인다.
글의 요점은 라벨 하나 단위의 정밀한 갱신을 원하면
그 라벨을 위한 entity와 구독을 직접 관리해야 한다는 것이다.

### 컴포넌트의 라이선스는 프레임워크와 다를 수 있다

GPUI 자체는 Apache-2.0이다.
HN에서 throwaway69123은 Zed 저장소의 UI 요소가 제한적인 라이선스(GPL)이므로
쓸모가 줄어든다고 지적했고, looperhacks는 링크한 것은 Zed의 UI이고
GPUI 자체는 Apache라고 바로잡았다.[^throwaway69123][^looperhacks]
Zed 저장소의 `crates/ui`에는 실제로 `LICENSE-GPL` 파일이 있다.[^zed-ui-license]
GPUI로 앱을 만드는 사람이 Zed의 UI 컴포넌트를
가져다 쓰려면 이 층위를 따로 확인해야 한다.

### wgpu 도입의 양면

wgpu 전환은 Linux의 멈춤과 충돌 이슈를 크게 줄였고 웹으로 가는 길도 열었다.
반면 PR 스레드에서는 메모리 사용이 쟁점이 되었다.
bowenxuuu는 Windows에서 공식 wgpu 예제의 빈 창이 약 100MB를 쓰는데
GPUI의 빈 창은 약 10MB라고 지적했고,
zeux는 Linux에서 GPU 메모리 사용이 크게 늘었다고 보고했다.
작성자 zortax는 호스트 메모리는 오히려 줄었다고
답했는데, zeux가 본 것은 GPU 메모리 열이라고 바로잡았다.
스레드에 보이는 범위에서는 GPU 메모리 차이에 대한 결론이 나오지 않았고,
Windows와 macOS의 자체 렌더러 유지는 이런 비용 때문이기도 하다.[^zed-pr]

### 릴리스 간격과 문서의 시차

0.2.2가 2025년 10월 22일에 나온 뒤 0.3.0은
2026년 12월 9일에 나왔다.[^crates-versions]
그 사이 개발은 Zed 저장소의 `crates/gpui`에서 이어졌고,
crates.io의 버전만 보는 사용자는 413일치 변화를 한 번에 만난다.
Unreleased의 호환 변경 목록에는 crate 이름 변경과 `WindowParams`의
필드 교체가 들어 있어서, 이전 버전 기준으로 쓴 글이나 예제를 새 버전에
그대로 옮기면 이름과 시그니처가 맞지 않을 수 있다.[^release-notes]

### 메서드 체이닝 API는 호불호가 갈린다

홈페이지 첫 화면의 예제는
`div().flex().flex_col().gap_3()...`처럼 길게 이어진다.
kayson은 이것이 끔찍해 보이고 더 나은 방법이 있을 것이라고
했고,[^kayson] tcallred는 UI를 표현하는 데는 Swift와
Kotlin 같은 꼬리 람다 문법이 있으면 충분하다고 했다.[^tcallred]
2024년의 HN 스레드에서는 erikaww가 HTML과 CSS와 JS를 쓸 수 있는
Tauri 대신 이 프레임워크를 쓸 이유가 무엇이냐고 물었고,[^erikaww]
mgrandl은 이미 상태와 로직을 모두 Rust에 두고 있어서
Tauri 명령과 리스너를 건너뛰고 기존 구조체에 렌더러를 바로 구현할 수 있고
웹뷰를 거치지 않으니 지연이 더 낮을 것이라고 답했다.[^mgrandl]
이 답은 이 프레임워크가 누구에게 맞는지를 보여 준다.
Rust로 앱 로직을 이미 가진 사람에게는 이점이 크고,
웹 기술에 익숙한 사람에게는 진입 비용이 크다.

## 인사이트

### 가장 큰 이용자가 만든 도구라는 점이 장점이자 위험이다

GPUI는 Zed와 Delta라는 실제 큰 앱이 쓰는 프레임워크이므로 편집기에
필요한 요소(큰 목록, 사용자 지정 레이아웃, 키 입력 처리)가 검증되어 있다.
HN에서 the__alchemist는 이 프레임워크가 투자를 받은 회사의 것이라 소셜 미디어의
관심을 더 받는 것 같다고 말했고,[^the__alchemist-vc] Buttons840은 돈을 받는 팀이
있으면 진행과 최소한의 커뮤니티가 있으리라 기대한다고 보탰다.[^buttons840]
그러나 같은 이유로 Zed의 필요가 우선이고 외부 사용자의 필요는 그 뒤다.
독립 저장소가 이 긴장을 없애지는 않고, Sobo가 글에서 밝힌 대로
GPUI를 쓰는 회사들과 책임을 나누는 논의가 앞으로의 변수다.[^blog]

### 선택의 기준은 UI의 종류가 아니라 앱 로직이 어디에 있느냐다

mgrandl의 답은 GPUI가 UI를 그리는 도구를 넘어 앱의 상태와 로직이
Rust에 있을 때 그 구조체에 바로 렌더러를 붙이는 방식이라는 점을 보여 준다.
웹 UI는 로직과 화면을 명령과 이벤트로 나누고,
GPUI는 둘을 같은 언어와 같은 메모리에 둔다.
그러므로 도입 판단은 화면이 얼마나 복잡한가가 아니라 앱의 핵심이 이미 Rust인가,
그리고 접근성과 국제화를 직접 책임질 수 있는가에 달려 있다.

[GPUI 독립 저장소 이전](gpui-own-repository.md)에서 정리했듯,
한 플랫폼만 노리는 팀에게는 계산이 달라진다.
tensor는 Mac만 노리고 진짜 Mac 경험을 원한다면 Swift를 권했다.[^tensor-swift]

### 앱을 만드는 도구에서 에이전트가 읽는 도구로

공식 문서의 여러 개념 장은 저장소 예제를 실행하는 명령을 안내하고,
저장소는 `AGENTS.md`와 `.agents/skills`로 코딩 에이전트에게 맥락을 준다.
Zed의 글은 에이전트 덕분에 Rust의 학습 곡선이라는 비용이 줄었고
그래서 더 많은 팀이 GPUI를 찾는다고 주장한다.[^blog]
이전 발표 스레드에서 rubyn00bie가 에이전트로 접근성 코드를
일주일 만에 채웠다는 사례를 든 것도 같은 흐름이다.[^rubyn00bie]
한편 기여 정책은 자율 에이전트의 기여를 받지 않는다고 한다.[^contributing]
GPUI를 쓰는 쪽에서 에이전트가 늘수록 문서의 예제가 실제로 컴파일되는가,
오래된 글의 코드가 새 버전과 어긋나지 않는가가 채택의 실질 비용이 된다.

### 결론을 바꿀 관찰

독립 저장소는 12월 9일에 실현되었으므로, 남은 질문은 1.0과 안정 정책이다.
다음 minor 릴리스가 위 호환 변경 다섯 건을 어떤 이주 안내와 함께 내는지,
0.3.0 이후 릴리스 주기가 짧아지는지가 첫 관찰 지점이다.
접근성 문서가 화면 낭독기에서 실제로
동작한다는 외부 앱 사례가 나오면 가장 큰 의문이 풀린다.
Zed 밖의 회사가 병합 권한이나 관리 책임을 나눠 갖는다는
발표가 나오면 외부 사용자의 위험이 크게 줄어든다.
Discord 클라이언트가 출시되어 접근성과 입력기를
어떻게 다루는지 알려지면 이 프레임워크가 큰 앱의 요구를 감당하는지가 드러난다.

---

[^blog]: Zed Blog, [GPUI Has Its Own Repository](https://zed.dev/blog/gpui-own-repository), 2026-12-09

[^crates]: crates.io, [gpui](https://crates.io/crates/gpui), 2026-12-11

[^crates-versions]: crates.io, [gpui versions](https://crates.io/crates/gpui/versions), 2026-12-11

[^discussion]: GitHub, [Please extract GPUI (zed-industries/zed Discussion #30515)](https://github.com/zed-industries/zed/discussions/30515), 2025-05-11

[^readme]: GitHub, [Welcome to GPUI! (zed-industries/zed, crates/gpui/README.md)](https://github.com/zed-industries/zed/blob/main/crates/gpui/README.md), 2026-06-09

[^doc-intro]: GitHub, [Introduction to GPUI](https://github.com/zed-industries/gpui/blob/main/docs/src/introduction.md), 2026-12-11

[^doc-install]: GitHub, [Installation](https://github.com/zed-industries/gpui/blob/main/docs/src/installation.md), 2026-12-11

[^doc-quickstart]: GitHub, [Quick Start](https://github.com/zed-industries/gpui/blob/main/docs/src/quick-start.md), 2026-12-11

[^doc-concepts]: GitHub, [Overview](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/overview.md), 2026-12-11

[^doc-entities]: GitHub, [Entities and Data Flow](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/entities.md), 2026-12-11

[^doc-contexts]: GitHub, [Contexts](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/contexts.md), 2026-12-11

[^doc-views]: GitHub, [Views and Elements](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/views-elements.md), 2026-12-11

[^doc-actions]: GitHub, [Actions and Key Bindings](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/actions.md), 2026-12-11

[^doc-focus]: GitHub, [Focus](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/focus.md), 2026-12-11

[^doc-async]: GitHub, [Async and Background Work](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/async.md), 2026-12-11

[^doc-testing]: GitHub, [Testing](https://github.com/zed-industries/gpui/blob/main/docs/src/concepts/testing.md), 2026-12-11

[^doc-a11y]: GitHub, [Accessibility](https://github.com/zed-industries/gpui/blob/main/docs/src/app/accessibility.md), 2026-12-11

[^doc-macos]: GitHub, [macOS](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/macos.md), 2026-12-11

[^doc-linux]: GitHub, [Linux](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/linux.md), 2026-12-11

[^doc-windows]: GitHub, [Windows](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/windows.md), 2026-12-11

[^doc-web]: GitHub, [Web](https://github.com/zed-industries/gpui/blob/main/docs/src/platforms/web.md), 2026-12-11

[^doc-versioning]: GitHub, [Versioning and Releases](https://github.com/zed-industries/gpui/blob/main/docs/src/reference/versioning.md), 2026-12-11

[^doc-troubleshooting]: GitHub, [Troubleshooting](https://github.com/zed-industries/gpui/blob/main/docs/src/troubleshooting.md), 2026-12-11

[^doc-examples]: GitHub, [Example Gallery](https://github.com/zed-industries/gpui/blob/main/docs/src/examples.md), 2026-12-11

[^release-notes]: GitHub, [Release Notes](https://github.com/zed-industries/gpui/blob/main/RELEASE_NOTES.md), 2026-12-11

[^contributing]: GitHub, [Contributing to GPUI](https://github.com/zed-industries/gpui/blob/main/CONTRIBUTING.md), 2026-12-11

[^agents-md]: GitHub, [Working on GPUI](https://github.com/zed-industries/gpui/blob/main/AGENTS.md), 2026-12-11

[^awesome]: GitHub, [awesome-gpui](https://github.com/zed-industries/awesome-gpui), 2026-12-11

[^zortax]: Zortax Blog, [A Critique of GPUI](https://blog.zortax.de/posts/a-critique-of-gpui), 2026-11-08

[^zed-ui-license]: GitHub, [crates/ui/LICENSE-GPL (zed-industries/zed)](https://github.com/zed-industries/zed/blob/main/crates/ui/LICENSE-GPL), 2026-12-11

[^nixosbestos]: <https://news.ycombinator.com/item?id=50620417>

[^ciantic]: <https://news.ycombinator.com/item?id=50620558>

[^guipsp]: <https://news.ycombinator.com/item?id=50630383>

[^thecoreh]: <https://news.ycombinator.com/item?id=50637020>

[^chubs]: <https://news.ycombinator.com/item?id=50622846>

[^slopinthebag]: <https://news.ycombinator.com/item?id=50621267>

[^nicoburns]: <https://news.ycombinator.com/item?id=50621681>

[^rubyn00bie]: <https://news.ycombinator.com/item?id=50622179>

[^cameron1024]: <https://news.ycombinator.com/item?id=50635045>

[^skohan]: <https://news.ycombinator.com/item?id=50624940>

[^echelon]: <https://news.ycombinator.com/item?id=50622923>

[^throwaway69123]: <https://news.ycombinator.com/item?id=50621080>

[^looperhacks]: <https://news.ycombinator.com/item?id=50625673>

[^the__alchemist]: <https://news.ycombinator.com/item?id=50379999>

[^the__alchemist-vc]: <https://news.ycombinator.com/item?id=50622903>

[^buttons840]: <https://news.ycombinator.com/item?id=50623648>

[^eviks]: <https://news.ycombinator.com/item?id=50380894>

[^Daedren]: <https://news.ycombinator.com/item?id=50379235>

[^mintflow]: <https://news.ycombinator.com/item?id=50379359>

[^tensor]: <https://news.ycombinator.com/item?id=50383192>

[^tensor-swift]: <https://news.ycombinator.com/item?id=50834827>

[^kayson]: <https://news.ycombinator.com/item?id=50379724>

[^tcallred]: <https://news.ycombinator.com/item?id=50381689>

[^erikaww]: <https://news.ycombinator.com/item?id=39124765>

[^mgrandl]: <https://news.ycombinator.com/item?id=39126509>

[^x-complexity]: <https://news.ycombinator.com/item?id=50422111>

[^rramon]: <https://news.ycombinator.com/item?id=50421081>

[^virtualritz]: <https://news.ycombinator.com/item?id=50423361>

[^koolala]: <https://news.ycombinator.com/item?id=50421232>

[^zed-pr]: GitHub, [gpui: Remove blade, reimplement linux renderer with wgpu (zed-industries/zed #46758)](https://github.com/zed-industries/zed/pull/46758), 2026-02-13

[^gpui-agents]: GitHub, [Working on GPUI](https://github.com/zed-industries/gpui/blob/main/AGENTS.md), 2026-12-11
