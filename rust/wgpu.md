# wgpu: Rust용 크로스 플랫폼 그래픽스 API

<https://wgpu.rs/>

<https://github.com/gfx-rs/wgpu>

HN 토론: <https://news.ycombinator.com/item?id=47002825> (317점, 308개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=19327043> (274점, 74개 댓글)

## 소개

wgpu는 안전하고 순수 Rust로 작성한 크로스 플랫폼 그래픽스 API다.
Vulkan, Metal, D3D12, OpenGL 위에서 네이티브로 돌고,
웹에서는 WebAssembly를 통해 WebGL2와 WebGPU 위에서 돈다.
API는 WebGPU 표준을 바탕으로 하되 완전히 네이티브 Rust 라이브러리이고,
Firefox, Servo, Deno의 WebGPU 통합의 핵심으로 쓰인다고 README가 밝힌다.
사이트 wgpu.rs는 일반 그래픽스와 GPU 연산 모두에 쓸 수 있다고 소개한다.

저장소는 2018년 9월 13일에 만들어졌고, 2026년 12월 11일 기준으로 별 18,783개,
포크 1,762개, 열린 이슈와 풀 리퀘스트 1,419건이다.
라이선스는 Apache-2.0과 MIT이고, 기여자는 익명을 포함해 767명이다.
crates.io의 `wgpu`는 최신 버전이 31.0.1이고
누적 내려받기가 6,123만 회, 최근 내려받기가 2,624만 회다.[^crates]
최신 릴리스는 2026년 12월 4일 31.0.0과 31.0.1이다.

프로젝트는 원래 Firefox를 위한 WebGPU 구현으로 시작해, 표준이 자리 잡으며
모든 웹 브라우저에서 쓸 수 있는 것이 되었다고 `GOVERNANCE.md`가 설명한다.
이 문서는 지금의 구성, 지원 플랫폼, 버전 정책과 변경 흐름을 정리한다.

## 구성

### 저장소의 구성 요소

| 디렉터리                         | 역할                                                                     |
| -------------------------------- | ------------------------------------------------------------------------ |
| `wgpu`                           | 사용자가 쓰는 WebGPU 스타일 API 라이브러리                               |
| `wgpu-core`                      | WebGPU 구현의 핵심. 자바스크립트 플랫폼이 자기 WebGPU API를 만들 때 쓴다 |
| `wgpu-hal`                       | Vulkan, Metal, DX12, GL 백엔드를 감싼 하드웨어 추상 계층                 |
| `wgpu-types`                     | 여러 crate가 공유하는 타입                                               |
| `naga`, `naga-cli`, `naga-types` | 셰이더 번역기와 도구                                                     |
| `wgpu-sync`                      | 잠금 관련 보조 crate                                                     |
| `deno_webgpu`, `cts_runner`      | Deno의 WebGPU 통합과 WebGPU 적합성 시험(CTS) 실행기                      |
| `examples`, `tests`, `benches`   | 예제, 시험, 벤치마크                                                     |

`GOVERNANCE.md`의 임무는 두 갈래다.
`wgpu-core`는 자바스크립트 플랫폼이 제대로 된 WebGPU API를 구현하게 하고,
`wgpu`는 네이티브 응용 프로그램이 JavaScript API를
포함한 모든 주요 플랫폼에 배포할 수 있게 하는 WebGPU 스타일 라이브러리다.
WebGPU 표준과 아직 표준이 아닌 기능을 시험하는 실험장이기도 하다고 밝힌다.

### 지원 플랫폼

| API    | Windows                       | Linux와 Android       | macOS와 iOS   | 웹(wasm)          |
| ------ | ----------------------------- | --------------------- | ------------- | ----------------- |
| Vulkan | 1급                           | 1급                   | MoltenVK 필요 |                   |
| Metal  |                               |                       | 1급           |                   |
| DX12   | 1급                           |                       |               |                   |
| OpenGL | 하위 호환(GL 3.3+) 또는 ANGLE | 하위 호환(GL ES 3.0+) | ANGLE 필요    | 하위 호환(WebGL2) |
| WebGPU |                               |                       |               | 1급               |

“1급”은 README의 First Class Support이고,
“하위 호환”은 Downlevel/Best Effort 지원이다.
ANGLE은 GL ES 3.0만 지원하는 변환 계층이며,
macOS와 iOS에서는 `angle` 기능을 켠다.

