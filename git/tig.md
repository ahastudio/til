# Tig

<https://jonas.github.io/tig/>

<https://github.com/jonas/tig>

HN 토론: <https://news.ycombinator.com/item?id=25442510> (302점, 96개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/9uyggm/tig_text_mode_interface_for_git> (29점, 7개 댓글)

## 소개

Tig는 ncurses 기반의 git 텍스트 모드 인터페이스다.
사이트의 소개문은 주로 git 저장소 브라우저로 동작하지만 변경을 chunk 단위로
스테이징하는 일을 돕고, 여러 git 명령 출력의 페이저로도 쓸 수 있다고 한다.
저장소는 jonas/tig이며 GPL-2.0 라이선스이고 C로 쓰였다.
최신 릴리스는 2026-06-13에 나온 tig-2.6.1이다.
문서는 GitBook으로 만든 사이트의 매뉴얼, `tig(1)`, `tigrc(5)`로 이루어진다.

설치 문서는 macOS와 Linux에서 Homebrew의 `brew install tig`, Debian과 Ubuntu에서
`apt-get install tig`, Fedora에서 `dnf install tig`를 안내한다.
소스에서는 `make`와 `make install`을 실행하며 기본 설치 위치는 `$HOME/bin`이고,
다른 위치에는 `make prefix=/usr/local`처럼 `prefix`를 주거나 autotools의
`./configure`를 쓴다.
버그 신고는 이슈 트래커나 git 메일링 리스트로 하며, 제목에 tig라는 단어를
넣으라고
안내한다.
질문은 Stack Overflow의 tig 태그를 쓰라고 한다.

## 동작 방식

### 저장소 브라우저와 페이저

매뉴얼에 따르면 표준 입력이 파이프이면 로그와 diff 옵션은 무시되고 페이저 뷰가
열려
입력을 색칠해 보여 준다.
`git show | tig`가 그 예다.
저장소를 볼 때는 내부적으로 git 명령을 실행해 그 출력으로 뷰를 만든다.
명령행에 준 git 옵션은 그대로 해당 명령에 전달되며, 예를 들어 작성자와 커밋터를
함께 보려면 `tig show --pretty=fuller`를 쓴다.

화면은 마지막 줄의 상태 창과 하나 이상의 뷰로 이루어진다.
기본은 뷰 하나이지만 main 뷰와 log 뷰는 Enter로 커밋 줄을 열면 위에는 로그,
아래에는 diff로 나뉘고, `Tab`으로 두 뷰를 오가며 `l`로 log 뷰를 다시 최대화한다.

### 뷰의 종류

매뉴얼이 나열하는 뷰는 다음과 같다.

| 뷰     | 내용                                                            |
| ------ | --------------------------------------------------------------- |
| main   | 기본 뷰. 커밋마다 한 줄 요약(작성 날짜, 작성자, 제목, 태그)     |
| log    | 전체 로그 메시지와 diffstat을 보여 주는 더 풍부한 로그          |
| reflog | reflog를 따라 이력을 탐색                                       |
| diff   | 작업 트리의 diff 또는 커밋의 로그, diffstat, diff               |
| tree   | 현재 리비전의 디렉터리 트리를 오르내리고 blob을 열람            |
| blob   | 파일 이름에 연결된 파일 내용                                    |
| blame  | 커밋별로 주석을 단 파일 내용                                    |
| refs   | 브랜치, 원격, 태그                                              |
| status | 작업 트리 파일의 상태. stage와 unstage, 추적하지 않는 파일 추가 |
| stage  | 스테이징한 파일과 하지 않은 파일의 diff 변경                    |
| stash  | stash 목록                                                      |
| grep   | 검색 패턴과 일치하는 파일과 줄                                  |
| pager  | 표준 입력이나 내부 프롬프트에서 입력한 git 명령 출력            |
| help   | 키 바인딩 요약                                                  |

### 기본 키

매뉴얼의 기본 키 바인딩 중 뷰 전환은 한 글자씩이다.
`m` main, `d` diff, `l` log, `p` pager, `t` tree, `f` blob, `g` grep, `b` blame,
`r` refs, `y` stash, `h` help, `s` status, `c` stage 뷰로 이동한다.
`Enter`는 뷰에 따라 의미가 달라지는 키이고, `Tab`은 다음 뷰, `R`은 새로 고침,
`O`는
현재 뷰의 최대화, `q`는 뷰 닫기, `Q`는 모두 닫기다.
status 뷰에서 `u`는 파일을 스테이징하고, stage 뷰에서는 chunk를 스테이징하며,
`1`은 diff 한 줄을 스테이징하고, `!`는 변경을 되돌리며, `M`은 git-mergetool을
띄운다.
`/`와 `?`는 정규식으로 앞뒤를 검색하고, `:`는 줄 번호, 커밋 해시, `!` 뒤의
시스템
명령으로 이동하거나 실행하는 프롬프트를 연다.
`G`는 리비전 그래프 표시를, `W`는 diff의 공백 무시를 켜고 끄며, `z`는 모든 백그라운드
로딩을 멈춘다.
내장 외부 명령으로는 main 뷰의 `C`(`git cherry-pick %(commit)`)와 status 뷰의
`C`(`git commit`), 전역의 `G`(`git gc`)가 있다.

