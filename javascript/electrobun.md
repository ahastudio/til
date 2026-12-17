# Electrobun

<https://electrobun.dev/>

<https://apps.electrobun.dev/>

<https://github.com/blackboardsh/electrobun>

HN 토론: <https://news.ycombinator.com/item?id=42199486> (323점, 131개 댓글)

GN 토론: <https://news.hada.io/topic?id=26950>

## 소개

Electrobun은 Blackboard가 만드는 데스크톱 앱 프레임워크다.
제작자는 작고 빠르며 필요한 것이 모두 들어 있는 프레임워크를 목표로 하고,
Hello world 앱의 크기가 약 1MB라고 말한다.
메인 프로세스(main process)는 기본적으로 Bun 위의 TypeScript로 쓰고,
제작자의 새 런타임 Cottontail이나 Zig, Rust, Go, Odin으로도 쓸 수 있다.
화면은 기본적으로 시스템 웹뷰(system webview)를 쓰고, 필요하면
Chromium(CEF)을 묶거나 WGPU로 네이티브 GPU 화면을 그린다.
저장소는 MIT 라이선스이고 주 언어는 Zig이며 GitHub 별은 약 1만 3천 개다.

현재 버전은 2.0이다.
설치는 `bunx electrobun init` 또는 `npx electrobun init`으로 시작하거나,
새 CLI인 Hutch로 `hutch electrobun init`을 실행한다.
초기화 때 템플릿 30개 가운데 하나를 고를 수 있다.
JetBrains, elizaOS, Context Labs, DeerFlow 팀이 쓴다고 홈페이지는 소개한다.

### 2.0의 구성 요소

제작자는 2.0 출시 글에서 세 가지 새 부품을 설명한다.[^launch]
Hutch는 패키지, 스크립트, 번들링, 도구 체인 고정,
릴리스를 하나로 묶는 CLI이고 npm, Bun, 예전 Electrobun CLI를 대신한다.
Cottontail은 Zig와 JavaScriptCore로 만든 TypeScript 런타임으로,
Node.js와 Bun과 호환되는 것을 목표로 하며 둘보다 작다고 한다.
Warren은 SolidJS에서 영감을 받은 세밀한 반응형 프레임워크로, Bun이나
Cottontail 프로세스에서 네이티브 GPU 화면에 직접 그리거나 웹뷰 안에서 쓴다.

핵심 기능은 1.x 때부터 이어진다.
<electrobun-webview> 요소는 격리된 웹뷰를 iframe처럼 화면에 합성하고,
같은 API가 시스템 웹뷰와 CEF에서 모두 동작한다.
업데이트는 zstd와 Zig로 구현한 bsdiff를 쓰는 바이너리 차분(binary diff)이며
홈페이지는 약 4KB부터라고 설명한다.

### 비교와 사용 사례

제작자는 Electron, Tauri, 네이티브와의 비교표를 공개한다.[^vs]
2026년 10월 macOS arm64에서 측정한 Hello world 다운로드 크기는 Zig 메인
프로세스에 시스템 웹뷰를 쓴 경우 1.7MiB, GPU 화면만 쓴 경우 4.5MiB, Cottontail
위의 TypeScript가 18MiB, Bun 위의 TypeScript가 31MiB이고 Electron 45는 125MiB다.
Tauri의 크기는 아직 측정하지 않았다고 표에 적혀 있다.
언제 다른 도구를 고를지도 적혀 있다.
Electron은 모듈 생태계나 Electron 전용 API에 의존할 때,
Tauri는 Rust 백엔드나 iOS와 Android가 필요할 때,
네이티브는 한 플랫폼만 지원하며 가장 작은 다운로드를 원할 때다.

만든 앱은 “Built with” 페이지에서 소개한다.[^builtwith]
JetBrains의 Thinkrail, elizaOS의 데스크톱 앱, DeerFlow 팀의 LLM Space,
Context Labs의 HALO가 들어 있고, 제작자의 Dash와 DOOM 이식도 있다.
커뮤니티 앱 45개도 목록에 있다.

### 앱 디렉터리

apps.electrobun.dev는 Electrobun으로 만든 앱을 모아 둔 앱 디렉터리다.
“빌더가 직접 게시한 앱을 찾아보라”는 문구로 소개하며,
이름 검색과 플랫폼 필터(macOS, Windows, Linux, iOS, Android, Web)가 있다.
목록은 페이지가 자바스크립트로 불러오고, 앱마다 상세 페이지가 있다.
등재는 Electrobun Cloud 계정이 있으면 무료이고, 직접 호스팅하는
앱도 자체 다운로드 링크를 달아 올릴 수 있다고 홈페이지는 설명한다.

