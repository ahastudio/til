# open-weight 모델 격차 추이

원문: [How Far Behind Are Open-Weight Models? | Sebastian Raschka, PhD](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html)

HN 토론: <https://news.ycombinator.com/item?id=50748168> (824점, 624개 댓글)

GN 토론: <https://news.hada.io/topic?id=38323>

## 요약

Sebastian Raschka가 2026년 12월 3일에 올린 짧은 글이다.
그는 같은 날 나온 암호 관련 발표들을 보고,
open-weight 모델이 상용 최전선 모델보다 얼마나 뒤처져 있는지 숫자로 확인하고
싶어서 2024년 5월부터 2026년 12월까지의 격차를 그렸다고 쓴다.
글은 원래 LinkedIn에 올린 것이다.

### 지연일수를 재는 방법

비교에는 Artificial Analysis의 Progress Index v1을 쓴다.
같은 곳의 Intelligence Index는 새 모델을 비교하는 데 편하지만,
버전이 바뀔 때마다 평가 항목이 달라져 시점이 다른 점수를 비교할 수 없다.
Progress Index v1은 폐기된 평가와 Intelligence Index에 없는
평가까지 포함해 같은 척도를 유지하고, 문항 반응 이론(item response theory)으로
모델의 점수와 과제의 난이도를 같은 척도에 놓아 추정한다.[^aa]

지연일수는 다음처럼 계산한다.

```text
오픈 웨이트 모델의 가중치가 공개된 날 = 기준일
  └─ 그 모델의 점수를 처음 같거나 넘긴 "공개된 상용 모델"을 과거로 거슬러 찾는다
       └─ 기준일과 그 상용 모델의 출시일 사이의 일수 = 출시 시점의 지연
```

예를 들어 Kimi K3.1 Pro는 공개된 날 Claude Fable 5.1과 같은 수준이었고,
Fable 5.1은 그보다 64일 앞서 나온 모델이었다.
따라서 Kimi K3.1 Pro의 출시 시점 지연은 64일이다.

### 주요 모델의 출시 시점 지연

글의 그림은 open-weight 모델 아홉 개의 지연일수를 점으로 표시한다.
그림에 적힌 값을 시간순으로 옮기면 다음과 같다.

| 모델             | 출시 시점 지연 |
| ---------------- | -------------- |
| Llama 3.1 405B   | 71일           |
| DeepSeek-R1      | 130일          |
| gpt-oss-120b     | 133일          |
| Kimi K2 Thinking | 91일           |
| Kimi K2.5        | 173일          |
| Gemma 4 31B      | 351일          |
| Kimi K3          | 95일           |
| Kimi K3.1 Pro    | 64일           |
| Amazon Ergo      | 175일          |

글은 대표 open-weight 모델 여럿이 출시 때 대략 2개월에서
6개월 뒤처져 있었다고 요약한다.

### 2026년 12월 3일의 격차

글의 두 번째 부분은 같은 날 기준의 구체적인 격차를 표로 보인다.

| 선두 모델                          | 점수 | 처음 일치한 상용 모델        | 12월 3일 기준 지연 |
| ---------------------------------- | ---- | ---------------------------- | ------------------ |
| Claude Fable 5.2(미국 상용 최전선) | 368  | 기준                         | 0일                |
| Kimi K3.1 Pro(중국 open-weight)    | 337  | Claude Fable 5.1(2026-09-01) | 93일, 약 3개월     |
| Amazon Ergo(미국 open-weight)      | 323  | Claude Fable 5(2026-06-09)   | 177일, 약 6개월    |

Kimi K3.1 Pro는 가중치가 11월 4일에 공개되었고 그때 지연은 64일이었다.
12월 3일의 93일은 공개 29일 뒤의 값이다.
Amazon Ergo는 12월 1일에 공개되었고 그때 지연은 175일이었다.
그래서 중국과 미국의 open-weight 선두는 이 척도에서 약 3개월 차이다.
글은 연구소들이 아직 공개하지 않은
모델로 이 점수에 더 일찍 도달했을 수 있다고 덧붙인다.

