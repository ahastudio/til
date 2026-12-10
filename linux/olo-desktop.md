# Olo Desktop

<https://olo-desktop.com/>

<https://github.com/benmyles/olo>

HN 토론: <https://news.ycombinator.com/item?id=50829167> (251점, 142개 댓글)

GN 토론: <https://news.hada.io/topic?id=38700>

## 소개

Olo는 BeOS의 정신을 따르는 Linux 데스크톱이다.
Wayland 창 서버와 네이티브 앱 24개를 모두 Rust로,
하나의 공용 툴킷 위에 만들었다고 소개한다.
배경에서 폴링하지 않고 낭비되는 프레임을 그리지 않으며,
모든 창을 AI 에이전트가 직접 읽을 수 있다는 점을 내세운다.
Fedora 44와 45의 x86_64용 베타이고 MIT 라이선스이며
GNOME 옆에 설치되어 GNOME을 바꾸지 않는다.
GitHub 저장소(benmyles/olo)는 2026년 10월 26일에 만들어졌고,
2026년 12월 10일 기준 별 80개, 포크 3개이며 최신 릴리스는 v2026.12.08.2다.
2026년 10월까지는 Tabula라는 이름이었다.

## 데스크톱

BeOS의 창 모델을 이어받아 창마다 왼쪽 위의 노란 탭에 제목을 놓고,
모든 창이 자기 메뉴 막대를 내용 바로 위에 가진다.
Deskbar에는 Olo 메뉴와 시계, 트레이,
실시간 계기, 현재 워크스페이스의 창이 모인다.
Tracker는 폴더를 공간적으로 열고 폴더마다 보기 방식을 기억하며,
Quick Look으로 이미지와 PDF, 영상, 문서, 압축 파일을 프로세스 안에서 미리 본다.
워크스페이스마다 일곱 가지 타일링 배치(Main and Stack, Halves, Columns,
Rows, Grid, Spiral, Scrolling)를 고르거나 BeOS처럼 창을 띄워 둘 수 있다.
명령 팔레트(⌘Space)는 앱과 메뉴 명령, 설정, 열린 창,
에이전트 레인, 비밀번호, 일정, 계산을 검색하고,
사용자의 선택으로 로컬에서 학습한 작은 모델이 순위를 매긴다.

모양은 다섯 가지 룩(Classic, Platinum, BeOS, AmigaOS,
Aqua)과 스물세 가지 색 구성을 라이트, 다크, 나이트 모드로 쓴다.
창 틀과 아이콘, 배경 화면이 룩마다 따로 있고,
1배부터 2배까지 다섯 배율에서 비트맵 리샘플링 없이 그린다고 한다.

## 에이전트를 위한 구조

### 두 종류의 독자

모든 Olo 창은 이름 붙은 컨트롤과 화면 좌표의 트리를 가진다.
에이전트는 CLI(`olo-screen`)로 이 트리를 읽고 이름으로 컨트롤을 눌러서
사용자의 포인터를 건드리지 않고 자기만의 화면에서 일한다.
트리는 Olo 위젯과 웹 페이지의 글과 입력란,
GTK와 Qt 창까지 덮고, 모든 CLI 동작은 갱신된 화면 상태를 돌려준다.
모든 동작은 화면의 기록에 남아 되감거나 영상으로 내보낼 수 있고,
원격 호스트에서는 GPU나 루트 없이 소프트웨어 렌더링 화면을 돌린다.

### Agent Armada와 Token Pool

Olo Agent Armada는 Claude Code, Codex, Antigravity,
Pi의 지속적인 에이전트 트리를 로컬이나 원격 Linux 호스트에서 돌린다.
통신은 양자 내성 CNSA 2.0 QUIC 위에서 하고, 이어서
재개할 때마다 살아 있는 대화 ID를 확인한 뒤 프롬프트를 보낸다.
`/fork`는 Adopt Tree를 누를 때까지 읽기 전용으로 열린다.
Token Pool은 Claude와 ChatGPT 구독을 모아,
모델별 한도를 지키면서 가장 먼저 만료되는 할당량부터 쓴다.
프로젝트 Vault는 비밀번호와 SSH 키를 에이전트가 거치도록
하되 대화 기록에 노출하지 않고 헤드리스 화면에 직접 입력하게 한다.
Agent Armada는 Olo 없이 Linux Wayland 데스크톱용 AppImage로도 쓸 수 있다.

