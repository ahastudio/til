# Firefox의 uBlock Origin 지원 유지

원문: [Firefox is now the last major browser that still supports uBlock Origin](https://www.pcworld.com/article/3212428/firefox-is-now-the-last-major-browser-that-still-supports-ublock-origin.html)

HN 토론: <https://news.ycombinator.com/item?id=49303202> (656점, 249개 댓글)

## 요약

PCWorld의 이 기사(2026년 8월 13일)는 Firefox가
uBlock Origin을 계속 지원하는 유일한 주요 브라우저가 됐다고 전한다.
Firefox는 Bluesky 게시물로 “uBlock Origin에 대한 우리의 지원은 어디로도
가지 않는다”고 밝혔고, 이는 Microsoft Edge가 곧 Manifest V2 아키텍처로 도는
uBlock Origin과 다른 광고 차단 확장을 잠글 것이라는 소식에 대한 응답이다.

Edge가 Manifest V3로 옮겨 가면 광고 차단 확장은 웹 브라우징과 동영상 시청 중
발생하는 광고를 제대로 식별하고 차단하는 데 필요한 기능에 접근할 수 없게 된다.
Microsoft의 움직임은 놀랍지 않다 — Edge는 오늘날 대부분의 웹 브라우저(Opera,
Brave, Vivaldi, Samsung Browser 포함)를 구동하는
오픈소스 엔진 Chromium에 기반하며, Google이 Chrome/Chromium에서
Manifest V2에서 V3로의 이전을 시작했고 Edge가 그 뒤를 따르는 것이다.

그러나 Firefox는 Chromium에 기반하지 않은 몇 안 되는 브라우저 중 하나이고,
이제 uBlock Origin을 여전히 지원하는 유일한 주요 브라우저다.
기사는 다른 두 비Chromium 주요 브라우저인 Safari와
DuckDuckGo 모두 uBlock Origin을 지원하지 않는다고 덧붙인다.

## 분석

### 엔진이 정하는 광고 차단의 범위

기사가 전하는 사실은 단순하지만 그 구조는 깊다.
uBlock Origin의 운명이 브라우저의 선의가
아니라 브라우저 엔진의 통제권에 달려 있다는 것이다.

이 구조가 중요한 이유는 문제의 뿌리가 확장 자체가
아니라 엔진의 API에 있기 때문이다.
Manifest V3는 광고 차단 확장이 요청을
가로채 차단하는 데 필요한 `webRequestBlocking` 권한을 제거한다.
Chromium이 이 결정을 내리면 그 엔진 위에 세워진 모든 브라우저 — Chrome,
Edge, Opera, Brave, Vivaldi — 가 그 결정을 물려받는다.
Firefox가 예외인 유일한 이유는 그것이 Chromium이
아니라 자체 엔진(Gecko)을 쓰기 때문이며, 이는 광고
차단의 미래가 기술적 문제가 아니라 엔진 다양성의 문제임을 드러낸다.

이 구조를 한 HN 사용자가 확장의 원래 철학으로 되짚었다.
확장은 원래 “브라우저가 하고 싶어 하지 않는 것을 사용자가 하게 해 주는
방법”이었는데, 그 자유가 Google에게는 너무 과했고, 그래서
게이트가 있는 스토어를 만들고 API를 쓸모없게 파괴한 뒤, 그것을 정당화할 이유를
지어내 모두의 반대에도 밀어붙였고, 개구리는 서서히 삶겼다는 것이다.[^avaer]
이 재구성이 기사의 사실을 역사적 배신으로
읽는다 — 확장 시스템은 사용자에게 통제권을 주려고 존재했는데,
엔진 소유자가 그 통제권을 회수하는 데 확장 시스템 자체를 이용했다.

### “주요 브라우저”라는 표현

기사가 Firefox를 “마지막 주요 브라우저”로
규정한 것은 사실 서술이 아니라 프레임 선택이다.
Safari와 DuckDuckGo를 “지원하지 않는” 쪽에 넣고
Firefox를 고립된 수호자로 세우는 구도다.

이 프레임이 논조를 만드는 이유는 그것이 위기감을 조성하기 때문이다.
“마지막”이라는 단어는 uBlock Origin이 멸종 위기에 처했고
Firefox가 최후의 보루라는 서사를 만든다.
그러나 이 프레임은 정확하지 않을 수 있다.
한 HN 사용자는 기사가 “그냥 사실이 아니다”라며 반박했다 — Brave는
`brave://settings/extensions/v2`에서 uBlock Origin을 켤 수 있고(Brave가
호스팅하는 버전은 더 낫다), Helium은 uBlock Origin을 사전 설치해 오며,
Edge조차 아직 애드온 스토어에 uBlock Origin이 있다는 것이다.[^eahm]
이 반박은 “마지막 주요 브라우저”라는 프레임이 Manifest V2의
단계적 폐지를 실제보다 더 임박한 종말로 그린다는 것을 시사한다.

이 프레임의 과장이 기사의 신뢰성 문제를 낳는다.
현실은 이분법 — Firefox만 지원, 나머지는 폐지 — 이 아니라, 여러 Chromium
브라우저가 다양한 방식으로 Manifest V2 예외나 자체 우회를 제공하는 스펙트럼이다.
Brave는 uBlock을 위한 Manifest V2 옵트아웃을 두고[^vovavili],
uBlock Origin Lite는 Manifest V3에서도 상당 부분 광고를 차단한다.
기사가 이 스펙트럼을 “Firefox 대 나머지”로 단순화한 것은
위기감을 위한 것이며, 정확한 그림은 훨씬 복잡하다.

### uBlock 지원 너머의 Firefox

기사는 Firefox를 uBlock Origin 지원이라는 단일 기능으로 규정하지만, HN 논의는
Firefox의 값이 그 하나가 아니라 브라우저 생태계 전체의 건강에 있음을 드러낸다.

이 관점이 중요한 이유는 uBlock 지원이 원인이 아니라 증상이기 때문이다.
Firefox가 uBlock을 지원할 수 있는 것은 그것이 비Chromium 엔진이고
사용자 통제를 우선하는 철학을 갖기 때문이며, 그 철학은 다른 곳에서도 나타난다.
한 사용자는 Firefox가 탭·툴바·주소창·메뉴·간격을 커스터마이징하는
`userChrome.css` 같은 것을 지원하는 유일한 브라우저라고 짚었다.[^dadass]
다른 사용자는 Firefox가 uBlock을 지원할 뿐 아니라 매 업데이트마다 개발자가
스파이웨어나 멀웨어를 넣지 않았는지 코드를 검토하는
유일한 브라우저이며, 추천 확장은 “보안·기능·사용자 경험의 최고
기준을 충족하는 큐레이션된 확장”이라고 설명했다.[^GeekyBear]

이 관점이 기사의 프레임을 뒤집는다.
문제는 “어느 브라우저가 uBlock을 지원하는가”가
아니라 “어느 브라우저가 사용자를 위해 엔진을 통제하는가”다.
한 사용자가 Firefox가 탭 브라우징을 처음 도입한 것을 상기하며,
uBlock이 일급 기능은 아니지만 Firefox가 탭으로 얻었던 만큼의 관심을 광고
차단으로 만들 수 있으면 좋겠다고 한 것[^DavidPiper]이 이 값의 크기를 보여준다.
Firefox를 지키는 것은 uBlock 하나를 지키는 것이 아니라, 광고 회사가
소유하지 않은 엔진과 그 엔진이 대표하는 사용자 통제의 철학을 지키는 것이다.

## 비평

### “마지막”이라는 표현의 정확성

기사의 가장 큰 결함은 정확성을 극적 효과에 팔아넘긴 것이다.
“마지막 주요 브라우저”라는 제목은 클릭을 부르지만,
앞서 본 HN 사용자의 반박[^eahm]이 보여주듯 현실은 그렇게 이분법적이지 않다.

이 과장이 문제인 이유는 그것이 독자의 판단을 왜곡하기 때문이다.
기사를 읽은 사람은 “Firefox로 옮기지 않으면 광고 차단을 잃는다”고
결론짓겠지만, 실제로는 Brave의 Manifest V2 옵트아웃, Helium의 사전 설치,
uBlock Origin Lite, 그리고 Manifest V3용 비공식 포트 등 여러 선택지가 있다.
한 사용자가 uBlock-mv3라는 비공식 포트를 언급하며, 가장 큰 난제가
Manifest V3에서 `webRequestBlocking` 권한이 기업용 사이드로드 확장에만 제공되는
것이라고 짚은 것[^tech234a]은, 기술적 우회가 진행 중임을 보여준다.
기사가 이 스펙트럼을 지웠기 때문에,
독자는 실제보다 더 절박하고 더 단순한 그림을 받는다.

이 결함이 저널리즘의 구조적 문제를 드러낸다.
광고로 수익을 내는 매체가 광고 차단에 대해 위기 서사를 파는 것은 아이러니이며,
“마지막”이라는 프레임은 정보 전달보다 감정 동원에 봉사한다.
정확한 기사라면 “Manifest V3 이행으로 광고 차단의 방식이 바뀌고 있으며,
브라우저마다 대응이 다르다”가 됐어야 하지만, 그런 제목은 656점을 얻지 못한다.
기사의 사실 자체는 틀리지 않았지만 — Firefox가 완전한 uBlock Origin을 가장
온전히 지원하는 것은 맞다 — 그 사실을 감싼 프레임이 정확성보다 화제성을 택했다.

### 개인의 선택과 시장 구조

기사는 “Firefox를 쓰라”는 개인적 처방으로 흐르지만, 문제의 뿌리는 개인의
선택이 아니라 하나의 광고 회사가 브라우저 엔진을 지배하는 시장 구조다.

이 축소가 문제인 이유는 개인의 브라우저 이동이 구조를 바꾸지 못하기 때문이다.
한 HN 사용자가 정확히 짚었다 — “세계 최대 광고 회사 중 하나가 만든 브라우저로
모두가 옮긴 것이 애초에 나쁜 생각이었다”는 것이다.[^mikeocool]
다른 사용자는 이것을 역사적 패턴으로 확장했다 — 동료 개발자들이 “개발 도구가
더 좋다”, “더 빠르다”는 핑계로 Firefox에서 Chrome으로 옮길 때 고개를 저었으며,
Internet Explorer가 Microsoft의 불법 관행으로 웹의 95%를
차지했을 때 얼마나 끔찍했는지 기억한다고, 그런데 광고 회사 Google에게서
같은 행동을 보면서도 그들은 손목 한 번 맞지 않았다고 한 것이다.[^Gud]
이 관점은 문제를 개인의 취향이 아니라 독점의 재현으로 규정한다.

이 축소가 처방의 무력함을 낳는다.
Firefox의 시장 점유율이 계속 줄어드는 상황에서 — 한 웹 개발자가 Firefox 3부터
써 왔고 끝까지 함께하겠다면서도 점유율 하락이 우려된다고 한 것[^thrusong]처럼
— 개인들이 Firefox로 옮기는 것만으로는 Chromium의 지배를 뒤집기 어렵다.
IE의 독점이 깨진 것은 개인의 선택이 아니라 반독점 조치와
새로운 경쟁자(Chrome 자신!)의 등장 때문이었다.
기사가 구조적 원인을 다루지 않고 “Firefox를 쓰라”로 끝나는 것은,
웹의 재독점화라는 큰 문제를 개인의 소비 선택으로
축소해 진짜 해법 — 규제와 엔진 다양성 — 을 시야에서 지운다.

### 남아 있는 광고 차단 수단

기사의 위기 서사는 광고 차단이 곧 불가능해질 것처럼 그리지만,
HN 논의는 광고 차단을 유지하는 실질적 수단이 여전히 많음을 보여준다.

이 과장이 문제인 이유는 그것이 무력감을 조장하기 때문이다.
기사만 읽으면 “Firefox 아니면 끝”이라는 절망에 빠지지만,
실제로는 여러 저항의 층위가 존재한다.
한 사용자는 Manifest V3에서도 uBlock Origin Lite를 쓰면 광고가 거의
보이지 않는다고 했고[^hn_submit], 다른 사용자는 자기 확장을
직접 작성해 번들되지 않은 채로 Chrome에서 쓸 수 있다고 지적했다.[^deweywsu]
또 다른 사용자는 LLM으로 Chromium을 포크해 Manifest V2/blocking 웹 요청
지원을 다시 넣는 것이 이제 쉬워졌다며, “포크를 동기화 상태로
유지하기 너무 어렵다”던 반대 논거가 무너졌다고 봤다.[^zarzavat]

이 다층적 저항이 기사의 이분법을 반박한다.
광고 차단은 하나의 기능이 아니라 사용자와 플랫폼 사이의 지속적 군비 경쟁이며,
한쪽이 API를 막으면 다른 쪽이 새 우회를 찾는다.
한 사용자가 “내 광고 차단기는 내 차가운 시체의 손가락에서 빼앗아 가라,
90년대 말 수준의 광고 헛소리로 돌아가느니 숲속 오두막으로
이사하겠다”고 한 것[^firefax]은 이 저항의 결의를 보여준다.
기사가 이 군비 경쟁의 역동성을 “Firefox의 마지막 저항”으로 정지시킨 것은,
사용자에게 남은 실제 수단들 — 대안 브라우저,
Lite 버전, 자체 확장, 포크 — 을 가려 무력감만 남긴다.

## 인사이트

### 기능 하나를 없애는 조용한 방법

Google은 광고 차단을 금지하지 않았다.
확장 프로그램이 쓰던 API를 바꾸었을 뿐이다.
이유로는 보안과 성능이 제시되었고,
결과로 가장 강력한 차단기가 같은 방식으로 돌아갈 수 없게 되었다.

플랫폼에 기대는 제품이라면 이 방식을 기억할 만하다.
약관의 금지는 눈에 띄지만, 의존하던 기능의
형태가 바뀌는 일은 기술 공지 한 줄로 지나간다.
우리 제품이 반드시 필요로 하는 플랫폼의 기능이 무엇인지,
그것이 플랫폼 주인의 수입과 부딪치는지 적어 보면 어디가 약한지 보인다.
둘 다 해당하는 항목이 있다면 대안은 공지가 나오기 전에 준비해야 한다.

### 브라우저가 많아도 엔진은 하나

Edge, Opera, Brave, Vivaldi, Samsung Browser는 서로 경쟁한다.
모두 Chromium 위에 있기 때문에, 엔진의 결정 하나가 경쟁사 전부에 전해진다.
고를 수 있는 이름의 수와 실제로 다른 선택지의 수가 다르다.

이 구조는 브라우저에만 있지 않다.
여러 AI 서비스가 같은 모델을 쓰고, 여러 앱이 같은 클라우드 지역에 있다.
위험을 나누려고 업체를 둘 고를 때는 한 단계 아래를 물어야 한다.
두 업체가 같은 것에 기대고 있다면 이름만 둘인 셈이다.

### 갈라져 나올 수 있다는 가능성

zarzavat는 LLM 덕분에 Chromium을 포크해 옛 기능을
되살리는 일이 쉬워졌다고 보았다.[^zarzavat]
포크를 포기하게 만든 것은 처음 갈라지는 일이 아니라 매주 따라가는 일이었다.
그 반복 작업이야말로 기계가 잘할 수 있는 종류다.

실제로 포크가 성공하지 않더라도 가능성은 힘을 갖는다.
사용자가 떠날 수 있으면 엔진의 주인은 더 조심스럽게 결정한다.
다만 브라우저의 보안 패치는 늦으면 위험하므로, 기능을 되살리는 능력보다
며칠 안에 패치를 따라가는 꾸준함이 믿을 만한 포크인지 가르는 기준이 된다.

### 마지막 하나가 짊어지는 것

thrusong은 오래 써 온 사용자로서 Firefox의
점유율이 줄어드는 것을 걱정했다.[^thrusong]
점유율이 낮아지면 웹사이트는 Firefox에서 시험하지 않게 되고,
잘 안 되는 사이트가 늘면 사용자는 더 떠난다.
지원하겠다는 약속이 진심이어도 그 약속을 지킬 힘은 사용자 수에서 나온다.

system7rocks의 말처럼 Firefox 같은 브라우저가 더 많이 필요하다.[^system7rocks]
개인이 할 수 있는 일은 크지 않지만 없지는 않다.
웹을 만드는 사람이라면 테스트 목록에
Firefox를 남겨 두는 것이 기부보다 직접적인 도움이 될 수 있다.
다른 엔진에서도 돌아가는 사이트가
많아야 다른 엔진을 고르는 일이 희생이 아니게 된다.

### 사용자 편에 선 소프트웨어의 자리

광고를 막는 일은 취향의 문제처럼 보이지만
그 아래에는 내 컴퓨터에서 무엇이 실행될지 누가 정하느냐는 질문이 있다.
브라우저는 원래 사용자를 대신해 웹에 나가는 프로그램이었다.
만드는 회사가 웹에서 광고를 팔면 두 주인을 섬기게 된다.

앞으로 AI 에이전트가 사용자를 대신해 웹을 보게 되면 같은 질문이 더 커진다.
에이전트가 고른 상품이 나에게 좋은
것인지 만든 회사에 좋은 것인지 화면으로는 알 수 없다.
어떤 도구든 그 회사가 돈을 버는 방식을 먼저 알아보는
것이 가장 오래 쓸 수 있는 판단 기준이다.

## 참고

- [uBlock Origin과 Facebook 광고](ublock-facebook-ads.md)
- [Twitter 추천 알고리즘](../machine-learning/x-for-you-algorithm.md)
- [넓게 만들고 좁게 출하하기](../agentic-coding/build-wide-ship-narrow.md)

---

[^GeekyBear]: <https://news.ycombinator.com/item?id=49305222>

[^avaer]: <https://news.ycombinator.com/item?id=49305425>

[^eahm]: <https://news.ycombinator.com/item?id=49305807>

[^vovavili]: <https://news.ycombinator.com/item?id=49303590>

[^tech234a]: <https://news.ycombinator.com/item?id=49306267>

[^mikeocool]: <https://news.ycombinator.com/item?id=49306071>

[^Gud]: <https://news.ycombinator.com/item?id=49307703>

[^thrusong]: <https://news.ycombinator.com/item?id=49307303>

[^dadass]: <https://news.ycombinator.com/item?id=49307509>

[^DavidPiper]: <https://news.ycombinator.com/item?id=49306110>

[^hn_submit]: <https://news.ycombinator.com/item?id=49305556>

[^deweywsu]: <https://news.ycombinator.com/item?id=49305705>

[^zarzavat]: <https://news.ycombinator.com/item?id=49307610>

[^firefax]: <https://news.ycombinator.com/item?id=49306875>

[^system7rocks]: <https://news.ycombinator.com/item?id=49306202>
