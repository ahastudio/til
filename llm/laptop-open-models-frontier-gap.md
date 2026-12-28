# 노트북용 open-weight 모델과 frontier의 격차

원문: [Frontier AI performance arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap)

HN 토론: <https://news.ycombinator.com/item?id=51062875> (1182점, 468개 댓글)

GN 토론: <https://news.hada.io/topic?id=39748>

## 요약

Epoch AI의 Avery Yen이 2026년 12월 22일에 발표한 분석이다.
2024년 1월 이후 48GB MacBook Pro에 올릴 수 있는 가장 좋은
open-weight 모델은 frontier 모델의 성능에 평균 11.2개월 뒤에 도달했다.
측정 기준은 Epoch Capabilities Index(ECI)이고,
대상은 parameter가 400억 개 미만인 모델이다.

추세선의 기울기는 frontier가 연간 17.2점, 작은 모델이 약 13.5점이다.
그래서 두 추세선의 시간 차이는 2024년 1월의
6.3개월에서 2026년 12월의 16.2개월로 벌어졌다.
현재 작은 모델의 최고 기록은 Muse Glimmer 1.5(300억)의 156.3점이다.
추세가 이어지면 2027년 중반에 Claude Fable 5 수준의 노트북용 모델이
나올 수 있다고 보았고, 90% 신뢰구간은 2027년 5월에서 11월이다.

격차는 능력에 따라 다르다.

| Benchmark          | 가장 좋은 작은 모델 | frontier와의 시차 |
| ------------------ | ------------------- | ----------------- |
| Terminal-Bench 4.1 | Muse Glimmer 1.5    | 6.4개월           |
| FrontierCode 2.0   | Muse Glimmer 1.5    | 5.0개월           |
| CritPt v2          | Qwen4 35B-A3B       | 6.7개월           |
| SimpleQA Verified  | Qwen4 35B-A3B       | 28.5개월          |

agentic coding과 STEM 추론은 5개월에서 7개월 뒤를 따라간다.
도구 없이 사실을 떠올리는 SimpleQA는 2년 넘게 뒤처져 있다.
공개된 open-weight 모델 29개에서 이 점수는 전체 parameter 수의
log가 분산의 약 73%를 설명했고, 출시일은 거의 설명하지 못했다.

실제로 쓸 수 있는지는 48GB MacBook Pro(M5 Pro)에서
약 1시간짜리 coding agent 과제로 확인했다.
세 모델 모두 256,000 token 이상의 context를 썼고 시간 안에 끝냈다.

| 모델                  | 걸린 시간 | 생성 token | 초당 token |
| --------------------- | --------- | ---------- | ---------- |
| Qwen4 35B QAT         | 3분 56초  | 33,531     | 157.4      |
| Inkling 2 Mini        | 16분 16초 | 60,417     | 71.9       |
| Muse Glimmer 1.5 INT4 | 6분 40초  | 15,024     | 38.3       |

양자화의 손실은 세 가지 직접 비교에서 작게 나왔다.
Gemma 4 31B는 ECI가 원본 145.9, 4-bit QAT 145.4였고,
Muse Glimmer 1.5는 원본 156.3, INT4 154.7이었다.
Qwen3.8 27B의 4-bit GGUF는 다섯 benchmark에서 일관된 손실이 없었다.

## 분석

### 평균 시차와 현재 시차

제목의 11.2개월은 2024년 1월부터의 모든 날짜를 평균한 값이다.
같은 분석이 밝힌 2026년 12월의 시차는 16.2개월이고, 시차는 그동안 계속 늘었다.
entrope도 현재 점수 차이 21.1점을 연간 13.5점으로 나누면 약 18.75개월이 된다며
평균을 택한 방법에 의문을 던졌다.[^entrope]
지금 작은 모델을 고르는 사람에게는 평균보다 현재 시차가 실제에 가까운 값이다.

### 크기에 묶인 능력과 따라오는 능력

결과는 작은 모델이 따라잡는 능력과 그렇지 못한 능력을 가른다.
coding과 추론은 학습 방법과 추론 구조의 개선으로 빠르게 따라온다.
반면 사실 지식은 parameter 수와 강하게 연결되어 있어,
출시일이 최신이어도 크게 나아지지 않는다.
verdverm은 노트북용 Qwen4가 작업 중인 코드에 관해 자주 지어냈다며
결과를 다시 확인해야 한다고 했다.[^verdverm]
로컬 모델에 맡기는 작업에는 지식을 문서와
검색으로 공급하는 구성이 필요하다는 뜻이다.

