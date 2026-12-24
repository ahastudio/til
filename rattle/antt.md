# AnTT proof assistant

<https://github.com/anthropics/rattle/tree/main/antt>

<https://github.com/anthropics/rattle/blob/main/antt/docs/overview.md>

## 소개

AnTT(발음은 “ant”)는 predicative Cartesian
cubical type theory를 구현한 proof assistant다.
[Rattle](rattle.md)의 contract와 증명이 AnTT로 쓰인다.
Cubical Agda와 cooltt에서 가장 직접 영감을 얻었고,
에이전트가 쓴 코드가 대부분인 대규모 검증을 겨냥한다.
그래서 implicit argument와 instance solver는
예측 가능한 알고리즘을 고르고, 대신 주석을 더 요구한다.

## 주요 특징

| 영역      | 내용                                                         |
| --------- | ------------------------------------------------------------ |
| 타입      | indexed, higher inductive type, 계산되는 univalence          |
| 공리      | 배중률 같은 고전 공리는 project가 선택해 켠다                |
| tactic    | `rw`, `simp`, `omega`, `grind`, `cc`, `search`, `reify`      |
| 목표 상태 | Lean과 달리 바뀌는 goal state가 없다                         |
| 펼치기    | 정의는 기본이 불투명하고 `unfolding`, `abbrev`로 연다        |
| 커널      | elaborator가 만든 모든 항을 작은 커널이 다시 검사한다        |
| 확장      | Rust library라서 host가 module, 문법, tactic plugin을 더한다 |
| 편집기    | hole과 `antt lsp`                                            |

의도적으로 `Prop`, K, cumulativity, tactic script, macro, reflection은 없다.

## 예제

순서 없는 자연수 모음을 higher inductive type으로 만들고 합을 구한다.

```antt
infixr 5 ◌∷◌
data Bag : Type 0 where
  [] : Bag
  ◌∷◌ : ℕ → Bag → Bag
  swap : (x y : ℕ) (xs : Bag) → x ∷ y ∷ xs ≡ y ∷ x ∷ xs

sum : Bag → ℕ
sum [] = zero
sum (x ∷ xs) = x + sum xs
sum (swap x y xs i) = add_left_comm x y (sum xs) i

total : sum (7 ∷ 8 ∷ 9 ∷ []) ≡ 24
unfolding sum
total = refl
```

`swap`은 순서를 바꿔도 같은 값이라는 path constructor이고,
`sum`은 그 path 위에서도 정의해야 한다.

## 빌드와 검사

```sh
cargo build --release -p antt -p antt-core
antt check src
```

빌드는 약 15분과 9 GiB 메모리가 든다.
광범위하게 시험한 환경은 x86-64 Linux뿐이며,
macOS에서는 컴파일되지만 시험하지 않았고 cache와 증명된 커널이 없다.

## 커널 두 개

| 커널             | 역할                 | 특징                         |
| ---------------- | -------------------- | ---------------------------- |
| `kernels/judge`  | `antt check`의 판정  | 빠르고, 사람이 통독하지 않음 |
| `kernels/proved` | `antt-core`의 재검사 | Aeneas로 옮겨 Lean에서 증명  |

증명된 커널의 정리는 공리 없는 정의에 모델이
있다는 것, 곧 거짓의 증명이 없다는 것이다.
그 Lean 증명은 공개되지 않았다.
overview는 두 커널 모두 며칠밖에 되지 않았고,
elaborator와 핵심 tactic도 속도를 위해 다시 썼다고 적는다.

중요한 정리는 빈 cache와 느린 커널로 다시 검사한다.

```sh
export ANTT_CACHE_DIR=$(mktemp -d)
antt check src
antt-core --show NAME $ANTT_CACHE_DIR
```

`antt-core --show`는 정리의 타입이 의도한 진술인지 확인할 수 있게 출력한다.

## 신뢰와 알려진 구멍

`antt check`는 빠른 커널, 항을 넘기는 코드, 이전 실행의 cache, 켠 native
extension, `libc`, `num-bigint`, `mimalloc`, Rust toolchain을 신뢰한다.
elaborator가 텍스트를 의도한 진술로 옮긴다는 것도
신뢰하며, 신뢰 코드가 둘을 비교하지는 않는다.

- 남은 cache를 쓰면 낡은 yes가 나온 사례가 있다.
- 공리의 진술 안을 AnTT가 채우면 실행마다 뜻이 달라져 ⊥이 나올 수 있다.
- 서로 다른 빌드의 interface 파일이 섞이면 ⊥을 증명할 수 있다.

