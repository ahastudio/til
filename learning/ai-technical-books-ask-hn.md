# AI를 배우는 기술서 추천 스레드

Ask HN: [Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831)

## 요약

Hacker News에 올라온 질문 스레드로, 367점에 154개 댓글이 달렸다.
질문자 Hack3r1729는 AI를 배울 책 추천을 구하며,
수학적 세부까지 다루는 책이나 논문이면 이상적이라고 쓴다.

### 추천된 자료

댓글에 오른 자료를 성격별로 묶으면 다음과 같다.

| 성격               | 자료                                                                                                                                                                                                 |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 딥러닝 입문과 실습 | François Chollet의 Deep Learning with Python, Jeremy Howard의 Deep Learning for Coders, Dive into Deep Learning(d2l.ai), Make Your Own Neural Network, Neural Networks and Deep Learning             |
| 딥러닝 이론        | Goodfellow 등의 Deep Learning, Simon Prince의 Understanding Deep Learning, Chris Bishop의 Deep Learning, François Fleuret의 The Little Book of Deep Learning, Alice in the Differentiable Wonderland |
| LLM                | Sebastian Raschka의 Build a Large Language Model (From Scratch), 논문 Attention Is All You Need                                                                                                      |
| 분야 전체          | Russell과 Norvig의 AIMA, Intelligent Systems Compendium, Chip Huyen의 AI Engineering                                                                                                                 |
| 강화학습           | Sutton과 Barto의 Reinforcement Learning: An Introduction, OpenAI Spinning Up                                                                                                                         |
| 통계 기초          | ISLR과 ESLR                                                                                                                                                                                          |
| 영상               | 3Blue1Brown, Andrej Karpathy의 영상, Welch Labs                                                                                                                                                      |

### 책이 아니라 AI에게 물으라는 의견

가장 큰 갈래는 책 대신 AI로 배우라는 주장이다.
m00dy는 책이 수학 수준에 맞춰 적응하지 못하지만
AI는 출발점에 맞출 수 있다고 한다.[^m00dy]
Natsu는 집에 서재가 있는 사람으로서 말하는데, AI가 앉아서
설명하고 되묻는 질문에 배경 지식까지 채워 준다고 한다.[^natsu]
ozgung은 2027년이라면 AI에게 먼저 묻겠다며,
온라인 강좌는 2010년대 기술이고 책은 더 오래되었다고 말한다.[^ozgung]
koliber는 좋은 질문을 던지는 법을 배우는 것이 핵심이고,
LLM에게 어떤 질문을 해야 하는지부터 물으면 된다고 쓴다.[^koliber]

## 분석

### 답이 목표에 따라 갈린다

orbis-tertius는 어떤 측면에 관심이 있는지부터 묻고,[^orbis-tertius]
hatthew는 AI가 컴퓨터처럼 너무 넓어 스택 전체를 깊이
이해하기 어려우니 최상위의 넓은 개념에서 내려가라고 권한다.[^hatthew]
TrackerFF는 수학, 통계, 프로그래밍 선수 과목에서 고전 머신러닝,
딥러닝, LLM으로 가는 지도를 그리고,
질문의 핵심은 수학 배경이 얼마나 탄탄하냐라고 정리한다.[^trackerff]
질문자가 수학적 세부를 원한다고 했지만 시작 수준은 밝히지 않아,
추천이 입문서부터 대학원 교재까지 흩어진다.

### 딥러닝의 수학이 많지 않다는 반론이 있다

Dr_Birdbrain은 딥러닝의 수학적 세부는 놀랄 만큼 많지 않고, 깊은 수학적 통찰의
분야라기보다 전기 기사 같은 “블루칼라 직업”에 가깝다고 한다.[^dr-birdbrain]
jrflo는 이 분야가 경험적이고 제1원리보다 실험에 치중한다며
활성의 절반을 0으로 바꿔 정규화하는 드롭아웃을 예로 든다.[^jrflo-empirical]
pratikdeoghare는 Attention Is All You Need를 오래 열어 보기를
주저했는데, 열어 보니 페이지가 빠졌나 싶을 만큼 단순해서
LLM을 진지하게 보게 되었다고 한다.[^pratikdeoghare]

