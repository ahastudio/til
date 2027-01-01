# NIST 암호 algorithm 전환 일정

원문: [Cryptographic Algorithm Transitions](https://csrc.nist.gov/projects/crypto-transitions)

HN 토론: <https://news.ycombinator.com/item?id=51125724> (309점, 138개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/pos6bh/cryptographic_algorithm_transitions>

## 다루는 범위

NIST는 승인한 암호 algorithm, key 크기,
parameter의 현재 상태와 승인이 끝나는 날짜를 이 page에서 관리한다.
2026-12-30 기준이며, SP 800-131A와 NIST IR 8547의 전환 지침을 대체한다.
연구 결과와 위험을 평가하며 계속 갱신한다고 한다.

## 전환을 앞당긴 이유

NIST는 암호를 깨는 양자 computer 개발의 진전과, 최근 미국 frontier SI lab들이
공개한 기존 공개 key algorithm에 대한 암호 분석 진전을 이유로 든다.
Executive Order 14412도 post-quantum cryptography(PQC) 전환을 긴급히 요구한다.
NIST는 자체 PQC 표준의 안전성에는 여전히 확신이 있다고 밝힌다.
전환 대상은 ML-KEM(FIPS 203), ML-DSA(FIPS 204), SLH-DSA(FIPS 205)다.

## 일정

| 시점            | 조치                                                            |
| --------------- | --------------------------------------------------------------- |
| 지금            | 384 bit 미만 타원곡선(P-256, Ed25519 포함)은 deprecated         |
| 지금            | FIPS 186형 parameter의 유한체 Diffie-Hellman과 MQV는 disallowed |
| 2027-12-31 이후 | 위 타원곡선은 disallowed, 기존 자료의 검증과 key 재계산만 예외  |
| 2028-12-31 이후 | RSA, P-384 이상 타원곡선 등 양자 취약 공개 key algorithm 비권장 |
| 2032-12-31 이후 | 양자 취약 공개 key algorithm을 원칙적으로 disallowed할 계획     |

## 실무에서 먼저 할 일

SSH key, TLS 인증서, JWT 서명,
code 서명에서 P-256과 Ed25519를 쓰는 곳부터 목록으로 만든다.
2027년 말이 첫 기한이므로, 교체가 어려운 장비는 따로 표시해 둔다.
미국 연방 기준을 따르지 않는 조직에도 도입 일정의 참고점이 된다.

## HN의 논점

### 일정의 속도

AnotherGoodName은 상황이 빠르게 바뀌는 때에
2년 뒤 일정은 너무 길다고 보았다.[^AnotherGoodName]
jjordan은 연방정부로서는 매우 빠른 편이라고 답했다.[^jjordan]
eterm은 1월 중순에 더 구체적인 발표가 있을 것이라고 추측했다.[^eterm]

### 근거의 공개

BoppreH는 문제의 algorithm이 고전인지 양자인지,
공격 규모가 어느 정도인지 밝혀진 적이 없다고 지적했다.[^BoppreH]
bawolff는 고전 algorithm이라는 암시는 있었으나
명시되지 않았고, 비밀 유지가 방어자에게 해롭다고 적었다.[^bawolff]
layer8은 RSA와 P-384 이상의 일정은 AI와 무관하게 양자 위협만을 반영한 것으로
읽었고,[^layer8] sigmar는 이전 일정과 같지 않다고 반론했다.[^sigmar]

### 용어와 도구

sigmar는 deprecated는 위험을 감수하고 쓸 수 있는 상태이고 disallowed는
더는 쓸 수 없는 상태라는 정의를 IR 8547에서 인용해 설명했다.[^sigmar-terms]
gpm은 SSH key에는 GitHub가 지원하는 대로 `mldsa87-p384`를 쓰겠다고 했다.[^gpm]
nycdotnet은 page가 제공하는 JSON 자료를 주기적으로 확인하면
변화를 감시할 수 있다고 제안했다.[^nycdotnet]

---

[^AnotherGoodName]: <https://news.ycombinator.com/item?id=51125897>

[^jjordan]: <https://news.ycombinator.com/item?id=51125973>

[^eterm]: <https://news.ycombinator.com/item?id=51125980>

[^BoppreH]: <https://news.ycombinator.com/item?id=51126749>

[^bawolff]: <https://news.ycombinator.com/item?id=51126797>

[^layer8]: <https://news.ycombinator.com/item?id=51125996>

[^sigmar]: <https://news.ycombinator.com/item?id=51126804>

[^sigmar-terms]: <https://news.ycombinator.com/item?id=51127051>

[^gpm]: <https://news.ycombinator.com/item?id=51127608>

[^nycdotnet]: <https://news.ycombinator.com/item?id=51127411>
