# macOS Privacy & Security 설정의 불일치

원문: [Why you can’t trust Privacy & Security – The Eclectic Light Company](https://eclecticlight.co/2026/04/10/why-you-cant-trust-privacy-security/)

HN 토론: <https://news.ycombinator.com/item?id=47719602> (512점, 170개 댓글)

GN 토론: <https://news.hada.io/topic?id=28405>

## 요약

hoakley는 2026년 4월 10일 글에서 Privacy & Security 설정이
보여 주는 내용이 오해를 부를 수 있다고 시연한다.
설정에는 앱이 보호된 폴더에 접근할 수 없다고
표시되는데, 앱은 실제로 접근할 수 있다는 것이다.
시연에는 저자가 이 목적으로 만든 작은 앱 Insent를 쓴다.
macOS Tahoe 26.4에서 시연했으며, Insent가 지원하는
macOS 13.5 이후 버전에서도 비슷하리라고 추측한다.

Insent의 여섯 개 버튼 중 두 개만 쓴다.
Open by consent는 Documents 폴더의 최상위에서
임의의 텍스트 파일을 골라 이름과 앞부분을 보여 준다.
사용자를 거치지 않고 접근하므로 macOS의
개인정보 보호 체계인 TCC가 사용자의 동의를 받도록 요구한다.
Open from folder는 Open and Save Panel을 열어 사용자가 폴더를 고르게 한다.
사용자가 보호된 폴더에 접근하겠다는 의도를
드러냈으므로 TCC는 동의 요구 없이 접근을 허용한다.

### 시연 순서

시연은 여덟 단계다.

1. Open by consent를 누르고 접근 동의 프롬프트에 동의한다.
2. Files & Folders에서 Insent의 Documents 접근을 확인한다.
3. Open by consent를 다시 눌러 동의 없이 접근되는 것을 확인하고 종료한다.
4. Files & Folders에서 Insent의 Documents 토글을 끈다.
5. Open by consent가 오류 문구를 표시하며 실패한다.
6. Open from folder로 Documents 폴더를 고르면 정상 동작한다.
7. Open by consent를 누르면 이제 다시 동작한다.
8. Files & Folders에는 Documents 접근이 여전히 꺼진 것으로 표시된다.

5단계의 오류 문구는 `[Couldn't get contents of Documents folder]`다.
저자는 이 시점부터 설정에 무엇이 표시되든 앱이
Documents에 대한 전체 접근을 유지한다고 쓴다.

저자에 따르면 Insent가 Documents에 접근하지 못하게 하는 유일한 방법은
터미널에서 다음 명령을 실행하고 Mac을 재시작하는 것이다.

```bash
tccutil reset All co.eclecticlight.Insent
```

이 동작은 보호 폴더 한 곳 단위로 일어난다.
Open from folder로 Desktop이나 Downloads를 고르더라도 Insent는 Documents의
목록을 얻지 못하고, Documents의 TCC 설정은 정상적으로 작동한다.

### 동작 원리

Insent는 샌드박스에서 실행되지 않는 일반 공증 앱이다.
시스템 무결성 보호(SIP)가 켜져 있으면 TCC가 보호하는 위치를
열거하거나 접근하는 동작 등 일부 작업이 샌드박스된다.
Open by consent를 누르면 sandboxd가 Documents 목록을 얻는
File Manager 호출을 가로채 TCC에 승인을 요청한다.
TCC에 Full Disk Access도, Documents에 대한 개별 접근도 없으면
사용자에게 동의를 묻고, 동의가 전달되면 Insent가 원래 요청을 이어서 처리한다.

설정에서 접근을 끄면 TCC가 Documents 접근을 거부하고
Insent는 목록을 얻지 못한다.
사용자 의도로 Open and Save Panel을 거쳐 Documents에 접근하면
sandboxd가 요청을 더는 가로채지 않으므로 TCC가 허용도 거부도 하지 않는다.
저자는 이를 두고, 사용자 의도에 의한 접근이 해당 보호 폴더에
대한 호출자의 샌드박스 제약을 없앤다고 설명한다.
샌드박스는 Privacy & Security 설정이 제어하지도 반영하지도 않으므로,
Files & Folders는 실제로 적용되지 않는 제한을 계속 보여 준다.

### 결론과 가능성 평가

Files & Folders의 접근 제한 표시는 실제 적용되는 제한을
정확하게 또는 믿을 만하게 반영하지 않는다고 저자는 결론짓는다.
앱이 보호 폴더 하나 이상에 무제한 접근하는데
목록에는 차단된 것으로 나오거나, 목록에 항목이 아예 없을 수도 있다.

대부분의 앱은 초기화 단계에서 보호 폴더 접근을 요청하므로
사용자 의도가 동의를 대신하는 순서는 드물다고 저자는 본다.
그러나 앱이 Documents에 접근하는 것 같은데 Files & Folders에
나타나지 않는다는 사용자 보고가 많아서 그런 순서가 실제로 일어난다고 추정한다.
악용하려면 신중한 순서와 사용자가 Open and Save Panel에서
해당 폴더를 고르는 행동이 필요해 눈에 띈다고도 적는다.
가장 우려하는 점은 접근이 영구적으로 보인다는 것이다.
초기화에는 터미널 명령과 재시작이 필요하고, 사용자가 통제권을
내놓게 하려는 의도였다고는 믿기 어렵지만 그렇게 될 수 있다고 쓴다.

## 분석

### 허가 경로가 둘이고 설정 화면은 한쪽만 보여 준다

HN의 ezfe는 macOS에 서로 다른 두 메커니즘이 있다고 정리했다.
하나는 Desktop이나 Documents 같은 곳에 대한 일반 접근을 통제하고,
다른 하나는 열기 대화상자를 통한 접근을 부여한다.
열기 대화상자는 특정 위치에 대한 동의이므로 언제나 앞선다는 설명이다.[^ezfe]
swiftcoder는 사용자가 한 메커니즘으로 접근을 끄고 다른 메커니즘으로 다시
부여했는데 앞의 메커니즘의 설정 화면이 이를 반영하지 않는 상황이라고 요약했다.
여기에는 권한 상승이 없고, 두 번째 경우를 감사하거나 취소할 방법이
보이지 않는 설정 화면이 문제라는 것이다.[^swiftcoder]

lloeki는 비직관적인 지점을 셋으로 나눴다.
파일 선택기가 권한을 부여하는 수단이라는 점, 그 권한이 선택기를 연 동작의
범위를 넘어 남는다는 점, 그 권한이 첫 번째 메커니즘의 판단에 영향을
줘서 “아니오”가 과거의 다른 동작에 따라 “경우에 따라”가 된다는 점이다.[^lloeki]
wtallis는 설정에서 접근을 끄는 단계는 기대대로 동작하고, 그 뒤 암묵적 부여가
설정에 반영되지 않은 채 조용히 남는 것이 문제라고 짚었다.[^wtallis]

### 샌드박스가 가로채는지 여부가 갈림길이다

저자가 제시한 로그는 갈림길이 sandboxd의 개입 여부임을 보여 준다.
요청이 가로채이면 TCC가 승인하거나 거부하고,
가로채이지 않으면 TCC는 관여하지 않는다.
이 설명에서 보면 설정 화면이 TCC의 상태를 정확히 표시하는 것과 앱이
실제로 접근할 수 있는 것은 서로 다른 일이다.

jjtech는 이것이 “Mac의 샌드박스 시스템”이
아니라 TCC라는 구분이 중요하다고 짚었다.
제대로 App Sandbox를 켠 앱은 Documents에 대한 직접 접근 프롬프트를
띄울 수조차 없고, 파일 선택기를 쓸 때마다 sandbox extension을 받으며
그것은 앱을 다시 시작할 때까지만 유지된다고 설명했다.[^jjtech]
저자가 다룬 것은 샌드박스를 쓰지 않는 앱의 경로이고,
샌드박스 앱은 규칙이 다르다.

macOS 개발자 lapcat는 다른 메커니즘을 제시했다.
Documents 폴더에 `com.apple.macl` 확장 속성이 붙고
SIP 때문에 지울 수 없다는 것이다.[^lapcat-macl]
그는 샌드박스 앱에서 열기 패널은 임시 접근만 주고
보안 범위 북마크(security-scoped bookmark)를
만들어야 접근이 실행 간에 이어진다고도 설명했다.
샌드박스를 쓰지 않는 앱에서는 TCC가 제한하는 폴더에서만 영구 접근이 자동으로
부여되므로 이것이 정상적인 동작이라고 보기 어렵다고 말했다.[^lapcat-sandbox]

### 영구 접근은 의도된 기능이기도 하다

kccqzy는 보안 범위 북마크 때문에 사용자는
macOS의 모든 파일 접근 동의를 영구적인 것으로 보아야 한다고 정리했다.
북마크를 만들었는지 보여 주는 화면도 없다고 지적했다.[^kccqzy-persist]
msephton은 북마크가 앱에 저장되면 프롬프트를 건너뛰고
`tccutil` 초기화 전까지 계속 유효하다고 설명했다.[^msephton]
what은 iOS에서도 폴더를 고르면 앱이 폴더 트리 전체에 읽기와 쓰기를 할 수 있고,
북마크를 만들어 영구적으로 쓸 수 있으며, 노트 앱이 동기화 폴더에 쓰는
것처럼 영구 접근이 필요한 정당한 이유가 있다고 했다.[^what]
zarzavat은 영구 접근을 저장할 방법이 없으면
매일 백업을 쓰는 비밀번호 관리자나 점 파일에 설정을 두는
GUI 앱이 열기 패널을 계속 띄워야 한다고 예를 들었다.[^zarzavat]
따라서 영구성은 결함이라기보다 설계이고, 문제는 영구성이 보이지 않는다는 점이다.

## 비평

### 메커니즘이 설명되지 않은 채 보고서에 가깝게 쓰였다

HN의 relaxing은 글을 끝까지 읽어도 취소된 권한이
어떤 메커니즘으로 남는지 알 수 없다고 적었다.[^relaxing]
kccqzy는 저자가 보안 범위 북마크를 가리키는 것 같지만 글이 무엇을
논하는지 이해하기 어렵고, 분석 없는 버그 보고서처럼 읽힌다고 썼다.
Insent가 `startAccessingSecurityScopedResource` 같은 호출을
하는지 코드 조각으로 보여 줄 수 있었다는 것이다.[^kccqzy-bad]
저자는 sandboxd 로그로 개입 여부를 보였지만,
개입이 사라진 뒤 권한이 어디에 기록되는지는 설명하지 않는다.

lapcat가 제시한 `com.apple.macl` 확장 속성은 저자의 설명에 없는 부분이다.
그는 저자가 제시한 `tccutil reset All` 명령과 재시작이 자기 환경에서는
통하지 않았고, SIP를 끄고 확장 속성을 지우는 것 말고는
접근을 없앨 방법이 없었다고 보고했다.[^lapcat-reset]
저자가 제시한 유일한 해제 방법이 모든 환경에서 통하는지는 글의 범위 밖이다.
저자는 macOS 13.5 이후에서도 비슷할 것이라고만 적었고,
다른 버전에서의 시연은 제시하지 않았다.

### 취약점인지 사용자 인터페이스 결함인지 구분하지 않는다

글은 이 현상을 “마술 시연”으로 소개하고
악용의 어려움을 인정하면서도, 분류는 독자에게 맡긴다.
HN에서는 이 분류가 갈렸다.
throwaway290는 저자가 사실상 제로데이를 찾아 공개한 것이라며
먼저 Apple에 알렸어야 한다고 했다.[^throwaway290]
post-it은 직관에 반하는 보안 기능일 뿐 취약점은 아니고
UX 결함이라고 답했다.[^post-it]
ethanrutherford는 이 현상을 이용하려면 이미 앱에 최초로 권한을
준 상태여야 하므로 새로운 공격 경로가 아니라고 설명했다.[^ethanrutherford]
concinds는 이런 문제를 보안 UI 버그로 분류하며
Chromium이었다면 CVE가 붙었을 것이라고 했다.[^concinds]

글은 Apple에 보고했는지도 밝히지 않는다.
이 사실이 분류 논쟁의 한 축이므로 빠진 정보가 읽는 방식에 영향을 준다.

### 예상된 동작을 의외의 일로 제시했다는 반론이 있다

HN의 Angostura는 폴더에 접근 권한을 주면 그 안의 파일에
접근하는 것은 당연하지 않느냐고 물었다.[^Angostura]
layer8은 글의 8번과 9번 단계, 그리고 결론 문단을 인용해 설정에서
꺼둔 뒤에도 접근이 남는다는 것이 핵심이라고 답했다.[^layer8]
mh8h는 Open and Save Panel에서 사용자가 폴더를 고른 것이므로 합리적인 절충이며,
개인정보 설정은 사용자 상호작용이 없는 접근에만 적용된다고 설명했다.[^mh8h]
xvector는 이 글이 권한 체계를 오해했다고 보았고,[^xvector] glitchc는 설정 패널과
열기 패널이 같은 정보를 보지 않는다는 점 자체가 버그라고 반박했다.[^glitchc]

두 견해 사이에서 글의 제목 “can't trust”는 범위가 넓다.
저자의 결론은 Files & Folders에 한정되고,
보호 폴더 한 곳 단위로 일어난다는 점을 시연에서 직접 보인다.
설정 화면 전체를 신뢰할 수 없다는 뜻으로 읽으면 근거보다 넓다.

### 영향 평가의 근거가 정성적이다

저자는 앱이 Documents에 접근하는 것 같은데 목록에
없다는 사용자 보고가 많다고 쓴다.
보고의 수와 출처, 앱의 종류는 제시되지 않는다.
이 보고를 순서가 실제로 일어난다는 증거로 쓰는데, 그 증거는 설명된 메커니즘 말고
다른 이유(예를 들어 Full Disk Access)에서도 나올 수 있다.
HN의 concinds도 Full Disk Access가 꺼진 앱들이 Files & Folders에서 회색
“Full Disk Access”로 표시되는 별개의 혼란을 겪었다고 보고했다.[^concinds-fda]

## 인사이트

### 권한 화면이 부여된 허가의 목록이 아니라 한 경로의 기록이다

사용자는 Files & Folders를 앱이 접근할 수 있는 곳의 목록으로 읽는다.
화면이 실제로 보여 주는 것은 TCC를 거쳐 기록된 동의뿐이다.
두 가지가 다르다는 점이 시연이 성립하는 이유다.

wlesieutre는 iOS의 제한된 사진 접근과 비교했다.
iOS에서는 접근을 허용하고, 어느 사진을 허용했는지 알아보고,
허용을 취소하는 세 가지를 쉽게 할 수 있지만
macOS는 폴더 단위 접근에서 뒤의 두 가지를 못 한다는 것이다.[^wlesieutre]
tpmoney도 iOS에서는 폴더를 골라도 허용한 사진 외의
내용은 읽을 수 없다는 점에서 사용자의 기대가 다르다고 했다.[^tpmoney]
dmdeller는 UI를 더하면 사용자가 길을 찾기 어려워지고
새 버그도 생기므로 해법이 쉽지 않다고 인정하면서도,
4조 달러에 가까운 회사에는 더 나은 것을 기대할 만하다고 했다.[^dmdeller]
grvbck는 Files & Folders가 Full Disk Access 등을 요청한 앱의 목록일 뿐이라고
설명하며 이 화면의 의미가 혼란스럽다고 했다.[^grvbck]

그 결과 사용자는 안전한 초기화 수단을 터미널에서 찾게 된다.
감사 수단이 없는 시스템에서는 점검이 아니라 일괄 초기화가 유일한 대응이 된다.

### 덧붙여 만든 권한 체계에서는 각 부분이 맞아도 합성이 어긋난다

dadoum은 이런 위협 모델을 염두에 두지 않고 만들어진 생태계 위에
덧붙인 권한 체계로서는 받아들일 만한 흠이라고 했다.[^dadoum]
ezfe도 두 시스템이 각자 올바르게 동작하지만 한쪽에만 UI가 있다고 했다.[^ezfe]
이 구도에서 결함은 어느 한 시스템이 아니라 둘의 합성에 있다.

이 패턴은 기존 앱과의 호환을 깨지 않으려고 보호를 단계적으로 추가할 때 반복된다.
동의 프롬프트(TCC), 샌드박스 확장, 사용자 의도
경로가 각각 합리적으로 추가되었지만 서로의 상태를 비추지 않는다.
이런 구조에서는 새 보호를 추가할 때마다 이미 있는
UI와의 정합성을 따로 검증해야 한다.

### 핵심 변수는 영구성이 아니라 가시성이다

HN에서는 허가를 얼마나 오래 유지해야 하는지가 쟁점이었다.
ted_dunning은 임시 접근은 임시여야 하며
시간이나 단일 접근으로 제한할 수 있지 않느냐고 물었다.[^ted_dunning]
jeremyjh는 앱이 영구 접근이 필요하면 한 번 묻고 그 허가를
시스템 설정에 기록해 취소할 수 있게 하면 된다고 답했다.[^jeremyjh]
wlesieutre는 Apple이 24시간 뒤 만료로 결론짓지 않기를 바란다고 했다.
이미 프롬프트가 충분히 많다는 이유다.[^wlesieutre-expire]

앞선 영구 접근의 정당한 용도(동기화, 백업,
설정 파일)와 함께 보면 만료를 짧게 하는 쪽은 프롬프트를 늘린다.
반면 허가를 기록하고 보여 주고 취소하게 하는 쪽은 프롬프트를 늘리지 않으면서
저자가 우려한 영구성의 불투명함을 해결한다.
사용자가 통제하려는 것은 허가가 끝나는 때가 아니라,
어떤 앱에 어떤 허가가 남아 있는지 아는 일이다.

---

[^ezfe]: <https://news.ycombinator.com/item?id=47724051>

[^swiftcoder]: <https://news.ycombinator.com/item?id=47720493>

[^lloeki]: <https://news.ycombinator.com/item?id=47720839>

[^wtallis]: <https://news.ycombinator.com/item?id=47720528>

[^jjtech]: <https://news.ycombinator.com/item?id=47720784>

[^lapcat-macl]: <https://news.ycombinator.com/item?id=47721576>

[^lapcat-sandbox]: <https://news.ycombinator.com/item?id=47722636>

[^lapcat-reset]: <https://news.ycombinator.com/item?id=47724702>

[^kccqzy-persist]: <https://news.ycombinator.com/item?id=47722929>

[^msephton]: <https://news.ycombinator.com/item?id=47726473>

[^what]: <https://news.ycombinator.com/item?id=47724747>

[^zarzavat]: <https://news.ycombinator.com/item?id=47727283>

[^relaxing]: <https://news.ycombinator.com/item?id=47720506>

[^kccqzy-bad]: <https://news.ycombinator.com/item?id=47722084>

[^throwaway290]: <https://news.ycombinator.com/item?id=47720088>

[^post-it]: <https://news.ycombinator.com/item?id=47720162>

[^ethanrutherford]: <https://news.ycombinator.com/item?id=47720648>

[^concinds]: <https://news.ycombinator.com/item?id=47721724>

[^Angostura]: <https://news.ycombinator.com/item?id=47720201>

[^layer8]: <https://news.ycombinator.com/item?id=47720300>

[^mh8h]: <https://news.ycombinator.com/item?id=47720777>

[^xvector]: <https://news.ycombinator.com/item?id=47721347>

[^glitchc]: <https://news.ycombinator.com/item?id=47721393>

[^concinds-fda]: <https://news.ycombinator.com/item?id=47720981>

[^wlesieutre]: <https://news.ycombinator.com/item?id=47721564>

[^tpmoney]: <https://news.ycombinator.com/item?id=47720817>

[^dmdeller]: <https://news.ycombinator.com/item?id=47721444>

[^grvbck]: <https://news.ycombinator.com/item?id=47721708>

[^dadoum]: <https://news.ycombinator.com/item?id=47720307>

[^ted_dunning]: <https://news.ycombinator.com/item?id=47722903>

[^jeremyjh]: <https://news.ycombinator.com/item?id=47723621>

[^wlesieutre-expire]: <https://news.ycombinator.com/item?id=47721884>
