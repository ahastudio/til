# AMD GPU를 단 Arm Hackintosh

원문: [An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/)

HN 토론: <https://news.ycombinator.com/item?id=51039008> (285점, 127개 댓글)

## 요약

Jeff Geerling이 2026년 12월 24일에 올린 글이다.
Apple이 만들지 않은 Arm 컴퓨터 두 대에서 가상 머신 없이
macOS 27을 실행하고 AMD 그래픽카드까지 붙인 과정을 다룬다.
Apple 제품이 아닌 컴퓨터에 macOS를 설치한 것을 Hackintosh라고 부른다.

### 두 대의 컴퓨터

| 항목            | System76 Thelio Astra    | Raspberry Pi 5 |
| --------------- | ------------------------ | -------------- |
| CPU             | Ampere Altra Max 128코어 | 4코어          |
| 메모리          | DDR4 ECC 512GB           | 8GB            |
| 그래픽카드 연결 | PCIe Gen 4 x16           | PCIe Gen 3 x1  |

macOS를 부팅하는 부분은 공개 프로젝트 Pectin과 Project Malum이 맡는다.
Geerling은 여기에 AMD 그래픽카드용 Metal 드라이버 Windfall을 더했다.
코드를 직접 읽으며 쓰지 않고 AI에 시켜 만든(vibe coding) 드라이버이다.
RX 400과 500 시리즈, RDNA2, 그리고 Apple이 지원한 적 없는 RDNA3 카드가 동작한다.

### 성능

| 작업                 | 비교                                                       | 앞선 쪽             |
| -------------------- | ---------------------------------------------------------- | ------------------- |
| HPL(FP64)            | Thelio Astra 126코어 1.6테라플롭스, M3 Ultra 1.3테라플롭스 | Thelio Astra        |
| Metal 연산           | RX 6700 XT를 단 Thelio Astra, M4 Pro                       | Thelio Astra        |
| 작은 LLM의 토큰 생성 | RX 580을 단 Raspberry Pi 5, 기본형 M4 Mac mini             | Raspberry Pi 5      |
| 프롬프트 처리        | AMD 카드들, M3 Ultra                                       | M3 Ultra(큰 차이)   |
| 토큰 생성            | AMD 카드들, M3 Ultra                                       | M3 Ultra(작은 차이) |

### 한계

Apple의 지원이 없고 SIP를 꺼야 한다.
Apple TV, 메시지, Apple Music은 동작하지 않는다.
코어 하나하나가 느려 앱이 천천히 열리고,
Safari처럼 아직 GPU 가속이 완전하지 않은 앱도 있다.

## 분석

### Mac에서 사라진 확장 슬롯

이 실험에서 Apple 기기와 가장 크게 갈리는 부분은 CPU보다 연결 통로이다.
Thunderbolt 5로 외장 그래픽카드(eGPU)를 연결하면 PCIe 대역폭이 최대 64Gbps이다.
Thelio Astra의 x16 슬롯은 하나가 252Gbps이다.
Apple silicon은 GPU가 칩 안에 있어 이 통로가 필요 없지만,
그 대신 그래픽카드나 메모리를 나중에 바꿀 수 없다.

통로의 폭이 중요한 때는 데이터가 자주 오갈 때이다.
같은 카드라도 Raspberry Pi에 달면 점수가 조금 낮았고,
모델이 그래픽 메모리에 다 들어가지 않으면 속도가 크게 떨어졌다.
작은 LLM에서 Raspberry Pi가 Mac mini를 앞선 것은 모델 전체가
카드의 메모리에 올라가 좁은 통로를 거의 쓰지 않았기 때문이다.
이때 컴퓨터 본체는 거의 일하지 않고 카드가 속도를 정한다.

### kernel이 정한 코어 수의 한계

