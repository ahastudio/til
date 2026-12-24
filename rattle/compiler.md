# Rattle 컴파일러와 bootstrap

<https://github.com/anthropics/rattle/tree/main/rattle/compiler>

<https://github.com/anthropics/rattle/tree/main/rattle/bootstrap>

## 소개

Rattle 컴파일러는 Rattle로 쓰였다.
소스를 MIR로 내리고, MIR 위에서 contract를 증명한 뒤,
검증된 backend가 x86-64 Linux 실행 파일을 만든다.
형식 의미는 MIR에 있고 표면 언어에는 아직 없으므로,
소스에서 MIR로 가는 front end는 신뢰해야 한다.

## 파이프라인

```text
Rattle 소스
  │  front end (신뢰)
  ▼
MIR ── borrow checker, proof generator (신뢰하지 않음)
  │         └─ AnTT가 결과를 검사
  │  backend (의미 보존 증명)
  ▼
x86-64 Linux 실행 파일
```

borrow checker와 proof generator는 출력을 AnTT가 검사하므로 신뢰하지 않는다.
여기의 실수는 좋은 프로그램이 거부되거나 증명이
빠지는 손해일 뿐 거짓 정리가 되지 않는다.

## borrow checker

한 함수의 move, mutability, loan, lifetime을 검사하며 아무것도 바꾸지 않는다.

- 한 경로에서는 borrow를 반환하고 다른 경로에서는 끝낼 수 있다.
- 먼저 모든 flow가 모든 지점에 성립한다고 보고 빠르게 검사한다.
- 실패한 loan만 경로별로 따라간다.
- 비용이 borrow 수에 비례하도록, loan이 없는 값은 건너뛴다.
- closure는 만드는 함수보다 먼저 검사한다.
- 재귀를 쓰지 않고 stack을 heap에 둔다.

## backend

| preset | MIR 변환                         | code generator                 |
| ------ | -------------------------------- | ------------------------------ |
| dev    | `quick-specialize`, 한 번의 순회 | `codegen/quick`, 레지스터 할당 |
| O3     | `optimize`, 여러 라운드          | `codegen/optimizing`, IR 두 개 |

둘 다 함수를 `codegen/baseline`에 넘길 수 있고, 셋은 ABI,
linker, 정리 하나를 공유해 코드를 섞을 수 있다.
baseline은 generic 함수의 사본을 하나만 두어 느리다.
dev build는 함수마다 fuel 예산 안에서 특수화, inline, fold를 한 번에 한다.
O3는 `whole_program`으로 모든 crate를 하나로 최적화할 수 있고,
`profile`로 측정 결과를 반영한다.
잘못된 profile은 속도와 stack만 손해 보고 정확성에는 영향이 없다.

검증된 프로그램은 verdict가 전체를 한 번에 컴파일해 backend 정리를 갖는다.
`proved = False`는 crate 단위로 컴파일하며 어떤 정리도 덮지 않는다.

```sh
rattle build --unproved --crate-name app --output app \
  core=core.rti lib=lib/lib.rt,core app=main.rt,core,lib
```

### stack 사용량

같은 프로그램의 두 빌드가 필요한 stack이 크게 다를 수 있다.
중첩 `Vec`를 버리는 시험에서 증명된 dev build는 증명 없는
dev build의 3배, 증명된 baseline build는 10배 넘게 썼다.

## bootstrap

컴파일러가 Rattle로 쓰였으므로 처음에는 다른 것이 컴파일해야 한다.
바이너리 없이 소스만으로 AnTT에서 시작한다.

| 단계 | 만드는 것 | 결과                                  |
| ---- | --------- | ------------------------------------- |
| 0    | Cargo     | AnTT                                  |
| 1    | AnTT      | prover 없는 느린 컴파일러             |
| 2    | 1단계     | 전체 컴파일러                         |
| 3    | 2단계     | O3를 돌릴 만큼 빠른 dev build         |
| 4    | 3단계     | O3 build                              |
| 5    | 4단계     | 4단계와 byte까지 같아야 하는 O3 build |

