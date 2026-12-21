# Grok 요금제와 사용량

<https://grok.com/pricing>

## 소개

Grok은 Chat, Image와 Video, Voice, Grok Build,
Grok Bot, API를 하나의 구독 아래에 묶어 판다.
SpaceXSI는 이 구독을 The X Subscription이라 부르고,
가격 페이지는 “하나의 구독으로 모든 것에 접근한다”고 소개한다.
요금제는 개인용 Free, Plus, Premium, Super,
Ultra 다섯 단계와 Teams, Enterprise로 나뉜다.

핵심 질문에 먼저 답하면 이렇다.
Premium은 월 $30이고 Grok Chat, Grok Build, Grok Bot을 모두 포함한다.
토큰 개수로 적힌 한도는 어디에도 없다.
한도는 Plus를 1로 둔 배수와 주간 사용량 풀(usage pool)의 사용 비율로만 표시된다.

## 요금제

개인용 가격과 사용량은 다음과 같다.
연간 결제는 Plus 연 $80, Premium 연 $300, Super 연 $1,000,
Ultra 연 $2,000이고 세금은 별도다.[^pricing]

| 요금제  | 월 가격 | 포함 사용량 | 비고                                          |
| ------- | ------- | ----------- | --------------------------------------------- |
| Free    | $0      | 제한적      | Chat과 Grok Build 에이전트 요청에 제한이 있다 |
| Plus    | $8      | 기본(Base)  | Chat, Grok Build, API 접근                    |
| Premium | $30     | Plus의 4배  | Grok Bot, 클라우드 에이전트, 영상 생성 추가   |
| Super   | $100    | Plus의 15배 | 피크 시간대 빠른 응답, 신기능 조기 접근       |
| Ultra   | $200    | Plus의 50배 | 피크 시간대 우선 접근, 전문가 팀 기능         |

Teams는 좌석(seat)당 월 $30, $100, $200 중 하나이고,
사용량은 좌석의 등급을 따른다.[^pricing]
Enterprise는 Grok과 Grok Build를 합친 풀 사용량, SCIM, 감사 로그,
청구서 결제를 포함하며 영업팀과 계약한다.[^pricing]

## 포함되는 기능

Free는 Chat과 Grok Build 에이전트를 제한된 횟수로만 쓰게 한다.
Plus부터는 Grok Chat, Grok Build, Grok API 접근이 들어간다.
다만 Plus의 Grok Build는 고정 설정으로 돈다.
Fast는 꺼져 있고 추론 노력은 medium이며 Grok 4.7의 컨텍스트 윈도우는 256k다.
Plus에는 Auto, Cloud Agents, Automations, Bugbot,
Origin, 서드파티 모델, 자기 API 키가 없다.[^models]

Premium은 Plus의 모든 것에 사용량 4배를 더하고, Cloud Agents와 Automations,
Origin 코드 호스팅, Bugbot 코드 리뷰, 서드파티 모델, Grok Bot을 연다.[^models]
가격 페이지의 비교표도 영상 생성, 클라우드 에이전트와 자동화,
Origin 코드 호스팅을 Premium부터 포함으로 표시한다.
Grok Bot의 제품 페이지는 Premium, Super,
Ultra에 포함되고 팀과 기업에도 제공된다고 적는다.[^bot]

Super와 Ultra는 기능을 더하지 않고 사용량과 대기 우선순위를 키운다.
Super는 피크 시간대 응답이 빠르고,
Ultra는 피크 시간대 우선 접근과 가장 이른 신기능 접근을 준다.[^models]

## 사용량 풀

모든 유료 요금제는 주간 풀 하나를 준다.
이 풀은 Chat, Image와 Video, Voice, Grok Build, Grok Bot이 함께 쓴다.
한 제품에서 다 써도 되고 여러 제품에 나눠 써도 된다.
풀은 매주 초기화되고 남은 사용량은 이월되지 않는다.[^limits]

