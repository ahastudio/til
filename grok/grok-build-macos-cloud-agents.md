# Grok Build macOS Cloud Agents

트윗: [We gave Grok Build a Mac. Cloud Agents can now run in parallel across every OS.](https://twitter.com/build/status/2133990381687918854)

## 목차

- [요약](#요약)
  - [발표의 경위](#발표의-경위)
  - [macOS Cloud Agents](#macos-cloud-agents)
  - [Android와 nested virtualization](#android와-nested-virtualization)
  - [Project와 조정 에이전트](#project와-조정-에이전트)
  - [시작하는 방법과 요금](#시작하는-방법과-요금)
- [분석](#분석)
  - [막혀 있던 곳은 iOS 빌드의 기계였다](#막혀-있던-곳은-ios-빌드의-기계였다)
  - [OS마다 맡는 일이 다르다](#os마다-맡는-일이-다르다)
  - [macOS 환경은 Linux와 설정 방식이 갈린다](#macos-환경은-linux와-설정-방식이-갈린다)
  - [빌드와 에이전트의 수명이 따로 움직인다](#빌드와-에이전트의-수명이-따로-움직인다)
  - [시뮬레이터 시험에는 서명이 필요 없다](#시뮬레이터-시험에는-서명이-필요-없다)
- [비평](#비평)
  - [“모든 OS”와 “다른 Apple 플랫폼”은 베타 문서의 범위와 다르다](#모든-os와-다른-apple-플랫폼은-베타-문서의-범위와-다르다)
  - [베타의 제약이 실제 팀에게는 크다](#베타의-제약이-실제-팀에게는-크다)
  - [앱 스토어 제출 경로와 요금 조건이 설명되지 않는다](#앱-스토어-제출-경로와-요금-조건이-설명되지-않는다)
  - [비용과 속도의 수치가 없다](#비용과-속도의-수치가-없다)
  - [어떤 모델이 이 에이전트를 움직이는지 말하지 않는다](#어떤-모델이-이-에이전트를-움직이는지-말하지-않는다)
- [인사이트](#인사이트)
  - [검증 산출물이 PR의 형식이 된다](#검증-산출물이-pr의-형식이-된다)
  - [환경 설정이 에이전트 도입의 실제 작업이 된다](#환경-설정이-에이전트-도입의-실제-작업이-된다)
  - [하나의 지시가 여러 기계에 나뉘는 구조가 시작되었다](#하나의-지시가-여러-기계에-나뉘는-구조가-시작되었다)
  - [모바일 팀의 첫 시험은 작은 앱 하나여야 한다](#모바일-팀의-첫-시험은-작은-앱-하나여야-한다)

## 요약

### 발표의 경위

Grok Build의 공식 계정 `@build`가 2026년 12월 19일에 올린 트윗이다.
조회수는 560만으로 표시된다.
본문은 Grok Build에 Mac을 줬다는 선언으로 시작해,
Cloud Agents가 모든 OS에서 병렬로 돌고 Xcode로 iOS 앱을 빌드하고
Simulator에서 시험하며 PR에 붙일 시연을 녹화한다고 말한다.
같은 계정의 이어진 답글은 Linux VM이 Android 에뮬레이터용 nested
virtualization을 지원한다고 덧붙이고 발표문으로 연결한다.[^reply]

트윗이 가리키는 발표문은 12월 17일에 Grok 사이트 뉴스로 올라온 글이다.
제목은 “Grok Build adds Mac VMs and Android emulator support”이고
읽는 데 2분 걸린다고 표시된다.[^notice]
글은 두 가지 업그레이드를 알린다.
하나는 macOS 가상 머신(VM)이 베타로 들어온 것이고,
다른 하나는 Linux Cloud Agents가 nested virtualization으로
Android 에뮬레이터를 돌리게 된 것이다.[^notice]
모바일 개발은 오늘부터 모든 사용자에게 베타로 열렸다고 한다.[^notice]

디지털포커스는 12월 21일에 Apple Insider를 옮겨 이 기능을 보도했다.[^df]
기사는 클라우드 Mac의 성능을 M4 Pro급, 메모리 20GB로 소개하고
iPadOS와 watchOS 앱도 같은 환경에서 빌드할 수 있다고 적는다.[^df]
에이전트만 쓸 때는 Apple 개발자 계정이 필요 없고, 사람이 가상 데스크톱을
직접 조작할 수도 있지만 지연이 커서 짧은 앱 시험에 맞는다고 한다.[^df]

트윗 아래에는 한 사용자가 Grok 4.8이 Opus 5.5만큼 좋아지거나 자신의
Claude나 Codex 구독을 쓸 수 있게 되면 쓰겠다고 남긴 답글이 있다.[^wilke]

### macOS Cloud Agents

각 macOS 에이전트는 자기 가상 머신 하나를 쓴다.[^macos]
기계는 Apple silicon 위의 macOS 26 Tahoe이고,
Xcode 27.2가 기본이며 Xcode 26.6도 함께 설치되어 있다.[^macos]
iOS 시뮬레이터는 들어 있지만 watchOS, tvOS,
visionOS 런타임은 미리 깔려 있지 않다.[^macos]
도구로는 Homebrew, Node.js(pnpm과 Yarn 포함),
Python(uv 포함), Ruby(CocoaPods 포함), Go, Rust, Java, mise,
Git LFS가 있고 GNU 도구는 `g` 접두사를 붙여 쓴다.[^macos]
저장소는 `/agent/repos/<repo>`에 놓인다.[^macos]

발표문은 에이전트가 앱을 빌드하고 Simulator에서 변경을
시험한 뒤 스크린샷과 녹화를 붙여 PR을 돌려준다고 말한다.[^notice]
문서가 밝힌 기능 지원 범위는 다음과 같다.[^macos]

| 기능                              | macOS 지원 | 비고                                       |
| --------------------------------- | ---------- | ------------------------------------------ |
| 컴퓨터 사용(computer use)         | 지원       |                                            |
| 원격 데스크톱 조종                | 지원       |                                            |
| 공유 터미널 세션                  | 지원       | 에이전트가 잠들면 세션이 끝난다            |
| `.cursor/hooks.json`의 훅         | 지원       | bash에서 실행된다                          |
| 규칙과 스킬                       | 지원       |                                            |
| 포크                              | 아직 없음  | 새 기계에서 시작하며 원본 파일이 없다      |
| 스냅샷, Dockerfile, 사용자 이미지 | 아직 없음  | `baseInstall`과 `install`을 쓴다           |
| Docker와 nested virtualization    | 아직 없음  | Linux 환경을 쓴다                          |
| HTTP 비밀 값과 추가 CA 인증서     | 아직 없음  | 일반 비밀 값을 쓴다                        |
| AWS IAM 역할                      | 아직 없음  | 역할이 적용되면 에이전트가 시작되지 않는다 |
| 서명된 커밋                       | 아직 없음  | 서명을 요구하는 저장소에 푸시하면 실패한다 |

### Android와 nested virtualization

Android 에뮬레이터는 macOS가 아니라 Linux 환경에서 돈다.
환경에서 nested virtualization을 켜면 에이전트의 사용자가
`sudo` 없이 `/dev/kvm`을 읽고 쓸 수 있다.[^nested]
Android SDK, 에뮬레이터, 시스템 이미지는 사용자가
`baseInstall` 스크립트에서 버전을 고정해 설치한다.[^mobile]
문서의 예시는 API 35 시스템 이미지로 AVD를 만들고
`-no-window` 옵션으로 창 없이 에뮬레이터를 띄운다.[^mobile]
에뮬레이터를 처음 켜는 데는 몇 분이 걸릴 수 있다.[^mobile]

nested virtualization은 Android 에뮬레이터 말고도 QEMU,
Firecracker microVM, Kata Containers 같은 도구에 쓰인다.[^notice]
Windows 환경에서는 WSL 2와 그 안의 Docker를 돌릴 수 있다.[^nested]
단 Windows 에이전트는 VM 안에서 VM을 또 돌릴 수 없어
Android 에뮬레이터가 시작되지 않는다.[^nested]
빌드, lint, JVM 단위 시험은 nested virtualization 없이도 돈다.[^nested]

### Project와 조정 에이전트

발표문은 한 번의 지시를 여러 기계로 나누는 흐름을 그린다.
휴대폰이나 Slack 스레드, Linear 이슈,
GitHub 이슈에서 Project를 시작하면 조정 에이전트가 일을 계획해 macOS,
Linux, Windows의 Cloud Agents에 나눠 맡긴다.[^notice]
Slack과 Linear에서는 `@Build`를 불러 일을 시작할 수 있다.[^notice]
예로 든 일은 iOS, Android, Windows에 걸친 결제 화면 구현이고, 돌아오는 것은
각 변경이 에뮬레이터에서 돌아가는 스크린샷과 녹화가 붙은 PR이다.[^notice]

### 시작하는 방법과 요금

macOS 에이전트는 Agents Window에서 시작한다.[^macos]
새 에이전트에서 저장소를 고르고 브랜치 옆 메뉴의 Run on을 Cloud로 바꾼 뒤,
기본값 Ubuntu로 표시된 OS 버튼에서 macOS를 고른다.[^macos]
저장소에 환경이 없으면 설치 스크립트가 없는 macOS 환경이 만들어진다.[^macos]
Cloud Agents를 포함하는 요금제와,
저장소에서 일하려면 연결된 저장소 제공자가 필요하다.[^macos]
문서는 베타 동안 Cloud Agents를 포함한 모든 요금제에서 추가 비용이 없고
공정 사용과 용량 제한이 적용된다고 적는다.[^macos]
요금제별 포함 범위는
[Grok 요금제와 사용량](grok-subscription.md)에 정리되어 있다.

## 분석

### 막혀 있던 곳은 iOS 빌드의 기계였다

Linux 컨테이너가 주력인 클라우드 에이전트는
Xcode가 필요한 iOS 개발을 다룰 수 없었다.
이 발표는 에이전트마다 자기 macOS VM을 주어 그 칸을 메운다.
Android는 Linux 위에서 이미 돌릴 수 있었던 일에 에뮬레이터라는
검증 수단을 더한 것이고, iOS는 기계 자체가 새로 생긴 것이다.
환경 설정에서는 Xcode 버전을 16.4, 26.6,
27.1, 27.2 중에서 고정할 수 있다.[^mobile]
이미지에 없는 버전을 고정하면 빌드가 iOS 시뮬레이터 런타임과
함께 설치하고, 이때 Apple ID는 필요 없다.[^macos]
다만 이미지의 macOS 주 버전보다 낮은 주 버전의 Xcode는
`xcodebuild`와 `xcrun`으로만 쓸 수 있고 앱은 열리지 않는다.[^macos]
사용자의 스크립트가 Apple에서 Xcode를 내려받을 수는 없는데,
내려받기에 Apple ID가 필요하기 때문이다.[^macos]

### OS마다 맡는 일이 다르다

“모든 OS에서 병렬”이라는 말은 같은 일을 세 기계에서 한다는 뜻이 아니다.
일을 맡는 환경이 OS마다 다르다.

| 대상                     | 필요한 환경  | 설정                         |
| ------------------------ | ------------ | ---------------------------- |
| iOS                      | macOS 환경   | `"platform": "macos"`        |
| Android 빌드와 단위 시험 | Linux 환경   | 기본값                       |
| Android 에뮬레이터       | Linux 환경   | `"virtualization": "nested"` |
| Windows 앱               | Windows 환경 | `"platform": "windows"`      |

이 표는 모바일 개발 안내가 정리한 대응 관계를 옮긴 것이다.[^mobile]
조정 에이전트가 이 셋을 하나의 계획으로 묶는다는 것이 발표의 주장이고,
각 기계는 서로의 파일 시스템을 공유하지 않는다.
macOS 에이전트에서는 Docker와 nested virtualization이 되지 않으므로
iOS 작업과 에뮬레이터 작업은 같은 에이전트 안에서 이어지지 않는다.[^macos]

### macOS 환경은 Linux와 설정 방식이 갈린다

macOS 환경은 Linux 환경과 같은 빌드와 비밀 값 체계를
쓰되 `platform` 설정으로 OS를 고른다.[^macos]
Dockerfile, 이미지, 스냅샷은 쓸 수 없어서 `build`,
`image`, `snapshot`을 설정에 넣으면 오류가 난다.[^macos]
대신 `baseInstall`이 Dockerfile 자리를 맡고
`install`이 의존성 설치를 맡는다.[^macos]
`shell`도 넣지 않아야 하며 `"powershell"`은 허용되지 않는다.[^macos]

명령은 `/bin/bash`에서 돌고, 이는 bash 3.2다.
`mapfile`, 연관 배열, `${var,,}`가 없고 `|&` 대신 `2>&1 |`를 써야 한다.[^macos]
로그인 셸은 zsh여서 설치 프로그램이 `~/.zshrc`와
`~/.zprofile`에 적는 `PATH`를 스크립트가 읽지 못한다.[^macos]
기본 도구는 BSD 버전이라 `sed -i`에는 접미사 인자가 필요하고,
GNU 버전은 `gsed`, `gdate`처럼 접두사를 붙여 쓴다.[^macos]
패키지는 `sudo` 없이 `brew install`로 설치하고 `.pkg`나 `/Library` 아래
쓰기에만 `sudo`를 쓰며, `sudo`는 비밀번호를 묻지 않는다.[^macos]
설정 파일의 위치가 `.cursor/environment.json`이라는
점은 이 제품이 Cursor에서 이어진 것임을 보여 준다.

### 빌드와 에이전트의 수명이 따로 움직인다

macOS 빌드는 Grok Build의 macOS 이미지에서 시작해 저장소를 내려받고,
고정한 Xcode를 기본으로 만든 뒤 `baseInstall`과
`install`을 차례로 실행하고 디스크를 저장한다.[^macos]
첫 빌드가 성공하기 전에는 에이전트가 시작할 때마다 `install`을 돌리고,
이 단계가 90분을 넘으면 시작이 실패한다.[^macos]
빌드 안에서는 `baseInstall`과 `install`이 설치 제한 시간을 나눠 쓰고,
그 값은 5분에서 300분까지 조절하며 기본은 90분이다.[^macos]
macOS 환경은 증분 빌드 없이 항상 전체 빌드를 한다.[^macos]

에이전트의 수명은 이와 별개다.
에이전트가 잠들면 기계는 파일을 유지하지만
메모리는 잃고, 프로세스와 터미널 세션은 끝난다.[^macos]
개발 서버를 다시 켜거나 `terminals`에 넣어 에이전트가
시작할 때마다 함께 뜨게 해야 한다.[^macos]
macOS 에이전트의 기계는 최대 7일만 돌아간다.[^macos]
nested virtualization도 같은 원칙이어서, 이미 돌고 있는 에이전트는 설정을
바꿔도 새 기능을 얻지 못하고 새로 시작한 에이전트만 얻는다.[^nested]

### 시뮬레이터 시험에는 서명이 필요 없다

Simulator용 빌드는 Apple 계정도 서명도 필요 없고,
`CODE_SIGNING_ALLOWED=NO`를 붙인 `xcodebuild`로 빌드와 시험을 한다.[^mobile]
문서의 예시는 `xcrun simctl`로 기기를 켜고 앱을 설치해 실행하는 순서다.[^mobile]
에이전트의 데스크톱을 열어 시뮬레이터를 지켜볼 수도 있다.[^mobile]
이 범위가 발표의 “Apple 계정 없이”라는 말이 성립하는 영역이다.
실기기에 올리거나 앱 스토어에 보내는 일은 서명이 필요한 다른 영역이다.

## 비평

### “모든 OS”와 “다른 Apple 플랫폼”은 베타 문서의 범위와 다르다

발표문은 같은 환경이 iPadOS와 watchOS 앱도 다룬다고 말한다.[^notice]
문서는 iOS 시뮬레이터가 깔려 있고 watchOS, tvOS,
visionOS 런타임은 미리 설치되어 있지 않다고 적는다.[^macos]
런타임은 계정 없이 내려받을 수 있지만 하나에 수 GB다.[^macos]
트윗의 “모든 OS에서 병렬”도 Android 에뮬레이터는 Linux,
iOS는 macOS로 갈린다는 설명과 함께 읽어야 정확하다.
더구나 Windows 에이전트에서는 Android 에뮬레이터가 시작되지 않는다.[^nested]

### 베타의 제약이 실제 팀에게는 크다

문서가 적는 macOS Cloud Agents의 제약은 다음과 같다.
Privacy Mode, 고객 관리 암호화 키(CMEK),
전용 배포를 쓰는 팀은 아직 macOS 에이전트를 돌릴 수 없다.[^macos]
Git은 GitHub, Origin, Bitbucket Cloud만 지원하고
한 에이전트의 저장소가 모두 같은 호스트에 있어야 한다.[^macos]
GitLab, Azure DevOps, GitHub Enterprise Server,
Bitbucket Data Center는 아직 안 된다.[^macos]
서명된 커밋을 요구하는 저장소에 대한 푸시는 실패하고,
포크와 스냅샷도 아직 없다.[^macos]
모든 Mac이 사용 중이면 빌드는 실패하지 않고 빈 Mac을 기다리지만,
에이전트의 시작은 “No capacity is available for
this machine type” 오류로 끝날 수 있다.[^macos]
nested virtualization이 필요한 VM도 해당 기계가 비어 있지 않으면
시작이 실패할 수 있다.[^nested]

### 앱 스토어 제출 경로와 요금 조건이 설명되지 않는다

Apple은 App Store Connect 업로드를 Mac의 Xcode로 하도록 요구한다.
기사는 클라우드 macOS가 이 조건을 채울 수 있을지, 클라우드 Xcode에 Apple
계정으로 로그인할 수 있게 해 줄지를 문서가 설명하지 않는다고 지적한다.[^df]
프로젝트는 Git으로 관리되므로 내려받아 로컬에서 올리는 길이 남지만,
최종 업로드는 결국 Mac의 Xcode를 거칠 가능성이 크다고 본다.[^df]
요금도 어긋난다.
기사는 이 기능에 월 $30의 Grok Premium이 필요하다고 쓰지만,
문서는 베타 동안 모든 요금제에서 추가 비용이 없다고 적는다.[^df][^macos]

### 비용과 속도의 수치가 없다

베타 동안은 Cloud Agents를 포함한 모든 요금제에서 추가 비용 없이 쓰고
공정 사용과 용량 제한이 적용된다고 한다.[^macos]
가격과 한도는 바뀔 수 있다고도 적는다.[^macos]
발표문은 기계의 시작 시간, 첫 빌드 시간,
병렬로 돌릴 수 있는 대수를 밝히지 않는다.
빌드의 설치 단계에는 기본 90분의 제한이 있어 앱의
규모가 크면 이 숫자가 중요해진다.[^macos]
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

### 모바일 팀의 첫 시험은 작은 앱 하나여야 한다

서명 없는 시뮬레이터 시험, 포크와 스냅샷이 없는 환경, 첫 빌드가 성공하기 전에
매번 도는 `install`, 7일 수명이 겹치면 처음부터 큰 앱을 올리는 것은 손해가 크다.
작은 앱 하나로 `install`을 90분 한도 안에 끝내고
시뮬레이터 시험이 녹화까지 남는지부터 봐야 한다.
그 단계가 통과하면 그다음 질문은 실기기 서명과 앱 스토어 업로드를
어느 기계가 맡느냐이며, 공식 문서에서 가장 비어 있는 부분이다.

---

[^reply]: Twitter, [Plus, Linux VMs now support nested virtualization for Android emulators.](https://twitter.com/build/status/2133990382908453180), 2026-12-19

[^notice]: Grok, [Grok Build adds Mac VMs and Android emulator support](https://grok.com/news/grok-build-adds-mac-vms), 2026-12-17

[^df]: 디지털포커스, [그록 빌드, 클라우드 맥에서 아이폰 앱 빌드 가능](https://www.digitalfocus.news/news/articleView.html?idxno=26636), 2026-12-21

[^wilke]: Twitter, [Jonathan Wilke의 답글](https://twitter.com/jonathan_wilke/status/2133994602072047810), 2026-12-19

[^macos]: SpaceXSI Docs, [macOS Cloud Agents](https://docs.grok.com/build/agents-window/cloud-agent/macos), 2026-12-20

[^mobile]: SpaceXSI Docs, [Get started with mobile development](https://docs.grok.com/build/agents-window/cloud-agent/mobile-development), 2026-12-17

[^nested]: SpaceXSI Docs, [Nested virtualization](https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization), 2026-12-17
