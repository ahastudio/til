# Fortnite 리눅스 베타와 EAC Linux v2

원문: [EAC Linux v2 Brings Fortnite to Linux in Beta](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta)

HN 토론: <https://news.ycombinator.com/item?id=50729602> (42점, 52개 댓글)

## 요약

Epic Games는 2026년 12월 2일부터 Windows용 Fortnite를
Proton 호환 계층으로 리눅스에서 실행할 수 있다고 밝혔다.
베타 단계이며, Easy Anti-Cheat for Linux
v2(이하 EAC Linux v2)가 이를 가능하게 했다.
Epic은 Bazzite, CachyOS, Fedora, Nobara, Omarchy,
Ubuntu 메인테이너가 v2에 의견을 준 덕분이라고 적었다.

설치와 실행은 Epic Games Launcher로 한다.
배포판이 보안 요구사항을 충족해야 하고, 일부 배포판은 추가 설정이 필요하다.
Epic이 FAQ에서 밝힌 시험 완료 배포판은 Bazzite,
CachyOS, Fedora, Omarchy, Ubuntu다.
요구사항에는 서명된 커널, Secure Boot, 인정하는 키가 들어 있다.

다음 단계로 Epic은 Fortnite에서 v2를 충분히 검증한 뒤 다른
개발사가 자기 게임에 넣을 수 있게 열겠다고 한다.
Fortnite를 자기 배포판에서 돌리고 싶은 메인테이너는 이메일로 연락해 달라고 했다.

FAQ의 핵심 답변은 네 가지다.

- Steam Deck과 Steam Machine은 v2가 기대는 Secure Boot 기능을 지원하지 않는다.
  Fortnite는 Valve가 BIOS에서 Secure Boot를 지원하고
  SteamOS에 서명하거나 대안을 함께 내놓으면 Steam 기기를 지원한다고 한다.
  Epic은 이를 “공은 Valve에게 있다”고 표현했다.
- EAC Linux v2는 커널 모듈을 설치하거나 적재하지 않는다.
  메인라인 리눅스 커널의 보안 기능, 자체 eBPF 로직,
  Fortnite가 실행되는 동안에만 도는 anti-cheat 시스템 서비스로 구성된다.
- 대회(tournament)는 무결성 요구사항 때문에 아직 지원하지 않는다.
- 요구사항을 충족하는 배포판이면 원칙적으로 호환되며,
  Secure Boot는 Epic이 아는 키로 켜져 있어야 한다.

## 분석

### 윈도 anti-cheat의 커널 드라이버를 리눅스 기능이 대신한다

Epic이 먼저 낸 설계 글에 따르면 Windows에서는
EAC가 게임 실행 중에 커널 드라이버를 돌려 게임을 보호한다.[^design]
리눅스 v2는 같은 위치에 자체 커널 모듈을 두지 않는다.
대신 measured boot, kernel lockdown, IOMMU, BPF LSM 같은
리눅스에 이미 있는 기능과 eBPF 로직으로 무결성을 유지한다.[^design]
이번 발표의 FAQ가 “커널 수준 드라이버를 설치하느냐”는
질문에 “아니오”로 답한 것은 이 설계를 요약한 것이다.

### 신뢰 기준이 게임 코드에서 부팅 체인으로 옮겨 간다

v2는 플레이어의 시스템이 Epic이 인정하는 키로
서명된 커널과 부팅 체인을 쓰는지를 본다.
설계 글은 서명된 커널과 모듈, TPM 2.0, Secure Boot, measured boot, IOMMU, kernel
lockdown 무결성 모드, kexec 비활성화, BPF LSM을 요구사항으로 든다.[^design]
이 요구사항은 배포판 메인테이너가 이미 하는 일 위에 서 있어서,
기본값이 맞는 배포판일수록 플레이어가 손댈 것이 적다고 Epic은 설명한다.[^design]
이번 글은 “요구사항을 충족하고 Epic이 아는 키를 쓰는 배포판”이라는
조건을 그대로 두고, 시험을 마친 배포판 목록을 제시한다.

### 개방은 Fortnite 검증 뒤로 미뤄져 있다