overview는 기록에 남길 판정은 빈 cache 폴더나 `--no-cache`로 하라고 권한다.

## 규모와 성능

거의 전체 Mathlib을 옮긴 library를 16코어에서 약 6분에 검사한다(예비 수치).
합성 benchmark에서는 Lean, Agda와 같거나 앞서고,
elaboration은 smalltt보다 최대 약 4.5배 느리다고 한다.

Mathlib 번역은 프로그램이 Lean의 타입과 본문을 항 단위로 옮긴 것이다.
번역 결과를 Lean 자신의 증명 항으로
검사해 약 516,000개 중 하나를 뺀 전부가 통과했다고 적는다.
번역이 Mathlib과 같은 것을 말한다는 점은 직접 증명되지 않았고,
도구와 log 가운데 번역기만 공개되었다.
증명은 `lem`, `ac`, 선택 함수 `eps` 공리에 기대며,
AnTT 규칙에 이들을 더한 모델은 발표된 것이 없다.

## 분석

### 에이전트를 사용자로 둔 설계

바뀌는 goal state가 없고 tactic이 bidirectional type checker의
규칙처럼 동작하면, 증명의 한 부분을 떼어 읽고 다시 쓰기 쉽다.
선언 단위 cache와 병렬 검사는 여러 에이전트가 같은
cache를 나눠 쓰는 상황을 전제한다.

### 검증의 두 겹

빠른 커널로 일하고 느린 증명된 커널로
확정하는 구조는 속도와 신뢰를 분리한 것이다.
다만 증명된 커널은 항이 거짓을 증명하지 않는다는 점만 보이고,
문장이 의도한 것인지는 사람 몫이다.

## 비평

핵심 보증인 Lean 건전성 증명이 비공개라서
외부에서는 저자의 설명을 받아들여야 한다.
overview가 열린 구멍을 상세히 세는 태도는 좋지만,
긴 문장과 내부 행 번호 때문에 위험의 크기를 파악하기 어렵다.

## 인사이트

### 증명은 맞고 문장이 틀린 경우

커널이 아무리 튼튼해도 검사하는 것은 적힌 정리이지 사람이 뜻한 정리가 아니다.
Lean의 공식 문서도 정리가 증명되었는지는 확인할 수 있지만
그것이 의도한 진술인지는 알 수 없다고 구분한다.[^lean-validate]
에이전트가 증명 대부분을 쓰면 이 틈이 커진다.
증명하기 어려울 때 조건을 하나 더하거나 결론을
약하게 바꾸면 검사는 통과하기 때문이다.
사람의 검토는 수천 줄의 증명에서 정리의 진술과 정의로 옮겨 가야 하고,
그 부분은 에이전트가 고칠 수 없는 파일에 따로 두는 편이 안전하다.

### 빠른 판정과 믿을 판정

매번 가장 엄격한 검사를 하면 에이전트가 수없이 시도하기 어렵고,
빠른 검사만 하면 cache나 커널의 버그가 결론에 섞인다.
AnTT는 작업 중에는 빠른 커널과 cache를 쓰고,
중요한 결과만 빈 cache와 느린 커널로 다시 확인하게 한다.
중요한 것은 두 검사가 같은 원인으로 함께 틀리지 않는 것이다.
이 원칙은 일반 소프트웨어의 CI에도 그대로 옮길 수 있다.
개발 중에는 저장된 결과를 써서 빠르게 돌리고,
출시를 결정하는 한 번은 깨끗한 환경에서 다른 경로로 확인하면 된다.

### 사람에게 불편하고 에이전트에게 편한 언어

주석을 더 요구하고 tactic script와 macro를 뺀 선택은
사람이 직접 쓰는 도구라면 큰 단점이다.
타이핑의 비용을 에이전트가 치르면 계산이 뒤집힌다.
짧게 쓰는 기능보다, 어디서 실패했는지가 그 자리에서 드러나고
한 부분을 떼어 고칠 수 있는 성질이 더 값지다.
지금까지의 언어 설계는 사람이 적게 쓰는 쪽으로 발전해 왔는데,
AnTT는 많이 쓰더라도 예측하기 쉬운 쪽을 고른다.
다만 사람이 읽는 비용은 줄지 않으므로, 길어진 증명 가운데 사람이
읽어야 할 부분을 분명히 나누는 일이 함께 필요하다.
[Lean 커널 건전성 버그](../programming/lean-kernel-soundness-bug.md)의
사례처럼 검사기 자신도 틀릴 수 있다는 점 역시 그 구분에 들어간다.

---

[^lean-validate]: Lean Language Reference, [Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
