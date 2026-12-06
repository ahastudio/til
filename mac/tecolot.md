# Tecolot: macOS 네이티브 터미널

<https://tecolot.com/>

<https://github.com/migueldeicaza/tecolot>

HN 토론: <https://news.ycombinator.com/item?id=50309288> (3점, 3개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos> (54점, 32개 댓글)

GN 토론: <https://news.hada.io/topic?id=38250>

## 소개

Tecolot은 SwiftUI, AppKit, SwiftTerm, CoreText,
Metal로 만든 macOS 터미널 에뮬레이터다.
이름은 나와틀어로 올빼미를 뜻하는 tecolotl에서 왔다고 개발 쪽이 밝힌다.
여러 워크스페이스, 분할 패널(pane), 오래 도는 도구,
로컬과 원격 SSH의 지속 세션을 다루는 데 초점을 둔다고 소개한다.
macOS 15.5 이상에서 돌아가고,
서명과 공증을 거친 빌드를 배포하며, MIT 라이선스다.
안정(Stable)과 프리뷰(Preview) 두 채널이 있다.

사이트는 소스 저장소를 GitHub에 공개해 링크한다.
저장소는 Swift로 작성되어 2026년 8월 7일에 만들어졌고,
2026년 12월 4일 기준 별 150개, 포크 13개, 열린 이슈 38개다.
마지막 푸시는 2026년 12월 3일이다.

## 주요 기능

### 탭 그룹과 패널 카드

탭 막대는 위, 왼쪽, 오른쪽 세 위치 중에서 고르고 ⇧⌘S로 바꾼다.
탭은 이름 붙인 그룹으로 묶으며, 창을 닫아도 그룹이 백그라운드에 남는다.
패널은 둥근 카드로 보이고, 실행 중인 프로그램의 아이콘(Claude,
Codex, Git, Node, Bun, Python 등)이 머리글에 붙는다.
분할은 네 방향이며 구분선은 터미널 셀 한 칸 단위로
조절하고, 패널 하나만 확대할 수도 있다.

### 프로그램 활동 표시

빌드, 테스트, coding agent처럼 오래 걸리는
작업을 모든 탭과 백그라운드 그룹에 걸쳐 추적한다.
Activity 팝오버(⌘.)는 패널을 Needs attention, Failed, Working,
Finished로 나눠 보여 주고 한 번에 해당 패널로 이동한다.
OSC 9;4 시퀀스로 진행률 막대를 탭에 그린다.

### 지속 세션과 원격 SSH

로컬 지속 탭(⌥⌘T)은 도우미 데몬 tecolot-sessiond가 받쳐서
패널을 닫거나 앱을 종료해도 셸이 살아 있다.
원격 SSH 세션(⇧⌥⌘T)은 호스트별로 연결을 공유하고
네트워크가 끊기거나 맥이 깨어나면 다시 연결한다.
원격 호스트에 도우미 바이너리를 설치하기 전에 먼저 묻는다.
Session Browser에서 실행 중인 세션을 보고 붙이거나 종료한다.
창 그룹, 창 위치, 작업 디렉터리,
스크롤백(scrollback) 스냅샷은 재시작 뒤에도 복원된다.
프로그램 재개는 Off, Ask, Automatic 정책이 있고 root 실행은 기본으로 막는다.

### 키보드 작업

명령 팔레트(⇧⌘P)는 명령, 그룹, 탭, 설정 페이지를 퍼지 검색한다.
Insert Path(⌃⌘I)는 커서 위치에 뜨는 파일 브라우저로,
고른 경로를 셸 이스케이프해서 커서에 넣는다.
OSC 133 표식으로 이전, 다음 셸 프롬프트로 ⌘↑, ⌘↓ 점프한다.

### 프로필과 테마

설정은 별도 설정 파일 문법 대신 검색 가능한 macOS 설정 창에 있고,
프로필은 JSON으로 내보낸다.
테마는 141개(어두운 것 109개, 밝은 것 32개)가 들어 있다.
⌃⌘T로 Strips, Grid, 2D 색상 지도, 3D 색 공간 네 가지 보기로 탐색한다.
iTerm2 .itermcolors와 JSON 테마를 가져오고 팔레트를 편집할 수 있다.

### 터미널 호환성

VT100, Xterm, VT500 에뮬레이션, Unicode 18 폭 표,
아랍어와 히브리어 BiDi, 24비트 TrueColor, Kitty 키보드 프로토콜,
Sixel과 iTerm2와 Kitty 인라인 그래픽, OSC 8 하이퍼링크를 지원한다고 한다.
셸 통합은 Zsh, Fish, Nushell, Elvish, Bash에서 자동으로 적용된다.
렌더링은 기본이 Metal이고 Core Graphics가 대체 경로다.

## 성능 수치

개발 쪽은 2026년 11월 18일에 Mac Studio(M3 Ultra)에서
vtebench로 측정한 표를 싣는다.
조건은 100×37 셀, SF Mono 13pt, 3초 실행 세 번의 중앙값이다.
SwiftTerm 열은 Tecolot 자체가 아니라 같은 엔진과 Metal 렌더러를 쓰는
샘플 앱 MacTerminal의 릴리스 빌드이고, 비교 대상은 Ghostty 1.4.1 팁이다.

