# Hotd0g: iOS 샌드박스 탈출 취약점

<https://github.com/lostfnm/hotd0g>

HN 토론: <https://news.ycombinator.com/item?id=50906571> (1818점, 934개 댓글)

GN 토론: <https://news.hada.io/topic?id=39062>

## 소개

Hotd0g는 iOS 15.0부터 27.3(RC)까지에 걸친 샌드박스
탈출(sandbox escape) 취약점을 설명하는 저장소이다.
별도의 프로젝트 사이트는 없고 저장소의 README가 설명의 전부이며,
저장소에는 개념 증명이 들어 있는 `poc` 디렉터리와 GPL-3.0 라이선스가 있다.
저장소는 2026년 12월 11일에 만들어졌다.
README는 글을 쓰는 시점에 이것이 0-day이고 수정되면 갱신하겠다고 밝힌다.

README에 따르면 이 취약점으로 `/private/var/mobile/Containers`,
`/private/var/mobile/Media`, `/private/var/mobile/Library` 세
경로와 그 아래 mobile 소유의 것을 읽고 쓸 수 있다.
키체인, TCC, 실시간 건강 데이터는 제외된다.
다른 앱의 컨테이너와 사진 라이브러리까지 닿는다는 뜻이다.

### 발견 경로

출발점은 단축어 앱이 만든 단축어의 실행과 동기화를 맡는 `siriactionsd`이다.
mobile 권한으로 돌지만 샌드박스 예외가 많고 XPC 인터페이스를 노출한다.

배경으로 README는 샌드박스 확장(sandbox extension)을 설명한다.
프로세스는 평소에 접근할 수 없는 특정 경로 하나에 접근하기 위한 확장을
만들어 쓸 수 있고, 그 확장을 얻는 방법의 하나가 북마크를 해석하는 것이다.
북마크는 레코드의 표이고, 그중 FileProvider 식별자는 provider, domain,
item으로 이루어지며 앞에 앱별 HMAC-SHA256 기반의 무결성 값(blob)이 붙는다.

첫 번째 결함은 `siriactionsd`의 `com.apple.siri.VoiceShortcuts.xpc` 서비스가
내보내는 약 70개 메서드 중 `resolveBookmarkData:completion:`에 있다.
이 메서드는 호출한 앱이 파일 북마크를 해석해도
되는지 정하는 `allowFileBookmarksAccess` 검사를 하지 않는다.
거의 같은 일을 하는 `resolveFilePath:workflowID:completion:`은 이 검사를
먼저 하고, 북마크도 호출자에게서 받지 않고 `WFDatabase`에서 workflowID로 찾는다.
README는 Apple이 검사를 넣는 것을 잊은 것 같다고 쓴다.
게다가 이 해석 경로는 blob을 실제로 확인하지 않아서,
진짜 blob을 둔 채 provider와 item만 바꿔도 해석된다.

두 번째 결함은 `PhotosFileProvider`의 경로 순회(path traversal)이다.
이 provider는 자기 트리 밖의 Containers와 Media로 나갈 수 있고,
한계는 자신의 샌드박스 허용 범위뿐이다.
provider를 이것으로 바꾸고 item을 조작하면 다른 앱의 컨테이너를 읽고 쓰게 된다.
`LocalStorage` provider에서도 inode를 지정하는 item으로 같은 일이 되며,
`fsgetpath`로 inode를 실제 경로로 바꿔 `/private/var/mobile/Library`까지 닿는다.
저자는 영향을 더 키울 수 있는지는 알아내지 못했다고 쓴다.

### 공개 경위

README 끝의 “Notes to Apple”이 공개한 이유를 설명한다.
저자는 2026년 7월 24일에 취약점을 보고했고 5개월이 지나도록 보고서가
움직이지 않았으며, 2026년 가을 수정 예정이라던 추정이 어느 날 사라졌다고 쓴다.
저자는 이 익스플로잇을 아무에게도 공유하지 않았지만 적어도 두 사람이 이미 가지고
있다고 하며, 포상금을 받고 정당한 길로 가고 싶었으나
먼저 공개되면 포상도 인정도 받지 못한다는 이유로 공개를 택했다고 말한다.

