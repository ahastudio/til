# LLM 작동 원리 시각 해설

원문: [How LLMs work](https://www.jonathanlhuang.com/llms/)

HN 토론: <https://news.ycombinator.com/item?id=51120884> (694점, 149개 댓글)

## 다루는 범위

Jonathan Huang이 2026-12-29에 올린 글로,
`The capital of France is` 뒤에 `Paris`가 나오는 과정을 작은 예제로 따라간다.
시각화의 수치는 이해를 돕기 위해 지어낸 값이다.

## bigram에서 transformer까지

bigram language model은 현재 token마다 다음 token의 확률을 적은 표다.
생성한 token을 다시 입력에 붙이는 과정을 끝 token이
나올 때까지 반복하며, 이를 autoregressive 생성이라 한다.

이 방식은 `is`로 끝나는 문장을 모두 같게 다룬다.
앞의 token을 더 많이 보면 표가 지수적으로 커지고,
학습에서 본 적 없는 조합에는 답할 수 없다.
transformer 기반 LLM은 입력마다 새 확률 표를 만들어 이 문제를 푼다.

## forward pass의 단계

| 단계        | 하는 일                                    |
| ----------- | ------------------------------------------ |
| token화     | 글을 token ID의 목록으로 바꾼다            |
| embedding   | ID를 학습한 숫자 vector로 바꾼다           |
| attention   | token 사이에서 정보를 옮긴다               |
| MLP         | token마다 따로 정보를 가공한다             |
| unembedding | 마지막 표현을 어휘 크기의 logit으로 바꾼다 |
| softmax     | logit을 확률 분포로 바꾼다                 |

attention은 token마다 query, key, value를 만든다.
query와 key의 내적을 head 차원의 제곱근으로 나눠 점수를 구하고,
뒤에 오는 token의 점수는 음의 무한대로 가린 뒤 softmax를 적용한다.
이 causal masking 때문에 각 token은 자신과 앞의 token만 본다.
어순은 query와 key를 회전시키는 RoPE로 반영한다.

각 층의 출력은 기존 값에 더해지며(residual connection),
그 누적값을 residual stream이라 부른다.
MLP는 입력을 넓은 hidden layer로 올리고
ReLU 같은 비선형 함수를 거쳐 원래 차원으로 내린다.

## 실제 model의 규모

| model     | 규모                                                 |
| --------- | ---------------------------------------------------- |
| GPT-2     | 어휘 50,257, 가장 작은 판의 embedding 차원 768       |
| GPT-3     | embedding 차원 12,288, 96층                          |
| Llama 3   | 어휘 약 128,000                                      |
| Qwen4-35B | embedding 차원 2,048, 40층, expert 256개 중 8개 선택 |

## 동작에서 따라 나오는 것

글은 이 구조로 몇 가지 현상을 설명한다.
확률이 0이 아닌 틀린 문장도 뽑힐 수 있어 hallucination이 생긴다.
한 token에 여러 글자가 들어 있어 글자 수 세기를 어려워한다.
causal masking 때문에 긴 자료 뒤에 지시를 다시 적으면 정확도가 오를 수 있다.

liuliu는 reasoning model에서는 reasoning token이 같은 역할을
하므로 지시 반복의 효과가 더는 크지 않을 것이라고 반론했다.[^liuliu]

## 비평

### 설명의 경계

글은 다음 token을 계산하는 경로를 분명하게 보여 주지만,
학습으로 가중치를 정하는 과정은 다루지 않는다.
nayhel89는 어떻게 작동하는지보다 왜 작동하는지를 알고 싶다고 했다.[^nayhel89]
scoot는 문장 완성이 질문에 대한 응답이 되는 과정이 빠졌다고
지적했고,[^scoot] pickledish는 그 부분은 transformer 바깥,
완성 예시를 학습시키는 단계에 있다고 답했다.[^pickledish]

### 읽기 환경

jacquesm은 흰 바탕의 옅은 회색 글씨가 읽기 어렵다고
했고,[^jacquesm] nikanj는 iOS에서 scroll이 깨지는지 물었다.[^nikanj]
현재 문단만 진하게 보이는 연출이 읽는
위치를 가정한다는 불만도 있었다.[^jokers132]

## 더 볼 자료

nhatcher는 같은 개념을 spreadsheet 하나로 설명하는
[Spreadsheets are all you need](https://spreadsheets-are-all-you-need.ai/)를
추천했다.[^nhatcher]

---

[^liuliu]: <https://news.ycombinator.com/item?id=51121896>

[^nayhel89]: <https://news.ycombinator.com/item?id=51124060>

[^scoot]: <https://news.ycombinator.com/item?id=51123090>

[^pickledish]: <https://news.ycombinator.com/item?id=51123379>

[^jacquesm]: <https://news.ycombinator.com/item?id=51121537>

[^nikanj]: <https://news.ycombinator.com/item?id=51121920>

[^jokers132]: <https://news.ycombinator.com/item?id=51125641>

[^nhatcher]: <https://news.ycombinator.com/item?id=51121388>
