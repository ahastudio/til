# Asahi Linux의 Linux 7.4 진행 상황

원문: [Progress Report: Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/)

HN 토론: <https://news.ycombinator.com/item?id=51072336> (493점, 195개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ms8hdi/asahi_linux_progress_report_linux_7_4> (84점, 1개 댓글)

GN 토론: <https://news.hada.io/topic?id=39795>

## 요약

James Calligeros가 2026년 12월 27일에 쓴 진행 보고이다.

| 분야     | 내용                                                      |
| -------- | --------------------------------------------------------- |
| 업스트림 | M5 초기 DeviceTree, M3의 CPU 동작 주파수 정보 제출        |
| 오디오   | 스피커 96kHz, 헤드셋 192kHz 재생과 TAS2770 클럭 에지 수정 |
| 영상     | 크기 조절과 색 변환을 맡는 MSR의 V4L2 드라이버            |
| 트랙패드 | 손바닥 오인식 개선, Taptic Engine 드라이버                |
| 가상화   | M3 계열의 KVM 우회 처리 추가                              |

M1 MacBook Air 등의 충돌은 송신과 수신이 같은 클럭 에지에서
일어난 것이 원인이었고, 낮은 표본화 속도에서는 우연히 동작하고 있었다.

## 배경

### 업스트림

M5 계열의 초기 DeviceTree는 Yureka가 제출했고,
프레임버퍼에 펭귄이 뜨는 데까지 부팅할 수 있다.
M3 계열의 CPU 동작 주파수 정보는 Michael Reeves가 냈으며,
에너지 인지 스케줄링과 주파수 제어에 필요하다.
AVD 드라이버, macaudio 드라이버,
M3의 USB 지원은 메일링 리스트에서 논의가 이어지고 있다.

### 표본화 속도와 클럭 에지

처음 M1·M2의 스피커를 켤 때는 macOS처럼 하드웨어 표본화 속도를 48kHz로 고정했다.
다른 속도의 음원은 다시 표본화해야 해서 지연이 늘었다.
96kHz와 192kHz를 연 뒤에는 대부분의 기기에서 CPU 사용이 줄고
음질과 지연이 좋아졌지만, M1 MacBook Air와 13인치 M1 MacBook Pro에서
`speakersafetyd`가 죽는다는 보고가 들어왔다.
스피커 보호에 쓰는 전압·전류 감지 데이터가 깨져서
돌아오는 것이 공통점이었고, 96kHz에서만 나타났다.

I2S에는 데이터 속도를 정하는 비트 클럭(BCLK)과
워드마다 뛰는 프레임 클럭(FCLK)이 있다.
BCLK의 극성이 뒤집힌 구성에서는 송신 에지도 함께 바꿔야 한다.
TAS2770 드라이버는 수신 에지만 맞추고
송신 에지를 기본값으로 두어 둘이 같은 에지에서 일어났다.
TAS2764 쪽은 앞서 같은 문제를 고쳤지만 TAS2770은 놓친 것이다.
수정은 Linux 7.4에 병합되었고 Asahi 커널에는 7.3.7부터 들어 있다.

### 영상 처리 블록 MSR

AVD는 압축된 영상을 풀어 프레임버퍼로 만드는 일만 한다.
720×576, 8비트 NV12, BT.601 영상을 풀면 같은 속성의 결과가 나온다.
이것을 1440p HDR 화면에 제대로 띄우려면 크기를 늘리고,
10비트 RGB로 바꾸고, BT.2020 색 영역과 PQ 전달 함수로 다시 매핑해야 한다.

DCP도 일부를 할 수 있지만, 커서나 재생기 조작 화면이 영상을
가리면 직접 출력(direct scanout)이 꺼지고 소프트웨어 합성으로 돌아간다.
GPU로 처리하면 AVD로 아낀 전력이 금방 사라진다.
MSR은 크기 조절, 회전, 색 영역과 전달 함수 변환을 맡는 고정 기능 블록이다.
R의 역공학을 바탕으로 Sofus가 V4L2 드라이버를 쓰고
VAAPI의 영상 처리 파이프라인에 연결했다.

### 트랙패드와 햅틱

Apple 트랙패드는 눌리는 부품 없이 접촉과 힘만 재고,
Taptic Engine의 진동으로 클릭감을 만든다.
진동 시점을 맞추면 표면의 원하는 지점에서
파면이 보강 간섭해 손가락 바로 아래에서 눌린 것처럼 느껴진다.
동작은 트랙패드 안 STM32 마이크로컨트롤러의 펌웨어가 주로 맡는다.

Asahi는 설정 프로토콜의 역공학을 미루고 펌웨어 기본값에 기댔는데,
손바닥 오인식이 심해 libinput을 속여 트랙패드가 작은
것처럼 만드는 임시 방편까지 돌았다.
Yicong Hui는 HID 보고에 이미 있는 접촉 종류(엄지, 손가락 끝,
손바닥)와 접촉 상태를 `hid-magicmouse` 드라이버에 연결해,
손바닥을 libinput에 알리고 의도한 클릭 상태가 아닌 클릭을 걸러 냈다.
이어 Taptic Engine용 HID 드라이버도 만들어, libinput이 지원을
갖추면 클릭 압력과 음색, 깊은 클릭의 동작을 설정할 수 있게 된다.

