# AI 시대 주니어 개발자의 학습 질문

Ask HN: [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074)

GN 토론: <https://news.hada.io/topic?id=39063>

## 요약

akapadia4가 Hacker News에 올린 Ask HN으로, 581점과 424개 댓글을 얻었다.
질문자는 주니어 개발자라고 밝히며, AI 덕분에 생산성이 폭증했지만
그것이 기대받는 성장이기도 하다고 쓴다.
에이전트의 인간 중개자에 그치지 않고 이 분야에 남는 데 필요한 기술을
실제로 배우려면 어떻게 해야 하는지 묻는다.
AI 로그를 건성으로 넘기고 새 정보를 기억하지 못한다는 점이 고민이다.

답변은 크게 다섯 갈래로 나뉜다.

- 직접 하는 연습을 따로 확보하라는 처방이다.
  개인 프로젝트는 AI 없이 하라는 것이다.
- 한 층 아래의 동작 원리를 이해하라는 처방이다.
- AI를 선생으로 쓰되 답을 받는 대신 이해를 검증받으라는 처방이다.
- 기술의 가치가 바뀌었으니 제품과 시스템 설계로 초점을 옮기라는 처방이다.
- 질문의 전제를 거부하거나, 수면과 운동 같은 건강 습관으로 돌리는 처방이다.

## 분석

### 읽는 것과 하는 것의 차이가 중심 논점이다

가장 많이 호응받은 갈래는 학습이 직접 해 보는 데서 나온다는 주장이다.
iainctduncan은 개인 프로젝트를 AI 없이 하라고
조언하며, 읽는 것은 하는 것과 결코 같지 않다고 했다.
업무가 이를 허락하지 않으면 근무 시간의 25%를 날을 가는
데 쓸 수 있는 직장을 찾으라고 덧붙였다.[^iainctduncan]
keeda는 코드를 읽는 것을 듣기만 하고 외국어를 배우는 것에 비유했다.
이해한다고 느끼지만 막상 말할 때는 첫 단어에서 걸린다는 것이다.
다만 무엇이 직접 해 보는 일에 해당하는지가 바뀌고
있어 경계를 모르겠다고 했다.[^keeda]
legacynl은 학습이 고생에서 나오므로 너무 쉽게 만들지 말라고 했고,
LLM이 준 코드 조각을 손으로 다시 치면 정보가 머리에 안착하도록
속도가 늦춰진다고 했다.[^legacynl]

### AI를 학습 도구로 쓰는 구체적 방법

simonw는 Brad Fitzpatrick의 조언을 인용했다.
새로운 낮은 층의 스택을 배울 때마다 보상이 있었고,
AI가 그것을 더 쉽게 만든다는 것이다.
그는 AI로 상호작용형 설명 자료를 만들며 즐겁게 배운다고 했다.[^simonw]
lukasschwab은 에이전트에게 점진적 튜토리얼을 만들게 하고
문서를 보며 직접 완주하는 방식을 썼다.
Go 표준 라이브러리 복습, git 이력 다루기, riverqueue 패턴,
간단한 Terraform 프로바이더 구현이 사례이다.[^lukasschwab]
legacynl은 답을 구하는 대신 자신의 이해를 말하고
비평을 요청하라고 했다.[^legacynl]
tombert는 중고 교재를 사서 숙제 문제를 풀고, AI에게 채점과 약한 부분의
교습을 맡기라는 조언에 jimbokun이 호응했다.[^tombert][^jimbokun]

### 기술의 가치 자체가 바뀌었다는 갈래

mday404는 코딩을 잘하게 되는 일이 더는 중요하지 않을 수 있다고 했다.
우연히 익힌 시스템 설계와 제품 설계 능력이 훨씬 중요해졌고,
이제는 코드를 읽을 필요조차 없을 때가 많다는 것이다.[^mday404]
tsunamifury는 코드가 처음부터 요점이 아니었고,
석유 시대의 석탄과 같다고 했다.[^tsunamifury]
adam_arthur는 퇴화하는 기술은 대체로 이미 덜 중요해진 기술이며,
자신은 AI를 상대 삼아 어느 때보다 빨리 새 분야를 배운다고 했다.[^adam_arthur]
반대로 Jtarii는 앱을 잘 구성하는 기술이 1년 안에 의미가 없어지고
남는 것은 상위 아이디어뿐일 것이라고 했다.[^jtarii]