## 분석

### 접근 검사가 한 메서드에서 빠진 것이 시작이다

두 해석 메서드의 코드를 나란히 놓은 README의 비교가 이 글의 중심이다.
하나는 접근 권한을 검사하고 데이터베이스에서 북마크를 찾지만,
다른 하나는 호출자가 준 북마크를 그대로 해석한다.
같은 서비스 안에서 거의 같은 기능이 한쪽에만 검사를 갖고
있다는 점이 이것이 설계가 아니라 누락임을 보여 준다.
약 70개 메서드를 가진 인터페이스에서 검사가 빠진 하나를 찾는 일은,
저자가 시간과 토큰을 써서 탐색했다고 쓴 방식과 맞아떨어진다.

### 두 개의 결함이 만나 영향이 커진다

첫 결함만으로는 iCloud 컨테이너에 닿는 정도였다.
저자가 더 큰 영향을 원해 `PhotosFileProvider`의 경로
순회를 이어 붙이자 다른 앱의 실제 데이터에 닿았다.
북마크 해석이 호출자의 입력을 받고, blob 검증이 빠져 있고,
provider 쪽에 순회가 있다는 세 가지 약점이 한 사슬로 이어졌다.
어느 한 곳이 막혀 있었으면 결과가 달랐을 것이다.

### 공개 시점의 선택이 논의의 중심이 되었다

README의 기술 내용보다 HN 스레드의 대부분이 공개 방식과 Apple의 대응을 다뤘다.
저자는 보고 이후 후속 연락을 하지 않았다고 스레드에서 직접 밝혔다.[^lostfnm]
이 점이 논쟁을 갈랐는데, 비평에서 다룬다.

## 비평

### 후속 연락 없이 공개한 선택에 대한 이견

hmokiguess는 5개월 동안 후속 연락을 몇 번 했는지가 글에 없다는 점을 짚으며,
자신이라면 따라가 확인했을 것이라고 했다.[^hmokiguess]
ethanbezz는 보고할 책임은 느끼면서
후속 연락은 하지 않은 것이 일관되지 않는다고 썼다.[^ethanbezz]
boutell은 공개일을 미리 알리는 한 번의 통보만 있었어도
대중에게 덜 위험했을 것이라고 했다.[^boutell]
반대로 usefulcat은 책임의 대부분이 Apple에 있다고 보면서도, 공개를 Apple 탓으로
돌린 문장이 저자 자신의 주체성을 부정해 논지를 약하게 한다고 평했다.[^usefulcat]
jm4는 응답하지 않으면 공개하겠다는 최후통첩이
포상금과 엮이면 협박으로 보일 수 있다고 했다.[^jm4]

### “인정을 받지 못한다”는 전제의 반론

blueperry는 취약점 설명을 담은 파일의 SHA-256 해시를 먼저 공개하면, 다른 사람이
먼저 공개해도 자신이 먼저 가졌음을 증명할 수 있다고 했다.[^blueperry]
kortex는 한 걸음 더 나아가 해시 공개, 공개일 통보,
마지막 경고를 거친 뒤 실제 코드를 내는 단계를 제안했다.[^kortex]
이 반론에 swiftcoder는 이미 최소 두 사람이 익스플로잇을 가지고 있다고 저자가
말했으므로 공개가 위험을 눈에 띄게 늘리지는 않는다고 응수했다.[^swiftcoder]
저자의 주장 가운데 다른 사람이 가지고 있다는 부분은 근거가 글에 없다.

### 영향의 크기에 대한 평가가 갈린다

