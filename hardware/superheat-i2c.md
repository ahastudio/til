# Superheat I2C

원문: [This $799-a-month water heater uses two RTX 4090s to heat your shower and run AI workloads](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)

HN 토론: <https://news.ycombinator.com/item?id=50921838> (222점, 231개 댓글)

GN 토론: <https://news.hada.io/topic?id=39136>

## 요약

Rob Thubron이 2026년 12월 16일 TechSpot에 쓴 기사다.
비트코인을 채굴하는 온수기 H1C를 만든 Superheat가 새 시제품 I2C를 공개했다.
슬로건은 “Shower with Your Data Center”이며, RTX 4090 두 장이 내는 열로
가정의 온수를 데우고 그 연산력을 빌려주어 돈을 벌 수 있다는 제품이다.
Superheat는 CES 2027에서 I2C를 선보일 예정이라고 한다.

### 사양과 작동 방식

I2C에는 RTX 4090 두 장 외에 16코어 32스레드의 Ryzen 9 9950X3D,
DDR5-6000 128GB, PCIe 4.0 NVMe 6.5TB가 들어 있다.
GPU는 교체할 수 있다.
두 장의 Ada Lovelace 카드가 내는 열을 액체 냉각수가 열교환기로
옮겨 50갤런 탱크의 물에 전달하며, 물은 최대 섭씨 60도(화씨 140도)까지 오른다.
사용자는 AI 모델을 로컬로 돌리거나, 작업 배정과 부하 관리와 정산을 맡는
Superheat의 마켓플레이스(marketplace)에 연산력을 빌려줄 수 있다.
인터넷이 끊기거나 AI 추론 수요가 사라져도 보조 가열 장치가 있어서
찬물로 샤워하게 되지는 않는다.

제조사 페이지는 정격 4,200W, 탱크 189리터,
시간당 회복량 28.6갤런(60°F 상승 기준), 무게 117kg, 예상 수명 9~10년을 적는다.
탱크의 온도 조절기는 140°F에서 물리적으로 끊기고, 마켓플레이스 대여에는
연결이 필요하지만 로컬 연산은 오프라인에서도 가능하다고 한다.[^superheat]

### 가격과 수익 추정

월 임대료는 799달러이고 4,000달러의 예약금은 출하 확정 전까지 전액 환불된다.
회사는 GPU를 빌려주면 월 최대 600달러를
벌어 실질 부담이 월 199달러로 내려간다고 추정한다.
이는 연 7,200달러, 예상 수명 10년 동안 7만 2천 달러에 해당한다.
기사는 600달러를 매달 번다는 보장이 없고,
벌더라도 연 2,388달러를 온수기에 내는 셈이며 전기료는 별도라고 지적한다.
제조사는 이 추정이 2026년 10월 20일의 GPU 가격에 기댄 것이며 연산 크레딧은
변동되고 보장되지 않고 실제 납부액은 월 799달러라고 단서를 붙인다.[^superheat]
소음, 인증, 보증 조건, 지급 주기와 수수료는 아직 공개되지 않았다.[^superheat]

기사는 2018년 프랑스 Qarnot가 라데온 RX 580 두 장으로 이더리움을
채굴하는 난방기 QC1(3,600달러)을 내놓았고, 영국의 한 스타트업이
소형 데이터센터의 폐열로 공공 수영장을 데운 사례도 있다고 덧붙인다.

## 분석

### 임대료와 수익을 어떻게 읽는가

원문은 600달러의 수익이 월 799달러의 임대료에서 빠지는 구조라고 적는다.
joezydeco도 이 문장을 읽고 집주인에게 남는 이익은 없고
연간 비용이 줄어들 뿐이라고 정리했다.[^joezydeco]
수익 추정이 최대치이고 보장되지 않으므로,
실질 월 199달러는 모든 조건이 맞는 경우의 하한에 가깝다.

### 열을 얻는 값과 연산을 파는 값

