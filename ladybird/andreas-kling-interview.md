# Andreas Kling의 Ladybird와 AI 개발 대담

영상: [“The GitHub Era Is Over” — Andreas Kling on Building a Browser With Rust, AI & $500K a Year](https://www.youtube.com/watch?v=-2K4OPYI3Ho)

HN 토론: <https://news.ycombinator.com/item?id=50909690> (13점, 0개 댓글)

## 요약

JetBrains의 Vitaly Bragilevsky가
Ladybird를 만든 Andreas Kling과 나눈 80분 대담이다.
Kling은 Apple에서 6년 동안 Safari와 WebKit의 성능을 맡았고,
2017년 회사가 정치 활동 쪽으로 기우는 분위기를 이유로 떠났다.

### 중독과 회복

퇴사 뒤 시간이 늘자 약물 사용이 심해졌고, 아내가 약물의 노예가 되었다고
말한 것이 계기가 되어 Sweden의 3개월짜리 무료 재활 program에 들어갔다.
program이 끝나 하루를 채울 일이
없어지자 programming을 시작했다고 말한다(5~12분).

### 독립 browser와 운영

Ladybird는 기존 engine을 가져오지 않은 자체 engine이고,
조건 없는 후원과 기부로만 운영하는 비영리 조직이다.
유급 개발자는 7명, 연간 예산은 50만 달러가량이다.
기본 검색 engine 거래 같은 사용자 수익화는 하지 않으며,
이를 어기면 자신이 해임되고 project를 닫아야 한다고 말한다.
GitHub 공동 창업자 Chris Wanstrath가 100만 달러를 내고
법인 설립도 도왔으며, 지금은 후원사가 이사회에 없다.
후원을 받으려면 알리고 직접 요청해야 한다고 덧붙인다.

| 항목        | Kling의 설명                                  |
| ----------- | --------------------------------------------- |
| 지금 상태   | 대부분의 site는 동작하나 작은 문제가 남음     |
| 약점        | 성능, 다른 browser는 20년 동안 최적화함       |
| 어려운 점   | 알지 못하는 수많은 site의 긴 꼬리             |
| 권하는 대상 | 일반 사용자에게는 당분간 전환을 권하지 않음   |
| alpha 과제  | Linux·macOS packaging, 자동 update, 정책 문서 |

### 외부 pull request 중단

2026년 6월 5일 팀 밖의 pull request를 받지 않기로 했다.
두 달 전에는 문을 닫는 것이 지속 가능하지 않다고
했으나 생각이 바뀌었다고 인정한다.
code를 만드는 값이 거의 사라지면서
낯선 사람의 code를 받는 위험만 그대로 남았다는 이유다.
대신 문제와 원하는 기능을 설명하는 issue를 받고, 구현은 팀이 AI로 직접 한다.
이것을 두고 GitHub식 open source 시대가 끝났다고
말하며, 새 기여자를 어디서 얻을지는 큰 과제로 남는다고 본다(21~27분).

### C++에서 Rust로

C++의 안전성을 쓰는 방식만으로는 풀 수 없다고
보고 자체 언어와 Swift를 차례로 시도했다.
둘 다 옮겨 쓰는 일보다 browser를 개선하는 일이 늘 먼저 선택되어 진척이 없었고,
Swift의 C++ interop도 기대에 못 미쳤다.
2025년 성탄절 무렵 agent 성능을 보고
사람의 편의보다 agent가 잘 아는 언어가 중요하다고 판단해 Rust를 골랐다.
Rust는 큰 object graph에 여전히 번거롭고 community에 까다로운 사람이 있다고
보지만, 직접 쓰지 않으니 상관없다고 말한다.

### LibJS 이식

LibJS의 lexer, parser, AST,
bytecode 생성기를 옮겨 약 25,000줄의 Rust를 2주 만에 만들었다.[^rust]
C++과 Rust를 lockstep으로 함께 돌려 출력이 byte 단위로 같은지 확인했고,
test262 52,898개와 회귀 test 12,461개에서 회귀가 없었다.[^rust]
대담에서는 token 비용을 400달러가량으로 기억하며,
가장 큰 문제로 AI가 문자열을 곳곳에서 복사한 것을 든다(58~63분).

### AI와 일하는 방식

이제는 하루 이틀 걸리는 작업을 맡겨 두고,
build가 무거워 추론보다 local 계산 자원이 병목이라고 한다.
똑똑한 agent를 대화 상대로 두고
실무는 덜 똑똑한 agent에게 나눠 주게 해 context를 지킨다.
진행 상황 질문은 `/btw` 명령으로 context를 더럽히지 않고 한다.
특정 연구소나 제품에 대한 충성은 없으며
더 나은 model이 나오면 바로 바꾸겠다고 말한다.

### 앞으로의 직업

돈을 받고 software를 만들려면 AI를 써야 하며,
사람만의 code review는 무책임하다고까지 말한다.
동시에 누구나 간단한 app을 만들게 되고 전문가는 훨씬 더 높이 올라간다고 본다.
agent 덕분에 밀린 구상을 실행하게 되어 programming이 다시 즐거워졌다고 말한다.

## 분석

### 핵심 주장

code 생산이 싸지면 open source의 병목은 작성이
아니라 의도를 믿을 수 있느냐로 옮겨 간다는 것이다.
그래서 받는 단위를 code에서 문제 설명으로 바꾸고,
source 공개와 외부 기여 수용을 서로 다른 것으로 본다.

### 작은 팀의 지렛대

7명 규모는 모두가 codebase를 빠르게 고쳐도 서로
부딪힘을 감당할 수 있다는 것이 그의 설명이다.
기존 engine이 모두 open source이고 spec과 test가
풍부해 agent가 일하기 좋은 환경이라는 조건도 함께 작용한다.

## 비평

### 위험 계산의 한쪽

위험 대비 가치라는 논리는 code만 따질 때 성립하지만,
기여를 통해 maintainer가 자라는 가치는 issue만으로 이어지기 어렵다.
issue를 기여 수단으로 삼는 방안은 본인도 틀릴 수 있다고 말하는 가설이다.

### 일반화의 범위

code review를 사람만 하는 것이 무책임하다는 말은 비용,
보안 검토의 책임, 작은 project의 사정을 다루지 않는다.
lockstep 비교는 기존 구현이라는 정답이 있는 이식에 강한 방법이며,
새 기능의 개발에는 그대로 적용되지 않는다.

## 인사이트

### 이식의 검증 장치

언어를 바꿀 때는 새 code를 읽는 것보다 옛 구현과 출력을
byte 단위로 맞춰 보는 장치를 먼저 만드는 편이 낫다.
독립된 pipeline부터 고르면 이 비교가 쉬워진다.

### 기여 창구의 재설계

pull request를 닫는 project라면 issue 양식에 재현 절차, 기대 동작,
관련 spec 절을 요구해 설명 자체가 신뢰를 쌓는 기록이 되게 할 수 있다.
잘 쓴 issue를 남긴 사람에게 이름을 남기는 장치가 있으면
끊어진 입문 경로를 일부 대신한다.

---

[^rust]: [Ladybird adopts Rust, with help from AI](https://ladybird.org/posts/adopting-rust)
