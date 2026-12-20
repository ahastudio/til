# PortWatch VI GTA VI PC 포팅 추적 사이트

<https://portwatch-vi.xyz/>

<https://github.com/4lwayz/portwatch-vi>

HN 토론: <https://news.ycombinator.com/item?id=50957790> (609점, 543개 댓글)

GN 토론: <https://news.hada.io/topic?id=39279>

## 소개

PortWatch VI는 유출된 Xbox Series용 GTA VI 빌드를 PC에서 돌리려는
커뮤니티의 시도를 모아 한 눈금으로 점수를 매기는 팬 제작 추적 사이트다.
첫 화면의 질문은 GTA VI가 아직 PC에서 도느냐는 것이고, 머리글의 답은
“아직 아니다”이지만 순위표에는 플레이 가능 단계에 이른 빌드가 올라 있다.
사이트는 Rockstar, Take-Two, Microsoft와 관계가 없다고 밝히고,
유출된 게임 파일, 키, 실행 파일을 올리거나 연결하지 않는다고 적는다.
소스는 GitHub Pages로 배포되는 정적 사이트다.
편집 평가는 `data/tracker.json`, 사용자 시험 집계는
`data/community.json`에 있고, 정찰 스크립트가 3시간마다 갱신한다.

### 화면 구성

| 구역          | 내용                                                        |
| ------------- | ----------------------------------------------------------- |
| Race          | 빌드별 진행도 순위표, 하드웨어와 운영체제 필터              |
| Mods          | 런처, 메뉴, 멀티플레이어, 수정 도구 목록                    |
| News          | 유출 이후 단속, 유출 확인, 법적 소식, 사기 사례의 짧은 요약 |
| Scoring       | 진행도 계산 방식                                            |
| FPS estimator | 내 PC에서의 예상 프레임                                     |
| Lab           | 사용자가 직접 빌드를 시험해 보고하는 곳                     |

### 점수 체계

진행도는 100%까지의 한 눈금이다.
처음 30%는 사다리다.
빌드가 불러오기, 부팅, 메뉴, 월드 진입, 플레이 가능 단계를
차례로 통과할 때마다 채워지고, 각 단계는 앞 단계를 필요로 한다.
나머지 70%는 잘 돌아가는 정도다.
프레임 속도, Xbox Series X와 얼마나 비슷해 보이는지, 필요한 메모리로 채워진다.
100%는 중간 사양 PC에서 콘솔과 같은 화질로 30 fps가 나오는 경우다.

단계는 시험자가 3명 이상 도달해야 인정된다.
월드 진입부터는 스크린샷이나 로그도 필요하다.
프레임, 화질, 메모리 항목은 플레이 가능 단계에 이른 뒤에만 계산한다.
2026년 11월 30일부터는 Lab의 시험 보고에서 나온 점수가
사이트의 주된 진행 막대와 순위표를 정한다.
Lab의 시험 기준은 RTX 4070과 Ryzen 7 7700X급 PC에서 1440p를 4K 출력으로
업스케일하고, 레이 트레이싱을 켜고, 프레임 생성을 끄는 것이다.
FPS estimator는 최근 30일 안의 시험 보고 중 사용자의 PC와
비슷한 것에 가중치를 주어 중앙값과 가운데 80%의 범위를 보여 준다.

### 데이터 현황

Lab 집계(`community.json`)의 기준 시각은 2026년 12월 19일 15시 52분(UTC)이다.
시험자는 3,052명, 보고는 4,891건이다.
등록된 빌드는 103개이고 그중 58개가 시험 중이다.

| 빌드             | Lab 점수 | 시험자 | 평균 프레임(보고 범위) | 시간당 충돌 |
| ---------------- | -------- | ------ | ---------------------- | ----------- |
| PengVIn          | 97.2     | 119명  | 33.9 fps (32.4~35.4)   | 0.04회      |
| vodka            | 93.6     | 776명  | 28.4~29.8 fps          | 0.13회      |
| larp-more-better | 93.6     | 63명   | 27.2~31.1 fps          | 0.28회      |

편집 평가(`tracker.json`)의 값은 다음과 같다.

| 항목                       | 값                                     |
| -------------------------- | -------------------------------------- |
| 추적하는 노력              | 77개 (tracked 44, watchlist 33)        |
| 편집 평가의 선두 진행도    | 91.3%, 상위 3개 평균 89.3%             |
| GTA VI 관련 DMCA 로그 항목 | 20건(11월 24일~12월 15일), 저장소 81개 |
| 삭제된 빌드                | 10개                                   |
| 경고한 사기 유형           | 8가지                                  |
| 도구 목록                  | 25개                                   |
| 새 후보                    | 30개                                   |

