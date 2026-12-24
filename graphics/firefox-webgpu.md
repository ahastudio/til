# Firefox 141의 Windows WebGPU 출시

원문: [Shipping WebGPU on Windows in Firefox 141](https://mozillagfx.wordpress.com/2025/07/15/shipping-webgpu-on-windows-in-firefox-141/)

HN 토론: <https://news.ycombinator.com/item?id=44579317> (384점, 170개 댓글)

## 요약

2025년 7월 15일 Mozilla Gfx 팀 블로그에 jblandy가 올린 글이다.
Firefox 141에서 Windows용 WebGPU를 출시한다는 발표다.
WebGPU는 웹 콘텐츠가 GPU를 현대적인 인터페이스로 쓰게 해 주는 API이고,
Mozilla는 게임, 시각화, 로컬 계산의 한계를 높일 것으로 기대한다고 밝힌다.
표준은 W3C의 WebGPU와 WGSL 두 개이며,
Mozilla는 2017년 시작 때부터 참여했다고 한다.

### 일정과 구현

WebGPU는 2023년부터 Chrome에서,
Safari 26에서는 그해 가을 쓸 수 있을 것으로 예상된다고 적는다.
Firefox는 Windows를 먼저 출시한 이유로
사용자 대부분이 Windows에 있다는 점을 든다.
Mac과 Linux는 안정성과 테스트 범위가 충분해지는 대로 몇 달 안에,
Android는 그 뒤에 출시할 계획이다.
Nightly에서는 Android를 뺀 모든 플랫폼에서 이미 쓸 수 있었다.

Firefox의 구현은 Rust crate wgpu를 바탕으로 한다.
wgpu는 Direct3D 12, Metal, Vulkan 위에 통합된 이식 가능한 인터페이스를 제공하고,
독립 오픈 소스 프로젝트이며 Mozilla가 주요 기여자라고 설명한다.
wgpu 자체는 [wgpu](../rust/wgpu.md) 문서에서 다룬다.

### 남은 작업

글은 세 가지를 남은 문제로 든다.

| 문제                    | 내용                                                                                                                 |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------- |
| 프로세스 간 통신        | 버퍼링 없는 IPC가 GPU 샌드박스 프로세스로 가는 요청에 큰 부담을 준다. 버그 1968122로 개선했고 Firefox 142에 들어간다 |
| 작업 완료 감지          | 간격 타이머로 GPU 작업 완료를 알아내 짧은 작업의 지연이 크다. 버그 1870699로 바꾸는 중이다                           |
| `importExternalTexture` | 디코더의 영상을 GPU가 바로 읽는 메서드를 아직 지원하지 않는다. 버그 1827116                                          |

문제는 Bugzilla의 WebGPU 컴포넌트에
`about:support` 내용과 함께 보고해 달라고 요청한다.

## 분석

### wgpu가 브라우저의 기반이다

Firefox의 WebGPU가 wgpu 위에 있다는 점은
[GPUI의 Linux 렌더러 전환](../gpui/gpui-linux-wgpu-renderer.md)과 같은 흐름이다.
한 라이브러리의 개선이 브라우저와 데스크톱 UI 프레임워크에 동시에 퍼진다.
글도 Rust 개발자가 Firefox의 WebGPU를 돕고
싶다면 wgpu가 좋은 출발점이라고 안내한다.

### 출시 범위의 선택

출시가 Windows에 한정된 이유로 글이 든 것은
사용자 분포와 다른 플랫폼의 견고함, 테스트 범위다.
글 필자는 Linux 사용자라서 이 문제가 마음에 와닿는다고 덧붙인다.

## 비평

### 호환성과 성능의 수치가 없다

글은 “많은 사용 사례에서 잘 동작할 것으로 믿는다”고만 말하고
성능 수치나 표준 적합성 통과율을 제시하지 않는다.
IPC 수정의 개선 폭도 “크게 개선했다”고만 적혀 있다.
출시 시점의 완성도를 가늠하려면 그 수치가 필요하다.

### 댓글에 나온 우려

HN에서 SaintSeiya는 현대 그래픽스 API가 OpenGL 시대보다 쉬워지지도
이식성이 좋아지지도 않았고 Vulkan, Metal,
DirectX 12 위에 맞춤 래퍼를 만드는 일이 시간 낭비라고 보았다.[^saintseiya]
coffeeaddict1은 WebGPU가 웹 밖에서도 OpenGL을
대체할 쉬운 크로스 플랫폼 API가 되길 바라지만, Rust 밖에서는 네이티브 코드에
WebGPU를 쓰는 큰 프로젝트가 보이지 않는다고 했다.[^coffeeaddict1]
joelthelion은 이것의 쓰임새를 묻고 사이트가 사용자의
하드웨어로 채굴하는 데 쓰지 않을지 우려했다.[^joelthelion]
darkwater는 구글 제품이 “이 브라우저는 지원하지 않는다”고
하는 문제가 이번에도 이어질지를 물었다.[^darkwater]

### 다른 브라우저와의 순서

modeless는 Firefox가 Chrome보다 Linux에
먼저 WebGPU를 낼 수도 있다고 보았다.[^modeless]
글은 Mac과 Linux를 몇 달 안에 출시하겠다고 했지만 결과는 갈렸다.
WebGPU 표준화 그룹의 구현 현황에 따르면 Mac은 Firefox 145와 147에서 차례로
지원되었고, Linux는 Nightly에서만 기본으로 켜져 있다.[^webgpu-status]

## 인사이트

### 두 번째 구현이 만드는 표준

브라우저 하나만 지원하는 동안에는 명세의
모호한 문장과 그 브라우저의 동작을 구별할 수 없다.
개발자는 문서가 아니라 Chrome에서 되는지를 기준으로 코드를 쓴다.
다른 팀이 다른 언어로 같은 명세를 구현하면
두 결과가 갈리는 곳에서 명세의 빈틈이 드러난다.
Firefox의 출시가 중요한 까닭은 사용자 수보다 이 역할에 있다.
API나 파일 형식을 공개할 때도 두 번째 구현이 나오기 전까지는
표준이 아니라 한 제품의 설명서라고 보는 편이 정확하다.

### 브라우저 밖에서 단단해지는 엔진

wgpu는 Firefox의 부품이면서 게임과 데스크톱 앱이 직접 쓰는 독립 프로젝트다.
브라우저만을 위한 내부 코드였다면 만나지 못했을
그래픽 카드와 사용 방식이 바깥 사용자를 통해 들어온다.
반대로 바깥 사용자는 악의적인 웹 페이지까지 견뎌야 하는
브라우저 수준의 검사를 함께 얻는다.
점유율이 작은 브라우저가 거대한 경쟁자와 같은
기술을 유지하는 현실적인 방법이 여기에 있다.
비용을 나눌 사람을 회사 밖에서 찾으려면 부품을
처음부터 따로 쓸 수 있게 나누어야 한다.

### 켜진다는 것과 쓸 수 있다는 것

글이 남은 일로 든 프로세스 간 통신과 완료 감지는
화려한 기능이 아니라 기다리는 시간의 문제다.
웹의 GPU 요청은 보안을 위해 다른 프로세스를 거치므로,
작은 작업을 자주 보내면 계산보다 전달에 시간이 더 든다.
그래서 지원 여부를 보여 주는 표가 채워져도 어떤 앱은 여전히 느릴 수 있다.
WebGPU로 앱을 만드는 사람은 최고 성능보다 작은 작업을 묶어 보내는
설계를 먼저 하고, 각 브라우저에서 자신의 작업 크기로 시간을 재야 한다.

### 마지막에 남는 플랫폼

Windows와 Mac이 차례로 열리는 동안 Linux는
정식판에서 기다리고 있다.[^webgpu-status]
글쓴이가 Linux 사용자인데도 이 순서가 된 것은 의지가
아니라 시험해야 할 드라이버와 환경의 수가 많기 때문이다.
웹 개발자는 표준이 나왔다는 소식을 모든 사용자가
쓸 수 있다는 뜻으로 받아들이기 쉽다.
GPU가 없는 경우의 다른 길을 임시방편이
아니라 오래 유지할 기능으로 계획해야 이 간격을 견딜 수 있다.

---

[^saintseiya]: <https://news.ycombinator.com/item?id=44581641>

[^coffeeaddict1]: <https://news.ycombinator.com/item?id=44580574>

[^joelthelion]: <https://news.ycombinator.com/item?id=44580671>

[^darkwater]: <https://news.ycombinator.com/item?id=44579672>

[^modeless]: <https://news.ycombinator.com/item?id=44582272>

[^webgpu-status]: GitHub gpuweb Wiki, [Implementation Status](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status)
