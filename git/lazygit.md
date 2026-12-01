# lazygit

<https://lazygit.dev/>

<https://github.com/jesseduffield/lazygit>

HN 토론: <https://news.ycombinator.com/item?id=49580702> (24점, 22개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=29394162> (395점, 141개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/udbwgi/lazygit_tui_application_for_managing_git> (16점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=5470>

## 소개

lazygit은 Go로 만든 git용 터미널 UI(TUI)다.
Jesse Duffield가 만들었고 MIT 라이선스이며, 저장소의 별은 8만 4천 개를 넘는다.
이 문서의 첫 주소인 lazygit.dev는 푸터에 비공식 사이트이며 공식 프로젝트나 Jesse
Duffield와 관계가 없다고 밝히고, 깃허브 아이콘은 jesseduffield/lazygit으로
연결된다.
GitHub 저장소에는 홈페이지가 등록되어 있지 않아 공식 README가 사실상 프로젝트의
소개문이다.

README의 서두는 불만으로 시작한다.
git은 강력하지만 일상에서는 그 힘이 고통이라는 것이다.
인터랙티브 리베이스를 하려면 편집기에서 TODO 파일을 고쳐야 하고, 파일의 일부만
스테이징하려면 hunk를 하나씩 넘기며 답해야 하며, 더 쪼갤 수 없는 hunk에서는 패치
파일을 손으로 고쳐야 한다.
브랜치를 옮길 때 stash하라는 요구를 받았는데 막상 충돌이 없었던 경우도 든다.
lazygit은 이 불편을 키 하나로 줄이는 도구라고 스스로를 소개한다.

사용은 git 저장소 안에서 `lazygit`을 실행하는 것이 전부다.
Homebrew(`brew install lazygit`), Scoop(`scoop bucket add extras` 뒤
`scoop install lazygit`), `go install github.com/jesseduffield/lazygit@latest`
외에 Arch, Fedora, Debian, Ubuntu, Nix, FreeBSD 등 README가 나열한 패키지
관리자 대부분으로 설치할 수 있다.
README는 대부분의 패키지를 제3자가 관리하므로 직접 검증하라는 경고를 붙인다.
셸에서 `lg` 같은 함수를 만들어 두면 lazygit 안에서 저장소를 옮긴 뒤 종료할 때
셸의 작업 디렉터리도 따라가게 할 수 있고, 이 동작을 피하려면 `q` 대신
`shift+Q`로 나간다.

## 주요 기능

사이트와 README가 소개하는 기능을 키와 함께 모으면 다음과 같다.

| 기능                | 동작                                                                   |
| ------------------- | ---------------------------------------------------------------------- |
| 줄 단위 스테이징    | 파일에서 `0`으로 diff에 들어가 `<space>`, 줄 선택은 `a`, 범위는 `v`    |
| 인터랙티브 리베이스 | `i`로 시작, `s` squash, `f` fixup, `d` drop, `e` edit, `ctrl+k/j` 이동 |
| 체리픽              | `shift+c`로 복사, `shift+v`로 붙여 넣기                                |
| bisect              | 커밋 화면에서 `b`로 good/bad 표시                                      |
| 오래된 커밋 수정    | `shift+a`가 스테이징한 변경으로 그 커밋을 amend                        |
| 사용자 패치         | 커밋 diff에서 hunk를 패치에 담아 새 커밋으로 분리하거나 제거           |
| 기준 커밋 리베이스  | `shift+b`로 기준 커밋을 표시하고 대상 브랜치에서 `r`                   |
| 커밋 비교           | `shift+w`로 표시한 커밋과 다른 커밋의 diff                             |
| worktree            | 브랜치 화면에서 `w`로 worktree 생성                                    |
| 필터와 검색         | `/`                                                                    |
| 실행 취소           | `z`로 취소, `shift+z`로 다시 실행                                      |
| 작업 트리 초기화    | `shift+d`의 reset 메뉴에서 nuke                                        |
| PR 표시             | `gh`가 설치되어 있으면 브랜치에 PR 상태 아이콘, `shift+G`로 열기       |
| 사용자 명령         | 키에 셸 명령을 묶고 선택된 파일, 브랜치, 커밋을 인자로 받음            |

