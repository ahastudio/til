# Filippo Valsorda의 NSA 권고 해석

원문: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/)

HN 토론: <https://news.ycombinator.com/item?id=50734452> (978점, 282개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post> (140점, 76개 댓글)

GN 토론: <https://news.hada.io/topic?id=38264>

## 요약

암호 엔지니어 Filippo Valsorda가 2026년 12월 2일에 쓴 글이다.
NSA가 같은 날 낸 즉시 PQC 전환 권고의 함의를 해독하려는 글이며,
서두에서 서둘러 쓴 글이라고 밝힌다.
독자는 주로 다른 암호 엔지니어와 보안 실무자이고,
나머지 독자에게는 업데이트할 수 있는 상태를 유지하라고 말한다.
NSA 보도자료는
[NSA PQC 즉시 전환 권고](nsa-pqc-immediate-transition.md)에서 다룬다.

Valsorda의 요약은 세 줄이다.
256비트 타원곡선(P-256과 Curve25519, X25519,
Ed25519)은 깨졌거나 생각보다 크게 약해졌을 가능성이 높다.
RSA와 P-384는 임시 해법으로는 괜찮을 수 있지만
공격은 계속 좋아지고 양자 컴퓨터도 오고 있으므로 일시적 대안일 뿐이다.
ML-DSA와 ML-KEM은 문제가 없어 보이며 계획보다 훨씬 빨리 옮겨야 한다.

글은 NSA 보도자료, ONCD와 NSA와 CISA의 공동 성명, NSA 권고문을 인용하며 읽는다.
최상위 메시지는 지금 PQC로 옮기라는 것이고,
PQC는 ML-DSA와 ML-KEM을 뜻한다고 Valsorda는 본다.
CNSA 2.0이 요구하는 가장 큰 매개변수 ML-DSA-87과 ML-KEM-1024는 모든 항목이
256비트 보안 수준을 겨냥하기 때문이라고 설명한다.
권고가 CNSA 2.0을 각주로 돌린 점을 근거로,
ML-DSA와 ML-KEM에 대한 새 우려는 없다고 읽는다.
전날 나온 격자 암호 결과는 순수 이론이어서
과도한 관심을 받았다는 것이 그의 판단이다.

핵심 독해는 권고문의 목록 항목에서 나온다.
권고문은 CNSA 2.0이나 1.0이 승인하지 않은 알고리즘의 예로 DSA,
ECDH와 ECDSA용 P-384와 P-521 이외의 타원곡선,
EdDSA, 폐기 대상 Diffie-Hellman 군, 페어링 기반 암호를 든다.
Valsorda는 이를 P-256을 배제에 의해,
Ed25519를 EdDSA로서 지목하는 것으로 읽고, RSA는 지목되지 않았다고 본다.
페어링 기반 암호는 대부분 소수 위수가 약 256비트인 곡선 위에서 쓰이므로 256비트
ECC 상실의 또 다른 단서라고 덧붙이며, BLS12-381의 군 위수는 255비트라고 짚는다.

그는 하이브리드 키 교환에 대한 NSA 입장도 읽는다.
NSA가 RFC 10024의 X25519MLKEM768 사용을 명시적으로
허용한 것은 이전 권고와 반대되는 일이며,
과거 반하이브리드 입장이 단순함을 위한 편의였음을 뒷받침한다고 본다.
인증서 루트 항목에서는 RSA 3K 또는 P-384를 기반 크기로 확인하라는
권고를 PKI를 ML-DSA로 올리기 어려운 곳을 위한 임시 해법으로 해석한다.

마지막으로 그가 이미 논의 중인 대응 네 가지를 적는다.
256비트 ECC 키 교환을 ML-KEM 하이브리드로 옮겨 바로 버리는 것,
인증에서 ML-DSA 또는 RSA 3072과 P-384를 요구할 준비를 하는 것,
ML-DSA와 ML-KEM 전면 전환을 다른 암호 작업보다 앞세우는 것,
공격이 향후 몇 주나 몇 달 안에 현실화하는 경우의 비상 계획을 세우는 것이다.
요약 처방은 TLS를 X25519MLKEM768로, 사설 PKI를 ML-DSA로(어려우면 RSA
3072나 P-384로), WebPKI 인증서 교체와 TLS와 ACME 스택 갱신을 준비하고,
OpenSSH 10.6으로 올려 ssh-mldsa44-ed25519 키로 바꾸는 것이다.

## 분석

### 문서의 공백을 읽는 방법

이 글의 방법은 NSA가 쓴 것보다 쓰지 않은 것을 읽는 것이다.
보도자료는 어느 알고리즘이 위협받는지 말하지 않으므로,
읽는 쪽은 인벤토리 항목의 포함과 제외에서 추론할 수밖에 없다.
Valsorda는 이 점을 드러내 놓고, 영향이 어렵게 해석된다고 첫머리에서 말한다.
그래서 글의 강한 결론인 256비트 ECC 상실은 NSA의 진술이 아니라 독해이며,
NSA의 진술은 보도자료와 권고문에 있다.[^nsa-press-release]

