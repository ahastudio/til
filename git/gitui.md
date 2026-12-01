# GitUI

<https://github.com/gitui-org/gitui>

HN 토론: <https://news.ycombinator.com/item?id=38905019> (405점, 105개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=32864036> (187점, 90개 댓글)

GN 토론: <https://news.hada.io/topic?id=12745>

## 소개

GitUI는 Rust로 만든 git용 터미널 UI(TUI)다.
Stephan Dilly(extrawurst)가 시작했고 MIT 라이선스이며, 저장소는 현재
gitui-org 조직에 있다.
GitHub API의 `homepage`는 비어 있고 Cargo 매니페스트의 `homepage`도 저장소
주소를 가리켜서 별도의 프로젝트 사이트는 없다.
README가 사실상의 소개문이며, 저장소의 별은 2만 2천 개를 넘는다.

README의 동기는 다음과 같다.
저자는 작업의 대부분을 터미널에서 하지만 index, commit, diff, stash, blame, log
같은 일에는 git GUI를 자주 썼다.
그런데 널리 쓰이는 GUI는 거대한 저장소에서 느려지거나 멈춘다는 것이다.
GitUI는 GUI의 사용감을 터미널 안에서 이식성, 속도와 함께 주려는 도구다.

README는 아직 베타이며 개인 용도로는 상당히 안정적이라고 적는다.
설치는 Homebrew(`brew install gitui`), Arch(`sudo pacman -S gitui`),
Fedora(`sudo dnf install gitui`), winget, Scoop, Chocolatey, Nix, Termux, conda
등
패키지 관리자 대부분으로 되고, 릴리스 바이너리는 Linux(musl 정적 링크)와 macOS,
Windows용이 있다.
소스에서는 `cargo install gitui --locked`로 설치하며 최소 Rust 버전은 1.88이다.
`gitui -l`로 로그를 켜면 운영체제별 캐시 경로에 `gitui.log`가 남는다.

## 주요 기능

README의 기능 목록은 다음과 같다.

| 기능             | 내용                                                                |
| ---------------- | ------------------------------------------------------------------- |
| 키보드 전용 조작 | 빠르고 직관적이며 상황에 맞는 도움말이 나와 단축키를 외울 필요 없음 |
| 커밋             | 확인, 커밋, amend, 훅(pre-commit, commit-msg 등) 실행               |
| 스테이징         | 파일, hunk, 줄 단위로 stage, unstage, revert, reset                 |
| stash            | 저장, pop, apply, drop, 내용 확인                                   |
| 원격             | push와 fetch                                                        |
| 브랜치 목록      | 생성, 이름 변경, 삭제, checkout, 원격 브랜치                        |
| 로그             | 탐색과 검색, 커밋의 diff 확인                                       |
| 비동기 git API   | 반응성을 유지하는 비동기 처리                                       |
| 서브모듈         | 지원                                                                |
| gpg 서명         | 알려진 제약이 있는 상태로 지원(README가 이슈 97을 안내)             |

단축키와 색상 테마는 설정할 수 있고, `vim` 방식의 키 설정 방법은 별도 문서가
있다.
밝은 터미널과 어두운 터미널 양쪽에서 자동으로 맞춰 동작한다고도 한다.

## 분석

### 속도와 메모리를 출발점으로 삼은 설계

GitUI의 주장은 기능이 아니라 규모에서 출발한다.
README는 RustBerlin 발표를 위해 lazygit, tig, gitui로 900k개 넘는 커밋의 Linux
저장소를 파싱한 결과를 표로 싣는다.
gitui는 24초와 0.17GB로 멈춤과 충돌이 없었고, lazygit은 57초와 2.6GB에 멈춤과
간헐적 충돌이 있었으며, tig는 4분 20초와 1.3GB에 간헐적 멈춤이 있었다고 한다.
바이너리 크기는 gitui 10MB, lazygit 25MB, tig 0.6MB로 tig가 가장 작다.
이 표는 저자가 직접 만든 비교이며 측정 환경과 버전은 표에 나와 있지 않다.

### 비동기 git API와 Rust

기능 목록의 비동기 git API는 같은 방향의 구현 선택이다.
거대한 저장소에서도 화면이 멈추지 않게 하려는 목표를 처음부터 구조에 넣은
것이다.
Rust로 쓰여 단일 바이너리로 배포되고, 배지는 `unsafe`가 금지되어 있다고
표시한다.

### 로드맵이 보여 주는 범위

