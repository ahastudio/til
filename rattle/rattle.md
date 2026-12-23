# Anthropic의 Rattle

<https://github.com/anthropics/rattle>

HN 토론: <https://news.ycombinator.com/item?id=50953345> (668점, 381개 댓글)

GN 토론: <https://news.hada.io/topic?id=39251>

## 소개

Rattle은 Anthropic이 연구 프리뷰로 공개한 Rust 유사 dependent type 언어다.
README는 유지보수도 기여도 받지 않는 프리뷰라고 밝히고, 보안 감사를
받지 않았으므로 신뢰할 수 없는 코드의 배포나 검증에는 쓰지 말라고 경고한다.
별도의 프로젝트 사이트는 없고 저장소가 전부다.
저장소는 2026년 12월 17일에 만들어졌고
Rust로 쓰였으며 라이선스는 Apache 2.0이다.

목표는 세 가지다.
첫째는 정확성이다.
프로그램을 실행 파일의 바이트까지 끝에서 끝으로 검증하고,
memory safety를 기본으로 제공하며, 환경에 대한 가정을 명시한다.
둘째는 빠른 컴파일이다.
디버그 빌드가 Rust보다 10배 빠르고, 증분 빌드에서는
수정부터 바이너리까지 100ms 미만을 목표로 한다.
셋째는 빠른 바이너리다.
Rust만큼 표현력이 있어 OS 커널과 드라이버까지 쓸 수 있고,
검증된 self-hosting O3 백엔드가 LLVM O3와 경쟁하는 수준이라고 한다.

저자들은 LLM이 대부분의 코드를 쓰는 시대에 프로그램의 형식 검증(formal
verification)이 정확하고 안전한 소프트웨어 개발의 핵심 기술이라고 믿는다.
더 똑똑한 모델이 더 복잡한 구현의 증명을
기계적으로 만들어 주리라는 전제로 설계했다고 한다.

## 문서 지도

| 문서                          | 내용                                 |
| ----------------------------- | ------------------------------------ |
| [언어 문법](language.md)      | Rust와 다른 점, 타입, 동시성, macro  |
| [증명 작성](proofs.md)        | contract, invariant, tactic, 손 증명 |
| [AnTT](antt.md)               | proof assistant와 커널               |
| [컴파일러](compiler.md)       | borrow checker, backend, bootstrap   |
| [위협 모델](threat-model.md)  | 보장, 신뢰 기반, 알려진 구멍         |
| [검증 예제](examples.md)      | 컴파일러, zlib, ray tracer           |
| [x86 모델](x86-model.md)      | 증명이 끝나는 기계 모델              |
| [parser 버그](parser-bugs.md) | 검증된 parser에서 찾은 버그 셋       |
| [ML 제약 논란](ml-audit.md)   | 감사 글과 저자 답변                  |
| [커뮤니티](ecosystem.md)      | 외부 프로젝트와 반응                 |

## 구성

저장소는 세 덩어리다.

| 폴더         | 내용                                                                 |
| ------------ | -------------------------------------------------------------------- |
| `rattle/`    | 언어 본체: 컴파일러, program logic, 표준 라이브러리, 예제            |
| `antt/`      | AnTT: contract와 증명을 쓰는 dependent type 이론이자 proof assistant |
| `x86-model/` | x86 프로세서와 Linux 프로세스의 형식 모델(Lean과 AnTT 두 판)         |

시작하는 방법은 README가 네 갈래로 안내한다.
Rattle 프로그램을 쓰려면 컴파일러를 소스에서 빌드하고 가이드를 읽는다.
AnTT를 배우려면 입문서(primer)를 읽는다.
AI 모델과 함께 쓰려면 저장소의 `skills` 폴더에 있는 스킬 두 개를 건넨다.
스킬은 Agent Skills 형식이라 쓰는 도구의 스킬 폴더에 복사하면 된다.
x86 모델 위에서 바이너리를 돌리려면 모델의 빌드 안내와 데모 앱을 본다.

## 동작 방식

Rattle 함수에는 AnTT로 쓴 requires와 ensures contract를 붙인다.
README의 예로, `Vec`의 접근자는 경계 검사가 없다.
호출하는 쪽이 인덱스가 범위 안이라는 것을 증명하기 때문이다.

