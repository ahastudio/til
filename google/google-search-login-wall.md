# Google 검색 4페이지 로그인 요구

원문: [Google Search Now Forcing Login After 30 Results - Breaking More Tools](https://www.seroundtable.com/google-search-login-30-results-42783.html)

HN 토론: <https://news.ycombinator.com/item?id=50928360> (569점, 305개 댓글)

GN 토론: <https://news.hada.io/topic?id=39193>

## 요약

검색 업계 뉴스 사이트 Search Engine Roundtable의
Barry Schwartz가 2026년 12월 16일에 쓴 글이다.
이날부터 Google 검색은 로그인하지 않은 사용자가 결과
4페이지 이후를 보려 하면 로그인하라는 화면을 띄운다.
화면에는 사람인지 확인하고 더 많은 결과를
보려면 로그인하라는 안내가 나온다고 한다.
모바일 검색에는 영향이 없다고 하며, 이것이 SEO 도구가
4페이지 이후(결과 30개 너머)를 추적하는 일에 영향을 준다.

### 도구 회사들의 대응

AccuRanker는 로그아웃 상태의 도구가 이제 상위 30개만 보며, 31~100위는
마지막으로 전체를 받아 둔 값을 복사해 쓰므로 하루하루 낡아 간다고 했다.
DataForSEO는 앞 3페이지 요청은 영향이 없다고 했다.
Semrush는 순위 추적은 정상이고 Organic Research와 Domain Analytics 갱신은
하루 멈췄다가, 이튿날 15개 데이터베이스부터 재개했다고 갱신했다.
Keyword.com은 30위 아래 키워드가 마지막 순위를 유지하게 두고
대안을 시험 중이라고 했다.
SerpApi는 일부 요청이 30위 너머에서 간헐적으로 실패하며,
로그인 뒤의 결과는 Google 계정을 쓰지 않으므로 수집하지 않는다고 했다.
Ahrefs는 업계의 모든 SERP 데이터 제공자가 영향을 받으며, 클릭 대부분이 나오는
30위까지는 계속 추적하고 그 너머는 당분간 나타나지 않는다고 12월 18일에 밝혔다.

### 배경

글쓴이는 SEO 도구가 최근 Google의 스크레이퍼 차단으로 어려움을 겪었다고 짚는다.
7월에 Google은 스크레이퍼를 가려내려 검색 결과에
goto 리디렉션을 시험했고, 2025년에는 `num=100` 변경이 있었고,
사람을 확인하는 방법을 전보다 자주 시험하고 있다.
글쓴이는 이것이 SEO 도구보다는 검색 결과를 긁는
AI 봇과 SerpApi와의 다툼을 겨냥한 것으로 짐작한다.
시점은 Google 2026년 12월 코어 업데이트가 진행되는 중이다.

## 분석

### 보이는 결과와 도구가 보는 결과의 분리

사람은 거의 3페이지 너머로 가지 않으므로 사용자 체감은 작고,
대량으로 순위를 읽는 도구에 영향이 집중된다.
글이 나열한 회사들의 대응은 세 가지다.
30위까지만 신선하게 보고, 그 너머는 옛 값을
유지하거나 보류하고, 대체 수집 방법을 찾는다.

### 증거의 수준

글은 로그인 요구가 처음 나타난 날짜와 Google의 공식 설명을 전하지 않고,
도구 회사들의 성명과 직접 시험한 화면을 근거로 든다.
의도는 글쓴이의 추정이다.

## 비평

### 새로운 점이 무엇인가

1970-01-01은 결과 페이지 수 제한이 로그인 여부와
무관하게 적어도 십 년 전부터 있었다고 했고,[^page]
slacktivism123은 새로운 것은 계정 요구라고 바로잡았다.[^slack]
글 제목의 “30”을 검색 횟수로 읽은 jrflo의 오독처럼,
제목이 사건을 오해하게 만들 수 있다.[^jrflo]

### 일반 사용자에게 미치는 영향

jrflo는 2페이지까지 가 본 일도 손에 꼽아서
AI 에이전트를 막으려는 것이냐고 물었다.[^jrflo]
user-는 일반 결과에는 없는 옛 포럼 글 같은 것은 5페이지에서나 나온다고
했고,[^user] caymanjim은 첫 페이지가 AI 요약과
광고뿐이라 2페이지를 간다고 했다.[^cay]
rajatp3은 시크릿 창으로 결과를 확인할 수 없게 됐다고 했고, cozzyd는 자기
이름으로 검색할 때 개인화 결과와 비교하려면 불편하다고 했다.[^rajat][^cozzy]

### 누구를 막는가

egorfine는 API로 검색을 제공하는 회사 중 Google 결과를 긁는 곳이 있다고
했고, tfsh는 Google 색인을 긁어 API로 파는
곳이 이런 조치의 원인이라고 했다.[^egor][^tfsh]
이 조치가 정당한 SEO 도구와 연구자도 같이 막는다는 점이
제목의 “더 많은 도구를 망가뜨린다”는 뜻이다.
LegitShady는 AI 스크레이핑 때문에 정보가 더 값비싸져서
인터넷 전체가 잠기고 있다고 보았다.[^legit]

### 대안 검색

drnick1은 DuckDuckGo로 옮기라고 했고,[^drnick] TutleCpt는 Kagi를
추천했으며,[^tutle] renegat0x0은 자기 색인을 직접 운영한다고 했다.[^reneg]
rvz는 Google 검색 수익이 줄면 Mozilla의
자금에 영향이 있을 것이라고 보았다.[^rvz]

## 인사이트

### 순위 추적 지표를 상위 30위로 다시 정의한다

30위 너머가 보이지 않으니 순위 보고의 기본 범위를 30위로 두고,
그 너머는 도구가 낡은 값을 쓰고 있는지부터 확인한다.
클릭 대부분이 나오는 구간이므로 의사결정에는 큰 손실이 없다.

### 도구의 공지를 날짜와 함께 읽는다

AccuRanker처럼 어제 값을 복사해 쓰는 도구는 31~100위가 낡아 간다는 점을 밝혔고,
Keyword.com은 마지막 순위를 유지한다.
숫자가 변하지 않는 것이 안정이 아니라 수집 중단일 수 있다.

### 검색 의존을 하나로 두지 않는다

자체 색인, 다른 검색 엔진, API 제공자를 섞는
구성은 Google 한 곳의 정책 변화에 덜 흔들린다.

---

[^page]: <https://news.ycombinator.com/item?id=50935748>

[^slack]: <https://news.ycombinator.com/item?id=50942101>

[^jrflo]: <https://news.ycombinator.com/item?id=50942326>

[^user]: <https://news.ycombinator.com/item?id=50943184>

[^cay]: <https://news.ycombinator.com/item?id=50947550>

[^rajat]: <https://news.ycombinator.com/item?id=50933216>

[^cozzy]: <https://news.ycombinator.com/item?id=50942513>

[^egor]: <https://news.ycombinator.com/item?id=50935680>

[^tfsh]: <https://news.ycombinator.com/item?id=50943480>

[^legit]: <https://news.ycombinator.com/item?id=50944160>

[^drnick]: <https://news.ycombinator.com/item?id=50942565>

[^reneg]: <https://news.ycombinator.com/item?id=50942904>

[^rvz]: <https://news.ycombinator.com/item?id=50942352>

[^tutle]: <https://news.ycombinator.com/item?id=50942282>
