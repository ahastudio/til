# SwiftCrossUI: 크로스 플랫폼 UI 프레임워크

<https://swiftcrossui.dev/>

<https://github.com/moreSwift/swift-cross-ui>

HN 토론: <https://news.ycombinator.com/item?id=50822639> (175점, 48개 댓글)

GN 토론: <https://news.hada.io/topic?id=38698>

## 소개

SwiftCrossUI는 Swift로 네이티브 앱을 만들게 하는 SwiftUI 스타일의 프레임워크다.
프로젝트 사이트는 UI를 한 번 쓰면 macOS, Linux, Windows, iOS,
Android, tvOS에서 돌릴 수 있다고 소개하고, 저장소 설명은 SwiftUI에서
영감을 받은 크로스 플랫폼 선언형 UI 프레임워크라고 적는다.
moreSwift 조직이 관리하며 MIT 라이선스이고 Swift 5.10 이상이 필요하다.
저장소는 2022년 1월 9일에 만들어졌고 2026년 12월 10일 기준 별 1,942개,
포크 112개, 열린 이슈 216개이며 최신 릴리스는 v0.11.0(2026년 11월 19일)이다.
사이트는 Video Village가 프로덕션에서 쓴다고
밝히면서도 아직 어린 프로젝트이고 빠진 기능이 있다고 적는다.

사이트는 “SwiftUI를 알면 SwiftCrossUI를 안다”는 입장이다.
`App`, `Scene`, `View`, `ViewBuilder`의 구조가 같고, `@State`, `@Binding`,
`@Environment`, `@AppStorage` 같은 상태 모델도 같으며, `VStack`, `HStack`,
수정자, `NavigationStack`, 시트 같은 배치와 표시 방식이 비슷하다고 한다.
다만 SwiftUI의 대체품이 아니며 모든 SwiftUI API가 넘어오지는 않는다고 한다.
README도 SwiftUI의 API를 완벽하게 복제하려 하지 않는데,
그것이 계속 움직이는 표적이고 SwiftUI에는 Apple 중심의 개념이 많기 때문이며,
시간이 지나며 자주 쓰는 API를 더 받아들일 것이라고 설명한다.

## 동작 방식

### 플랫폼마다 자체 위젯을 쓴다

사이트는 웹 뷰도 흉내 낸 컨트롤도 없이 각 플랫폼의
네이티브 위젯으로 렌더링한다고 한다.
이는 백엔드로 나뉜다.

| 백엔드         | 대상                  | 비고                                               |
| -------------- | --------------------- | -------------------------------------------------- |
| AppKitBackend  | macOS                 | 모든 기능 지원                                     |
| UIKitBackend   | iOS, tvOS             | 대부분의 기능 지원                                 |
| AndroidBackend | Android               | 대부분의 기능 지원                                 |
| WinUIBackend   | Windows               | 대부분의 기능 지원                                 |
| GtkBackend     | Linux, macOS, Windows | Gtk 4 필요, 대부분의 기능 지원                     |
| Gtk3Backend    | 오래된 Linux 배포판   | Gtk 3 필요, macOS에서는 Gtk 3의 버그 때문에 불안정 |

`DefaultBackend`는 대상 운영체제에 맞춰 자동으로 고른다.
컴파일 때 `SCUI_DEFAULT_BACKEND` 환경 변수로 바탕 백엔드를 바꿀 수 있어,
예를 들어 Mac에서 Gtk 버전을 시험할 수 있다.
폰에서는 분할 뷰가 한 열로 접히고
시트가 detent를 지원하며 안전 영역을 알아서 처리한다고 한다.

### 앱의 모양

사이트의 예제는 SwiftUI와 거의 같은 형태다.

```swift
import SwiftCrossUI
import DefaultBackend

@main
struct CounterApp: App {
    @State var count = 0

    var body: some Scene {
        WindowGroup("Counter") {
            VStack(spacing: 16) {
                Text("Count: \(count)")
                    .font(.title)
                HStack(spacing: 12) {
                    Button("-") { count -= 1 }
                    Button("+") { count += 1 }
                }
            }
            .padding(32)
        }
    }
}
```

### 시작하기

프로젝트 생성과 빌드, 실행은 Swift Bundler가 맡는다.

```sh
curl -fsSL https://sbun.dev/install.sh | sh
sbun create HelloWorld --template SwiftCrossUI
cd HelloWorld && sbun run
```

iOS나 Android 기기를 대상으로 하려면 `sbun run --device <Your device>`를 쓴다.
SwiftPM만 쓰려면 패키지를 추가하고
`SwiftCrossUI`와 `DefaultBackend`를 가져오면 된다.
저장소의 예제는 20개가 넘고 MusicPlayerExample, NotesExample,
GradientsExample 등이 있으며, 예제는 Swift Bundler로 실행하는 것이 권장된다.
SwiftPM으로도 되지만 리소스 로딩이나 딥 링크가 동작하지 않을 수 있고
iOS와 tvOS에서는 쓸 수 없다고 한다.

## 분석

### SwiftUI의 지식을 재사용하는 전략

이 프레임워크의 설계 원칙은 새로 배울 것을 최소로 하는 것이다.
이미 SwiftUI를 아는 개발자가 같은
구조와 상태 모델로 다른 플랫폼을 대상으로 하게 한다.
동시에 API를 완벽히 복제하지 않겠다고
밝혀, 계속 움직이는 표적을 따라가는 부담을 피한다.

### 네이티브 위젯 위에 추상화를 올린다

