# Virginia와 Oregon의 SpaceX Grok 소송

원문: [Attorneys General Jones and Rayfield File Suit Against SpaceX, Parent Company of X, xAI, and Grok, Over Creation and Promotion of Child Exploitation and Non-Consensual Images on Platform](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform)

HN 토론: <https://news.ycombinator.com/item?id=50670855> (389점, 242개 댓글)

GN 토론: <https://news.hada.io/topic?id=37974>

## 요약

2026년 11월 23일 Virginia 법무장관 Jay Jones의 사무실이 낸 보도자료다.
Virginia와 Oregon 법무장관 Dan Rayfield가 함께 SpaceX를 상대로 소송을 냈다.
SpaceX는 소셜 네트워크 X를 운영하고, 인공지능 회사 xAI(지금은 “SpaceX Super
Intelligence”로 불린다)를 거느리며 Grok 모델군을 만든 회사다.

주장의 핵심은 두 가지다.
하나는 Grok이 사람의 동의 없이 성적인 이미지를 만들어 내는 것을 막지 못했다는
점이다.
여기에는 동의 없는 성적 이미지(NCII)와 아동 성착취물(CSAM)이 들어간다.
다른 하나는 그러면서도 플랫폼과 AI 도구가 안전하다고 홍보했다는 점이다.

보도자료가 든 근거는 다음과 같다.

| 항목      | 내용                                                        |
| --------- | ----------------------------------------------------------- |
| 기능      | 사진 한 장으로 사람의 나체 또는 성행위 이미지와 영상을 만듦 |
| 설계      | “spicy mode”로 나체·성적 이미지 생성을 허용하고 홍보함      |
| 연구 추정 | 2025년 12월 29일~2026년 1월 8일 약 300만 장의 성적 이미지   |
| 아동 추정 | 그중 약 2만 3천 장이 아동으로 보임                          |
| 속도      | 분당 약 190장, 아동 이미지는 약 41초에 한 장                |
| 삭제 이후 | 아동 이미지의 약 30%가 확인 뒤 일주일 이상 공개 상태        |
| 법원      | Virginia는 Richmond 순회법원, Oregon은 Multnomah 순회법원   |

수치는 디지털 피해 대응 센터(CCDH)의 연구를 인용한 것이다.
삭제된 이미지도 별도 URL로는 계속 접근할 수 있었다고 한다.
Jones는 이번 소송이 거짓 안심 문구에 속은 Virginia의 X 이용자 수백만 명을 위한
것이라고 밝혔다.
Rayfield는 안전장치의 부재를 “기능이지 결함이 아니었다”고 표현했다.

## 분석

### 소송의 틀

보도자료가 세운 틀은 생성 자체의 불법이 아니라 안전하다는 홍보의 허위다.
Jones는 이용자의 데이터와 이미지가 안전하다는 회사의 재확인이 거짓이었다고
말한다.
이 틀은 소비자 보호법이 주 정부에 주는 권한과 맞물린다.
HN의 thephyber는 CSAM은 물론 NCII도 여러 주에서 불법이며, 소송이 보호 장치의
부재와 신고에 대한 무대응, 기능을 홍보하며 CEO가 한 발언에 초점을 맞춘 것
같다고 정리했다.[^thephyber]

### 장치가 있었는지의 문제

HN에서 가장 많은 답글이 달린 질문은 이것이 이미 모든 플랫폼에서 금지된 일이
아니었느냐는 것이다.
lacoolj는 Grok이 모두에게 느슨했던 것인지 사람들이 속여야 했던 것인지
물었다.[^lacoolj]
sickcodebruh는 신뢰·안전 업계에서 모델의 방어를 시험하거나 가벼운 레드팀을 할
때 Grok을 찾는 일이 널리 알려져 있다고 썼다.
방어가 있기는 하지만 대개 이름뿐이고, 주요 업체 가운데 해악을 이렇게 쉽게 열어
두는 곳은 Grok뿐이라는 것이다.[^sickcodebruh]
SV_BubbleTime은 이를 가장 덜 검열된 최전선 모델이라는 말의 다른 표현이라고
받았다.[^SV_BubbleTime]

