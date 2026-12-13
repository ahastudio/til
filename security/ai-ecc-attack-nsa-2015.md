# AI의 타원곡선 공격 재발견 가설

원문: [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html)

HN 토론: <https://news.ycombinator.com/item?id=50762585> (572점, 376개 댓글)

GN 토론: <https://news.hada.io/topic?id=38380>

## 요약

2026년 12월 4일에 올라온 이 글은 NSA가
발표한 “일부 암호 시스템의 보안에 영향을 주는 최근 발견”이
타원곡선 암호(elliptic curve cryptography, ECC)에 관한 것이라고 본다.
글쓴이는 이 발견이 월요일에 알려진 모듈 격자 기반 post-quantum
cryptography(PQC)에 대한 “galactic quantum attack”과는 별개이며
RSA에는 영향이 없다고 적는다.
핵심 주장은 이것이 새 발견이 아니라 재발견이라는 추측이다.
NSA가 늦어도 2015년부터 256비트 곡선에 대한 비싸지만
실현 가능한 공격을 알고 있었고, LLM이 같은 결과를
재현할 수 있음이 드러나 비밀로 둘 이득보다 위험이 커졌다는 것이다.

근거로 글은 세 가지 과거 행동을 든다.
첫째는 2015년의 CNSA 1.0이다.
이전 목록인 Suite B에 있던 P-256이 사라지고
타원곡선은 P-384만 남았으며, RSA가 다시 들어왔다.
둘째는 같은 해 NSA가 아직 Suite B 타원곡선으로 옮기지 않은 공급업체에게
큰 비용을 들여 옮기지 말고 양자 내성 전환을 준비하라고 권고한 일이다.
셋째는 IETF의 PQC 프로토콜 표준화에서 NSA와 GCHQ가 ECC와
PQC를 함께 쓰는 하이브리드(hybrid) 방식에 강하게 반대했다는 점이다.

글은 이 세 행동이 양자 위협만으로는 설명되지 않고,
“타원곡선에 한정된 무언가”를 NSA가 걱정했다고 보면 설명된다고 말한다.
함의도 적는다.
Curve25519를 비롯한 256비트 곡선은 Chrome, Firefox, WireGuard, Signal,
WhatsApp 등에서 오랫동안 기본값이었으므로, 이 가설이 맞다면 Five Eyes는
가로챈 인터넷 트래픽에 대해 표적 복호화 능력을 가졌을 수 있다.
다만 글쓴이는 forward secrecy가 있는 ECDH에서는 세션마다 공격을
새로 해야 하므로 고가치 표적에만 쓸 수 있었을 것이라고 덧붙인다.

이 사건의 배경은 [NSA PQC 즉시 전환 권고](nsa-pqc-immediate-transition.md),
[Filippo Valsorda의 NSA 권고 해석](filippo-nsa-advisory.md),
[Chrome의 P-256 CA 차단 계획](chrome-p256-ca-distrust.md)에 따로 정리되어 있다.

## 분석

### CNSA 1.0 표가 가리키는 것

글의 가장 구체적인 근거는 CNSA 1.0의 비대칭 알고리즘 목록이다.
글은 이 목록을 다음 표로 보인다.

| 알고리즘                  | 최소 보안 수준(security level) |
| ------------------------- | ------------------------------ |
| Elliptic Curve DSA        | 192비트 (P-384)                |
| Elliptic Curve DH         | 192비트 (P-384)                |
| Modular exponentiation DH | 128비트 (3072비트 모듈러스)    |
| RSA                       | 128비트 (3072비트 모듈러스)    |

타원곡선에는 192비트가 요구되고 같은 이산로그 계열인 모듈러 지수 DH와
RSA에는 128비트가 허용된다는 점이 글쓴이가 주목하는 비대칭이다.
글쓴이는 이를 NSA가 타원곡선에 대해서만 안전 여유를 크게 잡았다는 신호로 읽는다.
각주에서 글쓴이는 256비트 곡선이 128비트 보안 수준(security level)을
갖는다는 표준적 계산이 n^(1/3) 공격이
존재하지 않는다는 가정 아래에서만 성립한다고 적는다.

