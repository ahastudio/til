# Nvidia의 프런티어 모델 사업과 칩 임대 전환

원문: [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)

HN 토론: <https://news.ycombinator.com/item?id=51036170> (925점, 561개 댓글)

GN 토론: <https://news.hada.io/topic?id=39635>

## 요약

Vector Wire가 2026년 12월 22일에 낸 짧은 기사이다.
Jensen Huang이 Nvidia CEO로 복귀한 뒤 처음 한 인터뷰에서 두 가지 방향을 밝혔다.
하나는 Nvidia가 프런티어 모델(frontier model) 회사가 된다는 것이고,
다른 하나는 최종 사용처가 의심스러운 곳에는 칩을 팔지 않고 빌려준다는 것이다.
인터뷰는 팟캐스트 No Priors에서 이루어졌고 투자자 Gavin Baker가 함께 진행했다.

### 모델 사업

Huang은 Nvidia의 공개 모델을 다섯 계열로 꼽았다.
언어의 Nemotron, 물리 세계를 다루는 Cosmos,
휴머노이드 로봇의 Groot, 자율주행의 Alpamayo, 생물학의 BioNeMo이다.
언어를 뺀 네 분야에서는 이미 Nvidia가 가장 앞서 있고,
이제 언어에서도 최전선에 가까이 가겠다고 했다.

방법은 소비자용 챗봇이 아니라 연합이다.
Nvidia가 바탕 모델을 만들면 Perplexity, Mistral,
Cognition 같은 파트너가 post-training으로 자기 분야에 맞게 다듬는다.
기사는 12월 17일에 나온 Mistral 5 Nano와 Flash를 그 결과물로 든다.
Huang은 범용 모델에서는 OpenAI, Anthropic, Gemini, Grok이 계속 앞설 것으로
보았고, Nvidia의 목표는 그 가까이에 머무는 것이라고 했다.

보안에서도 같은 논리를 폈다.
기업에 필요한 사이버 보안 작업의 99%는 공개된 무료 모델로 해야 한다는 것이다.
공격하는 모델 하나를 수많은 방어 모델로
막으려면 방어 쪽 비용이 거의 0이어야 한다는 이유이다.

### 칩 임대

의문이 있는 곳에서는 공급망 끝까지 Nvidia가 소유권을 유지한다.
Huang은 이를 판매가 아닌 임대라고 불렀고, 세계에서 가장 큰 recurring
revenue(해마다 되풀이해 들어오는 매출) 사업 중 하나가 되기를 기대했다.
칩을 수십 년 동안, 폐기될 때까지 지켜봐야 한다는 말도 했다.

### 조직의 변화

이사회에 직접 보고하는 최고준법책임자(chief compliance officer)를 두고,
정보기관 출신을 처음으로 직원으로 채용했다.
CEO가 갑자기 자리를 비울 때 회사를 운영할 임시 운영팀도 미리 정했다.
공급망, 영업, CFO가 그 구성원이다.

## 분석

### 모델과 임대를 잇는 공통점

두 방향은 따로 보이지만 풀려는 문제가 같다.
칩을 한 번 팔고 나면 Nvidia는 그 칩이
어디에서 무엇에 쓰이는지에 영향을 주기 어렵다.
임대는 칩이 떠난 뒤에도 소유자로 남는 방법이고,
바탕 모델은 칩 위에서 돌아가는 일감에 관여하는 방법이다.

임대 쪽은 인터뷰 전에 이미 윤곽이 나와 있었다.
12월 10일 보도에 따르면 대상은 지역의 소규모 클라우드 업체이고,
업체는 최종 고객을 Nvidia에 밝히고 추적 소프트웨어를 써야 한다.[^vw-rent]
인터뷰에서 새로 나온 것은 이 규정 준수 장치를
주주에게도 이로운 사업으로 설명했다는 점이다.

### 의회와 고객이 함께 만든 압력

인터뷰가 공개되기 하루 전 하원은
칩 수출 통제 법안 세 건을 331 대 0으로 통과시켰다.
The Verge에 따르면 이 묶음은 첨단 칩에 수출 전 위치 확인 장치를 요구하고,
대통령이 거부해도 다시 의결할 표가 의회에 있어 보인다.[^verge]
위치 추적이 법으로 요구될 상황이라면,
소유권을 유지하는 방식은 어차피 치를 비용을 매출로 바꾸는 선택이 된다.