james_marks는 악성 앱을 설치하지 않아도 별도의 WebKit 취약점과 엮으면
광고를 보거나 문자를 받는 것만으로 발동할 수 있다고 우려했다.[^james_marks]
Svoka는 소스를 보면 서명된 컴파일 코드를 실행해야 하고 App Store가
허용하지 않는 비공개 API를 쓰므로 그렇게 단순하지 않다고 반박했다.[^svoka]
lapcat은 App Store 심사가 대개 짧은 시간에 이루어지고
기술적으로 정교하지 않아서 믿을 것은 앱 샌드박스뿐이므로
샌드박스가 깨지면 사용자가 위험해진다고 썼다.[^lapcat]
README의 영향 범위는 키체인과 TCC를 제외한 mobile 소유 파일이며,
원격에서 발동할 수 있는지는 글에 없다.

### 대응이 없던 이유에 대한 추정

AnonC는 Apple에 버그를 보고하면
블랙홀로 들어가는 경험을 오래 해 왔다고 했다.[^anonc]
Reason077은 AI가 만든 보고서가 포상 프로그램을 가득 채워 사람이
따라가기 어려워진 것이 이유일 수 있다고 했다.[^reason077]
저자가 보고서가 움직이지 않았다고 쓴 것은 겉으로 보이는 상태이고,
Apple 내부의 처리 상황은 글로 알 수 없다.

## 인사이트

### 공개 전에 제3자가 확인할 수 있는 흔적을 남긴다

취약점 보고를 따로 증명할 방법이 없으면
먼저 공개하는 것만이 인정을 확보하는 길처럼 보인다.
blueperry와 kortex가 제안한 해시 공개는 내용을 드러내지 않고
먼저 가졌음을 증명하는 방법이다.[^blueperry]
이 방식은 기한을 정해 알리는 일과 함께 쓰면 공개의 근거와 시점을 모두 남긴다.
이 판단이 틀렸다는 신호는 공개된 해시가 다른 사람의
선점 주장 앞에서 인정받지 못하는 경우이다.

### 같은 서비스 안의 비슷한 메서드는 한꺼번에 대조한다

같은 기능을 하는 두 메서드가 한쪽에만 접근 검사를 갖는
구조는 코드 리뷰와 자동 점검으로 찾기 쉬운 종류의 누락이다.
검사의 존재를 메서드 단위로 목록화해서 빠진 것을 찾는 점검이 방어 쪽의 대응이다.
약 70개 메서드를 가진 인터페이스일수록 이런 대조의 이득이 크다.

### 샌드박스 하나에 기대는 방어는 다층으로 보강한다

lapcat의 지적처럼 사용자 보호가 앱 샌드박스에 크게 기대고
있다면 샌드박스가 깨질 때의 피해가 넓다.[^lapcat]
이 취약점이 키체인과 TCC를 제외한 것은 그 두 곳이 별도의 방어선이기 때문이다.
민감한 데이터를 별도의 방어선 뒤에 두는 설계가 샌드박스 탈출의 피해를 줄인다.

---

[^lostfnm]: <https://news.ycombinator.com/item?id=50907894>

[^hmokiguess]: <https://news.ycombinator.com/item?id=50907636>

[^ethanbezz]: <https://news.ycombinator.com/item?id=50913186>

[^boutell]: <https://news.ycombinator.com/item?id=50908322>

[^usefulcat]: <https://news.ycombinator.com/item?id=50913713>

[^jm4]: <https://news.ycombinator.com/item?id=50908417>

[^blueperry]: <https://news.ycombinator.com/item?id=50907277>

[^kortex]: <https://news.ycombinator.com/item?id=50909392>

[^swiftcoder]: <https://news.ycombinator.com/item?id=50908756>

[^james_marks]: <https://news.ycombinator.com/item?id=50906895>

[^svoka]: <https://news.ycombinator.com/item?id=50908560>

[^lapcat]: <https://news.ycombinator.com/item?id=50906925>

[^anonc]: <https://news.ycombinator.com/item?id=50907267>

[^reason077]: <https://news.ycombinator.com/item?id=50912814>
