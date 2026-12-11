# Meta Intermediate Graphics Library

원문: [Meta Uses Khronos Open Standards in New Intermediate Graphics Library](https://www.khronos.org/blog/meta-uses-khronos-open-standards-in-new-intermediate-graphics-library)

HN 토론: <https://news.ycombinator.com/item?id=36635526> (434점, 209개 댓글)

## 요약

2023년 7월 7일 Khronos 블로그에 Meta의
Alexey Medvedev와 Cameron Sylvia가 기고한 글이다.
Meta가 오픈 소스 그래픽스 라이브러리 IGL(Intermediate
Graphics Library)을 공개했다는 소식이다.
IGL은 GPU의 공통 기능을 저수준 크로스 플랫폼 인터페이스로 묶는 라이브러리이고,
렌더 하드웨어 인터페이스(RHI)를 현대적인 방식으로 추상화한다고 설명한다.
OpenGL, OpenGL ES, WebGL, Vulkan을 공통 인터페이스로 지원한다.

글이 꼽는 특징은 다음과 같다.

| 특징          | 설명                                                                                      |
| ------------- | ----------------------------------------------------------------------------------------- |
| 크로스 플랫폼 | Windows, Linux, macOS, iOS, Android, WebAssembly에서 컴파일하고 돌리는 셸 라이브러리 제공 |
| 고성능        | 하위 API 위에 얹는 부담이 작고 외부 의존성이 적다                                         |
| 쉬운 API      | Vulkan이나 WebGPU에 가깝지만 특정 엔진에 묶이지 않는 새 추상화를 만든다                   |
| 확장성        | 필요에 따라 기능을 더하기 쉽게 만들었다                                                   |
| 오픈 소스     | 상업용을 포함한 어떤 프로젝트에도 라이선스 제한 없이 쓸 수 있다                           |

글은 다른 RHI 라이브러리처럼 한 그래픽스 인터페이스를
다른 것 뒤에 흉내 내지 않고 엔진 전용이 아니면서
현대적인 새 인터페이스를 만든 것이 접근의 차이라고 말한다.

## 분석

### 추상화 층의 위치

IGL의 위치는 wgpu나 WebGPU와 비슷한 “저수준 RHI” 층이고,
Meta의 자체 앱(Quest 등)에 필요한 경로를 오픈 소스로 낸 것으로 읽힌다.
[wgpu](../rust/wgpu.md)가 Rust와 WebGPU 표준을 기반으로 하는
것과 달리 IGL은 C++ 라이브러리이고, 글은 Khronos 표준(OpenGL,
Vulkan, WebGL)을 대상으로 한다고 강조한다.
Khronos 블로그에 기고된 글이라는 점에서 표준 단체의 홍보 성격도 있다.

### 추상화 층을 고르는 기준

[Rust GUI 생태계 비교](../rust/gui-ecosystem.md)가
정리한 층 구분으로 보면, IGL은 그래픽스 API 층의 대안이다.
이 층의 대안이 많다는 사실 자체가 “한 번 쓰고 어디서나”의 비용이 큼을 보여 준다.

## 비평

### 글의 설명은 주장이 많고 증거가 적다

“번개처럼 빠른 렌더링”과 “쉬운 API” 같은 표현에 벤치마크나 코드 예시가 없다.
비교 대상(다른 RHI)과의 차이는 한 문단의 서술에 그친다.

### 데모와 백엔드 독립성에 대한 지적

HN에서 genmud는 글의 스크린샷이 1990년대나 2000년대 초 게임 같아서
라이브러리를 깊이 볼 마음이 들지 않는다고 했다.[^genmud]
stevebmark는 WebGL을 대상으로 한다면서
브라우저에서 도는 데모 링크가 없는 것이 큰 놓친 기회라고 했다.[^stevebmark]
pavlov는 “중간 라이브러리”치고 데스크톱 샘플에 `#if USE_OPENGL_BACKEND` 같은
컴파일 시점 분기가 많아서 백엔드 독립성이 높지 않아 보이고
Metal 백엔드를 켜는 방법도 보이지 않는다고 했다.[^pavlov]
tambourine_man도 글에 Metal 언급이 없다고 짚었다.[^tambourine]

### 저작권 표기와 새 API의 필요성

chmod775는 스크린샷의 장면이 Amazon Lumberyard의
CC-BY 장면인데 “Copyright ©Meta” 표기가 붙었고
화면의 인터페이스도 기성 ImGui일 뿐이라고 지적했다.[^chmod775]
hgs3는 새 API를 만들 이유가 있느냐며 OpenGL이 이미 열린 표준이고 확장 메커니즘도
있으니 OpenGL을 하위 API 위의 래퍼로 구현하면 되지 않았겠느냐고 물었다.[^hgs3]
joeld42는 더 단순한 대안으로 Sokol을 소개했다.[^joeld42]

## 인사이트

### 추상화 층은 계속 만들어진다

2023년에 나온 IGL, 같은 시기의 wgpu와 Dawn, 이후의 CubeCL까지,
“여러 GPU API 위의 공통 층”은 기관마다 다시 만들어 왔다.
각각이 풀려는 문제(Meta의 XR 앱, 브라우저,
Rust 생태계)가 달라서 표준 하나로 수렴하지 않았다는 점이 눈에 띈다.

### 결론을 바꿀 관찰

IGL의 Metal 백엔드 완성도, 브라우저 데모, 다른 RHI와의 성능 비교가
공개되면 “새 API가 필요했는가”라는 질문에 근거 있는 답을 할 수 있다.

---

[^genmud]: <https://news.ycombinator.com/item?id=36635754>

[^stevebmark]: <https://news.ycombinator.com/item?id=36635980>

[^pavlov]: <https://news.ycombinator.com/item?id=36636143>

[^tambourine]: <https://news.ycombinator.com/item?id=36635731>

[^chmod775]: <https://news.ycombinator.com/item?id=36638566>

[^hgs3]: <https://news.ycombinator.com/item?id=36636884>

[^joeld42]: <https://news.ycombinator.com/item?id=36636287>
