# iDroid

<https://idroid.run/>

<https://github.com/tiann/iDroid>

HN 토론: <https://news.ycombinator.com/item?id=50833569> (528점, 189개 댓글)

GN 토론: <https://news.hada.io/topic?id=38727>

## 소개

iDroid는 수정하지 않은 iOS 펌웨어의 사용자 공간을
Android 앱 안에서 실행하는 프로젝트다.
홈페이지는 “앱을 열면 iOS 안에 있다”는 문구로 시작하며,
플래싱도 root도 에뮬레이터도 필요 없다고 소개한다.
launchd와 이백 개쯤 되는 데몬, backboardd와 SpringBoard가 홈 화면까지 뜬다.
라이선스는 GPL-3.0이고, 저장소는 2026년 12월 9일에 만들어졌다.
저장소는 12월 17일까지 v0.10 릴리스를 냈고 별표를 1만 5천 개가량 받았다.

만든 사람은 weishu(tiann)로, KernelSU와 앱 하나 안에서
Android 전체를 돌리는 Twoyi를 만든 개발자다.
README와 홈페이지 모두 아직 개발 중이라고 밝힌다.

iDroid는 Apple 소프트웨어를 포함하지 않는다.
설정 과정에서 앱이 Apple 서버에서 펌웨어를 내려받고,
그 라이선스를 지키는 일은 사용자 몫이라고 적어 둔다.

## 동작 방식

핵심은 CPU를 에뮬레이션하지 않는다는 점이다.
Android 폰과 iPhone은 같은 arm64 프로세서를
쓰므로 iOS 코드는 폰의 CPU에서 그대로 실행된다.
새로 만든 것은 그 아래의 커널뿐이다.

| 구성 요소        | 역할                                                               |
| ---------------- | ------------------------------------------------------------------ |
| `ikernel`        | XNU 커널을 대신해 iOS의 시스템 호출에 답하는 작은 프로그램         |
| seccomp 필터     | iOS가 내는 `svc #0x80`을 명령 주소로 가려 잡아 `ikernel`에 넘김    |
| 프로세스         | iOS 프로세스마다 `fork`로 만든 Linux 프로세스 하나, 모두 앱의 자식 |
| 공유 메모리 영역 | 포트, 메시지, 프로세스 표 같은 공유 커널 상태 보관                 |
| `fwprep`         | shared cache를 미리 재배치하고 IOKit 레지스트리를 만드는 Go 도구   |
| GPU 경로         | Metal을 reims-vgpu로 Vulkan에 넘겨 복사 없이 화면에 전달           |

`ikernel`이 답하는 범위는 BSD 시스템 호출,
Mach 트랩과 IPC, kqueue, pthread 작업 큐, IOKit까지다.
arm64e 코드는 pointer authentication 키를 끈 상태로 돌기 때문에
서명된 포인터도 평범한 포인터가 된다.
하드웨어는 에뮬레이션하지 않고 기술만 한다.
IOKit 레지스트리는 iPhone의 디바이스 트리로 만들고, 화면은 Core Animation이
그리는 프레임버퍼 서비스로, 터치와 버튼은 HID 이벤트 서비스로 iOS에 보인다.
스피커는 iOS 오디오 서버에 서드파티 드라이버처럼 올라가는
iDroid 자체 드라이버가 맡는다.

## 요구 사항과 설치

| 항목      | 조건                                                                                     |
| --------- | ---------------------------------------------------------------------------------------- |
| 프로세서  | LSE 원자 연산을 지원하는 arm64, PAuth·RCpc·JSCVT는 0.3부터 불필요                        |
| 커널      | Linux 5.13 이상, PAC 키 제어를 되돌려 이식한 5.10, PAuth 없는 프로세서는 4.19 이상       |
| 메모리    | 6GB, 8GB 권장, 4GB는 실험적 지원                                                         |
| 저장 공간 | 50GB 여유, 자기 IPSW 파일을 쓰면 약 39GB                                                 |
| 펌웨어    | iPhone14,7용 iOS 27.2.1(24B156)                                                          |
| GPU       | Android 11 이상과 지원 GPU, 그 밖의 기기는 미지원이고 CPU 렌더링은 선택할 수 있으나 느림 |

APK를 설치해 열면 첫 실행 안내가 다음 단계를 진행한다.

1. 프로세서, 커널, 메모리, 저장 공간, GPU를 점검한다.
2. 자식 프로세스 제한을 풀고 백그라운드 실행을 허용한다.
3. Apple CDN에서 필요한 펌웨어 약 11GB를 내려받는다.
4. `fwprep`이 이미지를 풀고 shared cache를 준비한다.

자식 프로세스 제한은 Android 기본값이 32개인데 부팅에는 수백 개가 필요하다.
펌웨어 준비는 폰에서 2분쯤 걸린다.

첫 부팅은 복원 직후의 iPhone처럼 몇 분 걸리고,
이후에는 1분 안에 홈 화면에 닿는다.
잠금 화면은 없고, 앱을 백그라운드로 보내도 iOS는 계속 돈다.
홈페이지는 120Hz 화면과 Qualcomm Adreno GPU 조합에서
설정 앱 스크롤이 초당 115~120프레임이라고 적는다.

