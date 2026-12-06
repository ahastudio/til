# post-quantum cryptography 전환 공동 성명

원문: [Joint statement on transition to post-quantum cryptography | OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/)

HN 토론: <https://news.ycombinator.com/item?id=50740554> (462점, 428개 댓글)

## 요약

2026년 12월 2일 OpenAI가 Amazon, Anthropic, Apple, Cloudflare, Google,
Microsoft, OpenAI, Oracle 여덟 회사의 이름으로 공동 성명을 게시했다.
본문은 문단 하나다.
미국 정부가 낸 지침이 조직에 NIST(National Institute of Standards and
Technology)의 post-quantum cryptography(PQC) 표준 알고리즘으로 옮기고
이전을 최대한 앞당기라고 촉구하는 데 강하게 찬성한다는 것이 첫 문장이다.
둘째 문장은 인터넷 전반에서 조직과 정부가 이 전환을
실행하도록 돕는 일을 하고 있다고 말한다.

성명은 어떤 알고리즘이 위협받는지, 무엇이 발견되었는지,
언제까지 옮겨야 하는지를 적지 않는다.
OpenAI 페이지의 문장에서 “guidance issued”는 링크이며,
이 링크는 CISA가 같은 날 게시한 공동 성명으로 이어진다.
그 문서는 국가사이버국장실, NSA, CISA 세 기관의 이름으로 나왔다.[^cisa]
미국 AI 기업들이 암호 시스템에 영향을 주는 일부 수학 문제를 풀었다고
쓰고, 최근의 진전이 그 암호에 즉각적이고
광범위한 위협을 주지는 않는다는 것이 현재 평가라고 적는다.[^cisa]
6월의 행정명령 14412호 “Securing the Nation Against Advanced
Cryptographic Attacks”에 따라 PQC 전환을 앞당겨 왔고
더 앞당겼다는 설명도 같은 문서에 있다.[^cisa]

## 분석

### 성명의 위치

이 성명은 정부 문서에 대한 회사들의 지지 표명이다.
OpenAI 페이지는 성명 자체의 내용을 거의 담지 않고,
판단의 근거를 링크된 CISA 문서에 맡긴다.
같은 날 NSA가 낸 보도자료는 국가안보시스템 운영자에게 PQC 전환을 즉시 앞당기라는
구체적 조치 목록을 주었고, NSA PQC 즉시 전환 권고 문서가 그 내용을 다룬다.
OpenAI 성명은 그 보도자료나 이를 해석한 Filippo Valsorda의 글과 달리 수신자를
국가안보시스템 운영자가 아니라 조직 일반과 인터넷 전체로 넓힌다.
그래서 세 문서는 같은 사건을 서로 다른 독자에게 말하는 관계다.
NSA는 정부 시스템 운영자에게, CISA 공동 성명은 대중과 산업계에,
OpenAI 성명은 기업 쪽 입장 표명으로 읽힌다.

### 여덟 회사의 구성

서명 회사는 클라우드(Amazon, Google, Microsoft, Oracle), 기기와 운영체제(Apple),
네트워크와 보안 서비스(Cloudflare), AI 개발사(Anthropic, OpenAI)로 나뉜다.
PQC 전환은 TLS 같은 프로토콜, 브라우저와 운영체제,
클라우드 키 관리에서 이루어지므로 이 구성은 전환의 실행 주체를 거의 포괄한다.
AI 개발사 두 곳이 함께 서명했다는 점은 CISA 문서가
AI의 수학적 진전을 위협의 배경으로 든 것과 맞물린다.
성명이 이 회사들의 전환 일정을 어떻게 조율했는지는 문서가 말하지 않는다.

### 표현의 수위

성명은 migration, accelerate, as soon as possible 같은 말을 쓰지만
위협의 정체와 시한을 적지 않는다.
CISA 문서는 “immediate and widespread threat”는 아니라고
말해 긴급성의 수준을 한 번 낮춘다.
두 문서를 합치면 전환을 서두르라는 방향은 분명하지만
서두르는 이유는 공개되지 않았다는 구조가 된다.

## 비평

### 근거 없는 긴급성

성명은 가속을 촉구하면서 근거를 하나도 내놓지 않는다.
어떤 알고리즘 계열이 영향을 받는지, 공격이 고전 컴퓨터로
가능한지 양자 컴퓨터가 필요한지가 빠져 있어 조직이 우선순위를 정할 정보가 없다.
HN에서 zshcoder는 국가 수준 공격자와 개인 공격자가 크게 다르고 키 교환 파괴와
인증 파괴의 영향도 다르므로 공격자 수준을 밝혀야 한다고 적었다.[^zshcoder]
같은 문서 안에서 CISA가 즉각적인 위협은 아니라고
평가한 것과 성명이 촉구하는 속도 사이의 간극은 설명되지 않는다.

