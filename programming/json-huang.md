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

## 배경

### 테이프를 만드는 여섯 단계

목표는 JSON 바이트열을 문서 구조를 담은 토큰 배열로 바꾸는 것이다.
문자열, 숫자, `true`·`false`·`null`, 괄호와 콜론·쉼표가 각각 토큰이다.
처음에는 스레드 하나가 바이트 하나를 맡고,
토큰을 찾은 뒤에는 토큰 하나를 맡는다.

| 단계 | 하는 일                                  |
| ---- | ---------------------------------------- |
| 1    | 각 바이트가 문자열 안인지 판별           |
| 2    | 이웃 바이트를 보고 토큰의 시작과 끝 확인 |
| 3    | 토큰마다 중첩 깊이 계산                  |
| 4    | 깊이를 이용해 감싼 배열·객체의 여는 괄호 |
| 5    | 테이프 조립                              |
| 6    | RFC 8259 문법에 맞는지 검증              |

### GPU의 실행 방식과 두 가지 기본 연산

GPU는 SIMT(single instruction, multiple threads) 방식이다.
스레드 하나의 관점에서 셰이더를 쓰면 수천 스레드가
서로 다른 데이터에 같은 코드를 실행한다.
흑백 변환처럼 각자 따로 끝나는 일은 쉽지만, 이미지의 평균 밝기처럼 결과를
모아야 하는 일은 워크그룹 안의 공유 메모리와 동기화가 필요하다.

map은 원소마다 같은 함수를 독립으로 적용하는 연산이고,
prefix scan은 원소마다 그 앞까지의 누적값을 구하는 연산이다.
누적 합은 순차적으로 보이지만, 아래에서 위로 부분 합을 모으고
위에서 아래로 내려보내는 환원 트리를 만들면 같은 층의 덧셈을 동시에 할 수 있다.
Brent–Kung 알고리즘은 전체 작업량 O(n), 병렬 깊이
O(log n)으로 순차 처리와 같은 점근적 작업량을 유지한다.

### 모노이드로의 일반화

누적 합이 병렬화되는 까닭은 덧셈이 아니라 결합 법칙에 있다.
결합 법칙을 만족하는 이항 연산과 항등원이 있는 집합,
곧 모노이드라면 같은 scan을 그대로 쓸 수 있다.
정수의 덧셈과 곱셈, 불의 논리합, 문자열 이어 붙이기가 예이다.
함수 합성은 교환 법칙은 성립하지 않지만
결합 법칙은 성립하므로 입력 순서만 지키면 된다.

### 따옴표 세기의 함정

가장 단순한 방법은 따옴표를 1로 바꿔 누적 합을 구하고
홀수면 문자열 안이라고 보는 것이다.
이스케이프한 따옴표(`\"`)가 있으면 세는 값이
어긋나 값 사이를 가르는 쉼표까지 문자열 안으로 가려 버린다.
역슬래시 자체도 이스케이프할 수 있어 문제가 겹친다.

그래서 상태를 바깥, 안, 이스케이프의 셋으로 둔다.
들어올 수 있는 상태가 셋뿐이니 각 스레드는 세 경우의
나가는 상태를 모두 미리 계산한다.
약간의 중복 계산을 내고 바이트마다 독립으로 처리하는 것이다.

| 바이트   | 바깥에서 | 안에서     | 이스케이프에서 |
| -------- | -------- | ---------- | -------------- |
| 따옴표   | 안       | 바깥       | 안             |
| 역슬래시 | 바깥     | 이스케이프 | 안             |
| 그 밖    | 바깥     | 안         | 안             |

`\"`처럼 이어진 두 바이트의 함수를 합성하면
들어온 상태가 바깥·안·이스케이프일 때 각각 안, 안, 바깥이 된다.
바이트가 1개이든 10억 개이든 합친 효과는 여전히 값 세 개짜리 표 하나이다.
문서는 문자열 바깥에서 시작하므로,
각 위치의 누적 함수에 「바깥」을 넣으면 들어온 상태가 나온다.

### pleasant의 구현

pleasant는 Rust의 반복자와 비슷한 API로 연산 사슬을 컴퓨트 셰이더로 컴파일하고,
가능하면 연산을 합쳐 중간 결과를 GPU 메모리에 만들지 않는다.
전이 함수는 필드 세 개짜리 구조체이고,
조건 선택은 `condition.select(a, b)`로 쓴다.
`Monoid` 트레이트에 항등원과 합성 방법만 정의하면
사용자 정의 모노이드에도 scan이 동작한다.
다음 글에서는 토큰 경계를 찾으며
스트림 압축(stream compaction)을 다룬다고 예고한다.

## 분석

핵심은 순차로 보이는 유한 상태 기계를 모노이드로 바꾼 것이다.
어떤 결정적 유한 상태 기계에도 적용할 수 있지만,
상태가 많아지면 함수를 담고 합성하는 비용이 커진다.

