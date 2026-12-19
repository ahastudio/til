# UniFi Remote

원문: [Introducing UniFi Remote](https://blog.ui.com/article/introducing-unifi-remote)

영상: [Introducing: UniFi Remote | KVM Now Native to UniFi | Ubiquiti](https://www.youtube.com/watch?v=u35SYpK-NOU)

HN 토론: <https://news.ycombinator.com/item?id=50918356> (307점, 133개 댓글)

GN 토론: <https://news.hada.io/topic?id=39123>

## 요약

Ubiquiti가 2026년 12월 15일 공식 블로그에 올린 제품 소개 글이다.
작성자는 Tom Hildebrand이고 2분 37초짜리 소개 영상이 붙어 있다.
UniFi Remote는 화면 공유, 원격 데스크톱, 새 하드웨어 KVM을
하나로 묶은 원격 접속 플랫폼이며 라이선스 비용이 없다고 한다.
기존 UniFi Site Manager 안에 들어가고, UniFi가 클라이언트 기기
관측(observability)에서 직접 관리로 넓어지는 계기라고 설명한다.
글은 기능을 네 묶음으로 나눈다.

### UniFi Endpoint 원격 보기

관리 대상 컴퓨터의 사용자가 자기 화면을
관리자에게 공유해 원격 지원을 받는 기능이다.
몇 번의 클릭으로 화면 공유가 시작되고 Site Manager에서 문제를 살핀다.
별도 애플리케이션이나 라이선스가 필요 없고,
UniFi Endpoint와 UniFi Network를 통해 무료로 쓴다고 한다.

### UniFi Remote Agent 원격 데스크톱

Mac과 Windows 컴퓨터를 모든 사이트에
걸쳐 UniFi Site Manager에서 직접 접속하는 기능이다.
설치 링크를 만들어 컴퓨터에 배포하면 어디서든 안전하게 연결할 수 있다.
별도의 원격 데스크톱 앱 없이 모든 데스크톱과
노트북을 한 화면에서 다룬다는 것이 글의 설명이다.

### 하드웨어 KVM

작고 PoE로 전원을 받는 KVM으로, 4K 영상과 BIOS 수준 제어를 제공한다.
컴퓨터가 완전히 부팅하지 않아도 운영체제와 무관하게 쓸 수 있다는 점이 핵심이다.
글이 나열한 사양은 다음과 같다.

- HDMI와 USB-C를 통한 4K 원격 영상
- USB 디스크를 지원하는 BIOS 수준 키보드와 마우스 제어
- 전원 제어와 시리얼 콘솔을 위한 선택 액세서리
- 8대를 꽂는 랙마운트
- 여러 사용자 추가 지원

### 소개 영상

블로그 글에 붙은 영상은 Ubiquiti 공식 채널에 같은 날 올라왔다.
영상은 업계가 원격 제어 하드웨어에 집중하는 동안 UniFi는
KVM을 플랫폼 전체의 기본 기능으로 만든다는 말로 시작한다.
원격 데스크톱은 Site Manager의 새 클라이언트 기기 탭에서
사이트별 Mac과 Windows 컴퓨터를 보는 데서 출발한다.
키를 만들고 해당 기기의 UniFi Endpoint에서
원격 데스크톱을 켜면 접속할 수 있다고 한다.
영상 설명란은 세 기능을 원격 보기(Remote Viewer), 원격 데스크톱(Remote Desktop),
조직 전체가 BIOS 수준 접근을 공유하는 하드웨어 KVM으로 요약한다.
같은 설명란은 원격 데스크톱이 Early Access 단계이고
하드웨어 KVM은 Ubiquiti 스토어에서 선주문을 받는다고 밝힌다.
영상은 Ubiquiti, rethinking IT라는 문구로 끝난다.

### 통합 원격 관리

zero trust 원격 연결, 사용자와 그룹 단위의 세분화된 접근 권한,
여러 사이트에 걸친 통합 관리를 내세운다.
UniFi Endpoint와도 매끄럽게 연동하며
조직 규모와 무관하게 라이선스 비용이 없다고 한다.

## 분석

### 네트워크 장비 회사가 단말 쪽으로 내려오는 이동

글이 스스로 밝히는 변화는 UniFi가 클라이언트 기기를
지켜보는 데서 직접 관리하는 데로 넘어간다는 것이다.
지금까지 UniFi는 라우터, 스위치, 무선 AP, 카메라,
출입 통제를 한 관리 화면에 모아 왔고, 이번에는 그 네트워크 끝에
연결된 컴퓨터의 화면과 전원과 BIOS까지 같은 화면에 올린다.
Hacker News에서도 Ubiquiti가 네트워크 인프라를 이미 갖고
있으므로 KVM-over-IP는 서버와 워크스테이션과 장비의
물리적 관리까지 통제를 넓히는 자연스러운 확장이라는 평이 나왔다.[^tim--]
시리얼 포트가 달려 있다는 점이 이 제품이 누구를
겨냥하는지 보여 준다는 지적도 같은 글에 있다.[^tim--]

### 하드웨어를 따로 파는 대신 플랫폼의 기능으로 내세우기

영상의 첫 문장은 경쟁 제품과의 차이를 한 줄로 정한다.
시장이 원격 제어 하드웨어 단품에 집중하는 동안 UniFi는
KVM을 플랫폼의 기본 기능으로 넣겠다는 주장이다.
이 구도에서 KVM 본체의 사양보다 Site Manager 한 곳에서
사이트와 사용자 권한을 함께 다룬다는 점이 판매 논리가 된다.
원격 데스크톱이 아직 Early Access라는 설명란의 단서는,
세 계층 중 소프트웨어 쪽이 아직 완성 단계가 아님을 보여 준다.

### 세 계층의 원격 접근을 한 관리 화면에 묶기

글은 운영체제 위에서 쓰는 화면 공유(Endpoint),
운영체제 안에서 쓰는 원격 데스크톱(Remote Agent),
운영체제 밖에서 쓰는 하드웨어 KVM을 한 묶음으로 제시한다.
각각 필요한 상황이 다르다는 점이 구성의 근거다.
사용자가 켜 둔 화면을 보는 지원, 에이전트가 깔린 컴퓨터를 조작하는 관리,
컴퓨터가 부팅하지 않을 때 쓰는 복구가 서로 다른 경로이기 때문이다.
이 구분은 댓글에서도 반복됐다.
에이전트 방식은 컴퓨터가 부팅하지 않거나 운영체제를
원격으로 다시 설치할 때 쓸 수 없으므로 KVM이 해결하는 문제가 다르고,
대신 에이전트 쪽이 지연 시간과 화질에서 낫다는 정리가 있었다.[^InsidiousWombat]

### 라이선스 비용이 없다는 점을 앞세운 가격 구조

글은 '라이선스 비용 없음'을 세 곳에서 반복한다.
화면 공유는 UniFi Endpoint와 UniFi Network만 있으면
되고, 전체 플랫폼도 조직 규모와 무관하게 비용이 없다고 말한다.
구독형 원격 지원 도구와 대비되는 위치를 의도한 문구로 읽힌다.
다만 이 글에는 KVM 본체의 가격이 없고, 가격은 댓글에서 처음 거론됐다.

## 비평

### 사양과 성능 수치가 비어 있다

소개 글에는 4K 영상의 프레임 속도, 지연 시간, 코덱, 대역폭이 없다.
KVM 사용자가 가장 먼저 묻는 항목인데 글은 '날카로운 4K 영상'이라고만 적는다.
Hacker News 댓글에서도 같은 공백이 나왔다.
USB 저장장치 기능을 끄거나 일반 마우스와 키보드로
에뮬레이트할 수 있는지를 알려 달라는 요구가 있었는데,
리뷰 영상 어디에서도 답을 찾지 못했다고 한다.[^hypercube33-usb]
보안 소프트웨어가 가상 입력 장치에 반응하는 것을
피해야 하는 사용자에게 이 기능은 구매 조건이다.

### 보안 설계가 설명되지 않는다

원격에서 BIOS까지 제어하고 가상 USB 디스크로 부팅 매체를
바꿔 끼울 수 있는 장치는 침해되면 영향이 크다.
글은 zero trust와 세분화된 권한을 한 줄로 언급할 뿐 인증 방식,
접근 기록, 펌웨어 업데이트 경로를 설명하지 않는다.
댓글에서는 이 점을 구체적으로 짚었다.
한 사용자는 IP KVM이라면 WebAuthn 키, 다중 사용자, 어느 정도의 기록,
웹 화면에서의 오프라인 펌웨어 업로드를 갖추어야 한다고
보았고, 이 부분이 Ubiquiti가 가치를 더할 수 있는 자리라고 했다.[^xoa-security]
이 사용자는 어떤 IP KVM도 인터넷에 직접 노출하고
싶지 않다는 입장도 밝혔다.[^xoa-security]
반대로 IPMI를 포함해 이 분야 제품이 보안 면에서 형편없어서 보안 이력이
적당히 괜찮은 이름 있는 업체의 제품이 오히려 개선이라는 평가도 있었다.[^cpgxiii]
가상 미디어를 마운트하면 OS 제한을 우회해 BIOS를 바꿀 수 있으므로,
이 장치에 접근할 수 있는 사람은 사실상 그 컴퓨터의 최고
권한을 갖는다는 우려도 나왔다.[^drum55]

### 클라우드 의존과 계정 집중

글은 원격 접속이 클라우드 계정을 거치는지 밝히지 않는다.
Ubiquiti 계정 하나가 모든 컴퓨터의 루트 접근이 될 수 있다는 걱정에 대해 대부분의
Ubiquiti 제품은 클라우드 없이도 로컬에서 동작하며 WireGuard나 Nebula 터널로
쓸 수 있으니 필수 연결은 아닐 것이라는 반론이 있었다.[^xoa-local]
다른 사용자는 일부 제품이 광고된 기능 전체를 클라우드 연결 없이
지원하지 않는다며 UniFi Endpoint는 컨트롤러가 클라우드에
연결되어야만 동작하고 일부 Access 기능에 필요하다고 지적했다.[^nagisa]
UniFi Remote의 화면 공유가 UniFi Endpoint를 쓰는 만큼,
로컬 전용 운영이 가능한지는 소개 글만으로 판단할 수 없다.
Tailscale 연동이 없다는 아쉬움도 반복되었다.
JetKVM은 Tailscale이 되고, UniFi의 Teleport는 모든 기기가 물리 네트워크로
연결되는 전통적 VPN에 가깝다는 비교가 있었다.[^mikeocool]
오픈소스 헤드스케일(Headscale)이나 Nebula에 기반한 자체 호스팅 옵션을 Ubiquiti가
제공하면 UniFi의 로컬 지향 이미지에 더 맞겠다는 제안도 있었다.[^xoa-headscale]

### 가격과 경쟁 제품의 대비

가격 비교가 가장 많은 반응을 모았다.
한 사용자는 최근 산 [JetKVM Mini](../devops/jetkvm-mini.md)가 싸고 잘 동작하며
오픈소스인데, UniFi 쪽은 통합과 중앙 관리가 낫더라도 한 업체에 더 의존하기 싫고
가격이 너무 비싸다고 적었다.[^microtonal-jetkvm]
다른 사용자는 4K 지원과 OEM 랙마운트와 PoE가 장점이지만 199달러에
메모리 가격 인상분이 붙는 점 때문에 구매를 망설인다고 했다.[^hypercube33-price]
JetKVM이 1080p에 그치는 반면 UniFi는 4K를 내세우므로
시장이 두 배 가격의 값을 판단할 것이라는 평도 있다.[^samch]
[홈랩 IP KVM 리뷰](../devops/ip-kvm-homelab-review.md)가
비교한 IP KVM 제품군에 UniFi가 새로 들어오는 셈이다.
화질에 대해서는 저가 제품이 대부분 MJPEG나 낮은
비트레이트의 H.264를 쓰고 캡처 칩이 4:2:0이어서
선명한 글자가 먼저 뭉개진다는 기술적 설명이 나왔다.[^leesw00700]
같은 댓글은 KVM이 픽셀을 보내는 반면 RDP는
그리기 명령을 보내므로 일상 데스크톱 작업은 RDP가 낫고,
KVM의 본업은 부팅 전과 BIOS와 콘솔이라고 정리했다.[^leesw00700]

### 제품 완성도와 지원에 대한 경험담

Ubiquiti 제품 전반에 대한 불만도 같이 나왔다.
신제품이 처음 1년은 작동 여부가 복불복이고 지원도 아쉬워서 제품을
선반에 올려 두고 8개월 뒤 다시 시도한다는 경험이 있었다.[^hypercube33-quality]
Cloud Gateway가 설정을 건드리지 않았는데 매일 VLAN을 지우기 시작했고
공장 초기화 뒤 처음부터 설정해서야 풀렸다는 사례도 있었다.[^microtonal-vlan]
새 플랫폼에서는 사용자가 베타 테스터 역할을
하게 된다는 평도 있었다.[^creaturemachine]
보안 갱신에 대해서는 판매 중인 EdgeRouter 계열에 오랜 기간 의미 있는
업데이트가 없고 SSH 버전도 낡았다는 강한 비판이 있었다.[^b112]
이 비판은 UniFi Remote 제품이 아니라 다른 제품군을 가리키지만,
BIOS 수준 접근 장치를 같은 회사에서 사도 되는지에 대한 신뢰 질문으로 이어진다.

## 인사이트

### 시장 위치는 성능보다 통합과 시간 절약이다

누구를 위한 제품이냐는 질문에 가장 설득력 있게 답한 사람들은
성능이 아니라 운영 부담을 말했다.
KVM이 한 대만 필요하면 무엇이든 되지만, 관리할 물건 자체를 줄이고
싶은 사람에게는 통합 관리 화면과 원격 업데이트와
오래된 기기에 대한 장기 지원이 구매 이유라는 설명이 있었다.[^jwr]
컴퓨터를 서버처럼 쓰는 Mac Studio나 미니 PC 사용자,
집에서 홈 서버를 돌리며 외부에서 KVM 접근을 원하는
사용자가 현실적인 대상이라는 추측도 있었다.[^psyonity]
따라서 오픈소스 KVM과의 경쟁은 가격표 한 줄로 끝나지 않는다.
이미 UniFi 네트워크가 있는 사람에게는 추가 비용이 낮고,
그렇지 않은 사람에게는 비싼 선택지로 남는다.

### 원격 접근 제품의 가치는 보안 신뢰에 달려 있다

이 제품군의 구매 기준은 화질보다 신뢰다.
KVM 장치는 컴퓨터의 전원, 부팅 매체, 키보드와 화면을 모두 쥐므로,
업체의 보안 이력과 업데이트 경로가 기능 목록보다 중요하다.
소개 글이 이를 설명하지 않는 한 평가는 기존 UniFi 제품에 대한 신뢰도에
따라 갈릴 수밖에 없고, 댓글은 실제로 그 선을 따라 나뉘었다.
판단을 바꿀 관찰 대상은 출시 뒤 공개되는 인증과 접근 기록 사양,
펌웨어 업데이트 주기, 클라우드 없이 쓸 수 있는지에 대한 공식 문서다.

### 네트워크 관리 화면이 에이전트의 작업 대상이 된다

이 글과 직접 관련은 없지만, 같은 스레드에서
UniFi API와 코딩 에이전트를 묶어 쓴 경험이 나왔다.
항상 켜 둔 Mac mini에서 에이전트를 돌려 외출 중에도 집 Wi-Fi를 관리하고
자녀 보호 설정을 프롬프트 한 줄로 바꾼다는 사례가 있었다.[^rcpt]
다른 사용자는 게임 기기용 VLAN을 새로 만들고
Codex가 UniFi API로 방화벽 구멍을 뚫도록 시켰다고 적었다.[^whalesalad]
UniFi Remote가 BIOS와 전원까지 같은 관리 체계에
올리면 이런 자동화의 범위도 따라서 넓어진다.
같은 맥락에서
[LLM을 활용한 MikroTik 네트워크 구성](llm-networking-with-mikrotik.md)이
다룬 방식과 비교해 볼 수 있다.

---

[^tim--]: <https://news.ycombinator.com/item?id=50919386>

[^InsidiousWombat]: <https://news.ycombinator.com/item?id=50928880>

[^hypercube33-usb]: <https://news.ycombinator.com/item?id=50919955>

[^xoa-security]: <https://news.ycombinator.com/item?id=50920072>

[^cpgxiii]: <https://news.ycombinator.com/item?id=50921350>

[^drum55]: <https://news.ycombinator.com/item?id=50919066>

[^xoa-local]: <https://news.ycombinator.com/item?id=50918959>

[^nagisa]: <https://news.ycombinator.com/item?id=50920551>

[^mikeocool]: <https://news.ycombinator.com/item?id=50920002>

[^xoa-headscale]: <https://news.ycombinator.com/item?id=50921599>

[^microtonal-jetkvm]: <https://news.ycombinator.com/item?id=50919299>

[^hypercube33-price]: <https://news.ycombinator.com/item?id=50919865>

[^samch]: <https://news.ycombinator.com/item?id=50919642>

[^leesw00700]: <https://news.ycombinator.com/item?id=50923537>

[^hypercube33-quality]: <https://news.ycombinator.com/item?id=50919923>

[^microtonal-vlan]: <https://news.ycombinator.com/item?id=50921164>

[^creaturemachine]: <https://news.ycombinator.com/item?id=50928045>

[^b112]: <https://news.ycombinator.com/item?id=50919548>

[^jwr]: <https://news.ycombinator.com/item?id=50920809>

[^psyonity]: <https://news.ycombinator.com/item?id=50919686>

[^rcpt]: <https://news.ycombinator.com/item?id=50921751>

[^whalesalad]: <https://news.ycombinator.com/item?id=50921799>