노력 77개 가운데 70개는 자기 보고이고, PortWatch가 확인한 것은 6개다.
평가자 표기는 59개가 `claude`, 18개가 `manual`이다.
편집 평가의 선두 진행도는 11월 21일 6.3%, 11월 23일 30%, 12월 17일부터 91.3%다.

### 유출 경위와 단속

사이트는 실행 파일이 11월 23일에 풀렸다고 적는다.
Cyberleek가 그날 14시 36분(UTC)에 빠진 실행 파일이 나왔다고
알렸고, XDA Developers와 DSOGaming 등이 이를 보도했지만
파일이 진본이라는 확인은 없고 Rockstar도 유출을 확인하지 않았다고 설명한다.

단속 기록은 사이트의 뉴스 항목에 있다.
11월 24일 Take-Two의 첫 포팅 단속으로 Leonida와 포크 3,007개가 비활성화되었다.
11월 27일에는 GitHub가 Belobug의 빌드를 서비스 약관 위반으로 내렸다.
12월 1일에는 VIctory와 그 포크를 겨냥한 DMCA 통지 11건이 나왔고,
12월 3일에 10건이 더 이어졌다.
12월 11일에는 LarpCity의 자체 호스팅 저장소를
지목한 통지가 Cloudflare에 전달되었다고 한다.
사이트는 이 마지막 통지를 프로젝트 소유자의
말로만 전하며 통지 원문은 보지 못했다고 쓴다.

### 사기 경고

사이트는 “GTA 6 PC 설치 파일”을 내세우는 저장소를 악성코드로 다룬다.
11월 19일 몇 분 간격으로 만들어진 “GTA 6 Switch Version PC Emulator
2026” 저장소 33개가 서로 별을 눌러 인기를 만든 사례를 든다.
HTML뿐인 “PC 버전” 랜딩 페이지와 유출 소식에
편승한 가짜 설치 프로그램도 같은 목록에 있다.
이 목록의 저장소 이름은 링크 없이 개수만 센다.

### 수집 방식

정찰 스크립트는 GitHub와 GitLab 검색, Hacker News, Bluesky, Mastodon,
Lemmy, 4chan, Reddit, Twitter에서 GitHub 링크를 뽑아 새 후보를 찾는다.
Google News와 Bing News에서 헤드라인을 모으고,
GitHub의 공개 DMCA 로그에서 Take-Two와 Rockstar의 새 통지를 감시한다.
등록된 저장소의 별, 포크, 이슈, 마지막 푸시, 최근 7일 커밋, 삭제 여부(404와
DMCA 차단을 뜻하는 451)를 새로 고치고, README의 해시를 비교해 “GTA VI가
부팅된다” 같은 새 주장이 생기면 확인되지 않은 주장 배너를 붙인다.

## 분석

### 하나의 눈금이 바꾸는 경쟁

이 사이트의 핵심은 서로 다른 접근을 하나의 진행도로 환산한 점이다.
등록된 노력의 접근은 호환 계층(compatibility layer)이 대부분이고,
정적 재컴파일, 고수준 에뮬레이션, 재링커 같은 방식이 소수다.
같은 눈금에서 보이면 방식의 우열은 결과로 비교된다.
각 빌드는 자기 카드에 막대와 이정표, 막힌 곳을 갖고,
순위표는 가장 진행된 것을 위에 둔다.

HN에서 rendaw는 이 사이트가 무엇인지,
포팅 하나인지 서로 다른 포팅의 비교인지 물었고,
drbscl은 서로 다른 포팅의 소식을 모은 집계 사이트라고 답했다.[^rendaw][^drbscl]
이 사이트는 포팅을 만들지 않고 포팅 사이의 조율에 해당하는 일을 한다.

### 호환 계층이 포팅보다 빠르게 쓰인 이유

HN에서 Reason077이 이 포팅이 어떻게 이뤄지느냐고 묻자 gazebo2는 Xbox 빌드가
유출되었고 x86을 쓰므로 다른 플랫폼으로 옮기기 쉽다고 답했다.[^gazebo2]
forfex는 대부분 Xbox용 Wine이나 Proton 같은 것이고
호환 계층이라고 부른다고 설명했다.[^forfex]
embedding-shape는 게임 자원이 필요하고 직접 짜인 것은
바이너리 쪽의 실행 지원이며, 마우스와 키보드 입력 같은
부분이 추가로 만들어진다고 덧붙였다.[^embedding-shape]

