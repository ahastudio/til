# wasmdroid

<https://wasmdroid.dev/>

<https://github.com/Aditya1404Sal/wasmdroid>

HN 토론: <https://news.ycombinator.com/item?id=50792971> (306점, 66개 댓글)

GN 토론: <https://news.hada.io/topic?id=38548>

## 목차

- [소개](#소개)
- [동작 구조](#동작-구조)
  - [커널과 사용자 프로그램](#커널과-사용자-프로그램)
  - [그래픽, 저장, 네트워크](#그래픽-저장-네트워크)
  - [제약](#제약)
  - [빌드와 배포](#빌드와-배포)
  - [라이선스](#라이선스)
- [분석](#분석)
  - [개발과 테스트에 쓸 수 있는가](#개발과-테스트에-쓸-수-있는가)
  - [코드가 이미 가진 자동화 접점](#코드가-이미-가진-자동화-접점)
  - [스냅샷이 만드는 재현성](#스냅샷이-만드는-재현성)
  - [기존 도구와의 위치 비교](#기존-도구와의-위치-비교)
- [비평](#비평)
  - [성능 수치가 없는 채로 테스트 도구가 될 수 없다](#성능-수치가-없는-채로-테스트-도구가-될-수-없다)
  - [호스팅된 데모와 자체 호스팅은 다른 제품이다](#호스팅된-데모와-자체-호스팅은-다른-제품이다)
  - [GPU 호환성이 도달 범위를 정한다](#gpu-호환성이-도달-범위를-정한다)
  - [LineageOS는 실제 앱 환경의 대리인이 아니다](#lineageos는-실제-앱-환경의-대리인이-아니다)
- [인사이트](#인사이트)
  - [링크가 재현 환경이 된다](#링크가-재현-환경이-된다)
  - [테스트의 병목은 에뮬레이터가 아니라 연결 규약이다](#테스트의-병목은-에뮬레이터가-아니라-연결-규약이다)
  - [Android 보존이 두 번째 용도다](#android-보존이-두-번째-용도다)
  - [비용 구조가 서버에서 방문자 쪽으로 옮겨 간다](#비용-구조가-서버에서-방문자-쪽으로-옮겨-간다)

## 소개

wasmdroid는 Android 17(LineageOS 24)을 브라우저 탭 안에서 돌리는 프로젝트다.
설치도 클라우드 폰도 없이 페이지를 열고
APK를 끌어다 놓으면 앱이 실행된다고 소개한다.
Aditya Salunkhe가 만들었고 저장소는 MIT 라이선스다.
기반은 Pooya Parsa(pi0)의 [unkernel](../webassembly/unkernel.md)이다.
unkernel은 실제 Linux 커널을 WebAssembly로 컴파일한 프로젝트이고,
wasmdroid는 그 위에 Android용 커널 변형과 페이지를 얹은 것이다.

사이트 자체는 JavaScript로 그려지는 화면이다.
데모는 사람 확인(Cloudflare Turnstile)을 통과해야 내려받기가 시작된다.
README는 “페이지를 열고 APK를 끌어다 놓는다”는 흐름과,
설치된 폰이 이미 부팅된 상태의 스냅샷에서 복원된다는 점을 함께 설명한다.

저장소에는 `worker/`(비공개 버킷을 서빙하는 Cloudflare Worker),
`site/`(페이지 빌드), `local/`(Worker, 버킷,
Turnstile을 흉내 내는 로컬 서버), `deploy/`(R2 업로드와 배포 스크립트)가 있다.
Android 포트 본체는 `unkernel` 서브모듈의 `wasmdroid/v3` 브랜치에 있다.

## 동작 구조

### 커널과 사용자 프로그램

unkernel은 Linux 커널을 하나의 wasm 모듈로 만든 것이어서 시스템 호출,
스케줄러, 메모리 관리는 에뮬레이션이 아니라 컴파일된 커널 코드다.
Android용으로는 binder, BPF, 터치스크린을 갖춘 커널 변형을 쓴다.
LineageOS 24의 arm64 코드는 unkernel의 arm64 에뮬레이터 위에서 돌고,
이 에뮬레이터의 JIT(just-in-time compiler)이 실행 중에
코드를 WebAssembly로 번역한다.
CPU는 4개 또는 8개이고, 하나의 메모리를 공유한다.

따라서 Android 앱은 다시 컴파일되지 않는다.
수정하지 않은 arm64 바이너리가 에뮬레이션된 CPU에서 그대로 돈다.
HN에서 lxgr가 “Android 사용자 영역도 WebAssembly로 컴파일된 것인가,
아니면 커널만인가”라고 물었는데,[^lxgr] README의 답은 후자다.
커널은 wasm으로 컴파일되고 사용자 영역은 에뮬레이션된다.

### 그래픽, 저장, 네트워크

Android는 Mesa의 virgl 드라이버로 OpenGL ES를 그린다.
wasm으로 컴파일된 virglrenderer가 그 그리기 명령을 WebGL2에서 재생한다.
그래서 GPU가 WebGL2를 제대로 지원하지 않으면 실행되지 않는다.

폰은 이미 부팅된 상태의 스냅샷에서 복원된다.
콜드 부팅은 약 1분이 걸린다고 한다.
시작 버튼을 누르기 전에 스냅샷과 900MB 시스템 이미지 중 복원 직후에 읽는
부분을 합쳐 약 620MB를 내려받고, 나머지는 시작 뒤에 스트리밍된다.
모든 파일은 브라우저의 OPFS에 저장되고
SHA-256으로 검증되어, 다음 방문에는 내려받을 것이 없다.

네트워크는 Wisp(WebSocket 위의 TCP) 프로토콜로 작은 프록시 서버에 연결된다.
프록시는 사람 확인을 통과한 방문자의 연결만 받고,
방문자별 제한과 UDP 차단, 공개 주소의 웹 포트만 열어 주는 방화벽을 둔다.

### 제약

| 항목     | 내용                                                      |
| -------- | --------------------------------------------------------- |
| 브라우저 | 컴퓨터의 Chrome·Edge, 또는 Android 폰의 Chrome(JSPI 필요) |
| 메모리   | 탭 하나가 CPU 4개 기준 약 3GB                             |
| 기기     | iPhone과 iPad는 아직 없음                                 |
| 네트워크 | 웹 포트의 TCP만, 방문자당 최대 1MB/s, UDP 없음            |
| 앱       | arm64 앱만                                                |
| 이미지   | LineageOS와 F-Droid 앱 7개                                |

### 빌드와 배포

사이트는 환경 변수로 받는 입력을 조립해 만든다.
입력은 Android 커널 번들(`android-wasmdroid.wasm`)과 그 SHA-256, 이미지 폴더
(`android.erofs`와 `android.id`), 기본 커널 번들, distros 폴더, GL 빌드다.
해시는 `site/android-kernel.sha256`에 적힌 값이 기본이다.
인터넷은 `KW_WISP`에 Wisp 서버 주소를 주어야 켜지고,
비워 두면 폰에는 네트워크가 없다.
공개 사이트 키가 없으면 Cloudflare의 테스트 키가 쓰인다.

절차는 다섯 단계다.
`site/build-site.sh`로 페이지를 만들고, `local/local.sh up`으로 127.0.0.1에서
로컬 서빙하고, `deploy/upload.sh`로 이미지와 스냅샷 세트를 R2에 올리고,
`deploy/secrets.sh`와 `deploy/wr.sh deploy`로 Worker를 배포하고,
`deploy/smoke.sh`로 배포된 사이트를 밖에서 점검한다.
배포 스크립트는 Cloudflare 토큰과 R2 키를
`~/.config/wasmdroid/cloudflare.env`에서 읽고 출력하지 않는다.

인터넷 경로에서 Worker의 `/wisp/` 경로는 세션 쿠키와
사이트 자신의 Origin이 있는 WebSocket만 받는다.
Worker는 이 연결을 `X-Wisp-Key` 헤더와 방문자 주소(`X-Real-IP`,
IPv6는 /64 단위)를 붙여 Wisp 서버로 넘긴다.
Wisp 서버는 저장소에 없고, Caddy 뒤의 wisp-server-python이며 키를 검사한다.

### 라이선스

저장소 자체는 MIT다.
`unkernel` 서브모듈은 자체 라이선스를 유지해서,
파일에 따로 적힌 것을 빼면 GPL-2.0-or-later이고, Linux 커널 패치는
GPL-2.0-only이며, JavaScript SDK와 페이지(`js/`, `web/`)는 MIT다.
서빙되는 Android 이미지는 LineageOS와
F-Droid 앱 7개를 담고, 각각 자기 라이선스를 따른다.

## 분석

### 개발과 테스트에 쓸 수 있는가

결론부터 말하면, 가능성은 있고 구조가 그것을 받쳐 준다.
다만 지금의 호스팅 데모가 그 용도에 맞는 것은 아니고,
저장소가 이미 갖춘 부분과 아직 없는 부분이 분명히 갈린다.

Android 앱을 개발하거나 테스트하는 사람이 지금 쓰는 길은 크게 셋이다.
로컬 에뮬레이터(AVD), 실제 기기나 클라우드 디바이스 팜,
그리고 CI에서 도는 헤드리스 에뮬레이터다.
셋 다 무겁다.
로컬 에뮬레이터는 설치와 하드웨어 가속 설정이 필요하고,
디바이스 팜은 비용이 들며, CI 에뮬레이터는 부팅과 이미지 관리에 시간이 든다.
wasmdroid는 이 셋이 공통으로 지닌 설치와 환경 맞추기라는
비용을 URL 하나로 바꿀 수 있는 후보다.

HN에서 freecodeio는 “기기 간 테스트 플랫폼은 과금이 심해서 싫어한다”며
이것이 서비스로 발전하는 모습이 보인다고 썼다.[^freecodeio]
kyriakos는 자기 PC의 Android 에뮬레이터는
부팅에 5분이 걸린다고 대비했다.[^kyriakos]
스냅샷 복원이 부팅 비용을 없애는 구조라는 점에서,
이 대비는 단순한 감탄이 아니라 방향의 근거가 된다.

### 코드가 이미 가진 자동화 접점

저장소의 페이지 코드는 테스트 자동화에 쓸 수 있는 접점을 이미 여럿 갖고 있다.

첫째는 게스트 안에서 명령을 실행하는 통로다.
페이지는 `globalThis.vm`에 KernelHandle을 노출하고, 이 핸들의 `vm.exec`와
`vm.spawn`이 게스트의 tty 서버를 통해 root 권한으로 명령을 실행한다.
네트워크 상태 확인은 실제로 `dumpsys connectivity`를
`vm.exec`로 돌려 VALIDATED 여부를 읽는 방식이다.
즉 `dumpsys`, `pm`, `am`,
`settings`처럼 Android 셸에서 쓰는 명령은 같은 경로로 부를 수 있다.

둘째는 APK 설치다.
드롭하거나 “Install APK” 버튼으로 고른 파일은
`cmd package install -g -S <크기>`의 표준 입력으로 스트리밍되고,
설치 전후의 패키지 코드 경로 차이로 어떤 패키지가 생기거나 바뀌었는지
판별한 뒤 런처 액티비티를 찾아 `cmd activity start-activity -W`로 연다.
설치 실패 때는 Android의 `Failure [...]` 문구를 그대로 상태 줄에 보인다.
각 시도는 `runs` 배열에 단계별 시각과 함께 기록된다.
이 기록 구조는 테스트 하네스(harness)가 소비하기 좋은 모양이다.

셋째는 입력이다.
페이지의 화면은 Android의 터치스크린이어서, 마우스 누름과 끌기, 손가락,
펜이 한 손가락의 터치로 변환되고, 오른쪽 클릭은 Back, 휠은 짧은 스와이프가 된다.
터치 규칙은 DOM 없이 돌아가는 별도 모듈(`TouchScreen`,
`touchActions()`, `wheelSwipe()`)로 분리되어 있다.

이 접점들이 있으면 원리상 `input tap`, `input keyevent`, `uiautomator dump`,
`screencap` 같은 표준 셸 명령으로 UI를 조작하고 읽을 수 있다.
다만 저장소가 제공하는 것은 이 통로이지 테스트 프레임워크가 아니다.
Appium, Espresso, Maestro가 기대하는 adb 연결은 없으므로,
그 사이를 잇는 어댑터는 새로 만들어야 한다.
다른 문서에서 다룬 [Maestro 대안](maestro-alternatives.md)과
[Android 테스트 스킬](android-testing-skills.md)이
가정하는 연결 계층이 바로 그 빠진 조각이다.

### 스냅샷이 만드는 재현성

wasmdroid의 가장 개발자 친화적인 속성은 스냅샷이다.
페이지는 이미 부팅된 폰의 상태(`home.kwsnap.gz`와
`data.kwsparse.gz`)를 복원하고, 스냅샷은 CPU 개수와 화면 크기,
밝은 테마와 어두운 테마별로 묶인 세트로 만들어진다.
페이지에는 현재 상태를 저장하는 Save 버튼이 있고,
저장된 스냅샷은 manifest 하나와 파일 셋으로 한 폴더에 놓인다.

테스트에서 흔한 고통은 시작 상태가 매번 조금씩 다르다는 것이다.
부팅 시간, 백그라운드 서비스, 앱 상태가 흔들리면 같은 테스트가 가끔 실패한다.
스냅샷에서 복원하면 이 변동이 구조적으로 줄어든다.
앱을 설치하고 로그인한 상태의 스냅샷을 저장해 두면,
모든 테스트는 그 상태에서 출발한다.
버그 보고도 “이 스냅샷에서 이렇게 하면 재현된다”가 된다.

다만 코드는 스냅샷이 만들어진 커널 빌드와 이미지에서만 복원된다고 명시한다.
다른 빌드의 manifest는 거부되므로, 스냅샷은 이미지와 커널에 묶인 산출물이다.
스냅샷을 만드는 테스트 도구는 아직 저장소에 없다고 README가 적는다.

### 기존 도구와의 위치 비교

| 필요          | 로컬 AVD        | 디바이스 팜 | wasmdroid                  |
| ------------- | --------------- | ----------- | -------------------------- |
| 설치          | SDK와 가속 설정 | 계정과 비용 | 브라우저 탭                |
| 시작          | 부팅 대기       | 대기열      | 스냅샷 복원                |
| 공유          | 이미지 전달     | 세션 링크   | URL                        |
| 실기기 충실도 | 중간            | 높음        | 낮음                       |
| 성능          | KVM이면 빠름    | 실기기      | 에뮬레이션 위의 에뮬레이션 |
| 자동화        | adb 생태계      | 풍부        | 직접 만들어야 함           |

표의 마지막 두 줄이 지금의 약점이고, 첫 세 줄이 가능성이다.
이 비교에서 wasmdroid가 AVD를 대체하는 그림은 나오지 않는다.
오히려 “설치 없이 빨리 한 번 돌려 보는” 영역, 즉 AVD를 켜기엔 귀찮고
디바이스 팜을 쓰기엔 과한 자리를 채우는 쪽이 현실적이다.

## 비평

### 성능 수치가 없는 채로 테스트 도구가 될 수 없다

개발과 테스트에 쓰려면 성능이 예측 가능해야 한다.
그런데 wasmdroid는 arm64 코드를 JIT으로 wasm에
번역해 실행하는 에뮬레이터 위에서 Android 전체를 돌린다.
HN의 cchance는 “정말 멋지지만 너무 느리다”며, 커널은 잘 돌아가는데
앱 영역을 가속하지 못하는 점이 아쉽다고 썼다.[^cchance]

더 큰 문제는 README와 사이트가 프레임 시간, 앱 시작 시간,
입력 지연 같은 수치를 내놓지 않는다는 점이다.
같은 소스 계열인 unkernel은 시스템 호출 지연과 fork 시간을 표로 공개하지만,
wasmdroid가 Android에서 내는 수치는 그 수준으로 공개되어 있지 않다.
시간에 민감한 UI 테스트는 속도가
느려지면 타임아웃과 레이스가 늘어나 불안정해진다.
속도가 정해진 범위 안에서 일관된다는 증거 없이는 CI의 합격 기준으로 삼기 어렵다.

### 호스팅된 데모와 자체 호스팅은 다른 제품이다

공개된 wasmdroid.dev는 Turnstile 사람 확인을 거치고,
하루 한도가 있으며, 방문자당 속도 제한이 걸려 있다.
HN의 bita_nidir는 “하루 무료 한도 때문에 자정까지 쉰다”는 오류와
1.2GB 다운로드를 보고했고,[^bita] 작성자 Helios_Nova는 무료 Cloudflare
요금제 위에서 돌리다가 트래픽이 몰려 요금제를 올렸다고 답했다.[^helios]

사람 확인은 자동화를 막는 장치이므로,
호스팅 사이트를 CI에서 자동으로 부르는 용도와는 구조적으로 충돌한다.
저장소의 `local/local.sh`는 Worker, 버킷,
Turnstile을 흉내 내는 로컬 서버를 제공하고 개발 서버는 사람 확인을 건너뛰므로,
자동화는 사실상 자체 호스팅을 전제로 한다.
그러면 900MB 이미지와 스냅샷 세트를 직접 만들고 저장하는 일이 생기는데,
README는 스냅샷을 만드는 도구가 아직 저장소에 없다고 한다.
데모에서 받은 인상과 “내 CI에 넣는” 현실 사이에 간격이 있다.

### GPU 호환성이 도달 범위를 정한다

그래픽이 virgl과 WebGL2에 의존하므로 실행 가능 여부는
방문자의 GPU 드라이버가 정한다.
HN에는 “이 기기의 GPU는 아직 wasmdroid를 실행할 수 없다”는
메시지가 Pixel 10 Pro XL에서 나왔다는 보고가 있고,[^elijah]
tadfisher는 ARM Mali의 드라이버 지원이 약하다는 설명을 붙였다.[^tadfisher]
RTX 5080 노트북의 Edge에서 실패했다는 보고와[^gavinray]
Apple M1에서 메뉴가 열리기 전에 멈췄다는 보고도 있다.[^gamebak]

개발 환경에서 이것은 단순한 불편이 아니다.
팀원마다 GPU와 브라우저가 다르면 “내 컴퓨터에서는 되는데”가 다시 나타난다.
테스트 서버의 헤드리스 Chrome이 소프트웨어 렌더링(SwiftShader)으로
WebGL2를 제공하더라도 그 경로의 속도와 정확성은 별도의 문제다.
Brave의 Shields를 끈 뒤에도 실행되지 않았다는 보고가 있는가 하면,[^gwbas]
Shields를 켠 채로 노트북과 폰 모두에서 잘 돈다는 보고도
있어서,[^mogzol] 변수가 그만큼 많다는 점이 드러난다.

### LineageOS는 실제 앱 환경의 대리인이 아니다

이미지는 LineageOS와 F-Droid 앱 7개다.
Google Play 서비스가 없는 환경이므로, Firebase 알림, 지도, 결제,
Play Integrity에 기대는 앱은 이 환경에서 실제와 같은 경로를 밟지 못한다.
HN의 deng은 PipePipe가 설치되고 실행되기는 하지만
네트워크가 없다는 안내처럼 기능이 제한된다고 썼다.[^deng]
README의 제한 항목도 TCP 웹 포트만, UDP 없음, 방문자당 1MB/s로 적는다.

테스트의 가치는 실제 사용 환경과 얼마나 같은가에 달려 있다.
카메라, 센서, 전화, 푸시 같은 장치는 소스가 다루는 장치 목록에 터치, 키,
소리, GPU, 네트워크가 있는 것과 달리 언급이 없다.
그러니 이 환경에서 통과한 테스트는 앱 논리의 회귀를 잡는
신호이고, 출시 전 검증을 대신하는 신호는 아니다.

## 인사이트

### 링크가 재현 환경이 된다

가장 흥미로운 부분은 성능이 아니라 배포 단위의 변화다.
Android 버그 보고는 오래도록 “기기 모델, OS 버전,
재현 절차”라는 글로 전해졌고, 받는 쪽은 그 환경을 다시 세워야 했다.
wasmdroid에서는 스냅샷과 URL이 곧 환경이다.
“이 링크를 열고 이 APK를 놓으면 이 화면이 나온다”가 재현 절차가 된다.

웹 개발은 CodePen과 StackBlitz로,
데이터 쪽은 노트북 공유로 이미 이 변화를 겪었다.
모바일은 에뮬레이터를 켜야 했기 때문에 이 흐름에서 빠져 있었다.
스냅샷이 붙은 링크가 생기면 PR마다 “이 변경이 앱에 미치는
모습”을 미리 볼 수 있는 프리뷰가 모바일에도 가능해진다.
이 경우 가치는 정확한 성능이 아니라 누구나 즉시 열 수 있다는 점에서 나온다.

### 테스트의 병목은 에뮬레이터가 아니라 연결 규약이다

모바일 테스트 도구 대부분은 adb라는 하나의 연결 규약 위에 서 있다.
wasmdroid에는 adb가 없고, 대신 페이지 안의 `vm.exec`가 있다.
이는 약점이면서 기회다.
adb를 브라우저 쪽 통로로 중계하는 어댑터가
생기면 기존 프레임워크가 그대로 이 환경을 대상으로 삼을 수 있다.
반대로 그 어댑터가 없으면,
환경이 아무리 가벼워도 테스트 생태계는 들어오지 않는다.

과거에도 비슷한 일이 있었다.
컨테이너 기술은 이미지가 가벼워서가 아니라 `docker`
명령이라는 표준 접점을 얻어서 도구 체인에 들어왔다.
wasmdroid가 개발 도구가 되는 조건은 그래서
성능 개선보다 먼저 자동화 접점의 표준화에 있다.

### Android 보존이 두 번째 용도다

HN 반응에서 개발·테스트와 나란히 나온 용도는 보존이다.
markostamcar는 소프트웨어 보존의 관점에서 초기 버전의 Android와 iOS를
이렇게 돌릴 수 있다면 최신 Android보다 더 중요하다고 썼고,[^markostamcar]
ggm은 현대 기기로 올 수 없는 옛 게임을 위해 14 이하 버전을 원했으며,[^ggm]
ece는 다운로드 삭제 버튼이 보관과 앱 시연에 쓸모 있어 보인다고 평가했다.[^ece]

여기에는 긴장이 있다.
이 구조는 arm64 에뮬레이터와 Android용 커널 변형에 묶여 있어서,
옛 버전을 돌리려면 그 버전의 커널 변형이 필요하다.
보존에는 시스템 이미지가 전부 필요한데, 이미지와 앱의
라이선스는 각각 달라서 공개 배포 가능성이 그 자체로 제약이 된다.
README도 이미지에 LineageOS와 F-Droid 앱 7개가 들어 있고
각각의 라이선스를 따른다고 적는다.

### 비용 구조가 서버에서 방문자 쪽으로 옮겨 간다

클라우드 폰은 방문자 한 명당 서버 한 대 분의 CPU를 쓴다.
wasmdroid는 계산을 방문자의 브라우저로 옮기고,
서버는 정적 파일과 Wisp 프록시만 맡는다.
Helios_Nova의 사례에서 보듯 병목은 계산이 아니라 약 620MB의 파일 전달이다.

이 비용을 줄이는 방법으로 HN에서는 토렌트와 IPFS가 거론되었는데, odo1242는
CDN이 그만큼 싸고 단순해서 P2P가 널리 퍼지지 못했다고 정리했다.[^odo1242]
그러면 서비스로 만들 경우 계산 비용은 사라지지만 전달 비용이 남고,
사람 확인과 하루 한도는 그 비용을 지키는 장치가 된다.
수익 모델이 없는 데모가 이 전달 비용을 감당하는 것이 한계점이고,
팀이 자체 호스팅으로 올리면 그 비용을 한 번만 내는 구조가 된다.

---

[^lxgr]: <https://news.ycombinator.com/item?id=50798327>

[^freecodeio]: <https://news.ycombinator.com/item?id=50796530>

[^kyriakos]: <https://news.ycombinator.com/item?id=50796082>

[^cchance]: <https://news.ycombinator.com/item?id=50802582>

[^bita]: <https://news.ycombinator.com/item?id=50794715>

[^helios]: <https://news.ycombinator.com/item?id=50795306>

[^elijah]: <https://news.ycombinator.com/item?id=50800184>

[^tadfisher]: <https://news.ycombinator.com/item?id=50801079>

[^gavinray]: <https://news.ycombinator.com/item?id=50797245>

[^gamebak]: <https://news.ycombinator.com/item?id=50797422>

[^gwbas]: <https://news.ycombinator.com/item?id=50795530>

[^mogzol]: <https://news.ycombinator.com/item?id=50798030>

[^deng]: <https://news.ycombinator.com/item?id=50794004>

[^markostamcar]: <https://news.ycombinator.com/item?id=50794450>

[^ggm]: <https://news.ycombinator.com/item?id=50799863>

[^ece]: <https://news.ycombinator.com/item?id=50799856>

[^odo1242]: <https://news.ycombinator.com/item?id=50797404>
