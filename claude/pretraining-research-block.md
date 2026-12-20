# Anthropic의 pretraining 연구 차단 논란

트윗: [Mark Kretschmann의 Anthropic 비판 글](https://twitter.com/mark_k/status/2134189805395120497)

HN 토론: <https://news.ycombinator.com/item?id=50965083> (2529점, 847개 댓글)

GN 토론: <https://news.hada.io/topic?id=39310>

## 요약

Mark Kretschmann이 2026년 12월 19일에 올린 긴 트윗이다.
Anthropic의 Sam McCandlish가 같은 날 공개한 AI 연구용
안전장치 확대 발표에 답하는 글이고, 조회수는 100만을 넘겼다.
발표에 따르면 다음 Opus 모델부터 LLM pretraining 연구를 막고,
막힌 작업은 앱에서 이전 Claude 모델로 자동으로 넘어간다.

글쓴이의 주장은 네 가지다.
첫째, 2017년 Transformer를 만든 Google 연구자들이 공개 발표를
꺼리지 않았기에 지금의 Anthropic이 있다.
Anthropic은 수십 년간 공개된 AI 연구 위에 회사를 세워 놓고, 프런티어에 오르자
공개 모델의 능력을 일부러 줄여 남이 같은 돌파구를 찾지 못하게 한다는 것이다.

둘째, 발표문에 “Our internal research models
do not have these limits.”라는 문장이 있다.
글쓴이는 재귀적 자기 개선(RSI)이 인류에 대한 실존적 위협이라면서
Anthropic 내부에서 일어나는 것은 괜찮다는 말이냐고 묻는다.

셋째, 막는 대상이 적은 compute로 강력한 모델을 학습시키는 알고리즘의 발견이다.
글쓴이는 이것이 AI 개발을 민주화하고 독립 연구자와 오픈 소스 프로젝트가
대기업과 경쟁하게 하는 바로 그 돌파구라고 본다.
넷째, Anthropic이 정부에 학습 실행과 모델 출시를 막을 권한을 달라고
로비한다고 쓰며, 누가 인류의 지식을 진전시킬지 정할 자격이
자신들에게 있다고 믿는 태도를 오만이라고 비판한다.
글은 Anthropic이 과학적 자유와 기술 진보에
대한 가장 큰 위협 가운데 하나가 되고 있다는 문장으로 끝난다.

### 발표 내용을 전하는 댓글

HN 댓글이 발표문의 일부를 인용한다.
차단 범위는 LLM pretraining 데이터, 토크나이저, 모델 아키텍처,
옵티마이저, 스케일링이며, 모든 모델 크기에 적용된다고 한다.[^donald]
또 다른 인용에서 발표문은 강력한 칩은 몇 안 되는 공장에서만 만들어 퍼짐을
통제하기 쉽지만, compute multiplier는 아이디어라서 값싼 실험으로 찾을 수 있고
논문, 유출, 공유된 코드, 연구자의 이직으로 퍼지며
한 번 퍼지면 되돌릴 수 없다고 설명한다.[^jbirnick-quote]

## 분석

### pretraining만이 아니라 연구 영역 전체를 막는다

글쓴이는 pretraining을 막는다고 요약하지만 발표의 범위는 더 넓다.
데이터, 토크나이저, 아키텍처, 옵티마이저,
스케일링을 모든 크기에서 막는다면 작은 장난감 실험도 걸린다.[^donald]
pretraining은 수백만 달러가 든다는 이유로 영향이 작다고 보는 댓글이 있다.
그러나 그 돈이 있어도 프런티어급 AI를 살 수는 없다는 반박이 이어졌다.
돈이 있다고 다른 어시스턴트로 갈아탈 수 있는 것도
아니라는 뜻이다.[^wcoenen][^jbirnick-reply]
같은 반박은 인간이 LLM보다 훨씬 적은 데이터로 배우므로, 적은 데이터로
학습하는 방법을 찾는 연구도 이 범위에 들어간다고 짚는다.[^jbirnick-reply]

### 발표문의 논리는 아이디어의 확산을 위험으로 본다

발표문이 칩과 compute multiplier를 대비하는 방식이 논쟁의 핵심이다.
칩은 통제할 수 있지만 아이디어는 퍼지면 회수할 수 없다는 논리는 수출 통제가
통하는 영역과 통하지 않는 영역을 가르는 설명으로는 일관된다.
반면 이를 과학계의 공개 관행을 거스르는 선언으로 읽는 반응도 있다.
Anthropic이 어떤 아이디어에 누가 접근할지를
직접 정하려 한다는 것이다.[^jbirnick-quote][^pandoro]

### 내부 모델에는 제한이 없다는 한 문장

글쓴이가 가장 날카롭게 짚는 곳은 내부 연구 모델에는 이 제한이 없다는 문장이다.
이 문장은 공개 정책과 내부 능력의 비대칭을 그대로 드러낸다.
한 댓글은 이것이 RSI가 이미 실현된 돌파구라는
신호를 주려는 자세일 수 있다고 읽는다.
전제가 거짓이어도 Anthropic이 잃는 것은 적고,
안전을 앞세우는 태도는 대단한 기술이 있다는 인상을 강화한다는 것이다.[^bbounty]

## 비평

### 사기업이 자기 제품의 범위를 정하는 일을 위협이라 부를 수 있는가

글의 제목에 해당하는 문장은 “위협”이라는 강한 말을 쓰지만
Anthropic이 하는 일은 자사 제품이 하지 않을 일을 정하는 것이다.
HN에서 가장 많은 답을 받은 반박이 이 점이다.
회사가 자원 하나의 접근을 거부하는 것이 어떻게 위협이냐는
질문,[^nova22033] 무기급 모델이 필요하면 직접 만들면 되고
남의 모델에 대한 권리는 없다는 주장이 나왔다.[^robotresearcher]
이 반박에는 재반박이 붙었다.
제품이 인류 전체에 영향을 준다면 케이크 가게의 논리를 그대로 쓸 수 없고,
공해를 내는 회사나 핵무기를 만드는 회사에도 같은
논리를 쓰게 된다는 것이다.[^sedictious]
또 모델이 인류의 모든 글을 동의와 보상 없이 학습해 만들어졌으므로
그 혜택은 사회가 나눠야 한다는 반론도 있다.[^angusturner]
글쓴이는 이 논쟁에서 자기 입장을 법적 권리의
언어로 옮기지 않고 도덕의 언어로만 쓴다.
그래서 두 진영이 서로 다른 질문에 답하는 채로 끝난다.

### Transformer 논거는 논문 공개와 모델 공개를 섞는다

2017년 Google의 공개 논문이 Anthropic의 토대가 되었다는
논거는 설득력이 있지만 무엇이 공개되었는지를 구분하지 않는다.
Google이 공개한 것은 논문이고,
Anthropic이 막는 것은 자사 모델이 연구자에게 해 주는 일이다.
Anthropic이 자기 연구를 발표하지 않는 것과 다른 사람의
연구를 자기 모델로 돕지 않는 것은 다른 행동이다.
글은 두 행동을 하나의 닫힌 태도로 묶어서 비판한다.
막는 범위가 지나치게 넓다는 비판은 발표문의 범위에 근거해 성립하지만,
공개 관행을 저버렸다는 비판은 추가 근거가 필요하다.

### 위험의 크기에 관한 논증이 없다

글은 막는 것이 해롭다고 주장하지만 풀면 어떤 위험이 생기는지는 다루지 않는다.
이 공백은 HN에서 다른 쪽이 채웠다.
1939년의 핵물리를 비유로 들어, 안전하다면 공개하고 안전하지 않다면
연구소 내부에서도 더 강한 감독이 필요하다는 정리가 나왔다.[^theptip]
이에 대해 맨해튼 계획이 지식을 격리하려 했지만 실패했고, 오늘날 핵 개발의
병목은 지식이 아니라 전문 인력과 물질이라는 재반박이 달렸다.[^sobellian]
어느 쪽이 맞는지는 compute multiplier가 실제로 칩처럼 병목이 될 수 있는지에
달려 있고, 글쓴이와 발표문 어느 쪽도 이를 수치로 보이지 않는다.

## 인사이트

### 막는 쪽의 가격은 사용자의 모델 이동이 정한다

차단이 실제로 얼마나 아픈지는 사용자가 다른 모델로
얼마나 쉽게 옮기느냐에 달려 있다.
HN 댓글에는 로컬에서 돌리는 DeepSeek 계열 모델이나 다른 회사의 모델로 옮겼고
만족한다는 보고가 여러 개 있다.[^amekedl][^flux159]
한 댓글은 거부와 출력 제한이 이어지는 지금 오픈 모델이
이념 이전에 실용 면에서도 유리해졌다고 쓴다.[^devolving-dev]
다만 open-weight 모델의 학습 비용은 여전히 소수의
자금력 있는 주체의 호의에 기댄다는 지적도 있다.[^rhipitr]
그래서 차단의 효과는 접근을 막는 것보다 사용자를
경쟁사로 보내는 것에 먼저 나타날 수 있다.

### 같은 현상이 다른 분야에서 이미 일어나고 있다

이 논쟁은 pretraining에서 처음 생긴 것이 아니다.
HN에는 생물학과 화학 분야에서 Claude가 거부한다는 증언이 나란히 올라왔다.
말라리아 억제 화합물 분류기를 만드는 코드에서 Anthropic의 차단 분류기가
작동하고,[^rdedev] 세균 유전자 조작 연구자의 이력서
정리까지 거부당했다는 보고다.[^veninvidia]
한 댓글은 사이버 보안에서도 선두 모델이 능력을
줄이는 쪽으로 움직였다고 말한다.[^dist-epoch]
이 흐름에서 pretraining 차단은 새 범주를 하나 더하는 일이고,
그 다음에 막힐 분야를 사용자가 예상하게 만든다.

### 지식의 확산을 막으려는 논리는 인쇄술 논쟁과 닮았다

가장 많은 답글을 받은 댓글은 1501년 교황 알렉산데르 6세가
인쇄를 통제해야 한다고 한 말을 인용했다.[^pope]
유용한 책의 유통은 돕되 해로운 책이 퍼지는 것은 막아야 한다는
논리가 지금의 안전 논리와 같은 모양이라는 것이다.
이에 맞서는 댓글은 같은 지적이 소셜 미디어에서는 오히려 옳았다고 답한다.
표현의 자유와 도달의 자유는 다르다는 것이다.[^flowerlad]
이 응답은 구조를 보여 준다.
통제 논리의 옳고 그름은 통제 대상이
지식 자체인지 지식의 증폭 수단인지에 따라 달라진다.
compute multiplier가 어느 쪽에 가까운지는 아직 정해지지 않았다.

---

[^donald]: <https://news.ycombinator.com/item?id=50965989>

[^jbirnick-quote]: <https://news.ycombinator.com/item?id=50966065>

[^wcoenen]: <https://news.ycombinator.com/item?id=50965932>

[^jbirnick-reply]: <https://news.ycombinator.com/item?id=50966230>

[^pandoro]: <https://news.ycombinator.com/item?id=50966721>

[^bbounty]: <https://news.ycombinator.com/item?id=50965962>

[^nova22033]: <https://news.ycombinator.com/item?id=50966264>

[^robotresearcher]: <https://news.ycombinator.com/item?id=50968963>

[^sedictious]: <https://news.ycombinator.com/item?id=50969750>

[^angusturner]: <https://news.ycombinator.com/item?id=50966422>

[^theptip]: <https://news.ycombinator.com/item?id=50968051>

[^sobellian]: <https://news.ycombinator.com/item?id=50968683>

[^amekedl]: <https://news.ycombinator.com/item?id=50966066>

[^flux159]: <https://news.ycombinator.com/item?id=50969433>

[^devolving-dev]: <https://news.ycombinator.com/item?id=50966020>

[^rhipitr]: <https://news.ycombinator.com/item?id=50966747>

[^rdedev]: <https://news.ycombinator.com/item?id=50966480>

[^veninvidia]: <https://news.ycombinator.com/item?id=50969554>

[^dist-epoch]: <https://news.ycombinator.com/item?id=50966375>

[^pope]: <https://news.ycombinator.com/item?id=50967470>

[^flowerlad]: <https://news.ycombinator.com/item?id=50967737>
