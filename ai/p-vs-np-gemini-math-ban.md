# Gemini의 P 대 NP 연구 제한 항의

트윗: [I have been working on P vs NP for 35 years](https://twitter.com/LH/status/2137695738570449094)

HN 토론: <https://news.ycombinator.com/item?id=51101111> (69점, 37개 댓글)

## 요약

Google에서 머신러닝 기술 책임자로 일했다고
밝힌 Luke Hutchison이 Sundar Pichai에게 정책 철회를 요청한 트윗이다.

- P 대 NP를 35년 동안 연구했고, 아는 것을 모두 Neon에 넣었다.
- 수백억 토큰을 써서 증명이 있어야 할 자리를 밝혔다고 주장한다.
- 암호 학계를 불안하게 할 수 있다는 이유로 수학 연구가 막혔다고 말한다.
- RSA나 타원 곡선 암호가 깨진다면 알아야 한다고 주장한다.
- 수학 금지는 책 금지보다 나쁘다며 되돌려 달라고 요청한다.

제한의 내용과 배경은 Google DeepMind의 암호 분석 안전장치 발표를 다룬
[Gemini 암호 분석 안전장치](../security/gemini-cryptanalysis-safeguards.md)에서
볼 수 있다.

## 분석

### 연구 자유와 피해 방지의 충돌

트윗은 지식을 알아야 대비할 수 있다고 본다.
제한은 공격에 쓰일 수 있는 능력의 확산을 늦추려는 것이다.
쟁점은 알아야 하는지보다 누가 먼저, 어떤 절차로 알게 되느냐다.
johnfn은 RSA 돌파가 준비 없이 한꺼번에 공개되면 재앙이
될 수 있으므로 단계가 필요하다고 말한다.[^johnfn]

## 비평

### 확인되지 않은 성과

증명의 위치를 밝혔다는 주장은 트윗에 근거가 제시되지 않는다.
messe는 그렇다면 공유하라고 하고, Aurornis는 지식의 자유를 말하면서
핵심을 감춘 점을 지적한다.[^messe][^aurornis]

### 인용 부호 속의 동기

SpicyLemonZest는 상대의 실제 이유 대신 지어낸 말을
인용 부호에 넣어 반박한다고 비판한다.[^spicy]

## 인사이트

### 도구에 의존한 연구의 취약점

한 회사의 정책이 바뀌면 진행 중인 연구가 멈출 수 있다.
장기 과제는 중간 결과를 도구 밖에 정리하고,
대체 모델로 이어 갈 수 있게 해 두어야 한다.

### 제한에는 정당한 연구의 통로가 필요하다

폭넓은 차단은 복잡도 이론처럼 공개된 학문까지 막을 수 있다.
무엇이 막히는지와 예외를 신청하는 방법이 분명해야 한다.

---

[^johnfn]: <https://news.ycombinator.com/item?id=51111321>

[^messe]: <https://news.ycombinator.com/item?id=51111122>

[^aurornis]: <https://news.ycombinator.com/item?id=51111181>

[^spicy]: <https://news.ycombinator.com/item?id=51111234>
