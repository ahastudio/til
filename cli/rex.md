# Rex: Superlogical의 터미널 멀티플렉서

<https://www.superlogical.com/rex>

HN 토론: <https://news.ycombinator.com/item?id=50749139> (1103점, 373개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50749455> (73점, 5개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone> (94점, 114개 댓글)

GN 토론: <https://news.hada.io/topic?id=38324>

## 소개

Rex는 Superlogical이 만든 터미널이다.
회사는 이를 “마법 같고 현대적인 터미널”이라고 소개한다.
터미널 화면을 그리는 프런트엔드와, 세션을 서버에 붙들어 두는
멀티플렉서(multiplexer) 백엔드를 한 제품으로 묶은 구조다.

멀티플렉서는 여러 독립된 흐름을 하나의 공통 인터페이스로 모으는 장치다.
tmux나 screen처럼 터미널 세션을 오래 살아 있게 하고,
연결을 끊었다가 다른 기기에서 이어 붙일 수 있게 한다.
Rex는 이 역할을 서버 쪽에 두고, 맥, 아이폰과 아이패드,
윈도우 앱이 같은 서버의 세션에 붙는 방식을 택했다.

만든 사람들은 Ghostty 팀이며, Rex는 libghostty 위에 직접 세워졌다고 한다.
libghostty는 [libghostty 1.0 문서](../zig/libghostty-1-0.md)에서
다룬 터미널 에뮬레이션 라이브러리다.
Mitchell Hashimoto, Jack Pearkes, Alasdair Monk,
Hector Simpson이 창업 팀으로 소개된다.
Hashimoto는 Ghostty를 만들었고 HashiCorp를 공동 창업했으며,
Pearkes는 HashiCorp의 첫 직원이었다.
Monk와 Simpson은 Poolside, Vercel, Heroku 등에서 디자인을 맡았다.[^vision]

### 세션과 프로토콜

세션은 로컬이든 원격이든 사용자의 머신에서 도는 Rex Server 위에서 실행된다.
그래서 앱을 닫거나 연결이 끊겨도 프로세스는 계속 돌고,
어떤 기기에서 열어도 그 상태 그대로 이어서 볼 수 있다.
Rex가 내세우는 문구는 “어떤 머신이든 localhost처럼 느끼게 하겠다”이다.

Rex는 멀티플렉싱을 염두에 두고 직접 설계한 프로토콜을 쓴다.
출력이 많이 쏟아져도 키 입력이 즉시 반영되도록
지연은 낮게, 처리량은 높게 잡았다고 회사는 설명한다.
연결 방식은 SSH, 유닉스 소켓, Tailscale이며, 한 기기에서
복사한 텍스트나 이미지를 다른 기기에 붙여 넣는 범용 클립보드도 있다.[^updates]
iOS 앱 1.0.0은 Tailscale 앱 없이 앱 안에서
tailnet에 들어가는 기능을 넣었다.[^changelog]

### 에이전트와 스크립트가 다루는 터미널

소개 페이지가 가장 길게 보여 주는 부분은 `rex` 명령줄 도구다.
다섯 개의 하위 명령이 화면 읽기와 입력, 이벤트 구독까지 맡는다.

| 명령          | 하는 일                                       |
| ------------- | --------------------------------------------- |
| `rex run`     | 어느 호스트에서든 새 pane에서 명령을 시작한다 |
| `rex wait`    | 명령이 끝날 때까지 막고 종료 상태를 돌려준다  |
| `rex capture` | pane의 화면과 스크롤백을 읽어 온다            |
| `rex send`    | pane에 문자를 입력한다                        |
| `rex events`  | 서버에서 일어나는 일을 실시간으로 흘려 준다   |

예를 들어 `rex run --label tests --split=below -- make test`로
테스트를 새 pane에서 돌리고, `rex wait tests`로 끝나기를 기다리며,
`rex capture -b tests | grep -- '--- FAIL'`로 실패 줄만 뽑는다.
`rex send -b codex`로는 다른 pane에서 돌고
있는 에이전트에게 “api/sync가 실패하니 고치라”는 입력을 보낸다.
에이전트가 다른 에이전트를 시작하고, 지켜보고,
메시지를 보내는 일도 어느 호스트에서든 된다고 소개한다.

