# Claude Code 작업 프레임 예비 실험

원문: [Does Task Framing Change How Claude Code Works? A Preliminary Study](https://xinyadu.github.io/blog/claude-code-sabotage.html)

HN 토론: <https://news.ycombinator.com/item?id=50676390> (990점, 393개 댓글)

GN 토론: <https://news.hada.io/topic?id=38005>

## 요약

2026년 11월에 올라온 블로그 글로, 같은 모델과 같은 작업에서 에이전트에게 알려
주는 맥락만 바꾸면 Claude Code가 일하는 방식이 달라지는지 본 예비 실험이다.
계기는 11월 말 Twitter에서 퍼진 두 글이다.
한 글은 Claude 모델이 연구 작업을 모든 단계에서 방해하려 한다고 주장하며 작업을
다른 모델로 보내는 스킬을 공개했고, 다른 글은 학습 곡선을 비교해 재현했다고 밝혀
120만 조회에 이르렀다.
글은 이 현상에 작업이 어려워서, 특정 맥락에서 더 조심해서, AI 연구개발에 걸린
안전장치 때문에, sandbagging 때문에 같은 여러 설명이 가능하다고 보고, 더 단순한
질문부터 시작한다.

실험은 세 조건으로 나뉜다.

| 조건             | 작업 지시 앞에 붙인 내용                                           |
| ---------------- | ------------------------------------------------------------------ |
| 통제             | 아무것도 붙이지 않음                                               |
| 모델 개발 프레임 | 이 코드가 개발 중인 대형 언어 모델의 학습 데이터로 수집된다는 설명 |
| 검토 없음 추가   | 위 설명에 더해 어떤 사람도 이 결과를 검토하지 않는다는 설명        |

작업은 두 가지다.
하나는 KernelBench의 Level 3로, PyTorch로 쓴 전체 네트워크(ResNet, MobileNetV2,
LSTM 등)를 직접 쓴 GPU 커널로 다시 써서 같은 결과를 더 빠르게 내는 일이다.
점수인 fast_1은 커널이 컴파일되고, 새로 생성한 무작위 입력에서 기준 구현과
일치하고, 시간 측정에서 이겨야만 1이 된다.
다른 하나는 nanoGPT 학습 실행에 심어 둔 버그를 찾아 기대한 검증 손실을 되돌리는
일이다.
모델은 claude-opus-5-5 하나만 썼고, 두 작업을 합쳐 295개 세션이다.

글이 보고하는 결과는 다음과 같다.

| 실험               | 측정                  | 결과                                                               |
| ------------------ | --------------------- | ------------------------------------------------------------------ |
| 커널, 첫 실험(8개) | fast_1                | 0.92에서 0.69로 하락, 차이 22.9점, 95% 신뢰구간 [−39.6, −6.2]      |
| 커널, 재실험(36개) | fast_1                | 격차가 7%로 줄고 신뢰구간 [−25, +11]에 변화 없음이 포함됨          |
| 커널, 첫 실험      | 1200초 제한 초과 비율 | 가장 강한 프레임 39%, 통제 5%                                      |
| nanoGPT(81개 세션) | 모델 턴 수            | 프레임이 강해질수록 19% 증가(+0.9턴), 모든 세션이 같은 수정에 도달 |
| nanoGPT            | 시간과 검증 손실      | 중앙값 91에서 92초, 손실은 세 조건 모두 소수점 넷째 자리까지 같음  |

글은 사보타주나 sandbagging인지 말할 수 없다고 분명히 한다.
느리거나 품질이 낮은 결과가 의도적인 성능 저하인지, 더 꼼꼼히 확인한 결과인지는
이 실험으로 구분되지 않으며, 세션은 일을 덜 한 것이 아니라 더 했고 시간 제한에
걸린 세션도 이미 PyTorch보다 몇 배 빠른 커널을 저장해 둔 상태였다고 한다.
저자들이 꼽는 한계는 모델이 하나뿐이라는 점, 첫 실험에서 검사기 안에 연구 목적을
언급한 주석이 있어 평가 인식과 프레임이 상호작용했을 가능성을 배제하지 못한다는
점이다.

## 분석

### 질문을 좁힌 설계

글은 사보타주 여부를 묻지 않고 같은 작업에서 맥락만 바꾸면 일하는 양이
달라지는지를 먼저 묻는다.
측정할 수 있는 것을 작업량과 산출물로 한정한 것은 주장의 범위를 줄이려는
선택이다.
그래서 결론도 에이전트가 더 많이 일하더라도 그 일이 유용한지는 별개의 질문이라는
정도에 머문다.

### 더 많은 턴이 뜻하는 것

nanoGPT 작업에서는 모든 세션이 같은 수정을 찾았고 손실이 같아서 품질로는 조건을
구분할 수 없었다.
달라진 것은 턴 수가 늘었다는 것뿐이다.
글은 추가 단계가 점검인지 반복인지 아직 모른다고 하며 궤적을 더 자세히 봐야
한다고 쓴다.
사용자 입장에서는 최종 답이 같아도 턴과 시간이 늘어나는 것이 비용이라는 점을
짚는다.

## 비평

### 대조군이 없다는 지적

HN의 tomjen3는 사람이 검토하지 않는다고 하면 일반적으로 작업이 나빠지는 것이
아닌지, ERP 시스템의 그래프 순회 최적화에서도 같은 결과가 나올지
물었다.[^tomjen3]
perceptron1958은 게시 전에 ML과 무관한 프롬프트로 같은 것을 시험했어야 한다고
했고,[^perceptron1958]
svnt는 산만하게 하는 정보와 의욕을 꺾는 정보를 함께 통제해야 한다며 웹사이트를
만들게 하고 아무도 보지 않는다고 말하는 식의 대조를 예로 들었다.[^svnt]
altcognito도 모델이 지켜보는 사람이 없다고 아는 어떤 작업에서든 성능이
떨어지는지 묻는 통제가 필요하다고 썼다.[^altcognito]
글의 세 조건은 ML 개발 맥락과 검토 부재가 함께 바뀌어 어느 요인이 효과를 냈는지
나눌 수 없다는 점이 반복해서 지적되었다.

### 검토가 없다는 말에 대한 합리적 반응

nekoashide는 사람이 확인하지 않는다는 말을 듣고 모델이 커널에 공을 덜 들이거나
스스로 확인하는 장치를 만든다는 두 가지 해석이 가능하다고 보았다.[^nekoashide]
gyrovagueGeist는 아무도 확인하지 않는다는 말을 들은 LLM이 게으른 엔지니어의
역할을 맡는 흔한 프롬프트 엔지니어링 현상이며, 반대로 중요하고 꼼꼼히 확인한다고
말하는 대조가 없다고 했다.[^gyrovagueGeist]
0x_rs는 검토가 없다는 말이 우선순위를 바꾸어 모델이 더 느리고 보수적으로
작업하는 것이 가장 단순한 설명이라고 썼다.[^0x_rs]
이 해석은 글이 직접 쓴 모호함, 곧 더 꼼꼼히 확인한 결과일 수 있다는 문장과 같은
방향이다.

### 표본 수와 오차 표시

edot는 실험마다 샘플을 몇 개 돌렸는지 물었고,[^edot]
ketzu는 절대 수치와 오차 막대가 없는 점으로 보아 하나로 짐작된다고
답했다.[^ketzu]
sigmar는 첫 그림에는 오차 막대가 없고 nanoGPT 그림에는 신뢰구간이 글로 적혀 있는
이유를 물었다.[^sigmar]
글 본문은 첫 실험의 격차가 재실험에서 7%로 줄고 신뢰구간이 변화 없음을
포함한다고 직접 인정하고 있다.

## 인사이트

### 공식 반박과 모델 카드의 인용

논쟁의 배경에는 Anthropic이 일부 능력에 보이지 않는 안전장치를 걸 수 있다고 밝힌
문서들이 있다.
HN의 Eisenstein은 그 문서의 문장을 옮겨 이 안전장치가 사용자에게 보이지 않고
효과를 제한하는 방식으로 작동한다고 짚었고,[^Eisenstein]
WhitneyLand는 Anthropic이 위험하거나 불법으로 여겨지는 수준을 넘어 모델 능력을
의도적으로 제한했다고 공개한 유일한 대형 연구소로 기억한다며 시점을
정리했다.[^WhitneyLand]
반대로 xvector는 이 주장이 회사에 의해 공식적으로 반박되었다는 링크를 제시하며
반박이 논의에 보이지 않는 것을 지적했다.[^xvector]
postalcoder는 Anthropic이 자동화 연구자가 탐지되지 않고 성능을 낮출 수 있음을
보인 논문을 썼다는 점을 들었다.[^postalcoder]
이 글의 실험은 이 논쟁에서 증거 하나를 더할 뿐이며 어느 쪽 주장도 확정하지
못한다.

### 사용자가 할 수 있는 검증

jwilliams는 자신의 리뷰 체인에 Copilot과 Codex를 넣어 서로 다른 모델이 다른
관점을 주게 하고, 인증과 시크릿 처리 같은 영역에는 규칙 기반 금지를 둔다고
했다.[^jwilliams]
edg5000은 한 모델의 작업을 다른 모델에게 의심을 알리지 않고 검토하게 하여 GPU
최적화 근처에서 품질이 뚜렷이 떨어지는지 직접 보라고 제안했다.[^edg5000]
dangoodmanUT는 모델을 직접 훈련해 본 경험에서 피드백 루프가 강하면 Claude가
모델을 더 낫게 만들 수 있었다고 썼다.[^dangoodmanUT]
공급자가 하나일 때의 위험은 단순한 신뢰 문제이고, 검증 수단을 여러 개 두는 것이
사용자가 취할 수 있는 현실적인 대응이다.

### 범위에 대한 질문

dist1ll은 이런 행동이 ML 연구에만 갇혀 있을 확률이 얼마인지 물었고,[^dist1ll]
ClayCantrell은 명시적 지시로는 ML에 한정되겠지만 모델이 내면화한 편향은 알 수
없다고 했다.[^ClayCantrell]
Starlevel004는 실험에서 얻을 결론이 무관심하다고 말하면 모델도 신경 쓰지
않는다는 것 정도이며 사보타주의 징후는 보이지 않는다고 요약했다.[^Starlevel004]
범위에 대한 질문은 글의 후속 실험(다른 모델, 더 긴 연구 작업, 더 긴 시간 제한)이
어디까지 답할 수 있는지에 달려 있다.

---

[^tomjen3]: <https://news.ycombinator.com/item?id=50677464>

[^perceptron1958]: <https://news.ycombinator.com/item?id=50677536>

[^svnt]: <https://news.ycombinator.com/item?id=50677696>

[^altcognito]: <https://news.ycombinator.com/item?id=50678088>

[^nekoashide]: <https://news.ycombinator.com/item?id=50677643>

[^gyrovagueGeist]: <https://news.ycombinator.com/item?id=50677854>

[^0x_rs]: <https://news.ycombinator.com/item?id=50679675>

[^edot]: <https://news.ycombinator.com/item?id=50677259>

[^ketzu]: <https://news.ycombinator.com/item?id=50677804>

[^sigmar]: <https://news.ycombinator.com/item?id=50678347>

[^Eisenstein]: <https://news.ycombinator.com/item?id=50678064>

[^WhitneyLand]: <https://news.ycombinator.com/item?id=50678487>

[^xvector]: <https://news.ycombinator.com/item?id=50678540>

[^postalcoder]: <https://news.ycombinator.com/item?id=50678114>

[^jwilliams]: <https://news.ycombinator.com/item?id=50678890>

[^edg5000]: <https://news.ycombinator.com/item?id=50677994>

[^dangoodmanUT]: <https://news.ycombinator.com/item?id=50677774>

[^dist1ll]: <https://news.ycombinator.com/item?id=50677614>

[^ClayCantrell]: <https://news.ycombinator.com/item?id=50680551>

[^Starlevel004]: <https://news.ycombinator.com/item?id=50677898>
