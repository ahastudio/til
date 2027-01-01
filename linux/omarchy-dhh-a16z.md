# DHH의 Omarchy와 agent 시대 대담

영상: [Why AI Has DHH Working 16-Hour Days](https://www.youtube.com/watch?v=TtOoLanFzGw)

HN 토론: <https://news.ycombinator.com/item?id=50819326> (2점, 0개 댓글)

## 요약

a16z의 Martin Casado와 Anish Acharya가 Ruby on Rails를
만든 David Heinemeier Hansson(DHH)과 나눈 52분 대담이다.
DHH는 자신의 Linux 배포판 Omarchy를
agent 시대를 위한 첫 native 운영체제라고 소개한다.

### agent와 Linux

Linux를 어렵게 하던 terminal 중심의 사용, 많은 config 파일,
난해한 error message가 agent에게는 장점이 된다는 것이 중심 주장이다.
macOS의 단축키는 설정 app에서 손으로 하나씩 바꿔야 하지만,
Linux에서는 agent에게 말하면 운영체제 자체를 고친다.
DHH는 5~6개월 동안 Omarchy의 code를 손으로 한 줄도 쓰지 않았고,
agent를 통해 수십만 줄을 썼다고 말한다.
Apple을 떠난 이유로는 App Store의 30% 수수료와 개발자와의 관계를 든다(3~8분).

### 앱 장벽과 모바일

생태계의 잠금은 앱이 있느냐에 달려 있었는데,
개발 비용이 0에 가까워지면 그 잠금이 풀린다고 본다.
community의 한 사람이 2주 동안 Adobe Lightroom을 다시 만든 사례를 든다.
desktop 다음은 모바일이라며,
Google과 Apple의 양분 구도도 흔들릴 수 있다고 말한다(8~11분).
word processor와 Photoshop 같은 앱 부류는
agent가 직접 처리해 사라질 것이라고 예상한다.

### 취향과 마지막 2%

code를 쓰는 일이 줄어도 취향과 완벽주의는 남는다고 본다.
처음 80%에서 흥미를 잃는 project가 많지만,
자신은 마지막 2%에서 만족을 얻는다고 말한다.
그래서 지금은 하루 16시간 일하며,
건강과 잠에는 위험할 만큼 빠져드는 때라고 인정한다.
6만 명의 생산력을 6만 명의 조직 없이 쓰는 것이 매력이라고 말한다(17~21분).

비용은 크지 않다고 한다.
Claude 구독 세 개를 두고, 대부분의 주에는 200달러짜리 한 개로 충분하다고 말한다.

### super intelligence와 open weight

software 개발에서는 이미 super intelligence에 이르렀다고 보지만,
Unitree 사람들은 robot의 기계 쪽은 4~10년이 걸릴 수 있다고 본다고 전한다.
open source와 open weight model은 두 연구소의
양분을 막는 견제 장치라며 필수라고 말한다.
1990년대 암호화 규제 논쟁에 빗대 정부가 AI를
접수하거나 두 회사만 남는 상황을 우려한다.
frontier 연구소의 선두를 반기면서도 경쟁이 있어야 한다는 입장이고,
DGX Spark에서 Qwen 3.8 Flash Next가 쓸 만하게 돈다고 예를 든다(26~31분).

### macOS를 넘겠다는 목표

macOS 사용자가 1억 8천만 명 정도라며,
3년 안에 Linux가 그보다 커지는 것이 `과대망상 같은 목표`라고 말한다.
12개월 안에도 가능성은 있으나 과반의 확률로 보지는 않는다(34~36분).
먼 미래를 상상하기보다 지금의 도구로
만드는 일에 집중해 AI 과열을 피한다고 덧붙인다.

### community와 demo 문화

John Carmack, Tim Sweeney, Mitchell Hashimoto처럼 직접 software를
만들어 온 사람들이 모두 AI를 받아들였다고 말한다.
직업의 앞날을 걱정하는 개발자에게는 공감하면서도 뒤로 돌아갈 길은 없다고 한다.
가명의 hacker가 돌아오는 현상과 1990년대 demo 문화를
Omarchy의 ASCII screensaver에 담으려는 것을 함께 이야기한다.

## 분석

### 핵심 주장

agent가 config와 command line을 다루게 되면서
운영체제의 약점과 강점이 뒤바뀌었다는 것이다.
여기에 앱 개발 비용의 하락이 더해지면
25년 동안 닫혀 있던 새 운영체제의 창이 열린다는 논리다.

### 사람의 몫

DHH는 code 작성이 아니라 무엇이 어긋났는지 알아보는 눈을 사람의 역할로 본다.
다만 그 역할이 언제까지 남을지는 모른다고 스스로 말한다.

## 비평

### 점유율 전망의 근거

앱을 agent가 다시 만들 수 있다는 것은 Lightroom 재현 사례 하나에 기댄다.
하드웨어 지원, 사내 관리, 접근성, 지원 창구처럼 운영체제를
바꾸지 못하게 하는 다른 이유는 다뤄지지 않는다.

### 이해관계와 어조

말하는 사람은 Omarchy를 만드는 당사자이고,
a16z는 대담에서 언급한 회사에 투자했을 수 있다고 영상 설명에 밝힌다.
AI에 반대하는 사람들을 한 집단으로 묶어 말하는
대목은 반대의 구체적인 이유를 다루지 않는다.

### 보안

agent에게 운영체제 전체를 고치게 하고 서명을 넣어 문서를 보내게 하는 방식은
편하지만, 잘못 고친 설정이나 주입된 지시의 피해 범위는 이야기되지 않는다.

## 인사이트

### agent가 다루기 쉬운 설정

agent 사용을 고려하는 도구라면 설정을 text 파일로 두고, 모든 동작에 command를
제공하며, error message에 원인과 위치를 적는 것이 채택에 도움이 된다.

### 되돌릴 수 있는 변경

운영체제를 agent가 고치게 한다면 설정을 Git으로 추적하고
snapshot으로 되돌릴 수 있게 하는 것이 먼저다.
서명이나 발송처럼 되돌리기 어려운 동작은
사람의 확인을 거치게 하는 편이 안전하다.
