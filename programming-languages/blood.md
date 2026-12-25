# Blood 프로그래밍 언어

<https://blood-lang.org/>

<https://github.com/anomalyco/blood>

HN 토론: <https://news.ycombinator.com/item?id=51013015> (619점, 318개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/3llrja/blood_stupidly_fast_language_for> (-2점, 16개 댓글)

GN 토론: <https://news.hada.io/topic?id=39535>

## 소개

Blood는 coding agent인 OpenCode를 만드는 Anomaly가
2026년 12월에 공개한 시스템 프로그래밍 언어다.
Kit Langton이 만들었고 라이선스는 MIT다.
네이티브 실행 파일과 WebAssembly로 컴파일되며,
가비지 컬렉터 없이 ownership 규칙으로 메모리를 관리한다.
컴파일러도 Blood로 작성되어 이전 릴리스로 다음 버전을 빌드한다.

목표는 사람과 agent가 함께 쓰는 빠른 언어다.
파일을 고칠 때마다 검사를 돌려도 부담이 없도록 타입 검사를 매우 빠르게 만들고,
테스트와 검증, 성능 측정 도구를 언어에 함께 담았다.
컴파일러와 표준 라이브러리, 여러 패키지를 합친 저장소는 360만 줄에 이른다.

현재 상태는 pre-alpha다.
ownership 검사기가 안전하지 않은 프로그램을 통과시키는 경우가 남아 있고,
암호와 TLS 구현은 감사를 받지 않았으며, Windows 지원은 실험 단계다.
외부의 pull request는 받지 않는다.

## 언어의 특징

### 함수 서명에 드러나는 의존성

함수는 파일 시스템이나 시계처럼 바깥에서 가져다 쓰는 서비스를 `needs`에,
일어날 수 있는 실패를 `fails`에 적는다.
실제 구현은 프로그램의 시작점이나 테스트에서 `provide`로 연결한다.
테스트에서는 메모리 파일 시스템, 멈춘 시계,
고장을 일으키는 디스크로 바꾸어 끼울 수 있다.
effect system이라고 부르는 방식을 일상적인 의존성 주입에 쓴 셈이다.

### 수명 표기 없는 ownership

Rust와 달리 참조의 수명을 소스에 적지 않는다.
값을 넘기거나 고치는 호출에는 `move`와
`mut`를 써서 읽는 사람이 알아볼 수 있게 한다.
대신 클로저는 변수에 저장하거나 반환하는 데 제약이 있는 second-class 값이다.
숨은 참조 계수도 없고, 정확히 한 번 써야 하는 linear type을 지원한다.

### 언어에 들어 있는 검증 도구

| 도구                   | 하는 일                                                 |
| ---------------------- | ------------------------------------------------------- |
| refinement type        | 1부터 12까지의 정수처럼 값의 조건을 타입으로 적는다     |
| `requires`, `ensures`  | 함수의 입력과 결과 조건을 실행 중에 검사한다            |
| property-based testing | 입력을 많이 만들어 성질을 확인하고 실패한 입력을 줄인다 |
| model checking         | `pkg/verify`로 상태 모델이 갈 수 있는 경우를 탐색한다   |
| structured concurrency | `scope`, `race`, `all`로 함께 시작한 작업을 함께 끝낸다 |

`requires`와 `ensures`는 증명이 아니라 실행 중의 검사다.

### 시작하는 방법

설치 스크립트로 컴파일러를 받은 뒤 다음 명령을 쓴다.
agent에게는 저장소의 `skills/blood` 스킬이 문법과 관례를 알려 준다.

```bash
blood new hello
cd hello
blood check
blood test
blood run
```

## 분석

### agent의 반복 작업에 맞춘 속도

공식 사이트는 360만 줄 코드에서 한 줄을 고친 뒤의
`blood check`가 0.2초라고 소개한다.
HN의 oofbey는 이 설계의 의미를 agent의 학습에서 찾는다.
문법 오류나 ownership 실수를 고칠 때마다 거의 공짜로 확인할 수 있으니,
처음 보는 언어라도 배우기 쉬워진다는 것이다.[^oofbey]
`blood test`가 변경과 관계없는 테스트를 건너뛰는 것도 같은 방향의 선택이다.

### 학습 데이터가 없는 언어

새 언어에는 모델이 배운 예제가 거의 없는데
어떻게 코드를 쓰게 하느냐는 질문이 HN에서 나왔다.[^dcchambers]
vedelope는 Blood 스킬만 주면 작은
open-weight 모델도 잘 쓴다고 답한다.[^vedelope]
webprofusion은 모델이 본 코드를 되풀이하는 데 그치지 않고,
개념을 이해해 새 문법으로 옮길 수 있다고 설명한다.[^webprofusion]
빠른 검사와 짧은 안내서가 학습 데이터의 부족을
메운다는 가설이 Blood의 설계에 깔려 있다.