### 시작하기

예제는 <https://wgpu.rs/examples/>에서 웹으로 볼 수 있고,
소스는 저장소의 `examples`에 있다.
다음 명령으로 직접 돌린다.

```sh
cargo run --bin wgpu-examples <예제 이름>
```

README는 처음 배우는 사람에게 Learn Wgpu를,
WebGPU를 먼저 익히려면 WebGPU Fundamentals를 권한다.
`docs.rs/wgpu`에는 구조 패턴과 디버깅 요령을 담은 문서 모듈이 있고,
C나 다른 언어에서는 C 바인딩인 wgpu-native를 쓴다.
wgpu.rs의 바인딩 목록에는 C++, Crystal,
D, Go, Jai, Julia, JVM, Kotlin 등이 있다.

환경 변수로 동작을 고를 수 있다.
`WGPU_BACKEND`는 쓸 백엔드(`vulkan`, `metal`, `dx12`,
`gl`)를 쉼표로 지정하고, `WGPU_ADAPTER_NAME`은 어댑터 이름의
일부(대소문자 무시)로 어댑터를 고르며, `WGPU_DX12_COMPILER`는
DX12 셰이더 컴파일러(`dxc`, `static-dxc`, `fxc`)를 정한다.
`dxc`는 `dxcompiler.dll` 1.8.2502 이상이 작업 디렉터리에 있어야 한다.

### 버전 정책

README의 최소 지원 Rust 버전(MSRV)은 `wgpu`와 `wgpu-core`가 1.87,
시험과 예제를 포함한 나머지 작업 공간이 1.95다.
MSRV는 호환을 깨는 릴리스에서만 올리며,
호환을 깨는 버전을 석 달마다 낸다고 한다.
`wgpu-core`의 MSRV는 Firefox 나이틀리의 것을 앞서지 않고,
`wgpu`의 MSRV는 Servo의 것을 앞서지 않으며,
저장소 MSRV는 `stable − 3` 이하여야 한다는 규칙도 적혀 있다.
그래서 최근 릴리스는 29.0.4(2026-07-01), 30.0.0(2026-07-01),
31.0.0(2026-12-04)처럼 주 버전이 자주 오른다.

### WGSL과 표준 추적

`wgpu`는 WebGPU API를 관용적인 Rust로 옮기는 것을 목표로 하지만,
명세와 WGSL이 아직 작업 초안이어서 구현이 따라가는 중이라고 README가 밝힌다.
네이티브에서는 Naga가 WGSL을 각 플랫폼의 셰이더 언어로 번역하고,
브라우저에서 `webgl` 기능 없이 돌면 WGSL이 브라우저의 WebGPU 구현으로
그대로 넘어가며, `webgl` 기능을 켜면 Naga가 WGSL을 GLSL로 번역한다.
Naga와 명세의 차이를 한눈에 요약한 문서는 없다고 한다.

## 분석

### 31.0.0의 호환 변경

2026년 12월 4일 31.0.0은 호환을 깨는 변경을 아홉 가지 내걸었다.[^changelog]

| 변경                                                          | 영향                                                                                                   |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `parking_lot` 기능 제거                                       | `std` 기능이 켜지면 항상 새 `wgpu-sync` crate로 `parking_lot`을 쓴다. 기능 이름을 적었다면 지워야 한다 |
| Metal 표면이 `PreMultiplied` 합성 알파를 안내                 | `PostMultiplied`를 쓰던 투명 macOS 창은 `UnsupportedAlphaMode` 검증 오류가 난다                        |
| `DeviceDescriptor`에 `default_queue` 필드                     | 기본 큐 레이블을 지정한다                                                                              |
| `TEXTURE_COMPONENT_SWIZZLE`과 `TextureViewDescriptor.swizzle` | 셰이더가 보는 채널 매핑. 항등이 아니면 기능이 필요하다                                                 |
| `BufferView`가 네이티브에서 언맵을 막는다                     | 뷰가 살아 있는 채 `Buffer::destroy`나 `Device::destroy`를 부르면 panic이다                             |
| `get_mapped_range`는 `MapMode`와 맞아야 한다                  | 쓰기 매핑에서 읽기용 호출은 오류다                                                                     |
| `Queue::submit`이 `Option<SubmissionIndex>` 반환              | 제출이 드라이버에 닿지 못하면 `None`이다                                                               |
| `TextureDescriptor.texture_binding_view_dimension`            | WebGPU의 같은 이름 필드. 새 다운레벨 플래그가 있다                                                     |
| Windows의 Vulkan에서 DXGI 스왑체인                            | 별도 항목                                                                                              |

