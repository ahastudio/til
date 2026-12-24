# GLM-5.4: Loop Transformer 구조의 코딩 모델

<https://z.ai/blog/glm-5.4>

<https://huggingface.co/zai-org/GLM-5.4>

HN 토론: <https://news.ycombinator.com/item?id=50609685> (1191점, 387개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=51023701> (234점, 53개 댓글)

GN 토론: <https://news.hada.io/topic?id=37712>

## 소개

GLM-5.4는 Z.ai가 Loop Transformer 구조로 만든 첫 대표 모델이다.
2026년 11월 23일에 자사 서비스로 먼저 나왔고,
가중치는 한 달 뒤인 12월 23일에 Hugging Face에 공개됐다.
Z.ai는 파라미터 2조~3조 개급 모델에 견줄 지능에 이르렀다고 주장한다.

내세우는 방향은 Generalized Coding이다.
코드를 소프트웨어 개발에만 쓰지 않고 영상 편집, 게임,
3D 모델링, 기계 설계를 푸는 바탕으로 삼는다는 뜻이다.

## 명세

| 항목          | 값                                     |
| ------------- | -------------------------------------- |
| 전체 파라미터 | 약 7,540억 개                          |
| 구조          | mixture-of-experts, 층 78개            |
| expert        | 256개 가운데 token마다 8개 사용        |
| 반복 구간     | 가운데 28개 층을 2회 실행              |
| 최대 context  | 1,048,576 token                        |
| 입력          | 텍스트, 이미지, 영상                   |
| 가중치 형식   | FP8 중심, 파일 합계 약 780GB           |
| 실행 도구     | SGLang, vLLM, TokenSpeed, Transformers |

라이선스는 GLM-5.4 License라는 자체 문서다.
사용, 수정, 배포, 판매를 허용하지만 조건이 하나 있다.
모델을 API로 제공하는 사업을 하면서 계열사를 포함한 매출이 12개월에
10억 달러를 넘는 회사는, 상업적으로 쓰기 전에 Z.ai의 보안 심사를 통과해야 한다.

## Loop Transformer의 동작

보통의 Transformer는 forward pass 한 번에 각 층을 한 번씩 지난다.
Loop Transformer는 가중치를 공유하는 층의 묶음을 여러 번 지나며
앞에서 얻은 상태를 다듬는다.
파라미터를 늘리지 않고 계산의 깊이를 늘리는 방법이다.

GLM-5.4는 앞쪽 26개 층을 지나고,
가운데 28개 층을 두 번 돈 뒤, 뒤쪽 24개 층을 지난다.
처음부터 새로 학습하지 않고
이미 학습한 GLM-5 기반 모델을 바꾸어 이어서 학습했다.
750B 규모에서 비용을 누르려고 세 가지를 손보았다.

| 장치                    | 푸는 문제                     | 방법                                                 |
| ----------------------- | ----------------------------- | ---------------------------------------------------- |
| 점진적 gate             | 반복할수록 값이 지나치게 커짐 | 첫 회는 조금만, 둘째 회는 충분히 반영                |
| hybrid KV cache         | 반복 횟수만큼 cache가 늘어남  | 첫 회의 cache를 함께 쓰고 둘째 회는 최근 구간만 추가 |
| sparse attention 재사용 | 회차마다 볼 위치를 다시 계산  | 첫 회에서 고른 위치를 그대로 사용                    |

## 분석

### 기억과 추론을 나누어 본 설계

Z.ai는 지식이 많이 필요한 일에는 파라미터가,
추론이 긴 일에는 계산이 더 도움이 된다고 본다.
반복 구조는 계산만 늘리는 선택이다.
30B 모델로 한 비교에서는 파라미터 수가 같고 학습 계산량이 약 10% 많은
반복 모델이 수학, 과학 추론, 긴 문맥에서 가장 크게 나아졌다고 한다.
여러 시험에서 답변 길이도 10~14% 줄었다.
겉으로 쓰던 추론의 일부가 모델 안쪽의 깊이로 옮겨 갔다는 설명이다.

### 메모리 대역폭에 대한 오해

반복 구조가 메모리 대역폭의 병목을 풀어 준다는
설명이 HN에 올라왔다.[^aurareturn]
loubbrad는 같은 층을 다시 쓰더라도 가중치를
다시 읽어야 하므로 대역폭이 줄지 않는다고 바로잡았다.
이득은 같은 파라미터 수와 같은 VRAM으로 더 많이
계산하는 데 있다는 것이다.[^loubbrad]
covoeus는 층 하나를 제자리에서 되풀이하는 것이
아니라 여러 층의 묶음을 통째로 돈다고 덧붙였다.[^covoeus]

### 다음 모델을 위한 검증

