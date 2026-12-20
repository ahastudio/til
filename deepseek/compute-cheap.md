# Compute Cheap의 무검열 DeepSeek V4.1 Flash

<https://compute.cheap/models/deepseek-v4-1-flash>

HN 토론: <https://news.ycombinator.com/item?id=50972876> (454점, 209개 댓글)

GN 토론: <https://news.hada.io/topic?id=39341>

## 소개

Compute Cheap이 DeepSeek V4.1 Flash의
무검열(uncensored) 버전을 API로 파는 상품 페이지다.
페이지는 모델을 Uncensored (abliterated)라고 부른다.
abliterated는 거부 동작을 가중치 편집으로 제거한 모델을 가리킨다.
기반 모델은 DeepSeek이고 최신 1214 릴리스이며,
컨텍스트는 100만 토큰이고 입력은 텍스트만 받는다.
상태 표시는 Live다.
HN에는 “초당 812토큰”이라는 속도를 제목에 붙여 올라왔다.

### 가격

가격은 100만 토큰당 달러다.

| 항목        | 가격    |
| ----------- | ------- |
| 입력        | $0.0938 |
| 캐시된 입력 | $0.003  |
| 출력        | $0.375  |
| 실질 비용   | $0.0094 |

실질 비용(real cost)은 이 모델의 전형적인 트래픽 구성으로 섞어 계산한 추정치다.
페이지는 입력의 95.2%가 캐시라고 가정한다.
캐시된 입력은 입력 가격의 3.2%다.

### 업체의 비교표

페이지는 다른 abliterated 제공업체와 가격을 비교한 표를 싣는다.
2026년 12월 14일의 공개 가격이고, 실질 비용이
Compute Cheap보다 높은 업체를 가까운 순으로 골랐다고 밝힌다.

| 순위 | 업체          | 모델 | 실질 비용 | 입력     | 캐시      | 출력    |
| ---- | ------------- | ---- | --------- | -------- | --------- | ------- |
| 1    | Compute Cheap | 1214 | $0.0094   | $0.0938  | $0.003    | $0.375  |
| 2    | Abliterator   | 1214 | $0.026    | $0.12    | $0.019    | $0.45   |
| 3    | Boundless     | 1017 | $0.028    | $0.24    | $0.012    | $0.96   |
| 4    | Nodecode      | 1214 | $0.033    | $0.34485 | $0.009405 | $1.3794 |
| 5    | UncensuredAI  | 1214 | $0.042    | $0.20    | $0.03     | $0.76   |
| 6    | Silk Compute  | 1214 | $0.047    | $0.24    | $0.032    | $0.90   |

Boundless는 이전 모델(1017)이고 Nodecode는 Dagon을 거친다고 표기되어 있다.

## 분석

### 경쟁 지표는 캐시 적중률에 기댄다

실질 비용은 단가 하나가 아니라 가정한 트래픽 구성의 함수다.
캐시된 입력이 95.2%라는 가정은 에이전트처럼 같은 접두어를 반복해 보내는 사용에
맞는 값이고, 대화가 짧거나 캐시를 쓰지 못하는 사용에서는 순위가 달라질 수 있다.
표의 업체 5곳은 캐시 가격도 서로 달라서 같은 가정에 놓이면 격차가 달라진다.
Compute Cheap은 입력 단가, 캐시 단가, 출력 단가 모두 표에서 가장 낮다.

### 싼 이유를 묻는 질문이 먼저 나왔다

HN에서는 이 가격이 어떻게 가능한지를 묻는 댓글이 나왔다.
한 댓글은 중단될 수 있는 스팟 인스턴스를 쓰고
quantization 같은 추론 최적화로 용량을 늘리면 일부 요청이
취소돼도 값이 더 싸면 사용자가 떠나지 않는다고 설명했다.[^0xbadcafebee-spot]
다른 댓글은 사용자 대금 외의 수익원이 있을 것이라고 했다.[^benjaminl]
또 다른 댓글은 초당 800토큰을 대규모로 내려면 비싼 GPU가 필요하다며
사용자가 상품이 되는 구조처럼 느껴진다고 의심했다.[^roseway4]
이 가운데 어느 것도 페이지의 내용으로 확인되지는 않는다.

