# nvdriver: NVIDIA용 Rust 커널 드라이버

<https://github.com/QuixiAI/nvdriver>

HN 토론: <https://news.ycombinator.com/item?id=50698903> (815점, 410개 댓글)

GN 토론: <https://news.hada.io/topic?id=38134>

## 소개

nvdriver는 NVIDIA GPU용 리눅스 커널 드라이버를 `#![no_std]` Rust로 새로 만든
프로젝트이며, 커널 모듈 이름은 `nvidia_rs.ko`다.
저장소 README는 이를 NVIDIA의 독점 커널 드라이버를 그대로 바꿔 끼울 수 있는
clean-room 오픈소스 구현이라고 소개한다.
수정하지 않은 NVIDIA 사용자 공간(CUDA, PyTorch, cuDNN, NCCL, llama.cpp,
`nvidia-smi`, NVENC/NVDEC)과 기존 보조 모듈(`nvidia-uvm.ko`,
`nvidia-modeset.ko`, `nvidia-drm.ko`)이 그대로 동작하고, NVIDIA가 독점
드라이버에 넣은 소프트웨어 제한을 재현하지 않는다고 한다.
저장소에는 홈페이지가 등록되어 있지 않고 설명도 비어 있다.
2026년 12월 1일 기준 별 1,909개, 포크 173개, 열린 이슈 19개이며 2026년 11월
27일에 만들어져 12월 1일에도 갱신되었다.
라이선스는 MIT로 표시되고, 저장소의 NOTICE는 커널 C shim이 GPL을
선언한다고 적는다.[^notice]

README가 내세우는 목표 버전은 NVIDIA 580.178.04 드라이버와의 동작
일치(parity)다.
Turing 이후 GPU에는 GSP-RM 경로가 있고, 기본 GSP ABI는 620.70.06이며 580 호환
모드도 있다고 한다.
Maxwell, Pascal, Volta처럼 GSP가 없는 세대도 Rust로 직접 지원하고
Rubin(`GR100`)까지 포함한다고 쓴다.
같은 README는 Tesla V100의 HBM2 메모리 클럭을 기본 877.5MHz에서 V100S 사양인
1,107MHz로 올리고, `nvidia-smi`에 보이는 텔레메트리를 리눅스 `hwmon`으로도
내보낸다고 말한다.

## 구성

### 모듈과 코드 배치

저장소는 독립 모듈 네 개를 만든다.
`nvidia_rs.ko`(UVM 통합), `nvidia_rs_modeset.ko`, `nvidia_rs_drm.ko`,
`nvidia_rs_peermem.ko`이고, 기존 NVIDIA 보조 모듈과 연결하는 `uvm_bridge`(76개
심볼의 `CONFIG_MODVERSIONS` 브리지)와 `modeset_bridge`가 따로 있다.
핵심 로직은 `src/nvidia/` 아래의 `#![no_std]` Rust 크레이트이고, 리눅스 PCI와
문자 장치, DMA, `hwmon`, dma-buf를 맡는 얇은 C shim이 `kernel-open/`에
있다.
ABI 정의, 커널 FFI와 GV100과 GSP 부팅 코드는 `abi/`와 `src/nvidia/kernel/`에
나뉘어 있다.

커널 위생 기준은 README가 숫자로 적는다.
GOT 재배치 0개, SIMD와 x87 0개, `memcpy`와 `memset`과 `memmove` 0개, unwind 섹션
0개, 모든 스택 프레임 1,024바이트 이하이며, 이를 확인하는 감사가 10/10
통과한다고 한다.

### 지원 범위

| 세대                                     | 대표 GPU                              | README가 적는 상태                                            |
| ---------------------------------------- | ------------------------------------- | ------------------------------------------------------------- |
| Volta (`GV100`)                          | Tesla V100, Quadro GV100, Titan V     | 8장의 V100-SXM2-32GB에서 실제 하드웨어 검증(차이 0)           |
| Maxwell, Pascal                          | GTX 750부터 1080 Ti, Tesla P40, P100  | Rust HAL 구현, Unicorn 오라클로 오프라인 검증, 실물 시험 대기 |
| Turing부터 Hopper, Ada, Blackwell, Rubin | RTX 20/30/40/50, T4, A100, H100, B200 | GSP-RM과 MMU HAL 연결, 오프라인 검증, 실물 시험 대기          |