이 밖에 커밋 그래프(`+`와 `_`로 화면 모드 전환), 커밋 색 표시(초록은 master에
포함, 노랑은 미포함, 빨강은 아직 upstream에 푸시되지 않은 커밋), Gitflow 메뉴
(브랜치 화면에서 `i`), 외부 diff 렌더러 설정이 있다.
막히면 `?`로 현재 패널의 키를 확인하고, `--debug`와 `--logs`를 두 터미널에서
나란히 실행해 로그를 볼 수 있다.

## 분석

### 키 하나에 git 명령 하나를 대응시킨 설계

lazygit의 기능 목록은 git 명령의 목록과 거의 겹친다.
stage, rebase, cherry-pick, bisect, reflog, worktree가 각각 키 하나 또는 두 개로
정리되어 있고, 화면은 파일, 브랜치, 커밋, stash 패널로 나뉜다.
README의 진단을 따르면 git의 어려움은 능력 부족이 아니라 인터페이스에 있고,
그래서 해법은 새 모델을 얹는 것이 아니라 기존 모델을 보이게 만드는 쪽이다.
인터랙티브 리베이스를 예로 들면 TODO 파일을 편집기에서 고치는 대신 커밋 목록
위에서
`s`, `f`, `d`를 누르면 되고, 단발 동작으로도 같은 키를 쓸 수 있다.

### 되돌리기는 reflog 위에 있다

실행 취소는 git reflog를 읽어서 구현된다.
README는 reflog가 커밋과 브랜치에 관한 기록이므로 작업 트리와 stash의 변경은
되돌릴
수 없다고 밝히고, 사이트의 기능 페이지도 같은 범위를 적는다.
따라서 `z`가 안전망으로 느껴지는 범위는 커밋 조작에 한정되고, 지워진 작업 트리의
수정은 nuke 같은 기능에서 그대로 사라진다.
이 경계는 도구가 감추는 것이 아니라 문서에 명시한 한계다.

### 확장은 사용자 명령으로 연다

기능이 없으면 사용자 명령으로 직접 만들라는 것이 프로젝트의 입장이다.
README는 내장 브랜치 체크아웃을 흉내 내는 사용자 명령을 예로 들고, 사이트는 이
명령이 선택된 브랜치, 파일, 커밋을 받는다고 설명한다.
외부 diff 렌더러를 붙이는 설정도 같은 방향이다.
도구가 모든 요구를 내장하지 않고 키와 셸 명령의 접합점을 공개해 둔 구조다.

## 비평

### 비공식 사이트의 정보는 원본과 어긋난다

lazygit.dev의 첫 화면은 별 7만 3천 개 이상이라고 쓰지만 저장소의 현재 별은 8만
4천 개를 넘는다.
푸터가 비공식 사이트임을 밝히므로 이 사이트의 키 표와 설명은 공식 README의
요약본이며,
기능의 기준은 README와 저장소의 docs 폴더다.
사이트가 홈 화면에서 이 점을 가리지는 않지만 푸터에서만 밝히는 것은 처음 보는
독자에게
공식 사이트로 읽힐 여지를 남긴다.
HN에서는 이 사이트가 올라오자마자 같은 지적이 이어졌다.
rvz는 푸터의 비공식 문구를 짚고 공식 사이트는 GitHub 저장소라고
정리했고,[^rvz-site]
varun_ch는 오픈소스 프로젝트 이름의 도메인을 등록해 소개 사이트를 만드는 사례를
전에도
본 적이 있으며 목적이 불분명하고 유지보수자의 통제권을 빼앗는 방식이라
불안하다고
썼다.[^varun_ch]
ronbenton은 최선이 수익화이고 최악은 사이트가 나중에 저장소 링크를 악성 저장소로
바꾸는
배포 수법이라고 보았다.[^ronbenton]
이는 이 사이트의 의도를 입증하는 말이 아니라 비공식 사이트가 만드는 위험의
설명이다.
joshstrange는 사이트에서 도구의 모습을 볼 수 없어 GitHub README에서 영상을
찾았다고
했다.[^joshstrange]

### 시각적 도구의 한계는 문서 밖에 있다

lazygit은 git의 어려움을 줄이지만 git의 개념은 그대로 요구한다.
인터랙티브 리베이스를 누를 줄 알아도 어떤 커밋이 어디로 가는지는 사용자가 알아야
하고, README의 사용자 패치와 기준 커밋 리베이스 같은 기능은 개념을 알고 있는
사람의
속도를 높일 뿐 모르는 사람의 이해를 대신하지 않는다.
키 바인딩이 많아 `?` 도움말과 문서 의존도가 높다는 점도 TUI의 비용이다.

