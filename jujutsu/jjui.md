# jjui

<https://idursun.github.io/jjui/>

<https://github.com/idursun/jjui>

HN 토론: <https://news.ycombinator.com/item?id=44093334> (232점, 56개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/myqawl/jjui_text_user_interface_tui_for_jujutsu> (25점, 13개 댓글)

GN 토론: <https://news.hada.io/topic?id=21217>

## 소개

jjui는 Git과 호환되는 버전 관리 시스템 Jujutsu(jj)를 위한 터미널 UI다.
Go로 만들었고 MIT 라이선스이며, 최신 릴리스는 2026-11-26의 v0.10.14다.
공식 문서 사이트는 jj의 가장 흔한 워크플로를 키보드 중심의 대화형 화면으로
감싸서 명령 문법을 외우지 않고 저장소를 탐색하고 조작하게 하는 도구라고
소개한다.
README는 제작자가 자신의 필요에 맞춰 만들었고 필요할 때마다 기능을 더하며 기능
요청과
기여를 받는다고 쓴다.

호환되는 jj의 최소 버전은 v0.47 이상이다.
README의 안내문은 `main` 브랜치에 v0.10.14 이후의 아직 릴리스되지 않은 파괴적
변경이 있다고 알린다.
텍스트 오브젝트, git 메뉴를 대체하는 remotes 줄, 북마크 창 제거, Lua API와 키
바인딩의 변경이 그 내용이며, 문서는 최신 릴리스 기준이다.
`main`에서 설치하면 사용자 정의 바인딩과 Lua 스크립트를 고쳐야 할 수 있다.

설치는 WinGet(`winget install IbrahimDursun.jjui`), Scoop, Homebrew(`brew
install jjui`),
Arch의 AUR(`paru -S jjui-bin`), Nix(`nix run nixpkgs#jjui`), `go install
github.com/idursun/jjui/cmd/jjui@latest`, 미리 빌드된 바이너리, 소스 빌드로 할
수 있다.
Unix에서는 `kill -USR1 <jjui-pid>`로 재시작 없이 테마 파일을 다시 읽는다.
이 신호는 `config.toml`이나 Lua 스크립트는 다시 읽지 않는다.

## 주요 기능

문서 사이트와 README가 소개하는 기능은 다음과 같다.

| 기능          | 동작                                                                |
| ------------- | ------------------------------------------------------------------- |
| 리비전 그래프 | 메인 화면에서 이동하며 diff 미리보기 창으로 확인                    |
| revset 입력   | 자동 완성과 시그니처 도움말을 보면서 revset 변경                    |
| rebase        | 리비전이나 브랜치를 리비전 트리에서 고른 다른 리비전 위로 옮김      |
| squash        | `S`, 다음 리비전이 자동 선택되고 `j`와 `k`로 변경                   |
| 상세 보기     | `l`로 리비전 세부 화면, 파일 `r`로 복원, `s`로 분할, `d`로 diff     |
| 그 밖의 작업  | `n` 새 리비전, `D` 설명 편집, `a` abandon, `A` absorb, `e` edit     |
| 북마크        | 선택한 리비전으로 이동, 생성, 삭제, 추적, push                      |
| op log        | `o`로 전환, `r`로 선택한 작업 복원                                  |
| evolog        | `v`로 리비전의 변천 이력                                            |
| 미리보기      | `p`, 리비전은 `jj show`, 파일은 `jj diff`, 작업은 `jj op show` 출력 |
| 되돌리기      | `u`로 마지막 변경 취소, `U`로 다시 실행                             |
| git           | `g`로 fetch와 push                                                  |
| 명령 실행     | `:`로 jj 명령, `$`로 셸 명령을 화면을 떠나지 않고 실행              |
| 탐색          | 퍼지 파일 찾기, 리비전 목록 검색, `f`로 ace jump                    |

문서는 rebase, squash, absorb, split, duplicate, revert, set parents, abandon을
상호작용 방식으로 쓸 수 있다고 설명하며, 시작점과 대상을 눈으로 고른 뒤 확정하는
방식이다.

## 설정과 확장