선행 연구와의 관계도 짚인다.
cyber_kinetist는 Raph Levien이 8년 전에 GPGPU에서의 JSON 파싱을 비슷한 방식으로
다뤘고 이후 스택 모노이드라는 일반화를 내놓았다고 말한다.[^cyber_kinetist]
conradkay는 저자가 본문에서 Levien을 링크하고
높이 평가한다고 답한다.[^conradkay]
andyc는 이 문제를 따옴표 안팎의 모드가 다른 병렬 렉서 문제로 보고,
핵심은 지금 계산에 영향을 주는 문자가 얼마나 멀리 있는지와
버릴 추측 계산을 얼마나 감수할지라고 정리한다.[^andyc]
Zig가 여러 줄 문자열에 `\\` 접두어를 써서 줄을 넘는 숨은
상태를 없앤 것도 같은 맥락이라고 덧붙인다.

## 비평

성능 수치가 없어 simdjson보다 빠른지는 알 수 없다.
글쓴이는 처리량과 전력에서 앞서는 것을 목표로 작업 중이며
이후 글에서 벤치마크를 내겠다고 밝힌다.

HN의 localix는 GPU로의 왕복 복사를 포함한 수치와
GPU가 이기기 시작하는 문서 크기를 요구한다.[^localix]
Lobste.rs의 andyc는 simdjson과의 비교를 묻고,
Raph Levien의 GPU JSON 파싱 글이 언급되지 않았다고 지적한다.[^andyc]

가속의 실익을 둘러싼 회의가 많다.
pixelpoet은 통합 메모리가 아닌 기계에서는 데이터를 GPU로 보내는 것만으로
CPU 파싱보다 느리고, 부동소수점 파싱의 복잡함도 남는다고 말한다.[^pixelpoet]
bob1029는 지연 때문에 10KB를 넘지 않는
문서에서는 이득이 없을 것이라고 본다.[^bob1029]
반면 cmrdporcupine은 CPU와 GPU가 메모리를 공유하는 기계가
많아져 대역폭이 낮더라도 매력이 있다고 답한다.[^cmrdporcupine]
amelius도 NVLink나 통합 메모리면 주 메모리에
가까운 전송 속도가 난다고 말한다.[^amelius]

비슷한 실험의 수치도 올라왔다.
GodelNumbering은 Apple Metal로 만든 검색 도구가 캐시에 올라온 256MiB 로그에서
ripgrep보다 3.4–3.8배 빨랐다고 말한다.[^GodelNumbering]
VorpalWay는 작은 파일이 많은 디렉터리 검색이
더 전형적인 사용이라며 그 결과를 묻는다.[^VorpalWay]
유리한 작업 조건을 먼저 확인해야 한다는 점은 JSON에도 같다.

글의 상태 기계는 문자열 안팎만 가른다.
LoganDark는 `\uXXXX` 이스케이프가 빠졌다고
하지만, codenaught는 안팎 판별에는 상관이 없고
문자열을 검증하거나 해석할 때 필요하다고 답한다.[^LoganDark][^codenaught]

## 인사이트

가속기 활용의 성패는 알고리즘만이 아니라 자료가 어디에 있고
결과를 어디서 쓰느냐에 달려 있다.
작은 문서를 CPU로 되돌려 쓰는 경우보다 큰 배치의
결과가 GPU에 남는 경우를 먼저 따져야 한다.

이 글에서 옮겨 쓸 수 있는 것은 JSON보다 방법이다.
이전 바이트에 의존하는 렉서, CSV의 따옴표 처리,
로그 형식 해석처럼 상태 수가 적은 기계는 같은 방식으로 병렬화할 수 있다.
상태를 추측해 모두 계산하고 나중에 합성으로 고르는 발상은
GPU뿐 아니라 CPU의 여러 코어로 나눠 읽을 때에도 통한다.

---

[^localix]: <https://news.ycombinator.com/item?id=51078060>

[^andyc]: <https://lobste.rs/s/jrqr4r/json_huang_algorithm_for_parsing_json_on#c_9xuf9w>

[^cyber_kinetist]: <https://news.ycombinator.com/item?id=51083215>

[^conradkay]: <https://news.ycombinator.com/item?id=51084044>

[^pixelpoet]: <https://news.ycombinator.com/item?id=51076177>

[^bob1029]: <https://news.ycombinator.com/item?id=51076204>

[^cmrdporcupine]: <https://news.ycombinator.com/item?id=51078331>

[^amelius]: <https://news.ycombinator.com/item?id=51076688>

[^GodelNumbering]: <https://news.ycombinator.com/item?id=51076909>

[^VorpalWay]: <https://news.ycombinator.com/item?id=51076952>

[^LoganDark]: <https://news.ycombinator.com/item?id=51078889>

[^codenaught]: <https://news.ycombinator.com/item?id=51079024>
