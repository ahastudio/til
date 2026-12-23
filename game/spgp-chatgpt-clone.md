# SPGP 인디 게임 AI 복제 사건

원문: [챗GPT로 인디 게임을 20분 만에 복제한 이용자, “AI에 반대하는 개발자에게 교훈을 주려 했다”](https://kr.ign.com/spgp-super-polygon-grand-prix/16138/caesgptro-indi-geimeul-20bun-mane-bogjehan-iyongja-aie-bandaehaneun-gaebaljaege-gyohuneul-juryeo-hae)

HN 토론: <https://news.ycombinator.com/item?id=50979301> (91점, 100개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50996510> (28점, 14개 댓글)

## 요약

IGN Korea가 2026년 12월 22일에 실은 이 기사는
1인 개발자 Rozz Games의 레이싱 게임이 ChatGPT로 복제된 사건을 다룬다.
게임의 이름은 SPGP Super Polygon Grand Prix이고,
low poly 그래픽으로 만든 복고풍 레이싱 게임이다.
Rozz Games는 이 게임을 5년 동안 만들었고,
2024년부터 Steam에서 early access로 팔고 있다.
12월 14일에는 플레이 영상을 올리면서
AI 도구 없이 전통적인 방식으로 완성하겠다고 밝혔다.

이 게시물을 본 drhalto라는 이용자가 영상을
ChatGPT에 넣어 비슷한 게임을 만들고 GitHub에 무료로 올렸다.
Rozz Games에 따르면 이 이용자는 20분이면 만드는
것에 왜 5년을 낭비했느냐는 메시지를 직접 보냈다.
복제 게임에는 트랙 48개 중 3개, 차량 75종 중 4종만 있었고 날씨 시스템은 없었다.
물리 엔진과 상대 차량의 움직임도 엉망이었다는 것이 Rozz Games의 설명이다.

비판이 쏟아지자 drhalto는 LinkedIn에 입장문을 올렸고, 기사는 그 전문을 싣는다.
입장문에 따르면 사용한 재료는 8초 분량의 영상뿐이고,
원작의 파일이나 소스 코드는 쓰지 않았다.
생성에는 약 30분과 토큰 비용 4.62달러가 들었으며,
만든 사람은 결과물을 한 번도 실행해 보지 않았다.
목적은 돈이나 복제가 아니라, 도구가 있는데도
5년을 들이는 일이 출시 전략으로 알맞지 않다는 점을 보이는 것이었다고 한다.
논의를 일으키는 목적을 이루었으므로 GitHub의 게임은 지웠다고 덧붙인다.
개인정보가 퍼지는 피해를 입었다는 호소도 들어 있다.

Rozz Games는 피해를 알린 뒤 모욕적인 말을 많이 들었다고 밝혔다.
2027년 1월 말에 1.0 버전을 내고
2월에 게임 업계를 떠날 계획이며, 게임의 사후 지원은 이어 간다.
홍보를 위한 연출이라는 의심에는, 조롱하려고
게임을 복제했다는 사실에 깊이 우울했을 뿐이라고 답했다.

기사는 이 일을 업계 전체의 흐름에 놓는다.
일부 인디 개발자는 정식 출시 전까지 게임을 공개하지 않겠다고 말한다.
Anthropic은 10월 말 Claude가 기존 게임을 복제하지 않도록
유도하는 업데이트를 냈다.
Valve는 2027년 2월의 Steam Next Fest를 취소했다.

## 분석

### 같은 사건의 두 가지 시간

이 사건은 5년과 20분이라는 두 숫자의 대비로 퍼졌다.
그러나 두 숫자는 서로 다른 일을 잰 것이다.
5년은 어떤 게임을 만들지 정하고, 만들고, 고치는 데 든 시간이다.
20분은 이미 정해진 결과의 겉모습을 영상에서 읽어 비슷하게 그리는 데 든 시간이다.

HN의 signaltech는 이 차이를 가장 분명하게 설명한다.
1인 개발의 시간 대부분은 코드를 치는 데 들지 않는다.
나쁜 아이디어 수십 개를 거치고, 조작감을 다듬고,
무엇이 재미있는지 알아내는 데 든다.
그래서 완성된 목표를 베끼는 비용은 그 목표를 찾는
비용보다 언제나 훨씬 싸다.[^signaltech]
awfulneutral도 복제하는 쪽은 수많은 결정과
버려진 갈림길을 통째로 건너뛴다고 적었다.[^awfulneutral]

### 영상에 찍히지 않는 작업

복제 게임이 빠뜨린 것들은 우연히 고른 목록이 아니다.
low poly 화풍과 레이싱이라는 장르는 8초 영상에 다 나온다.
물리 엔진의 반응, 상대 차량의 판단, 트랙 48개의 구성은 거의 나오지 않는다.

SPGP의 Steam 업데이트 기록을 보면 최근 작업이
바로 이 보이지 않는 쪽에 몰려 있다.
12월 10일의 0.995 버전은 모든 차량의 조작을 차종별로 다시 조정하고
변속기를 새로 만들었다.[^steam-995]
12월 17일의 0.996 버전은 드리프트를 끝내는 동작을 부드럽게 하고,
충돌 판정과 상대 차량의 움직임을 고쳤다.[^steam-996]
두 버전 모두 이용자 의견에 고마움을 표하며 시작한다.
이 게임의 마지막 단계는 새 요소를 더하는 일보다,
사람이 몰아 보고 어색하다고 한 부분을 고치는 일에 가깝다.

HN의 benoau는 AI가 무엇이 어색하고
무엇이 빠졌는지 느끼지 못하므로 이런 반복 작업을 할 수 없다고 본다.
다만 그 결과로 나온 떨어지는 품질을 기업들이
기꺼이 받아들인다는 점을 함께 지적한다.[^benoau]

### 업계를 떠나는 이유

사건을 전한 여러 매체의 제목만 읽으면 복제 게임이
원작의 시장을 빼앗아 개발자가 떠나는 것처럼 보인다.
기사의 내용은 다르다.
Rozz Games가 든 이유는 조롱하려고
게임을 복제했다는 사실과 그 뒤에 이어진 괴롭힘이다.
Dexerto의 보도에서도 이번 주 내내 개발 대신 법적인 일을
처리했고, 이제 재미가 없다고 말한다.[^dexerto]
Tom's Hardware는 AI로 똑같이 만들 수 있다는
메시지가 밤낮으로 왔다는 말을 전한다.[^toms]

HN에서도 이 구분을 짚은 사람들이 있다.
sottol은 진짜 문제가 상업성이 아니라 괴롭힘,
그리고 남의 노력을 깎아내리는 태도라고 적었다.[^sottol]
ZeroTier를 만든 api는 이런 일이 AI 이전부터 있었다고 말한다.
공개된 곳에서 작업을 나누던 사람들이 공격에 지쳐 물러나는 흐름의 연장이며,
AI로 복제한 뒤 원작자를 조롱하는 것은 그 새로운 형태라는 것이다.[^api]

## 비평

### 실행하지 않은 결과물로 세운 주장

입장문의 핵심은 5년이라는 개발 기간이 시장에
내놓는 전략으로 비효율적이라는 것이다.
이 주장을 뒷받침하려면 짧게 만든 게임이 비슷한 구실을 한다는 증거가 필요하다.
그런데 입장문은 게임이 어떻게 플레이되는지 실행해 본 적도 없다고 말한다.
이 말은 노력이 들지 않았음을 강조하려고 꺼낸 것이지만,
동시에 결과물의 품질을 모른다는 뜻이 된다.
증명된 것은 비슷해 보이는 물건을 30분에 만들 수 있다는 사실까지다.

비교 대상도 맞지 않는다.
SPGP는 9.99달러에 팔리는 상품이고,
복제 게임은 팔 생각 없이 올렸다가 지운 시연물이다.
출시 전략을 비교하려면 고객이 돈을 내고
계속 하는지를 봐야 하는데, 복제 게임은 그 단계에 가지 않았다.

### 목적과 방법의 어긋남

입장문은 AI를 이해하도록 돕는 것이 자신의 일이고,
논의를 일으키는 것이 목적이었다고 설명한다.
짧은 시간에 low poly 레이싱 게임이 나온다는 점을
보이는 데에는 특정 개발자의 영상이 필요하지 않다.
장르와 화풍만 적어도 같은 시연이 된다.
AI를 쓰지 않겠다고 밝힌 사람의 영상을 고르고
그 사람에게 직접 메시지를 보낸 순간, 시연은 특정인을 겨냥한 행동이 되었다.

도구를 다룰 줄 알아야 취업할 수 있다는 조언 자체에는 일리가 있다.
그러나 그것은 직업을 구하는 학생에게 맞는 말이다.
Rozz Games는 자신의 게임을 어떤 방식으로
만들지 스스로 정한 사람이므로 그 조언의 대상이 아니다.

### 한쪽 진술에 기댄 숫자

제목의 20분은 Rozz Games가 받았다고 전한 메시지에서 나온 숫자다.
기사에 실린 입장문은 약 30분이라고 말한다.
비용도 입장문은 4.62달러인데,
Rozz Games는 Bluesky에서 11달러라고 했다.[^dexerto]
차량 수는 기사가 75종, Dexerto가 20종으로 적는다.[^dexerto]
기사는 이런 차이를 설명하지 않는다.

20분이든 30분이든 결론이 크게 바뀌지는 않는다.
다만 제목은 Rozz Games가 전한 쪽을 골랐고,
그 숫자가 사건 전체를 대표하게 되었다.
복제 게임의 완성도에 관한 설명도 모두 피해를 호소한 쪽의 말이다.
두 게임의 영상을 비교한 HN의 drdaeman은 닮은 분위기의
다른 게임일 뿐 눈에 띄게 가져온 것은 없다고 평가했다.[^drdaeman]
반대로 jayd16은 그림 한 장을 주고 똑같이 그리게 한 것과 같다고 본다.[^jayd16]
무엇이 얼마나 같은지를 따지는 대목이 기사에는 없어서,
독자는 복제라는 말의 범위를 판단하기 어렵다.

### 배경 설명에서 빠진 맥락

기사는 AI 생성 게임이 급증해 Valve가 Steam Next Fest를 취소해야 했다고 단정한다.
Valve의 공지가 든 이유는 게임과 체험판이 늘어 심사가 밀린 것, 행사에서
게임을 보여 주는 방식을 손봐야 하는 것, 신규 개발사 등록이 늦어지는 것이다.
공지는 AI를 언급하지 않았다.[^shacknews]
AI가 원인이라는 해석은 그럴듯하지만, 해석이라고 밝혀야 한다.

Claude의 규칙도 그 뒤에 한 번 바뀌었다.
처음 규칙은 게임 방식을 설명하려고 기존 게임의 이름을 든 요청까지 막았다.
이후 Claude Code 2.1.317에서 이름을 드는 것은 허용하고, 복제를 요청하면
비슷한 장르의 독창적인 게임을 제안하도록 고쳤다.[^toms-claude]
이 경과를 알아야 복제를 막는 규칙이
정상적인 개발까지 막기 쉽다는 어려움이 보인다.

## 인사이트

### 공개의 비용이 바뀐 인디 게임 홍보

인디 게임은 오랫동안 만드는 과정을 보여 주며 관심을 모았다.
짧은 영상이 퍼지면 관심 있는 사람이 모이고,
그 관심이 출시까지 이어지기를 기대하는 방식이다.
이 방식은 영상을 본 사람이 같은 것을 곧바로 만들 수 없다는 조건 위에서 돌아갔다.

이번 사건의 재료는 8초 영상 하나였다.
HN의 mryijum은 인디 배급사들에게 들은 이야기를 전한다.
영상이 아직 화제인 동안 누군가 그것으로 게임을
만들어 관심을 먼저 가져가는 일이 생긴다는 것이다.
복제한 게임이 형편없어도 원작이 받을 기대는 이미 꺾인다.[^mryijum]

그렇다고 숨기는 쪽이 안전한 것도 아니다.
SPGP의 최근 업데이트는 먼저 해 본 이용자의 의견으로 만들어졌다.
출시 전까지 공개하지 않으면 복제의 위험과 함께 이 의견도 사라진다.
큰 회사는 내부 시험으로 이를 메우지만 1인 개발자에게는 그럴 사람이 없다.
따라서 공개를 피하는 분위기가 굳어지면 가장 작은 개발자가 가장 큰 손해를 본다.

### 겉모습이 아닌 곳으로 옮겨 가는 차별점

영상만으로 겉모습을 흉내 내기 쉬워지면,
화풍과 장르의 조합은 더 이상 게임을 지켜 주지 못한다.
남는 것은 영상에 찍히지 않는 부분이다.
조작감, 난이도의 흐름, 이용자와 주고받으며 쌓은 수정이 여기에 든다.

문제는 이 부분이 상점 페이지에서도 잘 보이지 않는다는 데 있다.
복제하기 어려운 가치는 알리기도 어렵다.
이용자는 돈을 내기 전에 영상과 그림으로 두 게임을 비교하는데,
바로 그 자리에서 둘은 가장 비슷해 보인다.
이 때문에 체험판과 평가, 개발 기록처럼 직접 해 보거나 시간이
쌓여야 생기는 증거가 전보다 중요해진다.

그래픽 디자인 일을 해 온 HN의 Unproven4275는 남이 전체 분위기를
가져가는 일은 AI 이전에도 흔했다고 말한다.
그래서 흉내는 낼 수 있어도 자신만큼 잘 해내기 어려운 것을
만드는 일이 늘 관건이었다는 것이다.[^Unproven4275]

### 법과 모델 규칙이 닿지 않는 자리

Rozz Games는 다른 인디 개발자들에게 법과 제도의
변화를 함께 요구하자고 호소했다.[^dexerto]
이 사건은 그 요구가 무엇을 겨냥해야 하는지 묻게 한다.
입장문대로라면 원작의 파일도 코드도 쓰지 않았고,
팔지도 않았으며, 게임은 이미 지워졌다.
복제물을 내리게 하는 절차가 완벽하게 작동해도 결과는 지금과 같다.

모델 제공사의 규칙도 비슷한 한계가 있다.
기사가 옮긴 요청문에는 SPGP라는 이름이 없다.
직접 만든 asset으로 low poly 레이싱 게임을 만들어 달라는 말뿐이고,
원작과의 관계는 함께 넣은 영상에만 있다.
글만 보면 독창적인 게임을 만들려는 사람의 요청과 구별되지 않는다.

개발자를 떠나게 한 것은 파일보다 조롱과 뒤이은 메시지였다.
그 부분은 저작권보다 괴롭힘에 대한 대응의 문제이고,
책임도 모델보다 메시지가 오간 플랫폼 쪽에 가깝다.
drhalto 역시 신상이 퍼지는 피해를 호소했다.
어느 쪽 주장이 옳은지와 상관없이,
사람을 겨냥하는 방식은 양쪽 모두에게 피해를 남겼다.

### 만드는 이유를 묻는 질문

20분이면 되는데 왜 5년을 썼느냐는 물음은 게임을 결과물로만 본다.
이 관점에서는 같은 결과에 더 적은 시간을 쓰는 쪽이 언제나 옳다.
그러나 Rozz Games는 AI를 쓰지 않는 과정 자체를 게임을 소개하는 말로 내세웠다.
손으로 만든 물건의 값에 만든 방식이 들어가는 것과 같은 이치다.

HN의 tayo42는 5년을 쓴다면 재미나 보람 같은 이유가 있어야 하며,
이런 게임이 큰돈을 버는 일은 드물다고 말한다.[^tayo42]
여기에 jayd16은 이번 일이 바로 그 이유를 무너뜨렸다고 답한다.
만드는 즐거움으로 버티던 사람에게 돌아온 것이
괴롭힘이라면 보람은 남지 않는다.[^jayd16-reply]
이 답은 AI가 인디 개발에 미치는 영향을 매출만으로 잴 수 없음을 보여 준다.
복제 게임이 한 장도 팔리지 않아도,
만드는 사람이 계속할 이유를 잃으면 다음 게임은 나오지 않는다.

---

[^signaltech]: <https://news.ycombinator.com/item?id=50996648>

[^awfulneutral]: <https://news.ycombinator.com/item?id=50980559>

[^steam-995]: Steam, [V.995 Now Live](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1851729137116114), 2026-12-10

[^steam-996]: Steam, [v0.996 is Now Live](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1852363463733473), 2026-12-17

[^benoau]: <https://news.ycombinator.com/item?id=50979950>

[^dexerto]: Dexerto, [Indie dev quitting games after ChatGPT used to clone his game in 20 minutes](https://www.dexerto.com/gaming/indie-dev-quitting-games-after-chatgpt-used-to-clone-his-game-in-20-minutes-3438299/), 2026-12-20

[^toms]: Tom's Hardware, [Indie dev quits game development after $11 ChatGPT clone copies half-decade labor of love in 20 minutes](https://www.tomshardware.com/tech-industry/artificial-intelligence/indie-dev-quits-game-development-after-usd11-chatgpt-clone-copies-half-decade-labor-of-love-in-20-minutes-rozz-games-also-complains-of-abuse-and-threats-from-the-vibe-coding-community), 2026-12-21

[^sottol]: <https://news.ycombinator.com/item?id=50981082>

[^api]: <https://news.ycombinator.com/item?id=50979588>

[^drdaeman]: <https://news.ycombinator.com/item?id=50980858>

[^jayd16]: <https://news.ycombinator.com/item?id=50993001>

[^shacknews]: Shacknews, [Valve cancels February 2027 Steam Next Fest to improve future events](https://www.shacknews.com/article/151510/steam-next-fest-feb-2027-canceled), 2026-11-30

[^toms-claude]: Tom's Hardware, [Anthropic loosens Claude's game cloning ban — AI will now offer to build original games in the requested genre](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-loosens-game-restrictions-claude-will-now-offer-to-build-original-game-in-same-genre-if-asked-to-copy), 2026-11-05

[^mryijum]: <https://news.ycombinator.com/item?id=50980707>

[^Unproven4275]: <https://news.ycombinator.com/item?id=50998389>

[^tayo42]: <https://news.ycombinator.com/item?id=50980534>

[^jayd16-reply]: <https://news.ycombinator.com/item?id=50993061>
