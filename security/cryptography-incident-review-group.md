# Cryptography Incident Review Group

<https://cirg.org/>

HN 토론: <https://news.ycombinator.com/item?id=50683945> (164점, 77개 댓글)

GN 토론: <https://news.hada.io/topic?id=38065>

## 소개

Cryptography Incident Review Group(CIRG)은 암호 분석(cryptanalysis)의 진전을
검토하고 그 대응을 돕겠다는 암호학자 모임이다.
사이트는 한 페이지짜리이며 소개는 세 문장이다.
암호 분석의 진전을 검토하고 길을 찾도록 돕는 암호학자 모임이라는 것,
돌파(break)를 어떻게 공개하고 영향받는 쪽과 어떻게 소통하며 암호
회복력(resilience)을 어떻게 계획할지 조언한다는 것, 기여하고 싶으면 연락해
달라는 것이다.
연락처는 `contact@cirg.org`다.

사이트의 Statements 항목에는 “Forthcoming statement” 링크 하나만 있다.
그 링크(`/statements/1/`)의 페이지에는 “This statement has not been published
yet.”라는 한 줄만 있다.
성명의 내용도, 게시 시점도, 어떤 사건을 검토하는지도 사이트에는 적혀 있지 않다.

CyberScoop은 이 그룹을 Anthropic에서 일하는 Steve Weis가 Twitter 글로 알렸다고
전했다.
Weis는 CIRG가 독립적인 암호 연구 검토 그룹이며 Anthropic의 그룹이 아니라고
밝혔다.[^cyberscoop]
같은 기사에 따르면 CIRG는 자신의 활동이 최근의 AI 논의와 이어져 있는지 밝히지
않았다.[^cyberscoop]

## 구성원

사이트는 구성원 21명을 성(姓)의 알파벳순으로 올려 두고,
구성원이 개인 자격으로 참여하며 소속은 식별용으로만 적었다고 밝힌다.

| 이름                     | 소속                             |
| ------------------------ | -------------------------------- |
| Divesh Aggarwal          | National University of Singapore |
| Dan Boneh                | Stanford University              |
| Alessandro Chiesa        | EPFL                             |
| Giacomo Fenzi            | EPFL                             |
| Matthew Green            | Johns Hopkins University         |
| Nadia Heninger           | UC San Diego, Inria Saclay       |
| Aayush Jain              | Carnegie Mellon University       |
| Yael Tauman Kalai        | MIT                              |
| Huijia (Rachel) Lin      | University of Washington         |
| Vadim Lyubashevsky       | IBM Research                     |
| Alexander May            | Ruhr University Bochum           |
| Daniele Micciancio       | UC San Diego                     |
| Phong Nguyen             | Inria Paris, ENS/PSL             |
| Chris Peikert            | University of Michigan           |
| Jonathan Rouach          | QEDIT, ZKProof.org               |
| Noah Stephens-Davidowitz | Cornell University               |
| Stefano Tessaro          | University of Washington         |
| Justin Thaler            | Georgetown University, a16z      |
| Eran Tromer              | Boston University                |
| Vinod Vaikuntanathan     | MIT, RESI, Duality Technologies  |
| Ryan Williams            | MIT                              |

## 분석

### 사건 대응이라는 직무

사이트가 내건 일은 세 가지다.
돌파를 어떻게 공개할지, 영향받는 쪽과 어떻게 소통할지, 암호 회복력을 어떻게
계획할지 조언하는 것이다.
이는 소프트웨어 취약점에서 쓰는 조율된 공개(coordinated disclosure)의 절차를
알고리즘 수준으로 옮긴 구조로 읽힌다.
이 해석은 사이트의 문장에서 도출한 것이며, 사이트가 그렇게 비교한 것은 아니다.
알고리즘의 약점은 패치 하나로 끝나지 않고 수많은 시스템의 키와 프로토콜에
걸치므로, 누가 먼저 알고 누구에게 어떤 순서로 알릴지가 별도의 문제가 된다.

### 구성원의 분포

