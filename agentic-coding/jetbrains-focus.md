# JetBrains Focus와 IDE CLI 발표

원문: [JetBrains says the IDE is “going away.” Here’s what it’s building instead. - The New Stack](https://thenewstack.io/jetbrains-agentic-sdlc-announcement/)

GN 토론: <https://news.hada.io/topic?id=39547>

## 요약

The New Stack의 Ritoban Mukherjee가
2026년 12월 21일 JetBrains의 새 제품 전략을 정리한 기사이다.
JetBrains 제품팀은 12월 15일 블로그에서
사람들이 흔히 떠올리는 형태의 IDE는 사라지고 있다고 밝혔다.
에이전트가 코드 대부분을 쓰면서 빌드, 설계,
테스트, 버그 수정이 편집기 밖에서 이루어진다는 설명이다.
다만 필요한 도구를 하나로 묶는다는 IDE의 바탕 생각은 여전히 유효하다고 본다.
회사가 내놓은 답은 사람을 위한 JetBrains Focus와 에이전트를 위한 IDE CLI이다.

### JetBrains Focus

Focus는 여러 언어, 저장소, 에이전트를 한 화면에서 다루는 새 IDE이다.
무료판은 가벼운 편집기에 여러 에이전트를
관리하는 JetBrains Air를 결합한 형태이다.
언어별 분석, 디버거, 프로파일러가 필요하면 code intelligence 플러그인을 더한다.
서로 다른 기술을 쓰는 프로젝트도 한 작업 공간에서 열 수 있다.
Kazakova는 댓글에서 Focus가 기존 IDE와 플랫폼과
플러그인 API를 함께 쓰므로 나중에 옮기기가 수월할 것이라고 설명했다.

EAP는 2027년에 시작하며, JetBrains는 같은 해부터 IDE 개발 역량을 Focus로 옮긴다.
IntelliJ IDEA, PyCharm, GoLand는 당분간 계속 쓸 수 있다.
기존 라이선스는 Focus의 해당 언어 기능으로 이어진다.
GoLand 구독자는 Focus에서 Go 기능을 쓸 수 있지만 Java 기능까지 얻지는 못한다.

### IDE CLI

IDE CLI는 JetBrains IDE의 코드 분석 엔진을
터미널에서 부를 수 있게 한 명령줄 도구이다.
IDE 창을 열지 않아도 에이전트가 파일을 글자로
검색하는 대신 엔진에 직접 물을 수 있다.
기사는 Netflix가 IntelliJ IDEA의 엔진을 Claude Code와
Codex에 연결해 20~30%의 효율 향상을 얻었다고 전한다.
Netflix는 2026년 7월과 8월에 자사의 Java와 Kotlin 코드로 이를 측정했고,
창 없이 엔진을 부르는 명령줄 도구는 직접 만들어야 했다.
지금은 몇몇 회사가 Java와 Kotlin으로 시험하고
있고, JetBrains는 함께 시험할 설계 협력사를 더 찾고
있으며, 다른 언어로 넓힐 계획이지만 공개 시기는 정해지지 않았다.

### 사용자 반응과 남은 문제

발표에 대한 반응은 갈렸다.
기대하는 개발자도 있었지만 혼란스럽다거나 구독을 해지하겠다는 사람도 있었다.
JetBrains IDE 부문의 성장·매출 책임자 Anastasia Kazakova는
AI를 원하지 않는 사용자를 위한 경험을 없앨 계획은 없으며,
Focus가 사람과 에이전트를 똑같이 지원하게 하겠다고 답했다.

JetBrains는 구독 하나로 Focus와 IDE CLI를 모두 쓸 수 있을 것이라고 밝혔다.
정식 출시일, 기존 IDE의 종료 계획, 구체적인 가격 구조는 발표되지 않았다.
C#과 C++는 Focus에서 처음부터 지원되지 않을 수 있고,
일부 플러그인은 조금 고쳐야 한다.
이와 별개로 2027년 2월 1일부터 IntelliJ IDEA Ultimate는 연 719달러에서
785달러로, All Products Pack은 979달러에서 1,069달러로 오른다.

## 분석

### 편집기와 엔진의 분리

두 제품은 하나의 결정에서 나왔다.
지금까지 IDE에서는 코드를 보여 주는 화면과 코드를 이해하는 엔진이 한 상품이었다.
JetBrains는 이 둘을 떼어, 화면은 Focus의 무료판으로 낮추고
엔진은 사람과 에이전트 모두에게 파는 상품으로 삼으려 한다.
회사도 자신의 가치가 code intelligence 엔진에 있다고 직접 밝혔다.[^jetbrains]

이 방향은 갑자기 나온 것이 아니다.
2026년 3월에는 ReSharper가, 8월부터는 IntelliJ IDEA의 Java와
Kotlin 분석 기능이 VS Code 계열 편집기로 나갔다.[^jetbrains]
다른 회사의 편집기에서도 엔진이 쓸모 있는지 먼저 시험한 뒤,
편집기가 아예 없는 IDE CLI로 넓힌 셈이다.
Focus보다 IDE CLI가 이 전략의 성격을 더 잘 보여 준다.

### 정확한 답의 경제성

에이전트가 텍스트 검색으로 이름을 바꾸려면 후보를 찾고,
파일을 읽고, 고친 뒤 빌드로 확인해야 한다.
같은 이름의 다른 메서드나 라이브러리 안의 코드는 놓치기 쉽다.
IDE 엔진은 심볼을 이미 해석해 두었으므로 실제 사용처를 바로 답할 수 있다.

이 차이는 이제 편의가 아니라 비용으로 계산된다.
사람이 IDE 없이 일할 때의 불편은 측정하기 어려웠지만,
에이전트의 헛수고는 토큰과 시간으로 남는다.
JetBrains로서는 오래 쌓은 엔진의 가치를
고객의 비용 절감액으로 설명할 수 있는 기회이다.

### 무거운 IDE에 대한 응답

Focus의 구조는 에이전트만을 위한 것이 아니다.
플러그인 개발자에게 보낸 글에서 JetBrains는 더 빠른 IDE와 여러 프로젝트를
한 창에서 다루는 기능을 사용자가 오래 요청해 왔다고 설명한다.[^plugin]
Focus에서는 편집, Git, 터미널을 색인 없이 쓰고,
깊은 분석은 필요한 프로젝트에서만 켤 계획이다.[^plugin]

에이전트 여러 개가 저장소를 여러 벌 만들어 일하면 이 구조의 필요는 더 커진다.
변경을 훑어보기만 할 사본까지 모두 색인하면 시간과 메모리가 낭비되기 때문이다.
오래된 성능 불만과 새로운 작업 방식이 같은 해결책으로 모인 것이다.

GeekNews의 hambuga는 데이터베이스 연동과 통합 기능은 아직 JetBrains만 한 것이
없지만, 무겁고 코드를 직접 볼 일이 줄어 덜 쓰게 된다고 적었다.[^hambuga]
기능의 가치는 인정하면서 매일 열어 둘 이유는
줄었다는 이 반응이 Focus가 겨냥하는 지점이다.

## 비평

### Netflix 수치의 단순화

기사는 Netflix가 자사 코드의 처음부터 끝까지 이어지는
과제로 시험해 20~30%의 효율 향상을 확인했다고 전한다.
원래 보고서를 보면 이 범위는 코드 탐색 과제와
전체 개발 과제를 합친 대표값이다.[^netflix]
전체 개발 과제만 설명한 대목에서는 약 10~30%라고 적고 있다.[^netflix]
여기서 효율은 토큰 절감률과 시간 절감률의 평균이다.[^netflix]

시험 조건도 결과를 읽는 데 필요하다.
오류로 멈추거나 예산을 넘기거나 같은
자리를 맴돈 과제는 두 쪽 모두에서 제외했다.[^netflix]
비교에는 맞는 방법이지만, 실제 업무에서 가장 비싼 실패가
줄어드는지는 이 수치로 알 수 없다.
보고서는 두 회사가 함께 진행한 시험을 JetBrains가 자사 블로그에 실은 것이다.
과제 수와 반복 횟수도 나와 있지 않다.

또한 이 수치는 Netflix가 직접 만든 명령줄 도구로 잰 결과이다.
기사는 IDE CLI를 쓰면 공식 지원을 받으며 같은 구성을 만들 수 있다고
전하지만, 정식 제품이 같은 효율을 낸다는 측정은 따로 제시하지 않는다.

### 가격 고정이라는 표현

기사는 인상 전에 구독하면 현재 가격이 앞으로 3년 동안 고정된다고 설명한다.
JetBrains의 공지는 조금 다르다.
2월 1일 전에 구매하거나 갱신하면 현재 가격이 적용되고,
갱신 기간을 최대 3년까지 고를 수 있다는 내용이다.[^price]
1년만 결제한 사람에게 3년 동안 같은 가격을 보장한다는 말은 공지에 없다.

지금 3년을 결제하는 선택에는 다른 위험도 있다.
같은 기간에 회사의 개발 역량은 Focus로 옮겨 가고,
새 제품의 가격과 C#, C++ 지원 시기는 정해지지 않았다.
약 9%의 인상을 피하는 이득과 제품이 바뀌는 동안 묶이는 부담을 함께 따져야 한다.

### 계속 쓸 수 있다는 약속의 빈칸

당분간 바뀌는 것이 없다는 답변은 기존 IDE를 바로 없애지 않는다는 뜻이다.
같은 속도로 기능이 추가된다는 뜻은 아니다.
JetBrains는 IDE 개발 역량을 내년부터 단계적으로 Focus로 옮긴다고
했으므로, 기존 제품에 들어가는 몫은 줄어들 수밖에 없다.

발표 2주 전에는 희망퇴직 프로그램을 시작하며 전체 조직을 줄이고
인력을 옮기겠다고도 밝혔다.[^priorities]
기사는 가격 인상은 다루지만 이 사실은 언급하지 않는다.
고객에게 필요한 정보는 제품이 남아 있는지보다 새 언어
버전과 보안 수정을 언제까지 받는지이다.
이 날짜가 없으면 팀은 이전 일정을 세우기 어렵다.

### 사라지는 것의 범위

에이전트가 코드 대부분을 쓰고
개발자가 IDE를 덜 연다는 전제는 JetBrains의 관찰로 제시된다.
원래 발표에도 이를 뒷받침하는 사용 시간이나 조사 결과는 없다.
기사는 이 전제를 회사의 설명으로 옮기면서 따로 확인하지 않는다.

같은 발표에는 반대 방향의 주장도 있다.
사람은 여전히 코드를 이해해야 하고, 오래 유지할 시스템의
구조와 핵심 알고리즘은 경험 있는 사람이 살펴야 한다는 것이다.[^jetbrains]
이 주장을 함께 읽으면 사라지는 것은 IDE 전체가
아니라 코드를 직접 쓰는 시간이 중심이던 사용 방식에 가깝다.
기사 제목만 읽은 독자는 이 차이를 놓치기 쉽다.

## 인사이트

### 구독 단위의 충돌

IDE는 사람 수로 팔아 왔다.
한 사람이 한 번에 여는 창은 많지 않으므로 사람 수와 사용량이 대체로 비슷했다.
IDE CLI에서는 한 사람이 에이전트 열 개를 돌리고, CI는 사람 없이도 엔진을 부른다.

JetBrains는 같은 구독으로 사람과
에이전트가 모두 엔진을 쓰게 하겠다고 말한다.[^jetbrains]
이 약속이 유지되면 사용량이 늘어도 매출은 늘지 않는다.
사용량으로 요금을 매기면 비용 예측이 쉬운 정액 도구라는 장점이 약해진다.
앞으로 나올 가격표에서 가장 눈여겨볼 항목은
금액보다 CI와 동시 실행을 세는 방식이다.

### 엔진 경쟁의 새 상대

IDE CLI의 경쟁자는 다른 IDE만이 아니다.
언어 서버, 컴파일러가 만드는 색인,
오픈소스 code graph도 에이전트에게 정확한 참조를 알려 주려 한다.
기본적인 사용처 찾기는 점차 무료 도구로도 충분해질 가능성이 크다.

JetBrains가 앞설 여지는 답을 찾은 다음 단계에 있다.
IDE CLI는 안전한 리팩터링과 진단, 실행 중인 프로그램의
디버거와 프로파일러까지 연결하겠다고 한다.[^jetbrains]
검색은 토큰을 줄이지만, 실행 결과를 근거로
고치는 일은 틀린 변경 자체를 줄일 수 있다.
구독료를 정당화하는 쪽은 뒤의 능력일 것이다.

GeekNews에는 이 경쟁을 더 어렵게 보는 의견도 있다.
kallare는 레거시 시스템이 아니라면 AI가 잘 다루는 언어를 고르면 되므로
언어별 사용을 최적화해 주는 가치가 얼마나 될지 의문을 제기했다.[^kallare]
Focus가 ADE 제품들과 경쟁해야 하는데 이미 큰 회사가 수익성을 먼저 따지며
만들기는 쉽지 않을 것이라고도 보았다.[^kallare-ade]
click은 Java와 Kotlin의 언어 서버를 다른 편집기에 제공하는
방안은 많이 늦었고, Swing을 크게 뜯어고쳐 오래 끌고
온 탓에 자원 사용량 문제도 크다고 적었다.[^click]

### 무료 편집기의 역할

무료 Focus는 유료 기능으로 이어지는 배포 경로이기도 하다.
에이전트를 관리하고 변경을 검토하는 화면을 무료로 쓰게 하면,
정확한 분석이 필요한 순간에 유료 플러그인을 바로 제안할 수 있다.
데이터베이스 도구, 프로파일러,
언어별 기능이 각각 별도 IDE에 묶여 있을 때보다 구매의 문턱이 낮다.

반대로 유료 기능의 필요를 느끼지 못하면 사용자는 무료판에 머문다.
코드를 직접 볼 일이 줄어든다는 회사의 진단이 맞을수록 이 가능성도 커진다.
Focus의 성패는 사용자가 얼마나 오래 머무느냐보다, 에이전트의
결과를 믿기 어려운 순간에 얼마나 정확한 확인 수단을 주느냐에 달려 있다.

### 이전을 준비하는 순서

아직 나오지 않은 제품을 기준으로 도구를 바꿀 이유는 없다.
대신 지금 확인해 둘 수 있는 의존성이 있다.
사내 플러그인, 팀이 매일 쓰는 디버거와 데이터베이스 기능, C#이나 C++처럼 늦게
지원될 수 있는 언어를 적어 두면 EAP가 열렸을 때 무엇을 시험할지 분명해진다.

플러그인은 준비할 내용이 더 구체적이다.
Focus에서는 여러 프로젝트가 한 창에 열리고,
어떤 프로젝트는 끝까지 색인되지 않는다.[^plugin]
창 하나가 프로젝트 하나라고 가정하거나 색인이 항상 준비된다고
가정한 플러그인은 켜지더라도 잘못 동작할 수 있다.
호환된다는 말을 설치 가능 여부가
아니라 이 두 가정의 유무로 확인하는 편이 정확하다.

---

[^jetbrains]: The JetBrains Blog, [Redefining the IDE: Intelligence, Delivered Everywhere](https://blog.jetbrains.com/blog/2026/12/15/redefining-the-ide-intelligence-delivered-everywhere/), 2026-12-15

[^plugin]: The JetBrains Blog, [JetBrains Focus: What Changes for IntelliJ Platform Plugin Developers](https://blog.jetbrains.com/platform/2026/12/jetbrains-focus-what-changes-for-intellij-platform-plugin-developers/), 2026-12-21

[^netflix]: The JetBrains Blog, [How Netflix Made AI Coding Agents More Efficient with JetBrains IDE Intelligence](https://blog.jetbrains.com/ai/2026/10/how-netflix-made-ai-coding-agents-more-efficient/), 2026-10-15

[^price]: The JetBrains Blog, [JetBrains Subscription Prices Will Increase on February 1, 2027](https://blog.jetbrains.com/blog/2026/11/30/jetbrains-subscription-prices-will-increase-on-february-1-2027/), 2026-11-30

[^priorities]: The JetBrains Blog, [JetBrains at 26: Our Priorities](https://blog.jetbrains.com/blog/2026/12/01/jetbrains-at-26-our-priorities/), 2026-12-01

[^hambuga]: <https://news.hada.io/topic?id=39547#cid72189>

[^kallare]: <https://news.hada.io/topic?id=39547#cid72255>

[^kallare-ade]: <https://news.hada.io/topic?id=39547#cid72254>

[^click]: <https://news.hada.io/topic?id=39547#cid72192>
