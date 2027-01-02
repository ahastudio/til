# Cua

<https://cua.ai/>

<https://github.com/trycua/cua>

Show HN: [Drive any macOS app in the background without stealing the cursor](https://news.ycombinator.com/item?id=47936312) (192점, 43개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/aluo6d/macos_vms_docker_container>

GN 토론: <https://news.hada.io/topic?id=20546>

## 소개

Cua는 AI 에이전트가 실제 컴퓨터를 다루게 하는 도구 모음이다.
만든 곳은 Cua AI, Inc.이며, 저장소 하나에 여러 제품이 함께 들어 있다.
중심은 Cua Driver로, 에이전트가 macOS, Windows,
Linux의 네이티브 앱과 브라우저를 조작하게 한다.
모델과 에이전트는 사용자가 가져오고, Cua는 컴퓨터와 자동화 도구를 제공한다.

README는 Computer-Use 2.0이라는 말을 쓴다.
에이전트가 한 작업 안에서 코드, API,
그래픽 화면을 오가며 일하는 방식을 가리킨다.

### 구성 요소

| 구성 요소    | 하는 일                                                 |
| ------------ | ------------------------------------------------------- |
| Cua Driver   | CLI, MCP, SDK로 데스크톱 앱과 브라우저를 조작한다       |
| Cua Cloud    | Cua가 운영하는 Apple silicon의 전용 macOS 환경을 빌린다 |
| Cua Spaces   | 자기 컴퓨터에서 에이전트용 데스크톱을 띄우는 앱         |
| Lume         | Apple silicon에서 macOS와 Linux VM을 만들고 관리한다    |
| Cua SDK, CLI | 로컬 VM과 컨테이너 sandbox를 코드와 `cua` 명령으로 쓴다 |
| Cua Bench    | computer use 과제를 만들고 에이전트를 평가한다          |

README는 Cua Live도 소개한다.
말이나 글로 지시하면 에이전트가 자기 Mac에서
작업하는 macOS 어시스턴트이며, 대기자 등록을 받는다.

## Cua Driver

### 동작 구조

Cua Driver는 에이전트의 UI 계층이다.
하네스(harness)가 모델과 에이전트 루프(agent loop)를 실행하고,
Cua Driver는 제안된 각 단계를 실제 데스크톱의 관찰이나 조작으로 바꾼다.

```text
model -> agent harness -> Cua Driver (MCP, CLI, SDK)
      -> OS accessibility + input -> apps
```

창을 관찰할 때는 accessibility tree와 스크린샷을 한 번에 돌려준다.
이 트리는 무엇을 조작할 수 있는지 알려 주고,
스크린샷은 어느 것인지와 트리가 빠뜨린 내용을 보여 준다.

### 백그라운드 조작

백그라운드 전달은 창을 앞으로 올리지 않고,
사용자의 포인터를 옮기지 않으며, 맨 앞의 앱을 바꾸지 않는 방식이다.
Cua Driver는 덜 방해되는 방법부터 차례로 시도한다.

1. 접근성 요소를 지정해 백그라운드에서 조작한다.
2. 스크린샷의 좌표를 지정해 백그라운드에서 조작한다.
3. 브라우저 탭은 CDP로 DOM을 직접 조작한다.
4. 앞의 방법이 안 되면 해당 동작만 전면에서 다시 시도한다.

각 응답에는 효과가 확인됐는지를 뜻하는 값이 들어 있다.
Driver가 스스로 검증할 수 있는 것은 접근성 요소를 통한 조작뿐이다.
Electron, Catalyst, 웹 콘텐츠는 적용하지 않은 입력을
적용한 것처럼 돌려줄 수 있어, Driver는 이런 결과를 `unverifiable`로 보고한다.

### 플랫폼 지원

공식 문서는 테스트로 결과를 관찰한 기능만 지원한다고 적는다.
지원하지 않는 경로는 조용히 넘어가지 않고 구조화된 거부 응답을 돌려준다.

| 환경          | 상태      | 주요 제한                                               |
| ------------- | --------- | ------------------------------------------------------- |
| Windows       | 지원      | 권한이 상승된 앱과 일부 Chromium 백그라운드 입력 거부   |
| macOS         | 지원      | 접근성과 화면 기록 권한 필요, 일부 스크롤과 드래그 거부 |
| Linux X11     | 지원      | 합성 입력을 거부하는 툴킷이 있다                        |
| Linux Wayland | 제한 지원 | 가려진 창에 원시 입력을 보내기 어렵다                   |

Wayland는 하나의 API가 아니어서 지원 수준이 compositor마다 다르다.
Sway, niri, GNOME은 제한 지원이고, KDE와 Hyprland는 실험 단계다.

### 설치

```sh
# macOS, Linux
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
```

```powershell
# Windows
irm https://cua.ai/driver/install.ps1 | iex
```

README의 첫 예제는 에이전트를 연결한 뒤 계산기에서 6 × 7을 계산하게 하고,
화면에 42가 표시되는지 확인시키는 것이다.

## sandbox와 평가 도구

### SDK와 CLI

하나의 SDK와 `cua` 명령으로 로컬 VM과 컨테이너를 다룬다.

```sh
cua sb create ubuntu --name dev   # gVisor 컨테이너 생성
cua sb exec dev uname -a
cua sb screenshot dev
cua sb rm dev
```

SDK는 Python, TypeScript, Rust용이 있고,
Swift와 Kotlin 바인딩은 아직 출시 전이다.
SDK에는 에이전트 계층이 없으므로 sandbox는 자기 하네스에서 조작한다.
`cua-spacesd`가 들어 있는 이미지는 프로세스, 파일,
스크린샷, 입력, 화면 스트리밍 기능을 추가로 제공한다.

### Lume

Lume는 Apple의 Virtualization.Framework로
Apple silicon에서 macOS와 Linux VM을 만든다.

```sh
/bin/bash -c "$(curl -fsSL https://cua.ai/lume/install.sh)"
```

### Cua Bench

Cua Bench는 computer use 과제를 만들고,
에이전트를 평가하고, 학습에 쓸 trajectory를 내보낸다.
첫 예제는 VM, Docker, 모델 API 키 없이 실행하는 모의 과제다.

### 성능 측정

Cua는 자체 측정 결과와 재현 명령을 공개한다.
다음은 Apple M2 Max Mac Studio에서 Cua Spaces 0.15.0으로,
화면 없이 Space 하나를 만들고 첫 명령이 끝날 때까지 잰 중앙값이다.[^coldstart]

| 실행 방식       | 중앙값   |
| --------------- | -------- |
| gVisor 컨테이너 | 234.6 ms |
| microVM         | 341.1 ms |
| QEMU VM         | 637.3 ms |

## Cua Spaces와 Cua Cloud

### Cua Spaces

Cua Spaces는 에이전트에게 줄 데스크톱 전체를 자기 하드웨어에서 띄우는 앱이다.
Mac, 소유한 다른 컴퓨터, 자신의 AWS, Google Cloud, Modal 계정에서 실행한다.
Teleport는 로그인된 Chrome이나 Slack 같은 앱의
세션을 사용자 승인 뒤에 Space로 옮긴다.
README는 Cua Spaces가 maintenance mode이며 새 기능을 개발하지 않는다고 적는다.

Claude Code, Codex, Cursor, Gemini CLI, Cline, Kiro,
OpenClaw는 Cua MCP 서버로 연결하며, 설치 프로그램이 설정을 도와준다.
앱을 실행하려면 macOS 26 이상의 Mac이 필요하고, macOS Space는
Apple silicon의 VM, Linux Space는 Docker나 Podman의 컨테이너로 동작한다.
Windows용 앱은 미리보기 단계다.
로그인 없이도 자기 Mac이나 주소로 추가한 컴퓨터의 Space를 쓸 수 있고,
relay, 공유, 자기 클라우드 계정을 쓰려면 로그인해야 한다.
홈페이지는 Meta, Nous Research, Qwen Code, Factory,
Open Interpreter 등의 프로젝트에서 Cua를 쓴다고 소개한다.

### Teleport

Teleport는 앱의 열린 탭, 프로필, 로그인 상태를 묶어 Mac에서 Space로 옮긴다.
지원 수준은 앱마다 다르다.[^tpdoc]

| 수준       | Space에서 되는 일              | 대상                                                                                             |
| ---------- | ------------------------------ | ------------------------------------------------------------------------------------------------ |
| 전체       | 앱 설치와 로그인 상태 가져오기 | Firefox, Chrome, Slack, Discord, VS Code, Notion, Unity Hub, Steam, WhatsApp(macOS), Claude Code |
| 설치만     | 빈 상태나 파일과 함께 앱 열기  | Blender(x86_64)                                                                                  |
| 지원 안 함 | 이유를 표시하고 비활성화       | 해당 플랫폼용 배포본이 없는 앱 등                                                                |

옮기기 전에 동의 화면이 설치 항목, 파일, 상태 항목을 하나씩 보여 주고,
macOS는 cookie와 로그인 정보를 읽기 전에 Touch ID나 암호를 요구한다.
브라우저의 session cookie, 저장된 암호,
방문 기록은 각각 선택해야 옮겨지며 기본은 꺼져 있다.[^tpdoc]
Chrome의 저장된 암호는 이 방식으로 옮겨도 Space에서 복호화되지 않으므로,
문서는 Keyvault로 가져오는 방법을 안내한다.[^tpdoc]
Space는 앱을 열기 전에 묶음의 SHA-256을 확인한다.

### relay가 볼 수 있는 것

relay는 port forwarding 없이 기기를 연결하며,
자기 Mac이나 직접 접속하는 Space의 트래픽은 거치지 않는다.
relay는 TLS를 종료하므로 지나가는 화면 스트림, 입력,
파일을 읽을 수 있고, Cua는 이를 저장하지 않는다고 밝힌다.
Space 이미지에서는 Teleport 묶음이 해당 Space의
키로 종단 간 암호화되어 relay는 암호문만 전달한다.

### 요금

| 요금제 | 월 결제 가격  | 동시 사용 컴퓨터 | 월 원격 시간   |
| ------ | ------------- | ---------------- | -------------- |
| Free   | 0달러         | 2대              | 20시간         |
| Pro    | 18달러        | 5대              | 200시간        |
| Teams  | 좌석당 30달러 | 좌석당 5대 추가  | 좌석당 200시간 |

연 단위로 결제하면 Pro는 월 15달러, Teams는 좌석당 월 25달러다.
원격 시간은 Cua의 relay를 거쳐 다른 곳에서 컴퓨터를 쓴 시간이다.

### Cua Cloud

Cua Cloud는 Cua가 운영하는 전용 Apple silicon에서 macOS 환경을 제공한다.
각 실행은 고객의 깨끗한 이미지에서 시작하고, 다음 실행 전에 초기화한다.
각 데스크톱은 `cua-driver`를 실행하므로
로컬에서 만든 프롬프트와 스크립트를 그대로 쓴다.
Apple의 macOS 라이선스 때문에 최소 임대 시간은 24시간이다.
접근은 신청제이며, 제품 페이지는 1월에 소수의 팀을 받는다고 안내한다.

### 종료한 이전 서비스와 폐기 패키지

예전의 호스팅 sandbox인 Cua Cloud Fleets는 2026년 10월 18일에 종료됐다.[^ended]
`cua-agent`, `cua-computer`,
`cua-computer-server` 같은 패키지는 더 이상 관리하지 않는다.
특히 `cuabot`은 알려진 보안 문제가 있고 소스가 삭제됐으므로,
README는 실행하지 말고 제거하라고 안내한다.

## 라이선스

| 대상                                    | 라이선스          |
| --------------------------------------- | ----------------- |
| Cua Driver, Lume, Cua SDK, `cua` 명령   | MIT               |
| Cua Spaces, `cua-spacesd`, Cua Keyvault | FSL-1.1-MIT       |
| Cua Driver Bench                        | FSL-1.1-MIT       |
| `cua-som`                               | AGPL-3.0-or-later |
| `cua-perception` 확장의 OmniParser 모델 | AGPL-3.0-only     |

FSL-1.1-MIT 코드는 경쟁 호스팅 서비스를 만드는 용도
외에는 쓸 수 있고, 각 릴리스는 2년 뒤 MIT가 된다.
선택 설치하는 `cua-perception` 확장은 MIT가 아니어서,
재배포하거나 네트워크로 제공하면 AGPL 의무가 생길 수 있다.

## 비평

### 실패를 드러내는 설계

Cua Driver의 문서는 입력이 전달됐다는 것과 적용됐다는 것을 구분한다.
확인하지 못한 결과를 성공으로 보고하지 않고,
지원하지 않는 경로를 이유와 함께 거부한다.
에이전트가 실패한 클릭을 성공으로 믿고 다음 단계로 가는 문제를 줄이는 설계다.
플랫폼별 제한을 상세히 공개한 점도 도입 판단에 도움이 된다.

### 제품 방향의 혼선

README는 Cua Spaces가 maintenance mode라고 밝히지만,
홈페이지는 Spaces를 첫 화면에 내세우고 유료 요금제를 판매한다.
Pro의 만료되는 공유 링크와 90일 감사 기록은 `Coming soon` 상태인데,
새 기능을 개발하지 않는다면 언제 제공할지 알기 어렵다.
이름도 혼란스럽다.
2026년 10월에 종료한 서비스와 새 전용 macOS 서비스가 모두 Cua Cloud이고,
에이전트가 읽도록 만든 `llms.txt`는 여전히 Cua는 컴퓨터를
빌려주지 않으며 Cua Cloud는 종료됐다고 적는다.[^llms]
결제하거나 의존성을 추가하기 전에 어느 설명이 현재 상태인지 확인할 필요가 있다.

### 권한 범위와 보안

이 도구들은 로그인된 앱과 데스크톱 전체를
에이전트에게 맡기므로 결함의 영향이 크다.
Cua Spaces 0.10.0까지의 `teleport_app`은 항목을 골라 요청해도 승인 후 앱의
저장된 세션 전체를 옮겼고, 0.11.0에서 수정됐다.[^teleport]
Windows에서 앱을 `bundle_id`로 허용하면 파일 이름이 같은
다른 프로그램까지 허용하던 문제는 Cua Driver 0.37.0에서 수정됐다.[^bundle]
보안 권고를 공개하고 고친 것은 긍정적이다.
그래도 승인 화면과 허용 목록만 믿기보다 전용 계정과
격리된 환경에서 쓰는 편이 안전하다.

### 로그인 상태를 옮기는 대가

Teleport의 동의 화면과 기본 해제 선택지는 옮길 범위를
사용자가 정하게 한다는 점에서 적절하다.
그러나 session cookie를 옮기면 에이전트가 사용자 계정으로 행동할 수 있고,
Cua의 relay를 거치는 화면과 입력은 relay가 읽을 수 있다.
홈페이지의 “relay도 읽을 수 없다”는 보장은 Space 이미지의 Teleport 묶음에만
해당하며, Space를 원격으로 사용하는 전체 과정에 대한 보장은 아니다.
민감한 계정을 다룬다면 직접 연결을 쓰거나 전용 계정을 만드는 편이 좋다.

### 성능 비교의 조건

234.6 ms는 E2B의 299 ms보다 짧다고 제시되지만,
Cua는 측정한 Mac 안에서 실행했고 E2B는 인터넷 너머의 서비스였다.[^e2b]
E2B API까지의 왕복 시간만 평균 44.8 ms이므로 두 값의
차이에는 네트워크 위치가 섞여 있다.[^e2b]
Cua 쪽은 데스크톱 없이 `cua-spacesd`만 띄운 형태이고,
첫 생성에서 스냅샷(snapshot)을 만드는 13초는 표본에서 뺐다.[^coldstart]
측정 조건과 원자료를 함께 공개한 점은 좋지만,
에이전트가 쓸 데스크톱 이미지의 시작 시간은 직접 재야 한다.

### telemetry 기본값

Hacker News의 LatencyKills는 비슷한 도구를 만든 경험을 말하며
구현을 좋게 평가했지만, telemetry가 기본으로 켜진 점을 비판했다.[^LatencyKills]
제작자 frabonacci는 익명이며 끌 수 있는 방식이고, 스크린샷, 화면 내용,
프롬프트, 입력한 글, 파일 경로는 보내지 않는다고 답했다.[^frabonacci]
Cua Spaces도 익명 사용 데이터를 기본으로 수집하며,
`cua telemetry off`나 `DO_NOT_TRACK=1`로 끌 수 있다고 안내한다.[^pricing]
화면을 다루는 도구인 만큼 도입 전에 이 설정을 확인하는 편이 좋다.

### 감사 기록과 사용 방식

davey2wavey는 에이전트가 업무 시스템을 클릭하고
파일을 고치면 로그는 남지만, 각 결정의 이유를 규정 준수 담당자에게
어떻게 설명할지가 남는다고 지적했다.[^davey2wavey]
조작 기록과 trajectory는 무엇을 했는지 보여 줄 뿐이므로,
승인 근거는 하네스 쪽에서 따로 남겨야 한다.
prashant3210은 혼자 개발할 때 VM은 과하고 커서를 뺏기는 것은 불편해서,
백그라운드 조작이 그 사이의 빈자리를 채운다고 평가했다.[^prashant3210]
alsetmusic은 Lume가 잘 동작했지만, 이제는 감독하면서
에이전트에게 자기 기기를 직접 맡기는 쪽을 택해 쓰지 않는다고 했다.[^alsetmusic]

### macOS 가상화의 라이선스 제약

Lobste.rs에서는 예전 구성 요소인 Lumier를 두고
“Docker 안의 macOS”라는 설명이 오해를 부른다는 비판이 나왔다.
alerque는 macOS가 컨테이너에서 도는 것이 아니라,
macOS 호스트의 VM을 컨테이너 안에서 노출하는 구조라고 지적했다.[^alerque]
muvlon은 Apple이 하드웨어 한 대당 macOS VM을 2개로 제한하며,
Apple silicon에서는 기술적으로도 강제한다고 짚었다.[^muvlon]
Lumier는 지금 폐기 목록에 있지만, VM 수 제한은 Lume로 여러 에이전트를
격리해 돌리려는 사용자에게도 적용되는 조건이다.

### 빠른 변화의 비용

폐기 목록에는 얼마 전까지 핵심이던 에이전트와 컴퓨터 제어 패키지가 들어 있고,
기존 배포물은 레지스트리에 그대로 남는다.
예전 튜토리얼이나 검색 결과를 따라 설치하면
관리되지 않는 패키지를 쓰게 될 수 있다.
Cua를 도입한다면 MIT로 제공되고
단독으로 동작하는 Cua Driver부터 쓰는 방법이 교체 부담이 작다.

---

[^tpdoc]: [Teleport an app](https://cua.ai/docs/spaces/guides/teleport-an-app)

[^coldstart]: [How fast does a Cua Space start on a Mac?](https://cua.ai/benchmarks/spaces-cold-start)

[^e2b]: [Does a Cua Space start faster than an E2B sandbox?](https://cua.ai/benchmarks/spaces-vs-e2b-cold-start)

[^LatencyKills]: <https://news.ycombinator.com/item?id=47936521>

[^frabonacci]: <https://news.ycombinator.com/item?id=47936746>

[^pricing]: [Cua Spaces](https://cua.ai/spaces)

[^davey2wavey]: <https://news.ycombinator.com/item?id=47940680>

[^prashant3210]: <https://news.ycombinator.com/item?id=47945005>

[^alsetmusic]: <https://news.ycombinator.com/item?id=47940922>

[^alerque]: <https://lobste.rs/s/aluo6d/macos_vms_docker_container#c_3kqtgz>

[^muvlon]: <https://lobste.rs/s/aluo6d/macos_vms_docker_container#c_xv4gbi>

[^ended]: [Migrate from Cua Cloud and deprecated packages](https://cua.ai/docs/cua-sdk/guides/cua-cloud-ended)

[^llms]: [Cua](https://cua.ai/llms.txt)

[^teleport]: [Teleport: teleport_app ignores the caller's item selection, so an approved request delivers the app's whole stored session](https://github.com/trycua/cua/security/advisories/GHSA-5cjh-q5qq-72f7)

[^bundle]: [Windows bounded mode: a bundle_id grant also allows any program with the same file name](https://github.com/trycua/cua/security/advisories/GHSA-f42q-9h29-hw57)