Epic은 Fortnite에서 v2를 실전 검증한 뒤 다른 개발사에 연다는 순서를 밝혔다.
이 순서는 설계 글에서 이미 예고한 것이다.[^design]
따라서 이번 베타는 제품 출시라기보다 v2의 첫 대규모 현장 시험이고,
타 게임의 리눅스 지원은 그 결과에 달려 있다.

## 비평

### 지원 범위가 Secure Boot 가능한 구성으로 좁다

Steam Deck과 Steam Machine은 이번 지원에서 빠졌다.
리눅스 게임 인구에서 Valve 기기가 차지하는 비중을 생각하면 적지 않은 공백이다.
Epic은 책임이 Valve에 있다는 취지로 썼지만,
SteamOS는 Secure Boot 서명 체계를 따로 두지 않았을 뿐이고
구조 선택의 문제이므로 어느 한쪽의 지연으로만 보기는 어렵다.
조건이 풀리기 전까지 가장 큰 리눅스 게임 기기는 Fortnite를 할 수 없다.

### 요구사항이 “표준 배포판 커널”보다 넓다

HN에서 coldpie는 배포판이 서명한 표준 커널을
그대로 쓰면 되므로 잠긴 것이 아니라고 적었다.[^coldpie]
zamadatix는 서명되지 않은 커널 모듈이 없어야 하고 LSM BPF가 켜져 있어야 하며,
IOMMU 통과(passthrough)로 Windows VM에 GPU를 직접 붙이는 사람은
Fortnite용 부팅 항목에서 그 설정을 끊어야 한다고 보탰다.[^zamadatix]
yellowapple은 Secure Boot와 TPM 2.0, Epic이 안내한 커널 인자를 모두 맞췄는데도
Epic Games Launcher가 Fortnite를 리눅스에서 설치할 수 없다고
표시한다고 썼다.[^yellowapple]
openSUSE 계열 Aeon이나 Framework 기본 키 탓일 수 있다는 추측이어서,
인정 키 목록에 없는 구성이 설치 단계에서 막힌다는 점은 그대로 남는다.

### 키 목록은 Epic이 쥔 허가 구조다

Epic이 인정하는 키의 목록은 Epic이 관리한다.
설계 글은 목록을 오픈소스로 만들고 외부 PR을 받는 것을 목표로 한다고
하지만, 현재는 Epic이 시작 시점에 유지한다고 밝혔다.[^design]
이번 글에도 새 배포판이 목록에 들어가려면 이메일로
Epic에 연락해야 한다고 적혀 있다.
목록을 누가 결정하는지, 거절 기준이 무엇인지,
이의 절차가 있는지는 어디에도 쓰여 있지 않다.

### 클라이언트 쪽 보호의 필요성은 논쟁 중이다

josephcsible은 모니터와 마우스로 가장해 연결되는 치트는 운영체제가
탐지할 수 없고, 그런 치트를 잡는 방법이 있다면 일반 치트도 같은
방법으로 잡을 수 있으므로 침습적인 클라이언트 anti-cheat는
필요하지도 충분하지도 않다고 주장했다.[^josephcsible]
반대로 bloqs는 자기 컴퓨터를 완전히 통제하는 것과 치트 없는
멀티플레이는 양립하기 어렵다고 보았다.[^bloqs]
ThatMedicIsASpy는 VM에서 실행했다는 이유로 접속을 거부하는 대신 계정을 표시하고
헤드샷 비율, KDA, 승률 같은 통계를 살피는 편이 낫다고 적었다.[^thatmedic]
Epic도 서버 데이터를 보조 층으로 쓰지만
그것만으로는 충분하지 않다고 설계 글에서 답했다.[^design]

### 방어 수준에 대한 근거가 없다

글은 EAC Linux v2가 실제로 얼마나 부정행위를 막는지 수치나 사례를 내놓지 않는다.
설계 글에서도 Windows와 “가까운 수준”이라고 하지만 비교 기준은 없다.[^design]
커널 모듈 없이 eBPF와 부팅 증명에 기대는 구조가
우회에 얼마나 견디는지는 이 글만으로 가늠할 수 없다.
설계 글은 v2를 뚫는 치트가 나와도 정상 동작의 일부로 보며,
목표를 치트 개발 비용을 올리는 데 둔다고 밝혔다.[^design]

