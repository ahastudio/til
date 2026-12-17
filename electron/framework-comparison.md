# Electron과 대안 데스크톱 프레임워크 비교

## 목차

- [소개](#소개)
- [한눈에 보는 비교](#한눈에-보는-비교)
- [프로젝트별 구조](#프로젝트별-구조)
  - [Electron](#electron)
  - [Tauri](#tauri)
  - [Wails](#wails)
  - [Electrobun](#electrobun)
  - [Neutralinojs](#neutralinojs)
- [시작하기](#시작하기)
- [프런트엔드와 백엔드의 통신](#프런트엔드와-백엔드의-통신)
- [보안 모델](#보안-모델)
  - [Electron의 보안 모델](#electron의-보안-모델)
  - [Tauri의 보안 모델](#tauri의-보안-모델)
  - [Wails의 보안 모델](#wails의-보안-모델)
  - [Neutralinojs의 보안 모델](#neutralinojs의-보안-모델)
  - [Electrobun의 보안 모델](#electrobun의-보안-모델)
- [번들 크기와 성능 주장](#번들-크기와-성능-주장)
- [업데이트와 배포](#업데이트와-배포)
  - [Electron의 배포](#electron의-배포)
  - [Tauri의 배포](#tauri의-배포)
  - [Wails의 배포](#wails의-배포)
  - [Electrobun의 배포](#electrobun의-배포)
  - [Neutralinojs의 배포](#neutralinojs의-배포)
- [플랫폼과 언어](#플랫폼과-언어)
- [시스템 webview 논쟁](#시스템-webview-논쟁)
- [같은 용도의 다른 선택지](#같은-용도의-다른-선택지)
- [성숙도와 운영 주체](#성숙도와-운영-주체)
- [선택 기준](#선택-기준)
- [분석](#분석)
  - [갈림길은 엔진을 앱이 가지느냐 운영체제에 맡기느냐다](#갈림길은-엔진을-앱이-가지느냐-운영체제에-맡기느냐다)
  - [백엔드 언어가 곧 팀의 재료 선택이다](#백엔드-언어가-곧-팀의-재료-선택이다)
  - [보안은 경계를 어디에 긋느냐의 문제다](#보안은-경계를-어디에-긋느냐의-문제다)
  - [배포 도구가 프레임워크의 경쟁 무대가 됐다](#배포-도구가-프레임워크의-경쟁-무대가-됐다)
  - [같은 앱을 창과 브라우저와 서버로 돌리는 설계도 나온다](#같은-앱을-창과-브라우저와-서버로-돌리는-설계도-나온다)
- [비평](#비평)
  - [공식 소개의 수치가 서로 맞지 않는다](#공식-소개의-수치가-서로-맞지-않는다)
  - [제작자가 만든 비교표는 제작자의 선택지를 유리하게 놓는다](#제작자가-만든-비교표는-제작자의-선택지를-유리하게-놓는다)
  - [시스템 webview는 렌더링 차이를 사용자에게 넘긴다](#시스템-webview는-렌더링-차이를-사용자에게-넘긴다)
  - [운영 주체의 규모가 다섯 프로젝트에서 크게 다르다](#운영-주체의-규모가-다섯-프로젝트에서-크게-다르다)
  - [런타임과 언어 조합이 늘면 비용도 늘어난다](#런타임과-언어-조합이-늘면-비용도-늘어난다)
  - [안정 선언의 범위를 읽어야 한다](#안정-선언의-범위를-읽어야-한다)
- [인사이트](#인사이트)
  - [크기 경쟁은 끝나고 일관성과 배포 경험의 경쟁이 시작됐다](#크기-경쟁은-끝나고-일관성과-배포-경험의-경쟁이-시작됐다)
  - [선택은 한 번에 되돌리기 어렵다](#선택은-한-번에-되돌리기-어렵다)
  - [권한을 선언으로 모아 두면 검토가 쉬워진다](#권한을-선언으로-모아-두면-검토가-쉬워진다)
  - [시작은 가장 작은 앱 하나를 두 도구로 만들어 보는 것이다](#시작은-가장-작은-앱-하나를-두-도구로-만들어-보는-것이다)

## 소개

HTML, CSS, JavaScript로 데스크톱 앱을 만드는 방식은 [Electron](README.md)이
열었고, 지금은 같은 방식을 다른 구조로 구현한 프레임워크가 여럿이다.
[Tauri](../rust/tauri.md), [Wails](../go/wails.md),
[Electrobun](../javascript/electrobun.md),
[Neutralinojs](../nodejs/neutralinojs.md)가 그 대표이고,
Electron을 기준점으로 놓고 넷을 같은 항목으로 견준다.
Electron의 README는 자신을 JavaScript, HTML,
CSS로 크로스 플랫폼 데스크톱 앱을 만드는 도구로 소개한다.[^electron-readme]
나머지 넷은 웹 프런트엔드를 쓴다는 점은 같지만, 화면을 그리는 엔진을 앱에
넣지 않고 운영체제가 이미 가진 시스템 webview에 맡기는 쪽으로 기운다.
이 갈림길 하나에서 번들 크기, 보안 패치의 경로,
플랫폼별 렌더링 차이가 모두 따라 나온다.

다섯 도구가 실제로 갈라지는 곳은 네 군데다.
화면 엔진을 앱이 가지느냐 운영체제에 맡기느냐, 백엔드를 어떤 언어로 쓰느냐,
프런트엔드와 백엔드가 무엇으로 통신하느냐, 보안 경계를 어디에 두느냐다.
뒤의 절들은 이 네 축을 차례로 다루고, 업데이트와 배포,
개발 경험, 운영 주체의 성숙도를 더한 다음 선택 기준으로 닫는다.

## 한눈에 보는 비교

| 항목              | Electron                  | Tauri                         | Wails                         | Electrobun                                       | Neutralinojs            |
| ----------------- | ------------------------- | ----------------------------- | ----------------------------- | ------------------------------------------------ | ----------------------- |
| 백엔드            | Node.js                   | Rust                          | Go                            | Bun 위의 TypeScript, 그 밖에 Zig, Rust, Go, Odin | 임의 언어(확장)         |
| 화면 엔진         | 내장 Chromium             | 시스템 WebView                | 시스템 WebView                | 시스템 webview, 선택적 CEF                       | 시스템 WebView          |
| 지원 대상         | 데스크톱                  | 데스크톱, iOS, Android        | 데스크톱 안정, 모바일 실험    | macOS, Windows, Linux                            | Linux, macOS, Windows   |
| 최신 안정판       | 45.8.1                    | 2.13.1                        | v3.0.0(2026-10-26)            | 2.x                                              | 6.11.0                  |
| 진행 중인 차기판  | 46.0.0 베타               | 3.0.0 알파                    | v3.2.0 나이틀리               | 2.0.9 베타 계열                                  | 나이틀리                |
| 시작 명령         | `create-electron-app`     | `npm create tauri-app@latest` | `wails3 init`                 | `bunx electrobun init`                           | `neu create`            |
| 번들러와 업데이터 | Electron Forge, 서명 필요 | 내장 번들러와 업데이터        | Taskfile 빌드, 앱 내 업데이터 | Hutch, 바이너리 차분 업데이트                    | `neu build`, 휴대용 zip |
| 라이선스          | MIT                       | MIT 또는 Apache 2.0           | MIT                           | MIT                                              | MIT(코어)               |
| 별 수             | 124,378                   | 113,739                       | 37,370                        | 13,150                                           | 8,715                   |

수치는 2026년 12월 17일 기준이다.
별 수, 최신 릴리스, 라이선스는 각 저장소의 GitHub 페이지에서
가져왔다.[^gh-electron][^gh-tauri][^gh-wails][^gh-electrobun][^gh-neutralino]
Neutralinojs는 코어가 MIT이고,
번들한 서드파티 라이브러리는 각자의 라이선스를 따른다.[^neu-readme]
Tauri의 코드는 MIT이거나, 해당되는 곳에서는 MIT와 Apache 2.0이다.[^tauri-readme]

## 프로젝트별 구조

### Electron

Electron은 Chromium의 멀티 프로세스 설계를 그대로 따른다.[^electron-process]
메인 프로세스가 Node.js에서 돌며 창, 앱 생명주기,
메뉴와 대화상자, 트레이를 맡는다.[^electron-process]
창마다 렌더러 프로세스가 하나씩 생기고,
렌더러는 Node.js나 Electron API에 직접 접근하지 못한다.[^electron-process]
렌더러가 로드되기 전에 도는 preload script가 Node.js 접근을 가지며, context
isolation이 그 코드를 페이지의 JavaScript와 갈라 놓는다.[^electron-process]
CPU를 많이 쓰거나 믿을 수 없는 작업은 메인 프로세스가 띄우는 utility process로
보낼 수 있고, 렌더러와는 `MessagePort`로 통신한다.[^electron-process]

엔진을 앱에 넣는 대가는 크기다.
Neutralinojs의 README는 Electron과 NW.js에서는 내장된 Chromium과 Node 때문에
단순한 앱도 비대해진다고 비판한다.[^neu-readme]
Electrobun이 2026년 10월 macOS arm64에서 잰 Hello world
다운로드 크기에서 Electron 45는 125MiB였다.[^eb-vs]
반대로 엔진이 앱에 들어 있으니 모든 사용자 기기에서 같은
렌더링 결과를 기대할 수 있다.
Electrobun의 비교표도 Electron을 고를 때로 모듈 생태계나
Electron 전용 API에 의존하는 경우를 꼽는다.[^eb-vs]

### Tauri

Tauri는 백엔드를 Rust로 컴파일한 바이너리로 두고, 프런트엔드는 HTML,
JS, CSS로 컴파일되는 어떤 프레임워크든 쓴다.[^tauri-readme]
핵심 크레이트 `tauri`가 런타임, 매크로, 유틸리티, API를 묶고,
컴파일할 때 `tauri.conf.json`을 읽으며 업데이트도 다룬다.[^tauri-arch]
창 처리는 winit을 확장한 포크인 `tao`가,
화면은 시스템 WebView를 하나의 인터페이스로 감싼 WRY가 맡는다.[^tauri-arch]
WRY는 macOS와 iOS에서 WKWebView, Windows에서 WebView2, Linux에서 WebKitGTK,
Android에서 Android System WebView를 쓴다.[^tauri-readme]
Tauri는 WebView 콘텐츠를 내보내려고 localhost HTTP 서버를 열지 않고
네이티브 WebView 프로토콜을 쓴다.[^tauri-readme]

기능은 플러그인으로 늘린다.
플러그인은 대개 Rust 기능, 연결 코드, JavaScript API를 한 묶음으로 제공하며
fs, sql, stronghold가 그 예다.[^tauri-arch]
2026년 12월 13일에는 `tauri-runtime-cef`를
포함한 v3 알파 릴리스가 나왔다.[^tauri-releases]
시스템 WebView 중심이던 구조에 CEF라는
Chromium 기반 런타임이 들어오는 것으로 읽힌다.

### Wails

Wails는 Go 코드와 웹 프런트엔드를 하나의 바이너리로 묶는다.[^wails-readme]
README는 Go 프로그램에 웹 인터페이스를 붙이는 전통적인 방법이 내장 웹 서버라고
짚고, Wails는 그 우회를 없애는 길이라고 소개한다.[^wails-readme]
저장소는 2018년 12월 15일에 만들어졌고,
v3의 첫 알파는 2023년 1월에 나왔다.[^gh-wails][^wails-v3]
v3.0.0은 2026년 10월 26일에 정식으로 나왔고,
6일 뒤인 11월 1일에 v3.1.0이 나왔다.[^wails-v300][^wails-v310]
v2와 v3는 CLI가 `wails`와 `wails3`로 따로여서
한 컴퓨터에 함께 설치할 수 있다.[^wails-readme]

v3는 애플리케이션, 창, 서비스, 이벤트,
플랫폼 기능을 모두 명시적으로 만들고 직접 말을 거는 객체로 둔다.[^wails-v300]
그래서 다중 창, 시스템 트레이, 백그라운드 서비스가
우회가 아니라 모델의 정상적인 일부가 된다.[^wails-v300]
Linux 기본 스택은 GTK4와 WebKitGTK 6.0이고,
네이티브 창 없이 같은 앱을 돌리는 서버 빌드도 있다.[^wails-v3]
정식 릴리스 노트에는 창마다 카메라, 마이크, 위치, 알림 권한을 정하는 지도와,
AI 도구가 실행 중인 앱을 조작하게 하는 MCP 서비스도 들어 있다.[^wails-v300]

### Electrobun

Electrobun은 TypeScript, Zig, Rust, Go, Odin으로 빠르고
작은 크로스 플랫폼 데스크톱 앱을 만드는 도구를 표방한다.[^eb-readme]
메인 프로세스의 런타임은 Bun이 기본이고, 제작자가 새로 만든 Cottontail(Zig와
JavaScriptCore 기반의 실험적 TypeScript 런타임)도 고를 수 있다.[^eb-launch]
2.0은 Hutch(패키지, 스크립트, 번들링, 도구 체인 고정, 릴리스를 묶는 CLI)와
Warren(SolidJS에서 영감을 받은 반응형 프레임워크)을 함께 내놓았다.[^eb-launch]
시스템 webview를 쓰면 번들이 작고, 일관성이 더 중요하면
`bundleCEF` 옵션으로 Chromium을 묶어 버전을 고정할 수 있다.[^eb-readme]
`bundleWGPU`를 쓰면 webview 없이 TypeScript에서
WGPU로 네이티브 GPU 표면을 직접 다룬다.[^eb-readme]
`<electrobun-webview>` 요소는 격리된 webview를 iframe처럼 화면에 합성하고,
같은 API가 시스템 webview와 CEF에서 모두 동작한다.[^eb-launch]

화면 엔진을 프로젝트가 고를 수 있다는 점은
Electron과 Tauri 사이의 중간 지점에 서 있다는 뜻이다.
README가 꼽는 구성 요소에는 Three.js와 Babylon.js 어댑터도 있어서, 게임이나
그래픽 도구처럼 GPU 표면이 중요한 앱을 겨냥한다는 방향이 드러난다.[^eb-readme]

### Neutralinojs

Neutralinojs는 Chromium을 넣지 않고
운영체제의 웹 브라우저 라이브러리(Linux의 gtk-webkit2 등)를 쓴다.[^neu-readme]
네이티브 기능은 WebSocket 연결로 호출하고,
프런트엔드 파일은 내장된 정적 웹 서버가 내보낸다.[^neu-readme]
저장소는 2018년에 시작했다.[^gh-neutralino]
`neu build`는 한 번에 모든 지원 플랫폼의 바이너리를 `dist`에 만들고,
모든 플랫폼이 공유하는 `resources.neu`(ASAR 아카이브)를 함께 낸다.[^neu-doc]
배포는 휴대용 zip, 독립 설치 파일,
네트워크 기반의 작은 설치 파일 가운데 고른다.[^neu-doc]

실행 모드가 넷이다.
`window`는 네이티브 창, `browser`는 사용자의 기본 브라우저,
`cloud`는 네트워크에 내놓을 수 있는 백그라운드 서버, `chrome`은
Chrome이나 Chromium 또는 Edge가 필요한 Chrome 애플리케이션 형태다.[^neu-modes]
v6.11.0은 `tryFallbackModes`를 켜면 window 모드 실행이 실패했을 때 window,
chrome, browser 순으로 다시 시도한다.[^neu-release]

## 시작하기

| 프레임워크   | 시작 명령                                                   | 개발 루프                                                      |
| ------------ | ----------------------------------------------------------- | -------------------------------------------------------------- |
| Electron     | `create-electron-app import`로 기존 프로젝트를 Forge로 변환 | `start`, `package`, `make` 스크립트                            |
| Tauri        | `npm create tauri-app@latest`                               | VS Code 확장과 CI용 GitHub Action 제공                         |
| Wails        | `wails3 init -n myapp -t vanilla`                           | `wails3 dev`가 프런트엔드 핫 리로드와 Go 재빌드를 한 번에 실행 |
| Electrobun   | `bunx electrobun init` 또는 `hutch electrobun init`         | 템플릿을 골라 시작                                             |
| Neutralinojs | `neu create hello-world`                                    | `neu run`, 컴파일 없이 `neu build`                             |

시작 명령의 출처는 각 프로젝트의
문서다.[^electron-forge][^tauri-readme][^wails-doc][^eb-readme][^neu-readme]
Electron은 패키징 도구를 내장하지 않아서 Electron Forge를 쓴다.[^electron-forge]
Forge의 `create-electron-app import`는 기존 프로젝트를 변환해 `start`,
`package`, `make` 스크립트와 `forge.config.js`를 추가한다.[^electron-forge]
Wails의 안내형 마법사 `wails3 setup`은 시스템을 점검하고
필요한 것을 설치하며, 홈페이지는 이를 실험 기능으로 표시한다.[^wails-doc]
Wails v3는 Go 1.26 이상을 요구한다.[^wails-v300]
Neutralinojs의 README는 빌드에 컴파일이 없어 1초도
걸리지 않는다고 밝힌다.[^neu-readme]
Electrobun의 Hutch는 JavaScript 의존성을 내장 해석기로 설치하고 `hutch.lock`을
쓰며, 프로젝트 설정에서 npm, Bun, pnpm, Yarn을 대신 고를 수도 있다.[^eb-readme]

## 프런트엔드와 백엔드의 통신

| 프레임워크   | 통신 방식                                    | 경계에서 하는 일                                 |
| ------------ | -------------------------------------------- | ------------------------------------------------ |
| Electron     | IPC와 preload script                         | `contextBridge`로 노출한 API만 페이지가 호출     |
| Tauri        | IPC 위의 코어 명령                           | capability가 호출 가능한 명령을 정함             |
| Wails        | Go 메서드를 JavaScript에서 호출              | Go 구조체와 메서드의 TypeScript 정의를 자동 생성 |
| Electrobun   | 메인과 webview 사이의 타입이 있는 RPC        | 두 프로세스를 격리하고 호출은 타입으로 검사      |
| Neutralinojs | WebSocket과 JavaScript 클라이언트 라이브러리 | 확장은 별도 프로세스와 IPC                       |

Electron에서는 preload script가 렌더러보다 먼저 돌며
Node.js 접근을 가진다.[^electron-process]
`contextBridge`가 고른 API만 안전하게 페이지에 노출한다.[^electron-process]
Tauri에서는 WebView의 프런트엔드가 신뢰할 수 없는 쪽이고,
시스템 자원에는 IPC 계층을 거쳐서만 닿는다.[^tauri-security]
Tauri의 JavaScript API는 webview 메시지 전달로 Rust를 호출하고
백엔드 이벤트를 받는다.[^tauri-arch]
Wails의 README는 Go 메서드를 JavaScript에서 쉽게 부르고,
Go 구조체와 메서드의 TypeScript 정의를 자동 생성한다고 적는다.[^wails-readme]
v3는 `wails3 generate bindings`가 Go 소스를 정적 분석해 TypeScript 타입을
만들어 주석과 매개변수 이름까지 보존한다.[^wails-v300]
Electrobun의 프로젝트 목표 목록은 메인과 webview 프로세스의 격리,
그리고 그 사이의 빠르고 타입이 있는 RPC를 첫머리에 둔다.[^eb-readme]
Neutralinojs는 JavaScript 클라이언트 라이브러리를 내장하고,
어떤 언어로 쓴 확장과도 IPC로 이어진다.[^neu-readme]

메인과 webview 사이의 복사 비용은 별개의 문제다.
HN에서 bobajeff는 메인 프로세스와 webview가 격리되어 데이터를 IPC로
주고받아야 하므로, ffmpeg로 영상을 디코딩해 프레임마다 화면으로
복사하는 앱에는 부담이 된다고 우려했다.[^bobajeff]
afavour는 webview가 UI 용도라면 영향을 받는 앱은 아주 적다고 답했다.[^afavour]
Electrobun의 네이티브 GPU 표면은 이 복사를 피하는 경로이지만,
어떤 작업을 어느 쪽에 두는지는 앱을 설계하는 사람이 정해야 한다.

## 보안 모델

### Electron의 보안 모델

Electron의 보안 문서는 스무 개 항목의 점검표를 싣는다.[^electron-security]
원격 콘텐츠를 Node.js 통합과 함께 실행하지 말 것, 모든 렌더러에서
context isolation과 프로세스 sandbox를 켤 것, CSP를 엄격하게 정의할 것,
이동과 새 창 생성을 제한할 것, IPC 메시지의 보낸 쪽을 검증할 것,
`file://` 대신 사용자 지정 프로토콜을 쓸 것이 그 예다.[^electron-security]
기본값은 시간이 지나며 안전한 쪽으로 옮겨 왔다.
`nodeIntegration`은 5.0.0부터 꺼져 있고, `contextIsolation`은 12.0.0부터,
렌더러 sandbox는 20.0.0부터 켜져 있다.[^electron-security]
쓰지 않는 기능은 fuse를 뒤집어 끌 수도 있다.[^electron-security]
Chromium이 앱과 함께 배포되므로 Chromium의
취약점 수정은 앱 업데이트로 사용자에게 가야 하고,
점검표도 Electron을 최신으로 유지하라고 적는다.[^electron-security]
Electron 팀은 최신 안정 메이저 세 개를 지원한다.[^electron-timelines]

### Tauri의 보안 모델

Tauri의 보안 문서는 신뢰 경계를 분명히 긋는다.[^tauri-security]
Rust 코어와 플러그인은 시스템 전체에 접근할 수 있고,
WebView의 프런트엔드 코드는 신뢰하지 않는다.[^tauri-security]
앱 설정의 capability가 WebView가 부를 수 있는 코어 명령을 정하고,
permission이 명령을 열고 닫으며,
scope가 명령 구현 안에서 더 세밀한 한도를 건다.[^tauri-security]
CSP와 isolation pattern으로 프런트엔드의
공격 면을 줄일 수도 있다.[^tauri-security]
시스템 WebView를 쓰는 덕에 보안 패치가 앱 개발자보다 빨리 사용자에게
닿는다는 점도 문서가 직접 내세우는 이점이다.[^tauri-security]

Tauri에서 외부 실행 파일을 쓰려면 sidecar 설정을 거쳐야 한다.
`tauri.conf.json`의 `externalBin`에 바이너리를 적고,
플랫폼 triple을 이름에 붙인 사본을 두며, capability에서 `shell:allow-execute`를
`"sidecar": true` 항목으로 허용해야 한다.[^tauri-sidecar]
허용할 인자는 같은 항목에 정적 값이나 정규식
`validator`로 적을 수 있다.[^tauri-sidecar]
즉 네이티브 호출 권한이 코드가 아니라 파일 한 곳에 선언되어 검토할 수 있다.

### Wails의 보안 모델

Wails v3의 정식 릴리스 노트는 공개된 v3 보안 권고를 하나만 빼고 모두 고쳤고,
나머지 하나(GHSA-2p5f-2gx8-mh8m)는 일부만 고쳤다고 적는다.[^wails-v300]
창마다 카메라, 마이크, 위치, 알림 권한을 정하는
지도도 이 릴리스에 들어 있다.[^wails-v300]
Go 쪽에서는 `crypto/x509` 보안 수정이
들어간 Go 1.26.10이나 1.27.3 이상을 권한다.[^wails-v300]

### Neutralinojs의 보안 모델

Neutralinojs는 `nativeBlockList`와 `nativeAllowList`로
위험한 네이티브 작업을 막거나 허용하게 하고,
관리자 권한으로 시작하면 웹 앱도 같은 권한을 가진다고 경고한다.[^neu-modes]
`cloud` 모드는 프레임워크를 공용 네트워크에
노출하므로 이 설정이 특히 중요하다.[^neu-modes]
공식 사전 빌드 바이너리를 쓰기 전에 보안 정책을
확인하라는 안내도 문서에 있다.[^neu-doc]

### Electrobun의 보안 모델

Electrobun은 메인과 webview의 프로세스 격리를 목표로 꼽고, 문서는
검증된 업데이트와 트랜잭션 방식의 교체, 롤백을 앞세운다.[^eb-readme][^eb-docs]

## 번들 크기와 성능 주장

다섯 프로젝트의 크기 주장은 서로 같은 조건에서 잰 값이 아니어서
한 표에 묶을 수 없고, 출처별로 읽어야 한다.

| 출처                  | 주장                                                                                                                                                    | 측정 조건                                              |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Electrobun의 비교표   | Hello world 다운로드: Zig와 시스템 webview 1.7MiB, GPU 화면만 4.5MiB, Cottontail 위의 TypeScript 18MiB, Bun 위의 TypeScript 31MiB, Electron 45는 125MiB | 2026년 10월 macOS arm64, 제작자가 측정, Tauri는 미측정 |
| Neutralinojs 홈페이지 | 압축하지 않은 단순한 앱 약 2MB, 압축하면 약 0.5MB                                                                                                       | 조건 없음                                              |
| Wails 홈페이지        | 바이너리 약 15MB, 메모리 약 10MB, 시작 0.5초 미만(Electron은 150MB, 100MB 이상, 2~3초)                                                                  | 조건 없음                                              |
| Tauri 문서            | 시스템 WebView를 쓰고 런타임을 싣지 않아 작다는 서술                                                                                                    | 수치 없음                                              |

수치의 출처는 각 문서다.[^eb-vs][^neu-home][^wails-home][^tauri-arch]
Electrobun이 CEF를 묶은 경우의 크기는 비교표에 나와 있지 않다.[^eb-vs]
Electron의 Hello world가 크게 나오는 까닭을 HN의
DanielHB는 자체 브라우저 위에 V8 환경을 하나 더 두고
Node.js용 V8까지 따로 돌리기 때문이라고 설명했다.[^danielhb]
GeekNews의 kankala도 웹 서버 없이 GUI만 쓰므로
Electron보다 훨씬 가볍다고 적었다.[^gn-kankala]

## 업데이트와 배포

### Electron의 배포

Electron은 패키징 도구를 내장하지 않고 Electron Forge가 `@electron/packager`,
`@electron/osx-sign` 같은 도구를 하나의 CLI로 묶는다.[^electron-forge]
`make`는 먼저 `package`로 앱 코드를 Electron 바이너리와 묶고,
설정된 maker가 운영체제별 배포물을 `out` 폴더에 만든다.[^electron-forge]
코드 서명을 강하게 권하며 자동 업데이트에는 서명이 필수다.[^electron-forge]
macOS에서는 앱 패키징 단계에서 서명하고
공증은 `osxNotarize`로 설정한다.[^electron-forge]
Windows에서는 설치 파일을 인증서 파일과 비밀번호로 서명한다.[^electron-forge]

### Tauri의 배포

Tauri의 내장 번들러는 `.app`, `.dmg`, `.deb`, `.rpm`,
`.AppImage`와 NSIS 기반 `.exe`, WiX 기반 `.msi`를 만든다.[^tauri-readme]
번들러는 Rust 라이브러리이며 Tauri 프로젝트 밖에서도 쓸 수 있다.[^tauri-arch]
데스크톱 앱을 위한 자체 업데이터와 시스템 트레이 아이콘,
네이티브 알림도 내장이다.[^tauri-readme]
CI용 GitHub Action과 VS Code 확장이 있다.[^tauri-readme]

### Wails의 배포

v3의 빌드는 Taskfile 기반이어서 보이고, 검사하고, 확장할 수 있다.[^wails-v3]
교차 컴파일, 코드 서명, 설치 파일 패키징, 앱 내 업데이터를 제공한다.[^wails-doc]
정식 릴리스 노트에 따르면 업데이터는 교체할 수 있는 제공자(GitHub
Releases 포함), 암호 검증, 원자적 교체와 롤백을 갖춘다.[^wails-v300]
릴리스는 이제 주간 릴리스가 마이너를 올리고, 나이틀리가 다음 주간 릴리스를
미리 보여 주며, 핫픽스가 패치를 올리는 리듬이다.[^wails-v300]

### Electrobun의 배포

배포 도구가 Electrobun의 가장 큰 차별점이다.
자체 압축 해제 번들은 Zstandard 압축을 쓰고, Zig로 최적화한 BSDIFF 구현은
kilobyte 단위의 업데이트를 만들 수 있다.[^eb-readme]
홈페이지는 바이너리 차분 업데이트가 약 4KB부터라고 설명한다.[^eb-home]
업데이트는 모든 정적 HTTPS 호스트에서 내려줄 수 있고,
Electrobun Cloud의 Managed Deploys를 쓸 수도 있다.[^eb-readme]
안정 채널과 canary 채널을 나란히 빌드해 각자의 설치 파일과
업데이트 줄기를 둘 수 있다.[^eb-docs]
Electrobun Cloud는 릴리스 호스팅과 사용 분석을 제공하는 선택 서비스이며,
요금은 Free가 월 0달러, Pro가 월 25달러(1석, 앱 3개),
Team이 월 149달러(5석, 앱 15개)다.[^eb-pricing]

### Neutralinojs의 배포

`neu build`가 만드는 산출물은 Linux(x64,
armhf, arm64), macOS(x64, universal, arm64),
Windows(x64) 바이너리와 모든 플랫폼이 공유하는 `resources.neu`다.[^neu-doc]
`resources.neu`는 ASAR 아카이브여서 npm의 asar 도구로 풀 수 있다.[^neu-doc]
공식 사전 빌드 바이너리는 지원하는 구조에 한하고,
그 밖의 구조는 소스에서 직접 빌드해야 한다.[^neu-doc]

## 플랫폼과 언어

| 프레임워크   | 지원 플랫폼                                                                                                     |
| ------------ | --------------------------------------------------------------------------------------------------------------- |
| Electron     | 데스크톱                                                                                                        |
| Tauri        | Windows 10 이상, macOS 10.15 이상, Linux(v2는 webkit2gtk 4.1), iOS와 iPadOS 9 이상, Android 7 이상(현재 8 이상) |
| Wails        | Windows(amd64, arm64), macOS(Intel, Apple Silicon), Linux(amd64, arm64), 모바일은 실험적                        |
| Electrobun   | macOS, Windows, Linux                                                                                           |
| Neutralinojs | x64 Linux, macOS, Windows, ARM Linux는 4.6.0부터, ARM macOS는 4.10.0부터                                        |

플랫폼 정보의 출처는 각 문서다.[^tauri-readme][^wails-v3][^eb-readme][^neu-doc]
Electrobun은 Linux에서 GTK 3, WebKitGTK 4.1, Ayatana AppIndicator,
librsvg의 런타임 패키지가 사용자 기기에 있어야 하고,
빠진 공유 라이브러리는 런처가 알려 준다고 README는 적는다.[^eb-readme]
Wails는 모바일이 데스크톱 앱에서 이어진다고 주장하지만,
같은 페이지가 모바일 지원은 안정 호환성 약속 밖이라고 적는다.[^wails-doc]

언어 선택은 팀의 기술 스택과 가장 직접 맞닿는다.
백엔드가 Node.js인 Electron은 프런트엔드와 같은 언어로 앱 전체를 쓴다.
Tauri는 Rust, Wails는 Go를 백엔드에 요구하고, Electrobun은
TypeScript를 기본으로 하되 Zig, Rust, Go, Odin도 받는다.[^eb-readme]
Neutralinojs는 확장이라는 이름의 별도
프로세스로 어떤 언어든 붙인다.[^neu-readme]
Tauri도 sidecar로 Python 같은 다른 언어의 실행 파일을 묶어,
사용자가 Node.js나 Python을 따로 설치하지 않게 할 수 있다.[^tauri-sidecar]

## 시스템 webview 논쟁

시스템 webview를 쓰는 도구는 크기를 얻는
대신 플랫폼마다 다른 엔진을 앱이 받아들인다.
Tauri는 macOS에서 WKWebView, Windows에서 WebView2,
Linux에서 WebKitGTK를 쓴다.[^tauri-readme]
HN에서 hresvelgr는 시스템 webview를 피해 온 이유가 Windows의 Edge,
Mac의 Safari, Linux의 WebKit이나 Firefox 같은 서너 가지 엔진과의
호환성을 모두 유지해야 하기 때문이라고 짚었다.[^hresvelgr]
Neutralinojs 토론에서 whywhywhywhy도 Chrome 하나로만 테스트하는
데 익숙한 개발자가 많아서 다른 엔진 지원이 큰 부담이라고 말했다.[^whywhywhywhy]
meandmycode는 웹 개발자는 이미 이 문제를 겪고 있고
요즘 브라우저는 서로 훨씬 비슷하다고 반박했다.[^meandmycode]
flak48은 엔진을 앱에 묶지 않으면 엔진 버그가 발견될 때마다 사용자에게
새 바이너리를 배포해야 해서 오히려 영향이 더 크다고 짚었다.[^flak48]
GeekNews의 mammal은 주요 Linux 배포판이 기본 웹뷰를
제공하지 않는 것이 앱 생태계 확장의 장애이며,
GUI 운영체제라면 웹뷰가 기본 구성 요소여야 한다고 썼다.[^mammal]

Wails의 SPBS는 2022년 스레드에서 HTML 템플릿 기반 앱을 시도하다가
URL 라우팅이 없어 페이지 전환을 JavaScript로 처리해야 하고
네이티브 뒤로 가기 버튼도 없어서 SPA를 강제받는다고 적었다.[^spbs]
Neutralinojs에서는 iansinnott가 node 모듈을 지원하지 않아 기존 생태계를
쓸 수 없다는 이유로 접었다고 썼고,[^iansinnott] lf-non은 확장을 어떤
언어로든 써서 WebSocket으로 통신하면 되므로 치명적이지 않다고 답했다.[^lf-non]
schemescape는 첫 앱 튜토리얼이 Windows에서 흰 화면이
나오면 관리자 권한으로 명령을 실행해 UWP의 localhost 접근 제한을 풀라고
안내하는 점이 마음에 걸린다고 했다.[^schemescape]

## 같은 용도의 다른 선택지

Go로 데스크톱 앱을 쓰는 경우에는 웹 기반이 아닌 선택지도 있다.
HN에서 p2detar는 Go만으로 쓰는
네이티브 UI 툴킷 Fyne을 함께 보라고 권했다.[^p2detar]
piotr_bulinski의 Go 팀은 Wails와 Fyne으로 프로토타입을
만들어 비교한 뒤 Fyne을 택했다.[^piotr_bulinski]
반대로 jdiff는 Fyne이 빠르고 쉽지만 보기에 투박하고, 운영체제와
동작이 잘 어울리지 않으며 접근성 도구와 연동되지 않는다고 지적했다.[^jdiff]
웹 기반을 옹호하는 diath는 웹 기술에서는 변경이 즉시 화면에
반영되어 UI를 다듬기 쉽지만 대형 Qt 코드베이스에서는 헤더 하나를
바꿔도 컴파일이 오래 걸린다고 적었다.[^diath]
moribvndvs는 같은 앱을 두 번에서 여섯 번 쓰고
유지할 자원이 모두에게 있지는 않다고 덧붙였다.[^moribvndvs]
foresto는 Electron류가 개발자 편의를 얻는 대신 실행 효율을 희생하고
그 낭비가 사용자 기기마다 곱해진다고 비판했다.[^foresto]

mnafees는 Go로 만든 macOS 메뉴 막대 상주 앱이 2.5GB 이상의 메모리를
쓴다는 고객 신고를 받아 결국 Electron으로 옮겼다고 적었다.[^mnafees]
쓴 것은 systray와 Fyne 쪽 바인딩이며 Wails가 아니라는 점이 분명하고,
arghwhat는 Go의 GC가 아니라 바인딩 쪽의 자원 누수일 가능성을 물었다.[^arghwhat]
상주하는 앱은 어느 도구를 쓰든 메모리 사용을
직접 재어 봐야 한다는 점을 보여 주는 사례다.

## 성숙도와 운영 주체

| 프로젝트     | 현재 상태                            | 운영 주체                                                    |
| ------------ | ------------------------------------ | ------------------------------------------------------------ |
| Electron     | 45.8.1 안정판, 46.0.0 베타 진행      | 메이저를 8주마다 내는 팀                                     |
| Tauri        | 2.13.1 안정판, 3.0.0 알파 진행       | Commons Conservancy 안의 Tauri Programme                     |
| Wails        | v3.0.0 안정, v3.2.0 나이틀리 진행    | 알파 기간이 2023년 1월부터 정식까지 이어진 오픈소스 프로젝트 |
| Electrobun   | 2.x, 2.0.9 베타 계열 릴리스가 잇따름 | 한 사람이 집중해서 이끄는 프로젝트                           |
| Neutralinojs | 6.11.0 안정판(2026-11-30)            | 후원으로 운영되는 오픈소스 프로젝트                          |

Electron은 메이저를 8주마다 내며 각 메이저가
4주 알파와 4주 베타를 거친다.[^electron-timelines]
최신 안정 메이저 세 개를 지원하고, 각 계열에서는 가장 최근의
마이너만 수정을 받는다.[^electron-timelines]
Tauri는 지속 가능한 집단을 지향해 Commons Conservancy 안의
한 프로그램으로 운영되고, Open Collective로 후원을 받으며
CrabNebula가 파트너로 올라 있다.[^tauri-readme]
Wails의 v3 베타 공지는 알파 기간이 2023년 1월부터 2년 반을 넘었다고
스스로 인정하고, 명시적 베타, RC,
GA 마일스톤과 WEP 제안 절차를 도입했다고 밝힌다.[^wails-v3]
정식 릴리스 뒤에도 주간 릴리스가 이어졌고, 릴리스 노트는 v2에서 v3로의
이동이 버전 번호 변경이 아니라 실제 포팅이라고 스스로 밝힌다.[^wails-v300]
Electrobun의 README는 기여 안내에서 집중과 실행에 최적화하고 있으며 이슈나
pull request를 검토하거나 병합해 주리라 기대하지 말라고 적는다.[^eb-readme]
Neutralinojs는 Patreon과 GitHub Sponsors의 후원을 받는다고 밝힌다.[^neu-readme]

## 선택 기준

| 상황                                                 | 후보         | 이유                                                              |
| ---------------------------------------------------- | ------------ | ----------------------------------------------------------------- |
| 이미 웹 팀이 있고 렌더링을 완전히 통제해야 한다      | Electron     | 엔진이 앱에 들어 있어 사용자 기기마다 같은 화면이 나온다          |
| Node.js 모듈 생태계나 Electron 전용 API에 의존한다   | Electron     | Electrobun의 비교표도 이 경우를 Electron의 자리로 꼽는다          |
| 작은 바이너리와 모바일까지 한 코드베이스로 가고 싶다 | Tauri        | iOS와 Android를 지원하고 capability 기반 권한 모델이 있다         |
| Python 같은 다른 언어의 실행 파일을 함께 묶어야 한다 | Tauri        | sidecar로 묶고 권한을 capability에 선언한다                       |
| 팀이 Go로 서버를 쓰고 있다                           | Wails        | Go 메서드를 프런트엔드에서 바로 부르고 TypeScript 정의가 생성된다 |
| 창이 여럿이거나 같은 앱을 서버로도 돌려야 한다       | Wails        | v3가 다중 창과 서버 빌드를 모델의 일부로 둔다                     |
| TypeScript 한 언어로 배포와 업데이트까지 묶고 싶다   | Electrobun   | 빌드, 업데이트, 배포 도구가 한 흐름이다                           |
| 업데이트를 kilobyte 단위로 줄이고 싶다               | Electrobun   | 바이너리 차분 업데이트를 제공한다                                 |
| 의존성이 가장 적은 도구와 간단한 앱이 필요하다       | Neutralinojs | 컴파일 없이 번들하고 확장은 아무 언어로나 붙인다                  |
| 같은 앱을 창, 브라우저, 서버로 돌려야 한다           | Neutralinojs | window, browser, cloud, chrome 네 모드를 제공한다                 |

## 분석

### 갈림길은 엔진을 앱이 가지느냐 운영체제에 맡기느냐다

다섯 도구를 가르는 첫 축은 화면 엔진의 소유권이다.
Electron은 Chromium을 앱에 넣어 렌더링 결과를 앱이 책임지고, Tauri, Wails,
Neutralinojs는 운영체제의 WebView에 맡겨 크기와 보안 패치 부담을 줄인다.
Electrobun은 기본값을 시스템 webview에 두고
CEF를 옵션으로 열어 두었으며, Tauri의 v3 알파에도 CEF 런타임이 보인다.
시스템 webview를 쓰던 도구들이 선택지로 Chromium을 되돌려 놓고 있다는 점은,
렌더링 차이가 실제 사용자 문제로 이어진다는 신호로 읽을 수 있다.

### 백엔드 언어가 곧 팀의 재료 선택이다

화면이 모두 웹이라면 남는 차이는 백엔드가 쓰는 언어다.
Electron의 Node.js는 웹 팀이 가장 적은 학습으로 시작하게 하고, Tauri의
Rust와 Wails의 Go는 시스템 코드나 기존 서버 코드와 앱을 한 언어로 맞춘다.
Electrobun은 TypeScript를 기본으로 하면서도 Zig, Rust,
Go, Odin을 메인 프로세스 선택지로 열어, 언어 선택을
프레임워크가 아니라 프로젝트별 결정으로 돌려놓으려 한다.
Neutralinojs는 확장 프로세스로 같은 분리를 더 느슨하게 구현한다.

### 보안은 경계를 어디에 긋느냐의 문제다

Electron은 프로세스와 API 노출을 코드로 나누고,
Tauri는 capability, permission, scope라는 선언으로 나눈다.
선언 방식은 무엇이 열려 있는지 파일 한 곳에서 검토할 수 있다는 이점이 있다.
프로세스 분리 방식은 앱 개발자가 preload script에 무엇을
노출했는지가 곧 공격 면이어서, 검토는 코드 읽기에 달린다.
Neutralinojs의 허용 목록은 이름 기준으로
네이티브 호출을 막는 선언 방식에 가깝다.
Electron의 점검표가 스무 항목이라는 사실 자체가,
코드로 경계를 긋는 방식이 지켜야 할 것을 많이 남긴다는 뜻이기도 하다.

### 배포 도구가 프레임워크의 경쟁 무대가 됐다

작은 번들이라는 대안의 첫 약속이 이미 널리 받아들여졌다.
이제 새 도구가 내세우는 것은 타입이 있는 RPC,
바이너리 차분 업데이트, 관리형 배포처럼 앱을 낸 뒤의 경험이다.
Electrobun이 Hutch와 Cloud를 한 묶음으로 내는 것,
Wails v3가 업데이터를 교체 가능한 제공자와 롤백까지 갖춰 내는 것,
Tauri가 번들러와 업데이터를 내장하는 것이 모두 이 흐름 안에 있다.
Electron은 Forge라는 별도 도구와 서명이라는 전제 위에서 같은 문제를 푼다.

### 같은 앱을 창과 브라우저와 서버로 돌리는 설계도 나온다

Neutralinojs의 네 모드와 Wails v3의 서버 빌드는
데스크톱 앱을 창 하나에 묶어 두지 않는다.
같은 서비스를 창, 브라우저, 서버로 돌리는 구성은 데스크톱 프레임워크를
로컬 웹 앱의 네이티브 브리지나 가벼운 서버로 쓰는 길을 연다.
v6.11.0의 `tryFallbackModes`는 같은 구조를 실패 처리에 쓴 것이다.[^neu-release]

## 비평

### 공식 소개의 수치가 서로 맞지 않는다

각 프로젝트의 소개는 크기, 속도,
업데이트 규모를 내세우지만 같은 조건에서 잰 수치가 아니다.
Electrobun의 비교표는 Tauri를 측정하지 않았고 Electron도 한 버전뿐이어서,
시스템 webview를 쓰는 두 도구의 크기 차이는 표로 판단할 수 없다.[^eb-vs]
Neutralinojs의 2MB와 0.5MB는 어떤 앱을 어떤 플랫폼에서 어떻게 쟀는지 조건이
없고, 비교 대상인 Electron 앱의 크기도 수치로 나와 있지 않다.[^neu-home]
Wails의 15MB, 10MB, 0.5초도 측정한 앱, 하드웨어,
운영체제, 비교 대상 Electron 버전이 없다.[^wails-home]
WebView 기반 앱의 메모리는 운영체제가 WebView를 공유하는 방식에 따라 프로세스
계상이 달라지므로, 10MB가 WebView 프로세스를 포함한 수치인지 알 수 없다.
같은 앱을 다섯 프레임워크로 만들어 재는
비교가 있어야 크기와 성능 열을 채울 수 있다.

### 제작자가 만든 비교표는 제작자의 선택지를 유리하게 놓는다

Electrobun의 비교표는 Electron, Tauri, 네이티브를 같은 표에 두지만 비교 기준은
제작자가 고른 Hello world 하나이고 마지막 검토 시점도 제작자가 적었다.[^eb-vs]
Hello world는 코드와 자산이 거의 없어서, 실제 앱에서 크기 차이는 달라진다.
표가 Electron과 Tauri를 언제 고를지도 적어 둔 것은 공정해 보이지만,
판단은 여전히 제작자의 분류에 기댄다.

### 시스템 webview는 렌더링 차이를 사용자에게 넘긴다

시스템 webview를 쓰는 도구는 크기를
줄이는 대신 플랫폼마다 다른 엔진을 앱이 받아들인다.
Electrobun이 CEF 옵션의 이유로 크기보다 일관성을
앞세운다는 점이 이 부담을 인정하는 대목이다.[^eb-readme]
Linux에서는 WebKitGTK의 버전과
배포판 패키지 상태가 앱의 동작에 영향을 주게 된다.
Neutralinojs의 `tryFallbackModes`가 WebView2 부재를 예로
드는 것은 이 위험이 실제로 있다는 뜻이다.[^neu-release]
홈페이지들은 크기와 의존성의 이점을 길게 설명하지만
이 차이의 비용은 거의 말하지 않는다.

### 운영 주체의 규모가 다섯 프로젝트에서 크게 다르다

Electron은 8주 주기로 메이저를 내고 세 개의 메이저를
지원하는 체계를 갖췄다.[^electron-timelines]
Tauri는 재단 형태의 프로그램이다.[^tauri-readme]
Electrobun은 한 사람이 집중하는 구조이고,
이슈와 pull request에 응답을 기대하지 말라고 README가 쓴다.[^eb-readme]
Wails는 v3 알파를 거쳐 정식까지 시간이 오래 걸렸고,
그 지연을 프로젝트가 직접 인정했다.[^wails-v3]
이는 결함이 아니라 도입 위험의 크기가 다르다는 뜻이다.
오래 유지할 제품이라면 프레임워크 업스트림이
사라지거나 멈췄을 때의 대안을 미리 정해 두어야 한다.

### 런타임과 언어 조합이 늘면 비용도 늘어난다

Electrobun 2.0은 Bun, Cottontail, 그리고 Zig, Rust, Go,
Odin 여섯 가지 메인 프로세스를 지원한다.[^eb-launch]
언어와 런타임 조합이 늘면 문서, 테스트, 버그 보고의 조합도 늘어난다.
Cottontail은 출시 글에서 시작, 메모리, 런타임 성능에서 할 일이 많다고
스스로 밝힌 실험적 런타임이다.[^eb-launch]
기본 경로가 아닌 선택은 사용자가 위험을 부담한다.

### 안정 선언의 범위를 읽어야 한다

Wails README는 v3.0.0을 안정이라고 쓰지만 같은 홈페이지는
모바일을 안정 호환성 약속 밖에 두고, 릴리스 노트는 보안 권고
하나가 일부만 고쳐졌다고 적는다.[^wails-doc][^wails-v300]
Tauri의 v3 알파 릴리스는 여러 크레이트가 알파 번호를
따로 가진 형태로 나온다.[^tauri-releases]
안정이라는 한 단어가 담는 범위는 프로젝트마다 다르므로,
채택 전에 무엇이 약속 밖인지 읽어야 한다.

## 인사이트

### 크기 경쟁은 끝나고 일관성과 배포 경험의 경쟁이 시작됐다

시스템 webview로 번들을 줄이는 일은 이미 일반적인 선택지가 되었다.
이제 새 도구가 내세우는 것은 CEF 옵션, 타입이 있는 RPC,
증분 업데이트, 관리형 배포처럼 앱을 낸 뒤의 경험이다.
다섯 도구 가운데 업데이트 도구를 가장 앞세우는
Electrobun이 이 흐름을 가장 분명히 보여 준다.

### 선택은 한 번에 되돌리기 어렵다

백엔드 언어, 통신 방식, 화면 엔진이 앱 구조 전체에 스며들기 때문에,
프레임워크를 중간에 바꾸는 비용이 크다.
Wails의 릴리스 노트가 v2에서 v3로의 이동을 실제 포팅이라고
부르는 것이 같은 프로젝트 안에서도 그 비용을 보여 준다.[^wails-v300]
프런트엔드를 프레임워크에 기대지 않는 일반 웹 코드로
유지하면 이 비용을 줄일 수 있다.
백엔드와의 경계를 얇은 어댑터 하나로 모아 두면,
다섯 프레임워크 가운데 어느 쪽으로든 옮기는 길이 열려 있다.

### 권한을 선언으로 모아 두면 검토가 쉬워진다

Tauri의 capability와 Neutralinojs의 허용 목록은
네이티브 호출 권한을 코드 밖의 한 곳에 모은다.
Electron처럼 코드로 경계를 긋는 도구에서도 노출할 API를 한 파일에 모으고,
IPC마다 보낸 쪽을 검증하는 습관을 들이면 같은 효과를 낼 수 있다.
점검표를 CI에서 자동으로 돌리는 것도 같은 방향이다.

### 시작은 가장 작은 앱 하나를 두 도구로 만들어 보는 것이다

프레임워크 소개와 릴리스 현황만으로는 팀의 실제 제약을 알 수 없다.
핵심 화면 하나와 파일 접근 하나, 자동 업데이트 하나를
넣은 앱을 후보 두 도구로 만들어, 번들 크기와 렌더링 차이와
업데이트 흐름을 직접 재 보는 것이 판단의 근거가 된다.
Linux 배포판 하나와 Windows 한 대에서만 돌려 봐도
시스템 webview의 차이는 대부분 드러난다.

---

[^electron-readme]: [Electron README](https://github.com/electron/electron)

[^electron-process]: [Process Model](https://www.electronjs.org/docs/latest/tutorial/process-model)

[^electron-timelines]: [Electron Releases](https://www.electronjs.org/docs/latest/tutorial/electron-timelines)

[^electron-security]: [Security](https://www.electronjs.org/docs/latest/tutorial/security)

[^electron-forge]: [Packaging Your Application](https://www.electronjs.org/docs/latest/tutorial/tutorial-packaging)

[^gh-electron]: [electron/electron](https://github.com/electron/electron)

[^gh-tauri]: [tauri-apps/tauri](https://github.com/tauri-apps/tauri)

[^gh-wails]: [wailsapp/wails](https://github.com/wailsapp/wails)

[^gh-electrobun]: [blackboardsh/electrobun](https://github.com/blackboardsh/electrobun)

[^gh-neutralino]: [neutralinojs/neutralinojs](https://github.com/neutralinojs/neutralinojs)

[^tauri-readme]: [Tauri README](https://github.com/tauri-apps/tauri)

[^tauri-arch]: [Tauri Architecture](https://v2.tauri.app/concept/architecture/)

[^tauri-security]: [Tauri Security](https://v2.tauri.app/security/)

[^tauri-sidecar]: [Embedding External Binaries](https://v2.tauri.app/develop/sidecar/)

[^tauri-releases]: [Tauri Releases](https://github.com/tauri-apps/tauri/releases)

[^wails-readme]: [Wails README](https://github.com/wailsapp/wails)

[^wails-home]: [Wails](https://wails.io/)

[^wails-doc]: [Wails v3](https://v3.wails.io/)

[^wails-v3]: [Wails v3 Beta: a new foundation for Go desktop applications](https://v3.wails.io/blog/wails-v3-beta/)

[^wails-v300]: [Wails v3.0.0](https://github.com/wailsapp/wails/releases/tag/v3.0.0)

[^wails-v310]: [Wails v3.1.0](https://github.com/wailsapp/wails/releases/tag/v3.1.0)

[^eb-readme]: [Electrobun README](https://github.com/blackboardsh/electrobun)

[^eb-docs]: [Electrobun Documentation](https://docs.electrobun.dev/electrobun/)

[^eb-home]: [Electrobun](https://electrobun.dev/)

[^eb-pricing]: [Electrobun Pricing](https://electrobun.dev/pricing/)

[^eb-vs]: [Electrobun vs. Electron, Tauri and native](https://electrobun.dev/electrobun/vs/)

[^eb-launch]: [Cottontail, Electrobun 2.0, and Why I Decided to Jian-Yang Anthropic](https://electrobun.dev/blog/electrobun-2-0/)

[^neu-readme]: [Neutralinojs README](https://github.com/neutralinojs/neutralinojs)

[^neu-home]: [Neutralinojs](https://neutralino.js.org/)

[^neu-doc]: [Neutralinojs Documentation](https://neutralino.js.org/docs/)

[^neu-modes]: [Neutralinojs Modes](https://neutralino.js.org/docs/configuration/modes/)

[^neu-release]: [Neutralinojs v6.11.0](https://github.com/neutralinojs/neutralinojs/releases/tag/v6.11.0)

[^bobajeff]: <https://news.ycombinator.com/item?id=42200767>

[^afavour]: <https://news.ycombinator.com/item?id=42200780>

[^hresvelgr]: <https://news.ycombinator.com/item?id=42201225>

[^whywhywhywhy]: <https://news.ycombinator.com/item?id=35712032>

[^meandmycode]: <https://news.ycombinator.com/item?id=35712151>

[^flak48]: <https://news.ycombinator.com/item?id=35712845>

[^iansinnott]: <https://news.ycombinator.com/item?id=35711972>

[^lf-non]: <https://news.ycombinator.com/item?id=35712726>

[^schemescape]: <https://news.ycombinator.com/item?id=35714919>

[^spbs]: <https://news.ycombinator.com/item?id=31767710>

[^danielhb]: <https://news.ycombinator.com/item?id=46037438>

[^p2detar]: <https://news.ycombinator.com/item?id=46033047>

[^piotr_bulinski]: <https://news.ycombinator.com/item?id=46033466>

[^jdiff]: <https://news.ycombinator.com/item?id=46035341>

[^diath]: <https://news.ycombinator.com/item?id=46032344>

[^moribvndvs]: <https://news.ycombinator.com/item?id=46041290>

[^foresto]: <https://news.ycombinator.com/item?id=46040012>

[^mnafees]: <https://news.ycombinator.com/item?id=46032348>

[^arghwhat]: <https://news.ycombinator.com/item?id=46032667>

[^gn-kankala]: <https://news.hada.io/topic?id=4774#cid62711>

[^mammal]: <https://news.hada.io/topic?id=26950#cid51768>