### 설치 경로 대부분이 제3자 패키지다

README의 설치 목록은 길지만 스스로 대부분이 제3자가 관리한다고 경고한다.
믿을 수 있는 경로는 공식 릴리스 바이너리와 Homebrew, Go 설치 정도이며, 목록의
길이가
공식 지원의 폭을 뜻하지는 않는다.

## 인사이트

### 대안과 나란히 보는 기준

README는 대안으로 GitUI, tig, GitArbor TUI를 든다.
lazygit의 기준은 쓸 수 있는 기능의 폭(리베이스, 패치 조작, worktree, 사용자
명령)이다.
HN 스레드의 반응도 이 구분을 따른다.
tig는 jmcphers가 대안으로 든 도구이고, aequitas는 tig가 이력을 훑는 데는 좋지만
빠른 작업에서는 부족했고 그 자리를 lazygit이 채웠다고
했다.[^jmcphers][^aequitas]
boojing은 Emacs 쪽의 Magit과 비교를 물었고, pkd는 Emacs를 쓰지 않더라도
Magit만을
위해 Emacs를 쓸 수 있을 만큼 좋다고 답했다.[^boojing][^pkd]
ahurmazda는 neovim 사용자로서 Magit에 대한 부러움이 있었지만 결국 lazygit이
필요를
채웠다고 썼다.[^ahurmazda]
GeekNews에서는 geeknewsdummy가 Rust로 만든 비슷한 도구로 gitui를 소개했고,
ehlegeth는 gitui를 잘 쓰고 있다고 답했다.[^geeknewsdummy][^ehlegeth]
Zizizizz는 lazygit을 수년간 쓰다 Jujutsu와 jjui로 옮겼으며 jjui는 아직 덜
다듬어졌지만
가깝고, lazygit이 일반 jj CLI보다 빠르다고 느낀다고 했다.[^Zizizizz]
도구를 고르는 질문은 어떤 git 작업이 일상에서 가장 아프냐이며, 그 답이 줄 단위
스테이징과 리베이스라면 lazygit이 겨냥하는 영역과 맞는다.

### TUI는 CLI와 GUI 사이의 자리를 연다

jordanmorgan10은 셸에서 git을 쓰는 것이 두렵고 GUI를 선호한다고 했고, agilob은
GUI가
옵션 변화와 줄바꿈 처리를 제대로 따라갈지 믿지 못해 반대라고
답했다.[^jordanmorgan10][^agilob]
TUI는 두 입장 사이에서 터미널에 머물면서 시각적인 선택을 제공한다.
터미널 안에서 열리므로 SSH 세션이나 에디터 분할 창에서도 같은 화면을 쓰고,
키보드만으로 조작하므로 GUI 클라이언트보다 속도가 높다.
반면 명령이 키에 묶이면 로그에 남는 git 명령을 읽는 습관이 약해질 수 있다.
lazygit은 명령 로그 옵션(`@`)으로 이 간극을 메우려 하며, 도구가 실행한 git
명령을
보여 주는 것은 이런 TUI를 쓰는 사람이 git을 잊지 않게 하는 장치다.

---

[^rvz-site]: <https://news.ycombinator.com/item?id=49581313>

[^varun_ch]: <https://news.ycombinator.com/item?id=49581374>

[^ronbenton]: <https://news.ycombinator.com/item?id=49581399>

[^joshstrange]: <https://news.ycombinator.com/item?id=49581257>

[^jmcphers]: <https://news.ycombinator.com/item?id=29395950>

[^aequitas]: <https://news.ycombinator.com/item?id=29396262>

[^boojing]: <https://news.ycombinator.com/item?id=29396473>

[^pkd]: <https://news.ycombinator.com/item?id=29396598>

[^ahurmazda]: <https://news.ycombinator.com/item?id=29395264>

[^Zizizizz]: <https://news.ycombinator.com/item?id=49583791>

[^jordanmorgan10]: <https://news.ycombinator.com/item?id=29396334>

[^agilob]: <https://news.ycombinator.com/item?id=29396504>

[^geeknewsdummy]: <https://news.hada.io/topic?id=5470#cid7751>

[^ehlegeth]: <https://news.hada.io/topic?id=5470#cid7761>