### 측정

사이트는 유휴 상태의 낭비를 줄인 수치를
릴리스 빌드에서 재어 커밋 로그에 남긴다고 한다.
유휴 Calendar는 10초당 프레임이 4~10개에서 0개로,
유휴 Agent Screen의 CPU는 1.9%에서 0.1%로,
5K 전체 화면 창의 GPU 메모리는 244MiB에서 44MiB로 줄었다고 적는다.
기준은 다른 툴킷과의 비교가 아니라 120Hz의 프레임 예산(8.3ms)과
입력에서 화면까지의 지연 같은 하드웨어 예산이다.

## 앱

앱 24개는 같은 컨트롤과 단축키, 테마를 공유한다.
Terminal은 별도 데몬(`olo-termd`)에서 셸을 돌려 새로
고침이나 업그레이드에도 셸이 죽지 않고,
Git 워크트리를 만들고 풀 리퀘스트 검사 결과를 탭에 배지로 보여 준다.
StyledEdit은 BeOS처럼 스타일을 파일 속성에 저장하고,
.docx, .odt, .rtf, HTML, Markdown을 열고 저장한다.
Passwords는 XChaCha20-Poly1305로 암호화한 로컬 저장소이며
1Password 동기화를 선택할 수 있다.
Phone은 Bluetooth 프로필(MAP, PBAP, ANCS, HFP)을 구현하고,
Telegram은 MTProto를 순수 Rust로 구현한다.
OS Updates는 dnf CLI를 감싸지 않고 DNF5 데몬과 직접 통신하며,
DiskBackup은 바뀐 FastCDC 청크만 zstd로 압축해 백업한다.
그 밖에 Calendar, To-Do, Weather, Activity Monitor,
Log Viewer, DriveSetup, DiskUsage, Speed Test, Kache가 있다.

## 설치

Fedora 44나 45 Workstation에서 릴리스의 설치 프로그램(`olo-installer-x86_64`)을
내려받아 실행하면 의존성을 설치하고 Olo를 내려받아 검증한다.
로그인할 때마다 Olo와 GNOME 중에서 고르고,
업그레이드는 트레이의 버튼으로 창을 연 채 제자리에서 한다.
소스에서는 저장소를 받아 `tools/setup.sh`로 빌드한다.
개발과 시험은 주로 Lenovo ThinkPad P1 Gen 9의 Fedora에서 했으며, 다른
하드웨어에서는 기능 키나 터치패드 같은 곳에서 거친 부분을 예상하라고 안내한다.
`olo-hardware` 스킬로 코딩 에이전트가 기기를 점검하고
빠진 지원을 직접 만들게 할 수도 있다.

## 분석

### 에이전트가 읽는 UI를 구조로 설계한다

보통 컴퓨터 사용 에이전트는 화면 이미지에서 위치를 추정한다.
Olo는 창마다 이름 붙은 컨트롤 트리를 데스크톱 쪽에서 제공해 에이전트가
이름으로 읽고 누르게 하며, 같은 구조를 사람 화면과 나란히 둔다.
이 설계는 “사람과 에이전트가 같은 UI의 두 독자”라는 전제 위에 있고,
접근성 트리가 하는 일을 에이전트에도 열어 준 것으로 읽을 수 있다.

### BeOS의 규칙을 현대 도구로 다시 쓴다

노란 탭, 창마다의 메뉴 막대, 공간적 폴더,
속성에 저장하는 스타일은 BeOS의 규칙이다.
그 위에 Agent Armada와 Token Pool 같은
에이전트 도구를 같은 데스크톱 쉘에 넣었다.
복고풍 모양은 그대로 두고 일하는 방식의 중심을 에이전트에게 옮긴 구성이다.

## 비평

### 장기 지원이 가장 큰 질문이다