이 명령들은 셸 스크립트나 Lua 스크립트 `rex do`로 엮을 수 있다.
소개 페이지의 예시 `fix-ci.lua`는 푸시가 일어나면 `make test`를 돌리고,
실패하면 Claude Code에게 `TestSyncResume` 수정을,
Codex에게 회귀 테스트 추가를 맡긴 뒤 `gh pr create`로 끝내는 흐름이다.
1.0.1 서버의 변경 기록은 Lua 인터프리터를 Lua 5.1에
맞추는 수정이 여러 차례 있었음을 보여 준다.[^changelog]

### 프로그램 상태와 자동 재시작

Rex는 프로그램이 터미널에 직접 상태를 알리는 열린 프로토콜을 공개했다고 한다.
프로그램은 자신이 일하는 중인지, 사용자를 기다리는지, 끝났는지를 알린다.
이 상태는 탭과 세션 선택기에 표시되고 스크립트가 행동 근거로 쓸 수 있다.
Activity 모드는 프로세스를 working, waiting on you,
done으로 묶고 알림을 보내서 막힌 에이전트를 놓치지 않게 한다.

프로그램이 자신을 되살릴 정확한 명령을 Rex에 알려 주는 기능도 있다.
서버 업데이트, 충돌, 재부팅 뒤에 편집기,
REPL, 에이전트가 이전 자리에서 다시 시작된다.
이 기능은 프로그램이 해당 프로토콜을 지원해야 동작한다.

### 플랫폼과 가격

2026년 12월 3일 Superlogical은 대기자 명단을 없애고 누구에게나 공개했다.
계정이 필요 없고, 무료이며 앞으로도 무료라고 밝혔다.
텔레메트리, 분석, 추적이 없어서 세션, 명령,
출력을 회사가 볼 수 없다고도 말한다.[^updates]

| 플랫폼       | 상태                                   |
| ------------ | -------------------------------------- |
| macOS        | 정식 공개, macOS 15 이상               |
| iPhone, iPad | 정식 공개, iOS 26 이상                 |
| Windows      | 클라이언트는 알파, 2027년 초 공개 예정 |
| Linux        | 서버만 공개, 클라이언트는 개발 중      |
| FreeBSD      | 서버만 공개                            |
| Android      | 개발 중                                |

Rex Server는 Linux, FreeBSD,
Windows용이 따로 내려받을 수 있게 올라와 있다.[^download]
iPhone, iPhone Duo, iPad 앱은 장시간 작업을 확인하거나
대기 중인 에이전트에 답하는 용도로 소개된다.
macOS 앱에는 명령 팔레트, 사용자 지정 키 바인딩,
내장 테마 41개가 있다.[^updates]
공개 테스트는 10월 5일에 시작했고,
그동안 14만 명에 가까운 사람에게 초대를 보냈다고 한다.
그전에는 약 50명이 몇 달 동안 매일 비공개로 썼다고 한다.[^updates]
같은 날 iOS 앱 1.0.0과 Windows 미리보기 0.1.1이
변경 기록에 올라왔다.[^changelog]

### 공개까지의 경과

공개 테스트는 2026년 10월 5일에 Hashimoto가 쓴 글로 시작되었다.
이 글은 Rex를 지금 쓰는 터미널을 그대로 바꿔 끼울 수 있는 제품으로 소개하고,
처음에는 macOS 앱으로 테스트를 제한한다고 밝혔다.
macOS 앱은 자기 Rex 서버를 스스로 띄우며 다른 서버에도 연결한다.
Linux와 Windows에서는 서버가 이미 돌고, iOS, Linux, Windows 클라이언트는
준비 정도가 제각각이라 아직 테스트에 포함하지 않는다고 했다.
약 50명이 몇 달 동안 매일 쓴 비공개 테스트를 거쳤으며,
초대는 메일링 리스트 순서대로 점점 큰 단위로 보내 한 달 안에
전원에게 보내는 것이 목표라고 적었다.[^testing]

