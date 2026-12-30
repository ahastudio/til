# AI 시대의 소프트웨어 추상화 계층 제거

원문: [The next wave of software innovation will come from removing layers](https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers)

HN 토론: <https://news.ycombinator.com/item?id=51105149> (189점, 92개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ohjgm2/next_wave_software_innovation_will_come> (20점, 26개 댓글)

## 요약

Sergey Tselovalnikov는 추상화 계층을 쌓아 온 흐름이
AI 에이전트 때문에 뒤집힐 수 있다고 주장한다.

- 추상화는 사람의 두뇌 한계를 다루려고 생겼다.
- 계층은 성능을 낮추고 기능을 가장 낮은 공통분모로 줄일 수 있다.
- 에이전트가 낮은 수준의 맞춤 구현 비용을 낮추면 절충이 달라진다.
- 큰 라이브러리를 작은 코드로 바꾸거나 런타임을 교체하는 사례가 있다.

필자는 GitHub Copilot 런타임의 Node에서 Rust 이전, Discord의 Project Phoenix,
Bazel의 Java에서 Rust 전환 계획, 증명을 갖춘 어셈블리 암호 구현을 예로 든다.
다만 대부분의 응용이 어셈블리나 자체 OS까지 내려갈 이유는 없으며
어디까지 내려갈지는 불분명하다고 덧붙인다.

## 분석

### 비용 구조가 바뀌면 적정 계층도 바뀐다

프레임워크는 작성 비용을 줄이는 대신 이해하기 어려운 동작과 제약을 들여온다.
작성 비용만 낮아지면 그 거래를 다시 따져 볼 수 있다.

### 제거보다 교체

예로 든 런타임 교체는 계층을 없애기보다 다른 언어의 계층으로 바꾼 것에 가깝다.
bluegatty는 좋은 추상화가 곧 복잡성을 없애는 방법이라고 말한다.
[^bluegatty]

## 비평

### 유지 비용의 누락

Lobste.rs의 strongoose는 코드 생성이 싸다고
유지도 싸다고 가정한다며 동의하지 않는다.[^strongoose]
relyks는 사람에게 좋은 것은 대개 에이전트에게도
좋아 계층은 오히려 늘 것이라고 본다.[^relyks]
글은 성능 측정이나 실패 사례 없이 방향을 말한다.

### 안정된 토대의 역할

isodev는 에이전트에게도 예측 가능한 구성 요소가 필요하다고 지적한다.
[^isodev]
많은 사용자가 검증한 라이브러리를 다시 만들면 그 검증도 다시 해야 한다.

## 인사이트

### 측정으로 고른다

지연, 메모리, 쓰지 못하는 데이터베이스 기능처럼
구체적인 손실이 있는 계층부터 살피는 편이 낫다.
교체 전에는 기존 동작을 확인하는 시험이 필요하다.

### 복잡성은 사라지지 않고 옮겨 간다

FrankWilhoit은 계층은 없애는 것이 아니라 감추는 것이며
복잡성은 관리할 대상이라고 말한다.[^frank]
맞춤 구현을 택한 팀은 그 복잡성의 책임자가 된다.

---

[^bluegatty]: <https://news.ycombinator.com/item?id=51112692>

[^strongoose]: <https://lobste.rs/s/ohjgm2/next_wave_software_innovation_will_come#c_4i5yaj>

[^relyks]: <https://news.ycombinator.com/item?id=51111504>

[^isodev]: <https://news.ycombinator.com/item?id=51111092>

[^frank]: <https://news.ycombinator.com/item?id=51106077>
