# Wails: Go 데스크톱 앱 프레임워크

<https://wails.io/>

<https://github.com/wailsapp/wails>

HN 토론: <https://news.ycombinator.com/item?id=31764773> (394점, 93개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=46030414> (98점, 77개 댓글)

GN 토론: <https://news.hada.io/topic?id=4774>

## 소개

Wails는 Go 코드와 웹 프런트엔드를 하나의
바이너리로 묶어 데스크톱 앱을 만드는 프레임워크다.
README는 Go 프로그램에 웹 인터페이스를 붙이는 전통적인 방법이 내장 웹 서버라고
짚고, Wails는 그 대신 둘을 한 바이너리로 감싸는 길을 제공한다고 소개한다.
프로젝트 생성, 컴파일, 번들링은 도구가 맡는다.
렌더링은 각 운영체제의 네이티브 WebView가 하므로 브라우저를 내장하지 않는다.
홈페이지의 문구는 v3.0.0 시점에 “한 코드베이스, 세 플랫폼, 브라우저 없음”이었고,
v3.2.0 뒤에는 Windows, macOS, Linux, iOS, Android를 함께 내세운다.

README의 FAQ는 Electron의 대안이냐는 물음에 요구 사항에 달렸다고 답한다.
Go 프로그래머가 가벼운 데스크톱 앱을 만들거나 기존 프로그램에
프런트엔드를 붙이기 쉽게 설계했고, 메뉴와 대화상자 같은 네이티브 요소를
제공하므로 가벼운 Electron 대안으로 볼 수 있다는 것이다.
대상 독자는 서버를 띄우고 브라우저로 여는 우회 없이
HTML·JS·CSS 프런트엔드를 앱에 묶고 싶은 Go 프로그래머라고 밝힌다.
이름은 WebView와 Rails를 합친 말장난(Webview on Rails)으로 시작했는데,
메인테이너의 고향인 웨일스(Wales)와 발음이 같아 그대로 굳었다고 설명한다.

저장소는 2018년 12월 15일에 만들어졌고 Go로 쓰였으며 MIT 라이선스다.
2026년 12월 31일 기준 GitHub 별은 37,474개,
포크는 2,007개, 열린 이슈와 pull request는 합쳐 480건이다.
저장소에 등록된 프로젝트 사이트는 `wails.io`다.

### 활성 버전

README는 두 버전이 활성 상태라고 표로 보여 준다.

| 버전   | 상태 | 설치                                                        | 문서          |
| ------ | ---- | ----------------------------------------------------------- | ------------- |
| v2     | 안정 | `go install github.com/wailsapp/wails/v2/cmd/wails@latest`  | `v2.wails.io` |
| v3.0.0 | 안정 | `go install github.com/wailsapp/wails/v3/cmd/wails3@v3.0.0` | `wails.io`    |

두 CLI는 `wails`와 `wails3`라는 별개의 바이너리이고
모듈 경로도 달라 함께 설치할 수 있다.
v3.0.0은 2026년 10월 26일에 나왔고, 첫 v3 알파가
2023년 1월이었으므로 정식까지 4년 가까이 걸렸다.[^v300]
베타 시점의 소개는 [Wails v3 베타 문서](wails-v3-beta.md)에 따로 정리해 두었다.
정식 릴리스 이후 11월 1일에 v3.1.0이 나왔고,[^v310]
12월 23일에는 v3.2.0이 나왔다.[^v320]
v2도 12월 30일에 v2.17.8이 나오는 등 릴리스가 이어진다.[^v2178]

## 주요 기능

README의 기능 목록은 짧고, 홈페이지와 v3.0.0 릴리스 노트가 이를 구체화한다.
아래 표는 세 곳이 공통으로 내세우는 것을 묶은 것이다.