이 가정에서 가설의 수학적 골격이 나온다.
군의 위수가 n인 곡선에 대한 일반적 최선 공격은
n^(1/2) 규모이므로 256비트 곡선은 약 `2^128`의 비용을 요구한다.
비용이 n^(1/3)으로 줄면 256비트 곡선은 약 `2^85`,
Curve25519의 부분군(위수 약 `2^252`)은 약 `2^84`가 된다.
글이 인용한 `2^84` 공격이 이 값이다.
같은 비용 식을 384비트 곡선에 적용하면 약 `2^128`이므로,
CNSA 1.0이 P-384를 남긴 것은 이런 종류의 공격이 있어도 견딘다는 판단과 맞는다.
이 마지막 계산은 글에 적힌 값이 아니라 글의 논리를 이어 가며 얻은 산술이다.

### 2015년 정책 발표와 Koblitz–Menezes 논문

글이 기대는 출처는 Alfred Menezes의 의견이다.
글쓴이는 2015년 논문 「A Riddle Wrapped in an Enigma」의 공저자인 Menezes가 같은
의심을 갖고 있다고 쓰고, n^(1/3) 공격과 `2^84` 추정도 이 논문에서 가져온다.
이 논문의 초록은 2015년 8월 NSA가 PQC의 필요성에 관한 주요 정책 성명을 냈으며,
성명의 표현과 시점에 이상한 점이 있어 NSA, 타원곡선 암호,
post-quantum cryptography를 둘러싼 많은 추측이 나왔다고 설명한다.[^riddle]
따라서 2015년의 의문 자체는 새로운 것이 아니고,
글의 새로움은 그 의문에 LLM이라는 현재의 동기를 붙인 데 있다.

이 배경은
[NIST 타원곡선 시드의 정체는 유닉스 타임스탬프였다](nist-curve-seeds.md)에서
다룬 곡선 시드 논쟁과 같은 계보에 있다.
그 글에서 Koblitz와 Menezes의 논문은 NSA가
제공한 곡선 시드의 출처를 묻는 오래된 의혹의 정리로 등장한다.
이번 글은 같은 논문을 시드가 아니라 정책 변화의 단서로 다시 읽는다.

### 비밀 유지의 계산이 바뀌었다는 논리

글의 논증은 한 가지 전제 위에서 움직인다.
글쓴이는 2026년 11월 현재 LLM이 인간이 발견한 모든 수학 결과를 재현할 수 있다고
믿으며, 그래서 “수학적 비밀은 더 이상 없다”고 말한다.
이 전제에서 두 결론이 나온다.
하나는 NSA가 Anthropic이 찾지 못한 것을 알고 있을 가능성이 낮다는 결론이고,
다른 하나는 어떤 결과를 숨겨도 몇 달에서 1년 안에 중국 모델이 같은
결과를 찾을 것이므로 숨기는 일이 어리석다는 결론이다.
그래서 글쓴이는 암호 분석 결과, 그리고
결과가 없다는 말까지 NSA의 말을 그대로 받아들여야 한다고 결론짓는다.

이 논리는 같은 글 안에서 양날로 쓰인다.
격자 기반 PQC에 대해서는 “NSA가 약점을 안다면 Anthropic도 찾았을
것”이라는 이유로 NSA의 비밀 보유를 부정하고, 타원곡선에 대해서는
“NSA가 알던 것을 LLM이 재현했다”는 이유로 NSA의 비밀 보유를 긍정한다.
두 결론이 양립하려면 타원곡선 쪽 결과는 공개 문헌과
거리가 멀지 않아 LLM이 도달하기 쉬웠다는 추가 가정이 필요하다.

## 비평

### 핵심 근거가 추측의 추측이다

글의 첫 문단이 “speculation that NSA had known”이라고
쓴 것처럼 출처는 Menezes의 의견 한 건이다.
HN에서 sigmar는 이 글이 사실상 근거 없는 추측이며
링크된 유일한 출처가 Menezes의 LinkedIn 글인데 그 글도
“이것은 물론 추측이지만”이라고 쓴다고 비판했다.[^sigmar]
adrian_b는 이에 대해 Menezes와 Koblitz가 타원곡선 암호의 대표적 전문가이며
Koblitz는 타원곡선 암호의 공동 창안자라고 반박했다.[^adrian_b-reply]
nmadden도 그 글이 Menezes의 것임을 밝히면서
여전히 대체로 추측이라고 덧붙였다.[^nmadden]
저자의 권위는 인정되지만 권위가 추측을 증거로 바꾸지는
않는다는 점에서 두 반응은 서로 어긋나지 않는다.