## 비평

### 이해와 학습을 같은 것으로 취급하는가

simonw의 상호작용형 설명 자료에 대해 bocytron은
그것이 이해일 뿐 학습이 아니라고 반박했다.
기술은 매일 현실에서 연습해야 쌓이며,
우리는 코드 작성 기술과 아키텍처 결정까지 맡기고 있다는 것이다.
최종 결정을 내릴 때도 먼저 AI에게 묻는 개발자가 많다고 했다.[^bocytron]
이 반론은 질문자의 증상인 AI 로그를 건성으로 넘기는 습관과 맞닿아 있다.

### 직장이 성장의 장소가 아닐 수 있다

zeroonetwothree는 서로 충돌하는 세 가지를 짚었다.
직접 하지 않으면 이해할 수 없고, 사실상 AI가 짠 코드는 이해하기 어렵고
곧 바뀔 터라 동기가 낮으며, AI가 나아지면 어떤 기술이
장기적으로 가치 있는지도 알 수 없다는 것이다.[^zeroonetwothree]
JeremyNT는 지난 1년 동안 코딩 보조에서 거의 전부를 AI가 하는 쪽으로 급변했고,
코드가 어떻게 동작하는지 아는 일은 가치가 낮아질 것이라고 보았다.[^jeremynt]
bluGill은 남이 쓴 코드를 이해하기 어려운 것은 AI에 한정되지 않으며
직접 쓰지 않으면 이해하지 못한다고 반박했다.[^blugill-ask]
random3는 AI가 개인의 성과와 무관하게 나아지므로 새 직장은 더는 좋은
성장 환경이 아니고 호기심을 따라 부업으로 쌓으라고 했다.[^random3]
throw-the-towel은 주의하라는 조언이 좋지만,
어떤 직장은 신중할 시간이 없는 경쟁에 갇혀 있다고 했다.
이 때문에 지난달 해고되었다고 쓰면서
자신의 기술 문제일 수 있다고 덧붙였다.[^throw-the-towel]

### 비유의 한계

ChrisMarshallNY는 계산기와 개인용 컴퓨터가 처음 나왔을 때와 같으며,
도구를 배우고 AI를 뇌의 확장으로 삼으라고 했다.[^chrismarshallny]
shimman은 계산기 때 그랬다는 역사적 근거가 있는지 물었다.[^shimman]
michaelrpeskin은 어셈블리를 손으로 쓰던 시절을 들어,
컴파일러가 낫게 되자 그만두었고 지금은 어셈블러를 열 수 없지만
그것이 자신을 더 멍청하게 만든 것은 아니라고 했다.[^michaelrpeskin]
이 비유는 AI가 컴파일러처럼 신뢰할 만한
추상화 층인지에 따라 성립 여부가 달라진다.

### 질문을 거부하는 시각

gspr는 뇌를 외주하는 어리석음을 멈추라고 답했고,
이대로 가면 사회가 진창이 될 것이라고 우려했다.[^gspr]
sph와 bluefirebrand는 이런 우려를 공유하는 사람들과 연결되고
싶다고 했다.[^sph][^bluefirebrand]
4ndrewl은 기계에 지시해 코드를 쓰게 하는 사람은 개발자가 아니고,
개발자는 코드를 쓰는 사람이라고 선을 그었다.[^4ndrewl]
반면 bigmattystyles는 멍청해지고 있다고
느끼는 것이 학습의 첫걸음이며 자기 인식은 값지다고 했다.
jswelker는 행동을 바꾸지 않으면 소용이 없다고
받았다.[^bigmattystyles][^jswelker]

## 인사이트

### 학습과 업무를 분리한 시간을 둔다

