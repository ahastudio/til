# Lean의 리만 가설 검증 공동 성명

원문: [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

HN 토론: <https://news.ycombinator.com/item?id=50589618> (1252점, 1061개 댓글)

GN 토론: <https://news.hada.io/topic?id=37586>

## 요약

Lean FRO와 Mathlib Initiative가 2026년 11월 21일에 올린 공동 성명이다.
2026년 11월 20일 Levent Alpöge가 공개한 리만 가설 증명이
Lean 라이브러리로 1,700만 줄 규모이며, 그 증명이 옳다고 확신한다고 밝힌다.
코드베이스는 Mathlib에만 직접 의존하고,
지난 하루 동안 Lean과 Mathlib 커뮤니티가 정확성을 검증했다고 한다.

성명은 Xena Project의 글이 정한 네 가지 기준이 모두 충족되었다고 적는다.

| 기준                          | 성명의 내용                                                                                                                                                            |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 명제가 옳다                   | 명제는 Mathlib의 `RiemannHypothesis`이고 Lean과 수론 전문가들이 검토했다.                                                                                              |
| 라이브러리가 컴파일된다       | 수십 명이 오류 없이 컴파일되고 같은 raw proof export 파일이 나온다고 보고했다.                                                                                         |
| 코드가 올바른 명제를 증명한다 | 명제만 분리해 Mathlib만 가져오는 파일을 커뮤니티가 추가했다. 두 독립 도구(comparator와 con-leche --compare)가 Alpöge의 정리가 Mathlib의 명제와 정확히 같다고 확인했다. |
| Lean 증명이 유효하다          | Lean 공식 커널, con-leche, con-ron과 다른 언어로 구현된 여러 독립 검사기가 내보낸 증명을 확인했다.                                                                     |

con-leche와 con-ron은 집합론에 상대적으로,
거짓 증명을 받아들일 수 없다는 형식 증명을 갖춘다.
이는 Lean의 논리 자체에 결함이 있어 증명이
그것을 악용했을 가능성에 대한 우려를 겨냥한다.
검사는 악의적 코드가 닿을 수 없는 비활성 export 위에서 돌았고,
개요는 MIT의 verification 페이지에 있다고 한다.
성명은 증명의 새로운 아이디어를 설명하는
수학계의 후속 작업을 기대한다는 말로 끝난다.

## 분석

### 신뢰를 네 단계로 나눈다

성명의 힘은 증명이 맞다는 선언보다 무엇을
어떻게 확인했는지를 네 갈래로 나눈 데 있다.
명제가 옳은지, 컴파일이 되는지, 증명된 것이 그 명제인지,
증명이 유효한지는 각각 다른 위험이다.
세 번째 기준에서 명제만 격리한 파일을 두 도구로 비교하는 것은,
증명은 맞아도 엉뚱한 명제를 증명했을 위험을 따로 막는 장치이다.

### 검사기를 늘려 단일 결함을 피한다

네 번째 기준은 하나의 커널에 있는 버그를 모든 검사기에
공통된 버그로 만들기 어렵게 하는 구조이다.
HN에서 rcr-anti는 올해 몇 차례 버그와 잘못된 증명이
나온 뒤 서로 다른 언어와 증명 수준의 구현이 생겼다고 설명했다.
RH가 거짓이려면 모든 커널에 버그가 있으면서 그 버그가 무모순성 증명과
RH 증명 양쪽에 영향을 주어야 한다는 것이다.[^rcr-anti]
vzqx도 Lean에 독립 구현이 여럿이어서 같은 버그가
모두에서 악용될 가능성이 매우 낮다고 보탰다.[^vzqx]

## 비평

### 이해 없는 증명이 증명인가

bemtevi는 AI의 증명이 길어서 사람이 직접 확인하기 어렵고,
신에게 물어 참이라는 대답을 듣는 것과 비슷하다고 했다.
밀레니엄 상의 규칙은 공동체가 합의하는 데 2년을
요구한다는 점도 짚었다.[^bemtevi]
dathinab은 100만 줄 넘는 코드가 증명의 작동 방식도 분야를
진전시킬 방법도 알려 주지 않는다면 쓸모가 적다고 물었다.[^dathinab]
est31은 400쪽 PDF가 수년의 검토 끝에 253쪽에서 틈이
드러나는 것보다 Lean 덤프가 낫다고 반박했다.[^est31]
trio8453은 RH를 전제로 한 많은 명제가 조건부에서 참으로
바뀌었다는 실용적 가치를 들었다.[^trio8453-useful]

### 수학자들의 판단

gxd가 증명이 확정되려면 무엇이 남았는지 묻자,
대수기하를 하는 jlev1이 남은 것이 없다고 답했다.
이 검증은 증명의 새 아이디어를 이해하는
노력이 가치 있다는 신호라는 것이다.[^jlev1]
math_dandy도 전문 수학자로서 RH가 증명되었다고
보며, 왜 참인지를 배우고 싶다고 했다.[^math_dandy]
성명의 판단과 같은 방향이고, 남은 논의는
참거짓이 아니라 이해와 공헌의 몫으로 옮겨 간다.

### 공헌과 접근성의 문제

trio8453은 Alpöge가 모델에서 최대치를 끌어내는 재능이 있다며
그의 공을 인정해야 한다고 했다.[^trio8453]
kingstnap은 Anthropic 직원이 공개되지 않은 제한 없는 모델을 쓰는데 프롬프트와
작업 흐름이 공개되지 않아 재능을 단정하기 어렵다고 반박했다.[^kingstnap]
riemannzeta는 OpenAI와 구글에서도 최전선 모델로 증명을 찾고 있었고,
Alpöge가 먼저 닿은 데는 수십 년 쌓은 직관이 있었다고 보았다.[^riemannzeta]
xdennis는 AI가 쓰였다면 Riemann-Alpöge-Claude 정리가
되어야 공정하다고 했다.[^xdennis]
같은 논쟁이 Masullo의 증명안과의 명명 문제로도 이어졌다.
ion_trapper는 Masullo의 문서가 미완성이라 동등하게 놓을 수 없다고
선을 그었다.[^ion_trapper]

## 인사이트

### 사람이 읽을 수 있는 증명으로 다시 쓰는 일이 다음 과제가 된다

dgacmu는 Lean 더미를 사람이 소화할 수 있는 부분으로
모듈화하는 노력이 이어질 것이라고 예상했다.
인간은 모든 일을 뇌가 다룰 만한 덩어리로 쪼개야 하고,
그 과정이 인간과 AI의 수학 모두의 도구 상자를 개선한다는 것이다.[^dgacmu]
fantasizr는 두려움의 본질이 이해 불가능성이며
바둑의 37수처럼 옳지만 이유를 모르는 수와 같다고 했다.[^fantasizr]
이 과제가 진행되면 이해 가능한 증명이
늘어나는지가 이번 일의 수학적 가치를 가를 것이다.

### 왜 Lean 안에서 이런 성과가 나오는가

wren6991은 모델이 서툴러 보이는데도
증명을 해냈다는 점이 당혹스럽다고 했다.[^wren6991]
mapmeld는 Lean에서는 언제든 스크립트로 검증을 돌릴 수 있어서, 모델이 똑똑해서가
아니라 1000배 많은 줄을 쓰고 실패를 감수해서일 수 있다고 보았다.[^mapmeld]
rramadass는 수학이 형식화가 잘된 영역이어서 모델의 들쭉날쭉한 지능이 높은
봉우리를 보이는 곳이라고 설명했다.[^rramadass-jagged]
결과를 확인하는 검증기가 있는 영역에서
AI 성과가 먼저 나온다는 경향이 이 사례에서도 재확인된다.

### 단일 검증 문서가 아니라 검증의 구조를 배운다

이번 성명은 기준 네 개와 독립 검사기를 공개된 형태로 묶어 놓았다.
alexey-salmin이 상상한 시나리오, 곧 모델이 어려운 문제를 풀다 Lean 버그를
악용해 거짓 명제를 증명하는 위험도 이 구조에서 걸러진다.[^alexey-salmin]
다른 증명 주장에도 이 네 단계를 그대로
요구할 수 있다는 점이 이번 성명의 재사용 가능한 부분이다.

---

[^rcr-anti]: <https://news.ycombinator.com/item?id=50590943>

[^vzqx]: <https://news.ycombinator.com/item?id=50590585>

[^bemtevi]: <https://news.ycombinator.com/item?id=50590673>

[^dathinab]: <https://news.ycombinator.com/item?id=50590031>

[^est31]: <https://news.ycombinator.com/item?id=50590346>

[^trio8453-useful]: <https://news.ycombinator.com/item?id=50590610>

[^jlev1]: <https://news.ycombinator.com/item?id=50590248>

[^math_dandy]: <https://news.ycombinator.com/item?id=50590809>

[^trio8453]: <https://news.ycombinator.com/item?id=50590700>

[^kingstnap]: <https://news.ycombinator.com/item?id=50591336>

[^riemannzeta]: <https://news.ycombinator.com/item?id=50591883>

[^xdennis]: <https://news.ycombinator.com/item?id=50593781>

[^ion_trapper]: <https://news.ycombinator.com/item?id=50594692>

[^dgacmu]: <https://news.ycombinator.com/item?id=50590505>

[^fantasizr]: <https://news.ycombinator.com/item?id=50591585>

[^wren6991]: <https://news.ycombinator.com/item?id=50590948>

[^mapmeld]: <https://news.ycombinator.com/item?id=50591695>

[^rramadass-jagged]: <https://news.ycombinator.com/item?id=50591421>

[^alexey-salmin]: <https://news.ycombinator.com/item?id=50590322>
