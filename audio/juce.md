# JUCE: C++ 오디오 앱과 플러그인 프레임워크

<https://juce.com/>

<https://github.com/juce-framework/JUCE>

HN 토론: <https://news.ycombinator.com/item?id=6508466> (92점, 85개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=10512248> (95점, 21개 댓글)

## 소개

JUCE는 오디오 애플리케이션과 오디오 플러그인을
만드는 오픈 소스 C++ 프레임워크다.
홈페이지는 이를 오디오 앱과 플러그인 개발에
가장 널리 쓰이는 프레임워크라고 소개한다.
Windows, macOS, Linux, iOS, Android, 임베디드 플랫폼을 지원하고, VST, VST3,
AU, AUv3, AAX, LV2 플러그인을 하나의 코드베이스에서 만들 수 있다고 한다.
같은 코드로 VST, VST3, AU, AUv3, LV2 플러그인을 호스트하는 앱도 만들 수 있다.

저장소는 2012년 3월 31일에 만들어졌고, 2026년 12월 11일 기준으로 별 9,243개,
포크 2,262개, 열린 이슈와 풀 리퀘스트 514건이다.
최신 릴리스는 2026년 12월 7일의 9.0.7이다.
같은 날 7.0.15와 8.0.18 보안 패치도 함께 나왔다.
주 언어는 C++이고 라이선스는 AGPLv3와 상용 JUCE 라이선스의 이중 라이선스다.

홈페이지는 JUCE를 쓰는 회사 이름을 일흔 개 넘게 나열한다.
Adobe, Avid, Bose, Dolby, Electronic Arts, Focusrite,
Fender, Google, Korg, Meta, Native Instruments,
Netflix, Roland, Sonos, Universal Audio, Yamaha 등이다.
이 목록을 두고 사이트는 많은 회사가 내부용으로
쓰거나 이름이 오르는 것을 원하지 않는다고도 적는다.
Stanford CCRMA, Goldsmiths, IRCAM,
Queen Mary University of London 등 대학 과정에서 가르친다고도 한다.
이 목록은 모두 JUCE 쪽의 주장이다.

## 구성

### 모듈

저장소의 `modules` 폴더에는 25개 모듈이 있다.

| 영역            | 모듈                                                                                                                                                                                   |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 핵심            | `juce_core`, `juce_events`, `juce_data_structures`, `juce_cryptography`, `juce_analytics`                                                                                              |
| 오디오          | `juce_audio_basics`, `juce_audio_devices`, `juce_audio_formats`, `juce_audio_processors`, `juce_audio_processors_headless`, `juce_audio_plugin_client`, `juce_audio_utils`, `juce_dsp` |
| 그래픽과 UI     | `juce_graphics`, `juce_gui_basics`, `juce_gui_extra`, `juce_opengl`, `juce_animation`, `juce_video`                                                                                    |
| 통신과 스크립트 | `juce_osc`, `juce_midi_ci`, `juce_javascript`                                                                                                                                          |
| 그 밖           | `juce_product_unlocking`, `juce_box2d`                                                                                                                                                 |

홈페이지의 기능 목록은 이 모듈들을 기능으로 풀어 쓴다.
오디오 장치 관리자와 다채널 오디오, MIDI와 MPE, OSC, AIFF, FLAC,
MP3, Ogg Vorbis, WAV, Windows Media 파일 읽기와 쓰기가 있다.
그래픽은 벡터 렌더링을 소프트웨어, 플랫폼 가속(CoreGraphics),
OpenGL로 그릴 수 있고, 위젯 라이브러리(콤보 상자,
슬라이더, 표, 트리 등), `LookAndFeel` 클래스로 하는 테마,
Grid와 Flexbox 레이아웃, 내장 브라우저, 네이티브 창 임베드를 제공한다.
접근성은 각 플랫폼의 네이티브 접근성 컨트롤에 기본으로 연결된다고 한다.
Audio Random Access(ARA)를 지원해 Melodyne 같은
플러그인을 만들 수 있다고도 적는다.

### 빌드

README에 따르면 프로젝트는 CMake 3.22 이상이나 JUCE 자체의
프로젝트 도구 Projucer로 관리한다.
Projucer는 Xcode, Visual Studio, Android Studio,
Linux Makefile용 프로젝트를 내보내고 코드 편집기를 갖췄지만,
저장소에는 빌드된 실행 파일이 없어 직접 빌드해야 한다.
예제는 다음 명령으로 빌드한다.

