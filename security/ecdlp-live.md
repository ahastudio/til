# ecdlp.live: 타원곡선 풀이 속도 리더보드

<https://ecdlp.live/>

<https://github.com/grittygrease/ecdlp.live>

HN 토론: <https://news.ycombinator.com/item?id=50785772> (235점, 69개 댓글)

## 소개

ecdlp.live는 타원곡선의 이산로그 문제(ECDLP)를
얼마나 빨리 풀 수 있는지를 매일 겨루고 기록하는 사이트다.
사이트는 스스로를 하루 단위 speedrun이자 살아 있는 canary라고 소개한다.
36비트짜리 브라우저용 풀이부터 TLS, Bitcoin, Ethereum,
BLS12-381이 쓰는 곡선까지 얼마나 빨리 깨지는지를 추적한다는 것이다.
cryptography.consulting이 만들었고 Rust로 쓴 오픈소스 CLI가 있다.
저장소는 2026년 12월 5일에 만들어졌고 라이선스 파일은 등록되어 있지 않다.

곡선은 소수체 곡선 12개와 pairing-friendly 곡선 6개로 모두 18개다.
소수체 쪽은 ECDLP-36, 52, 64, 80, 96, secp112r1, P-160, P-192,
Ed25519, secp256k1, P-256, P-384이고, 표에 적힌 Pollard's rho의
작업량이 2의 18제곱에서 2의 192제곱까지 올라간다.
pairing-friendly 쪽은 SS-36, SS-52, SS-128, BN-128, BN254,
BLS12-381이며 마지막 둘은 production canary로 분류된다.
Ed25519, secp256k1, P-256, P-384도 production canary다.

## 동작 방식

저장소 문서에 따르면 매일 UTC 자정에
drand quicknet의 한 라운드가 그날의 문제를 정한다.
도전용 공개 키는 이 난수에서 RFC 9380의 hash-to-curve로
만들어지므로 사전에 미리 계산해 둘 수 없다.
참가자는 비밀 값 d를 공개하지 않고 `ecdlp.live|v1|<curve_id>|<round>|<handle>`
메시지에 대한 유효한 서명을 제출해 d를 안다는 것을 증명한다.
handle은 서명 안에 묶이므로 중간에서 가로채 먼저 제출하는 공격을 막는다.

풀이 도구는 세 가지다.
브라우저에서는 Rust로 만든 WebAssembly 모듈이 ECDLP-36을 Pollard's rho로,
SS-36을 Tate pairing 기반 MOV 이전으로 푼다.
ECDLP-52와 그 위의 곡선은 다중 스레드 네이티브 CLI인 `ecdlp-solver`로 푼다.
서버는 Cloudflare Worker와 D1 데이터베이스로 구성되고,
drand 라운드의 서명은 브라우저와 서버와 CLI가 각자 독립적으로 검증한다.

## 비평

### 경쟁 결과를 production 곡선으로 옮기는 방법

이 사이트가 canary로 쓰이려면 작은 곡선의 기록이 큰 곡선의
안전에 대해 무엇을 말해 주는지가 분명해야 한다.
표의 작업량은 일반적인 Pollard's rho의 비용이어서 비트 수의 절반이 지수가 되고,
ECDLP-96은 2의 48제곱, P-256은 2의 128제곱이다.
그 사이에는 2의 80제곱, 대략 1.2×10의 24제곱 배의 간격이 있다.
HN에서 tptacek는 이 사이트를 만든 이가 Nick Sullivan이라고
짚으면서, P-256을 대상으로 한 시연은 보안 강도
80비트에서도 여덟 자리 금액이 들기 때문에 어렵고 장난감 곡선으로
노력과 비용의 기울기를 보여 주는 쪽이 현실적이라고 적었다.[^tptacek]
따라서 이 사이트가 잡아낼 수 있는 것은 장난감 곡선 순위의 갑작스러운 도약이고,
특정 곡선의 구조를 겨냥한 공격의 성공 여부를 직접 알려 주지는 않는다.

### 기록 시간이 의미하는 것