### 고전 공격이라는 가설의 근거

그는 발견을 공개한 쪽이 AI 기업이라는 점에서 이것이 고전 공격이라고 읽는다.
양자 알고리즘이 암호 시스템에 중대한 위협이 되려면 실용적인 양자 컴퓨터의
큰 진전이 있어야 하는데 그런 말은 어디에도 없다는 논리다.
HN에서 양자 컴퓨팅 경력자라고 밝힌 quaz4r는 공개되지 않은 결과가
ECC나 이산로그 공격에 필요한 자원을 줄였을 가능성을 추측했다.[^quaz4r]
같은 글타래에서 dzdt는 양자 논문 공개가 가림막이었고
비양자 공격의 소문이 사실일 수 있다고 적었다.[^dzdt]
두 추측은 같은 빈칸을 다르게 채운 것이며, 어느 쪽도 공개된 증거가 없다.

### 임시 해법의 순서

권고는 ML-DSA가 불가능한 곳을 위해 P-384와 RSA를 늘어놓는다.
Valsorda는 가능하면 ML-DSA로, 안 되면 RSA 3072 또는 P-384로,
그것도 안 되면 RSA 2048로 내려가라고 순서를 매긴다.
이 순서가 말하는 것은 우선순위의 방향이다.
모든 선택지가 ML-DSA보다 못하다는 판단 위에서 그보다 덜 나쁜 순으로 줄 세운다.

## 비평

### 목록의 부재에 대한 다른 설명

256비트 ECC 상실이라는 결론은 권고문의
목록에 어떤 항목이 없다는 사실에서 나온다.
Lobste.rs의 harrigan은 NSA의 CNSA 계열이 2015년 무렵부터 NSS에
P-384를 요구해 왔다고 지적했다.[^harrigan]
neilmadden은 CNSA가 늘 256비트 EC보다 P-384와 P-521을 선호했고
이번 목록은 CNSA가 승인하지 않은 알고리즘을 나열한 것일 뿐이라며,
RSA 3072는 승인됐고 256비트 EC는 아니었다는 점에서 AI가 P-256과
X25519를 깼다는 비약을 책임감 없는 일이라고 비판했다.[^neilmadden]
같은 목록이 평소의 CNSA 기준만으로도
설명된다면 목록 자체가 새 정보를 주는지가 불분명해진다.

표현의 문제도 있다.
marcosdumay는 문서에 25519가 언급되지 않은 것을 명시적으로 지목했다고
바꿔 부르는 것이 못마땅하다고 적었다.[^marcosdumay]
HN의 mikece는 이 독해에 대한 독립 증거가 있느냐고
물었고,[^mikece] free_bip은 실제 증거가 없고
격자 암호에 대한 양자 공격 때처럼 공포를 부추기는 것이라고 답했다.[^free_bip]
Valsorda의 글은 이런 반론을 직접 다루지 않는다.

### RSA의 종료 시점

글은 NSA가 RSA를 지목하지 않았다고 쓴다.
HN의 adrian_b는 이를 바로잡았다.
그가 권고 내용으로 적은 바에 따르면 RSA는 최소 3072비트에 한해 임시로 허용되고,
2027년부터 신규 NSS 제품은 양자 내성이 없는
요소에 기대는 고정된 신뢰 기반을 가져서는 안 되며,
2030년 말까지 모든 기기가 양자 내성 알고리즘을 완전히 지원해야 한다.[^adrian_b]
이는 인벤토리 목록의 부재와 별개로 RSA에도 종료 시점이 걸려 있다는 뜻이다.
RSA가 덜 급한 것은 사실로 보이지만, 면제된 것은 아니다.

### 하이브리드 허용의 해석

Valsorda는 NSA의 하이브리드 허용을 이전 입장과
어긋나는 정책 변화로 보고 이를 호의적으로 평가한다.
Lobste.rs에서 owen은 NSA가 TLS 1.3용 CNSA 2 구성으로 ML-KEM-1024만을 두고
하이브리드와 X25519를 적극 만류해 왔다고
설명하면서, 이를 이례적인 반전으로 읽었다.[^owen]
반면 neilmadden은 X25519가 깨졌다고 믿는다면 하이브리드 허용은 이상한 수라고
반박하고 NSA가 하이브리드 논쟁에서 졌음을
인정한 것으로 설명할 수 있다고 했다.[^neilmadden-2]
같은 사실이 서로 반대 방향의 증거로 읽히는 점은,
이 사실 하나로는 결론을 내리기 어렵다는 것을 보여 준다.

## 인사이트

### 틀려도 손해가 적은 처방

256비트 타원 곡선이 약해졌다는 독해에는 반론이 많고, 공개된 증거도 없다.
그런데 처방은 이 독해가 틀려도 대부분 유효하다.
X25519MLKEM768로 옮기는 일은 어차피 양자 컴퓨터에 대비해 해야 할 일이고,
하이브리드(hybrid)라서 기존 암호의 안전성도 그대로 남는다.

