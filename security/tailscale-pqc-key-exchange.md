# Tailscale v1.106 양자 내성 키 교환

원문: [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange)

HN 토론: <https://news.ycombinator.com/item?id=50750276> (425점, 72개 댓글)

GN 토론: <https://news.hada.io/topic?id=38330>

## 요약

Tailscale이 2026년 12월 3일에 블로그에 올린 글이다.
저자는 Mike Shaver와 David Anderson이다.
글은 NSA가 12월 2일에 낸 권고에서 시작한다.
NSA는 미국 국가안보시스템의 운영자와 공급업체에 양자 내성
암호(post-quantum cryptography, PQC)로의 전환을 앞당기라고 권고했다.
최전선 AI 연구소들이 “현재 쓰이는 일부 암호 시스템의 보안에 영향을 주는 최근
발견”을 비공개로 알렸다고 했지만, 어떤 암호가 영향을 받는지는 밝히지 않았다.
Tailscale은 이 권고가 최소 10년 전부터 있던 일반 권고, 곧 2030년 말까지 RSA와
타원곡선 암호에서 PQC로 옮기라는 권고를 이어받은 것이라고 설명한다.
자신들은 올해 초부터 PQC 전환을 진행했고 이는 최우선 과제로 남아 있다고 한다.

이번 주 클라이언트 v1.106의 변경이 그 첫 단계다.
v1.106 이상을 쓰는 두 장치가 터널을
만들면 자동으로 하이브리드 핸드셰이크를 쓴다.
표준 WireGuard의 암호 연산에 더해 일회용 ML-KEM-768 키 합의 단계가 추가된다.
결과 키는 WireGuard와 ML-KEM-768 중 어느 하나라도 공격에 견디는 한 안전하다.
한쪽 장치가 이전 버전이면 표준 WireGuard 핸드셰이크로 돌아간다.
회사는 이 변경을 암호학자 Deirdre Connolly와 함께 검토했다고 밝힌다.

글의 목적은 과거에 기록된 트래픽을 미래의 공격에서 지키는 것이다.
공격자가 업데이트된 클라이언트에서 기록한 트래픽에서 키를
복구하려면 WireGuard와 ML-KEM-768을 모두 깨야 한다.
글은 이것이 전환의 첫 구체적 단계이며 내년까지 이어진다고 맺는다.

### 핸드셰이크의 구조

글이 말하는 구조를 그림으로 옮기면 다음과 같다.

```text
v1.106 이상 ←→ v1.106 이상
  └─ WireGuard 핸드셰이크(표준 암호 연산)
  └─ + 일회용 ML-KEM-768 키 합의 (Noise IKhfs)
       └─ 두 비밀을 함께 쓴 키
            └─ 둘 중 하나만 안전해도 키는 안전

한쪽이 v1.106 미만
  └─ 표준 WireGuard 핸드셰이크로 되돌아감
```

### 릴리스에서 확인되는 것

Tailscale 변경 기록은 이 변경이 12월 2일의 v1.106.3에 들어갔다고 적는다.
v1.106.0부터 1.106.2는 시험용 후보 릴리스였다.
v1.106 이상의 피어 사이 WireGuard 핸드셰이크에는
Noise IKhfs 방식의 ML-KEM-768이 포함되어 “지금 저장하고
나중에 복호화(store now, decrypt later)” 공격에서 보호한다.
12월 3일의 v1.106.4는 연결이 ML-KEM-768을 쓰면 `tailscale status --verbose`에
`hybrid-pq` 표시를 보이고, `tailscale status --json`의
`Protocol` 값을 `wg-v1-ts-pqh-v1`로 보고한다.[^changelog]

## 분석

### 키 교환과 인증을 나누어 푸는 전략

