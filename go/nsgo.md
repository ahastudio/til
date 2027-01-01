# NSGo 네이티브 UI 프레임워크

<https://nsgo.dev/>

<https://github.com/nsgo-dev/nsgo>

## 소개

NSGo는 앱 로직, 반응형 그래프, 배치를 Go에서 실행하고
화면은 각 플랫폼의 네이티브 UI로 그리는 크로스플랫폼 프레임워크다.
Rust로 만든 Native Shell(NSH)의 설계를 Go로 옮긴 프로젝트이며,
라이선스는 Apache 2.0이다.
NSH를 만든 Longbridge와는 제휴하거나 보증받은 관계가 아니라고 밝힌다.

내장 브라우저나 자체 렌더러를 두지 않는 것이 핵심이다.
텍스트, 입력, 스크롤, 메뉴, 접근성은 각 플랫폼의 것을 쓴다.
데스크톱 네이티브 API는 cgo 없이 `purego`나 `syscall`로 부른다.

같은 앱을 NSGo TSX를 써서 TSX와 Tailwind 클래스로 작성할 수도 있다.
TSX는 미리 컴파일되므로 Node가 필요하지 않고,
패키지에 컴파일러가 들어가지 않는다.
[^tsx]

## 아키텍처

### 한 번의 커밋

Go 엔진이 상태, 트리, 스타일, 배치, 텍스트를 관리한다.
컴포넌트는 한 번 실행되고, signal이 바뀌면 그 값을 읽은 곳만 갱신한다.
갱신 결과는 `MountBatch` 하나로 묶여 메인 스레드로 넘어가고,
플랫폼 백엔드가 이를 네이티브 뷰에 적용한다.
배치 계산은 Rust의 Taffy 0.15 알고리즘을 Go로 옮겨 쓴다.

### 플랫폼과 지원 등급

| 대상                                        | 화면 구현             | 등급   |
| ------------------------------------------- | --------------------- | ------ |
| macOS                                       | AppKit                | Tier 1 |
| iOS                                         | UIKit                 | Tier 1 |
| Android                                     | Android View          | Tier 1 |
| Windows                                     | Direct2D, DirectWrite | Tier 1 |
| Linux                                       | GTK 4, Pango          | Tier 1 |
| 웹                                          | WebAssembly, DOM      | Tier 1 |
| tvOS                                        | UIKit                 | Tier 2 |
| watchOS                                     | SwiftUI               | Tier 2 |
| 터미널, 미니 프로그램, 미니 게임, HarmonyOS | 플랫폼별 백엔드       | 실험   |

Tier 1은 자동 검사가 실패하면 릴리스를 막는 대상이다.
Tier 2는 릴리스를 막지 않는다.
[^tiers]

### 실험 단계 대상의 그리기 방식

HarmonyOS는 ArkUI로 일부 뷰를 먼저 그리고, 패키지 서명은 사용자가 직접 한다.
미니 프로그램은 WeChat, QQ, Alipay,
Douyin의 뷰를 쓰고, 미니 게임은 Go가 캔버스에 뷰를 그린다.
`nsgo build`는 미니 프로그램의 2MB 본 패키지 제한에
맞춰 큰 WebAssembly 모듈을 하위 패키지로 나눈다.
[^intro]

## 사용법

Go 1.27.5 이상이 필요하고, iOS, tvOS, watchOS 빌드에는 Xcode를 쓴다.

```bash
brew install nsgo-dev/tap/nsgo
nsgo init -module example.com/hello hello
cd hello
nsgo dev
```

컴포넌트는 요소를 반환하는 Go 함수다.

```go
func Root(cx *core.Scope) core.Node {
	count := core.NewSignal(cx, 0)
	return core.Box("gap-3 p-6",
		core.Text{ContentFunc: core.Format("Clicks: %d", count)},
		ui.Button{Text: "Click me", OnPress: func() { count.Set(count.Get() + 1) }},
	)
}

func main() { nsgo.Run(Root) }
```

`nsgo doctor`는 현재 컴퓨터에서 빌드하고 실행할 수 있는 대상을 알려 준다.

Linux에서 실행하려면 GTK 4.14 이상, Pango,
Cairo가 필요하고, 웹 뷰에는 WebKitGTK 6.0이 더 필요하다.
[^setup]
Homebrew 대신 설치 스크립트나 `go install`로도 설치할 수 있다.
[^setup]