리비전은 git이 해석한다.
`tig origin..HEAD`는 푸시될 커밋을, `tig --since=1.month -n20 --
Documentation/`은
최근 한 달 사이 해당 경로를 바꾼 최대 20개 커밋을 보여 준다.
`--all`을 주면 모든 참조를 대상으로 한다.

### 탐색 상태와 사용자 정의 명령

Tig는 현재 보고 있는 head와 커밋 ID를 기억하고, 커서가 움직이면 커밋 ID가
따라간다.
설정 파일에서 외부 명령을 정의할 때 이 상태를 `%(commit)`, `%(branch)`,
`%(file)`, `%(lineno)` 같은 변수로 참조할 수 있다.
매뉴얼의 예로는 마지막 커밋을 amend하는 `bind generic + !git commit --amend`,
커밋 ID를 클립보드로 복사하는 바인딩, `git notes edit %(commit)`으로 리뷰
메모를 다는 바인딩, `refs` 뷰에서 선택한 브랜치로
`git rebase -i`를 하는 바인딩이 있다.
`%(prompt)`로 인자를 입력받는 것도 가능하다.

## 분석

### 읽기 중심의 설계

Tig의 소개문은 저장소 브라우저를 먼저 말하고 스테이징을 그다음에 둔다.
뷰 목록도 main, log, reflog, diff, tree, blob, blame, refs처럼 이력을 읽는 쪽이
대부분이고, 쓰기에 해당하는 것은 status와 stage 뷰다.
각 뷰가 `git log`, `git diff`, `git show` 같은 외부 명령의 출력에 기반한다는
점도
같은 방향이다.
git이 하는 일을 대신하기보다 git의 출력을 탐색 가능한 화면으로 바꾸는 도구다.

### 파이프라인의 한 단계로서의 페이저

표준 입력이 파이프이면 페이저로 동작하는 규칙은 Tig를 git 명령 뒤에 붙이는
필터로
쓰게 한다.
같은 프로그램이 대화형 탐색기이면서 출력 색칠기이므로 별도의 설정 없이 두 용도를
오갈 수 있다.

### 설정으로 확장하는 방식

기능이 없으면 사용자 정의 명령으로 만들라는 구조다.
뷰마다 키를 묶을 수 있고 선택된 항목을 변수로 받으므로, 매뉴얼의 예처럼 amend,
메모, 리베이스를 키 하나로 호출할 수 있다.
Tig가 가진 내장 쓰기 기능은 chunk 스테이징 정도이고 나머지는 사용자가 git 명령을
묶어 쓰는 방식이다.

## 비평

### 소개문과 매뉴얼이 말하는 쓰기 범위의 차이

소개문은 chunk 단위 스테이징을 돕는다고만 쓰지만 매뉴얼의 stage 뷰는 `1` 키로 한
줄 단위 스테이징도 하게 해서, 소개문은 기능의 범위를 좁게 알린다.
반면 인터랙티브 리베이스, 브랜치 조작 같은 작업은 내장 기능이 아니라 매뉴얼의
예처럼
사용자가 `!git rebase -i %(branch)`를 키에 묶어 쓰는 방식이다.
쓰기 작업이 많은 사용자에게는 설정 작업이 필요하고, 같은 영역에서 이를 화면의
기본
기능으로 둔 도구와는 위치가 다르다.

### 매뉴얼의 저작권 표기가 오래된 시기를 가리킨다

매뉴얼 끝의 저작권 표기는 2006년부터 2014년이고, 사이트는 최신 릴리스를 2.6.1로
안내한다.
문서의 범위가 표기 이후의 변경까지 반영하는지는 이 표기만으로 알 수 없어, 새
옵션은
릴리스 노트로 따로 확인해야 한다.

### 기본 키의 양

뷰 전환만 해도 13개의 한 글자 키이고, 토글과 검색과 프롬프트 명령이 더해진다.
도움말 뷰(`h`)가 키 목록을 보여 준다.
Lobste.rs의 fs111은 좋아하고 싶지만 화살표 키와 hjkl 이동이 섞여 있어 계속
혼란스럽다고 썼다.[^fs111]
HN의 pengaru는 vim 사용자로서 git CLI 위의 TUI를 쓴다면 vim 안의 확장으로 하고
싶다고 했고, wrboyce와 mkhnews는 vim-fugitive와 gv 플러그인을 대안으로
들었다.[^pengaru][^wrboyce][^mkhnews]