리더보드는 시간을 기록하지만 그 시간에 쓰인 자원은 참가자마다 다르다.
HN에서 NooneAtAll5는 브라우저 WASM 풀이의 예상 시간이 1초인데 최고 기록이 1시간
21분인 것이 이상하다고 적었고,[^NooneAtAll5] qbane은 문제가 공개된 시점부터
타이머가 가므로 참가자가 문제를 본 때부터 재는 것이 아니라고 답했다.[^qbane]
zzq1015는 ECDLP-52를 다섯 번 풀어 보니 가장 긴 시도가 6초 정도였는데
페이지는 1~2분이라고 적혀 있다고 의문을 제기했다.[^zzq1015]
기록 시간에는 대기, 하드웨어, 구현 차이가 섞이므로,
알고리즘의 발전을 보려면 시간 말고 실제 연산 횟수가 함께 기록되어야 한다.

### 열린 문자열 입력

handle은 15자 이내의 영문, 숫자, 밑줄이고
서명에 묶이며, 리더보드에 그대로 표시된다.
zzq1015는 HN에서 이 사이트가 15자 제한이 있는 proof-of-work 게시판 구실도 하고
있어서 이미 인종 비하 단어가 올라왔고,
누군가 ECDLP-96을 깼을 때 그 이름이 부적절하면 곤란하다고 지적했다.[^zzq1015-2]
서명에 묶이는 문자열은 한 번 기록되면 바꿀 수 없으므로
입력 단계에 필터가 있는지가 중요해진다.

## 인사이트

### 사다리 간격이 정하는 경고의 성격

곡선 크기가 36에서 192까지 늘어나도록 사다리를 만든 것은
경고를 하나의 시점이 아니라 기울기로 읽게 하는 설계다.
HN에서 qnleigh는 2.2엑사플롭스의 세계 최고 속도 슈퍼컴퓨터가 2의
85제곱 연산을 처리하는 데 약 9개월이 걸린다고 어림했다.[^qnleigh]
플롭스와 암호 연산은 단위가 다르지만 규모를 가늠하는 데는 쓸 수 있고,
같은 속도로 2의 128제곱이면 그것의 2의 43제곱 배가 필요해서,
곡선 하나가 직접 깨지는 일은 사다리 위쪽에서는 일어나지 않고
알고리즘의 변화가 사다리 전체를 같이 내리는 형태로만 나타난다.
그래서 한두 칸의 개선은 하드웨어의 몫으로,
여러 칸이 한꺼번에 내려가는 것은 알고리즘의 몫으로 읽을 수 있다.

### production 곡선의 여유가 같지 않다는 신호

사이트는 BN254를 작업량 약 2의 100제곱의
production pairing canary로 올려 두었다.
HN에서 NelsonMinar는 Ethereum Foundation이 이 곡선이
안전하지 않다는 경고를 낸 것이 흥미롭다고 적었다.[^NelsonMinar]
production이라는 이름이 붙은 곡선도 안전 여유는 서로 다르며,
사다리에서 production 곡선의 위치가 낮을수록 경고가 먼저 올 수 있다.
이 사이트의 표는 그 위치를 한눈에 비교할 수 있게 해 준다.

### 측정을 바꾸는 기록

시간만 기록하는 현재의 리더보드에 연산 횟수를 함께 기록하면,
하드웨어 개선과 알고리즘 개선을 가를 수 있다.
연산 횟수가 같은 상태에서 시간만 줄면 하드웨어의 몫이고,
같은 곡선의 연산 횟수가 줄면 알고리즘의 몫이다.
이 구분이 서면 리더보드는 단순한 대회에서 연구용 기준선이 된다.

---

[^tptacek]: <https://news.ycombinator.com/item?id=50786355>

[^NooneAtAll5]: <https://news.ycombinator.com/item?id=50787464>

[^qbane]: <https://news.ycombinator.com/item?id=50787738>

[^zzq1015]: <https://news.ycombinator.com/item?id=50790073>

[^zzq1015-2]: <https://news.ycombinator.com/item?id=50789960>

[^qnleigh]: <https://news.ycombinator.com/item?id=50788098>

[^NelsonMinar]: <https://news.ycombinator.com/item?id=50788697>