| 영역        | 내용                                                                                       |
| ----------- | ------------------------------------------------------------------------------------------ |
| 백엔드      | 표준 Go를 쓰고, 등록한 서비스의 공개 메서드를 JavaScript에서 호출한다.                     |
| 프런트엔드  | 이미 아는 웹 기술을 그대로 쓰고, 템플릿은 바닐라·React·Vue·Svelte를 JS 또는 TS로 제공한다. |
| 바인딩      | `wails3 generate bindings`가 Go 소스를 정적 분석해 TypeScript 타입을 만든다.               |
| 네이티브 UI | 메뉴, 대화상자, 시스템 트레이, 알림, 전역 단축키, 다중 창을 제공한다.                      |
| 플랫폼      | Windows, macOS, Linux가 안정이고, iOS와 Android는 v3.2.0부터 지원한다.                     |
| 빌드와 배포 | Taskfile 기반 빌드, 교차 컴파일, 코드 서명, 설치 파일 패키징, 앱 내 업데이터를 제공한다.   |
| 개발 경험   | `wails3 dev`가 프런트엔드 핫 리로드와 Go 재빌드를 한 번에 돌린다.                          |

v3.0.0 릴리스 노트가 여는 대목은 애플리케이션 모델이다.
애플리케이션, 창, 서비스, 이벤트, 플랫폼 기능이 모두 명시적으로
만들고 직접 말을 거는 객체가 되었다고 설명한다.
그래서 다중 창, 시스템 트레이, 백그라운드 서비스가
우회가 아닌 모델의 정상적인 일부가 된다는 것이다.[^v300]

릴리스 노트에는 눈에 띄는 항목도 많다.
macOS에서 네이티브 Liquid Glass를 쓰고 이전 버전에서는 대체 효과로 물러나는 창,
창마다 카메라·마이크·위치·알림 권한을 정하는 지도,
같은 앱과 서비스를 네이티브 창 없이 HTTP 서버로 돌리는 서버 빌드,
AI 도구가 실행 중인 앱을 조작하고 살펴보게 하는 MCP 서비스가 그렇다.
업데이터는 교체할 수 있는 제공자(GitHub Releases 포함), 암호 검증,
원자적 교체와 롤백을 갖춘다고 한다.[^v300]

### v3.2.0에서 달라진 점

v3.2.0은 새 실험을 더하고, 일부 기능은 실험 단계에서 벗어나게 한 릴리스다.

| 항목         | v3.2.0에서의 상태                    |
| ------------ | ------------------------------------ |
| FluidUI      | 선택해서 켜는 실험으로 추가          |
| Constructor  | FluidUI용 시각 편집기, 실험으로 추가 |
| iOS, Android | 실험에서 지원 플랫폼으로 전환        |
| `wails3 mcp` | 실험에서 벗어남                      |
| 업데이터     | HTTP로 넘어가면 자격 증명을 안 보냄  |

팀은 v3.1.0 이후의 변경을 수정 50건, 새 기능 6건, 보안 수정 1건,
기타 변경 4건으로 요약하고, API를 깨는 변경은 없다고 밝힌다.[^blog320]
동작이 달라진 곳은 있어서, iOS 프로젝트는 iOS 27에서 실행되려면
`wails3 update build-assets`로 빌드 자산을 새로 만들어야 한다.[^blog320]

### FluidUI와 Constructor

FluidUI는 화면을 Go 함수로 기술하면 GPU가 직접 그리는 도구 모음이다.
HTML, JavaScript, WebView를 쓰지 않는다.[^fluidui]
FluidUI 창도 Wails 창이므로 메뉴, 대화상자, 트레이, 이벤트,
서비스는 그대로 쓰고, 웹 프런트엔드를 쓰는 기존 방식은 바뀌지 않는다.[^blog320]
100개가 넘는 컴포넌트와 두 가지 외형, 애니메이션,
Kage로 쓰는 셰이더를 제공한다고 팀은 소개한다.[^blog320]

```go
greeting := fluidui.NewProperty("Hello")
content := func() fluidui.Element {
	return fluidui.FlexColumn(
		fluidui.Text("").BindText(greeting).FontSize(24),
		fluidui.Button("Greet").Do(func() error {
			greeting.Set("Hello from Go")
			return nil
		}),
	).Padding(24).Gap(12)
}
```

Constructor는 화면을 JSON 뷰 파일로 끌어다 놓아 만들고,
Go 코드와 연결해 실행·디버깅·패키징까지 하는 편집기다.[^constructor]
에이전트는 `wails3 shot`으로 화면 없이 창을 PNG로 그려 보고,
개발 중에는 실행 중인 앱을 살펴보고 조작할 수 있다.[^blog320]

