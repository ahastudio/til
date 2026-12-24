# Alpöge의 리만 가설 증명 발표

원문: [Levent Alpöge claims proof of the Generalized Riemann Hypothesis](https://alpo.ge/remark.pdf)

HN 토론: <https://news.ycombinator.com/item?id=50574968> (2419점, 1631개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann> (71점, 31개 댓글)

GN 토론: <https://news.hada.io/topic?id=37529>

## 요약

원문은 `alpo.ge/remark.pdf`로 공개된 4쪽짜리 발표문이다.
발표문에는 저자 이름과 소속이 적혀 있지 않고 제목도 없다.
HN 스레드의 제목은 Levent Alpöge가 일반화 리만
가설(Generalized Riemann Hypothesis, GRH)의 증명을 주장한다고
소개하고,[^hn-title] GeekNews 토픽의 제목은 Anthropic 수학자가
Claude와 리만 가설을 증명했다고 발표했다고 소개한다.[^gn-title]

일반화 리만 가설은 리만 제타 함수 외의 함수까지 같은
명제를 요구하고, 리만 가설을 특수한 경우로 포함한다.

### 발표문이 말하는 것

발표문은 1인칭으로 쓰인 글이고 크게 세 부분으로 나뉜다.
첫 쪽은 주장과 소회, 둘째 쪽은 공개 시점과 감사,
셋째와 넷째 쪽은 작업 경과의 연표이다.

- 증명 주장: 저자는 Claude와 함께 리만 가설의 증명을 발견했다고 믿는다고 쓴다.
  같은 방법이 일반화 리만 가설도 해결하고, 시간이 더 있으면 확장 리만
  가설(Extended Riemann Hypothesis)도 해결할 것으로 기대한다고 덧붙인다.
  확장 리만 가설은 기대이고 주장이 아니다.
- 형식화: Claude와 함께 논증을 가정 없이 형식화했다고 쓴다.
  첫 쪽의 각주는 `lean.tar.gz.part01`부터
  `part14`까지 14개 분할 파일의 주소를 적는다.
  발표문에는 어떤 검증기로 확인했는지나 증명된 명제가
  무엇인지에 대한 서술이 없다.
- 읽을 수 있는 증명의 부재: 논증이 현재 매우 길다고 쓴다.
  형식화는 끝났고, 충분히 상세하지만
  읽을 수 없는 거대한 문서를 만드는 일은 기계적이라고 한다.
  저자는 이 논증을 이해하고 설명하고 제대로 쓰는 일을 하려 한다고 밝힌다.
  각주에는 재미 삼아 만들어 보니 25만 쪽이 넘었다고 적는다.
  읽을 수 없는 문서를 올리는 것은 부적절하다고
  보아 Lean만 공개하기로 했다고 한다.
- 한계 진술: 논증이 닿는 수학의 넓은 영역을 아직 숙달하지 못했고,
  고차 군의 보형 형식에 대한 이해가 얕다고 쓴다.
  이상하고 비최적인 선택이 많이 들어갔을 수 있으며
  더 짧은 논증이 곧 나올 것으로 기대한다고도 쓴다.
- 분담: 저자는 서로 다른 두 아이디어를 단순한 모형에서 결합하고 이에 맞는 상황을
  찾는 데까지 이끌었고, 결승선 근처에서는 Claude가 자신을 크게 앞섰다고 쓴다.

기술적 서술은 한 줄 예시와 연표뿐이다.
발표문은 함수체의 리만 가설을 푼 Stepanov 논증이 중복도(multiplicity)를
가진 인자(divisor)를 쓰는데, 정수에서는 중복도를 찾기 어렵다고 설명한다.
저자는 이를 정수를 미분하는 것에 비유한다.
단순한 모형의 푸리에 해석 아이디어는 보형적인 방식으로
세타 올림(theta lift)을 연쇄하는 방향으로 이어졌다고 한다.
길이 X인 폰 망골트(von Mangoldt) 합에서, 각 올림이 중복도를 흉내 내도록
연쇄의 길이를 √X로 하자고 제안한 것이 Claude였다고 쓴다.

셋째 쪽의 연표는 Claude가 철저한 검색 뒤에
만든 대략적인 목록이라고 소개되며 20개 항목이다.
첫 항목은 2026년 10월 6일의 Stepanov 행렬식이고,
마지막 항목은 11월 16일의 GRH이다.
항목에는 Guinand–Weil 부호, GGP 주기, Iwasawa 탑,
Bost 기울기 부등식, Vandiver 추측의 약화 같은 주제가 이어진다.
저자는 각주에서 Claude가 전문가인 부분은 자신이 요약을 풀어 쓴 것이라 말이
안 될 수 있으며, 명확히 하는 것은 Lean으로 충분하다고 적는다.

### 공개 방식과 시점

둘째 쪽은 발표 시점이 끔찍하다고 시작한다.
저자는 늦은 일요일 밤에 결과를 얻었고
Dario에게 공개 가능 여부를 물었으며, 지켜야 할 제약이 있었다고 쓴다.
상의한 몇몇 수학자와 저자 쪽 지도부가 비슷한 견해였고,
더 기다리면 살 수 없을 것 같다고 느낀 책임은 자신에게 있다고 한다.
시점에 대한 냉소적인 해석이 있음을 알지만 그것은 사실이 아니라고 쓴다.

그 뒤에는 감사하는 사람들의 이름이 이어지고
OpenAI의 수학 작업을 칭찬하는 대목이 있다.
저자는 OpenAI가 고른 Ehrhart 추측 문제를 더 풀어 보다가
Navier–Stokes 문제가 풀릴 것임을 곧바로 알았다고 쓴다.
이는 개인적 전망이며 이번 발표문이 그 문제의 해법을 제시하는 것은 아니다.

## 분석

### 읽을 수 있는 논증에서 형식화 자료로

이 발표의 구조는 보통의 수학 발표와 순서가 반대이다.
사람이 읽을 수 있는 증명이 먼저 나오고 형식화가 뒤따르는 대신, Lean 형식화가
끝난 자료가 먼저 나오고 사람이 읽을 수 있는 설명은 나중으로 미뤄졌다.
발표자는 사람이 읽을 해설 없이 생성된 거대한 문서를
그대로 올리는 것은 부적절하다고 판단했다고 쓴다.

그 결과 독자가 확인할 수 있는 것은 두 가지로 좁아진다.
Lean으로 쓰인 명제가 리만 가설과 GRH를 정확히 표현하는지,
그리고 그 증명이 검증기를 통과하는지이다.
HN의 layer8은 확인할 것이 Lean 명제가 리만 가설을 제대로 표현하는지와
Lean 구현에 해당 결함이 없는지 두 가지라고 적었다.[^layer8]
Jweb_Guru는 OpenAI가 내놓은 수백 개의 Lean 증명 가운데 증명기의 버그를
악용한 것은 자기가 아는 한 없었고, 더 흔한 병리는 문제를 잘못 서술하거나
근거 없는 가정을 더하거나 종이 증명과 맞지 않는 경우라고 했다.[^Jweb_Guru]
그는 이번 건에서는 추가 가정이 없다고 다른 사람들이 보고했다는 점도 전했지만,
자신은 아직 Lean 증명을 검사하지 못했다고 밝혔다.[^Jweb_Guru]
zug_zug는 발표자가 증명을 완전히 이해하지 못한다고 했으니 Lean이 맞다고 하면
맞다고 추정하는 상황이라고 정리했고, 서로 다른 Lean 검증기가 같은
버그를 가질 가능성이 낮다는 점이 가장 설득력 있는 신뢰 근거라며
검증기별 결과 목록을 보고 싶다고 했다.[^zug_zug]

자료의 규모는 가늠이 된다.
djoldman은 공개된 파일을 풀면 1.3GB에 약 1,500만 줄이라고 적었다.[^djoldman]

### 저자의 이력과 형식 검증

HN의 가장 큰 가지는 저자의 신뢰도를 둘러싼 논쟁이었다.
xianshou는 Alpöge가 AI를 새로운 수학적 발견으로 이끄는 데 세계 최고
수준이고 그가 리만 가설을 가졌다고 하면 가진 것이라고 썼다.[^xianshou]
gus_massa는 이 사람이 무작위 Anthropic 직원이 아니라 올해 이미
검증된 흥미로운 결과 서너 개를 낸 사람이라고 보탰다.[^gus_massa]
반대편에서 auntienomen은 Alpöge가 똑똑하고 원칙 있는 사람이고
LLM으로 수학을 하게 하는 데 세계 최고일 수 있지만 이 분야의 전문가는 아니므로,
권위에 기댈 거라면 실제 권위자의 검토를 기다리자고 했다.[^auntienomen]
xyzzyz는 프린스턴 박사 학위와 대수기하 논문이 있으니 전문가가 아니라고
부르기 어렵다고 반박했다.[^xyzzyz]
hyperpape는 이 논쟁의 접점을 이렇게 정리했다.
검증은 수학자들이 하고, 이력은 이 주장이 진지하게 받아들여질 가치가 있다는 것을
보여 줄 뿐이며, Lean이 있다는 점이 모치즈키 논쟁과 다르다는 것이다.[^hyperpape]

Lobste.rs에서는 다른 비교가 나왔다.
WilhelmVonWeiner는 Lean 문화 덕분에 리만 가설에 관한 25만 쪽짜리 저작이
처음부터 배척당하지 않는다는 점이 흥미롭고,
우주 간 타이히뮐러 이론(IUTT)의 논쟁을 떠올렸다고 썼다.[^WilhelmVonWeiner]

### 같은 날 나온 또 하나의 증명안

발표 당일 다른 주장이 겹쳤다.
Math 216 블로그에 올라온 짧은 공지(작성자 표기 ravivakil)는
Alessandro Maria Masullo의 GRH 증명안을 소개한다.
Brian Conrad가 몇 달 동안 면밀히 검토하며 피드백을 주었고 지금까지는
괜찮아 보인다고 하며, 이 증명은 모두 사람이 썼고 AI는 쓰이지 않았다고 한다.
공지는 원래 Conrad가 1년쯤 더 다듬은 뒤 발표하려 했으나
지금 초안을 내는 편이 낫다고 판단했다고 설명한다.[^vakil]
공지에는 약 8시간 뒤의 추가 글도 있다.
여러 사람이 서로 다른 AI 모델의 도움으로 찾은 문제점들을 알려 왔고,
모든 문제가 해결되어야 이 증명이 참으로 받아들여지며
자신은 증명 전략의 정확성에 대해 어떤 주장도 하지 않는다는 내용이다.[^vakil]

댓글들은 이 쌍을 비교 대상으로 읽었다.
chorsestudios는 Alpöge에게는 Lean 증명은 있고
사람이 읽을 증명이 없는 반면 Masullo에게는 사람이 읽을 증명은 있고
Lean 증명이 없다는 점을 짚었다.[^chorsestudios]
분량은 댓글마다 다르다.
lysace는 940쪽이라고 했고,[^lysace] Lobste.rs의 aardvark179는
900쪽,[^aardvark179] dzwdz는 1,000쪽이라고 적었다.[^dzwdz]
두 증명이 모두 맞는다면 서로 다른 경로로 같은 결론에 닿는 것이다.

Alpöge는 앞서 나비에-스토크스 연구에서도 이름이 오른 수학자이다.
이 저장소의
[나비에-스토크스 발표 직전에 일어난 일](navier-stokes-authorship-dispute.md)
문서는 Buckmaster가 Alpöge와 함께한 유체 방정식 연구와
OpenAI와의 경위를 쓴 성명을 정리했다.

## 비평

### 발표 시점의 독립 검증

형식화가 끝났다는 발표와 외부 검증은 다르다.
발표문에는 독립적인 검증 결과가 없고 Lean 자료의 주소만 있다.
Lobste.rs에서 bakkot은 LeanProver Zulip의 논의를 근거로
처음에는 다른 누구도 컴파일을 끝내지 못한 듯했으나 한 명이 컴파일을 마치고
비교기(comparator)를 돌리고 있다고 전했다.[^bakkot]
hwayne은 누군가 이 Lean 증명이 틀렸다고 주장한다고 알렸고,[^hwayne]
bakkot은 그 사람이 과거에도 여러 주요 결과가 틀렸다고
주장해 온 인물이라며 신뢰하지 않았다.[^bakkot-crank]
발표 당일의 상황은 맞다고도 틀렸다고도 단정하기 어려운 확인 단계였다.
이튿날 Lean FRO와 Mathlib Initiative는
[공동 성명](../mathematics/lean-riemann-hypothesis-verification.md)에서
증명이 옳다고 확신한다고 밝혔다.

### 명제의 정합성과 검증기의 신뢰

Lean이 증명을 받아들였다는 사실은 증명된 명제가 리만 가설이라는 사실과 별개이다.
Jweb_Guru가 든 병리 가운데 문제의 오기술은
사람이 정의를 대조해야만 잡힌다.[^Jweb_Guru]
발표문은 형식화가 가정 없이 이루어졌다고만 쓰고,
증명된 명제가 무엇인지와 어떤 검증기로 확인했는지,
명제가 표준 라이브러리의 정의와 맞는지 누가 어떻게 확인했는지는 적지 않는다.
저자는 이를 Lean 자료가 설명해 줄 것으로 본다.

### 25만 쪽에 대한 해석

Lobste.rs의 orib은 25만 쪽이면 신탁에 답을
구하는 것과 다를 바 없다고 했다.[^orib]
hyperpape는 요약만 봐도 해당 분야 전문가가 접근법의 윤곽을
이해할 만큼 상세하고, 25만 쪽 결과물은 앞으로 몇 달간 사람과
AI의 노력으로 줄어들 것이라고 답했다.[^hyperpape-lobsters]
bitshift는 발표문의 세 번째 쪽을 인용해, 저자 스스로 이상하고 비최적인 선택이
많이 들어갔을 수 있고 짧은 논증이 빨리 나올 것으로 기대한다고 했다.[^bitshift]
marginalia는 AI 모델이 거의 모든 작업에서 장황해지는
경향의 부산물일 가능성이 높아 보인다고 했다.[^marginalia]

### 연표의 순서와 정확성

연표의 날짜는 시간순으로 놓여 있지 않다.
항목 4와 11은 10월 6일, 항목 19는 10월 19일, 항목 8은 11월 15일로 적혀 있다.
저자는 이 목록을 Claude가 작업 기록을 검색해 만든 대략적인 재구성이라고
소개하고, 일부 설명은 성찰하며 고쳐야 할 것이라고 쓴다.
따라서 이 연표는 논증의 논리 순서도 확정된 작업 일지도 아니다.
증명을 이해하려는 사람이 의지할 것은 Lean 자료이고,
연표는 길잡이로 읽는 것이 맞다.

### 발표 시점에 대한 의문

Lobste.rs에서 nemin은 Anthropic의 상장 직후라는
시점이 조금 계산적으로 느껴진다고 했고,[^nemin]
이에 pja는 상장 전 조용한 기간에는 공개할 수 없었을 것이라고 답했다.[^pja]
rweir는 발표문이 이 문제를 에둘러 다루고 있고
더 오래 묵히는 쪽이 이상해 보인다고 썼다.[^rweir]
발표문은 시점에 관한 냉소적 해석이 사실이 아니라고
밝히고 책임이 자신에게 있다고 말한다.

## 인사이트

### 이해보다 먼저 도착한 정답

보통은 증명을 이해한 사람이 결과를 발표한다.
이번에는 증명을 만든 사람이 아직 전체를 숙달하지 못했다고 밝히면서 발표했다.
발견과 확인과 이해가 서로 다른 시점에
일어날 수 있다는 사실이 처음으로 큰 정리에서 드러났다.

BearOso는 이해되지 않는 증명에서는 배울 것이 없다고
여기는 수학자가 많을 것이라고 했다.[^BearOso]
이 말은 역할의 변화로도 읽힌다.
정답을 가진 채 이유를 찾는 일은 정답 없이 헤매는 일보다 방향이 분명하다.
설명을 다시 쓰는 사람의 공헌이 발견한 사람의
공헌만큼 인정받아야 이 일이 이어진다.

### 사람이 맡은 부분의 크기

발표문에서 저자는 서로 다른 두 아이디어를 단순한 모형에서 묶고
맞는 상황을 찾는 데까지 이끌었다고 적었다.
결승선 근처에서는 Claude가 자신을 앞섰다고 했다.
사람이 한 일은 양으로는 작지만 어디를 파야 하는지 정한 일이었다.

이 분담은 AI와 일하는 다른 분야에도 단서를 준다.
끝까지 함께 달리려고 애쓰기보다 초기의 방향과 작은
모형에 시간을 쓰는 편이 효과가 클 수 있다.
작은 모형에서 아이디어가 통하는지 확인한 다음 넓은 탐색을 맡기는 순서다.
처음부터 큰 문제를 통째로 넘기면 실패했을 때 무엇이 틀렸는지 알 수 없다.

### 형식화가 바꾼 권위의 자리

xianshou는 저자의 실력을 근거로 믿을 만하다고 했고,
auntienomen은 그 분야의 권위자를 기다리자고 했다.[^xianshou][^auntienomen]
두 사람은 결론이 달라도 사람을 근거로 삼는다는 점은 같다.
Lean 파일이 있으면 누구든 내려받아 돌려 볼 수
있으므로 이 논쟁의 비중이 줄어든다.

권위가 사라지는 것은 아니고 자리가 옮겨 간다.
명제가 올바르게 적혔는지,
검사기를 믿어도 되는지를 판단하는 전문가가 새로 중요해진다.
검증 가능한 결과를 함께 내면 이름이 알려지지 않은
사람의 주장도 하루 만에 진지하게 다루어질 수 있다.

### 접근 권한이 가르는 발견의 기회

qnleigh는 회사와 가까운 소수가 공개되지 않은 모델로
유명한 문제를 먼저 푸는 상황을 불편해했다.[^qnleigh]
수학은 오랫동안 종이와 연필만 있으면 참여할 수 있는 분야로 여겨졌다.
계산 자원과 내부 모델이 성과를
가른다면 거대 실험 장비가 필요한 물리학에 가까워진다.

물리학은 장비를 나누어 쓰는 규칙을 오랜 시간에 걸쳐 만들었다.
수학에도 비슷한 규칙이 필요해질 수 있다.
연구자가 신청해서 쓰는 계산 시간,
결과와 함께 공개하는 프롬프트와 작업 기록이 그 시작이 된다.
과정을 공개해야 다른 사람이 사람의 몫과 모델의 몫을 나누어 볼 수 있다.

### 긴 증명을 줄이는 일의 가치

25만 쪽은 증명의 본래 길이라기보다 첫 번째로 찾은 길의 길이에 가깝다.
저자도 이상하고 최적이 아닌 선택이 많이 들어갔을 수 있다고 인정했다.
처음 동작하는 코드가 가장 좋은 코드가 아닌 것과 같다.

기계가 확인할 수 있는 증명에는 줄이는 작업을 안전하게 할 수 있다는 장점이 있다.
한 부분을 짧은 논증으로 바꾸고 다시 검사하면 전체가 여전히 맞는지 바로 안다.
AI가 만든 긴 코드도 시험이 충분하다면 같은 방식으로 다룰 수 있다.
먼저 맞는 것을 얻고, 그다음 맞음을 유지하면서 이해할 수 있는 크기로 줄인다.

---

[^hn-title]: Hacker News, [Levent Alpöge claims proof of the Generalized Riemann Hypothesis](https://news.ycombinator.com/item?id=50574968), 2026-11-20

[^gn-title]: GeekNews, [Anthropic 수학자, Claude와 리만 가설 및 일반화 리만 가설을 증명했다고 발표](https://news.hada.io/topic?id=37529), 2026-11-21

[^layer8]: <https://news.ycombinator.com/item?id=50576195>

[^Jweb_Guru]: <https://news.ycombinator.com/item?id=50576769>

[^zug_zug]: <https://news.ycombinator.com/item?id=50578785>

[^djoldman]: <https://news.ycombinator.com/item?id=50576609>

[^xianshou]: <https://news.ycombinator.com/item?id=50575281>

[^gus_massa]: <https://news.ycombinator.com/item?id=50575298>

[^auntienomen]: <https://news.ycombinator.com/item?id=50576368>

[^xyzzyz]: <https://news.ycombinator.com/item?id=50576841>

[^hyperpape]: <https://news.ycombinator.com/item?id=50579078>

[^WilhelmVonWeiner]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_umvm9v>

[^vakil]: Math 216: Foundations of Algebraic Geometry, [Hurried Announcement: Alessandro Masullo GRH](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/), 2026-11-20

[^chorsestudios]: <https://news.ycombinator.com/item?id=50580850>

[^lysace]: <https://news.ycombinator.com/item?id=50579827>

[^aardvark179]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_mpvneb>

[^dzwdz]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_ae4dpg>

[^bakkot]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_paiozb>

[^hwayne]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_97mxzi>

[^bakkot-crank]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_8tns6f>

[^orib]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_dgmlan>

[^hyperpape-lobsters]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_mhzvj2>

[^bitshift]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_kjsffc>

[^marginalia]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_vpff1r>

[^nemin]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_hy1asw>

[^pja]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_q2zl8x>

[^rweir]: <https://lobste.rs/s/cmifpg/levent_alpoge_claims_proof_riemann#c_r5yynh>

[^BearOso]: <https://news.ycombinator.com/item?id=50575682>

[^qnleigh]: <https://news.ycombinator.com/item?id=50578671>
