# Hetzner Inference API

<https://www.hetzner.com/ai/inference-api/>

HN 토론: <https://news.ycombinator.com/item?id=50712416> (411점, 140개 댓글)

GN 토론: <https://news.hada.io/topic?id=38189>

## 소개

Hetzner가 2026년 11월에 정식으로 낸 AI 추론 API다.
Hetzner는 이 서비스를 오픈 웨이트 모델을 투명한 가격으로 쓰고 데이터 보관이 없는
OpenAI 호환 추론이라고 소개한다.
무료 프로토타입으로 시작한 실험이 제품이 되었고, 고객의 요청이 많았다고 한다.
구독료 없이 쓴 만큼만 내며, 모델은 Hetzner의 자체 데이터센터에서 돌아간다.

### 모델과 가격

가격은 유로 기준이고 부가세 별도다.
입력은 프롬프트와 첨부와 대화 기록을 모두 세며, 반복되는 프롬프트의 입력에는
훨씬 낮은 캐시 요금을 매긴다.

| 모델          | 용도             | 매개변수 | 문맥 창   | 입력(100만 토큰) | 캐시 입력 | 출력(100만 토큰) |
| ------------- | ---------------- | -------- | --------- | ---------------- | --------- | ---------------- |
| GLM 5.3 Flash | 채팅, 코드, 비전 | 320B     | 1,048,576 | €0.10            | €0.025    | €0.40            |
| GLM 5.3       | 채팅, 코드       | 753B     | 1,048,576 | €0.63            | €0.158    | €2.52            |
| Kolibri 1     | 채팅, 코드       | 78B      | 262,144   | €0.07            | €0.018    | €0.28            |
| BGE M3        | 임베딩           | 0.57B    | 8,192     | €0.01            | 없음      | 무료             |

GLM 계열은 zai-org, Kolibri 1은 Aleph-Alpha, BGE M3은 BAAI가 개발했다.
Hetzner의 안내로는 복잡한 코딩과 에이전트 작업에는 GLM 5.3, 빠른 답에는 GLM 5.3
Flash를 쓰고, GLM 5.3 Flash가 이미지를 처리하는 유일한 모델이다.
Kolibri 1은 독일어와 영어를 다루며 채팅과 RAG에 맞고, 임베딩에는 BGE M3을 쓰라고
한다.

### API와 한도

API는 `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`와 Anthropic
형식의 `/v1/messages`를 제공한다.
`/v1/completions`와 `/v1/batches` 같은 일부 엔드포인트는 없다.
기존 앱은 기준 URL(`https://inference.hetzner.com/v1`)과 토큰만 바꾸면 되고,
OpenAI SDK와 OpenCode, Open WebUI, n8n으로 쓰는 튜토리얼이 있다.
무료 체험은 없다.
추론 토큰마다 지출 상한이 있고 기본값은 10유로(부가세 별도)이며, 상한에 닿으면
HTTP 429로 거부한다.
토큰당 모델별 분당 100요청이 기본 한도이고 콘솔에서 올릴 수 있다.

### 데이터 처리

Hetzner는 프롬프트와 응답을 저장하지 않고 학습에도 쓰지 않는다는 데이터
무보관(zero retention) 정책을 밝힌다.
이 정책은 모든 고객에게 적용되며 따로 설정할 것이 없다고 한다.
프롬프트 캐싱을 위해서는 프롬프트 일부를 RAM에 잠시 두었다가 서버가 자동으로
지운다.
모델은 EU 안의 자체 데이터센터에서 돌고 GDPR을 따르며 ISO 27001 인증을 받았고,
재생 가능 전력과 무수 냉각(waterless cooling)을 쓴다고 한다.

## 분석

### 경쟁 대상은 가격이 아니라 신뢰와 관할이다

