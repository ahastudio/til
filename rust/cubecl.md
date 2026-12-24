# CubeCL

<https://github.com/tracel-ai/cubecl>

HN 토론: <https://news.ycombinator.com/item?id=43777731> (210점, 41개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=41007242> (10점, 2개 댓글)

## 소개

CubeCL은 Rust로 고성능 컴퓨트 커널을 한 번 쓰고
GPU와 CPU 여러 종류에서 돌리는 Rust 언어 확장, JIT 컴파일러, 런타임 묶음이다.
`#[cube]`를 붙인 Rust 함수 하나가 필요할 때 컴파일되어 CUDA,
HIP, Metal, Vulkan, WebGPU, CPU에서 실행되고,
각 플랫폼의 가장 좋은 명령을 쓴다고 README가 설명한다.
Tracel AI가 딥러닝 프레임워크 Burn과 함께 만들며, 별도 프로젝트 사이트는 없고
문서는 Burn 사이트의 CubeCL 책과 docs.rs에 있다.

2024년 4월 crates.io에 처음 올라온 뒤 안정 버전은 0.11.4,
최신 사전 릴리스는 0.12.0-pre.4이다.
2026년 12월 21일 기준 누적 내려받기는 약 273만이다.
MIT 또는 Apache-2.0 이중 라이선스이며 Rust 1.95 이상을 요구한다.
README는 스스로를 알파라고 부르고 마이너 버전 사이에도
호환이 깨질 수 있으니 직접 의존한다면 버전을 고정하라고 권한다.
Burn이 프로덕션에서 쓴다.

## 동기와 사용법

### 같은 언어로 쓰는 커널

README의 동기는 별도 셰이더 언어로 갈아타지 않아도 된다는 점이다.
`#[cube]` 함수는 일반 Rust이므로 타입 검사와
빌림 검사기(borrow checker)의 검사를 받고,
제네릭은 타입별로 특수화되어 `F: Float`이 실행 시간에 비용을 만들지 않는다.
CPU 런타임이 있어서 GPU 없이도 `cargo test`로 커널을 돌릴 수 있다.

```rust
use cubecl::prelude::*;

#[cube(launch)]
fn sigmoid<N: Size>(input: &[Vector<f32, N>], output: &mut [Vector<f32, N>]) {
    let x = input[ABSOLUTE_POS];
    output[ABSOLUTE_POS] = Vector::one() / (Vector::one() + Vector::exp(-x));
}
```

실행하려면 몇 개의 큐브(`CubeCount`)와 큐브당 몇 개의 유닛(`CubeDim`)을 쓸지,
유닛이 한 명령에 몇 개의 원소를 처리할지(벡터 크기)를 정한다.

### 네 단계의 병렬성

CubeCL은 하드웨어를 네 단계로 설명한다.

| 단계      | 공유 방식                 | CUDA와 HIP | WebGPU         | Metal            | CPU                 |
| --------- | ------------------------- | ---------- | -------------- | ---------------- | ------------------- |
| Unit      | 자신의 레지스터           | thread     | invocation     | thread           | 한 코어의 작업      |
| Plane     | 명령을 맞춰 실행          | warp       | subgroup       | SIMD-group       | 유닛 1개            |
| Cube      | 공유 메모리와 `sync_cube` | block      | workgroup      | threadgroup      | 코어들이 나란히     |
| Hypercube | 전역 메모리               | 여러 block | 여러 workgroup | 여러 threadgroup | 각 코어가 도는 루프 |

플레인 폭은 NVIDIA에서 32, AMD에서 32 또는 64, CPU에서 1이라서
커널은 폭을 가정하지 않고 `PLANE_DIM`을 읽어야 한다.
README는 `warpSize == 32`를 CUDA의 흔한 안티패턴이라고 부른다.

### 컴파일 흐름

`#[cube]` 매크로는 함수를 직접 IR로 내리지 않는다.
IR을 만드는 일을 하는 새 Rust 함수로 다시 쓴다.
IR과 컴파일러 패스는 pliron으로 작성되고, 백엔드는 LLVM(PTX,
AMDGPU, CPU), MSL(Metal), SPIR-V(Vulkan), WGSL(WebGPU)이다.

| 플랫폼 | 컴파일러          | 런타임 |
| ------ | ----------------- | ------ |
| NVIDIA | LLVM에서 PTX      | CUDA   |
| AMD    | LLVM에서 AMDGPU   | HIP    |
| Apple  | MSL               | Metal  |
| Vulkan | SPIR-V            | wgpu   |
| WebGPU | WGSL              | wgpu   |
| CPU    | LLVM에서 네이티브 | cpu    |

### 특징

