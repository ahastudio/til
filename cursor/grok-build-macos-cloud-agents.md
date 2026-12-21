# Grok Build macOS Cloud Agents

트윗: [We gave Grok Build a Mac. Cloud Agents can now run in parallel across every OS.](https://twitter.com/build/status/2133990381687918854)

## 요약

Grok Build의 공식 계정 `@build`가 2026년 12월 19일에 올린 트윗이다.
조회수는 560만으로 표시된다.
본문은 Grok Build에 Mac을 줬다는 선언으로 시작해,
Cloud Agents가 모든 OS에서 병렬로 돌고 Xcode로 iOS 앱을 빌드하고
Simulator에서 시험하며 PR에 붙일 시연을 녹화한다고 말한다.
같은 계정의 이어진 답글은 Linux VM이 Android 에뮬레이터용 nested
virtualization을 지원한다고 덧붙이고 발표문으로 연결한다.[^reply]

트윗이 가리키는 발표문은 12월 17일에 Grok 사이트 뉴스로 올라온 글이다.
macOS 가상 머신(VM)은 베타이고, 각 VM에는 Xcode와 iOS Simulator가 미리 깔려
있으며 Simulator 실행에는 Apple 계정도 서명도 필요 없다고 한다.[^notice]
에이전트는 앱을 빌드하고 Simulator에서 변경을
시험한 뒤 스크린샷과 녹화를 붙여 PR을 돌려준다.[^notice]
Linux에서는 nested virtualization으로 Android 에뮬레이터를
하드웨어 가속으로 돌리고, QEMU, Firecracker,
Kata Containers 같은 다른 VM 도구도 쓸 수 있다.[^notice]
휴대폰이나 Slack, Linear, GitHub 이슈에서 Project를 시작하면 조정 에이전트가
일을 계획해 macOS, Linux, Windows의 Cloud Agents에 나눠 맡긴다.[^notice]
모바일 개발은 오늘부터 모든 사용자에게 베타로 열렸다고 한다.[^notice]

트윗 아래에는 한 사용자가 Grok 4.8이 Opus 5.5만큼 좋아지거나 자신의
Claude나 Codex 구독을 쓸 수 있게 되면 쓰겠다고 남긴 답글이 있다.[^wilke]

## 분석

### 막혀 있던 곳은 iOS 빌드의 기계였다

Linux 컨테이너가 주력인 클라우드 에이전트는
Xcode가 필요한 iOS 개발을 다룰 수 없었다.
이 발표는 에이전트마다 자기 macOS VM을 주어 그 칸을 메운다.
기계는 Apple silicon의 macOS 26 Tahoe이고,
Xcode 27.2가 기본이며 26.6도 깔려 있다.[^macos]
환경 설정에서 Xcode 버전을 16.4, 26.6,
27.1, 27.2 중에서 고정할 수 있다.[^mobile]
Simulator용 빌드는 `CODE_SIGNING_ALLOWED=NO`로 서명 없이 돌린다.[^mobile]

### Android는 별도 VM이 아니라 Linux 위의 VM으로 푼다

Android 에뮬레이터는 macOS가 아니라 Linux 환경에서 돈다.
환경에 nested virtualization을 켜면 에이전트가 `/dev/kvm`을 쓸 수 있고,
Android SDK는 사용자가 `baseInstall` 스크립트로
버전을 고정해 설치한다.[^nested][^mobile]
빌드와 lint, JVM 단위 시험에는 nested virtualization이 필요 없고
에뮬레이터를 돌릴 때만 필요하다.[^nested]
Windows 에이전트는 WSL 2와 Docker는 돌릴 수 있지만
그 안에서 Android 에뮬레이터는 시작되지 않는다.[^nested]
그래서 “모든 OS”는 OS마다 맡는 일이 다르다는 뜻이다.
iOS는 macOS, Android는 Linux, Windows 앱은 Windows가 맡는다.

### 환경 설정이 OS별로 갈라진다

macOS 환경은 Linux 환경과 같은 빌드와 비밀 값 체계를
쓰되 `platform` 설정으로 OS를 고른다.[^macos]
Dockerfile, 이미지, 스냅샷은 macOS에서 쓸 수 없고
`baseInstall`과 `install`에 설정을 적어야 한다.[^macos]
명령은 bash 3.2에서 돌기 때문에 `mapfile`이나 연관 배열 같은
Linux 스크립트의 문법이 통하지 않는다.[^macos]
설정 파일의 위치가 `.cursor/environment.json`이라는
점은 이 제품이 Cursor에서 이어진 것임을 보여 준다.

## 비평

### “모든 OS”와 “다른 Apple 플랫폼”은 베타 문서의 범위와 다르다

발표문은 같은 환경이 iPadOS와 watchOS 앱도 다룬다고 말한다.[^notice]
문서는 iOS 시뮬레이터가 깔려 있고 watchOS, tvOS,
visionOS 런타임은 미리 설치되어 있지 않다고 적는다.[^macos]
런타임은 계정 없이 내려받을 수 있지만 하나에 수 GB다.[^macos]
트윗의 “모든 OS에서 병렬”도 Android 에뮬레이터는 Linux,
iOS는 macOS로 갈린다는 설명과 함께 읽어야 정확하다.

### 베타의 제약이 실제 팀에게는 크다

문서가 적는 macOS Cloud Agents의 제약은 다음과 같다.
Privacy Mode, 고객 관리 암호화 키(CMEK),
전용 배포를 쓰는 팀은 아직 macOS 에이전트를 돌릴 수 없다.[^macos]
Git은 GitHub, Origin, Bitbucket Cloud만 지원하고
한 에이전트의 저장소가 모두 같은 호스트에 있어야 한다.[^macos]
GitLab, Azure DevOps, GitHub Enterprise Server는 아직 안 된다.[^macos]
서명된 커밋을 요구하는 저장소에 대한 푸시는 실패하고,
포크와 스냅샷도 아직 없다.[^macos]
에이전트가 잠들면 파일은 남지만 프로세스와 터미널 세션은 끝나고,
macOS 에이전트의 기계는 최대 7일만 돌아간다.[^macos]
모든 Mac이 사용 중이면 빌드는 실패하지 않고 빈 Mac을 기다린다.[^macos]

### 비용과 속도의 수치가 없다

베타 동안은 Cloud Agents를 포함한 모든 요금제에서 추가 비용 없이 쓰고
공정 사용과 용량 제한이 적용된다고 한다.[^macos]
가격과 한도는 바뀔 수 있다고도 적는다.[^macos]
발표문은 기계의 시작 시간, 첫 빌드 시간,
병렬로 돌릴 수 있는 대수를 밝히지 않는다.
빌드의 설치 단계에는 기본 90분(5분에서 300분까지 조절)의
제한이 있어 앱의 규모가 크면 이 숫자가 중요해진다.[^macos]
“여러 기계와 엔지니어가 하던 일을 하나의 기기와
에이전트 떼가 한다”는 주장은 측정 없이 서술이다.

### 어떤 모델이 이 에이전트를 움직이는지 말하지 않는다

트윗 아래의 답글은 모델의 품질과 구독의 선택권을 묻는다.[^wilke]
발표문도 문서도 에이전트에 쓰는
모델이나 다른 구독의 사용 가능 여부를 다루지 않는다.
모바일 개발처럼 시험과 수정이 길게 이어지는 일에서는 모델의
품질이 결과를 가르므로 이 정보의 빈칸은 도입 판단에 영향을 준다.

## 인사이트

### 검증 산출물이 PR의 형식이 된다

에이전트가 PR에 스크린샷과 녹화를 붙여 돌려주는 방식은
리뷰어가 코드를 읽기 전에 결과를 눈으로 보게 한다.
에이전트 코드의
[검토 병목](../agentic-coding/ai-coding-agents-review-bottleneck.md)을
줄이는 방법이다.
다만 녹화는 에이전트가 고른 장면이어서 그 장면에 없는 경로는 보여 주지 못한다.
리뷰어는 영상과 함께 어떤 시험이 돌았는지의 목록을 봐야 한다.

### 환경 설정이 에이전트 도입의 실제 작업이 된다

OS마다 설정이 다르다.
macOS는 `install`과 bash 3.2,
Android는 `baseInstall`과 고정한 SDK, Windows는 Windows 환경이다.
에이전트의 능력이 같아도 세 가지 환경을 유지하는 일은 팀의 몫이다.
설정 파일이 저장소에 들어가면 그 변경도 코드와 함께 리뷰해야 한다.
도입이 빨리 끝나는지는 에이전트가 아니라 이 설정을
얼마나 일찍 안정시키느냐에 달려 있다.

### 하나의 지시가 여러 기계에 나뉘는 구조가 시작되었다

Project의 조정 에이전트가 계획을 세워 OS별 에이전트에게 나누는
모양은 한 요청이 서로 다른 기계 위의 결과 세 개로 돌아온다는 뜻이다.
이제 병합 전에 따져야 할 것은 한 기계의 시험 통과가 아니라 iOS,
Android, 웹이 서로 어긋나지 않는지다.
이 정합성을 누가 맡는지는 발표문에 적혀 있지 않고, 조정 에이전트가
계획에서 어디까지 책임지는지가 앞으로 가장 먼저 드러날 문제다.

---

[^reply]: Twitter, [Plus, Linux VMs now support nested virtualization for Android emulators.](https://twitter.com/build/status/2133990382908453180), 2026-12-19

[^notice]: Grok, [Grok Build adds Mac VMs and Android emulator support](https://grok.com/news/grok-build-adds-mac-vms), 2026-12-17

[^wilke]: Twitter, [Jonathan Wilke의 답글](https://twitter.com/jonathan_wilke/status/2133994602072047810), 2026-12-19

[^macos]: SpaceXSI Docs, [macOS Cloud Agents](https://docs.grok.com/build/agents-window/cloud-agent/macos)

[^mobile]: SpaceXSI Docs, [Get started with mobile development](https://docs.grok.com/build/agents-window/cloud-agent/mobile-development)

[^nested]: SpaceXSI Docs, [Nested virtualization](https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization)
