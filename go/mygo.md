# MyGo 데스크톱 앱 프레임워크

<https://mygo.run/>

<https://github.com/egoist/mygo>

## 소개

MyGo는 Go로 데스크톱 앱을 만드는 MIT 라이선스 프레임워크다.
macOS, Windows, Linux를 대상으로 하며, 같은 앱을 iOS와 Android에서도 돌린다.
창 하나는 웹 페이지와 네이티브 UI 가운데 한쪽을 보여 주고,
한 앱 안에 두 종류의 창을 섞을 수 있다.

웹 페이지를 보여 주는 창은 운영체제의 webview를 쓴다.
macOS는 WKWebView, Linux는 WebKitGTK,
Windows는 WebView2이며, 브라우저 엔진을 앱에 넣지 않는다.
네이티브 UI 창은 HTML과 JavaScript 없이 Go 패키지 `ui`로 작성하고,
MyGo가 Metal, Direct3D, Vulkan 같은 GPU API로 직접 그린다.

데스크톱과 브라우저 빌드에는 cgo를 쓰지 않아,
어느 컴퓨터에서든 다른 데스크톱용 바이너리를 만들 수 있다.
휴대전화는 예외로, Xcode와 Android NDK의 clang으로 cgo를 써서 링크한다.
[^architecture]

제작자가 밝힌 대표 수치는 다음과 같다.

| 항목                             | 값      |
| -------------------------------- | ------- |
| hello world 바이너리(macOS)      | 약 7MB  |
| 네이티브 UI 창의 메모리          | 약 44MB |
| webview 프로세스를 포함한 메모리 | 약 62MB |
| 대기 중 CPU                      | 0%      |

## 아키텍처

### Go와 운영체제 사이

macOS와 Linux의 네이티브 API는 purego로 실행 중에 불러오고,
Windows는 `syscall` 패키지와 COM을 쓴다.
공개 API는 루트 패키지 `mygo`에 있고,
운영체제별 구현은 `internal/` 아래의 백엔드가 맡는다.
테스트용으로는 메모리 안에서 동작하는 가짜 백엔드가 따로 있다.
[^architecture]

### 타입이 있는 IPC

Go 값을 `mygo.Bind`로 등록하면,
웹 페이지가 그 값의 공개 메서드를 호출할 수 있다.
`mygo generate`는 구조체의 타입과
메서드 주석을 옮긴 TypeScript 클라이언트를 만든다.
값을 흘려보내는 채널은 페이지에서 `for await`로 읽고,
타입이 있는 이벤트는 창 하나나 모든 창으로 보낸다.

```go
type Greeter struct{}

// Greet returns a greeting.
func (Greeter) Greet(name string) string { return "Hello, " + name }

func main() {
	mygo.Bind(Greeter{})
	mygo.App.WhenReady(func() {
		mygo.NewWindow(mygo.WindowOptions{Title: "Hello", URL: "/"})
	})
	if err := mygo.App.Run(); err != nil {
		log.Fatal(err)
	}
}
```

```ts
import { Greeter } from "./mygo"; // generated

document.body.textContent = await Greeter.greet("Ada");
```

### signal 기반 네이티브 UI

1.0 베타는 네이티브 UI 엔진을 새로 만들었다.
이전에는 뷰 함수가 프레임마다 다시 실행되는 immediate mode였다.
1.0에서는 뷰가 창을 열 때 한 번만 실행되고,
값이 바뀌면 그 signal을 읽은 속성만 다시 계산한다.
제작자는 이 반응형 코어가 SolidJS 2의 모델을 따른다고 밝혔다.
[^beta]

```go
func counter() {
	n := ui.NewSignal(0)
	ui.Column().Children(func() {
		ui.Textf("%d", n)
		ui.PrimaryButton("Increment").OnClick(func() {
			n.Update(func(v int) int { return v + 1 })
		})
	})
}
```