컴파일러는 contract를 컴파일러의 중간 표현인 MIR 위의
proof obligation으로 바꾼다.
상투적인 proof obligation은 borrow checker가 처리하고,
나머지는 tactic이나 손으로 쓴 증명이 맡는다.
`unsafe` 블록도 함께 검증하므로 외부 코드가 없는
검증된 프로그램에는 undefined behavior가 없다.
contract 없는 일반 Rust에서 시작해도
memory safety 증명을 얻을 수 있는 Rust 방언도 지원한다.

MIR에서 x86 Linux 실행 파일로 내리는 백엔드는 의미 보존을 증명한다.
다만 소스 언어 자체의 의미론은 아직 정의되지 않았으므로
소스에서 MIR로 내리는 프런트엔드는 신뢰해야 한다.

컴파일러는 Rattle로 쓰였고 AnTT에서 bootstrap한다.
Cargo로 AnTT를 짓고, AnTT가 돌리는 작은 컴파일러로 진짜 컴파일러를
컴파일한 뒤, 컴파일러가 스스로를 여러 번 다시 빌드해
마지막 두 O3 빌드가 바이트 단위로 같아야 끝난다.
최종 `rattle` 실행 파일은 AnTT와 musl을
정적으로 링크하므로 검증된 대상이 아니다.

AnTT는 predicative Cartesian cubical type theory를 구현한 proof assistant로,
Cubical Agda와 cooltt에서 가장 직접 영감을 얻었다.
에이전트가 쓴 코드가 대부분인 대규모 검증 프로젝트를 겨냥해,
implicit argument와 instance solver는 예측 가능한 알고리즘을
고르는 대신 사용자가 주석을 더 달게 했다.
tactic에는 Lean과 달리 바뀌는 목표 상태가 없고,
작은 커널이 elaborator가 만든 모든 항을 다시 검사한다.
Lean의 Mathlib 대부분을 옮긴 번역본을 16코어에서 약 6분에 검사한다(예비 수치).

## 보증의 범위

README와 위협 모델 문서는 증명이 무엇을 보장하고
어디서 끝나는지 비교적 자세히 적는다.

검증된 빌드의 실행 파일은 모든 입력과 스레드 스케줄에서 미정의 동작이 없고,
`main`의 contract를 지키며, `main`이 total이고
스레드가 굶지 않고 Linux가 런타임의 호출에 응답하면 종료한다.
시간, 메모리 사용량, side channel은 주장하지 않는다.
검증된 프로그램도 스택이나 힙이 모자라 중단될 수 있고,
백엔드 정리는 모든 호출에서 스택 오버플로를 허용한다.

trusted computing base에는 AnTT의 커널, elaborator, 캐시,
프런트엔드, MIR 의미론과 프로그램 논리의 정의, 정리의 진술,
x86과 Linux 모델, 드라이버, `rattle` 실행 파일, 빌드 시스템이 들어간다.
위협 모델은 AnTT의 커널과 elaborator가 새것이고
사람이 커널을 한 줄씩 읽어 본 적이 없다고 적는다.
외부 코드(FFI)의 contract는 공리가
되므로 거짓 공리 하나가 모든 보증을 무효로 한다.

알려진 구멍으로는 낡은 AnTT 캐시 파일 때문에 거짓 명제가
통과된 적이 있다는 점과, elaborator의 추론에 기대는 사용자 정의
공리의 의미가 라이브러리 빌드 순서에 달릴 수 있다는 점이 있다.
기계 가정으로는 디버거가 붙지 않고, 프로그램이 `/proc`으로
자기 메모리를 쓰지 않으며, 프로세서와 커널에 버그가 없다는 것 등이 있다.
x86과 Linux 모델이 실제와 맞는지는 증명이 아니라 테스트로 확인했다.

지원 대상은 glibc 없는 x86-64 Linux뿐이고,
컴파일러 빌드는 12코어에서 4~6시간, 메모리 32GiB가 필요하다.

README의 보안 항목에는 위 내용 말고도 몇 가지가 더 있다.
AnTT와 Rattle 모두 알려진 구멍이 있고
더 있을 수 있으므로 프로덕션에는 쓰지 말라고 한다.
검사는 악의적인 빌드 파일이나 위조된 캐시를 막아 주지 않으므로
AnTT와 Bazel의 캐시를 믿지 않는 사람이나 작업과 공유해서는 안 된다.
증명 없이 빌드한 프로그램에는 Rattle이 아무 보증도 하지 않는다.
`tools`와 `tests` 폴더의 스크립트는 신뢰하는 입력에만 쓴다.