## 인사이트

### 리눅스 게임이 배포판 정책 문제가 된다

anti-cheat 호환성이 배포판의 부팅 구성과 서명 키에 걸리면서,
게임을 돌릴 수 있는지가 게임이 아니라 배포판의 기본값에 달리게 된다.
Epic이 시험을 마친 배포판의 이름을 하나씩 든 것도 이 때문이다.
배포판 메인테이너는 이제 Secure Boot, TPM, measured boot 기본값을 게임 지원의
조건으로 따져야 하고, 일부 배포판은 그 기본값을 바꾸도록 압력을 받을 것이다.
Windows에서 TPM과 Secure Boot 요구가 하드웨어 선택을 바꾼 일과 구조가 닮았다.

### 자유로운 시스템과 보호된 게임 사이에 부팅 항목이 끼어든다

설계 글에 따르면 플레이어는 보호된 게임용 부팅 항목과
자기가 통제하는 부팅 항목을 나눠 가질 수 있다.[^design]
요구사항이 게임을 시작할 때만 검사되므로, 사용자는 평소에는 자기 키와
커널로 쓰다가 게임할 때만 인정된 경로로 부팅하면 된다.
이 방식은 사용자의 자유를 남기는 대신 재부팅이라는 마찰을 사용자에게 옮긴다.
듀얼부팅이 익숙한 사용자에게는 받아들일 만하지만,
일반 플레이어에게는 진입 장벽이 된다.

### 이 방식이 퍼지면 다른 게임의 리눅스 지원 비용이 달라진다

Epic은 Fortnite 검증 뒤 v2를 다른 개발사에 열겠다고 했다.
성공하면 개발사는 게임별 리눅스 대응 없이 같은 요구사항 하나에 맞출 수 있고,
배포판은 한 번의 정렬로 여러 게임을 지원받는다.
반대로 인정 키 목록과 요구사항이 하나의 회사에 모이면,
리눅스 위의 서명된 게임 환경이라는 표준을 한 회사가 정하는 구도가 된다.
오픈소스 키 목록이라는 약속이 실제로 이행되는지가 이 구도의 방향을 정한다.

CodesInChaos는 Vermintide 2, Darktide, Helldivers 2처럼 지금 덜 엄격한 EAC v1에
만족하는 게임이 이후작에서 v2를 고를 것이라고 예상했다.[^codesinchaos]
그렇게 되면 현재 v1으로 돌아가는 리눅스 게임이 오히려 줄어든다는 것이다.
_aavaa_는 그 게임들이 주로 협동(PvE)이어서
경쟁 PvP인 Fortnite와는 치트의 역학이 다르다고 반박했다.[^aavaa]
CodesInChaos는 개발사가 다음 작품에서 v2를
요구하는 것을 이 구분이 막지는 못한다고 답했다.[^codesinchaos]
tosti는 직접 만든 커널을 쓸 수 없다면 소스가 있어도 쓰지 못하는 셈이라며
자유 소프트웨어의 자유가 줄어든다고 보고 Fortnite를 하지 않겠다고 썼다.[^tosti]

---

[^design]: Epic Online Services, [Awesome Gaming on Linux Without Cheating](https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2), 2026-10-14

[^coldpie]: <https://news.ycombinator.com/item?id=50733349>

[^zamadatix]: <https://news.ycombinator.com/item?id=50733755>

[^yellowapple]: <https://news.ycombinator.com/item?id=50740871>

[^josephcsible]: <https://news.ycombinator.com/item?id=50734496>

[^bloqs]: <https://news.ycombinator.com/item?id=50733627>

[^thatmedic]: <https://news.ycombinator.com/item?id=50730572>

[^codesinchaos]: <https://news.ycombinator.com/item?id=50730013>

[^aavaa]: <https://news.ycombinator.com/item?id=50730280>

[^tosti]: <https://news.ycombinator.com/item?id=50736171>