README는 한계 항목에서 Volta 외 세대와 디스플레이를 연결한 GPU는 실물에서
검증하지 않았다고 직접 적는다.
또 GV100을 1,290MHz 이상으로 올리려면 전압 제어에 필요한 PMU 부팅이 더 필요해,
그때까지 GPC 클럭을 1,290MHz로 제한한다고 한다.
Tegra 통합 SoC(Jetson Orin, Thor)는 지원하지 않는다.

### 푼다고 하는 제한

README와 저장소의 글(`docs/blog-nvidia-artificial-restrictions.md`)은 NVIDIA
드라이버가 같은 실리콘이 지원하는 기능을 제품 등급에 따라 막고 있다고
주장한다.[^blog]
그 목록은 RTX 3090, 4090, 5090 사이의 PCIe P2P 차단, 소비자 카드의 작은 BAR1 창,
가상 머신과 클라우드 사업자 식별 및 20분과 24시간 타이머, 인코딩 세션 제한이다.
nvdriver는 이를 모두 풀고 `dyn_bar1_p2p=1`, `enable_resizable_bar=1`,
`unpriv_profiling=1` 같은 모듈 인자를 기본값으로 켠다고 한다.
`unlock_ada_tensor`와 `disable_ecc`는 기본이 꺼져 있고, CMP 마이닝 카드의 연산
잠금 해제와 SR-IOV와 vGPU 사용도 목록에 들어 있다.

## 검증 현황

### README가 내놓는 비교 수치

README의 표는 같은 VFIO 가상 머신에서 Tesla V100-SXM2-32GB로 NVIDIA 580.178.04와
nvdriver를 비교한다.

| 벤치마크                      | NVIDIA 580.178.04 | nvdriver (기본)   | 차이       |
| ----------------------------- | ----------------- | ----------------- | ---------- |
| PyTorch STREAM Triad (768MiB) | 821.85GB/s        | 1,041.72GB/s      | +26.8%     |
| FP16 텐서 코어 GEMM (8192³)   | 97.69TFLOPS       | 107.17TFLOPS      | +9.7%      |
| FP32 GEMM (8192³)             | 14.18TFLOPS       | 14.37TFLOPS       | +1.3%      |
| llama.cpp 프롬프트 평가 pp512 | 31,067tok/s       | 34,884tok/s       | +12.3%     |
| CUDA Graph 50개 연산 재생     | 76.17µs           | 80.20µs           | 95.0% 일치 |
| PCIe 고정 메모리 H2D / D2H    | 12.39 / 13.16GB/s | 12.40 / 13.16GB/s | 100% 일치  |

8장짜리 베어메탈(bare metal) 서버(`geodd03`, VRAM 256GiB)에서는
HBM2 STREAM Triad 합계 8.33TB/s, 8-GPU NCCL AllReduce(FP16 256MiB) 버스
대역폭 59.71GB/s, PyTorch DDP 트랜스포머 497,072tok/s를 적는다.
CUDA 동작 일치 시험 모음(v19)은 77/77 항목을 통과했다고 한다.

### 저장소의 다른 파일이 말하는 상태

저장소 루트의 `README.txt`는 이와 다른 상태를 적는다.
이 파일은 이것이 아직 동작하는 GPU나 CUDA 드라이버가 아니며 현재 GPU 실행을
지원하는 카드가 없다고 쓴다.[^readme-txt]
`HANDOFF.md`는 에이전트가 작업을 넘겨받기 위한 문서이고, 2026년 11월 28일의
상태로 620.70.06 GSP-RM 경로 갱신, 오라클 19/19 통과, `validate_all.sh`
30/30(863개 테스트) 통과를 기록한다.[^handoff]
`AGENTS.md`는 모든 에이전트와 하위 에이전트에 적용되는 규칙을 담는다.[^agents]

## 사용하기

