# unkernel

<https://unkernel.dev/>

<https://github.com/pithings/unkernel>

HN 토론: <https://news.ycombinator.com/item?id=50674218> (605점, 167개 댓글)

GN 토론: <https://news.hada.io/topic?id=37993>

## 소개

unkernel은 Linux 커널을 WebAssembly 모듈 하나로 컴파일해 브라우저 탭이나
Node에서 실행하는 프로젝트다.
Pooya Parsa(pi0)가 만들었고 Vercel 오픈소스 프로그램의 후원을 받는다.
사이트(unkernel.dev)는 브라우저 데모로, 약 10MB를 내려받으면 셸이 있는
데스크톱이 열린다.
문서는 docs.unkernel.dev에 있고, 저장소는 2026년 11월 12일에 만들어졌으며
GitHub 표기상 라이선스는 GPL-2.0이다.

커널은 Linux 7.x를 실제 MMU(페이지 테이블)를 갖춘 단일 wasm 모듈로 빌드한
것이다.
시스템 호출, 스케줄러, 메모리 관리, ext4, TCP/IP는 에뮬레이션이 아니라 컴파일된
코드이고, 에뮬레이션되는 것은 사용자 프로그램뿐이다.
사용자 프로그램은 수정하지 않은 aarch64(arm64) Linux 바이너리여서 Alpine과
Debian 패키지가 그대로 돈다.
사이트는 설치할 것도 서버도 없이 전부 기기 안에서 돌아가며 모든 계층이
오픈소스라고 소개한다.

세 가지 방식으로 써 볼 수 있다.

| 방식       | 내용                                                                  |
| ---------- | --------------------------------------------------------------------- |
| 브라우저   | unkernel.dev을 열면 셸이 있는 데스크톱                                |
| 터미널     | `npx unkernel`로 Alpine 부팅(호스트 소켓으로 네트워크), Ctrl-]로 종료 |
| JavaScript | `npm install unkernel`, 의존성 없는 TypeScript SDK                    |

## 구조와 성능

### 동작 방식

사용자 프로그램은 Zig로 만든 aarch64 CPU 에뮬레이터 kwemu에서 돈다.
kwemu는 커널에 링크되어 커널 자신의 페이지 테이블을 걷기 때문에 메모리 관리는
실제 Linux 코드가 처리한다.
프로그램이 시스템 호출을 하면 kwemu가 커널로 돌아가고, 커널이 이를 네이티브
wasm으로 처리한다.
에뮬레이션된 트랩도, 에뮬레이션된 커널 모드도 없다.
작업 전환은 JSPI(`WebAssembly.Suspending`)를 써서 커널이 실제 스택을 중단하고
재개한다.

### 사이트가 밝히는 수치

| 항목               | 수치                                         |
| ------------------ | -------------------------------------------- |
| `/init` 도달       | 커널 시작 후 약 70ms                         |
| Alpine 프롬프트    | `node` 실행 후 0.3초                         |
| `getppid`          | 약 170ns(네이티브 110ns, qemu-system 1.7µs)  |
| fork + exit + wait | 약 60µs(네이티브 약 70µs, qemu-system 1.2ms) |

시스템 호출과 fork 수치는 2026년 11월 14일, JIT 수치는 11월 18일에 잰 것이다.
핫한 aarch64 코드(OpenSSL이 쓰는 AES, PMULL, SHA 명령 포함)는 실행 중에 wasm으로
컴파일된다.
사이트는 CPU를 많이 쓰는 프로그램은 네이티브보다 한참 느리다고 직접 적는다.

### 지원하는 것

- 파일 시스템: ext4, overlayfs, tmpfs, loop, FUSE, 9p. 루트는 읽기 전용 배포판
  이미지 위에 변경 사항을 지속 디스크에 쌓는 오버레이다.
- 네트워크: Linux 자신의 TCP/IP, DHCP, DNS. 호스트 소켓이나 Wisp 프록시로 외부에
  나간다.
