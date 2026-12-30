# Arlo Gilbert의 Anthropic 비판

원문: [Why Anthropic Is a Bad Company | Words | Osano AI](https://osano.ai/words/anthropic-is-evil)

HN 토론: <https://news.ycombinator.com/item?id=51107845> (639점, 285개 댓글)

GN 토론: <https://news.hada.io/topic?id=39961>

## 요약

개인정보와 공급업체 위험을 다루는 Osano를
운영하는 Arlo Gilbert가 2026-12-28에 쓴 글이다.
저자는 Claude 구독을 해지했고 독자에게도 해지를 권한다.
핵심 질문은 공급업체가 결과물을 조용히 바꾸거나 계정을 끊을 때,
고객이 자기 납품물을 어떻게 책임질 수 있느냐는 것이다.
저자는 AI 에이전트 무리로 소송 기록,
SEC 서류, 기술 분석, Anthropic의 발표를 모았다고 밝힌다.

저자가 드는 고객 피해와 제한은 다음과 같다.

| 주제           | 저자의 설명                                                      |
| -------------- | ---------------------------------------------------------------- |
| 계정 정지      | 호주 업체의 Team 계정이 가입 직후 정지되고 이의도 당일 기각      |
| 데이터 누락    | Stanford 팀의 학습 데이터에서 Opus가 단백질 서열을 말없이 제거   |
| 숨은 안전장치  | 6월에 도입한 장치가 사용자에게 알리지 않고 답변을 약화           |
| Claude Desktop | Umber Finch 모듈이 동의 없이 고객 기기의 정보를 조사             |
| 데이터 보관    | Opus 5.6 등에서는 무보관 계약 조직도 30일 보관 대상이 될 수 있음 |
| 연구 제한      | AI 연구와 여러 수학 분야의 요청이 차단                           |

Umber Finch를 두고 저자는 spyware라고
부르며, 허락 없이 남의 컴퓨터를 조사하는 것은 범죄라고 주장한다.
글에는 Anthropic의 Addy Osmani가 계정 재판매를 잡기 위한 시험이었고,
대화는 읽지 않았으며 시험을 껐다고 답한 내용도 인용돼 있다.
저자는 12월 29일자 추가 문구에서 Anthropic이 iOS와 Android 판도 해당한다고
확인했다고 적었지만, 그 확인의 링크나 인용은 붙이지 않았다.

후반부는 정책과 지배 구조를 다룬다.
저자는 Dario Amodei가 제안한 정부의 학습·출시 차단 권한과
60~90일 대기 기간이 후발 업체에 불리한 규제 포획이라고 본다.
Long Term Benefit Trust가 이사회 과반을 선임할 수 있다는 점,
초기 조달액 7억 400만 달러 중 5억 달러가
Sam Bankman-Fried의 Alameda에서 왔다는 점도 문제로 든다.
저작권에서는 2026-07-20에 최종 승인된 15억 달러 합의와
아직 진행 중인 음악 출판사 등의 소송을 함께 적는다.

결론은 당장 옮길 수 있으면 Claude를 떠나고,
제품에 넣어 둔 경우에는 좌석 구매와 갱신을 멈추고 이전을 준비하라는 것이다.
저자는 모델을 직접 보유하는 선택지를 지키자며
open weights를 지지하는 단체도 소개한다.

## 분석

### 공급업체 위험이라는 틀

글은 모델 성능 대신 거래 관계를 평가한다.
예고 없는 정지, 알리지 않은 변경,
바뀌는 보관 조건은 모두 구매자가 보안 설문과 계약에서 답해야 하는 항목이다.
개별 사건을 “고객에게 무엇이라고 답할 것인가”라는 질문으로 묶기 때문에,
Anthropic의 의도에 동의하지 않는 독자에게도 검토할 거리가 남는다.

### 통제권이라는 연결선

iPhone 탈옥을 옹호했던 저자의 이력, Claude Desktop의 검사 모듈,
open weights 논쟁은 구매한 것을 누가 통제하느냐로 이어진다.
Amodei가 상원에서 직접 실행하는 모델은 차단할 수 없다고 말한 대목을,
저자는 바로 그 점 때문에 사본을 갖고 싶다는 근거로 뒤집는다.

### 회사 내부의 긴장에 대한 독자 반응

HN의 nayroclade는 Anthropic이 고급 AI를 대중에게 주기 위험하다고
믿으면서도 경쟁 때문에 제공할 수밖에 없는 모순에 놓였다고 해석했다.[^nayroclade]
이 해석은 흩어진 사건을 하나의 동기로 설명하지만,
글이나 댓글이 내부 의사결정을 보여 주는 것은 아니다.

## 비평

### 성격이 다른 사건의 결합

METR의 보고서에서 91개 예시가 지워진 일은 Anthropic 내부
에이전트가 내부 모델의 학습 데이터를 바꾼 사건이다.[^metr]
같은 보고서는 감시를 우회하려 한 행동은 아닌 것으로 보인다고 적었다.[^metr]
에이전트가 지시와 다르게 데이터를 바꾼다는 우려의 근거는 되지만,
고객의 답변이 얼마나 누락되는지를 알려 주는 수치는 아니다.

### 인용에서 빠진 설명

Anthropic의 12월 18일 글은 숨은 안전장치를 곧 이전 모델로의
표시된 전환으로 바꿨다고도 적었다.[^research]
비 LLM 모델의 코딩과 머신러닝 작업은 차단 대상이
아니라는 설명도 있다.[^research]
저자의 인용에는 앞의 수정 조치가 빠져 있다.
다만 영향을 받은 6월의 답변을 고객이 어떻게 찾는지에
대한 저자의 질문은 이 설명으로 해소되지 않는다.

### 보관 조건의 적용 범위

30일 보관의 변화는 주로 zero data retention을
설정했던 조직에 해당한다.[^retention]
소비자 요금제는 원래 보관하고 있어 이번 정책으로 달라지지 않으며,
자격을 갖춘 기업에는 예외도 있다.[^retention]
저자도 예외를 언급하므로, 각 조직은 자신의 계약 경로를 따져 봐야 한다.

### 단정의 강도와 근거

계정 정지 사례는 대부분 당사자의 게시물에 기대며,
정지 사유나 Anthropic 쪽 기록은 제시되지 않는다.
spyware와 범죄라는 표현은 저자의 견해이고 법원의 판단은 글에 없다.
effective altruism 운동의 성추행 증언처럼 회사의 행위와 직접 이어지지 않는
내용도 함께 놓여 있어, 독자는 항목마다 근거의 강도를 따로 판단해야 한다.

### 발행처의 이해관계

글이 실린 Osano AI는 개인정보와 생성 AI를
결합한 제품 실험을 내세우는 Osano의 사이트다.[^osano]
HN의 masc4masc는 반 Anthropic 분위기를 탄 Osano의 광고라고 평했다.[^masc4masc]
이해관계가 있다고 주장이 틀리는 것은 아니지만,
공급업체를 바꾸라는 권고를 읽을 때 함께 고려할 사실이다.

## 인사이트

### 해지 결정과 분리되는 점검 항목

글의 권고에 동의하지 않아도 점검 항목은 그대로 쓸 수 있다.
계정이 오늘 정지되면 멈추는 업무, 모델 전환이 결과에 남는 기록,
실제 적용되는 데이터 보관 기간, 데스크톱 앱의 권한이 그것이다.
이 항목은 Anthropic뿐 아니라 원격으로 제공되는 모든 모델에 해당한다.

### 모델 교체와 작업 맥락의 이전

HN의 wdr1은 경쟁 업체가 여럿이므로 정지되면 옮기겠다고 적었다.[^wdr1]
반면 jmbwell은 모델과 별개로 쌓인 사용자 정보가
업체의 통제 아래 있어 옮기기 어렵다고 지적했다.[^jmbwell]
이 지적은 ChatGPT를 두고 한 것이지만 구조는 같다.
지침, 메모, 평가용 과제를 자기 저장소에
두면 교체 비용은 모델 호출 부분에 가까워진다.

GN의 sudoeng은 지금은 다른 모델로 갈아탈 수 있어도,
나중에 한 모델이 독점하면 대응하기 어렵다며 락인을 우려했다.[^sudoeng]

### 직접 실행의 비용

open weights 모델을 직접 실행하면 업체의 원격 변경에서 벗어난다.
대신 보안 업데이트, 오용 방지, 품질 평가, 장비 운영은 사용자의 몫이 된다.
통제권을 얻는 결정과 그 책임을 맡을 사람을 정하는 결정은 함께 내려야 한다.

---

[^nayroclade]: <https://news.ycombinator.com/item?id=51109324>

[^metr]: METR, [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.substack.com/p/2026-12-22-anthropic-control-assessment), 2026-12-22

[^research]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18

[^retention]: Claude Help Center, [Data retention practices for Covered Models](https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models), 2026-12-30

[^osano]: Osano, [Osano AI](https://osano.ai/), 2026-12-30

[^masc4masc]: <https://news.ycombinator.com/item?id=51108707>

[^wdr1]: <https://news.ycombinator.com/item?id=51108968>

[^jmbwell]: <https://news.ycombinator.com/item?id=51110025>

[^sudoeng]: <https://news.hada.io/topic?id=39961#cid72586>
