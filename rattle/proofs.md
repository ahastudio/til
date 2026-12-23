# Rattle의 contract와 증명 작성

<https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md>

<https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md>

<https://github.com/anthropics/rattle/blob/main/rattle/docs/BY_HAND.md>

## contract

contract는 함수가 가정하는 것과 보장하는 것을 적는다.
중괄호 안은 AnTT 명제이고 실행되지 않는다.

```rattle
#[total]
pub fn max(x: u8, y: u8) -> u8
    ensures { result ≡ specs.larger x y }
{
    if x < y { y } else { x }
}
```

`specs.larger`는 `specs/Lib.antt`에 정의한다.

```antt
from Prim.Native.Nat use ℕ
from native.Bool use ltb
from std.Bool use cond

abbrev pub larger : ℕ → ℕ → ℕ
larger x y = cond (ltb x y) y x
```

contract는 수학적 값을 본다.
`u8`은 자연수, `Vec`는 list이고, 부호 있는 정수는 `ℤ`와 전용 연산자를 쓴다.
`≡`는 같음, `×`는 그리고, `⊎`는 또는, `→`는 함축이다.

| 표기                        | 뜻                                                    |
| --------------------------- | ----------------------------------------------------- |
| 아무것도 없음               | UB와 직접 IO는 없지만 panic하거나 끝나지 않을 수 있다 |
| `requires { P }`            | 호출자가 `P`를 증명한다                               |
| `ensures { Q }`             | 반환하면 `Q`가 성립한다                               |
| `#[never_panics]`           | panic하지 않는다                                      |
| `#[total]`                  | panic하지 않고 끝난다(thread 기아가 없을 때)          |
| `#[unconfined]`             | 종료와 임의의 IO가 가능하다                           |
| `panics_only_if { P }`      | panic하면 `P`가 성립한다                              |
| `requires io`, `ensures io` | 시스템 호출 기록에 관한 조건                          |
| `always io`                 | 시스템 호출마다 성립한다                              |
| `requires*`, `ensures*`     | raw memory를 주고받으며 손 증명이 필요하다            |
| `ghost n: { ℕ }`            | contract만 보는 매개변수                              |

참조의 변화는 `&`는 `x.now`, `&mut`는 `x.old`와 `x.new`로 말한다.

```rattle
pub fn push(&mut self, value: T)
    ensures { self.new ≡ self.old ++ [ value ] }
```

어떤 contract도 stack 고갈을 배제하지 않는다.

## invariant와 model

`ghost` field는 타입의 invariant이고,
`impl Model`은 contract가 그 타입을 무엇으로 볼지 정한다.

```rattle
#[derive(Drop)]
pub struct Even {
    n: u8,
    ghost even: { n % 2 ≡ 0 },
}

impl Model for Even {
    ghost Value = { ℕ };
    ghost Even = { λ n. n };
}
```

값을 만들거나 바꾸는 코드는 invariant를 증명하고,
값을 가진 코드는 그것을 가정한다.
trait도 ghost member를 가져 impl마다 정의하게 할 수 있다.
`std::slot::Slot<T>`는 flag 없는 빈칸이라 부분만 찬 buffer를 안전한 코드로
짤 수 있고, `std::cell::Seen<T>`는 공간을 차지하지 않는 과거 값의 snapshot이다.

## 증명

안전한 코드 대부분은 compiler가 메모리 부분을 증명하고
남은 목표를 이름과 함께 출력한다.
증명은 목표마다 field가 하나인 record 값이다.

```antt
pub max {𝓁} : needs.max-needs {𝓁}
max = record {
  returns = λ known. elim known.if-x-y.branch
    [ inl way ↦ grind_qf | inr way ↦ grind_qf ]
}
```

`?`를 쓰면 빌드가 그 자리에 필요한 것을 알려 준다.
`proofs/Lib.antt`에 default tactic을 지정하면
직접 답하지 않은 목표를 모두 시도한다.