## 비평

### 책이 출간 즈음에 낡는다는 회의가 반복된다

joss82는 지금 AI에게 원하는 대로 시키는 기법은 다음 세대 모델이
낡게 만들 것이고 책을 내는 과정은 너무 길어 쓸모가 있는
기간이 짧다는 점에서 이를 “쓰라린 교훈”이라 부른다.[^joss82]
cadamsdotcom은 책이 나올 즈음에는 낡고
웹에 무료의 고품질 안내가 많다고 한다.[^cadamsdotcom]
samus는 AI가 너무 넓은 주제여서 단순한 답을 줄 수 없고
이 변화가 교과서에 담기기에는 시간이 부족했다고 본다.[^samus]

### 오래된 교재의 효용에 대한 이견이 있다

m11a는 LSTM과 기본 신경망부터 오늘날까지 10년에 걸쳐 쓰인 책을 따로 읽는 것은
지루하고 수익이 줄어든다며 Bishop의 Deep Learning 한 권을 권한다.[^m11a]
bjornsing은 25년 전에 대학에서 읽은 AIMA가 지금도 관련이 있느냐고
묻고,[^bjornsing] 0xpgm은 지난 10여 년에
재발견된 기법 일부가 90년대에 개발된 것이라고 답한다.[^0xpgm]

## 인사이트

### 도구가 바뀌어도 이해의 층을 쌓는 순서는 남는다

visarga는 2005~2011년의 특징 공학, 2012년 이후의 구조 공학,
2018~2020년 트랜스포머 수렴을 거쳐 지금은 데이터셋, 에이전트,
하네스, 환경 공학의 시대라고 요약하고 질문자에게 조언한다.[^visarga]
jrflo는 LLM으로 가기 전에 딥러닝 전반의 배경을 먼저 쌓으라고
하고, 2022년에 쓰인 Chollet의 책에는 인간 수준의 자연어 처리가
10년 넘게 걸린다는 틀린 예측까지 들어 있다고 한다.[^jrflo-chollet]
lachlan_gray는 기초는 3Blue1Brown, 한참 위의 수준으로는 하드웨어와 확장성의
관점으로 AI 구조를 가르치는 How To Scale Your Model을 권한다.[^lachlan-gray]

### 인프라 쪽 학습 자료를 묻는 요청이 남는다

denvrede는 추론용 인프라를 돌리는 방법을 다룬 자료를 찾는다고 묻는다.[^denvrede]
추천의 대부분이 모델 이론에 몰려 있어,
이 질문에는 이 스레드에서 직접 답이 나오지 않는다.

---

[^m00dy]: <https://news.ycombinator.com/item?id=50855494>

[^natsu]: <https://news.ycombinator.com/item?id=50862364>

[^ozgung]: <https://news.ycombinator.com/item?id=50867624>

[^koliber]: <https://news.ycombinator.com/item?id=50858747>

[^orbis-tertius]: <https://news.ycombinator.com/item?id=50854972>

[^hatthew]: <https://news.ycombinator.com/item?id=50864351>

[^trackerff]: <https://news.ycombinator.com/item?id=50855723>

[^dr-birdbrain]: <https://news.ycombinator.com/item?id=50854922>

[^jrflo-empirical]: <https://news.ycombinator.com/item?id=50855317>

[^pratikdeoghare]: <https://news.ycombinator.com/item?id=50863609>

[^joss82]: <https://news.ycombinator.com/item?id=50854944>

[^cadamsdotcom]: <https://news.ycombinator.com/item?id=50855442>

[^samus]: <https://news.ycombinator.com/item?id=50864739>

[^m11a]: <https://news.ycombinator.com/item?id=50862844>

[^bjornsing]: <https://news.ycombinator.com/item?id=50865414>

[^0xpgm]: <https://news.ycombinator.com/item?id=50864284>

[^visarga]: <https://news.ycombinator.com/item?id=50867555>

[^jrflo-chollet]: <https://news.ycombinator.com/item?id=50855248>

[^lachlan-gray]: <https://news.ycombinator.com/item?id=50855761>

[^denvrede]: <https://news.ycombinator.com/item?id=50863797>