| 명령         | 하는 일                                  |
| ------------ | ---------------------------------------- |
| `nsgo init`  | Go, TSX 또는 둘을 섞은 앱 생성           |
| `nsgo dev`   | 실행하고 저장할 때마다 다시 빌드         |
| `nsgo test`  | 창 없이 또는 대상 플랫폼에서 테스트 실행 |
| `nsgo build` | 대상별 릴리스 패키지 생성                |

`nsgo dev -target`으로 터미널, 웹 브라우저,
시뮬레이터, 연결한 휴대전화를 고를 수 있다.
[^dev]
`nsgo.yaml`의 `dev.services`에는 데이터베이스와 서버처럼 앱 옆에서
함께 띄울 프로세스를 적고, 준비가 끝날 때까지 기다리게 할 수 있다.
[^dev]

## 주요 기능

### 컴포넌트와 스타일

`base`는 동작과 접근성만 담은 컴포넌트를 제공하고, `ui`는 여기에 모양을 입힌다.
flexbox와 그리드 배치, Tailwind 클래스, 밝은·어두운 테마,
오른쪽에서 왼쪽으로 쓰는 언어를 지원한다.
데이터 표, 차트, 코드 편집기, 터미널 컴포넌트도 있다.

### 빌드와 배포

대부분의 대상은 Go와 Xcode를 갖춘 Mac 한 대에서 빌드한다.
x86_64 Android 에뮬레이터용 빌드에는 NDK가 필요하다.
설치 프로그램, 서명, 스토어 배포, 자동 업데이트를 `nsgo`가 맡는다.

산출물은 macOS, Windows, Linux 설치 파일, 모바일 패키지,
스토어용 패키지, 웹 압축 파일이며 `dist/releases`에 모인다.
[^building]
앱에 링크한 것들의 라이선스 고지도 패키지에 함께 넣고,
라이선스를 알 수 없으면 빌드가 실패한다.
[^building]
`updates`를 설정하면 서명한 업데이트 목록을 바탕으로 앱이 스스로 갱신한다.
[^publishing]

### 기존 앱에 넣기

`-embed`로 빌드하면 iOS·tvOS용 XCFramework, Android용 AAR,
웹용 폴더가 나와 기존 앱에 화면 하나씩 옮겨 넣을 수 있다.
데스크톱 호스트 예제도 있다.
삽입한 화면은 각각 앱의 복사본을 실행하고 상태도 따로 가진다.
[^embedding]

### 접근성

`ui` 컴포넌트는 접근성을 이미 갖추었다.
직접 만든 뷰에는 `Label`, `Role`, `Hint`와 선택·펼침·오류 같은 상태를 지정한다.
[^a11y]

### 테스트

`nsgotest`는 화면에 보이는 글자와 역할로 컨트롤을 찾아 누르고
입력하며, 창 없이 또는 대상 플랫폼에서 실행한다.

```go
func TestClick(t *testing.T) {
	app := nsgotest.Start(t, Root)
	app.Press("role:button Click me")
	app.Find("text:Clicks: 1")
}
```

### 함께 내놓은 프로젝트

| 이름            | 용도                                              |
| --------------- | ------------------------------------------------- |
| NSGo Launcher   | 환경을 점검하고 템플릿으로 첫 앱을 만드는 앱      |
| NSGo Game       | Go로 2D·3D 게임을 만드는 엔진과 장면 편집기       |
| NSGo TSX        | TSX를 네이티브 뷰로 그리는 도구                   |
| NSGo UI         | 모양 없는 컴포넌트와 에이전트용 연결 기능         |
| NSGo Media      | 동영상 플레이어 핵심과 NSGo Player                |
| NSGo Rich       | TeX·Typst 수식과 Mermaid 도표 표시                |
| Kiln            | 창 없이 3D 장면을 렌더링하는 에이전트용 도구      |
| NSGo Stage      | Go로 동영상과 음악을 만드는 도구                  |
| NSGo Remote     | VPN이나 터널 위에서 쓰는 원격 데스크톱            |
| NSGo Deployer   | 변경 계획을 먼저 보여 주는 배포 도구              |
| NSGo Cloudflare | Cloudflare 서비스의 네이티브 화면과 Go 클라이언트 |