- cgroup, 네임스페이스, userfaultfd, fanotify, TUN: systemd가 Ubuntu 26.10을
  `multi-user.target`까지 부팅할 만큼.
- 장치: 프레임버퍼, evdev, ALSA, vsock, 공유 메모리, 페이지의 WebGL2와 WebGPU
  위의   게스트 GL과 Vulkan.
- SDK에는 직렬 포트, Bluetooth, USB(WebUSB)용 문서도 있다.

요구 사항은 JSPI로, Node 24 이상, Chrome·Edge 137 이상, Firefox 153 이상, Safari
27 이상(iOS와 iPadOS는 27 이상)이다.

### 벤치마크 세부

저장소 README는 Node에서 잰 연산별 시간을 네 환경으로 비교한다.
단위는 ns이며 fork만 µs다.

| 연산                 | 네이티브 | qemu-user | qemu-system | unkernel |
| -------------------- | -------- | --------- | ----------- | -------- |
| `getppid`            | 110      | 320       | 1,662       | 172      |
| `/dev/zero` 64B 읽기 | 161      | 481       | 2,247       | 172      |
| 파이프 쓰기+읽기     | 417      | 1,032     | 7,256       | 482      |
| fork + exit + wait   | 73µs     | 537µs     | 1,178µs     | 57µs     |

이 측정(2026년 11월 14일)에서 fork는 네이티브보다 빠르고 순수 계산은 느리다.
kwemu의 디코딩된 op 인터프리터는 Node에서 정수 코드를 초당 약 2억 5천만에서 3억
개의 게스트 명령으로 돌리고(11월 17일), JIT는 실제 Alpine 작업을 그보다
1.6배에서 2.3배 빠르게 한다(11월 18일).
셸 반복문은 2.5초 대 4.0초, `seq 100000 | sort -r`은 3.1초 대 7.1초, `seq 250000
| gzip | gunzip`은 3.5초 대 6.5초다.
README는 이것도 네이티브보다 한참 느리다고 적고, `apk search`는 약 0.8초, `apk
add python3`는 약 3.4초 걸린다고 한다.
JIT를 켜면 OpenSSL의 게스트 안 AES-128-GCM은 약 100MB/s, SHA-256은 약 160MB/s다.

### 알려진 한계

README는 아직 없는 것을 따로 적는다.

- SDK와 CLI는 기본으로 CPU 하나를 부팅하고, 페이지는 가능하면 여러 개를
켠다(`?cpus=`). 여러 CPU(SMP)의 스냅숏은 같은 수의 CPU에서만 복원된다.
- IPv6가 없고, 게이트웨이를 넘는 ICMP가 없으며, 페이지에서는 DHCP와 DNS 외의
UDP가 없고, 들어오는 네트워크 연결이 없다. `vm.connect()`, `vm.fetch()`,
`--forward`는 vsock으로 게스트 서버에 닿으며, tailnet 피어와는 `tailscale`
설정이 있을 때 통신된다.
- `wispBackend()`에서는 게스트의 half-close(`shutdown(SHUT_WR)`)가 서버에
전달되지 않아, 서버가 파일 끝을 본 뒤에 답하는 클라이언트(`echo hi | nc HOST
PORT`)는 멈춘다. 이름은 198.18.0.0/15의 자리 표시 주소로 풀린다.
- 하드웨어 중단점과 감시점이 없어 `gdb`의 감시점은 소프트웨어로 한 명령씩
실행된다.
- 몇 번 안 도는 코드(`npm` 시작 같은 큰 프로그램의 초기화)는 인터프리터에 남고,
FP와 AdvSIMD 부동소수점은 컴파일된 코드 안에서도 인터프리터를 거친다. 호스트
엔진에 wasm SIMD가 없으면 OpenSSL의 AES와 SHA 경로도 인터프리터에서 돈다.
- 커널 안의 wasm 트랩은 세션을 끝낸다.

## 사용 사례

