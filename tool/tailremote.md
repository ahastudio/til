# TailRemote

<https://tailremote.com/>

<https://github.com/LewisOrton/tailremote>

HN 토론: <https://news.ycombinator.com/item?id=51036693> (158점, 47개 댓글)

GN 토론: <https://news.hada.io/topic?id=39968>

## 소개

TailRemote는 Lewis Orton이 만든 오픈소스 원격 데스크톱이다.
제어받을 컴퓨터에만 약 0.5 MB 크기의 호스트를 설치하고,
보는 쪽은 별도 앱 없이 브라우저로 접속한다.
연결은 Tailscale이나 LAN 위에서 WebRTC로 직접 이어지며 중계 서버를 두지 않는다.
라이선스는 AGPL-3.0이고, Tailscale 회사와는 관계가 없다.

저장소는 2026년 12월 2일에 만들어졌고,
12월 30일 기준 스타 19,961개, 포크 1,647개다.
코드는 공개하지만 외부 기여는 받지 않는다.
풀 리퀘스트는 자동으로 닫히며, 버그 제보와 제안은 이슈로 받는다.

## 주요 기능

| 영역   | 내용                                                       |
| ------ | ---------------------------------------------------------- |
| 호스트 | macOS 14 이상(Apple Silicon), Windows 10/11, Linux Wayland |
| 영상   | 하드웨어 HEVC, 최대 120fps, 지원이 없으면 H.264            |
| 화면   | 가상 디스플레이 생성, 잠금 화면 해제와 UAC 응답(선택)      |
| 조작   | 휴대전화용 터치 조작, 클립보드, 파일 끌어다 놓기           |
| 자동화 | `tailremote` CLI와 AI 에이전트용 `SKILL.md`                |
| 예정   | 4:4:4 크로마, 게임패드                                     |

크기를 줄인 방법은 외부 라이브러리를 직접 만든 코드로 바꾼 것이다.
Google의 `libwebrtc` 대신 C11로 쓴 `TailRTC`를,
HTTP 라이브러리 대신 `TailHTTP`를 넣었다.
화면 캡처와 UI는 각 운영체제의 API를 직접 쓰며 Electron이나 Qt가 없다.

## 사용법

1. 제어받을 컴퓨터에 설치한다(macOS는 화면 기록, 손쉬운 사용 권한 필요).
2. Tailscale 관리 화면에서 MagicDNS와 HTTPS 인증서를 켠다.
3. 다른 기기 브라우저로 `https://<컴퓨터>.ts.net:7443`을 열거나 QR을 읽는다.

방화벽이나 Tailscale 접근 규칙이 엄격하면
`tcp:7443`과 WebRTC 영상이 쓰는 UDP를 함께 허용해야 한다.
Tailscale이 없으면 LAN/VPN 직접 모드가 7444 포트로 동작한다.

```sh
tailremote start    # 호스트를 켜고 주소 출력
tailremote status   # 주소, 화면, 권한, 접속 상태 확인
tailremote stop     # 호스트 중지
```

## 성능

Lewis Orton의 비교 글은 도쿄의 MacBook Pro에서 벨기에의
Windows 서버를 조작하는 조건(왕복 240 ms)으로 9개 제품을 쟀다.

| 제품                  | 평균 fps | 멈춤 횟수 |
| --------------------- | -------- | --------- |
| TailRemote            | 53.22    | 0         |
| Moonlight + Sunshine  | 49.34    | 1         |
| Parsec Free           | 45.81    | 11        |
| RustDesk              | 33.36    | 2         |
| Windows RDP           | 21.35    | 2         |
| TeamViewer            | 13.48    | 9         |
| Chrome Remote Desktop | 12.60    | 12        |
| AnyDesk               | 11.85    | 69        |
| TightVNC + noVNC      | 2.44     | 77        |

## 분석

### 이미 있는 것을 뺀 설계

TailRemote의 작은 크기는 직접 해결하지 않는 일이 많은 데서 나온다.
암호화된 통로와 기기 인증은 Tailscale에,
영상 디코딩과 화면 표시는 브라우저에 맡긴다.
Lewis Orton은 HN에서 `TailRTC`가 작은 이유를 TURN, 소프트웨어 코덱, 영상
수신처럼 브라우저에 필요한 것을 모두 덜어 냈기 때문이라고 설명했다.[^LewisOrton]
원격 데스크톱 송신이라는 한 가지 일에 맞춰 범용 라이브러리를 다시 쓴 것이다.

### 에이전트를 사용자로 둔 배포

README의 설치 방법 가운데 첫 번째는 AI 에이전트에게
`SKILL.md`를 읽고 설치하라고 말하는 것이다.
문서에는 내려받은 파일의 SHA-256과 서명을 확인하고,
방화벽을 바꾸기 전에 사용자에게 묻는 절차까지 적혀 있다.
설치 안내서의 독자를 사람에서 에이전트로 넓힌 사례다.

## 비평

