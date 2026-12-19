# ZRuby: Zig로 만든 Ruby 구현체

<https://github.com/tenderlove/zruby>

HN 토론: <https://news.ycombinator.com/item?id=50906148> (302점, 52개 댓글)

GN 토론: <https://news.hada.io/topic?id=39069>

## 목차

- [소개](#소개)
  - [현재 구현 범위](#현재-구현-범위)
  - [로드맵](#로드맵)
  - [저자의 개발 순서와 계획](#저자의-개발-순서와-계획)
- [아키텍처](#아키텍처)
  - [컴파일러](#컴파일러)
  - [인터프리터](#인터프리터)
  - [타입](#타입)
  - [정적 보장 지시자](#정적-보장-지시자)
  - [GC와 스레드](#gc와-스레드)
  - [C 확장](#c-확장)
- [사용법](#사용법)
- [CRuby와 다른 점](#cruby와-다른-점)
- [기여 정책](#기여-정책)
- [분석](#분석)
  - [호환성을 내주고 정적 지식을 사는 설계](#호환성을-내주고-정적-지식을-사는-설계)
  - [ZJIT 경험을 재사용하는 계획](#zjit-경험을-재사용하는-계획)
  - [인터프리터와 JIT과 AOT을 한 파이프라인에 묶는 순서](#인터프리터와-jit과-aot을-한-파이프라인에-묶는-순서)
  - [Zig를 고른 이유가 C 확장 컴파일에 있다](#zig를-고른-이유가-c-확장-컴파일에-있다)
  - [정적 컴파일보다 speculative JIT](#정적-컴파일보다-speculative-jit)
- [비평](#비평)
  - [호환성의 경계가 아직 정해지지 않았다](#호환성의-경계가-아직-정해지지-않았다)
  - [에이전트가 이식을 대신해 준다는 전제](#에이전트가-이식을-대신해-준다는-전제)
  - [타입 주석의 의미가 구현마다 달라진다](#타입-주석의-의미가-구현마다-달라진다)
  - [CPU가 병목이 아닌 애플리케이션](#cpu가-병목이-아닌-애플리케이션)
  - [빌드 의존이 한 언어에 모이지 않는다](#빌드-의존이-한-언어에-모이지-않는다)
  - [대안 구현은 이미 여럿 있다](#대안-구현은-이미-여럿-있다)
- [인사이트](#인사이트)
  - [호환성 계약을 설계 변수로 다루기](#호환성-계약을-설계-변수로-다루기)
  - [시험대는 큰 코드베이스](#시험대는-큰-코드베이스)
  - [JIT의 이득을 비교할 때 기준선](#jit의-이득을-비교할-때-기준선)
  - [기여자를 관리하는 방식의 변화](#기여자를-관리하는-방식의-변화)

## 소개

ZRuby는 Ruby와 Rails 코어 팀의
Aaron Patterson(tenderlove)이 Zig로 쓰는 Ruby 구현체다.
구문 분석은 Prism 파서가, 가비지 컬렉터(GC)는 MMTk가 맡는다.
목표 버전은 Ruby master이고 README는 현재 4.1이라고 적는다.
객체 관계와 내부 구조는 CRuby와 비슷하지만
가상 머신은 레지스터와 레지스터 전송 언어(RTL)를 쓴다.
컴파일러는 최적화 컴파일러라서
CRuby의 YARV 컴파일러보다 Ruby 의미를 더 자유롭게 다룬다.

시작은 ZJIT에 넣기 전에 컴파일러 기법을 시험해 보려는 장난감이었다.
Ruby와 Zig를 함께 쓰다 보니 어디까지 갈 수 있을지 궁금해졌고,
지금의 목표는 언어 수준의 트레이드오프를 받아들이는 Ruby 구현체다.
기능을 내주는 대신 속도와 구현의 쉬움을 얻는다는 뜻이다.
README는 흔히 쓰는 코드와 관용구에는 매우 호환되고
드물게 쓰는 기능에는 호환되지 않을 것이라고 분명히 밝힌다.
오늘의 ZRuby는 CRuby보다 느리다.
목표는 큰 단위로 미리 컴파일하는 AOT(ahead-of-time) 컴파일과
speculative JIT를 합쳐 큰 Ruby 애플리케이션에서 빠르게 도는 것이다.

저장소는 2026년 10월 7일에 만들어졌고
Apache-2.0 라이선스에 GitHub 별 약 390개다(12월 19일 기준).
Ziggit에 소개 글이 올라온 12월 9일에
이미 만든 지 두 달쯤 된 저장소로 불렸다.[^eddygarcas]
별도의 프로젝트 사이트는 없고 README가 문서를 겸한다.
Zig 마스터 브랜치를 따라가므로 태그된 Zig 릴리스로는 빌드되지 않을 수 있다.
개발은 macOS(arm64)에서 하고 CI는 x86_64 Linux에서도 돈다.

### 현재 구현 범위

README가 꼽는 현재 상태는 다음과 같다.

- 컴파일러와 VM: Prism AST를 타입 격자(type lattice)가 있는
  SSA 기반 HIR로 바꾸고, 상수 폴딩과 선형 스캔 레지스터 할당을
  거쳐 LIR로 내린 뒤 레지스터 바이트코드 인터프리터가 실행한다.
- 메모리와 동시성: 객체를 옮기는 GC 둘(테스트용 Zig semi-space collector와
  MMTk), 논블로킹 IO를 쓰는 green thread, CPU 병렬 실행용 Ractor.
- 정적 보장: 강제되는 RBS 타입 주석,
  봉인된 내장 메서드, `# @frozen`과 `# @final` 지시자.
- 도구: 실험적 C 확장 지원, 내장 포매터 `zruby fmt`,
  Firefox Profiler로 내보내는 샘플링 프로파일러 `zruby profile`.
- 테스트: CRuby 부트스트랩 테스트(btest)는 알려진 실패 7건을 빼고
  통과하고, 약 3,790개 `ruby/spec` 파일 가운데 약 2,970개가 CI에서 돈다.

### 로드맵

README의 로드맵은 네 단계다.

| 단계                                    | 내용                                                                                                                                    |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 1. 호환성                               | 남은 `ruby/spec` 실패 줄이기, CRuby `test-all` 하네스, 패턴 매칭, 기본 gem(`json`, `psych`, `strscan` 등), `ObjectSpace`, `TracePoint`  |
| 2. 최적화 컴파일러                      | 메서드와 블록 인라이닝, 전역 값 번호 매기기(GVN), 정확한 클래스 사실과 `@final` 호출, 인스턴스 변수 타입 추적                           |
| 3. 큰 컴파일 단위, AOT, speculative JIT | gem이나 애플리케이션 전체를 한 단위로 컴파일하는 폐쇄 세계 컴파일, 타입이 있는 코드의 AOT, 나머지의 speculative JIT, 단독 바이너리 배포 |
| 4. 생태계와 런타임                      | C 래퍼 없이 C 라이브러리를 부르는 `ZRuby::FFI`, 런타임 타입 조회 `ZRuby::Types.of`, 긴 정규식 매칭의 논블로킹화                         |

로드맵의 각 항목은 저장소 이슈 번호로 추적한다.
1단계에는 `ruby/spec` 소진(#2), CRuby `test-all` 하네스(#12), 패턴 매칭(#3),
컴파일러에 남은 `NotImplemented` 꼬리(#6), `json`, `psych`, `strscan`,
`etc`, `io-console`, `io-wait` 같은 기본 gem(#4, #5)이 있다.
런타임 틈으로는 폭넓은 재진입 네이티브 호출(#7),
중첩된 블록을 넘어가는 `$~`(#8), `ObjectSpace`(#10), `TracePoint`(#11)를 꼽는다.
2단계는 메서드와 블록 인라이닝(#16), GVN(#17),
정확한 클래스 사실과 늦게 묶는 `@final` 호출(#13),
객체 모양(shape)으로 인스턴스 변수 타입을 암묵적으로 추적하는 일(#14)이다.
반복문 안에서 포획된 지역 변수를 힙 환경에 두지 않는 최적화(#15)와
피연산자 풀(#18), LIR의 실제 기본 블록(#19)도 들어 있다.
3단계는 폐쇄 세계 컴파일(closed-world compilation, #22), AOT(#25)와
ISeq 컴파일 캐시(#20)와 단독 바이너리 배포(#21), speculative JIT(#26)이고,
speculative JIT는 최소 메모리보다 정상 상태 처리량을 겨냥한다고 적혀 있다.
폐쇄 세계 컴파일은 gem이나 애플리케이션 전체를 한 단위로
컴파일해 파일을 넘는 인라이닝, 가상 호출 제거(devirtualization),
클래스 계층 전체에 걸친 최적화를 가능하게 하려는 것이다.
4단계에는 `ZRuby::FFI`(#23), `ZRuby::Types.of`(#24),
긴 정규식 매칭의 논블로킹화(#9)가 있다.

### 저자의 개발 순서와 계획

저자는 HN에서 개발 순서를 “make it work, then make it fast”라고 밝혔다.
지금은 앞 단계라서 인터프리터의 호출 지점 성능이 좋지 않다.
아직 inline cache가 없기 때문이다.
인터프리터 루프 자체는 Zig의 direct threading 지원 덕에 빠르다고 한다.
앞으로는 호출 지점에서 표본을 모으는 polymorphic inline cache를 넣어 나중에
JIT이 그 정보를 쓰게 할 계획이다.[^tenderlove-inline]
CRuby의 inline cache는 monomorphic이고
JIT이 인터프리터보다 나중에 들어와서 JIT이 그 정보를 활용하지 못하는데,
ZRuby는 처음부터 JIT의 존재를 염두에 두겠다는 것이다.[^tenderlove-inline]
첫 목표는 Rails CI를 ZRuby로 돌리고
ZRuby가 타입을 강제하게 하는 것이고, 그다음이 속도이며,
JIT 작업 중 어느 시점부터 AOT도 시작한다는 순서다.[^tenderlove-inline]
표준 라이브러리는 가능한 한 Ruby로 쓰고 있다.[^tenderlove-spinel]
Matz에게는 RailsWorld에서 보여 줬지만 깊게 논의하지는 않았다.[^tenderlove-matz]

## 아키텍처

### 컴파일러

Prism이 만든 AST를 Braun 등의 SSA 구성 논문 기법으로
단순화한 SSA CFG, 곧 고수준 IR(HIR)로 바꾼다.
최적화는 HIR에서 하고, 레지스터 할당은 수명 구멍(lifetime hole)을
다루는 Wimmer식 선형 스캔을 HIR 위에서 수행한다.
할당이 끝나면 HIR을 저수준 IR(LIR)로 내리고
인터프리터용 바이트코드로 인코딩한다.
`zruby compile` 명령은 `--parse`, `--hir`, `--lir`, `--cfg`,
`--types`, `--regalloc` 같은 옵션으로 각 단계의 결과를 보여 준다.

### 인터프리터

인터프리터는 스택과 레지스터를 함께 쓰는 RTL 표현이다.
가능하면 실제 CPU를 흉내 내서 프레임 사이에
레지스터를 재사용한다는 점이 Lua와 다르다.
레지스터는 19개(할당 가능 16개, 임시 3개)이고
지금은 모두 호출자 저장이며 명령어는 64비트 고정 폭이다.
저자는 ZJIT와 같은 구조를 노려서, 인터프리터용 컴파일러 파이프라인을
JIT과 AOT 컴파일러에서도 재사용하고 레지스터 할당기는 x86과
arm 어느 쪽을 목표로 해도 쓸 수 있게 하려 한다.[^tenderlove-regalloc]
Lua는 모든 레지스터를 호출자가 저장하지만 ZRuby는 호출자 저장과
피호출자 저장을 나누는 방향이고, 피호출자 저장 레지스터는 아직 넣지 않았다.
ZJIT의 레지스터 할당기도 저자가 쓴 같은 알고리즘이다.[^tenderlove-regalloc]

### 타입

컴파일러는 타입 격자를 쓰고, 내장 클래스의 타입 정보는 소스 안의
RBS 주석(`#: () -> Integer`)에서 얻는다.
`tool/gentypes/main.zig`가 빌드할 때 `rbs` 서브모듈의
C 파서로 이 주석을 읽어 격자가 쓸 표를 만든다.
내장 코드는 신뢰하므로 monkey patching는 무시하고
RBS 타입으로 내장 메서드를 최적화한다.

사용자 코드에도 같은 주석을 쓸 수 있고, 선언한 타입은 강제된다.
가능하면 컴파일 시점에, 아니면 실행 시점에 검사하며
실패하면 `rescue`로 잡을 수 없는 치명적 오류다.
타입을 선언하지 않은 코드는 보통 Ruby처럼 동작한다.
인스턴스 변수 타입은 Sorbet의 RBS 주석 문법을 따르고, `Array[Integer]`나
`Hash[String, Integer]`처럼 타입 인자를 붙인 컬렉션은 저장할 때마다 검사한다.

```ruby
class Person
  #: () -> String
  def name
    123 # 치명적 오류
  end
end

x = [] #: Array[Integer]
x << 123
x << "string" # 치명적 오류
```

타입 규칙은 세부가 꽤 정해져 있다.
`Integer`나 `String` 같은 핵심 클래스 이름은 네임스페이스 안에 같은
이름의 상수가 있어도 항상 핵심 클래스를 뜻한다.
자기 클래스를 뜻하려면 `Types::Integer`처럼 한정해야 하고,
타입에 쓴 핵심 클래스 이름을 가리는 일은 치명적 오류다.
인스턴스 변수 타입은 `attr_reader`, `attr_writer`,
`attr_accessor` 위의 `#:` 주석이나 `initialize`의 대입 뒤에 붙인 주석으로
선언하고, 선언은 그 클래스의 모든 메서드에 적용된다.
`initialize`의 최상위에서 타입이 선언된 매개변수를
그대로 대입하면 그 매개변수의 타입을 이어받는다.
인스턴스 변수의 타입은 하나뿐이어서 다른 타입으로 두 번 선언하면
오류이고, 타입 인자를 붙인 Array와 Hash는 인스턴스 변수를 가질 수 없다.
`Hash[String, Integer]`는 키와 값 타입을 둘 다 저장 때마다 검사한다.
내장 클래스의 모든 메서드에는 RBS 주석을 달아야 한다는 것이 저장소의 규칙이다.

### 정적 보장 지시자

`# @frozen`은 메서드를 다시 정의하지 못하게 잠그고,
`# @final`은 서브클래스가 그 메서드를 구현하지 못하게 한다.
`# @final`은 클래스 정의에도 붙여 상속을 막을 수 있다.
위반하면 모두 오류가 난다.

```ruby
class Person
  # @frozen
  #: () -> String
  def name = "Aaron"
end

class Person
  def name; end # 오류
end
```

내장 메서드를 다시 정의하지 못하게 하는 제한은 저자가
보수적으로 먼저 걸어 둔 것이고 나중에 풀 수 있다고 한다.
상수 폴딩이 가능한 것도 `Integer#+`를 다시 정의할 수 없기 때문이다.
`ZRUBY_RELAXED=1`은 이 제한과 `@frozen`, `@final`, RBS 검사를 한꺼번에 푼다.

### GC와 스레드

GC는 둘 다 객체를 옮긴다.
기본값은 테스트용으로 Zig로 쓴 semi-space collector이고,
실사용 수집기는 `zig build -Dgc=mmtk`로 켜는 MMTk다.
Rust와 cargo는 MMTk를 쓸 때만 필요하다.
MMTk에서는 sticky immix를 쓰며 이 모드는 객체를 옮길 수 있다.
그러나 MMTk는 이동을 강제할 수 없어서 CI에서 정확성을 검증하기 어렵고,
그래서 Zig로 만든 semi-space collector는 wingolog의
글을 따라 모든 할당에서 이동을 일으키는 CI 빌드에 쓴다.
핸들을 쓰지 않는 곳이 있으면 이 빌드에서 바로 드러난다.[^tenderlove-mmtk]

GVL이 없다.
Ruby 스레드는 green thread이고 각 Ractor는
OS 스레드 하나에서 자기 스레드들을 돌린다.
스레드는 안전 지점(safe point)에서만 바뀐다.
IO는 macOS의 kqueue와 Linux의 epoll로
비차단 처리하되 사용자 코드에는 차단 호출처럼 보인다.
진짜 CPU 병렬 실행은 Ractor로만 가능하다.
HN에서 GIL을 해결했느냐는 질문에 저자는 기술적으로 잠금은 있지만
GIL은 어디에도 없다고 답했다.
green thread만 있어서 안전 지점이 아니면 스레드가 바뀌지 않고,
겉보기 동작은 CRuby와 같으면서 GVL 구현이 없다는 것이다.[^tenderlove-gil]

정규식은 CRuby의 Onigmo를 그대로 넣었다.
Onigmo는 문자열 버퍼가 움직이지 않는다고 가정하는데 ZRuby의 GC는 문자열도
옮기므로, 정규식 매칭 중에는 그 Ractor의 모든 green thread가 멈춘다.
저자는 언젠가 Onigmo를 Zig로 다시 써서 움직이는
객체를 알게 만들고 싶다고 적었다.
HN에서 CRuby의 Onigmo 대체 후보를 묻는 질문에도 같은 답을 했다.
Zig로 구현한 엔진을 바라고, Onigmo는 이동하는
GC와 맞지 않아 느린 정규식이 ZRuby의 스케줄러를 막을 수 있으며,
VM과 더 긴밀하게 통합해 이를 피하고 싶다는 것이다.[^tenderlove-onigmo]

### C 확장

C 확장은 실험 단계이지만 `mkmf`로 컴파일한 실제 확장이 돈다.
저장소의 `docs/c-extensions.md`가 설계를 설명한다.
확장은 ZRuby가 제공하는 `ruby.h`(`zig-out/include/zruby-4.1.0`)로
다시 컴파일해야 하고, CRuby용 `.bundle`이나 `.so`는 읽지 못한다.
CRuby 내부 구조체 배치를 직접 건드리는 확장도 지원하지 않는다.
저자는 Zig가 C 확장을 컴파일해 주기 때문에 이 프로젝트가 가능하고
Rust였다면 어려웠을 것이라고 했다.[^tenderlove-zig]

문제는 C 확장이 `VALUE`를 C 스택, `malloc`한 구조체,
전역 변수에 두고 `==`로 비교한다는 점이다.
ZRuby의 수집기는 객체를 옮기므로 힙 주소가 바뀐다.
그래서 ZRuby는 CRuby의 `RBasic`이나 `RString` 배치를 흉내 내지 않고, 매크로가
`bridge.zig`의 함수를 부르는 정리된 `ruby.h`와 인덱스 기반 handle을 준다.

- handle은 24바이트 `HandleSlot` 2,048개가 든 48KB 슬랩에 있다.
- 힙 객체의 `VALUE`는 `HANDLE_TAG | (슬롯 번호 << 3)`이다.
  `HANDLE_TAG`는 최상위 비트(0x8000…)여서 즉시값,
  사용자 영역 포인터, 작은 스택 정수와 겹치지 않는다.
- Fixnum, Flonum, `true`, `false`, `nil`, 정적 심벌은 그대로 넘긴다.
- 조회와 검증은 슬랩 범위를 훑지 않고 번호 계산만으로 O(1)에 끝난다.
- 같은 객체를 C에 두 번 넘기면 같은 handle이 가도록
  `by_value` 맵을 두어 C에서 `v1 == v2`가 성립한다.
- `RSTRING_PTR`와 `RSTRING_LEN`은 살아 있는 `RString`을 직접 읽는다.
  NUL로 끝나는 포인터를 요구하면 슬롯이 소유 버퍼를 캐시한다.

VM이 C로 들어갈 때 `CCallFrame`이 진입 시점의 스택 포인터를 기록하고,
GC는 그 구간의 C 스택을 한 단어씩 훑어 handle로 읽히는 값을 표시한다.
handle이 C 스택 밖으로 나가는 길은 세 가지다.
Ruby 배열이나 해시에 넣으면 실제 `Value`로 풀려서 저장되고, 전역 변수는
`rb_gc_register_mark_object`나 `rb_gc_register_address`로 루트에 등록하며,
C 구조체(`TypedData`)는 `dmark` 콜백에서 `rb_gc_mark`로 표시한다.
순수 Ruby 실행에서는 스택 스캔과 슬롯 청소 비용이 0이고,
C 확장이 활성일 때도 비용은 힙 크기가 아니라 C에 넘긴 handle 수에 비례한다.

macOS에서는 링커 ld64가 쓰이지 않는
심벌을 잘라 내므로 `-export_dynamic`만으로는 부족하다.
그래서 `c_bridge.c`에 `__attribute__((used))`인
`zruby_keep_symbols` 배열을 두어 C API 함수가 모두 남게 한다.
문서는 현재 330개 이상의 진입점을 구현했다고 적는다.
범위는 `TypedData`, 메모리 할당, `rb_scan_args`, 블록 호출과 예외,
문자열과 인코딩, GC 루트 등록, `mkmf`와 `rbconfig`이며,
CRuby의 C 함수는 실제 확장이 필요할 때마다 더하는 방식이다.
C 라이브러리를 래퍼 없이 부르는 `ZRuby::FFI`는 따로 계획됐다.

## 사용법

필요한 것은 Zig 마스터, 빌드 때 Prism 템플릿을 만드는 Ruby,
그리고 MMTk를 쓸 때의 Rust다.

```sh
git clone --recursive https://github.com/tenderlove/zruby.git
cd zruby
zig build -Doptimize=ReleaseFast        # zig-out/bin/zruby

zruby file.rb
zruby -e 'puts :hi'
zruby compile --hir file.rb             # HIR 보기
zruby profile --open file.rb            # 샘플링 프로파일러
zruby fmt .                             # 포매터(기본은 Standard 규칙)
```

빌드 옵션은 다음과 같다.

| 플래그                                   | 설명                                                                                          |
| ---------------------------------------- | --------------------------------------------------------------------------------------------- |
| `-Doptimize=ReleaseFast` / `ReleaseSafe` | 최적화 모드, 개발과 테스트에는 `ReleaseSafe`를 권한다                                         |
| `-Dgc=mmtk`                              | 기본 semi-space collector 대신 MMTk를 쓴다(`mmtk-zruby`에서 `cargo build --release`를 돌린다) |
| `-Dgc-stress`                            | 할당마다 이동 수집을 일으킨다(Zig 수집기)                                                     |
| `-Dgc-verify-barriers`                   | write barrier 없이 참조 슬롯을 덮는 일을 검사한다(Zig 수집기)                                 |
| `-Dlift-round-trip`                      | 컴파일된 ISeq를 LIR에서 HIR로 되돌렸다가 다시 내려 lifter를 검증한다                          |
| `-Ddebug-types`                          | `ZRuby::Types` 조회를 켠다(Debug 빌드에서만 기본값)                                           |

실행 플래그는 `ruby`와 비슷하다.
`-e`, `-r`, `-I`, `-c`(문법만 검사), `-v`, `-W0`부터 `-W2`,
`--enable-frozen-string-literal`과 `--disable-frozen-string-literal`이 있다.
하위 명령은 `run`, `compile`, `profile`, `fmt`이다.
`zruby compile`에는 앞서 본 옵션 외에 `--cfg iongraph`(IONGraph용 JSON),
`--memory-ssa`, `--origins`, `--live-ranges`가 있다.
`zruby profile`은 `--open`으로 Firefox Profiler를 열고, `-o`로 JSON을 저장하며,
표본 간격(`-i`, 기본 1,000마이크로초)과 표의 행 수(`-n`, 기본 20)를 고른다.
Ruby 코드에서는 `ZRuby::Profiler.start`, `stop`, `run(out: ...) { }`로 제어한다.

개발 중에는 `ReleaseSafe`를 권한다.
부팅 때 Ruby 객체를 많이 할당해서 Debug 빌드는 테스트가 몇 배 느리기 때문이다.
테스트는 종류별로 `zig build test`(단위), `rtest`(Ruby 수준 테스트),
`btest`(CRuby 부트스트랩), `spec`과 `spec-ci`(ruby/spec)로 나뉜다.
`rtest`는 파일마다 빌드 단계가 따로여서 병렬로 돌고, 통과한 파일은 그 파일이나
ZRuby가 바뀔 때까지 다시 돌지 않으며, 통과하면 아무것도 출력하지 않는다.
`btest`는 `test/btest/known_failures.txt`에 적힌 단언을 건너뛰어 새
실패에서만 멈추고, `-- --all`은 지금은 통과하는 알려진 실패를 알려 준다.
`-Dgc-stress`는 할당마다 이동 수집을 일으켜 GC 루트 누락을 잡고,
`-Dgc-verify-barriers`는 쓰기 장벽 없이 참조 슬롯을 덮는 일을 검사한다.

포매터는 `--rails`로 Rails Omakase 규칙, `--rails-core`로
Rails 자체 규칙을 고르고, 저자 개인의 취향인 `--tlo`도 있다.
`--check`와 `--dry-run`, 그리고
AST가 보존됐는지 다시 파싱해 확인하는 `--verify`가 있다.

## CRuby와 다른 점

README는 비호환 목록이 전부가 아니라고 밝히면서 다음을 든다.

| 항목                   | ZRuby의 동작                                                      | 이유             |
| ---------------------- | ----------------------------------------------------------------- | ---------------- |
| `eval`, `binding` 별칭 | 별칭 호출은 오류                                                  | 지역 변수 최적화 |
| 문자열 인코딩          | 바이너리와 UTF-8만 허용, `force_encoding("Shift_JIS")`는 오류     | 구현 단순화      |
| 문자열 리터럴          | 기본적으로 동결, 풀려면 `# frozen_string_literal: false`          | 최적화           |
| `Time`                 | 기본 동결, `utc`와 `localtime`은 새 객체 반환                     | Ractor 공유      |
| 폐기 기능              | `ruby2_keywords`는 무동작, `set_trace_func`와 `trace_var` 미지원  | 구현 단순화      |
| RBS 주석               | 강제됨, 틀린 주석은 치명적 오류                                   | 타입 기반 최적화 |
| 내장 메서드            | `Integer#+` 같은 대부분을 재정의할 수 없음                        | 상수 폴딩 등     |
| C 확장                 | ZRuby 자체 `ruby.h`로 다시 컴파일해야 함, CRuby용 바이너리는 불가 | 핸들 설계        |
| zlib                   | Zig deflate 기반이라 압축 결과 바이트가 C zlib과 조금 다름        | Zig 구현 사용    |

문자열 인코딩 항목은 Shift_JIS 데이터가 든 바이너리 문자열을
`encode("UTF-8", "Shift_JIS")`로 먼저 바꿔야 한다는 뜻이다.
`File.open("a.txt", "r:Shift_JIS")`처럼 외부 인코딩을 지정하면
읽을 때 UTF-8로, 쓸 때 반대로 변환된다.
`Time`은 이미 UTC면 `utc`와 `gmtime`이 `self`를 돌려주고,
`localtime`은 인자가 없고 지역 시간대일 때 `self`를 돌려준다.
zlib은 압축한 바이트가 C zlib과 같지는 않아도 서로
압축을 풀 수 있어서 상호 운용에는 문제가 없다.
RBS 주석이 틀린 gem은 CRuby에서는 멀쩡히 돌지만 ZRuby에서는 죽는다.

완화 스위치는 `ZRUBY_RELAXED=1`이다.
내장 재정의 제한, `@frozen`과 `@final` 잠금, RBS 타입 검사를 한꺼번에 푼다.

## 기여 정책

pull request는 vouch를 받은 기여자의 것만 받는다.
vouch는 이슈로 자기소개를 올리면 메인테이너나 이미 vouch를 받은 사람이
`vouch`라고 댓글을 달아 주는 식이고, 명단은 `.github/VOUCHED.td`에 있다.
VM, 컴파일러, 객체 배치, 동시성 모델은 엄격하게 검토하고
내장 라이브러리와 `ruby/spec` 소진은 가볍게 본다.
AI와 LLM의 도움을 받은 기여도 환영하지만 pull request의 저자는 사람이고,
모델 출력을 전달만 하는 중계자가 되어서는 안 되며
이해하지 못한 부분은 그렇다고 적으라고 한다.
저자와 메인테이너 모두 이해하지 못하는
변경은 병합하지 않을 것이라고 분명히 한다.
vouch를 받기 전에 닫힌 pull request는 vouch 이후에 새로 열어야 하고,
vouch를 받은 사람은 어느 이슈에든 `vouch`(이슈 작성자), `vouch @user`,
`vouch @user <이유>`라고 댓글을 달아 다른 사람을 보증할 수 있다.
`.github/VOUCHED.td`는 알파벳순으로 한 줄에 핸들 하나를 적고,
`-username`처럼 앞에 빼기를 붙여 보증을 철회하는(denounce) 문법도 정의한다.
쓰기 권한이 있는 협업자도 pull request를 열 수 있다.
README는 보증할 때 선의로 기여할 사람만 믿으라고 당부한다.

## 분석

### 호환성을 내주고 정적 지식을 사는 설계

ZRuby의 비호환 항목은 대부분 같은 목적으로 모인다.
컴파일러가 프로그램에 대해 증명할 수 있는 사실을 늘리는 것이다.
`Integer#+`를 바꿀 수 없다면 `1 + 2`는 컴파일 때 3으로 접힌다.
`eval`의 별칭이 없으면 `eval`을 쓰는지 정적으로 알 수 있다.
HN에서 저자는 이 점을 예로 설명했다.
`x = 1; y = x + 3; foo("puts x"); y * 2`에서 `+`와 `*`를
재정의할 수 없다면 함수 전체를 `foo("puts x"); 8`로 줄여도 되지만, `foo`가 실은
`eval`의 별칭이면 `eval`이 읽을 `x`는 이미 사라졌고 되돌릴 방법이 없다.
그래서 구현이 아니라 주변 지역 변수의 최적화를 지키려고
별칭 자체를 막는다는 것이다.[^tenderlove-eval]
런타임에 별칭이 생기면 느린 구현으로 바꾸면 되지 않느냐는
물음에 대한 답이기도 하다.[^kerravon]

이 구조는 호환성 선택 자체가 컴파일러 설계의 일부라는 뜻이다.
CRuby는 모든 동작이 바뀔 수 있다고
가정하고 그 위에서 가정 검사와 탈최적화로 속도를 얻는다.
ZRuby는 바뀌지 않는 부분을 언어 계약으로 고정해서,
검사를 하지 않고도 접을 수 있는 영역을 넓힌다.
`@frozen`, `@final`, 강제되는 RBS 타입은
사용자도 같은 계약에 자발적으로 참여하게 하는 장치다.

### ZJIT 경험을 재사용하는 계획

저자는 HN에서 ZRuby가 ZJIT의 후계가 아니라고 선을 그었다.
ZJIT는 CRuby에 들어가는 JIT이고,
ZRuby에는 ZJIT를 본뜬 JIT을 따로 만들겠다는 것이다.
인터프리터의 컴파일러가 이미 ZJIT가 Ruby를 컴파일하는 방식을 본떠 있어서
그 기반을 JIT과 AOT에서도 쓰고 싶다고 했다.[^tenderlove-zjit]
README가 로드맵에서 HIR, 타입 격자,
레지스터 할당기를 먼저 세우는 이유도 여기서 읽힌다.
한 번 만든 중간 표현과 최적화를 인터프리터, AOT, JIT이 함께 쓰는 구조다.

### 인터프리터와 JIT과 AOT을 한 파이프라인에 묶는 순서

저자는 Ziggit에서 이 구조를 처음부터 의도했다고 설명했다.
인터프리터의 컴파일러 파이프라인을 그대로 두고
코드 생성 대상만 가상 레지스터에서 실제 프로세서로 바꾸는 방식이다.
레지스터 할당기는 아키텍처를 가리지 않아서 x86과 arm에 다시 쓸 수 있고,
ZJIT의 할당기도 같은 알고리즘이다.[^tenderlove-pipeline]
저자는 이런 접근을 한 다른 프로젝트를 알지 못한다고 했다.[^tenderlove-zig]
이 설계에서 병목은 코드 생성보다 인터프리터에서 얻은 정보를 JIT이 쓰는 방식이고,
그래서 호출 지점 표본을 JIT과 같이 설계한다는 계획이 나온다.

### Zig를 고른 이유가 C 확장 컴파일에 있다

HN에서 sonic182와 shevy-java가 던진 “왜 Zig인가”라는
물음에 README는 답하지 않았지만 저자는 Ziggit에서 답했다.
Prism이 C라서 Zig의 C 상호 운용이 맞고, MMTk는 Rust라서
C 연결 계층을 쓰지만 큰 일은 아니라는 것이다.
결정적인 이유는 Ruby C 확장을 지원하려면 Zig가 C 확장을 컴파일해 주는 편이 맞고
Rust로는 어려웠으리라는 점이다.[^tenderlove-zig]
C 확장 호환은 대안 구현이 흔히 포기하는 부분이어서,
이 선택이 실제로 다른 구현과의 차이를 만들 수 있다.

### 정적 컴파일보다 speculative JIT

정적 컴파일만으로 10배가 나올지 묻는 질문에 저자는 회의적이라고 답했다.
회사에서 한 애플리케이션을 Rust로 다시 썼을 때 CPU 작업에서
2배밖에 빨라지지 않았다는 경험이 근거다.
대신 JIT은 추측할 수 있다.
“피보나치 서비스”에 클라이언트가 30번째 수만 요청해 왔다면 JIT은
입력이 30일 때 상수를 돌려주는 코드를 만들 수 있고,
그러면 정적으로 컴파일한 Rust보다도 빨라질 수 있다는 예다.[^tenderlove-spec]
README가 타입이 붙은 닫힌 코드는 AOT로,
동적이거나 주석 없는 코드는 speculative JIT으로 나누는 근거가 이 생각이다.

## 비평

### 호환성의 경계가 아직 정해지지 않았다

README는 “드물게 쓰는 기능”을 잃어도 된다고
하지만 무엇이 드문지는 저자의 경험에 기댄다.
저자 스스로 `eval` 별칭 같은 것은 아무도 쓰지 않는다고 말한다.[^tenderlove-zjit]
언어의 군살이 어떤 것이냐는 물음에는 `eval` 별칭, `trace_var`,
암묵적 전역 변수 대입을 들었다.[^tenderlove-warts]
그러나 `nine_k`가 짚었듯 성능을 해치는 것은 흔히 유연성을 주는 것이다.[^nine_k]
Rails와 gem 생태계는 그 유연성에 기대는 코드가 많으므로,
빈도에 대한 직관이 맞는지는 큰 코드베이스에서 돌려 봐야 판가름 난다.
저자의 방침은 ZRuby에서 도는 프로그램은 CRuby에서도 돌게 하되 그 반대는
보장하지 않는다는 것이다.[^tenderlove-compat]
이는 사실상 방언이어서, 라이브러리 작성자가 두 구현을
모두 지원하려면 ZRuby 쪽 제약을 안으로 지켜야 한다.
just60sec은 앱과 gem을 가리키면 무엇이 깨질지 알려 주는
호환성 검사기가 계획에 있는지 물었다.[^just60sec]
에이전트가 수정을 맡을 수 있어도 무엇을 고쳐야 하는지를
먼저 알아야 한다는 취지로, 비호환 목록이 README에 있어도
자신의 코드베이스에 대응시키는 도구는 없다는 지적이다.

### 에이전트가 이식을 대신해 준다는 전제

저자는 AI 시대에는 하위 호환의 부담이
5년 전만큼 크지 않다고 본다.[^tenderlove-fork]
iagooar가 그린 전략도 같은 방향이다.
Ruby 기능의 95~99%를 지원하고, 빼 버린 느린 기능마다 대체 수단과
이식 지도를 주고, JavaScript 생태계의 patch-package 같은 것을
제공한 다음 AI 에이전트로 코드베이스를 이식하자는 것이다.
저자는 이것이 계획이라고 답했다.[^iagooar]
이 전략은 이식 비용이 에이전트로 충분히 줄어든다는 가정 위에 있다.
그런데 기능을 빼는 결정은 에이전트가 아니라 사용자의 코드가 얼마나 그 기능에
기대는지가 좌우하고, 동적 기능에 대한 의존은 정적 분석으로 완전히 찾기 어렵다.
이 가정이 맞는지는 실제 이식 사례가 쌓여야 보인다.

### 타입 주석의 의미가 구현마다 달라진다

RBS 주석은 CRuby에서 아무 일도 하지 않는 주석이다.
ZRuby에서는 같은 주석이 강제되고 틀리면 잡을 수 없는 치명적 오류가 난다.
그래서 같은 gem이 CRuby에서는 돌고 ZRuby에서는 죽는 경우가 생긴다.
README는 이를 비호환 항목으로 밝히지만,
오래된 gem의 틀린 주석이 얼마나 많은지는 알려지지 않았다.
저자의 첫 목표가 Rails CI를 ZRuby로 돌리는 것이라는 점에서,
Rails가 gradual typing을 도입하는 속도와 주석의 정확도가
ZRuby의 호환성 폭을 좌우할 수 있다.[^tenderlove-inline]

### CPU가 병목이 아닌 애플리케이션

mrinterweb은 자신이 다루는 대부분의 Rails 앱에서 병목은 CPU가 아니라 IO이고,
최적화는 대개 DB 쿼리와 내부 네트워크 호출 줄이기라고 말했다.[^mrinterweb]
ZRuby의 이득이 인터프리터와 컴파일러의 CPU 속도에서
나오는 만큼, 이런 워크로드에서는 체감이 작을 수 있다.
README가 노리는 큰 Ruby 애플리케이션의 이득은 CPU 비중이 큰 작업이나 메모리,
시작 시간, 단독 바이너리 배포에서 먼저 나타날 가능성이 높다.

### 빌드 의존이 한 언어에 모이지 않는다

dahrkael은 Zig 구현인데 파서는 C이고 GC는 Rust라며 섞임을 지적했다.[^dahrkael]
README를 보면 Prism 템플릿을 만들려고 빌드에 Ruby가 필요하고,
MMTk를 쓰려면 Rust와 cargo도 필요하다.
저자는 MMTk를 Zig에 붙이는 데 C 연결 계층이 필요하지만
큰 일은 아니었다고 하면서, MMTk는 이동을 강제할 수 없어 정확성을
검증하기 어렵다는 이유로 모든 할당에서 이동을 일으키는
단순한 semi-space collector를 CI용으로 따로 만들었다.[^tenderlove-mmtk]
`-Dgc-stress`가 그 결과다.
Ziggit에서도 ForeverZer0이 Ruby 빌드 의존이 없어지면 좋겠다고
했는데, mruby를 Zig 빌드로 옮길 때 Prism으로 바뀌면서
Ruby 의존을 없앤다는 목표가 무산됐다는 경험이다.[^forever-zer0]
빌드가 여러 도구 사슬에 걸치는 것은 기여자와 배포자에게 비용이지만,
기존 파서와 GC를 쓴 덕에 컴파일러와 VM에 집중할 수 있다는 교환이기도 하다.

### 대안 구현은 이미 여럿 있다

shevy-java는 Prism이 이 일을 가능하게 했다고 보면서 JRuby,
TruffleRuby, Natalie가 이미 있는데 왜 Zig냐고 물었다.[^shevy-java]
sonic182도 Rust나 C++ 대신 Zig를 고른 이유를 물었다.[^sonic182]
README는 Zig 선택에 대해 말이 적다.
drzaiusx11은 Matz의 Spinel과 비교를 물었고, 저자는 Spinel의 컴파일러를
들여다본 결과 프로그램 전체 타입 분석은 확장되지 않아 프로덕션 Ruby와
Rails 앱에서는 컴파일 시간이 너무 길 것이라고 봤다.
다만 `gem` 명령 같은 명령행 도구의 바이너리 배포에는 좋다고
했다.[^tenderlove-spinel]
다른 구현과의 차이가 “점진 타입, 닫힌 단위 AOT,
speculative JIT의 혼합”이라는 것은 알 수 있지만, 그 차이가
성능과 호환성에서 실제로 나타나는지는 벤치마크가 나와야 확인된다.

## 인사이트

### 호환성 계약을 설계 변수로 다루기

대안 구현의 어려움은 보통 호환성이다.
ZRuby는 이를 숨기지 않고 컴파일러가 쓸 입력으로 명시한다.
무엇이 고정되고(`@frozen`, 내장 메서드), 무엇이 강제되며(RBS),
무엇이 사라지는지(`eval` 별칭)를 문서에 적는다.
다른 언어 구현에서도 호환성의 수준을 퍼센트로 말하는 대신 “컴파일러가
의존하는 불변 조건 목록”으로 말하면 비용과 이득을 같이 따질 수 있다.

### 시험대는 큰 코드베이스

저자가 밝힌 개발 순서는 “make it work, then make it fast”다.[^tenderlove-spinel]
지금은 앞 단계이고 CRuby보다 느리다.
Phase 1의 `ruby/spec` 소진과 `test-all`, 실제 gem과 Rails 코드가 도는 정도가
이 프로젝트가 방언으로 남을지 대안 구현으로 자리 잡을지를 가르는 첫 신호다.
그 전까지 성능 수치는 로드맵의 의도로만 읽어야 한다.

### JIT의 이득을 비교할 때 기준선

Ziggit에서 Ray-D-Song은 YJIT이
V8이나 LuaJIT처럼 큰 이득을 내지 못한 이유를 물었다.
저자는 ZJIT가 이제 YJIT와 같은 속도에 이르렀고, YJIT은 국소 최적일 수 있으며
메서드 기반 JIT에서 V8 같은 도약을 기대한다고 답했다.
또 Lua는 inline cache가 없어서 JIT과 비교할 인터프리터가 느린 만큼 이득이 크게
보이므로, 언어끼리 JIT 이득을 비교하기는 어렵다고 했다.[^tenderlove-zjit-yjit]
ZRuby가 나중에 내놓을 수치도 비교 대상이 CRuby의
인터프리터인지 ZJIT인지에 따라 의미가 달라지므로, 기준선을 먼저 확인해야 한다.

### 기여자를 관리하는 방식의 변화

vouch 제도는 Mitchell Hashimoto가 Ghostty의 기여를
관리하려고 만든 방식을 가져온 것이다.[^gorath]
pull request를 낼 자격을 먼저 사람이 부여하는
방식은 AI가 만든 기여가 쏟아지는 환경을 전제한다.
ZRuby의 정책은 AI 사용을 막지 않고 저자성과 이해를 요구한다.
기여자 목록에 Claude가 보인다는 반응에 저자의
이름이 이를 뒤집었다는 댓글도 있었다.[^jedisct1]
riffraff는 이 방식이 누구든 IRC 채널에서 기여하겠다고 말하면 commit bit를
받던 Pugs 시절과 닮았고 한동안 놀랍도록 잘 돌았다고 회고했다.[^riffraff]
코드를 쓴 도구보다 결과에 책임지는 사람이 누구인지가
신뢰의 기준이 된다는 점을 보여 주는 장면이다.

---

[^tenderlove-regalloc]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/10>

[^tenderlove-eval]: <https://news.ycombinator.com/item?id=50913120>

[^kerravon]: <https://news.ycombinator.com/item?id=50912839>

[^tenderlove-zjit]: <https://news.ycombinator.com/item?id=50909346>

[^tenderlove-spec]: <https://news.ycombinator.com/item?id=50910038>

[^tenderlove-warts]: <https://news.ycombinator.com/item?id=50913861>

[^tenderlove-compat]: <https://news.ycombinator.com/item?id=50909517>

[^nine_k]: <https://news.ycombinator.com/item?id=50912881>

[^tenderlove-fork]: <https://news.ycombinator.com/item?id=50909346>

[^iagooar]: <https://news.ycombinator.com/item?id=50909552>

[^mrinterweb]: <https://news.ycombinator.com/item?id=50912989>

[^dahrkael]: <https://news.ycombinator.com/item?id=50909650>

[^tenderlove-mmtk]: <https://news.ycombinator.com/item?id=50909387>

[^shevy-java]: <https://news.ycombinator.com/item?id=50912254>

[^sonic182]: <https://news.ycombinator.com/item?id=50810383>

[^tenderlove-spinel]: <https://news.ycombinator.com/item?id=50914397>

[^gorath]: <https://news.ycombinator.com/item?id=50908875>

[^jedisct1]: <https://news.ycombinator.com/item?id=50908057>

[^eddygarcas]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/1>

[^tenderlove-pipeline]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/10>

[^tenderlove-zig]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/17>

[^tenderlove-inline]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/17>

[^tenderlove-zjit-yjit]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/15>

[^forever-zer0]: <https://ziggit.dev/t/zruby-aaron-patterson-tenderlove-is-writing-a-ruby-implementation-in-zig/18774/4>

[^tenderlove-gil]: <https://news.ycombinator.com/item?id=50909543>

[^tenderlove-matz]: <https://news.ycombinator.com/item?id=50910373>

[^tenderlove-onigmo]: <https://news.ycombinator.com/item?id=50923544>

[^riffraff]: <https://news.ycombinator.com/item?id=50908749>

[^just60sec]: <https://news.ycombinator.com/item?id=50924205>