프로젝트 목록 페이지에는 라이브러리, 앱, 게임 등 35개가 올라 있다.
[^projects]
사이트는 이 가운데 UI, Rich, Stage, Remote,
Cloudflare 등을 개발 중으로 표시한다.

## 라이선스 및 상태

저장소는 2026년 10월 21일에 만들어졌고,
2026년 12월 31일 기준 별은 1,232개, 포크는 118개다.
최신 정식 릴리스는 12월 28일의 v0.8.0이다.
후원자 페이지는 ONEO를 창립자이자 첫 코드부터 만든 곳으로,
houko를 핵심 개발자로 소개한다.
[^sponsors]
프로젝트는 초기 단계이며 API가 아직 안정적이지 않다고 밝힌다.

코드는 Apache 2.0이지만 NSGo 이름과 로고는 ONEO의 상표다.
포크는 자유롭게 할 수 있어도 NSGo라는 이름을 쓸 수는 없다.

## 분석

### 직접 그리지 않는 선택

NSGo의 주장은 화면을 새로 그리는 대신 플랫폼 뷰를 갱신하면
네이티브다운 입력과 접근성을 얻는다는 것이다.
비교 문서는 MyGo를 모든 곳에서 같은 모습을 원하는 경우에,
NSGo를 시스템 텍스트와 입력을 원하는 경우에 권한다.
[^comparison]

### NSH 설계의 이식

구조, 이름, 앱에서 보이는 동작은 NSH를 따르고
언어, 도구, 일부 플랫폼 처리 방식은 Go에 맞춘다.
[^nsh]
빌더와 매크로는 구조체 리터럴로, 비동기 실행기는 goroutine으로 바꾼 것이 예다.
[^nsh]
검증된 설계를 출발점으로 삼는 대신 NSH의 릴리스를 따라 옮기는 일이 계속 생긴다.

### 빠르게 바뀌는 API

안정 등급 패키지도 1.0 전에는 마이너 릴리스에서 호환을 깨는 변경이 허용된다.
[^stability]
실험 등급 패키지는 유예 기간 없이 바뀔 수 있다.
[^stability]
여기서 ‘안정’은 API가 고정됐다는 뜻이 아니라 변경을 기록하고
정해진 시점에 내보낸다는 뜻이다.

## 비평

### 시작 속도 주장과 공개 수치

README와 비교 문서는 카운터 앱이 NSH, MyGo, GPUI보다 빨리 시작한다고 설명한다.
[^comparison]
같은 프로젝트의 벤치마크 페이지에서 macOS 결과는 다르다.
[^bench]

| 카운터 시작 시간 | NSGo  | NSH   | MyGo  | GPUI Kit |
| ---------------- | ----- | ----- | ----- | -------- |
| macOS            | 332ms | 297ms | 183ms | 209ms    |
| Windows          | 161ms | 161ms | 165ms | 187ms    |
| Linux            | 81ms  | 90ms  | 98ms  | 96ms     |

Windows는 NSH와 같고 Linux에서는 가장 빠르지만,
macOS에서는 비교한 세 프레임워크보다 느리다.
[^bench]
“가장 빠르게 시작한다”는 설명에는 플랫폼 조건이 필요하다.

### 화면이 계속 바뀌는 상황의 CPU 사용량

벤치마크에는 40개 시세 중 10개를 매 프레임 바꾸는 장면도 있다.
아래 값은 앱과 compositor의 CPU를 합친 것으로, 한 코어 대비 백분율이다.
[^bench]

| 시세 장면 CPU | NSGo   | NSH    | MyGo   | GPUI Kit |
| ------------- | ------ | ------ | ------ | -------- |
| macOS         | 36.1%  | 49.4%  | 36.8%  | 42.9%    |
| Windows       | 175.6% | 157.8% | 127.2% | 164.2%   |
| Linux         | 24.0%  | 19.4%  | 15.6%  | 21.2%    |

macOS에서는 NSGo가 가장 낮지만 Windows와 Linux에서는 표의 네 가지 중 가장 높다.
[^bench]
네이티브 뷰를 갱신하는 방식이 어디서나 CPU를 덜 쓴다고 볼 수는 없다.
두 플랫폼의 값은 뒤에 적은 이전 버전끼리의 측정이다.

### 바이너리 크기와 비교 버전

