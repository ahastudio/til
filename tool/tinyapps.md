# TinyApps: 작은 소프트웨어 목록

<https://tinyapps.org/>

HN 토론: <https://news.ycombinator.com/item?id=51073734> (369점, 79개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/kx1prm/tinyapps_interesting_resource_for_retro> (6점, 0개 댓글)

## 소개

주로 Windows용의 작고 잘 만든 소프트웨어를 모은 오래된 목록이다.
Palm OS와 macOS 분류도 있다.
지금은 가끔 쓰는 기술 블로그와 문서 보관소 역할이 크다.

## 선정 기준

1. 1.44MB를 넘지 않는다.
2. 광고 프로그램이 아니다.
3. VB, MFC, .NET 런타임이 필요 없다.
4. 되도록 무료이고 소스 코드를 제공한다.

설치 없이 자기 폴더 밖을 건드리지 않는 프로그램에는 green award 표시를 붙인다.
내려받은 파일은 SHA-256 해시로 확인할 수 있고,
백신 오탐을 피하려 압축 파일에 암호를 걸었다.

## 목록의 구성

FAQ는 작은 앱을 1.44MB 이하의 소프트웨어로 정의한다.[^faq]
448바이트짜리 Tiny IDEA부터 플로피 한 장을 거의
채우는 QNX 데모 디스크까지가 예이다.
파일 크기는 압축 파일과 실행 파일 가운데 작은 쪽을 쓰고, 1024를 단위로 센다.
green award는 설치가 필요 없고, 레지스트리에 쓰지 않으며,
자기 디렉터리 밖에 파일을 만들거나 고치지 않는 프로그램에 붙는다.
셰어웨어는 무료 대안이 없을 때만 싣는다.

백신이 Atomic Web Server 같은 정상 관리 도구를
위험으로 표시해 사이트 전체가 위험하다고
보고한 일이 있어 압축 파일에 암호를 걸었고, 암호는 `tinyapps.org`이다.
운영자는 Maui에서 일하는 떠돌이 기술자 Miles Wolbe이며,
Wired, Slashdot, The Guardian 등이 이 사이트를 소개했다.

### 분류별 예

| 분류      | 프로그램          | 크기     | 설명                          |
| --------- | ----------------- | -------- | ----------------------------- |
| 네트워크  | PuTTY             | 372k     | Telnet·SSH 클라이언트         |
| 네트워크  | HTTrack           | 176k     | 웹사이트 전체 저장            |
| 네트워크  | Atomic Web Server | 10k      | 단순한 웹 서버                |
| 네트워크  | WinSCP            | 980k     | SFTP·SCP 클라이언트           |
| 운영체제  | KolibriOS         | 1440k    | x86 어셈블리 취미 운영체제    |
| 운영체제  | Floppinux         | 1440k    | 플로피 한 장의 임베디드 Linux |
| 복구      | TestDisk          | 227k부터 | 파티션 점검과 복구            |
| 시스템    | WipeCMOS          | 1k       | CMOS 설정 초기화              |
| 시스템    | Process Explorer  | 230k     | 프로세스 조회와 종료          |
| 시스템    | Memtest86         | 51k      | 메모리 시험                   |
| 도구 모음 | Swiss File Knife  | 1096k    | grep, FTP·HTTP 서버 등        |

크기와 버전은 목록에 적힌 당시의 값이며,
여러 항목이 Internet Archive의 보존본으로 연결된다.

## 분석

크기 제한은 의존성과 설치 흔적까지 거르는 기준으로 작동한다.
omnibs는 예전에 유틸리티를 찾을 때 먼저 둘러봤다며
PuTTY, WinSCP 같은 도구를 꼽는다.[^omnibs]

1.44MB는 3.5인치 플로피 디스크의 용량에서 왔다.
TuringNYC는 프로그램이나 설치 파일을 디스크 한 장에
담아 다닐 수 있다는 뜻이라고 설명한다.[^TuringNYC]
LeoPanthera는 HD 플로피의 실제 용량은 1,474,560바이트이고 「1.44MB」는
1MB를 1000×1024바이트로 셀 때의 관용 표기라고 바로잡는다.[^LeoPanthera]

작은 크기를 지키는 방법에는 운영체제가 주는 것을 쓰는 선택이 있다.
theandrewbailey는 Windows의 기본 GUI 컨트롤이 빠르고 보기에 괜찮으며
접근성 도구와 동작해 용량을 줄이는 좋은 전략이라고 말한다.[^theandrewbailey]
Rohansi는 최신 GUI 프레임워크는 크기 한도를 넘기며, Windows에 함께 오는 Win32,
WinForms, WPF를 어떻게 볼지가 기준이 된다고 짚는다.[^Rohansi]
gdcbe는 동적 라이브러리를 얼마나 쓰는지 구분하지 않으면
서로 다른 것을 비교하게 된다고 말한다.[^gdcbe]

예전에 작았던 프로그램이 커진 예도 나온다.
erwincoumans는 Blender가 게임 엔진까지 넣고도 플로피 한 장에 들어갔고
Ton Roosendaal이 이를 고집했다고 회상한다.[^erwincoumans]

## 비평

목록이 오래되어 지금의 Windows에서
동작하는지와 보안 갱신 여부는 따로 확인해야 한다.
암호를 건 압축 파일은 백신 검사도
지나치게 되므로 받은 파일을 직접 점검하는 것이 좋다.

eventualcomp는 이 가운데 몇 개가 지금 원격 코드 실행에 걸리겠느냐고
묻고, grebc는 로컬에서 도는 아주 작은 클라이언트라는
맥락을 생각해 보라고 답한다.[^eventualcomp][^grebc]
네트워크에서 받은 데이터를 처리하는 도구와 로컬 파일만 다루는 도구는
위험이 다르므로, 오래된 메일·FTP 프로그램은 특히 유지되는 판을 골라야 한다.

## 인사이트

flashtech는 비대한 앱이 많은 때에 이런 모음이 더 값지다며
자기 CLI 도구의 단순함을 `claude.md`의 원칙으로 넣겠다고 한다.[^flashtech]
크기 한도를 숫자로 정하면 「가볍게」라는 요청이 확인할 수 있는 조건이 된다.

목록의 기준은 용량 말고도 설치 흔적, 런타임 의존, 소스 공개를 함께 본다.
크기만 줄이고 런타임을 밖에 두는 것을 막는 조합이어서,
사내에서 도구를 고르는 점검표로도 옮길 수 있다.

userbinator는 AI에게 크기와 효율을 최적화하라고 하면
실제로 그렇게 하지만 그런 요청을 하는 사람이 드물다고 말한다.[^userbinator]

---

[^omnibs]: <https://news.ycombinator.com/item?id=51077219>

[^flashtech]: <https://news.ycombinator.com/item?id=51078368>

[^faq]: tinyapps.org, [FAQ](https://tinyapps.org/faq.html)

[^TuringNYC]: <https://news.ycombinator.com/item?id=51080848>

[^LeoPanthera]: <https://news.ycombinator.com/item?id=51077533>

[^theandrewbailey]: <https://news.ycombinator.com/item?id=51077321>

[^Rohansi]: <https://news.ycombinator.com/item?id=51077583>

[^gdcbe]: <https://news.ycombinator.com/item?id=51075040>

[^erwincoumans]: <https://news.ycombinator.com/item?id=51078090>

[^eventualcomp]: <https://news.ycombinator.com/item?id=51076765>

[^grebc]: <https://news.ycombinator.com/item?id=51080038>

[^userbinator]: <https://news.ycombinator.com/item?id=51080996>
