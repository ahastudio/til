# Shirei Go GUI 프레임워크

<https://judi.systems/shirei/>

<https://github.com/hasenj/go-shirei>

Show HN: [Shirei, cross-platform GUI framework in native Go](https://news.ycombinator.com/item?id=48882562) (89점, 57개 댓글)

## 소개

Shirei는 Go만으로 작성하는 크로스플랫폼 immediate mode GUI 프레임워크다.
이름은 ‘심플 레이아웃’의 일본어 발음에서 왔다.
라이선스는 zlib이고, 모듈 경로는 `go.hasen.dev/shirei`다.

HTML과 JavaScript 대신 Go 함수로 화면을 기술하며,
내장 webview 없이 플랫폼별 백엔드가 직접 그린다.
macOS, Windows, Linux, iOS, Android를 주 대상으로 하고,
WebAssembly 웹 빌드는 보조 대상이다.
데스크톱 빌드는 cgo 없이 다른 운영체제용으로 컴파일할 수 있으며,
iOS 빌드에는 Xcode와 cgo가 필요하다.
제작자가 밝힌 일반적인 바이너리 크기는 약 10MB다.

## 아키텍처

### 그리기 백엔드

| 플랫폼                 | 방식              |
| ---------------------- | ----------------- |
| macOS, iOS             | Metal             |
| Windows                | D3D11             |
| Linux Wayland, Android | GLES              |
| Linux X11              | 소프트웨어 렌더러 |
| 웹                     | WebGL2            |

GPU 초기화에 실패하거나 `SHIREI_GPU=0`이면 소프트웨어 렌더러로 전환한다.

### 화면 함수와 상태

프레임 함수가 애플리케이션의 데이터를 읽어 컨테이너 트리를 만든다.
위젯 객체를 보관하거나 콜백을 등록하지 않고,
버튼을 눌렀는지는 함수의 반환값으로 받는다.
프레임은 입력이 있거나 애니메이션이
이어지거나 `RequestNextFrame()`을 부를 때 실행된다.

```go
var count int

func RootView() {
	Container(Attrs(Row, CrossMid, Pad(20), Gap(10)), func() {
		Label(fmt.Sprintf("Counter: %d", count))
		if Button(IcoPlus, "Increment") {
			count++
		}
	})
}
```

포커스, 스크롤, 애니메이션,
커서 같은 위젯 내부 상태는 프레임워크가 지속 ID로 보존한다.
제작자는 C++ 게임 도구의 immediate mode와
관행이 달라 ‘선언형’이라는 말을 함께 쓰기 시작했다고 설명했다.
[^identity]

다른 고루틴에서는 `Post(fn)`으로 UI 스레드에 갱신을 넘긴다.

## 사용법

Go 1.25 이상이 필요하다.

```bash
go mod init main
go mod tidy
go run .
```

`main`에서는 창을 설정하고 화면 함수를 넘긴다.

```go
func main() {
	app.SetupWindow("My App", 300, 100)
	app.Run(RootView)
}
```

모바일 실행과 배포용 패키징은 별도 CLI가 맡는다.

```bash
go install go.hasen.dev/shirei/cmd/shirei_mobilerun@latest
go install go.hasen.dev/shirei/cmd/shirei_bundle@latest
```

## 주요 기능

### 위젯과 배치

내용 크기를 기준으로 컨테이너를 배치하며, 줄바꿈,
2차원 그리드, 고정 머리글, 벡터 캔버스를 지원한다.
표, 트리, 가상 목록, 분할 창, 대화상자,
색·날짜 선택기, 문서 편집기와 영상 재생이 기본으로 들어 있다.
텍스트는 복잡한 문자 조합, 양방향 배치,
동아시아 입력기(IME), 후리가나를 지원한다.

### 접근성

macOS, Linux Wayland, 64비트 Windows에서 화면 낭독기를 지원한다.
접근성 트리에서의 텍스트 범위 편집과 X11,
모바일, 웹 연결은 아직 구현하지 않았다.

### 에이전트를 위한 검증 도구

`RenderToPNG`는 창과 GPU 없이 화면을 PNG로 만든다.
`drive`는 loopback UDP로 실행 중인 창의 컨트롤을 찾아 클릭하고
입력하며, 창의 포커스를 빼앗지 않는다.
저장소와 사이트에는 에이전트용 설명서와 스킬도 있다.

### 배포 패키징

`shirei_bundle`은 서명한 macOS 앱과 iOS `.ipa`,
Android `.apk`, Linux `.tar.gz`, Windows `.zip`을 만든다.
Google Play용 AAB와 Windows Authenticode 서명은 범위 밖이다.

## 에이전트 개발 벤치마크

제작자는 2026년 12월 26일에 여섯 가지 GUI 스택으로
앱 세 개씩을 만들게 한 결과를 공개했다.
[^bench]
과제는 5만 행 CSV 검사기, 지출 정산 앱, 정규식 실습 도구였다.
에이전트는 공개 문서만 보고 격리된 작업 공간에서 작업했고,
Apple M2에서 최대 4개가 동시에 실행됐다.
[^bench]

| 스택            | 에이전트 시간 | 코드 줄 수 | 바이너리 | 창 없는 PNG 검증 |
| --------------- | ------------- | ---------- | -------- | ---------------- |
| Shirei 0.11.0   | 6분 49초      | 1,541      | 11.8MiB  | 3/3              |
| Gio 0.10.3      | 7분 39초      | 2,329      | 11.3MiB  | 3/3              |
| Fyne 2.8.5      | 8분 34초      | 2,009      | 30.7MiB  | 3/3              |
| Electron 45.8.2 | 9분 32초      | 2,987      | 252.6MiB | 3/3              |
| Tauri 2.13.1    | 13분 7초      | 3,143      | 8.4MiB   | 0/3              |
| GPUI 0.2.2      | 18분 19초     | 3,431      | 6.0MiB   | 0/3              |

값은 앱 세 개의 평균이며, 18개 구현은 모두 컴파일과 단위 테스트를 통과했다.
[^bench]

## 라이선스 및 상태

저장소는 2025년 9월 30일에 만들어졌고,
2026년 12월 31일 기준 별은 714개, 포크는 21개다.
최신 릴리스는 12월 25일의 v0.11.0이다.
이 릴리스는 아이콘 세트의 모듈 위치와 표 함수의 반환값을 바꿔,
v0.10.0에서 올릴 때 코드 수정이 필요할 수 있다.
[^changelog]

## 분석

### immediate mode를 고른 이유

제작자의 핵심 주장은 위젯 트리를 따로 두지 않으면
데이터와 화면을 맞추는 코드가 사라진다는 것이다.
Hacker News에서 hsn915(제작자)는 목록 안에 목록과 맵이 중첩된 데이터를
보관형 위젯 트리로 옮기면 동기화 코드가 크게 늘어난다고 설명했다.
[^hsn915-scale]
같은 글에서 immediate mode는 초당 60회를 계속 다시 그린다는 뜻이 아니라,
현재 데이터로 화면을 기술한다는 뜻이라고 덧붙였다.
[^hsn915-scale]

### 검증을 프레임워크에 넣은 설계

창 없는 렌더링과 `drive`는 에이전트가 자기 결과를 보고 고치게 하는 장치다.
위젯이 많으면 직접 만들 코드가 줄고, 컴파일이 빠르면 수정 주기가 짧아진다.
벤치마크 글도 코드 줄 수, 빌드 속도, 자체 검증을 시간 차이의 요인으로 꼽는다.
[^bench]

### 7월 이후의 변화

Show HN은 2026년 7월의 초기 버전을 두고 열렸다.
당시 댓글은 소프트웨어 렌더링, 접근성 우회, 모바일과 다중 창 부재를 지적했다.
[^nickcw][^irq-1]
지금의 문서는 GPU 백엔드, 세 데스크톱 계열의 화면 낭독기 지원,
iOS와 Android, 보조 창을 제공한다고 적는다.
그 시점의 한계 지적은 현재 상태와 나누어 읽어야 한다.

## 비평

### 벤치마크의 적용 범위

글은 작성자가 Shirei의 제작자라는 점을 밝히고 코드와 기록을 공개했다.
[^bench]
다만 조합마다 한 번씩 실행했고, 한 기기와 한 종류의 에이전트 결과다.
Shirei와 Gio의 평균 차이 50초가 다른 모델이나 반복 실행에서도
유지될지는 이 표만으로 알기 어렵다.
과제와 평가 항목도 제작자가 골랐으며,
창 없는 검증 항목은 그 기능을 내장한 도구에 유리한 기준이다.

바이너리 크기는 Shirei가 앞서지 않는다.
GPUI와 Tauri가 더 작고, 빌드 시간은 Electron과 Gio가 조금 빠르다.
글은 이 점과 운영체제의 저장 대화상자가 없었던 사례도 함께 적었다.
[^bench]

### immediate mode의 한계

swiftcoder는 전체 데이터를 메모리에 두기 어려운 경우에는
목록 항목의 대리 객체를 결국 관리해야 한다고 지적했다.
[^swiftcoder]
timhh는 복잡한 도구에서는 화면 배치가
데이터 의존 순서에 묶여 어려워질 수 있다고 보았다.
[^timhh]
well_ackshually는 선언형 UI와 immediate mode는 같은 말이 아니며,
대부분의 선언형 UI는 보관형이라고 짚었다.
[^wellackshually]
따라서 동기화 코드가 줄어든다는 장점은 immediate mode만의 것으로 보기 어렵다.

### 유지보수와 공개 방식

rowanseymour는 사람의 시간이 적게 든 채 만들어진 라이브러리는
유지보수도 이어질지 믿기 어렵다고 우려했다.
[^rowanseymour]
hsn915는 2주 동안 화면 앞에 붙어 만들었다고 답했고,
[^hsn915-attention]
TazeTSchnitzel은 짧은 몰입보다 장기간의 관리가 중요하다고 다시 지적했다.
[^taze-long]

커밋 기록도 쟁점이었다.
hsn915는 이 저장소가 공개용 미러여서 작업 기록이 아닌 게시 기록만 담으며,
오픈소스이지만 기여를 받는 프로젝트는 아니라고 설명했다.
[^hsn915-mirror][^hsn915-contribution]
도입하는 쪽은 결함을 직접 고쳐 보내는
경로가 제한될 수 있다는 점을 감안해야 한다.

## 인사이트

### 에이전트 시대의 프레임워크 가치

tptacek은 에이전트로 SwiftUI 화면을 빠르게 만들 수 있다면 사용감을
양보하며 이런 프레임워크를 쓸 이유가 무엇인지 물었다.
[^tptacek]
hsn915는 플랫폼마다 코드베이스를 두면 코드를
에이전트가 써도 살펴야 하는 부담은 남는다고 답했다.
[^hsn915-value]
이 선택의 기준은 작성 속도보다 유지할 코드베이스의
수와 각 플랫폼에서 요구하는 완성도다.

### 검증 가능성과 검증 결과

화면을 PNG로 뽑을 수 있으면 잘림과 겹침은 잡기 쉬워진다.
실제 창의 입력기, 화면 낭독기, 창 관리자 동작은 정지 화면만으로 확인되지 않는다.
에이전트용 검증 도구는 확인 비용을 낮추는 출발점이며,
플랫폼별 실사용 점검을 대신하지는 않는다.

---

[^identity]: [How an immediate mode UI (Shirei) retains component identity and state](https://judi.systems/shirei/blog/immediate-mode-retained-state/)

[^bench]: [Benchmarking 6 GUI Frameworks for AI Coding Agents](https://judi.systems/shirei/blog/gui-agent-benchmark-2026-12-26)

[^changelog]: [Shirei Changelog](https://github.com/hasenj/go-shirei/blob/master/CHANGELOG.md)

[^hsn915-scale]: <https://news.ycombinator.com/item?id=48886763>

[^nickcw]: <https://news.ycombinator.com/item?id=48883233>

[^irq-1]: <https://news.ycombinator.com/item?id=48883754>

[^swiftcoder]: <https://news.ycombinator.com/item?id=48888992>

[^timhh]: <https://news.ycombinator.com/item?id=48885113>

[^wellackshually]: <https://news.ycombinator.com/item?id=48885314>

[^rowanseymour]: <https://news.ycombinator.com/item?id=48883107>

[^hsn915-attention]: <https://news.ycombinator.com/item?id=48887531>

[^taze-long]: <https://news.ycombinator.com/item?id=48897057>

[^hsn915-mirror]: <https://news.ycombinator.com/item?id=48882741>

[^hsn915-contribution]: <https://news.ycombinator.com/item?id=48886225>

[^tptacek]: <https://news.ycombinator.com/item?id=48883579>

[^hsn915-value]: <https://news.ycombinator.com/item?id=48893962>