글의 상용 최전선 계단선에는 GPT-4o, o1-preview, o3, Grok 4,
GPT-5.2, Claude Fable 5(6월 9~12일, 접근은 7월 1일 재개),
Gemini 4 Carbon, Claude Fable 5.2가 주요 지점으로 표시되어 있다.

## 분석

### 격차를 날짜로 바꾸는 방식의 장점

점수 차이가 아니라 일수로 격차를 표현하면
서로 다른 시기의 모델을 같은 눈금에서 볼 수 있다.
“open-weight가 얼마나 뒤처졌는가”라는 질문이 “상용 모델이 이 수준에
도달한 때로부터 며칠 뒤에 공개되었는가”로 바뀌므로,
독자가 지금의 모델 세대와 대조해 의미를 읽을 수 있다.
Progress Index v1이 평가 세트를 바꾸지 않는 척도라는 점도
2024년과 2026년의 모델을 한 그림에 놓을 수 있게 한다.[^aa]

### 출시 시점과 현재 시점이라는 두 가지 지연

글은 지연이 두 가지로 읽힌다는 점을 직접 보인다.
Kimi K3.1 Pro는 공개된 날 64일이었고 29일이 지난 12월 3일에는 93일이다.
최전선이 앞으로 움직이는 동안 같은 open-weight 모델의
격차는 늘어나고, 새 open-weight 모델이 나오면 다시 줄어든다.
그러므로 “3개월 뒤처졌다”는 말은 고정된 값이 아니라 출시 직후의 최저점에 가깝다.
독자가 이 숫자를 인용할 때는 어느 시점의 값인지를 함께 써야 한다.

### 중국과 미국 open-weight 선두의 간격

같은 날의 표는 중국 open-weight(Kimi K3.1 Pro,
93일)와 미국 open-weight (Amazon Ergo, 177일)의 선두를 나란히 놓는다.
이 차이는 약 3개월이다.
[중국의 open-weight 전략](../ai/china-open-weights-winning.md)이나
[미국의 오픈 모델 패러독스](../ai/american-open-model-paradox.md)가
말하는 구도를 숫자로 옮긴 것이다.
Ergo는 [별도 문서](amazon-ergo.md)에서 다룬다.

## 비평

### 지수 하나가 모든 용도를 대표하지 않는다

격차는 Progress Index v1 점수 하나로 계산된다.
이 점수는 문항 반응 이론으로 추정한 일반 능력이고,[^aa] 코딩,
에이전트, 장문 작업처럼 용도마다 다를 수 있는 차이를 드러내지 않는다.
HN에서 jtrn은 자신이 실제로 만들어 낼 수 있는 것을 기준으로 하면
Kimi K3.1 Pro가 좋은 날에 Opus 4.8과 비슷한 정도이고,
반년 전의 Fable 5.0이 하던 일을 오픈 모델로는 아직 못 한다고 적었다.[^jtrn]
반대로 0o777은 소프트웨어 엔지니어링, 시스템 관리,
보안 레드팀 같은 지식 노동의 자동화에서는 중국 모델이 상용 모델과
3~6개월 차이이고 거부 반응은 오히려 적다고 말했다.[^0o777]
같은 숫자가 서로 다른 체감을 낳는 것은 용도별 격차가 다르다는 신호다.

### 공개된 상용 모델만 비교한다

글도 밝히듯 연구소는 아직 공개하지 않은
모델로 이 점수에 더 일찍 도달했을 수 있다.
quicklywilliam은 이 비교가 공개된 상용 모델의 성능을 기준으로
한다는 점을 짚으며, 암호 관련 소식이 많은 지금 open-weight가
Fable보다 6개월 뒤처졌다고 해서 6개월 뒤에 노트북으로
RSA를 깰 수 있다는 뜻은 아니라고 경고했다.[^quicklywilliam]
gpt5는 Claude Mythos가 4월 7일에 미리 공개되었고 Fable 5가 그 안전장치가
걸린 버전이라는 점을 들어, 실제 격차는 6~7개월이 더 맞다고 추정했다.
또 서구 연구소들의 성능 곡선이 9월부터 로그 척도에서도 직선이 아니게 되었는데
중국 모델에서는 아직 그런 변화가 보이지 않는다고 덧붙였다.[^gpt5]
이 추정은 댓글 작성자의 것이고, 글이 계산한 값은 공개 모델만을 기준으로 한다.

