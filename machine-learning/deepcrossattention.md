# DeepCrossAttention

원문: [Supercharging transformer residual connections](https://research.google/blog/supercharging-transformer-residual-connections/)

HN 토론: <https://news.ycombinator.com/item?id=50672565> (435점, 161개 댓글)

GN 토론: <https://news.hada.io/topic?id=37987>

## 요약

Google Research가 2026년 11월 23일에 올린 블로그 글이다.
Kyriakos Axiotis와 Thomas Fu가 쓰고, ICML 2025에 발표한 논문
「DeepCrossAttention: Supercharging Transformer Residual Connections」을
소개한다.
DeepCrossAttention(DCA)은 층마다 이전 층들의 출력을 학습된 가중치로 골라 합치는
구조다.
글은 같은 품질에 최대 3배 빠르게 도달하고 파라미터는 거의 늘지 않는다고
소개한다.

문제의식은 잔차 연결(residual connection)에 있다.
표준 잔차 연결은 층의 출력과 입력을 점별로 더한다.
계산은 가볍지만 이전 표현을 모두 같은 비중으로 다루기 때문에 깊은 네트워크에서는
앞 층의 세밀한 정보가 평균에 묻히는 정보 희석이 일어난다고 설명한다.
그러면 네트워크가 그 정보를 다시 계산해야 한다.

DCA는 이를 동적 라우팅 문제로 바꾼다.
핵심 장치는 둘이다.

| 장치                  | 내용                                                                               |
| --------------------- | ---------------------------------------------------------------------------------- |
| 동적 층 라우팅        | 토큰마다 정적 학습 기저와 입력 의존 투영을 합쳐 혼합 가중치를 계산                 |
| 깊이 방향 교차 어텐션 | 토큰 사이가 아니라 층 사이에 어텐션을 적용하고, Q/K/V를 나눠 이전 층 임베딩을 조회 |

글이 제시한 실험 결과는 다음과 같다.

| 항목          | 수치                                                                                 |
| ------------- | ------------------------------------------------------------------------------------ |
| 도달 속도     | C4와 LM1B에서 표준 트랜스포머 성능에 최대 5배 적은 학습 단계로 도달                  |
| 파라미터 절감 | 같은 학습 수준에서 파라미터를 최대 30~40% 줄일 수 있음                               |
| 깊이 절감     | LM1B에서 퍼플렉서티 14 미만을 내려면 표준은 42층, DCA는 30층(29% 감소)               |
| 추가 비용     | 전체 모델 크기의 0.2% 미만의 파라미터                                                |
| 후장착        | 사전 학습된 모델에 DCA를 붙여 이어서 학습하면 LM1B 퍼플렉서티 0.19 감소(표준은 0.02) |
| 연결 이력 k   | k를 1에서 24로 늘리면 퍼플렉서티가 15.14에서 14.35로 감소                            |

글은 DCA를 항등 사상으로 초기화할 수 있어 처음부터 다시 학습하지 않아도 된다고
설명한다.
끝에서는 비슷한 흐름으로 Moonshot AI의 어텐션 잔차(attention residuals),
하이퍼 연결(hyper-connections), 다양체 제약 하이퍼 연결을 소개한다.
어텐션 잔차는 소프트맥스 어텐션과 층별 의사 쿼리로 이전 층을 고르며,
Thinking Machines의 Inkling 2 모델이 이 설계와 DCA의 Q/K/V 분리를 함께
채택했다고
한다.

## 분석

### 3배와 5배의 차이

글 첫머리는 “최대 3배 빠르게”라고 쓰고 본문은 “최대 5배 적은 학습 단계”라고
쓴다.
두 수치의 기준은 같지 않다.
앞은 같은 품질에 걸리는 시간을, 뒤는 단계 수를 말한다.
단계당 비용이 DCA에서 더 크다면 단계 수의 이득이 시간의 이득보다 작아지므로
두 수치가 다른 것은 자연스럽다.
글은 단계당 비용이 얼마나 늘었는지 숫자로 밝히지 않는다.
HN의 Alpha3031은 여기서 말하는 “빠르다”가 추론이 아니라 학습 속도로
이해된다고 짚었다.[^Alpha3031]

### 구조상의 위치

DCA는 층 방향의 어텐션이라는 아이디어가 이어져 온 계보에 속한다.
ACCount39는 전체 논문이 2025년 것이며 어텐션 잔차가 더 널리 알려졌다고 짚고,
같은 층이 여러 번 도는 루프형 구조와 합칠 수 있을지를 궁금해했다.[^ACCount39]
amluto는 이런 방식을 전부터 생각해 왔다고 썼고,[^amluto]
alfiedotwtf는 층을 가로지르는 연결이 RAM으로 오프로딩하는 사용자에게는 느릴 수
있다고 우려했다.[^alfiedotwtf]
글은 메모리 대역폭이 늘 수 있다고 인정하지만 그 영향을 수치로 주지 않는다.

## 비평

### 시차

HN에서는 논문이 1년 반 전 것인데 블로그 글이 이제 나왔다는 점이 먼저 지적됐다.
starchild3001은 이유를 알 수 없다고 했고,[^starchild3001]
seizethecheese는 추측이라고 전제하며 기술에 주목이 쏠리는 것을 원치 않았을
가능성을 들었다.[^seizethecheese]
octoberfranklin이 2025년이라고 적자 gnabgib은 글의 날짜가 2026년 11월
23일이라고 정정했다.[^octoberfranklin][^gnabgib]
글이 이미 상당한 채택과 성공이 있다고 하는 것은 논문이 발표된 뒤의
다른 연구 결과를 근거로 하며 Google 자신의 모델에 적용했다는 서술은 없다.

### 채택에 대한 추측

serioussecurity는 Google이 발표했다면 쓰고 있지 않을 가능성이 크다고
썼다.[^serioussecurity]
dmd는 “Attention Is All You Need”의 아이디어도 쓰고 있지 않으냐고
되물었다.[^dmd]
spankalee는 Gemini Neon이 Opus에 비해 값이 싸고 빠른 것이 DCA와 관련이
있을지도 모른다고 적었다.[^spankalee]
글에는 DCA가 어느 제품에 쓰였는지 밝히는 문장이 없으므로 이는 추측이다.

### 시각화와 근거

pollorollo는 비교 그래프가 방법 사이에 시간적 관계가 없으므로 선 그래프가 아니라
막대그래프여야 한다고 지적했다.[^pollorollo]
수치 비교의 기준선도 LAUREL-PA, 1x1-DenseFormer, Hyper-Connections로 글이
고른 것이어서 다른 기준선과의 비교는 글만으로 알 수 없다.
실험 규모는 LM1B와 C4와 이미지 분류이고, 수십억 파라미터급 모델에서의 결과는
글에 없다.

## 인사이트

### 후장착 가능성이 갖는 의미

글에서 실무에 가장 가까운 정보는 사전 학습된 트랜스포머에 DCA를 붙여 짧게 더
학습하면 퍼플렉서티가 0.19 내려간다는 부분이다.
같은 시간 동안 일반 학습을 이어 가면 0.02만 내려간다는 비교가 붙는다.
이미 학습한 모델이 있는 팀이 DCA를 시험해 보는 비용은 처음부터 학습하는 비용보다
작다.
다만 이 수치는 LM1B라는 작은 벤치마크에서의 것이어서,
자기 모델에서 같은 폭의 이득이 나는지는 직접 재 보아야 한다.

---

[^Alpha3031]: <https://news.ycombinator.com/item?id=50673737>

[^ACCount39]: <https://news.ycombinator.com/item?id=50673144>

[^amluto]: <https://news.ycombinator.com/item?id=50674842>

[^alfiedotwtf]: <https://news.ycombinator.com/item?id=50674932>

[^starchild3001]: <https://news.ycombinator.com/item?id=50674345>

[^seizethecheese]: <https://news.ycombinator.com/item?id=50674386>

[^octoberfranklin]: <https://news.ycombinator.com/item?id=50673151>

[^gnabgib]: <https://news.ycombinator.com/item?id=50673167>

[^serioussecurity]: <https://news.ycombinator.com/item?id=50673199>

[^dmd]: <https://news.ycombinator.com/item?id=50673315>

[^spankalee]: <https://news.ycombinator.com/item?id=50673652>

[^pollorollo]: <https://news.ycombinator.com/item?id=50674574>
