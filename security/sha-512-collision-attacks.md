# SHA-512 충돌 공격 개선

논문: [New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595)

HN 토론: <https://news.ycombinator.com/item?id=51072633> (589점, 176개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/qt3qth/new_collision_attacks_on_sha_512> (21점, 5개 댓글)

## 요약

Tsinghua University의 Sitong Yuan과 Hongbo Yu가 낸 사전 공개 논문이다.
전체 80단계가 아니라 단계를 줄인 SHA-512를 대상으로 한다.

| 단계 | 이전           | 이번 결과                    |
| ---- | -------------- | ---------------------------- |
| 37   | 2^75.2, 이론   | 2^52.39, 99.29MiB, 실제 충돌 |
| 38   | 2^99.0, 이론   | 2^53.58, 7.06GiB, 실제 충돌  |
| 39   | 약 2^101, 이론 | 2^93.01, 40MiB, 이론 공격    |

표준 초깃값(IV)에서의 실제 충돌은 이전에는 36단계까지였다.
저자들은 SAT 기반 특성 탐색과 전용 메시지 수정, 표 대조 알고리즘을 쓴다.
39단계는 같은 중간 상태에서의 semi-free-start 충돌로 검증한다.

## 분석

진전은 계산량의 큰 감소이다.
38단계의 비용이 2^99에서 2^53.58로 내려와 이론에서 실제 충돌로 넘어왔다.

## 비평

초록만으로는 80단계까지의 거리를 판단할 수 없다.
Lobste.rs의 pbsd는 암호 해석가에게 의미 있는 정규 논문이지만
뉴스가 될 만큼은 아니라고 본다.[^pbsd]

HN의 stymaar도 크게 약화한 판에 대한 공격일 뿐이라고 짚는다.[^stymaar]

## 인사이트

xyzmrm은 당장의 문제는 아니지만 10–20년 넘게 쓸 시스템이라면
알고리즘을 바꿀 수 있게 만들 이유라고 말한다.[^xyzmrm]
해시 선택보다 교체 가능성(crypto agility)을 설계에 넣는 것이 오래가는 대비이다.

---

[^pbsd]: <https://lobste.rs/s/qt3qth/new_collision_attacks_on_sha_512#c_depqrz>

[^stymaar]: <https://news.ycombinator.com/item?id=51072798>

[^xyzmrm]: <https://news.ycombinator.com/item?id=51072807>
