# Kimi K3.2 Flash

원문: [Kimi K3.2 Flash Tech Blog: Cost-Efficient and Fast AI](https://www.kimi.ai/blog/kimi-k3-2-flash)

HN 토론: <https://news.ycombinator.com/item?id=51000756> (501점, 102개 댓글)

GN 토론: <https://news.hada.io/topic?id=39485>

## 요약

Moonshot AI가 일상 업무용의 작고 빠른 모델 Kimi K3.2 Flash를 내놓았다.
Kimi 계열의 첫 Flash 모델이며 context window는 100만 token이고
이미지와 영상 입력을 지원한다.
더 어려운 과제에서는 K3.1 Pro가 여전히 강하고,
다른 프런티어 모델(frontier model)과의 성능 격차도 남아 있다고 밝힌다.

Kimi Work, Kimi Code, Kimi.ai, Kimi 앱에서 바로 쓸 수 있고,
API와 가중치는 몇 주 안에 제공한다.
Huawei Ascend 950DT와 T-Head Zhenwu M890을
포함한 여러 칩에 맞춰 품질 손실 없이 최적화했다고 한다.

API 가격은 100만 token당 입력 0.30달러, 출력 1.20달러이고,
cache 입력은 0.006달러로 cache가 없을 때보다 98% 싸다.

발표한 benchmark의 일부는 다음과 같다.
모두 max reasoning effort 결과이며,
K3.2 Flash의 코딩 점수는 Claude Code 하네스(harness)를 썼다.

| Benchmark          | K3.2 Flash | DS V4.1 Flash 1214 | GPT 6.2 Sol | Opus 5.5 |
| ------------------ | ---------- | ------------------ | ----------- | -------- |
| Terminal-Bench 4.1 | 60.6       | 61.1               | 61.5        | 66.4     |
| FrontierSWE v2     | 46.2       | 39.7               | 48.8        | 62.3     |
| SWE-Marathon v1.2  | 48.3       | 46.7               | 69.2        | 72.5     |
| APEX-Agents        | 76.2       | 74.0               | 66.6        | 73.5     |
| OSWorld v2.1       | 82.1       | 83.3               | 77.1        | 81.8     |
| HLE-Diamond        | 39.0       | 33.1               | 64.0        | 67.9     |
| Chartography       | 59.6       | 24.6               | 74.6        | 64.4     |
| MMMU-Pro           | 83.9       | 82.3               | 87.6        | 87.7     |

권장 용도는 문서 처리, 정보 추출, 분류처럼 양이 많은 작업과
실시간 assistant, browser 사용처럼 지연에 민감한 작업이다.
K3.1 Pro가 계획과 코드 리뷰를 맡고 Flash subagent가 탐색,
구현, 테스트를 병렬로 하는 구성을 예로 든다.

알려진 한계로는 세 가지를 적었다.

| 한계        | 내용과 권장 대응                                              |
| ----------- | ------------------------------------------------------------- |
| 긴 설명     | 원하는 길이와 형식을 지정                                     |
| 과도한 추론 | Max에서 두드러지며 평소에는 Low나 High 권장                   |
| 범위 초과   | 범위 밖 파일 탐색, `AGENTS.md` 경계 지정과 sandbox, 권한 승인 |

## 분석

### Flash 모델의 자리

발표는 최고 성능 경쟁이 아니라 비용과 속도를 앞세운다.
Pro가 오케스트레이터(orchestrator),
Flash가 executor인 구성은 호출 수가 많은 하위 작업의 값을 낮추는 설계다.
cache 입력 가격이 입력의 50분의 1인 점도 긴 context를
반복해 읽는 agent 작업을 겨냥한다.

### 비교 대상의 선택

표의 직접 비교 상대는 DeepSeek V4.1 Flash 1214다.
HLE-Diamond, Chartography 같은 지식·시각 과제에서는 차이가 크고,
Terminal-Bench와 OSWorld에서는 거의 같거나 조금 뒤진다.
akutlay는 benchmark상 거의 항상 V4.1 Flash보다 낫지만
실사용 결과는 아직 없다고 지적했다.[^akutlay]

### 다양한 칩 지원

open-weight 모델을 여러 가속기에 맞췄다고 밝힌 것은 특정 GPU에
의존하지 않고 추론을 공급하려는 방향을 보여준다.
처리 속도나 칩별 가격은 글에 없다.

## 비평

### 가격 대비 우위의 크기

_aavaa_는 DeepSeek의 두 배가 넘는 값에 성능은
비슷하니 직접 돌릴 수 없다면 고를 이유가 없다고 보았다.[^aavaa]
syntaxing은 약 3배 가격에 benchmark가 5% 정도 낫다고 요약했다.[^syntaxing]
abalashov는 개인 경험이라고 전제하며
Kimi의 품질이 매우 높다고 반론했다.[^abalashov]
발표에는 과제당 비용이 없어,
장황함과 과도한 추론이 실제 청구액을 얼마나 늘리는지 알 수 없다.

### 자체 평가의 비중

표에는 Kimi의 내부 benchmark가 여러 개 섞여 있다.
SWE-sweep의 타사 점수는 MiniMax M4 기술 블로그에서 가져왔고,
다른 하네스를 써 낮게 나왔을 수 있다고 주석에 적혀 있다.
조건이 다른 점수를 같은 행에 놓은 비교는 참고값으로만 읽어야 한다.

### 최신 모델이 빠진 표

폐쇄 모델 쪽 비교 대상은 GPT 6.2 Sol과 Claude Opus 5.5다.
작은 모델끼리의 비교로 Haiku 계열은 표에 없어,
같은 가격대의 선택지를 모두 보여주지는 않는다.

## 인사이트

### 한계 공개와 운영 설계

gslepak은 발표문에 알려진 한계를 싣는 일이 드물다며 유용하다고 적었다.[^gslepak]
범위를 벗어나는 탐색은 프롬프트만으로 막기 어려우므로,
keyle의 말처럼 모델과 무관하게 sandbox 안에서 돌리는 것이 기본이다.[^keyle]
하네스가 경계를 강제하면 모델을 바꿔도 안전 조건이 유지된다.

### 가중치를 기다리는 동안의 판단

haolez는 모델 크기가 글에 없다고 했고,[^haolez]
segmondy는 총 500GB 정도라고 추측했다.[^segmondy]
직접 운영이 목적이라면 크기와 라이선스가 나오기 전에는 계획을 확정할 수 없다.
지금 할 수 있는 일은 자기 과제로 과제당 비용과 성공률을 재 두는 것이다.

---

[^akutlay]: <https://news.ycombinator.com/item?id=51001590>

[^aavaa]: <https://news.ycombinator.com/item?id=51001253>

[^syntaxing]: <https://news.ycombinator.com/item?id=51001313>

[^abalashov]: <https://news.ycombinator.com/item?id=51001708>

[^gslepak]: <https://news.ycombinator.com/item?id=51001158>

[^keyle]: <https://news.ycombinator.com/item?id=51002099>

[^haolez]: <https://news.ycombinator.com/item?id=51000851>

[^segmondy]: <https://news.ycombinator.com/item?id=51001045>