성능이 기대에 못 미치는 이유도 구조에서 나온다.
drnick1이 콘솔 사양용인데 왜 이렇게 무거운지 묻자,
zamalek은 콘솔이 통합 메모리(unified memory)를 전제로 만들어 PC의
시스템 메모리와 VRAM 사이 지연이 문제가 된다고 답했다.[^zamalek]
theodric도 Xbox 실행 파일을 감싸는 방식이어서
텍스처를 두 메모리 사이로 복사하는 비용이 생긴다고 설명했다.[^theodric]

### 숫자가 말하는 수준과 사용자가 말하는 수준

Lab 집계의 1위 PengVIn은 평균 33.9 fps이고, 보고 범위는 32.4~35.4 fps다.
보고 125건 가운데 Linux가 89건(평균 33.3 fps), Windows가 28건(36.8 fps)이다.
HN에서는 그보다 높은 보고가 나왔다.
sho_hn은 9070XT와 9950X3D, 최신 Mesa와 radv에서 30 fps보다 훨씬 높게 나온다고
했고,[^sho_hn] whalesalad는 CachyOS에서 평균 45 fps에
프레임 생성 두 배로 80~90 fps를 얻는다고 했다.[^whalesalad]
smcleod는 Linux에서 프레임 생성 없이 45~55 fps, 있으면
70~95 fps라고 했고,[^smcleod] pdntspa는 5060 Ti에서
1440p로 30~40 fps(DLSS 프레임 생성 2배)라고 했다.[^pdntspa]
dawnerd는 FSR을 켠 40 fps를 말하는 것은 오해를 부른다고 지적했다.[^dawnerd]

## 비평

### 두 개의 점수 체계

편집 평가의 선두 91.3%는 Belobug의 것이다.
Belobug는 저장소와 계정이 11월 27일 GitHub에 의해 삭제되었는데도
진행도가 전체 수치에 계속 반영된다고 표시된다.
순위표를 정하는 것은 Lab 점수이지만, 편집 평가가 같은
사이트에 남아 있어 독자는 선두 숫자가 둘이라는 점을 알아야 한다.

Lab의 선두도 표본이 고르지 않다.
PengVIn의 보고 125건 가운데 증거가 붙은 것은 28건이다.
제조사별로는 AMD가 107건에 평균 33.6 fps이고 NVIDIA는 10건에 18.1 fps다.
시험 기준 PC가 RTX 4070급인데 NVIDIA 보고의 평균은 30 fps에 못 미치므로,
97.2점은 AMD 카드와 Linux 보고가 이끈 값이다.
시험자 수 119명과 달리 Lab 전체 시험자는 3,052명이어서
PengVIn의 표본은 전체의 4% 남짓이다.

### 제목이 가리키는 Linux 보고

HN의 제목은 GTA VI가 이제 Linux에서 30 FPS로 가능하다고 말한다.
Lab 데이터에서 1위 빌드의 Linux 보고는 89건에 평균 33.3 fps여서 제목과 맞는다.
같은 사이트의 편집 평가에서 Linux를 명시한 노력 TuxBox와
Port of the Americas는 플레이어 선택 화면이나 이야기 도입까지만
갔고, TuxBox는 도입 약 10분 뒤에 충돌했다고 적혀 있다.
Linux에서 돈다는 말은 빌드마다 근거의 수준이 다르다.

### 스폰서와 단속 대상 사이의 거리

사이트는 Instant Gaming의 후원을 받으며,
표시된 링크로 구매가 이루어지면 수수료를 받는다고 밝힌다.
finger는 포팅 추적 사이트에 게임 자체를 파는 광고가 붙은 점을 꼬집었다.[^finger]
후원 사실은 숨겨져 있지 않다.
다만 유출 빌드를 돌리려는 시도를 다루는 사이트가 합법 구매 링크로
수익을 얻는 구조는, 독자가 사이트의 선택을 어떻게 읽을지에 영향을 줄 수 있다.

## 인사이트

### 유출된 것이 소스가 아니라 실행 파일이라서 생기는 일

이번 사건에서 유출된 것은 소스 코드가 아니라 콘솔용 실행 파일이다.
소스가 없어도 x86 실행 파일은 호환 계층이 그대로
실행할 수 있어서, 포팅이 아니라 번역이 된다.
HN에서 heroiccocoa는 이런 비공식 포팅이 공식 PC 버전의
노력을 줄일 것이라고 했고,[^heroiccocoa]
RealityVoid는 이것이 시장의 5%도 안 될 것이라고 반박했다.[^RealityVoid]
Sohcahtoa82는 공식 PC 버전을 앞당기는 계기가 되기를 바랐다.[^Sohcahtoa82]