README의 ‘약 8MB’는 데스크톱 전체를 말하지만,
벤치마크 페이지의 카운터 바이너리는 Windows 8.4MB, Linux 7.9MB, macOS 11.2MB다.
[^bench]
README의 수치는 ‘묶었을 때(packs to)’의 크기로 적혀 있어,
바이너리 크기와 같은 측정인지는 분명하지 않다.

결과 파일의 Windows·Linux 측정은 2026년 11월 10일의 것이고,
MyGo 0.8.3과 NSH 0.4.0을 썼다.
[^windows]
MyGo는 그 뒤 UI 엔진을 새로 만든 1.0 베타를 냈으므로,
이 두 플랫폼의 비교는 현재 버전에 그대로 옮기기 어렵다.
[^mygo-beta]

### 지원 범위의 넓이

사이트는 14개 플랫폼을 내세우지만, 그 가운데 여럿은 실험 단계다.
[^tiers]
네이티브 뷰를 쓰면 플랫폼마다 동작이 조금씩 달라서,
비교 문서도 각 플랫폼에서 직접 확인하라고 권한다.
[^comparison]
열 주 남짓한 저장소가 이 많은 백엔드를
오래 유지할 수 있을지는 아직 판단할 근거가 적다.

### 초기 생태계와 선택 기준

비교 문서는 컴포넌트와 예제, 답변이 적은 것과 TSX가 해석 방식으로
실행되어 React Native나 Electron의 엔진보다 느린 것을 약점으로 든다.
[^comparison]
안정된 API로 곧 출시해야 한다면 휴대전화에는 Flutter나 React Native를,
데스크톱에는 Wails나 Tauri를 고르라고도 권한다.
[^comparison]
동반 프로젝트가 여럿이라는 점은 쓰임새를 보여 주지만,
바깥 사용자의 생태계가 자랐다는 근거는 아니다.

## 인사이트

### 네이티브라는 말의 두 가지 뜻

Go 코드가 기계어로 컴파일되는 것과 화면이
플랫폼의 컨트롤인 것은 서로 다른 성질이다.
NSGo는 두 번째를 앞세운다.
프레임워크를 고를 때는 필요한 것이 작은 바이너리인지,
플랫폼다운 동작인지, 어디서나 같은 모습인지 먼저 정해야 한다.

### 이식이 쉬워진 뒤의 차이

다른 언어로 잘 다듬어진 설계를 옮기는
방식은 짧은 기간에 넓은 기능을 갖추게 한다.
차이는 원본이 바뀔 때 따라가는 비용과 이식하며
생긴 플랫폼별 결함을 고치는 속도에서 난다.
도입을 검토한다면 기능 목록과 함께 쓰려는
플랫폼의 지원 등급과 남은 이슈를 살펴야 한다.

---

[^tiers]: [Platform and feature support tiers](https://github.com/nsgo-dev/nsgo/blob/main/docs/architecture/support-tiers.md)

[^comparison]: [Compared with other frameworks](https://github.com/nsgo-dev/nsgo/blob/main/docs/public/en/comparison.md)

[^nsh]: [NSGo and NSH](https://github.com/nsgo-dev/nsgo/blob/main/docs/architecture/nsh.md)

[^stability]: [Public API stability](https://github.com/nsgo-dev/nsgo/blob/main/docs/architecture/api-stability.md)

[^bench]: [Benchmarks](https://nsgo.dev/benchmarks/)

[^windows]: [windows.json](https://github.com/nsgo-dev/nsgo/blob/main/benchmark/results/windows.json)

[^mygo-beta]: [Introducing MyGo 1.0 beta](https://mygo.run/blog/introducing-mygo-1-0-beta)

[^tsx]: [NSGo TSX](https://nsgo.dev/tsx/)

[^intro]: [Introduction](https://nsgo.dev/docs/index.md)

[^setup]: [Setup](https://nsgo.dev/docs/getting-started.md)

[^dev]: [Running and debugging](https://nsgo.dev/docs/debugging.md)

[^building]: [Building](https://nsgo.dev/docs/building.md)

[^publishing]: [Publishing and updates](https://nsgo.dev/docs/building/publishing.md)

[^embedding]: [Embedding](https://nsgo.dev/docs/embedding.md)

[^a11y]: [Accessibility](https://nsgo.dev/docs/accessibility.md)

[^projects]: [Projects](https://nsgo.dev/projects/)

[^sponsors]: [Sponsors](https://nsgo.dev/sponsors/)