### 가장 빠르다는 주장의 범위

비교 글은 Lewis Orton이 TailRemote 개발자임을 밝히고
있으며, 각 제품을 한 번씩만 잰 결과라고 적었다.
측정한 것은 전달된 프레임과 멈춤이고,
입력에서 화면 반영까지의 지연은 후속 측정으로 남겨 두었다.
호스트는 NVIDIA T4를 단 Windows 한 대이고, 시험한 버전은 2.1이다.
경쟁 제품의 설정도 Lewis Orton이 골랐다.
따라서 이 표는 장거리 회선에서의 화면 부드러움을 보여 주는 자료이며,
macOS 호스트나 LAN에서, 또는 입력 반응까지 가장 빠르다는 근거는 아니다.
측정 도구와 원본 녹화를 공개한 점은 다른 사람이 다시 재 볼 수 있게 한다.

HN의 jarym은 120fps 같은 수치가 캡처 속도일 수는 있어도
네트워크 너머에서 화질을 지키며 유지하기는 어렵다고 지적했다.[^jarym]

### 직접 모드와 접속 권한

보안 정책은 직접 모드가 TLS 없는 HTTP라고 밝힌다.
신뢰할 수 없는 LAN에서는 접속 토큰이 가로채이거나 중간자 공격을
받을 수 있으므로, 사설망이나 VPN 안에서만 써야 한다.
Tailscale 모드에서는 접근 통제를 Tailscale의 규칙에 맡기고,
접속할 때마다 호스트에서 승인을 받는 단계가 없다.
여러 사람이 쓰는 tailnet이라면 7443 포트에 닿을 수 있는
기기를 접근 규칙으로 먼저 좁혀야 한다.
계정이 필요 없다는 설명도 TailRemote 계정에 관한 것이며,
Tailscale 모드는 Tailscale 로그인이 있어야 한다.

### 새 코드와 관리 주체

WebRTC와 HTTP처럼 외부 입력을 받는 부분을 한 달이
안 된 C 코드로 바꿨고 외부 패치는 받지 않는다.
화면 조작과 잠금 해제 권한을 가진 프로그램이므로,
크기와 속도보다 검토 이력이 도입 판단에 더 중요할 수 있다.
`SKILL.md`에 따르면 macOS 배포본은 Red Dawn Digital LLC,
Windows 배포본은 Shanghai Resu Information Technology Co.,
Ltd.의 서명을 쓰는데, 두 회사와 개발자의 관계는 설명이 없다.

HN의 elmo2you는 커밋 기록상 코드 상당 부분이 AI가 만든 것으로 보이는데
저장소에 고지가 없어 쓰지 않겠다고 했다.[^elmo2you]
Lewis Orton은 코딩 에이전트를 쓴다는 점을 숨기지 않으며
블로그에 여러 글을 썼다고 답했다.[^LewisOrton]

## 인사이트

### 설치를 맡길 때의 권한

HN에서는 에이전트 설치 방식이 새로운 `curl | sh`냐는 반응이 나왔다.[^AiAi]
planb는 원격 데스크톱 자체가 전체 권한으로 코드를 실행하므로
프로젝트를 믿지 못하면 바이너리도 쓰지 말아야 한다고 보았다.[^planb]
반면 graemep는 설치에는 실행보다 많은 권한이 필요하며,
LLM에 설치를 맡기면 그 권한을 LLM에도 주게 된다고 답했다.[^graemep]
설치 파일이 0.5 MB 하나라면 직접 내려받아 서명을
확인하는 편이 맡기는 권한이 가장 적다.

### 도입 전의 확인 대상

HN의 mixdup은 이미 tailnet이 있다면 운영체제에
들어 있는 원격 접속 기능으로 충분하다고 했다.[^mixdup]
TailRemote를 더 얹는 이유가 되는 것은 브라우저만으로 접속하는 편의,
가상 디스플레이, 장거리 회선에서의 화면 부드러움이다.
GeekNews의 click은 Mac의 해상도를 높게 잡고
HiDPI와 HDR까지 쓰면 실시간 전송 용량 때문에 화면이 끊겼다며,
Mac 호스트에 다른 기기로 접속해 시험해 보겠다고 했다.[^click]
자신의 호스트 운영체제, 해상도,
회선에서 직접 재 보는 것이 비교 표보다 정확한 판단 근거다.

---

[^LewisOrton]: <https://news.ycombinator.com/item?id=51076642>

[^jarym]: <https://news.ycombinator.com/item?id=51075001>

[^elmo2you]: <https://news.ycombinator.com/item?id=51076183>

[^AiAi]: <https://news.ycombinator.com/item?id=51074313>

[^planb]: <https://news.ycombinator.com/item?id=51078461>

[^graemep]: <https://news.ycombinator.com/item?id=51077661>

[^mixdup]: <https://news.ycombinator.com/item?id=51074181>

[^click]: <https://news.hada.io/topic?id=39968#cid72573>