벡터화는 `Vector<F, N>` 타입의 너비로 표현하고
런타임이 각 플랫폼의 SIMD 명령으로 내린다.
README는 CPU는 AVX-512 덕에 큰 벡터화 계수의 이득이 크고,
GPU는 전역 메모리 로드 폭인 128비트 근처에서 이득이 포화된다고 쓴다.
컴타임(comptime)은 커널을 처음 컴파일할 때 IR을 바꾸는 기능으로, 명령 특수화,
장치 속성에 맞춘 병렬성, 반복 풀기, 형상 특수화, 컴파일 시간 계산에 쓴다.
autotuning은 작은 벤치마크로 현재 하드웨어의 최적 커널을 찾아 장치별로 캐시하며,
배포 대상을 알면 데워 둔 환경을 바이너리와 함께 내보내 첫 실행 비용을 없앤다.

### 생태계

CubeCL은 저수준 래퍼(`wgpu`, `cudarc`)와 고수준 프레임워크(Burn) 사이에 놓인다.
행렬 곱, 어텐션, 리덕션 같은 기성 커널은 CubeK 저장소로 분리되어 있고,
언어 작업과 커널 작업의 속도가 다르기 때문이라고 설명한다.

## 분석

### CUDA와 같은 저수준 모델의 Rust판

README는 CubeCL을 CUDA와 비슷한 저수준 GPU와 CPU 언어라고 부르고,
타일 DSL(Triton, TileLang)과의 차이는 성능이 아니라 커널 복잡도라고 말한다.
프로그래머가 장치 속성을 직접 다뤄 커널을 특수화해야 하고,
Rust 타입 시스템으로 그 복잡도를 관리한다는 접근이다.
비교 표는 cuda-oxide(NVIDIA 전용 SIMT), cuTile Rust(NVIDIA 타일),
Triton, TileLang, CUDA C++, WGSL을 두고 CubeCL만 NVIDIA,
AMD, Apple, Vulkan, 웹, CPU를 모두 대상으로 적는다.
NVIDIA 쪽 Rust GPU 작업과의 관계는 [CUDA Rust](cuda-rust.md)에서 다뤘다.

### 런타임이 언어에 묶여 있지 않다

CubeCL은 컴파일러이면서 런타임이다.
다른 DSL(cuTile 등)이 만든 PTX를 CubeCL의 CUDA 런타임이 `cudarc`로 실행할 수
있어서, 외부 커널이 CubeCL IR을 거치지 않고 런타임에 꽂힌다고 설명한다.

### 이름과 계보

처음에는 Burn의 WebGPU 전용 백엔드였다.
최적화하다가 IR이 필요해졌고, IR이 있으니 CUDA 대상을 쉽게 더했고,
IR을 직접 쓰기 어려워 syn 기반 Rust 프런트엔드를 만들었으며,
CUDA와 WebGPU의 차이를 다루다 일반 개념이 나왔다고 README는 소개한다.
설계가 한 프레임워크의 실제 필요에서 올라온 것이 특징이다.

## 비평

### 알파이고 호환성 보장이 없다

README가 스스로 알파라고 밝히며 마이너 버전 사이에도 API가 깨질 수 있다고 한다.
0.12 계열은 아직 사전 릴리스 단계이다.
앱이 직접 의존하면 업그레이드 비용이 따른다.
Burn이라는 한 소비자가 설계를 이끌었다는 점은 장점이면서,
다른 소비자의 요구가 반영되는 속도에 대한 질문을 남긴다.

### 이식성은 기능 차이를 숨기지 않는다

README는 플랫폼마다 지원 기능이 다르다고 밝힌다.
텐서 코어는 WGSL 컴파일러와 CPU에서 쓸 수 없고,
없는 명령을 쓰면 런타임에 컴파일 오류가 난다.
따라서 “한 번 쓰면 어디서든 최고 성능”은 호출 쪽에서 장치 속성에 따라 맞는
특수화를 골라 주는 작업이 있다는 전제 아래 성립한다.
README의 최고 성능이라는 표현에는 수치가 붙어 있지 않다.

### 커널 안의 안전성은 Rust와 다르다

DarkmSparks는 Rust의 안전성이 유지되는지 물었다.[^darkmsparks]
주 개발자 nathanielsimard는 커널을 실행하는 함수에 안전한 판과
`unsafe` 판이 있어 바깥 메모리를 망가뜨리지 않게 할 수 있지만,
커널 안의 자원은 GPU 코어들이 함께 고쳐 쓴다고 답했다.[^nathaniel-safety]
Rust로 쓴다는 말에서 데이터 경합이 없다는 보장까지 기대하면 안 된다.

### 예제가 보여 주지 않는 것