### 2015년 행동은 더 평범한 설명을 허용한다

글이 “mysteriously vanished”라 부른 P-256의 삭제에는 실무적 설명이 있다.
nr378은 2005년 Suite B가 SECRET(AES-128, P-256, SHA-256)과 TOP SECRET(AES-256,
P-384, SHA-384)의 두 등급을 두었고, 2015~2016년 CNSA 1.0이 낮은 등급을 없애면서
AES-128과 SHA-256과 P-256을 한꺼번에 뺐다고 정리하며,
그것이 P-256에 대한 알려진 약점의 증거는 아니라고 썼다.[^nr378]
bigfatkitten은 2015년의 연산 성능이면 비밀 등급이 아닌 시스템에서도
TOP SECRET 수준을 목표로 삼는 비용이 거의 없었고, 처음부터 높게 잡으면
나중에 규칙이 바뀔 때 보완 항목이 생기지 않는다고 덧붙였다.[^bigfatkitten]
글은 P-256만 사라진 것처럼 쓰지만 이 설명에서는 AES-128과
SHA-256도 함께 사라졌으므로, 타원곡선에만 있는 신호라는 해석이 약해진다.

양자 컴퓨터 논거도 마찬가지다.
글은 2015년에는 ECC도 RSA도 양자 공격 대상이
아니었으니 RSA를 되살린 것이 이해되지 않는다고 말한다.
그러나 NSA가 2016년 FAQ에서 오래된 레거시 시스템이 계획보다 오래 남으리라고
보게 되었다고 밝힌 것은 글이 직접 인용한 설명이고, 글은 이 설명을
받아들이지 않고 “계산이 되지 않는다”고 평가할 뿐 반증은 내놓지 않는다.
layer8은 더 단순한 해석을 내놓았다.
임박한 실용적 공격이 발견된 것은 아니고 일반적 진전만 있어서
CNSA 1.0은 당분간 허용되고, 새 하드웨어가 필요한 이전에 시간이
걸리므로 CNSA 2.0 이전이 강하게 권고된다는 것이다.[^layer8]

### 하이브리드 반대 서사는 반박되고 있다

글은 NSA와 GCHQ가 하이브리드에 강하게 반대하고
단독 PQC 표준을 밀어붙였다고 쓴다.
이 서술은 글이 인용한 Bernstein의 블로그 글의 관점이며
HN에서는 정면으로 다투어졌다.
tptacek은 “solo PQC”라는 표현이 Bernstein에게서 온 말투라고
지적하고, 실제로는 모든 사람이 하이브리드를 쓰며 NSA,
NIST, 미국 정부가 한 일은 자체 시스템에서 non-hybrid ML-KEM을 쓸 수 있도록
TLS 작업 그룹에 code point를 요청한 것뿐이라고 주장했다.[^tptacek]
tptacek은 다른 댓글에서 이 권고가 NSA가 이미 아는 공격이라면 하이브리드가
공격자인 NSA에게 문제가 되지 않으므로 하이브리드 반대 추론을
오히려 더 복잡하고 그럴듯하지 않게 만든다고도 썼다.
nullc는 ECC가 PQC와의 복합 비용에서 반올림 오차 수준이라 하이브리드에는
사실상 공짜인 반면 RSA는 통신 비용이 커서 그렇지 않다고 설명하고,
NSA가 P-384나 X448을 쓰는 하이브리드를 주장하지 않은 것은 더 많은
정보를 드러낼까 우려했기 때문일 수 있다고 추측했다.[^nullc]
kccqzy는 NSA가 타원곡선이 쓸모없다는 것을 알았다면 RSA와 PQC의
조합을 제안했을 법한데 그러지 않았다는 질문을 던졌다.[^kccqzy]
글도 P-384 하이브리드만 허용하고 X25519 하이브리드만 반대할 수 있었겠지만
너무 많은 정보가 새는 것을 우려했을 수 있다고 같은 방향의 추측을 단다.
따라서 글의 하이브리드 근거는 확인된 사실이 아니라 해석 다툼이 남은 사례다.

