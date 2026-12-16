# Microsoft의 WinUI 홍보 영상

원문: [Microsoft says “Windows runs on WinUI” and shows off Apple’s native apps, but its own Outlook, Teams and Weather apps are still web-based](https://www.windowslatest.com/2026/12/14/microsoft-says-windows-runs-on-winui-and-shows-off-apples-native-apps-but-its-own-outlook-teams-and-weather-apps-are-still-web-based/)

HN 토론: <https://news.ycombinator.com/item?id=50891433> (131점, 80개 댓글)

GN 토론: <https://news.hada.io/topic?id=39039>

## 요약

Windows Latest의 Abhijith M B는 Microsoft Windows 개발자 팀이
올린 92초짜리 홍보 영상 「Modern Apps Are Built with WinUI」를 비판한다.
영상의 첫 문구는 “Windows runs on WinUI”이지만, 정작 영상에
나오는 주인공은 Apple Music, Apple TV, iCloud for Windows이다.
Microsoft 자체 앱은 Paint, Photos, Notepad, 새 Windows 검색만 나온다.
그 밖에는 Samsung, Speechify, The Browser Company의 Dia 같은 협력사 앱이 채운다.

저자는 Microsoft의 핵심 앱 상당수가 아직 WebView2 기반 웹 앱이라고 지적한다.
저자가 든 사례는 다음과 같다.

- 새 Outlook은 문서상 Outlook on the web을 WebView2에 담은 구조이며,
  저자의 측정으로 유휴 상태에서 490MB에서 636MB의 메모리를 썼다.
  Outlook Classic은 117MB에서 148MB였다.
- Teams는 WebView2를 호스트로 쓰고 화면은 React로 만든 구조이며,
  저자의 환경에서 보통 1GB 안팎의 메모리를 쓴다.
- Weather 앱은 사실상 MSN Weather를 WebView2로 띄우는 앱이고,
  8월의 측정으로 1.2GB 넘게 썼다.
  저자의 Mac 날씨 앱은 246.7MB였고 광고도 없다고 한다.
- Clipchamp는 지원 문서가 브라우저 버전과 같은 웹 기술을 쓴다고 밝힌 웹 앱이다.
- Copilot은 지난해 WinUI 앱이었으나 4월에 Edge를
  번들한 버전으로 바뀌었고, 저자의 테스트에서 최대 1GB를 썼다.

새 Photos 앱은 WinUI이지만 OneDrive 부분은 WebView2라고 한다.
Windows 개발자 FAQ가 WinUI와 Windows App SDK로 만든 사례로
Apple Music, Apple TV, Apple Devices를 들면서
Microsoft 앱은 파일 탐색기와 Photos만 든다는 점도 짚는다.

저자는 Microsoft가 개발자에게 네이티브 앱을 권하면서
자사 앱은 따르지 않는다고 본다.
다만 개선 사례도 인정한다.
실행(Run) 대화상자가 WinUI로 다시 만들어져 26H2와 25H2에 들어왔고,
새 검색과 PowerToys의 Color Picker, Text Extractor도 WinUI로 옮겨 갔다.
Microsoft 파트너 아키텍트 Rudy Huyn이 3월에
100% 네이티브 Windows 11 앱을 만드는 새 팀을 언급했다는 내용도 있다.
글은 Windows 11이 5년이 지났는데도 WinUI,
Win32, 웹 페이지가 클릭하는 위치에 따라 섞여 나온다고 맺는다.

## 분석

### 영상이 내세우는 주장과 보여 주는 앱의 간극

글의 중심 근거는 영상의 구성이다.
영상의 첫 문구가 Windows 전체를 WinUI로 말하는데,
등장하는 앱은 일부 Microsoft 기본 앱과 협력사 앱이다.
저자가 보기에 영상 속 협력사 앱 가운데 가장 눈에
띄는 것이 경쟁사 Apple의 앱이다.
Apple Music은 “Native Fluent Design, built for Windows”,
Apple TV는 “Fast launch. Smooth performance.”라는 문구와 함께 나온다.

저자는 Ignite에서 Microsoft가 Apple을 WinUI 파트너로 소개하며
WinUI를 “the platform path forward”라고 부른 사실도 함께 든다.
영상이 같은 행사에서도 상영되었다는 점에서, 이는 한 번의
영상이 아니라 일관된 홍보 방향이라는 것이 저자의 해석이다.

### 웹 기반의 대가를 메모리 수치로 보인다

저자는 Outlook, Teams, Weather, Copilot의 메모리 사용량을 수치로 든다.
이 수치는 모두 저자와 매체의 측정이며,
측정 환경과 방법은 글에 자세히 나오지 않는다.
따라서 WebView2 앱이 네이티브 앱보다 무겁다는 방향은 참고할 수 있으나,
정확한 배수는 같은 조건에서 다시 재야 확인된다.
Weather 앱의 Mac 비교는 운영체제와 앱 기능이
달라 엄밀한 비교가 아니라는 한계도 있다.

### 하이브리드 웹 앱을 택하는 이유는 글에서도 인정한다

저자는 Microsoft FAQ가 하이브리드 웹 앱의 장점을 설명한다고 소개한다.
하나의 코드베이스로 Windows,
Mac, 웹을 모두 지원해 시간과 비용을 아낄 수 있다는 것이다.
Outlook 문서도 서비스에서 내려주는 업데이트로
기능과 수정이 빨리 나간다고 말한다.
저자는 작은 스타트업에는 이 논리가 맞지만 Windows를 만들고
WinUI를 소유한 Microsoft에는 해당하지 않는다고 본다.

## 비평

### 영상의 목적을 어디까지 읽을 것인가

저자 스스로 영상의 목적을 이해한다고
쓰지만, 글의 논지는 영상이 자사 앱 현황과 맞지 않는다는 데 있다.
영상이 개발자에게 WinUI의 가능성을 보여 주는 홍보물이라면,
외부 개발자가 만든 좋은 사례를 앞세우는 것은 자연스러운 선택일 수 있다.
이 해석에서는 협력사 앱의 비중이 높은 것이
모순이 아니라 생태계 증거의 제시가 된다.
다만 이 경우에도 영상의 첫 문구가 “Windows runs on WinUI”라는
포괄적 주장인 점은 저자의 비판이 여전히 성립하는 부분이다.

HN에서는 이 영상이 사내 개발자에게 주는 격려일지 모른다는 해석도 나왔다.[^ivell]
영상의 목적이 외부 개발자 설득인지 내부 독려인지는 글과 스레드로는 알 수 없다.

### 비교의 공정성

글은 Microsoft의 웹 기반 앱을 Apple의
네이티브 앱과 대비하지만, 앱마다 전제가 다르다.
Apple Music과 Apple TV는 Windows에서 비교적 최근에 다시 만들어진 앱이고,
Outlook과 Teams는 웹, Mac, 모바일을 함께 지원하는 대형 서비스이다.
HN의 SloopJon은 Microsoft가 자사 앱을 macOS에도 내야 해서
WinUI를 쓰기 어려운 것인지 물었다.[^sloopjon]
이에 armadsen은 Apple 앱도 macOS에서 함께 돌아간다고 짚었고,[^armadsen]
WorldMaker는 Apple은 크로스 플랫폼 Swift UI를 자사 앱에서 직접 쓰지만,
Microsoft는 React Native, MAUI, Rust UI 등에 소극적으로
투자할 뿐 일관되게 쓰지 않는다고 설명했다.[^worldmaker]
이 설명은 글의 지적을 보완하는 한편 문제를 WinUI 자체가
아니라 Microsoft의 크로스 플랫폼 전략으로 옮긴다.

### WinUI 자체에 대한 신뢰 문제

글은 WinUI를 사랑한다고 반복하지만 HN의 반응은 달랐다.
pjmlp는 WinUI 3.0이 Project Reunion 발표 이후 6년째 도구와 버그 문제를 겪고
있으며, 팀이 정리해고로 자주 바뀌었다고 썼다.[^pjmlp]
yodon은 C#의 팬이지만 Microsoft의 UI 기술은
버려진 이력이 많아 새 기술에 투자하지 말라고 했다.[^yodon]
LoganDark는 XAML로 캐럿 렌더링까지 정의하는 구조를 보고 접었다고
했고,[^logandark] flatline은 XAML이 20년 전 WPF 시절부터 업계가
그래픽 스택을 현대화하려던 흐름의 일부였다고 답했다.[^flatline]
이 논쟁은 “Microsoft가 자사 앱에 WinUI를 쓰지 않는다”는
사실이 개발자 신뢰와 연결되어 있음을 보여 준다.
외부 개발자가 WinUI를 택하려면 Microsoft가 그것을 계속 지원하리라는
신호가 필요하고, 자사 핵심 앱의 선택이 그 신호의 하나가 된다.

### 원인 추정의 한계

글은 Microsoft를 게으르고 뻔뻔하다고 평하며 원인을 인물과 태도로 돌린다.
HN에는 다른 설명이 있었다.
copx는 Nadella가 Microsoft를 클라이언트 소프트웨어 회사에서
클라우드 SaaS 회사로 바꾸었으므로 네이티브 앱에 관심이 없다고 보았다.[^copx]
stackghost는 제품 그룹의 조직 구조와 엔지니어 보상 문화가
평범함을 낳았다고 추정했다.[^stackghost]
lenkite는 Windows 11 설정, 검색, 시작 메뉴 일부가
React Native 기반이라고 주장했다.[^lenkite]
이 중 어느 것도 글이나 스레드에서 근거가 제시되지 않은 추정이고,
모두 내부 의사결정을 알 수 없다는 한계가 있다.

## 인사이트

### 자사 제품을 쓰는 방식이 플랫폼에 대한 가장 강한 신호이다

플랫폼 소유자가 개발자에게 어떤 기술을 권하면서 자기 핵심 제품은 다른 기술로
만들면, 개발자는 문서보다 제품의 선택을 신호로 읽는다.
HN에서 WinUI의 장기 지원을 의심하는 의견이
많았던 것도 이 때문으로 보인다.[^yodon]
플랫폼을 홍보하려면 가장 눈에 띄는 자사 앱 한두 개를
그 플랫폼으로 옮기는 것이 영상보다 강한 메시지가 된다.
이 판단이 틀렸다는 신호는, Outlook이나 Teams가 WinUI로
옮기지 않았는데도 외부 개발자의 WinUI 채택이 늘어나는 경우이다.

### 웹 앱 선택의 비용은 사용자의 메모리와 시간으로 나타난다

한 코드베이스로 여러 플랫폼을 지원하는 이점은 개발자에게 돌아오고,
메모리 사용량 증가는 사용자에게 돌아간다.
저자의 수치가 정확한지와 별개로,
이 비용을 누가 부담하는지의 구조가 글의 불만의 뿌리이다.
앱을 웹으로 만들 때는 개발 비용 절감과 사용자 자원 소비를 함께 따져,
유휴 메모리 같은 지표를 출시 기준에 넣어 둘 수 있다.

### 크로스 플랫폼 전략이 흔들리면 네이티브 투자가 어려워진다

WorldMaker가 짚은 대로 Apple은 Swift UI를
크로스 플랫폼으로 자사 앱에서 직접 쓴다.[^worldmaker]
반면 Microsoft는 여러 후보 기술을 병행하되 어느 것도
자사 핵심 앱의 기반으로 삼지 않았다는 평가가 나온다.
네이티브 앱을 만들 이유와 크로스 플랫폼으로 갈 이유가 충돌할 때,
한쪽을 정해 자사 앱에서 시험하는 것이 외부에 보내는 가장 분명한 메시지가 된다.

---

[^ivell]: <https://news.ycombinator.com/item?id=50893657>

[^sloopjon]: <https://news.ycombinator.com/item?id=50892979>

[^armadsen]: <https://news.ycombinator.com/item?id=50893059>

[^worldmaker]: <https://news.ycombinator.com/item?id=50896467>

[^pjmlp]: <https://news.ycombinator.com/item?id=50893872>

[^yodon]: <https://news.ycombinator.com/item?id=50894848>

[^logandark]: <https://news.ycombinator.com/item?id=50892874>

[^flatline]: <https://news.ycombinator.com/item?id=50893500>

[^copx]: <https://news.ycombinator.com/item?id=50894311>

[^stackghost]: <https://news.ycombinator.com/item?id=50893198>

[^lenkite]: <https://news.ycombinator.com/item?id=50904425>