README는 이 프로젝트로 할 수 있는 일을 목록으로 든다.

| 용도                   | 내용                                                                                                        |
| ---------------------- | ----------------------------------------------------------------------------------------------------------- |
| 어디서나 Linux 셸      | Chrome, Edge, Firefox, Safari(폰 포함)에서 Alpine 3.24가 돌고, `apk add`로 정규 미러에서 설치한다           |
| 런타임과 도구          | Node와 npm, Python, OpenSSL, curl, `wget`. Debian 13도 같은 방식으로 부팅(`--distro debian`), apt를 쓴다    |
| 다른 아키텍처 바이너리 | x86-64와 i386은 Debian에서 box64, Alpine에서 qemu-user로 돈다                                               |
| GPU 데스크톱 앱        | Debian(브라우저)에서 Firefox, Chromium, Zed, Xfce 같은 Wayland와 X11 앱이 창으로 뜬다                       |
| 실제 하드웨어          | 직렬 포트(esptool, arduino-cli, Thonny), BLE(BlueZ), USB(`adb`, `fastboot`, `dfu-util`)를 Chromium 계열에서 |
| 그래픽과 소리 프로그램 | `/dev/fb0`, evdev, ALSA 대상으로 작성. 작은 게임 `glimmer`가 예제                                           |
| 앱에 Linux 내장        | 의존성 없는 TypeScript SDK `unkernel`. SDK는 MIT 라이선스이고 닫힌 엔진이나 라이선스 키가 없다              |
| 게스트와 통신          | 터미널 세션, 호스트 디렉터리와 메모리 파일 시스템 마운트, vsock, 공유 메모리, 게스트가 부르는 호스트 명령   |
| 스크립트와 테스트      | CLI가 예약된 입력을 치고 타임아웃에서 멈추고 종료 코드로 결과를 알린다                                      |

데스크톱 앱 항목에서 게스트의 Mesa는 페이지의 WebGL2에, Vulkan은 WebGPU에
그리고, 3D 게임과 llama.cpp, Ollama까지 돌릴 수 있다고 적는다.
영상은 VA-API로 브라우저의 디코더가 맡는다.

## 터미널과 SDK 사용

### CLI

`npx unkernel`은 Alpine을 호스트 소켓 네트워크로 부팅하고 Ctrl-]로 끝낸다.
패키지에는 커널과 작은 기본 시스템이 들어 있고, 첫 실행에 Alpine 이미지(약
4MB)를 해당 버전의 GitHub 릴리스에서 내려받아 `~/.cache/unkernel`에 둔다.

| 옵션                                      | 하는 일                                             |
| ----------------------------------------- | --------------------------------------------------- |
| `--distro debian`                         | Debian 13(약 57MB, 한 번 내려받음)                  |
| `--distro none`                           | 배포판 없이 기본 셸(busybox)                        |
| `--data my-data.img`                      | `/data` 디스크에 변경 사항 유지, 처음 쓸 때 생성    |
| `--display --sound`                       | 프레임버퍼와 사운드 카드                            |
| `--mem 1024 --no-net`                     | 메모리를 늘리고 네트워크 끔                         |
| `--mount .:/work`                         | 이 디렉터리를 게스트의 `/work`에(`:ro`는 읽기 전용) |
| `--forward 8000:80`                       | 호스트 127.0.0.1:8000을 게스트의 80으로             |
| `--timeout 60 --input '{8}uname -a\n...'` | 기다리고 입력하는 식의 스크립트 실행                |

`--data`가 없으면 루트 파일 시스템의 변경은 메모리에만 있다가 종료 시 사라진다.
종료 코드는 0이 전원 끄기, 1이 정지나 부팅 실패, 2가 재시작, 124가 타임아웃,
253이 커널 패닉, 254가 wasm 트랩, 255가 치명적 오류다.

### JavaScript SDK

