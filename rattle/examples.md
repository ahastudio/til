# Rattle 검증 예제

<https://github.com/anthropics/rattle/tree/main/rattle/examples>

## 소개

저장소의 예제는 작은 specification에 대한 검증과
공격적인 최적화가 함께 가능한지 보인다.

| 예제         | specification               | 증명 대상                          |
| ------------ | --------------------------- | ---------------------------------- |
| `exprc`      | 인터프리터                  | 생성한 x86 파일의 출력             |
| `zlib`       | 약 500줄의 reference 해독기 | 압축과 해제, AVX-512 어셈블리 포함 |
| `ray_tracer` | 실수 위의 렌더링 방정식     | 부동소수점, SIMD, thread 구현      |
| `rounding`   | 가장 가까운 `f32`           | 17개 초월함수의 올바른 반올림      |

## 검증된 컴파일러 `exprc`

64비트 정수 산술과 비트 연산의 작은 언어를 x86 Linux 실행 파일로 컴파일한다.

```sh
bazel build //examples/exprc/cli
echo '1 2 add 7 mul neg' | bazel-bin/examples/exprc/cli/cli > program
chmod +x program && ./program  # -21
```

정리는 `compile`의 contract 한 줄이다.

```rattle
pub fn compile(expr: Expr) -> Vec<u8>
    ensures { Prints result (twin.interpret expr) }
{
    link(&evaluate(expr))
}
```

contract는 아직 Rattle 함수를 직접 부를
수 없어 `specs/Twins.antt`에 쌍둥이 정의를 둔다.
문서는 이 중복이 보기 좋지 않다고 인정한다.
쌍둥이가 인터프리터와 다르면 `interpret`의 contract 증명이
실패하므로 Rattle 코드가 진실의 원천으로 남는다.

## 검증된 zlib

lean-zip 실험을 Rattle로 옮긴 것이며
목적은 더 나은 zlib이 아니라 검증 가능성의 시연이다.
세 구현이 같은 contract를 만족한다.

| 구현       | 내용                                    |
| ---------- | --------------------------------------- |
| `lean_zip` | lean-zip 알고리즘의 Rattle 판           |
| `faster`   | lean-zip 벤치마크 집합에 맞춰 조정한 것 |
| `assembly` | 같은 알고리즘에 inline AVX-512, 검증됨  |

```rattle
pub fn compress(data: &[u8], level: u8, out: &mut [u8]) -> usize
    requires { twin.stored_size (length data.now) ≤ length out.old }
    ensures decodes { twin.decode (take result out.new) ≡ Some data.now }
    ensures short { result ≤ twin.stored_size (length data.now) }
```

압축기의 탐색 heuristic은 specification이 필요 없다.
출력은 다음 byte를 설명해야 하는 contract를 가진 `Blocks`로만 낼 수 있어,
나쁜 heuristic은 더 큰 결과를 낼 뿐 틀린 결과를 내지 않는다.
caller는 contract만 보므로 구현을 바꿔도 위의 증명이 바뀌지 않는다.

README의 예비 benchmark에서는 파일 전체 해제가 libdeflate의 약 1.5배다.
benchmark 문서는 상대에게 유리한 조건(상태 재사용,
huge page 등)과 자신에게 유리한 조건(Zen 5에서 조정)을 함께 적는다.
측정에 약 35코어시간이 들고 25 GB 디스크가 필요하다.

## 검증된 ray tracer

구와 상자, 태양과 하늘, 카메라로 된 장면을 그린다.
검증은 세 층이다.

1. 렌더링 방정식(`solution`)이 픽셀 값을 적분으로 정의한다.
2. specification(`picture`)은 실수 위의 무작위 path tracer이며 약 170줄이다.
3. 구현(`render`)은 부동소수점으로 계산한다.

specification이 방정식에 수렴한다는 정리와 구현이
specification을 정련한다는 정리를 따로 증명한다.
specification은 교차 알고리즘을 담지 않고,
교차점을 비결정적으로 고른 뒤 그 앞을 막는 것이 없어야 한다고 요구한다.
허용 오차 ε 안에서는 아슬아슬한 빗나감을 맞음과
빗나감 어느 쪽으로도 판정할 수 있어 반올림 방향과 무관하게 옳다.
빠른 구현은 SIMD, BVH, thread를 쓰며
Intel Embree와 비슷한 수준이라고 한다(예비 수치).

## 올바른 반올림 `f32`

지수, 로그, 쌍곡선, 역삼각, 세제곱근 17개가 모든 인자에서
실수값에 가장 가까운 `f32`를 반환함을 증명한다.
`sin`, `cos`, `tan`은 크기 6.5까지다.
core의 함수는 범위 안 31개 인자에서만 틀려 `src/lib.rt`가 고친다.
다른 틀린 곳이 없음을 AnTT가 증명 검사 중에 탐색해 보이며,
신뢰하는 hard case 목록은 없다.

## 분석

### specification이 작을 때 효과가 크다

네 예제 모두 명세가 구현보다 훨씬 작다.
인터프리터, 참조 해독기, 적분식, 반올림 정의처럼 이미 합의된 기준이 있는 문제다.

### 구현 교체가 싸진다

zlib의 세 구현처럼 contract가 고정되면 최적화는 증명 뒤에 숨는다.
에이전트가 빠른 구현을 만들어도 경계에서 contract 검사가 통과해야 한다.

## 비평

성능 수치는 대부분 예비 수치이고 자체 측정이다.
ray tracer의 Embree 비교는 장면, 설정, 수치가 요약만으로는 확인되지 않는다.
명세가 작은 문제를 골랐으므로 업무 로직처럼 명세가
큰 프로그램에도 같은 비용이 들지는 알 수 없다.

## 인사이트

첫 검증 대상은 참조 구현이 이미 있는 것이 좋다.
느리고 단순한 구현을 specification으로 삼고 빠른 구현이 그것과 같음을
증명하는 zlib의 방식은 다른 언어의 property test에도 그대로 옮길 수 있다.