각 변경은 작지만, 이처럼 주 버전마다 필수 필드가 늘고
반환 형식이 바뀌어서 업그레이드는 코드 수정을 동반한다.
특히 `BufferView`는 읽기 중인 메모리를 지켜 주는 대신,
뷰를 `Device::poll`, `Queue::submit`, `Surface::configure` 사이에
살려 두면 교착이 날 수 있다는 규칙이 새로 생겼다.[^changelog]

### GPUI가 wgpu를 쓰는 자리

wgpu와 GPUI는 경쟁하는 기술이 아니라 의존 관계다.
wgpu는 GPU를 다루는 하층 부품이고, GPUI는 창과 입력과 글자와
위젯과 상태 관리까지 갖춘 UI 프레임워크이며 Linux와 웹에서 wgpu로 그린다.
macOS는 Metal, Windows는 Direct3D 11을 직접 쓰므로
GPUI가 wgpu 위에 서 있는 것은 아니다.[^gpui-gh]
플랫폼별 렌더러와 crate 구조는 [GPUI](../gpui/gpui.md)의
플랫폼 장에 정리했고, 다른 Rust UI 도구와의 위치 관계는
[Rust GUI 생태계 지도](gui-ecosystem.md)에 있다.

2026년 2월 Zed 저장소는 Linux 렌더러를 blade에서 wgpu로
바꾸는 풀 리퀘스트를 병합했고, HN에서 317점을 받았다.[^zed-pr]
외부 기여자 zortax가 1월 14일 올린 이 변경(커밋 27개)은 blade가
Zed 사용자와 서드파티 GPUI 앱에 문제를 일으킨다는 이유로 시작되었다.
메인테이너는 Windows와 macOS의 자체 렌더러를 당장 바꿀 계획이 없다고
답했고, 이유는 DirectX 12 없는 GPU 지원,
Khronos 네이티브 드라이버의 버그와 지연, 번역 계층을 줄이려는 단순함이었다.
빈 창의 메모리가 wgpu 쪽이 더 크다는 지적도 나왔다.
세부는
[GPUI Linux 렌더러의 wgpu 전환](../gpui/gpui-linux-wgpu-renderer.md)에 있다.
저장소의 crate 이름에도 `gpui_renderer_wgpu`가 들어 있다.
ZeroCool2u는 wgpu로 옮기면 이론적으로 Zed를
브라우저에서도 돌릴 수 있다는 부수 효과를 꼽았다.[^ZeroCool2u]
the__alchemist는 이 선택을 실제 응용을 위해 만든 UI 라이브러리가 고른 것이라서
wgpu에 대한 신뢰의 표시로 읽었다.[^the__alchemist]

## 비평

### 순수 Rust라는 안전성의 범위

2019년 “The rise of wgpu” 스레드에서 한 댓글은 “안전은 더 낮은 계층에서
다루므로 Rust 문법과 기능에 기대지 않는다”는 글 속 문장을 두고,
안전한 C를 짜고 Rust 래퍼를 씌운 것이냐고 물었다.[^underscore-user]
지금의 wgpu는 `wgpu-hal`이 드라이버 API를 직접 호출하는 `unsafe` 코드를 품고
있고, 안전을 보장하는 곳은 그 위의 검증 계층이다.
31.0.0이 `BufferView`가 해제된 메모리를 읽을 수 있던 결함을 고친 것도,
안전한 API 아래에 정리해야 할 구멍이 남아 있었다는 뜻이다.[^changelog]

### 표준이 움직이는 동안의 호환 부담

README는 WGSL과 명세가 작업 초안이어서 wgpu가 명세와 다를 수 있다고
쓰고, Naga의 차이를 모은 요약이 없다고 한다.
호환을 깨는 버전을 석 달마다 내는 정책도 사용자에게는 주기적인 이주 비용이다.
비교적 안정적인 프레임워크 위에
올린 상위 라이브러리는 이 비용을 아래로 전가한다.
HN에서 piker는 Rust GUI가 핵심 의존성의 인력이 모자라고
절반만 구현된 프로젝트가 많은 어려운 지점에 있다고 썼다.[^piker]
wgpu의 열린 이슈 1,419건과 석 달 주기의 주 버전은 이 우려와 함께 읽을 만하다.

