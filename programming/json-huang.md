# JSON Huang: GPU에서의 JSON 파싱

원문: [JSON Huang: an algorithm for parsing JSON on GPUs](https://chunkofcoal.com/posts/gpu-json/)

HN 토론: <https://news.ycombinator.com/item?id=51075712> (537점, 95개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/jrqr4r/json_huang_algorithm_for_parsing_json_on> (19점, 1개 댓글)

## 요약

2026년 12월 27일에 나온 연재의 첫 글이다.
JSON 바이트를 토큰의 평평한 배열(tape)로 바꾸는 과정을 GPU의 병렬 연산으로 푼다.
첫 단계는 각 바이트가 문자열 안인지 판별하는 것이다.

상태는 바깥, 안, 이스케이프 세 가지뿐이다.
각 바이트를 「들어온 상태 → 나가는 상태」 함수로 바꾸면,
함수 합성은 결합 법칙이 성립해 병렬 prefix scan으로 계산할 수 있다.

```rust
let string_state = input
    .iter()
    .map(transition)
    .exclusive_prefix_scan(ComposeTransitions)
    .map(|prefix| prefix.from_outside);
```

구현에는 글쓴이가 만든 Rust 라이브러리 pleasant를 쓴다.

## 분석

핵심은 순차로 보이는 유한 상태 기계를 모노이드로 바꾼 것이다.
어떤 결정적 유한 상태 기계에도 적용할 수 있지만,
상태가 많아지면 함수를 담고 합성하는 비용이 커진다.

## 비평

성능 수치가 없어 simdjson보다 빠른지는 알 수 없다.
글쓴이는 처리량과 전력에서 앞서는 것을 목표로 작업 중이며
이후 글에서 벤치마크를 내겠다고 밝힌다.

HN의 localix는 GPU로의 왕복 복사를 포함한 수치와
GPU가 이기기 시작하는 문서 크기를 요구한다.[^localix]
Lobste.rs의 andyc는 simdjson과의 비교를 묻고,
Raph Levien의 GPU JSON 파싱 글이 언급되지 않았다고 지적한다.[^andyc]

## 인사이트

가속기 활용의 성패는 알고리즘만이 아니라 자료가 어디에 있고
결과를 어디서 쓰느냐에 달려 있다.
작은 문서를 CPU로 되돌려 쓰는 경우보다 큰 배치의
결과가 GPU에 남는 경우를 먼저 따져야 한다.

---

[^localix]: <https://news.ycombinator.com/item?id=51078060>

[^andyc]: <https://lobste.rs/s/jrqr4r/json_huang_algorithm_for_parsing_json_on#c_9xuf9w>