### LLM 능력 전제는 입증되지 않았다

“2026년 11월 현재 LLM은 인간이 발견한 모든 수학 결과를
생산할 수 있다”는 문장은 글 전체의 전제이지만 근거가 제시되지 않는다.
Kotlopou는 이것이 공개 문헌에 의존하는지, 비밀로 묶인 최신 결과가
대량으로 존재하는 암호학 같은 분야에서도 성립하는지 되물었다.[^Kotlopou]
magus-stoopr는 프런티어 AI 기업이 가장 강력한 모델을 공개하지 않는다고
분명히 밝히고 있으므로, Anthropic이 논문으로 낸 결과가
LLM이 할 수 있는 최선이라고 볼 근거가 없다고 반박했다.[^magus-stoopr]
이 지적이 맞다면 “NSA가 Anthropic이 못 찾은 것을 알 리 없다”는 논리가 흔들리고,
글이 부정한 “NSA의 비밀 유지 명령” 가능성도 다시 열린다.
tptacek은 암호 연구 공개에 대해 NSA가 법적 구속력이 있는
입막음을 걸 수단이 없다고 말했으나, 같은 스레드의 다른 사용자들은
비밀 지정 등 여러 법적 경로를 들어 이를 반박했다.[^tptacek-gag]

## 인사이트

### 공격이 정말 n^(1/3)이라면 실제 장벽은 precomputation이다

가설이 맞아도 곧바로 모든 256비트 곡선이 뚫리는 것은 아니다.
HN에서 adrian_b는 Menezes가 말한 n^(1/3) 알고리즘이 Bernstein과 Lange가
이미 발표했지만 막대한 precomputation 때문에 비현실적이었다는 점을 짚었고,
NSA와 Anthropic이 그 개선판을 찾았다면 놀랍지 않다고 썼다.[^adrian_b]
amluto는 이에 대해 Pollard의 rho가 본질적으로 곡선 점 위의
무작위 걷기이며, precomputation 결과를 아무리 압축해도
온라인 단계가 미리 계산한 점들 중 하나를 만날 확률을
따지면 미리 계산해야 할 점의 수 P가 n^(1/2)보다 크게 늘어나야 한다고 설명했다.
그는 이것이 P-256에서는 NSA와 TSMC 고객을 모두 합쳐도 불가능한 규모라고
하면서, 이 한계를 우회하는 방법이 있을 수는 있으나 Bernstein–Lange
구성처럼 단순하거나 일반적이지는 않을 것이라고 덧붙였다.[^amluto]
이 논평이 맞다면 “n^(1/3)”이라는 값 하나로 위험을 평가하는 것은 부족하다.
위험은 precomputation과 온라인 비용의 합이며,
그 합이 현실적 자원 안에 들어오는 구조가 있는지가 관건이다.
글과 HN 어느 쪽에도 이 구조가 존재한다는 증거는 없다.

### 영향 범위는 곡선마다 다르게 답해야 한다

글은 “256비트 곡선, 특히 Curve25519”로 묶어 말하지만 곡선은 구조가 서로 다르다.
HN에서 AlanYx는 비트코인이 P-256이 아니라 secp256k1을 쓴다고
짚으며 P-256에 대한 복잡도 감소가 secp256k1 공격의
발판이 될 수는 있어도 직접적이지는 않다고 말했다.[^AlanYx]
이 구분이 중요한 것은 가설 하나가 현실에
가져오는 이전 비용이 곡선별로 다르기 때문이다.
Chrome이 P-256 CA 키만 차단 대상으로 삼은 이유도
[Chrome의 P-256 CA 차단 계획](chrome-p256-ca-distrust.md)에서 보듯 서명 키 교체
비용이 서버 키와 다르다는 점과 이어지는데, 글은 Chrome이 “왜 P-384나 RSA 전환이
아니라 P-256만”을 겨냥하느냐고 물으면서 이 비용 구조를 다루지 않는다.

### 틀렸을 때의 비용이 비대칭이다

