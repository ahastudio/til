# Firefox의 Happy Eyeballs v3

원문: [Happy Eyeballs v3 in Firefox](https://datatracker.ietf.org/meeting/125/materials/slides-125-happy-hev3-in-firefox-00)

HN 토론: <https://news.ycombinator.com/item?id=51058181> (106점, 64개 댓글)

## 요약

Mozilla의 Max Inden이 IETF 125에서 발표한 자료이다.
Happy Eyeballs는 IPv4와 IPv6를 함께 시도해 먼저 되는 연결을 쓰는 알고리즘이다.
발표 때 v3 구현은 Firefox Nightly에 기본 비활성 상태로 있었고,
IETF 초안에서 크게 벗어나지 않았다.

| 연결 수립 지연 분위 | 값    |
| ------------------- | ----- |
| 50                  | 73ms  |
| 75                  | 123ms |
| 95                  | 537ms |
| 99                  | 1.7s  |
| 99.9                | 11s   |

해석 지연과 연결 지연 값은 Firefox의 약 99분위를
바탕으로 조정하고, 프록시 인식도 검토한다고 한다.

구현은 `mozilla/happy-eyeballs`라는 Rust 라이브러리로 분리했다.
I/O와 시간을 추상화한 결정적 상태 기계이고 MIT와 Apache 라이선스이다.

```rust
(Some(in_dns_aaaa_positive(Id::from(1))),
 Some(out_attempt_v6_h1_h2(Id::from(3)))),
```

발표자는 HN에 직접 글을 남겨, 2026년 3월의 발표 뒤 모든 Firefox Desktop
Release에 켰으며 A/B 실험에서 First Contentful Paint가 중앙값 2.4%(16ms),
99분위 2.6%(231ms) 줄었다고 밝혔다.[^mxinden]

## 분석

설계의 핵심은 알고리즘을 부작용 없는 상태 기계로 뗀 것이다.
입력 사건과 다음 행동의 쌍으로 시험을 쓸 수 있어,
시간에 의존하는 네트워크 동작을 재현할 수 있다.
발표자는 이 시험이 표준을 만드는 워킹 그룹에도 도움이 될지 묻는다.

## 비평

슬라이드는 알고리즘을 소개하지 않아 배경을 모르면 읽기 어렵다.
rplnt는 IETF 초안 링크를 대신 건네고, askbjoernhansen은 회의 자료라서
그렇다고 답한다.[^rplnt][^askbjoernhansen]

kgersen은 이런 대체 동작이 잘못된 망 설정을 숨긴다고 비판한다.
bordercontrol은 IPv6에 먼저 출발할 기회를 주어 오히려 전환을 돕는다고
반박한다.[^kgersen][^bordercontrol]

## 인사이트

클라이언트의 너그러움은 사용자를 지키지만 고장을 드러내지 않는 비용이 있다.
연결 결과를 IP 판별, HTTP 판별로 계측하면 숨은 고장을 따로 볼 수 있다.

thewisenerd는 일부 주소만 막는 인터넷 사업자의 차단 방식에서
이 기능이 도움이 될 것으로 기대한다.[^thewisenerd]

---

[^mxinden]: <https://news.ycombinator.com/item?id=51059390>

[^rplnt]: <https://news.ycombinator.com/item?id=51058860>

[^askbjoernhansen]: <https://news.ycombinator.com/item?id=51059063>

[^kgersen]: <https://news.ycombinator.com/item?id=51059089>

[^bordercontrol]: <https://news.ycombinator.com/item?id=51059192>

[^thewisenerd]: <https://news.ycombinator.com/item?id=51059139>
