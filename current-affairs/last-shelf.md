# The Last Shelf 분산 보존 app

<https://thelastshelf.org/>

<https://git.thelastshelf.org/thelastshelf/lastshelf>

HN 토론: <https://news.ycombinator.com/item?id=51137492> (440점, 79개 댓글)

GN 토론: <https://news.hada.io/topic?id=40124>

## 소개

The Last Shelf는 사용자가 읽는 책을 보관하고
BitTorrent로 다시 나누는 무료 open source app이다.
Anna’s Archive, LibGen, Z-Library와는 관계없는 독립 project이며,
그 도서관들이 공개한 metadata와 torrent 목록만 사용한다고 밝힌다.
server에는 제목, 저자, 파일이 든 torrent를 적은
catalog만 두고 책은 사용자끼리 주고받는다.

| 기능 | 내용                                                    |
| ---- | ------------------------------------------------------- |
| 찾기 | 1억 5,700만 개의 책과 논문 검색, 저자별 규칙 설정       |
| 받기 | 수 TB archive 안에서도 해당 책이 든 부분만 download     |
| 읽기 | app에서 읽고, app이 열려 있는 동안 다른 사람에게 upload |
| 보존 | 빌려준 disk에 보유자가 적은 약 1GB block을 채움         |

Windows 실행 파일, macOS와 Linux용 Python 배포본, Docker image를 제공한다.
실행 파일은 서명이 없어 Windows가 경고할 수 있고,
대신 공개 build 기록과 SHA-256 값을 제시한다.
익명 통계와 순위표 참여는 기본으로 꺼져 있다.
내려받고 나누는 상대에게는 IP 주소가 보이며,
무엇을 받는지는 사용자의 책임이라고 안내한다.

## 분석

### 보존의 단위를 쪼갠다

대부분의 사람은 3TB는 못 빌려줘도 1GB는 낼 수 있다.
희귀한 torrent를 약 1GB block으로 나눠 가장 적게
보관된 block을 배정하는 설계가 여기서 나온다.
참여 문턱을 낮춰 seed 수를 늘리려는 선택이다.

### 희귀성에 점수를 준다

보관자가 1명인 torrent는 GB당 10배,
2~3명은 4배, 4~10명은 1배, 그 이상은 0.25배다.
인기 있는 책에 몰리는 배분을 순위표로 바로잡으려는 장치다.

### 중심 site가 사라지는 문제

HN에서는 Anna’s Archive가 분산되어 있으리라 여겼는데
갑자기 문을 닫아 당황했다는 반응이 있었다.[^TFNA]
파일이 torrent에 있어도 목록과 seed가 없으면
찾지 못한다는 점이 이 project의 출발점이다.

## 비평

### 법적 위험의 비중

저작권이 있는 책을 upload하는 것은 여러 나라에서 불법이다.
안내는 VPN을 언급하고 책임을 사용자에게 둘 뿐, 보존 block 안에
무엇이 들었는지 모른 채 나누게 되는 위험은 설명하지 않는다.
tombert는 참여자의 IP가 모이는 구조가 소송의
표적이 될 수 있다고 우려한다.[^tombert]
Barrin92는 독일에서 P2P 참여자의 IP를 기록해 벌금을
청구하는 일이 오래 있었다고 덧붙인다.[^Barrin92]
한 사용자는 가정용 회선에서 20년간 아무 통보도 없었다고 하지만
[^tad_tough_anne] 개인 경험은 위험이 없다는 근거가 되지 않는다.

### 중앙에 남은 부분

책은 분산되어도 catalog와 block 배정, 순위표는 project의 server에 의존한다.
server가 닫히면 app이 무엇을 할 수 있는지 분명하지 않다.
사라지는 중심 site를 문제로 삼은 만큼 답이 필요한 지점이다.

### 사본의 품질과 중복

the-mitr는 중복본마다 품질이 달라 고해상도 scan과
OCR text가 섞여 있다고 지적한다.[^the-mitr]
seed 수만으로 배정하면 품질이 낮은 사본에도 같은 disk가 쓰인다.

## 인사이트

### 보존과 배포는 분리하기 어렵다

torrent로 지키는 순간 보관자는 배포자가 된다.
보존의 명분과 권리 침해의 위험이 한 동작에 묶여 있으므로, 저작권이 만료됐거나
허락된 자료만 담는 collection을 고를 수 있게 하면 참여 가능한 사람이 늘어난다.

### 점수는 seed를 모으지만 오래 두지는 않는다

순위표는 시작을 돕지만 몇 년의 보존은 습관과 비용의 문제다.
성패는 참여자 수보다 희귀 torrent의 seed가 해마다 유지되는지로 확인해야 한다.

### 사라지는 것은 file보다 색인이 먼저다

어떤 책이 어느 묶음에 있는지 모르면 사본이 남아도 쓸 수 없다.
catalog 자체를 주기적으로 배포하고
hash를 여러 곳에서 대조하는 것이 보존의 첫 단계다.

---

[^TFNA]: <https://news.ycombinator.com/item?id=51143423>

[^tombert]: <https://news.ycombinator.com/item?id=51143719>

[^Barrin92]: <https://news.ycombinator.com/item?id=51144220>

[^tad_tough_anne]: <https://news.ycombinator.com/item?id=51143684>

[^the-mitr]: <https://news.ycombinator.com/item?id=51143475>