HN의 michaelanckaert는 이것이 신뢰할 만한 EU 전용 추론 파트너를 원하는 유럽
기업에 좋은 소식이라고 하면서, OpenRouter에서 쓰던 일부 공급자의 평판이 깨끗하지
않아 이쪽이 쉬운 선택이라고 썼다.[^michaelanckaert]
pietz는 Hetzner가 가격 전쟁에 뛰어들 필요가 없다고 했다.
EU 호스팅 모델이 필요한 회사들은 믿을 수 있는 브랜드에 50%를 더 내는 것이 쉽고,
미국 대기업의 위험이 5분 전에 생긴 유럽 스타트업의 위험보다 작다는
것이다.[^pietz]
traceroute66은 EU 안의 AWS도 모회사가 미국 기업이라 CLOUD Act와 PATRIOT Act의
적용을 받는다고 보았다.[^traceroute66]
이 서비스의 호소점은 모델 성능이 아니라 데이터가 EU 업체의 EU 인프라에 남는다는
점이다.

### 유럽에는 이미 많은 공급자가 있다

traceroute66은 Privatemode(기밀 컴퓨팅 기반 추론), Infomaniak, Exoscale을 들어
Hetzner만이 아니라고 했다.[^traceroute66-eu]
Tepix는 Cortecs, Eden AI, GreenPT, IONOS, Mistral, OVHCloud, Scaleway, Stackit
등 스무 곳 가까운 유럽 업체를 나열했다.[^tepix]
phillc73은 Kolibri 1이 흥미롭지만 가격이 싸지 않고 DeepSeek 계열 모델이 선택지에
없으며, 슬로베니아의 Entrim이 더 싸다고 비교했다.[^phillc73]
Hetzner의 모델 목록은 네 개이고, 모델을 더 늘려 주기를 바라는 목소리(DeepSeek,
Kimi)도 있었다.

### 인프라 회사가 모델 호스팅으로 올라온다

nylonstrung은 모델 추론보다 전용 서버 없이 쓰는 일반 GPU 서비스를
원했다.[^nylonstrung]
Mashimo는 Hetzner의 GPU 서버 상품 페이지가 시간당 가격을 보여 준다고
답했다.[^mashimo]
Hetzner가 전용 서버와 클라우드와 GPU 서버에 이어 모델 API를 같은 청구서에 더한
구조다.
ddtaylor는 이미 Hetzner를 쓰고 있어 같은 청구와 단순한 인터페이스, 캐싱 설명이
마음에 든다고 했다.[^ddtaylor]

## 비평

### 가격이 싸다는 인식에 이견이 있다

gdcbe는 Hetzner의 시뮬레이션을 돌려 보면 전혀 싸게 느껴지지 않고, 프런티어
연구소와 비교해야 싸 보이는 것이라 작은 모델을 자체 운영하고 추론 없이 가는 쪽이
낫다고 했다.[^gdcbe]
phillc73도 같은 맥락에서 더 싼 유럽 업체를 제시했다.
Hetzner의 페이지는 가격을 투명하다고 하지 다른 업체와 비교하지 않는다.
모델 선택이 적어서 비교 대상이 되는 모델이 겹치는 곳에서만 가격 판단이 가능하다.

### 모델 제공 기간이 정해져 있지 않다

rmoriz는 이 서비스에서 가장 큰 의문이 모델이 얼마나 오래 제공되느냐라고
했다.[^rmoriz]
업무 흐름에 모델을 깊이 엮은 경우 모델이 종료되면 흐름이 깨지고, 특히 임베딩은
모델이 바뀌면 이미 만든 색인을 다시 만들어야 해서 타격이 크다는 것이다.
페이지는 각 모델에 기준일(As of 11-2026)만 적고 공급 종료 방침이나 사전 공지
기간을 밝히지 않는다.

### 플랫폼의 신뢰성 경험이 갈린다

