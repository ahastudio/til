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

## 분석

출시된 하드웨어의 빈틈을 하나씩 메우는 작업이다.
커널이 실리콘 결함을 다루는 errata 방식으로 Apple의
인터럽트 컨트롤러와 PMU 차이를 처리한 점이 눈에 띈다.

## 비평

성능이나 전력 수치가 없어 개선 폭을 비교하기 어렵다.
HN의 barredo도 진행 보고에 벤치마크가 있으면 좋겠다고 말한다.[^barredo]
M5는 framebuffer에 펭귄이 뜨는 초기 단계이다.

## 인사이트

kamranjon은 트랙패드 해설이 다른 곳보다 깊다고 평한다.[^kamranjon]
역공학의 결과를 설명으로 남기는 일은 코드만큼 오래 쓰이는 성과이다.

Lobste.rs의 valpackett은 햅틱 재설정이
Magic Trackpad 2에도 통할지 궁금해한다.[^valpackett]

---

[^barredo]: <https://news.ycombinator.com/item?id=51072717>

[^kamranjon]: <https://news.ycombinator.com/item?id=51073334>

[^valpackett]: <https://lobste.rs/s/ms8hdi/asahi_linux_progress_report_linux_7_4#c_ifdukk>
