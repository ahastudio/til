# Rattle 위협 모델

<https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md>

<https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL_DETAILS.md>

## 소개

위협 모델의 목표는 증명을 읽지 않고도 프로그램을 신뢰하게 하는 것이다.
작성자가 부주의하거나 지름길을 찾아도 증명에 구멍이나 새 공리를 넣을 수 없고,
specification은 `proofs/`에 의존할 수 없다.
다만 contract와 specification, 가져온 `lemmas/`는 사람이 검토해야 한다.
적대적인 소스, 의존성, 빌드 파일, 빌드 머신의 공격자는 방어 대상이 아니다.

## 보장

신뢰 기반이 옳다면 검증된 실행 파일의 모든 실행은 다음을 만족한다.

- 모든 입력과 thread 스케줄에서 UB가 없다.
- `main`의 contract를 지킨다.
- `main`이 total이고 thread가 굶지 않고 Linux가 응답하면 종료한다.

stack, heap, thread 같은 자원이 모자라 abort할 수 있고,
backend 정리는 모든 호출에서 stack overflow를 허용한다.
시작하자마자 overflow하는 프로그램은 어떤 contract도 만족하므로,
진행하는지는 실행해 봐야 안다.
시간, 메모리, side channel은 주장하지 않는다.
IO contract는 시스템 호출을 말하며 disk에 남는 결과를 말하지 않는다.

## 신뢰 기반

| 구성               | 신뢰하는 것                                          |
| ------------------ | ---------------------------------------------------- |
| AnTT               | 커널, elaborator, cache, Rattle과의 연결             |
| front end          | 소스를 MIR로 내리고 contract를 읽는 부분             |
| 정의               | MIR 의미론, program logic, 정리의 진술, 표준 library |
| 기계 모델          | x86과 Linux 모델(Lean판은 시험, 증명 아님)           |
| driver             | AnTT를 부르고 결과에 따라 실행 파일을 쓰는 코드      |
| `rattle` 실행 파일 | bootstrap, link한 AnTT와 musl                        |
| 빌드               | Bazel, 빌드 규칙, cache, SHA-256                     |

## 기계 가정

x86-64-v3 프로세서와 Linux 6.18처럼 동작하는
kernel을 가정하며 실행 중에 검사하지 않는다.

- 디버거가 붙지 않고 다른 프로세스가 메모리와 실행 파일을 바꾸지 않는다.
- 프로그램이 `/proc`의 자기 메모리 같은 특수 파일을 열지 않는다.
- 시작할 때 file descriptor 0, 1, 2가 열려 있다.
- 자원 한도와 seccomp filter가 runtime의 호출을 막지 않는다.
- `SIGKILL`과 구독한 signal만 받는다.

모델은 드문 실행 일부를 놓치는 것으로 알려져 있고,
정리는 그것에 대해 아무 말도 하지 않는다.

## 외부 코드와 공리

외부 함수의 contract는 공리가 되며, 거짓 공리 하나가
memory safety를 포함한 모든 보증을 무효로 한다.
공리는 `NAME.verdict.axioms`에 기록된다.
이런 프로그램은 MIR까지만 검증되므로 backend 처리,
linker, libc, 실행 파일의 나머지도 신뢰해야 한다.
`lem`과 `ac`를 켜면 AnTT가 일관적이라고 기대하지만 증명되지는 않았다.

## 알려진 구멍

| 구멍                  | 내용                                                        |
| --------------------- | ----------------------------------------------------------- |
| 낡은 AnTT cache       | 낡은 파일로 거짓 contract를 검증한 적이 있다                |
| 사용자 정의 공리      | 추론이 채운 부분 때문에 뜻이 빌드 순서에 달릴 수 있다       |
| 빌드 중 편집          | 결과가 이전 내용을 가리킬 수 있다                           |
| 오해를 부르는 절      | pattern의 `Some LIMIT`은 새 변수라 모든 `Some`에 맞는다     |
| link하지 않은 library | 일부 검사가 전체 프로그램에서만 돌아 거짓 contract가 남는다 |

contract가 보이는 것보다 적게 말하는 경우를 경고
없이 통과시킨다는 점이 가장 조심할 부분이다.

## front end의 알려진 버그

front end의 정확성은 최선의 노력이며, 일부 프로그램을 조용히 잘못 컴파일한다.
그런 프로그램도 verdict를 받는데,
증명은 소스가 아니라 front end가 만든 MIR을 말하기 때문이다.

- 우리 생각과 다른 method가 선택될 수 있다.
- derive한 `partial_cmp`가 `cmp`를 부르고 derive한 `clone`이 복사할 수 있다.
- 한 함수의 두 pointer가 서로 다르다고 나올 수 있다.
- `f()?`의 타입을 정할 것이 없으면 `!`가 아니라 `()`가 된다.

## 시험 방법

| 대상       | 방법과 결과                                                        |
| ---------- | ------------------------------------------------------------------ |
| front end  | 독립 컴파일러와 약 26,000개 생성 프로그램 비교, 오컴파일 포함 발견 |
| backend    | MIR interpreter로 fuzz, 정의된 동작에서 다른 결과 없음             |
| Linux 모델 | Linux 6.18과 비교, thread 프로그램 절반가량은 건너뜀               |
| contract   | 에이전트 공격으로 소스보다 적게 말하는 경우를 반복해 발견          |
| prover     | 약 230개와 1,000개 넘는 거짓 주장 시험, 알려진 구멍 밖 오판 없음   |
| AnTT 커널  | 이전 toolchain으로 하루 오전 공격, 이후 변경이 있었다              |

## 분석

### 보증을 문장으로 쪼개 적기

보장, 신뢰 기반, 기계 가정, 알려진 구멍, 시험 방법을 따로 적으면
사용자가 자기 환경에서 깨질 가정을 찾을 수 있다.

### 신뢰 기반은 생각보다 넓다

backend가 증명되어도 front end, AnTT, 모델,
driver, bootstrap, Bazel이 모두 신뢰 대상이다.
“끝에서 끝까지 검증”은 이 목록 위에서 읽어야 한다.

## 비평

시험 대부분이 에이전트의 공격과 검토에 기대며, 사람의 독립 검토는 언급이 적다.
문서 스스로 검색할 때마다 버그를 찾았으니 더 있다고
적으므로, 버그가 없다는 근거로 읽을 수 없다.

## 인사이트

검증된 프로그램을 쓰기 전의 점검 순서는 다음이 실용적이다.

1. verdict의 공리 목록을 읽는다.
2. contract와 specification이 원하는 것을 말하는지 본다.
3. 빈 cache에서 빌드한다.
4. 디버거, seccomp, 자원 한도 같은 기계 가정이 배포 환경에서 성립하는지 본다.
5. 실제로 실행해 stack overflow 없이 진행하는지 확인한다.

parser에서 specification이 의도와 어긋난 사례는
[parser 버그](parser-bugs.md)에 있다.
