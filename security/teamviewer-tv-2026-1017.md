# TeamViewer 클라이언트 취약점 체인

원문: [Critical Vulnerability Chain in TeamViewer Clients](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/)

HN 토론: <https://news.ycombinator.com/item?id=50793983> (536점, 146개 댓글)

GN 토론: <https://news.hada.io/topic?id=38542>

## 요약

TeamViewer는 2026년 12월 7일 보안 공지 TV-2026-1017을 냈다.
TeamViewer 클라이언트의 취약점 연쇄(vulnerability chain)가
네트워크를 통한 코드 실행을 허용할 수 있다는 내용이다.
CVE 번호는 CVE-2026-125690이고 CVSS 3.1 기본 점수는 10.0(Critical)이다.
벡터는 `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`로,
네트워크에서 낮은 복잡도로 인증과 사용자 조작 없이 공격할 수 있고
범위(scope)가 바뀌며 기밀성과 무결성과 가용성이 모두 크게 영향받는다는 뜻이다.

TeamViewer는 이 취약점이 자사 bug bounty 프로그램으로
보고되었고 수정되었다고 밝힌다.
공지 시점에 악용된 정황은 없고, 공지 전에
공개적으로 알려진 적이 없다고 알고 있다고 적는다.
기술적 세부 사항은 사용자가 업데이트할 시간을
가진 뒤 이 공지를 갱신해 공개하겠다고 한다.

추가 조치로 서버 측 보호 장치를 켰다.
영향받는 버전을 쓰는 기기는 이미 연결에 성공한 적이 있는 파트너의 연결만 받는다.
새로운 연결은 기기를 업데이트한 뒤에야 가능하다.
공지는 이 조치가 보안 업데이트를 대체하지 않는다고 분명히 밝힌다.

수정 버전은 데스크톱 클라이언트(Windows, Linux, macOS)에서 15.84.7이다.
Full Client, Host, Quick Support, Portable(Windows),
Windows ARM Client가 여기에 포함된다.
모바일 클라이언트와 Android SDK의 수정 버전은 제품과 플랫폼별로 다르다.

| 제품                              | 플랫폼  | 수정 버전 | 배포 경로         |
| --------------------------------- | ------- | --------- | ----------------- |
| TeamViewer Quick Support          | Android | 15.84.325 | Google Play Store |
| TeamViewer Quick Support          | iOS     | 15.84.419 | Apple App Store   |
| TeamViewer Host                   | Android | 15.84.326 | Google Play Store |
| TeamViewer Assist AR (Pilot)      | Android | 15.84.322 | Google Play Store |
| TeamViewer Assist AR (Pilot)      | iOS     | 15.84.425 | Apple App Store   |
| TeamViewer Assist AR Smartglasses | Android | 15.84.317 | 다운로드          |
| Android TeamViewerSDK             | Android | 15.84.316 | Maven-Feed        |

구버전 계열에도 별도 수정 버전이 있다.
Windows 7과 8용 15.64는 15.64.12, 14.7은 14.7.48883이고,
13.2는 Windows 13.2.36233, Linux 13.2.154025, macOS 13.2.154024다.
14.7과 13.2 계열 Full Client는 제품 안에서만 업데이트할 수 있다.
같은 계열의 Quick Support와 Host는 다운로드로 제공된다.

해결책은 업데이트다.
관리형 기기에는 업데이트 정책을 설정해 매일 갱신하라고 권한다.
즉시 업데이트할 수 없으면 업데이트가 적용될 때까지 해당 기기의
TeamViewer 애플리케이션과 서비스를 중지하라고 한다.
영향받는 제품은 TeamViewer Remote, Tensor,
ONE이며 DEX, Frontline, Engage는 영향받지 않는다.

## 분석

### 세부 정보 비공개와 서버 측 차단이 한 쌍으로 설계되었다

공지는 두 가지를 동시에 한다.
기술 세부 사항을 늦게 공개해 공격자가 취약점을 재현할 시간을 줄이고,
서버 측에서 새 연결을 막아 이미 알려진 연결 상대만 허용한다.
후자는 TeamViewer가 연결을 중계하는 서버를 직접 운영하기 때문에 가능한 조치다.
공급자가 연결 경로를 쥐고 있으면
클라이언트가 업데이트되기 전에도 위험한 경로를 줄일 수 있다.
다만 이 조치는 업데이트를 대체하지 않는다고
공지가 스스로 밝히므로, 시간을 버는 수단으로 읽어야 한다.

### CVSS 10.0이라는 점수는 조건이 모두 열려 있다는 뜻이다