`npm install unkernel` 뒤에 `createKernel()`로 커널을 만들고 `vm.write()`로
입력하며 `vm.exited`로 종료를 기다린다.
`distro` 없이 부르면 다운로드가 필요 없는 기본 셸이 부팅된다.
Node에서는 `fetchDistro("alpine")`이 릴리스의 `distros.json`으로 크기와
SHA-256을 검사해 이미지를 한 번 내려받고, 브라우저에서는 이미지를 직접
호스팅하면 범위 요청으로 느리게 읽는다.

SDK가 다루는 것은 다음과 같다.

| 기능                      | 내용                                                                                                             |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| 디스크                    | 로컬 ext4 이미지, http(s) 이미지, 브라우저의 IndexedDB나 OPFS(OPFS가 몇 배 빠름)에 두는 지속 디스크              |
| 호스트 명령               | 게스트에 `/run/kw/bin/NAME`으로 나타나는 호스트 JavaScript 함수. 진짜 프로세스로 인자, 환경, stdio를 받는다      |
| 스냅숏                    | 실행 중인 머신을 저장하고 복원. 2GiB 게스트의 유휴 셸이 46MiB로 저장됨(2026년 11월 30일). 디스크는 복사하지 않음 |
| 워커                      | 커널을 워커 스레드나 Web Worker에서 실행(실험적). SMP는 `cpus: 4`로 CPU마다 스레드를 줌                          |
| 네트워크, tailnet         | 호스트 소켓, Wisp 프록시, Node나 페이지에서 tailnet 합류                                                         |
| 직렬 포트, Bluetooth, USB | Web Serial, Web Bluetooth, WebUSB 연결                                                                           |
| 화면, 입력, 소리          | `/dev/fb0`, evdev, ALSA, V4L2 카메라, 게스트 GL과 Vulkan, VA-API 영상                                            |

서버에서 `worker: true`는 속도 손실 없이 이벤트 루프를 비워 주고, `cpus: 4`는
병렬 작업에서 약 3배를 얻는다.
CPU를 8개나 16개로 늘려도 얻는 것이 적고, CPU 하나마다 부팅이 늘며 게스트 메모리
9MiB를 쓴다고 한다.

### 빌드

소스에서 빌드하려면 Linux(x86-64 또는 arm64), Zig 0.16, Node 24, wasm 대상이
있는 clang 21 이상이 필요하다.
첫 빌드는 약 12분이 걸리며 대부분이 패치된 `wasm-ld`에 쓰이고 디스크 5GiB를
쓴다.
`./setup.sh`가 확인과 빌드를 하고, `node js/cli.ts`로 자기 빌드를 부팅하며,
`pnpm dev`로 웹 페이지를 띄운다.

README의 감사 목록에는 아이디어를 준 Kernarium, `arch/wasm` 포트의 바탕인 Joel
Severin의 linux-wasm, 빠른 사용자 모드 에뮬레이터와 wasm JIT를 보여 준 iSH와
v86, 게스트 GL의 virglrenderer와 Mesa가 있다.

## 분석

### 접근 방식의 위치

사이트는 기존 접근을 네 가지로 나눠 비교한다.
전체 기계를 에뮬레이션하는 방식은 충실하지만 느리고,
시스템 호출을 재구현하는 방식은 빠르지만 런타임이 구현한 만큼만 Linux이며,
프로그램을 wasm으로 다시 컴파일하는 방식은 `fork`가 깨진다.
unkernel은 커널을 네이티브 wasm으로, 사용자 공간을 에뮬레이션으로 두어 앞의 둘의
장점을 합친 것이라고 설명한다.
HN의 SubiculumCode가 real이 무슨 뜻이냐고 묻자 mkl은 WSL1이 가짜 커널의 예이고
nine_k는 수정된 게스트 커널(WSL2)과 시스템 호출 에뮬레이션(Wine, Darling)이
따로 있다고 답했다.[^nine_k]
비교의 기준이 되는 것은 커널 코드가 실제 Linux인가이다.

### 동시성과 브라우저 안의 브라우저

