# Gitu

<https://github.com/altsem/gitu>

HN 토론: <https://news.ycombinator.com/item?id=39666520> (118점, 62개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit> (36점, 24개 댓글)

GN 토론: <https://news.hada.io/topic?id=18471>

## 소개

Gitu는 Rust로 만든 git용 터미널 UI로, Emacs의 Magit에서 영감을 받았다.
README의 제목은 Emacs 바깥의 git 포슬린(porcelain)이라는 뜻이다.
저장소는 altsem/gitu이며 MIT 라이선스이고 최신 릴리스는 2026-10-28의
v0.44.0이다.
GitHub의 `homepage`와 Cargo 매니페스트에는 프로젝트 사이트가 등록되어 있지 않아
README가 소개문이다.

README는 Magit의 핵심 기능을 시간을 두고 구현하는 것이 목표이며, Magit
사용자에게
익숙해야 한다고 쓴다.
저자는 기여 안내에서 이 프로젝트가 취미 시간에 혼자 만들고 검토하는 것이라
흥미를
유지해야 하며 Magit의 완전한 복제가 되지는 않을 것이고 거친 부분과 빠진 기능이
있다고 말한다.
풀 리퀘스트를 받지 않는 것은 아니지만 이 기대를 분명히 하고 싶다고 하며,
포크해서
확장하는 것은 자유라고 한다.

## 주요 기능

README의 지원 기능 목록은 다음과 같다.

| 영역     | 지원 범위                                           |
| -------- | --------------------------------------------------- |
| 스테이징 | 파일, hunk, 줄 단위 stage와 unstage                 |
| 보기     | 커밋 보기, 해당 줄에서 `EDITOR` 열기                |
| 브랜치   | checkout, 새 브랜치 checkout                        |
| 커밋     | commit, amend, fixup                                |
| 원격     | fetch, 설정된 upstream과 pushDefault로 pull과 push  |
| 로그     | 현재 브랜치와 다른 브랜치                           |
| 리베이스 | elsewhere, abort, continue, autosquash, interactive |
| 리셋     | soft, mixed, hard                                   |
| revert   | 커밋 revert                                         |
| stash    | save, pop, apply, drop                              |

키는 Magit을 흉내 내면서 Vim과 비슷하게 유지하는 것을 목표로 하며, `h`로 도움말
메뉴를 열고 `general.always_show_help.enabled = true`로 항상 보이게 할 수 있다.
설정은 Linux와 macOS에서 `~/.config/gitu/config.toml`, Windows에서
`%USERPROFILE%\AppData\Roaming\gitu\config.toml`에서 읽는다.
편집기는 `VISUAL`, `EDITOR`, `GIT_EDITOR` 순으로 확인한다.
커밋 메시지는 git이 `GIT_EDITOR`로 열고, 파일 편집은 `VISUAL`이나 `EDITOR`가
정한
편집기로 연다.

설치는 `cargo install gitu --locked`를 권장하며, Arch Linux는 공식 extra
저장소의
`pacman -S gitu`, 그 밖에 릴리스 바이너리, `mise use -g gitu@latest`, Nix
flakes가
있다.
`gitu completion <shell>`로 bash, elvish, fish, powershell, zsh용 자동 완성
스크립트를 만들 수 있다.

## 분석

### Magit의 사용감을 Emacs 밖으로 옮기려는 시도

Gitu의 기준은 새 모델이 아니라 이미 익숙한 모델이다.
기능 목록은 Magit의 장면(스테이징, 커밋, 리베이스, stash)을 따라가고, 키도
Magit과
Vim을 함께 참조한다.
도구를 고르는 이유가 기능의 새로움이 아니라 Magit을 쓰던 손의 습관이라는 점이
설계에 그대로 드러난다.

### 범위를 스스로 한정한 프로젝트

README는 Magit의 완전한 복제가 되지 않을 것이라고 분명히 밝힌다.
기여 안내의 이 문장은 기능 요청의 기대치를 미리 조정하려는 것이며, 동시에 포크를
허용하는 방식으로 확장을 사용자에게 넘긴다.
소규모 취미 프로젝트가 유지보수의 한계를 미리 밝히는 방식이다.

## 비평

### 줄 단위와 hunk 일부 스테이징에 대한 이견

Magit의 기능 가운데 hunk 안의 일부 줄만 스테이징하는 것이 있다.
HN의 jcronenberg는 Magit의 핵심 기능인 hunk 일부 스테이징이 빠진 것이 아쉽다고
했고,[^jcronenberg]
yencabulator는 디버그 출력만 빼고 나머지를 스테이징하는 용례를 들며 같은 지적을
했다.[^yencabulator]
Lobste.rs의 LeahNeukirchen도 줄 단위 스테이징이 기본 지원되지 않는 것으로 보인다고
썼다.[^LeahNeukirchen]
현재 README의 기능 목록은 파일, hunk, 줄 단위 스테이징을 적고 있으므로, 이
댓글들은
그 이전 시점의 상태에 대한 이견으로 읽어야 한다.

