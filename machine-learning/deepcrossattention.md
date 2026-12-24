# DeepCrossAttention

원문: [Supercharging transformer residual connections](https://research.google/blog/supercharging-transformer-residual-connections/)

HN 토론: <https://news.ycombinator.com/item?id=50672565> (435점, 161개 댓글)

GN 토론: <https://news.hada.io/topic?id=37987>

## 요약

Google Research가 2026년 11월 23일에 올린 블로그 글이다.
Kyriakos Axiotis와 Thomas Fu가 쓰고,
ICML 2025에 발표한 논문 「DeepCrossAttention: Supercharging
Transformer Residual Connections」을 소개한다.
DeepCrossAttention(DCA)은 층마다 이전 층들의
출력을 학습된 가중치로 골라 합치는 구조다.
글은 같은 품질에 최대 3배 빠르게 도달하고
파라미터는 거의 늘지 않는다고 소개한다.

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

글은 DCA를 항등 사상으로 초기화할 수 있어
처음부터 다시 학습하지 않아도 된다고 설명한다.
끝에서는 비슷한 흐름으로 Moonshot AI의 어텐션 잔차(attention residuals),
하이퍼 연결(hyper-connections), 다양체 제약 하이퍼 연결을 소개한다.
어텐션 잔차는 소프트맥스 어텐션과 층별 의사 쿼리로 이전 층을 고르며, Thinking
Machines의 Inkling 2 모델이 이 설계와 DCA의 Q/K/V 분리를 함께 채택했다고 한다.

## 분석

### 3배와 5배의 차이

글 첫머리는 “최대 3배 빠르게”라고 쓰고
본문은 “최대 5배 적은 학습 단계”라고 쓴다.
두 수치의 기준은 같지 않다.
앞은 같은 품질에 걸리는 시간을, 뒤는 단계 수를 말한다.
단계당 비용이 DCA에서 더 크다면 단계 수의 이득이 시간의
이득보다 작아지므로 두 수치가 다른 것은 자연스럽다.
글은 단계당 비용이 얼마나 늘었는지 숫자로 밝히지 않는다.
HN의 Alpha3031은 여기서 말하는 “빠르다”가 추론이
아니라 학습 속도로 이해된다고 짚었다.[^Alpha3031]

### 구조상의 위치

DCA는 층 방향의 어텐션이라는 아이디어가 이어져 온 계보에 속한다.
ACCount39는 전체 논문이 2025년 것이며 어텐션 잔차가 더 널리 알려졌다고 짚고,
같은 층이 여러 번 도는 루프형 구조와 합칠 수 있을지를 궁금해했다.[^ACCount39]
amluto는 이런 방식을 전부터 생각해 왔다고 썼고,[^amluto]
alfiedotwtf는 층을 가로지르는 연결이 RAM으로 오프로딩하는
사용자에게는 느릴 수 있다고 우려했다.[^alfiedotwtf]
글은 메모리 대역폭이 늘 수 있다고 인정하지만 그 영향을 수치로 주지 않는다.

## 비평

### 시차

HN에서는 논문이 1년 반 전 것인데 블로그 글이 이제 나왔다는 점이 먼저 지적됐다.
starchild3001은 이유를 알 수 없다고 했고,[^starchild3001]
seizethecheese는 추측이라고 전제하며
기술에 주목이 쏠리는 것을 원치 않았을 가능성을 들었다.[^seizethecheese]
octoberfranklin이 2025년이라고 적자 gnabgib은 글의 날짜가
2026년 11월 23일이라고 정정했다.[^octoberfranklin][^gnabgib]
글이 이미 상당한 채택과 성공이 있다고 하는 것은 논문이 발표된 뒤의
다른 연구 결과를 근거로 하며 Google 자신의 모델에 적용했다는 서술은 없다.

### 채택에 대한 추측

serioussecurity는 Google이 발표했다면 쓰고
있지 않을 가능성이 크다고 썼다.[^serioussecurity]
dmd는 “Attention Is All You Need”의 아이디어도 쓰고
있지 않으냐고 되물었다.[^dmd]
spankalee는 Gemini Neon이 Opus에 비해 값이 싸고
빠른 것이 DCA와 관련이 있을지도 모른다고 적었다.[^spankalee]
글에는 DCA가 어느 제품에 쓰였는지 밝히는 문장이 없으므로 이는 추측이다.

### 시각화와 근거

pollorollo는 비교 그래프가 방법 사이에 시간적 관계가
없으므로 선 그래프가 아니라 막대그래프여야 한다고 지적했다.[^pollorollo]
수치 비교의 기준선도 LAUREL-PA, 1x1-DenseFormer, Hyper-Connections로
글이 고른 것이어서 다른 기준선과의 비교는 글만으로 알 수 없다.
실험 규모는 LM1B와 C4와 이미지 분류이고,
수십억 파라미터급 모델에서의 결과는 글에 없다.

## 인사이트

### 당연하게 여긴 더하기를 다시 묻기

잔차 연결은 깊은 신경망을 학습할 수 있게 한 장치여서
오랫동안 바꿀 대상으로 여겨지지 않았다.
DCA의 핵심은 새 부품을 더한 것이 아니라 이전 층의
결과를 모두 같은 비중으로 더하는 관습이 꼭 필요한지 물은 데 있다.
어텐션이 문장 안에서 어느 단어를 볼지 고르게 했다면,
DCA는 네트워크 안에서 어느 단계의 생각을 볼지 고르게 한다.
같은 원리를 다른 축에 적용했다는 점에서, 구조 연구의 다음 후보는
새 연산보다 아직 고정된 규칙으로 남은 연결일 수 있다.

### 깊이가 하던 일의 일부

퍼플렉서티 14 미만에 42층이 아니라 30층이면 충분했다는
결과는 층의 수에 대한 생각을 바꾼다.
글의 설명대로 앞 층의 정보가 묻혀 다시 계산되고 있었다면,
표준 모델의 깊이 일부는 새 계산이 아니라 잃은 것을 되찾는 데 쓰인 셈이다.
이 해석이 맞다면 층을 더 쌓기 전에 있는 층의 결과를 더 잘 쓰는 것이 먼저다.
다만 이 결과는 LM1B에서 얻은 것이어서,
훨씬 큰 모델의 깊이에도 같은 낭비가 있는지는 별개의 질문이다.

### 파라미터는 적고 이동은 많은 비용

파라미터가 0.2%도 늘지 않는다는 말은 비용이 거의 없다는 말과 다르다.
이전 층의 출력을 골라 쓰려면 그것들을 메모리에 남겨 두고 읽어야 한다.
논문도 쌓이는 출력이 깊이에 따라 늘어 메모리와 계산의 부담이 커질 수 있다고
인정하고, 처음과 마지막 몇 층만 따로 쓰는 방법을 제안한다.[^dca-paper]
지금의 하드웨어에서는 계산보다 데이터 이동이 병목일 때가 많으므로,
구조를 비교하는 표에는 파라미터 수와 함께 층마다 읽는 데이터의 양이 있어야 한다.

### 이미 가진 모델에서 시작하는 시험

실무에서 가장 쓸모 있는 성질은 처음에 기존 모델과
똑같이 동작하도록 붙일 수 있다는 점이다.
효과가 없더라도 원래 성능에서 출발하므로 실패의 비용이 추가 학습 시간에 그친다.
새 구조를 평가하려는 팀은 같은 시간만큼 그냥 더 학습한 모델과 비교해야 한다.
글이 0.19와 0.02를 나란히 보여 준 것이 바로 이 비교이며, 비교 대상 없이
좋아졌다는 수치만 있다면 늘어난 학습 시간의 효과와 구별할 수 없다.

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

[^dca-paper]: arXiv, [DeepCrossAttention: Supercharging Transformer Residual Connections](https://arxiv.org/html/2502.06785), 2025-07-23