dqh는 md5sum 네 개를 동시에 돌려도 프로세스 하나와 걸리는 시간이 같았고,
Chromium을 설치해 그 안에서 Unkernel을 다시 돌려 보려 했지만 작동하지 않았다고
썼다.[^dqh]
CPU를 여러 개 지정하면 SMP 커널이 부팅되고 각 CPU는 별도 Web Worker에서 돈다.
이 구조는 웹 페이지가 여러 코어를 쓸 수 있는 범위에서만 병렬성을 얻는다.

## 비평

### 새로움을 둘러싼 의문

pjmlp는 IE CLR 플러그인, PNaCl, CrossBridge로 20년 전에도 비슷한 일을 할 수
있었을 것이라고 썼다.[^pjmlp]
이에 twoodfin은 WASM 샌드박스를 신뢰하는 한 코드가 할 수 있는 일이 모두
명시적이고
암묵적(ambient)이지 않은 진짜 capability 보안 모델이 이전 기술과의 차이라고
답했다.[^twoodfin]
이 차이가 실제 보안 이득으로 이어지는지는 사이트가 보증하지 않는다.
사이트의 설명은 속도와 호환성에 있고 격리의 성질은 따로 주장하지 않는다.

### 용도에 대한 반응

teawhoyou의 질문(무엇을 푸는 프로젝트냐)에 WheelsAtLarge는 도전과 구경거리
자체가 목적일 수 있다고 답했고, aktenlage는 클릭 한 번으로 개발 환경 전체를 남의
기계에서 띄울 수 있어 중요하다고 보았다.[^aktenlage]
hbcdbff는 그 용도에는 아직 너무 느리다고 반박했다.[^hbcdbff]
사이트의 수치(시스템 호출과 fork는 거의 네이티브, CPU 집약은 한참 느림)가 이 두
반응을 모두 뒷받침한다.
쓸 만한지는 작업이 어느 쪽에 걸리는지에 달려 있다.

### 호환성의 경계

codethief는 GrapheneOS의 Vanadium에서 JSPI가 없어 VM을 실행할 수 없었다고
썼고,[^codethief]
other8026은 JavaScript JIT를 켜야 한다고 알렸다.[^other8026]
iOS는 모든 브라우저가 시스템 WebKit을 쓰므로 iOS 27 이상이어야 한다는 것을
a012가 사이트의 안내문과 함께 지적했다.[^a012]
mahboi는 Firefox에서 X11 디스플레이 오류가 났다고 했다.[^mahboi]
JSPI 의존은 요구 사항에 적혀 있지만 사용자가 부딪히는 조건은 브라우저 버전보다
넓다.

### 반복 게시를 둘러싼 논쟁

rvz는 이 글이 5일 전의 큰 기술 토론 중복이며 HN에서 같은 글을 반복 게시해 순위를
올리는 업보트 조직이 늘고 있다고 주장했다.[^rvz]
이 주장의 근거는 스레드에 제시되지 않았고 kristopolous는 그 설명에 처음 알았다고
답했다.
스레드의 점수(605점)와 댓글 수는 이 글의 관심도를 보여 주지만, 주목의 일부가
인위적인지는 댓글만으로 알 수 없다.

### 시스템 호출 수치는 Node에서 잰 값이다

README의 벤치마크 그림은 Node에서 잰 것이라고 밝히고, 시스템 호출과 fork 수치는
프로젝트가 처음 시작한 riscv64 사용자 공간으로 잰 값이라고 덧붙인다.
커널을 거치는 경로가 같다는 설명이지만, 지금 배포되는 aarch64 사용자 공간과
브라우저에서의 값은 따로 나오지 않는다.
사용자 프로그램의 CPU 성능이 네이티브보다 한참 뒤처진다는 한계도 같은 절에 적혀
있어서, 시스템 호출이 빠르다는 수치를 응용 프로그램 전체의 속도로 읽으면
과장된다.

## 인사이트