```antt
pub from Rattle.core.specs.Lemmas.Auto use auto as default_tactic
```

여러 목표가 같은 사실을 쓰면 본문에서 `prove!`로 한 번 적는다.

```rattle
let (left, right) = (a / 2, b / 2);
prove! { left + right < 256 };
left + right
```

### 반복문

반복문에는 invariant를, 끝남을 보이려면 감소하는
measure를 `proofs/Invariants.antt`에 준다.

```rattle
#[total]
fn count_above(readings: &[u32], limit: u32) -> usize
    ensures { result ≡ specs.above limit readings.now }
{
    let mut count = 0;
    for &x in readings {
        if x > limit {
            count += 1;
        }
    }
    count
}
```

```antt
abbrev pub count_above {𝓁} : count_above-given {𝓁, _}
count_above = record {
  loop-x = λ now.
    (now.count + above now.limit now.x-iterator
       ≡ above now.limit now.readings.now)
    × (now.count + length now.x-iterator ≤ length now.readings.now);
}
```

invariant의 앞 절반은 `ensures`를 주고 뒤 절반은 `count`가 넘치지 않음을 보인다.

### 공리

증명은 기본으로 공리를 쓸 수 없다.
배중률과 선택 공리가 필요하면 Bazel 파일에 적고,
의존하는 crate도 같은 목록을 적어야 한다.

```starlark
rattle_library(name = "shapes",
               axioms = ["Prim.Axiom.lem", "Prim.Axiom.ac"])
```

검증 결과는 공리의 이름과 타입을 출력한다.

## 손으로 쓰는 증명

raw pointer를 따라가는 코드와 일부 안전한 코드는
separation logic으로 직접 증명한다.
script가 함수의 MIR을 한 statement씩 따라가며 소유한 메모리를 추적한다.

| 단언             | 소유하는 것                                  |
| ---------------- | -------------------------------------------- |
| `room c p`       | 값이 없을 수도 있는 타입 `c`의 자리          |
| `points c q p v` | 몫 `q`의 자리와 값 `v`, 전체 몫만 쓸 수 있다 |
| `raw_bytes p n`  | `p`부터 `n` byte                             |
| `own T m v`      | source 타입 값 `v`가 소유한 전부             |
| `shared T κ m p` | `&'κ T`가 가진 것, 복사할 수 있다            |
| `alive τ`        | lifetime이 끝나지 않게 하는 token            |

`P ∗ Q`는 둘을 따로 소유한다는 뜻이고 `P ⊢ Q`는 `P`를 `Q`로 바꾼다.

| 소스            | MIR               | 증명 단계                      |
| --------------- | ----------------- | ------------------------------ |
| `let mut byte`  | `with_storage`    | `reserving`으로 자리를 얻는다  |
| `= 0`           | `store`           | `storing`                      |
| `&raw mut byte` | `address_of`      | `addressing`, 정렬 사실이 필요 |
| `load`          | `load`            | `loading`                      |
| scope 끝        | `with_storage` 끝 | `releasing`                    |
| 반환            | `return`          | `returning` 뒤 `leaving`       |

호출은 callee의 contract만 본다.
`CanCall`로 주고받는 것을 적고 `by_contract`로 증명한다.
문서는 손 증명이 훨씬 많은 일이라고 적는다.

## 비평

default tactic이 처리하는 범위와 손 증명 사이의 간격이 크다.
예시 `main` 하나의 손 증명이 소스보다 몇 배 길고, `reserving`,
`past_copies`, `leaving` 같은 전용 어휘를 익혀야 한다.

증명은 MIR 위에서 이루어지므로 손 증명을 쓰는
사람은 compiler의 중간 표현을 읽어야 한다.
저자들이 증명을 에이전트가 쓰리라고
가정한 설계라는 점을 고려해야 이 비용이 이해된다.
