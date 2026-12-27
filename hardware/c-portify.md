# C-Portify: USB-B 포트를 USB-C로 바꾸는 개조 기판

<https://github.com/1c3d1v3r/C-Portify>

HN 토론: <https://news.ycombinator.com/item?id=51047663> (232점, 73개 댓글)

## 소개

C-Portify는 기기의 관통홀 USB-B 커넥터를 USB-C로 바꾸는 작은 개조 기판이다.
Pasi Lassila가 만들었고 CC BY-SA 4.0 라이선스이다.
저장소에 Gerber 파일, 부품 목록, 배치 파일이 있으며,
별도의 프로젝트 사이트는 없다.
PCBway의 공유 프로젝트로 주문하거나 원하는 업체에 맡길 수 있다.

본체 기판은 1.6mm, 앞판은 1.2mm 두께이다.
필자는 첫 주문의 남은 기판으로 3개들이 부품 키트를 10€,
조립품을 15€에 EU 안에서 판다고 적었다.

## 조립과 설치

| 순서 | 작업                                                        |
| ---- | ----------------------------------------------------------- |
| 1    | 커넥터 J1과 저항 R1, R2를 납땜한다                          |
| 2    | 앞판 위쪽 패드에 납을 넉넉히 올려 커넥터에 붙이고 맞춘다    |
| 3    | 앞판 옆 패드를 본체에 납땜한다(케이스가 없으면 생략 가능)   |
| 4    | 기기의 USB-B 커넥터를 떼고 구멍을 청소한다                  |
| 5    | 옆 구멍 하나만 먼저 납땜해 위치를 확인한 뒤 나머지를 붙인다 |

작은 구멍 네 개는 전선이나 잘라 낸 부품 다리로 잇는다.
옆의 호 모양 돌출부는 두거나 잘라 낸다.
처음에는 가장자리 반구멍(castellated hole)을 썼지만 제작비 때문에 바꿨다.

## 분석

쓸모는 케이블을 하나로 모으는 데 있다.
MIDI 키보드나 오디오 장비처럼 USB-B를 쓰는 기기를 오래 쓰는 사람에게 맞는다.
HN의 ElijahLynn은 MIDI 키보드와 루퍼를 개조하겠다고 말한다.[^ElijahLynn]

mlam88은 부품 목록의 R1, R2가 5.1kΩ이라서,
A-C 케이블뿐 아니라 C-C 케이블로도 5V를 받을 수 있다고 짚는다.[^mlam88]
이 두 저항이 있어야 충전기 쪽이 기기를 알아본다.

## 비평

가장 큰 반론은 USB-B가 더 튼튼하다는 것이다.
donatj는 책상에 고정해 두는 장비에는 USB-C가 약하고,
USB-B의 기계적 강도가 낫다고 말한다.[^donatj]
개조하면 커넥터가 작은 기판과 납땜에 실리므로,
케이블을 자주 당기는 환경에서는 강도를 확인해야 한다.

개조에는 탈납과 납땜이 필요하고 기기 보증에 영향을 줄 수 있다.
theodric은 열지 않고 꽂는 USB-B-C 어댑터를
스캐너와 직렬 어댑터에 쓴다고 말한다.[^theodric]

속도는 원래 포트를 넘지 못하며 amelius는 여전히 USB 2 속도라고 적는다.[^amelius]
ChrisMarshallNY는 상품으로 팔려면 UL, CE,
FCC 인증이 걸림돌이 될 수 있다고 본다.[^ChrisMarshallNY]

## 인사이트

커넥터 통일은 새 기기의 규격만으로 끝나지 않는다.
이미 있는 장비의 수명이 길수록, 작은 개조 부품이 그 사이를 메우는 역할을 한다.

개조 전에 견줄 것은 비용보다 사용 방식이다.
한 번 꽂아 두는 장비라면 그대로 두는 편이 낫고, 자주 들고
다니며 케이블을 줄이려는 장비라면 값어치가 생긴다.

---

[^ElijahLynn]: <https://news.ycombinator.com/item?id=51052010>

[^mlam88]: <https://news.ycombinator.com/item?id=51058791>

[^donatj]: <https://news.ycombinator.com/item?id=51058187>

[^theodric]: <https://news.ycombinator.com/item?id=51054705>

[^amelius]: <https://news.ycombinator.com/item?id=51054436>

[^ChrisMarshallNY]: <https://news.ycombinator.com/item?id=51054035>
