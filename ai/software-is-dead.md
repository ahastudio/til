# Software Is Dead 에세이

원문: [Software is Dead, Dying, or On Notice](https://www.codevoid.net/ruminations/2026/11/29/software-is-dead.html)

HN 토론: <https://news.ycombinator.com/item?id=50692234> (42점, 76개 댓글)

GN 토론: <https://news.hada.io/topic?id=38084>

## 요약

2026년 11월 29일에 codevoid.net에 올라온 에세이로, 부제는 미래가 밝을 수도
있지만 소프트웨어 개발자에게는 아닐지도 모른다는 물음이다.
글은 누군가를 위해 만들어 파는 소프트웨어, 곧 자기 한 사람에게만 맞춘 것이 아닌
소프트웨어가 죽어 간다고 주장한다.
계기는 그 주에 나온 Claude Apps로, Claude Artifacts를 시작 메뉴나 독(dock)에
올릴 수 있게 되어 개인용 소프트웨어의 진입 장벽이 사실상 0이 되었다는 것이다.
글은 소프트웨어를 세 층으로 나누어 각각의 운명을 말한다.

| 층                | 글의 판정          | 근거와 조건                                                         |
| ----------------- | ------------------ | ------------------------------------------------------------------- |
| 개인용 소프트웨어 | 이미 죽었다        | 5명 미만이 쓰는 소프트웨어이며, 사 봐야 원하는 대로 동작하지 않는다 |
| 조직 안의 기업용  | 임종을 앞두고 있다 | 참여자가 늘수록 조율이 어려워 로봇이 아직 해내지 못한 부분이 남는다 |
| 소비자용          | 아직은 살아 있다   | 데이터 교환 형식과 사용자 간 우편 시스템이 합의되면 죽는다          |

개인용 소프트웨어에 대해 글은 두 가지 문제를 든다.
사서 쓰면 생각한 대로 동작하지 않고, 사용법을 배워야 한다는 것이다.
로봇에게 말해서 얻은 것은 비효율적이거나 상식에 어긋나게 동작할 수 있어도 원하는
방식과 속도로 원하는 일을 하면 그것으로 충분하다고 한다.
기업용 소프트웨어는 로봇이 작성하고 배포하고 관리하며 IT 관리자가 지켜보는
형태가 되고, 소프트웨어 공장은 인공호흡기를 끄면서도 임종 직전까지 기업용
소프트웨어의 손을 잡아 준다고 쓴다.
소비자용 소프트웨어가 가장 어려운 단계이며, 데이터 교환 형식이 정해지고 postal
system이 생기면 모두가 자기만의 음악 순위, 소셜 미디어, 세금 신고 경험을 만들 수
있다고 한다.
글은 개인용 컴퓨터, 웹, 모바일 혁명 이후 BYOD(bring your own device)에서
BYOS(bring your own software)로 가는 흐름이라고 보고 역사는 반복되지 않지만
운율을 맞춘다고 쓴다.
끝에서는 소프트웨어 엔지니어라는 직업이 대중화 속에서 사라지고, 훌륭한
소프트웨어는 계속 있겠지만 사람들이 그것을 알지 못하게 될 것이라고 한다.
글 속 한 친구는 지금이 원하던 것을 만드는 시대여서 즐겁다고 답한다.

## 분석

### 소프트웨어를 사용자 수로 나누는 기준

글의 틀은 기술이 아니라 사용자 수다.
5명 미만은 직접 만들면 되고, 조직은 참여자가 늘어나는 만큼 조율이 필요해 로봇의
몫이 늦게 오고, 소비자 층은 사용자 간 데이터 교환이 풀려야 무너진다.
그래서 이 주장은 소프트웨어 전체의 종말이 아니라 사용자 수가 늘수록 늦게 오는
순서를 말한다.
HN의 grork는 사람들이 남에게서 받는 소프트웨어의 시대가 끝나고 미래는 모두
맞춤형이 되는 것 같다며 글의 핵심을 한 문장으로 요약했다.[^grork]
agumonkey는 이것이 자기만의 음악 스트림, 사회 집단, 소프트웨어를 갖는 이 세대
전체의 모습이라고 보았다.[^agumonkey]

### 소비자 층의 조건은 합의의 문제다

글은 소비자 층이 무너지는 조건으로 데이터 교환 형식에 대한 합의와 postal
system을 든다.
nihakue는 이 postal service가 무엇인지 더 듣고 싶다며, Datasette와 Dogsheep, ATP
PDS 같은 이전 시도가 있었는데 누구도 이 복잡성을 제대로 따져 보지 않았다고
썼다.[^nihakue]
calvinmorrison은 이메일의 DKIM과 평판 카르텔이 고약해지기 쉽다는 우려에 대해
자신은 그 체계가 꽤 온전하다고 본다고 답했다.[^calvinmorrison]
글은 이 층을 가장 어렵지만 불가능하지는 않은 단계로 두고, 합의가 어떻게
이루어질지는 쓰지 않는다.

## 비평

### 유지보수 비용이 빠져 있다

글은 만드는 비용이 0에 가까워진다는 것에서 출발하지만 만든 뒤의 비용은 다루지
않는다.
onion2k는 소프트웨어의 유지보수와 보안 부담이 의외로 크며, 이를 사용자 전체에
나눠 지지 않고 소유자가 지면 비용이 치솟는다고 했다.
대부분의 사람이 SaaS와 클라우드로 옮긴 이유가 바로 이 비용이라는
것이다.[^onion2k]
Sytten은 모두가 유지보수를 잊는다며, 사람들이 돈을 내는 것은 최신 macOS에서
돌아가게 하려고 주말을 쓰지 않기 위해서라고 썼다.[^Sytten]
비전문가 지인이 만든 CRM과 ERP는 6개월에서 12개월 안에 문제가 생길 것이라는
관찰도 덧붙였다.

### 개인용 소프트웨어를 사지 않는다는 가정

hyperpape는 지난 6개월 동안 소프트웨어에 돈을 낸 사람의 비율과 개인 AI 구독료를
내는 사람의 비율을 비교해 보라고 했고, 사람들이 대체로 돈 내기를 싫어한다고
썼다.[^hyperpape]
cejast는 코딩 장벽이 낮아지면 비개발자도 모두 직접 만들고 유지할 것이라는 가정을
문제 삼았다.
자기 아내와 이웃과 동네 가게 주인은 그럴 생각이 없고 50달러를 내고 필요한 것을
얻으려 한다는 것이다.[^cejast]
hugeBirb도 블루칼라 친척들이 소프트웨어에 관심이 없고 Claude 구독을 하고
컴퓨터에게 말하는 것보다 사람에게 만들어 달라고 돈을 내겠다고 한다며 이를 기술
업계 거품 안의 시각이라고 보았다.[^hugeBirb]
글이 말하는 죽음은 직접 만들 의지와 능력이 있는 사람에게 해당하는 이야기라는
지적이다.

### 정확성과 책임의 문제

vkgcr는 세금 소프트웨어를 AI가 흠 없이 만든다고 믿는 것은 허황된 일이라고
반박했다.
글은 올바른 가드레일이 있는 세금 신고 경험을 문제없다고 썼는데, 그 전제를 허황된
믿음으로 본 것이다.[^vkgcr]
hypfer는 사람들이 항상 선별과 책임 전가에 돈을 내 왔고 AI는 이를 바꾸지 않는다고
썼다.[^hypfer]
Glyptodon은 어떤 병원도 에이전트에게 EHR을 만들어 달라고 할 수 없다며 의문을
표했다.[^Glyptodon]

## 인사이트

### 수요가 늘어난다는 반대편 관찰

mr_roboto는 자기 회사가 소프트웨어 엔지니어를 오히려 매우 빠르게 채용하고 있다고
했다.
모두가 에이전트 팀을 이끄는 엔지니어링 관리자가 되어 과거 속도로는 시도하지
못했을 프로젝트를 하고 있다는 것이다.[^mr_roboto]
Vinnl은 그것이 고객의 지불 증가로 이어졌는지 물었고,[^Vinnl]
ytoawwhra92는 B2B 영업 중에 잠재 고객을 위한 기능을 만들어 놓쳤을 계약을
따낸다고 답했다.[^ytoawwhra92]
ericmcer는 범용 SaaS를 쓰던 회사들이 각자 소프트웨어를 만들고 유지하게 되면
엔지니어가 오히려 늘어날 것이라고 보았고,[^ericmcer]
mindwok은 소프트웨어가 회계처럼 되어 작은 회사는 외주를 주고 큰 회사는 도메인
전문가 소수의 팀을 둘 것이라고 했다.[^mindwok]
이 관찰들은 글의 결론인 직업의 소멸과 맞서고, 둘 사이의 차이는 소프트웨어의
소비자가 사람이냐 조직이냐에 달려 있다.

### 가치가 남는 자리

psadri는 평범한 소프트웨어의 생산 비용이 0에 가까워지면 유통이 더 중요해진다고
보았다.
이미 유통망을 가진 회사가 기존 고객이 필요로 할 모든 기능을 직접 만들어 넣게
된다는 것이다.[^psadri]
Buttons840은 u-he 신시사이저에 수백 달러를 쓴 경험을 들며, AI가 슬라이더
100개짜리 신시사이저를 만들 수는 있어도 임의의 배열은 대개 소리가 나쁘고 돈을
내고 사는 쪽에는 취향과 정성이 들어 있다고 했다.[^Buttons840]
글의 마지막 문장, 훌륭한 소프트웨어는 있지만 사람들이 그것을 알지 못하게 될
것이라는 전망은 이 취향과 유통의 문제와 맞닿아 있다.

---

[^grork]: <https://news.ycombinator.com/item?id=50692235>

[^agumonkey]: <https://news.ycombinator.com/item?id=50692703>

[^nihakue]: <https://news.ycombinator.com/item?id=50692723>

[^calvinmorrison]: <https://news.ycombinator.com/item?id=50692792>

[^onion2k]: <https://news.ycombinator.com/item?id=50692658>

[^Sytten]: <https://news.ycombinator.com/item?id=50692931>

[^hyperpape]: <https://news.ycombinator.com/item?id=50692760>

[^cejast]: <https://news.ycombinator.com/item?id=50693178>

[^hugeBirb]: <https://news.ycombinator.com/item?id=50693052>

[^vkgcr]: <https://news.ycombinator.com/item?id=50692666>

[^hypfer]: <https://news.ycombinator.com/item?id=50692886>

[^Glyptodon]: <https://news.ycombinator.com/item?id=50692958>

[^mr_roboto]: <https://news.ycombinator.com/item?id=50692694>

[^Vinnl]: <https://news.ycombinator.com/item?id=50692788>

[^ytoawwhra92]: <https://news.ycombinator.com/item?id=50693006>

[^ericmcer]: <https://news.ycombinator.com/item?id=50692822>

[^mindwok]: <https://news.ycombinator.com/item?id=50696137>

[^psadri]: <https://news.ycombinator.com/item?id=50692744>

[^Buttons840]: <https://news.ycombinator.com/item?id=50692960>
