# Chrome P-256 CA 키 불신과 인증서 체인 점검

원문: [Chrome will distrust P-256 CA keys on March 15, 2027: how to check your certificate chain](https://cybersecuritynewsreport.com/2026-12-04-chrome-p256-ca-key-distrust-march-2027-check-your-chain.html)

HN 토론: <https://news.ycombinator.com/item?id=50762109> (39점, 9개 댓글)

## 요약

Cyber Security News Report가 2026년 12월 4일에 올린 글이다.
Google이 12월 3일에 낸 안내를 풀어 쓴 것으로,
Chrome이 2027년 3월 15일부터 인증서 체인에 ECDSA P-256을 쓰는
인증 기관(CA) 키가 있는 사이트에 전체 화면 경고를 띄울 계획이라는 내용이다.
핵심은 사이트 자신의 키가 아니라 체인 위쪽에 있는
CA의 키, 흔히 중간 인증서의 키다.
사이트 키가 P-256이어도 위쪽 CA가 다른 키 종류를 쓰면 문제가 없고,
사이트 키가 RSA여도 중간 인증서가 P-256이면 영향을 받는다.

글은 Google이 이 조치를 양자 이후 암호로 옮겨 가는 흐름의 일부로 설명하며
P-256을 겨냥한 특정 공격은 밝히지 않았다고 쓴다.
Google은 사이트 운영자에게 P-256 키가 없는 CA에서 교체 인증서를 받고
가능하면 CNSA 1.0을 따르는 CA를 고르라고 요청한다.
서버 키를 P-256에서 옮기고 하이브리드 ML-KEM 키 교환(X25519MLKEM768)을
켜라는 요청도 있는데, 글은 이를 별개의 작업으로 구분한다.
Google Trust Services는 GTS Root R4 아래의 체인을 권하지 않고
GTS R1 아래의 RSA 인증서를 권장하며, Let's Encrypt는 자사의
ECDSA 루트와 중간 인증서가 이미 384비트 키를 쓴다고 밝혔다.

## 점검 방법

글은 명령 하나로 체인을 확인하는 방법을 보여 준다.

```sh
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -E '^ *[0-9] s:|a:PKEY'
```

0번 줄이 사이트 인증서이고 1번 이상이 CA다.
CA 줄 아래의 `a:PKEY`가 `prime256v1`이면 P-256이고 `secp384r1`이면 P-384다.
글이 2026년 12월 4일에 OpenSSL 3.5로 시험한 결과, signal.org는 1번 줄이
Google Trust Services WE1이고 키가 `prime256v1`이어서 영향을 받는다.
news.ycombinator.com은 사이트 키가 `prime256v1`이지만 1번 줄(Let's Encrypt
YE1)과 위쪽 루트가 `secp384r1`이어서 Google의 규칙으로는 해당하지 않는다.
글은 API와 메일 서버까지 브라우저가 닿는 모든 이름을 점검하고, CDN이나 호스트가
인증서를 고른다면 2027년 3월 15일 이후 어느 체인을 쓸지 물으라고 권한다.

## 비평

### 원 안내와의 거리

글은 Google의 원문을 먼저 읽으라고 안내하는 2차 해설이다.
HN에서 mzajc는 제목을 여러 번 되풀이할 뿐 Google의 글이 이미 다룬 것 말고는
말하는 것이 없는 부실한 글이라고 적었다.[^mzajc]
skybrian은 AI가 쓴 글일 수는 있어도 정보가 더 있고,
예컨대 Google의 글에는 Let's Encrypt가 나오지 않는다고 답했다.[^skybrian]
글의 새로움은 점검 명령과 두 사이트의 예시, 그리고 CA별 대응 상황의 정리에 있다.

### 제목이 가리키는 범위

asdfaoeu는 HN에서 제목이 조금 오해를 부른다고 했다.
Google이 CA에만 적용하는 것은 CA 키가 위태로우면 인터넷 전체에 영향이 가지만
사이트 키는 그 사이트에만 영향을 주기 때문이고,
두 가지를 모두 점검해야 한다는 것이다.[^asdfaoeu]
글도 서버 키를 P-256에서 옮기는 일을 별개의 작업이라고
적어서 이 구분은 글 안에서도 유지된다.
다만 P-256 CA 키를 쓰는 중간 인증서가
앞으로 어떤 체인에 얼마나 남는지는 글이 세지 않았다.

## 인사이트

### 사이트 소유자가 통제할 수 있는 범위

사이트 운영자가 직접 정하는 것은 자기 서버 키와 인증서를 어느 CA에서 받느냐다.
체인 위쪽의 CA 키는 CA가 정하므로 운영자의 선택지는 체인의 교체다.
HN에서 skybrian은 직접 사이트를 운영하는 사람들에게 Let's Encrypt가
ECDSA 루트와 중간 인증서에 384비트 키를 이미 쓴다는 점이 관련 있다고
짚었고,[^skybrian2] noinsight는 Let's Encrypt가 ACME 클라이언트가
384비트 인증서를 기본으로 요청하라고 권한다고 덧붙였다.[^noinsight]
이 말은 자동 발급을 쓰는 운영자의 점검 항목이
클라이언트의 기본값으로 좁혀진다는 뜻이다.

### 브라우저가 인터넷의 규칙을 정하는 방식

martyfunkhouser는 HN에서 모두가 Google이 인터넷의 보모 노릇을 하는 것에
익숙한 것이 충격적이라고 적었다.[^martyfunkhouser]
knollimar는 귀찮지만 그런 행위자가 공유지를
비극에서 지킨다고 반박했다.[^knollimar]
양쪽의 차이는 3월 15일이라는 날짜가 정해지는 과정에 있다.
글이 전하는 한 CA 키를 어디까지 믿을지는 Google이 발표하고 운영자가
점검하는 순서로 정해지며, 운영자는 날짜 전에 체인을 확인하는 수밖에 없다.
이 구조에서 가장 값싼 대응은 위의 명령을 모든 호스트 이름에 돌려 보는 것이다.

---

[^mzajc]: <https://news.ycombinator.com/item?id=50789128>

[^skybrian]: <https://news.ycombinator.com/item?id=50789300>

[^asdfaoeu]: <https://news.ycombinator.com/item?id=50789201>

[^skybrian2]: <https://news.ycombinator.com/item?id=50789290>

[^noinsight]: <https://news.ycombinator.com/item?id=50789377>

[^martyfunkhouser]: <https://news.ycombinator.com/item?id=50789209>

[^knollimar]: <https://news.ycombinator.com/item?id=50789610>
