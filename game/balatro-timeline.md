# Balatro 개발 연대기

원문: [The Balatro Timeline](https://localthunk.com/blog/balatro-timeline-3aarh)

HN 토론: <https://news.ycombinator.com/item?id=50657346> (398점, 102개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/su44v6/balatro_timeline>

GN 토론: <https://news.hada.io/topic?id=37988>

## 요약

Balatro를 만든 LocalThunk가 개발 시작 약 3년 뒤에 쓴 연대기다.
자신이 개발 과정을 거의 기록하지 않았고 인터뷰에서 세부를 서로 다르게 말하곤
해서, 시간순으로 모든 일을 적어 두려는 글이라고 밝힌다.
2021년 12월부터 2024년 2월 20일 출시일까지를 다룬다.

시작은 IT 직장에서 모아 둔 3주 휴가였다.
이때 만든 프로젝트 폴더가 훗날 Balatro가 된다.
처음 아이디어는 친구들과 즐기던 카드 게임 Big Cheat의 온라인 대전판이었지만,
12월 말의 괴상한 시제품에 이미 CHIP × MULT 점수 방식이 들어 있어 그 아이디어를
곧 버렸다.
Northernlion의 영상으로 본 Luck Be a Landlord의 점수 공략이 방향을 잡았다고
한다.
그는 이후 로그라이크 게임을 일부러 하지 않았다.
취미로 만드는 즐거움이 실수와 바퀴의 재발명에 있다고 보았기 때문이다.

주요 이정표는 다음과 같다.

| 시기          | 일                                                                        |
| ------------- | ------------------------------------------------------------------------- |
| 2021년 12월   | 프로젝트 시작, 12월 20일 지금까지 쓰는 작업 폴더 생성                     |
| 2022년 1~2월  | 작업 제목 Joker Poker, 조커와 보스 블라인드 추가                          |
| 2022년 3월    | 의욕이 떨어져 프로젝트를 완전히 멈춤                                      |
| 2022년 5월    | 복귀, 처음으로 Steam 출시를 생각, LocalThunk라는 이름이 생김              |
| 2022년 8월    | 친구의 높은 평가로 범위를 크게 늘림                                       |
| 2023년 1월    | 파트너의 이직으로 이사하며 퇴사, 전업으로 개발                            |
| 2023년 3~4월  | Fiverr로 음악 의뢰, 이름을 Balatro로 확정, Steam 등록비 100달러           |
| 2023년 5월    | 처음으로 Slay the Spire를 해 봄, 공개 베타 업로드, 위시리스트 48개        |
| 2023년 6~7월  | Playstack 스카우트 접촉, Dan Gheesling과 Northernlion 방송, 퍼블리싱 계약 |
| 2023년 9~10월 | 새 데모 공개, Steam Next Fest                                             |
| 2024년 1월    | 스트리머 초청 대회, 출시일 2월 20일 발표                                  |
| 2024년 2월    | 2월 19일 리뷰 해금, 2월 20일 출시                                         |

Steam 위시리스트는 이 글이 달마다 기록한 수치로 추이를 볼 수 있다.

| 시점            | 위시리스트 |
| --------------- | ---------- |
| 2023년 5월 말   | 48         |
| 2023년 6월 10일 | 183        |
| 2023년 6월 말   | 2,440      |
| 2023년 7월 말   | 28,661     |
| 2023년 8월 말   | 38,011     |
| 2023년 9월 말   | 49,791     |
| 2023년 10월 말  | 77,380     |
| 2023년 11월 말  | 87,280     |
| 2023년 12월 말  | 94,212     |
| 2024년 1월 말   | 114,977    |
| 출시일          | 208,401    |

출시 전날인 2월 19일 PC Gamer가 91점을 주었고,
그날 Metacritic과 OpenCritic에서 모두 90점을 넘었다.
저자는 평점이 6~7점일 줄 알았다고 쓴다.
출시는 예정보다 15분 일찍 했고, 몇 시간 뒤 Steam에서 5만 장이 팔렸으며 수익은
60만 달러를 넘었다.
첫날 Steam 판매량은 11만 9천 장이다.
출시 규모는 예상보다 10~20배 컸다고 한다.

비용도 적혀 있다.
2023년 8월부터 수면과 심장에 문제가 생겼고, 2024년 1월 불안 발작으로 의사를
찾았다.
의사는 심장마비나 심부전이 아니라 불안 발작이라고 했다.
저자는 대중과 마감 압박이 이어진 긴 스트레스의 결과라고 쓴다.

## 분석

### 속도와 멈춤

시작에서 출시까지 약 26개월이다.
처음 약 13개월은 휴가와 저녁·주말에 하는 취미였고, 2023년 1월 퇴사 뒤 약
13개월은
전업 개발이었다.
2022년 3월에는 열정이 식어 프로젝트를 완전히 멈췄다.
저자는 의욕이 사라지면 멈추는 습관이 소진을 막고 죄책감 없이 쉬었다가 돌아오게
한다고 설명한다.
멈춤 두 달 뒤 복귀한 5월이 처음으로 Steam 출시를 떠올린 때이므로,
이 멈춤이 개발 중단의 위험이 아니라 방향이 정해지는 계기였던 셈이다.

### 피드백 중심으로의 전환

2023년 5월 공개 베타에서 피드백이 들어오며 저자는 직감만 따르던 방식에서
플레이어 중심 개발로 옮겼다고 쓴다.
Discord 서버를 열고 비공개 테스터 서버도 두었으며,
데모와 베타 플레이어가 자신보다 게임을 잘 안다고 느꼈다.
HN의 dr_kiszonka는 저자가 피드백을 적극적으로 찾고 행동으로 옮긴다는 점이 다른
개발자와 구분된다고 썼다.[^dr_kiszonka]
sevenzero는 그것이 사람 비위를 맞추는 방식이며 자기 것을 만들려면 배신이라고
답했다.[^sevenzero]
글의 서술은 이 긴장을 직접 다루지 않고 두 접근을 함께 쓴 경험을 적는다.

## 비평

### 운의 비중

HN의 반응에서 가장 큰 덩어리는 이 이야기에서 운이 얼마나 컸느냐였다.
trickz49는 스트리머에게 우연히 발견되는 추첨 같은 구조가 의욕을 꺾는다고
했고,[^trickz49]
umvi는 큰 스트리머가 게임을 한 일이 마케팅 눈덩이를 만들었으며 그것이 없었다면
묻혔을 것이라고 썼다.[^umvi]
marcus_holmes는 성공이 대체로 운이며 좋은 후크와 적은 버그, 괜찮은 그래픽과
소리는 기본 조건일 뿐이라고 정리했다.[^marcus_holmes]
글의 서술은 이를 뒷받침한다.
위시리스트가 6월 말 2,440개에서 7월 말 28,661개로 뛰는 구간에 Northernlion의
방송이 있다.
다만 그 방송 전에도 이미 Playstack 접촉과 베타 입소문이 있었고,
저자는 그 순서를 말하지만 어느 것이 얼마나 기여했는지는 쓰지 않는다.

### 복제 가능성

galkk는 LLM 시대에는 이런 일이 불가능하며 게임이 복제되어 모방자에 묻힐 것이라고
했다.[^galkk]
nkzd는 모두 그렇게 말하지만 실제로 복제되어 묻힌 게임이 어느 것이냐고
되물었다.[^nkzd]
이는 이 글이 다루지 않는 질문이다.

### 건강 비용

Lobste.rs의 tiniuclx는 성공이 저자에게 육체적 부담을 준 것이 안타깝다고
했다.[^tiniuclx]
HN의 DangIsATyrant와 rathboma도 불안이 나아졌기를 바란다고
적었다.[^DangIsATyrant][^rathboma]
글은 이 부분을 건조하게 적고 출시 이후의 회복은 다루지 않는다.

## 인사이트

### 독창성을 지키려는 선택

저자가 2023년 5월에야 Slay the Spire를 처음 했다는 대목은 Lobste.rs의 jcalabro가
짚었다.
무리를 무시하고 자기 방식으로 만든 뒤 장르를 탐험하는, 예상과 반대의 순서라는
것이다.[^jcalabro]
thiht는 Balatro를 이야기나 메시지 없이 오로지 게임 자체를 위한 게임이라고
보았고,[^thiht]
inactive-user는 Joker 메커니즘이 어디가 혁신이냐고 물었다.[^inactive-user]
이 연대기가 주는 점은 성공의 원인을 하나로 고르는 일이 아니라,
의욕에 따라 멈추고 복귀하는 습관, 단계마다 피드백 경로를 늘린 것,
출시 직전까지 이어진 소진을 함께 읽는 일이다.

---

[^dr_kiszonka]: <https://news.ycombinator.com/item?id=50674548>

[^sevenzero]: <https://news.ycombinator.com/item?id=50675111>

[^trickz49]: <https://news.ycombinator.com/item?id=50674034>

[^umvi]: <https://news.ycombinator.com/item?id=50675235>

[^marcus_holmes]: <https://news.ycombinator.com/item?id=50675271>

[^galkk]: <https://news.ycombinator.com/item?id=50675325>

[^nkzd]: <https://news.ycombinator.com/item?id=50675430>

[^DangIsATyrant]: <https://news.ycombinator.com/item?id=50673908>

[^rathboma]: <https://news.ycombinator.com/item?id=50674039>

[^tiniuclx]: <https://lobste.rs/s/su44v6/balatro_timeline#c_tiywch>

[^jcalabro]: <https://lobste.rs/s/su44v6/balatro_timeline#c_14pzbd>

[^thiht]: <https://lobste.rs/s/su44v6/balatro_timeline#c_cig7re>

[^inactive-user]: <https://lobste.rs/s/su44v6/balatro_timeline#c_ka3vhl>
