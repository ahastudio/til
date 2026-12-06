# badkeys와 eMudhra d=4 개인키

원문: [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html)

HN 토론: <https://news.ycombinator.com/item?id=50758376> (322점, 63개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/rwi43l/how_i_almost_found_emudhra_d_4_private_key> (50점, 7개 댓글)

GN 토론: <https://news.hada.io/topic?id=38369>

## 요약

Hanno Böck은 약한 공개키를 찾아 주는 도구 badkeys를 만드는 개발자다.
2026년 12월 3일자 이 글에서 그는 eMudhra의 중간 인증서
키 사건을 자신의 도구가 왜 먼저 찾지 못했는지 시간순으로 되짚는다.
영향받은 키는 곡선 p384r1을 쓰는 ECDSA 키이고,
ECDSA 개인키는 큰 정수 하나인 d일 뿐이다.
그런데 키 하나는 d가 4였고 나머지도 1바이트에 들어가는 작은 수였다.
사건 자체는 [eMudhra 중간 CA 문서](emudhra-intermediate-ca.md)에 정리되어 있다.

글에 따르면 2025년 11월, 사건이 드러나기 11개월 전에 Theo Buehler가 badkeys 이슈
트래커에 작은 개인키에 대응하는 타원 곡선 키도 나쁜 키로 봐야 하느냐고 물었다.
Hanno는 요청이 타당하다고 생각했고,
값 16까지의 주요 곡선 키를 만드는 스크립트도 이미 갖고 있었다.
그 스크립트의 결과를 badkeys의 블록리스트(blocklist)에 넣었다면, CCADB의
모든 인증서를 정기적으로 훑는 크론잡이 d=4 키를 찾았을 것이라고 그는 쓴다.
그는 블록리스트 대신 더 우아한 알고리즘 탐지를 찾았다.
2025년 12월 39C3에서 Nadia Henninger는 Pollard의
Lambda (Kangaroo)나 Baby Step Giant Step 알고리즘을 권했다.
그러나 Kangaroo는 구현이 번거로웠고, 이후 몇 달은 RSA 쪽 발견에 쓰였다고 한다.

그 RSA 작업의 곁가지가 있다.
취약한 RSA 키 다수가 CompleteFTP라는 소프트웨어에서 나왔고,
Linux판 CompleteFTP는 public exponent가 비정상적으로 큰 키를 만들었다.
public exponent와 private exponent를 바꿔 써도 RSA 식은 성립하므로 Hanno는 둘이
뒤바뀌었으리라 의심했고, 실제로 private exponent가 d=65537임을 알아냈다.
이 종류는 Wiener 공격으로 깰 수 있어서 그는 해당 검사를 badkeys에 넣었다.
ECDSA의 작은 d 검사보다 RSA의 작은 d 검사가 먼저 구현된 셈이다.

실제 발견 경로는 다르다.
글에 따르면 Wayne이라는 사람이 2026년 10월 17일 Hanno에게
연락해 badkeys의 사소한 문제 몇 가지를 알렸고,
이어진 메일에서 곧 큰 WebPKI 문제가 공개된다고 암시했다.
Hanno는 19일에 소문을 듣고 조사하다가 Chrome의 CRLSet이
eMudhra 중간 인증서 키를 차단한 것을 보고 d=4 키를 알게 되었다.
Wayne은 Daniel Bleichenbacher와 Pedro Barbosa가 2022년에
Google에서 만든 paranoid_crypto로 CCADB 인증서를 검사했고,
그 도구가 곧바로 eMudhra 인증서를 찾았다고 한다.
paranoid_crypto에는 Baby Step Giant Step을 구현한 타원 곡선 키 검사가 있었다.
사건 직후 Hanno는 주요 곡선의 1바이트 값 키를 블록리스트에 넣었고,
나중에 Baby Step Giant Step 구현으로 바꿀 수 있다고 적었다.

## 분석

### 작은 d는 공개키에서 곧바로 풀린다

ECDSA에서 공개키는 곡선의 기준점 G에 개인키 d를 곱한 점 Q=dG다.
유효한 d의 범위는 1부터 군의 위수 n−1까지이고,
이 범위 안의 수라면 어떤 값이든 규칙을 어기지 않는다.
Lobste.rs의 ceph는 RSA에서와 달리 ECDSA 개인키는 곡선 매개변수가
정하는 구간에 들어가는 임의의 수이면 된다고 설명했다.[^ceph]
HN의 aaronmdjones도 소수여야 한다는 오해에 대해 그 조건은
두 소수의 곱을 쓰는 RSA의 것이라고 답했다.[^aaronmdjones]
d가 4여도 공개키 점의 겉모습은 다른 키와 다르지 않다.
다만 d가 어떤 작은 상한 B 이하라는 것을 알면 공개키에서
d를 찾는 비용이 상한에 묶인다.