벡터를 풀면 공격에 필요한 조건이 거의 없다.
네트워크에서 도달할 수 있어야 하지만
권한도 사용자 조작도 필요 없고 복잡도도 낮다.
범위가 바뀐다는 항목은 취약한 구성요소를
넘어 다른 자원까지 영향이 번질 수 있다는 평가다.
원격 접속 도구는 이미 대상 기기의 화면과 입력을 다루는 권한을 가지므로,
클라이언트 취약점은 그 권한과 함께 악용될 수 있다.
HN에서 nilamo가 한 말처럼 이런 도구의 목적 자체가
개인 하드웨어를 바깥에 드러내는 것이다.[^nilamo]

### 설치 기반의 넓이가 패치 격차를 결정한다

수정 버전 표는 15.84, 15.64, 14.7, 13.2까지 네 세대에 걸친다.
이것은 오래된 설치본이 지금도 많이 돌아간다는 신호다.
HN에서 itopaloglu83은 TeamViewer가 인터넷이 없거나 업그레이드가 불가능한 구형
시스템에 많이 깔려 있고 라이선스 모델이 사용자를 구버전에 묶어 왔다고
지적하며, 이 취약점이 몇 년간 악용될 수 있다고 우려했다.[^itopaloglu83]
인터넷이 없는 기기가 어떻게 공격받느냐는 질문에는 slyn이 직접 인터넷에
연결되지 않아도 같은 LAN의 다른 기기에서 접근할 수 있고,
운영 기술(OT) 환경이 이런 구조일 수 있다고 답했다.[^slyn]

## 비평

### 악용 정황이 없다는 진술의 근거가 공개되지 않았다

공지는 악용된 정황이 없다고 말하지만 그 판단이 무엇에 기대는지 밝히지 않는다.
어떤 로그와 어떤 탐지 수단을 보았는지,
클라이언트 쪽 기록이 있는지에 대한 설명이 없다.
HN에서 InfiniteLoup은 같은 문구를 두고 직장에서 하는 농담을 전했다.
무단 접근 정황이 없다는 말에 로그가
지워졌다는 말을 붙이는 농담이다.[^infiniteloup]
perlgeek은 정황이 없다는 발표를 볼 때마다 정말 살펴보기는
했느냐는 생각이 먼저 든다고 썼다.[^perlgeek]
이 반응은 TeamViewer를 지목한
것이라기보다 이런 문구 전반에 대한 독자의 불신이다.
반면 ostif-derek은 이번 공지가 침해 사고보다 사전 점검의 결과로 보이며,
취약점 수정과 공개 자체는 보안 측면에서 긍정적으로 평가했다.[^ostif-derek]
취약점의 심각도와 공급자의 발견·대응 과정은 구분해서 평가할 문제다.
부정 진술은 근거 없이는 검증할 수 없으므로, 공지가 이 문구를
쓰려면 판단의 근거 범위를 한 줄이라도 함께 적는 편이 독자에게 더 도움이 된다.

### 세부 정보를 늦춰도 얻는 시간이 길지 않을 수 있다

HN에서 tensegrist는 에이전트에게 업데이트 전후를 비교하게 하면 원격 코드 실행
방법을 알아내기 쉬워 비공개의 효과가 예전만 못하다고 썼다.[^tensegrist]
kijin은 TeamViewer가 비공개 소프트웨어라서 git 커밋이 아니라 난독화되었을
수 있는 바이너리를 비교해야 하므로 여전히 의미가 있다고 반박했다.[^kijin]
megous는 TeamViewer가 이전 버전을 내려받게 해 주기 때문에
비교가 분 단위로 끝난다고 주장했다.[^megous]
어느 쪽이 맞는지는 공지만으로 판단할 수 없다.
다만 공지가 기대는 전제, 곧 사용자가 업데이트할 때까지 세부 사항을 숨기면 위험이
줄어든다는 전제가 바이너리 비교로 약해질 수 있다는 점은 짚어 둘 만하다.

### 서버 측 차단은 막는 범위와 치르는 비용이 불분명하다

서버 측 보호 장치는 연결 이력이 없는 상대를 막는다.
공지는 이 조치가 어떤 공격자를 상정하는지 설명하지 않는다.
이미 연결 이력이 있는 파트너는 이 조치의 대상이 아니므로,
그 상대와의 연결 자체는 업데이트 전에도 계속 허용된다.
다만 기술 세부 사항이 비공개이므로, 그 경로에서 실제로
공격이 가능한지는 연결 제한의 설명만으로 단정할 수 없다.
비용도 있다.
새로운 연결이 막히므로 처음 지원받는 고객이나 새 관리자를
연결해야 하는 현장은 업데이트가 끝날 때까지 TeamViewer를 쓸 수 없다.
HN에서 elchief는 어머니의 TeamViewer 호스트를 TeamViewer로
업그레이드할 수 없다는 사정을 적었는데, 원격 도구가 스스로를
고치는 경로를 막는 상황의 가장 작은 예다.[^elchief]

### 영향받는 버전의 범위가 공지에 없다

