# ATor Anna's Archive 토렌트 점검 대시보드

<https://project-elyx.github.io/ATor/>

<https://github.com/Project-ELYX/ATor>

HN 토론: <https://news.ycombinator.com/item?id=50955002> (1344점, 350개 댓글)

GN 토론: <https://news.hada.io/topic?id=39254>

## 소개

ATor는 Anna's Archive의 토렌트 묶음이
얼마나 살아 있는지 보여 주는 대시보드와 도구 모음이다.
Anna's Archive는 [운영 중단을 알렸고](annas-archive.md),
저장소 README는 서버가 2026년 12월 16일에 내려갔다고 적는다.
README에 따르면 그 서버는 torrent swarm의 주된 seeder였다.
대상은 토렌트 25,386개, 파일 1억 6,700만 개다.
서버 없이는 가장 위험한 토렌트가 조용히 사라지므로,
어느 것이 위험한지 알려 주고 자원봉사자가 나눠 맡게 하는 것이 목적이다.

### 위험 등급

대시보드는 토렌트를 seeder 수로 네 등급으로 나눈다.
README의 현황 표는 다음과 같다.

| 등급       | seeder 수 | 토렌트 수 | 용량      |
| ---------- | --------- | --------- | --------- |
| Dead       | 0         | 6,390     | 321 TB    |
| Critical   | 1–2       | 7,194     | 218 TB    |
| Endangered | 3–5       | 9,196     | 표기 없음 |
| Healthy    | 6 이상    | 2,606     | 표기 없음 |

README는 swarm의 86%가 seeder 5명 이하라고 쓴다.
데이터는 2시간마다 갱신되고, 대시보드의 기준 시점은 2026년 12월 10일이다.

### 대시보드 화면

화면 위쪽에는 등급별 토렌트 수와 용량이 있다.
목록은 위험 등급, 출처 라이브러리,
내용 토렌트와 메타데이터 토렌트로 거를 수 있다.
정렬 기준은 seeder 수, Anna 점수, 크기, 변화량이다.
열은 상태, seeder, 변화, 추세, leecher, swarm,
기준값, 크기, Anna 점수, 출처, 이름, magnet link다.
선택한 목록은 magnet link 모음이나 CSV로 내려받을 수 있다.

### Seed Generator

Seed Generator는 내어 줄 수 있는 디스크 용량을 GB나 TB로 입력받아,
그 안에 들어가는 가장 위험한 토렌트를 골라 준다.
선택 방식은 다섯 가지다.

| 방식        | 화면 표기                        |
| ----------- | -------------------------------- |
| 혼합        | Mixed rescue (recommended)       |
| 위험 순     | Most endangered first            |
| Anna의 공식 | Anna's seeding formula           |
| 작은 것부터 | Smallest first (seed more files) |
| 큰 것부터   | Biggest rescue first             |

`Skip dead` 항목을 켜면 seeder가 0인 토렌트를 제외한다.
결과는 토렌트 수, 크기, Dead와 Critical 개수로 요약되고,
내려받기와 전체 복사 버튼이 있다.

### 우선순위 공식

화면과 README는 Anna's Archive의 토렌트 페이지(2026년
12월 15일 보관본)에서 가져온 공식을 소개한다.

```text
score = (seeders + 0.1 * leechers) * (torrent_size / avg_size) + random(0, 2)
```

점수가 낮을수록 급하다.
무작위 항을 넣은 이유는 비슷한 점수의 토렌트에
자원봉사자가 흩어지게 하려는 것이라고 README가 설명한다.

### 데이터 수집

`scrape_swarm.py`는 UDP tracker에
토렌트 약 2만 5천 개의 seeder 수를 물어 CSV로 저장한다.
한 번 도는 데 2분쯤 걸리고 Python 3.10 이상만 있으면 된다.
`generate_json.py`는 그 CSV로 대시보드용 JSON을 만든다.
GitHub Actions가 2시간마다 이 과정을 실행하고,
결과를 `data` 브랜치에 올려 `main`을 깨끗하게 둔다.

### 검색 색인

`indexer/build_index.py`는 Anna's Archive의 메타데이터
카탈로그(`.jsonl.seekable.zst`)를 SQLite 전문 검색 데이터베이스로 바꾼다.
제목, 저자, ISBN으로 책을 찾으면
그 책이 어느 토렌트에 들어 있는지 알려 주는 것이 목표다.
README가 적은 요구 사항은 압축 상태 약 577 GB의 메타데이터 토렌트,
출력 데이터베이스용 여유 공간 100 GB 이상, 수 시간의 처리 시간이다.
레코드는 2억 6,900만 개 이상이다.
작업이 중단되어도 이어서 처리하고, 손상된 프레임은 건너뛴다.
호스팅되는 검색은 준비 중이다.
라이선스는 퍼블릭 도메인이다.