현재의 한계도 문서에 적혀 있다.
목록 행의 높이는 모두 같고, Constructor는 Go로 만든 UI를 편집하지 못하며,
휴대전화에서는 첫 창만 보이고 FluidUI 창 안의 시스템 WebView는 표시되지 않는다.
Android 실제 기기에서는 아직 아무것도 실행해 보지 않았고,
iPhone에서는 입력과 설치만 시험했다고 밝힌다.[^limits]

### 모바일 지원

모바일 앱은 데스크톱과 같은 `main.go`와 프런트엔드를 쓰며,
iOS는 WKWebView, Android는 Android WebView가 화면을 그린다.[^mobile]
자산은 localhost 서버 없이 Go 메모리에서 바로 제공한다.[^mobile]
두 플랫폼 모두 첫 창만 지원하고, 창 배치·메뉴·트레이 호출은 아무 일도
하지 않으며, 파일 저장 대화상자가 없어 앱 샌드박스에 써야 한다.[^mobile]
iOS 빌드에는 macOS와 Xcode 전체가,
Android 빌드에는 SDK, NDK, JDK가 필요하다.[^mobile]

## 시작하기

홈페이지의 빠른 시작은 세 단계다.

```bash
go install github.com/wailsapp/wails/v3/cmd/wails3@v3.0.0
wails3 setup
wails3 init -n myapp -t vanilla
cd myapp && wails3 dev
```

`wails3 setup`은 시스템을 점검하고 필요한 것을 설치하는 안내형 마법사이며,
홈페이지는 이를 실험 기능이라고 표시한다.
릴리스 노트는 Go 1.26 이상을 요구하고,
`crypto/x509` 보안 수정이 들어간 Go 1.26.10 또는 1.27.3 이상을 권한다.
환경은 `wails3 doctor`로 언제든 점검할 수 있다.[^v300]

모바일은 데스크톱 앱에서 이어진다는 것이 홈페이지의 주장이다.
같은 `main.go`, 같은 서비스, 같은 프런트엔드를 `wails3 task ios:run`과
`wails3 task android:run`으로 시뮬레이터와 에뮬레이터에서 돌린다.
v3.0.0 시점의 홈페이지는 모바일 지원이 실험 단계이며
데스크톱의 안정 호환성 약속 밖이라고 적었다.
v3.2.0부터는 iOS와 Android가 지원 플랫폼이다.[^blog320]

## 분석

### 내장 서버 대신 한 바이너리로 묶는다는 설계

Wails의 출발점은 Go 프로그램이 UI를 갖는 방식에 대한 불만이다.
Go 개발자가 UI를 붙이려면 흔히 로컬 HTTP 서버를 띄우고
사용자가 브라우저로 접속하게 하는데, 이 방식은 포트 충돌,
브라우저 탭과 앱의 구분 없음, 네이티브 메뉴 부재라는 불편을 남긴다.
Wails는 WebView를 앱 창 안에 넣고
Go와 JavaScript 사이를 메모리 안의 IPC로 잇는다.
홈페이지가 “네트워크 포트 없음”,
“localhost 서버 없음”을 장점으로 내세우는 이유가 여기에 있다.

이 설계가 겨냥하는 독자도 분명하다.
웹 프런트엔드의 생태계(컴포넌트, 번들러,
디자인 시스템)는 이미 크고, Go에는 그 정도 규모의 GUI 툴킷이 없다.
Wails는 UI를 새로 만들지 않고 이미 있는 것을 빌려 오는 쪽을 택했고,
Go 쪽에서는 서비스와 타입 바인딩이라는 얇은 접합부만 책임진다.

HN 스레드에서 8-prime은 Wails로 작은 앱을 만들어 보니 웹 기술의
개발 경험은 네이티브 UI 프레임워크와 견줄 수 없고,
대부분의 앱에서는 브라우저 렌더링이 문제가 되지 않는다고 적었다.[^8-prime]
DanielHB는 Electron이 메모리를 많이 쓰는 까닭이 자체 브라우저 위에
V8 환경을 하나 더 두고 Node.js용 V8까지 따로 돌리기 때문이라고 설명했다.
Wails와 Tauri는 운영체제가 이미 가진 엔진을
쓰므로 시작이 빠르다는 것이다.[^DanielHB]
GeekNews의 kankala도 웹 서버가 돌지 않고
GUI만 쓰므로 Electron보다 훨씬 가볍다고 적었다.[^gn-kankala]