HN의 gogurt_burglar는 구성원 가운데 Peikert, Lyubashevsky, Micciancio가 ML-KEM과 ML-DSA의 바탕인 격자(lattice) 암호를 연구하고, Heninger와 May는 RSA와 소인수분해 공격으로 알려져 있다고 짚었다.[^gogurt_burglar]
humblefly는 이름은 저명하지만 거의 학계 인사뿐이며, 돌파가 실제로 일어났을 때
대응해야 할 산업계나 오픈소스 암호 공동체가 빠져 있다고 보았다.[^humblefly]
harshreality는 학자는 위험을 피하는 성향이라 비밀유지 약정(NDA)으로 묶기 쉬울
것이라고 추측하면서, 단체의 실체가 그저 돌파 이후를 숙고하는 모임일 가능성도
함께 열어 두었다.[^harshreality]
happosai는 학자가 많은 것은 발견된 공격이 아직 실용 단계가 아니라 이론적이라는
뜻일 수 있다고 썼다.[^happosai]

### 스레드가 연결한 정황

HN 스레드에서 이 단체는 프런티어 AI 연구소 안에서 나온 새 암호 분석 결과와 연결되어 읽혔다.
pyuser583이 새로운 것이냐고 묻자 ameliaquining은 그런 발견의 공개를 어떻게
다룰지 정하려는 목적일 가능성이 매우 높다고 답했고,[^ameliaquining]
이는 댓글 작성자의 추정이다.
MintyFresh42는 사이트를 공유한 Weis가 Claude로 RSA-896을 인수분해한 적이 있다고
알렸다.[^MintyFresh42]
irthomasthomas는 같은 인물들이 MIT CSAIL의 Lattice Frontier 워크숍에 참석했고
일정에 “The Anthropic Result”라는 항목이 있었다가 사이트에서 사라졌다고
썼으며,[^irthomasthomas]
auguzanellato는 이를 보여 주는 저장소 커밋을 링크했다.[^auguzanellato]
이 정황은 댓글이 전하는 것이며 CIRG 사이트나 구성원이 확인한 내용은 아니다.

## 비평

### 내용이 없는 공지

사이트에서 확인되는 것은 이름 목록과 소개 세 문장뿐이다.
CyberScoop도 사이트가 어떤 사건을 검토할지 고르는 방식, 결과를 어떻게 발표할지,
공식 권한이 있는지를 밝히지 않는다고 짚었다.[^cyberscoop]
ndiddy는 AI 연구소가 암호를 깼다는 소문이 도는 때에 아무 설명 없이 이런 글을
띄우는 것은 소통 방식으로 가장 나쁘다고 비판했다.[^ndiddy]
반대로 ggm은 국가 기관과 AI 시대 대기업 바깥의 사람들이 자신이 본 것을 말해 주는
것 자체가 유익하며, 당장의 위험이 없어도 알려 주는 일은 가치가 있다고
보았다.[^ggm]
성명이 나오기 전까지 이 단체가 무엇을 하는지는 이름과 소개 문장으로만 판단할 수
있다.

### 신원 확인의 공백

Panino는 도메인이 2022년에 등록되었고 2026년 11월 28일에 갱신되었다는 WHOIS
정보를 올렸고,[^Panino]
schoen은 Wayback Machine을 보면 최근에 재판매된 도메인으로 보인다고
덧붙였다.[^schoen]
motionlessveloc은 2002년 기록이 있지만 초기 기록은 암 연구 단체의 사이트라고
알렸다.[^motionlessveloc]
rudon00은 사이트가 GitHub Pages에 있고 페이지 소스에 연락처 구역을 채워 넣고
주석을 풀라는 안내 주석이 남아 있어 Claude나 Codex가 쓴 코드 같다고
보았다.[^rudon00]
페이지 소스에 그 주석이 있는 것은 사실이지만, 그것이 단체의 진위와 무관한 제작
방식의 흔적인지는 알 수 없다.
1e1a는 목록의 구성원 가운데 누가 공개적으로 참여를 확인했는지 물었고,[^1e1a]
robin_reala는 반대로 참여하지 않는다고 밝힌 사람도 없다고 짚었다.[^robin_reala]
heavensteeth는 이 사이트를 r/crypto에서 찾았고 그곳은 게시에 중재자의 검토가
필요해 신뢰가 조금 높아졌다고 했다.[^heavensteeth]
이 모든 것은 정황이며 단체의 진위를 가르지 않는다.
구성원 한 명이라도 공개적으로 확인하면 이 문제는 대부분 해소된다.

### 추측의 규모