### 비슷한 시기에 나온 언어들

Lobste.rs의 Student는 최근 쏟아지는 새 언어들이 닮았다고 관찰한다.
런타임이 없고, WebAssembly를 지원하며, borrow checker를
대신할 답과 정형 기법을 연결할 자리를 갖추었다는 것이다.[^student]
pyfisch는 재료 자체는 새롭지 않다고 덧붙인다.[^pyfisch]
GeekNews의 xguru는 앞서 나온 Anthropic의 Rattle이 정확성의 수학적 증명에,
Blood는 빠른 검사와 내장 테스트에 무게를 둔다고 구분한다.[^gn-xguru]
AI 코딩 도구를 만드는 회사들이 도구를 넘어 언어까지 자기 용도에
맞추기 시작했다는 점이 공통된 배경이다.

### 이펙트 표기를 둘러싼 논쟁

csense는 사용자가 넘긴 콜백이나 교체 가능한 백엔드가 디스크나 네트워크를 쓰면,
순수한 문자열 처리 함수까지 그 사실을 서명에 적어야 하느냐고 묻는다.[^csense]
loglog는 콜백의 효과를 제한하거나 효과에 대해 다형적인 함수를
만드는 것이 알려진 해법이라고 답한다.[^loglog]
Blood에서는 라이브러리가 자기 서비스를 정의하고
어느 패키지든 구현을 제공할 수 있어서, 백엔드 예시는 상당 부분 풀린다.
반면 second-class 클로저는 실패의 종류를
이름으로 적을 수 없다는 제약이 문서에 남아 있다.

## 비평

### 검사 속도와 빌드 속도의 차이

빠른 것은 타입 검사이고 빌드는 아니다.
별도 벤치마크 저장소의 100만 줄 시험에서 말단 함수 하나를
고친 뒤의 결과는 다음과 같다.[^benchmarks]

| 작업             | Blood  | Cargo  |
| ---------------- | ------ | ------ |
| 검사             | 0.08초 | 0.54초 |
| 개발용 빌드      | 9.48초 | 0.74초 |
| 테스트 하나 실행 | 1.06초 | 0.67초 |

이 시험은 패키지 50개를 한 줄로 이은 합성 코드이고, 비교 대상도 편집기가 쓰는
rust-analyzer가 아니라 전체를 검사하는 `cargo check`다.[^benchmarks]
저장소가 이런 조건과 진 항목을 함께 공개한 것은 좋은 태도지만,
사이트의 첫인상은 빌드까지 빠르다는 쪽에 가깝다.

### 언어가 아닌 프로그램의 비교

사이트는 Blood로 만든 검색 도구가 ripgrep보다 2.37배,
JSON 도구가 jq보다 15배 빠르다고 내세운다.
ripgrep을 만든 burntsushi는 공개된 측정이 모두 아주 짧고, 스레드를
하나로 고정하면 그런 벤치마크에서 이기기는 쉽다고 지적한다.[^burntsushi]
torginus는 언어의 힘보다 LLM으로 다듬은 전용 SIMD 코드의 결과로 본다.[^torginus]
emnudge는 Rust가 하는 어떤 일을 Blood가
줄였는지 설명해야 설득력이 생긴다고 말한다.[^emnudge]

벤치마크 저장소의 현황도 신중하게 읽어야 한다.
42개 묶음 중 측정값이 집계된 것은 6개이고,
자체 기준을 모두 충족한 것은 PNG 디코딩 하나다.[^benchmarks]
같은 표에서 grep과 WebAssembly 항목은 아직 대기 상태다.[^benchmarks]

### unsafe가 없는 시스템 언어의 범위

Blood에는 `unsafe` 키워드와 원시 포인터가 없다.
chri1423은 그 때문에 임베디드와 운영체제 일부, 그리고
read-copy-update 같은 기법을 사용자가 직접 만들기 어렵다고 본다.[^chri1423]
위험한 코드가 사라지는 것이
아니라 언어 개발자가 맡는 표준 라이브러리로 옮겨 간다.
외부 기여를 받지 않는 현재 정책과 겹치면,
사용자는 필요한 기능을 기다릴 수밖에 없다.

### 아무도 다 읽지 않은 360만 줄