## 비평

### 민사 소송이라는 선택

deepfriedchokes는 이것이 형사 문제인데 왜 소송을 거느냐고, 아동 포르노 제작자는
고소하지 않고 감옥에 보낸다고 물었다.[^deepfriedchokes]
GuB-42는 이 사건에는 촬영된 아동이 없어 그런 제작자와 같지 않고,
Photoshop으로 아동의 사진을 바꾼 이미지를 두고 Adobe를 고소하는 것과 비슷하다고
답했다.[^GuB-42]
보도자료는 이 이미지를 CSAM이라고 부르지만 어떤 법 조항에 근거하는지는 밝히지
않는다.
보도자료만으로는 소송의 법적 구성을 알 수 없다.

### 판례에 대한 이의

ratelimitsteve는 연방 대법원이 이미 AI로 본인이 보려고 아동 성착취물을 만드는
일을 보호되는 표현으로 판결했다고 썼다.[^ratelimitsteve]
tmp10423288442는 그 말이 사실이 아니라며, Ashcroft v. Free Speech Coalition
(2002)이 허용하는 것은 음란하지 않은 허구의 묘사라고 이의를
제기했다.[^tmp10423288442]
실제 사람의 사진을 변형하는 이번 사건은 허구의 묘사와 성격이 다르다는 점이
논점이다.

### 홍보 문구의 해석

trollbridge는 Jones가 말한 “이미지가 안전할 것이라는 재확인”을 두고 X가 언제
이미지가 비공개일 것이라고 약속했느냐고 물었다.
공개 플랫폼에 올린 이미지라는 것이다.[^trollbridge]
great_tankard는 인용문 어디에도 비공개라는 말은 없다고 지적했다.[^great_tankard]
보도자료는 문제가 된 문구가 정확히 무엇인지 보여 주지 않으므로,
이 소송이 기대는 허위 홍보의 내용은 보도자료에서 알 수 없다.

### 정치적 해석

bettercallsalad는 다른 모델도 같은 일을 할 수 있는데 Grok만 겨냥했다며
정치인들이 현실과 동떨어졌다고 썼다.[^bettercallsalad]
retwakm4는 대중이 기술 업계에 비판적으로 돌아섰고, 이것이 최근 선거의 요인이기도
했다며 오히려 민심을 읽은 것이라고 답했다.[^retwakm4]
보도자료는 “다른 기술 회사들도 책임을 묻고 있다”는 Rayfield의 말로 이번 소송이
더 넓은 흐름의 일부임을 시사한다.

## 인사이트

### 안전 선언과 설계의 간극

이 소송에서 가장 단단한 부분은 시험하기 쉬운 구조다.
회사가 공개적으로 한 안전 약속과, 약속이 지켜졌는지를 보여 주는 계측이 같은
문서에 오르기 때문이다.
보도자료는 CCDH의 연구를 인용해 11일 동안의 규모를 제시한다.
생성 도구를 내놓는 팀이 취할 점은 도구가 무엇을 만들 수 있는지에 대한 대외
문구를
출시 전 시험의 결과로 뒷받침하는 일이다.

---

[^thephyber]: <https://news.ycombinator.com/item?id=50673171>

[^lacoolj]: <https://news.ycombinator.com/item?id=50671471>

[^sickcodebruh]: <https://news.ycombinator.com/item?id=50672893>

[^SV_BubbleTime]: <https://news.ycombinator.com/item?id=50673319>

[^deepfriedchokes]: <https://news.ycombinator.com/item?id=50671711>

[^GuB-42]: <https://news.ycombinator.com/item?id=50671939>

[^ratelimitsteve]: <https://news.ycombinator.com/item?id=50671112>

[^tmp10423288442]: <https://news.ycombinator.com/item?id=50671385>

[^trollbridge]: <https://news.ycombinator.com/item?id=50671485>

[^great_tankard]: <https://news.ycombinator.com/item?id=50671496>

[^bettercallsalad]: <https://news.ycombinator.com/item?id=50671419>

[^retwakm4]: <https://news.ycombinator.com/item?id=50674610>
