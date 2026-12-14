# Web Install API

원문: [Making the web a better place to discover and install apps](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/)

HN 토론: <https://news.ycombinator.com/item?id=50871407> (320점, 194개 댓글)

## 요약

Microsoft Edge 팀의 Lia Hiscock, Kristin Lee,
Patrick Brosset이 2026년 12월 10일 Edge 개발자 블로그에 올린 글이다.
Chromium 오픈소스 커뮤니티와 함께 만든 Web Install API를
Edge와 다른 Chromium 기반 브라우저에서 오늘부터 쓸 수 있다고 알린다.
웹 앱을 설치하기 쉽게 만들고, 개발자가 설치 버튼을
내놓을 시점과 자리를 정할 수 있게 한다는 취지다.

### 풀려는 문제

사용자는 브라우저에서 업무, 창작, 소통, 오락용 앱을 많이 쓰면서도
일부를 독립 앱처럼 설치할 수 있다는 사실을 모르는 경우가 많다.
설치 아이콘이 있거나 사이트가 안내를 하기도 하지만 항상 눈에 띄지 않고,
개발자도 자기 앱의 설치를 언제 어떻게 제안할지 제어하기 어려웠다고 글은 말한다.

### 두 가지 사용 방식

웹 앱은 자기 인터페이스 안에 설치 버튼을 둘 수 있고,
버튼을 누르면 브라우저가 친숙하고 신뢰할 수 있는 설치 경험을 맡는다.
스토어 사이트가 다른 웹 앱의 설치를 시작할 수도 있어서, 큐레이션된
카탈로그에서 앱을 찾아 그 자리에서 설치하는 앱 스토어식 경험이 열린다.
설치된 웹 앱은 시작 메뉴와 작업 표시줄에 자기 아이콘과 별도 창을 갖지만,
뒤에서는 Edge가 실행하며 웹 플랫폼의 개인정보와 보안 이점,
조직 정책을 그대로 적용받는다.
글은 임의의 웹사이트가 앱을 조용히 설치할 수는 없으며
Edge가 설치 흐름을 통제한다고 강조한다.

| 방식                  | 설명                                                                                                                                                           | 사용자 권한      |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| `<install>` 요소      | 브라우저가 외관을 맡는 설치 버튼을 HTML에 넣는다. `manifest` 속성으로 다른 출처의 앱을 가리킬 수 있고, 지원하지 않는 브라우저를 위한 대체 내용을 넣을 수 있다. | 권한 요청 없음   |
| `navigator.install()` | HTML, CSS, JavaScript로 설치 UI를 직접 만든다. 다른 앱은 매니페스트 URL과 선택적으로 매니페스트 ID를 넘긴다.                                                   | 사용자 권한 필요 |

`navigator.install()`은 오류 이름으로 `DataError`(잘못된 설치 데이터)와
`AbortError`(사용자 취소 또는 브라우저 거부)를 돌려준다.
글은 GitHub Copilot CLI 같은 AI 코딩 도우미를 쓰는
개발자를 위해 Google과 함께 개발 중인 AI 코딩 스킬 묶음
Modern Web Guidance에 웹 앱 설치 안내가 들어 있다고 소개한다.

### 지원 범위와 관리

Edge와 Chrome 158 이상(그리고 같은 버전의 Chromium 기반 브라우저)에서 Windows,
macOS, Linux, ChromeOS에 기본으로 켜져 있다.
조직이 Edge를 관리한다면 기존 웹 앱 정책이 그대로 적용되며,
`WebAppInstallByUserEnabled` 정책으로 사용자가 시작하는 설치를 전면 끌 수 있다.

## 분석

### 설치의 주도권이 브라우저에서 사이트로 일부 옮겨 간다

지금까지 설치 제안은 브라우저가 정한 아이콘과 시점에 의존했다.
새 API는 사이트가 자기 화면에서 설치 버튼을 두게 하되 설치 대화는 브라우저가
맡게 해, 발견 가능성은 사이트에, 신뢰의 근거는 브라우저에 두는 분업을 택했다.
`<install>` 요소가 권한 요청 없이 동작하는 이유도
브라우저가 버튼의 외관을 통제하기 때문이다.