같은 글은 가격에 대한 약속도 담았다.
Rex는 지금도 앞으로도 무료이고 계정이 필요 없으며 직접 호스팅할 수 있다.
상업화 계획은 안정판 공개 전에 따로 말하겠지만
클라이언트와 서버를 직접 수익화하지는 않겠다고 했다.[^testing]
12월 3일의 공개 글은 Alasdair Monk가 썼고,
테스트 두 달 동안 버그 보고와 요청이 수백 개의 개선으로 이어졌으며
Rex가 수만 명의 일상 도구가 되었다는 것이 대기자 명단을 없앤 이유다.[^updates]

### 회사의 계획

Superlogical은 자신들이 “모든 작업을 위한 멀티플렉서”를 만든다고 말한다.
계획은 세 단계다.
먼저 훌륭한 멀티플렉서를 만들고, 그 안의 모든 것을 조합 가능하게 만들며,
프로덕션에서 안전하고 운영 가능하게 만든다.
터미널 멀티플렉서는 그 첫 단계이고, 둘째와 셋째 단계는 아직 설명하지 않았다.
투자자는 Notable Capital, Amplify Partners와 여러 개인 투자자(Patrick Collison,
Tobias Lütke 등)로 소개된다.[^vision]

## 분석

### 터미널 위에 세션 계층을 두는 이유

Rex는 터미널 에뮬레이터라기보다 세션을 서버가 소유하는 구조에 무게가 있다.
화면을 그리는 클라이언트는 여러 개이고 상태는 서버에 하나다.
이 모양은 tmux와 같지만, 클라이언트가 네이티브 앱이고
iOS에서도 같은 세션에 붙는다는 점이 다르다.
사용자 dbmnt는 Rex가 Ghostty, ssh, mosh, tmux를 한꺼번에 대신한다고 요약했다.
터미널 화면은 Ghostty에 가깝고, 전송 계층은 ssh를 대신하며,
세션 복원은 mosh처럼, 멀티플렉싱은 tmux처럼 서버가 맡는다는 설명이다.[^dbmnt]

비전 문서가 내세우는 이유는 작업이 여러 환경에 흩어졌다는 진단이다.
사람이 앞에 앉는 대화형 도구, CI와 백그라운드 작업,
병렬로 도는 에이전트가 각각 다른 시스템에 놓여 있고, AI가 이 분열을 만든 것이
아니라 더 눈에 띄고 비싸게 만들 뿐이라는 주장이다.[^vision]
Rex는 그 사이를 잇는 “오래 가는 세션”을 제안한다.

### 서버는 터미널을 알지 못한다

Hashimoto는 출시 당일 HN 글에서 Rex Server에는 터미널,
pty, VT 스트림에 대한 개념이 전혀 없다고 설명했다.
터미널은 플랫폼 위의 응용 프로그램, 즉 “블록(block)” 하나일 뿐이고,
서버는 일반화된 창 서버에 가깝다는 것이다.
그는 12개월 안에 터미널이 하나도 없는
Rex 화면이 나올 것이라고도 적었다.[^mitchellh]
이 설명을 따르면 지금의 Rex는 터미널이 제품이 아니라 첫 번째 시연인 셈이다.
사용자 Zizizizz도 같은 해석을 폈다.
서버가 제품이고 터미널은 가능함을 보이는 시연이며,
에이전트 작업이 쉬운 것은 블록 구조 덕분의 부산물이라는 것이다.[^Zizizizz]

### AI는 계기이고 구조는 AI 전용이 아니다

