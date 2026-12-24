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

아래 반응은 공개 당시의 것이다.
이후 저장소의 README는 Metal 2 이상을 지원 백엔드로 적고
DirectX 12와 WebGPU도 선택 항목으로 더했다.[^igl-readme]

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

### 새 API가 생기는 이유

HN의 질문대로 이미 열린 표준인 OpenGL을 아래 API 위에 다시 구현하면
새 API는 필요 없어 보인다.[^hgs3]
README는 이 길을 택하지 않은 까닭을 명령 버퍼와
상태 묶음 같은 현대적 개념에서 찾는다.[^igl-readme]
오래된 인터페이스를 유지하면 프로그램의 의도를 라이브러리가
추측해 새 API로 옮겨야 하고, 그 추측이 곧 비용과 버그가 된다.
추상화는 가장 낮은 공통분모보다 앞으로 남을 모델에 맞출 때 얇아진다.
다른 분야에서도 옛 인터페이스를 감싸는 것과 새로 정의하는 것 사이의
선택은 기존 코드의 양과 추측의 비용을 견주어 정하게 된다.

### 이식성보다 비싼 기기의 다양성

README가 내세우는 강점은 지원하는 API의 수가 아니라 수많은
Android 기기에서 검증되었다는 점이다.[^igl-readme]
같은 Vulkan이라고 적혀 있어도 드라이버마다 결함과 성능이 다르다.
이런 차이는 명세를 읽어서 알 수 없고
많은 사용자의 기기에서 문제가 터져야 드러난다.
큰 앱을 가진 회사가 공개한 라이브러리의 가치는
설계보다 그 속에 쌓인 우회 코드에 있을 때가 많다.
라이브러리를 고를 때 지원 목록보다 최근에 어떤 기기의
문제를 고쳤는지 살펴야 하는 이유다.

### WebGPU를 품은 다른 추상화

공개 당시 IGL은 WebGPU와 비슷한 자리를 차지하는 경쟁자로 보였다.
이제 IGL은 WebGPU를 여러 백엔드 가운데 하나로 두고
Dawn 위에서 돌린다.[^igl-readme]
공통 층이 다른 공통 층을 아래에 두는 구조는 낭비처럼 보이지만
역할을 나누어 보면 자연스럽다.
표준은 브라우저까지 닿는 범위를 주고, 회사의 라이브러리는
표준이 정하지 않은 기기별 대응과 자기 앱의 요구를 맡는다.
표준이 나왔을 때 자체 추상화를 버릴지 묻기보다,
표준을 끼워 넣을 수 있게 경계를 그어 두는 편이 오래간다.

### 필요한 만큼의 추상화

작은 프로젝트에 이 라이브러리가 맞는지는 별개의 문제다.
여러 플랫폼에 같은 앱을 내지 않는다면 Metal이나 Vulkan 하나를 바로
쓰거나 Sokol처럼 단순한 대안을 고르는 편이 이해하기 쉽다.[^joeld42]
공통 인터페이스는 플랫폼 수가 늘수록 이득이 커지지만,
문제가 생겼을 때 살펴볼 층도 하나 더 만든다.
고르기 전에 셀 것은 지원하고 싶은 플랫폼이
아니라 실제로 시험할 수 있는 플랫폼의 수다.

---

[^genmud]: <https://news.ycombinator.com/item?id=36635754>

[^stevebmark]: <https://news.ycombinator.com/item?id=36635980>

[^pavlov]: <https://news.ycombinator.com/item?id=36636143>

[^tambourine]: <https://news.ycombinator.com/item?id=36635731>

[^chmod775]: <https://news.ycombinator.com/item?id=36638566>

[^hgs3]: <https://news.ycombinator.com/item?id=36636884>

[^joeld42]: <https://news.ycombinator.com/item?id=36636287>

[^igl-readme]: GitHub, [facebook/igl README](https://github.com/facebook/igl/blob/main/README.md)