1단계의 작은 컴파일러는 AnTT로 쓰였고, 별도의 검증된 backend를 쓴다.
컴파일러 빌드는 12코어에서 4~6시간, 메모리 32 GiB가 든다.
최종 `rattle` 실행 파일은 AnTT와 musl을 정적 link하므로 검증 대상이 아니다.
`async`, 어셈블리, 외부 코드가 없는 프로그램은 AnTT만으로
증명을 다시 검사한 뒤 bootstrap backend로 컴파일할 수 있다.

## MIR interpreter

seed가 의미론이 열어 둔 선택을 모두 정하며 MIR 프로그램을 한 번 실행한다.

```text
faulted: Overflow
  thread 0, in factorial at [4]: an assignment
```

`rattle interpret`로 `main`을 돌린다.
backend의 기준으로 쓰고, 아직 증명하지 않은 코드의 UB를 찾는다.
x86-64가 아닌 대상, 인자와 환경 변수,
짧은 read처럼 기계가 허용하지만 드문 실행은 탐색하지 않는다.
interpreter가 의미론과 같다는 증명은 없고,
컴파일러는 상수 계산에 이것을 신뢰한다.

## 분석

### 검증 대상을 좁힌 구조

borrow checker와 proof generator를 신뢰 밖에 두면,
가장 복잡하고 자주 바뀌는 부분의 버그가 건전성에 닿지 않는다.
대신 front end는 신뢰 안에 남는다.

### 정적 검증과 차등 시험의 병행

backend는 증명하고, front end는 독립 컴파일러와
비교하고, interpreter로 fuzz한다.
위협 모델은 이 시험으로 검증된 backend의 오컴파일은 없었지만
front end와 FFI, contract에서 버그 수십 개를 찾았다고 적는다.

## 비평

stack 사용량이 빌드 종류에 따라 10배 넘게 달라지는데,
어떤 contract도 stack overflow를 배제하지 않는다.
검증된 프로그램이 특정 build에서만 죽을 수 있다는 뜻이므로 실행 시험이 필요하다.

bootstrap이 4~6시간 걸려 컴파일러를 직접 확인하는 비용이 높다.
README의 “빠른 컴파일” 목표는 사용자 프로그램의
빌드 시간을 말하며 이 비용과는 다르다.

## 인사이트

### 증명 경계에 모이는 버그

검증된 컴파일러의 버그는 사라지기보다 증명이 끝나는 곳으로 모인다.
C 컴파일러 시험 도구 Csmith의 저자들은 검증된 컴파일러 CompCert에서
잘못된 코드를 만드는 버그를 찾았는데, 증명되지 않은 부분에 있었다.[^csmith]
다른 모든 컴파일러에서 나온 중간 단계의
버그는 CompCert에서는 나오지 않았다.[^csmith]
Rattle의 시험에서 backend 오컴파일은 없고 front end와 FFI,
contract에서 버그가 나온 결과도 같은 모양이다.
그러므로 검증된 컴파일러를 시험할 자원은 전체에
고르게 나누지 말고 신뢰하는 경계에 몰아야 한다.

### 정리가 적용되는 결과물

`rattle`이라는 도구를 썼다는 사실은 보증이 아니다.
같은 소스라도 verdict를 거친 빌드에는 정리가 적용되고,
`--unproved` 빌드에는 아무 정리도 적용되지 않는다.
두 실행 파일은 겉으로 구별되지 않으므로
개발용 결과물이 배포 경로에 섞이면 검증의 의미가 사라진다.
배포 판정은 파일의 존재가 아니라 Bazel verdict의 exit status에 걸고,
어떤 판정에서 나온 파일인지를 결과물과 함께 남겨야 한다.

### 같은 바이트가 증명하는 범위

4단계와 5단계의 결과가 byte까지 같다는 것은
컴파일러가 자기 자신을 다시 만들어도 변하지 않는다는 뜻이다.
같은 오류를 계속 재생산하는 컴파일러도 이 검사를 통과하므로,
일치가 곧 정확성은 아니다.
bootstrap의 더 큰 의미는 미리 만든 Rattle 바이너리를 믿지 않고
소스에서 출발하는 경로가 있다는 데 있다.
4~6시간이라는 비용도 모든 사용자가 치를 필요는 없고,
서로 독립된 몇 곳이 같은 결과를 공개하면 나머지는 그 값과 비교할 수 있다.

---

[^csmith]: University of Utah, [Finding and Understanding Bugs in C Compilers](https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf)
