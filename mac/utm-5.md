# UTM 5: Apple 기기용 가상 머신

<https://getutm.app/>

<https://github.com/utmapp/UTM>

HN 토론: <https://news.ycombinator.com/item?id=51018472> (310점, 40개 댓글)

GN 토론: <https://news.hada.io/topic?id=39565>

## 소개

UTM은 Mac, iPhone, iPad에서 Windows, Linux,
macOS와 옛 운영체제를 돌리는 무료 오픈소스 앱이다.
안에서는 QEMU와 Apple Virtualization을 쓰고,
복잡한 설정을 Mac 앱다운 화면으로 감싼다.
Apple Silicon에서 ARM64 운영체제는 가상화로 네이티브에 가까운 속도를 내고,
x86이나 PowerPC 같은 다른 프로세서는 느린 emulation으로 돌린다.
라이선스는 Apache 2.0이고, 2026년 12월 24일 기준 star는 37,549개다.

UTM 5는 v5.0.0에서 Vulkan과 OpenGL 4.1 지원으로
시작해 여러 차례의 업데이트로 기능을 채웠다.
HN에 올라온 v5.0.8은 2026년 10월 17일에 나왔고, 11월 18일에는 v5.0.9-2가 나왔다.

## 버전 5의 주요 기능

| 기능                      | 내용                                          | 조건                                              |
| ------------------------- | --------------------------------------------- | ------------------------------------------------- |
| Windows용 DirectX         | Windows 11에서 DirectX 11과 12 가속           | macOS, 실험 단계                                  |
| Linux용 Vulkan 1.3        | VirtIO Venus 드라이버로 지원                  | Linux 데스크톱 화면은 VirGL 권장                  |
| 스냅샷                    | 상태를 저장하고 되돌림                        | QEMU는 macOS와 iOS 26, Apple 가상 머신은 macOS 27 |
| 변경을 저장하지 않는 실행 | 끄면 처음 상태로 돌아가는 일회용 실행         | Apple 가상 머신은 macOS 27                        |
| USB 연결                  | USB 기기를 가상 머신에 넘김                   | Apple 가상 머신은 macOS 27                        |
| 가상 머신 사이의 네트워크 | Shared Network (VM to VM)와 Host Only 모드    | Apple 가상 머신은 macOS 26                        |
| iPhone Duo의 노트북 모드  | 접은 화면의 아래쪽을 키보드나 터치패드로 사용 | iOS 27.1                                          |

v5.0.9에서는 화면이 최대 120Hz까지 모니터의 주사율을 따르고,
외장 SSD를 넘기거나 뺄 때의 안정성이 나아졌다.[^utm509]

## 명령줄에서 쓰기

`utmctl`로 가상 머신을 켜고 스냅샷을 다룰 수 있다.
홈페이지는 자동화와 에이전트에 쓰기 좋다고 소개한다.

```bash
utmctl list

# 변경을 남기지 않는 일회용 실행
utmctl start "Debian 12" --disposable

# 업데이트 전에 저장하고, 문제가 생기면 되돌리기
utmctl snapshot create "Debian 12" --name "Before update"
utmctl snapshot list "Debian 12" --json
utmctl snapshot restore "Debian 12" --snapshot "Before update"
```

macOS 27에서는 새 macOS 가상 머신의 계정, 자동 로그인,
원격 로그인까지 스크립트로 준비할 수 있다.

## 업데이트할 때 주의할 점

- 업데이트 전에 일시 중단한 가상 머신까지 모두 종료한다.
- 최소 버전은 macOS 12와 iOS 15다.
- Windows용 DirectX 드라이버는 새로 설치한 Windows에서 쓰는 것을 권한다.
- 기존 Windows에 넣으려면 옛 화면 드라이버를 제거하는 스크립트를 먼저 실행한다.

## 스냅샷과 일회용 실행 고르기

HN에서 가장 자세한 사용 보고는 스냅샷의 용량 문제였다.
radicality는 120GB쯤으로 잡은 macOS 가상 머신에서 스냅샷을 써 본 뒤,
화면에서 모두 지웠는데도 이전 이미지 파일이 계속 필요하고
용량이 늘기만 한다고 했다.[^radicality]
saagarjha는 스냅샷이 앞의 이미지 위에 겹쳐 쌓이는 구조라 이전 파일이 있어야
하며, 원본 가상 머신 하나를 두고 거기서 스냅샷을 뜨라고 권했다.[^saagarjha]
dpedu는 VMware와 Libvirt가 실행 중에도 스냅샷을 합칠 수 있다며,
모든 도구의 한계는 아니라고 했다.[^dpedu]

깨끗한 상태에서 시험만 하고 버릴 일에는 변경을 저장하지 않는 실행이 낫다.
eliovermeer는 시험과 에이전트 격리에 이 기능이 특히 유용하다며,
변경분이 쌓이지 않는다는 점을 들었다.[^eliovermeer]

| 상황                         | 맞는 방법               | 이유                             |
| ---------------------------- | ----------------------- | -------------------------------- |
| 업데이트가 실패하면 되돌리기 | 스냅샷                  | 중간 상태를 보존                 |
| 매번 같은 환경에서 시험      | 일회용 실행             | 변경분이 쌓이지 않음             |
| 에이전트에게 맡기는 작업     | 일회용 실행과 공유 폴더 | 결과만 밖에 남김                 |
| 오래 보관하기                | 가상 머신 복사본        | 스냅샷은 앞의 파일이 있어야 동작 |

## 비평

### 버전마다 다른 기능의 조건

“스냅샷 지원”이라는 말 뒤에는 조건이 많다.
Apple 가상 머신의 스냅샷, 일회용 실행, USB 연결은 모두 macOS 27이 있어야 한다.
이전 macOS를 쓰는 사람에게는 QEMU 방식만 해당하므로,
도입 전에 가상 머신의 종류와 macOS 버전을 함께 확인해야 한다.

### 실험 단계인 3D 가속

DirectX 지원은 눈에 띄는 변화지만 출시 글도 게임 호환성이 제한된다고 적는다.
UTM은 게임별 결과를 모으는 데이터베이스를 따로 운영한다.
게임이 목적이라면 해당 게임의 기록을 먼저 찾아보는 편이 설치보다 빠르다.

### 업무용으로 볼 때의 지원

stuaxo는 몇 해 전 문제가 생겨 Discord에 물었더니,
실제 업무에 쓴다는 사실에 놀라는 반응이 돌아왔다고 했다.[^stuaxo]
오래된 경험 하나라 지금도 그렇다고 볼 수는 없다.
다만 팀에서 쓸 도구라면 명령줄 중심의 Lima나 Tart, 폐쇄형이지만 MCP 서버를 갖춘
VMPal처럼 댓글에 나온 다른 선택지와도 견주어 볼 만하다.[^thm][^fragmede][^eknkc]

---

[^utm509]: GitHub, [Release v5.0.9-2](https://github.com/utmapp/UTM/releases/tag/v5.0.9-2), 2026-11-18

[^radicality]: <https://news.ycombinator.com/item?id=51019346>

[^saagarjha]: <https://news.ycombinator.com/item?id=51020518>

[^dpedu]: <https://news.ycombinator.com/item?id=51025759>

[^eliovermeer]: <https://news.ycombinator.com/item?id=51019915>

[^stuaxo]: <https://news.ycombinator.com/item?id=51020078>

[^thm]: <https://news.ycombinator.com/item?id=51024724>

[^fragmede]: <https://news.ycombinator.com/item?id=51020251>

[^eknkc]: <https://news.ycombinator.com/item?id=51022120>
