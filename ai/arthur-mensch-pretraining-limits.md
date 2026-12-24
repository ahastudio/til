# Mistral CEO의 pretraining 연구 제한 비판

트윗: [Not a great way for paying back what you learned from others](https://twitter.com/arthurmensch/status/2134902728568774739)

HN 토론: <https://news.ycombinator.com/item?id=50988103> (1370점, 581개 댓글)

GN 토론: <https://news.hada.io/topic?id=39427>

## 요약

Mistral AI의 CEO Arthur Mensch가 2026년 12월 21일에 올린 트윗이다.
Anthropic의 Sam McCandlish가 다음 Opus부터 LLM
pretraining 연구를 막겠다고 알린 트윗을 인용했다.
“남에게 배운 것을 갚는 방법으로는 별로
좋지 않다”는 한 문장에 논문 링크 하나를 붙였다.
이어서 자사 서비스 Le Chat과 `#DeClaude`를 단 농담을 덧붙였다.

링크한 논문은 2022년의 「Training Compute-Optimal
Large Language Models」다.[^chinchilla]
DeepMind가 모델 400개 이상을 학습시켜 계산량이 정해졌을 때 모델의
크기와 데이터의 양을 어떻게 나눌지 밝힌 연구이며,
만든 모델의 이름을 따 Chinchilla라고 부른다.
Mensch는 이 논문의 공동 저자다.

## 분석

### 논문 링크 하나에 담은 주장

트윗은 설명하지 않고 증거를 놓는다.
Chinchilla는 같은 계산으로 더 나은 모델을 만드는 방법을 공개한 연구다.
Anthropic이 위험하다며 막은 주제가 바로 적은
계산으로 강한 모델을 만드는 방법이다.[^anthropic]
업계 전체가 써 온 공개 연구의 저자가, 이제 같은 종류의
연구를 돕지 않겠다는 회사에 그 논문을 내민 것이다.

### 경쟁자이면서 기여자인 사람

Mensch의 말에는 두 자리가 겹쳐 있다.
연구자로서는 공개의 약속이 깨졌다고 말할 자격이 있고,
경영자로서는 경쟁사의 이용자를 데려올 이유가 있다.
Le Chat 해시태그는 뒤쪽 의도를 숨기지 않는다.
이해관계가 있다고 주장이 틀리는 것은 아니지만,
홍보와 비판이 한 트윗에 있다는 점은 감안해야 한다.

## 비평

### 빚이라는 말의 모호함

공개 논문을 쓴 사람에게 갚아야 할 의무가 있는지는 분명하지 않다.
onlyrealcuzzo는 요즘의 큰 회사 가운데 갚는 곳이 없는데
왜 Anthropic에만 묻느냐며, 회사 일반에 던질 질문이라고 했다.[^onlyrealcuzzo]
반대로 stavros는 남이 공개한 연구를 가져다 남이 경쟁하지 못하게 잠그는
데 쓴다며, 서로 믿고 나누는 제도를 악용하는 일이라고 비판했다.[^stavros]
법의 의무가 아니라 관행과 신뢰의 문제라는 점을 가르면 두 말이 함께 성립한다.

### 다루지 않은 안전 논거

트윗은 Anthropic이 내세운 이유에 답하지 않는다.
회사는 이런 방법이 퍼지면 안전장치 없는 강한 모델이 늘고,
한 번 퍼지면 거두어들일 수 없다고 설명했다.[^anthropic]
공개가 옳다고 주장하려면 이 위험이 과장되었거나,
제한이 위험을 줄이지 못한다는 근거가 필요하다.
hodgehog11은 공개된 모델은 방어하는 쪽도 함께 쓸 수 있고,
이번 제한은 안전장치를 연구하는 사람까지 막는다고 했다.[^hodgehog11]
이쪽이 트윗보다 직접적인 반론이다.

### 경쟁을 막는다는 표현

everyday7732는 경쟁을 막는 조치이면서
위험한 능력의 확산도 늦출 것이라고 했다.[^everyday7732]
iagiagiag는 경쟁을 방해하는 것이 아니라 돕지 않을 뿐이라고 구별했다.[^iagiagiag]
자기 서비스의 용도를 정하는 것과 남의 연구를 막는 것은 다르다.
다만 최신 도구를 쓰는지가 연구 속도를 좌우하게 되면 그 차이는 실제로 줄어든다.

## 인사이트

### 공개 연구가 줄어드는 순환

한 회사가 문을 닫으면 다음 연구자도 공개할 이유를 다시 생각한다.
내 결과를 가져간 회사가 내게는 도구를
제한한다면 논문을 미루거나 조건을 붙이게 된다.
이렇게 되면 손해는 큰 연구소보다 논문에 기대는 작은 팀에 먼저 온다.
한 번의 결정보다 이 순환이 시작되는지가 더 중요한 관찰 대상이다.

### 약속으로 바꿀 수 있는 비판

Mistral에도 같은 질문을 돌려줄 수 있다.
비판이 홍보에 그치지 않으려면 어떤 학습 방법과
자료를 언제까지 공개할지 밝히면 된다.
가중치를 공개하는 것과 만드는 방법을 공개하는 것은 다르며,
Chinchilla가 남긴 것은 뒤쪽이다.

### 이용자에게 필요한 정보

이런 논쟁에서 이용자에게 필요한 것은 어느 편에 설지가 아니다.
자기 일이 제한에 걸리는지, 걸리면 어떤 모델이 대신 답하는지,
다른 도구로 옮기는 데 얼마나 드는지다.
abalashov는 하네스(harness)와 모델을 바꾸는 일이 이제 아주 쉽다며
방법을 순서대로 적었다.[^abalashov]
옮기기 쉬운 구조를 갖추어 두면 회사의 결정에 화를 내는 대신 선택할 수 있다.

---

[^chinchilla]: arXiv, [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556), 2022-03-29

[^anthropic]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18

[^onlyrealcuzzo]: <https://news.ycombinator.com/item?id=50989569>

[^stavros]: <https://news.ycombinator.com/item?id=50989270>

[^hodgehog11]: <https://news.ycombinator.com/item?id=50988866>

[^everyday7732]: <https://news.ycombinator.com/item?id=50988807>

[^iagiagiag]: <https://news.ycombinator.com/item?id=50989615>

[^abalashov]: <https://news.ycombinator.com/item?id=50990354>