불확실한 경고를 받았을 때는 경고의
진위보다 행동의 비대칭을 먼저 따져 볼 수 있다.
맞았을 때 크게 이롭고 틀렸을 때 잃을 것이 적은 일은 바로 하고,
되돌리기 어려운 일은 증거를 기다린다.
키 교환은 앞쪽이고, 사설 PKI 전체를 새 서명으로 바꾸는 일은 뒤쪽에 가깝다.

### 키 교환과 인증의 다른 위험

두 전환은 늘 함께 언급되지만 위험이 나타나는 시점이 다르다.
키 교환이 약하면 오늘 가로챈 통신을 나중에 풀 수 있다.
서명이 약하면 약점이 실제로 쓰이는 순간부터 위조가 시작된다.
지금까지 키 교환을 먼저 바꾸라고 한 이유가 여기에 있다.

공격이 몇 주나 몇 달 안에 현실이 될 수 있다는 가정에서는 이 순서가 흔들린다.
인증을 바꾸는 데 더 오래 걸리기 때문이다.
SSH 키 하나를 바꾸려 해도 Sourcehut과 GitHub 같은 상대편이
지원해야 하고,[^dutchie] 배포판의 도구도 따라와야 한다.[^gasche]
내 쪽에서 끝낼 수 있는 일과 상대를 기다려야 하는 일을 나누어 적으면,
지금 시작해야 할 것은 오히려 뒤쪽임을 알 수 있다.

### 운영자가 오늘 할 수 있는 일

HN의 ramblurr는 일반 운영 엔지니어가
당장 할 수 있는 일이 적다고 했다.[^ramblurr]
새 인증서를 발급할 곳이 없다면 맞는 말이다.
그렇다고 준비할 것이 없는 것은 아니다.

어디에서 256비트 타원 곡선 키를 쓰는지 찾는 일은 누구의 지원도 필요하지 않다.
TLS 인증서, SSH 키, JWT 서명, 코드 서명,
기기에 심은 신뢰 루트를 각각 적고, 바꾸는 데 걸리는 시간을 옆에 쓴다.
업데이트할 수 없는 기기에 심은 키가 가장 위쪽에 와야 한다.
권고가 과장이었다고 밝혀지더라도 이 목록은 다음 사고 때 다시 쓰인다.

### 크기에서 생기는 새 병목

새 암호의 비용은 계산 속도보다 크기에서 나타난다.
busterarm은 요청마다 2~4KB가 늘어나는 것이
큰 규모에서는 의미 있는 부담이라고 했다.[^busterarm]
첫 패킷에 다 들어가던 인사말이 두 패킷으로 나뉘면,
이를 예상하지 못한 오래된 장비가 연결을 끊을 수도 있다.

전환 시험은 서버의 CPU 사용량만 재는 것으로 충분하지 않다.
느린 모바일 망, 회사 방화벽,
오래된 부하 분산 장비를 지나는 연결의 실패율을 함께 보아야 한다.
일부 사용자에게 먼저 켜고 연결 실패가 늘어나는지 비교하는 방식이 안전하다.

### 전문가의 해석을 읽는 법

이 글은 서둘러 썼다고 밝힌 전문가의 해석이다.
같은 권고문을 두고 neilmadden은 정반대의 결론을 냈다.[^neilmadden]
두 사람 모두 전문성이 있으므로 누구를 믿을지로는 답이 나오지 않는다.

도움이 되는 것은 문장을 세 종류로 나누는 일이다.
[NSA 권고](nsa-pqc-immediate-transition.md)가 직접 말한 것,
목록에 없어서 짐작한 것, 그 짐작 위에 세운 처방이다.
Valsorda의 글은 인용과 해석을 나란히 두어 이 구분이 비교적 쉽다.
조직 안에서 보고할 때도 세 종류를 섞지 않으면,
나중에 새로운 사실이 나왔을 때 어느 부분을 고쳐야 하는지 바로 알 수 있다.

---

[^nsa-press-release]: National Security Agency, [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), 2026-12-02

[^quaz4r]: <https://news.ycombinator.com/item?id=50735861>

[^dzdt]: <https://news.ycombinator.com/item?id=50740030>

[^harrigan]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_aglbxr>

[^neilmadden]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_lf1pti>

[^marcosdumay]: <https://news.ycombinator.com/item?id=50735914>

[^mikece]: <https://news.ycombinator.com/item?id=50734994>

[^free_bip]: <https://news.ycombinator.com/item?id=50735393>

[^adrian_b]: <https://news.ycombinator.com/item?id=50736605>

[^owen]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_zyxntu>

[^neilmadden-2]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_ost3bl>

[^dutchie]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_97cvnn>

[^gasche]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_eh8e4w>

[^ramblurr]: <https://news.ycombinator.com/item?id=50736032>

[^busterarm]: <https://news.ycombinator.com/item?id=50735519>