## 분석

### Dead 등급의 의미

Dead는 조사한 시점에 seeder가 0명이라는 뜻이다.
HN에서 throwaway89201은 이 이름이 되돌릴 수 없는 상태처럼 들린다고
짚으며, 이 토렌트들은 읽을 수 있는 작은 파일이 많이
모인 묶음이라 99%만 있어도 쓸 수 있고 seeder가 나중에 나타날 수도
있으니 unseeded나 sleeping 같은 이름이 낫다고 했다.[^throwaway89201]
같은 의문을 가진 konart에게 rendx는 저대역폭 연결의 seeder가 들락날락하는 것이
알려져 있어서, 받아 두고 기다리는 것이 목적이라고 답했다.[^rendx]
이 구분은 사용 방식과도 이어진다.
dead 토렌트를 받는다는 것은 완성된 파일을 얻는다는 뜻이
아니라 seeder가 다시 올 때를 대비해 자리를 지킨다는 뜻이다.

한 시점의 숫자가 상태를 오래 대표하지 못한다는 점은 댓글에서도 나왔다.
`__MatrixMan__`은 같은 데이터를 15분마다 저장소에 쌓아 구간을
확대해 볼 수 있게 했고, 시간이 지나 데이터가 쌓이면 swarm의
건강이 어떻게 변했는지 보이게 하겠다고 했다.[^matrixman]
irdc는 최근 며칠간 seeder가 한 번도 보이지 않은
토렌트를 따로 분류하자고 제안했다.[^irdc]
화면의 `Change`와 `Trend` 열이 이 문제를 일부 다루지만,
등급 이름은 한 시점의 값에 머문다.

### 공식이 정하는 순서

공식에서 seeder와 leecher가 모두 0이면 크기 항은 0이 되어,
점수는 무작위 항 하나만 남는다.
따라서 Dead 등급 안에서는 1 GB짜리와 1 TB짜리가 같은 확률 분포를 갖고,
공식만으로는 어느 dead 토렌트가 먼저인지 정해지지 않는다.
살아 있는 토렌트 사이에서는 크기 비율이
커질수록 점수가 올라 급한 정도가 낮아진다.
같은 seeder 수라면 큰 묶음이 뒤로 밀린다는 뜻이다.

Seed Generator가 공식 외에 네 가지 방식을 따로 둔 것은 이 한계 때문일 수 있다.
용량 제한 안에서 고르는 일은 배낭 문제에 가까워서,
위험 순으로만 채우면 큰 토렌트 하나가 자리를 다 차지할 수 있다.
화면 표기대로 작은 것부터 고르면 같은 용량으로 더 많은
파일을 맡게 되고, 큰 것부터 고르면 한 번에 구하는 양이 커진다.
어느 쪽이 보존에 더 이로운지는 화면이 정하지 않고 사용자에게 맡긴다.

### 토렌트 위에 얹는 조율 계층

HN에서는 토렌트보다 나은 P2P 분산 저장소가 없느냐는 질문이 가장 먼저 나왔다.
tzu321은 사용자가 용량만 내놓고 어느 조각을 맡을지는 고르지 않으며
시스템이 조각 수를 고르게 맞추는 방식을 원했다.[^tzu321]
duskwuff는 이미 널리 지원되는 프로토콜이 가상의 프로토콜보다 효과적이라고
답했고,[^duskwuff] rincebrain은 대안 대부분이 swarm 전체가 아닌 일부만 고르기
어렵고, 기존 환경에 가볍게 올려 신뢰하기도 어렵다고 짚었다.[^rincebrain]
nodja는 토렌트는 충분하고, 필요한 것은 필요한 파일을 자동으로 받고
seeding하는 층이며, 만들기는 쉬워도 널리 쓰이게 하기는 어렵다고 말했다.[^nodja]

ATor는 바로 그 층에 해당한다.
토렌트 자체는 바꾸지 않고, 어느 것이 위험한지 측정해 사람이 고를 수 있게 한다.
kami23은 여기서 한 걸음 더 나아가,
Transmission에 연결해 이미 seeding 중인 것과 남은 디스크 용량을
계산한 뒤 가장 위험한 토렌트를 고르는 Go 명령줄 도구를 만들었다.[^kami23]
seedbox에서 반복 실행하도록 설계했다고 한다.

