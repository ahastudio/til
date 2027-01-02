# localhost 하위 도메인

원문: [localhost has automatic subdomains](https://charemza.name/blog/posts/development/tips/subdomains-of-localhost/)

HN 토론: <https://news.ycombinator.com/item?id=51146184> (705점, 148개 댓글)

GN 토론: <https://news.hada.io/topic?id=40144>

## 요약

Michal Charemza는 2027년 1월 1일 글에서 `localhost` 앞에
이름을 붙여도 `127.0.0.1`로 해석된다는 점을 소개한다.
`anything.localhost`는 물론
`many.nested.subdomains.localhost`처럼 여러 단계도 된다.
여러 도메인이 필요한 웹 앱을 개발할 때 `/etc/hosts`를 고치지 않아도 되고,
브라우저가 HTTPS 없이도 안전한 것으로 취급한다는 것이 저자의 설명이다.

실제로 쓰려면 세 가지를 따로 봐야 한다.

| 단계      | 질문                           | 담당                       |
| --------- | ------------------------------ | -------------------------- |
| 이름 해석 | 이 이름이 내 컴퓨터로 풀리는가 | 브라우저, client, resolver |
| 연결      | 어느 port의 앱으로 보내는가    | reverse proxy              |
| 신뢰      | HTTPS 인증서를 믿는가          | local CA와 trust store     |

`.localhost`가 덜어 주는 것은 첫 단계뿐이다.

## 이름 해석

### 표준의 요구

RFC 6761은 `localhost.`와 그 아래의 모든 이름을 특수 용도로 둔다.[^rfc]

| 대상                | 요구                                      | 수준         |
| ------------------- | ----------------------------------------- | ------------ |
| 응용 software       | 특별히 취급하거나 해석 API에 그대로 넘김  | `MAY`        |
| 해석 API와 library  | 항상 loopback 주소를 반환                 | `SHOULD`     |
| 해석 API와 library  | 설정된 caching DNS server에 질의하지 않음 | `SHOULD NOT` |
| caching DNS server  | 즉시 loopback 주소로 응답                 | `SHOULD`     |
| registry, registrar | 일반적인 방식의 등록을 받지 않음          | `MUST NOT`   |

이름을 해석하는 쪽의 요구가 `MUST`가 아니므로 구현마다 결과가 다를 수 있다.
예약 이름 전체의 규칙은
[특수 용도 domain 이름](special-use-domain-names.md) 노트에 있다.

### 해석이 일어나는 위치

```mermaid
flowchart LR
    A[foo.localhost] --> B{client가<br>직접 처리하는가}
    B -->|예| L[127.0.0.1 또는 ::1]
    B -->|아니오| C{OS resolver가<br>처리하는가}
    C -->|예| L
    C -->|아니오| D[DNS server 질의]
```

simonw는 curl, Firefox, Chrome이 이 규칙을 자체 구현하며,
Safari 쪽은 2025년 9월의 macOS 26 Tahoe부터라고 설명했다.[^simonw]
the_mitsuhiko도 브라우저는 10년 가까이 지원했지만
Mac과 Safari는 2025년 말 무렵부터라고 말했다.[^the_mitsuhiko]
klkvsk는 동작하더라도 대개 운영체제가
아니라 브라우저가 처리하는 것이라고 지적했다.[^klkvsk]

## 환경별 지원

### 보고된 결과

| 환경                                 | 보고                                 |
| ------------------------------------ | ------------------------------------ |
| Chrome, Firefox, curl                | 동작[^omoikane]                      |
| Lynx, wget                           | 동작하지 않음[^omoikane]             |
| systemd-resolved                     | 지원한다는 답[^pwdiss]               |
| glibc, musl, NetBSD C library 기본값 | RFC의 요구를 구현하지 않음[^JdeBP]   |
| JVM, JRE                             | 지원하지 않음[^dmarinus]             |
| Windows                              | 동작한다는 보고[^superjan]           |
| macOS, Debian 13.8, Windows 10 22H2  | 동작하지 않았다는 보고[^mschuster91] |

표의 항목은 Hacker News 댓글의 개별 보고이며 서로 어긋나는 것도 있다.
rascul은 glibc에서도 동작하는 것으로 보인다고 했고,[^rascul]
JdeBP는 그런 환경에는 systemd의 NSS module 같은 것이
더해졌을 가능성이 크다고 설명했다.[^JdeBP]
savef는 mschuster91과 같은 macOS 버전에서 동작한다고 답했다.[^savef]
sjamaan은 CI에서 다른 DNS server와 resolver를 써야 했다.[^sjamaan]

[특수 용도 domain 이름](special-use-domain-names.md) 노트에는
macOS 26.4의 `getaddrinfo`에서 `foo.localhost`와
`a.b.localhost`가 `127.0.0.1`과 `::1`로 풀린 결과가 있다.

### 내 환경에서 확인하는 방법

브라우저나 curl에서 열린다는 것은 그 프로그램이 처리한다는 뜻일 수 있다.
서버 process가 쓰는 해석 경로를 따로 확인해야 한다.

```bash
# macOS의 system resolver
dscacheutil -q host -a name foo.localhost

# Linux의 NSS 경로
getent hosts foo.localhost

# Python의 getaddrinfo
python3 -c 'import socket; print(socket.getaddrinfo("foo.localhost", 80))'
```

container 안, CI, 팀원의 다른 운영체제에서도 같은 확인이 필요하다.

## 이름에서 앱까지

### 요청 경로

하위 도메인은 port를 대신하지 못한다.
`app.localhost`와 `api.localhost`는 모두 같은 loopback 주소로 풀린다.
host 이름을 보고 port를 고르는 reverse proxy가 있어야 한다.[^drdexebtjl]

```mermaid
flowchart LR
    B[브라우저] -->|app.localhost| P[reverse proxy<br>80, 443]
    B -->|api.localhost| P
    P -->|Host: app.localhost| A[앱 :3000]
    P -->|Host: api.localhost| C[API :8000]
```

HTTP가 아닌 protocol은 접속한 이름을 server에 전달하는
방식이 있어야 같은 구성을 만들 수 있다.[^drdexebtjl]

### 도구 비교

| 도구                                | 이름 연결             | HTTPS 인증서     |
| ----------------------------------- | --------------------- | ---------------- |
| Caddy                               | Caddyfile에 직접 적기 | 자체 local CA    |
| [Portless](../nodejs/portless.md)   | 앱 실행 시 자동 등록  | 자체 local CA    |
| [localias](../security/localias.md) | YAML에 이름과 port    | Caddy의 local CA |
| nginx                               | 설정 파일에 직접 적기 | 별도로 준비      |

### Caddy

Caddy는 `.localhost` 이름을 로컬 host로 보고
자체 local CA로 서명한 인증서로 HTTPS를 제공한다.[^caddy]

```caddyfile
app.localhost {
	reverse_proxy 127.0.0.1:3000
}

api.localhost {
	reverse_proxy 127.0.0.1:8000
}
```

처음에 root 인증서를 system trust store에 설치하려 하며,
권한이 없으면 password를 묻는다.[^caddy]
실패하면 `caddy trust`로 다시 설치하고 `caddy untrust`로 지운다.[^caddy]
container 안이나 권한 없는 service에서는 자동 설치가 보장되지 않는다.[^caddy]
0xbadcafebee는 Caddy를 `127.0.0.1`의 한 port에 띄우고 `myapp.localhost:port`로
접속하면 설정 하나로 관리할 수 있다고 권했다.[^0xbadcafebee]

### Portless

Portless는 개발 server마다 비어 있는 port를 주고,
local reverse proxy가 host 이름을 보고 요청을 넘긴다.[^portless]

```json
{ "scripts": { "dev": "portless run next dev" } }
```

- 실행하면 `https://myapp.localhost` 같은 주소가 생긴다.[^portless]
- 연결된 Git worktree에는 branch를 구분하는 이름을 준다.[^portless]
- 떠 있는 service는 `portless alias`로 붙인다.[^portless-commands]
- `portless compose up`은 Compose service마다 주소를
만든다.[^portless-commands]
- 이름이 풀리지 않으면 `portless hosts sync`를 안내한다.[^portless]

coding agent가 `localhost:3000`을 추측해 엉뚱한 앱에
접속하는 문제에도 고정된 이름이 도움이 된다.

### localias

[localias](../security/localias.md)는 내부에서 Caddy를 쓰면서
`/etc/hosts`도 함께 갱신한다.
프로그램의 자체 처리에 기대지 않으므로 `curl`과 script에서도 같은 이름을 쓴다.
대신 `/etc/hosts` 수정에 상승된 권한이 필요하다.

### nginx

이미 nginx를 쓴다면 설정 파일 하나에 이름과 port를 연결할 수 있다.[^t0mek]

## 브라우저가 보는 경계

### secure context

브라우저의 secure context 규칙에서 `localhost` 계열 주소는
HTTP여도 신뢰할 수 있는 origin으로 다룬다.[^mdn]
HTTPS가 있어야 쓰는 API를 local에서 시험할 수 있다.
다만 production과 같은 조건은 아니다.
인증서 검증, mixed content, `Secure` cookie와 관련된 동작까지
맞추려면 [개발 환경의 HTTPS](../security/https-in-development.md)처럼
실제 HTTPS를 구성하는 편이 낫다.

### origin과 cookie

| 비교                                            | origin | cookie        |
| ----------------------------------------------- | ------ | ------------- |
| `localhost:3000`과 `localhost:8000`             | 다름   | 공유됨        |
| `app.localhost`와 `api.localhost` (host cookie) | 다름   | 공유되지 않음 |

PhilipRoman은 port가 달라도 cookie가 공유돼 switch 관리 화면에
접속하지 못한 경험을 전했다.[^PhilipRoman]
austin-cheney는 결함이 아니라 cookie의 범위 규칙이라고
반박했고,[^austin] sandeepkd는 규칙대로라도 여러 service를
local에서 돌릴 때는 혼란스럽다고 했다.[^sandeepkd]
8by3은 agent로 프로젝트 10개를 돌리다 cookie
header 크기 제한을 넘겨 이름을 나눠야 했다.[^8by3]
이름을 나누더라도 cookie에 `Domain` 속성을 넓게 주면 격리가 약해진다.

## 대안이 필요한 경우

### OAuth redirect

qntmfred는 Google OAuth 콘솔이 redirect URI의 최상위 도메인으로
`.localhost`를 받지 않아 `projectname.lvh.me`를 쓴다고 했다.[^qntmfred]

### 앱마다 다른 loopback 주소

port까지 같게 두려면 `127.0.0.2` 같은 다른 loopback 주소를 쓸 수 있다.
macOS는 기본으로 `127.0.0.1`만 설정하므로
`sudo ifconfig lo0 alias 127.0.0.2 up`으로 추가해야 한다.[^portless-commands]

### container

container 안의 `127.0.0.1`은 그 container 자신이다.
host나 다른 container의 앱은 `.localhost`가
아닌 service 이름이나 host 주소로 불러야 한다.
kevin_nisbet은 worktree마다 container를 두고
OrbStack의 container 도메인으로 접속한다고 했다.[^kevin_nisbet]

### 선택 기준

| 필요                               | 선택                                |
| ---------------------------------- | ----------------------------------- |
| 브라우저 중심의 개발               | `.localhost`와 reverse proxy        |
| 모든 client에서 같은 이름          | `/etc/hosts` 또는 localias          |
| 외부 service가 `.localhost`를 거절 | `lvh.me` 같은 loopback DNS 이름     |
| 팀이 같은 private CA를 써야 함     | [lcl.host](../security/lcl-host.md) |
| 충돌 없는 시험용 이름              | `.test`와 local DNS                 |

공개 DNS 이름을 쓰는 방식은 DNS 응답에 의존한다.
apitman은 Google Wi-Fi가 DNS rebinding을 막으려고
이런 응답을 차단한다고 했다.[^apitman]

## 문제 해결

| 증상                          | 의심할 원인                   | 조치                            |
| ----------------------------- | ----------------------------- | ------------------------------- |
| 브라우저만 되고 server는 실패 | resolver가 규칙을 구현 안 함  | `/etc/hosts`에 이름 추가        |
| 이름은 풀리는데 다른 앱이 뜸  | port나 proxy 설정 불일치      | `Host`별 전달 대상 확인         |
| 인증서 경고                   | local CA를 신뢰하지 않음      | `caddy trust` 등으로 설치       |
| container에서 접속 실패       | loopback이 container를 가리킴 | service 이름이나 host 주소 사용 |
| 로그인이 계속 풀림            | 같은 host의 cookie 충돌       | 앱마다 이름 분리                |

## 비평

원문은 알아 두면 바로 쓸 수 있는 동작을 짧게 전달한다.
다만 “모두 해석된다”는 설명에는 어떤 운영체제와 프로그램에서 확인했는지가 없다.
댓글의 보고가 환경마다 갈리므로, `.localhost`는 브라우저 중심의
local 개발에는 편리해도 이식성 있는 전제로 삼기는 어렵다.

CMay는 이름 조회가 외부 DNS server로 나가
local 프로젝트 이름이 드러날 수 있다며 사용을 말렸다.[^CMay]
RFC 6761은 이런 질의를 보내지 말라고 권고하지만,[^rfc]
권고를 따르지 않는 환경에서는 우려가 남는다.

---

[^rfc]: [RFC 6761: Special-Use Domain Names](https://www.rfc-editor.org/rfc/rfc6761)

[^mdn]: [Secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts)

[^caddy]: [Automatic HTTPS](https://caddyserver.com/docs/automatic-https)

[^portless]: [Portless README](https://github.com/vercel-labs/portless)

[^portless-commands]: [Portless Commands](https://portless.sh/commands)

[^simonw]: <https://news.ycombinator.com/item?id=51149170>

[^the_mitsuhiko]: <https://news.ycombinator.com/item?id=51147161>

[^klkvsk]: <https://news.ycombinator.com/item?id=51146663>

[^omoikane]: <https://news.ycombinator.com/item?id=51148582>

[^pwdiss]: <https://news.ycombinator.com/item?id=51149076>

[^JdeBP]: <https://news.ycombinator.com/item?id=51149448>

[^dmarinus]: <https://news.ycombinator.com/item?id=51146674>

[^superjan]: <https://news.ycombinator.com/item?id=51149552>

[^mschuster91]: <https://news.ycombinator.com/item?id=51147607>

[^rascul]: <https://news.ycombinator.com/item?id=51147445>

[^savef]: <https://news.ycombinator.com/item?id=51147907>

[^sjamaan]: <https://news.ycombinator.com/item?id=51146720>

[^drdexebtjl]: <https://news.ycombinator.com/item?id=51151480>

[^0xbadcafebee]: <https://news.ycombinator.com/item?id=51148242>

[^t0mek]: <https://news.ycombinator.com/item?id=51146864>

[^PhilipRoman]: <https://news.ycombinator.com/item?id=51147341>

[^austin]: <https://news.ycombinator.com/item?id=51147565>

[^sandeepkd]: <https://news.ycombinator.com/item?id=51150597>

[^8by3]: <https://news.ycombinator.com/item?id=51150610>

[^qntmfred]: <https://news.ycombinator.com/item?id=51146919>

[^kevin_nisbet]: <https://news.ycombinator.com/item?id=51148702>

[^apitman]: <https://news.ycombinator.com/item?id=51150497>

[^CMay]: <https://news.ycombinator.com/item?id=51147567>
