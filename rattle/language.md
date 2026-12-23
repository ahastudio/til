# Rattle 언어 문법과 타입 시스템

<https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md>

<https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md>

<https://github.com/anthropics/rattle/blob/main/rattle/docs/MACROS.md>

## 소개

Rattle은 Rust를 아는 사람에게 익숙하게 만든 언어다.
값마다 소유자가 하나이고, `&`로 여럿이 읽거나 `&mut`로 하나가 쓴다.
struct, enum, pattern matching, generics, trait, closure, `async`가 있다.
가장 큰 차이는 타입 시스템이 안전함을
보이지 못하는 곳마다 증명을 요구한다는 점이다.

전체 구조와 보증 범위는 [Anthropic의 Rattle](rattle.md),
contract와 증명 작성은 [증명 작성](proofs.md)에서 다룬다.

## crate 구성

| 경로          | 내용                                        |
| ------------- | ------------------------------------------- |
| `src/`        | 코드와 contract(`.rt`), contract 없는 `.rs` |
| `specs/`      | contract가 쓰는 정의, AnTT로 작성           |
| `proofs/`     | 증명, AnTT로 작성                           |
| `lemmas/`     | 다른 crate가 가져다 쓰는 증명               |
| `BUILD.bazel` | `rattle_library` 또는 `rattle_binary` 규칙  |

crate가 약속하는 바를 알려면 contract,
`specs/`, 거기서 가져오는 정의를 읽으면 된다.
`proofs/`는 AnTT가 검사하므로 읽지 않아도 된다.
빌드는 곧 검증이며, Bazel 파일이 unproved로
지정한 모듈을 빼고 모든 증명이 통과해야 성공한다.

```starlark
load("@rattle//bazel:rules.bzl", "rattle_binary")

rattle_binary(
    name = "program",
    deps = ["@rattle//library/std"],
)
```

반복 작업을 줄이는 길은 셋이다.

- `bazel run //PACKAGE:NAME.dev`는 바뀐 부분만 다시 검사한다.
- `proved = False`는 증명을 건너뛰며, 검증된 crate는 여기에 의존할 수 없다.
- `rattle build --unproved`는 Bazel 없이 빌드하고 `--watch`를 지원한다.

증명 없이 빌드한 프로그램에는 안전한 코드라도 아무 보증이 없다.

## 증명 없이 시작하기

`#![dialect(Rust)]`를 붙이거나 `.rs` 파일을 쓰면 Rust 방언이 된다.
이 방언에서는 overflow와 잘못된 index가 panic하고,
float는 NaN일 수 있으며, 선언한 모든 타입을 버릴 수 있다.
다음 함수는 contract와 손으로 쓴 증명 없이도 안전함이 증명된다.

```rattle
fn normalize(word: &str) -> String {
    word.chars()
        .filter(|c| c.is_alphabetic())
        .collect::<String>()
        .to_lowercase()
}
```

이 증명은 안전만 말한다.
프로그램은 여전히 panic하거나 끝나지 않거나 틀린 답을 낼 수 있다.
두 방언은 서로 호출할 수 있어, 큰 `.rs` 코드에서
필요한 타입이나 함수만 `.rt`로 옮겨 contract를 붙일 수 있다.

## Rust와 다른 점

### 연산자가 증명 의무를 만든다

Rattle은 overflow와 범위 밖 접근을 실행 중에 검사하지 않고 증명하게 한다.

| 코드                      | 증명할 것                               |
| ------------------------- | --------------------------------------- |
| `a + b`, `a - b`, `a * b` | overflow가 없다                         |
| `a / b`, `a % b`          | `b`가 0이 아니고 몫이 넘치지 않는다     |
| `a << n`, `a >> n`        | `n`이 음수가 아니고 비트 수보다 작다    |
| `a[i]`                    | `i`가 범위 안이다                       |
| `&a[i..j]`                | 범위 안이고 문자열은 문자 경계에 놓인다 |
| `n as u8`                 | 값이 들어간다                           |
| `f32`, `f64` 연산         | 결과가 NaN이 아니다                     |

wrap이 필요하면 `wrapping_add`,
NaN을 허용하려면 `std::num::MaybeNan<f64>`를 쓴다.
`mul_add`, `hypot`, iterator의 `sum`은 이 의무를
만들지 않아 검증된 프로그램에서도 NaN이 나올 수 있다.

### 타입은 기본이 linear다

| 종류           | scope를 벗어날 때                           |
| -------------- | ------------------------------------------- |
| linear(기본)   | 반드시 한 번 소비해야 하고 그냥 두면 오류다 |
| `Drop`(affine) | 버려도 되고 destructor를 둘 수 있다         |
| `Copy`         | 자유롭게 `memcpy`로 복제한다                |

