# 업무별 의사결정 모델 학습

원문: [You probably want to train your own decision model.](https://www.gradiated.com/library/train-your-own-decision-model/)

HN 토론: <https://news.ycombinator.com/item?id=51009503> (211점, 49개 댓글)

GN 토론: <https://news.hada.io/topic?id=39609>

## 요약

Gradiated의 Charley Carriero가 2026년 12월 21일에 쓴 글이다.
Gradiated는 PostHog가 소유한 브랜드다.
콘텐츠 검토나 보안 점검처럼 같은 판단을 대량으로 반복하는 일에는
범용 LLM보다 직접 학습한 작은 의사결정 모델(decision model)이 낫다고 주장한다.
의사결정 모델은 글을 쓰는 대신 정해진 선택지마다 정답일 확률을 돌려준다.
저자는 이를 새로운 모델 분야가 아니라 전통적인 classifier의 발전형으로 본다.

수요는 이미 크다.
첫 의사결정 모델 Jev가 OpenRouter에 나온 지 13주 만에
이런 모델이 전체 요청의 21%를 차지했다.
이 수치는 요청 건수 기준이며,
토큰이나 지출로 재면 비중이 훨씬 작다.[^openrouter]

글은 채팅 모델이 의사결정 모델로 바뀌는 과정을 세 단계로 설명한다.

1. 의사결정 모델은 입력을 읽는 prefill만 하고, 답을 쓰는 decode는 건너뛴다.
2. prefill이 끝나면 어휘 전체에 대한 다음 토큰의 확률이 나온다.
3. 선택지에 붙인 A, B, C 토큰의 확률만 남기고, 합이 1이 되도록 다시 나눈다.

예시 질문은 “개를 위한 Uber를 만들어야 할까?”다.
Gemma 4 31B는 농담을 섞어 171개 토큰으로 답했고, 같은 모델에서
나온 linden-1은 출력 토큰 없이 세 선택지에 11.5%, 29.5%, 59.0%를 매겼다.

방식이 모두 같지는 않지만 큰 줄기는 비슷하다고 글은 덧붙인다.
선택지를 대문자로 표시하는 까닭은 Gemma의 어휘에서
대문자 하나하나가 별도의 토큰이기 때문이다.
이 변형은 의사결정 모델의 질문 구조를 쓴 프롬프트로 학습시켜 다듬는다.

저자들이 시험 삼아 만든 linden-1은
이미 의사결정용으로 바뀐 KnowLine-31B에서 출발했다.
상업적 이용이 허락된 공개 데이터로 전체를 fine-tuning했고,
하루 학습으로 Jev를 앞섰으며 정확도와 calibration이 조금 나아졌다고 한다.
저자들은 이 모델을 더 좁은 업무용 모델의 바탕으로 쓴다.

자기 업무에 맞추는 방법으로는 trainable head를 권한다.
기존 의사결정 모델의 가중치는 그대로 두고
뒤에 작은 층을 붙여, 기존 답을 얼마나 고칠지만 배우게 한다.
바뀌는 parameter가 적으므로 데이터가 적어도 overfitting의 위험이 작다.
정답이 붙은 사례 500개 이상이면 시작할 수 있고, 수천 개면 훨씬 좋다.
Gradiated는 이 과정을 레시피로 담은 오픈소스 도구 grad를 함께 내놓았다.
grad는 MIT license이며 자기 GPU나 Gradiated의 GPU에서 학습할 수 있다.
만든 모델은 내려받아 직접 운영하거나 Gradiated Cloud에 맡길 수 있고,
레시피가 좁게 느껴지면 Trainer API를 쓴다.
글을 쓸 때 grad는 나온 지 1주일 남짓이었다.

## 분석

### 출력 형식을 없앤 분류기

구조화된 출력은 모델에게 정해진 형식으로 쓰라고 시키는 방법이다.
의사결정 모델은 쓰는 단계 자체를 없앤다.
답이 선택지 밖으로 나갈 수 없으므로 파싱 오류와 재시도가 함께 사라지고,
걸리는 시간은 입력 길이로 거의 정해진다.

linden-1의 모델 카드가 이 특징을 숫자로 보여 준다.
약 150토큰짜리 댓글 검토는 53ms였지만
약 8,500토큰짜리 장애 보고서는 367ms가 걸렸다.
Jev 1.14는 두 경우에 165ms와 219ms여서 긴 입력에서는 순서가 뒤집혔다.
다만 linden-1은 같은 장비에서,
Jev는 공개 API로 잰 값이라 네트워크 시간이 다르게 들어 있다.[^card]

### 토큰 하나의 확률을 읽는 방법과의 차이

HN에서 hedgehog는 일반 모델에 토큰 하나를 만들게 하고
logprob을 읽는 것과 전용 모델이 무엇이 다른지 물었다.[^hedgehog]
senko는 원리는 같고 쓰기가 더 편할 뿐이라고 이해했다.[^senko-logprob]
willy_k는 차이가 있다면 더 믿을 만한 확률을 내도록
학습한 calibration에 있을 것이라고 답했다.[^willy_k]
글의 설명도 출력 방식을 바꾸는 일 뒤에 질문 구조에 맞춘 학습을 둔다.

### 확률과 confidence의 차이

예시 응답에서 가장 높은 확률은 59.0%인데 confidence는 0.162다.
세 확률의 entropy를 구해 완전히 고르게 나뉜 경우와
비교하면 정확히 이 값이 나온다.
여기서 confidence는 정답일 확률이 아니라 확률이 한쪽으로 몰린 정도를 뜻한다.

이 차이는 임계값을 정할 때 문제가 된다.
“confidence가 0.8 이상이면 자동 처리”라는 규칙을 정답률 80%로 읽으면
실제보다 훨씬 까다로운 조건을 걸게 된다.
선택지가 늘어나면 같은 확률에서도 이 값이 달라지므로,
질문마다 임계값을 따로 정해야 한다.

### 범용 모델과 전용 모델의 자리

글을 HN에 올린 joshsny는 Jev를 실제 서비스에
써 보니 잘 맞지 않아 직접 학습하게 되었다고 밝혔다.[^joshsny]
반대편에서 tancop은 대부분의 classifier가 실행 중에
선택지의 수와 뜻을 바꾸지 못한다고 짚었다.
남의 웹사이트에서 누를 버튼을 고르는
일이라면 범용 의사결정 모델이 필요하다.[^tancop]

두 의견은 업무의 성격으로 갈린다.
선택지가 고정되고 양이 많으면 전용 모델이,
선택지가 매번 바뀌면 범용 모델이 맞는다.
글의 권유는 앞쪽 업무에 한정해서 읽어야 한다.

## 비평

### 개선 폭이 빠진 권유

글은 trainable head의 효과가 놀라울 만큼 클 수 있다고
말하지만, 붙이기 전과 후의 정확도를 제시하지 않는다.
HN의 fy20도 head가 실제로 얼마나 나아지게 하는지 물었고,
저자는 앞선 실험에서 수치를 찾아보겠다고 답했다.[^fy20][^charcarr-numbers]

다만 HN의 chrisellwood는 화면을 OCR한 결과를 분류하는 의사결정 모델을
fine-tuning해 점수가 10점 가까이 올랐고, 거의 항상 도움이 되며
비용도 크지 않았다고 전했다.[^chrisellwood]
이는 head만 붙인 결과라고 밝힌 것은 아니므로,
글의 방법에 대한 근거로는 제한적이다.

하루 만에 Jev를 앞섰다는 대목도 나누어 읽어야 한다.
출발점인 KnowLine-31B는 학습 전부터 Jev보다 점수가 높았고,
글은 자기 학습이 더한 몫을 작은 개선이라고 적는다.
Jev를 앞선 공의 상당 부분은 좋은 출발점을 고른 데 있다.
그 하루에는 약 101 GPU 시간과 150만 행의 학습 데이터도 들어갔다.[^card]

### calibration과 시험에 함께 쓰는 데이터

HN의 articulatepang은 글이 calibration을 다루지 않는다고 지적했다.
확률을 믿을 수 있어야 자신 없는 사례를 사람에게 넘길 수 있는데, 단순히
classifier를 학습해서는 그런 확률이 나오지 않는다는 것이다.[^articulatepang]
그가 언급한 2017년 논문은 하나의 값으로 확률을 조정하는
temperature scaling이 대부분의 데이터에서 효과가 있다고 보고했다.[^guo]

grad의 문서에는 이 단계가 있다.
기록의 15%를 시험용으로 떼어 두고,
그 시험용 데이터로 calibration까지 한다.[^recipe]
같은 데이터로 확률을 맞추고 같은 데이터로
확률이 맞는지 재면 결과가 실제보다 좋게 나온다.
기록이 500개라면 시험용은 75개뿐이다.
정확도가 90%로 나와도 95% 신뢰 구간은 대략 83%에서
97%까지 벌어지므로, 몇 점의 개선은 우연과 구별되지 않는다.

### 라벨 비용의 저평가

글은 판단의 정답을 채점하기 쉬우니 데이터를
모으는 일도 어렵지 않을 것이라고 본다.
HN의 senko는 여러 방법을 비교한 뒤, fine-tuning은 데이터가 충분하고
깨끗할 때만 가장 좋았다고 전했다.[^senko]
ygouzerh는 데이터 수집, 학습 파이프라인, 배포,
보안까지 맡을 시간이 없어 API를 부르는 편이 낫다고 말했다.[^ygouzerh]

저자는 grad가 그 부담의 일부인 학습과 운영을 덜어 준다고 답했다.[^charcarr-grad]
남는 부담은 무엇을 정답으로 볼지 사람들이 합의하는 일이다.
검토자 두 명의 판단이 자주 갈리는 업무라면 사례를
늘려도 모델이 배울 기준이 생기지 않는다.

## 인사이트

### 500개 이전에 해 볼 비교

stuartaxelowen이 HN에 소개한 실험은 글에 빠진 비교를 채워 준다.
47개 분류 과제에서 사람이 붙인 라벨이
50개일 때의 평균 macro F1은 다음과 같다.[^sao]

| 방법                        | 라벨 50개 | 전체 라벨 | 판단 100만 건 비용 |
| --------------------------- | --------- | --------- | ------------------ |
| 의사결정 모델을 그대로 사용 | 0.814     | 0.814     | 5.67달러           |
| 사례 4개를 프롬프트에 넣기  | 0.875     | 0.872     | 19.69달러          |
| LoRA로 fine-tuning          | 0.860     | 0.912     | 6.10달러           |
| LoRA 모델에서 distillation  | 0.842     | 0.894     | 0.09달러           |

라벨이 적을 때는 비슷한 사례를 프롬프트에 넣는 방법이 학습보다 조금 낫다.
학습은 라벨이 쌓인 뒤에 앞선다.
그러므로 첫 질문은 “학습할까?”가 아니라 “라벨이 매주 저절로 쌓이는 구조인가?”다.

### 작은 모델의 이익은 정확도보다 단가

위 실험에서 distillation한 classifier는 정확도를 조금 내주고
비용을 약 70분의 1로 줄였다.
31B 모델에 head를 붙이는 글의 방법은 정확도를 높이지만,
추론할 때마다 31B 전체를 한 번 돌리는 비용은 그대로 남는다.
저자가 HN에서 밝힌 회사 내부의 model router는
앞쪽 12개 층만 남긴 Qwen에 head를 붙인 것이다.[^charcarr-router]

자기들이 쓸 때는 모델을 잘라 냈다는 점이 실무의 순서를 알려 준다.
큰 모델에 head를 붙여 업무가 학습으로
풀리는지 확인하고, 양이 늘면 작은 모델로 옮긴다.
처음부터 단가를 목표로 했다면 31B는 종착점이 아니라 선생 모델이다.

### 운영하면서 쌓는 라벨

HN의 xtiansimon은 새 직원을 가르치듯 일하면서
학습시키는 방법은 왜 아무도 말하지 않느냐고 물었다.[^xtiansimon]
의사결정 모델은 이 방식에 잘 맞는다.
확률이 낮은 사례만 사람에게 보내면,
사람의 답이 곧 모델이 가장 모르는 부분의 라벨이 된다.

다만 자신 없는 사례만 모으면 모델이 자신 있게 틀리는 사례는 영영 보이지 않는다.
자동 처리한 건에서도 일부를 무작위로 뽑아 사람이 채점해야 한다.
그 표본은 다음 학습의 재료이면서,
calibration에 쓰지 않은 깨끗한 시험 데이터가 된다.

### 질문을 쪼개는 설계

HN의 rahimnathwani는 “개를 위한 Uber를 만들어야 할까?”
같은 질문이 의사결정 모델에 맞지 않는다고 비판했다.
규제에 막힐지, 결제에 문제가 있을지처럼 확인할 수 있는 질문으로 나누고
확률을 합쳐 판단해야 한다는 것이다.[^rahimnathwani-example]
저자는 설명을 위해 우스운 예를 골랐다며 지적을 인정했다.[^charcarr-example]

이 구분은 모델 선택보다 결과를 더 크게 좌우할 수 있다.
나중에 맞았는지 확인할 수 없는 질문에는 라벨을 붙일 수 없고,
라벨이 없으면 calibration도 학습도 할 수 없다.
질문을 쓸 때 “정답을 언제, 누가 알게 되는가”를
함께 적어 두면 학습할 수 있는 업무가 자연히 가려진다.

---

[^openrouter]: OpenRouter, [Tokens rose 37% in October](https://openrouter.ai/data/october-2026), 2026-11-06

[^card]: Hugging Face, [gradiated/linden-1](https://huggingface.co/gradiated/linden-1)

[^hedgehog]: <https://news.ycombinator.com/item?id=51014853>

[^senko-logprob]: <https://news.ycombinator.com/item?id=51015200>

[^willy_k]: <https://news.ycombinator.com/item?id=51018738>

[^chrisellwood]: <https://news.ycombinator.com/item?id=51025273>

[^guo]: arXiv, [On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599), 2017-06-14

[^recipe]: Gradiated, [Decision models guide](https://gradiated.com/docs/training/recipes/decision-model/)

[^sao]: sao.dev, [Decision Models Need Labels](https://blog.sao.dev/decision-models-need-labels/), 2026-10-15

[^joshsny]: <https://news.ycombinator.com/item?id=51009504>

[^tancop]: <https://news.ycombinator.com/item?id=51039669>

[^fy20]: <https://news.ycombinator.com/item?id=51011665>

[^charcarr-numbers]: <https://news.ycombinator.com/item?id=51012664>

[^articulatepang]: <https://news.ycombinator.com/item?id=51015470>

[^senko]: <https://news.ycombinator.com/item?id=51012481>

[^ygouzerh]: <https://news.ycombinator.com/item?id=51019167>

[^charcarr-grad]: <https://news.ycombinator.com/item?id=51023554>

[^charcarr-router]: <https://news.ycombinator.com/item?id=51013324>

[^xtiansimon]: <https://news.ycombinator.com/item?id=51022245>

[^rahimnathwani-example]: <https://news.ycombinator.com/item?id=51013021>

[^charcarr-example]: <https://news.ycombinator.com/item?id=51013161>