## 데모

검증된 컴파일러 예제는 작은 수식 언어를 x86 실행 파일로 컴파일한다.
명세는 인터프리터이고, 정리는 한 줄이다.
Linux가 생성된 바이트를 실행했을 때 출력이 인터프리터의 반환값과 같다는 것이다.

검증된 zlib은 압축 해제 속도가 README의 예비 벤치마크에서
가장 빠른 비검증 라이브러리 libdeflate의 약 1.5배다.
세 가지 구현(lean-zip 알고리즘을 옮긴 것, 더 빠른 알고리즘,
거기에 AVX-512 인라인 어셈블리까지 더한 것)이 같은 500줄짜리 명세를 증명한다.
이 예제의 README는 목적이 더 나은 zlib을 내놓는 것이 아니라 작은
명세에 대한 검증과 공격적인 최적화가 함께 가능함을 보이는 것이라고 밝힌다.

검증된 레이 트레이서는 실수 위의 물리에서 출발해 부동소수점,
SIMD, 스레드까지 증명하고, 수백만 개의 도형에서 업계 레이
트레이서와 경쟁할 만한 속도를 낸다(예비 수치).

AnTT 쪽에서는 Mathlib의 23만 개 넘는 정리를 번역해 검사하고,
Levent Alpöge가 Claude와 쓴 일반화 리만 가설의
Lean 증명을 1.4GB의 AnTT 증명 항으로 번역해 검사했다.
이 증명은 아직 동료 심사를 받지 않았다.
x86 모델 쪽에서는 Linux가 네 프로세서 위에서 리셋부터 셸까지 부팅하고,
GCC, Python, JIT이 있는 Java, nginx, Doom이 돌고,
심지어 Lean이 모델 위에서 모델에 대한 증명을 검사한다.

## 열린 질문

README는 해결하지 못한 문제 열 가지를 열린 질문으로 적는다.

| 주제                     | 질문                                                                                                                                      |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| effect system            | contract가 시스템 호출, panic, 비종료 여부를 말할 수 있지만 문장마다 방식이 다르다. 이를 표면 언어의 effect system으로 통합할 수 있는가   |
| contract 가독성          | AnTT를 모르는 사람이 읽을 수 있게 contract를 쓰는 방법과, 형식 기법을 쉽게 도입하게 하는 설계                                             |
| abort-freedom            | 의미론이 스택과 힙 오버플로를 모델링하지만 이를 배제하는 장치는 아직 없다. 자원 한도를 contract에 어떻게 쓰고 최적화 백엔드에 넘길 것인가 |
| liveness와 constant-time | 종료는 증명하지만 liveness나 타이밍과 side channel에 관한 보안 성질은 보이지 못한다                                                       |
| FFI                      | C 호출은 선언된 contract를 공리로 받으며 결과 실행 파일을 덮는 정리가 없다. 언어 사이에 정리를 쉽게 합성할 수 있는가                      |
| 커널 개발                | 고신뢰 커널 개발에 이상적이지만 freestanding target, 하드웨어 모델, 호출 규약을 따르지 않는 어셈블리 stub이 필요하다                      |
| 더 많은 타깃             | 지금은 glibc 없는 x86-64 Linux뿐이다. 라이브러리 crate를 여러 아키텍처와 OS에 걸쳐 증명하는 방법                                          |
| 검증 규모                | 지금은 사용자 공간의 Linux 프로세스 하나를 검증한다. 대규모 분산 시스템의 정리로 어떻게 키울 것인가                                       |
| 점진적 도입              | 기존 Rust crate 그래프, 그리고 JavaScript, JVM, .NET 같은 다른 생태계에서 조금씩 도입하는 방법                                            |
| 툴체인과 패키지 관리     | Bazel로 움직이는 monorepo를 전제하며 패키지 레지스트리는 없다                                                                             |

이 가운데 contract 가독성, FFI, 점진적 도입,
지속성은 아래 비평과 분석에서 댓글이 같은 문제를 짚은 대목과 겹친다.

## 계보

README는 가장 큰 빚을 진 연구를 갈래별로 밝힌다.