### Cloud, Dash, 가격

프레임워크는 무료 오픈 소스이고 어떤 편집기와 정적 호스트로도 쓸 수 있다.
Electrobun Cloud는 선택 서비스로 릴리스 호스팅(Managed
Deploys)과 앱 사용 분석(Insights)을 제공한다.
Dash는 코딩 에이전트와 함께 작업하고
여러 운영체제에서 테스트를 돌리는 작업 공간이다.
요금은 Free가 월 0달러, Pro가 월 25달러(1석, 앱 3개),
Team이 월 149달러(5석, 앱 15개)이고 기업 지원은 별도다.

## 분석

### 엔진을 고르게 만든 구조

Electrobun의 특징은 런타임, 언어, 렌더링 엔진을 따로 고르게 한 것이다.
시스템 웹뷰는 크기를, Chromium은 모든 플랫폼에서 같은 화면을,
WGPU는 웹을 거치지 않는 화면을 준다.
2.0에서 핵심 상태와 네이티브 로직을 Zig 코어로 옮긴 것은 이 선택을
가능하게 한 변경이며, Bun이 필요 없는 Rust, Go,
Zig 개발자에게도 같은 프레임워크를 제공한다고 제작자는 설명한다.

### 도구를 한 묶음으로 파는 전략

홈페이지는 Electrobun, Dash, Electrobun Cloud를 만들기,
개발, 테스트, 배포의 네 단계로 묶어 소개한다.
프레임워크는 무료로 열어 두고, 호스팅과 분석,
원격 접근이 가능한 MCP, 기업 지원에서 수익을 낸다.
앱 디렉터리는 이 구조의 입구이자 유통 채널로,
무료 등재가 Cloud 계정을 만드는 계기가 된다.

### 작은 업데이트의 의미

업데이트가 바이너리 차분이면 배포 빈도가 높은 앱에서 대역폭이 줄고
사용자도 큰 파일을 받지 않는다.
제작자는 어느 정적 호스트에서도 동작하므로 S3나 R2만으로 충분하다고 말한다.
이 기능은 크기 경쟁이 첫 설치에 그치지 않고
이후의 유지 비용으로 이어진다는 주장의 근거다.

## 비평

### 비교표는 제작자가 만든 자료다

크기 비교는 제작자가 직접 측정했고 “last reviewed October 2026”이라고 적혀 있다.
비교 대상은 Hello world이므로 실제 앱의 크기 차이는 코드와 자산에 따라 달라진다.
Tauri는 측정이 없고 Electron은 하나의 버전만 있어서,
같은 엔진을 쓰는 Electrobun과 Tauri의 크기 차이는 표로 판단할 수 없다.

### 시스템 웹뷰의 대가는 줄여서 말한다

표는 Tauri와 Electrobun이 시스템 웹뷰를 쓰면 플랫폼마다 다른 웹뷰가 화면을
그린다고 인정하고, 같은 화면이 필요하면 Chromium을 묶으라고 안내한다.
Chromium을 묶은 경우의 크기는 표에 나와 있지 않아서,
두 경로의 크기 차이는 표로 알 수 없다.
HN 토론에서 hresvelgr는 시스템 웹뷰를 피해 온 이유가 Windows의 Edge,
Mac의 Safari, Linux의 WebKit이나 Firefox 같은 서너 가지 엔진과의
호환성을 모두 유지해야 하기 때문이라고 짚었다.[^hresvelgr]
GeekNews의 mammal은 주요 Linux 배포판이 기본 웹뷰를
제공하지 않는 것이 앱 생태계 확장의 장애이며,
GUI 운영체제라면 웹뷰가 기본 구성 요소여야 한다고 썼다.[^mammal]
Neutralinojs처럼 엔진을 운영체제에 맡기는 도구가 받아 온 같은 질문이다.

### 메인 프로세스와 웹뷰 사이의 복사

bobajeff는 메인 프로세스와 웹뷰가 격리되어 있어서
데이터를 IPC로 주고받아야 하고, ffmpeg로 영상을 디코딩해 프레임마다 화면으로
복사하는 앱에는 부담이 된다고 우려했다.[^bobajeff]
afavour는 웹뷰가 UI 용도라면 영향을 받는 앱은 아주 적다고 답했다.[^afavour]
2.0의 네이티브 GPU 화면과 `<electrobun-wgpu>`는 이 복사를 피하는 경로지만,
어떤 작업을 어느 쪽에 두는지는 앱을 설계하는 사람이 정해야 한다.

### 런타임이 늘어난 비용