copx는 360만 줄을 사람이 감사하거나 이해했을 리 없다며
이런 소프트웨어의 미래를 걱정한다.[^copx]
stabbles는 self-hosting 컴파일러를 처음 빌드하려면 49MB짜리 바이너리를
믿어야 한다며, C 같은 언어에서 출발하는 경로를 제안한다.[^stabbles]
Lobste.rs에서는 첫 커밋에 약 400만 줄이
한꺼번에 들어간 것도 화제가 되었다.[^thomas0]
mitsuhiko는 약 두 달 동안 개발했으나
그 이력을 공개하지 않은 것이라고 설명한다.[^mitsuhiko]
개발 과정을 볼 수 없는 만큼 신뢰의 근거는 테스트와 독립된 검토에서 나와야 한다.

## 인사이트

### 비용이 거의 없는 피드백의 가치

agent에게 언어를 가르치는 방법은 두 가지다.
많은 예제로 미리 학습시키거나, 틀릴 때마다 빠르게 알려 주는 것이다.
Blood는 두 번째 길이 얼마나 멀리 갈 수 있는지 보는 실험이다.
새 언어를 쓰지 않는 팀도 이 원리는 바로 적용할 수 있다.
모델을 바꾸기 전에, 고칠 때마다 도는 검사를 몇 분에서 몇 초로
줄이는 편이 agent의 결과를 더 크게 바꿀 수 있다.

### 다음 병목으로 옮겨 가는 비용

검사가 0.08초로 줄자 9초가 넘는 빌드가 눈에 띄게 되었다.
타입 검사만으로 맞고 틀림을 알 수 있는 변경에서는 Blood의 장점이
그대로 살아나지만, 실행해 보아야 아는 변경에서는 빌드 시간이 지배한다.
도입을 검토한다면 자기 팀의 변경이 어느 쪽에 많은지부터 세어 보아야 한다.
이 비율이 광고된 배수보다 체감 속도를 더 잘 설명한다.

### 서명이 사람의 검토 도구가 되는 길

사람이 다 읽을 수 없는 양의 코드에서는 무엇을 읽지 않아도 되는지가 중요하다.
`needs`에 네트워크가 없는 함수라면 적어도 그 경로는 덜 의심해도 된다.
다만 이 추론은 검사기가 옳을 때만 성립하는데,
Blood의 검사기에는 아직 구멍이 있고 FFI를 허용하는 설정도 sandbox가 아니다.
이 언어의 성숙도를 볼 때 가장 먼저 살필 지표는 성능 순위가 아니라,
검사기가 놓치는 안전하지 않은 프로그램이 얼마나 줄어드는가다.

### 명세를 정하는 사람의 몫

saagarjha는 형식적으로 검증한다면 무엇에 대해 검증하는지를
누군가 정해야 한다고 말한다.[^saagarjha]
model checking과 property-based testing이 언어에 들어 있어도,
어떤 성질이 참이어야 하는지는 도구가 알려 주지 않는다.
agent가 코드와 성질을 함께 쓴다면 둘이 같은 오해를 나누어 가질 수 있다.
구현은 맡기더라도 지켜야 할 성질은 사람이 먼저 적는
순서가 이런 도구의 효과를 지켜 준다.

---

[^benchmarks]: GitHub, [anomalyco/blood-benchmarks](https://github.com/anomalyco/blood-benchmarks)

[^oofbey]: <https://news.ycombinator.com/item?id=51025962>

[^dcchambers]: <https://news.ycombinator.com/item?id=51018193>

[^vedelope]: <https://news.ycombinator.com/item?id=51013891>

[^webprofusion]: <https://news.ycombinator.com/item?id=51019584>

[^csense]: <https://news.ycombinator.com/item?id=51015566>

[^loglog]: <https://news.ycombinator.com/item?id=51019724>

[^burntsushi]: <https://news.ycombinator.com/item?id=51015044>

[^torginus]: <https://news.ycombinator.com/item?id=51016859>

[^emnudge]: <https://news.ycombinator.com/item?id=51016539>

[^chri1423]: <https://news.ycombinator.com/item?id=51030693>

[^copx]: <https://news.ycombinator.com/item?id=51015108>

[^stabbles]: <https://news.ycombinator.com/item?id=51014754>

[^saagarjha]: <https://news.ycombinator.com/item?id=51014465>

[^student]: <https://lobste.rs/s/3llrja/blood_stupidly_fast_language_for#c_cxuete>

[^pyfisch]: <https://lobste.rs/s/3llrja/blood_stupidly_fast_language_for#c_tnw7dh>

[^thomas0]: <https://lobste.rs/s/3llrja/blood_stupidly_fast_language_for#c_lxgb8q>

[^mitsuhiko]: <https://lobste.rs/s/3llrja/blood_stupidly_fast_language_for#c_znrsca>

[^gn-xguru]: <https://news.hada.io/topic?id=39535#cid72208>
