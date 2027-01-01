# CodeRabbit v2 review harness

영상: [The new V2 Review Harness explained.](https://www.youtube.com/watch?v=X8gKHhMU45c)

## 요약

CodeRabbit의 AI 부문 VP인 David Loker가 Hendrik Krack과
v2 review harness를 설명하는 12분 28초 분량의 대담이다.
Loker는 6개월쯤 전부터 비용이 내려가고
속도가 빨라지면 놓치던 bug를 더 찾을 수 있는지 실험했다고 말한다(00:28).

### recall과 precision

더 큰 model은 지적을 많이 쏟아내므로,
사람이나 agent가 실제로 고칠 만한 것만 남겨야 한다(01:50).
v2는 정보 수집, review, 검증의 세 국면을 모두 손봤다.
출시 글은 이전의 다섯 단계에 Investigate와
Reconcile을 더해 일곱 단계가 됐다고 설명한다.[^blog]

### 검증과 조사

| 요소           | 역할                                        |
| -------------- | ------------------------------------------- |
| code graph     | 변경된 code와 관련 정의, 사용처의 연결 제공 |
| just-in-time   | review 도중 부족한 정보를 그때 검색         |
| research agent | 특정 질문 하나를 맡겨 답과 근거를 받음      |
| Lean           | finding이 bug임을 증명으로 뒷받침           |
| TLA+           | race condition 같은 동시성 문제를 확인      |
| Reconcile      | PR 전체를 보고 누락, 중복, 도달 불가를 점검 |

큰 PR은 밀접한 파일끼리 묶어 나누어 검토하고,
마지막 Reconcile 단계에서 전체를 다시 본다(06:55).
실행 중에 일어날 수 없는 조건의 지적은 이 단계에서 억제하기도 한다.

### 사용량 기반 요금

agent가 사람 없이 PR을 여는 흐름이 늘어 review 수를
제한하지 않는 방식이 필요하다고 설명한다(08:36).
가끔 PR을 여는 PM이나 designer도 seat 없이 review를 받을 수 있다.
출시 글에 따르면 새 고객의 review는 Essentials에서 1달러,
Advanced에서 3달러부터이고 검토 파일 수에 따라 credit을 쓴다.[^blog]
기존 고객의 요금제와 v1 harness는 그대로다.[^blog]

### 성능 수치

| 지표                   | 영상에서 말한 값 | 출시 글[^blog]     |
| ---------------------- | ---------------- | ------------------ |
| cross-file bug 탐지    | 70% 향상         | 70% 향상           |
| critical, major recall | 10~15% 향상      | major 16% 상대향상 |
| precision              | 약 5% 향상       | 언급 없음          |

평가에는 내부 benchmark와 함께 실제 open source data에
대한 shadow mode 실행을 썼다고 한다(09:54).

## 분석

### 핵심 주장

여러 component와 파일에 걸친 조건이 맞아야 드러나는 bug는 LLM이 약한 영역이고,
이를 잡으려면 더 긴 추론보다 필요할 때 더 찾아보는 구조가 낫다는 것이다.
model 비용과 지연이 줄어든 것이 agent를 더 쓰게 한 전제로 제시된다.

### 후보 생성과 검증의 분리

조사 단계는 recall을, 증명과 Reconcile은 precision을 맡는다.
단계를 나누면 지적을 늘리는 장치를 넣으면서
잡음을 거르는 장치를 따로 조정할 수 있다.

## 비평

### 수치의 근거

모두 회사의 자체 평가이며 benchmark 구성, 기준 recall,
표본 수가 없어 `70%`가 몇 건에서 몇 건이 된 것인지 알 수 없다.
영상의 `10~15%`와 글의 `16%`는 대상과 표현이 조금 다르다.
precision의 약 5% 향상이 상대값인지 절대값인지도 밝히지 않는다.

### 형식 검증의 범위

Lean이나 TLA+의 증명은 LLM이 만든 model과 명세에 대해 성립한다.
그 model이 실제 code를 옳게 옮겼는지는 별도의 문제다.
어떤 finding이 증명까지 거치는지, 그 비율이 얼마인지도 나오지 않는다.

### 비용의 예측

단계와 sub-agent가 늘어난 것이 요금 전환의 배경이라면,
agent가 PR을 많이 여는 조직은 월 비용의 상한을 따로 관리해야 한다.
요금이 파일 수에 따르므로 작은 PR을 자주 여는
방식과의 관계도 자기 data로 계산해 보아야 한다.

## 인사이트

### 도입 평가

지난 몇 달의 PR 가운데 여러 파일에 걸친 결함이 있었던 것을 골라 v1과
v2에 다시 돌리면 `70%`가 자기 codebase에서도 의미 있는지 알 수 있다.
탐지 수와 함께 오탐 수, review 1건당 비용, 소요 시간을 같이 재야 한다.

### 근거를 요구하는 review

finding마다 호출 경로와 code 위치를 함께 받는
방식은 사람이 판단을 빠르게 내리게 해 준다.
자체 review agent를 만들 때도 증거 없는 지적을 걸러내는
단계를 생성과 분리해 두는 설계를 참고할 만하다.

---

[^blog]: [Introducing the CodeRabbit v2 review harness and usage-based pricing](https://www.coderabbit.ai/blog/v2-review-harness-usage-based-pricing-model)
