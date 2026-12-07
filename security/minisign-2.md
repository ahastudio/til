# Minisign 2

원문: [Minisign 2 is here](https://00f.net/2026/12/04/minisign2/)

HN 토론: <https://news.ycombinator.com/item?id=50781605> (206점, 22개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/iczq80/minisign_2_is_here> (69점, 9개 댓글)

## 요약

Frank Denis가 2026년 12월 4일에 올린 글이다.
파일 서명 도구 Minisign의 두 번째 주요 버전을
SLH-DSA 서명 지원과 함께 냈다는 소식이다.
Minisign은 2015년에 dnscrypt-proxy의
서명을 위해 PGP의 복잡함을 피하려고 시작했다.
명세가 작고 명령줄이 단순하며 공개 키가 짧아서 복사해 붙이기 쉽고,
고를 알고리즘이나 매개변수가 없고 현대적인 암호를 무조건 쓴다.
OpenBSD의 signify를 다시 만든 것으로 출발했지만
서명에 사람이 읽을 수 있는 자료를 붙이는 trusted comment가 더해졌다.
이것은 서명이 유효한 옛 버전으로 되돌리는 다운그레이드 공격을 막는 장치다.

Ed25519는 지금까지 올바르게 구현하면 실용적인 공격의 증명이 없다.
글쓴이는 양자 컴퓨터가 타원곡선 암호를 깰 가능성이 있고
Ed25519의 드롭인 대체가 없다는 점을 문제로 든다.
후보였던 FAEST는 키와 서명이 작고 잘 알려진 대칭 원시
함수에만 기대어 거의 완벽하지만 NIST가 표준화하지 않았고
막판에 조정이 생기면 사용자 정의 서명 방식이 될 수 있어서 택하지 않았다.
계획은 기다리는 것이었으나 NSA의 최근 발표가 모든 것을 바꿔 회사들이
하룻밤 사이에 PQC를 배포하려 했고, 그래서 지금 나오게 됐다고 글은 쓴다.

Minisign 2의 서명은 보수적인 해시 기반 방식 SLH-DSA(옛 이름 SPHINCS+)다.
128비트 보안 수준에서 공개 키가 32바이트로 Ed25519와 같고
구현이 단순하고 작다는 것이 선택 이유다.
느리고 해시 함수가 SHA2와 SHAKE로 한정된다는 한계는
소프트웨어 갱신 용도에서 무시할 만하다고 본다.
키와 서명의 형식은 같고 `minisign2`라는 이름만 다르며, 구현이 둘을 모두 지원하면
`minisign2.key`, `minisign2.pub`, `.minisig2`를 쓰라고 권한다.
Minizign, 원래의 Minisign, go-minisign에서 오늘부터 쓸 수 있다.

## 분석

### 선택의 기준은 안정성

글에서 알고리즘 선택의 기준은 성능이 아니라 형식이 오래 가느냐다.
Minisign 2에는 안정적이고 오래가는 형식이 필요하다고 글쓴이는 말한다.
표준화가 최신 기술보다 늦지만 명세가 바뀔 가능성이 낮다는 점이 표준의 장점이다.
그는 FAEST가 NIST가 조정을 받지 않게 되는
2027년 8월 이후에는 내부 시스템에서 권할 만하다고 덧붙인다.
이 기준에서 SLH-DSA는 완벽하지는 않지만 변할 가능성이 가장 낮은 후보다.

### 공개 키 크기와 서명 크기의 교환

Minisign의 매력은 짧은 공개 키였고 SLH-DSA는 그것을 지켜 준다.
HN에서 aadieng100은 공개 키를 README나 Dockerfile에 그대로 넣을 수 있다는 점이
Minisign이 PGP보다 사랑받은 이유의 절반이라고 적었다.[^aadieng100]
comex는 서명 크기가 300바이트에서 10킬로바이트로 늘어난다고
짚고, 이미 큰 서명을 감수한다면 .pub에 공개 키의 해시만 두고 실제 공개 키를
각 서명에 넣는 방식으로 ML-DSA도 쓸 수 있었을 것이라고 했다.[^comex]
다만 그는 SLH-DSA가 더 안전한 선택이라는 데에는 동의한다고 덧붙였다.[^comex]

## 비평

### 서명이 커지는 대가

글은 SLH-DSA가 빠르지 않다는 점을 인정하면서도
소프트웨어 갱신 용도에서는 추가 비용이 무시할 만하다고 쓴다.
서명 크기의 증가는 글에 수치로 나오지 않는다.
comex의 어림이 맞는다면 서명 크기는 30배 이상 늘고,
작은 파일을 자주 서명하는 쓰임에서는 서명이 본체보다 커질 수 있다.
글이 비용을 무시할 만하다고 한 근거는 서명하는 빈도와 파일 크기에 대한 가정이다.

### 하드웨어 키와의 거리

filleokus는 HN에서 SLH-DSA의 단점이 앞으로의 하드웨어 지원이 부족할 수 있는
점이고 Yubikey 같은 곳에 키를 묶는 안심을 잃을 수 있다고 적었다.[^filleokus]
Ed25519는 하드웨어 키에서 흔히 지원되지만
SLH-DSA는 TPM에 적합하지 않을 수 있다는 의견이다.
글은 소프트웨어 서명 키를 전제로 쓰였고
하드웨어에 키를 묶는 경우를 다루지 않는다.

### 참조된 구현 링크

Lobste.rs에서 mairo는 글이 가리키는 GitHub 저장소 jedisct1/slh-dsa가 404라고
알리고, 올바른 주소는 jedisct1/zig-slh-dsa일 것이라고 적었다.[^mairo-link]
새 방식의 구현을 찾아가려는 독자에게 글의
링크가 가장 먼저 닿는 길이어서 이 오류는 실무적으로 작지 않다.

## 인사이트

### 복잡성을 줄이는 쪽으로의 PQC 선택

alphazard는 HN에서 SPHINCS+ 선택이 훌륭하고
지금은 격자나 복잡한 암호로 장난칠 가치가 없다고 적었다.[^alphazard]
알고리즘이 단순할수록 이해하고 비판하는 사람이 늘고
복잡함에 속을 확률이 줄어든다는 논리다.
tptacek는 격자를 암호학자들이 1990년대부터 두들겨 왔다고 반박했다.[^tptacek]
두 입장의 차이는 단순함을 보안의 근거로 삼느냐 검증된 시간을 근거로 삼느냐이며,
Minisign 2는 해시 기반이라는 점에서 둘을 다 갖춘 후보를 고른 것이다.

### 단일 문화와 표준화

mairo는 Lobste.rs에서 SLH-DSA 선택을 반기면서
지금의 소동이 사람들을 암호의 단일 문화로 밀까 걱정한다고 적었다.[^mairo]
ag는 NIST 표준화의 목적이 바로 단일 문화에 가까운 소수의 선택지를 만드는 것이고
어디서나 지원되는 것이 이점이라고 되물었다.[^ag]
mairo는 TLS가 수학적으로 다른 키 합의 방식 여럿을 모두 지원해 왔고
단일 문화의 결과는 대체로 나쁘다고 답했다.[^mairo2]
Minisign 2는 Ed25519와 SLH-DSA가 한 형식을 공유해서 두 방식을
함께 지원하게 하므로 이 논쟁에서 서명 방식의 다양성 쪽으로 기운 설계다.

### 더 작은 서명을 찾는 방향

m_eiman은 Lobste.rs에서 공개 키와 서명이 수천 바이트가
아니라 수십에서 수백 바이트인 PQ 서명이 있는지 물었다.[^m_eiman]
ckafi는 SQIsign의 서명이 200~406바이트이고
NIST 라운드 3에 올라 있다고 답했다.[^ckafi]
글쓴이가 SQISign 계열을 학술적이어서 아직 택할 수 없다고 본 것과 맞닿는다.
dzwdz는 해시 기반 서명이 몇 가지 해시 함수의 가정에만 기대어 증명 가능하게
안전하고 느리고 크다는 단점이 여러 쓰임에서 받아들일 만하다고 적었다.[^dzwdz]
서명 크기를 줄이는 길은 아직 연구 단계이고
Minisign 2는 크기를 감수하고 보수적인 길을 택했다.

### 서명 방식 하나가 아니라 합의의 문제

raphinou는 HN에서 다중 서명 릴리스 서명 도구를 만들다가 공개 키 크기,
서명 크기, 생성 시간, 검증 시간 사이에서 타협해야 한다는 점을 적었다.[^raphinou]
yababa_y는 SLH-DSA를 임계 서명으로 만드는 기술을 다듬고
있다고 알렸다.[^yababa_y]
Minisign 2의 형식이 Minisign 1과 같고
이름만 바뀐다는 점은 도구 간 호환을 좌우하는 실무적 결정이다.
구현이 둘을 모두 지원하면 파일 이름으로 키를 구별하게 해서
기존 사용자가 새 방식으로 천천히 옮겨 가도록 한다.

---

[^aadieng100]: <https://news.ycombinator.com/item?id=50781659>

[^comex]: <https://news.ycombinator.com/item?id=50782182>

[^filleokus]: <https://news.ycombinator.com/item?id=50783477>

[^alphazard]: <https://news.ycombinator.com/item?id=50784424>

[^tptacek]: <https://news.ycombinator.com/item?id=50784850>

[^raphinou]: <https://news.ycombinator.com/item?id=50784243>

[^yababa_y]: <https://news.ycombinator.com/item?id=50790214>

[^mairo-link]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_tagwk0>

[^mairo]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_tagwk0>

[^ag]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_kfwpie>

[^mairo2]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_5vbg1k>

[^m_eiman]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_ea2hmn>

[^ckafi]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_1m68lq>

[^dzwdz]: <https://lobste.rs/s/iczq80/minisign_2_is_here#c_wa2vjh>