설치는 저장소를 받아 `sh tools/validate_all.sh`로 30단계의 단위, 오라클, QEMU
게스트, 커널 위생 검사를 돌리고 `make modules`로 모듈을 만드는 순서다.
Secure Boot 환경에서는 `install.sh`가 MOK 서명을 지원하고, DKMS 설정도 있다.
`/etc/modprobe.d/nvidia_rs.conf`에 `options nvidia_rs pci_target=*
runtime_engines=1`을 두면 실제 GPU에 붙는다.
`pci_target`이 비어 있으면 어떤 하드웨어도 잡지 않는다.

실물 GPU 시험은 격리된 VFIO 가상 머신에서 하라고 권한다.
`tools/vm/run_vfio_guest.py --bdf <bdf> --driver rust` 명령으로 V100 한 장에
CUDA 시험 모음을 돌릴 수 있고, 커널 버그가 나도 부트 몇 초짜리 가상 머신
재시작으로 끝난다고 한다.

## 분석

### 명세를 어떻게 얻었느냐가 프로젝트의 정체성이다

nvdriver의 주장은 두 겹이다.
하나는 NVIDIA 드라이버와 같은 동작을 하는 대체품이라는 것이고, 다른 하나는
NVIDIA가 넣은 제한을 뺀 것이라는 것이다.
두 번째 주장은 첫 번째가 성립해야 의미가 있다. 제한을 알려면 원래 드라이버가
정확히 무엇을 하는지 알아야 하기 때문이다.
그래서 이 프로젝트는 기능을 새로 디자인하기보다 580.178.04의 동작을 비트 단위로
맞추는 쪽으로 짜여 있고, `AGENTS.md`는 그 순서를 일곱 단계로 적는다.[^agents]
그 첫 단계는 원래 드라이버의 함수를 역어셈블해 구조체 배치와 비트마스크와 오류
순서를 얻는 것이다.

### 개발 방식이 에이전트에 맞춰져 있다

저장소 문서는 에이전트와 하위 에이전트에게 주는 규칙, 인수인계 문서, 단계별
기록으로 이루어져 있다.
검증 가능한 목표(원래 드라이버와의 일치)가 있고 시험을 반복해 돌릴 수 있는
환경(VFIO 가상 머신 여덟 개)이 있어, 에이전트가 시험 결과를 보고 고치는 반복이
가능하다.
HN의 ttul은 기존 커널 모듈의 동작과 인터페이스를 완전히 맞추는 것처럼 결과를
전부 측정할 수 있는 작업이 프런티어 LLM이 잘하는 유형이라고 썼다.[^ttul]
이 구조에서는 사람이 정할 일이 목표를 어디까지로 잡느냐와 어떤 증거를
신뢰하느냐로 좁혀진다.

### 소프트웨어 제한이라는 설명은 제품 구분과 같은 쪽을 본다

README의 제한 해제 목록은 P2P, BAR1, 인코딩 세션, 가상 머신 식별처럼 NVIDIA가
제품군을 나누는 지점에 모여 있다.
소비자 카드와 데이터센터 카드를 한 드라이버에서 같게 쓰고 싶은 사용자에게는 이
지점이 가장 아프다.
nvdriver는 이 지점을 풀어 주겠다고 하는 만큼, 성공 여부는 기능이 켜지는지보다
켜진 뒤에도 안정적인지에 달려 있다.

## 비평

### clean-room이라는 이름과 개발 방법이 맞지 않는다

clean-room 구현은 보통 원래 코드를 본 쪽과 구현하는 쪽을 나눠, 구현하는 쪽이
원래 코드를 보지 않았음을 보이는 방식을 가리킨다.
저장소는 580.178.04의 독점 커널 바이너리 `nv-kernel.o_binary`를 역공학(reverse
engineering)했다고 쓰고, 그 함수를 역어셈블해 구현하는 것을 개발 규칙으로 정해
두었다.[^blog][^agents]
NOTICE도 이 프로젝트에 NVIDIA 580.178.04 패키지에서 얻은 데이터와 같은 버전의
오픈 커널 소스 태그에서 가져온 인터페이스 정의가 들어 있다고 적는다.[^notice]
이 방식이 불법이거나 무가치하다는 뜻은 아니지만 clean-room이라는 말이 일반적으로
가리키는 절차와 다르다.
HN에서 저자 faldore가 질문을 받겠다고 나서자 g-b-r이 NVIDIA 드라이버를
역공학해서 만들었는데 어떻게 clean-room이라고 부르느냐고 물었다.[^g-b-r]

