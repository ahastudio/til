# QBasically 브라우저 BASIC 환경

<https://www.qbasically.com/>

HN 토론: <https://news.ycombinator.com/item?id=51089265> (272점, 101개 댓글)

GN 토론: <https://news.hada.io/topic?id=39891>

## 소개

QBasically는 브라우저에서 돌리는 QBasic이다.
1991년의 파란 편집기에 그래픽, 소리, 게임과 몇 가지 현대적 확장을 더했고,
무료이며 계정과 설치가 필요 없다고 안내한다.
QBIT이라는 도우미와 함께하는 학습 과정, 예제 프로그램, 도움말이 들어 있다.

## 다섯 시대의 BASIC

QBasic만 흉내 내는 데서 그치지 않고 BASIC의 흐름을 모드로 나눠 놓았다.

| 모드                        | 재현하는 환경                   | 더해진 것                                  |
| --------------------------- | ------------------------------- | ------------------------------------------ |
| Teletype BASIC(1964)        | Dartmouth BASIC 양식            | 줄 번호, `LIST`, `RUN`, `FOR`, `GOTO`      |
| Blue Screen(1979)           | Atari 8비트 BASIC 프로그램 다수 | 색 그래픽, `PLOT`, 4성부 `SOUND`, 조이스틱 |
| Line-number BASIC(1980년대) | GW-BASIC, BASICA 프로그램 다수  | 문자열, `PLAY`, `INKEY$`, `AUTO`, `RENUM`  |
| QBasic 1.1(1991)            | MS-DOS 5에 딸린 QBasic          | `SUB`, `SELECT CASE`, `DO...LOOP`, 도움말  |
| QBasically(현재)            | QBasic과 QB64 확장              | 수백만 색, 마우스, 터치, 사운드 파일, 글꼴 |

1964 모드는 당시 제약까지 옮긴다.
대문자만 쓰고, 모든 줄에 번호를 붙이며, 마지막 줄은 `END`여야 한다.
출력은 종이 텔레타이프처럼 한 초에 열 글자씩 찍힌다.
`LET` 없이 변수를 정하는 식의 실수를 하면
그 시대에는 어떻게 써야 했는지 알려 주는 오류 안내가 나온다.

## 주요 기능

- 편집기는 `F5` 실행, `F8` 한 줄 실행, `F9` 중단점, `F6` 창 전환을 쓴다.
- 파일은 브라우저에 저장되며, `QBASICALLY` 폴더를 연결하면 컴퓨터에도 남는다.
- 휴대전화에서는 프로그램이 읽는 키를 분석해 화면 버튼을 맞춰 준다.
- 예제에는 `SNAKE.BAS`, `MANDEL.BAS`, `ECLIPSE.BAS` 등이 있다.
- 학습 과제는 출력 결과를 확인하고 틀린 부분을 짚어 준다.

QB64 확장은 현재 모드에서만 동작한다.
고전 모드에서 `_NEWIMAGE` 같은
기능을 쓰면 QBasically 모드가 필요하다는 안내가 나온다.

Atari, GW-BASIC, BASICA, QBasic은 각 소유자의 상표이며,
QBasically는 이들과 제휴하거나 승인을 받은 관계가 아니라고 밝힌다.

## 분석

### 에뮬레이터보다 학습 도구에 가깝다

구성의 중심은 옛 프로그램 실행보다 배우는 흐름이다.
오류 안내가 고칠 방법을 문장으로 알려 주고,
중단점에서 멈춰 직접 모드로 변수를 출력해 보게 한다.
과제는 정답 확인과 다음 도전을 함께 내준다.
시대별 모드도 “그때는 없었던 것”을 항목으로 적어,
문법 하나가 왜 생겼는지 비교하며 익히게 한다.

### 실행기를 새로 만든 데 따르는 호환성 문제

원래의 QBasic을 돌리는 것이 아니라 브라우저에서
다시 구현했기 때문에 동작 차이가 생긴다.
HN에서는 `GORILLA.BAS`를 붙여 넣었더니 멈췄다는 보고가 나왔다.
[^pwdisswordfishq]
vunderba는 `PRINT USING` 처리, `AS` 절의 선언 위치, `PLAY`의 옥타브 같은
세부에서 다른 에뮬레이터와 마찬가지의 어긋남이 있다고 지적한다.[^vunderba]
`SNAKE.BAS` 예제를 열 때 내부 오류가 났다는 댓글도 있었다.[^hackyhacky]

## 비평

### 만든 사람과 구현 범위

HN의 badsectoracula는 사이트 어디에도 누가 만들었는지가 없다고 적는다.
[^badsectoracula]
문의 주소는 있지만 저장소나 라이선스 안내가 없어,
호환성 문제를 고쳐 보내거나 직접 운영하기는 어렵다.
브라우저 저장소에 작품을 쌓는 학생이나 교사라면
내려받기 기능으로 사본을 남겨 두는 편이 안전하다.

### “모든 옛 프로그램이 돈다”는 주장

현재 모드의 소개는 더 옛날의 프로그램이 모두 여기에서 돈다고 말한다.
다른 시대의 안내는 프로그램 “다수”를 실행한다고
조심스럽게 적는데, 마지막 항목만 단정한다.
CPU 속도에 맞춘 대기 루프나 `DEF SEG`, `POKE`처럼 당시 하드웨어에
기대는 코드는 브라우저에서 같은 결과를 내기 어렵다.

## 인사이트

### 제약을 재현하면 언어의 역사가 손에 잡힌다

설명으로 읽는 “줄 번호가 있던 시절”과,
줄 번호 없이는 한 줄도 실행되지 않는 화면은 배우는 무게가 다르다.
구조적 프로그래밍의 문법은 `GOTO`로 직접 버텨 본 뒤에 만날 때 필요가 분명해진다.
시대별 모드는 언어 기능을 목록이 아니라 문제의 해결책으로 보여 준다.

### 작은 언어의 빠른 되돌림

HN에서는 BASIC을 입문 언어로 옹호하는 의견과
Python이나 Logo를 권하는 의견이 맞섰다.[^hn_submit][^pigpag]
어느 언어든 입문 환경이 갖춰야 할 조건은 비슷하다.
설치 없이 열리고, 첫 화면에서 결과가 보이며,
실패했을 때 다음 행동을 알 수 있어야 한다.
QBasically가 향수에 그치지 않으려면 이 세 가지를 호환성만큼 챙겨야 한다.

---

[^pwdisswordfishq]: <https://news.ycombinator.com/item?id=51091492>

[^vunderba]: <https://news.ycombinator.com/item?id=51090094>

[^hackyhacky]: <https://news.ycombinator.com/item?id=51089737>

[^badsectoracula]: <https://news.ycombinator.com/item?id=51090114>

[^hn_submit]: <https://news.ycombinator.com/item?id=51091095>

[^pigpag]: <https://news.ycombinator.com/item?id=51091283>
