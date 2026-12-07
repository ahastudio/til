# RSS Universe: RSS 도구 디렉터리

<https://toolbox.rss.here.now/>

HN 토론: <https://news.ycombinator.com/item?id=50778105> (348점, 124개 댓글)

GN 토론: <https://news.hada.io/topic?id=38438>

## 소개

RSS Universe는 RSS 리더, 피드 생성기,
모니터링 도구, 디렉터리, 표준을 모은 목록이다.
페이지는 스스로를 독립적으로 관리하는 살아 있는 디렉터리라고 소개하고,
2026년 12월 5일에 갱신되었으며 앱과 도구 152개를 14개 분류로 담았다고 밝힌다.
모든 링크를 그날 실제로 확인했다는 문구도 있다.
항목마다 한두 문장의 설명과 가격 메모, 직접 링크가 붙어 있고
순위가 아니라 실용적인 색인이라는 입장이다.
12월 5일 갱신에서 늘어난 항목은 데스크톱·모바일 리더 분류의 Lede 하나다.

### 분류

페이지는 다음 순서로 항목을 나눈다.

| 분류                     | 내용                                                        |
| ------------------------ | ----------------------------------------------------------- |
| 웹·호스팅 리더           | Feedly, Inoreader, NewsBlur, Feedbin 같은 설치 없는 리더    |
| 자체 호스팅 리더         | Miniflux, FreshRSS, Yarr, Tiny Tiny RSS 같은 직접 운영 리더 |
| 데스크톱·모바일 리더     | NetNewsWire, Reeder, Newsboat, Thunderbird 같은 앱          |
| 팟캐스트 리더            | AntennaPod, Podverse, gPodder                               |
| 피드 생성·변환           | RSSHub, RSS-Bridge, Kill the Newsletter!                    |
| 모니터링·알림            | changedetection.io, Distill, Blogtrottr, IFTTT, Zapier      |
| 소셜 교차 게시           | FeedEcho, MastoFeed, RSS Parrot, Micro.blog                 |
| 검색·발견                | Feedle, Feedbagel, Feedspot, Marginalia                     |
| 표준·형식                | RSS 2.0, Atom, JSON Feed, OPML, WebSub, Podcasting 2.0      |
| 라이브러리·API·개발 도구 | feedparser, SimplePie, python-feedgen, rss2json             |
| 브라우저 확장            | RSSHub Radar, RSSBud, RSSAid                                |
| 큐레이션 목록·디렉터리   | Awesome RSS, ALL about RSS, RSS Directory                   |
| 나중에 읽기              | Instapaper, Wallabag, Readeck, Karakeep                     |
| Mastodon·연합우주        | Mastodon 내장 피드, Bridgy Fed, Friendica                   |

각 항목에는 SaaS, open source, paid,
free tier 같은 표시가 붙어 가격과 운영 방식을 가늠하게 한다.
예를 들어 Feedly는 무료로 100개 소스까지,
Inoreader는 무료로 150개 소스까지 지원한다고 적혀 있다.
Feedbin은 월 5달러의 유료 리더이며 뉴스레터를 RSS로 바꾸는 이메일 주소를 준다.

### 눈에 띄는 항목

자체 호스팅에서는 단일 Go 바이너리인 Miniflux, 가장 널리 쓰이는 PHP 리더로
소개된 FreshRSS, 바이너리 하나에 SQLite를 내장한 Yarr가 소개된다.
피드가 없는 사이트를 위해서는 5,000개 넘는
인스턴스의 RSSHub와 PHP 도구 RSS-Bridge가 있고,
뉴스레터를 RSS로 바꾸는 Kill the Newsletter!와 newsfeed.email도 있다.
Apple 앱으로는 무료 표준으로 꼽히는 NetNewsWire, 디자인 기준이라는 Reeder,
RSS와 Mastodon과 Bluesky 같은 여러 출처를 한 타임라인으로 묶는 Tapestry가 있다.
새 항목들은 Birchfeed(2026년 8월), 순위 규칙을 직접 정하는 MyNewsroom, AI
요약이나 알고리즘 관련성을 일부러 넣지 않는다는 SereneReader처럼 최근 서비스다.

끝부분은 리더를 바꾸는 법이다.
진지한 리더는 모두 OPML을 가져오고 내보내므로 1분 안에 옮길 수 있고,
매몰 비용 때문에 싫은 리더에 머물지 말라고 한다.
페이지 맨 아래에는 RSS는 데이터를 팔아 본 적 없는
가장 오래된 소셜 네트워크라는 문구가 있다.

## 분석

### 목록이 보여 주는 것은 RSS가 한 곳에 있지 않다는 점이다

