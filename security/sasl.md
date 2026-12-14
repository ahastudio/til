# SASL(Simple Authentication and Security Layer)

SASL은 연결 지향 프로토콜에 인증과 데이터 보안 서비스를
교체 가능한 메커니즘으로 붙이는 프레임워크이다.
2006년 6월 RFC 4422가 정의했고 RFC 2222를 대체한다.[^rfc4422]
아래에서 SASL의 구조, 인증 교환, 보안 계층(security layer),
대표 메커니즘, 프로토콜별 사용, 보안 고려 사항을 차례로 다룬다.

## 목차

- [개요](#개요)
  - [SASL이 푸는 문제](#sasl이-푸는-문제)
  - [프레임워크의 위치](#프레임워크의-위치)
  - [문서가 겨냥하는 독자](#문서가-겨냥하는-독자)
- [핵심 개념](#핵심-개념)
  - [프로토콜과 메커니즘](#프로토콜과-메커니즘)
  - [인증 신원과 권한 부여 신원](#인증-신원과-권한-부여-신원)
  - [메커니즘 이름](#메커니즘-이름)
- [인증 교환](#인증-교환)
  - [교환의 흐름](#교환의-흐름)
  - [초기 응답과 추가 데이터](#초기-응답과-추가-데이터)
  - [결과와 중단](#결과와-중단)
  - [여러 번의 인증](#여러-번의-인증)
- [보안 계층(security layer)](#보안-계층security-layer)
- [대표 메커니즘](#대표-메커니즘)
  - [PLAIN](#plain)
  - [SCRAM 계열](#scram-계열)
  - [SCRAM의 계산](#scram의-계산)
  - [채널 바인딩](#채널-바인딩)
  - [OAUTHBEARER](#oauthbearer)
  - [GSSAPI](#gssapi)
  - [EXTERNAL](#external)
  - [ANONYMOUS](#anonymous)
  - [DIGEST-MD5](#digest-md5)
  - [메커니즘 비교](#메커니즘-비교)
- [프로토콜별 사용](#프로토콜별-사용)
  - [SMTP](#smtp)
  - [IMAP](#imap)
  - [LDAP](#ldap)
  - [XMPP](#xmpp)
  - [Kafka](#kafka)
- [보안 고려 사항](#보안-고려-사항)
  - [협상 단계의 다운그레이드](#협상-단계의-다운그레이드)
  - [재생과 수동 공격](#재생과-수동-공격)
  - [절단 공격과 버퍼 크기](#절단-공격과-버퍼-크기)
  - [재키잉](#재키잉)
  - [문자열 준비](#문자열-준비)
- [구현에서의 선택](#구현에서의-선택)
- [한계](#한계)

## 개요

### SASL이 푸는 문제

SASL은 프로토콜과 메커니즘 사이에 구조화된 인터페이스를 둔다.
이 인터페이스 덕분에 새 프로토콜은 이미 있는
메커니즘을 설계 변경 없이 재사용하고, 이미 있는
프로토콜은 새 메커니즘을 설계 변경 없이 받아들인다.[^rfc4422]
SASL은 인증이 끝난 뒤 이어지는 프로토콜 교환을 보호하는
데이터 보안 계층(security layer)을 협상하는 규약도 함께 제공한다.[^rfc4422]

### 프레임워크의 위치

SMTP, LDAP, XMPP 같은 프로토콜이 위에 있고, EXTERNAL, GSSAPI,
PLAIN 같은 메커니즘이 아래에 있으며, SASL이 그 사이의 추상 계층이다.[^rfc4422]

```text
      SMTP    LDAP    XMPP   Other protocols ...
         \       |    |      /
          \      |    |     /
         SASL abstraction layer
          /      |    |     \
         /       |    |      \
  EXTERNAL   GSSAPI  PLAIN   Other mechanisms ...
```

이 계층이 메커니즘의 세부를 프로토콜에게 항상 숨기는 것은 아니다.
메커니즘마다 필요한 정보가 달라서, 어떤 것은 비밀번호를, 어떤 것은
영역(realm)을, 또 어떤 것은 Kerberos 티켓이나 인증서를 쓴다.[^rfc4422]

### 문서가 겨냥하는 독자

RFC 4422는 프로토콜 설계자, 메커니즘 설계자, 이 프로토콜을
구현하는 클라이언트와 서버 구현자를 독자로 삼는다.[^rfc4422]

## 핵심 개념

### 프로토콜과 메커니즘

SASL을 쓰려면 프로토콜은 메커니즘을 가리키는 방법,
메커니즘별 서버 챌린지(challenge)와 클라이언트 응답(response)을
주고받는 방법, 인증 결과를 알리는 방법을 제공해야 한다.[^rfc4422]
메커니즘은 서버 챌린지와 클라이언트 응답의 연쇄를 정의하고,
그 안에서 인증과 보안 계층 협상을 처리한다.[^rfc4422]
이 연쇄를 통해 메커니즘은 클라이언트를 서버에 인증하고,
서버를 클라이언트에 인증하고, 권한 부여 신원 문자열을
전달하고, 보안 계층을 협상할 수 있다.[^rfc4422]

### 인증 신원과 권한 부여 신원

SASL에는 두 가지 신원이 있다.
하나는 자격 증명에 딸린 인증 신원(authentication identity)이고, 다른 하나는
그 이름으로 행동하려는 권한 부여 신원(authorization identity)이다.[^rfc4422]

클라이언트는 자격 증명과, 선택적으로 요청하는 권한 부여 신원 문자열을 보낸다.
이 문자열이 없거나 비어 있으면
자격 증명에 딸린 신원으로 행동하겠다는 뜻이다.[^rfc4422]
서버는 자격 증명을 검증하고, 그 자격 증명에 연결된 신원이
요청한 권한 부여 신원으로 행동할 수 있는지도 검증한다.
둘 중 하나라도 실패하면 교환이 실패한다.[^rfc4422]

각 신원의 정확한 형식은 SASL의 범위 밖이다.
자격 증명의 형식은 메커니즘 명세가,
권한 부여 신원 문자열의 문법은 프로토콜 명세가 정한다.[^rfc4422]
권한 부여 신원 문자열은 NUL을 제외한 유니코드 문자의 열이다.[^rfc4422]

### 메커니즘 이름

메커니즘은 1자에서 20자의 문자열로 이름을 붙이며,
문자는 ASCII 대문자, 숫자, 하이픈, 밑줄만 쓴다.[^rfc4422]
이 20자 제한 때문에 `SCRAM-`, 해시 함수 이름, 선택적 `-PLUS`로 짓는
SCRAM 이름에는 9자 이하의 해시 이름만 쓸 수 있다.[^rfc5802]

## 인증 교환

### 교환의 흐름

클라이언트가 메커니즘 이름을 담아 인증을 요청하면 서버가 챌린지를 보내고
클라이언트가 응답하는 쌍이 한 번 이상 오간 뒤, 서버가 결과를 알린다.
챌린지와 응답의 내용은 메커니즘이,
이를 담는 메시지의 형태는 프로토콜이 정한다.[^rfc4422]
서버는 요청이나 응답을 받은 뒤 챌린지를 보내거나,
교환을 중단하거나, 결과를 알릴 수 있다.[^rfc4422]

메커니즘 협상은 프로토콜마다 다르다.
보통 서버가 지원하는 메커니즘을 알리면 클라이언트가 그중에서 지원하고
적합하다고 보는 가장 좋은 것을 고른다.
이 협상은 뒤따르는 인증 교환으로 보호되지 않으므로 다른 수단이 없으면
다운그레이드 공격(downgrade attack)에 노출된다.[^rfc4422]

### 초기 응답과 추가 데이터

일부 메커니즘은 클라이언트가 먼저 데이터를 보내도록 정한다.
프로토콜이 요청 메시지에 선택적 초기 응답 필드를 두고
클라이언트가 그 필드를 쓰면 왕복이 한 번 줄어든다.[^rfc4422]
필드가 없거나 쓰지 않으면 요청 뒤에 빈 챌린지가 오고
그다음에 초기 응답이 온다.[^rfc4422]

```text
C: Request authentication exchange + Initial response
   <additional challenge/response messages>
S: Outcome of authentication exchange
```

반대로 메커니즘이 성공 결과와 함께 서버의 추가 데이터를 보내도록 정하고
프로토콜의 결과 메시지가 이를 담을 필드를 가지면 왕복이 또 줄어든다.
이 필드를 쓰지 못하면 추가 데이터는 응답이 비어 있는 챌린지로 보내고,
그 응답을 받은 뒤에 서버가 성공을 알린다.[^rfc4422]
두 필드가 모두 있으면 왕복이 두 번 줄어든다.[^rfc4422]

### 결과와 중단

교환이 끝나면 서버가 결과를 알리고,
다음의 경우에는 결과가 성공이 아니다.[^rfc4422]
교환이 어떤 이유로든 실패한 경우, 자격 증명을 검증하지 못한 경우,
자격 증명에 신원을 연결하지 못한 경우, 권한 부여 신원 문자열의 형식이 틀린 경우,
인증 신원이 요청한 신원으로 행동할 수 없는 경우, 협상한 보안 계층이
적합하지 않은 경우, 서버가 어떤 이유로든 서비스를 제공하지 않으려는 경우이다.

결과가 성공이고 보안 계층이 협상되었으면 그 계층이 설치된다.
결과가 실패이거나 보안 계층이 협상되지 않았으면
기존 보안 상태가 그대로 남는다.[^rfc4422]
클라이언트와 서버는 계속하지 못하거나 계속하기를 원하지 않으면
교환을 중단할 수 있다.[^rfc4422]

### 여러 번의 인증

프로토콜 명세가 따로 허용하지 않는 한 한 프로토콜 세션에서
성공하는 SASL 인증은 한 번뿐이고, 이후의 시도는 실패한다.[^rfc4422]
여러 번을 허용하는 프로토콜에서도 보안 계층은 동시에 둘이 유효할 수 없다.
두 번째로 협상한 계층이 첫 번째를 대체하고,
두 번째에서 계층을 협상하지 않으면 원래 계층이 유지된다.[^rfc4422]

## 보안 계층(security layer)

보안 계층은 메커니즘이 제공하는 서비스이며,
대표적으로 데이터 무결성과 기밀성이 있다.
보안 계층을 제공하지 않는 메커니즘은
협상된 계층이 없는 것으로 취급한다.[^rfc4422]

협상된 계층은 서버가 결과를 알린 뒤, 클라이언트가 결과를 받은 때에
설치되며, 이후 프로토콜 데이터가 전송되기 전에 효력을 갖는다.
계층은 새로 협상된 계층이 설치되거나 연결이 닫힐 때까지 유지된다.[^rfc4422]

보호된 데이터는 버퍼 단위로 전송되고, 각 버퍼 앞에는
네트워크 바이트 순서의 4바이트 길이 필드가 붙는다.[^rfc4422]
버퍼가 상대가 기대하는 최대 크기를 넘으면
수신자는 공격의 징후일 수 있으므로 연결을 닫아야 한다.
계층이 보호된 버퍼를 만들지 못하거나 받은 버퍼를
해독하지 못하면 연결을 닫아야 한다.[^rfc4422]

## 대표 메커니즘

### PLAIN

PLAIN(RFC 4616)은 평문 사용자 이름과 비밀번호를 보내는 단순한 메커니즘이며,
하위 계층의 데이터 기밀성 서비스와 함께 쓰도록 만들어졌다.[^rfc4616]
메시지는 `[authzid] NUL authcid NUL passwd` 형태이고, 각 부분은 UTF-8이며
NUL은 구분자이므로 어느 부분에도 들어갈 수 없다.
서버는 각 부분을 255바이트까지 받을 수 있어야 한다.[^rfc4616]

PLAIN은 보안 계층을 제공하지 않고 자체로는 무결성도 기밀성도 주지 않는다.
따라서 충분한 데이터 보안, 보통 TLS가 있을 때에만 광고하고
사용하는 것이 기본이다.[^rfc4616]
PLAIN을 적용 가능한 인증 방식으로 지정하는 IETF 프로토콜 명세는
TLS 같은 강한 데이터 보안의 지원을 의무로 정해야 한다.[^rfc4616]

### SCRAM 계열

SCRAM(Salted Challenge Response Authentication Mechanism,
RFC 5802)은 TLS로 보호한 평문 비밀번호 전송이라는 널리 쓰이는 방식의
약점을 챌린지-응답 방식으로 보완하려는 메커니즘 계열이다.[^rfc5802]
이름은 `SCRAM-` 뒤에 해시 함수 이름을 붙이고, 서버가 채널 바인딩(channel
binding)을 지원할 때에 한해 `-PLUS` 접미사가 붙은 변형을 함께 알린다.[^rfc5802]
상호 운용을 위해 모든 SCRAM 클라이언트와
서버는 SCRAM-SHA-1을 구현해야 한다.[^rfc5802]

SCRAM-SHA-256과 SCRAM-SHA-256-PLUS는 RFC 7677이
SHA-1 대신 SHA-256을 쓰도록 같은 방식으로 정의했다.[^rfc7677]
서버가 알리는 해시 반복 횟수는 최소 4096 이상이어야 한다.[^rfc7677]

### SCRAM의 계산

서버는 사용자별로 솔트(salt), 반복 횟수 i, StoredKey, ServerKey를 가지고 있다.
클라이언트는 사용자 이름과 비밀번호로 다음 값을
계산해 ClientProof를 보낸다.[^rfc5802]

```text
SaltedPassword  := Hi(Normalize(password), salt, i)
ClientKey       := HMAC(SaltedPassword, "Client Key")
StoredKey       := H(ClientKey)
AuthMessage     := client-first-message-bare + "," +
                   server-first-message + "," +
                   client-final-message-without-proof
ClientSignature := HMAC(StoredKey, AuthMessage)
ClientProof     := ClientKey XOR ClientSignature
ServerKey       := HMAC(SaltedPassword, "Server Key")
ServerSignature := HMAC(ServerKey, AuthMessage)
```

`Hi()`는 HMAC를 쓰는 PBKDF2와 본질적으로 같다.[^rfc5802]
서버는 ClientSignature를 계산해 ClientProof와 XOR하면
ClientKey를 복원하고, 그 해시가 저장된 StoredKey와 같은지 검사한다.[^rfc5802]
교환 끝에서 서버가 ServerSignature를 보내고,
클라이언트가 이를 계산한 값과 비교해 서버를 인증한다.[^rfc5802]

교환은 네 메시지로 이루어진다.
클라이언트의 `client-first-message`는 채널 바인딩 지원 여부를 나타내는
GS2 헤더와 선택적 권한 부여 신원, 사용자 이름과 무작위 nonce를 담는다.
서버의 `server-first-message`는 사용자의 반복 횟수와 솔트에 자신의 nonce를 이어
붙여 보내고, 클라이언트의 `client-final-message`는 같은 nonce와 ClientProof를
보내며, 서버의 `server-final-message`가 교환을 마무리한다.[^rfc5802]
SCRAM은 클라이언트가 먼저 데이터를 보내는 메커니즘이고,
서버의 성공 결과와 함께 추가 데이터를 돌려준다.[^rfc5802]
SCRAM 계열은 보안 계층 협상을 포함하지 않으며
TLS나 SSH 같은 외부 보안 계층과 함께 쓰도록 만들어졌다.[^rfc5802]

```text
C: n,,n=user,r=fyko+d2lbbFgONRv9qkxdawL
S: r=fyko+d2lbbFgONRv9qkxdawL3rfcNHYJY1ZVvWVs7j,s=QSXCR+Q6sek8bf92,
   i=4096
C: c=biws,r=fyko+d2lbbFgONRv9qkxdawL3rfcNHYJY1ZVvWVs7j,
   p=v0X8v3Bz2T0CJGbJQyF0X+HI4Ts=
S: v=rmF9pqV8S7suAoZWja4dJRkFsKQ=
```

위는 RFC 5802가 사용자 `user`와
비밀번호 `pencil`로 보인 SCRAM-SHA-1 교환이다.[^rfc5802]
`r`은 nonce, `s`는 솔트, `i`는 반복 횟수,
`p`는 클라이언트 증명, `v`는 서버 서명이다.

### 채널 바인딩

채널 바인딩은 인증 교환을 그 아래의
TLS 같은 외부 채널에 묶는 기능이다.[^rfc5802]
SCRAM은 클라이언트의 첫 메시지에서 GS2 플래그로 채널 바인딩을 쓰지 않음,
지원하지만 쓰지 않음, 씀을 구분한다.[^rfc5802]
RFC 5802는 기본 채널 바인딩 유형으로 `tls-unique`를 정했다.[^rfc5802]
`tls-unique`는 확장 마스터 시크릿(extended master secret)이 없으면
triple handshake 취약점에 노출되는 것으로 밝혀졌고, RFC 9266은
TLS 1.3 이상의 기본 채널 바인딩을 새 유형 `tls-exporter`로 갱신했다.[^rfc9266]

### OAUTHBEARER

OAUTHBEARER(RFC 7628)는 OAuth로 얻은 자격 증명을 SASL로
HTTP가 아닌 프로토콜에 쓰게 해 주는 메커니즘이다.[^rfc7628]
클라이언트 응답은 GS2 헤더 뒤에 `0x01`로 구분한 키와 값 쌍이
이어지는 형태이며, 키와 값이 HTTP 헤더와 그 값을 대신한다.[^rfc7628]
이 메커니즘은 데이터 보안 계층을 제공하지 않아서,
인증 뒤의 메시지를 보호하려면 TLS 같은 수단이 필요하다.[^rfc7628]
필수 키 `auth`는 HTTP였다면 `Authorization` 헤더에 들어갈 내용이다.
선택 키로 접속한 호스트 이름을 담는 `host` 등이 있다.[^rfc7628]

```text
n,a=user@example.com,^A
host=server.example.com^A
port=143^A
auth=Bearer vF9dft4qmTc2Nvb3RlckBhbHRhdmlzdGEuY29tCg==^A^A
```

토큰이 틀렸으면 서버는 오류 메시지를 JSON으로 보낸다.
이 메시지에는 인증 오류 코드 `status`가 필수이고
`scope`와 `openid-configuration` 같은 선택 필드가 있다.[^rfc7628]
이때 클라이언트는 단일 `0x01`로 된 더미 응답을 보내야 하고,
서버가 그 뒤에 인증을 실패시킨다.[^rfc7628]

### GSSAPI

GSSAPI 메커니즘은 GSS-API의 Kerberos V5를
SASL에서 쓰는 방법이며 RFC 4752가 정의한다.
RFC 4752는 RFC 2222의 7.2절을 대체하고,
보안 계층에 관한 절을 따로 둔다.[^rfc4752]

### EXTERNAL

EXTERNAL은 RFC 4422의 부록 A가 정의한 메커니즘이다.
SASL 교환 바깥의 수단, 예를 들어 IPsec이나 TLS가
이미 만든 자격 증명을 서버가 쓰도록 클라이언트가 요청한다.
사전 합의가 없으면 클라이언트는 서버가 어떤 외부 수단을 썼는지,
자격 증명이 어떤 형식인지 가정할 수 없다.[^rfc4422]
EXTERNAL은 보안 계층을 제공하지 않고,
클라이언트가 먼저 권한 부여 신원 문자열을 보낸다.
이 문자열은 비워 둘 수 있다.[^rfc4422]

### ANONYMOUS

ANONYMOUS(RFC 4505)는 익명 접근을 허용하는 서비스를 위한 메커니즘이다.
전통적으로는 사용자 이름 `anonymous`와 이메일 같은 추적 정보를
비밀번호로 쓰는 평문 방식이었는데, 새 IETF 프로토콜은 평문 로그인 명령을
허용하지 않으므로 SASL 안에서 익명 로그인을 하는 새 방법이 필요했다.[^rfc4505]
ANONYMOUS는 보안 계층을 제공하지 않는다.[^rfc4505]

### DIGEST-MD5

DIGEST-MD5는 RFC 6331이 문제를 설명하고 IANA 레지스트리에서 폐기(OBSOLETE)로
표시했으며, 이를 정의한 RFC 2831은 Historic 상태가 되었다.[^rfc6331]
RFC 2222의 KERBEROS_IV와 SKEY도 RFC 4422에서 폐기된 것으로 본다.[^rfc4422]

### 메커니즘 비교

| 메커니즘                   | 보안 계층           | 비밀번호 전송                            | 정의               |
| -------------------------- | ------------------- | ---------------------------------------- | ------------------ |
| PLAIN                      | 없음                | 평문이므로 TLS 같은 하위 보호가 필요하다 | RFC 4616           |
| SCRAM-SHA-1, SCRAM-SHA-256 | 없음                | 비밀번호를 보내지 않고 증명을 보낸다     | RFC 5802, RFC 7677 |
| OAUTHBEARER                | 없음                | 비밀번호 대신 OAuth 토큰을 보낸다        | RFC 7628           |
| GSSAPI                     | 메커니즘이 협상한다 | Kerberos 티켓을 쓴다                     | RFC 4752           |
| EXTERNAL                   | 없음                | 외부 수단의 자격 증명을 쓴다             | RFC 4422           |
| ANONYMOUS                  | 없음                | 비밀번호 없이 익명으로 접근한다          | RFC 4505           |
| DIGEST-MD5                 | 폐기됨              | 폐기됨                                   | RFC 2831, RFC 6331 |

## 프로토콜별 사용

### SMTP

SMTP는 RFC 4954의 `AUTH` 확장으로 SASL을 쓴다.
`EHLO` 응답의 `AUTH` 키워드가 쓸 수 있는 메커니즘 이름을 공백으로 나열하고,
`STARTTLS` 뒤에는 이 목록이 바뀔 수 있다.[^rfc4954]
`AUTH 메커니즘 [초기응답]` 명령으로 교환을 시작하며, 서버 챌린지는
`334` 응답이고, 성공은 `235`, 실패는 보통 `535`이다.[^rfc4954]
한 세션에서 성공한 AUTH 뒤에는 AUTH를 더 받을 수 없다.[^rfc4954]

```text
C: EHLO client.example.com
S: 250-smtp.example.com Hello client.example.com
S: 250 AUTH GSSAPI DIGEST-MD5 PLAIN
C: AUTH PLAIN dGVzdAB0ZXN0ADEyMzQ=
S: 235 2.7.0 Authentication successful
```

위는 TLS 아래에서 초기 응답으로 PLAIN을 쓰는 RFC 4954의 예이다.[^rfc4954]
`dGVzdAB0ZXN0ADEyMzQ=`는 `test NUL test NUL 1234`를 base64로 인코딩한 값이다.

### IMAP

IMAP은 `AUTHENTICATE` 명령으로 SASL을 쓴다.
RFC 4959가 정의한 `SASL-IR` 확장은 `AUTHENTICATE`에 초기 응답 인자를
허용해 SASL을 쓸 때 시작에서 한 번의 왕복을 줄인다.
서버가 `CAPABILITY`에 `SASL-IR`을 광고하면 이 확장을 쓸 수 있다.[^rfc4959]

```text
C: C01 CAPABILITY
S: * CAPABILITY IMAP4rev1 SASL-IR AUTH=PLAIN
S: C01 OK Completed
C: A01 AUTHENTICATE PLAIN dGVzdAB0ZXN0AHRlc3Q=
S: A01 OK Success (tls protection)
```

### LDAP

LDAP의 `BindRequest`는 `authentication` 필드가 `sasl [3]`일 때 `mechanism`과
선택적 `credentials`를 담는 `SaslCredentials`를 쓴다.[^rfc4511]
일부 SASL 메커니즘은 클라이언트가 `BindRequest`를 여러 번 보내야 하고,
서버는 결과 코드 `saslBindInProgress(14)`로
클라이언트가 추가 동작을 해야 함을 알린다.[^rfc4511]
다단계 `Bind` 도중에는 두 `Bind` 요청 사이에
다른 연산을 호출할 수 없다.[^rfc4511]

### XMPP

RFC 6120은 인증만 할 때 서버와 클라이언트가 SCRAM,
특히 SCRAM-SHA-1과 SCRAM-SHA-1-PLUS 변형을 지원해야 한다고 정한다.
이 변형들은 XMPP의 비밀번호 기반 인증에서
필수 구현이던 DIGEST-MD5를 대체했다.[^rfc6120]
TLS로 스트림을 먼저 보호한 뒤 SASL을 시작하고
채널 바인딩도 적용하는 것이 권장된다.[^rfc6120]

### Kafka

Apache Kafka는 SASL 메커니즘으로 GSSAPI(Kerberos), PLAIN,
SCRAM-SHA-256, SCRAM-SHA-512, OAUTHBEARER를 지원한다.[^kafka]
SASL_SSL 리스너를 쓰면 SSL도 함께 설정해야 한다.
Kafka 문서는 SASL/PLAIN이 TLS와 함께 쓰이는
단순한 사용자 이름과 비밀번호 방식이라고 설명한다.[^kafka]

## 보안 고려 사항

### 협상 단계의 다운그레이드

SASL 프레임워크는 다운그레이드 공격에 취약하다.[^rfc4422]
능동 공격자는 서버가 광고한 메커니즘 목록이나 클라이언트가
광고한 보안 기능 목록을 바꿔 상대가 가장 약한 보안 서비스를 쓰게 만들 수 있다.
이를 막으려면 구현은 최소 보안 요건을 충족하지 못하는 메커니즘이나 기능을
광고하지 않고, 그런 교환을 시작하거나 이어 가지 않으며,
끝난 교환이 요건을 충족하는지 확인해야 한다.[^rfc4422]

탐지 방법도 있다.
클라이언트는 인증 교환 전과 무결성 보호가 있는 보안 계층이
설치된 후에 서버의 메커니즘 목록을 각각 얻는다.
뒤의 목록에 앞의 목록에 없던 더 강한 메커니즘이 있으면
앞의 목록이 변조되었다고 보고 연결을 닫아야 한다.[^rfc4422]
SASL 협상에서 메커니즘 선택은 평문으로 이루어지고
공격자가 바꿀 수 있으므로, 새 메커니즘은 이름이나 챌린지를 바꿔서
약한 인증을 얻지 못하게 설계해야 한다.[^rfc4422]

### 재생과 수동 공격

일부 메커니즘은 TLS 같은 외부 데이터 보안 서비스가 없으면
재생 공격(replay attack)을 받을 수 있다.[^rfc4422]
많은 메커니즘이 보호되지 않은 자격 증명의 도청, 그리고 보호된 자격 증명에
대한 온라인과 오프라인 사전 공격 같은 수동 공격에 노출된다.[^rfc4422]
그래서 TLS 같은 외부 보호가 중요하며, 메커니즘이 인증 교환이나 프로토콜 데이터에
충분한 무결성과 기밀성을 주지 못할 때 특히 그렇다.[^rfc4422]

### 절단 공격과 버퍼 크기

대부분의 SASL 보안 계층은 절단 공격(truncation attack)을 스스로 막지 못한다.
능동 공격자가 세션을 닫아 무결성이
보호된 데이터 스트림을 잘라 한쪽에 부당한 이득을 주는 공격이다.
연결 지향 응용 프로토콜은 각 정보 교환에 명확한 최종 결과를 두고
세션에 무결성 보호된 정상 종료 절차를 두면 막을 수 있다.[^rfc4422]
수신자는 버퍼 크기 필드가 가리키는 만큼의
메모리를 무심코 할당하면 안 된다.[^rfc4422]

### 재키잉

보안 계층의 안전하거나 허용된 수명은 유한하며,
키는 쓸수록 시간이 지날수록 약해진다.
SASL 프레임워크는 재키잉(re-keying)을 제공하지 않고
일부 메커니즘이 제공할 수 있다.
메커니즘이 제공하지 않으면 구현은 같은 신원으로 재인증해서
만료되었거나 곧 만료될 보안 계층을 대체해야 하며,
이는 응용 프로토콜의 재인증 지원을 요구한다.[^rfc4422]

### 문자열 준비

PLAIN은 사용자 이름과 비밀번호의 비교를 위해 SASLprep 사용을
권장하지만 필수로 하지는 않는다.[^rfc4616]
RFC 8265는 사용자 이름과 비밀번호 같은 국제화 문자열의 준비,
적용, 비교를 정하며, 역사적 전신이 SASLprep이다.[^rfc8265]
SCRAM은 비밀번호와 사용자 이름을 UTF-8로 인코딩하라고 요구하며,
정규화 형식 C와 KC가 다른 코드 포인트, 예를 들어 U+00BD와 U+00B4를 쓰는
사용자 이름과 비밀번호로 시험 사례를 만들라고 권한다.[^rfc5802]

## 구현에서의 선택

| 상황                                   | 쓸 수 있는 메커니즘  | 근거                                                                         |
| -------------------------------------- | -------------------- | ---------------------------------------------------------------------------- |
| TLS 위에서 비밀번호 인증이 필요하다    | PLAIN                | PLAIN은 TLS 같은 데이터 보안이 있을 때에만 쓰도록 명세가 요구한다.[^rfc4616] |
| 비밀번호를 평문으로 보내지 않으려 한다 | SCRAM-SHA-256        | SCRAM은 챌린지-응답이며 서버가 평문을 저장하지 않는다.[^rfc5802][^rfc7677]   |
| TLS 연결에 인증을 묶으려 한다          | SCRAM의 `-PLUS` 변형 | 서버가 채널 바인딩을 지원할 때 `-PLUS`를 알린다.[^rfc5802]                   |
| OAuth 토큰으로 접근한다                | OAUTHBEARER          | 토큰을 SASL로 HTTP 외 프로토콜에 쓰게 한다.[^rfc7628]                        |
| Kerberos 환경이다                      | GSSAPI               | Kerberos V5를 SASL에서 쓰는 방법이다.[^rfc4752]                              |
| TLS 클라이언트 인증서를 신원으로 쓴다  | EXTERNAL             | 교환 바깥에서 만든 자격 증명을 서버가 쓴다.[^rfc4422]                        |

## 한계

SASL은 메커니즘과 프로토콜을 이어 주는 틀이어서
안전성은 고른 메커니즘과 하위 보호에 달려 있다.
RFC 4422가 스스로 밝히듯 기존 메커니즘 다수가 수동과 능동 공격에서 인증 교환을
충분히 보호하지 못하고 보안 계층을 제공하지 않는다.[^rfc4422]
메커니즘 이름과 협상은 인증 교환 밖이라 보호되지 않으며,
이를 막으려면 TLS 같은 외부 서비스나 협상 목록의 재확인이 필요하다.[^rfc4422]
신원의 정확한 형식과 인증 신원이 권한 부여 신원으로 행동할 수 있는지에
대한 정책은 SASL의 범위가 아니어서 서버 구현이 따로 정해야 한다.[^rfc4422]

---

[^rfc4422]: [RFC 4422: Simple Authentication and Security Layer (SASL)](https://www.rfc-editor.org/rfc/rfc4422)

[^rfc4616]: [RFC 4616: The PLAIN Simple Authentication and Security Layer (SASL) Mechanism](https://www.rfc-editor.org/rfc/rfc4616)

[^rfc5802]: [RFC 5802: Salted Challenge Response Authentication Mechanism (SCRAM) SASL and GSS-API Mechanisms](https://www.rfc-editor.org/rfc/rfc5802)

[^rfc7677]: [RFC 7677: SCRAM-SHA-256 and SCRAM-SHA-256-PLUS Simple Authentication and Security Layer (SASL) Mechanisms](https://www.rfc-editor.org/rfc/rfc7677)

[^rfc7628]: [RFC 7628: A Set of Simple Authentication and Security Layer (SASL) Mechanisms for OAuth](https://www.rfc-editor.org/rfc/rfc7628)

[^rfc4752]: [RFC 4752: The Kerberos V5 (“GSSAPI”) Simple Authentication and Security Layer (SASL) Mechanism](https://www.rfc-editor.org/rfc/rfc4752)

[^rfc4505]: [RFC 4505: Anonymous Simple Authentication and Security Layer (SASL) Mechanism](https://www.rfc-editor.org/rfc/rfc4505)

[^rfc6331]: [RFC 6331: Moving DIGEST-MD5 to Historic](https://www.rfc-editor.org/rfc/rfc6331)

[^rfc9266]: [RFC 9266: Channel Bindings for TLS 1.3](https://www.rfc-editor.org/rfc/rfc9266)

[^rfc8265]: [RFC 8265: Preparation, Enforcement, and Comparison of Internationalized Strings Representing Usernames and Passwords](https://www.rfc-editor.org/rfc/rfc8265)

[^rfc4954]: [RFC 4954: SMTP Service Extension for Authentication](https://www.rfc-editor.org/rfc/rfc4954)

[^rfc4959]: [RFC 4959: IMAP Extension for Simple Authentication and Security Layer (SASL) Initial Client Response](https://www.rfc-editor.org/rfc/rfc4959)

[^rfc4511]: [RFC 4511: Lightweight Directory Access Protocol (LDAP): The Protocol](https://www.rfc-editor.org/rfc/rfc4511)

[^rfc6120]: [RFC 6120: Extensible Messaging and Presence Protocol (XMPP): Core](https://www.rfc-editor.org/rfc/rfc6120)

[^kafka]: [Authentication using SASL | Apache Kafka](https://kafka.apache.org/42/security/authentication-using-sasl/)