Baby Step Giant Step과 Pollard의 Kangaroo는 일반적으로 상한이
B인 이산 로그를 대략 B의 제곱근에 비례하는 연산으로 푼다.
이 비용은 글에 없는, 두 알고리즘의 알려진 성질이다.
Baby Step Giant Step은 그만큼의 메모리를 쓰고,
Kangaroo는 메모리를 거의 쓰지 않는 대신 구현이 번거롭다.
HN의 Retr0id는 글을 근거로 작은 키에는 이 알고리즘이
무차별 대입보다 효율적이라고 정리했다.[^Retr0id]
1바이트 값이라면 어느 쪽이든 부담이 없고,
값을 하나씩 모두 시험해도 256번이면 끝난다.

### 블록리스트와 알고리즘 탐지는 서로 다른 약속이다

글은 badkeys가 약점을 찾는 두 방식을 구분한다.
하나는 해시로 된 큰 블록리스트이고,
Debian OpenSSL 버그의 키 같은 이미 알려진 약한 키가 여기에 든다.
다른 하나는 알고리즘 탐지로, 예컨대 소수 두 개가 서로
가까운 RSA 키는 Fermat 인수분해로 깰 수 있다.
작은 d의 타원 곡선 키는 두 방식 모두로 잡을 수 있었다.

블록리스트 쪽은 어떤 값과 어떤 곡선을 넣을지 정해야 한다.
Hanno는 국가 주도 곡선과 자체 설계 곡선이 많아 이 결정이 가볍지 않다고 적었다.
알고리즘 쪽은 목록이 자라지 않지만 구현해야 하고,
어디까지를 작은 값으로 부를지 한계를 정해야 한다.
글은 이 한계를 어떻게 정할지 쓰지 않는다.
다음 인사이트에서 이 선택의 비용을 다시 다룬다.

### 발견은 세 도구와 한 목록이 겹친 자리에서 나왔다

이 사건의 발견에는 도구 셋과 데이터 하나가 얽힌다.
paranoid_crypto는 공개키만이 아니라 서명 등 다른 암호 산출물도 검사하며,
Baby Step Giant Step 검사가 들어 있다.
CCADB는 쓰이는 모든 루트와 중간 인증서가 모인 공개 데이터베이스다.
Wayne의 방법은 글에 따르면 그 목록에
paranoid_crypto를 돌린 것이고, 결과는 즉시 나왔다.
HN의 tgsovlerkhgsel은 인증서 투명성(CT) 때문에 브라우저가 신뢰하는 CA가
발급한 인증서라면 인터넷 전체를 크롤링할 필요가 없다고 짚었다.[^tgsovlerkhgsel]
이 주장은 CT에 올라온 인증서라는 범위 안에서만 맞다.
CT에 없던 eMudhra 키는 CCADB라는 다른 공개 목록에서
잡혔다는 점이 이를 보여 준다.

## 비평

### 근접 실패라는 틀은 사후 해석에 기댄다

글의 제목과 전개는 badkeys가 몇 번이나 가까이 갔다는 구도다.
HN의 teiferer는 이를 올림픽 선수가 감기로 결승에 못 갔다는 식의 글에 비유하며
성취하지 않은 일의 긴 배경담이라고 평했다.[^teiferer]
같은 스레드의 smuhakg는 이 도구가 바로 이 종류의 문제를 위해 존재하는데도
놓쳤다는 사실 자체가 돌아보면 명백한 만큼 흥미롭다고 반박했다.[^smuhakg]
둘 다 일리가 있다.
글은 가까웠다는 근거로 이슈, 스크립트, CCADB 스캔을 드는데,
이 셋이 한 번도 하나의 작업으로 이어지지 않았다는 사실이 가까움의 크기를 줄인다.
글이 스스로 밝히듯 요청은 11개월 동안 방치된 것이
아니라 더 우아한 구현을 기다리며 미뤄진 선택이었다.
이를 우연한 근접 실패보다 우선순위 판단의 결과로 읽는 편이 정확하다.

### 같은 글의 일부 해석은 근거가 약하다

paranoid_crypto를 두고 HN의 SpaceNugget은 저자가 더 나은 도구의 기능을 거의
베낄 뻔했고 남의 스캐너 성과를 가로챌 뻔했다는 식으로 읽었다.[^SpaceNugget]
글의 문장은 그렇게 말하지 않는다.
Hanno는 paranoid_crypto를 살펴보고 가져올 기능이 있는지 따졌으나
README에 두드러지지 않은 타원 곡선 검사를 놓쳤다고 적는다.
그러니 그 독해는 글보다 나아간 추측이다.

