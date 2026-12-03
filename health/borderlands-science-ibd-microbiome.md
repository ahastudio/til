# Borderlands Science 장내 미생물 연구

원문: [Bacteria Linked to Inflammatory Bowel Disease Identified With Help From Millions of Gamers](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers)

HN 토론: <https://news.ycombinator.com/item?id=50720734> (285점, 103개 댓글)

GN 토론: <https://news.hada.io/topic?id=38234>

## 요약

UC San Diego Today가 2026년 11월 30일에 실은 Miles Martin의 기사이다.
McGill University가 낸 보도자료를 각색했다고 기사 끝에 적혀 있다.
UC San Diego와 McGill University 연구진이 인공지능으로 게이머가 만든
데이터를 분석해
염증성 장질환(inflammatory bowel disease, IBD)과 연관된 두 가지 미생물 신호를
찾았다는 내용이다.
연구진은 장내 Alistipes와 Pseudoruminococcus 세균의 수준이 이 질환과
연관되어 있고,
이 세균들이 질환의 발생과 진행에 역할을 할 수 있다고 말한다.

데이터는 비디오 게임 Borderlands 3에 들어 있는 미니게임 Borderlands Science에서
나온다.
플레이어는 퍼즐을 풀어 장내 미생물의 유전자 서열 정렬(alignment)을 개선하고,
연구진은 그 해답을 미생물 사이의 관계를 이해하는 데 쓴다.
2020년 출시 이후 600만 명이 넘는 플레이어가 참여했고,
기사는 이를 가장 큰 시민과학(citizen science) 사례 가운데 하나라고 부른다.
연구진은 플레이어의 해답으로 인공지능 시스템을 학습시킨 뒤
마이크로바이옴(microbiome) 데이터 세트에 적용했다.
기사는 인공지능이 인간 참여를 대체하는 것이 아니라 수많은 플레이어가 개발한
전략을 배웠다고 설명한다.

Alistipes는 염증성 질환과 연관되었다는 선행 연구가 있지만 결과가 일관되지
않았다.
보호 효과와 염증 유발 효과가 모두 보고되었기 때문이다.
기사는 약 2만 명의 게이머 데이터를 분석해 대부분의 마이크로바이옴 연구보다 큰
규모로 이 연관성을 살폈다고 쓴다.
Pseudoruminococcus는 비교적 최근에 기술된 속(genus)이고 이전에는 다르게
분류되었으므로
염증성 질환과의 관계가 앞선 분석에서 드러나지 않았을 수 있다고 한다.

공동 교신저자 Rob Knight는 이 결과가 어떤 장내 세균이 질환과 연관되는지에 대한
이해를 넓히고
쥐와 사람 대상의 후속 실험으로 기전을 확인해 치료 전략으로 이어질 수 있다고
말했다.
선임 저자 Jérôme Waldispühl은 퍼즐을 푸는 플레이어가 장내 미생물이 질환에
기여하는 방식을 푸는 자원을 만든다고 말했다.
Gearbox Entertainment와 스위스의 시민과학 회사 MMOS가 공동 연구에 참여했고,
MMOS 창업자 Attila Szantner는 유능한 게이머의 자질을 과학 연구로 돌릴 수 있음을
보였다고 말했다.
연구비는 McGill의 DNA to RNA(D2R) Initiative, Genome Canada, Génome Québec,
Canada Research Chairs 프로그램이 댔다.

기사가 소개하는 논문은 Imeta에 실린
“AI-augmented citizen science alignments enable phylogeny-aware, clade-resolved
analysis of the human gut microbiome at population scale”이다.

## 분석

### 게이머가 한 일과 인공지능이 한 일

논문 초록은 이 구조를 crowd augmentation이라고 부른다.
플레이어가 만든 약 2억 개의 미세 정렬(micro-alignment) 가운데 품질을 거른 퍼즐
2만 5천 개와 해답 약 100만 개로 인공지능 에이전트를 학습시켰다고 적는다.[^paper]
그 에이전트를 쓰는 Borderlands Science Automated(BLSA)가 정렬을 맡고,
새 알고리즘 AHLD2가 미생물 군집 구조를 계통수(phylogeny)의 하위 분기(clade)
수준까지 구분한다.[^paper]
따라서 기사의 문장 “게이머 덕분에 세균을 찾았다”는 두 단계를 줄여 말한 것이다.
게이머는 정렬 문제의 해답을 학습 데이터로 제공했고,
질환과의 연관성은 그 데이터로 만든 도구가 사람 환자의 시료를 분석한 결과이다.