### 점수 일치의 불확실성과 사례 선택이 보이지 않는다

그림에는 신뢰 구간이나 점수 오차가 없다.
상용 모델이 “처음 같거나 넘은 날”은 점수가 몇 점만 달라도
며칠이 아니라 몇 달씩 바뀔 수 있는 계단선 위에서 읽은 값이다.
그림에 오른 아홉 개 모델이 어떤 기준으로 골랐는지도 나오지 않는다.
글은 “대표 open-weight 모델이 대략 2~6개월 뒤처졌다”고 쓰지만,
그림에는 Gemma 4 31B의 351일과 Kimi K2.5의 173일도 같은 줄에 있다.
31B 규모의 모델과 1조 파라미터를 넘는 모델을 같은
지연 개념으로 비교하는 것이 적절한지도 설명이 없다.
beckford는 주황색 지연 막대가 과거 쪽(왼쪽)으로
그려져야 더 읽기 쉬울 것이라고 제안했다.[^beckford]

### 벤치마크 점수 자체의 신뢰

DCKing은 벤치마크 점수를 쓰는 한 한계가 있다고 지적했다.
모든 모델이 benchmaxxing을 하지만 정도가 다르고, 중국 open-weight와
일부 상용 모델의 낮은 등급이 특히 심하다고 한 외부 분석을 소개하며,
벤치마크 점수가 시사하는 것보다 격차가 더 크다고 했다.[^DCKing]
dachworker는 이 비교가 모델 하나를 한 번에 돌린 결과인지,
테스트 시점 연산량과 에이전트 수를 늘렸을 때 약한 기본 모델이 같은
수준에 오를 수 있는지를 물었다.[^dachworker]
글은 이 두 질문에 답하지 않는다.

## 인사이트

### 격차의 값은 증류가 막히는지에 달려 있다

xvector는 3개월이라는 격차가 연구소들이
증류(distillation) 방어를 해내지 못했을 때만 성립한다고 보았다.
11월에 OpenAI가 적대적 증류 공격의 성공률을
54%에서 0.2%로 낮췄다고 소개했다.[^xvector]
dyauspitr는 Anthropic이 막은 뒤 Claude로 오픈 모델을 학습시키는 일이 90~99%
줄었다고 추정하고 이것이 중국 모델의 최근 정체의 이유라고 보았다.[^dyauspitr]
mlmonkey는 방어가 늘면 격차가 벌어질 것 같다는 직감을 적었다.[^mlmonkey]
반론도 있다.
agnosticmantis는 닫힌 연구소들이 오픈 모델이 공개한 혁신, 예를 들어 DeepSeek
R1 논문의 GRPO를 오히려 더 크게 이용해 왔다고 짚었다.[^agnosticmantis]
격차가 앞으로 좁아질지 벌어질지는 이 정보 흐름이
어느 쪽으로 더 막히는지에 달려 있다.

### 가격과 속도가 지연의 값을 바꾼다

격차를 날짜로만 말하면 비용이 빠진다.
cmiles8은 몇 주나 몇 달만 기다리면 비용 10%로 가치의
95%를 얻을 수 있다는 그림이 그려진다고 적었다.[^cmiles8]
syntaxing은 미국 호스팅에서 DeepSeek Flash를 캐시 적중과
함께 쓰면 1달러당 1억 토큰이 나와 한 달 7달러 정도만 쓰고,
6개월 넘게 상용 모델에는 돈을 내지 않았다고 말했다.[^syntaxing]
0xbadcafebee는 속도와 컨텍스트 크기가 지능만큼 중요하며,
작은 모델도 초당 1,000토큰으로 충분한 토큰을 쓸 수 있으면
같은 결과를 낼 수 있다고 주장했다.[^0xbadcafebee]
지연일수 하나로 “얼마나 뒤처졌는가”를 말할 때는 같은 작업을 얼마에,
얼마나 빨리 끝낼 수 있는가가 따로 있다는 점을 놓치기 쉽다.

### 경주의 틀이 실용의 틀과 다르다