수정 버전은 나열되어 있지만 어느 버전부터 영향을 받는지,
취약점이 어떤 종류의 결함인지는 없다.
사용자는 자기 버전이 수정 버전보다 낮은지로만 판단해야 한다.
구버전 계열 네 개가 수정 버전을 따로 받은 것으로 미루어 오래전부터 있던
결함일 가능성이 있지만, 이것은 추정이며 공지가 말하는 바가 아니다.

## 인사이트

### 중계 서버를 쥔 공급자는 완화 수단과 단일 신뢰 지점을 함께 갖는다

이번 서버 측 차단은 연결이 공급자의 서버를 거치기 때문에 나올 수 있었다.
설치 기반이 업데이트되기 전에 공급자가 한 곳에서
위험 경로를 닫을 수 있다는 것은 큰 장점이다.
같은 구조는 공급자의 서버가 모든 연결 허가를 쥔다는 뜻이기도 하다.
이번 조치는 보안을 위해 연결을 막았지만,
같은 장치로 다른 이유로도 연결을 막을 수 있다.
HN에서 pureagave와 grandfunction은 각자 계정이 차단된 경험을 적었다.
pureagave는 홈랩의 Windows Server에 연결한 일로 기업 고객으로
분류되어 계정이 정지되었다고 했고,[^pureagave] grandfunction은 투병 중에
고령의 아버지를 돕다가 차단되었다고 했다.[^grandfunction]
두 사람 모두 지원 요청이 답을 받지 못했다고 한다.

### 취약점의 수명은 가장 느리게 업데이트되는 설치본이 정한다

공지는 모든 지원 플랫폼에 수정 버전을 냈다고 말하고
업데이트를 강하게 권하지만, 업데이트가 불가능한 환경은 해결책에 들어 있지 않다.
공지가 내놓는 대안은 업데이트까지 애플리케이션을 중지하는 것이다.
제조 현장의 장비처럼 원격 도구가
곧 운영 수단인 곳에서는 중지가 곧 운영 중단이다.
HN에서 esikich는 OT 분리망의 아주 오래된 Windows에서
TeamViewer의 독립 클라이언트를 많이 썼다고 말했다.[^esikich]
이런 환경에서는 보안 공지의 권고가 실행 가능한 선택지가 아니어서,
취약점이 공개된 뒤에도 노출이 오래 이어질 수 있다.
도구를 도입할 때 업데이트 경로를 닫는
환경이 있는지 함께 정해 두어야 하는 이유다.

### 공격 면은 접속하는 쪽보다 접속받을 수 있는 쪽에서 생긴다

HN에서 bariumbitmap은 SSH가 client와 server를 분리하듯,
지원하는 쪽에는 접속 전용 앱만 있고 자기 컴퓨터는 아무도
접속할 수 없는 형태가 있으면 좋겠다고 썼다.[^bariumbitmap]
이에 대해 esikich는 유료 TeamViewer가 그런 독립 클라이언트라고 답했고,
다른 댓글들은 원격 접속 소프트웨어가 대체로 접속하는 쪽과 접속받는 쪽을 나눈다고
했다가 아닌 경우도 많다는 반박을 받았다.[^esikich-client]
이 논쟁에서 눈여겨볼 점은 설치된 모든 클라이언트가 접속받을 수 있는
서버이기도 하다면 클라이언트 하나의 결함이 곧 서버 결함이 된다는 것이다.
접속만 하는 도구를 따로 두면 공격 면에서 접속받는 쪽이 빠진다.
이 비대칭은 원격 접속 도구에 한정되지 않고, 요청도 보내고
받기도 하는 모든 대칭형 소프트웨어에 적용되는 설계 원칙이다.

---

[^pureagave]: <https://news.ycombinator.com/item?id=50797372>

[^grandfunction]: <https://news.ycombinator.com/item?id=50797768>

[^nilamo]: <https://news.ycombinator.com/item?id=50800114>

[^itopaloglu83]: <https://news.ycombinator.com/item?id=50795046>

[^slyn]: <https://news.ycombinator.com/item?id=50795595>

[^infiniteloup]: <https://news.ycombinator.com/item?id=50794198>

[^perlgeek]: <https://news.ycombinator.com/item?id=50795054>

[^tensegrist]: <https://news.ycombinator.com/item?id=50794644>

[^kijin]: <https://news.ycombinator.com/item?id=50794941>

[^megous]: <https://news.ycombinator.com/item?id=50797408>

[^elchief]: <https://news.ycombinator.com/item?id=50797690>

[^esikich]: <https://news.ycombinator.com/item?id=50797184>

[^bariumbitmap]: <https://news.ycombinator.com/item?id=50794885>

[^esikich-client]: <https://news.ycombinator.com/item?id=50795345>

[^ostif-derek]: <https://news.ycombinator.com/item?id=50797366>