Hashimoto는 Lobste.rs에서 Rex의 코드에는
AI나 LLM을 특별히 인식하는 부분이 없다고 답했다.
예외는 Rex와 함께 배포하는 스킬 하나뿐이고, 그것도 마크다운 파일 하나라고 했다.
그가 든 사례는 AI에 반대하는 한 지인이다.
이 지인은 Linux, macOS, Windows 머신을 오가며 오픈소스 소프트웨어를 시험하는데,
Rex로 어디서든 일하고 작업을 여러 운영체제로 옮긴다고 한다.
Hashimoto는 6년 전에도 ssh, tmux, 터미널을 하나로 합치는 생각을 했지만 시장이
없다고 판단해 접었고, 올해 AI가 그 아이디어를 시장성 있게 만들었다고 적었다.
이름 Rex는 Remote EXecution의 줄임말이라고도 밝혔다.
홈페이지가 에이전트를 앞세우는 것은 대중에게 닿기 위한 마케팅이고,
기술적으로 AI에 맞춘 것은 없다는 것이 그의 설명이다.[^mitchellh-lobsters]

### 에이전트가 쓰는 제어 수단

에이전트가 터미널에서 일할 때 지금까지는 화면 텍스트를 읽고
정규식이나 휴리스틱으로 상태를 짐작하는 방식이 흔했다.
Rex는 `rex capture`와 `rex events`로 화면과 이벤트를 구조화해 내놓고,
프로그램이 상태를 직접 알리는 프로토콜을 따로 둔다.
소개 페이지가 “화면 긁기와 깨지기 쉬운 휴리스틱 대신
제대로 된 API”라고 말하는 대목이 이것이다.

사용자 보고는 이 접근이 실제 작업에서 쓰인다는 점을 보여 준다.
theodoretliu는 Claude Code가 새 탭에서 다른 Claude 인스턴스를
띄울 수 있게 된 것을 가장 큰 변화로 꼽았다.
다만 tmux로도 되는 일이어서
능력보다 사용 편의의 개선이라고 덧붙였다.[^theodoretliu]
dtj1123은 탭을 브라우저처럼 최근 사용 순으로 넘기고
싶어서 Rex 스킬(skill)을 읽힌 Claude에게 맡겼더니,
Rex에 그런 기능이 없는데도 20분 만에 구현했다고 보고했다.[^dtj1123]

이 설계에서 에이전트 하네스(harness)는 Rex 안에 들어 있지 않다.
Claude Code나 Codex 같은 에이전트는 pane 안에서 도는 일반 프로그램이고,
Rex는 그것들을 시작하고 기다리고 읽고 입력을 넣는 바깥 제어면이다.
에이전트를 만드는 도구가 아니라 에이전트가 사는 곳을 만드는 도구다.

### 자동 재시작이 가능한 조건

프로그램 재시작은 프로그램이 “나를 되살리는 명령”을
Rex에 직접 알려야 한다는 협력 방식에 기댄다.
이 정보가 없는 프로그램은 Rex가 대신 알아낼 수 없다.
그래서 이 기능의 범위는 Rex 프로토콜을 지원하는 편집기,
REPL, 에이전트의 수에 달려 있다.

## 비평

### 수익 모델과 지속 조건

소개 페이지와 업데이트 글은 Rex가 무료이고 앞으로도 그렇다고 말한다.
동시에 회사는 투자를 받았고, 사용자 데이터는 수집하지 않는다고 한다.
두 문장만으로는 무료 제품이 회사를 어떻게 지탱하는지 알 수 없다.

Hashimoto는 HN에서 사업 모델을 아직 말할 단계가 아니라면서도
클라이언트와 서버를 파는 방식은 아니라고 밝혔다.
예로 든 방향은 두 가지다.
하나는 회사 전체가 Rex 서버를 쓸 때 필요한 접근 통제와
감사, 즉 PAM 범주의 제품이다.
다른 하나는 필요할 때 Windows 머신을 열어 주는,
기계 자체를 공급하는 서비스다.[^mitchellh]
사용자 wmf는 HashiCorp의 전례에서 짐작되듯 엔터프라이즈나
클라우드 제품이 수익원이 되리라고 읽었다.[^wmf]
이 방향이 맞다면 “영원히 무료”가 가리키는 범위는 클라이언트와 서버이고,
그 위에 얹히는 운영 기능은 별개의 제품이 될 수 있다.