nik_s는 오래 고객이었다가 S3 서비스의 길고 큰 장애와 느린 지원 때문에 이전을
결정했다고 썼다.[^nik_s]
ksajadi는 자체 운영하는 Kubernetes 클러스터에서 노드가 필수 점검으로 내려가는
통지가 계속 와서, 탄력적으로 만들려면 대형 업체의 관리형과 비슷한 비용이 든다고
했다.[^ksajadi]
다만 nik_s는 추론 API는 이전 비용이 낮아 괜찮을 수 있다고도 덧붙였다.
OpenAI 호환 API라는 점이 이 신뢰 문제를 줄이는 방향으로 작동한다.

### 속도 한도와 가용성의 수치가 없다

기본 한도는 모델별 분당 100요청이라고 하지만, 지연이나 가용성 목표(SLA)는
페이지에 없다.
jampekka는 OpenRouter가 내부 요청 묶음 탓인지 속도 한도에 계속 걸리고, 공시된
성공률 99%와 달리 요청의 절반 넘게 실패한 적이 있다고 썼는데, 이 서비스가 그런
문제를 피하는지는 자료로 알 수 없다.[^jampekka]

## 인사이트

### 데이터 위치가 모델 선택보다 먼저 정해진다

EU 기업의 선택 기준이 성능과 가격에 앞서 관할과 데이터 위치라면, 모델이 네
개뿐이어도 이 서비스는 시장이 있다.
이 경우 경쟁은 모델의 최신성이 아니라 공급 지속성과 규제 충족 증명에서 벌어진다.
이는 글에 없는 해석이다.

### OpenAI 호환 API는 이전 비용을 낮추는 대신 차별점을 줄인다

기준 URL과 토큰만 바꾸면 되므로 공급자를 바꾸기 쉽고, 한 곳의 모델 종료나 장애에
대한 걱정도 낮아진다.
같은 이유로 Hetzner가 다른 공급자와 구분되는 점은 호환 계층이 아니라 위치와
브랜드와 가격이다.
rmoriz가 지적한 임베딩 종료는 이 호환성이 덮지 못하는 부분으로, 임베딩 모델을
바꾸면 색인을 다시 만들어야 하므로 이전 비용이 여기서만 크다.
이는 글에 없는 해석이다.

### 주권을 내세운 서비스일수록 결제 수단의 제약이 드러난다

ada-h00k는 Hetzner가 익명 결제 수단을 받지 않는 점이 아쉽다고 했고, razemio는
독일 회사에서는 Monero나 Zcash를 받는 것이 이미 어렵고 곧 불법이 될 것이라고
답했다.[^ada-h00k][^razemio]
EU 관할 아래의 서비스가 데이터 주권을 주는 만큼 이용자의 익명성은 줄어드는
교환이다.
이는 해석이다.

---

[^michaelanckaert]: <https://news.ycombinator.com/item?id=50712439>

[^pietz]: <https://news.ycombinator.com/item?id=50712843>

[^traceroute66]: <https://news.ycombinator.com/item?id=50713392>

[^traceroute66-eu]: <https://news.ycombinator.com/item?id=50713095>

[^tepix]: <https://news.ycombinator.com/item?id=50713245>

[^phillc73]: <https://news.ycombinator.com/item?id=50712720>

[^nylonstrung]: <https://news.ycombinator.com/item?id=50712650>

[^mashimo]: <https://news.ycombinator.com/item?id=50712800>

[^ddtaylor]: <https://news.ycombinator.com/item?id=50713244>

[^gdcbe]: <https://news.ycombinator.com/item?id=50715270>

[^rmoriz]: <https://news.ycombinator.com/item?id=50713576>

[^nik_s]: <https://news.ycombinator.com/item?id=50713259>

[^ksajadi]: <https://news.ycombinator.com/item?id=50716103>

[^jampekka]: <https://news.ycombinator.com/item?id=50712805>

[^ada-h00k]: <https://news.ycombinator.com/item?id=50713485>

[^razemio]: <https://news.ycombinator.com/item?id=50713528>
