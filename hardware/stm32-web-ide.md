# STM32 브라우저 베어메탈 IDE

<https://cpq.github.io/stm32/>

<https://github.com/cpq/cpq.github.io/tree/master/stm32>

HN 토론: <https://news.ycombinator.com/item?id=51056331> (61점, 8개 댓글)

## 소개

tellurium이 2026년 12월 23일 EEVblog 게시판에 공개한,
Arduino처럼 쓰되 프레임워크 없이 CMSIS만 쓰는 웹 IDE이다.
Claude의 도움을 받은 실험이라고 밝힌다.[^eevblog]

| 기능           | 방식                                         |
| -------------- | -------------------------------------------- |
| 빌드           | WebAssembly로 컴파일한 Clang, 서버 호출 없음 |
| 플래시         | WebUSB로 ST-Link나 J-Link에 직접 기록        |
| 실행 중 디버깅 | SWD 레지스터에 직접 접근, 중단점과 단계 실행 |
| AI 연동        | 에이전트용 API, API 키 공유 불필요           |
| 공유           | 링크 하나에 필요한 것을 모두 담는다          |

지원하는 STM32마다 LED를 깜빡이는 최소 펌웨어를 만들어 준다.
프로젝트를 내려받아 `make`를 실행하면 브라우저와 같은 바이너리가 나온다고 한다.
디버거는 아직 지역 변수를 보여 주지 못한다.

## 분석

설치가 첫 장벽인 임베디드 입문을 없앤다.
게시판의 pqass는 STM의 IDE와 컴파일러 설치가 걱정이었는데
거의 힘 들이지 않고 LED를 깜빡였다고 말한다.[^eevblog]

AI가 브라우저 탭을 통해 펌웨어를 쓰고 올리고
디버깅할 수 있게 한 점은, 실제 보드를 시험 장치로 삼는 고리를 만든다.

## 비평

Chrome이나 Edge의 USB 지원에 의존해 다른 브라우저에서는 플래시가 되지 않는다.
HN의 cold_boot는 Linux에서는 여전히 udev 규칙이
있어야 ST-Link를 잡을 수 있다고 짚는다.[^cold_boot]

에이전트에게 실제 기기의 쓰기 권한을 주는 것은
잘못된 펌웨어가 하드웨어에 영향을 줄 수 있다는 뜻이다.

## 인사이트

usagisushi는 옛 Mbed 온라인 IDE가 떠오른다고 말한다.
IshKebab은 입문에는 좋았지만 제대로 된 로컬 도구를 만들 힘을
빼앗은 실수였다고 본다.[^usagisushi][^IshKebab]

이 도구는 내려받아 로컬에서 빌드할 길이 있다.
브라우저를 입구로 쓰고 익숙해지면 로컬로
옮길 수 있느냐가 같은 실수를 가르는 지점이다.

---

[^eevblog]: EEVblog, [In-browser STM32 bare metal IDE](https://www.eevblog.com/forum/microcontrollers/in-browser-stm32-bare-metal-ide/), 2026-12-23

[^cold_boot]: <https://news.ycombinator.com/item?id=51056392>

[^usagisushi]: <https://news.ycombinator.com/item?id=51057839>

[^IshKebab]: <https://news.ycombinator.com/item?id=51059684>