rfoo는 원소별 예제 대신 fp8과 bf16을 섞어 곱하고 결과에 GELU를
적용하는 행렬 곱을 예제로 넣어야 AI 쓰임새를 평가할 수 있다고 했다.[^rfoo]
README의 대표 예제는 여전히 원소마다 독립적으로 계산하는 시그모이드이다.
플레인 연산과 텐서 코어를 쓰는 커널이 얼마나 복잡해지는지가
도입 판단의 핵심인데 첫 화면에서는 보이지 않는다.

adastra22가 Metal 지원을 묻자[^adastra] 담당 개발자 syl20bnr은 0.5부터 MSL로
직접 컴파일하며 SIMD-group 행렬 함수도 지원한다고 설명했다.[^syl20bnr]
zekrioca가 물은 OpenCL과의 차이[^zekrioca]에 대해서는,
커널 안에서 컴파일 시점에 임의의 코드를 실행해 알고리즘을
고를 수 있다는 답이 나왔다.[^nathaniel-comptime]
LegNeato는 Rust와 GPU를 잇는 다른 프로젝트들을
비교한 rust-gpu 사이트의 개요를 소개했다.[^legneato]

## 인사이트

### 소스는 하나, 답은 장치마다 여럿

한 번 써서 어디서나 돌린다는 말은 같은 커널이 어디서나 빠르다는 뜻이 아니다.
Tracel이 공개한 행렬 곱 벤치마크에서 RTX 4080의 큰 행렬에는 MultiRow 방식이,
AMD GPU의 Vulkan에는 Ordered 방식이 앞섰고,
Metal에서는 Specialization 방식이 뒤처졌다.[^tracel-matmul]

따라서 CubeCL이 옮겨 주는 것은 정답이 아니라 정답을 찾는 과정이다.
컴타임이 여러 변형을 만들고 autotuning이 그 장치에서 이긴 것을 고른다.
이 도구를 쓰는 사람의 일도 커널 하나를 다듬는 데서,
시험해 볼 만한 후보의 범위를 설계하는 쪽으로 바뀐다.
첫 실행의 탐색 비용과 장치별 회귀 시험은 그 대가이므로,
배포할 GPU 종류가 많을수록 시험 장비도 많이 필요하다.

### 최고 성능이라는 주장이 확인된 범위

같은 글은 RTX 4080의 CUDA에서 Simple 방식이 거의 항상 cuBLAS와
CUTLASS를 앞섰다고 보고한다.[^tracel-matmul]
이식 가능한 코드가 제조사 라이브러리와 겨룰 수 있음을 보인 의미 있는 결과이다.

다만 비교 대상이 있는 결과는 CUDA뿐이고, 측정 장비는
팀원들의 개발용 컴퓨터이며, 가장 좋은 지점은 손으로 가장 많이
조정한 크기였다고 글이 스스로 밝힌다.[^tracel-matmul]
AMD와 Apple에서 제조사 도구보다 빠른지는 이 자료로 알 수 없다.
NVIDIA 밖의 성능 때문에 CubeCL을 고른다면 자기 행렬 크기로
직접 재는 일을 도입 조건으로 두어야 한다.

### 라이브러리 대신 언어가 필요한 때

행렬 곱만 필요하다면 cuBLAS 같은 완성품이 쉽다.
완성품이 못 하는 일은 연산을 합치는 것이다.
행렬 곱의 결과를 메모리에 쓰기 전에 활성화 함수까지 적용하면
느린 메모리 왕복이 한 번 줄지만, 미리 컴파일된 라이브러리에는
그 자리에 끼어들 방법이 없다.[^tracel-matmul]
nathanielsimard도 Burn이 실행 중에 만들어지는 연산 그래프를 합쳐야 했기 때문에
CubeCL을 만들었다고 설명했다.[^nathaniel-why]

그러므로 CubeCL이 맞는 자리는 여러 종류의 GPU를 지원하면서
연산을 합쳐야 하는 라이브러리이다.
NVIDIA 하나만 지원하거나 표준 연산으로 충분하다면,
아직 바뀌고 있는 API와 장치별 특수화를 떠안을 이유가 적다.

---

[^rfoo]: <https://news.ycombinator.com/item?id=43780919>

[^adastra]: <https://news.ycombinator.com/item?id=43779056>

[^zekrioca]: <https://news.ycombinator.com/item?id=43778066>

[^darkmsparks]: <https://news.ycombinator.com/item?id=43781744>

[^legneato]: <https://news.ycombinator.com/item?id=43778116>

[^nathaniel-safety]: <https://news.ycombinator.com/item?id=43785168>

[^syl20bnr]: <https://news.ycombinator.com/item?id=43781416>

[^nathaniel-comptime]: <https://news.ycombinator.com/item?id=43778578>

[^nathaniel-why]: <https://news.ycombinator.com/item?id=43781819>

[^tracel-matmul]: Tracel, [State-of-the-Art Multiplatform Matrix Multiplication Kernels](https://burn.dev/blog/sota-multiplatform-matmul/), 2025-07-18
