# Rust GPU 크로스 플랫폼 데모

원문: [Rust running on every GPU](https://rust-gpu.github.io/blog/2025/07/25/rust-on-every-gpu/)

HN 토론: <https://news.ycombinator.com/item?id=44692876> (605점, 205개 댓글)

## 요약

2025년 7월 25일 Rust GPU 블로그에 올라온 글이다.
Rust GPU와 Rust CUDA의 메인테이너이자 naga 기여자인 글쓴이가 하나의
Rust 코드베이스를 모든 주요 GPU 플랫폼에서 돌리는 데모를 공개한다.
대상은 NVIDIA의 CUDA, Vulkan 호환 GPU의 SPIR-V, Apple의 Metal,
Windows의 DirectX 12, 브라우저의 WebGPU, GPU가 없는 시스템의 CPU 대체 경로다.
셰이더나 커널 언어는 쓰지 않고 평범한 Rust로만 쓴다고 한다.

### 세 프로젝트

글은 Rust로 GPU를 다루는 세 프로젝트를 소개한다.

| 프로젝트  | 하는 일                                                            |
| --------- | ------------------------------------------------------------------ |
| Rust GPU  | Rust 코드를 SPIR-V로 컴파일한다                                    |
| Rust CUDA | Rust 코드를 NVVM IR로 컴파일해 CUDA 런타임으로 NVIDIA GPU에서 실행 |
| Naga      | wgpu 팀의 변환 계층으로 WGSL, SPIR-V, GLSL, MSL, HLSL 사이를 번역  |

세 프로젝트는 서로 다른 시기에 다른 목표로 시작되어 따로 존재했고,
글쓴이는 이를 가깝게 하려고 일해 왔다.
이 데모는 모든 주요 GPU 백엔드가 “많은 우회 없이” 하나의
Rust 코드베이스에서 돌아간 첫 사례라고 한다.
다만 거친 부분이 많고 할 일이 많다고 밝힌다.

### 구성 방식

데모는 비토닉 정렬이라는 하나의 컴퓨트 커널을 구현한다.
백엔드는 Rust 기능 플래그와 컴파일 대상으로 고른다.

| 명령                        | 동작                                                                                        |
| --------------------------- | ------------------------------------------------------------------------------------------- |
| `cargo run --release`       | 호스트와 커널을 모두 네이티브 CPU 코드로 컴파일한다                                         |
| `cargo run --features wgpu` | 커널을 SPIR-V로 컴파일해 바이너리에 넣고, 실행 때 naga가 플랫폼 언어로 번역해 wgpu가 넘긴다 |
| `--features wgpu,vulkan`    | wgpu가 Vulkan을 쓰도록 강제한다(예: macOS의 MoltenVK)                                       |
| `--features ash`            | `ash` crate로 Vulkan 전용 백엔드를 쓴다                                                     |
| `--features cuda`           | 커널을 PTX로 컴파일해 `cust` crate로 CUDA 드라이버에 싣는다                                 |

wgpu 경로에서 macOS는 SPIR-V를 MSL로, Windows는 HLSL로 번역하고,
Linux와 Android는 SPIR-V를 그대로 Vulkan에 넘긴다.
CUDA 경로의 커널은 CUDA가 PTX를 SASS(GPU 기계어)로 컴파일해 올린다.

## 분석

### Rust 언어 기능이 GPU 코드에 주는 것

글은 이 프로젝트가 단순 이식이 아니라 Rust의
강점을 보여 주려는 것이라고 말하고 기능별로 나눈다.
GPU에서도 `#![no_std]`를 쓰므로 OS 서비스가 없는
임베디드와 같은 구분이 적용되어, `no_std`이면서
`alloc`을 쓰지 않는 기존 crate는 대체로 수정 없이 GPU에서 돌 수 있다.
뉴타입으로 `ThreadId`, `Stage` 같은 개념을 타입으로 만들고
`#[repr(transparent)]`로 런타임 비용을 없앤다.
enum, 트레이트와 제네릭의 단형화, `#[inline]`, 구조체 조합,
`#[repr(C)]`, 패턴 매칭, derive 매크로, 모듈과 워크스페이스, `rustfmt`,
`clippy`, `cargo doc`, 빌드 스크립트가 CPU 코드와 같이 쓰인다.

### CPU에서 시험하는 개발 주기

커널이 표준 Rust라서 CPU에서 유닛 테스트, gdb와 lldb 디버깅, `println!`,
`proptest` 같은 속성 기반 시험, 코드 커버리지(coverage)를 쓸 수 있다.
GPU가 없는 CI에서도 로직을 시험할 수 있고,
SwiftShader나 lavapipe 같은 소프트웨어 Vulkan 드라이버로
Vulkan 커널 신호를 얻어 비싼 NVIDIA GPU 시간을 아낄 수 있다고 한다.

## 비평

### 글쓴이가 밝힌 거친 부분

글은 개발자 경험이 여전히 “거칠고 덧댄 것 같다”고 인정한다.

| 문제          | 내용                                                                                       |
| ------------- | ------------------------------------------------------------------------------------------ |
| 컴파일러 통합 | 백엔드가 `rustc`에 들어 있지 않고 특정 nightly 버전이 필요하다. 일정은 없다                |
| LLVM 7.1 의존 | Rust CUDA가 NVIDIA 툴체인에 묶여 대부분의 배포판에 패키지가 없다. Docker 이미지로 대응한다 |
| 디버깅        | 계층마다 디버그 정보 지원이 다르고 오류가 불투명하다                                       |
| API 불일치    | 두 프로젝트가 따로 진화해 스레드 인덱스 접근과 표준 라이브러리 이름이 다르다               |
| 경계 안전     | enum의 유효하지 않은 값을 호스트와 커널 사이에 넘기면 미정의 동작이다. 패딩도 수동이다     |

성능은 “아직 최적화를 시작하지도 않았다”고 말한다.
따라서 이 데모는 같은 코드가 돈다는 것을
보일 뿐 각 백엔드의 속도를 보여 주지 않는다.

### HN의 회의

HN에서 vouwfietsman은 GPU API 위의 추상화를 불신하며, 각 대상이 의미 있게 다르고
저수준 세부를 쓰는 것이 핵심이라 그것을 성가신 것으로
다루면 버그와 성능 손실이 생긴다고 했다.[^vouwfietsman]
Voultapher는 도메인 Rust 코드, 백엔드 추상화, wgpu,
Vulkan이나 DX12, 드라이버, 하드웨어의 여섯 층을 세고
성능에 중요한 플랫폼별 특성이 얼마나 지켜질지 의문이라고 했다.[^voultapher]
Archit3ch는 오디오 앱에서 “Rust, WebGPU, SPIR-V, MSL, Metal” 경로가
취약해 보이고 Metal을 바로 쓰는 Julia 경로와 대비된다고 했다.[^archit3ch]
chrisldgk는 WebGPU가 이미 단일 API로 이 문제를 풀지 않느냐고 물었다.[^chrisldgk]
반대로 slashdev는 이것이 벤더 종속을 깨고
하드웨어 간 경쟁을 열 가능성이 있다고 보았다.[^slashdev]

### 추상화 층을 쌓는 비용

글은 층을 줄이는 방법도 보여 준다.
`ash`로 wgpu 없이 Vulkan을 쓰거나 CUDA를 직접 쓰는 백엔드를 고를 수 있으니
추상화를 선택하지 않는 길도 열려 있다는 점이 위 비판에 대한 부분적인 답이다.

## 인사이트

### 이식성과 직접성의 선택

[CubeCL](cubecl.md)은 하나의 IR로 여러 백엔드를 묶고,
이 프로젝트는 표준 Rust를 SPIR-V와 NVVM으로 직접 컴파일한다.
두 접근 모두 “한 번 쓰면 어디서나”에 대한 HN의 같은 반론,
곧 플랫폼 차이를 숨기면 성능을 잃는다는 반론을 받는다.
답은 수치로 나와야 하며 글에는 아직 수치가 없다.

### 결론을 바꿀 관찰

백엔드가 `rustc`에 통합되는지, 벤더 라이브러리 대비 성능 비교가 나오는지,
Rust GPU와 Rust CUDA의 API가 통합되는지가 이 평가를 바꾼다.

---

[^vouwfietsman]: <https://news.ycombinator.com/item?id=44693042>

[^voultapher]: <https://news.ycombinator.com/item?id=44693669>

[^archit3ch]: <https://news.ycombinator.com/item?id=44693775>

[^chrisldgk]: <https://news.ycombinator.com/item?id=44693392>

[^slashdev]: <https://news.ycombinator.com/item?id=44694487>