### 연관성이라는 결과의 성격

기사가 쓰는 동사는 연관되어 있다, 역할을 할 수 있다이다.
인과를 말하는 문장은 없고, 기전은 쥐와 사람 대상의 후속 실험이 필요하다고
Knight가 직접 말한다.
이 연구가 보여 주는 것은 새 정렬 방식으로 더 높은 해상도의 군집 비교를 할
수 있고,
그 비교에서 두 속의 수준이 염증성 장질환과 함께 움직인다는 관찰이다.
질환이 이 세균을 늘리거나 줄이는 방향일 수도 있다는 점은 기사에 다뤄지지 않는다.

### 시민과학의 두 번째 단계

크라우드소싱의 한계는 참여자가 유한하고 계속 붙들어 두기 어렵다는 것이다.
논문 초록은 이 점을 문제로 직접 적고, 플레이어의 기여로 학습한 에이전트가
플랫폼의 도달 범위를 넓힌다고 말한다.[^paper]
참여자의 해답이 곧 최종 결과인 단계에서 참여자의 해답이 학습 데이터가 되는
단계로 옮겨 간 셈이다.
이 구조에서는 플레이어 수가 늘지 않아도 처리량이 늘지만,
플레이어의 역할은 해답 제공자에서 라벨 제공자로 바뀐다.

## 비평

### 기사 속 숫자가 가리키는 대상이 다르다

기사는 약 2만 명의 게이머 데이터를 분석했다고 쓰고 핵심 요약에도 같은
숫자를 둔다.
논문 초록은 약 2만 명이 분석된 개인, 곧 인구 규모의 장내 마이크로바이옴 시료
제공자라고 적고,
인공지능 학습에 쓴 것은 별도의 퍼즐 2만 5천 개와 해답 약 100만 개라고
구분한다.[^paper]
Hacker News에서 owenpalmer는 이 점을 지적하며 2만이라는 숫자는 게이머가 아니라
시료의 수라고 썼다.[^owenpalmer]
hinkley가 반박하자 owenpalmer는 기사가 논문을 오독한 것이라고
되받았다.[^hinkley]
기사 안에서 게이머 수는 600만 명 이상, 분석 대상은 약 2만 명으로 두 숫자가 따로
있으므로,
2만 명을 게이머로 읽으면 연구의 규모를 잘못 전달하게 된다.

### 제목이 가리키는 기여자가 정확하지 않다

제목은 세균이 게이머의 도움으로 확인되었다고 말한다.
Hacker News의 tpoacher는 게이머가 세균을 찾아낸 것이 아니라
연구팀이 정렬 문제의 후보 해답을 게임 퍼즐 형태로 모았고 그 해답을 인공지능
학습의 라벨로 썼다고 정리했다.[^tpoacher]
이 설명은 논문 초록의 서술과 일치한다.[^paper]
다만 게이머의 기여가 학습 데이터의 바탕이라는 점은 사실이므로,
제목의 과장은 기여가 없다는 쪽이 아니라 기여가 질환 발견에 직접 닿는 것처럼
읽히게 하는 쪽에 있다.

### 방법이 기사에 충분히 적혀 있지 않다

Hacker News의 earleybird는 방법론이 단순한 게임형 설문 조사인지
물었다.[^earleybird]
jetanoia는 기사가 혼란스럽다고 동의하며, 플레이어에게 흩어진 퍼즐 조각을 최대한
맞추게 했고
그 조각이 장내 세균의 유전체였다는 식으로 이해했다고 풀어 썼다.[^jetanoia]
기사에는 시료를 어디서 얼마나 모았는지, 질환 환자와 대조군이 몇 명인지,
두 세균의 효과 크기가 얼마인지가 나오지 않는다.
교신저자 Knight와 Waldispühl이 말하는 의의 문장만 있고 수치가 없어 연관성의
강도를 판단할 수 없다.