사용량은 토큰이 아니라 사용한 비율(퍼센트)로 보인다.
설정의 Usage 화면에서 제품별 비율, 다음 초기화 시각,
남은 추가 크레딧을 볼 수 있다.[^usage]
제품마다 같은 사용량이 드는 것은 아니다.
짧은 대화는 컴퓨트를 적게 쓰고,
고화질 영상 생성이나 긴 코딩 작업은 훨씬 많이 쓴다.[^measured]
풀에서 차감되는 속도는 고른 모델에 따라서도 달라진다.[^limits]

풀이 포함하는 모델은 Grok 4.7, Grok 4.6, Grok 4.5, Composer 2.5다.
Claude, GPT, Gemini 같은 서드파티 모델은 풀에 들어가지 않는다.[^limits]

## 추가 비용

풀을 다 쓰면 선택지는 셋이다.
다음 초기화를 기다리거나, 선결제 크레딧(prepaid credit)을
충전(top-up)하거나, 상위 요금제로 올린다.[^limits]

선결제 크레딧은 두 곳에 쓰인다.
하나는 서드파티 모델이고,
Premium 이상에서만 첫 요청부터 API 정가로 크레딧에서 빠진다.
다른 하나는 주간 풀을 넘긴 Grok 모델 사용이고,
포함 사용량과 같은 모델별 단가를 적용한다.
크레딧은 구매 후 365일 동안 유효하다.
자동 충전은 기본값이 꺼져 있고, 켜면 잔액이 기준선 아래로
내려갈 때 저장된 결제 수단으로 정한 금액이 충전된다.
월간 추가 사용 한도를 정해 두면 크레딧이
남아 있어도 그 달의 추가 사용이 멈춘다.[^overages]

토큰 단가는 100만 토큰 기준이다.[^pricelist]

| 모델              | 입력 | 캐시 읽기 | 출력 | 풀 포함 |
| ----------------- | ---- | --------- | ---- | ------- |
| Composer 2.5      | $0.5 | $0.2      | $2.5 | 예      |
| Grok 4.7          | $2   | $0.5      | $6   | 예      |
| Grok 4.7 Fast     | $4   | $1        | $12  | 예      |
| Claude Sonnet 5.5 | $2   | $0.1      | $10  | 아니오  |
| Claude Opus 5.5   | $4   | $0.2      | $20  | 아니오  |
| GPT-6.3 Astra     | $8   | $0.4      | $40  | 아니오  |

Grok 4.7은 입력이 256k 토큰을 넘으면 표준 단가의 2배,
Fast에서는 3배이며 최대 500k 창까지 쓴다.[^pricelist]
Teams와 Enterprise는 서드파티 모델 요청에
Grok Build Token Rate로 100만 토큰당 $0.25를 더 낸다.
Cost 모드 요청과 Grok 모델은 면제되고, 캐시 읽기 가격이 모든 구간에서
100만 토큰당 $0.10 미만인 서드파티 모델도 면제된다.[^tokenrate]

## 구 요금제

The X Subscription 이전에 Grok Build를
구독한 사용자는 구 요금제를 그대로 유지한다.
Hobby는 Free, Pro는 월 $20으로 Premium,
Pro+는 월 $60으로 Super, Ultra는 월 $200으로 Ultra에 해당한다.
Teams Standard는 사용자당 월 $40, Teams Premium은 월 $120이다.
구 요금제는 Grok Build 모델과 기타 모델의 월간 풀 둘을 가지고, 초과분은 API 단가
그대로 사후 청구되는 온디맨드 사용량(on-demand usage)으로 처리한다.[^pricing]

새 요금제로의 전환은 선택이고 되돌릴 수 없다.
전환하면 기존 구독은 취소되고 미사용 기간만큼 비례 환불된다.[^overview]

## 비평

### 토큰 수가 없어 한도를 비교할 수 없다

공식 문서는 Plus를 기준으로 4배, 15배,
50배라는 배수만 밝히고 Plus의 절대량은 “Base”라고만 적는다.
풀은 비율로 표시되고 모델과 제품마다 차감 속도가 달라서,
한 주에 코딩 에이전트를 몇 시간 돌릴 수 있는지도 계산할 수 없다.
구독 전에 가능한 것은 Plus에서 직접 써 보고
그 사용량의 4배가 충분한지 가늠하는 일뿐이다.
이 구조에서는 가격 대비 사용량을 다른 구독과 객관적으로 비교하기 어렵다.