질문자의 문제는 업무 산출과 학습이 같은 도구 안에서 섞여 학습이 사라지는 것이다.
iainctduncan의 25% 원칙과 lukasschwab의 튜토리얼 방식은 같은 해법,
곧 업무 시간과 학습 시간을 분리하는 일이다.[^iainctduncan][^lukasschwab]
학습 시간에는 AI에게 답이 아니라 과제와 채점을
맡기는 구조가 위 답변들에서 가장 구체적이다.
이 방식으로도 이해가 쌓이지 않는다면 그때 방법을
바꿔야 한다는 점이 이 처방의 실패 조건이다.

### 한 층 아래를 이해한다

simonw에 jghn이 호응해, 자신이 일하는 추상화 층의 한 단계 아래가
어떻게 작동하는지 알아 두라는 조언을 들었다고 했다.
마법으로 받아들이고 넘어가지 말고
왜 마법처럼 보이는지를 알아내라는 것이다.[^jghn]
AI가 코드를 대신 써 주는 상황에서도 이 층 아래의
이해는 AI의 산출물이 맞는지 판단하는 근거가 된다.

### 가치가 어디로 이동하는지는 아직 합의되지 않았다

한쪽은 코드가 처음부터 요점이 아니라고
하고, 다른 쪽은 직접 쓰는 능력이 사라지고 있다고 걱정한다.
JeremyNT의 말대로 1년 뒤의 작업이 어떨지 모르기 때문에
어느 기술이 오래 남을지를 단정할 수 없다.[^jeremynt]
이 불확실성 아래에서 주니어에게 가능한 결정은 한 가지 기술에 걸기보다,
spyckie2가 말한 것처럼 취향과 끈기, 품질 기준으로 스스로를 평가하고
과거의 자신과 비교하는 일이다.[^spyckie2]

---

[^iainctduncan]: <https://news.ycombinator.com/item?id=50906760>

[^keeda]: <https://news.ycombinator.com/item?id=50907966>

[^legacynl]: <https://news.ycombinator.com/item?id=50906932>

[^simonw]: <https://news.ycombinator.com/item?id=50906511>

[^lukasschwab]: <https://news.ycombinator.com/item?id=50907575>

[^tombert]: <https://news.ycombinator.com/item?id=50907720>

[^jimbokun]: <https://news.ycombinator.com/item?id=50911377>

[^mday404]: <https://news.ycombinator.com/item?id=50906864>

[^tsunamifury]: <https://news.ycombinator.com/item?id=50908396>

[^adam_arthur]: <https://news.ycombinator.com/item?id=50908946>

[^jtarii]: <https://news.ycombinator.com/item?id=50911617>

[^bocytron]: <https://news.ycombinator.com/item?id=50907253>

[^zeroonetwothree]: <https://news.ycombinator.com/item?id=50906524>

[^jeremynt]: <https://news.ycombinator.com/item?id=50911160>

[^blugill-ask]: <https://news.ycombinator.com/item?id=50906639>

[^random3]: <https://news.ycombinator.com/item?id=50907719>

[^throw-the-towel]: <https://news.ycombinator.com/item?id=50906944>

[^chrismarshallny]: <https://news.ycombinator.com/item?id=50909665>

[^shimman]: <https://news.ycombinator.com/item?id=50910141>

[^michaelrpeskin]: <https://news.ycombinator.com/item?id=50908214>

[^gspr]: <https://news.ycombinator.com/item?id=50906440>

[^sph]: <https://news.ycombinator.com/item?id=50906848>

[^bluefirebrand]: <https://news.ycombinator.com/item?id=50906612>

[^4ndrewl]: <https://news.ycombinator.com/item?id=50907640>

[^bigmattystyles]: <https://news.ycombinator.com/item?id=50907615>

[^jswelker]: <https://news.ycombinator.com/item?id=50908297>

[^jghn]: <https://news.ycombinator.com/item?id=50908047>

[^spyckie2]: <https://news.ycombinator.com/item?id=50909904>