타입 매개변수도 기본이 linear라서
`T`를 버리는 generic 코드에는 `T: Drop` bound가 필요하다.
linearity가 leak을 막지는 않는다.
`Rc` 순환, static, `Slot`에 값을 남기는 안전한 코드가 있을 수 있다.
linear 값은 `await`를 넘어 살 수 없는데,
future가 거기서 버려질 수 있기 때문이다.

### panic은 abort한다

unwinding이 없다.
panic은 destructor를 실행하지 않고 `SIGILL`로 프로세스를 끝낸다.
stack overflow는 메시지 없이 `SIGTRAP`으로 끝난다.

### generic은 한 번만 컴파일한다

Swift처럼 타입 크기와 method를 실행 중에 넘기고, 필요하면 Rust처럼 특수화한다.
monomorphization은 최적화일 뿐이고,
함수는 bound를 만족하는 모든 타입에 대해 한 번 증명한다.
대신 타입이 너무 크거나 깊게(기본 128) 중첩되면
검증된 프로그램도 실행 중에 abort할 수 있다.

### 모든 타입에 크기가 있다

`str`, `[T]`, `dyn Trait`는 타입이 아니다.
`&[T]`와 `Box<dyn Trait>`는 두 word짜리 library struct다.

## 동시성과 async

- 평범한 `Mutex`는 증명이 필요 없지만 deadlock이 날 수 있다.
- `Mutex<T, Leveled>`는 lock에 level을 주고 높은 것부터 잡음을 증명하게 한다.
- deadlock 없음은 IO 없는 `#[total]` `main`만 증명된다.
- `JoinHandle`을 버리면 thread가 detach된다.
- `Relaxed` atomic은 acquire나 release로 동작한다.

pinning은 언어의 일부라서 future는 `&pin mut`로 poll한다.
`Pin<&mut T>`와 `Pin<Box<T>>`는 `&pin mut T`와 `PinBox<T>`의 별칭이다.
`async` closure는 capture를 아직 빌려줄 수 없고
contract 절을 달 수 없으며, generator는 없다.

## SIMD와 어셈블리

`Simd<T, N>`은 lane 수가 64 이하의 2의 거듭제곱이다.
연산자에는 증명 의무가 없어 정수 lane은 wrap하고 float lane은 NaN이 될 수 있다.
contract는 벡터를 lane의 목록으로 본다.
`asm fn`은 machine code를 직접 쓰되 그 코드가 contract를 만족함을 증명한다.
`asm!`과 `core::arch`는 없다.

## macro

`macro_rules!`는 contract, ghost member, ghost field,
`#[total]` 같은 표시를 만들 수 있으며 아직 잠정 기능이다.

```rattle
macro_rules! counters {
    ($($name:ident: $integer:ty, $limit:literal;)*) => {$(
        pub fn $name(count: $integer) -> $integer
            requires { count < $limit }
            ensures { result ≡ count + 1 }
        {
            count + 1
        }
    )*};
}
```

contract 문자열은 그대로 parse되고 `$name`은 `let`으로 묶인 변수가 된다.
macro는 다른 crate에 contract를 쓸 수 없고,
호출자가 contract 절을 인자로 넘기게 할 수도 없다.
`rattle expand`가 확장 결과를 보여 준다.

## 아직 없는 것

| 영역         | 없는 것                                                    |
| ------------ | ---------------------------------------------------------- |
| 언어         | `static mut`, `union`, `repr(packed)`, `repr(C)` enum      |
| 도구         | procedural macro, build script, package manager            |
| 표준 library | 프로세스 시작, `mmap`, `io_uring`, 대부분의 기능 contract  |
| FFI          | 외부 함수 contract는 공리이며 실행 파일을 덮는 정리가 없다 |
| 디버깅       | line table과 unwind table                                  |
| 대상         | x86-64 Linux(glibc 없음) 하나                              |

contract 문법은 reference가 아직 바뀌는 중이라고 적는다.

## 비평

Rust 문법을 따른 덕에 읽기 시작하는 비용은 낮지만,
같아 보이는 코드가 다르게 동작하는 곳이 있다.
타입이 기본 linear이고 panic이 abort하며, 위협 모델은
방언에서 호출이 Rust와 다른 method를 고를 수 있다고 적는다.
Rust 코드를 그대로 옮길 수 있다는 기대는 이 차이를 확인한 뒤에 가져야 한다.

reference의 「Other rules」 절은 type depth,
`impl Trait`의 크기 증가, lifetime 추론의 예외를 길게 나열한다.
처음 쓰는 사람이 compiler 오류를 만나기 전에는 알기 어려운 규칙들이다.
