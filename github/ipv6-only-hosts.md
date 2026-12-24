# IPv6 전용 서버에서 GitHub 쓰기

원문: [Using GitHub from IPv6-only hosts](https://bitblueten.de/posts/2026-01-24-github-ipv6/)

HN 토론: <https://news.ycombinator.com/item?id=51019417> (146점, 65개 댓글)

## 요약

블로그 Bitblüten에 2026년 1월 24일에 실리고 12월 20일에 고쳐진 글이다.
GitHub는 아직 IPv6로 접속할 수 없어서,
IPv4 주소가 없는 서버에서는 `git clone`이 오류도 없이 멈춘다.
글쓴이는 실제로 써 본 우회 방법 네 가지를 정리했다.

12월의 수정은 공용 proxy 하나가 문을 닫은 뒤에 이루어졌다.
운영자는 DoS 공격 때문에 HTTPS proxy를 중단했다고 밝혔다.
무료 우회로는 언제든 사라질 수 있다는 점이 글 안에서 이미 증명된 셈이다.

## 방법 비교

| 방법            | 경로                                       | 되는 범위                   | 부담                              |
| --------------- | ------------------------------------------ | --------------------------- | --------------------------------- |
| 중계 서버       | `/etc/hosts`에서 GitHub를 중계 주소로 지정 | githubv6.com은 git 접속만   | 개인이 운영하는 서비스에 의존     |
| NAT64와 DNS64   | IPv6 주소로 바꾸어 준 뒤 IPv4로 전달       | IPv4만 있는 대부분의 사이트 | 공용 서버의 가동 여부에 좌우됨    |
| Tor             | 출구 서버가 IPv4로 접속                    | git과 HTTPS                 | 느리고 접속 제한이나 CAPTCHA 발생 |
| Cloudflare WARP | WireGuard 터널로 IPv4를 빌림               | 정한 주소 대역 전체         | 설정이 가장 복잡함                |

글쓴이는 지금 githubv6.com 한 줄만 쓴다고 한다.

## 설정하기

### 중계 서버

githubv6.com은 암호화된 통신을 풀지 않고 그대로 넘긴다.
그래서 GitHub의 진짜 인증서와 호스트 키를 확인할 수 있다.

```text
# /etc/hosts
2a06:7e00:a97:a100::667 github.com
```

`github.com`의 80, 443, 22번 포트만 다룬다.
`api.github.com`이나 `codeload.github.com`은 되지 않으므로,
배포 파일을 받거나 API를 부르는 도구는 여전히 실패한다.

### NAT64

공용 DNS64 서버에 물어본 주소만 `/etc/hosts`에 넣으면,
다른 DNS 조회를 그 서버에 맡기지 않아도 된다.

```bash
# 결과를 먼저 눈으로 확인하고 나서 /etc/hosts에 추가한다
dig +short github.com AAAA @2a01:4f8:c2c:123f::1
```

nat64.xyz에 공용 서비스의 목록과 가동 상태가 있다.

### Tor

Tor가 IPv6로만 접속하게 한 뒤 git의 GitHub 접속만 Tor로 보낸다.

```bash
# /etc/tor/torrc에 ClientUseIPv4 0, ClientUseIPv6 1 설정 후
# socks5h를 써야 이름 풀이도 Tor 안에서 이루어진다
git config --global http.https://github.com/.proxy socks5h://127.0.0.1:9050
```

### Cloudflare WARP

`wgcf`로 WireGuard 설정을 만들고, GitHub의 IPv4 대역만 터널로 보낸다.
대역은 `api.github.com/meta`에서 읽으며,
글쓴이는 systemd timer로 하루에 한 번 갱신한다.
`wgcf` 자체가 GitHub에 있어서 다른 컴퓨터에서 받아 옮겨야 한다.

### 가진 서버를 거치기

IPv4와 IPv6가 모두 되는 서버가 이미 있다면 외부 서비스가 필요 없다.
rblaubaer는 SSH의 ProxyJump로 충분하다고 했다.[^rblaubaer]

```text
# ~/.ssh/config
Host github.com
  User git
  ProxyJump me@dualstack.example.com
```

SSH로 쓰는 git에만 해당하지만, 통신 내용이 자기 서버 밖의 제3자를 거치지 않는다.

## 고르는 기준

| 상황                                | 권할 방법                      |
| ----------------------------------- | ------------------------------ |
| 양쪽 주소를 모두 가진 서버가 있음   | ProxyJump                      |
| 가끔 공개 저장소를 받음             | 중계 서버나 Tor                |
| API와 배포 파일, ghcr.io까지 필요함 | NAT64나 WARP                   |
| 업무용 배포가 여기에 걸려 있음      | IPv4 주소 구입이나 자체 mirror |

## 함정

### 암호화를 푸는 중계

글의 첫 방법 가운데 지금은 닫힌 HTTPS proxy는 중간에서 암호화를 풀었다.
이런 서버를 거치면 token과 비공개 코드가 운영자에게 보인다.
SSH의 호스트 키나 인증서 경고가 나오면 무시하지 말고 멈추어야 한다.

### 잊히는 `/etc/hosts`

주소를 직접 적어 두면 나중에 중계 서버가 멈추었을 때 GitHub 장애처럼 보인다.
HN에 나타난 githubv6.com의 운영자는 30분 만에 만든 서비스이고
아직 돌아가는 것이 놀랍다고 했다.[^immibis2]
적은 날짜와 이유를 주석으로 남기고, 접속을 확인하는 감시를 함께 두는 편이 좋다.

### GitHub 하나로 끝나지 않는 문제

c16은 ghcr.io에도 IPv6가 없어 container 이미지를 받기 어렵지만,
다행히 대부분은 Docker Hub에 있다고 했다.[^c16]
orangeboats는 PyPI, npm, Docker Hub, 여러 Debian mirror에는
IPv6 주소가 있다고 확인해 주었다.[^orangeboats]
막히는 곳은 주로 GitHub에서 파일을 받는 설치 스크립트다.

## 비평

### 비용 비교의 부재

글은 우회 방법의 재미와 번거로움을 잘 보여 주지만,
IPv4 주소를 사는 선택과 견주지 않는다.
개인 서버에서는 놀이가 되지만,
배포가 걸린 서버에서는 무료 서비스의 중단이 주소 값보다 비쌀 수 있다.
trvz는 두 주소를 모두 가진 작은 서버에
필요한 저장소의 mirror를 두는 편이 낫다고 했다.[^trvz]

## 기억할 원칙

### 한쪽만 되는 상대가 정하는 전환 속도

새 방식으로 완전히 옮기는 일은 가장 늦게 바뀌는 상대에게 묶인다.
baby_souffle은 GitHub 하나 때문에 두 주소를 함께 쓰는
환경을 정리하지 못한다고 했다.[^baby_souffle]
IPv6 전용으로 옮길 때는 서버의 기능보다 바깥으로 접속하는 주소의
목록을 먼저 만들고, 하나씩 IPv6로 닿는지 확인하는 것이 순서다.

---

[^rblaubaer]: <https://news.ycombinator.com/item?id=51021470>

[^immibis2]: <https://news.ycombinator.com/item?id=51023197>

[^c16]: <https://news.ycombinator.com/item?id=51021179>

[^orangeboats]: <https://news.ycombinator.com/item?id=51025747>

[^trvz]: <https://news.ycombinator.com/item?id=51019841>

[^baby_souffle]: <https://news.ycombinator.com/item?id=51024483>