설정은 TOML 파일로 한다.
전역 설정은 Linux와 macOS에서 `~/.config/jjui/config.toml`, Windows에서
`%AppData%/jjui/config.toml`이고, `jjui --config`로 편집기에서 연다.
저장소 루트의 `.jjui/config.toml`은 전역 설정을 덮어쓰며,
`JJUI_CONFIG_DIR`을 주면 그 디렉터리의 파일이 전역과 저장소 설정을 대신한다.
리비전 로그의 템플릿과 revset, 일괄 로딩(기본 50개 단위), abandon 시 북마크
유지,
미리보기 창의 위치와 폭, op log의 제한(200)이 설정 항목이다.

jjui는 jj를 호출하기 전에 `JJUI` 환경 변수를 설정한다.
jj의 조건부 설정에 이 변수를 쓰면 jj를 셸에서 쓸 때와 jjui 안에서 쓸 때 다르게
동작시킬 수 있고, 문서의 예는 jjui에서만 diff 포매터를 `delta`로 바꾸는 것이다.
이 설정은 jjui의 `config.toml`이 아니라 jj의 설정에 넣는다.

기능은 사용자 정의 동작으로 확장한다.
`[[actions]]`에 이름과 Lua 코드를 쓰고 `[[bindings]]`에서 키와 범위(scope)에
묶는다.
Lua API는 `flash(...)` 같은 헬퍼와 `revisions`, `revset`, `context` 테이블을
제공하며, `context.change_id()`와 `context.checked_commit_ids()` 같은 읽기 전용
함수가 현재 선택된 항목을 알려 준다.
`jjui --install-lua-types`로 LuaLS 자동 완성용 타입을 설치할 수 있고,
`~/.config/jjui/plugins/`의 Lua 모듈은 `require`로 불러온다.
테마는 내장 테마를 고르거나 색 키를 개별로 바꾼다.

## 분석

### jj의 개념을 화면에 올린 도구

jjui의 기능 목록은 git이 아니라 jj의 개념을 따라간다.
리비전 그래프, revset, op log, evolog, absorb, 북마크가 그것이다.
op log 화면에서 `r`로 작업을 복원하고 `u`로 마지막 변경을 취소하는 방식은 jj의
작업 단위 되돌리기를 키 하나로 옮긴 것이다.
Git 위에 얹는 TUI가 git의 명령을 화면으로 가져오는 것과 달리, jjui는 jj가 이미
가진
모델을 눈으로 보고 고르게 하는 도구다.

### 호출하는 명령을 보여 주는 설계

미리보기 창은 선택 항목에 따라 `jj show`, `jj diff`, `jj op show`의 출력을
보여 주고, `:`와 `$`로 jj와 셸 명령을 그대로 실행하게 한다.
Lobste.rs의 nwjsmith는 jujutsu_lib를 쓰는 프로젝트의 목록이 있는지 물으면서 자신이 본 UI는 jjui를 포함해 모두 jj를 셸로 호출하는 방식이라고 썼다.[^nwjsmith]
화면의 동작이 jj 명령에 대응한다는 점을 숨기지 않으므로, 사용자는 화면에서 하던
일을 나중에 명령행에서 같은 이름으로 할 수 있다.

### 확장 가능성이 큰 설정 구조

전역과 저장소별 설정, 환경 변수로 지정한 설정 디렉터리, Lua 동작과 플러그인을
계층으로 두었다.
단순한 키 변경은 `config.toml`에서, 조건 분기와 jj 명령 호출이 필요한 워크플로는
Lua에서 한다.
설정이 코드에 가까운 만큼 릴리스 사이의 변경이 사용자 설정을 깨뜨릴 수 있고,
README의 `main` 브랜치 안내가 그 위험을 직접 경고한다.

## 비평

### 파괴적 변경이 설정을 따라온다

README는 `main`에 키 바인딩과 Lua API의 파괴적 변경이 있다고 알리고, 문서
사이트에는
v0.10으로 옮기는 `migrating` 페이지가 따로 있다.
0.x 버전의 도구가 설정 언어를 공개하고 이를 바꾸는 것은 자연스럽지만, 설정과
스크립트를
많이 쌓은 사용자일수록 갱신 비용을 치르게 된다.

### 제작자 본인의 필요가 기준이다

README는 제작자가 자신의 필요에 맞춰 만들었다고 밝힌다.
기능 요청을 받는다고 쓰지만, 우선순위가 제작자의 워크플로에 있다는 뜻으로
읽힌다.
jj의 다른 워크플로를 쓰는 사용자는 Lua 확장으로 직접 메워야 할 수 있다.

### jj에 대한 의존