### 한 환경에서 여러 용도가 겹친다

댓글이 제안한 용도는 서로 다른 세 방향이었다.
교육에서는 mareimorsy가 서버 비용 없이 학생 모두에게 개인 Linux 환경을 줄 수
있다고 했고,[^mareimorsy]
hbogert는 VM이 2008년부터 학생 노트북에서 공짜였다고 반박했으며,[^hbogert]
nameless912는 방과 후 코딩 동아리에서 VirtualBox 같은 것을 학교 IT 부서가
승인하지 않아 code.org 같은 것만 쓸 수 있었다고 덧붙였다.[^nameless912]
같은 도구가 설치형 VM의 대체가 아니라 설치 승인이 필요 없는 경로로 가치를 갖는
경우다.
anilgulecha는 Windows 프로그램과 WebUSB를 붙여 장치 전용 소프트웨어를 돌리는
용도를 요청했고,[^anilgulecha]
stevenhuang은 하드웨어를 더 깊이 가상화하는 waarm64와의 대비를
제시했다.[^stevenhuang]

### 파생 프로젝트가 같이 나타난다

HN의 reneberlin은 같은 시기에 나온 프로젝트로 fzakaria의 tabc와 tabernetes,
gregbell의 unlab을 모아 소개했고,[^reneberlin]
red_hare는 Gary Bernhardt의 2014년 PyCon 발표 “The Birth and Death of
JavaScript”가 이 상황을 거의 예측했다고 썼다.[^red_hare]
이 발표를 그의 후속 블로그 글이 직접 다루었다고 lproven이 알렸다.[^lproven]
unkernel이 SDK로 배포되는 구조 덕분에 이를 쓰는 프로젝트(Tabernetes 등)가 빠르게
나왔다는 점이 이 글의 가장 구체적인 파급이다.

### 호스트 쪽 코드가 게스트의 명령이 된다

SDK의 호스트 명령은 JavaScript 함수를 게스트의 `PATH` 맨 앞에 진짜 프로세스로
올려, 게스트 프로그램이 호스트 코드를 일반 명령처럼 부르게 한다.
스냅숏은 실행 중인 머신을 저장해 다시 이어 가게 하고, 디스크는 복사하지 않는다.
두 기능을 합치면 호스트 앱이 게스트의 경계를 코드로 정하고 상태를 파일 하나로
옮길 수 있다.
이는 README에 없는 해석이며, 이 경계를 실제로 쓴 사례는 글에 나오지 않는다.

---

[^nine_k]: <https://news.ycombinator.com/item?id=50675969>

[^dqh]: <https://news.ycombinator.com/item?id=50674468>

[^pjmlp]: <https://news.ycombinator.com/item?id=50676528>

[^twoodfin]: <https://news.ycombinator.com/item?id=50679728>

[^aktenlage]: <https://news.ycombinator.com/item?id=50675698>

[^hbcdbff]: <https://news.ycombinator.com/item?id=50676148>

[^codethief]: <https://news.ycombinator.com/item?id=50676408>

[^a012]: <https://news.ycombinator.com/item?id=50675220>

[^rvz]: <https://news.ycombinator.com/item?id=50675681>

[^mareimorsy]: <https://news.ycombinator.com/item?id=50675497>

[^hbogert]: <https://news.ycombinator.com/item?id=50675639>

[^nameless912]: <https://news.ycombinator.com/item?id=50676070>

[^anilgulecha]: <https://news.ycombinator.com/item?id=50674955>

[^stevenhuang]: <https://news.ycombinator.com/item?id=50676470>

[^reneberlin]: <https://news.ycombinator.com/item?id=50674542>

[^red_hare]: <https://news.ycombinator.com/item?id=50675324>

[^other8026]: <https://news.ycombinator.com/item?id=50676768>

[^mahboi]: <https://news.ycombinator.com/item?id=50676038>

[^lproven]: <https://news.ycombinator.com/item?id=50681584>