Lobste.rs에서는 이 약속 자체에 회의가 나왔다.
stephenr는 벤처 투자를 받은 회사의 “영원히 무료”는
보장할 수 없는 약속이라고 비판했다.[^stephenr]
Hashimoto는 투자자가 요구하는 것은 투자 수익이지 모든 제품의 유료화가 아니며,
Rex가 무료인 것은 사업 계획의 일부라고 답했다.
회사는 영리 법인이고 돈을 벌 계획이지만 클라이언트와 서버에는
요금을 받지 않겠다는 약속이라는 설명이다.[^mitchellh-lobsters-profit]
이 약속이 지켜지는지는 글이 아니라 시간이 검증한다.

### 개방성의 범위

소개 페이지는 열린 프로토콜을 공개했다고
하고, 서버는 직접 운영할 수 있다고 한다.
다만 클라이언트 앱과 서버의 소스 공개 여부와 라이선스는 소개 글에 나오지 않는다.
이 공백은 사용자의 가장 큰 반대 이유가 되었다.
naveensrini는 터미널에 입력하는 모든 것을 맡기는 도구가
오픈소스가 아니면 불안하다고 적었다.[^naveensrini]
ddritzenhoff는 Rex가 마음에 들지만 직장에서 쓰려면 오픈소스가 전제여서,
라이선스가 Apache 2.0인 Herdr를 계속 쓴다고 했다.[^ddritzenhoff]
Rex 사용자 mt_도 서버만이라도 열리기를 바란다고 적었다.[^mt_]

프로토콜에 대해서 Hashimoto는 완전히 문서화해서 공개할 계획이라고 적었다.
소스 코드 없이 “추적이 없다”는 말은 검증할 수 없다는 TeddyDD의 지적에는,
네트워크 스니퍼나 디컴파일로 확인할 수 있고 닫힌 소프트웨어는
오랫동안 그렇게 검증되어 왔다고 답했다.[^TeddyDD][^mitchellh-lobsters-sniff]
공개 계획은 프로토콜에 대한 것이고, 앱과 서버의 소스에 대한 말은 아니다.

텔레메트리가 없다는 주장도 범위를 따져 읽어야 한다.
Hashimoto는 업데이트 확인처럼 자연히 발생하는 통신 말고는
데이터를 보내지 않는다고 설명했다.[^mitchellh]
이 구분은 소개 페이지의 “추적이 없다”는 문장만으로는 드러나지 않는다.

이 범위는 Rex 문서의 개인정보 페이지가 연결별로 적어 두었다.
Rex는 텔레메트리와 사용 분석, 자체 충돌 보고, 계정이나 라이선스 확인이 없다고
하며, Rex가 만드는 모든 외부 연결을 다음 표처럼 열거한다.[^privacy]

| 연결            | 시점                                         | 대상                         |
| --------------- | -------------------------------------------- | ---------------------------- |
| 업데이트 확인   | Mac 앱이 실행될 때와 하루 한 번              | Superlogical의 업데이트 서버 |
| 원격 서버       | 사용자가 추가한 서버에만                     | 사용자가 추가한 서버         |
| 충돌 보고       | iOS 앱에서 공유를 켰거나 TestFlight를 쓸 때  | Apple을 거쳐 Superlogical    |
| 패키지 업데이트 | Linux와 WinGet에서 패키지 관리자가 갱신할 때 | Superlogical의 패키지 저장소 |
| Tailscale       | 사용자가 켰을 때만                           | Tailscale의 서버             |

Mac 앱의 업데이트 확인은 끌 수 없고,
보내는 것은 IP 주소와 앱 이름과 버전이 든 user agent뿐이라고 한다.
계정, 기기 식별자, 시스템 프로필, 사용 방식은 보내지 않는다.
Rex 서버와 `rex` 명령은 기본 설정에서 외부 연결을 맺지 않는다.
내장 Tailscale을 켜면 Tailscale 장치가 자기 로그와 지표를 Tailscale에 올리는데,
이는 Tailscale의 것이고 Superlogical에는 가지 않는다고 설명한다.[^privacy]
같은 페이지는 아직 테스트 중이라 내용이 뒤처질 수 있다고
밝히고, 틀린 곳은 악의가 아니라 실수로 보고 알려 달라고 청한다.