### 하나의 풀을 여럿이 나눠 쓴다

풀은 Chat, 영상 생성, Voice, Grok Build, Grok Bot이 공유한다.
한도에 걸리는 것이 어느 제품이든 모든 제품이 같이 멈춘다는 뜻이다.
장시간 도는 Grok Bot이나 클라우드 에이전트가
풀을 먼저 비우면 같은 주의 Chat도 영향을 받는다.
서비스 제공자는 한 제품의 사용량이 다른 제품을
굶기지 않는 방법을 따로 설명하지 않는다.

### 서드파티 모델은 어느 등급에서도 포함되지 않는다

Ultra 월 $200에도 Claude와 GPT는 포함되지 않고,
첫 요청부터 선결제 크레딧에서 API 정가로 빠진다.
가격 페이지의 Premium, Super,
Ultra 항목 모두가 서드파티 모델은 따로 청구된다고 적는다.
따라서 Opus나 Astra급 모델을 자주 쓰는 사용자에게
구독료는 시작 비용일 뿐이고, 실제 지출은 크레딧 충전액이 정한다.

### 안내 페이지마다 설명하는 요금제가 다르다

Grok Bot의 도움말은 접근 방법으로 SuperGrok과 X Premium+ 연결,
구 Grok Build 요금제를 안내하고 Premium은 언급하지 않는다.[^botplans]
같은 Grok Bot 제품 페이지와 가격 페이지는 Premium 이상에 포함된다고 쓴다.
구 요금제와 새 요금제가 병행되는 전환기라 생긴 불일치로 보이며,
어느 페이지를 읽었는지에 따라 접근 조건이 달라 보인다.

## 인사이트

### 선택의 기준은 가격이 아니라 어떤 모델을 쓰느냐다

Grok 모델과 Composer만 쓸 사용자는 Plus에서 Premium으로
넘어갈 이유가 Grok Bot, 클라우드 에이전트, Origin, Bugbot이다.
서드파티 모델을 쓸 사용자는 요금제 등급보다 크레딧 예산이 지출을 정한다.
그래서 먼저 쓸 모델을 정하고, Grok 모델이면 풀의 배수로,
서드파티면 크레딧으로 비용을 잡는 순서가 맞다.

### 사용량이 한 풀로 합쳐지면 한도 관리가 제품 간 문제가 된다

Chat, 생성, 에이전트가 같은 풀을 쓰므로 월 한도를
정하는 일은 한 제품의 예산이 아니라 사용 습관 전체의 배분이 된다.
추가 사용 한도와 자동 충전 끄기가 기본 안전장치이고, 풀이
비율로만 보이는 만큼 Usage 화면을 정기적으로 보는 것이 유일한 계량 수단이다.

---

[^pricing]: Grok Help, [Pricing and plans](https://grok.com/help/account-and-billing/pricing)

[^bot]: Grok, [Grok Bot](https://x.ai/bot)

[^models]: SpaceXSI Docs, [Models & Pricing](https://docs.grok.com/build/agents-window/models-and-pricing)

[^limits]: Grok Help, [Usage and limits](https://grok.com/help/models-and-usage/usage-limits)

[^usage]: Grok Help, [How do I check my usage?](https://grok.com/help/usage-and-limits/how-do-i-check-my-usage)

[^measured]: Grok Help, [How is my weekly usage measured?](https://grok.com/help/usage-and-limits/how-is-my-weekly-usage-measured)

[^overages]: Grok Help, [Usage-based charges](https://grok.com/help/account-and-billing/overages)

[^pricelist]: SpaceXSI Docs, [Models & Pricing](https://docs.grok.com/build/agents-window/models-and-pricing#model-pricing)

[^tokenrate]: Grok Help, [Grok Build Token Rate](https://grok.com/help/models-and-usage/token-rate)

[^overview]: Grok Help, [What is The X Subscription?](https://grok.com/help/the-x-subscription/overview)

[^botplans]: Grok Help, [Plans and billing](https://grok.com/help/grok-bot/plans)