고객 쪽 압력도 있다.
next_xibalba는 Google의 TPU, OpenAI의 Jalapeño,
Amazon의 Trainium을 들며 큰 고객이 저마다 칩을 설계하는
상황에서 수직 통합은 자연스러운 결론이라고 보았다.[^next_xibalba]
keeda는 반대 방향의 힘을 짚었다.
Nvidia가 높은 이익으로 TSMC 생산 능력의 대부분을 먼저 확보하므로,
고객은 자체 칩을 만들면서도 Nvidia 칩을 계속 살 수밖에 없다는 것이다.[^keeda]
두 의견을 합치면 고객의 이탈은 방향이 정해졌지만 속도는 느리다.
Nvidia에게는 그사이에 다른 수입원을 만들 시간이 있다.

### 가까이 머무는 전략의 전제

Huang은 최고의 범용 모델을 만들겠다고 하지 않았다.
바탕 모델이 최전선에 충분히 가까우면, 특정 분야의 데이터로
post-training한 모델이 그 분야에서 범용 모델을 이긴다고 했다.
이 말이 맞으려면 두 조건이 필요하다.
바탕 모델과 최고 모델의 차이가 계속 작아야 하고,
기업의 데이터가 그 차이를 메울 만큼 값져야 한다.

azan_은 Huang이 bitter lesson을 겪게 될 것이라고 했다.[^azan_]
특화 모델은 결국 더 큰 범용 모델에 따라잡힌다는 뜻이다.
Seattle3503은 post-training 데이터가 공개되지 않을
때에도 그 교훈이 적용되느냐고 되물었다.
기업은 비밀을 넘기느니 조금 부족한 모델을 쓰려 할 수 있고,
범용 모델은 보지 못한 데이터를 배울 수 없다는 것이다.[^Seattle3503]
이 전략에서 성능만큼 중요한 조건은 기업이 데이터를 내놓지 않는다는 점이다.

## 비평

### 제목이 된 문장의 원래 자리

기사는 모델 회사가 된다는 말을 가장 앞에 두고 선언으로 소개한다.
인터뷰에서 이 말이 나온 곳은 준법 조직과 보안 인력을 설명하던 대목이다.
Huang은 “다들 아시다시피”라는 말을 붙이고 지나가듯 언급한 뒤,
이사회가 AI 안전을 감독할 수 있게 하겠다는 이야기로 돌아갔다.[^no-priors]
모델 전략은 몇 분 뒤 Baker가 공개 모델 계획을 묻자 비로소 자세히 나왔다.

따라서 “이제” 모델 회사가 된다는 제목은 방향 전환을 실제보다 크게 보이게 한다.
Nemotron, Cosmos, Groot는 인터뷰 전부터 있던 제품군이다.
새로운 내용은 언어 모델에서도 최전선 가까이에 머물겠다는 약속이고,
그 약속에는 기한도 투자 규모도 붙지 않았다.

### 요약에서 빠진 판매 대상

인터뷰에서 Huang은 임대 이야기를 꺼내기 직전에, 깊이 신뢰하는
미국과 세계의 파트너에게는 칩을 계속 팔겠다고 했다.[^no-priors]
기사는 임대가 의문이 있는 곳에 적용된다고 적었지만 이 문장은 옮기지 않았다.

빠진 한 문장의 영향은 HN 토론에서 드러난다.
개인이 GPU를 살 수 없게 된다거나 AWS와 Azure도
빌려야 한다는 걱정이 여러 갈래로 이어졌다.
isignal은 원문을 다시 인용하며 수출이 제한된 지역에 한정된 말일 수 있다고
했고,[^isignal] ologan은 전체 매출의 작은 부분이라고 설명했다.[^ologan]
antonvs도 신뢰하는 파트너에 대한 판매는 계속된다고 정리했다.[^antonvs]
다만 dabedee의 우려는 범위와 관계없이 남는다.
기계를 사면 제조사가 싫어하는 일에도 쓸 수 있지만,
빌린 칩은 Nvidia가 문제 삼지 않는 동안에만 쓸 수 있다.
그 Nvidia가 이제 모델 사업의 경쟁자이기도 하다.[^dabedee]

