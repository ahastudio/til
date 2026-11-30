# Anthropic 암호 분석 돌파구 주장

트윗: [Anthropic has made a major breakthrough in theoretical cryptanalysis](https://twitter.com/AndrewCurran_/status/2127127873802911864)

HN 토론: <https://news.ycombinator.com/item?id=50691466> (256점, 192개 댓글)

GN 토론: <https://news.hada.io/topic?id=38088>

## 요약

Andrew Curran(@AndrewCurran_)이 11월 30일에 올린 긴 트윗이다.
Anthropic이 이론적 암호 분석에서 큰 돌파구를 이뤘다는 주장으로 시작하며, 근거로
세 가지를 든다.

첫째는 11월 17일 MIT CSAIL에서 초청 전용으로 열린 Lattice Frontier Workshop이다.
1일차에 NIST의 양자 내성 암호(PQC) 표준 담당자가 참여한 책임 있는
(비)공개(Responsible (Non)Disclosure) 패널이 있었고,
2일차 정오 일정에 30분짜리 패널 Understanding the Anthropic results가 있었는데
이 줄이 이제 Discussion으로 바뀌었다고 한다.
그는 이를 보여 주는 스크린샷을 아래에 올리겠다고 썼다.

둘째는 전날 문을 연 21명 규모의 새 단체 Cryptography Incident Review
Group(CIRG)이다.
사이트에는 Forthcoming statement라는 자리 표시만 있고, 워크숍 일정에 이름이 있는
학계 주최자, 호스트, 연사 14명 모두가 이 단체의 창립 구성원이라는 것이 그의
주장이다.
Anthropic 엔지니어 Steve Weis(9월에 Claude로 896비트 RSA 시험 키를 인수분해한
연구자)가 처음 사이트를 공유한 사람 중 하나라고도 쓴다.

셋째는 워크숍 호스트 중 한 명인 Vinod Vaikuntanathan 교수가 같은 날 아침 올린
스레드다.
암호가 의존하는 어려운 수학 문제를 증명할 방법이 없어 인간이 깨는 데 실패한 것을
안전의 증거로 삼아 왔다는 대목과,
암호의 미래가 기존 가정이 AI에서 살아남기를 바라는 데만 의존할 수 없다는 대목이
인용된다.

여기서부터는 Curran 자신의 해석이다.
Claude가 격자 또는 관련 암호 분석에서 최신 수준을 옮기지만 배포된 시스템에 대한
실용적 공격으로는 아직 이어지지 않는 진전을 찾았다고 보며, OpenAI도 비슷한
결과가 있을 것이고 공동 발표일 수도 있다고 쓴다.
그는 당장 암호는 안전하다고 생각하지만 곧 있을 발표(빠르면 월요일)가 이 안전이
일시적이라는 경고가 될 것이라고 예상한다.
트윗의 마지막 문단들은 모든 것이 깨질 것이라거나 양자가 안전한 항구가 되지
못한다는 단언과 회의론자를 향한 호소로 채워져 있다.

## 분석

### 글이 제시하는 것과 추측의 경계

트윗의 사실 주장과 해석은 구분하기 쉽다.
날짜와 일정표의 변경, CIRG 구성원과 일정 명단의 겹침, Vaikuntanathan의 인용은
다른 곳에서 확인할 수 있는 종류의 주장이다.
Claude가 격자 암호 분석에서 진전을 찾았다는 것, OpenAI에도 비슷한 결과가 있다는
것, 월요일에 발표가 있다는 것은 트윗을 쓴 사람의 추정이다.
돌파구의 내용은 트윗에 없고, 주장의 중심에 있는 사건이 무엇인지는 이 글을 통해서
알 수 없다.

### CIRG와의 연결

CIRG 사이트의 첫 소개는 CIRG가 암호 분석의 진전을 검토하고 대응을 조언한다는
것뿐이다.
Curran은 이 단체의 창립 구성원과 MIT 일정의 명단이 겹친다는 점을 결정적 정황으로
쓴다.
CyberScoop은 Weis가 CIRG는 독립 단체이며 Anthropic의 그룹이 아니라고 밝혔고,
단체가 자신의 활동이 AI 논의와 이어져 있는지 밝히지 않았다고
전했다.[^cyberscoop]

### 격자 암호가 겨냥되었다는 읽기

트윗의 해석이 격자나 관련 암호를 지목하는 근거는 워크숍 이름과 주제 외에는 없다.
HN의 jeremyjh는 가장 가능성이 높은 결과가 소인수분해 복잡도와 관련되어 RSA를 위협하는 것이라고 달리 추측했다.[^jeremyjh-factoring]
QuesnayJr는 격자 기반 암호가 양자 컴퓨터에 취약하다는 추측이냐고 묻고 DJB의 글을
언급했고,[^QuesnayJr]
tptacek는 DJB 본인이 NIST PQC 격자 제출의 공저자라는 점을 들어 그 읽기를
반박했다.[^tptacek]
세 가지 추측이 서로 다른 방향을 가리킨다는 점이 이 상황의 불확실성을 보여 준다.

## 비평

### 증거 없는 확신

HN에서 가장 많이 나온 반응은 트윗의 어조에 대한 것이다.
onehair는 트윗이 증거 없이 지금 믿고 어리석게 굴지 말라고 요구하는 선정적인
글이라고 했고,[^onehair]
phendrenad2는 AI 인플루언서보다 나은 출처가 필요하다고 했다.[^phendrenad2]
SpicyLemonZest는 일곱 문단의 수사 어디에도 돌파구가 무엇인지 설명이 없고
글쓴이도 모르는 것처럼 보이는데, 요점은 독자에게 미래에 대한 불안을 주어 참여를
끌어내는 것이라고 보았다.[^SpicyLemonZest]
xpct는 요점은 요점으로 말하라고 했고,[^xpct]
InsidiousWombat은 읽은 것이 Anthropic 주식을 사라는 말뿐이라고
비꼬았다.[^InsidiousWombat]
반면 AnotherGoodName은 용을 죽였다는 대목이 문맥상 이미 풀린 난제들을 가리키며
지금도 의심하지 말라는 합리적 논지라고 옹호했다.[^AnotherGoodName]

### 더 낮은 수위의 증거

negura는 이 글의 앞부분(암호는 당장 안전하다)은 정보이고 뒷부분은 AI
히스테리라고 나눠 읽었다.[^negura]
janalsncm은 링크된 Vaikuntanathan의 글이 훨씬 덜 과장되어 있으며 요지는 Claude로
암호를 스트레스 테스트해야 한다는 것이라고 했다.[^janalsncm]
krisbolton은 X에서 사람들이 정신을 잃고 있지만 Anthropic이 7월에 낸 Claude로
암호 취약점을 찾는 글의 연장일 가능성이 높고 세상이 끝날 일은 아니라고
했다.[^krisbolton]
slacktivism123은 Scott Aaronson의 블로그에 이 주제가 있었고 이를 둘러싼 트위터
논쟁이 과장되었다고 짚었으며,[^slacktivism123]
g-b-r은 그 문장을 끝까지 읽으면 이 돌파구가 현재 배포된 어떤 암호 체계에도
임박한 위험을 주지 않는다고 되어 있다고 보탰다.[^g-b-r]

### 공개 정책을 둘러싼 논쟁

트윗은 오픈소스가 이 수준에 이르기 전에 새로운 체계를 만들어야 한다고 쓴다.
Glyptodon이 오픈소스가 이런 능력을 갖는 것이 왜 나쁜지 묻자,
stratos123은 공개 모델이 같은 취약점을 다시 찾아내면 모두가 악용하게 되어
고치기엔 늦는다는 것이 트윗의 논지라고 설명했고,[^stratos123]
croes는 암호가 깨지면 책임 있는 공개가 있을 수 없고 업그레이드 경로가 없는
소프트웨어가 많다고 반박했다.[^croes]
reasonableklout은 반사실, 곧 악용이 즉시 퍼져 은행과 항공사에 연쇄 공격이 오는
경우를 물었다.[^reasonableklout]
이는 트윗의 주장이 아니라 그 주장을 둘러싼 정책 논쟁이다.

## 인사이트

### 아직 나오지 않은 발표를 판단하는 기준

이 트윗은 발표가 있기 전에 읽을 때 구분할 점을 보여 준다.
확인 가능한 것은 일정표의 변경과 단체 구성원의 겹침이고, 돌파구의 종류와 영향은
발표에서 나올 것이다.
발표가 나오면 어떤 문제의 어떤 매개변수에서 얼마나 개선된 것인지, 배포된
체계(RSA, ML-KEM 등)에 닿는지를 먼저 봐야 한다.
vlovich123은 스레드가 말하는 문제가 고전 암호가 아니라 양자 암호 쪽이라 훨씬
약한 문제라고 읽었지만 이 해석 역시 확인된 것이 아니다.[^vlovich123]

### 접근 권한의 비대칭

le-mark는 일반 사용자가 Claude로 암호를 연구하면 사이버 등급이 내려간다고
했고,[^le-mark]
saithound는 자신들의 조직이 보안 연구용 접근을 거부당했으면서 Anthropic 연구자가
보안 문제를 알려 오기도 했다고 말했다.[^saithound]
serioussecurity는 이 일에는 소수만 필요하고 수학자들은 AI가 쓴 엉터리 증명
제보를 받고 싶지 않아 한다고 보았다.[^serioussecurity]
누가 이런 도구로 암호를 시험할 수 있는지가 이 논쟁의 일부임을 보여 준다.

### 준비는 소문과 상관이 없다

CIRG 문서에서와 같이, 발표의 진위와 별개로 쓸 수 있는 대비가 있다.
사용 중인 암호 알고리즘의 목록을 파악하고, 알고리즘을 교체할 수 있는 구조로
만들고, 가능하면 하이브리드 방식을 쓰는 것이다.
td521534f12는 우선 웹사이트가 RSA 인증서를 쓰지 말아야 한다고
했고,[^td521534f12]
InsidiousWombat은 오래된 기기를 깨뜨리지 않으려는 사이트는 시간이 걸릴 것이라고
답했다.[^InsidiousWombat-rsa]
이 권고는 이 글에서 도출한 것이며, 트윗이 한 것이 아니다.

---

[^cyberscoop]: CyberScoop, [Cryptographers form review group in the midst of rumors over encryption discoveries](https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/), 2026-11-29

[^jeremyjh-factoring]: <https://news.ycombinator.com/item?id=50691864>

[^QuesnayJr]: <https://news.ycombinator.com/item?id=50692141>

[^tptacek]: <https://news.ycombinator.com/item?id=50694454>

[^onehair]: <https://news.ycombinator.com/item?id=50692497>

[^phendrenad2]: <https://news.ycombinator.com/item?id=50692022>

[^SpicyLemonZest]: <https://news.ycombinator.com/item?id=50694859>

[^xpct]: <https://news.ycombinator.com/item?id=50692060>

[^InsidiousWombat]: <https://news.ycombinator.com/item?id=50694605>

[^AnotherGoodName]: <https://news.ycombinator.com/item?id=50694715>

[^negura]: <https://news.ycombinator.com/item?id=50691800>

[^janalsncm]: <https://news.ycombinator.com/item?id=50691812>

[^krisbolton]: <https://news.ycombinator.com/item?id=50691737>

[^slacktivism123]: <https://news.ycombinator.com/item?id=50691808>

[^g-b-r]: <https://news.ycombinator.com/item?id=50692449>

[^stratos123]: <https://news.ycombinator.com/item?id=50692443>

[^croes]: <https://news.ycombinator.com/item?id=50693128>

[^reasonableklout]: <https://news.ycombinator.com/item?id=50694740>

[^vlovich123]: <https://news.ycombinator.com/item?id=50691783>

[^le-mark]: <https://news.ycombinator.com/item?id=50692180>

[^saithound]: <https://news.ycombinator.com/item?id=50695105>

[^serioussecurity]: <https://news.ycombinator.com/item?id=50694589>

[^td521534f12]: <https://news.ycombinator.com/item?id=50694516>

[^InsidiousWombat-rsa]: <https://news.ycombinator.com/item?id=50694573>