Hasz는 순수 저항 가열 온수기가 하루 약 10kWh를 쓰고
자신의 지역에서는 하루 1.5달러 정도라고 계산했다.
vast.ai에서 4090 한 장의 대여료가 하루 9.6달러 정도이므로,
폐열을 재활용하는 이득은 핵심 비용의 약 15%이고
랙에 있는 기계보다 오류율이 훨씬 높을 것이라는 판단이다.[^hasz]
alnwlsn은 일반 가정용 온수기가 하루에 소화할 수 있는 열이
10~15kWh 정도로 보이고, 단열이 좋으면 물이 오래 뜨거워서
카드가 상당 시간 놀게 된다고 추정했다.[^alnwlsn]
제품이 약속하는 두 수입원 중 열의 가치는 작고
연산 대여가 거의 전부라는 계산이다.

### 분산 연산의 구조적 한계

c0balt는 가정의 네트워크에 있는 소비자용 GPU를 빌려 클러스터로
쓰려는 사람이 있겠느냐며, 지연이 크고 기밀성이 낮고
두 장에 들어가는 작은 작업만 가능한 시장이라고 보았다.[^c0balt]
zdragnar도 데이터센터의 목적이 컴퓨터를 모아 네트워크 시간과 정비 이동을
줄이는 것인데 이 제품은 반대 방향이라고 했다.[^zdragnar]
기사 속 제품은 이 한계를 가격으로 보전해야 하지만 지급 조건이 공개되지 않았다.

## 비평

### 임대 모델이 무엇을 주는지 불분명하다

happyopossum은 온수기를 임대해야 할 이유가 없고
600달러를 모두 벌어도 연 2,400달러면 최고급 히트펌프 온수기(heat pump water
heater)나 일반 전기 온수기 네댓 대를 살 수 있다고 썼다.[^happyopossum]
dzhiurgis는 5인 가족이 몇 달 쓰는 히트펌프 온수기가 월 50kWh 미만,
지역 요금으로 약 6달러라고 했다.[^dzhiurgis]
mindslight는 보통은 초기 비용 면제나 무제한 온수 같은 유인이 붙기 마련인데 이
제품에는 그런 유인이 보이지 않는다는 점이 이상하다고 했다.[^mindslight]
wat10000은 온수기를 임대하는 것이 아니라 온수가 부산물로
나오는 약 1만 2천 달러의 컴퓨터를 임대하는 것이라는 시각으로 보았다.[^wat10000]
이 시각에서도 월 799달러가 컴퓨터 가치와 비교해 합리적인지는 별개의 문제다.

### 140도 온수의 실현 가능성

mahboi는 데이터센터의 칩 직접 냉각수가 그렇게 뜨거워지지 않으며 Nvidia가
113°F를 돌파구로 내세웠다는 점에서 140°F가 어떻게 가능한지 물었다.[^mahboi]
bluGill은 자동차용 칩이 140°F를 견디도록 검증되어 있다고 했으나,[^blugill]
zwheeler는 차량 인증 부품이 성능이 낮고 비싼 이유가 있으며
VRAM의 메모리 오류가 100~105°C 위에서 급증한다고 반박했다.[^zwheeler]
기사와 제조사 페이지는 물이 140°F까지 오른다고 하지만
GPU 칩 온도와 냉각수 온도의 관계는 밝히지 않는다.

### 개념 자체는 이미 시도되었다

Qub3d는 암호화폐 채굴 호황 때 같은 이야기가 있었고,
범용 소비자 하드웨어가 전용 신경망 장치에 밀리고 평균적 소비자는 편의 때문에
다른 곳의 컴퓨터를 쓰기 때문에 이번에도 실패할 것이라고 했다.[^qub3d]
maerF0x0는 채굴로 난방비를 줄였지만 시간과 노력에 비해 가치가 없었다고
했고,[^maerf0x0] konfusinomicon은 1070 12장으로
24시간 돌리다 PCIe 연장선이 녹은 일을 겪고 접었다고 썼다.[^konfusinomicon]
재사용하는 열이 매력적이어도 연산 가격이
내려가면 모델이 무너졌다는 역사가 반복될 수 있다.

### 폐열을 쓰는 다른 방식과의 비교

