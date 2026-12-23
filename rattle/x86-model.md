# Rattle의 x86 형식 모델

<https://github.com/anthropics/rattle/tree/main/x86-model>

## 소개

Rattle의 증명이 끝나는 곳은 x86 프로세서와 Linux 프로세스의 형식 모델이다.
Lean과 AnTT 두 판이 있고, Linux 프로세스용 `UserMachine` 모델,
바이너리를 의미론 위에서 돌리는 runner, 예제, 작은 검증 컴파일러가 함께 있다.

| 폴더           | 내용                                          |
| -------------- | --------------------------------------------- |
| `x86`          | decoder, encoder, 명령어, 메모리 순서, paging |
| `x86-user`     | Linux 프로세스                                |
| `x86-run`      | 모델 위에서 바이너리 실행, Linux 부팅         |
| `x86-examples` | Linux, Doom, compiler 등을 돌리는 script      |
| `x86-demo`     | 수식 언어의 검증 컴파일러(Lean)               |

명세는 Intel과 AMD 매뉴얼을 따르며,
매뉴얼과 다르게 동작한 칩 계열의 특수화를 더했다.
메모리 모델은 x86-TSO다.

## 사용법

Lean(elan)으로 빌드하고 AnTT판은 `ANTT_HOME`을 지정한다.

```sh
export ANTT_HOME=/path/to/antt-checkout
./env.sh ./build_all.sh
x86-run/.lake/build/bin/x86-run path/to/binary args...
```

`x86-run`은 sandbox가 아니다.
바이너리의 시스템 호출 상당수를 실제 machine에서
실행하므로 신뢰하지 않는 프로그램은 VM에서 돌린다.

## 모델 위에서 도는 것

| 예제   | 대략 시간 | 내용                                |
| ------ | --------- | ----------------------------------- |
| nginx  | 3분       | TLS 웹 서버                         |
| linux  | 5분       | 부팅해 shell 연결                   |
| java   | 11분      | JIT가 있는 OpenJDK                  |
| gcc    | 14분      | ray tracer 컴파일과 실행            |
| doom   | 15분      | 320x200 70 frame                    |
| kvm    | 15분      | Linux 안의 VM에서 Linux             |
| python | 17분      | CPython과 NumPy                     |
| lean   | 50분      | 모델에 관한 증명을 모델 위에서 검사 |

## 검증 상태

모델은 Claude의 red team과 실제 hardware fuzz를 거쳤다.
실제 시스템이 모델대로 동작한다는 것은 시험한 것이지 증명한 것이 아니다.
주장과 가정은 `x86/docs/CLAIM.md`와 `x86-user/docs/CLAIM.md`에 있다.

## 비평

부팅과 큰 프로그램 실행은 모델의 완성도를 보이지만,
모델이 허용하는 모든 동작이 실제 CPU와 같다는 뜻은 아니다.
가정 밖의 프로세서(새 CPUID 기능, SEV나 TDX VM)에서는 정리가 말하는 바가 없다.
