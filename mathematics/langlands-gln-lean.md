# Langlands 상호성 Lean 증명 저장소

<https://github.com/constantterm/gln>

HN 토론: <https://news.ycombinator.com/item?id=51102377> (271점, 184개 댓글)

GN 토론: <https://news.hada.io/topic?id=39959>

## 소개

`constantterm/gln`은 익명의 작성자가 공개한 Lean 4 증명 라이브러리다.
README는 수체(number field) 위 `GL_n`의 Langlands 상호성과 Ramanujan,
Selberg 추측, 대 리만 가설(Grand Riemann Hypothesis),
Fontaine–Mazur 추측의 일부 등을 `Challenge.lean`에서 볼 수 있다고 적는다.
라이선스는 Apache-2.0이다.
저장소는 프로젝트 홈페이지를 지정하지 않았다.

이 결과는 주장 단계이며, 수학계의 검토가 끝난 정리가 아니다.

## 독립 검증 상황

MIT의 Andrew V. Sutherland는 커밋 `2e2c0bfdd88e`를 대상으로 네트워크를 끊은
빌드 기기와 별도의 검사 기기를 써서 검증하고 진행 상황을 공개한다.[^sutherland]

| 항목                            | 내용                                             |
| ------------------------------- | ------------------------------------------------ |
| 규모                            | Lean 파일 129,496개, 18,164,373줄                |
| 도구                            | Lean v4.34.1과 같은 태그의 Mathlib               |
| 대상                            | 정리 3,858개(`Results` 29개와 보조 정리)         |
| 2026년 12월 29일 15:31 UTC 기준 | 8개 검사 중 5개 통과, 1개 진행 중, 2개 판정 없음 |

판정이 없는 두 건은 내보낸 결과가
`con-ron`에 너무 큰 경우이며, 거부된 것은 없다.

## 분석

### 검사기가 보증하는 것과 아닌 것

Lean의 통과는 적힌 명제가 허용한 공리에서 따라 나온다는 뜻이다.
명제가 이름이 가리키는 수학적 내용을 정말 말하는지는 별개다.
Sutherland의 페이지도 이 검사가 그 질문에는 답하지 않는다고 밝히며,
명제가 쓰는 정의가 `Challenge.lean` 37,779줄에 걸쳐 있다고 적는다.
oulipo도 정리와 의존 정의의 서술을 확인해야 한다고 지적한다.[^oulipo]

### 왜 큰 주장인가

QuesnayJr는 결과가 유지되면 상호성의 핵심 사례, weight-monodromy,
일반화 Ramanujan 추측 등 여러 미해결 문제가 함께 정리된다고 설명한다.
[^quesnayjr]
대 리만 가설까지 포함하므로 검토의 부담도 그만큼 크다.

## 비평

### 익명 공개

작성자와 사용한 방법이 밝혀지지 않아 누가 오류에 답하고 설명할지 알 수 없다.
AI가 만든 증명이라는 추정이 댓글에 있지만 저장소는 이를 밝히지 않는다.

### 읽을 수 있는 설명의 부재

1,800만 줄은 사람이 통독할 수 있는 분량이 아니다.
hexo는 이해할 수 없다면 의미가 없다고 말하고,[^hexo]
Davidzheng은 순수 수학을 하는 이유가 이해 자체에 있다고 답한다.
[^davidzheng]
검증과 별개로 핵심 생각을 설명하는 글이 필요하다.

## 인사이트

### 검토 대상이 증명에서 명제로 옮겨 간다

기계가 추론 단계를 확인하면
사람의 일은 정의와 명제가 뜻에 맞는지 살피는 데 집중된다.
정의가 수만 줄이면 그 검토도 도구와 분업이 필요하다.

### 검증 절차를 함께 공개하는 가치

빌드와 검사를 분리하고 커밋, 파일 해시,
진행 상태를 공개한 방식은 대규모 형식 증명을 다루는 본보기다.
결과를 인용할 때에는 어느 커밋을 어떤 검사기로 확인했는지까지 함께 적어야 한다.

---

[^sutherland]: Andrew V. Sutherland, [Verification files for Lean proofs of Langlands reciprocity for GLn and related results](https://math.mit.edu/~drew/gln/), 2026-12-29

[^oulipo]: <https://news.ycombinator.com/item?id=51104083>

[^quesnayjr]: <https://news.ycombinator.com/item?id=51104070>

[^hexo]: <https://news.ycombinator.com/item?id=51103802>

[^davidzheng]: <https://news.ycombinator.com/item?id=51105555>
