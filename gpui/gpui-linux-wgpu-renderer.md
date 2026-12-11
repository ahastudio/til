# GPUI Linux 렌더러의 wgpu 전환

<https://github.com/zed-industries/zed/pull/46758>

HN 토론: <https://news.ycombinator.com/item?id=47002825> (317점, 308개 댓글)

## 소개

Zed 저장소의 풀 리퀘스트(pull request) #46758은 GPUI의
Linux 플랫폼 렌더러를 blade 그래픽스 라이브러리에서 wgpu로 바꾼 변경이다.
제목은 “gpui: Remove blade, reimplement linux renderer with wgpu”이고,
zortax가 2026년 1월 14일에 올렸으며 커밋 27개를 거쳐 2026년 2월 13일 병합되었다.
병합한 사람은 reflectronic이다.

작성자는 blade가 Zed 사용자뿐 아니라 GPUI를 쓰는
서드파티 앱에도 문제를 일으킨다고 설명한다.
그래서 blade를 없애고 Rust UI와 그래픽스 생태계의
사실상 표준인 wgpu로 Linux 플랫폼을 다시 구현했다.
wgpu의 개선을 그대로 받고, bevy 게임 엔진이나 iced 같은
다른 프로젝트의 기여도 이득이 된다는 것이 이유다.
Nvidia와 Smithay 기반 Wayland 컴포지터에서의 화면 멈춤을 직접 시험했고,
관련 이슈로 #44814, #40481 등을 연결했다.
릴리스 노트는 “N/A”로 적혀 있다.
wgpu 자체는 [wgpu](../rust/wgpu.md)에서,
GPUI의 플랫폼별 렌더러 구성은 [GPUI](gpui.md)에서 다룬다.

## 분석

### 메인테이너의 반응과 범위

리뷰어 reflectronic은 몇 시간 안에 이 접근에 관심이 있고
대략 보기에 좋아 보인다고 답했다.
리뷰에서는 Rgba16Unorm을 장치 기능이 지원될 때만 허용하도록
고치고, 8비트 형식을 항상 우선하도록 바꾸었으며,
surface 생성 방식과 어댑터 선택 로직, 어댑터 정보 보고를 다듬었다.
camspiers가 `SurfaceTargetUnsafe::from_window`를 쓰자고 제안했을 때 zortax는
어차피 오류를 감싸므로 불필요한 복잡성이라고 답했고 camspiers도 동의했다.

### 닫은 이슈들