### WebGPU 표준에 대한 회의

conorbergin은 Vulkan 1.3이 이전 API와 크게 달라졌고
WebGPU는 1.0에 더 가깝다는 말을 들었다며, 게임 엔진과 과학 계산에서
WebGPU를 겨냥하는 관심이 적다는 점을 지적했다.[^conorbergin]
2019년에 dman은 그래픽스 업체와 플랫폼 업체가 이 표준에 동참하는지가 중요한
질문이라고 했고,[^dman] sharpneli는 WebGPU도 성능 이식성을 확보하기 어렵고
배리어를 직접 설정하게 하므로 더 높은 수준의 API가 필요하다고 했다.[^sharpneli]
wgpu는 WebGPU의 모양을 따르기 때문에 이 한계도 물려받는다.

## 인사이트

### 여러 프로젝트의 공통 하층이 된 구조

wgpu는 브라우저(Firefox, Servo, Deno)와 네이티브 프로젝트(Zed의
GPUI 같은 UI 프레임워크)가 같은 구현을 쓰는 드문 자리에 있다.
`GOVERNANCE.md`는 의사 결정에 영향을 주는 집단으로 커뮤니티 리더십 세 명,
Firefox의 WebGPU 팀, Deno의 WebGPU 기여자를 든다.
브라우저 팀의 정합성 요구와 네이티브 응용의
성능 요구가 같은 저장소에서 부딪히는 구조다.
이 조합이 wgpu에 안정성과 속도 모두를 요구하는 이유이고,
석 달 주기의 호환 변경이 그 긴장을 보여 준다.

### 렌더러를 고르는 질문

UI 프레임워크가 wgpu를 택하는 것은 플랫폼마다 렌더러를 따로 쓰던 부담을
줄이는 대신 wgpu의 버전 주기를 따르는 선택이다.
GPUI는 이 선택을 Linux와 웹에만 적용하고 Windows와 macOS는 자체 렌더러를 유지해,
한 부품을 어디까지 받아들일지를 플랫폼별로 나눈 사례다.
[GPUI](../gpui/gpui.md)의 릴리스 노트에 렌더러 crate 이름 변경이 들어 있는
것처럼, 하위 계층의 변화는 상위 프레임워크의 호환 변경으로 전파된다.
wgpu를 도입하는 쪽은 업그레이드 주기를 어떻게 흡수할지를 먼저 정해 두어야 한다.

### 결론을 바꿀 관찰

32 이후의 호환 변경이 31처럼 필드 추가와 반환 형식 변경에 머무는지,
열린 이슈의 증가 속도가 처리 속도를 앞서는지가 첫 관찰 지점이다.
WGSL 명세가 확정되어 Naga와의 차이를 설명하는
문서가 생기면 가장 큰 불확실성이 하나 줄어든다.

---

[^crates]: crates.io, [wgpu](https://crates.io/crates/wgpu), 2026-12-11

[^changelog]: GitHub, [CHANGELOG.md (gfx-rs/wgpu)](https://github.com/gfx-rs/wgpu/blob/trunk/CHANGELOG.md), 2026-12-11

[^zed-pr]: GitHub, [gpui: Remove blade, reimplement linux renderer with wgpu (zed-industries/zed #46758)](https://github.com/zed-industries/zed/pull/46758), 2026-02-13

[^ZeroCool2u]: <https://news.ycombinator.com/item?id=47002991>

[^the__alchemist]: <https://news.ycombinator.com/item?id=47004414>

[^piker]: <https://news.ycombinator.com/item?id=47003058>

[^conorbergin]: <https://news.ycombinator.com/item?id=47003161>

[^dman]: <https://news.ycombinator.com/item?id=19329050>

[^sharpneli]: <https://news.ycombinator.com/item?id=19329956>

[^underscore-user]: <https://news.ycombinator.com/item?id=19328305>

[^gpui-gh]: GitHub, [zed-industries/gpui](https://github.com/zed-industries/gpui), 2026-12-11