### 스스로 매긴 순위

언어를 뺀 모든 분야에서 최전선을 정의한다는 말은 Huang 본인의 평가이다.
기사는 이를 “주장했다”고 적었지만 비교할 지표나 경쟁 모델을 함께 싣지 않았다.
언어 쪽 근거로 든 Mistral 5도 해석이 갈린다.
A_D_E_P_T는 이 모델이 Artificial Analysis 순위에서
DeepSeek 4.1 Flash보다 뒤에 있으므로 최전선이 아니라고 했고,[^A_D_E_P_T]
lousken은 DeepSeek이 거의 두 배 크다는 점을 고려해야 한다고 답했다.[^lousken]
크기 대비 성능과 절대 성능은 다른 질문인데,
“최전선에 가깝다”는 표현은 어느 쪽인지 밝히지 않는다.

기업이 자기 모델을 만든다는 그림에도 빈칸이 있다.
offbeatport는 Walmart, ExxonMobil, Ford 같은 큰 회사가 Mistral 5를
바탕으로 쓰려면 상업 라이선스를 사야 한다고 지적했다.[^offbeatport]

### 진행자와의 관계

Baker는 Atreides Management의 투자자이고,
[Huang의 복귀를 공개적으로 주장한 사람](nvidia-jensen-huang-reinstated.md)
중 하나이다.
기사는 그를 투자자로만 소개한다.
Traster는 진행자가 당연히 물었어야 할 질문을 적었다.
이익률이 높은 선불 판매를 수요 변동의 위험을
떠안는 장기 neocloud 사업으로 바꾸는 것 아니냐는 질문이다.[^Traster]
인터뷰에서 Baker가 주주에게 어떤 의미인지 묻기는 했지만,
Huang은 결과가 아주 좋을 것이라고 답했고 추가 질문은 없었다.

## 인사이트

### 소유권과 함께 남는 책임

임대로 바꾸면 Nvidia는 칩의 위치와 사용자를 알 수 있다.
이는 규제 당국을 안심시키는 장점이지만, 몰랐다는 설명을 쓸 수 없게도 만든다.
londons_explore의 말대로 계산 능력을 빌려준 쪽은 그것이 중국 모델 학습에
쓰이는 줄 몰랐다고 주장하기가 훨씬 어렵다.[^londons_explore]

판매한 물건이 다른 곳으로 흘러갔을 때 제조사의 책임은 거래 시점의 확인에 그친다.
빌려준 물건이라면 책임은 계약이 끝날 때까지 날마다 이어진다.
감시 능력을 갖춘다는 것은 감시하지 못한 일에 대해서도 답해야 한다는 뜻이다.
이 원리는 칩에만 해당하지 않는다.
제품에 원격 확인 기능을 넣는 회사는 그 기능이 보여 준 신호를
언제, 누가 처리할지까지 정해야 한다.
신호를 받고도 처리하지 않은 기록은 신호가 없던 때보다 불리하다.

### recurring revenue의 뒷면에 있는 위험의 이동

recurring revenue라는 말은 안정적으로 들린다.
그러나 누가 위험을 지는지를 보면 방향이 반대이다.
칩을 팔 때는 데이터센터 회사가 돈을 마련하고 수요가 줄면 그 회사가 손해를 본다.
rocqua는 임대에서는 매출이 뒤로 미뤄지고
수요 감소의 충격이 Nvidia에 직접 온다고 설명했다.[^rocqua]

그래서 임대의 확대는 자신감의 표시일 수도, 고객의 자금이 마른 신호일 수도 있다.
둘을 가르는 것은 매출 총액이 아니다.
Nvidia가 장부에 남긴 장비의 규모, 그 장비의 상각 기간,
빌린 고객이 계약을 갱신하는 비율을 봐야 한다.
소프트웨어 구독과 달리 칩은 고객이 떠나도 원가가 사라지지 않는다.

### 공개 모델이 하는 수요 분산