### 교차 출처 설치가 스토어를 열어 준다

다른 사이트의 매니페스트를 가리켜 설치를 시작하는
기능은 웹 앱 카탈로그를 웹 안에서 만들 수 있게 한다.
글은 이를 앱 스토어 경험을 열린 웹으로 가져오는 일이라고 표현한다.

## 비평

### 사이트가 설치를 권유하는 구조에 대한 우려가 크다

HN에서 codazoda는 PWA 개발자로서 개선은 반갑지만
사이트가 설치를 결정하게 하는 것은 사기에 쓰이기 좋다고 걱정한다.[^codazoda]
DimmieMan은 선의의 개발자에게는 유용하지만 사용자로서는 프롬프트 대부분이
참여도 끌어올리기나 사기일 것이며, 상거래 사이트가 최상의 경험을 위해 앱을
설치하라고 더 끈질기게 조를 것이라고 예상한다.[^dimmieman]
이에 p2detar는 사이트가 자기 UI에 `<install>` 버튼을
두는 것일 뿐 설치 팝업이 저절로 뜨지 않고,
사용자가 누른 뒤에야 브라우저가 대화를 띄운다고 이해한다.[^p2detar]
글이 강조하는 사용자 의도 중심 설계가 실제로 남용을 막을 수 있는지가 쟁점이다.

### Apple이 구현하지 않을 가능성이 있다

mtomweb은 WebKit이 표준 입장 이슈를 닫고 다른 이슈로 돌렸다고
전하며, 네이티브 앱 홍보는 허용하면서 PWA 설치 홍보를 막는
이유가 앱 스토어 수익이라고 주장하는 글을 인용한다.[^mtomweb]
이에 monocularvision은 Safari 사용자로서 PWA 설치를
권하는 API가 전혀 없는 것이 아주 반갑다며 그런 API가
있다면 웹이 어떻게 될지 상상된다고 한다.[^monocularvision]
mceachen은 caniuse와 WebKit의 입장 이슈를 함께 알린다.[^mceachen]
iOS 지원이 빠지면 개발자는 설치 흐름을 두 갈래로 유지해야 한다.

## 인사이트

### 네이티브 대 웹 논의가 AI 코딩 이후로 옮겨 간다

jitl은 AI가 네이티브 앱 작성을 웹 앱만큼 쉽게 만드는데
모든 것을 웹 앱으로 할 이유가 무엇이냐고 묻는다.[^jitl]
웹 앱의 이점이 개발 비용에서 배포와 개인정보로 옮겨 가는 가운데,
privacyishuman은 GrapheneOS를 쓰면 일부 은행 앱이 차단되고 네이티브 앱은
접근 권한이 많아 웹 앱이 더 사생활 친화적이라고 말한다.[^privacyishuman]

### 서명과 검증의 빈자리가 지적된다

reactordev는 웹사이트에 Let's Encrypt가 있듯이
검증된 커뮤니티 코드 서명 서비스가 있기를 바란다.[^reactordev]
설치 버튼이 신뢰를 요구하는 만큼,
설치되는 앱의 출처를 확인하는 체계가 다음 단계의 요구로 떠오른다.

---

[^codazoda]: <https://news.ycombinator.com/item?id=50872285>

[^dimmieman]: <https://news.ycombinator.com/item?id=50872769>

[^p2detar]: <https://news.ycombinator.com/item?id=50874381>

[^mtomweb]: <https://news.ycombinator.com/item?id=50873612>

[^monocularvision]: <https://news.ycombinator.com/item?id=50879116>

[^mceachen]: <https://news.ycombinator.com/item?id=50871756>

[^jitl]: <https://news.ycombinator.com/item?id=50873158>

[^privacyishuman]: <https://news.ycombinator.com/item?id=50871959>

[^reactordev]: <https://news.ycombinator.com/item?id=50872371>