_puk은 Heata가 연산을 돌려 집을 데우고
연산 이용자에게 비용을 받는 방식이 훨씬 낫다고 했다.[^puk]
gjsman-1000은 이 구조가 소비자에게는 나쁘지만, 데이터센터를 짓는
것보다 가정이 온수를 공짜로 받는 대가로 GPU를 연결하게 하는 편이
싸다는 점에서 다른 사업에서는 천재적일 수 있다고 했다.[^gjsman]
cogman10은 그렇다면 좋은 제품이지만 이 제품은 소유자가 800달러를 내고
600달러를 번다는 점에서 나쁜 제품이라고 되받았다.[^cogman10]

## 인사이트

### 열과 연산의 값 비율부터 계산한다

가정용 온수가 연산 기계에 주는 이익은 작은 가열 비용 절감이고,
대부분의 값은 대여 수익과 기계 값에서 나온다.
이런 제품을 평가하려면 보장되지 않는 수익이 아니라, 수익이
0일 때 월 799달러가 온수기와 임대 컴퓨터로서 어떤 값인지를 먼저 보아야 한다.
Hasz와 happyopossum의 계산이 그 방향이다.

### 폐열의 소비처를 크게 잡는다

alkonaut는 북유럽처럼 지역 난방망이 있는 곳에서
데이터센터의 폐열을 파는 것을 제안했고,[^alkonaut]
SoftTalker는 인구가 많은 도시의 방치 부지에 데이터센터를 두고
폐열을 지역 난방과 흡수식 냉동기에 쓰는 편이 합리적이라고 했다.[^softtalker]
DannyBee는 지열 시스템이 에어컨 폐열을 이미 온수 탱크와
수영장에 보낸다고 했다.[^dannybee]
폐열은 열원 가까이에 소비처가 있을 때 값지고,
가정용 50갤런 탱크는 그 소비처로 작다.

### 소유자가 서로 다른 구조를 본다

kaboom45는 4090은 이런 용도로는 아까워서, 퇴역한 서버 보드를
액침 냉각해 온수 난방에 보태는 것을 가끔 생각했다고 했다.[^kaboom45]
jimt1234도 GPU를 직접 넣고 빼고 독립된 중개자에게 연결해 작업을 맡기고
대금을 받는 개방형 온수기를 상상했다.[^jimt]
기계의 소유와 연산 시장과 열 소비를 분리해서
설계하는 방식이 이 아이디어의 다른 형태다.

---

[^superheat]: Superheat, [Superheat I2C](https://www.superheat.xyz/i2c), 2026-12-19

[^joezydeco]: <https://news.ycombinator.com/item?id=50921882>

[^hasz]: <https://news.ycombinator.com/item?id=50925374>

[^alnwlsn]: <https://news.ycombinator.com/item?id=50924136>

[^c0balt]: <https://news.ycombinator.com/item?id=50922683>

[^zdragnar]: <https://news.ycombinator.com/item?id=50922619>

[^happyopossum]: <https://news.ycombinator.com/item?id=50922142>

[^dzhiurgis]: <https://news.ycombinator.com/item?id=50928176>

[^mindslight]: <https://news.ycombinator.com/item?id=50923516>

[^wat10000]: <https://news.ycombinator.com/item?id=50923883>

[^mahboi]: <https://news.ycombinator.com/item?id=50922366>

[^blugill]: <https://news.ycombinator.com/item?id=50924265>

[^zwheeler]: <https://news.ycombinator.com/item?id=50925022>

[^qub3d]: <https://news.ycombinator.com/item?id=50924892>

[^maerf0x0]: <https://news.ycombinator.com/item?id=50923025>

[^konfusinomicon]: <https://news.ycombinator.com/item?id=50922840>

[^puk]: <https://news.ycombinator.com/item?id=50922745>

[^gjsman]: <https://news.ycombinator.com/item?id=50922475>

[^cogman10]: <https://news.ycombinator.com/item?id=50924246>

[^alkonaut]: <https://news.ycombinator.com/item?id=50924710>

[^softtalker]: <https://news.ycombinator.com/item?id=50922708>

[^dannybee]: <https://news.ycombinator.com/item?id=50924567>

[^kaboom45]: <https://news.hada.io/topic?id=39136#cid71862>

[^jimt]: <https://news.ycombinator.com/item?id=50922454>