### gateway이고 추론은 파트너가 한다

한 댓글은 이 회사가 직접 추론을 하지 않고 gateway에서의
데이터 무보관만 약속하며 실제 요청은 하위 처리 파트너가 서빙하는데,
그 파트너가 어떻게 하는지는 보장하지 않는다고 전했다.[^reissbaker]
다른 댓글은 페이지의 “gateway는 프롬프트와 응답을 저장하지 않는다”는
문구가 다른 단계에서는 저장할 여지를 남긴다고 읽었다.[^nmstoker]
약관과 개인정보 처리방침이 보이지 않는다는 지적은 푸터가
아니라 compliance 아래에 있다는 답으로 정리되었다.[^aavaa]

## 비평

### 비교표가 업체에 유리한 방식으로 구성되었다

표는 Compute Cheap보다 실질 비용이 높은 업체만 골랐다고 밝힌다.
이 구성은 순위 1위를 보장한다.
더 싼 제공업체가 있어도 표에 나올 수 없다.
HN에서는 OpenRouter에 더 싼 업체가 있지만 자주 오르내린다는 반박이
나왔고,[^impure] 고정 요금 구독이 총 토큰 기준으로 더 싸다는 반박도 있었다.
이에 대해 구독의 환산 단가는 입력 0.15달러, 출력 0.6달러 수준이라 가장 싸지는
않다는 재반박이 있다.[^walrus01][^0xbadcafebee-price]
“가장 싸다”는 업체 자신이 고른 비교 대상 안에서만 성립한다.

### 신뢰를 세우는 정보가 부족하다

가장 큰 의심은 누가 운영하는지 알 수 없다는 점이다.
웹사이트에 정보가 없고 안전한지 묻는 댓글,[^g42gregory]
무검열 모델을 홍보하는 글이 신규 계정에서 올라왔고 암호화폐 결제를
받는다는 점을 지적한 댓글,[^humans] 수사기관의 honeypot처럼 보인다는
댓글,[^george-max] 싼 값은 유출된 계정 풀로 라우팅한 결과일 수 있고
공급자가 프롬프트의 인증 정보를 찾을 수 있다는 경고가 이어졌다.[^samuelknight]
한 댓글은 이 글이 광고이고 제로 카르마 신규 계정이 올렸다며
신고했다고 했다.[^echelon]
최소 충전액이 25달러라는 점이 가볍게 시험하기 어렵게 한다는 불만도 있었다.[^npn]
운영자 정보가 없다는 것은 페이지 자체의 공백이다.

### 무검열 버전의 품질 비용이 가격 비교에 빠졌다

가격 비교표에는 abliteration이 모델 품질에 주는 영향이 없다.
한 댓글은 abliteration이 관련 없는 요청에서도 환각을 늘린다는
증거가 있으니 가능하면 일반 4.1 Flash를 쓰라고 했고,[^sincerely]
다른 댓글은 얼마나 떨어지는지는 알려져 있지 않다고 답했다.[^nullbio]
반대편에는 정렬이 품질을 크게 낮춘다는 증거도 있다는 댓글이 있다.[^aboardrat4]
싼 값이 의미가 있으려면 같은 작업을 같은 수준으로 해낸다는
전제가 필요한데, 그 전제는 벤치마크로 보여 주지 않는다.

## 인사이트

### 거부가 만든 시장이 신뢰 문제를 같이 데려온다