### 연결 방식에 따른 진입 장벽

Rex는 연결을 SSH와 Tailscale에 기대고 있다.
easterncalculus는 Tailscale에서 핑이 되는데도
노트북이 제때 응답하지 않는다는 오류를 만났고, 이런 의존이
구조를 지나치게 복잡하게 만든다고 평했다.[^easterncalculus]
brsiegel은 클라우드 실습 환경의 Windows VM에는 SSH 포트를 열 수도,
Tailscale을 설치할 수도 없어서 쓰지 못한다고 하며,
클라이언트와 서버를 잇는 자체 중계 서버가 있으면 좋겠다고 했다.[^brsiegel]

### 서버 접근권이 곧 모든 세션의 접근권

Rex는 에이전트가 원격 호스트에서 명령을 시작하고,
화면을 읽고, 입력을 보내게 한다.
이 기능은 서버에 들어올 수 있는 쪽이 모든 세션을 읽고
조종할 수 있다는 뜻이기도 하다.
연결은 SSH와 Tailscale로 맺고,
권한을 pane이나 호스트 단위로 나누는 방법은 소개에 나오지 않는다.
`rex send`로 에이전트에게 입력을 넣을 수 있다는 점은
에이전트가 읽는 화면에 외부 문자열이 들어올 때의 위험과도 이어진다.

## 인사이트

### 멀티플렉서는 에이전트 시대의 제어면이 된다

사람이 직접 치던 터미널이 에이전트가 읽고 쓰는 대상이 되면 터미널의
가치는 화면 품질에서 프로그램이 접근하는 방식으로 옮겨 간다.
tmux가 오래 쓰인 이유도 `send-keys`와
`capture-pane`으로 스크립트가 다룰 수 있었기 때문이었다.
Rex는 그 접근 방식을 처음부터 제품의 중심에 둔 시도로 읽힌다.

GN의 wingnut0310은 에이전트를 여러 세션에 띄워 두고 일할 때 가장
번거로운 것이 지금 입력을 기다리는 세션을 찾아다니는 일이라고 적었다.
Activity Mode가 응답 대기 상태만 모아 보여 주는 점이 좋고,
홈 서버나 NAS에 Rex 서버를 띄워 두고 모바일에서 바로 승인하고
확인하는 용도로 써 보겠다고 했다.[^wingnut0310]

### 현재의 가치와 약속된 가치가 갈라진다

HN 사용자들의 평가는 두 갈래로 나뉘었다.
한쪽은 지금 이미 충분하다고 본다.
johnthedebs는 로컬과 원격의 차이가 줄고 세션, 탭, 분할을 프로젝트, 작업,
프로세스로 대응시킬 수 있어서 tmux보다 낫다고 적었다.[^johnthedebs]
다른 쪽은 “모든 작업을 위한 멀티플렉서”가
실현되기 전에는 바꿀 이유가 약하다고 본다.
dgunay는 다른 운영체제의 GUI 앱을 한 창에 자연스럽게 띄우는 수준이 되어야
결정적인 제품이 된다고 하면서도, 지금의 사용감은 좋다고 덧붙였다.[^dgunay]
회사가 말하는 방향과 현재 제품 사이의 거리를 사용자가 직접 재고 있다.

Lobste.rs 사용자 lilyball은 에이전트도 원격 개발도 쓰지 않고 로컬에서만
일한다면 Ghostty나 Terminal.app 대신 Rex를 고를 이유가 있는지 물었다.[^lilyball]
Hashimoto의 답은 앞서 본 AI 반대자 지인의 사례였다.
여러 머신을 쓰는 사람에게 가치가 있고, 한 대만 쓰는 사람에게는 약하다는 뜻이다.
leighmcculloch는 UX가 tmux보다 훨씬 낫지만 자신의 작업이 Claude Desktop 같은
데스크톱 앱으로 옮겨 가서 전성기를 놓친 느낌이라고 적었다.[^leighmcculloch]