구조가 바뀌는 부분은 `ui.Show`, `ui.For`, `ui.Dynamic`으로 표현한다.
비동기 데이터는 `ui.NewAsync`로 읽고,
`ui.Loading`과 `ui.Errored`가 대기 화면과 오류 화면을 맡는다.
[^beta]

## 사용법

Go 1.27.3 이상이 필요하다.
웹 프런트엔드 프로젝트는 개발 도구를 돌리는 데 Bun도 쓴다.

```bash
bunx mygo-cli init my-app
cd my-app
bun run dev
```

네이티브 UI만 쓰는 앱은 Go만으로 시작한다.

```bash
go run github.com/egoist/mygo/cmd/mygo@v1.0.0-beta.19 init -template native my-app
cd my-app
go tool mygo dev
```

배포 빌드는 `mygo build`가 만든다.

```bash
mygo build -platform darwin/universal,windows/amd64,linux/arm64
mygo build -platform ios
mygo build -platform android
```

## 주요 기능

### UI 도구

- Flexbox와 그리드 배치, 가상화 목록, SVG 아이콘, 애니메이션
- 입력기(IME)를 지원하는 텍스트 편집
- VoiceOver, Narrator, NVDA, Orca가 읽고 조작하는 접근성
- 창을 띄우지 않고 `go test`에서 클릭하고 입력하는 테스트

### 데스크톱 API

메뉴 막대, 컨텍스트 메뉴, 트레이, 대화상자, 알림, 전역 단축키,
딥 링크, 파일 연결, 최근 문서, 미디어 키, 파일 감시를 제공한다.
어느 고루틴에서 불러도 안전하다고 설명한다.

### 배포와 업데이트

macOS 앱 번들과 디스크 이미지, Windows 설치 프로그램,
Debian·RPM 패키지와 Arch Linux PKGBUILD를 만든다.
코드 서명, notarization, 서명된 자동 업데이트와 델타 업데이트가 들어 있다.

업데이트는 Ed25519로 서명하며,
ML-DSA나 SLH-DSA 같은 post-quantum 서명 키를 더할 수 있다.
파일 내용뿐 아니라 앱 식별자, 대상 플랫폼, 버전까지 서명에 담아,
이전 버전이나 다른 앱의 파일을 업데이트로 내려보내지 못하게 한다.
[^updates]

### 플러그인과 코딩 에이전트

SQLite, fetch, WebSocket, Liquid Glass, 터미널,
오디오 녹음 같은 기능은 플러그인으로 붙인다.
Go 인터페이스를 Swift, Kotlin, Rust, Zig로 구현하는
네이티브 모듈은 실험 단계이며, 어느 릴리스에서든 호환이 깨질 수 있다.
[^modules]

`mygo init`으로 만든 프로젝트에는 코딩 에이전트용 스킬이 들어간다.
`mygo-automation`은 실행 중인 창의 요소를 읽고 버튼을 누르며
화면을 캡처해, 에이전트가 자기 변경을 확인하게 한다.

## 벤치마크

저장소에는 같은 작은 앱 네 개를 GPUI, nsh,
zgui, Rune과 비교하는 측정 코드와 결과가 있다.
[^bench]
1.0 베타 발표 글의 결과는 Apple M5 Mac에서 잰 값이다.
[^beta]

| 장면과 지표                       | MyGo   | GPUI   | nsh    | zgui   |
| --------------------------------- | ------ | ------ | ------ | ------ |
| 600칸 대시보드의 프레임당 CPU     | 3.67ms | 14.0ms | 17.7ms | 17.2ms |
| 2만 자 문서 줄바꿈의 프레임당 CPU | 1.75ms | 2.54ms | 5.92ms | 2.97ms |
| 10만 행 목록의 프레임당 CPU       | 1.42ms | 2.18ms | 1.01ms | 1.89ms |
| 카운터의 대기 메모리              | 34.8MB | 34.2MB | 24.3MB | 42.0MB |
| 카운터의 첫 프레임까지 시간       | 164ms  | 150ms  | 182ms  | 171ms  |
| 릴리스 바이너리 크기              | 9.8MB  | 3.7MB  | 10.2MB | 18.2MB |

