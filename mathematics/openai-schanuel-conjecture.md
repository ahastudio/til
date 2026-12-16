# OpenAI의 Schanuel 추측 논문

논문: [Schanuel’s conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)

HN 토론: <https://news.ycombinator.com/item?id=50869920> (124점, 90개 댓글)

GN 토론: <https://news.hada.io/topic?id=38927>

## 요약

OpenAI가 공개한 21쪽 프리프린트로, 원고
날짜는 2026년 12월 9일이고 파일명은 12월 11일이다.
초록은 Schanuel 추측을 증명했다고 밝힌다.
유리수 위에서 일차독립인 복소수 m개가 있으면, 그 수들과
지수함수 값 가운데 적어도 m개는 유리수 위에서 대수적으로 독립이라는 명제이다.
같은 결과로 e, π, log π, e^π, π^e가 서로 대수적으로 독립이고,
네 지수 추측(four exponentials conjecture)과 그 강한 형태도 성립한다고 한다.
Macintyre와 Wilkie의 정리에 따라 이는 실수 지수 체의
1차 이론이 결정 가능함을 함의한다.

### 증명의 방법

초록은 z를 1에서 e^z까지 경로를 따른 du/u의 적분으로 보고
주기(period)에 대한 산술적 추정을 쓴다고 설명한다.
도입부에 따르면 이 증명에는 AI와 함께 개발한 산술 텐서
기하(arithmetic tensor geometry)가 주기 추정을 통해 들어간다.
끝점이 모두 대수적인 경우에는 2-진 상대 호몰로지에서 갈루아가 영점 주위의
고리를 스케일하고 나머지 기저 경로에 고리의 배수를 더한다.
이로부터 적분들 사이에 0이 아닌 다항식 관계가 없음을 보인다.
끝점이 초월수이면 끝점을 대수다양체 위에서 움직이며,
국소 사상과 소멸 차수의 평균 비교로 논증한다.
이 부분은 「Monodromy and algebraic relations among
periods」라는 별도의 OpenAI 원고에 크게 기댄다.

### 따름 정리

- e, π, log π, e^π, π^e는 유리수 위에서 대수적으로 독립이다.
- 유리수 위에서 독립인 대수적 수의 로그들은 대수적으로 독립이다.
  예를 들어 π와 모든 소수의 실수 로그가 대수적으로 독립이다.
- x1, x2와 y1, y2가 각각 일차독립이면 e^(x_i y_j) 중 초월수가 있다.
- 지수와 로그를 반복해 얻는 체 E와 L은 선형 분리이며 E ∩ L = Q이다.

## 분석

### 결과의 폭은 증명 하나가 한꺼번에 여는 문제로 나타난다

Schanuel 추측은 초월수론의 여러 미해결 문제를 포괄한다.
초록과 따름 정리는 알려진 추측 여러 개가 한 정리의
특수한 경우나 직접 결과가 됨을 보인다.
네 지수 추측의 경우 e^(x_i y_j)가 모두 대수적이면 행렬식이 0이
된다는 점을 다항식 항등식으로 바꾸어 일차종속을 이끌어 낸다.

### 도구가 증명의 중심에 있다

논문은 새 기법의 증명을 다른 원고에 위임한다.
이 원고 자체는 적분의 표현과 갈루아 작용,
인용한 정리의 조합을 쓰는 비교적 짧은 연결 문서이다.
결과가 믿을 만한지는 인용된 주기와
단일성(monodromy) 원고가 성립하는지에 달려 있다.

## 비평

### 검증의 상태

HN에서 sans_souse는 이런 증명이 사람이 이해할 수 있는
형식으로 바뀌는 데 수년이 걸릴 위험을 물었다.[^sans_souse]
markus_zhang이 검증에 걸리는 시간을 묻자 UncleOxidant는 Lean 코드가 있으면
확인은 빠르지만 증명과 코드의 이해에는 시간이 걸린다고 답했다.[^uncleoxidant]
pelican0은 Lean 검증 결과가 MIT 수학과 페이지에 공개되어 있고
지금까지는 좋아 보인다고 전했다.[^pelican0]
이 정보는 논문이 아니라 댓글 작성자의 전언이다.

### AI 연구소의 발표가 갖는 성격

swatcoder는 이런 발표가 AI 연구소에게 모델이 검증 가능한 형식적 주장의
증명 공간을 더 효율적으로 탐색한다는 제품 시연의 반복이라고 보았다.[^swatcoder]
P=NP 같은 합의가 놀랄 만한 결과가 나오면 알게 될 것이라는 말도 덧붙였다.
반면 qubex는 이 증명들이 선배 수학자들이 쌓은 건축 블록 위에
놓였다는 점에서 수학의 유산이라고 보았다.[^qubex]
같은 사건을 두고 제품 시연으로 읽는 시각과
학문적 축적의 증거로 읽는 시각이 갈린다.

### 영향에 대한 질문

vb-8448은 이 결과가 일상에 주는 영향과 방법의 일반화 가능성을 물었다.[^vb-8448]
hkmaxpro는 안드로이드 계산기 앱이 구성적 실수 계산에서 Schanuel 추측에
의존한다고 알렸고,[^hkmaxpro] QuesnayJr는 핵심 기여가 주기 값의
초월성을 정하는 별도 원고이며 이것이 홀수 제타 값의
초월성과 서로 간의 대수적 독립도 보인다고 짚었다.[^quesnayjr]
이 말이 맞다면 응용의 범위는 Schanuel 추측 하나보다 넓다.

## 인사이트

### 원고의 무게중심은 인용된 원고에 있다

이 원고는 21쪽이지만 증명의 실질은 인용한 원고에
있으므로 검토할 자원도 그곳에 먼저 쓰는 것이 합리적이다.
QuesnayJr의 지적처럼 핵심 기여가 주기 원고라면,[^quesnayjr]
검토의 순서는 그 원고를 읽고 이 원고가 정리를 올바르게 적용했는지 보는 것이다.

### 기계 검증이 있어도 이해의 문제는 남는다

UncleOxidant가 구분한 대로 검증과 이해는 다르다.[^uncleoxidant]
Lean 검증이 통과하면 정리가 맞다는 확신은 크게 오르지만,
증명의 아이디어를 다른 문제에 옮기려면 사람이 읽을 수 있는 설명이 필요하다.
이 판단이 틀렸다는 신호는, 형식화된 증명이
외부 수학자의 변형 없이 다른 문제로 재사용되는 경우이다.

### 파급은 한 추측이 아니라 도구로 본다

네 지수 추측과 홀수 제타 값 같은 후속 결과가 같은 도구에서
나왔다면 파급은 도구 단위로 평가해야 한다.[^quesnayjr]
후속 원고가 같은 방법을 얼마나 많은 문제에
쓰는지가 이 방법의 일반성을 보여 준다.

---

[^sans_souse]: <https://news.ycombinator.com/item?id=50870551>

[^uncleoxidant]: <https://news.ycombinator.com/item?id=50870605>

[^pelican0]: <https://news.ycombinator.com/item?id=50870552>

[^swatcoder]: <https://news.ycombinator.com/item?id=50870512>

[^qubex]: <https://news.ycombinator.com/item?id=50870814>

[^vb-8448]: <https://news.ycombinator.com/item?id=50870240>

[^hkmaxpro]: <https://news.ycombinator.com/item?id=50870422>

[^quesnayjr]: <https://news.ycombinator.com/item?id=50870801>