발표 끝에는 훨씬 큰 다음 모델이 곧 준비된다는 예고가 있다.
ksec은 5.4가 다음 버전의 예고편처럼 느껴진다고 했다.[^ksec]
Z.ai도 1B, 4B, 30B, 750B로 단계를 올리며 확인했다고 설명하므로,
이 모델은 제품이면서 구조가 큰 규모에서 통하는지 본 실험이기도 하다.

## 비평

### 근거가 얇은 지능 비교

2조~3조 개급에 견준다는 말은 발표와 모델 카드의 중심 문장이다.
그러나 어떤 모델과 어떤 시험으로 비교했는지는 적혀 있지 않다.
공개한 비교 시험은 30B 모델의 것이고, ramon156은 750B를 2T~3T에 견주면서
제대로 된 수치가 없고 시연은 골라 놓은 것이라고 비판했다.[^ramon156]
구조의 효과를 보인 시험과 완성된 모델의 위치를 보이는 시험은 따로 필요하다.

### 길어지는 생각이라는 약점

Z.ai는 모델이 지나치게 긴 “마라톤 생각”에 빠지는 경향이 있다고 직접 밝혔다.
30B 시험에서 출력이 줄었다는 결과와는 방향이 다르다.
lnenad는 단순한 일에도 거듭 자신을 의심하는 습관 때문에
완료 시간이 크게 늘어난다고 했다.[^lnenad]
irthomasthomas는 `reasoning_effort`를 낮추면 된다고 답했다.[^irthomasthomas]

### 갈리는 사용 평가

vcryan은 오랜 구독자로서 매우 실망스럽고
순위와 체감이 전혀 맞지 않는다고 했다.[^vcryan]
meatmanek은 오타 같은 실수를 많이 겪었고, 이미지 입력은 반갑지만
5.3 Flash보다 더 낼 값은 아니라고 보았다.[^meatmanek]
surgical_fire는 계획을 세우는 일에서 5.3만큼은 한다고 했다.[^surgical_fire]
크게 나아졌다는 경험담은 드물다.

## 인사이트

### 직접 돌리는 비용의 새 셈법

파라미터 수가 같아도 28개 층을 한 번 더 지나므로
token마다 드는 계산은 5.3보다 많다.
단순히 층으로 세면 78개에서 106개로 약 36% 늘어난다.
메모리에 들어가는지만 보고 고르면 속도에서 어긋날 수 있다.
ryan_glass는 5.3의 quantization 모델을 CPU 서버에서 초당 10 token쯤으로 쓰고
있으며, 어려운 일이라면 몇 분을 기다릴 만하다고 했다.[^ryan_glass]
같은 장비에서 5.4는 더 느려질 가능성을 셈에 넣어야 한다.

### 늦어진 가중치 공개가 남긴 것

API와 가중치 사이에는 한 달이 있었다.
Z.ai는 안전 보강을 마친 뒤 공개하겠다고 미리 알렸다.
HN에서는 추론 도구의 지원을 기다린 것이라는 설명과,
한 번 풀면 되돌릴 수 없어서 신중했다는 추측이 나왔다.[^rfoo][^hnfong]
공개된 가중치가 API의 모델과 같은지는 이용자가 알기 어렵다.
서비스에서 시험한 결과를 직접 운영하는 모델의
성능으로 여기지 말고 같은 과제로 다시 재 보아야 한다.

### 기존 모델을 바꾸는 방식의 파급

가장 넓게 영향을 줄 부분은 순위보다 만드는 방법일 수 있다.
이미 학습한 모델을 반복 구조로 바꾸는 데 큰 비용이 들지 않는다면,
다른 공개 모델에도 적용할 수 있다.
lolokazaki123은 같은 방식으로 바꾼 모델이 쏟아질 것이라고
예상했다.[^lolokazaki123]
그때는 파라미터 수만으로 모델을 견주는 습관도 바뀌어,
반복 횟수와 실제 계산량을 함께 적어야 한다.

---

[^aurareturn]: <https://news.ycombinator.com/item?id=50610897>

[^loubbrad]: <https://news.ycombinator.com/item?id=50611012>

[^covoeus]: <https://news.ycombinator.com/item?id=50611342>

[^ksec]: <https://news.ycombinator.com/item?id=50611187>

[^ramon156]: <https://news.ycombinator.com/item?id=50616130>

[^lnenad]: <https://news.ycombinator.com/item?id=50610264>

[^irthomasthomas]: <https://news.ycombinator.com/item?id=50610680>

[^vcryan]: <https://news.ycombinator.com/item?id=51024203>

[^meatmanek]: <https://news.ycombinator.com/item?id=51024880>

[^surgical_fire]: <https://news.ycombinator.com/item?id=51024821>

[^ryan_glass]: <https://news.ycombinator.com/item?id=51024906>

[^rfoo]: <https://news.ycombinator.com/item?id=51024300>

[^hnfong]: <https://news.ycombinator.com/item?id=51024798>

[^lolokazaki123]: <https://news.ycombinator.com/item?id=50611759>