목록의 14개 분류는 리더 하나를 고르는 일을 넘어 피드를 만들고,
걸러 내고, 다른 곳으로 보내고, 다시 읽는 전체 흐름을 포괄한다.
RSS가 서비스가 아니라 표준 위에 쌓인 생태계라는 사실이 분류 구조에서 드러난다.
같은 표준 위에서 상용 SaaS와 한 파일짜리 PHP 도구가 나란히 있을 수 있는 이유다.
HN의 rvz는 Reddit이 RSS를 없앴다고 짚었다.[^rvz]
이 목록이 다루는 것은 피드를 내보내는 사이트가 있을 때의 도구이고,
사이트가 피드를 닫으면 어떤 리더도 그 출처를 읽을 수 없다.
GN의 codject도 광고 노출과 플랫폼 종속 때문인지 RSS를
지원하지 않는 웹이 늘어 안타깝다고 썼다.[^codject]
반대편의 사정은 GeekNews 운영자 xguru가 적었다.
사용자로서는 RSS를 좋아하지만 서버 관리자로서는 그렇지 않다는 것이다.
많은 리더가 서버 부하를 고려하지 않고 1분 단위로 크롤링하고,
피드에 든 모든 링크를 거의 동시에 불러 초당 수십 회의 호출이 쏟아진다고 한다.
GeekNews는 직접 호스팅을 포기하고 Google 피드버너로 우회하는데, 본문이 아닌
일부만 주는데도 CDN 전송량에서 RSS 트래픽이 큰 비중을 차지한다고 했다.[^xguru]

### 최근 항목은 AI와 시간순 사이에서 갈린다

Folo와 Glanced, MyFeed는 AI 요약이나 AI 큐레이션을 내세우고,
SereneReader와 Feeddi, Downread는 시간순과 알고리즘 없음을 내세운다.
같은 날의 목록 안에서 두 방향이 모두 신규 항목으로 올라와 있다.
독자가 리더에 기대하는 것이 요약인지 통제인지가 갈라지고 있다는 신호다.

### 표준의 비중이 크다

표준 분류에는 RSS 2.0, Atom, JSON Feed, OPML,
WebSub, Podcasting 2.0, Podcast Index가 있다.
OPML이 리더 이전 비용을 낮추고 WebSub이 실시간 갱신을 맡는다는
설명은 이동 가능성과 즉시성이 RSS의 장점이라는 목록의 입장을 반영한다.

## 비평

### 항목 수와 확인 주장을 확인할 방법이 없다

152개와 모든 링크 확인이라는 수치는 관리자의 표시다.
같은 도구가 여러 분류에 들어가 있어 152가 서로 다른 도구의 수인지 알 수 없다.
Reeder, Tapestry, News Explorer는 데스크톱·모바일 분류와
연합우주 분류에 모두 있고, MastoFeed, RSS Parrot, FeedEcho,
Micro.blog도 소셜 교차 게시와 연합우주 분류에 중복된다.
Read You와 ReadYou처럼 같은 Android 리더로 보이는 항목이 따로 올라 있기도 하다.

### 선정 기준과 독립성이 밝혀지지 않았다

페이지는 모든 항목이 자리를 얻었다고 쓰지만
무엇을 기준으로 넣고 뺐는지는 적지 않는다.
관리자가 누구인지, 항목 제출이 GitHub 이슈로만 받는지,
대가가 오가는지에 대한 설명이 없다.
독립적으로 관리한다는 문구는 확인 수단 없이 주장으로 남는다.

HN의 saulpw는 이 페이지가 분류나 추천 없이 모든 것을
나열한 목록이고, 첫 절인 웹·호스팅 리더만 21개라서
금방 낡을 AI가 조사한 목록처럼 느껴진다고 적었다.[^saulpw]
사람의 손길이 더 필요하다는 지적이다.
sublinear는 사람들이 원하는 것이 질문의 결과가
아니라 생각해 볼 만한 질문의 목록일 수 있다고 덧붙였다.[^sublinear]
slow_typist는 항목 설명 하나를 인용하며 슬롭이라고
했고,[^slow_typist] stoniejohnson은 LLM이 만든 사이트와 거의 같은
템플릿이라 화면의 모든 것이 오염되어 보인다고 썼다.[^stoniejohnson]
두 반응은 목록의 내용이 아니라 만든 방식에 대한 의심이며,
페이지가 제작 방식을 밝히지 않아 이 의심이 풀리지 않는다.

### 가격과 평가가 짧은 문장에 눌려 있다

가격 메모는 일부 항목에만 있고 무료 한도와 유료 한도의 기준이 항목마다 다르다.
도구가 지금 유지되는지, 사용자가
얼마나 되는지는 별 개수 같은 정보가 일부 항목에만 있다.
비교 목록이 아니라 색인이라는 입장이라 선택에 필요한 정보가 부족하다.