```sh
cd /path/to/JUCE
cmake . -B cmake-build -DJUCE_BUILD_EXAMPLES=ON -DJUCE_BUILD_EXTRAS=ON
cmake --build cmake-build --target DemoRunner
```

`master` 브랜치는 태그된 안정 릴리스를,
`develop` 브랜치는 최신 수정과 기능을 담는다.
API 문서는 모듈 헤더의 Doxygen 주석에서 만들고,
`docs.juce.com/master`와 `docs.juce.com/develop`에도 올라와 있다.

### 최소 요구 사항

| 구분        | 빌드 환경                                      | 배포 대상                                    |
| ----------- | ---------------------------------------------- | -------------------------------------------- |
| C++ 표준    | 17(`JUCE_USE_WINDOWS_MIDI_SERVICES`를 켜면 20) |                                              |
| macOS와 iOS | Xcode 12.4                                     | macOS 10.11(x86_64, Arm64), iOS 12           |
| Windows     | Visual Studio 2019                             | Windows 10 1607(x86_64, x86, Arm64, Arm64EC) |
| Linux       | g++ 7.0 또는 Clang 6.0                         | 주요 배포판(x86_64, Arm64)                   |
| Android     | Android Studio와 NDK 28                        | Android 7(API 24)                            |

### JUCE 9의 변경

JUCE 9 소개 페이지는 일곱 가지를 꼽는다.
SVG 구문 분석과 렌더링이 lunasvg를 의존성으로 가져와 방사형 그라디언트,
혼합 모드, 점선 획, 클립 경로 같은 더 복잡한 SVG를 그린다.
가변 글꼴(variable font)을 지원해 굵기, 너비, 기울기 축을 값으로 조절할 수 있다.
macOS CoreAudio 구현을 Apple의 집합 장치(aggregate device) API로
다시 만들어 집합 장치에서 지연이 줄고 드리프트 보정이 더 믿을 만해졌고,
개발 중 11ms에서 25ms의 지연 감소를 봤다고 한다.
소프트웨어 렌더러는 `PixelARGB` 구조를 바꿔 자동 벡터화를 더 잘 쓰고,
임베디드 Linux에서는 OpenGL ES를 자동으로 고르며,
Linux의 XInput 멀티터치와 Windows의 터치 제스처를 기본으로 지원한다.
SVG 작업으로 CMake 보조 실행 파일 `juceaide`의 의존성을 덜어 내어,
화면 요소가 없는 환경에서도 빌드가 쉬워졌다.

## 라이선스와 가격

JUCE 모듈은 AGPLv3와 상용 JUCE 라이선스로
이중 라이선스되고, 예제는 ISC 라이선스다.
AGPLv3를 쓰지 않으면 JUCE 9 EULA에 동의해야 한다.[^eula]

| 등급    | 매출 또는 자금 한도 | 월 구독                       | 영구 라이선스 |
| ------- | ------------------- | ----------------------------- | ------------- |
| Starter | 2만 달러까지        | 없음                          | 무료          |
| Indie   | 30만 달러까지       | 사용자당 40달러, 최소 1개월   | 800달러       |
| Pro     | 한도 없음           | 사용자당 175달러, 최소 12개월 | 3,500달러     |
| 교육용  | 해당 없음           | 없음                          | 무료          |

연간 구독은 없고 월 구독만 있다.
JUCE 9 라이선스는 이전 버전 JUCE 전체를 쓸 권리도 준다.
JUCE 5, 6, 7, 8 라이선스 보유자는 JUCE 9 영구 라이선스를 30% 할인받는다.
소프트웨어를 조직 밖으로 배포하지 않는다면 AGPLv3 범위에
머무를 수도 있다고 FAQ가 설명한다.

## 분석

### 하나의 코드로 여러 플러그인 형식을 낸다