### 가상화

ARM의 규격은 가상화 지원의 대부분을
의무로 정해 하이퍼바이저가 한 구현만 보면 되게 한다.
Apple은 거의 모두 따르지만
인터럽트 컨트롤러와 성능 감시 장치(PMU)는 Arm의 것을 쓰지 않는다.
그러면서 SEIS와 PMUv3를 지원한다고 답해 게스트 VM이 죽는 일이 생긴다.
M1·M2에는 이미 있던 errata 우회를 M3까지 넓혔다.

### 올해의 성과와 다음 일정

보고서는 M3 지원, 하드웨어 영상 디코딩, 실험적인 DisplayPort·Thunderbolt,
MacBook Pro의 120Hz, 조도 센서, 스피커와 마이크 품질,
배터리 지속 시간 개선을 올해의 성과로 꼽는다.
곧 열리는 Chaos Communication Congress에서는 Lukas Radermacher가 SPTM을
우회해 M4 이후 하드웨어를 역공학한 방법을 발표하고, Asahi의 모임 자리도 연다.
비용은 OpenCollective와 GitHub Sponsors의 후원으로 충당한다.

## 분석

출시된 하드웨어의 빈틈을 하나씩 메우는 작업이다.
커널이 실리콘 결함을 다루는 errata 방식으로 Apple의
인터럽트 컨트롤러와 PMU 차이를 처리한 점이 눈에 띈다.

같은 하드웨어를 다루는 Aurora Silicon과의 비교가 토론에 많았다.
melasadra는 Aurora가 AI 보조를 많이 써서 개발 속도가
10배라는 것이 주된 차이로 알고 있다고 말한다.[^melasadra]
londons_explore가 현황을 묻자 12345hn6789는
Aurora가 거의 모든 기기에서 더 성숙하다고 답하고,
tkel은 Asahi만이 진지한 프로젝트라고 반대한다.[^12345hn6789][^tkel]
12345hn6789의 Asahi가 M1에서만 된다는 말은
M3 지원을 다룬 이번 보고와 맞지 않는다.

## 비평

성능이나 전력 수치가 없어 개선 폭을 비교하기 어렵다.
HN의 barredo도 진행 보고에 벤치마크가 있으면 좋겠다고 말한다.[^barredo]
M5는 framebuffer에 펭귄이 뜨는 초기 단계이다.

사용자 관점의 불만도 있다.
RunSet은 Fedora와 Wayland라는 기본값이 원하는 것과 반대이고
macOS를 남겨야 하는 구조라고 말한다.[^RunSet]
yjftsjthsd-h는 Asahi가 업스트림에 올리는 것이 바로
순정 Debian이 돌기 위한 조건이라고 답한다.[^yjftsjthsd-h]
zer0zzz는 설치와 특히 제거 절차가 번거롭고
여러 배포판 지원이 필요하다고 지적한다.[^zer0zzz]

## 인사이트

kamranjon은 트랙패드 해설이 다른 곳보다 깊다고 평한다.[^kamranjon]
역공학의 결과를 설명으로 남기는 일은 코드만큼 오래 쓰이는 성과이다.

Lobste.rs의 valpackett은 햅틱 재설정이
Magic Trackpad 2에도 통할지 궁금해한다.[^valpackett]

클럭 에지 버그는 시험 범위를 넓힐 때 생기는 일을 보여 준다.
48kHz에서 오래 동작했다는 사실은 설정이 옳다는 증거가 아니었고,
지원 속도를 늘리자 타이밍 여유 안에 숨어 있던 누락이 드러났다.
하드웨어 드라이버에서는 동작 여부보다 레지스터가
데이터시트대로 설정되었는지를 확인해야 한다.

starkparker는 Asahi의 가장 좋은 점이 독점 하드웨어를 문서화하고
이해하려는 노력이며 구현은 그 위의 마무리라고 말한다.[^starkparker]

---

[^barredo]: <https://news.ycombinator.com/item?id=51072717>

[^kamranjon]: <https://news.ycombinator.com/item?id=51073334>

[^valpackett]: <https://lobste.rs/s/ms8hdi/asahi_linux_progress_report_linux_7_4#c_ifdukk>

[^melasadra]: <https://news.ycombinator.com/item?id=51072662>

[^12345hn6789]: <https://news.ycombinator.com/item?id=51081820>

[^tkel]: <https://news.ycombinator.com/item?id=51080624>

[^RunSet]: <https://news.ycombinator.com/item?id=51075258>

[^yjftsjthsd-h]: <https://news.ycombinator.com/item?id=51075532>

[^zer0zzz]: <https://news.ycombinator.com/item?id=51076578>

[^starkparker]: <https://news.ycombinator.com/item?id=51077135>
