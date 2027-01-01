# River-1-Base 공개 가중치 model

원문: [Introducing River-1-Base: Beyond Frontier Efficiency](https://river.ai/river-1-base)

HN 토론: <https://news.ycombinator.com/item?id=51136885> (831점, 194개 댓글)

GN 토론: <https://news.hada.io/topic?id=40095>

## 요약

River AI는 2026년 12월 31일 2.66조 parameter의
open-weight foundation model인 River-1-Base를 공개했다.
token마다 528억 개만 활성화해 sparsity가 약 50배이고,
기본 context는 1M token이다.
4명이 약 60일 동안 NVIDIA GB300에서 만들었다고 밝혔다.
post-training 전의 base model이다.

| 항목          | 발표 수치                                     |
| ------------- | --------------------------------------------- |
| 학습 data     | 15.42조 token                                 |
| 학습 장비     | GB300 GPU 2,304장                             |
| 하드웨어 효율 | MFU 57.3%, goodput 97.7%                      |
| 전체 비용     | 약 138만 GPU-hour, 시간당 $5.45 기준 약 $7.5M |

구조는 62개 layer 전부에 expert 1,536개를 두고 16개를 고르는 sparse MoE다.
n-gram으로 찾는 Engram 조회 table 두 개가
235B parameter를 차지하며 host memory에 둔다.
학습에는 Rust와 CUDA로 처음부터 쓴 자체 engine을 사용했다.
회사는 비공개 평가 data에서 사전 학습 손실이
시험한 open model 중 code와 과학 분야에서 가장 낮다고 주장한다.
가중치는 Hugging Face에 있고, 발표 시점의
license는 파생 model 이름에 “River”를 남기도록 요구한다.

## 분석

### 용량과 계산량의 분리

전체 parameter는 크게 두고 token당 계산은 작게 유지한다.
같은 compute에서 token당 더 많이 배우게 하려는 선택이다.
sparsity가 높으면 GPU 활용률이 떨어지는 것이 보통이므로,
발표의 절반은 그 문제를 푼 system 이야기다.

### base model을 내놓는 사업

회사는 조직이 model을 소유하고 개선하게 하겠다고
말하고, post-training 협업과 API를 함께 안내한다.
가중치 공개가 고객을 학습 service로 데려오는 입구가 되는 구조다.
CEO ibab도 댓글에서 River API의 fine-tuning을 그 용도로 설명했다.[^ibab]

### 작은 팀이라는 메시지

4명과 60일이라는 수치는 성능만큼 강조된다.
wolttam은 이를 AI가 개발을 가속하는 증거로 읽었고,[^wolttam]
MisterMunchkin은 어려운 부분은 수억 달러의 hardware라고 답했다.[^MisterMunchkin]

## 비평

### 손실값과 실제 쓸모의 거리

비교의 중심은 비공개 data의 bits per byte다.
외부에서 재현할 수 없고, coding이나 추론 과제를
얼마나 푸는지를 바로 알려 주지 않는다.
2배에서 10배 많은 compute를 쓴 model을
넘었다는 문장도 이 척도 위에서의 이야기다.

### 추정에 기댄 비교

token 수를 공개하지 않은 model에는 가정한 예산을 넣어 비교했고,
상대의 학습량이 몇 배인지도 추정치다.
효율의 우위를 말하려면 가정이 틀렸을 때 결론이 남는지 보여야 한다.

### 공개의 실제 범위

이름을 남기라는 조건과 함께 사용 제한 조항도 지적됐다.
singpolyma3은 광고 조항보다 선한 목적으로만 쓰라는 조항 때문에
open이 아니라고 말한다.[^singpolyma3]
ibab은 현재 license에 문제가 많다며 새 license를 내겠다고 답했다.[^ibab-license]
쓰려는 조직은 발표문이 아니라 배포 시점의 license를 읽어야 한다.

### 실행 문턱

가중치가 있어도 돌릴 수 있는 곳은 적다.
buckle8017은 받을 용량이 5.3TiB이고 8-GPU node 두 대,
약 150만 달러가 필요하다고 추산했다.[^buckle8017]

## 인사이트

### 소유의 단위는 가중치가 아니라 운영 능력이다

조(兆) 단위 model을 내려받는 권리와 돌리는 능력은 다르다.
대부분의 조직에 open-weight의
이점은 직접 운영보다 공급자를 바꿀 수 있다는 데서 나온다.
여러 inference provider가 실제로 이 model을 제공하는지가 그 이점을 정한다.

### sparse model은 비용 구조를 옮긴다

활성 parameter를 줄이면 계산은 싸지지만 전체 가중치를 올려 둘 memory는 그대로다.
요청이 적은 곳에서는 memory 비용이, 많은 곳에서는 계산 절감이 지배한다.
도입 판단에는 예상 요청량이 먼저 필요하다.

### base model 공개의 가치는 뒤에서 결정된다

발표가 증명하려는 것은 사전 학습의 효율이다.
사용자가 겪는 품질은 post-training에서 갈리므로,
같은 가중치로 누가 어떤 model을 만들어 내는지가 다음에 볼 결과다.

---

[^ibab]: <https://news.ycombinator.com/item?id=51142986>

[^wolttam]: <https://news.ycombinator.com/item?id=51138483>

[^MisterMunchkin]: <https://news.ycombinator.com/item?id=51138845>

[^singpolyma3]: <https://news.ycombinator.com/item?id=51138619>

[^ibab-license]: <https://news.ycombinator.com/item?id=51139756>

[^buckle8017]: <https://news.ycombinator.com/item?id=51140968>