Rust에서는 문법, 타입 시스템, MIR, 표준 라이브러리를 따르고,
borrow checker는 Polonius를 따른다.
pinning 설계는 withoutboats의 Pinned Places 글에서 가져왔다.
프로그램 논리는 Iris, RustBelt, RustHornBelt,
RefinedRust, Nola 같은 RustBelt 계열 연구 위에 있다.
MIR의 의미론은 MiniRust와 Miri, Interaction Trees, Choice Trees, VIP를 참고했다.
종료와 deadlock 자유는 Leino 등과 Jacobs 등의 연구, Ghost Signals를 따른다.
백엔드의 증명은 CompCert와 Concurrent CompCert,
약한 메모리 모델 아래의 최적화 컴파일러 추론 연구를 따른다.
generics는 Swift에서, 많은 최적화는 LLVM에서,
컴파일러의 data-oriented 설계는 Zig에서, 할당기 설계는 Mimalloc에서 가져왔다.
AnTT는 Cartesian cubical type theory와 higher inductive type을 구현하며
cooltt, redtt, Agda, András Kovács의 cctt와 smalltt를 참고하고,
라이브러리는 Lean과 Mathlib을 따른다.
x86 모델은 표준적인 비결정적 연산 의미론으로 프로세서를 기술하고,
명령어 의미론은 Intel과 AMD 매뉴얼 및 실험 데이터의
합성에 기반하며, 메모리 모델은 x86-TSO다.
전체 목록은 Rattle의 관련 연구 문서와 AnTT의 출처 문서, NOTICE에 있다.

## 분석

### Lean 대신 새 언어를 만든 이유

kccqzy는 문법이 Lean과 닮았고 dependent type이므로 Lean을
개선해 컴파일을 빠르게 하면 되지 않았느냐고 물었다.[^kccqzy]
저자 중 한 명인 sujayakar는 Rust만큼 표현력이 있어 메모리를 직접 다루고
인라인 어셈블리를 쓸 수 있어야 했는데, Lean과 Agda와 AnTT는 본질이
함수형 언어라서 이를 자연스럽게 확장하기 어렵다고 답했다.[^sujayakar-lean]

그래서 설계는 둘로 갈린다.
AnTT는 온전한 dependent type의 함수형 언어이고,
Rattle은 Rust에 가까운 타입 시스템의 시스템 언어이며,
둘은 requires와 ensures contract와 ghost field로 이어진다.
sujayakar는 Rattle을 MIR의 deep embedding을 AnTT 안에서 쓰고
증명하기 위한 좋은 표면 언어로 볼 수 있다고 했다.[^sujayakar-split]
egorelik은 dependent type과 선형·아핀 타입을 일관되게 묶은 방식을 기대했지만
가이드에서 dependent type을 찾지 못했다고 적었는데,[^egorelik]
두 언어로 나눈 설계가 그 질문에 대한 답인 셈이다.

### 증명이 닿는 범위와 프런트엔드

pastel8739는 contract가 Rattle로 쓰였기 때문에
프런트엔드를 신뢰해야 하는 것이냐고 물었다.[^pastel8739]
rohany는 명세가 AnTT로 쓰이고 검증은 AnTT 항으로
내장된 MIR과 AnTT contract 사이에서 이루어지므로,
신뢰하는 것은 Rust 유사 프런트엔드의 desugaring뿐이고 MIR에서 x86으로
내리는 부분은 검증되어 신뢰하지 않아도 된다고 설명했다.[^rohany-frontend]
bdrisc는 Rattle과 MIR의 관계가 AnTT 소스 문법과 코어 항의 관계와 같다고 보탰다.
contract가 AnTT에 제대로 들어가기만 하면,
그 contract를 만족하는 바이너리는 어떻게 얻었든 contract를
만족하므로 보안상 프런트엔드의 정확성은 크게 중요하지 않다.
문제는 명세가 원하는 모든 것을 아직 담지 못한 경우로, memory safety contract만
붙인 라이브러리에서 `return 0`도 memory safe라는 예를 들었다.[^bdrisc-mir]

### memory safety의 몫

dooglius는 정확성을 증명한다면 훨씬 강한 주장이므로
memory safety를 따로 챙기는 이유가 무엇이냐고 물었다.[^dooglius]
sujayakar는 memory safety가 프로그램에서 기본으로
증명할 수 있는 좋은 정리이고, 기능 명세를 공식화하느라 시간을
쓰지 않아도 이미 쓸모가 크다고 답했다.[^sujayakar-memory]
README의 Rust 방언 설명과 같은 방향이다.
일반 Rust에서 시작해 memory safety 증명부터 얻고,
필요한 곳에서 기능 정확성으로 올라가는 경로다.