jrm4는 호스팅 서비스를 먼저, 특히 Feedly를 맨 앞에 두는 이유를 물었다.[^jrm4]
순서가 순위가 아니라는 입장과 맨 앞의
위치가 주는 인상 사이의 간격을 짚은 질문이다.

## 인사이트

### 리더를 고르기 전에 피드를 먼저 확보하는 편이 낫다

목록의 큰 비중이 피드를 만들고
옮기는 도구라는 점은 리더 선택보다 피드 확보가 먼저임을 암시한다.
피드가 없는 사이트는 생성기로, 뉴스레터는 변환기로 RSS가 되고,
이렇게 확보한 피드는 OPML 하나로 어떤 리더로든 옮겨 갈 수 있다.
리더는 바꿀 수 있고 피드의 확보와 이식성은
남는다는 순서가 이 목록의 실질적인 조언이다.

GN의 dieafterwork는 FreshRSS에 iOS의 NetNewsWire,
Android의 ReadYou를 묶은 조합을 권했다.[^dieafterwork]
서버 한 곳에 동기화를 맡기고 기기마다 다른 앱을 쓰는 구성이어서,
목록의 자체 호스팅 분류와 앱 분류가 따로 존재하는 이유를 보여 준다.

HN에서 dllu는 자기 블로그에 RSS를 달았지만 100메가픽셀 원본 선택, EXIF 표시,
서버에서 조판한 수식 같은 중요한 것이 리더에서 작동하지 않았다고 적었다.[^dllu]
이에 coldblues는 풍부한 미디어를 피드에 넣지 말라고
했고,[^coldblues] masklinn은 경험이 충분하지 않다고
생각하면 전체 본문 대신 요약만 내보내는 것이 일반적이라고 답했다.[^masklinn]
thombles는 RSS 사용자가 겉모습이
사이트마다 일관되기를 선호한다고 했다.[^thombles]
피드는 글을 전달하는 통로이고 읽는 경험의 꾸밈은 사이트에 남긴다는 쪽과,
리더가 이를 더 잘 지원해야 한다는 쪽이 같은 질문에서 갈린다.

### 다음 단계 경쟁은 읽는 방식에서 일어난다

피드 수집과 형식은 표준으로 정리되어 있어 차별화가 어렵다.
그래서 신규 항목이 요약, 순위 규칙, 집중 모드,
시간순 같은 읽는 방식에서 경쟁한다.
이 경쟁은 표준 위에서 이동 비용이 낮기 때문에 가능하다.
사용자가 마음에 들지 않으면 OPML로 떠날 수 있는
환경이 서비스가 읽는 방식을 개선하도록 압박한다.

### 연합우주와 RSS가 서로의 입구가 되고 있다

Mastodon 계정과 태그에 `.rss`를 붙여 어떤 리더에서든 따르는 방법,
RSS를 Mastodon으로 보내는 도구, 연합우주 서비스가
RSS를 일급 입력으로 취급하는 사례가 같은 분류에 모인다.
RSS가 닫힌 플랫폼 밖에서 읽고 쓰는 공통 언어로 쓰인다는 점은,
소셜 서비스가 바뀌어도 팔로우 관계를 옮길 수 있게 하는 방향과 이어진다.

sambellll은 Feedly 검색에서 Tech를 찾으면 개인 엔지니어의
블로그가 아니라 Verge나 TechCrunch 같은 회사가 나온다며
발견 기능이 좋은 리더를 원한다고 했다.[^sambellll]
tjansen은 개인이 오래 쓰는 블로그가 많지 않아서라고 답했다.[^tjansen]
표준과 도구가 풍부해도 무엇을 구독할지 찾는 단계가 병목이라는 점은
목록의 검색·발견 분류가 항목 여섯 개로 비교적 작다는 점과 맞물린다.

---

[^saulpw]: <https://news.ycombinator.com/item?id=50778210>

[^sublinear]: <https://news.ycombinator.com/item?id=50778344>

[^slow_typist]: <https://news.ycombinator.com/item?id=50778174>

[^stoniejohnson]: <https://news.ycombinator.com/item?id=50778564>

[^jrm4]: <https://news.ycombinator.com/item?id=50778557>

[^dllu]: <https://news.ycombinator.com/item?id=50778302>

[^coldblues]: <https://news.ycombinator.com/item?id=50778353>

[^masklinn]: <https://news.ycombinator.com/item?id=50778360>

[^thombles]: <https://news.ycombinator.com/item?id=50778827>

[^sambellll]: <https://news.ycombinator.com/item?id=50778871>

[^tjansen]: <https://news.ycombinator.com/item?id=50779432>

[^dieafterwork]: <https://news.hada.io/topic?id=38438#cid71188>

[^rvz]: <https://news.ycombinator.com/item?id=50778281>

[^codject]: <https://news.hada.io/topic?id=38438#cid71192>

[^xguru]: <https://news.hada.io/topic?id=38438#cid71195>
