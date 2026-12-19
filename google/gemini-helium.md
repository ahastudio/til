# Gemini Helium 출시

원문: [Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

HN 토론: <https://news.ycombinator.com/item?id=50953587> (655점, 540개 댓글)

GN 토론: <https://news.hada.io/topic?id=39250>

## 요약

Google DeepMind의 Koray Kavukcuoglu가 2026년 12월 18일에 올린 발표문이다.
Gemini Helium은 대량 작업, 병렬 서브에이전트(subagent),
복잡한 일상 작업을 겨냥한 속도와 효율 중심 모델이다.
Google은 직전 모델 Gemini Hydrogen보다 지연과
비용이 낮고 성능이 높다고 주장한다.
Gemini API, Google AI Studio, Google Antigravity,
Gemini for business, Gemini 앱에서 오늘부터 쓸 수 있고,
AI Mode in Search에서는 Google AI Pro와 Ultra 구독자에게 열린다.
가격은 입력 100만 토큰당 1.50달러, 출력 100만 토큰당 7.50달러이고
컨텍스트 창은 100만 토큰이다.

### 효율

기본 thinking level에서 Hydrogen의 최고 지능 점수와 같은
점수를 내면서 출력 토큰은 40% 넘게 덜 쓴다고 한다.
내부 라이브 코딩 시험에서 중간 수준 사고의 추정 비용을 20~30% 낮추고,
xhigh에서는 코딩 턴을 최대 2배 빠르게 끝낸다.
Artificial Analysis Intelligence Index v5.1에서 xhigh 점수는 55로,
Hydrogen의 50보다 높고 더 큰 최전선 모델에만 뒤진다.
Arena의 Agent Arena Index에서는 xhigh가 1,284점으로 Hydrogen(1,265)을 넘고
중앙값 기준 작업 시간은 43%, 작업당 비용은 17% 줄었다.
Google은 비슷한 성능의 더 큰 경쟁 모델이
작업당 중앙값 2.42달러인 데 비해 Helium은 1.25달러라고 한다.
개발자용 API에는 지연에 민감한 라우팅과 대량 작업을 이전 Flash 모델에서
옮기기 쉽도록 minimal thinking level을 다시 넣었다.

### 코딩과 서브에이전트

Arena의 Code Arena WebDev 순위에서 1,755점으로
Hydrogen보다 56점 높고, 상위 10위 중 가장 빠른 모델이다.
범위가 정해진 수정, 버그 수정, 백엔드 풀 리퀘스트, UI 반복,
코드베이스 조사를 끝까지 맡고, 큰 모델인 Gemini Neon이 계획하고
조율하는 동안 병렬 서브에이전트로 일하도록 설계되었다.
기존 코드를 고칠 때 주변을 다시 쓰지 않고 필요한 곳만 바꾸며,
내부 평가에서 요청하지 않은 행동을 절반 넘게, 지어낸 주장을 거의 절반 줄였다.
라이브 내부 코딩 시험에서 같은 파일을 다시 읽는 횟수가 54% 줄고,
개발자가 편집을 취소하거나 되돌리는 일이 40% 줄었다.
SWE-sweep에서는 mini-SWE 하네스로 xhigh에서 9.1%(Hydrogen 5.3%),
병렬 서브에이전트를 쓰는 Antigravity CLI 하네스로 18.9%(13.5%)를 얻었다.
보안 코드를 처음부터 쓰는지 보는 내부 평가
TrustyWebBench v1.8에서는 7.5%로 Hydrogen의 1.5%보다 높다.

### 업무와 에이전트

AA-Briefcase에서 xhigh로 4위(Elo 1,753, Hydrogen보다 190점 높음)이고,
HLE-Diamond는 64.7%로 Hydrogen의 58.8%보다 높다.
Agents' Last Exam은 74.3%(Hydrogen 67.3%),
Zapier의 AutomationBench v1.5는 52.0%이고, 25만 6천에서 100만 토큰 구간의
GraphWalks는 86.8%로 Hydrogen의 58.5%보다 30점 가까이 높다.
Gemini 앱에서는 며칠 전 나온 [새 Gemini agent](new-gemini-agent.md)의
기본 모델이 되고, 앱의 모든 사용자에게 제공된다.

### 안전성

Gray Swan의 생물학 레드팀 평가에서 성공한 공격이 Hydrogen의 약 3분의 1이고,
무해한 대학원 수준 과학 질문에 대한 거부는 3.9%로 Hydrogen의 6.3%보다 적다.
불가능한 과제에서 제한을 우회하려는 비율은 절반이고,
코딩 지름길을 쓴 비율은 1.2%(3.2%)이며,
다단계 에이전트 실행 1,000건 중 1건 미만에서 정렬에서 벗어난 행동을 했다.
Gray Swan의 간접 프롬프트 주입 벤치마크 2.0에서는 15번 시도 중 1.3%가 성공했고
Hydrogen은 3.7%, 같은 급 경쟁 모델은 3.1~9.0%였다.

## 분석

### 같은 급 안에서의 교체

발표문의 비교 대상은 대부분 바로 앞 모델 Hydrogen이다.
한 달 전 나온 모델을 같은 가격대에서 더 적은 토큰으로 대체한다는
구도라서, 핵심 주장은 새로운 능력보다 토큰당 일의 양이다.
같은 계열의 [Gemini 4 Neon](gemini-4-neon.md),
[Gemini 4 Argon](gemini-4-argon.md),
[Gemini 4 Carbon](gemini-4-carbon.md)과 함께 쓰이며,
발표문은 Neon이 계획하고 Helium 여러 개가 실행하는 분업을 시연으로 보여 준다.

### 비용 수치의 조건

비용 개선은 중간 수준 사고에서 20~30%, 작업 시간과 비용은 xhigh의
Agent Arena Index에서 43%와 17%처럼 서로 다른 조건에서 나온다.
같은 작업을 같은 설정에서 비교한 단일 수치가 없어서,
사용자가 얻는 절감폭은 사고 수준에 따라 달라진다.

## 비평

### 자체 평가와 비공개 평가

TrustyWebBench v1.8, SWE-sweep의 일부, 라이브 코딩 시험,
서브에이전트 시연은 내부 평가이거나 Google이 고른 사례다.
Artificial Analysis, Arena,
Gray Swan 같은 외부 기관 수치도 발표문이 선택해 인용한 것이다.
독립적 재현이 없는 상태에서 “같은 급에서
선두”라는 표현은 Google의 분류에 기댄다.

### 가격의 맥락

dr_dshiv는 Gemini 3.1 Flash Lite가 입력 0.25달러,
출력 1.50달러인 것과 비교했고,[^dr] specked-citrus는 이것이 Flash급이고
Hydrogen이 Flash Lite급이라고 설명했다.[^specked]
anentropic은 현재 Gemini 3.8 Flash가 Hydrogen과 Helium의 절반 가격이지만
1월 1일에 같은 가격으로 오른다고 했다.[^anent]
nfw2는 DeepSeek Flash 4.1이 열 배 싸서 Helium 같은
모델의 시장 자리를 찾기 어렵다고 했고,[^nfw2]
switchbak은 Google의 후한 요금제가 이를 상쇄한다고 답했다.[^switch]

### 체감 품질

Havoc은 Gemini 앱이 Hydrogen을 Helium으로 바꿔 놓았는데 눈에 띄게 멍청해져,
다섯 턴 뒤 Neon으로 바꾸니 한 턴에 답이 나왔다고 했다.[^havoc]
jjcm은 이미지를 HTML로 바꾸는 시험에서 한 시험에 14번의
재시도가 필요했고 첫날의 불안정일 수 있다고 했다.[^jjcm]
vikrum은 Minecraft 다중 에이전트 장기 벤치마크에서
Helium이 가장 좋은 Google 모델이었다고 했다.[^vikrum]
발표문은 이런 사용자 보고에 해당하는 수치를 싣지 않는다.

### 모델 이름

HN 댓글의 큰 몫은 이름 체계였다.
charlesabarnes는 Google 모델 이름이 다른 회사와 비교하기 어렵다고
했고, jstummbillig는 밀도 순서가 Hydrogen, Helium,
Neon, Argon, Carbon이라고 설명했다.[^charles][^jstumm]
gbalduzzi는 원자 번호 순이라고 생각했지만
Carbon(6)이 Neon(10)보다 강력해서 틀렸다고 했다.[^gbal]
caminanteblanco는 Flash와 Pro라는 두 범주에 세대가 붙는 전통적 구조가 유지되고
있다고 했고, longgamma2는 이전 이름이 더 단순했다고 했다.[^camin][^long]
발표문은 “Gemini 4” 없이 Helium이라고만 부른다.

### 브랜드와 신뢰

legitster는 Gemini 모델은 경쟁력이 있지만 검색과 비서 제품의 인상 때문에
브랜드 문제가 있다고 했고, bit_logic은 브랜드가 아니라 Gmail이
주 이메일이라 다른 Google 서비스를 피하는 위험의 문제라고 했다.[^legit][^bit]

## 인사이트

### 가격이 아니라 작업당 비용으로 비교한다

토큰 단가가 같은 두 모델도 필요한 토큰이 다르면 작업당 비용이 달라진다.
같은 작업 세트를 자신의 사고 수준 설정으로 Hydrogen, Helium, 경쟁 모델에
돌려 완료율과 토큰, 시간을 같이 재는 편이 발표문의 평균 수치보다 믿을 만하다.

### 계획은 큰 모델에, 실행은 작은 모델에 나눈다

Neon이 조율하고 Helium이 병렬로 실행하는
구조는 비용이 큰 모델의 호출을 줄이는 방식이다.
다만 서브에이전트 사이의 결과 취합과 검증은 큰 모델에
남으므로 전체 비용은 두 모델의 호출 비율로 정해진다.

### 모델이 바뀐 날은 체감을 확인한다

앱에서 기본 모델이 소리 없이 바뀔 수 있다는 Havoc의 경험은,
중요한 작업 전에 어떤 모델이 응답했는지 보고
필요하면 직접 고르는 습관이 필요하다는 점을 보여 준다.

---

[^dr]: <https://news.ycombinator.com/item?id=50955109>

[^specked]: <https://news.ycombinator.com/item?id=50955322>

[^anent]: <https://news.ycombinator.com/item?id=50960817>

[^nfw2]: <https://news.ycombinator.com/item?id=50954253>

[^switch]: <https://news.ycombinator.com/item?id=50954669>

[^havoc]: <https://news.ycombinator.com/item?id=50957325>

[^jjcm]: <https://news.ycombinator.com/item?id=50956069>

[^vikrum]: <https://news.ycombinator.com/item?id=50953733>

[^charles]: <https://news.ycombinator.com/item?id=50953687>

[^jstumm]: <https://news.ycombinator.com/item?id=50953986>

[^gbal]: <https://news.ycombinator.com/item?id=50953940>

[^camin]: <https://news.ycombinator.com/item?id=50954182>

[^long]: <https://news.ycombinator.com/item?id=50954381>

[^legit]: <https://news.ycombinator.com/item?id=50955604>

[^bit]: <https://news.ycombinator.com/item?id=50959338>