### 사람이 읽는 코드의 자리

nyc_pizzadev는 AI 시대의 새 언어에 사람이
이해할 수 있음이라는 네 번째 기둥이 필요하다고 했다.[^nyc_pizzadev]
cyanmagenta는 반대로 사람들이 어셈블리를 쓰다 컴파일러가
대신하게 된 것처럼 앞으로는 높은 수준의 명세를 쓰고
AI가 구현과 증명을 맡게 되리라고 보았다.[^cyanmagenta]
Paul-E는 에이전트가 Dijkstra가 말한 의미의 새 추상 수준은 아니라고 반박했다.
추상화는 모호해지려는 것이 아니라 정확해질 수 있는 새 의미 수준을 만드는 일인데,
에이전트에게 맡기면 빈틈을 알아서 채우므로 정확하지 않다는 것이다.
그는 Rattle이 에이전트를 컴파일러처럼 정확하게 쓰려는
시도로 보인다고 했다.[^paul-e]

saagarjha는 Anthropic이 의존하는 코드를 모델로 빠르게 다시 쓰고 형식 검증을
확장해 보안을 확보하려는 노력에서 나온 결과물이라고 짐작했다.[^saagarjha]
이는 댓글 작성자의 추측이다.

## 비평

### 정리의 진술이 충분히 설명되지 않았다

johnbender는 컴파일러의 refinement theorem을 평가하려고 여러 단계의 README를
따라갔지만, 공정성(fairness)이 강한지 약한지 같은 가정에 대한 설명은 없고
지원하지 않는 사례의 목록만 있었다고 했다.[^johnbender]
CompCert도 동시성을 지원하지 않는 등 한계가 있지만
그쪽은 동료 심사를 거친 문헌에 일관된 설명이 있다는 점과 대비했다.
m_koster도 weak fairness인지 strong fairness인지에 따라 증명이
보장하는 바가 달라진다고 물었다.[^m_koster]
rohany는 x86 수준과 MIR 수준 모두에서 weak fairness를 가정하며,
MIR이 x86의 공정성 가정을 가져온다고
답하고 해당 코드의 위치를 알려 주었다.[^rohany-fairness]
답이 README가 아니라 댓글로 나왔다는 점이 지적의 핵심이다.

### 증명 도구의 신뢰

gr_norm은 proof assistant와 명세 언어가 모든 것의 신뢰 뿌리가
되므로 vibe coding해서는 안 되는 소프트웨어라고 우려했다.[^gr_norm]
bdrisc는 정확한 커널이 중요하다는 데 동의하면서도, 지난 몇 달 사이 에이전트
레드팀이 Lean 커널의 버그를 사람만 검토했을 때보다 훨씬 많이 찾았다고 반박했다.
AnTT는 커널을 작고 이론에 가깝게 유지했고, 광범위한 레드팀 작업을 거쳤으며,
Aeneas로 정확함을 증명한 두 번째 독립 “느린” 커널을 함께 냈다고
했다(그 증명은 아직 공개되지 않았다).[^bdrisc-kernel]
Lean 커널의 건전성 버그가 어떤 모양이었는지는
[Lean 커널 건전성 버그 문서](../programming/lean-kernel-soundness-bug.md)에
있다.
위협 모델은 AnTT 커널을 사람이 한 줄씩 읽어 보지 않았다고 스스로 적는다.
두 번째 커널의 증명은 공개되지 않았으므로 외부에서 검토할 수 없다.

### contract의 가독성

jopsen은 hello world를 보고 코드에 사전 조건과 사후 조건이
흩어져 있기를 원하는지 의문이 들었다고 했다.[^jopsen]
그는 이런 불변식이 컴파일러 안의 낮은 수준 에이전트가 발견할 기술적 세부이고,
사용자가 신경 쓰는 것은 높은 수준의 명세라고 보았다.
README의 열린 질문 가운데 AnTT에 익숙하지 않은
사람이 읽을 수 있게 contract를 쓰는 방법, 그리고
형식 기법을 쉽게 도입하는 길을 어떻게 설계할지가 같은 문제를 가리킨다.