발표 글은 대시보드 애니메이션 중 최대 메모리가 MyGo 129MB,
nsh 61.7MB였다는 점도 함께 적었다.
그 가운데 약 78MB가 Metal 계층에 있다고 설명한다.
[^beta]

## 라이선스 및 상태

라이선스는 MIT다.
저장소는 2026년 9월 26일에 만들어졌고,
2026년 12월 31일 기준 별은 9,170개, 포크는 698개다.
최신 릴리스는 12월 29일의 v1.0.0-beta.19다.

발표 글은 1.0의 API를 그대로 출시할 생각이며, 써 보고
잘못이 드러난 곳만 바꾸겠다고 밝혔다.
[^beta]

쇼케이스에는 음악 플레이어 MixMusic, 시스템 모니터 Pulse,
코딩 에이전트용 터미널 Kero, Git diff 뷰어 Godiff 같은 앱이 올라 있다.
[^showcase]

## 분석

### 선택지를 창 단위로 나눈 설계

Go 데스크톱 개발에서는 흔히 웹 기술을 빌리거나 Go용 GUI 도구를
쓰는 것 가운데 하나를 프로젝트 전체에서 정한다.
MyGo는 그 결정을 창 단위로 내리게 한다.
설정 화면은 웹으로 만들고, 늘 떠 있는 작은 창은
네이티브 UI로 만드는 구성이 가능하다.
처음에 웹으로 시작한 앱도 나중에 네이티브 창을 더할 수 있다.

### 배포까지 포함한 범위

화면을 그리는 도구는 많아도, 설치 파일과 서명,
자동 업데이트는 앱마다 따로 붙이기 쉽다.
MyGo는 이 과정을 설정 파일 하나와 CLI 명령에 묶었다.
cgo를 쓰지 않는 선택이 여기서도 효과를 내서,
macOS 서명을 제외한 데스크톱 빌드는 Linux 러너에서도 만들 수 있다.

### 다시 만든 UI 엔진

immediate mode는 코드가 곧 화면이라 배우기 쉽지만,
아무것도 바뀌지 않아도 트리 전체를 다시 만든다.
제작자는 그 한계를 이유로 공개한 지 두세 달 만에 엔진을 바꿨고,
0.x의 코드를 옮기는 `mygo migrate-ui` 명령을 함께 냈다.
[^beta]
성능 향상 폭이 가장 큰 항목은 바뀐 것이 없는 프레임이다.
50KB Markdown을 그대로 두는 프레임은 514배 빨라졌지만,
300개 라벨이 모두 바뀌는 프레임은 1.6배였다.
[^beta]
발표 글 첫머리의 “최대 수백 배”라는 표현은 앞쪽 경우에 해당한다.

## 비평

### 수치를 읽는 조건

첫 화면의 약 7MB는 webview를 쓰는 hello world의 크기다.
네이티브 UI 카운터의 릴리스 빌드는 발표 글에서 9.4MB,
비교 측정에서 9.8MB로, 같은 화면에 놓인 7MB와 조건이 다르다.
[^beta]

비교 수치는 제작자가 자신의 Mac 한 대에서 잰 것이며,
Windows와 Linux의 다른 프레임워크 비교는 담고 있지 않다.
벤치마크 문서는 프레임당 CPU가 전체 실행 사이에서 3분의
1까지 달라진 적이 있고 원인을 찾지 못했다고 적었다.
[^bench]
실제로 저장소의 결과 파일(12월 7일,
beta.4)에서 대시보드는 4.80ms로, 발표 글의 3.67ms와 차이가 있다.
[^results]
순위는 유지되지만 배율은 범위로 읽는 편이 안전하다.

지표마다 앞서는 쪽도 다르다.
바이너리는 GPUI가, 목록 스크롤 CPU와 대기 메모리는 nsh가 낫다.
발표 글이 이 항목들과 최대 메모리의 원인을 숨기지 않고
적은 점은 비교를 판단하는 데 도움이 된다.

