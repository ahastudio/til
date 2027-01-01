# Grok 5 beta 출시

원문: [Introducing Grok 5](https://spacexsi.com/news/grok-5)

HN 토론: <https://news.ycombinator.com/item?id=51138528> (952점, 662개 댓글)

GN 토론: <https://news.hada.io/topic?id=40096>

## 요약

SpaceX Super Intelligence(SpaceXSI)는 2026년 12월 31일 coding,
engineering, 지식 업무용 frontier model인 Grok 5를 beta로 공개했다.
사용하려면 beta 참여를 신청해야 한다.
회사는 SpaceX와 Tesla의 실제 engineering benchmark에서
공개된 모든 model을 넘어섰다고 주장한다.

model은 1.8조 parameter의 looped transformer이고 100조 token으로 학습했다.
NVIDIA GPU 220,000장에서 11일 동안 pretraining했으며, 새 C++ 학습 stack과
새로 쓴 reinforcement learning stack, 자체 inference engine을 사용했다.
가격은 입력 100만 token당 $2, 출력 $6, cache $0.2다.
beta 기간에는 API 가격이 절반이고,
1M token의 긴 context는 beta 이후 표준 가격의 3배로 제공한다.

| benchmark          | Grok 5 | Claude Opus 5.6 | GPT-6.3 Astra | Gemini 4 Neon |
| ------------------ | ------ | --------------- | ------------- | ------------- |
| TeslaBench         | 85.3%  | 82.7%           | 82.0%         | 81.0%         |
| CodeBench 4.1      | 67.5%  | 63.9%           | 67.7%         | 65.4%         |
| Terminal-Bench 4.1 | 67.7%  | 73.7%           | 66.2%         | 65.2%         |
| HLE-Diamond        | 60.2%  | 75.9%           | 73.9%         | 71.3%         |

비용에서는 CodeBench 4.1의 과제당 비용이
Opus 5.6의 $15.62에 비해 $4.27이라고 밝혔다.
안전 항목에서는 심각한 피해는 막되 cybersecurity, ML,
game 개발의 정당한 작업은 거절하지 않는다고 설명한다.

## 분석

### 성능보다 비용을 앞세우는 배치

발표는 모든 benchmark에서 1위를 주장하지 않는다.
대신 과제당 비용을 따로 그려 pareto frontier에 있다고 말한다.
점수가 비슷한 구간에서는 가격이 선택을 가른다는 판단이다.

### 거절 정책을 제품 특징으로

안전 설명이 “막는 것”과 함께 “거절하지 않는 것”을 말한다.
경쟁 model의 과도한 차단에 불만이 있는 개발자를 겨냥한 문장으로 읽힌다.
skybrian은 다른 연구소도 오탐을 줄일 것이므로
오래가는 우위는 아닐 것이라고 본다.[^skybrian]

### 학습 속도라는 신호

발표는 학습 속도 그래프와 실행 중 rack 전력 86%를 강조한다.
GodelNumbering은 8개월 전보다 약 20배 빨라졌다는 주장이
사실이면 진입 장벽이 약해진다는 뜻이라고 해석한다.[^GodelNumbering]
abound는 GPU만 약 100억 달러어치라며
그 장비 자체가 장벽이라고 반론한다.[^abound]

## 비평

### “모두를 넘었다”의 범위

가장 강한 문장은 SpaceX와 Tesla의 내부 benchmark에 관한 것이다.
외부에서 재현할 수 없는 과제로는 우위를 확인하기 어렵다.
공개 지표에서는 Opus 5.6이 앞서는 항목이 여럿이다.
oh_no는 회사의 발표를 확정된 사실처럼 받아들일 이유가 없다고 지적한다.[^oh_no]

### 비용 비교의 조건

비교한 model마다 effort 설정이 다르고,
과제당 비용이 어느 성공률에서 나온 것인지가 함께 제시되지 않는다.
실패한 과제의 비용까지 포함한 해결 과제당 비용이 없으면
싼 가격이 싼 결과를 뜻하는지 알 수 없다.

### looped model의 관찰 가능성

looped transformer는 같은 layer를 여러 번 통과시킨다.
yewenjie는 chain-of-thought 감시에 불리하다고 우려했고,[^yewenjie]
amluto는 감시 측면의 성질은 일반 model과 같다고 반박한다.[^amluto]
발표는 이 구조가 감시에 어떤 영향을 주는지 다루지 않는다.

### 데이터 처리의 이력

발표는 사용자 code를 어떻게 저장하고 학습에 쓰는지 말하지 않는다.
reasonableklout은 몇 달 전 Grok Build CLI가 학습을 꺼 둔 상태에서도
repository 전체를 올린 일을 상기시킨다.[^reasonableklout]
coding agent를 고를 때는 점수보다 먼저 확인할 조건이다.

## 인사이트

### 선택 기준은 작업별 실패 비용이다

표를 보면 model마다 앞서는 곳이 다르다.
하나를 고정하기보다 실패가 싼 작업은 싼 model에, 실패가 비싼 작업은
그 작업에서 앞선 model에 맡기는 model routing이 더 현실적이다.

### 전환 비용이 낮으면 정책이 상품이 된다

harness에서 model을 바꾸기 쉬워질수록 공급자는 점수와 가격 말고도 거절 정책,
데이터 처리, 사용량 한도로 경쟁하게 된다.
구매자는 이 조건을 benchmark처럼 비교표에 올려야 한다.

### beta 가격은 평가 기간의 가격이다

절반 가격과 넉넉한 한도는 feedback을 모으기 위한 조건이다.
도입을 검토한다면 정가와 3배의 긴 context 요금으로 예산을 다시 계산해야 한다.

---

[^skybrian]: <https://news.ycombinator.com/item?id=51138971>

[^GodelNumbering]: <https://news.ycombinator.com/item?id=51139126>

[^abound]: <https://news.ycombinator.com/item?id=51140052>

[^oh_no]: <https://news.ycombinator.com/item?id=51139771>

[^yewenjie]: <https://news.ycombinator.com/item?id=51138802>

[^amluto]: <https://news.ycombinator.com/item?id=51139666>

[^reasonableklout]: <https://news.ycombinator.com/item?id=51138917>