### 목적과 지속성

jakobnissen은 프로그래밍 언어는 수십 년이 걸리는 일이므로 회사가
감당하기 어렵다면서 Rattle의 목적이 무엇이냐고 물었다.[^jakobnissen]
sujayakar는 학술적 탐구와 에이전트 우선 언어에 대한 실전 경험 수집의 중간이며,
완전히 검증된 시스템 소프트웨어가 O3 수준에서 가능하다는
생각을 알리는 것이 목표라고 답했다.[^sujayakar-purpose]
yosefk는 Rust와의 상호 운용과 거버넌스를 물으며
Anthropic의 언어에 걸기는 겁이 난다고 했다.[^yosefk]
sujayakar는 FFI가 지금은 C뿐이고
점진적 이전을 탐색하고 싶다고 답했고,[^sujayakar-ffi]
거버넌스는 아직 연구 프리뷰 단계라서 나중에 더 알리겠다고 했다.
README가 유지보수도 기여도 받지 않는다고 적은 점도 이 질문과 맞닿아 있다.

## 인사이트

### 검증의 부담은 명세 검토로 옮겨 간다

위협 모델은 증명을 읽지 않고도 프로그램을 신뢰할 수 있게 하는 것을 목표로
하지만, contract와 그것이 가져오는 명세는 여전히 사람이 검토해야 한다고 적는다.
에이전트가 코드와 증명을 쓰는 환경에서 사람의 일은
명세가 원하는 것을 다 담았는지 보는 쪽으로 이동한다.
memory safety만 있는 contract에서 `return 0`이
통과한다는 예가 그 위험을 보여 준다.

### “검증됨”을 이분법으로 읽지 않는다

신뢰 기반의 목록, 알려진 구멍, 기계 가정이 문서에 나뉘어 적혀 있다.
검증된 프로그램을 쓸 때는 이 목록 가운데 자신의 환경에서 깨질 항목(디버거,
외부 코드, 캐시 공유, 스택 한도)이 무엇인지 따져 본다.

### 도입은 memory safety부터

일반 Rust 코드에서 memory safety 증명을 먼저 얻고 필요한 모듈에서만 기능
contract를 추가하는 경로가 README와 저자 답변 양쪽에서 나온다.
증명 부담이 큰 도구를 시험할 때는 한 번에 전체 기능 명세를
목표로 하지 않고 가장 값싼 정리부터 시작하는 편이 현실적이다.

---

[^kccqzy]: <https://news.ycombinator.com/item?id=50955955>

[^sujayakar-lean]: <https://news.ycombinator.com/item?id=50957144>

[^sujayakar-split]: <https://news.ycombinator.com/item?id=50955457>

[^egorelik]: <https://news.ycombinator.com/item?id=50954357>

[^pastel8739]: <https://news.ycombinator.com/item?id=50955986>

[^rohany-frontend]: <https://news.ycombinator.com/item?id=50956206>

[^bdrisc-mir]: <https://news.ycombinator.com/item?id=50959112>

[^dooglius]: <https://news.ycombinator.com/item?id=50953889>

[^sujayakar-memory]: <https://news.ycombinator.com/item?id=50955803>

[^nyc_pizzadev]: <https://news.ycombinator.com/item?id=50953679>

[^cyanmagenta]: <https://news.ycombinator.com/item?id=50954018>

[^paul-e]: <https://news.ycombinator.com/item?id=50954573>

[^saagarjha]: <https://news.ycombinator.com/item?id=50953881>

[^johnbender]: <https://news.ycombinator.com/item?id=50954121>

[^m_koster]: <https://news.ycombinator.com/item?id=50955181>

[^rohany-fairness]: <https://news.ycombinator.com/item?id=50956033>

[^gr_norm]: <https://news.ycombinator.com/item?id=50954483>

[^bdrisc-kernel]: <https://news.ycombinator.com/item?id=50958337>

[^jopsen]: <https://news.ycombinator.com/item?id=50956956>

[^jakobnissen]: <https://news.ycombinator.com/item?id=50954839>

[^sujayakar-purpose]: <https://news.ycombinator.com/item?id=50955111>

[^yosefk]: <https://news.ycombinator.com/item?id=50955190>

[^sujayakar-ffi]: <https://news.ycombinator.com/item?id=50956103>