### LLM이 만든 코드와 clean-room의 관계도 설명되지 않는다

HN의 mattr03은 LLM을 쓰면서 clean-room 재구현이라고 주장할 수 있느냐고
물었다.[^mattr03]
papua_is_being_는 작성자가 원본을 본 적이 없다고 가정한다면 문제가 되는 것은
모델이 유출된 코드를 학습했는지 여부이고, 법정에서 침해를 입증하기 어렵다고
답했다.[^papua]
mungoman2는 기술적으로는 회색 지대이지만 정치적으로는 LLM을 거친 세탁이
받아들여지는 분위기라고 썼다.[^mungoman2]
cowlevel은 nouveau가 엄격한 clean-room이어서 독점 드라이버를 본 사람은 기여할 수
없다는 점이 이 프로젝트와 다르다고 지적했다.[^cowlevel]
저장소는 에이전트가 역어셈블한 원본 동작을 구현했다고 하므로, 에이전트의 입력에
무엇이 들어갔는지가 이 논의의 핵심이다.

### 실물에서 확인한 것은 Volta뿐이다

README는 지원 표의 세 행 가운데 한 행만 실제 하드웨어에서 확인했다고 적는다.
Maxwell과 Pascal과 Turing 이후 세대는 오프라인 검증이며 실물 시험을 기다린다.
그러나 소개 문장은 Maxwell부터 Rubin까지 하나의 드라이버로 지원한다고 쓴다.
HN의 SupLockDef는 드라이버 버그가 대체하기 어려운 카드를 망가뜨릴 수 있는지
물었고, yonatan8070는 실물에서 시험되지 않았다고 표시된 Tesla P40을 가지고
있다고 답했다.[^SupLockDef][^yonatan8070]
검증 범위와 소개 범위의 간격이 큰 만큼, 지원 세대를 소개 문장이 아니라 표의
상태로 읽어야 한다.

### 성능 이득은 대부분 클럭 해제에서 나온다

STREAM Triad의 +26.8%는 HBM2 클럭을 877.5MHz에서 1,107MHz로 올린 데서 온다고
README가 설명하며, 이는 드라이버가 더 효율적이라는 뜻이 아니라 V100S 사양의
클럭을 켠 것이다.
FP16 GEMM의 107.17TFLOPS는 표에서 기본 설정이라고 표시되는데, 같은 README의 8장
시험은 기본 1,290MHz에서 GPU당 97.00~97.03TFLOPS, 1,425MHz에서 106.8TFLOPS라고
적는다.
표의 수치가 어느 클럭에서 얻은 것인지 맞춰 보려면 읽는 사람이 다른 줄을 대조해야
한다.

### 저장소의 문서가 서로 다른 상태를 말한다

`README.md`는 8장의 V100에서 실제 검증했다고 하고 `README.txt`는 어떤 카드도 GPU
실행을 지원하지 않는다고 한다.
어느 쪽이 현재 상태인지는 문서에 표시되어 있지 않다.
README는 수치가 많지만 각 시험이 무엇을 재는지 설명하는 문장은 짧아서, 숫자의
양이 검증의 폭을 말해 주지는 않는다.
HN의 verti도 README가 핵심 정보를 가려내기 어려운 긴 글이라고 지적했고, 저자는
보수 없는 오픈소스에 그래픽 디자이너를 고용할 수는 없다고
답했다.[^verti][^faldore]

## 인사이트

### 역공학 대상이 문서가 아니라 바이너리일 때 검증이 곧 명세가 된다