글이 막는 것은 “지금 저장하고
나중에 복호화”(harvest now, decrypt later) 공격이다.
기록해 둔 통신을 훗날 양자 컴퓨터나 새 암호 분석으로 풀려는 공격이어서,
일회용 키 교환을 양자 내성으로 바꾸면 과거 트래픽이 보호된다.
HN에서 tptacek는 이 구조를 풀어 썼다.
WireGuard의 Noise 핸드셰이크가 제공하는 모든 성질에서 양자 내성을 얻는 것은
아니고, 일회용 키 교환 부분만 양자 내성이 되며, 이 교환이 이론적으로는
중간자 공격에 취약하지만 그것은 이 공격 모델의 범위 밖이라는 것이다.[^tptacek]
lxgr는 서명과 인증은 덜 급하다는 이유를 짚었다.
서명에는 “저장 후 복호화”에 해당하는 것이 없어서
암호가 깨지기 전에 맺은 관계는 안전하다고 볼 수 있지만, 안전하지 않은
알고리즘으로 보호된 통신은 언제든 깨진 것으로 간주해야 한다는 설명이다.[^lxgr]

### 하이브리드가 표준 방식이 된 이유

글은 이 접근을 주요 웹 브라우저와 서비스 제공자가
TLS에서 쓰는 전략과 비슷하다고 말한다.
Tailscale 직원 dave_universetf는 이 변경이 TLS 1.3의 하이브리드 ML-KEM 키 합의와
고전 인증서, 서명의 조합에 해당하는 안전 수준, 곧 지금 웹 PKI가
널리 배포한 가장 좋은 수준으로 P2P 터널을 끌어올린다고 설명했다.
다만 Noise 핸드셰이크에 ML-KEM을 그냥 붙이는 일이 아니었고
패킷 크기가 커지는 문제 때문에 까다로웠다고도 했다.[^dave_universetf]
tptacek는 주류 양자 내성 알고리즘의 키 수립 방식이 Noise가 기대하는 모양과
달라서 까다롭다고 설명하며, 초특이 아이소제니가 한때 주목받은 이유가 Noise 같은
구조에 그대로 끼워 넣을 수 있는 구성을 약속했기 때문이라고 덧붙였다.[^tptacek-2]

### 일정이 겹친 것은 우연이라는 설명

글은 NSA 권고 직후 나온 것처럼 읽히지만 Tailscale 직원 bradfitz는
v1.106 릴리스 작업이 소식이 나오기 한두 주 전부터 이미 진행 중이었고
시기가 겹친 것은 우연이었다고 밝혔다.[^bradfitz]
raggi는 더 크고 포괄적인 변경을 함께 하자는 논의도 있었지만
업계의 조언을 받아 점진적 전략으로 가기로 했고,
가장 중요한 부분인 “저장 후 복호화” 저항을 먼저 내보냈다고 보탰다.[^raggi]
이 부분은 글에 없는 직원의 설명이다.

## 비평

### 인증은 아직 양자 내성이 아니다

글이 약속하는 것은 키 합의의 양자 내성이다.
터널 상대를 확인하는 정적 키와 서명은 여전히 WireGuard의 고전 암호에 기댄다.
thadt는 곡선 없이 인증하는 방법을 모두가 찾아낼 때까지 변화의 시기가
이어질 것이고 Signal의 PQXDH도 인증에는 X25519에 의존한다고 짚었다.[^thadt]
pishpash는 누군가 남을 사칭해 서명할 수 있다면 서명이 안전하다고
어떻게 말할 수 있는지 물었다.[^pishpash]
글은 PQC 전환이 앞으로 이어진다고만 쓰고 인증 쪽의 일정을 말하지 않는다.
따라서 이번 변경이 막는 것과 막지 못하는 것의
경계를 사용자가 직접 구분해야 한다.

### 적용 범위가 양쪽이 업데이트된 경우로 한정된다

하이브리드 핸드셰이크는 두 장치가 모두 v1.106 이상일 때만 쓰인다.
한쪽이 이전 버전이면 조용히 표준 WireGuard로 돌아간다.
글은 이 되돌림이 사용자에게 어떻게 보이는지 말하지 않는다.
변경 기록에 따르면 v1.106.4에 이르러서야 `tailscale status`가
연결의 양자 내성 여부를 보여 준다.[^changelog]
조직이 모든 장치가 업그레이드되었는지 확인하려면 이 표시를 직접 조회해야 한다.

### 위협 서술이 모호하다

