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

### 부재에서 이끌어낸 결론은 다른 설명을 배제하지 못한다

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

### RSA는 지목되지 않았다는 독해

글은 NSA가 RSA를 지목하지 않았다고 쓴다.
HN의 adrian_b는 이를 바로잡았다.
그가 권고 내용으로 적은 바에 따르면 RSA는 최소 3072비트에 한해 임시로 허용되고,
2027년부터 신규 NSS 제품은 양자 내성이 없는
요소에 기대는 고정된 신뢰 기반을 가져서는 안 되며,
2030년 말까지 모든 기기가 양자 내성 알고리즘을 완전히 지원해야 한다.[^adrian_b]
이는 인벤토리 목록의 부재와 별개로 RSA에도 종료 시점이 걸려 있다는 뜻이다.
RSA가 덜 급한 것은 사실로 보이지만, 면제된 것은 아니다.

### 하이브리드 허용을 어떻게 읽을 것인가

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

### 키 교환보다 인증이 느리게 움직인다

Valsorda의 처방은 키 교환과 인증의 속도 차를 전제한다.
키 교환은 X25519MLKEM768 설정 하나로 옮길 수 있지만,
인증은 취약한 신뢰 기점이 하나도 남지 않아야 안전해진다고 그는 쓴다.
실무 쪽 증언이 이 차이를 보여 준다.
Lobste.rs의 dutchie는 Sourcehut과 GitHub가 ssh-mldsa44-ed25519를
지원하지 않아 ssh-ed25519 키를 완전히 교체하기 어렵다고 적었고,[^dutchie]
gasche는 자기 Fedora 44의 ssh-keygen이 권장 모드를 지원하지 않는다며
오픈 소스 생태계가 권장 방식의 가용성에서 뒤처져 있다고 짚었다.[^gasche]
HN의 ramblurr는 일반 운영 엔지니어가 지금 할 수 있는 일이 적다고
호소했고, 같은 글타래에서 bwindels는 Let's Encrypt가
PQ 인증 자금을 받았다는 소식을 알렸다.[^ramblurr][^bwindels]
이 격차는 키 교환 전환이 끝난 뒤에도
인증 전환이 오래 남는다는 예측으로 이어진다.

### 크기 비용이 채택 속도를 정한다

처방이 가장 쉽다는 키 교환도 비용이 없지는 않다.
busterarm은 요청 헤더에 2에서 4KB가 더해져 대규모 환경에서 의미 있는
문제가 되며, 최근에야 X25519를 쓰기 시작한 곳들은
느리게 채택할 것이라고 적었다.[^busterarm]
권고의 즉시라는 말과 대규모 운영자가
실제로 받는 비용 사이의 간격이 일정을 정한다.
이 간격은 보안 논의에서 자주 빠지는 변수이며,
성능 예산이 빠듯한 곳일수록 전환이 늦고 그만큼 오래 노출된다.

### 비공개 정보 아래의 비상 계획

글의 마지막 처방은 공격이 몇 주 안에 현실화하는 경우의 비상 계획이다.
어떤 알고리즘이 깨졌는지 모르는 상태에서 비상 계획을
세우려면 한 알고리즘에 대한 믿음에 기대지 않는 구조가 필요하다.
이 점에서 이번 권고는 개별 알고리즘의 안전성에
대한 판단보다 교체할 수 있는 구조를 요구하는 쪽에 가깝다.
HN의 adastra22가 SSH 키 교환으로 mlkem1024nistp384-sha384를 권하면서
25519 단독은 더는 좋은 생각이 아닐 수 있다고 한 것처럼,[^adastra22]
실무자들은 하나의 알고리즘을 고르기보다 조합을 고르는 방향으로 움직이고 있다.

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

[^bwindels]: <https://news.ycombinator.com/item?id=50736432>

[^busterarm]: <https://news.ycombinator.com/item?id=50735519>

[^adastra22]: <https://news.ycombinator.com/item?id=50736025>