zortax는 이 변경이 #39097, #44814, #45836, #40481, #38497을 닫는다고
믿는다고 썼고, 재현하지 못한 #40361과 #44252도 후보로 들었다.
병합 뒤 3월에는 Linux 화면 멈춤과 충돌, 메모리 과다 사용,
Wayland 창이 나타나지 않는 문제 등 십여 개 이슈가 이 PR에 연결되어 닫혔다.
macOS Blade 렌더러의 분할 화면 오류(#27767)도 목록에 들어 있다.

### Windows와 macOS는 바꾸지 않는다

bowenxuuu와 maddythewisp가 Windows와 macOS에도 wgpu를
쓰거나 기능 플래그로 고를 수 있게 하자고 물었다.
reflectronic은 당장 교체할 계획이 없다고 답했다.
이유는 두 가지다.
Windows에서는 DirectX 12가 없는 일부 GPU도 지원하고,
Khronos API의 기본 드라이버는 D3D보다 버그가 많고
지연이 길다(DirectX는 컴포지션 엔진을 거치는 전용 표시 경로가 있다).
또 GPUI의 작업량이 단순해서 번역 계층을 여러 겹 두지 않는
DirectX 11 렌더러를 두는 편이 낫다고 했다.
zortax는 wgpu의 Vulkan, DirectX 12, ANGLE 기반 OpenGL ES 백엔드가
오히려 호환 범위를 넓힌다고 반박했지만 밀어붙이려는 뜻은 아니라고 덧붙였다.
이 대화가 오늘날 GPUI가 macOS는 Metal,
Windows는 Direct3D 11, Linux는 wgpu를 쓰는 구성의 배경이다.

### 웹 가능성

pampas9000은 wgpu를 쓰니 Flutter Web처럼 웹 클라이언트가 가능해지느냐고 물었다.
maddythewisp는 렌더러 밖에서 백그라운드 작업과 파일 시스템,
입력 API를 웹과 wasm에 맞게 구현해야 한다고 답했다.
TimTheBig는 최소 기능 집합을 WASI로 잡으면 작업이 쉬워질 것이라고 덧붙였다.

HN에서도 같은 기대가 나왔다.
ZeroCool2u는 wgpu로 옮기면 추가 작업을 거쳐 Zed를
브라우저에서 돌릴 수도 있다고 보았다.[^zerocool]
conorbergin은 Vulkan 1.3이 이전 API와 크게 다른데 WebGPU는 1.0에
가까운 동작이라며, 게임 엔진과 과학 계산 쪽에서 WebGPU를 겨냥하는
관심이 적다는 점에서 WebGPU가 좋은 표준인지 물었다.[^conorbergin]

## 비평

### 메모리 증가 우려는 측정 방식에서 갈렸다

bowenxuuu는 Windows 11에서 공식 wgpu 예제의 빈 창이 약 100MB를 쓰는데
GPUI의 빈 창은 약 10MB라고 지적했다.
zortax는 실제 화면을 그리면 차이가 달라질 수 있고
MemoryHints로 초기 메모리를 줄일 수 있다고 답했다.
Linux에서는 zeux가 이 PR로 VRAM 사용이 크게 늘었다고 nvtop 화면으로 보고했다.
zortax는 호스트 메모리가 542M에서 537M으로 오히려 줄었다며
재현하지 못했다고 했는데, zeux는 자신이 본 것은
호스트 메모리가 아니라 GPU 메모리 열이라고 바로잡았다.
이 대화는 같은 이름의 지표가 서로 다른 열을 가리켜 어긋난 사례다.
스레드에 보이는 범위에서는 GPU 메모리 차이에 대한 결론이 나오지 않았다.

### 호환성 판단의 근거

reflectronic이 든 DirectX 11 유지 이유 가운데 “일부 GPU가 DirectX 12를
지원하지 않는다”는 것은 전제를 바로 확인할 수 있는 사실 주장이다.
반면 “Khronos API의 네이티브 드라이버가 더 버그가 많다”는 말은
일반론이어서 이번 PR에서 수치로 뒷받침되지 않았다.
macOS에서 Metal을 직접 쓰는 것이 호환성에
유리한지는 reflectronic 스스로 모르겠다고 했다.

### 병합 뒤에도 이어진 문제

병합 뒤인 3월에 “Zed (with WGPU) consistently hangs for long
periods”(#52403)라는 이슈가 이 PR을 언급하며 올라와 닫혔다.
정확한 원인이 렌더러 전환인지는 PR 스레드에서 알 수 없다.
렌더러 교체가 이전 문제를 대량으로 닫았지만
새 문제의 가능성도 함께 연 것은 분명하다.

### 의존성 인력 부족이라는 배경

HN에서 piker는 Rust GUI가 핵심 의존성의 인력이 부족하고
절반만 구현된 프로젝트가 많은 어려운 상황이라고 보았다.[^piker]
이 PR은 그 상황에서 한 프로젝트가 다른 생태계 공통 부품에
기대는 쪽으로 방향을 정한 사례다.

## 인사이트

### 공유 부품으로의 이동

GPUI가 Linux에서 다른 프로젝트와 함께 쓰는 wgpu를 택한 것은
렌더러의 유지보수 비용을 생태계에 나누는 선택이다.
반면 Windows와 macOS에서는 자체 렌더러를
유지해 메모리와 호환성 위험을 직접 통제한다.
플랫폼마다 선택이 다른 이유가 기술 우위가 아니라 각 플랫폼의
현재 상태에 대한 판단이라는 점이 스레드에 드러난다.

### 외부 기여자가 렌더러를 바꾼 사례

Zed 팀이 쓴 변경이 아니라 첫 기여자의 PR이 핵심 렌더러를 바꾼 것도 눈에 띈다.
작성자는 자신의 Wayland와 Nvidia 환경 문제에서 출발했고,
메인테이너는 “관심 있다”는 답을 하루 안에 주었다.
GPUI를 독립 프로젝트로 키우려는 시점에 외부 기여를 받는
경로가 작동한다는 증거로 읽을 수 있다.

---

[^zerocool]: <https://news.ycombinator.com/item?id=47002991>

[^conorbergin]: <https://news.ycombinator.com/item?id=47003161>

[^piker]: <https://news.ycombinator.com/item?id=47003058>