| 구분                       | SwiftTerm | Ghostty | 비율 |
| -------------------------- | --------- | ------- | ---- |
| 12개 워크로드 합계         | 101.0ms   | 97.2ms  | 1.04 |
| scrolling_fullscreen       | 3.6ms     | 5.9ms   | 0.61 |
| scrolling                  | 11.4ms    | 13.3ms  | 0.86 |
| scrolling_top_small_region | 14.0ms    | 12.0ms  | 1.16 |
| unicode                    | 4.0ms     | 3.7ms   | 1.07 |

전체 합계는 Ghostty가 4% 빠르다.
전체 화면 스크롤은 SwiftTerm이 39%, 일반 스크롤은 14% 빠르고,
스크롤 영역 워크로드는 Ghostty가 14에서 16%, 유니코드는 7% 빠르다고 한다.
나머지는 2% 이내이다.
사이트는 이 값이 PTY 쓰기와 터미널 처리량이며 시작 시간,
프레임 지연, 전력 사용은 측정하지 않았다고 밝힌다.

## 만든 이유와 배포

개발 쪽은 SwiftTerm을 실제 macOS 앱에서 매일 써 보려고 시작했다고 말한다.
Apple Terminal.app의 네이티브 동작, GNOME Terminal에서 배운 시각적 프로필 관리,
Rex에서 영감을 받은 패널 카드와 사이드바와 프로그램 활동 표시를 합쳤다고 한다.
Lobste.rs에서 Ghostty 개발자 mitchellh는 Tecolot의 작성자가 SwiftTerm의
관리자이자 Mono와 GNOME을 시작한 Miguel de Icaza라고 소개했다.[^mitchellh]
mitchellh는 둘이 터미널 성능 개선을 두고 서로 의견을
주고받았기에 별개 코드베이스인데도 벤치마크가 비슷하다고 말했다.
또 Ghostty가 그 뒤 더 빨라졌으니 다시 측정해 보라고 권하고, 자신이 공동 창업한
회사의 터미널 Rex의 기능과 인터페이스 요소가 Tecolot에 들어왔다고 밝혔다.
일반 로컬 셸은 프로세스 안에서 바로 돌려 처리량을
확보하고, 지속 세션만 도우미 데몬을 거친다.
DMG는 GitHub Releases에서 받으며 Sparkle로 자동 업데이트한다.
프리뷰는 Tecolot Preview.app이라는 별도 앱으로,
설정과 세션 디렉터리와 업데이트 피드가 분리되어 나란히 설치된다.
충돌 보고서는 설정에서 직접 열어 볼 때만 보내며
홈 디렉터리 경로는 제출 전에 가려진다.

## 비평

성능 표는 개발 쪽이 직접 측정한 값이며, 한 대의 장비와 한 가지 폰트,
하나의 터미널 크기에서 나온 결과다.
비교 대상도 Tecolot이 아니라 샘플 앱이어서,
탭과 패널 카드와 활동 추적을 얹은 실제 앱의 처리량은 표에 나오지 않는다.
Ghostty는 팁 빌드와 비교했고 설정이 같은지는 밝혀지지 않았다.
시작 시간, 입력 지연, 전력은 측정 범위에서 빠져 있어서
일상 체감과의 관계는 이 표만으로는 알 수 없다.
Hacker News에서 bradknowles도 이 분야의 다른 터미널과 깊이
비교한 자료와 벤치마크가 있는지 궁금해했다.[^bradknowles]

기능 목록은 풍부하지만 대부분 개발 쪽의 설명이며
재현할 근거가 따로 제시되지 않는다.
또한 저장소가 2026년 8월에 만들어진 새 프로젝트여서
열린 이슈 38개가 보여 주듯 안정성은 아직 쌓이는 중이다.
지속 세션이 tmux를 대체한다는 주장은 원격 도우미 설치를 허용해야 성립하고,
도우미가 없는 호스트에서의 동작은 설명되지 않는다.
macOS 15.5 이상 전용이라 이전 버전 사용자는 쓸 수 없다.

### 랜딩 페이지와 사용 체감

같은 Lobste.rs 스레드에서 상당수 댓글은 기능보다 홍보 페이지의 구성을 지적했다.
tcard는 저장소 README가 랜딩 페이지보다 더 나은 소개라고
적었고,[^tcard] misty는 이후 사이트가 README에
가깝게 전면 개편되어 개념이 이해되도록 바뀌었다고 전했다.[^misty]
사용 체감에 관해서는 citbl이 Ghostty보다 자원을 더 쓰지만
설정이 쉽고 만족스럽다고 썼다.[^citbl]
joshka는 Terminal.app이 터미널 프로토콜 구현이 늦고
24비트 색도 macOS Tahoe에야 지원했다며, coding agent 같은 현대 TUI 앱이
의존하는 기능이 Tecolot의 호환성 목록과 겹친다고 설명했다.[^joshka]

---

[^bradknowles]: <https://news.ycombinator.com/item?id=50322483>

[^mitchellh]: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos#c_qbmt8i>

[^tcard]: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos#c_gl7kyu>

[^misty]: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos#c_o2agqv>

[^citbl]: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos#c_bdjwnd>

[^joshka]: <https://lobste.rs/s/ayjx8b/tecolot_native_terminal_for_macos#c_wav8ix>
