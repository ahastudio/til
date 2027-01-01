# ARM Jazelle의 Java bytecode 실행

원문: [ARMing Java: digging into an obscure hardware JVM](https://fractalfir.github.io/generated_html/jazelle.html)

HN 토론: <https://news.ycombinator.com/item?id=51076195> (170점, 55개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/vbndef/arming_java_digging_into_obscure>

## 배경

2000년 전후의 휴대 전화는 memory가 수백 KB 수준이어서,
장치에서 JIT compile을 하기도 interpreter로 돌리기도 부담이 컸다.
ARM의 Jazelle은 Java bytecode를 hardware가
직접 실행하게 해 이 문제를 피하려 한 확장이다.
`BXJ` 명령으로 Java 상태에 들어가고,
hardware가 처리하지 못하는 opcode는 software handler로 넘어간다.

FractalFir가 잰 단순 loop에서는 OpenJDK 17의 JIT가 Jazelle보다 2.1배 빨랐고,
interpreter는 Jazelle보다 8.5배 느렸다.
software fallback이 필요 없는
조건이라 Jazelle에 가장 유리한 결과라고 저자는 덧붙인다.

## 실험 환경

대상은 ARM1176JZF-S를 쓰는 Raspberry Pi 1 Model B+다.
Rust로 작은 JVM을 만들고, 1024 byte로 정렬한 handler 표,
Java stack, local 변수, constant pool을 register에 넘긴다.
handler는 호출되는 것이 아니라 jump되는 것이어서, register를 저장하고
Rust 함수를 부른 뒤 `BXJ`로 돌아가는 trampoline이 필요하다.

## 설정 register

| register | 역할                                   |
| -------- | -------------------------------------- |
| c0       | 구현자 ID, 쓰기는 c4 상태를 초기화     |
| c1       | OS 전용, context switch 때 설정 무효화 |
| c2       | Jazelle 활성화                         |
| c3       | 배열 길이와 data, field offset 배치    |
| c4       | 숨은 opcode를 켜는 값                  |

저자는 register를 하나씩 써 보다가 Hackspire 문서에 없는 c4를 찾았다.
Cortex-A9 manual에는 이름과 목적만 있고 opcode의 동작은 없다고 한다.

## 숨은 quickened opcode

c4를 설정하면 `0xd0`부터의 opcode 아홉 종류가 hardware에서 실행된다.

| 동작                    | 대응하는 Java 명령        |
| ----------------------- | ------------------------- |
| field 읽기, 쓰기        | `getfield`, `putfield`    |
| 2 word field 읽기, 쓰기 | long, double의 field 접근 |
| 상수 load 세 종류       | `ldc`, `ldc_w`, `ldc2_w`  |
| static 읽기, 쓰기       | `getstatic`, `putstatic`  |

JVM이 field offset을 한 번 해석한 뒤 원래 명령을
단순한 명령으로 바꿔 쓰는 quickening을 hardware가 지원하는 것이다.
Cortex-A9 문서는 연산 10개를 말하지만, 저자의 Pi에서는 열 번째를 켜지 못했다.

## Jazelle이 사라진 이유

RAM이 싸지고 processor가 빨라졌으며 AOT compile이 퍼졌다.
Android는 처음부터 register 기반의 Dalvik을 써서 Jazelle과
호환되지 않았고, 이후 ART로 옮겼다.
저자는 Android의 성공이 마지막 못 가운데 하나였다고 본다.

david_chisnall은 JIT가 bytecode를 분석하기 쉽도록 최적화하지 않은
bytecode를 원했고, 그 결과 javac가 최적화를 거의 하지 않게 된 것이 이 방식을
어렵게 만든 한 요인이었다고 기억한다.[^david_chisnall]
더 큰 문제로는 stack 기반 명령 집합에서는 명령 수준의 병렬성을
추론하기 어려워 직접 실행에 매우 불리하다는 점을 꼽았다.[^david_chisnall]
또 ARM이 나중에 Jazelle 이름을 Jazelle RCT에 다시 쓰면서
원래 기능을 Jazelle DBX로 바꿔 부르게 됐다고 설명했다.[^david_chisnall-rct]

## HN의 반응

notthetup은 2000년대 후반 Motorola 전화에서 Jazelle이 든 Freescale chip으로
Java를 돌리던 일을 떠올렸고,[^notthetup] christkv는 제한된 hardware에서
Java game의 frame rate를 겨우 맞추기 위한 방편으로 기억했다.[^christkv]
fidotron은 당시 Dalvik은 J2ME VM에 경쟁이 되지 않았고
native 구현 API에 크게 기댔다고 말했다.[^fidotron]

fweimer는 `invokespecial`은 다형 호출이 아니어서
가장 다루기 쉬운 호출 명령이라며 원문의 예시를 바로잡았다.[^fweimer]
throwa356262가 ARM이 문서화하지 않은 이유를 묻자 rjsw는
GPU만큼은 문서화돼 있었다고 답했다.[^rjsw]

저자 FractalFir도 토론에서 질문을 받았다.[^FractalFir]

## 비평

### 측정의 범위

2.1배와 8.5배라는 수치는 단순 loop 하나에서 나왔고
당시 JVM이 아닌 현대 OpenJDK와의 비교다.
object 생성과 method 호출이 섞인 program의 성능은 알 수 없다.

### 추정이 섞인 해석

c4의 opcode를 quickening으로 읽는 설명은 관찰한 stack 효과와
길이가 잘 맞지만, 저자도 이론이라고 표현한다.
hardware 내부의 명령 변환 방식 역시 ARM의 설명에 기댄 것이다.

---

[^notthetup]: <https://news.ycombinator.com/item?id=51118107>

[^christkv]: <https://news.ycombinator.com/item?id=51118180>

[^fidotron]: <https://news.ycombinator.com/item?id=51121477>

[^fweimer]: <https://news.ycombinator.com/item?id=51117878>

[^rjsw]: <https://news.ycombinator.com/item?id=51119205>

[^FractalFir]: <https://news.ycombinator.com/item?id=51121461>

[^david_chisnall]: <https://lobste.rs/s/vbndef/arming_java_digging_into_obscure#c_qwwdcw>

[^david_chisnall-rct]: <https://lobste.rs/s/vbndef/arming_java_digging_into_obscure#c_mvoj3j>