### 인증 입력과 이름

Lobste.rs의 apromixately는 저장소에 사용자 이름과 비밀번호를 입력해야 할 때 멈추거나
충돌하는 것 같다고 보고했다.[^apromixately]
이는 특정 시점의 사용자 보고이며 현재 버전의 동작을 말하지 않는다.
HN의 bilekas는 gitui를 쓰는 사람으로서 cargo의 이름이 비슷해 혼동할 뻔했고 더
독특한 이름이 낫겠다고 했다.[^bilekas]

### Emacs 안에서 얻던 것

globular-toast는 Magit의 장점의 큰 부분이 Emacs 안에 있다는 점이라고 보았다.
편집과 입력이 필요한 지점이 많아 TUI를 따로 만들면 그 이점이 사라진다는
취지다.[^globular-toast]
같은 맥락에서 theCodeStig는 Emacs를 터미널에서 실행할 수 있는데 이 도구의 사용
사례가 무엇이냐고 물었다.[^theCodeStig]
Gitu는 Emacs를 쓰지 않는 사람에게 Magit의 흐름을 주려는 도구이고, Emacs 사용자가
옮겨 올 이유는 별로 없다.

## 인사이트

### 같은 영역의 선택지가 많다

HN과 Lobste.rs 댓글에서 거론된 대안은 lazygit, gitui, tig, 그리고 편집기 안의
Neogit(Neovim),
vim-fugitive, edamagit(VS Code), Lem의 Legit, 셸 도구 forgit, git-fuzzy
등이다.[^throwaway290][^matricaria][^nonagoninf][^vindarel][^fernandotakai]
myaccountonhn은 tig를 쓰며 Kakoune 데몬 모드와 함께 Magit 대체로 쓴다고
했고,[^myaccountonhn]
crtasm도 tig를 오랫동안 써 왔다고 했다.[^crtasm]
GeekNews의 channprj는 대충 쓰기에는 tig도 좋아 보인다고 답했다.[^channprj]
Gitu의 위치는 이 가운데 Magit의 키 흐름에 익숙한 사용자가 편집기 바깥에서 쓰는
자리다.

### TUI의 이점은 발견 가능성만이 아니다

Lobste.rs의 abstract777은 TUI가 CLI보다 나은 점이 발견 가능성이냐고 물었고,
masklinn은 Magit 사용자로서 핵심은 UX이며 커밋할 때 메시지 버퍼와 커밋될 diff가
함께 열려 리뷰하기 좋고 스테이징 시에도 변경을 제시한다고
답했다.[^abstract777][^masklinn]
skyfaller는 GitUI를 쓰며 stash의 존재를 TUI에서 처음 알았다고 하며 발견 가능성의
이점을 말했다.[^skyfaller]
두 답은 도구가 주는 가치가 사용자마다 다르다는 것을 보여 준다.

### 도구가 필요한 작업의 기준

user3939382는 add, commit, push를 한 번에 하는 셸 함수를 만들었고 세밀한 제어는
99%의
경우 쓰지 않는다고 했다.[^user3939382]
이 방식은 커밋을 다듬는 일이 적은 사용자에게 맞고, 반대로 커밋을 나누고 합치는
일이
많다면 Gitu 같은 도구가 쓸모 있다.
도구를 고르는 질문은 커밋의 단위를 얼마나 다듬느냐이며, 이 질문의 답이 Magit 식
흐름과 맞는지가 Gitu를 시도할 이유가 된다.

---

[^jcronenberg]: <https://news.ycombinator.com/item?id=39667694>

[^yencabulator]: <https://news.ycombinator.com/item?id=39669515>

[^LeahNeukirchen]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_rzmijr>

[^apromixately]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_gmdhc0>

[^bilekas]: <https://news.ycombinator.com/item?id=39666727>

[^globular-toast]: <https://news.ycombinator.com/item?id=39666717>

[^theCodeStig]: <https://news.ycombinator.com/item?id=39667807>

[^throwaway290]: <https://news.ycombinator.com/item?id=39666806>

[^matricaria]: <https://news.ycombinator.com/item?id=39666829>

[^nonagoninf]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_bnt9xk>

[^vindarel]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_nlvncj>

[^fernandotakai]: <https://news.ycombinator.com/item?id=39666638>

[^myaccountonhn]: <https://news.ycombinator.com/item?id=39667272>

[^crtasm]: <https://news.ycombinator.com/item?id=39667369>

[^channprj]: <https://news.hada.io/topic?id=18471#cid32787>

[^abstract777]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_dxpabd>

[^masklinn]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_dbb8aq>

[^skyfaller]: <https://lobste.rs/s/wgbvek/gitu_tui_git_client_inspired_by_magit#c_xjnpq3>

[^user3939382]: <https://news.ycombinator.com/item?id=39667109>