### 4년의 v3가 바꾼 것은 모델의 명시성이다

v3의 핵심 변화는 기능 추가보다 구조다.
v2는 `wails.Run(...)` 한 번으로 앱 전체를 설정하는 단일 창 모델이었고, v3는
애플리케이션을 만들고 서비스를 등록하고 창을 만드는 명시적 생명주기로 바뀌었다.
릴리스 노트는 v2에서 v3로의 이동이 버전 올리기가
아닌 실제 포팅이라고 스스로 밝힌다.[^v300]
애플리케이션 생명주기, 컨텍스트에 묶인 바인딩 대신 서비스,
v2 런타임 패키지 대신 직접 호출하는 API,
다시 생성해야 하는 프런트엔드 바인딩이 바뀌는 지점으로 꼽힌다.

이 정직함은 비용을 함께 드러낸다.
v2 앱이 많이 쌓인 프로젝트일수록 v3로 옮기는 부담이 커지므로,
v2가 중대한 수정은 계속 받는다는 약속이 사실상 이행 기간의 안전망이다.

2022년 스레드의 _8j50은 Wails가 다중 창을
지원하지 않아 모니터마다 창이 필요한 구상을 접었다고 적었다.[^_8j50]
hogyncymraeg는 다중 창에 미묘한 부분이 많아 v2 이후에
다루겠다고 답했다.[^hogyncymraeg]
v3.0.0 릴리스 노트에서 다중 창이 첫 항목으로
오른 것은 그 약속이 4년 뒤에 이행된 모습이다.

### 안정 선언의 범위가 의도적으로 좁다

README는 v3.0.0을 안정이라고 쓰지만 홈페이지는 범위를 한정한다.
v3.0.0은 Windows, macOS, Linux 데스크톱 앱에 대한 안정 릴리스라는 것이다.
안드로이드와 iOS는 v3.2.0부터 지원하지만, 상태 문서가
정리한 v3.0.0 호환성 약속의 대상은 여전히 데스크톱이다.[^status]
릴리스 노트는 여기에 보안 항목을 덧붙인다.
공개된 v3 보안 권고를 하나만 빼고 모두 고쳤고,
나머지 하나(GHSA-2p5f-2gx8-mh8m)는 일부만 고쳤다는 것이다.[^v300]

안정의 정의를 “무엇이 약속에서 빠지는가”까지 적어 주는
방식은 채택하는 입장에서 읽기 쉽다.
다만 ‘지원’과 ‘안정 호환성 약속’이 다른 말이라는 점은, 안정이라는 한 단어가 담는
범위가 README만 읽어서는 보이지 않는다는 뜻이기도 하다.

### 시간에 맞춰 내는 배포 리듬

v3.0.0 릴리스 노트는 주간 릴리스가 마이너 버전을 올리고, 나이틀리가
다음 릴리스를 미리 보여 주며, 핫픽스가 패치 버전을 올린다고 정했다.[^v300]
실제로 3.0.0 뒤 6일 만에 v3.1.0이 나왔다.
지금의 정책은 마이너 릴리스를 2주마다 내는 것이며,
마이너 번호는 기능의 이정표가 아니라 시간에 따라 올라간다.[^policy]
v3.1.0의 변경 항목에는 메모리 할당을 줄이는 작은 개선이 줄줄이 들어 있고,
CGO 없이 빌드되는 macOS·Linux 백엔드가 실험으로 추가되었으며,
네이티브 YAML 빌드와 이식 가능한 패키징·서명도 들어갔다.[^v310]
Go의 `@latest`가 항상 최신 주간 릴리스나 핫픽스를
가리키므로 `@v3.0.0`처럼 버전을 고정하는 습관이 중요해진다.

CGO 없이 Windows의 WebView2를 다루는 go-webview2를 쓴 jchw는
Wails의 주 개발자가 이 라이브러리에 개선을 많이 올렸고,
대부분의 사용자가 Wails 2를 통해 쓴다고 적었다.[^jchw]
CGO를 피하려는 이런 흐름은 v3.1.0의 CGO 없는
macOS·Linux 백엔드 실험과 같은 방향으로 읽을 수 있다.

## 비평

### 수치 주장이 근거 없이 제시된다