macOS는 Linux와 달리 코어가 많은 기계에서 그대로 돌지 않는다.
프로젝트 문서에 따르면 kernel은 실행 중인 CPU의 목록을
64비트 숫자 하나로 관리하며 비트 하나가 CPU 하나를 뜻한다.[^ampere]
65번째 CPU를 나타낼 비트가 없으므로 64가 벽이 된다.
해당 배포판의 소스가 공개되지 않아 숫자의 폭을 넓힐 수도 없었다.
그래서 CPU 묶음을 하나 더 만들어 나머지 코어를 그쪽에 넣는 방법을 썼다.

다만 126코어가 언제나 빠르지는 않다.
같은 문서는 64코어에서 126코어로 늘리면 HPL은 37% 빨라지지만 Geekbench 7의
멀티코어 점수는 15% 떨어진다고 적고, 기본값을 64코어로 둔다.[^ampere]
글의 1.6테라플롭스는 코어를 끝까지 쓰는 계산에서 얻은
값이고, 일상 작업의 속도를 대표하지 않는다.

### AI가 바꾼 드라이버 개발

Geerling은 화면이 깨지는 문제 수백 가지를 일주일 동안 고쳤고,
오류와 기록을 Claude에 넘기는 방식으로 진행했다.
Metal 드라이버의 버그 몇 개를 고치자 Geekbench 점수가 열 배쯤 올랐다.

AI만으로 된 일은 아니다.
그는 기기가 멈추어도 원격으로 되살리는 장치도 함께 갖추었다.
부팅 전 화면을 보는 KVM, 전원 단추를 누르는 작은 로봇,
원격 콘센트, 부팅 기록을 읽는 디버그 장치가 그것이다.
화면을 보여 주는 JetKVM에는 MCP 서버가
있어 AI가 직접 화면을 보고 조작할 수 있었다.

snlwl은 2015년 무렵의 Hackintosh는 원인을 찾을 길이 없었지만
LLM이 이를 바꿀 것이라고 기대했다.[^snlwl]
mewse-hn은 이미 바뀌었다며 두 대를 AI의 도움으로 설치한 경험을 전했다.
부팅이나 네트워크가 실패하면 사람이 정보를 옮기는 통로가 되어야 하지만,
일단 켜지면 AI가 그 안에서 직접 고친다고 했다.[^mewse-hn]
원격 장치는 바로 이 부팅 실패 구간까지 AI의 손이 닿게 한다.

## 비평

### 점수와 완성도의 거리

글의 벤치마크는 드라이버가 계산을 할 수 있음을 보여 주지만
Metal을 정확히 구현했음을 보여 주지는 않는다.
steelbrain은 Metal에는 드라이버 제작자를 위한 명세가 없다며
자신이 만든 적합성 시험을 돌려 보라고 권했고,[^steelbrain]
Geerling도 그 시험을 추가하겠다고 답했다.[^geerlingguy-tests]
명세 없이 앱이 깨질 때마다 고치는 방식에서는
시험하지 않은 앱이 얼마나 남았는지 알기 어렵다.

비교 상대에도 빈칸이 있다.
M5 Ultra를 재지 않았다고 글이 스스로 밝히므로,
Mac 전체에서 가장 빠른지는 알 수 없다.
전력 소비와 총비용도 나란히 비교하지 않는다.

### 보안을 낮춘 macOS

글은 SIP를 꺼야 한다고 짧게 적지만 실제로 빠지는 보호 장치는 더 많다.
Project Malum은 봉인된 시스템 볼륨의 검사도 끄고, 포인터가
조작되었는지 확인하는 pointer authentication은 Raspberry Pi의 CPU에 없으며,
GPU 메모리도 프로그램마다 나뉘지 않는다고 안내한다.[^malum]
그래서 지킬 것이 없는 Pi에서 쓰라고 권한다.

### macOS CI라는 쓰임새

Geerling이 꼽은 실용적 쓰임새는 하드웨어 단위로 격리된 macOS CI 서버이다.
175달러짜리 Raspberry Pi 5로 앱을
빌드할 수 있다는 점은 매력적이지만 두 가지가 걸린다.

첫째는 유지보수이다.
nbeck4는 kernel을 고치고 SIP를 끈 상태에서는 macOS가 조금만 올라가도
CI 서버를 돌보는 일이 번거로워진다고 지적했다.[^nbeck4]

