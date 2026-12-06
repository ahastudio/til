# Chrome의 P-256 CA 차단 계획

트윗: [P-256 certificate authorities will be blocked by Google Chrome starting on March 15, 2027. Uh oh!](https://twitter.com/iangcarroll/status/2128716458159190202)

HN 토론: <https://news.ycombinator.com/item?id=50756729> (131점, 72개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50757104> (10점, 1개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/3ytu82/keeping_https_connections_safe_chrome> (1점, 1개 댓글)

## 목차

- [요약](#요약)
- [차단 규칙](#차단-규칙)
  - [무엇이 언제 바뀌는가](#무엇이-언제-바뀌는가)
  - [대상은 서버 키가 아니라 CA 키다](#대상은-서버-키가-아니라-ca-키다)
  - [운영자에게 한 안내](#운영자에게-한-안내)
- [배경](#배경)
  - [한 주 사이의 일정](#한-주-사이의-일정)
  - [Chrome의 MTC 프로그램](#chrome의-mtc-프로그램)
  - [Google의 2029년 일정](#google의-2029년-일정)
  - [MTC 시험 환경의 현재](#mtc-시험-환경의-현재)
  - [NSA 권고에서 곡선이 빠진 방식](#nsa-권고에서-곡선이-빠진-방식)
  - [Let's Encrypt의 계획](#lets-encrypt의-계획)
- [운영자 점검](#운영자-점검)
  - [확인할 대상과 방법](#확인할-대상과-방법)
  - [해야 할 일](#해야-할-일)
- [분석](#분석)
  - [서명을 먼저 건드리는 이유](#서명을-먼저-건드리는-이유)
  - [MTC가 놓인 자리](#mtc가-놓인-자리)
  - [일정의 압축](#일정의-압축)
- [비평](#비평)
  - [글은 P-256을 고른 이유를 말하지 않는다](#글은-p-256을-고른-이유를-말하지-않는다)
  - [MTC와 비브라우저 클라이언트](#mtc와-비브라우저-클라이언트)
  - [기한의 길이](#기한의-길이)
- [인사이트](#인사이트)
  - [브라우저 정책이 암호 전환의 속도를 정한다](#브라우저-정책이-암호-전환의-속도를-정한다)
  - [운영자가 점검할 것은 체인의 키 알고리즘이다](#운영자가-점검할-것은-체인의-키-알고리즘이다)
  - [설명이 짧을수록 추정이 자란다](#설명이-짧을수록-추정이-자란다)
  - [한 번의 전환이 아니라 세 번의 전환이다](#한-번의-전환이-아니라-세-번의-전환이다)

## 요약

Ian Carroll은 2026년 12월 4일 트윗에서 Google Chrome이 2027년 3월
15일부터 P-256 인증 기관(certificate authority, CA)을 차단한다고 알렸다.
“Uh oh!”라는 한마디와 함께 Google의 블로그 글을 링크한 짧은 글이다.

링크된 글은 Chrome 보안 팀이 12월 3일에
올린 “Keeping HTTPS Connections Safe in Chrome”이다.
Chrome은 2027년 3월 15일부터 ECDSA P-256(secp256r1) 키를 쓰는
CA 키를 더 이상 신뢰하지 않겠다고 밝혔다.
P-256 CA에 체인으로 이어진 인증서를 쓰는 웹사이트는 새 인증서를
받아야 기본 설정에서 신뢰를 유지한다.[^chrome]

이 글 하나만으로는 배경이 잘 보이지 않는다.
같은 한 주 동안 NSA의 즉시 전환 권고, Let's Encrypt의 알고리즘 계획,
Chrome의 Merkle Tree Certificates 시험 문서 갱신이 겹쳤다.

## 차단 규칙

### 무엇이 언제 바뀌는가

Chrome은 2027년 3월 15일 기준으로 ECDSA P-256 CA 키를 신뢰하지 않는다.
새 인증서는 ECDSA P-256 키를 쓰지 않는 CA가 발급해야 하며,
Chrome은 가급적 CNSA 1.0을 따르는 CA를 권한다.
날짜 이후 P-256 CA 체인을 쓰는 사이트를 방문하면
Chrome이 interstitial을 보여 준다.[^chrome]

### 대상은 서버 키가 아니라 CA 키다

글이 정하는 규칙은 CA 키에 대한 것이다.
사이트 운영자가 직접 가진 서버 키가 P-256이라는
사실만으로 3월 15일에 접속이 막히지는 않는다.
서버 키를 P-256에서 옮기라는 권고는 있지만 강제는 아니다.[^chrome]
HN의 bearcatty는 관리형 CDN이나 자동 갱신 ACME 클라이언트를 쓰는 사이트는 CA가
기본 중간 인증서를 바꾸면 대체로 문제없이 넘어가겠지만, 중간 인증서를 직접 묶어
두었거나 오래된 기업용 프록시를 쓰는 곳은 기한이 촉박하다고 짚었다.[^bearcatty]

### 운영자에게 한 안내

Chrome은 영향받는 키를 쓰는 모든 CA에 이미 알렸다고 한다.
웹사이트 운영자에게는 체인의 인증서 중 P-256 CA 키가 있는지 확인하고,
CA나 호스팅 업체와 함께 3월 15일 전에 교체 인증서를 설치하라고 안내한다.
서버 자신의 키도 P-256에서 옮기고,
하이브리드 ML-KEM 키 합의(X25519MLKEM768)를 도입하라고 강하게 권한다.[^chrome]

글은 웹 전체의 post-quantum cryptography 전환에는
Merkle Tree Certificates(MTC)를 통한 post-quantum 인증이 필요하다고 덧붙인다.
Chrome은 MTC를 지원하고 내년 초에 쓸 수 있도록
CA와 협력하며, 호환성 시험은 이미 진행 중이라고 한다.
다른 주요 브라우저 대부분도 MTC 지원을 밝혔다고 한다.[^chrome]

## 배경

### 한 주 사이의 일정

| 날짜                | 일                                                                        |
| ------------------- | ------------------------------------------------------------------------- |
| 2026-02-27          | Chrome이 MTC 기반 양자 내성 HTTPS 프로그램을 발표한다                     |
| 2026-03-25          | Google이 PQC 전환 목표 시점을 2029년으로 정한다                           |
| 2026-07-31          | Chrome이 MTC 시험용 cosigner 신청 처리를 시작한다                         |
| 2026-12-02          | NSA가 즉시 전환 권고를 낸다([관련 문서](nsa-pqc-immediate-transition.md)) |
| 2026-12-03          | Chrome 글, Let's Encrypt 글, Schneier 글, Chrome MTC 시험 문서 갱신       |
| 2026-12-04          | Ian Carroll의 트윗                                                        |
| 2027-02 초          | Let's Encrypt가 MTC 일반 제공을 목표로 하는 시기                          |
| 2027-03-15          | Chrome이 P-256 CA 키 신뢰를 중단하는 날                                   |
| 2027년 1분기, 3분기 | Chrome MTC 도입 2단계, 3단계                                              |

### Chrome의 MTC 프로그램

Chrome은 2026년 2월 27일 글에서 전통적인 X.509 형식의
post-quantum 인증서를 Chrome Root Store에 넣을 계획이 당장은 없다고 밝혔다.
대신 IETF의 PLANTS 작업 그룹에서 논의 중인 MTC로
HTTPS 인증서를 발전시킨다는 것이다.
MTC는 길게 이어진 서명 체인을 작은 Merkle 트리 증명으로 바꾼다.
CA는 수백만 개의 인증서를 대표하는 트리 헤드 하나에 서명하고,
브라우저에 전달되는 “인증서”는 그 트리에 포함되었다는 가벼운 증명이다.
회사가 꼽는 이점은 두 가지다.
큰 post-quantum 서명이 TLS 핸드셰이크에 주는 대역폭 부담을 줄이고,
트리에 올리지 않고는 인증서를 발급할 수 없으므로
Certificate Transparency의 성질이 기본으로 포함된다는 점이다.[^feb]

도입은 세 단계다.
1단계는 이미 진행 중이며
Cloudflare와 함께 실제 트래픽으로 성능과 보안을 시험한다.
이 기간의 MTC 연결은 모두 전통적 X.509 인증서가
뒤에서 받쳐 주는 “안전장치”를 둔다.
2단계는 2027년 1분기로, 2026년 2월 1일 전에 Chrome에서
“usable” 상태인 CT 로그를 가진 운영자를 초대해 공개 MTC의 초기 구동을 맡긴다.
3단계는 2027년 3분기로, MTC만 지원하는 새 Chrome Quantum-resistant Root
Store(CQRS)와 루트 프로그램에 다른 CA를 받아들이는 요건을 확정한다.
사이트가 양자 내성 인증서만 쓰겠다고
선택해 다운그레이드 보호를 켤 수 있는 기능도 이 단계에 들어간다.[^feb]

같은 글은 앞으로의 TLS 기반에 대한 방향도 적었다.
ACME만 쓰는 흐름으로 복잡도를 줄이고, 낡은 CRL을 대체하는 폐기 상태 전달 방식을
도입하며, 도메인 소유 검증을 누구나 확인할 수 있게 하는 방안을 탐색한다.
Chrome Root Store의 기존 CA는 계속 지원하며
기존 계층의 루트 교체를 돕겠다고도 했다.
Root Store에 들어가지 않는 사설 PKI용 양자 내성 X.509 인증서는
올해 후반에 지원할 것으로 기대한다고 썼다.[^feb]

### Google의 2029년 일정

Google은 2026년 3월 25일 글에서 PQC 전환의 목표 시점을 2029년으로 정했다.
암호화에 대한 위협은 “지금 저장하고 나중에 복호화” 공격 때문에 이미 유효하지만,
디지털 서명에 대한 위협은 암호 해독이 가능한 양자 컴퓨터가
나오기 전에 전환해야 하는 미래의 위협이라고 구분한다.
그래서 위협 모델을 조정해 인증 서비스의
PQC 전환을 우선하기로 했다고 한다.[^g2029]
Chrome 글이 서버 키 교환보다 CA 키라는 서명의
문제를 먼저 건드리는 이유로는 이 우선순위가 가장 가깝다.
다만 이 글도 P-256이라는 특정 곡선은 언급하지 않는다.

### MTC 시험 환경의 현재

Chrome 루트 프로그램의 시험 문서(12월 3일 갱신)는 구체적이다.
Chrome 150부터 사설 PKI에서 ML-DSA를 지원해 MTC가 아닌
post-quantum X.509 인증서를 로컬이나 기업 환경에서 시험할 수 있다.
MTC 시험은 Chrome Canary 152 이상에서 `chrome://flags`의
`verify-mtcs`와 `test-root-store`를 켜서 한다.
Standalone과 Landmark-relative MTC를 모두 시험할 수 있다.
시험 인증서도 운영과 같은 검증 논리를 따라서 최대 유효 기간 7일 또는
47일 제한을 받고, CA와 mirror cosigner는 ML-DSA-44 키만 받는다.
공개용 시험 발급자로는 TrustAsia가 올라 있고,
Chrome은 2026년 7월 31일부터 시험 cosigner 신청을 처리했다.
DevTools의 Security 탭에서 서명 알고리즘이 ML-DSA-44 계열이고
키 교환이 X25519MLKEM768인지 보아 MTC 연결 여부를 확인한다고 안내한다.[^cqrp]

### NSA 권고에서 곡선이 빠진 방식

Schneier는 12월 3일 글에서 NSA가 내놓은 보도자료와 우선순위 문서를 소개했다.
보도자료는 Frontier SI 기업들이 정부와 협의해 현재 쓰는 일부 암호 시스템의
보안에 영향을 주는 최근 발견을 책임 있게 공개했다고 밝힌다.
다른 NSA 문서는 시스템별 알고리즘을 기록하고,
CNSA 2.0이나 1.0이 승인하지 않은 알고리즘을 확인하라고 한다.
예로 든 것은 DSA, ECDH나 ECDSA에서 P-384나 P-521이 아닌 타원곡선,
EdDSA, 오래된 Diffie-Hellman 그룹, 페어링 기반 암호다.[^schneier]
Schneier는 이를 두고 타원곡선 시스템에 대한 약화를 뜻한다고 읽었고,
인용한 논평은 P-256이 배제에 의해, Ed25519가 EdDSA로서 지목되었으며
RSA는 지목되지 않았다고 정리한다.[^schneier]
이 해석은 Schneier와 그가 인용한 논평자의 것이다.
Chrome 글은 NSA 권고도, 어떤 발견도 언급하지 않는다.

### Let's Encrypt의 계획

Let's Encrypt는 12월 3일에 별도 글을 올렸다.
이번 주의 NSA 권고([관련 문서](nsa-pqc-immediate-transition.md))를
포함한 최근 경고를 계기로 알고리즘 계획을 알린다는 내용이다.
ECDSA 루트와 중간 인증서는 이미 384비트 키를 쓴다.
최종 사용자 인증서는 256비트와 384비트를 모두 발급하는데,
ACME 클라이언트가 기본으로 384비트를 요청하기를 권한다.
RSA는 3072비트 요청을 권하고, 중간 인증서
키를 3072나 4096비트로 키울 수 있다고 한다.
MTC(ML-DSA 기반)는 작업을 앞당겨 2027년 2월 초 일반 제공을 목표로 하며,
시기는 루트 프로그램과 브라우저와의 조율에 달려 있다고 밝혔다.[^letsencrypt]
CA 키가 이미 384비트라면 Chrome이 정한 P-256 CA 규칙의 대상이 아니라는 뜻이다.
이는 두 글을 겹쳐 본 추론이다.
HN의 cesnja도 이 글을 들어 대응이 며칠 전의
공황과 달리 차분하다고 평했다.[^cesnja]

## 운영자 점검

### 확인할 대상과 방법

점검 대상은 서버가 내보내는 체인의 각 인증서와 그 체인이 닿는 루트다.
인증서마다 공개 키 알고리즘과 곡선을 읽는다.
OpenSSL의 첫 명령은 서버가 보내는 체인을 PEM으로 출력한다.
각 인증서를 `cert.pem` 같은 파일로 저장해 두 번째 명령으로 읽는다.

```bash
openssl s_client -connect example.com:443 -showcerts </dev/null
openssl x509 -in cert.pem -noout -subject -issuer -text |
  grep -E "Public Key Algorithm|ASN1 OID"
```

P-256은 OpenSSL에서 `prime256v1`이라는 이름으로 표시된다.
서버가 보내지 않는 루트의 키는 CA가 공개한 루트 인증서에서 본다.

### 해야 할 일

| 항목        | 내용                                                                   |
| ----------- | ---------------------------------------------------------------------- |
| CA 체인     | 체인 중 P-256 CA 키가 있으면 CA나 호스팅 업체에 교체 인증서를 요청한다 |
| 기한        | 교체 인증서 설치는 2027-03-15 전에 끝낸다                              |
| ACME 기본값 | ECDSA 인증서의 기본 요청을 384비트로 올린다                            |
| 서버 키     | P-256에서 다른 키로 옮길 일정을 잡는다                                 |
| 키 합의     | X25519MLKEM768 같은 하이브리드 ML-KEM을 켠다                           |
| 수동 구성   | 직접 묶은 중간 인증서와 기업 프록시를 따로 점검한다                    |

관리형 CDN이나 호스팅을 쓴다면 CA가 기본 체인을 바꿀 시점을
서비스에 문의해 기한 안에 맞는지 확인하는 편이 안전하다.

## 분석

### 서명을 먼저 건드리는 이유

Chrome이 키 합의가 아니라 CA 키의 서명을
겨냥한 것은 Google의 위협 모델과 맞는다.
Google은 암호화에 대한 위협은 오늘의 저장 공격으로 이미 있고,
서명에 대한 위협은 해독 가능한 양자 컴퓨터가
나오기 전까지 전환해야 하는 미래의 위협이라고 구분했다.[^g2029]
키 합의는 하이브리드 ML-KEM이 이미 널리 퍼져 있어서 Chrome 글도 권고에 그친다.
인증 쪽은 아직 표준 경로(MTC)가 완성되지 않았으므로
CA 키를 바꾸라는 요구가 전환을 재촉하는 수단이 된다.

### MTC가 놓인 자리

Chrome의 계획은 세 겹이다.
단기에는 P-256 CA 키를 치우고, 올해 말 이후로는 사설 PKI에서 ML-DSA X.509를
허용하며, 2027년에는 MTC 전용 루트 스토어를 연다.[^feb][^cqrp]
Chrome이 공개 웹용 post-quantum X.509를 받지 않겠다는
입장은 2월 글에서 처음부터 분명했다.
그래서 Let's Encrypt가 ML-DSA와 함께 MTC를
서둘러 준비하는 것도 같은 흐름 안에 있다.[^letsencrypt]

### 일정의 압축

P-256 CA 차단일인 2027년 3월 15일은 MTC 2단계(2027년 1분기)와 같은 분기에 있다.
Let's Encrypt의 MTC 일반 제공 목표(2027년 2월 초)는 그보다 먼저다.[^letsencrypt]
기존 CA 체인을 정리하는 일과 MTC 발급이 열리는 일이 몇 주 안에 겹치므로,
운영자는 두 변화를 한 일정에서 함께 다루게 된다.

## 비평

### 글은 P-256을 고른 이유를 말하지 않는다

Chrome 글은 포스트 퀀텀 암호화의 긴박성을 이유로 든다.
그런데 차단 대상은 ECDSA P-256 CA 키 하나다.
양자 컴퓨터 공격은 RSA와 다른 타원곡선에도 해당하므로,
왜 이 곡선만 정해졌는지는 글에 나오지 않는다.[^chrome]
Google의 2029년 글도 곡선을 언급하지 않는다.[^g2029]
HN의 usernomdeguerre는 글이 근본 원인을 밝히지 않는다며
최근 소식이 있었는지 물었고,[^usernomdeguerre]
izend는 같은 이름의 곡선인 secp256k1은 어떠냐고 물었다.[^izend]

crote는 루트 인증서가 깨져도 “지금 저장하고 나중에 복호화”하는
공격으로 이어지지 않고 당장의 중간자 공격만 가능하다고 짚었다.
그렇다면 3개월이라는 기한과 P-256에만 맞춘 초점이 양자 위협으로는
설명되지 않는다는 것이 그의 의문이다.[^crote]
Schneier의 글에는 “믿을 만한 출처”로부터 ECC P-256이
깨졌다는 말을 들었다는 추가가 붙어 있다.
세부는 모르며 “깨졌다”는 말은 암호학자들 사이의
정의로 쓴 것이라고 그는 덧붙였다.[^schneier]
OskarS는 무엇이 깨졌는지 NSA와 업계가 모호하게 돌려 말하지 말고
세부는 밝히지 않더라도 대상은 분명히 말해 달라고 요구했다.[^OskarS]
이 연결은 댓글 작성자들과 Schneier의 추정이고, Chrome 글에는 그런 내용이 없다.

bigfatkitten은 NSA가 2015년부터 국가안보시스템에서 secp256r1을 허용하지 않았고,
이전 Suite B에서는 SECRET 등급까지 쓸 수 있었다고 적었다.[^bigfatkitten]
이 곡선이 오래전부터 정부 쪽 허용 범위 밖이었다는 지적이어서,
Chrome의 “가급적 CNSA 1.0”이라는 말과 이어서 읽을 수 있다.

### MTC와 비브라우저 클라이언트

quotemstr는 Google이 PQC를 MTC에 묶어 막고 있다고 비판했다.
Chrome이 일반 X.509 형태의 post-quantum 인증서는 받지 않아 CA가 MTC만 발급하도록
만들고 있고, MTC는 인증 정보를 위한 별도의 JSON 데이터 공급이
필요해 브라우저가 아닌 클라이언트를 어렵게 한다는 것이다.[^quotemstr]
Chrome의 2월 글은 공개 웹용 X.509 post-quantum 인증서를 Root Store에 넣을
계획이 없다고 직접 밝히므로 이 지적의 앞부분은 사실에 닿아 있다.[^feb]
JJJollyjim은 standalone MTC는 클라이언트와 서버 모두에게 그대로 대체할 수 있다고
이해한다고 답하면서도, 운영자가 중간 인증서를 빠뜨리는
실수처럼 브라우저가 가려 주는 문제가 또 생길까 우려했다.[^JJJollyjim]
ketzu는 브라우저가 자기 인증서가 다른 용도로 쓰이는 것을 단점으로 보며,
그 견해가 CA 사고 이후 짧은 수명 같은 강제로 이어졌다고 설명했다.[^ketzu]
Chrome의 12월 글은 MTC의 형태나 비브라우저 사용에 대해 말하지 않는다.

### 기한의 길이

2026년 12월 4일에서 2027년 3월 15일까지는 약 석 달이다.
Chrome 글은 이 기한이 CA와 호스팅 업체가 대응하기에 충분한지 근거를 들지 않는다.
crote는 SHA-1에서 옮겨 갈 때 CA에 몇 해가 주어졌다고 비교했다.[^crote]
HN의 tgsovlerkhgsel은 256비트 ECDSA CA를 석 달 안에
퇴출하는 일 자체가 공황에 가깝다고 지적했다.[^tgsovlerkhgsel]
riedel은 위협 정보가 공식적으로 비공개 상태라면 다른 곳과 논의하기
어려우니 Chrome이 선의로 앞서 보여 주는 것일 수 있다고 옹호했다.[^riedel]
Lobste.rs의 freddyb는 이 글이 처음으로 구체적인 내용,
곧 날짜와 대상 키를 내놓았다고 평했다.[^freddyb]

## 인사이트

### 브라우저 정책이 암호 전환의 속도를 정한다

TLS 인증서에서 어떤 알고리즘이 쓰이는지는
표준 문서보다 브라우저 루트 프로그램의 신뢰 결정이 좌우한다.
Chrome이 3월 15일을 정하면 CA는 그 전에 발급 체인을 바꿔야 하고,
사이트 운영자는 CA를 따라간다.
Let's Encrypt가 같은 주에 MTC 일정을 앞당기고 기본 키 크기를 바꾸라고
권한 것은 그 압력의 모양을 보여 준다.[^letsencrypt]

### 운영자가 점검할 것은 체인의 키 알고리즘이다

사이트 운영자에게 필요한 일은 구체적이다.
서버가 내보내는 체인의 각 인증서가 P-256 CA 키로 서명되었는지 본다.
그렇다면 CA에 교체를 요청하고, ACME 클라이언트의 기본 키 유형을
P-384로 올리며, 서버 키 교체와 X25519MLKEM768 도입 일정을 잡는다.
날짜 이후에는 사용자가 경고 화면을 보게 된다.[^chrome]

### 설명이 짧을수록 추정이 자란다

Chrome 글은 이유를 적지 않았다.
그 틈에 P-256이 약해졌다는 추정이 댓글에서 퍼졌다.
OskarS의 요구처럼 대상은 밝히되 세부는 숨기는 공개가
가능하다면 오해를 줄이는 방법이 될 수 있다.[^OskarS]
반대로 공식 발표가 사유를 밝히지 않으면
사용자는 가장 급한 시나리오로 읽게 되어 대응의 비용이 커진다.

### 한 번의 전환이 아니라 세 번의 전환이다

사이트 운영자가 맞는 전환은 하나가 아니다.
2027년 3월에는 P-256 CA 체인을 바꿔야 하고,
2027년 초에는 MTC 발급과 ACME 클라이언트 지원이 열리며,
이후에는 MTC 전용 루트 스토어가 올라온다.[^feb][^letsencrypt]
각 단계가 요구하는 것이 다르므로,
3월의 교체를 한 번의 작업으로 끝내기보다 ACME 클라이언트와 키 유형을
자주 갱신할 수 있게 만들어 두는 쪽이 다음 단계에 덜 흔들린다.
Chrome이 ACME만 쓰는 흐름을 지향한다고 밝힌 것도 같은 방향의 신호다.[^feb]

---

[^chrome]: Google, [Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), 2026-12-03

[^feb]: Google, [Cultivating a robust and efficient quantum-safe HTTPS](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/), 2026-02-27

[^g2029]: Google, [Google’s timeline for PQC migration](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline/), 2026-03-25

[^cqrp]: Chrome Root Program, [Chrome Quantum-resistant Root Program - Testing Instructions](https://googlechrome.github.io/chromerootprogram/cqrp/testing/), 2026-12-03

[^schneier]: Schneier on Security, [NSA Urging Rapid Transition to Post-Quantum Cryptography](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), 2026-12-03

[^letsencrypt]: Let's Encrypt, [Cryptographic Algorithm Plans and Recommendations](https://letsencrypt.org/2026/12/03/crypto-algorithms), 2026-12-03

[^bearcatty]: <https://news.ycombinator.com/item?id=50757044>

[^cesnja]: <https://news.ycombinator.com/item?id=50757176>

[^crote]: <https://news.ycombinator.com/item?id=50757379>

[^OskarS]: <https://news.ycombinator.com/item?id=50757349>

[^quotemstr]: <https://news.ycombinator.com/item?id=50757179>

[^JJJollyjim]: <https://news.ycombinator.com/item?id=50757562>

[^ketzu]: <https://news.ycombinator.com/item?id=50757582>

[^tgsovlerkhgsel]: <https://news.ycombinator.com/item?id=50757440>

[^usernomdeguerre]: <https://news.ycombinator.com/item?id=50757147>

[^izend]: <https://news.ycombinator.com/item?id=50757108>

[^bigfatkitten]: <https://news.ycombinator.com/item?id=50757546>

[^riedel]: <https://news.ycombinator.com/item?id=50757410>

[^freddyb]: <https://lobste.rs/s/3ytu82/keeping_https_connections_safe_chrome#c_l4xytj>