jjui는 jj가 있어야 쓸 수 있고 호환되는 최소 버전이 v0.47로 명시되어 있다.
최소 버전이 명시되어 있어 오래된 jj를 쓰는 환경에서는 jjui를 쓸 수 없고, 두
도구의
버전을 함께 관리해야 한다.

### 다른 jj 도구와의 비교는 사용자 증언이다

HN의 mtndew4brkfst는 Magit을 십 년 가까이 쓴 사용자로서 시도한 jj TUI 가운데
jjui가 가장
낫다고 했다.
반응이 빠르고 키가 직관적이며 안정적이지만, 둘러싼 zellij나 터미널 창의 크기를
바꾸면
어색하게 동작한다는 점을 덧붙였고, lazyjj는 느리고 충돌이 잦았다고
비교했다.[^mtndew4brkfst]
dcre는 다른 jj TUI가 어색했지만 이 도구는 `jj log` 출력을 그대로 대화형으로 만든
느낌이라고
썼다.[^dcre]
이 평가는 개별 사용자의 경험이며, 비교 대상의 버전과 환경은 댓글에서 알 수 없다.
GeekNews의 gera1d는 jj로 옮긴 지 두 달쯤 되었고 jjui가 나오면서 CLI의 불편이
사라졌으며,
원격 push는 git 저장소로 하겠지만 git으로 돌아갈 일은 없을 것 같다고
했다.[^gera1d]

## 인사이트

### Git TUI와 같은 질문이 jj에서도 반복된다

lazygit, gitui, gitu 같은 Git TUI가 스테이징, 리베이스, 로그 탐색을 화면으로
가져왔다면 jjui는 같은 일을 jj의 모델로 한다.
jjui의 메인 화면은 파일 목록이 아니라 리비전 그래프다.
도구를 고르는 질문은 같지만 화면이 붙잡는 단위가 다르다는 점이 jjui의 설계에
나타난다.

### 오버레이 UI를 두고 갈리는 입장

Lobste.rs의 gasche는 기존 프로그램 위에 얹는 UI가 늘어나면 사용자층이 갈라지고 원래
프로그램이 UI에 투자할 이유가 줄어든다고 보았다.[^gasche]
gulbanana는 대부분의 jj 개발자가 TUI나 GUI를 본 프로젝트의 범위 밖으로 본다고
답했고, 커뮤니티
디스코드에서는 고품질 명령행 인터페이스에 집중하려 한다는 합의가 있었으며
Google에서 후원하는
일부 개발자는 대안 클라이언트를 위한 RPC 데몬에 관심이 있다고
설명했다.[^gulbanana-scope][^gulbanana-discord]
이는 jjui 같은 도구가 jj의 바깥에서 자라는 구조가 jj 쪽의 방침과 맞닿아 있음을
보여 준다.
cube2222는 CLI에 만족하고 fish의 자동 완성도 충분하지만 CLI가 불편한 사람에게는
이 TUI가
좋아 보인다고 썼다.[^cube2222]

### 화면과 명령의 관계는 학습 경로다

jjui가 jj 명령과 대응하는 구조는 초보자가 화면으로 시작해 명령으로 옮겨 가는
경로를 만든다.
반대로 jj를 이미 쓰는 사람에게는 반복 작업을 키 한 번으로 줄이는 용도다.
어느 쪽이든 jj의 개념(revset, op log)을 알아야 화면이 의미를 가진다는 점은 TUI가
개념 학습을 대신하지 못한다는 것을 보여 준다.

---

[^mtndew4brkfst]: <https://news.ycombinator.com/item?id=44097328>

[^dcre]: <https://news.ycombinator.com/item?id=44097478>

[^cube2222]: <https://news.ycombinator.com/item?id=44095764>

[^nwjsmith]: <https://lobste.rs/s/myqawl/jjui_text_user_interface_tui_for_jujutsu#c_dvhaew>

[^gasche]: <https://lobste.rs/s/myqawl/jjui_text_user_interface_tui_for_jujutsu#c_rsi2ip>

[^gulbanana-scope]: <https://lobste.rs/s/myqawl/jjui_text_user_interface_tui_for_jujutsu#c_inpguw>

[^gulbanana-discord]: <https://lobste.rs/s/myqawl/jjui_text_user_interface_tui_for_jujutsu#c_szt8js>

[^gera1d]: <https://news.hada.io/topic?id=21217#cid39618>
