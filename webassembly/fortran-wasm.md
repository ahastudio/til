# Fortran on WebAssembly: LLVM Flang 패치 방법

원문: [Fortran on WebAssembly](https://gws.phd/posts/fortran_wasm/)

HN 토론: <https://news.ycombinator.com/item?id=39944275> (235점, 51개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ulhjfb/fortran_on_webassembly> (14점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=14190>

## 요약

George Stagg가 2024년 3월 12일에 쓴 글로, 기존 Fortran 코드를 WebAssembly로
컴파일해 웹 브라우저에서 실행하는 방법을 단계별로 보여 준다.
R을 브라우저에서 돌리는 webR 프로젝트가 실제로 쓰는 방식이며, LLVM의 새 Fortran
컴파일러 `flang-new`에 패치를 두 개 얹어 WebAssembly 오브젝트를 내는 것이
핵심이다.
글은 이 방법이 해킹에 의존해서 LLVM에 되돌려 보낼 수 없다고 밝히고, 더 경험 있는
컴파일러 개발자의 도움을 청하는 글이기도 하다.

목표는 현대 Fortran 루틴을 WebAssembly로 컴파일해 숫자 인자를 받고 BLAS와 LAPACK
루틴으로 계산한 결과를 돌려주거나 콘솔에 출력하게 하는 것이다.
BLAS와 LAPACK은 SciPy와 R이 속으로 쓰는 수치 계산 기반이라, 이를 브라우저로
가져오면 검증된 도구를 Rust나 JavaScript로 다시 쓰지 않고 웹에 올릴 수 있다고
저자는 설명한다.
글은 이를 손글씨 숫자 분류기(BLAS의 `DGEMV` 사용)와 다항식 보간(LAPACK의 `DGELS`
사용) 두 데모로 보여 준다.

## 컴파일러 현황

글은 2020년 Christoph Honal의 「FORTRAN in the Browser」 이후 달라진 상황을 다섯
갈래로 정리한다.

| 도구          | 방식                                                                                   | 한계                                                                                      |
| ------------- | -------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| f2c           | Fortran 77을 C로 바꿔 Emscripten으로 컴파일. Pyodide가 쓴다                            | 현대 Fortran을 못 다루고 변환 뒤에도 치명적 오류와 대규모 패치가 필요하다                 |
| LFortran      | 처음부터 WebAssembly를 내는 지원이 있고 지원 범위가 크게 넓어졌다                      | 알파 단계이고 실제 프로젝트 컴파일에서 문제가 예상되며 전체 명세를 지원하지 않는다        |
| Dragonegg     | GCC의 플러그인으로 LLVM IR을 내고 LLVM이 WebAssembly를 만든다. webR가 처음 쓴 방식이다 | 아주 오래된 GCC 4.8과 LLVM 3.3이 필요하고 IR을 거칠게 후처리해야 한다                     |
| Classic Flang | PGI/NVIDIA의 pgfortran에서 나온 LLVM 기반 컴파일러                                     | 32비트 출력을 지원하지 않아 wasm32를 쓸 수 없고, 문서도 새 Flang으로 교체할 계획이라 한다 |
| LLVM Flang    | LLVM 프로젝트에 들어온 새 구현(LLVM 11부터). 프런트엔드가 활발히 개발된다              | 아직 프로덕션 준비가 아니고 WebAssembly 출력이 기본으로 안 된다                           |

저자는 LLVM이 모듈식이라 Flang 프런트엔드를 LLVM의 WebAssembly 백엔드에 붙일 수
있다고 보고, 2020년에는 큰 패치와 사용자 정의 수학 루틴 주입과 여러 단계
컴파일이 필요했지만 지금은 LLVM 소스의 작은 변경으로 가능하다고 설명한다.

## 구현하기

### LLVM Flang을 소스에서 빌드하기

패키지 관리자로 받은 LLVM에는 `flang-new`가 들어 있지 않아(저자는 macOS의 brew
LLVM 17.0.6에서 시험했다) 소스에서 빌드해야 한다.
LLVM 18.1.1을 받아 기본 타깃 트리플을 `wasm32-unknown-emscripten`으로 정하고
WebAssembly 타깃만 빌드하도록 CMake를 설정한다.

```bash
git clone --depth=1 --branch=llvmorg-18.1.1
https://github.com/llvm/llvm-project.git
cmake -G Ninja -S llvm-project/llvm -B build \
  -DCMAKE_INSTALL_PREFIX=llvm-18.1.1 \
  -DCMAKE_BUILD_TYPE=MinSizeRel \
  -DLLVM_DEFAULT_TARGET_TRIPLE="wasm32-unknown-emscripten" \
  -DLLVM_TARGETS_TO_BUILD="WebAssembly" \
  -DLLVM_ENABLE_PROJECTS="clang;flang;mlir"
cmake --build build
```

빌드는 자원을 많이 쓰고 오래 걸리며, 같은 소스에 패치를 얹은 뒤의 재빌드는
대부분의 오브젝트가 그대로라 더 빠르다.
Emscripten이 이미 설치되어 있다고 가정한다.

### 첫 번째 패치: wasm32 타깃 추가

빌드한 컴파일러로 `SUBROUTINE foo(x, y, z)`(z에 x와 y의 합을 넣는 루틴)를
컴파일하면 `Target.cpp`에서 target not implemented 오류가 난다.
Flang의 `CodeGen/Target.cpp`에는 알려진 타깃별 특성이 있어서, 저자는
`TargetWasm32` 구조체를 추가한다.
복소수 인자는 `{ t, t }` 구조체로 `byval`, 정렬 4로 넘기고, 복소수 반환은
`sret`으로 돌려주며, `ArchType::wasm32` 분기를 더한다.
패치 뒤에는 `flang-new -c foo.f08 -o foo.o`가 성공하고, `file`이 이를
WebAssembly 바이너리로, `llvm-nm`이 `foo_` 심볼을 보여 준다.
이어서 C 호출(`extern void foo_(int*, int*, int*)`)을 `emcc main.c foo.o -o
main.js`로 묶어 Node에서 `1 + 1 = 2`를 얻는다.

Fortran 루틴은 인자를 참조로 넘기고, 심볼 이름은 소문자에 밑줄이 하나 붙은
`foo_`다.
`emcc foo.o -sEXPORTED_FUNCTIONS=_foo_,_malloc,_free -o foo.js`로 내보내면 C
없이 JavaScript에서 `_malloc`으로 메모리를 잡고 `Module.HEAPU32`에 값을 써서
`_foo_`를 직접 호출할 수 있다.

### Fortran 런타임 라이브러리 빌드

“Hello, World!”를 `PRINT *`로 쓰면 링크가 `_FortranAioBeginExternalListOutput`
등 정의되지 않은 심볼 때문에 실패한다.
Fortran 입출력 런타임은 LLVM 트리의 `flang/runtime`에 C++로 쓰여 있으므로
Emscripten의 `em++`로 정적 라이브러리 `libFortranRuntime.a`를 빌드해 링크한다.
글은 `Makefile`을 제공하는데, `flang/runtime/*.cpp`와 `decimal-to-binary.cpp`,
`binary-to-decimal.cpp`를 컴파일하고 `-DFLANG_LITTLE_ENDIAN`과 `FE_*` 상수를
0으로 정의한다.

### 두 번째 패치: long을 4바이트로 고정

런타임을 링크하면 `_FortranAioOutputAscii`의 함수 시그니처가 맞지 않는다는
경고가 나오고, Node에서 실행하면 `RuntimeError: unreachable`로 죽는다.
Emscripten이 컴파일한 쪽은 `(i32, i32, i32) -> i32`인데 `flang-new`가 만든 쪽은
`(i32, i32, i64) -> i32`다.
WebAssembly는 여러 컴파일 단위에 걸친 심볼의 인자와 반환 타입이 일관되어야 해서,
이 경고는 곧 치명적 오류다.

원인은 `RTBuilder.h`의 주석에 있다.
Flang이 런타임 함수의 시그니처를 만들 때 `sizeof(long)`을 컴파일 시점에
계산하는데, 이 코드가 빌드 머신과 호스트와 타깃이 같다고 가정한다.
64비트 macOS나 Linux에서 `long`은 8바이트(i64)인데 타깃 wasm32에서는
4바이트(i32)여야 한다.
`PRINT`가 이 인자를 쓰는 이유는 일부 Fortran 구현이 `CHARACTER` 인자마다 문자열
길이를 담은 숨은 인자를 더하고, 런타임에서 이것이 `size_t`, 곧 `unsigned
long`이기 때문이다.

저자는 진짜 해결책을 구현할 지식이 없어 해킹을 택한다.
`getModel<long>()`과 `getModel<unsigned long>()`이 `8 * sizeof(...)` 대신 `8 *
4`를 돌려주게 고정하고, `CodeGen.cpp`에서 `malloc`을 i32 인자로 호출하게 바꾼다.
이 변경은 Fortran 90의 `ALLOCATE()` 동적 할당도 고친다.
이 패치 뒤에는 컴파일이 경고 없이 끝나고 Node에서 `Hello, World!`가 출력된다.

### BLAS와 LAPACK 빌드

netlib의 BLAS 3.12.0 참조 구현을 받아 `make.inc`에서 `FC`를 패치한
`flang-new`로, `AR`을 `emar`로, `RANLIB`를 `emranlib`로 바꾸고 `make`로
`blas_LINUX.a`를 만든다.
시험은 복소수 배정밀도 `ZGEMV()`를 호출하는 Fortran 루틴 `bar`를 C에서 불러 `y ←
αAx + βy`를 계산하고, 결과(`23 + 6i`, `18 + 10i`, `6 + 16i`)를 손으로 푼 행렬
계산과 맞춰 본다.
Fortran의 열 우선(column-major) 배열 배치에 유의해야 한다.
BLAS 호출에서 길이 1짜리 `CHARACTER` 문자열이 설정을 정하는 일이 흔해서, 숨은
길이 인자를 처리하는 두 번째 패치가 필요한 이유가 된다.

LAPACK 3.12.0은 `make.inc.example`을 복사해 같은 방식으로 `FC`, `AR`, `RANLIB`를
바꾸고 `TIMER = INT_CPU_TIME`으로 정한 뒤 `make lib`로 `liblapack.a`를 만든다.
`FC`에는 상대 경로가 아니라 전체 경로를 써야 한다.
Flang을 `$PATH`에 두면 이름만 써도 된다.

### 데모

손글씨 숫자 분류기는 다층 퍼셉트론이며 가중치는 Python으로 미리 학습하고 분류는
브라우저의 JavaScript와 WebAssembly에서 한다.
분류는 행렬-벡터 덧셈과 곱셈의 반복이고, 계산의 핵심은 BLAS 2단계 `DGEMV()`를
부르는 Fortran 루틴 하나다.
다항식 보간 데모는 점을 찍으면 Vandermonde 방법으로 모든 점을 지나는 다항식을
찾고, 그 선형 방정식을 LAPACK의 `DGELS()`로 푼다.
점이 많으면 보간 다항식이 점 사이에서 크게 흔들리는 Runge 현상이 나타나며
스플라인 보간으로 피할 수 있다고 저자는 각주로 덧붙인다.

저자는 LLVM을 직접 빌드하고 싶지 않은 독자를 위해 패치된 LLVM Flang 바이너리가
든 Docker 컨테이너를 GitHub 컨테이너 레지스트리에 제공한다고 밝힌다.

## 함정

첫째, 심볼 시그니처의 불일치는 경고로 끝나지 않는다.
WebAssembly는 호스트 플랫폼과 달리 링크 시점에 서로 다른 시그니처를 허용하지
않고 실행 시점에 `unreachable`로 죽는다.
저자는 같은 문제가 R 패키지를 webR로 컴파일할 때 계속 나온다고 쓴다.
저자나 번들된 라이브러리가 `f2c` 같은 도구를 거치며 Fortran `SUBROUTINE`이
`int`를 돌려준다고 선언하기도 하고 `void`를 돌려준다고 선언하기도 해서, 어느
쪽이 옳은지 모르지만 자신은 `void`가 가장 합리적이라고 본다.

둘째, 호스트와 타깃이 다른 교차 컴파일에서 `sizeof`에 기대는 코드는 모두
의심해야 한다.
이 글의 패치는 wasm32 한 가지 타깃의 값을 고정해 둔 것이어서, 다른 타깃으로 교차
컴파일할 때는 그대로 쓸 수 없다.

셋째, 호출 규약의 세부(밑줄 접미사, 참조 전달, 숨은 문자열 길이 인자, 복소수
반환 방식)는 컴파일러마다 다르다.
현대 Fortran 표준에는 C 연동을 위한 `iso_c_binding` 모듈과
`ISO_Fortran_binding.h`가 있지만, 글의 예시는 단순해서 쓰지 않았다고 밝힌다.

## 비평

### 이 방식은 한 사람이 유지하는 포크에 기댄다

글이 스스로 밝히듯 이 방식은 LLVM 소스를 직접 패치해야 하고 두 번째 패치는
해킹이다.
LLVM 개발자 pklausler는 글을 보고 인상적이어야 할지 끔찍해야 할지 모르겠다고
하면서, 빌드는 18.1.1 릴리스가 아니라 `llvm-project/main` 최신 소스로 하라고
권했다.[^pklausler]
Flang이 빠르게 바뀌는 프로젝트라 이미 고쳐진 문제를 디버깅하느라 시간을 쓸 수
있기 때문이다.[^pklausler]
또 pklausler는 풀 리퀘스트는 언제나 환영이고 LLVM의 Fortran 커뮤니티에 도움을
청할 수 있다고 했지만, 자신은 NVIDIA의 Fortran 제품 개발에 필요한 일에 집중해
이런 일에 쓸 시간이 없다고 덧붙였다.[^pklausler-pr]
webR 쪽 맥락을 소개한 wch는 저자가 Flang이 패치를 받아 주거나 더 나은 구현을
내놓기를 바란다고 썼다.[^wch]
2026년 11월 현재 LLVM `main`의 `flang/lib/Optimizer/CodeGen/Target.cpp`에는 wasm
관련 문자열이 없고,[^llvm-target] webR 쪽의 `r-wasm/flang-wasm` 저장소가 패치된
`flang-new`를 만드는 도구로 계속 갱신되고 있다.[^flang-wasm]
도움을 청한 글의 목표인 업스트림 통합은 이뤄지지 않은 것으로 보인다.

### LFortran을 다루는 정도에 대한 반응

droelf는 글이 LFortran을 더 다루지 않은 것이 이상하다며 LFortran의 온라인 WASM
예시를 들었고,[^droelf] 글은 이 데모에서 `x ** 2`를 `x ** 3`으로 바꾸면 코드
생성기가 지원하지 않는다는 점을 각주로 적었다.
LFortran 작성자 certik은 이 데모가 LLVM을 쓰지 않는 직접 WASM 백엔드이고 지원이
더 좁다고 설명했다.[^certik]
거듭제곱이 안 되는 이유는 WASM이 `x**2`는 할 수 있지만 임의의 거듭제곱은
런타임의 거듭제곱 함수가 필요한데 아직 WASM용 런타임 라이브러리를 마련하지
않았기 때문이라는 것이다.[^certik]
LLVM 백엔드는 훨씬 넓은 부분 집합을 지원해 SciPy 패키지의 60%가 완전히
컴파일되고 SciPy 시험을 모두 통과한다고 했다.[^certik]
certik은 저자가 한 Flang 방식이 LFortran에도 통하리라 보고, 런타임 라이브러리
문제를 풀어 Fortran에서 LLVM을 거쳐 WASM으로 가는 간단한 데모를 곧 해 보겠다고
답했다.[^certik-next]
글이 LFortran을 알파 단계라고 평가한 것은 이 설명과 함께 읽어야 한다는 반응이다.

### 쓸모에 대한 질문

HN에서는 WebAssembly 자체가 실용적이냐는 질문이 이어졌다.
저자는 Photoshop, AutoCAD, Figma, Canva 같은 제품의 웹 버전과 Pyodide, webR를
예로 들고 교육 자료에서 가장 효과적이었다고 답했다.[^georgestagg]
교육자 homerowilson은 학생들이 설치 없이 R, Python, Fortran을 브라우저에서 돌릴
수 있다는 점을 학교 현장의 쓸모로 꼽았다.[^homerowilson]
반면 mhh__는 JavaScript에서 선형 대수를 쓸 만한 생산 수준 생태계가 있는지 물으며
대개 10년 된 Emscripten 포트만 찾게 된다고 했고,[^mhh__] tomasreimers는
TensorFlow를 브라우저로 옮기던 때 Eigen을 쓴 덕에 Fortran 기반 BLAS 계열보다
훨씬 수월했다고 적었다.[^tomasreimers]
이 글은 컴파일 경로를 보여 줄 뿐, 브라우저에서 얼마나 빠른지는 다루지 않으며
데모도 성능 측정이 아니다.

## 기억할 원칙

LLVM Flang으로 WebAssembly를 내려면 두 가지 일이 필요하다.
하나는 `wasm32` 타깃의 복소수 인자 처리를 `Target.cpp`에 더하는 것이고, 다른
하나는 호스트와 타깃의 `long` 크기 차이를 `RTBuilder.h`와 `CodeGen.cpp`에서
맞추는 것이다.
시험 순서는 글이 보여 주는 대로 정수 합 루틴으로 링크를 맞추고, 런타임
라이브러리를 붙여 `PRINT`를 시험하고, 마지막에 BLAS와 LAPACK을 올리는 단계
구성이 안전하다.
새로 시도한다면 LLVM `main`을 쓰라는 조언을 따르고, 가능하면 webR 저장소의
도구나 Docker 이미지를 쓰는 편이 직접 패치를 유지하는 것보다 부담이 적다.
이 정리는 글과 스레드의 조언을 겹쳐 도출한 것이며 저자가 제안한 절차는 아니다.

---

[^llvm-target]: GitHub, [flang/lib/Optimizer/CodeGen/Target.cpp](https://github.com/llvm/llvm-project/blob/main/flang/lib/Optimizer/CodeGen/Target.cpp)

[^flang-wasm]: GitHub, [r-wasm/flang-wasm](https://github.com/r-wasm/flang-wasm)

[^pklausler]: <https://news.ycombinator.com/item?id=39945193>

[^pklausler-pr]: <https://news.ycombinator.com/item?id=39946392>

[^wch]: <https://news.ycombinator.com/item?id=39946275>

[^droelf]: <https://news.ycombinator.com/item?id=39945117>

[^certik]: <https://news.ycombinator.com/item?id=39945300>

[^certik-next]: <https://news.ycombinator.com/item?id=39947088>

[^georgestagg]: <https://news.ycombinator.com/item?id=39947403>

[^homerowilson]: <https://news.ycombinator.com/item?id=39947786>

[^mhh__]: <https://news.ycombinator.com/item?id=39946852>

[^tomasreimers]: <https://news.ycombinator.com/item?id=39946632>
