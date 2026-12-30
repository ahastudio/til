# Gemini 사후 학습 책임자 인터뷰

원문: [How we got Gemini back to the frontier](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)

HN 토론: <https://news.ycombinator.com/item?id=51012173> (493점, 260개 댓글)

GN 토론: <https://news.hada.io/topic?id=39524>

## 요약

Google DeepMind에서 Gemini 사후 학습(post-training)을 이끄는
Melvin Johnson이 회사 블로그의 문답에서 최근 모델의 배경을 설명한다.

### 방법

- 1년 전 에이전트 코딩이 부상했을 때 실제 격차가 있었다고 인정한다.
- 코딩·에이전트 데이터, 사후 학습 방식, 평가 절차를 처음부터 다시 만들었다.
- 작은 Flash 모델로 빠르게 반복하며 큰 사전 학습(pre-training)을 병행했다.
- 10만 명이 넘는 Google 엔지니어가 에이전트 우선 방식으로 옮겨 의견을 냈다.

### 행동의 측정

에이전트의 의도, 실행, 상호작용, 전달을 측정해 너무 일찍 그만두는
것(under-service)과 요청을 넘어서는 것(overreach)의 균형을 잡는다고 말한다.

| 지표                    | 발표 수치                                               |
| ----------------------- | ------------------------------------------------------- |
| Neon의 Carbon 대비      | 조기 중단 43% 감소, 요청 초과 13% 감소                  |
| Neon 에이전트 안전 평가 | 정렬에 어긋난 행동 0.09%, 정직성 평가 통과 99.2%        |
| Helium 코딩 편법        | 1.2%(Hydrogen은 3.2%)                                   |
| Helium 출력 토큰        | 기본 설정에서 Hydrogen의 최고 점수와 같고 40% 이상 적음 |

안전을 위해서는 샌드박스, 권한 경계, 프롬프트 주입 차단,
행동과 추론을 지켜보는 감시기를 쓴다.
사고 사슬(chain of thought)의 내용을
벌하거나 감시기에 맞춰 최적화하지 않는다는 원칙도 밝힌다.
재귀적 자기 개선에 대해서는 사람이 아이디어와 실험을 정하고
에이전트가 실행한다고 설명한다.

## 분석

### 반복 속도를 사는 구조

작은 모델에서 방법을 검증하고 큰 모델에 적용하는
흐름은 사후 학습 실험의 비용과 시간을 줄인다.
내부 사용자를 핵심 작업 경로에 넣은 것은
벤치마크에 나타나지 않는 실패를 모으는 수단이다.

### 사고 사슬을 벌하지 않는 원칙

감시 대상인 추론을 직접 최적화하면
모델이 문제 있는 생각을 적지 않는 법을 배울 수 있다.
감시 가능성을 지키려는 선택으로 읽힌다.

## 비평

### 홍보 문답의 한계

질문과 답이 모두 회사 안에서 나왔고,
수치의 대부분은 내부 평가와 내부 도구에서 왔다.
charcircuit는 다른 연구소가 따라 할 만한 실행 내용이 없다고 말한다.
[^charcircuit]
jrochkind1은 AI 탐지기 Pangram이 답변을 AI 생성으로 판정했다고
적는데, 탐지기 판정만으로 작성 방식을 확정할 수는 없다.[^jrochkind1]

### 선두 주장

tgtweak은 공개 모델만 보면 Google이 선두는 아니라고 본다.[^tgtweak]
반면 hbarka는 업무 흐름 평가에서 Neon이 앞선 결과를 든다.[^hbarka]
어느 작업을 재느냐에 따라 순위가 갈린다.

## 인사이트

### 행동 지표는 팀에도 쓸 수 있다

조기 중단과 요청 초과라는 두 축은 에이전트를
도입한 팀이 자기 작업 기록을 평가할 때도 유용하다.
완료율 하나보다 어디서 실패하는지를 알려 준다.

### 배포 속도와 검증의 균형

모델이 자주 바뀌면 사용자 팀의 평가도 자주 돌아야 한다.
작은 회귀 과제 묶음을 갖춰 두는 것이 가장 현실적인 대응이다.

---

[^charcircuit]: <https://news.ycombinator.com/item?id=51013870>

[^jrochkind1]: <https://news.ycombinator.com/item?id=51014214>

[^tgtweak]: <https://news.ycombinator.com/item?id=51015942>

[^hbarka]: <https://news.ycombinator.com/item?id=51017420>