JUCE의 핵심 가치는 플랫폼 하나하나의
오디오 API와 플러그인 형식을 감춘다는 점이다.
오디오 플러그인은 형식마다 진입점과 수명 주기가 다른데,
JUCE는 이 차이를 `juce_audio_plugin_client` 모듈 뒤로 숨기고
개발자가 오디오 처리 체인에 집중하게 한다는 것이 사이트의 설명이다.
그래서 플러그인 형식 일곱 가지와
운영체제 다섯 가지를 한 저장소에서 다루는 조합이 가능하다.
다만 AAX 플러그인은 Avid의 서명 도구로 디지털 서명을
받아야 Pro Tools 상용 버전에서 돌고, 그 절차(Pro Tools Developer 빌드,
PACE 서명 도구 요청)는 README가 따로 안내한다.
JUCE가 형식 차이를 줄여도 각 형식의 배포 절차는 남는다.

### 보안 패치가 세 갈래로 나왔다

2026년 12월 7일 릴리스에는 9.0.7과 함께 8.0.18-security, 7.0.15-security가 있다.
세 릴리스는 손상된 GIF 이미지와 FLAC, MP3, Vorbis, CAF 파일, VST2,
VST3, AU, LV2 호스트의 잘못된 입력, VST3와 LV2 플러그인의 잘못된 데이터,
심볼릭 링크로 쓰인 ZipFile 항목에 대한 방어를 더하고
매우 큰 문자열, 배열, 버퍼의 오버플로를 고쳤다.
9.0.7에는 SVG와 Opus 파일에 대한 방어,
SVG 문서가 불러올 수 있는 이미지 파일 제한 같은 항목이 더 있다.
오디오 프레임워크의 공격 면이 코덱과 호스트와 플러그인이
주고받는 데이터에 있고, 7.x와 8.x가 같은 날 별도
패치를 받는 것은 이전 주 버전을 쓰는 제품이 많다는 뜻으로 읽힌다.

## 비평

### 매출 한도는 제품이 아니라 회사 전체에 걸린다

Starter와 Indie의 한도는 개별 제품의 매출이
아니라 라이선스를 가진 쪽의 총수입에 걸린다.
EULA에 따르면 한도는 매일 직전 12개월의 합계로 판정한다.
개인이면 JUCE를 쓰는 활동에서 나온 모든 수입을,
후원금과 광고 수입까지 포함해서 센다.
회사라면 계열사까지 합한 모든 수입을 JUCE와의 관련 여부와 상관없이 센다.[^eula]
작은 회사의 한 제품이 오디오 플러그인이고
다른 사업이 크다면 Starter와 Indie를 쓸 수 없다는 뜻이다.
홈페이지의 “매출 2만 달러까지 무료”라는 문구만 보면 놓치기 쉬운 조건이다.

### 상용 라이선스를 피하는 길이 좁다

AGPLv3는 조직 밖으로 배포하지 않으면 적용 범위 안에 머무를 수 있지만,
닫힌 소스 바이너리를 내보내는 플러그인 제품은 상용 라이선스가 필요하다.
FAQ는 상용 라이선스를 닫힌 소스 바이너리를
배포하는 기간 내내 유지해야 한다고 적는다.
구독 상품은 한 달 단위로 끊을 수 있어도 닫힌 소스 바이너리를 계속 파는
동안에는 유지해야 하므로, 구독과 영구 라이선스 사이의
선택은 가격만이 아니라 이 의무의 기간에 달려 있다.
월 구독에서 영구 라이선스로 자동 전환은 없고,
최소 기간이 지난 뒤 해지하고 새로 사야 한다.

### 네이티브 룩앤필은 처음부터 목표가 아니다

2013년 HN에서 shaggyfrog는 JUCE 앱이 네이티브처럼 느껴지지 않는 것이 가장 큰
약점이며 대부분의 용도에서 이것 때문에 후보에서 밀린다고 썼다.[^shaggyfrog]
nicholassmith는 Qt 경험자의 시각에서 JUCE가 운영체제의 룩앤필보다 고도로
맞춤화한 인터페이스를 만드는 사람을 위한 것으로 보인다고 했다.[^nicholassmith]
JUCE는 자체 `LookAndFeel` 테마와
그래픽 렌더링으로 모든 플랫폼에서 같은 인터페이스를 낸다.
이후 접근성을 네이티브 컨트롤에 연결하는 기능이 들어와 일부 지적은
해소되었지만, 위젯을 직접 그리는 구조는 그대로다.
DAW 플러그인 창은 호스트 안에서 독자적인 외관을 갖는 것이 보통이라서,
이 선택은 오디오 도구의 맥락에서 약점보다 설계 목표에 가깝다.

### 단일 공급자 위험과 문서의 시차