더 실질적인 약점은 출처의 층이다.
Wayne이 badkeys 이슈를 보고 paranoid_crypto를 시도했다는
경로는 Hanno가 전하는 Wayne의 설명이며 독립 근거가 없다.
Wayne이 AI 도구를 써서 감사했다는 말도 글의 표현으로는 추측이다.
다른 운영 환경에서 d가 작은 키가 보고되지 않았다는
서술도 저자가 아는 범위에 한정된다.

### 사건의 원인은 글의 주제가 아니다

글은 eMudhra가 왜 이런 키를 만들었는지를 다루지 않는다.
HN에서 frereubu가 그 동기를 묻자 Liquid_Fire는 eMudhra의 사건 보고서를 가리키며
잘못된 절차와 스크립트 버그, 이후에 무시한 경고
신호가 겹친 결과라고 요약했다.[^Liquid_Fire]
auguzanellato는 HSM 사이에서 키를 옮기다 실수로 잘렸다고
적었고,[^auguzanellato] Lobste.rs의 fanf도 키를
내보내는 특별 스크립트가 어떻게인가 개인키를 잘랐다고 썼다.[^fanf]
독자가 이 글에서 얻는 것은 탐지 도구의 사연이고,
원인의 설명은 다른 문서와 Bugzilla에 있다.

## 인사이트

### 키 검증이 거르지 못하는 값은 스캐너가 거른다

Lobste.rs의 alandekok은 OpenSSL이 개인키 4로 연산하라는
요청을 왜 감지해서 거부하지 않는지 물었다.[^alandekok]
d=4는 1부터 n−1 사이의 유효한 값이라서
범위를 확인하는 표준 검사는 이 키를 통과시킨다.
거르려면 얼마 미만이면 약하다는 임계값을
정해야 하는데, 그 값에는 표준의 근거가 없다.
이는 필자의 해석이다.
그 결과 방어선은 키를 쓰는 소프트웨어가 아니라 공개된 공개키를
모아 훑는 외부 스캐너에 놓이고, 이 사건에서 실제로 그렇게 작동했다.

### 알고리즘 탐지의 범위는 한계 값에서 정책이 된다

블록리스트는 넣은 값만 잡고, 알고리즘은 정한 한계 안의 값만 잡는다.
Hanno가 선택한 1바이트라는 범위는 이번 사건에는 충분하지만,
2바이트나 4바이트 값이 쓰였다면 같은 방법이 닿는지는 한계 값에 달렸다.
상한이 B일 때 비용이 B의 제곱근에 비례하므로
상한을 넓히는 비용은 점진적이지만 끝이 없다.
어디서 멈출지는 수학이 정하지 않고 운영자의 선택이다.
이번 사건처럼 범위 밖의 값 하나가 큰 사고로
이어질 수 있으므로 한계를 넉넉하게 잡는 쪽이 이득이 크다.
이 판단도 필자의 해석이다.

### 겹치는 도구의 판단은 문서에 좌우된다

Hanno는 paranoid_crypto의 기능이 badkeys와 대체로 겹친다고
판단했고 그 판단이 맞는 부분이 많았다.
틀린 부분은 README에 눈에 띄지 않던 타원 곡선 검사였다.
도구 사이의 중복을 따질 때는 문서에 적힌 기능 목록이 곧 비교 대상이 되고,
문서에 없는 기능은 비교에서 빠진다.
8월의 이슈에서 같은 판단이 반복되었고, 그 이슈가 Wayne에게
paranoid_crypto를 쓸 계기를 주었다는 것이 글의 설명이다.
작은 키 공간을 나열하는 약점은 Debian OpenSSL 버그의
구조와 같은 부류이고, 그런 부류는 목록에서 빠지기 쉽다.

---

[^ceph]: <https://lobste.rs/s/rwi43l/how_i_almost_found_emudhra_d_4_private_key#c_wfekj0>
[^aaronmdjones]: <https://news.ycombinator.com/item?id=50760179>
[^Retr0id]: <https://news.ycombinator.com/item?id=50758772>
[^tgsovlerkhgsel]: <https://news.ycombinator.com/item?id=50758866>
[^teiferer]: <https://news.ycombinator.com/item?id=50760570>
[^smuhakg]: <https://news.ycombinator.com/item?id=50762302>
[^SpaceNugget]: <https://news.ycombinator.com/item?id=50761024>
[^Liquid_Fire]: <https://news.ycombinator.com/item?id=50758979>
[^auguzanellato]: <https://news.ycombinator.com/item?id=50765528>
[^fanf]: <https://lobste.rs/s/rwi43l/how_i_almost_found_emudhra_d_4_private_key#c_o5ksi6>
[^alandekok]: <https://lobste.rs/s/rwi43l/how_i_almost_found_emudhra_d_4_private_key#c_pp0tw2>
