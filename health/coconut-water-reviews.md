# Nate Wooding의 코코넛 워터 리뷰

원문: [How I Randomly Started Caring About Coconut Water — Nate Wooding](https://natewooding.com/blog/how-i-randomly-started-caring-about-coconut-water.html)

HN 토론: <https://news.ycombinator.com/item?id=50716851> (321점, 210개 댓글)

## 요약

Nate Wooding이 2026년 11월 25일에 올린 글이다.
그는 26세에 Trader Joe's 냉장 진열대에서
분홍색 코코넛 워터를 처음 마셔 보고 좋아하게 되었다.
성분표에는 코코넛 워터 하나뿐이었고, 맛은 꽃향과 방향성이 있고
약간 고소하면서 달았으며 깊이가 있었다고 한다.

글은 이 맛의 차이를 보존 방식으로 설명한다.
오렌지 주스는 섬세해서 향 성분이 열과 장기 보관에 분해되므로 냉장 진열대에 있고,
사과나 포도 주스는 튼튼해서 살균의 열을 견딘다는 것이다.
코코넛 워터도 식물학적으로 과즙이어서
pasteurization을 거치면 맛이 깨지는데, 2011년 전까지 미국 슈퍼마켓의
코코넛 워터는 거의 모두 pasteurization을 거쳤다고 한다.
그해 Harmless Harvest가 high pressure processing(HPP)으로 위생 처리한 “raw”
코코넛 워터를 내놓았고, 이것도 상온 보관이 되지 않아 냉장 진열대에 머문다.

15년이 지난 지금 비살균 코코넛 워터를 파는 회사는 소수이고,
가격은 일반 제품의 약 두 배이며 영양은 조금 더 낫다고 한다.
분홍색은 사과가 갈변하듯 산화로 생긴다.
어린 코코넛과 오래된 코코넛, 태국산과 베트남산의 차이가 느껴지고,
흙내가 나는 어두운 물과 또렷하고 밝은 물이 있어서
대부분 살균 제품으로 돌아가고 싶지 않아진다는 것이 그의 경험이다.

그는 브랜드를 순위 매기는 스프레드시트를 만들었고,
이를 vibe coding으로 공개 사이트로 만들어 리뷰 데이터베이스를 공개했다.
30개 브랜드의 40개 넘는 제품을 리뷰했고,
살균 제품은 거의 모두 비살균 제품보다 점수가 낮다고 한다.
현재 상위 셋은 Harmless Harvest, Nana's Farms, Kirkland(Costco 자체 상표)다.
방문자는 주당 수십 명이고, 웹 크롤러가 리뷰를 읽어 대중이
비살균 코코넛 워터를 시도하도록 슬쩍 유도해 주기를 바란다고 글은 맺는다.

## 분석

### 보존 방식으로 맛을 설명하는 논리

글의 중심 주장은 코코넛 워터의 맛이 가공 방식에 달려 있고,
열을 가하는 pasteurization은 맛을 해치며, HPP는 그것을 피한다는 것이다.
증거는 세 겹이다.
오렌지 주스라는 비유, 2011년 이후의 시장 역사, 저자 자신의 리뷰 점수다.

시장 역사는 외부 자료와 맞는다.
FoodNavigator-USA의 2015년 기사에서 Harmless Harvest의
공동 창업자는 미국에서 flash pasteurization 대신 HPP로
처리한 첫 raw 코코넛 워터를 자사가 냈다고 말했다.[^foodnavigator]
같은 기사에서 그는 16온스 한 병이 4~5달러에 팔려도
소비자는 품질이 체감되는 한 더 낸다고 했다.[^foodnavigator]

영양이 조금 낫다는 주장은 2019년 연구가 방향을 뒷받침한다.
중국 연구진은 HPP(500 MPa, 5분)와 HTST(72°C,
15초)로 처리한 코코넛 워터를 4°C에서 보관하며 비교했다.
HTST 처리군은 15일 뒤 아미노산의 51.54%와 단백질의 32.37%를 잃었고,
HPP 처리군은 25일 뒤에도 아미노산 76.85%와 단백질 76.76%를 유지했다.[^pmc]
훈련된 평가자 20명의 관능 평가에서는 처리하지 않은 신선한 코코넛 워터가 색,
향, 맛, 종합 점수에서 가장 높았고 HPP 처리군이 그다음이었으며
HTST 처리군은 향과 맛과 종합 점수가 낮았다.[^pmc]

amluto는 HN에서 pasteurization이 보관 문제라고 설명했다.
코코넛 워터에서는 여러 미생물이 자랄 수 있고, 코코넛을 연 뒤 들어갈 수 있는
미생물을 죽이는 것이 저장의 일부라는 것이다.[^amluto]

### 점수 체계와 데이터

저자의 사이트는 모든 코코넛 워터에 맛, 단맛, 바디,
상쾌함, 윤리의 다섯 항목을 10점 만점으로 매기고,
종합 점수는 평균이 아니라 제품 전체에 대한 개인적 평가로 둔다.[^guide]
사이트의 데이터 페이지가 보여 주는 44개 가운데 pasteurized는 33개로 평균
4.64점(중앙값 4.6), unpasteurized는 11개로 평균 7.23점(중앙값 7.8)이다.[^data]
종합 점수와 가장 강하게 움직이는 항목은 맛(상관계수 +0.90)이고,
윤리(+0.62)와 상쾌함(+0.53)이 그다음이다.[^data]
최고점은 Harmless Harvest Original의 8.1, 최저점은 O Organics의 2.4다.[^data]

### 분홍색과 품종의 어휘

글은 분홍색을 산화의 결과로 설명하고,
맛의 차이를 코코넛의 숙성도와 산지로 나눈다.
저자는 리뷰에서 태국의 nam hom 품종을 구체적으로 언급하며
제품을 그 품종과 연결한다.[^best]
그러나 같은 리뷰에서 Kirkland는 태국산이고 아마 nam hom이지만
품종이 밝혀져 있지 않다고 적는다.[^kirkland]
품종과 산지를 말하는 어휘는 풍부하지만
제품 표시에서 확인되는 정보는 이보다 적다는 뜻이다.

야자과(Arecaceae) 식물학자라고 밝힌 ceroxylon은 HN에서
Harmless가 HPP를 도입하던 때 분홍빛이 산화되어 상했다는 뜻이라고
주장하는 사람이 많았다고 적었다.[^ceroxylon]
그는 그럴 때마다 맛을 보았느냐고 되물었고, 코코넛은 망고나 아보카도처럼 품종이
다양한데 유럽과 미국 사람은 소수의 품종만 접한다고 덧붙였다.[^ceroxylon]

## 비평

### 점수 기준에 들어 있는 전제

평가 기준 페이지는 맛 항목을 설명하면서
탄산이 들어가거나 pasteurization을 거친 음료는 이 항목에서
비슷한 비탄산 제품보다 점수가 낮은 경향이 있다고 적는다.[^guide]
이 문장은 결과로 나와야 할 관찰을 기준표가 미리 말해 두는 꼴이다.
저자는 상표가 보이는 제품을 마시고 점수를 매기며, 종합 점수도 평균이
아니라 개인적 평가여서 맛 점수 안의 전제가 종합 순위에 그대로 이어진다.
분홍색이라는 시각 정보가 맛의 인상에
영향을 줄 가능성은 평가 방식에서 걸러지지 않는다.

spike021은 HN에서 Harmless Harvest를 마시면 분홍빛
때문인지 크랜베리에 가까운 맛이 난다고 적었다.[^spike021]
다른 상표의 캔 제품을 잔에 따르지 않고
마시면 그런 풍미가 느껴지지 않는다는 것이다.[^spike021]

### 표본 크기와 섞인 변수

pasteurized 33개에 비해 unpasteurized는 11개이고, 하위 집단도 작다.
유기농 19개는 평균 6.24점, 유기농이 아닌 25개는 4.58점이다.[^data]
첨가당이 없는 24개는 평균 6.0점, 있는 20개는 4.38점이고,
공정무역 5개는 평균 7.48점, 아닌 39개는 5.02점이다.[^data]
비살균 제품 상당수가 유기농이고 첨가당이 없는 제품이라면,
점수 차이 가운데 얼마가 가공 방식의 몫인지 이 표만으로는 가를 수 없다.

윤리 항목이 종합 점수와 +0.62의 상관을 보이는 것도 같은 문제를 보여 준다.[^data]
종합 점수는 맛만의 순위가 아니고 소싱 정보를 공개하는 정도까지 섞인다.
같은 상표 안에서 비교할 수 있는 쌍은 하나뿐이다.
Zico Pure(비살균, 유기농)는 6.9점이고 Zico Natural 100%(pasteurized)는 6.6점으로
차이가 0.3점이어서, 두 집단 평균의 차이 2.59점보다 훨씬 작다.[^best][^data]

스레드를 올린 mcbobgorge는 HN에서 동네 상점의 Copra가
늘 일부 얼어 있어 맛에 나쁜 영향을 주는 것 같다고 적었다.[^mcbobgorge]
같은 제품도 매장의 보관 상태에 따라 맛이 달라진다면,
제품 하나의 점수는 한 번 산 개체의 상태까지 반영한다.

### 신선한 코코넛이라는 기준점

글이 비교하는 대상은 포장된 제품뿐이고, 갓 딴 코코넛은 비교에 들어 있지 않다.
앞에서 본 연구에서도 처리하지 않은 신선한 코코넛 워터가
HPP 처리군보다 높게 평가되었다.[^pmc]
따라서 HPP 제품의 순위를 말하는 것은 포장 제품 안의 서열이며,
이 서열이 신선한 물에 얼마나 가까운지는 별개의 질문이다.
글이 raw라고 부르는 제품도 HPP를 거친 것이어서
문자 그대로의 생물(生物)은 아니다.

shoo는 HN에서 올해 초 Guardian이 호주 슈퍼마켓의
코코넛 워터 18종을 평가했다고 전했다.
평가자 여덟 명 가운데 한 명을 뺀 모두에게 블라인드 시음이었고,
갓 연 코코넛이 포장 제품 18종보다 모두 높은 점수를 받았다는 것이다.[^shoo]
crazygringo는 코코넛에서 바로 마시는 물은 기복이 크다고 했다.
좋을 때는 아주 좋지만 나쁠 때는 오래된 맹물 맛이고,
포장 제품은 수천 개의 코코넛을 섞어 일관성을 얻는다는 것이다.[^crazygringo]
harias는 인도에서는 UHT 처리 후 환원한 제품(Storia)이 가장 낫다고
느꼈고, 어린 생 코코넛은 구하기 쉬웠지만
병 제품만큼 맛있지 않으며 맛이 들쭉날쭉했다고 적었다.[^harias]

### 주스 비유의 범위

글은 오렌지 주스는 냉장하고 사과와 포도 주스는
상온에 둔다는 것을 보존 방식 차이로 설명한다.
이 비유는 진열 방식이 나라마다 다르다는 점과 냉장 주스가
모두 신선한 것은 아니라는 점에서 한계가 있다.
냉장 진열과 비살균을 같은 것으로 놓으면
비유가 코코넛 워터의 논리를 대신 증명하는 것처럼 읽히기 쉽다.

hnlmorg는 HN에서 글의 도입 질문이 미국 사정이 아니냐고 물었다.
자신이 사는 곳에서는 사과 주스가 분명히 냉장되어 있고 포도 주스는 거의 보이지
않아서, grape juice가 와인을 가리키는 속어로 쓰일 정도라는 것이다.[^hnlmorg]
cogman10은 가장 좋은 오렌지 주스가 직접 짠 것이고
그다음이 냉동 농축액이며, 냉장 오렌지 주스는 빛과 온도 때문에
이미 맛이 흐려져 가장 못하다고 적었다.[^cogman10]

## 인사이트

### 같은 상표 안의 상품 변형

Kirkland가 3위라는 순위는 저자가 마신 14온스 냉장 병 제품의 점수다.[^kirkland]
같은 상표를 단 상품이 냉장 병과 상온 포장으로 나뉘어 팔린다면,
상표 이름만 보고 산 제품은 순위의 근거가 된 제품과 다른 것일 수 있다.
순위를 활용하려면 상표가 아니라 포장 형태와 보관 온도까지 확인해야 하고,
이 점은 사이트가 제품마다 달아 둔 태그가 정확히 담고 있다.

astura는 HN에서 Costco가 Kirkland 코코넛 워터를 두 종류로 판다고 적었다.
냉장 보관하는 HPP 제품과 상온 보관하는 pasteurized 제품이라는 것이다.[^astura]

### 한 사람의 점수가 일반 추천이 되는 경로

저자는 웹 크롤러가 리뷰를 읽어 대중을 슬쩍 유도해 주기를 바란다고 적는다.
한 사람이 상표가 보이는 상태에서 매긴 44개 점수가 크롤러를 거쳐 일반적 추천의
근거가 되면, 표본의 한계와 기준표의 전제가 설명 없이 사라진 채 순위만 남는다.
글이 스스로 방문자를 주당 수십 명이라고 밝히는 것은 이 경로가 아직 약하다는
뜻이지만, 경로가 열려 있다는 사실은 달라지지 않는다.

### 맛을 가르는 관찰 설계

비살균이 맛의 원인인지는 설계를 바꾸면 가를 수 있다.
같은 원료와 같은 산지의 제품을 가공 방식만 다르게 짝지어,
불투명한 컵에 따라 상표와 색을 가리고, 첨가당이 없는 것끼리 비교하는 방식이다.
2019년 연구는 훈련된 평가자 20명이 처리군을 맛보는 방식을 썼고,[^pmc]
저자의 리뷰는 한 사람이 시중 제품을 맛보는 방식이어서 두 접근은 서로를 보완한다.
짝지은 비교에서 차이가 0.3점 수준으로 줄어들면 비살균의
효과는 가공 방식이 아니라 같이 따라오는 속성의 몫이라는 결론으로 기운다.

---

[^foodnavigator]: FoodNavigator-USA, [Harmless Harvest raw coconut water: We’re not competing with Vita Coco or Zico](https://www.foodnavigator.com/Article/2015/01/06/Harmless-Harvest-raw-coconut-water-We-re-not-competing-with-Vita-Coco/), 2015-01-06

[^pmc]: Food Science & Nutrition, [Comparison of the quality attributes of coconut waters by high‐pressure processing and high‐temperature short time during the refrigerated storage](https://pmc.ncbi.nlm.nih.gov/articles/PMC6475728/), 2019-03-25

[^data]: Nate Wooding, [Coconut Water Ratings Data — Nate Wooding](https://natewooding.com/coconut-water-data.html)

[^guide]: Nate Wooding, [Rating Guide: How Coconut Water Is Scored — Nate Wooding](https://natewooding.com/rating-guide.html)

[^best]: Nate Wooding, [The Best Coconut Water — Nate Wooding](https://natewooding.com/best-coconut-water.html)

[^kirkland]: Nate Wooding, [Kirkland Signature Organic Coconut Water Review (7.9/10) — Nate Wooding](https://natewooding.com/reviews/kirkland-organic.html)

[^amluto]: <https://news.ycombinator.com/item?id=50786559>

[^ceroxylon]: <https://news.ycombinator.com/item?id=50789213>

[^spike021]: <https://news.ycombinator.com/item?id=50786586>

[^mcbobgorge]: <https://news.ycombinator.com/item?id=50787013>

[^shoo]: <https://news.ycombinator.com/item?id=50789407>

[^crazygringo]: <https://news.ycombinator.com/item?id=50788809>

[^harias]: <https://news.ycombinator.com/item?id=50786714>

[^hnlmorg]: <https://news.ycombinator.com/item?id=50785941>

[^cogman10]: <https://news.ycombinator.com/item?id=50786475>

[^astura]: <https://news.ycombinator.com/item?id=50788614>
