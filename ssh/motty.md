# Motty 데스크톱 SSH 클라이언트

<https://motty.page/>

<https://github.com/t8y2/motty>

## 소개

Motty는 terminal, SFTP file panel, port forwarding, 원격 desktop,
AI assistant를 한 창에 모은 SSH 클라이언트다.
macOS, Windows, Linux용 desktop app이며,
Docker image로 browser에서 쓰는 판도 제공한다.
Go로 작성했고 Viva라는 desktop framework가 Metal,
Direct3D, Vulkan으로 화면을 직접 그린다.
Electron runtime, 내장 browser, JavaScript 계층이 없다.
license는 Apache-2.0이지만 Motty라는 이름과 logo는 여기서 제외된다.
계정, 유료 요금제, analytics가 없다고 밝힌다.

repository는 2026-10-22에 만들어졌고,
2026-12-31 기준 star는 6,200개를 넘고 열린 issue는 650개다.

## 주요 기능

| 영역          | 내용                                                      |
| ------------- | --------------------------------------------------------- |
| terminal      | PTY, true color, 분할, 검색, 녹화, inline image           |
| host 관리     | group과 tag, OpenSSH config와 PuTTY 등에서 가져오기       |
| 인증          | agent, key file, 인증서, 보안 key, password, TOTP/HOTP    |
| file          | SFTP, SCP 대체 경로, 이어받기, 내장 editor, sudo 전환     |
| 연결 경유     | local, remote, SOCKS5, HTTP CONNECT forwarding, 경유 host |
| 원격 desktop  | VNC, RDP, SPICE, SSH를 거친 접속                          |
| 불안정한 회선 | Mosh                                                      |
| backup과 동기 | 암호화 export, WebDAV, S3 호환 저장소, Gist 등            |

저장한 password는 AES-256-GCM vault에 넣고,
vault key는 system의 비밀 저장소에 둔다.
비밀 저장소가 없는 환경과 portable판에서는 key file이 vault 옆에 놓여,
data folder를 복사할 수 있는 사람은 vault도 읽을 수 있다.
host key는 자격 증명을 보내기 전에 검증한다.

## AI assistant와 MCP

assistant의 Ask mode는 보이는 terminal을 문맥으로 답한다.
Agent mode는 그 terminal에서 명령도 실행하며, 위험도를 분류하고 승인을 거친다.
key file, 대입문, URL에 든 자격 증명,
알려진 token 형식은 model에 보내기 전에 가린다.

MCP server는 기본으로 꺼져 있고 loopback에만 열리며 bearer token으로 보호한다.
desktop의 HTTP MCP에는 Observe, Ask, Allow All의 접근 단계가 있다.
Allow All에서는 host 수정과 terminal 열기 같은 작업을 승인 없이 실행한다.
`motty mcp-serve`는 창 없이 stdio로 동작하며
port와 token이 없고, agent에게 공개한 host만 다룬다.
project는 승인 절차가 안전 장치일 뿐 sandbox가 아니라고 밝힌다.
잘못된 명령 하나도 감당할 수 없는 host에는 agent를 연결하지 말라고 한다.

## 설치

release page에서 platform별 package를
받거나 `brew install --cask motty`, Scoop으로 설치한다.
browser판은 다음과 같이 띄운다.

```sh
docker run -d --name motty \
  -p 8090:8090 \
  -e 'MOTTY_PASSWORD=change-me' \
  -v motty-data:/data \
  t8y2/motty-web:latest
```

외부에 노출하기 전에 TLS를 앞에 두고 `MOTTY_SECURE_COOKIES=1`을 설정해야 한다.
이 컴퓨터에서만 쓸 때는 `127.0.0.1:8090:8090`으로 binding한다.

macOS와 Windows의 package 서명은 인증서가 준비된 release에 한하며,
Linux package는 서명하지 않는다.
source build에는 Go 1.26 이상과 옆 directory의 Viva checkout이 필요하다.

## 제약

Mosh host는 연결 뒤 SSH session을 닫으므로 file panel,
forwarding, 원격 monitor, 서버에서 실행하는 assistant 명령을 쓸 수 없다.
Mosh 문서는 실제 Wi-Fi 전환과 VPN roaming, 고지연 회선,
Windows와 Linux rendering을 시험하지 않았다고 밝힌다.
project의 비교 page는 mobile app과 cloud vault가 없고,
관리자가 한 사람이라 지원 창구가 issue tracker뿐이라고 적는다.

## 분석

### 도구 통합이라는 선택

Motty가 겨냥하는 불편은 서버 한 대를 다루는 데 terminal,
file 전송, 원격 화면, tunnel 도구를 따로 켜야 하는 일이다.
port forwarding이 SSH tab에 속해 tab과 함께 멈추는 설계처럼,
기능을 나란히 담는 데 그치지 않고 session 하나에 묶는다.

### 네이티브 구현

Web 기술 없이 화면을 직접 그려 시작 시간과 유휴 자원 사용을 줄이려 한다.
대신 입력기, 접근성, 글꼴 처리를 framework가 직접 책임져야 한다.
같은 project 묶음인 Viva의 성숙도가 Motty의 품질을 좌우하는 구조다.

### agent를 전제한 terminal

사람이 쓰는 session에 agent를 붙이고, 실행한 명령을 화면에 그대로 남긴다.
MCP까지 두어 외부 agent도 같은 host를 다루게 하므로,
이 app은 SSH 클라이언트이면서 서버 접근 권한의 중개자가 된다.

## 비평

### 넓은 기능과 짧은 이력

공개된 지 석 달이 되지 않은 app이 SSH, RDP, VNC,
SPICE protocol과 암호 저장소를 함께 구현한다.
RDP core는 외부 library를 수정해 가져왔다.
서버 자격 증명을 맡기는 도구라면 release 속도보다 외부 보안 검토 여부가
중요한데, 그런 검토 결과는 제시되지 않는다.

### 권한이 커지는 지점

가림 처리는 알려진 형식에 기대므로 임의 형태의 비밀은 지나칠 수 있다.
Allow All과 저장한 자격 증명이
만나면 외부 agent의 실수가 곧바로 서버에 반영된다.
README는 sponsor인 AI 중계 서비스도 소개하는데, 중계 provider를
고르면 terminal 문맥이 제3자를 거친다는 점을 따져 봐야 한다.

### forwarding 설명의 차이

README의 소개 부분은 forwarding 규칙이 기본으로 loopback에 열리고
listen 주소를 장치별로 고른다고 설명한다.
같은 README의 기능 설명은 loopback 전용이라고 적는다.
외부 노출 가능성이 걸린 설정이므로 설명을 하나로 맞출 필요가 있다.

## 인사이트

### 도입 범위

개인 lab과 staging host에서 terminal과 SFTP부터 써 보는 것이 무난하다.
production에는 Agent mode와 MCP를 끈 상태로 시작하고,
필요할 때 Observe 단계부터 올리는 편이 안전하다.

### 비교의 기준

SSH 클라이언트를 고를 때 terminal 성능과 함께 볼 항목은
agent가 어떤 권한으로 어떤 host에 닿는가다.
host별 공개 설정, 접근 단계, audit log를 확인하는 일이 도구 비교의 한 축이 된다.