### 모델 밖의 개선

원문은 multi-token prediction, SSD나 RAM에 두는 n-gram table, sparse·linear
attention, layer looping, mixture-of-experts를 진전의 배경으로 든다.
이 가운데 여러 항목은 적은 memory와
연산으로 더 큰 모델처럼 동작하게 하는 방법이다.
Tade0는 n-gram table이 등장한 뒤에야 노트북용 Qwen이
frontier의 1년 안쪽에 들어왔다고 체감을 전했다.[^Tade0]
hasteg는 지난 6개월의 로컬 모델 발전이 놀라웠고,
최근 한 달의 모델이 이전 세대를 크게 앞섰다고 적었다.[^hasteg]

## 비평

### 종합 점수가 가리는 체감 차이

ECI는 여러 benchmark를 합친 값이므로 특정 작업의 품질을 보장하지 않는다.
drnick1은 RTX 3090에서 Qwen 27B를 쓰지만
GPT-5에 가깝다는 말은 우습다고 반박했다.[^drnick1]
반대로 tylermw는 Glimmer 1.5가 도구 없이 수채화 속 건물을 알아맞혔고,
추론 과정이 1년 전 frontier 모델과 비슷했다고 전했다.[^tylermw]
두 경험이 갈리는 만큼 자기 작업으로 만든 평가가 필요하다.

### 한 번의 과제로 본 실용성

실행 확인은 과제 하나였고, 원문도 모든 작업을 대표하지 않는다고 밝힌다.
표에는 시간과 token 수만 있고 결과물의 품질 점수는 없다.
Qwen4 35B는 속도 측정에만 쓴 제3자 QAT build였으므로,
이 속도와 benchmark 점수가 같은 weight에서 나온 것도 아니다.
반복 출력도 다루지 않는데, boutell은 4-bit Qwen의
loop가 심해 신뢰성에 단서가 붙는다고 했다.[^boutell]
cuylerstuwe는 여러 양자화에서 loop를 겪지 않았고, 다른 모델에서 겪은 loop는
추론 software의 bug였다며 원인을 모델로만 돌리기 어렵다고 보았다.[^cuylerstuwe]

### 고정된 hardware 가정

분석은 400억 parameter 미만이라는 경계를 고정한다.
layer8은 노트북 RAM이 늘지 않는 한 그래프의 격차가 커지고
있다고 지적했다.[^layer8]
압축과 offload가 좋아지면 같은 48GB에 더 큰 모델이 올라갈 수 있고,
원문도 이 경우 더 빨라질 수 있다고 적었다.
따라서 2027년 중반이라는 예측은 모델 크기와
기기가 그대로라는 조건에서의 추세 연장이다.

## 인사이트

### 작업별 모델 배치

시차가 능력마다 다르면 모델 선택도 작업 단위로 나눌 수 있다.
범위가 분명한 수정과 반복 작업은 로컬 모델에 두고,
넓은 지식이 필요한 조사와 설계는 큰 모델에 맡기는 식이다.
K0balt는 Glimmer 1.5를 작업자로,
170B 모델을 판단 담당으로 짝지어 쓴다고 소개했다.[^K0balt]

### 따라잡기 예측의 사용법

1년 뒤에 지금의 frontier가 노트북에 온다는 말은
구매와 설계를 미룰 근거로 쓰기에는 구간이 넓다.
그보다 현재의 작은 모델이 통과하는 평가 목록을 만들고,
새 모델이 나올 때마다 다시 돌리는 편이 결정에 직접 쓰인다.
ECI가 올라도 자기 평가가 통과되지 않으면 옮길 이유가 없다.

---

[^entrope]: <https://news.ycombinator.com/item?id=51064901>

[^verdverm]: <https://news.ycombinator.com/item?id=51065909>

[^Tade0]: <https://news.ycombinator.com/item?id=51064979>

[^hasteg]: <https://news.ycombinator.com/item?id=51063236>

[^drnick1]: <https://news.ycombinator.com/item?id=51069383>

[^tylermw]: <https://news.ycombinator.com/item?id=51063222>

[^boutell]: <https://news.ycombinator.com/item?id=51065684>

[^cuylerstuwe]: <https://news.ycombinator.com/item?id=51066525>

[^layer8]: <https://news.ycombinator.com/item?id=51063037>

[^K0balt]: <https://news.ycombinator.com/item?id=51069793>