암호화되지 않은 `.ipa`는 Android에서 공유해 iOS 안에 설치할 수 있다.
App Store에서 받은 앱은 암호화되어 있어 돌지 않고, 직접 빌드한 앱만 돈다.
iOS 안에서 파일을 내려받으려면 iDroid 설정에서 iDroid Assistant를 설치해야 한다.
Android 폴더 하나를 읽기 전용으로 iOS의 파일 앱에 보여 주는 기능은 실험 단계다.

Android 기기 없이 arm64 Linux 호스트(Linux 5.13
이상)나 Apple 실리콘 Mac에서도 Docker로 돌릴 수 있다.
Docker에 8GB 이상의 메모리와 약 40GB의 디스크를 주고,
`ghcr.io/tiann/idroid:latest` 이미지를
실행한 뒤 `127.0.0.1:8080`의 웹 뷰어로 본다.
이미지에는 Apple 펌웨어가 없고, 첫 실행 때 펌웨어를 내려받는다.

## 비평

### 데모와 쓸 수 있는 시스템 사이의 거리

mfkp는 직접 돌려 보니 iOS가 뜨기는 하지만 버그가 많다고 전했다.[^mfkp]
스와이프 제스처가 Android에 먹혀 앱에서 빠져나올 수 없고,
카메라와 Wi-Fi도 동작하지 않았다는 것이다.
MinimalAction은 Pixel에서 개발자 옵션을 켰는데도
자식 프로세스 단계가 이를 인식하지 못했다고 했다.[^MinimalAction]
홈페이지가 오늘 기대할 수 있는 것으로 홈 화면, 설정 같은 기본 앱,
터치와 소리를 꼽는 것과 같은 그림이다.
KNOWN-ISSUES 문서도 iOS가 Wi-Fi 꺼짐과 셀룰러 없음으로 표시되는
문제와 일부 앱의 네트워크 문제를 열린 이슈로 올려 둔다.
iOS의 아래쪽·위쪽 스와이프가 Android의
내비게이션 제스처와 겹치는 문제도 같은 목록에 있다.

### 라이선스 문제는 사용자에게 넘어간다

iDroid는 Apple 코드를 싣지 않는 방식으로 배포 문제를 피한다.
하지만 harrouet가 물은 것처럼, iOS 라이선스는
Apple 하드웨어에서의 실행을 전제로 한다.[^harrouet]
프로젝트는 그 판단을 사용자에게 맡긴다고
명시하므로, 개인 실험을 넘는 용도에서는 이 점이 가장 먼저 걸린다.
GPL-3.0 아래에서도 “iDroid”라는 이름과 아이콘에는 상표권 허락이
따라오지 않아서, 고친 판은 자기 이름과 아이콘을 써야 한다.

### AI로 만들었는지에 대한 논쟁

ideasphere가 기여자 목록에 Claude가 없다는 점을 반기자,
colesantiago는 에이전트 흔적을 지웠을 수 있고
README 문체가 생성된 글처럼 보인다고 반박했다.[^ideasphere][^colesantiago]
이 논쟁은 프로젝트의 기술적 가치와는 별개다.
seccomp로 XNU 시스템 호출을 잡는
설계는 누가 썼든 README와 코드로 검증할 수 있는 주장이다.

## 인사이트

### 커널만 바꾸면 되는 이유

apllsjm은 SIGSYS를 잡아 커널 호출을 흉내 내는 방식이 깔끔하다고
평하면서, XNU가 별도의 SVC 번호를 써서 Android 앱 샌드박스가
허용하는 호출과 겹치지 않는 것이 행운이라고 짚었다.[^apllsjm]
같은 명령어 집합 위에서는 운영체제의 경계가
사실상 시스템 호출 인터페이스 하나로 줄어든다.
rock_artist도 XNU 소스를 바탕으로 Xiaomi TV 박스의 Apple TV,
Linux 사용자 공간의 macOS 같은 비슷한 시도를 나열했다.[^rock_artist]

### 쓸모는 테스트 쪽에 있다

andunie는 Mac과 iPhone 없이 멀티플랫폼 앱이
iOS에서 도는지 확인할 수 있느냐고 물었다.[^andunie]
privacyishuman은 Things 3의 Android 클라이언트를 만들며 Mac에서 복호화한 IPA를
돌려 보는데, iDroid가 그 수고를 덜 수 있겠다고 했다.[^privacyishuman]
직접 빌드한 앱만 돈다는 제약은 오히려 이 용도와 맞는다.
GeekNews의 yeosu0107도 시간이 나면 CI 용도로
써 보면 좋겠다고 적었다.[^yeosu0107]
일상용 iOS 대체품보다 iOS 동작을 확인하는 도구로 자리 잡을 가능성이 크다.

---

[^mfkp]: <https://news.ycombinator.com/item?id=50834310>

[^MinimalAction]: <https://news.ycombinator.com/item?id=50835019>

[^harrouet]: <https://news.ycombinator.com/item?id=50834490>

[^ideasphere]: <https://news.ycombinator.com/item?id=50834072>

[^colesantiago]: <https://news.ycombinator.com/item?id=50834098>

[^apllsjm]: <https://news.ycombinator.com/item?id=50835088>

[^rock_artist]: <https://news.ycombinator.com/item?id=50834236>

[^andunie]: <https://news.ycombinator.com/item?id=50836182>

[^privacyishuman]: <https://news.ycombinator.com/item?id=50835685>

[^yeosu0107]: <https://news.hada.io/topic?id=38727#cid71799>