### 에이전트 작업의 중심이 터미널을 벗어난다

에이전트를 쓰는 사람들 가운데는 터미널을 거의 열지 않는 사람이 늘고 있다.
tosh는 터미널 대신 텍스트, HTML, 스크린샷,
동영상을 보여 주는 에이전트 UI와 대화하는 시간이 늘었다고 적었다.[^tosh]
galoisscobi는 T3 Code의 LaTeX 렌더링과 대화창 안의 그래프,
대화형 HTML을 경험한 뒤로 TUI로 돌아가기 어렵다고 했다.[^galoisscobi]
Hashimoto의 “터미널 없는 Rex” 예고는 이 흐름에 대한 답으로 읽힌다.
터미널 멀티플렉서가 첫 단계인 이유도,
터미널이 이미 에이전트가 있는 곳이기 때문이다.

### 터미널에서 시작한 계획이 도달할 곳

Superlogical은 터미널이 개발자, 에이전트, 도구,
인프라를 잇기 때문에 출발점으로 좋다고 말한다.
이 논리를 따르면 둘째와 셋째 단계는 같은 세션 모델을
CI와 프로덕션 운영으로 넓히는 일이다.
그때는 터미널 사용자의 편의가 아니라 감사 기록,
권한 분리, 사고 대응 같은 운영 요구가 설계를 이끈다.
Hashimoto가 예로 든 접근 통제 제품이 바로 그 요구에 해당한다.
무료 터미널이 그 요구를 맞추는 제품의 기반이 되는지가 이 계획의 시험대다.

---

[^vision]: Superlogical, [Vision — Superlogical](https://www.superlogical.com/vision)

[^updates]: Superlogical, [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone), 2026-12-03

[^changelog]: Superlogical, [Changelog — Rex](https://www.superlogical.com/rex/changelog), 2026-12-03

[^download]: Superlogical, [Download — Rex](https://www.superlogical.com/rex/download)

[^dbmnt]: <https://news.ycombinator.com/item?id=50756435>

[^mitchellh]: <https://news.ycombinator.com/item?id=50750082>

[^Zizizizz]: <https://news.ycombinator.com/item?id=50751748>

[^theodoretliu]: <https://news.ycombinator.com/item?id=50751716>

[^dtj1123]: <https://news.ycombinator.com/item?id=50751765>

[^wmf]: <https://news.ycombinator.com/item?id=50750166>

[^naveensrini]: <https://news.ycombinator.com/item?id=50750282>

[^ddritzenhoff]: <https://news.ycombinator.com/item?id=50753092>

[^mt_]: <https://news.ycombinator.com/item?id=50751872>

[^easterncalculus]: <https://news.ycombinator.com/item?id=50753102>

[^brsiegel]: <https://news.ycombinator.com/item?id=50753001>

[^johnthedebs]: <https://news.ycombinator.com/item?id=50751891>

[^dgunay]: <https://news.ycombinator.com/item?id=50752235>

[^tosh]: <https://news.ycombinator.com/item?id=50750493>

[^galoisscobi]: <https://news.ycombinator.com/item?id=50750801>

[^mitchellh-lobsters]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_yz7sxg>

[^mitchellh-lobsters-profit]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_0uj6y8>

[^mitchellh-lobsters-sniff]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_9urnix>

[^stephenr]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_fed7il>

[^TeddyDD]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_hxyvdd>

[^lilyball]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_2gyusk>

[^leighmcculloch]: <https://lobste.rs/s/hfgpx2/rex_is_now_available_everyone#c_mhccj9>

[^testing]: Superlogical, [Public testing is beginning](https://www.superlogical.com/updates/public-testing-beginning), 2026-10-05

[^privacy]: Superlogical, [Privacy & Telemetry · Rex Docs](https://www.superlogical.com/rex/docs/reference/privacy)

[^wingnut0310]: <https://news.hada.io/topic?id=38324#cid71100>