원래 드라이버의 동작을 그대로 따라 하는 프로젝트에서는 명세서가 따로 없고, 원래
드라이버가 곧 명세다.
그래서 시험은 기능 시험이라기보다 원래 드라이버와의 대조(차분 시험)이고,
일치하는 항목이 늘수록 구현이 끝났다는 증거가 된다.
이는 호환 계층(Wine이나 ReactOS 같은 사례)과 같은 구조이며, 이런 프로젝트는
원본이 바뀌면 바로 뒤처진다.
README가 기본 GSP ABI를 580에서 620.70.06으로 올린 것은 이 추격이 이미 진행
중임을 보여 준다.
이는 글에 없는 해석이다.

### 제한 해제가 가장 빨리 가치를 얻는 곳은 오래된 데이터센터 카드다

HN의 mootothemax는 GV100 32GB 8장짜리 서버를 갖고 있고 이 카드의 한계가 매우
불편했다고 썼다.[^mootothemax]
V100은 새 제품이 아니라서 NVIDIA가 지원을 줄여 가는 세대이고, 그 카드가 쌓인
사용자에게는 드라이버가 닫혀 있다는 점이 가장 큰 제약이다.
소비자 카드의 P2P 해제는 주목받지만 실제 검증은 V100에서만 이루어졌으므로, 이
프로젝트가 가장 먼저 쓸모를 입증하는 곳은 지원이 끊기는 세대의 서버라고 볼 수
있다.

### 법적 위험은 코드가 아니라 쓰는 쪽에 쌓인다

사용자 공간 라이브러리를 그대로 쓰면서 커널 드라이버만 바꾸는 구조는 설치가
쉽지만, 독점 라이선스의 사용자 공간과 역공학한 드라이버가 맞물린다는 점에서
조직이 도입하기 어렵다.
HN에서는 법적 해석이 갈렸고, coldblues는 지식재산권 자체를 없애야 한다는
입장에서 이 논의를 바라본다고 썼다.[^coldblues]
회사가 이 드라이버를 쓰려면 지원 계약과 보험과 라이선스 검토를 통과해야 한다.
the8472는 자신의 IT 책임자에게서 소비자 GPU가 데이터센터 사용 등급이 아니어서
보험이 화재 위험을 보장하지 않는다는 말을 들었다고 전했다.[^the8472]
이 대목은 글에 없는 해석이다.
기술적으로 풀린 제한이 조직의 위험 관리에서는 새 제한으로 바뀔 수 있다.

---

[^notice]: GitHub, [NOTICE.txt](https://github.com/QuixiAI/nvdriver/blob/master/NOTICE.txt), 2026-12-01

[^blog]: GitHub, [You Paid for the Silicon. NVIDIA's Driver Locked It Away.](https://github.com/QuixiAI/nvdriver/blob/master/docs/blog-nvidia-artificial-restrictions.md), 2026-12-01

[^readme-txt]: GitHub, [README.txt](https://github.com/QuixiAI/nvdriver/blob/master/README.txt), 2026-12-01

[^handoff]: GitHub, [Rust NVIDIA driver reconstruction: handoff](https://github.com/QuixiAI/nvdriver/blob/master/HANDOFF.md), 2026-12-01

[^agents]: GitHub, [nvidia-driver-rs: agent rules](https://github.com/QuixiAI/nvdriver/blob/master/AGENTS.md), 2026-12-01

[^ttul]: <https://news.ycombinator.com/item?id=50699820>

[^g-b-r]: <https://news.ycombinator.com/item?id=50699841>

[^mattr03]: <https://news.ycombinator.com/item?id=50699205>

[^papua]: <https://news.ycombinator.com/item?id=50699268>

[^mungoman2]: <https://news.ycombinator.com/item?id=50699243>

[^cowlevel]: <https://news.ycombinator.com/item?id=50704151>

[^SupLockDef]: <https://news.ycombinator.com/item?id=50702802>

[^yonatan8070]: <https://news.ycombinator.com/item?id=50703294>

[^verti]: <https://news.ycombinator.com/item?id=50699524>

[^faldore]: <https://news.ycombinator.com/item?id=50699785>

[^mootothemax]: <https://news.ycombinator.com/item?id=50699354>

[^coldblues]: <https://news.ycombinator.com/item?id=50700093>

[^the8472]: <https://news.ycombinator.com/item?id=50699772>