HN의 i2talics는 속삭임에 가까운 암시만으로 암호학자들이 결론으로 뛰는 일에
좌절을 표현하고, 세계가 Ed25519에서 이전하는 일은 막대한 비용이며
이것이 헛소동으로 끝나면 암호학자의 추측을 더는 믿을 수 없는
양치기 소년 상황이 올 것이라고 썼다.[^i2talics]
반대편에는 이전에 걸리는 시간이 길다는 사실이 있다.
펌웨어 서명처럼 알고리즘을 바꾸기 어려운 곳은 지금 시작하지 않으면
늦는다는 것이 [NSA PQC 즉시 전환 권고](nsa-pqc-immediate-transition.md)의
논리이며, [Filippo Valsorda의 NSA 권고 해석](filippo-nsa-advisory.md)은
256비트 곡선이 깨졌거나 생각보다 크게 약해졌을 가능성이 높다고 본다.
가설이 거짓이어도 PQC 이전은 어차피 해야 하는 작업이므로 이전 자체의
손실은 작고, 가설이 참인데 움직이지 않을 때의 손실은 크다.
그래서 이 논쟁에서 실무자가 정해야 할 것은 가설의 참거짓이 아니라 이전 순서다.
공개 키 서명과 키 교환, 장수명 키와 단명 키를
구분해 어떤 것을 먼저 바꿀지 정하는 편이 가설 판정보다 쓸모가 있다.

### 비밀의 반감기가 짧아지면 방어자의 선택지도 바뀐다

글의 가장 일반적인 통찰은 LLM이 비밀의 반감기를 줄인다는 것이다.
이 통찰은 NSA에만 해당하지 않는다.
어떤 기관이든 자신만 아는 약점에 의존하는 정책, 예컨대 표준 곡선을
방치하는 정책은 공개 연구가 따라잡는 속도에 맞춰 평가해야 한다.
DES를 둘러싼 오래된 일화가 이 주제에서 자주 거론된다.
HN에서 mlmonkey는 대학원 수업에서 들은 이야기로 DES를 깬 공격이 15라운드까지만
통하고 16라운드는 안 통했으며 교수는 NSA가 이를 알고 설계했다고
했다는 기억을 적었고,[^mlmonkey] monocasa는 NSA가 DES를 수학적 공격에는
강화했으나 무차별 대입에는 약화했다고 요약했다.[^monocasa]
다만 mlmonkey는 기억에 의존한 이야기임을 스스로 밝혔고
이 일화가 이번 사건의 증거는 아니다.
이번 사건에서 달라진 것은 공개 연구의 속도 하나이고,
그 속도가 높아질수록 비밀 약점에 기대는 설계의 안전 여유는 줄어든다.

---

[^riddle]: IACR Cryptology ePrint Archive, [A Riddle Wrapped in an Enigma](https://eprint.iacr.org/2015/1018), 2015-10-21
[^sigmar]: <https://news.ycombinator.com/item?id=50763523>
[^adrian_b-reply]: <https://news.ycombinator.com/item?id=50763592>
[^nmadden]: <https://news.ycombinator.com/item?id=50763562>
[^nr378]: <https://news.ycombinator.com/item?id=50763365>
[^bigfatkitten]: <https://news.ycombinator.com/item?id=50766525>
[^layer8]: <https://news.ycombinator.com/item?id=50763238>
[^tptacek]: <https://news.ycombinator.com/item?id=50764440>
[^nullc]: <https://news.ycombinator.com/item?id=50763845>
[^kccqzy]: <https://news.ycombinator.com/item?id=50763173>
[^Kotlopou]: <https://news.ycombinator.com/item?id=50764573>
[^magus-stoopr]: <https://news.ycombinator.com/item?id=50764957>
[^tptacek-gag]: <https://news.ycombinator.com/item?id=50763052>
[^adrian_b]: <https://news.ycombinator.com/item?id=50763208>
[^amluto]: <https://news.ycombinator.com/item?id=50766206>
[^AlanYx]: <https://news.ycombinator.com/item?id=50764359>
[^i2talics]: <https://news.ycombinator.com/item?id=50763996>

[^mlmonkey]: <https://news.ycombinator.com/item?id=50766811>

[^monocasa]: <https://news.ycombinator.com/item?id=50766929>