홈페이지는 Wails 바이너리가 약 15MB로 Electron의 150MB보다 작고,
기본 메모리가 약 10MB로 100MB 이상인 Electron보다 적으며,
시작 시간이 0.5초 미만으로 2~3초보다 빠르다고 말한다.
이 수치에는 측정한 앱, 하드웨어,
운영체제, 비교 대상 Electron 버전이 제시되지 않는다.
WebView 기반 앱의 메모리는 운영체제가 WebView를
공유하는 방식에 따라 프로세스 계상이 달라지므로,
기본 메모리 10MB가 WebView 프로세스를 포함한 수치인지 알 수 없다.
메이커의 주장으로 읽어야 하고, 이 수치로 선택을
정당화하려면 자신의 앱으로 다시 재야 한다.

### “브라우저 없음”은 브라우저 차이를 없애지 않는다

네이티브 WebView를 쓰면 번들이 작아지지만
앱이 어느 엔진 위에서 도는지가 운영체제마다 갈린다.
Windows는 WebView2, macOS는 WKWebView,
Linux는 WebKitGTK(v3 기본은 GTK4와 WebKitGTK 6.0)다.
같은 CSS와 JavaScript가 엔진마다 다르게 동작할 수 있으므로
번들 브라우저가 주던 “어디서나 같은 렌더링”을 포기한 셈이다.
릴리스 노트도 macOS 문자 가속기가 AZERTY, QWERTZ,
Dvorak 배열에서 표시된 키를 따르게 했다고 적는데,
이것이 운영체제별 세부 차이를 프레임워크가 일일이 메우고 있다는 신호다.[^v300]
홈페이지는 이 비용을 장점의 이면으로 설명하지 않는다.

2022년 스레드의 SPBS는 HTML 템플릿 기반 앱을 시도하다가
URL 라우팅이 없어 페이지 전환을 JavaScript로 처리해야 하고
네이티브 뒤로 가기 버튼도 없어서 SPA를 강제받는다고 적었다.[^SPBS]
v2 시절의 경험이므로 v3에서 달라졌는지는 별개의 문제다.
다만 WebView 안의 앱이 웹 페이지의 관례를 그대로
얻지는 못한다는 점은 도입 전에 시험해 볼 대목이다.

FluidUI는 이 차이를 피하는 다른 길이지만 같은 프레임워크 안에서 실험 단계다.
웹 프런트엔드를 유지하면 엔진 차이를 떠안고,
FluidUI로 옮기면 바뀔 수 있는 API와 파일 형식을 떠안는다.[^fluidui]

### 같은 용도에 Go 네이티브 선택지가 있고 팀마다 결론이 갈렸다

2025년 스레드에서 p2detar는 Go만으로 쓰는
네이티브 UI 툴킷 Fyne을 함께 보라고 권했다.[^p2detar]
GeekNews의 majorika는 비슷한 프로젝트로
go-sciter와 muon을 소개했다.[^gn-majorika]
piotr_bulinski의 Go 팀은 Wails와 Fyne으로 프로토타입을
만들어 비교한 뒤 Fyne을 택했고, 결정 일주일 만에
90%를 끝내 첫 알파 테스트를 돌리고 있다고 적었다.[^piotr_bulinski]
반대로 jdiff는 Fyne이 빠르고 쉽지만 보기에 투박하고, 운영체제와
동작이 잘 어울리지 않으며 접근성 도구와 연동되지 않는다고 지적했다.[^jdiff]
마지막으로 살펴본 시점 기준이라는 단서가 붙은 평가다.

웹 기반을 옹호하는 쪽의 논거는 반복 속도다.
diath는 웹 기술에서는 변경이 즉시 화면에 반영되어 UI를 다듬기 쉽지만, 대형
Qt 코드베이스에서는 헤더 하나를 바꿔도 컴파일이 오래 걸린다고 적었다.[^diath]
네이티브로 쓰라는 주장에는 moribvndvs가 같은 앱을 두 번에서 여섯 번 쓰고
유지할 자원이 모두에게 있지는 않다고 답했다.[^moribvndvs]
foresto는 Electron류가 개발자 편의를 얻는 대신 실행 효율을 희생하고, 그 낭비가
사용자 기기마다 곱해져 하드웨어 교체 주기를 앞당긴다고 비판했다.[^foresto]
Wails는 브라우저를 내장하지 않아 이 비판의
일부를 비껴가지만, 웹 렌더링 비용 자체는 남는다.
그러므로 도입 판단은 플랫폼 일관성과 접근성 요구 대 개발 속도의 교환이며,
홈페이지의 수치만으로 가려지지 않는다.