1.0 이전의 목표로 README는 로그 탭의 브랜치 구조 시각화와 인터랙티브 리베이스를
든다.
README는 현재 이 도구가 git 셸을 완전히 대체하지는 못하며 둘이 함께 쓰일 때
잘 맞는다고 쓰고, 우선순위는 셸에서 하기 짜증나는 일(stash, 줄과 hunk
스테이징)에
있다고 밝힌다.
따라서 범위는 lazygit보다 좁고, 저자도 이를 한계 항목에 적는다.
README의 알려진 한계에는 sparse 저장소 미지원, https용 `credential.helper`를
명시적으로 설정해야 하는 점, git-lfs 미지원이 있다.

## 비평

### 비교표는 저자 측정이다

벤치마크는 도구 제작자가 경쟁 도구와 자신을 비교한 표이며, 측정에 쓴 버전과
하드웨어가 표에 없다.
수치는 발표 시점의 것으로 읽어야 하고, 이후 버전에서 같은 결과가 나오는지는
표에서
알 수 없다.
세 도구는 기능의 폭이 달라서 같은 조건의 파싱 시간이 곧 작업 효율을 뜻하지도
않는다.

### 큰 저장소에서 GUI가 느리다는 전제

README의 출발점은 인기 있는 git GUI가 거대한 저장소에서 멈춘다는 경험이다.
HN의 pama는 그런 현상을 자신은 Magit이나 pyright에서 깊은 디렉터리 트리가
.gitignore에
들어가지 않은 경우에만 보았다고 하며 이 전제에 의문을 표했다.[^pama]
lolinder도 IntelliJ의 git UI가 충분히 빠르다며 외부 GUI에 문제가 있을지
의아해했다.[^lolinder]
README의 비교는 Magit이나 IDE 통합 UI를 대상으로 하지 않아서 이 이견에 답하지
않는다.

### 베타 상태와 기능 범위의 간극

README가 스스로 베타라고 밝히고 인터랙티브 리베이스가 1.0 로드맵에 있다는 점은,
리베이스 중심의 흐름에는 아직 맞지 않는다는 뜻이다.
설치 목록의 폭에 비해 기능의 범위는 좁고, 저자는 취미 프로젝트라 도움이
필요하다고 쓴다.
공동 유지보수자를 모집하는 안내도 있어 장기 유지보수의 규모는 문서에서 알 수
없다.

## 인사이트

### 같은 영역에서 무엇을 기준으로 고르는가

README는 영감의 출처로 lazygit, tig, GitUp, git-brunch를 든다.
lazygit이 기능의 폭을 기준으로 삼는다면 GitUI는 응답성과 메모리를, tig는 가벼운
바이너리를 기준으로 삼는다.
도구를 고르는 질문은 일상의 저장소가 얼마나 크고 어떤 작업이 가장 잦으냐이며,
거대한 저장소에서 스테이징과 커밋 위주로 쓴다면 GitUI의 설계가 맞는 영역이다.

### lazygit에서 옮겨 올 이유

HN에서 jonwest는 영감의 출처인 lazygit에 무엇이 부족해 새 프로젝트가 필요했는지
물었고,[^jonwest]
NERD_ALERT는 lazygit을 매일 쓰는 사용자로서 몇 달 전 써 보았을 때 lazygit에 없는
기능이 없었고 완성도 높은 도구를 Rust로 다시 쓴 것으로 보인다고
답했다.[^NERD_ALERT]
eterps의 같은 질문에는 lillecarl이 두 도구를 거의 동시에 알았고 gitui의 속도에
익숙해져 남았으며, 파일, hunk, 줄 스테이징을 지원해 스테이징에 주로 쓴다고
답했다.[^lillecarl]
선택의 근거가 기능의 폭이 아니라 속도와 취향이라는 점은 README의 주장과 맞는다.

### 단일 바이너리와 키 설정의 의미

별도 런타임 없이 하나의 바이너리로 배포되고 키와 색을 설정 파일로 바꿀 수 있어서
서버나 컨테이너, 개인 설정 저장소에 넣어 두기 쉬운 형태다.
`vim` 방식 키 설정을 문서로 제공하는 것은 같은 사용자층을 겨냥한 선택으로
읽힌다.

---

[^pama]: <https://news.ycombinator.com/item?id=38905289>

[^lolinder]: <https://news.ycombinator.com/item?id=38906569>

[^jonwest]: <https://news.ycombinator.com/item?id=38905368>

[^NERD_ALERT]: <https://news.ycombinator.com/item?id=38905388>

[^lillecarl]: <https://news.ycombinator.com/item?id=32882947>