사이트가 파일을 올리지 않는다는 문구는 사이트의 책임을 가르지만,
실행 파일이 있어야 작동한다는 사실은 그대로 남는다.
Upvoter33이 윤리를 묻자 SXX는 적대적 상호운용성(adversarial
interoperability)이므로 윤리 문제가 없고
라이선스를 사면 된다고 답했고,[^Upvoter33][^SXX]
trwhite는 허락 없는 실행은 도둑질이라고 맞섰다.[^trwhite]
두 입장이 같은 사실을 다르게 읽는 이유는 유출 파일이
공식 경로로 구한 것이 아니라는 점을 어디에 놓느냐에 달렸다.

### 만드는 속도와 지우는 속도의 비율이 바뀌었다

이 사이트에 따르면 11월 24일부터 12월 15일까지 GitHub DMCA 로그에
GTA VI 관련 통지 20건, 저장소 81개가 올랐다.
randunel은 하루 두 건쯤 통지가 올라오고
Rockstar가 속도전처럼 하고 있다고 전했다.[^randunel]
한편 이 사이트가 추적하는 노력은 77개이고, 새 후보가 계속 발견된다.

HN에서는 이 속도가 AI 에이전트에 기대고 있다는 말이 여러 번 나왔다.
John23832는 AI에게 이 조각들로 60 fps를 맞추라고 반복해서
시켰을 뿐이라고 했고,[^John23832] whalesalad는 빌드와 조정,
업그레이드 전 과정에 토큰 값으로 약 30달러를 썼다고 했다.[^whalesalad-cost]
kelnos는 토큰을 최대한 빨리 태워 누가 먼저냐는
자랑을 얻는 일이 달갑지 않다고 했다.[^kelnos]
삭제는 저장소 단위로 일어나고 생성은 사람 한 명이 에이전트로
반복할 수 있다면, 단속은 개별 빌드보다 배포 경로(m00dy가
말한 DMCA에 강한 호스팅)로 옮겨 간다.[^m00dy]

### 우려는 포팅이 아니라 배포 방식으로 향한다

cornibies는 퍼블리셔가 실행 파일을 고객에게 아예 주지 않게 될 것이라고
내다보았고,[^cornibies] navigate8310은 다음에는 바이너리 출시 없이
클라우드 게임만 나올 것이라고 했다.[^navigate8310]
raydev는 내년에 이런 일을 단속하는 입법이 나올 것이라고 예상했다.[^raydev]

이 반응들은 한 번의 유출이 배포 방식 전체에 대한 우려로 번지는 모습을 보여 준다.
비슷한 반응은 [GTA 6 비공식 PC 구동](gta-6-pc-port.md)의
배포 구조를 향한 반응에도 있다.
이 우려가 실제 정책이 될지는 이 사이트의 데이터에서 알 수 없지만,
사이트가 적는 단속의 속도와 범위가 그 논의의 배경이 된다.

---

[^rendaw]: <https://news.ycombinator.com/item?id=50961797>

[^drbscl]: <https://news.ycombinator.com/item?id=50962234>

[^gazebo2]: <https://news.ycombinator.com/item?id=50958387>

[^forfex]: <https://news.ycombinator.com/item?id=50958498>

[^embedding-shape]: <https://news.ycombinator.com/item?id=50958712>

[^zamalek]: <https://news.ycombinator.com/item?id=50959778>

[^theodric]: <https://news.ycombinator.com/item?id=50959770>

[^sho_hn]: <https://news.ycombinator.com/item?id=50958949>

[^whalesalad]: <https://news.ycombinator.com/item?id=50960261>

[^smcleod]: <https://news.ycombinator.com/item?id=50963369>

[^pdntspa]: <https://news.ycombinator.com/item?id=50958420>

[^dawnerd]: <https://news.ycombinator.com/item?id=50960089>

[^finger]: <https://news.ycombinator.com/item?id=50958466>

[^heroiccocoa]: <https://news.ycombinator.com/item?id=50958606>

[^RealityVoid]: <https://news.ycombinator.com/item?id=50958661>

[^Sohcahtoa82]: <https://news.ycombinator.com/item?id=50958298>

[^Upvoter33]: <https://news.ycombinator.com/item?id=50965981>

[^SXX]: <https://news.ycombinator.com/item?id=50966047>

[^trwhite]: <https://news.ycombinator.com/item?id=50964781>

[^randunel]: <https://news.ycombinator.com/item?id=50965991>

[^John23832]: <https://news.ycombinator.com/item?id=50962597>

[^whalesalad-cost]: <https://news.ycombinator.com/item?id=50960261>

[^kelnos]: <https://news.ycombinator.com/item?id=50961847>

[^m00dy]: <https://news.ycombinator.com/item?id=50960295>

[^cornibies]: <https://news.ycombinator.com/item?id=50963677>

[^navigate8310]: <https://news.ycombinator.com/item?id=50958694>

[^raydev]: <https://news.ycombinator.com/item?id=50961286>