### Go에서 네이티브 UI 바인딩을 쓴 상주 앱의 메모리 사례

mnafees는 Go로 만든 macOS 메뉴 막대 상주 앱이 2.5GB 이상의 메모리를
쓴다는 고객 신고를 받았고 결국 Electron으로 옮겼다고 적었다.[^mnafees]
쓴 것은 systray와 Fyne 쪽 바인딩이며 Wails가 아니라는 점은 분명하다.
arghwhat는 Go의 GC가 그렇게 실패하기보다 바인딩 쪽의 자원 누수일 가능성을
물었고, mnafees도 Go를 탓하지 않는다고 답했다.[^arghwhat]
이 사례는 Wails의 결함을 보여 주지 않지만,
상주하는 앱은 메모리 사용을 직접 재어 봐야 한다는 점을 상기시킨다.

### 알려진 보안 한계는 “포트 없음” 서사와 긴장한다

홈페이지는 메모리 안 IPC와 열린 포트 없음을 장점으로 든다.
그런데 v3.0.0 릴리스 노트의 알려진 한계에는 모든 플랫폼에서 자식 프레임의
바운드 메서드 호출이 `/wails/runtime`으로 HTTP를 타고
가므로 보호 장치가 이를 막지 못한다는 항목이 있다.[^v300]
이 경로가 네트워크 포트인지 앱 안의 자산 처리기인지는 노트에서 구분되지 않지만,
어느 쪽이든 임베드한 iframe이 바운드 Go 메서드에 접근할 수 있다는 결론은 같다.
리눅스에서는 같은 출처의 자식 프레임을 막지 못하고, 안드로이드에서는
`window.wails` 브리지가 모든 프레임에 노출되며 수정은 3.0.1로 미뤄졌다.
신뢰할 수 없는 콘텐츠를 창에 넣지 말라는 권고는 타당하지만, 웹 콘텐츠를 앱 안에
섞는 것이 이 프레임워크의 용도라는 점에서 이 한계는 설계의 중심을 건드린다.

### 정식이라는 이름은 플랫폼별 마무리가 끝났다는 뜻이 아니다

README의 안정 표기와 릴리스 노트의 부분 수정 보안 권고,
정식 직전까지 이어진 Windows 충돌 수정이 공존한다.
릴리스 노트는 정식 직전에 Windows 메뉴 바를
그릴 때 `SetTextColor failed`로 앱이 죽는 문제와
`uxtheme.dll` 해제 후 다크 모드 적용에서 죽는 문제를 고쳤다고 적는다.[^v300]
이런 항목은 안정 선언이 최근에 이뤄졌고 플랫폼별 마무리가 진행 중임을 보여 준다.
정식 릴리스라는 명칭이 곧 성숙도를 뜻하지는
않는다는 점은 채택 시점을 정할 때 고려해야 한다.

## 인사이트

### Go 생태계에서 Wails의 자리는 UI 툴킷이 아니라 배포 형식이다

Wails가 해결하는 문제는 Go로 화면을 그리는 것이 아니라,
이미 있는 웹 UI를 Go 서비스와 한 바이너리로 배포하는 것이다.
이렇게 보면 경쟁 상대는 Go GUI 툴킷이라기보다 Electron과
“로컬 서버와 브라우저” 조합이다.
Go 서비스가 이미 있는 팀에게 가장 큰 이득은
프런트엔드를 따로 배포하지 않는 데 있다.
이 이득은 서버 빌드 기능으로 더 넓어진다.
같은 서비스를 데스크톱 앱과 HTTP 서버로 모두 내보낼 수 있으면,
데스크톱 전용이라는 선택의 비용이 줄어든다.