shermantanktop은 경주 심리가 벤치마크 점수 비교를 낳지만
실제로는 2년 전 모델도 적절한 안전장치가 있으면 어떤 작업에는 충분하다고 적었다.
모두가 원하는 것은 평가용 장치 없이 실제 업무를 혼자 처리해도 믿을 수 있다는
점수이고, 그런 점수는 곧 나오지 않을 것이라는 판단이다.[^shermantanktop]
이 관점에서 지연일수는 연구 경쟁의 지표이고,
사용자가 겪는 선택은 작업별로 필요한 수준과 허용되는 비용 사이에서 이루어진다.
격차가 3개월인지 6개월인지보다 내 작업에 필요한 수준을 넘는
모델이 이미 공개되어 있는지가 현실의 질문이다.

### 가중치를 고정할 수 있고 거부 정책을 따르지 않는다

지연일수는 성능만 비교하지만 댓글에는 성능 밖의 이유가 나온다.
stego-tech는 이 정도 지연이면 가격 차이를 생각할 때 받아들일 만하다고 했다.
내려받아 소유한 가중치는 상용 연구소에서 있었던 것처럼
뒤에서 조용히 성능이 깎이는 일이 없어서, 워크플로가 Qwen 3.8:27B에서
돌아가면 그 버전에 계속 머물러도 된다는 것이다.[^stego-tech]
unitedfirmware는 Anthropic과 OpenAI가 계속 검열하면 성능이 낮은 오픈 모델이라도
상용 모델이 막는 일을 하게 해 주어 앞서게 될 것이라고 보았다.[^unitedfirmware]
erelong은 open-weight와 open source를 구분했다.
가중치를 받아 돌리고 미세 조정할 수 있는 것이 open weight이고,
학습 코드와 데이터까지 공개하는 것이 open source라는 지적이다.[^erelong]
세 댓글은 모두 점수 격차가 아니라 통제권과 정책에서 선택의 이유를 찾는다.

### 같은 주의 발표들과 이어 읽기

글이 쓰인 계기는 “오늘의 암호 발표”다.
같은 주에 나온
[NSA의 즉시 전환 권고](../security/nsa-pqc-immediate-transition.md)와
[Chrome의 P-256 CA 차단](../security/chrome-p256-ca-distrust.md), 그리고
암호 분석 성과를 보고서에 담은 [MiniMax-M4](../ai/minimax-m4.md)를 함께 보면,
open-weight 모델이 상용 최전선을 얼마 뒤에
따라잡는지가 곧 암호 전환의 일정과 연결된다는 독해가 가능하다.
다만 이는 독자의 연결이고 글이 말한 내용이 아니다.
quicklywilliam이 경고했듯 격차의 숫자가 곧 오픈 모델의
암호 해독 능력을 뜻하지는 않는다.[^quicklywilliam]

---

[^aa]: Artificial Analysis, [Artificial Analysis Progress Index v1: Language Model Capability Over Time](https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index)

[^jtrn]: <https://news.ycombinator.com/item?id=50749056>

[^0o777]: <https://news.ycombinator.com/item?id=50749842>

[^quicklywilliam]: <https://news.ycombinator.com/item?id=50749695>

[^gpt5]: <https://news.ycombinator.com/item?id=50748877>

[^beckford]: <https://news.ycombinator.com/item?id=50756616>

[^DCKing]: <https://news.ycombinator.com/item?id=50751997>

[^dachworker]: <https://news.ycombinator.com/item?id=50748841>

[^xvector]: <https://news.ycombinator.com/item?id=50748739>

[^dyauspitr]: <https://news.ycombinator.com/item?id=50751107>

[^mlmonkey]: <https://news.ycombinator.com/item?id=50748911>

[^agnosticmantis]: <https://news.ycombinator.com/item?id=50749936>

[^cmiles8]: <https://news.ycombinator.com/item?id=50750009>

[^syntaxing]: <https://news.ycombinator.com/item?id=50750500>

[^0xbadcafebee]: <https://news.ycombinator.com/item?id=50755846>

[^shermantanktop]: <https://news.ycombinator.com/item?id=50749359>

[^stego-tech]: <https://news.ycombinator.com/item?id=50749515>

[^unitedfirmware]: <https://news.ycombinator.com/item?id=50748964>

[^erelong]: <https://news.ycombinator.com/item?id=50749581>