### 사이트의 첫인상

HN의 SomeHacker44는 사이트를 둘러보았을 때 화면 예시를 찾지 못해 더 알아보지
않았다고 했고, mrapogee는 주 메뉴에 스크린샷 항목이 있다고
짚었다.[^SomeHacker44][^mrapogee]
pmcollins는 휴대폰에서는 스크린샷이 햄버거 메뉴 뒤에 숨어 있다고
덧붙였다.[^pmcollins]
Timothee는 터미널 기반에 Vim 키와 설정 가능성이 핵심이라 정적 스크린샷으로는
전달하기
어렵다고 보았다.[^Timothee]

## 인사이트

### 읽는 도구와 쓰는 도구의 분업

Tig는 이력을 읽는 일에 맞춘 도구이고, 같은 영역의 다른 TUI는 스테이징과 리베이스
같은
쓰기 작업을 화면으로 가져오는 데 초점을 둔다.
어느 쪽이 낫다기보다 하는 일이 다르다.
이력을 자주 훑고 blame으로 변경을 추적한다면 Tig의 뷰 구성이 맞고, 커밋을 다듬는
일이 많다면 쓰기를 화면에서 해 주는 도구가 맞다.
두 도구를 함께 쓰는 것도 가능한 선택이다.

### 실제 사용자가 꼽는 쓰임

HN의 tnorthcutt가 git 자체가 텍스트 인터페이스인데 Tig가 더해 주는 것이
무엇이냐고
묻자, bkane521은 터미널 안에서 돌아가는 GUI이며 헤드리스 서버나 원격 장비에서
특히 유용하다고 답했다.[^tnorthcutt][^bkane521]
samuell은 오래된 커밋으로 들어가 `t`로 트리를 보고 `b`로 blame을 보는 흐름을
꼽았고,[^samuell]
Lobste.rs의 tobym은 blame 뷰에서 `,`로 부모 커밋의 blame으로 넘어가며 코드의 출처를
찾는 방법을 소개했다.[^tobym]
metaodi는 Tig를 쓰고 나서야 hunk 단위 커밋을 이해했고 한 파일의 변경을 여러
커밋으로
나누기 쉬워졌다고 썼다.[^metaodi]
technik은 큰 저장소를 탐색할 때 gitk 대신 써 왔다고 했다.[^technik]
읽기에 맞춘 설계가 이 사용 사례들과 맞는다.

### 외부 명령으로 메우는 불편

ninetax는 `e`로 파일을 편집하면 저장소 루트에서 열려 모노레포의 린터가 깨지는
불편을
적었고, JNRowe는 사용자 정의 바인딩으로 `e`를 다른 스크립트에 묶는 방법을
답했다.[^ninetax][^JNRowe]
이는 매뉴얼이 설명한 사용자 정의 명령의 구체적인 용례다.

### git 출력 위에 얹은 층의 이점

Tig가 새 모델을 만들지 않고 git 명령의 출력을 그대로 뷰로 삼기 때문에, 화면에서
본
것과 명령행의 결과가 어긋날 일이 적다.
옵션이 그대로 전달되고 `%(revargs)` 같은 변수가 명령행 인자를 되넘겨 주는
구조는, 도구가 git을 감추지 않고 git 사용법의 연장으로 남게 한다.

---

[^pengaru]: <https://news.ycombinator.com/item?id=25448556>

[^wrboyce]: <https://news.ycombinator.com/item?id=25448618>

[^mkhnews]: <https://news.ycombinator.com/item?id=25450880>

[^SomeHacker44]: <https://news.ycombinator.com/item?id=25444791>

[^mrapogee]: <https://news.ycombinator.com/item?id=25444815>

[^pmcollins]: <https://news.ycombinator.com/item?id=25445413>

[^Timothee]: <https://news.ycombinator.com/item?id=25443744>

[^tnorthcutt]: <https://news.ycombinator.com/item?id=25443971>

[^bkane521]: <https://news.ycombinator.com/item?id=25444086>

[^samuell]: <https://news.ycombinator.com/item?id=25445083>

[^metaodi]: <https://news.ycombinator.com/item?id=25447043>

[^ninetax]: <https://news.ycombinator.com/item?id=25445588>

[^JNRowe]: <https://news.ycombinator.com/item?id=25450655>

[^fs111]: <https://lobste.rs/s/9uyggm/tig_text_mode_interface_for_git#c_v6tpm0>

[^tobym]: <https://lobste.rs/s/9uyggm/tig_text_mode_interface_for_git#c_sgstme>

[^technik]: <https://lobste.rs/s/9uyggm/tig_text_mode_interface_for_git#c_ktrrbm>