FluidUI가 들어오면서 이 구분은 흐려지기 시작했다.
Wails는 웹 UI를 감싸는 틀이면서
GPU로 직접 그리는 Go UI 도구도 함께 제공한다.[^blog320]
팀은 거의 매주 새 프레임워크나 UI를 갖춘 언어가 나오고, AI의 발전으로 웹 기술
없이도 빠르고 아름다운 UI를 만들 수 있게 되었다고 배경을 적는다.[^blog320]
FluidUI가 실험을 벗어나면 경쟁 상대에 Go 네이티브 GUI 도구도 들어간다.

### 정적 분석 바인딩이 AI 코딩 도구와 맞물릴 여지가 있다

v3가 Go 소스를 정적 분석해 TypeScript 타입을 만든다는 점은,
모델이 Go 쪽 서명만 고치면 프런트엔드 타입이 따라온다는 뜻이다.
에이전트가 만든 변경을 타입 검사가 곧바로 잡아 준다는 점에서, 서버와 클라이언트
사이의 계약을 코드에서 생성하는 구조는 사람이 아닌 작성자와도 잘 맞는다.
MCP 서비스로 AI 도구가 실행 중인 앱을 조작하고 살펴보게 한 것도 같은 방향이다.
다만 이 서비스가 어떤 권한으로 무엇을 노출하는지는 릴리스 노트의
한 줄로만 서술되어 있어, 배포 빌드에 포함할 때의 표면 확대는 따로 따져야 한다.

### 잦은 릴리스와 고정 버전 사이의 긴장

핵심은 프레임워크가 빠르게 움직이는데 앱은 안정적이어야 한다는 데 있다.
2주 단위의 마이너 릴리스는 개선을 빨리 전달하지만,
마이너마다 동작 변화가 있을 수 있으므로 `@latest` 대신 버전을
고정하고 올릴 때 회귀를 확인하는 절차가 필요하다.
패치 버전은 핫픽스에만 쓰므로,[^policy] 패치만 따라가는
보수적 전략은 쓸 수 없고 마이너를 올릴지 말지를 팀이 결정해야 한다.

---

[^v300]: GitHub, [Wails v3.0.0](https://github.com/wailsapp/wails/releases/tag/v3.0.0), 2026-10-26

[^v310]: GitHub, [Wails v3.1.0](https://github.com/wailsapp/wails/releases/tag/v3.1.0), 2026-11-01

[^v320]: GitHub, [Wails v3.2.0](https://github.com/wailsapp/wails/releases/tag/v3.2.0), 2026-12-23

[^v2178]: GitHub, [Wails v2.17.8](https://github.com/wailsapp/wails/releases/tag/v2.17.8), 2026-12-30

[^blog320]: [Wails v3.2.0: FluidUI and Constructor](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/blog/wails-v3-2-released.md), 2026-12-24

[^fluidui]: [FluidUI](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/experimental/fluidui/index.md)

[^constructor]: [Constructor](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/experimental/constructor/index.md)

[^limits]: [Known limits](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/experimental/fluidui/what-to-expect.md)

[^mobile]: [Mobile Overview](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/guides/mobile/index.md)

[^status]: [Roadmap](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/status.md)

[^policy]: [Release Policy](https://github.com/wailsapp/wails/blob/master/docs/mpress/content/contributing/release-policy.md)

[^8-prime]: <https://news.ycombinator.com/item?id=46031648>

[^DanielHB]: <https://news.ycombinator.com/item?id=46037438>

[^_8j50]: <https://news.ycombinator.com/item?id=31766077>

[^hogyncymraeg]: <https://news.ycombinator.com/item?id=31771592>

[^jchw]: <https://news.ycombinator.com/item?id=31765607>

[^SPBS]: <https://news.ycombinator.com/item?id=31767710>

[^p2detar]: <https://news.ycombinator.com/item?id=46033047>

[^piotr_bulinski]: <https://news.ycombinator.com/item?id=46033466>

[^jdiff]: <https://news.ycombinator.com/item?id=46035341>

[^diath]: <https://news.ycombinator.com/item?id=46032344>

[^moribvndvs]: <https://news.ycombinator.com/item?id=46041290>

[^foresto]: <https://news.ycombinator.com/item?id=46040012>

[^mnafees]: <https://news.ycombinator.com/item?id=46032348>

[^arghwhat]: <https://news.ycombinator.com/item?id=46032667>

[^gn-kankala]: <https://news.hada.io/topic?id=4774#cid62711>

[^gn-majorika]: <https://news.hada.io/topic?id=4774#cid6205>
