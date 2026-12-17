# Anna's Archive 운영 중단 공지

원문: [The end of Anna's Archive](https://annas-archive.gl/)

HN 토론: <https://news.ycombinator.com/item?id=50924202> (2859점, 698개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/mpr6jg/end_anna_s_archive>

GN 토론: <https://news.hada.io/topic?id=39134>

## 요약

Anna's Archive는 책과 논문을 모아 제공해 온 그림자 도서관(shadow library)이다.
사이트의 짧은 공지는 단속 조치로 보이는 일 때문에 서버에서 쫓겨났고,
서버와 데이터에 접근하지 못해 운영을 이어 갈 수 없으며
이것이 Anna's Archive의 끝이 될 가능성이 크다고 말한다.
자원봉사 팀은 무사하다고 한다.

데이터는 대부분 자원봉사자와 소수의 회사가 백업해 두었고,
팀은 장기 보존 방법을 찾겠다고 한다.
후원금도 대부분 접근할 수 없게 되었다.
매달 후원금은 서버를 겨우 유지할 수준이었고,
약간의 저축은 장기 보존에 쓰겠다고 한다.
후원금은 환불할 수 없으며, 언젠가 운영을 재개하면
기존 회원 자격을 지키려 노력하겠다고 한다.

공지는 앞으로의 공식 메시지가 Anna의 공개 PGP 키로 서명될 것이며
서명이 없으면 사칭이라고 밝힌다.
도메인의 공식 인증 연쇄(pilimi.org에서 annas-archive.org,
.li, .gl, 그리고 .pk와 .gd)도 적었고,
2026년 12월 16일 소스 코드 전체의 git 트리를 내려받을 주소를 남겼다.
코드나 데이터를 호스팅하더라도 Anna's Archive라는 이름은 쓰지 말라고 한다.
마지막으로 지난 몇 년의 지원에 감사한다는 말로 끝난다.

## 분석

### 공지가 말하는 것과 말하지 않는 것

공지는 어떤 기관이 어떤 조치를 했는지, 서버가 어디에 있었는지를 밝히지 않는다.
“단속 조치로 보인다”라는 표현은 팀 자신도 확정하지 못한다는 뜻이다.
HN에서 mmooss는 흩어진 관할권에 서버를 둔다던 전략이 왜 깨졌는지가
다른 운영자에게 중요한 정보인데 공지에는 없다고 짚었다.[^mmooss]
e02f0a952d1c33은 최근 2년 동안 Tor 안에 격리된 익명 인프라의
백엔드 서버가 압수된 사례를 여섯 건 가까이 보았다고
하며, 국가 수준의 상대를 가정하지 않은 위협 모델의 한계로 읽었다.[^e02f]

### 데이터가 사라지는지는 별개의 문제

서비스 중단과 데이터 소멸은 다르다.
공지는 데이터 대부분이 백업되어 있다고 하고, maxloh는 파트너에게 배포된 사본이
세계 곳곳에 있으니 목록을 복구하기가 어렵지 않을 것이라고 물었다.[^maxloh]
yewenjie의 같은 질문에는 f3408fh가 고위험 결제 대행사를 구해야 하고
자신은 Amazon 기프트 카드로 후원했다는 답을 달았다.[^f3408fh]
복구의 병목은 파일이 아니라 후원금을 받고 서버를 돌리는 운영 체계라는 설명이다.

### 규모와 보존 비용

Lobste.rs의 abrambleninja는 위키백과를 인용해 2026년 12월 8일 기준 책
72,049,838권과 논문 239,545,477편, 토렌트 총량 약 1.1PB라고 적었다.[^abramble]
HN의 7a4d15b7은 이 용량을 클라우드에 보관하면 월 4천 달러 정도라고
계산했고, asveikau는 변호사 비용도 넣어야 한다고 답했다.[^7a4d]
femto는 LTO-10 테이프 37개(약 7.4kg)면 되므로 스니커넷(sneakernet)으로 옮기는
“상자 속 Anna's Archive”가 1만 달러 안팎에 가능하다고 어림했다.[^femto]

## 비평

### 원인과 상대가 공개되지 않는다

공지는 단속 조치라는 추측만 말한다.
무엇이 일어났는지 모르는 상태에서 “끝”이라는
표현은 복구 가능성에 대한 팀의 판단일 뿐 사실로 확인된 것이 아니다.
HN에서 jddj는 Spotify 카탈로그 공개 이후 반응이 책보다 훨씬 무거웠고
그것이 없었다면 계속 운영했을 것이라고 보았지만, 이는 추정이다.[^jddj]

### 법의 정당성과 접근권이 부딪친다

TZubiri는 법원의 판단에 동의하지 않더라도 사설 단체가 법을 어기는 것은
절차적으로 받아들이기 어렵다며 중단을 환영한다고 썼다.[^tzubiri]
반대편에서 balkotdude는 GDP가 낮은 나라에서 자라 LibGen과 Anna's Archive 덕분에
학문과 경력을 쌓았다고 말했고,[^balkot] DavidPiper는 공식 제도가 일반인을
소외시킬 때 비공식 체계가 생겨난다는 Graeber의 논의를 떠올렸다.[^davidpiper]
otterley는 이 포럼의 많은 사람이 소프트웨어를 법적으로 보호할 수 있어 소득을
얻는다며 “저작권 우선은 끝나야 한다”는 주장에 반박했다.[^otterley]
이 대립은 공지가 다루지 않는 쟁점이며, 문서가 판단하지 않는다.

### 분산 보존은 분산된 시딩이 있어야 성립한다

robtherobber는 토렌트의 분류가 거칠어 자신이 관심 있는 책만 골라
시딩(seeding)하기가 번거로워 참여하지 못했다고 썼다.[^robtherobber]
ethersteeds는 이것이 오래된 토렌트가 살아남는 방식이라고 보았다.[^ethersteeds]
백업이 있다는 공지의 문장은 백업을 쥔 사람이
많지 않다는 가능성과 함께 읽어야 한다.

## 인사이트

### 이름과 서명을 분리한다

공지는 PGP 서명과 도메인 연쇄로 진짜 공지를 가려내라고 한다.
같은 이름을 쓰는 사칭이 가장 먼저 나타나는
상황에서 신원을 서명에 묶어 두는 방식이다.
서비스가 사라질 때 신뢰가 도메인이 아니라 키에
남는다는 점은 다른 커뮤니티 운영자도 따라 할 수 있다.

### 보존의 단위는 데이터와 조직이다

사본이 있어도 목록 갱신, 검색, 결제, 서버 운영이 없으면
이용자에게는 서비스가 없는 것과 같다.
보존을 목표로 하는 프로젝트는 데이터의 복제본 수와 함께 운영을 다시 세울 수 있는
최소한의 문서와 코드가 어디에 있는지를 따로 관리해야 한다.
팀이 마지막 git 트리를 남긴 것은 이 필요를 알고 있다는 신호다.

### 접근 수요는 공급이 끊겨도 남는다

LoganDark는 가까운 친구에게 거의 유일한 생명줄이었다고 썼고,[^logandark]
george_max는 Z-Library와 LibGen이 대부분을 제공했다고 안내했다.[^george]
공급자가 사라져도 대체 경로가 생긴다는
관측은 법적 대응이 접근 수요를 없애지 못한다는 증거로 읽힌다.

---

[^mmooss]: <https://news.ycombinator.com/item?id=50925939>

[^e02f]: <https://news.ycombinator.com/item?id=50926069>

[^maxloh]: <https://news.ycombinator.com/item?id=50924585>

[^f3408fh]: <https://news.ycombinator.com/item?id=50925481>

[^abramble]: <https://lobste.rs/s/mpr6jg/end_anna_s_archive#c_oma1rb>

[^7a4d]: <https://news.ycombinator.com/item?id=50925076>

[^femto]: <https://news.ycombinator.com/item?id=50927619>

[^jddj]: <https://news.ycombinator.com/item?id=50924530>

[^tzubiri]: <https://news.ycombinator.com/item?id=50927476>

[^balkot]: <https://news.ycombinator.com/item?id=50925927>

[^davidpiper]: <https://news.ycombinator.com/item?id=50927239>

[^otterley]: <https://news.ycombinator.com/item?id=50926495>

[^robtherobber]: <https://news.ycombinator.com/item?id=50924751>

[^ethersteeds]: <https://news.ycombinator.com/item?id=50925402>

[^logandark]: <https://news.ycombinator.com/item?id=50925307>

[^george]: <https://news.ycombinator.com/item?id=50925357>