HN 댓글 가운데 이 상품의 수요를 보여 주는 것은 거부 경험이다.
일반 DeepSeek가 거부하던 요청을 이 버전은 같은 세션에서 처리했다는
후기가 있고,[^yasoob] 공식 DeepSeek는 평범한 API 구현 작업을 거부했는데
OpenRouter의 다른 업체에서는 문제가 없었다는 후기가 이어졌다.[^rodmine]
같은 날 올라온
[Claude의 생물학 분야 거부 사례](../claude/opus-5-5-biology-safeguards.md)와
합치면 거부가 늘수록 거부를 없앤 서비스의 수요가 생기는 구조가 보인다.
그런데 그 수요를 채우는 곳이 정체를 알 수 없는 업체라서,
사용자는 거부를 피하는 대가로 프롬프트와 키를 모르는 곳에 맡긴다.

### 프롬프트가 지나가는 길의 길이가 위험을 정한다

한 댓글은 가격이 믿기 어렵게 싼 곳은 도용된 계정으로 라우팅되고
악성 결과를 끼워 넣을 수 있다고 경고했다.
단 한 번의 도구 호출만 있어도 악성 스크립트가 실행된다는 것이다.[^redox99]
이 위험은 에이전트가 결과를 실행하는 구조에서 커진다.
이를 두고는 가상 머신에서 돌리라는 조언,[^rawsyn] 이런 제공업체는 쓰지 말고
이미 자리 잡은 회사나 로컬을 택하라는 조언이 나왔다.[^trvz]
위험은 모델이 아니라 모델과 사용자 사이의 경로에서 생기므로,
저렴한 API를 고를 때는 모델 순위보다 누가 요청을 받는지가 먼저다.

### 로컬 실행이 선택지이지만 장벽이 높다

한 댓글은 256GB 메모리가 있다면 자신이 quantization한 1214 모델이 거의
최적이라고 소개하며 클라우드보다 돈을 아끼지는 못해도
통제와 프라이버시를 얻는다고 했다.[^cat-plus-plus]
16GB VRAM에서는 어떻게 하느냐는 질문이 이어진 것이 현실이다.[^dlcarrier]
메모리 가격을 감안하면 로컬은 개인에게 아직 멀고,
신뢰 비용을 감수하든 하드웨어 비용을 감수하든 사용자는 하나를 고른다.
이 상품은 그 사이의 가격대에 있다.

---

[^0xbadcafebee-spot]: <https://news.ycombinator.com/item?id=50974149>

[^benjaminl]: <https://news.ycombinator.com/item?id=50974263>

[^roseway4]: <https://news.ycombinator.com/item?id=50973197>

[^reissbaker]: <https://news.ycombinator.com/item?id=50974530>

[^nmstoker]: <https://news.ycombinator.com/item?id=50973909>

[^aavaa]: <https://news.ycombinator.com/item?id=50973229>

[^impure]: <https://news.ycombinator.com/item?id=50974019>

[^walrus01]: <https://news.ycombinator.com/item?id=50973985>

[^0xbadcafebee-price]: <https://news.ycombinator.com/item?id=50974251>

[^g42gregory]: <https://news.ycombinator.com/item?id=50973718>

[^humans]: <https://news.ycombinator.com/item?id=50973660>

[^george-max]: <https://news.ycombinator.com/item?id=50974027>

[^samuelknight]: <https://news.ycombinator.com/item?id=50975446>

[^echelon]: <https://news.ycombinator.com/item?id=50975467>

[^npn]: <https://news.ycombinator.com/item?id=50973589>

[^sincerely]: <https://news.ycombinator.com/item?id=50973464>

[^nullbio]: <https://news.ycombinator.com/item?id=50973637>

[^aboardrat4]: <https://news.ycombinator.com/item?id=50973982>

[^yasoob]: <https://news.ycombinator.com/item?id=50973474>

[^rodmine]: <https://news.ycombinator.com/item?id=50975567>

[^redox99]: <https://news.ycombinator.com/item?id=50975488>

[^rawsyn]: <https://news.ycombinator.com/item?id=50973804>

[^trvz]: <https://news.ycombinator.com/item?id=50975373>

[^cat-plus-plus]: <https://news.ycombinator.com/item?id=50973200>

[^dlcarrier]: <https://news.ycombinator.com/item?id=50973762>