gupti는 바이브 코딩으로 만든 프로젝트들의
공통 문제가 장기 지원이라고 적었다.[^gupti]
저자는 이 프로젝트가 처음부터 자신이 쓰려고 만든 것이고,
매일 쓰는 환경에서 불편한 점을 에이전트로 고치거나 더한다고 밝혔다.
마음에 안 들면 포크해서 에이전트로 자기만의
데스크톱으로 키우라는 것이 저자의 안내다.[^benlm]
유지보수의 주체가 한 사람과 그의 에이전트라는 점이 지속성의 불확실성이다.

### 아이콘의 선이 BeOS와 다르다는 아쉬움

GeekNews의 xguru는 BeOS 팬으로서 아이콘 선이 얇고
각져 아쉽지만 그래도 예쁘다고 적었다.[^xguru]
BeOS 룩을 내세운 프로젝트가 원본의 시각 세부와 비교되는 지점이다.

### 소개 글의 문장 품질이 신뢰를 깎는다

torginus는 AI 마케팅 문구가 일반적이고 뻔해서, 첫인상의 다섯 문장을
직접 쓰지 못했다면 정성이 들어갔다고 설득하기 어렵다고 했다.[^torginus]
_fw는 “프레임 예산 8.3ms를 DeskCalc의 합이 정한다” 같은 문장이 이해되지 않아
수많은 다른 데스크톱 대신 이것을 써야 할 이유를 못 보겠다고 적었다.[^_fw]
bscphil은 화면 전환이 매끄러운 스크린샷을 칭찬하면서도
Claude식 문체가 거슬린다고 했다.[^bscphil]
사이트의 측정 수치는 공개 커밋에 연결되어 있지만,
문장이 모호하면 그 수치가 전달되지 않는다.

### 측정의 기준이 자기 자신이다

성능 수치는 120Hz 프레임 예산과 같은 하드웨어 기준에 대한 것이고,
다른 툴킷이나 데스크톱과의 비교는 하지 않는다고 사이트가 밝힌다.
그래서 “GNOME이나 KDE 대비 얼마나 가벼운가”에는 답이 없다.
한 대의 노트북에서 주로 시험했다는 점도 일반화의 한계다.

## 인사이트

### 취향의 데스크톱을 에이전트와 함께 키우는 방식

저자는 자신이 원하는 데스크톱이 없어서 만들었고,
에이전트가 고치고 더한다고 했다.[^benlm]
같은 스레드에서 coolsunglasses도 Haiku와 BeOS에서 영감을 받은
Linux 데스크톱 환경 Aizome을 만들었다고 소개했다.[^coolsunglasses]
특정 미학을 가진 데스크톱을 개인이 에이전트의 도움으로 만드는 비용이
낮아졌다는 신호이고, 질문은 그 결과물을 누가 오래 맡느냐로 옮겨 간다.

### 90년대 UI에 대한 향수와 일관성

abraxas는 90년대가 표준 컴포넌트가 앱 전반에 통했던 정점이었고,
데스크톱 소프트웨어가 웹사이트가 되면서 나빠졌다고 했다.[^abraxas]
richee는 macOS에서 앱 메뉴가 화면 맨 위에만 있는 것이 큰 화면에서 불편하다며
창마다 메뉴를 두는 방식을 반겼다.[^richee]
Olo가 끌어내는 반응은 기능보다 일관성과
창 단위 메뉴 같은 오래된 UI 규칙에 대한 것이다.

---

[^gupti]: <https://news.ycombinator.com/item?id=50830121>

[^benlm]: <https://news.ycombinator.com/item?id=50830955>

[^torginus]: <https://news.ycombinator.com/item?id=50830925>

[^_fw]: <https://news.ycombinator.com/item?id=50829675>

[^bscphil]: <https://news.ycombinator.com/item?id=50829798>

[^coolsunglasses]: <https://news.ycombinator.com/item?id=50829925>

[^abraxas]: <https://news.ycombinator.com/item?id=50829660>

[^richee]: <https://news.ycombinator.com/item?id=50829842>

[^xguru]: <https://news.hada.io/topic?id=38700#cid71426>