renelaertes는 이 계획을 보완재의 값을 낮추는 전략으로 읽었다.
큰 연구소들이 자체 칩으로 옮겨 가는 동안, 좋은 바탕 모델을 싸게 풀면 계산 수요가
몇 개의 거대 고객 대신 수천 곳으로 흩어진다는 것이다.[^renelaertes]
이렇게 보면 Nvidia에게 모델은 상품이라기보다 고객 구성을 바꾸는 수단이다.
자체 칩을 설계할 수 있는 회사는 몇 곳뿐이고, Walmart나 Ford는 그럴 이유가 없다.

여기서 공개의 지속성을 가늠할 기준이 나온다.
수요를 흩어 놓는 일이 Nvidia의 이익과 맞는 동안에는 모델도 계속 공개될 것이다.
임대 사업이 커져 Nvidia가 직접 계산 능력을 파는 쪽이 되면 계산이 달라진다.
그때는 모델이 자사 서비스로 손님을 데려오는 상품이 될 수 있다.
이 모델을 바탕으로 제품을 만드는 회사라면 약속보다 조건을 확인하는 편이 낫다.
가중치를 내려받아 둘 수 있는지, 라이선스가 이후 버전에도 같은지,
다른 회사의 칩에서도 제 성능이 나오는지가 그 조건이다.

### 공급자가 경쟁자가 될 때 먼저 바뀌는 것

공급자가 고객의 시장에 들어올 때의 선례는 엇갈린다.
roryirvine은 자체 워크스테이션을 만들기로 한 MIPS를 들었다.
고객 대부분이 서둘러 다른 설계로 옮겼다는 것이다.[^roryirvine]
cherryteastain은 반대 사례로 IBM을 들었다.
PC의 운영체제와 프로세서를 남에게
맡겼다가 결국 시장에서 밀려났다.[^cherryteastain]

두 사례를 가른 것은 고객이 떠날 수 있었는지이다.
지금 큰 연구소는 떠날 준비를 하고 있지만 당장은 물량이 모자란다.
이런 시기에는 관계가 끊기기 전에 정보의 흐름부터 달라진다.
고객은 다음 모델의 구조나 필요한 메모리 대역폭을 공급자에게 덜 알려 주게 된다.
여러 연구소의 요구를 함께 듣고 다음 칩에 반영할 수 있는
위치가 Nvidia의 강점이었다면, 모델 사업의 대가는
잃어버린 주문보다 이 정보에서 먼저 나타날 수 있다.

---

[^vw-rent]: Vector Wire, [Nvidia Corp. plans to retain ownership of overseas AI systems to track end users](https://vectorwire.ai/article/nvidia-corp-plans-to-retain-ownership-of-overseas-ai-systems-to-track-end-users-a08ec3), 2026-12-10

[^verge]: The Verge, [Nvidia scandal propels Congress to crack down on chip exports](https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia), 2026-12-21

[^no-priors]: No Priors, [A Conversation with Jensen Huang: Rebuilding Trust Through Action](https://www.youtube.com/watch?v=RW2ExRs1U3o), 2026-12-22

[^next_xibalba]: <https://news.ycombinator.com/item?id=51038093>

[^keeda]: <https://news.ycombinator.com/item?id=51040616>

[^azan_]: <https://news.ycombinator.com/item?id=51036893>

[^Seattle3503]: <https://news.ycombinator.com/item?id=51041375>

[^isignal]: <https://news.ycombinator.com/item?id=51039221>

[^ologan]: <https://news.ycombinator.com/item?id=51038289>

[^antonvs]: <https://news.ycombinator.com/item?id=51041662>

[^dabedee]: <https://news.ycombinator.com/item?id=51040617>

[^A_D_E_P_T]: <https://news.ycombinator.com/item?id=51036315>

[^lousken]: <https://news.ycombinator.com/item?id=51036340>

[^offbeatport]: <https://news.ycombinator.com/item?id=51037510>

[^Traster]: <https://news.ycombinator.com/item?id=51036593>

[^londons_explore]: <https://news.ycombinator.com/item?id=51039282>

[^rocqua]: <https://news.ycombinator.com/item?id=51039141>

[^renelaertes]: <https://news.ycombinator.com/item?id=51036306>

[^roryirvine]: <https://news.ycombinator.com/item?id=51036396>

[^cherryteastain]: <https://news.ycombinator.com/item?id=51036848>