### 직접 그리는 UI의 부담

네이티브 UI는 운영체제의 표준 컨트롤을 쓰는 것이
아니라 MyGo가 그리는 컨트롤이다.
텍스트 입력, 접근성, 입력기 처리를 프레임워크가 직접 떠안으므로, 플랫폼마다
다른 세부 동작이 얼마나 맞는지는 대상 언어와 보조 기술로 직접 확인해야 한다.
한국어 입력이 중요한 앱이라면 특히 그렇다.

### 젊은 프로젝트

석 달 남짓한 저장소에서 12월에만 베타가 여러 번 나왔고,
UI 계층은 한 번 크게 바뀌었다.
기여 수는 제작자 egoist가 2,531건으로, 두 번째 기여자의 436건과 차이가 크다.
[^contributors]
오래 유지할 앱에 쓴다면 버전을 고정하고,
릴리스 노트를 따라가며 올리는 비용을 계산에 넣어야 한다.

Linux 요구 사항도 확인할 부분이다.
1.0은 GTK 4.14 이상을 요구하고, 웹 페이지를 보여 주려면 WebKitGTK 6.0이 필요해,
오래된 배포판의 사용자는 대상에서 빠질 수 있다.
[^beta]

## 인사이트

### 브라우저를 뺀 뒤의 가벼움

운영체제의 webview를 쓰면 배포 파일은 작아지지만,
webview가 띄우는 프로세스의 메모리는 남는다.
MyGo가 네이티브 UI를 따로 둔 것은 그다음 단계를 겨냥한다.
트레이 도구나 런처처럼 계속 떠 있는 앱은 이 차이를 체감하기 쉽고,
문서 화면이 중심인 앱은 웹 생태계의 이점이 더 클 수 있다.
두 종류를 함께 두면 프레임워크를 정한 뒤에도 앱의
성격에 맞춰 창마다 방식을 고를 수 있다.

### 도구 선택과 유지 비용

직접 그리는 UI 도구는 오랫동안 큰 팀의 영역이었다.
MyGo는 렌더러 여러 개, 모바일, 브라우저, 패키징까지 짧은 기간에 넓게 채웠다.
저장소의 `AGENTS.md`와 기여자 목록의
`claude` 계정은 코딩 에이전트가 개발에 쓰였음을 보여 준다.
[^contributors]
넓은 범위를 빨리 만드는 일이 쉬워질수록,
사용자가 따져 볼 것은 기능 목록보다 플랫폼별 결함을 누가 얼마나 오래 고치느냐다.

### 에이전트가 확인할 수 있는 앱

`mygo-automation`은 화면 좌표가 아니라 접근성 요소를 읽고 조작한다.
창 없이 돌리는 UI 테스트와 합치면, 에이전트가 코드를 고치고
결과를 확인하는 고리가 프레임워크 안에서 닫힌다.
접근성에 쓰는 구조가 테스트와 자동화에도 쓰이므로,
위젯에 이름을 제대로 붙이는 습관이 세 곳에서 이득을 낸다.

---

[^architecture]: [MyGo architecture](https://mygo.run/docs/architecture)

[^beta]: [Introducing MyGo 1.0 beta](https://mygo.run/blog/introducing-mygo-1-0-beta)

[^updates]: [Auto-updates](https://mygo.run/docs/updates)

[^modules]: [Native modules](https://mygo.run/docs/native-modules)

[^bench]: [Comparison with GPUI, nsh, zgui and Rune](https://github.com/egoist/mygo/blob/main/benchmarks/README.md)

[^results]: [results.json](https://github.com/egoist/mygo/blob/main/benchmarks/results.json)

[^showcase]: [Showcase](https://mygo.run/showcase)

[^contributors]: [Contributors to egoist/mygo](https://github.com/egoist/mygo/graphs/contributors)