그림을 직접 그리는 방식(Flutter 계열)이나 웹 뷰가
아니라 각 플랫폼의 위젯을 사용한다.
이 선택은 각 플랫폼에서 자연스러운 모양과 동작을 얻는 대신,
플랫폼 사이의 차이를 추상화 계층이 떠안게 한다.
README가 백엔드별로 “대부분의 기능 지원”이라고
적는 것은 이 차이가 기능 지원의 불균형으로 나타난다는 뜻이다.

### 프로젝트의 성숙도가 표시되어 있다

버전이 0.11이고 열린 이슈가 216개이며 사이트도 어린 프로젝트라고 쓴다.
프로덕션 사용 사례가 하나 제시되지만 프로덕션에 쓸 수 있는
기능의 범위는 아직 넓지 않다는 메시지가 같이 간다.

## 비평

### 지원하지 않는 SwiftUI 기능의 목록이 없다

사이트는 모든 SwiftUI API가 넘어오지는 않는다고만 하고,
무엇이 없는지는 정리하지 않는다.
HN에서 airstrafer는 지원되지 않는 SwiftUI 기능의 참조가 있으면 좋겠다고
하며, 예를 들어 Liquid Glass 전용 API가 없어 보인다고 짚고, Apple SwiftUI 앱을
다시 컴파일만 하면 Windows와 Android에서 돌리는 것이 꿈이라고 했다.[^airstrafer]
dofm은 SwiftUI에도 텍스트 뷰나 표처럼 결국 아래 클래스를
직접 쓰게 되는 큰 구멍이 있는데 여기서는 어떻게 되느냐고 물었다.[^dofm]
이 구멍이 크로스 플랫폼에서는 백엔드마다 따로 메워져야 한다.

### 예제가 단순해 실제 앱의 복잡도가 보이지 않는다

psygn89는 이런 네이티브 플랫폼 솔루션의 예제가 단출하다며
GitHub 모바일 앱처럼 사용자 지정 부분이 많은 앱을 이것으로 만들 수 있는지,
그 사용자 지정 부분이 플랫폼 사이에서 그대로 옮겨지는지 물었다.[^psygn89]
hbn은 데모 화면이 이 프레임워크의
가능성을 보여 주기에는 인상적이지 않다고 했다.[^hbn]
사이트가 20개 이상의 예제를 내세우지만, 복잡한 사용자 지정 UI를
얼마나 감당하는지는 예제의 단순함으로는 가늠하기 어렵다.

### 네이티브 위젯 접근의 대가를 선택으로 돌린다

gavinray는 플랫폼 네이티브 UI 솔루션이 마음에 들지 않는다고 했다.
앱이 플랫폼마다 다르게 보이므로 Flutter나 React Native처럼 하나의
디자인이 어디서나 같게 렌더링되는 쪽을 선호한다는 것이다.[^gavinray]
사이트는 네이티브 위젯을 장점으로 내세우지만 같은
특성이 단일 디자인 시스템을 원하는 팀에게는 단점이 된다는 점을 다루지 않는다.

## 인사이트

### 크로스 플랫폼의 축이 렌더링 방식에서 언어로 옮겨 간다

Flutter와 React Native는 UI를 자기 방식으로 그려 모양을 통일하고
언어를 Dart와 JavaScript로 바꾼다.
SwiftCrossUI는 Swift 개발자가 이미 아는
선언형 구조를 유지하면서 대상 플랫폼만 넓힌다.
mdasen은 같은 길을 가는 Skip과 무엇이 다른지 물었고, 이 프레임워크가
데스크톱(Mac, Windows, Linux)도 겨냥한다는 점을 차이로 짚었다.[^mdasen]
경쟁은 어떤 렌더링 방식이 낫냐가 아니라 어느 언어 생태계에 기대느냐로 나뉜다.

### 앱 스토어 배포 방식이 프레임워크 선택에 영향을 준다

daft_pink는 앱 스토어 심사 없이 무선으로 업데이트를 내보내려고
Expo나 Tauri처럼 JavaScript나 WASM 코드베이스를 쓰고 싶다고 했다.
이는 프레임워크 자체가 아니라 앱 스토어 심사 방식
때문이라고도 덧붙였다.[^daft_pink]
네이티브 컴파일 방식은 업데이트마다 심사를 거쳐야 한다는 구조적 제약이 있어,
배포 속도가 중요한 팀에게는 선택의 기준이 달라진다.

### 지원 범위의 투명성이 도입 비용을 정한다

네이티브 추상화가 얼마나 믿을 만한지는 무엇이 안 되는지를 아는 데서 시작한다.
백엔드별 지원 기능표와 SwiftUI API 대응표가 있으면
도입 전에 비용을 계산할 수 있다.
어린 프로젝트일수록 이런 표가 성장 속도를 따라가기 어렵지만,
반대로 이 표가 없으면 도입 판단이 시도해 보는 것에 의존하게 된다.

---

[^airstrafer]: <https://news.ycombinator.com/item?id=50825369>

[^dofm]: <https://news.ycombinator.com/item?id=50825406>

[^psygn89]: <https://news.ycombinator.com/item?id=50826197>

[^hbn]: <https://news.ycombinator.com/item?id=50827056>

[^gavinray]: <https://news.ycombinator.com/item?id=50827532>

[^mdasen]: <https://news.ycombinator.com/item?id=50825782>

[^daft_pink]: <https://news.ycombinator.com/item?id=50828325>