### 서명자 목록의 불일치

HN의 g-b-r는 성명의 회사 목록에 SpaceX까지 있다고 적고,
Oracle과 SpaceX가 문제에 가장 우려하는 회사라기보다 행정부와
가까운 회사들의 목록처럼 보인다고 말했다.[^g-b-r]
zshcoder는 공식 성명에 SpaceX가 없는데
Cloudflare CEO의 인용 트윗 아래 목록에는 있다고 짚었다.[^zshcoder-spacex]
OpenAI 페이지의 서명자는 여덟 회사다.
HN의 dantillberg는 Anthropic이 같은 제목의 글을 올렸지만
다른 회사들은 아직 게시하지 않았다는 점을 지적했다.[^dantillberg]
공동이라는 표현이 각 회사의 개별 게시와
어떻게 대응하는지는 독자가 따로 맞춰 봐야 한다.

### 정부와 업계의 평가 차이

HN의 United857은 영국 NCSC의 같은 시기 발표가 더 차분하며
2031년이라는 시한을 준다는 점을 짚었다.[^united857]
mort96은 미국과 미국 회사들은 지금 당장 모든 것이 위급하다고
말하고 영국은 2031년까지 옮기면 된다고 말한다며,
미국 측에는 SI 기업들을 과장할 동기가 크다고 적었다.[^mort96]
이 해석은 댓글 작성자의 추측이다.
다만 같은 발견을 두고 정부마다 시한과 어조가
다르다는 점은 성명 한 장으로는 설명되지 않는다.

## 인사이트

### 방향은 분명하고 크기는 비공개인 신호

수신자가 조직 일반으로 넓어졌는데도
위협의 크기를 밝히지 않는 성명은 보안 커뮤니티에서 두 극단으로 읽혔다.
HN의 fwlr는 모든 고전 암호의 실용적 붕괴부터 기존 지침을 다시 알리는
것뿐이라는 데까지 어느 쪽으로도 읽히는 문장이라고 적었다.[^fwlr]
perching_aix는 Cloudflare CEO의 발언만 인용되지만
그가 인용 트윗한 tptacek의 말은 전환 시한이 분명히,
갑자기 바뀌었다는 뜻이지 위급 상황이라는 뜻은 아니라고 전했다.[^perching_aix]
이런 신호에서 조직이 취할 수 있는 합리적 행동은
새로운 알고리즘으로의 일정 앞당김이지 기존 암호의 폐기가 아니다.

### 전환 일정은 목록을 만드는 일에서 시작한다

성명이 구체적 행동을 주지 않으므로 실제 작업은
NSA 보도자료의 조치 목록처럼 이미 공개된 지침에 기대게 된다.
암호 의존성 목록화, 갱신이 어려운 펌웨어 서명의 우선 전환,
조달 요건에 PQC를 명시하는 일이 그것이다.
HN의 pcthrowaway와 maxweylandt는 SSH 키와 TLS 인증서, 비밀번호를 개인이 어떻게
다뤄야 하는지 물었지만 성명이 답하지 않는 영역이다.[^pcthrowaway][^maxweylandt]
공급자가 먼저 바꿔야 하는 계층과 사용자가 바꿀 수 있는
계층이 다르다는 점이 이 성명의 실질적 내용을 가른다.

### 정보 비대칭이 만드는 비용

비공개된 정보를 쥔 정부와 대형 회사가 한목소리로 서두르라고 말하면,
나머지 조직은 이유를 모른 채 따르거나 무시하는 선택을 해야 한다.
HN의 soundworlds는 동맹국 정부와 조율하지 않은 채 대중에
공포를 줄 수 있는 방식이라고 비판했다.[^soundworlds]
암호 전환은 수년 걸리는 일이라 신뢰 가능한 일정과 근거가 있어야 조직 내부에서
예산과 인력을 얻는데, 근거 없는 긴급성은 그 설득 비용을 담당자에게 넘긴다.

---

[^cisa]: CISA, [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2026-12-02

[^zshcoder]: <https://news.ycombinator.com/item?id=50742146>

[^g-b-r]: <https://news.ycombinator.com/item?id=50741712>

[^zshcoder-spacex]: <https://news.ycombinator.com/item?id=50742266>

[^dantillberg]: <https://news.ycombinator.com/item?id=50741227>

[^united857]: <https://news.ycombinator.com/item?id=50741982>

[^mort96]: <https://news.ycombinator.com/item?id=50743509>

[^fwlr]: <https://news.ycombinator.com/item?id=50741080>

[^perching_aix]: <https://news.ycombinator.com/item?id=50741277>

[^pcthrowaway]: <https://news.ycombinator.com/item?id=50742605>

[^maxweylandt]: <https://news.ycombinator.com/item?id=50742006>

[^soundworlds]: <https://news.ycombinator.com/item?id=50742168>