## 비평

### 추적기가 아는 숫자라는 한계

수집 방식은 UDP tracker에 seeder 수를 묻는 것이다.
이 값은 그 tracker에 자신을 알린 peer의 수이고,
추적기 없이 DHT나 peer 교환으로 연결되는 seeder는 포함되지 않을 수 있다.
따라서 Dead 등급 6,390개 가운데 실제로 받을 수 없는
토렌트의 비율은 이 숫자만으로는 알 수 없다.
이것은 일반적인 BitTorrent의 성질에서 나온 추론이며,
README는 이 오차를 설명하지 않는다.

댓글에서도 추적기에 대한 경험이 갈렸다.
daishi55는 qBittorrent가 다른 토렌트는 모두 받는데 이 토렌트들은 추적기에서
메타데이터를 전혀 받지 못한다고 썼고,[^daishi55] sammy2255는 추적기는 정상이며
ISP가 막고 있을 가능성이 크다고 답했다.[^sammy2255]
하나의 수집 지점에서 본 값이 사용자 환경에서 같은 결과를 낸다는 보장은 없다.

### 화면과 README의 불일치

화면은 데이터를 갱신하려면 저장소를 복제해 스크립트를 돌리고 PR을 보내라고
안내하지만, README는 GitHub Actions가 2시간마다 자동으로 갱신한다고 적는다.
HN에서 zymhan이 이 문구를 인용하자 Alifatisk는 실시간인 줄 알았다고
했고,[^zymhan] `__MatrixMan__`도 상류가 수동 갱신인 줄 알고 자기 갱신 스크립트를
만들었다가 이미 자동화되어 있음을 알았다고 밝혔다.[^matrixman-actions]
수치도 어긋난다.
README의 현황 표에서 Healthy를 뺀 세 등급을 더하면
22,780개로 전체의 약 89.7%인데, 바로 아래 문장은 86%라고 쓴다.
다른 시점의 값이 섞인 것으로 보이지만, 가장 눈에 띄는
숫자가 서로 다르다는 점은 대시보드의 신뢰에 영향을 준다.

### 무엇을 맡게 되는지 알려 주지 않는 선택

Seed Generator는 용량과 위험도로 토렌트를 고르지만,
고른 토렌트에 무엇이 들어 있는지는 거르지 않는다.
내용 토렌트와 메타데이터 토렌트를 나누는 필터가 있을 뿐이다.
ulrikrasmussen은 데이터 세트를 누가 큐레이션하는지 모르면 아동 성착취물을
의도치 않게 seeding할까 걱정된다고 했다.[^ulrikrasmussen]
EugeneOZ는 책만 맡고 싶다고 했고,[^EugeneOZ]
avazhi는 책만 따로 고르는 방법이 보이지 않는다고 했다.[^avazhi]
pocksuppet은 Sci-Hub가 자체 토렌트를 갖고 있어서 Anna's Archive는 이를 복제하지
않고 색인한다고 답했는데,[^pocksuppet-scihub] 이 정보는 화면에서 얻을 수 없다.

법적 위험도 안내되지 않는다.
zwnzero는 15세에 토렌트로 적발되어 변호사 비용으로 1,200유로를 낸 경험을 들며
seeding하려면 무엇을 하는지 정확히 알라고 썼다.[^zwnzero]
VPS에서 seedbox를 돌리라는 조언에 slow_typist는 해당 업체의
약관에 고객의 활동으로 업체가 소송을 당하면
손해와 변호사 비용을 고객이 부담한다는 조항이 있다고 인용했다.[^slow_typist]
README는 자원봉사자에게 어디까지 안내해야 하는지 말하지 않는다.

### 목록 없는 보존

토렌트가 살아 있다고 해서 책을 찾을 수 있는 것은 아니다.
q17은 파일 이름이 MD5 같은 해시이고 확장자도 없는 점을 지적하며
읽을 수 있는 형태로 되돌리는 방법을 물었다.[^q17]
pocksuppet은 Anna's Archive가 메타데이터 색인을
데이터 저장소와 따로 보관했다고 답했다.[^pocksuppet-index]
같은 사람이 Myrient를 예로 들어 큐레이션 없이는 데이터가 살아 있어도
중요성이 점점 낮아진다고 했다.[^pocksuppet-curation]
ATor의 검색 색인은 이 문제를 겨냥하지만 아직 호스팅되지 않아서,
지금의 대시보드는 바이트의 생존만 보여 준다.