둘째는 라이선스이다.
macOS Tahoe의 사용권 계약은 Apple 상표가 붙은
컴퓨터에서 쓰는 것만 허락한다.[^sla]
개인의 실험과 달리 회사의 배포 과정에 넣으면
기술 문제가 아니라 계약 문제가 된다.
글은 Apple이 지원하지 않는다고만 하고 이 조건은 다루지 않는다.

## 인사이트

### 하드웨어의 자유와 운영체제의 자유

HN에서는 방향이 거꾸로라는 의견이 나왔다.
georgeburdell은 Apple의 하드웨어가 가장 뛰어나고
한계를 만드는 쪽은 운영체제라고 했다.[^georgeburdell]
Geerling은 메모리와 CPU, 그래픽카드, 저장 장치를 바꿀 수 있다는 점이
여전히 좋다고 답했다.[^geerlingguy-parts]

두 사람은 서로 다른 제품을 원한다.
한쪽은 Apple의 노트북에 열린 운영체제를 올리고 싶어 하고,
다른 쪽은 확장 가능한 작업용 컴퓨터에서 macOS를 쓰고 싶어 한다.
지금 Apple이 파는 구성으로는 어느 쪽도 채워지지 않는다.
Hackintosh가 다시 나온 배경에는 macOS의
인기보다 Mac Pro 같은 확장형 기기의 빈자리가 있다.

### 닫힌 플랫폼을 여는 비용의 하락

문서가 없는 하드웨어를 지원하는 일은 오랫동안 소수의
전문가가 몇 년을 들여야 하는 작업이었다.
이 사례에서는 오류를 재현하고, 기록을 모으고,
고쳐서 다시 켜는 순환을 AI가 빠르게 돌리면서 그 비용이 크게 내려갔다.
doe88은 이런 이식이 늘어나면 역설적으로 회사들이
처음부터 제품을 더 열어 둘 수도 있다고 보았다.[^doe88]

만드는 비용과 유지하는 비용은 따로 움직인다.
처음 동작하게 만드는 일은 한 번이면 되지만,
Apple이 macOS를 갱신할 때마다 같은 수정을 다시 맞추어야 한다.
이런 프로젝트의 앞날은 드라이버의 점수보다 새 버전이
나온 뒤 며칠 만에 다시 켜지는지로 가늠하는 편이 낫다.

### AI에 일을 맡기기 위한 복구 장치

다른 분야에서도 가져다 쓸 수 있는 부분은 원격 시험대의 구성이다.
AI가 실패를 많이 겪으며 배우려면,
실패한 뒤에 사람이 가지 않아도 처음 상태로 돌아갈 수 있어야 한다.
Geerling의 장치는 화면 읽기, 조작, 전원 차단, 기록 수집을 모두 원격으로
바꾸었고, 마지막까지 남은 빈틈은 부팅 디스크 교체 하나였다.
물리적인 기기를 다루는 자동화에서는 모델을
고르기 전에 이런 되돌리는 길부터 갖추는 것이 순서이다.

---

[^ampere]: GitHub, [macOS on Ampere](https://github.com/geerlingguy/macos-on-ampere), 2026-12-24

[^malum]: GitHub, [Project Malum](https://github.com/Cam396/ProjectMalum#security), 2026-12-24

[^sla]: Apple, [Software License Agreement for macOS Tahoe](https://images.apple.com/legal/sla/docs/macOSTahoe.pdf), 2025-07-11

[^snlwl]: <https://news.ycombinator.com/item?id=51039358>

[^mewse-hn]: <https://news.ycombinator.com/item?id=51040903>

[^steelbrain]: <https://news.ycombinator.com/item?id=51041116>

[^geerlingguy-tests]: <https://news.ycombinator.com/item?id=51041302>

[^nbeck4]: <https://news.ycombinator.com/item?id=51040294>

[^georgeburdell]: <https://news.ycombinator.com/item?id=51039579>

[^geerlingguy-parts]: <https://news.ycombinator.com/item?id=51039596>

[^doe88]: <https://news.ycombinator.com/item?id=51040194>