2013년 HN에서 iainduncan은 사업상의 이유로 JUCE를 검토하다가 개발자 한 명이
사라지거나 회사가 문을 닫을 때 라이선스가 오픈 소스로 넘어가는 장치가 있느냐고
물었지만 답을 얻지 못했다고 썼다.[^iainduncan]
지금의 JUCE는 AGPLv3로도 공개되어 있어 소스 접근 자체가 사라지지는 않는다.
다만 닫힌 소스 제품이 의존하는 상용 라이선스의 조건과 가격은 공급자가 정한다.

문서 사이의 시차도 있다.
JUCE 9 소개 페이지는 Android 빌드 환경을 Android Studio(NDK 26)로 적지만,
README는 Android Studio Narwhal 3과
Android Gradle 플러그인 8.13.2, NDK 28을 적는다.
C++ 표준도 소개 페이지는 17이라고만 하고,
README는 Windows MIDI 서비스를 켜면 20이라고 덧붙인다.
README가 오래된 문서에 의존하지 말고 `BREAKING_CHANGES.md`를 먼저 보라고
안내하는 것도 같은 문제를 인식한 것이다.

### AI 도구를 향한 README의 지시

README의 “Licensing” 절은 JUCE 코드를 생성하거나 설명하는
AI 어시스턴트와 LLM 기반 도구가 `LICENSE.md`를 전부 읽고
사용자에게 상용 JUCE 라이선스가 필요할 수 있다고 알려야 한다고 적는다.
저장소에는 `AGENTS.md`와 `CLAUDE.md`도 있다.
라이선스 고지를 사람이 아니라 도구에게 요구하는 방식이다.
이 문구가 실제로 도구의 행동을 바꾸는지는 도구마다 다르고,
저장소 안의 텍스트가 에이전트의 동작을 지시하는 사례로 읽을 수 있다.

## 인사이트

### 라이선스가 제품 설계의 일부가 된다

JUCE를 고르는 일은 기술 선택이면서 사업 구조의 선택이다.
이중 라이선스는 학습과 오픈 소스 프로젝트의 문턱을 낮추고,
닫힌 소스 상용 제품에서 수익을 얻는다.
HN에서 tomcam은 JUCE가 Tracktion을 만드는 데 잘 쓰였고
C++의 낯선 부분을 감춰 주어 C++을 배우며
크로스 플랫폼 앱을 만들 때 가장 완만한 입문이라고 했다.[^tomcam]
이 입문 비용이 낮은 만큼 제품이 커졌을 때의 라이선스 비용이 나중에 드러나므로,
시작할 때 수입 한도와 배포 형태를 같이 계산해 두는 것이 낫다.

### 오디오 소프트웨어의 공통 기반이 된 위치

2015년 HN에서 djfm은 GUI, 오디오, 프로젝트 관리를 다 하는
이 프레임워크가 어떤 문제를 푸는지 모르겠다고 물었다.[^djfm]
지금의 사이트가 내세우는 답은 플러그인 형식과
플랫폼의 조합을 하나의 코드로 다루는 것이다.
오디오 제품에서 이 조합의 가치가 크다는 점은 Adobe, Avid,
Meta 같은 이름이 목록에 오른 것으로도 짐작되지만, 이 목록은 JUCE의 서술이다.
저장소가 [Audionaut](audionaut.md)처럼 새 오디오 앱의 기반이 되는 사례도 있다.

### 결론을 바꿀 관찰

보안 패치가 이전 주 버전까지 계속 나오는지,
JUCE 9의 라이선스 조건이 바뀌는지, 상용 라이선스의
계열사 합산 기준이 이후 개정에서 어떻게 달라지는지가 다음 관찰 지점이다.
README의 AI 도구 지시가 에이전트 환경에서 실제로 지켜지는지도 지켜볼 만하다.

---

[^eula]: JUCE, [JUCE 9 EULA – End User Licence Agreement - JUCE](https://juce.com/legal/juce-9-licence/), 2026-12-11

[^shaggyfrog]: <https://news.ycombinator.com/item?id=6508708>

[^nicholassmith]: <https://news.ycombinator.com/item?id=6508729>

[^iainduncan]: <https://news.ycombinator.com/item?id=6509389>

[^tomcam]: <https://news.ycombinator.com/item?id=10517257>

[^djfm]: <https://news.ycombinator.com/item?id=10515708>