## 인사이트

### 서버가 사라진 자리에 도구가 먼저 생긴다

HN 토론에서는 대시보드를 둘러싼 도구가 세 가지 확인된다.
`__MatrixMan__`의 시계열 포크, kami23의 Transmission 연동 도구, 그리고
sneak이 전날 직접 만들어 localhost에서 돌린다는 같은 앱이다.[^sneak]
sneak이 장점으로 꼽은 것은 상태를
JSON으로 두어 정적 호스팅할 수 있다는 점이다.[^sneak]
공개된 JSON 한 개가 사실상 API가 되어,
중앙 서버가 없어도 주변 도구가 계속 붙을 수 있다.
조율이 약한 쪽에 자원봉사자가 모일수록 데이터 형식이 중요해진다.

### 가용성과 접근성은 서로 다른 문제다

Seeder 수는 바이트가 어딘가에 있는지를 말하고,
사용자가 원하는 책을 찾는지는 말하지 않는다.
Anna's Archive가 내려간 지금, 토렌트 안의 파일은 보존되어도
그것이 어느 책인지 알려 주는 색인은 다른 토렌트에 따로 있다.
HN에서는 Swarmholler라는 별도의 색인 도구가 소개되었고,[^rendx-index]
ATor도 자체 색인기를 만들고 있다.
도서관 보존에서 복사본을 여러 곳에 두는 원칙이 오래된 것처럼,
보존의 두 번째 층은 복사본이 무엇인지 아는 목록이다.
이 두 층이 서로 다른 팀에서 따로 만들어지는 점이 지금 구조의 위험이다.

### 원본 서버가 사라지면 해시가 진본의 근거가 된다

tito는 AI가 무엇이든 탐지 불가능하게 위조할 수 있게 되기 전에
디지털 파일 전체의 SHA-256 해시를 모으는 일을 하고 있다고 했다.[^tito]
이에 dns_snek은 토렌트에는 파일 단위 해시가 없고
조각별 SHA1 해시만 있다고 설명했다.[^dns_snek]
nodja는 v2 토렌트를 언급했는데,
BitTorrent v2는 파일마다 SHA-256 기반 해시 트리를 쓴다.
원래 서버가 사라진 뒤에는 토렌트 파일과 그 해시가
내용이 변조되지 않았다는 유일한 기준점이 된다.
seeder를 늘리는 일과 별개로, 어떤 해시를
믿을지 합의하는 일이 보존의 신뢰를 정한다.

---

[^throwaway89201]: <https://news.ycombinator.com/item?id=50956543>

[^rendx]: <https://news.ycombinator.com/item?id=50956089>

[^matrixman]: <https://news.ycombinator.com/item?id=50962237>

[^irdc]: <https://news.ycombinator.com/item?id=50964089>

[^tzu321]: <https://news.ycombinator.com/item?id=50955229>

[^duskwuff]: <https://news.ycombinator.com/item?id=50955307>

[^rincebrain]: <https://news.ycombinator.com/item?id=50955332>

[^nodja]: <https://news.ycombinator.com/item?id=50955830>

[^kami23]: <https://news.ycombinator.com/item?id=50959894>

[^daishi55]: <https://news.ycombinator.com/item?id=50957759>

[^sammy2255]: <https://news.ycombinator.com/item?id=50962498>

[^zymhan]: <https://news.ycombinator.com/item?id=50957112>

[^matrixman-actions]: <https://news.ycombinator.com/item?id=50962237>

[^ulrikrasmussen]: <https://news.ycombinator.com/item?id=50962322>

[^EugeneOZ]: <https://news.ycombinator.com/item?id=50958021>

[^avazhi]: <https://news.ycombinator.com/item?id=50958692>

[^pocksuppet-scihub]: <https://news.ycombinator.com/item?id=50963513>

[^zwnzero]: <https://news.ycombinator.com/item?id=50964045>

[^slow_typist]: <https://news.ycombinator.com/item?id=50963114>

[^q17]: <https://news.ycombinator.com/item?id=50955451>

[^pocksuppet-index]: <https://news.ycombinator.com/item?id=50963514>

[^pocksuppet-curation]: <https://news.ycombinator.com/item?id=50959157>

[^sneak]: <https://news.ycombinator.com/item?id=50957186>

[^rendx-index]: <https://news.ycombinator.com/item?id=50956063>

[^tito]: <https://news.ycombinator.com/item?id=50962974>

[^dns_snek]: <https://news.ycombinator.com/item?id=50964117>