사이트에 정보가 없는 만큼 스레드는 추측으로 채워졌다.
octoberfranklin은 ML-KEM이 깨졌다는 쪽에 걸겠다고 썼고,[^octoberfranklin]
semi-extrinsic은 ML-KEM이 고전 방식과 섞은 하이브리드로 쓰이므로 실질적 영향이
없지 않겠느냐고 물었다.[^semi-extrinsic]
zarzavat은 모든 곳이 하이브리드를 쓰는 것은 아니라는 취지로 DJB의 글을
링크했다.[^zarzavat]
ironborn123은 최근 수학과 이론 전산의 진전이 실제로 쓰이는 알고리즘과 키 크기에
영향을 줄 신뢰할 만한 경로가 보이지 않는다고 회의했다.[^ironborn123]
CyberScoop은 같은 시기 Coinbase가 즉각적인 실용적 위협을 시사하는 구체적 정보를
보지 못했다는 글을 냈고, 소문 중 소인수분해의 다항 시간 방법은 공개된 정보로
확인되지 않았다고 전했다.[^cyberscoop]
공개된 근거만으로는 어느 알고리즘에 어떤 일이 생겼는지 판단할 수 없다.

## 인사이트

### 내용보다 이름이 먼저 나온 조직

이 단체는 성명이 나오기 전에 구성원 명단이 먼저 알려졌고, 그 명단이 곧 신용의
전부가 되었다.
jeremyjh는 저명한 암호학자 21명이 아직 나오지 않은 성명을 위해 공개적으로 이름을
모았다는 사실이 단순한 사전 대비라는 설명과 어울리지 않는다고
지적했고,[^jeremyjh]
eterm은 구체적인 사건에 대응해 생긴 단체인지, 소문에 편승해 자리를 잡으려는
단체인지 가늠하기 어렵다고 썼다.[^eterm]
이 상황에서 사이트의 조용함은 소문을 키우는 쪽으로 작용했고,
조직의 신뢰는 이름이 아니라 첫 성명이 구체적이고 검증 가능한지에 달리게 되었다.
성명이 구체적인 결과와 근거를 담으면 이 논란은 정리되고, 모호하면 추측만 이어질
것이다.

### 소문과 무관하게 유효한 대비

CIRG의 정체와 소문의 진위는 이 글이 판단할 수 없다.
다만 사이트가 내건 주제인 암호 회복력은 소문과 상관없이 쓸모가 있다.
시스템이 쓰는 암호 알고리즘의 목록을 파악해 두고, 알고리즘을 교체할 수 있는
구조로 만들고, 가능하면 하이브리드 방식을 쓰는 것이 그런 대비이며, 이는 이 글의
권고이지 CIRG의 권고는 아니다.
성명이 나오면 그 내용이 어떤 알고리즘의 어떤 사용을 가리키는지부터 따져 보면
된다.

---

[^cyberscoop]: CyberScoop, [Cryptographers form review group in the midst of rumors over encryption discoveries](https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/), 2026-11-29

[^gogurt_burglar]: <https://news.ycombinator.com/item?id=50690010>

[^humblefly]: <https://news.ycombinator.com/item?id=50685364>

[^harshreality]: <https://news.ycombinator.com/item?id=50685827>

[^happosai]: <https://news.ycombinator.com/item?id=50685949>

[^ameliaquining]: <https://news.ycombinator.com/item?id=50685130>

[^MintyFresh42]: <https://news.ycombinator.com/item?id=50686251>

[^irthomasthomas]: <https://news.ycombinator.com/item?id=50692995>

[^auguzanellato]: <https://news.ycombinator.com/item?id=50693412>

[^ndiddy]: <https://news.ycombinator.com/item?id=50690025>

[^ggm]: <https://news.ycombinator.com/item?id=50684861>

[^Panino]: <https://news.ycombinator.com/item?id=50685348>

[^schoen]: <https://news.ycombinator.com/item?id=50685547>

[^motionlessveloc]: <https://news.ycombinator.com/item?id=50691889>

[^rudon00]: <https://news.ycombinator.com/item?id=50686715>

[^1e1a]: <https://news.ycombinator.com/item?id=50685385>

[^robin_reala]: <https://news.ycombinator.com/item?id=50691471>

[^heavensteeth]: <https://news.ycombinator.com/item?id=50694051>

[^octoberfranklin]: <https://news.ycombinator.com/item?id=50685871>

[^semi-extrinsic]: <https://news.ycombinator.com/item?id=50686180>

[^zarzavat]: <https://news.ycombinator.com/item?id=50686190>

[^ironborn123]: <https://news.ycombinator.com/item?id=50686596>

[^jeremyjh]: <https://news.ycombinator.com/item?id=50691656>

[^eterm]: <https://news.ycombinator.com/item?id=50691163>