글은 NSA 권고를 인용하면서
“어떤 암호가 영향을 받는지는 권고가 밝히지 않았다”고 쓴다.
그러면서 2030년 말이라는 일정을 일반 권고의 연장으로 설명한다.
왜 지금이 급한지, 어떤 가정을 두고
하이브리드 키 합의가 충분하다고 판단했는지는 쓰이지 않았다.
jiggawatts는 Y2K와 달리 이번에는 경고가 “알려 줄 수 없다”는 말로 오고, 더 긴
RSA 키로 충분한지에도 “어쩌면”이라는 답만 돌아온다고 불평했다.[^jiggawatts]
글의 설명으로는 이 불확실성이 줄지 않는다.

## 인사이트

### 터널이 구형 애플리케이션의 방어선이 된다

gz5는 Tailscale 같은 터널이 양자 내성이 되면 양자 내성에
대비하지 않은 앱도 터널 안에서는 “저장 후 복호화”에서 보호된다고 짚었다.
터널 밖의 구간과 저장된 데이터는 따로 챙겨야 하지만, 앱을 바꾸지 않고
네트워크 계층에서 완화한다는 점은 전환이 느린 환경에 특히 값진 수단이다.[^gz5]
WireGuard 기반 도구는 한 번의 클라이언트 업데이트로 모든 앱의 트래픽에 영향을
주기 때문에, 전환의 비용이 앱 하나하나가 아니라 네트워크 계층 하나에 모인다.

### 핸드셰이크의 설계가 PQC 도입 속도를 정한다

프로토콜이 양자 내성 키 교환을
얼마나 쉽게 받아들이느냐는 핸드셰이크 구조에 달려 있다.
Noise 계열은 두 쪽이 키 재료를 교환하는 형태를 전제하는데
ML-KEM은 한쪽이 캡슐을 만들고 다른 쪽이 푸는 형태라 맞춤이 필요하다.
패킷 크기가 커지는 문제도 같은 이야기다.[^dave_universetf]
[WireGuard v2 개발 예고](wireguard-v2-post-quantum.md)가
프로토콜 차원의 해법을 따로 준비한다고 알린 점도 이 어려움과 겹친다.
Tailscale의 변경은 WireGuard 전체를 새로 설계하는 대신 Tailscale 피어 사이의
핸드셰이크에 일회용 키 합의 단계를 더하는 방식이다.
변경 기록의 프로토콜 이름이 `wg-v1-ts-pqh-v1`인 것도 표준 WireGuard와
구분되는 Tailscale 고유 변형이라는 뜻으로 읽힌다.[^changelog]

### 공급업체마다 준비하던 전환이 같은 주에 드러났다

HN에서 coldstartops는 모두가 전환을 마지막 순간까지 미뤘다고
느꼈고, bigfatkitten은 공급업체 전체가 대체로 손을 놓고
있었다고 평했다.[^coldstartops][^bigfatkitten]
zamadatix는 마지막 순간이 언제인지는
매우 최근에야 알려졌다고 반박했다.[^zamadatix]
Tailscale 직원이 시기 일치를 우연이라고 설명하는 점을 합치면,
공급업체마다 이미 준비 중이던 일정이 같은 주에 한꺼번에 보인 것으로 읽힌다.
[NSA 권고](nsa-pqc-immediate-transition.md)와
[Chrome의 P-256 CA 차단](chrome-p256-ca-distrust.md)도 같은 주의 발표다.

---

[^changelog]: Tailscale, [Changelog](https://tailscale.com/changelog), 2026-12-03

[^tptacek]: <https://news.ycombinator.com/item?id=50750704>

[^tptacek-2]: <https://news.ycombinator.com/item?id=50751019>

[^lxgr]: <https://news.ycombinator.com/item?id=50751687>

[^dave_universetf]: <https://news.ycombinator.com/item?id=50751560>

[^bradfitz]: <https://news.ycombinator.com/item?id=50751383>

[^raggi]: <https://news.ycombinator.com/item?id=50752038>

[^thadt]: <https://news.ycombinator.com/item?id=50750842>

[^pishpash]: <https://news.ycombinator.com/item?id=50753694>

[^jiggawatts]: <https://news.ycombinator.com/item?id=50754576>

[^gz5]: <https://news.ycombinator.com/item?id=50754692>

[^coldstartops]: <https://news.ycombinator.com/item?id=50751337>

[^bigfatkitten]: <https://news.ycombinator.com/item?id=50751618>

[^zamadatix]: <https://news.ycombinator.com/item?id=50754430>