## 인사이트

### 보도자료 문장은 기여를 한 단계 줄여서 전한다

대학 보도자료는 참여자 수와 발견을 한 문장에 묶는 경향이 있다.
이 기사에서는 600만 명이 넘는 플레이어, 약 2만 명의 분석 대상, 2만 5천 개의 학습
퍼즐이 서로 다른 층위인데
제목과 요약에서는 모두 게이머로 읽힌다.
논문의 서술과 나란히 놓으면 누가 무엇을 했는지가 갈라지므로,
기관이 낸 요약을 읽을 때는 숫자마다 그 숫자가 사람인지 시료인지 퍼즐인지를 먼저
가리는 것이 방어선이 된다.

### 생물학적 발견보다 방법이 이 연구의 중심이다

논문 초록에서 가장 큰 주장은 세균 두 속이 아니라 crowd augmentation이 다른
크라우드소싱 문제로 일반화된다는 것이다.[^paper]
염증성 장질환과의 연관성은 그 방법이 쓸모 있음을 보이는 사례로 놓여 있다.
따라서 후속 연구가 이 두 속의 기전을 밝히지 못하더라도 방법의 가치는 별개로
평가될 수 있다.
반대로 두 속의 연관성이 재현되지 않으면 방법의 정당화 사례가 약해진다.

### 가설이 세균 쪽으로 옮겨 가는 반복 패턴

Hacker News의 Fr0styMatt88은 위궤양의 원인이 스트레스가 아니라 세균으로 밝혀진
일에 빗대어, 이번 결과도 비슷한 반전이 되면 좋겠다고 썼다.[^fr0sty]
A_D_E_P_T는 감염성이라면 치료법이 있을 수 있다는 같은 맥락에서 위궤양과 C형 간염
치료의 사례를 들었다.[^adept]
asveikau는 세균이 원인이라 해도 스트레스가 증상을 악화시킬 수 있다고
덧붙였다.[^asveikau]
이 비유는 기대를 설명하지만, 이 연구가 보인 것은 연관성이므로 위궤양처럼 원인
세균이 확정된 단계와는 거리가 있다.

### 진단이 다른 질환을 하나로 읽는 독자가 많다

댓글의 상당 부분은 과민성 장 증후군(irritable bowel syndrome, IBS)을 앓는
사람들의 식단과 경험담이다.
pinnola는 이 연구가 IBS가 아니라 IBD를 다룬다고 구분했고,[^pinnola]
Aurornis는 IBD가 크론병과 궤양성 대장염을 포함하며 장에 실제 손상을 일으킬 수
있는 면역 반응이라고 설명했다.[^aurornis]
runsonrum은 IBS 진단을 받았다면 대변 칼프로텍틴 검사로 염증 수준을 확인해 보라고
권했다.[^runsonrum]
기사가 주는 정보가 두 질환 사이의 경계를 모르는 독자에게 개인 건강 판단의 근거로
읽히지 않도록,
질환 이름의 구분을 앞세우는 보도가 필요하다는 점이 이 반응에서 드러난다.

---

[^paper]: Europe PMC, [AI-augmented citizen science alignments enable phylogeny-aware, clade-resolved analysis of the human gut microbiome at the population scale](https://europepmc.org/article/MED/43115711), 2026-11-30

[^owenpalmer]: <https://news.ycombinator.com/item?id=50722273>

[^hinkley]: <https://news.ycombinator.com/item?id=50723767>

[^tpoacher]: <https://news.ycombinator.com/item?id=50727190>

[^earleybird]: <https://news.ycombinator.com/item?id=50722030>

[^jetanoia]: <https://news.ycombinator.com/item?id=50722550>

[^fr0sty]: <https://news.ycombinator.com/item?id=50722012>

[^adept]: <https://news.ycombinator.com/item?id=50722261>

[^asveikau]: <https://news.ycombinator.com/item?id=50722098>

[^pinnola]: <https://news.ycombinator.com/item?id=50722236>

[^aurornis]: <https://news.ycombinator.com/item?id=50724714>

[^runsonrum]: <https://news.ycombinator.com/item?id=50724869>
