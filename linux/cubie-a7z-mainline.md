# Cubie A7Z v2 메인라인 Linux 부팅

원문: [Cubie A7Z v2 Boot-Up on Mainline Linux 7.1: Dual 4-Lane CSI, Board-ID Auto-Detection & One Unified A733 Image](http://allthingsembedded.blogspot.com/2026/12/cubie-a7z-v2-boot-up-on-mainline-linux.html)

HN 토론: <https://news.ycombinator.com/item?id=50787980> (25점, 4개 댓글)

## 요약

All things embedded 블로그가 2026년 12월 6일에 올린 글이다.
Radxa Cubie A7Z v2를 메인라인 Linux 7.1.0 SMP PREEMPT_RT로 부팅한 기록이다.
A7Z는 Allwinner A733(sun60i)을 쓰는 엣지 AI 싱글 보드 컴퓨터로,
Cortex-A76 두 개와 Cortex-A55 여섯 개, 3.0 TOPS NPU, 하드웨어 ISP,
Cedrus 비디오 코덱, 200MHz XuanTie E902 RISC-V 코어를 갖춘다.
v2에서 달라진 점은 4레인 MIPI CSI-2 카메라 커넥터가
하나 더 붙어 카메라가 둘이 되었다는 것이다.

글의 목표는 보드마다 SD 카드 이미지를 따로 만들지 않고
이미 쓰던 Cubie A7A(LPDDR5, 기가비트 이더넷, 2레인 OV5647 카메라
하나)용 Buildroot 트리에서 이미지 하나로 두 보드를 부팅시키는 것이다.
결과는 592MiB짜리 `sdcard.img` 하나가 A7A(LPDDR5)와
A7Z v2(LPDDR4/4X) 모두에서 카드의 파일을 건드리지 않고 부팅하며,
A7Z v2에서는 Sony IMX214 카메라 두 대의 4레인 연결도 가능해졌다.

## 부팅 단계와 장치 트리

글은 A7Z v2와 A7A의 회로도를 대조해 둘의 공통 SoC 블록(CPU 클러스터, CCU,
NPU, SRAM, 비디오 인코더, CSI 캡처, ISP, 열 센서, E902 원격 프로세서,
USB·MMC·I2C·UART)을 하나의 `sun60i-a733.dtsi`로 모았다.
남은 것은 보드별 파일 둘(`sun60i-a733-cubie-a7a.dts`,
`sun60i-a733-cubie-a7z.dts`)이고, 이 둘이 DRAM 종류와 PMIC,
USB 설정 같은 PCB 차이만 담는다.
SoC 블록이 모두 공통 파일에 있으므로 커널 `Image` 하나로 두 보드를 다룰 수 있고,
남은 일은 올바른 DRAM 학습과 맞는 장치 트리 전달이다.

부트 순서는 세 단계다.
먼저 boot0/SPL이 DDR 설정용 GPIO와 ADC(GPADC0)를 읽어 A7A는 LPDDR5(유형 9,
2400MHz), A7Z는 LPDDR4/4X(유형 8)로 학습시키고 BL31과 U-Boot가 든 FIT를 올린다.
다음으로 Radxa A733 U-Boot가 `board_late_init`에서 BOARD-ID용 ADC와
GPIO 값을 읽어 `${fdtfile}`을 A7A나 A7Z의 `.dtb`로 정한다.
마지막으로 `boot.scr`가 `/boot/config.txt`를 가져와
보드별 `.dtbo` 오버레이를 적용하고, 오류가 나면 깨끗한 DTB로 자동 되돌린다.
이 오버레이 엔진은 글쓴이가 앞서 Hackster.io에 쓴 장치 트리 글에서 출발해
Raspberry Pi 방식의 `config.txt`와 `boot.cmd`를 다중 보드용으로 확장한 것이다.

## 비평

### 메인라인이라는 표현의 범위

글의 제목은 메인라인 Linux 7.1을 내세운다.
HN에서 글쓴이 tcmichals는 모든 것이 오픈소스라고 하면서
리눅스 커널 드라이버(GPL-2.0)가 자신의 저장소에 있고
remoteproc와 msgbox는 아직 LKML 검토 중이라고 적었다.[^tcmichals]
이 말대로면 메인라인 커널 위에 아직 상류에 들어가지 않은 패치가 얹혀 있어서
제목의 메인라인은 상류 7.1 단독이 아니라 7.1에 패치를 더한 구성이다.
글의 부트 흐름에는 `radxa_a733_bootloader.bin` 파일이 첫 단계로
나오지만 그 안의 소스가 공개인지는 글이 밝히지 않는다.

### 성능 수치의 출처

가장 구체적인 성능 수치는 글이 아니라 tcmichals의 HN 댓글에 있다.
MobileNetV1 INT8에서 NPU가 197.3FPS(5.07ms)를 내고 A7A의 LPDDR5(203FPS)와 2.8%
안에 든다는 것, 카메라 둘이 1080p에서 각각 48.65FPS로 프레임 손실이 없다는 것,
UFS 3.x의 순차 읽기가 757MB/s로 microSD의 약 20배라는 것이다.[^tcmichals]
이 값은 글쓴이 본인의 측정이고 댓글은 측정 조건을 적지 않는다.
Neywiny는 HN에서 AI가 쓴 글처럼 읽히지만
접근 방식이 마음에 든다고 적었다.[^Neywiny]

## 인사이트

### 한 이미지로 여러 보드를 다루는 방식

보드마다 이미지를 따로 만드는 대신 부트 체인이 하드웨어 스트랩을 읽어 보드를
판별하고 오버레이로 차이를 얹는 구조는 이미지 관리 비용을 줄인다.
카드를 바꾸지 않고 두 보드가 같은 이미지로 돌아가므로 같은
카드로 LPDDR5와 LPDDR4/4X의 NPU와 메모리 성능을 비교하기 쉽다.
이 구조가 성립하는 전제는 SoC 블록을 공통 dtsi에 모으고
보드 차이를 작은 파일로 격리하는 장치 트리 정리다.

### 오버레이의 자동 되돌림

글이 강조하는 오버레이 자동 되돌림은 보드를 쓰는 사람이
설정을 잘못 적어도 부팅이 막히지 않게 하는 안전장치다.
Raspberry Pi에서 익숙한 `config.txt` 방식을
쓴 덕에 설정 방법을 새로 배울 필요가 없다.
다만 보드 판별이 GPADC 값의 범위에 의존하므로 PCB 개정이
바뀌어 저항 값이 달라지면 판별 규칙도 함께 손봐야 한다.

---

[^tcmichals]: <https://news.ycombinator.com/item?id=50787981>

[^Neywiny]: <https://news.ycombinator.com/item?id=50788843>