2.0은 Bun, Cottontail, 그리고 Zig, Rust,
Go, Odin 여섯 가지 메인 프로세스를 지원한다.
언어와 런타임 조합이 늘면 문서, 테스트, 버그 보고의 조합도 늘어난다.
Cottontail은 출시 글에서 “시작, 메모리,
런타임 성능에서 할 일이 많다”고 스스로 밝힌 실험적 런타임이다.
기본 경로가 아닌 선택은 사용자가 위험을 부담한다.

### 런타임 의존성을 직접 지는 비용

출시 글은 Bun이 다른 언어로 다시 쓰이자 같은 속도로 따라가기 어렵다고
판단해 자체 런타임을 만들었다고 설명한다.
JIT까지 직접 만드는 것은 혼자 감당할 범위가 아니어서
JavaScriptCore를 택했다고도 말한다.
이 결정은 의존성 위험을 줄이지만 런타임 유지 보수라는 새 책임을 가져온다.
기업 지원 항목이 별도로 있는 것은 이 위험을 사용자가 사는 방식이다.
HN에서 insane_dreamer는 몇 년 검증된 라이브러리를 일주일 만에
다시 쓴 버전을 같은 신뢰로 쓸 수 없다는 비유를 들었고,[^insane_dreamer]
sigmar는 사람이 일주일에 다시 썼어도 믿지 않았을 것이며
Rust 재작성은 몇 달 동안 진행된 작업이라고 반박했다.[^sigmar]

### 앱 디렉터리의 한계

디렉터리는 빌더가 직접 게시한 앱을 모으는 곳이며
심사나 평가 기준은 홈페이지에 드러나지 않는다.
Electrobun Cloud 계정이 있어야 등재할 수 있어서
계정이 없는 앱은 목록에 오르지 못한다.
수백 개의 앱이 만들어졌다는 제작자의 설명과 달리,
디렉터리에 어떤 앱이 있는지는 자바스크립트가 목록을 불러와야 보인다.

## 인사이트

### 선택의 순서는 엔진, 언어, 배포다

Electrobun을 고르기 전에 화면이 플랫폼마다 달라도 되는지부터 정해야 한다.
달라도 되면 시스템 웹뷰와 Zig나 Cottontail 조합이 가장 작고,
같아야 하면 CEF를 묶어서 Electron과 가까운 크기가 된다.
엔진을 정한 뒤에 메인 프로세스 언어와
업데이트 호스트를 고르면 선택지가 줄어든다.

### 배포 도구가 프레임워크를 고르는 이유가 된다

서명, 공증, 설치 파일, 업데이트를 한 도구로
처리한다는 점은 첫 데스크톱 앱을 만드는 개발자에게 가장 큰 이점이다.
Cropped를 만든 Waldo는 첫 개발자가 막히는 부분을
프레임워크가 처리해 줬다고 제작자의 소개 글에서 말한다.
이 이점을 평가하려면 Developer ID 서명과 공증을
자신의 계정으로 직접 해 보는 것이 가장 빠른 검증이다.
GeekNews의 geekbini는 코드 서명, 공증, 배포,
업데이트 과정이 앱 개발보다 프레임워크와 싸우는 일이 되는 경우가 있어서
이 문제를 해결한 것만으로도 높이 평가한다고 썼다.[^geekbini]

### 디렉터리와 클라우드가 한 계정으로 묶인다

앱을 무료로 소개하는 채널이 호스팅과 분석 판매와 같은 계정에 연결되어 있다.
사용자는 무료 등재만 쓰고 직접 호스팅할 수 있지만,
한 계정에서 올라타기 쉬운 구조라는 점은 알고 쓰는 것이 좋다.

---


[^launch]: [Cottontail, Electrobun 2.0, and Why I Decided to Jian-Yang Anthropic](https://electrobun.dev/blog/electrobun-2-0/)

[^vs]: [Electrobun vs. Electron, Tauri and native](https://electrobun.dev/electrobun/vs/)

[^builtwith]: [Built with Electrobun](https://electrobun.dev/electrobun/built-with/)

[^hresvelgr]: <https://news.ycombinator.com/item?id=42201225>

[^bobajeff]: <https://news.ycombinator.com/item?id=42200767>

[^afavour]: <https://news.ycombinator.com/item?id=42200780>

[^insane_dreamer]: <https://news.ycombinator.com/item?id=48248725>

[^sigmar]: <https://news.ycombinator.com/item?id=48248914>

[^mammal]: <https://news.hada.io/topic?id=26950#cid51768>

[^geekbini]: <https://news.hada.io/topic?id=26950#cid51801>
