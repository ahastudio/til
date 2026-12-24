# demoscene-recomp: 고전 DOS 데모를 명령어 단위로 재컴파일해 브라우저에서 돌리는 프로젝트

<https://treylorswift.github.io/demoscene-recomp/web/>

<https://github.com/treylorswift/demoscene-recomp>

HN 토론: <https://news.ycombinator.com/item?id=50002426> (155점, 151개 댓글)

GN 토론: <https://news.hada.io/topic?id=35019>

## 소개

demoscene-recomp는 1990년대 PC 데모신(demoscene) 작품을 브라우저에서 실행하는
사이트다.
녹화 영상을 재생하는 것이 아니라, 원래 DOS 실행 파일의 코드를 WebAssembly로 옮겨
실제로 돌린다.
사이트는 BBS 접속 화면을 흉내 낸 메뉴로 꾸며져 있고,
오른쪽 위 메뉴에서 Retro와 Modern 두 가지 모양을 고를 수 있다.
만든 사람은 GitHub 계정 treylorswift이며,
프로필에는 로스앤젤레스의 Harrison Digital Media, Trey Harrison으로 적혀 있다.

현재 올라온 작품은 네 편이다.

| 작품                        | 그룹        | 연도 | 사이트가 밝힌 이력                | 원래 지원한 사운드 카드              |
| --------------------------- | ----------- | ---- | --------------------------------- | ------------------------------------ |
| Unreal (v1.0)               | Future Crew | 1992 | Assembly'92 우승                  | SoundBlaster, SB Pro, Soundmaster II |
| Second Reality              | Future Crew | 1993 | Assembly'93 우승                  | Sound Blaster, SB Pro, GUS           |
| Crystal Dream II            | Triton      | 1993 | The Computer Crossroads 1993 우승 | Sound Blaster, GUS                   |
| Stars: Wonders of the World | NoooN       | 1995 | Assembly '95 우승                 | GUS, Sound Blaster                   |

저장소는 2026년 9월 30일에 만들어졌고, 10월 8일까지 커밋 14개가 모두 같은 작성자
이름으로 올라왔다.
첫 커밋에 Unreal과 Second Reality가 있었고, 10월 2일에 Crystal Dream II,
10월 3일에 Stars가 더해졌다.
10월 5일부터 7일까지는 Crystal Dream II의 AI Remaster 옵션을 다듬는 커밋이
이어졌다.
이 글을 쓰는 시점에 별 20개, 포크 2개다.

이 프로젝트를 다룬 짧은 트렌드 항목이 `sandbox.md`에 있다.
옛 게임을 기술적으로 해부한 근접 사례로는 `game/silpheed-sega-cd.md`가 있다.

## 저장소에 있는 것과 없는 것

저장소는 재컴파일러의 소스 코드 저장소가 아니라 GitHub Pages로 배포하는 사이트
그 자체다.
들어 있는 것은 세 갈래다.

| 경로          | 내용                                                                                 |
| ------------- | ------------------------------------------------------------------------------------ |
| `original/`   | 원본 배포 파일: `UNREAL.EXE`, `SECOND.EXE`와 `REALITY.FC`, `CD2.EXE`, `STARS.EXE`    |
| `build/wasm/` | 작품별로 빌드된 `.wasm`과 Emscripten 접착 코드, Crystal Dream II 리마스터 자산       |
| `web/`        | 사이트 HTML, 브라우저 호스트 `unreal_web.js`, 워커 `engine-worker.js`, 오디오 워클릿 |

빌드된 WebAssembly 크기는 Second Reality가 약 10.5MB, Unreal이 약 5.4MB,
Crystal Dream II가 약 2.3MB, Stars가 약 1.5MB다.

x86 코드를 C로 옮기는 변환기, 하드웨어 모델의 C 소스, 검증 도구는 저장소에 없다.
JavaScript 주석이 `src/native/second/sseq.h`, `src/native/runtime/pcfull.h`,
`cengine.c`, `engine.c`, `WASM.md`, `CD2.md`, `SECOND_NOTES`,
`publish-site.bat`, 그리고 별도 프로젝트 `cd2-recomp`를 가리키지만,
이 파일들은 공개되지 않았다.
저장소에는 LICENSE 파일도 없고, GitHub API도 라이선스를 표시하지 않는다.
따라서 아래 동작 방식은 README와 사이트 설명,
그리고 공개된 JavaScript의 주석에서 확인한 범위다.

## 동작 방식

### 실행 기록을 C로 옮긴다

README와 사이트의 How It Works는 과정을 네 단계로 설명한다.

1. 데모를 x86 에뮬레이터에서 처음부터 끝까지 돌리며, CPU가 실제로 실행한 코드 블록을 모두 기록한다.
2. 그 기록을 C로 옮긴다. 원래 명령어를 하나씩 대응시키고, 에뮬레이션한 기계의 사이클 타이밍을 그대로 담는다.
3. 이 C를 타이머, VGA 카드, Sound Blaster의 소프트웨어 모델과 함께 WebAssembly로 컴파일한다.
4. 결과를 에뮬레이터와 이벤트 단위로 대조한다. 모든 인터럽트, 포트 접근, 프레임이 에뮬레이션 시간의 같은 순간에 일어나는지 본다.

즉 이것은 실행 중에 기계어를 해석하는 에뮬레이터가 아니라,
미리 기록한 실행 경로를 바탕으로 한 정적 재컴파일(static recompilation)이다.
데모 자체의 로더, 음악 플레이어, 효과 코드는 원래 코드 그대로 돌고,
하드웨어만 모델로 대신한다는 것이 프로젝트의 설명이다.
원본 `.EXE`는 수정하지 않은 채로 브라우저에 내려받아지고,
엔진이 그 파일을 읽는다.
Crystal Dream II와 Stars는 실행 파일 뒤에 붙은 데이터를 스스로 읽고,
Second Reality는 같은 디렉터리의 `REALITY.FC`를 이름으로 연다.
DOS는 파일 이름의 대소문자를 구분하지 않으므로,
워커는 Emscripten 메모리 파일 시스템에 소문자 이름의 심볼릭 링크를 따로 만든다.

10월 8일 커밋 `4be875b`는 첫 페이지 문구를 natively에서 running in the browser로
바꾸면서, x86 코드를 실행하는 것이 아니기 때문이라고 이유를 적었다.
README 첫 줄에는 아직 running natively in the browser가 남아 있다.

### CPU 속도는 바이트 단위 시계로 맞춘다

엔진은 CPU 속도를 초당 바이트 수 환경 변수 `UNREAL_CPUBPS`로 받는다.
작품마다 값이 다르고, 주석은 그 근거를 실제 하드웨어로 찍은 참조 영상에 둔다.

| 작품             | CPU 속도 값     | 주석이 밝힌 근거                                             |
| ---------------- | --------------- | ------------------------------------------------------------ |
| Unreal           | 21,450,000 B/s  | 기본값, World Vector 장면만 8배 빠른 CPU(`UNREAL_FASTPARTS`) |
| Second Reality   | 150,000,000 B/s | 1단계 보정값, 복셀 지형 장면만 75,000,000 B/s                |
| Crystal Dream II | 150,000,000 B/s | 참조 영상의 DX4-100                                          |
| Stars            | 300,000,000 B/s | 참조 영상의 Pentium 120                                      |

Second Reality의 복셀 지형 장면은 150M에서 실제 하드웨어 영상보다 정확히 두 배
빨리 돌았기 때문에 그 장면만 75M으로 낮췄다고 주석에 적혀 있다.
URL에 `?progcpu=0`을 붙이면 이 장면별 보정을 끌 수 있다.
사이클 타이밍을 정확히 옮긴다는 설명과 별개로,
어떤 기계를 흉내 낼지는 참조 영상과 비교해 정한 값이라는 뜻이다.

### 시간은 프레임 번호가 아니라 데모 초 단위다

VGA 프레임은 70.086Hz다.
워커는 프레임 번호 대신 엔진이 보고하는 데모 시각으로 프레임을 표시한다.
주석은 수직 총 라인 수를 바꿔 466라인, 14.808ms 프레임을 쓰는 Panic이라는 데모를
예로 드는데, 이 작품은 사이트에 공개되지 않았다.

엔진은 Web Worker에서 프레임 예산 없이 돌고,
화면 시계보다 최대 몇 프레임 앞서 계산해 둔다.
기본 선행량은 18프레임, 약 250ms이며,
오디오 출력 지연과 바쁜 브라우저를 감당하기 위한 여유다.
메인 스레드는 도착한 프레임 중 지금 보여야 할 가장 새 프레임만 그리고,
늦은 프레임은 버린다.

### 화면과 소리는 소리 쪽 시계에 묶는다

소리는 드라이버가 낸 8비트 DAC 출력을 AudioWorklet으로 내보낸다.
워클릿은 오디오 시각 T에 데모 시각 P가 재생되고 있다는 기준점을 잡고,
화면 시계는 그 기준점에 맞춰 움직인다.
그래서 데모의 각 프레임은 자기 소리가 들릴 때 화면에 나온다.
데모가 사운드 카드를 잠시 멈추면 그 시간만큼 무음을 채워 시계가 멈추지 않게
한다.
Crystal Dream II는 체스 장면과 끝 메뉴 사이에 약 0.6초 동안 소리를 끊는다.

화면은 WebGL로 그린다.
320×200 인덱스 텍스처와 256색 팔레트 텍스처를 올리고,
셰이더가 팔레트를 찾아 색을 정한다.
VGA 팔레트의 6비트 값은 8비트로 늘린다.
WebGL이 없으면 2D 캔버스로 대신 그린다.

### VGA: Second Reality는 주사선마다 다시 합성한다

Second Reality는 기본으로 빔 정확(beam-accurate) VGA 모드로 돈다.
각 주사선을 빔이 그 줄을 그리던 순간의 비디오 메모리와 팔레트로 합성하는
방식이다.
주석에 따르면 이것으로 테크노 파트의 간섭 원 장면에서 화면 4분의 1 지점에 생기던
이음매가 사라졌다.
반대로 glenz 벡터 장면은 빔 아래에서 화면이 찢어지기 때문에,
프레임 전체를 한 번에 합성하는 방식으로 남겨 두었다.
`?beamvga=0`으로 끄고 비교할 수 있다.

### 사운드: GUS는 모델링하지 않았다

하드웨어 모델 목록에는 Sound Blaster만 있고, Gravis UltraSound는 없다.
그래서 GUS를 지원하는 작품도 모두 Sound Blaster 계열로 재생한다.

| 작품             | 고른 장치와 설정                | 브라우저로 나가는 소리                      |
| ---------------- | ------------------------------- | ------------------------------------------- |
| Unreal           | 설정 화면의 키 입력으로 선택    | 20kHz                                       |
| Second Reality   | SoundBlaster Pro, High quality  | SB Pro의 40kHz 스테레오를 평균한 20kHz 모노 |
| Crystal Dream II | SoundBlaster, 44000Hz           | DSP 시간 상수 234, 45,454Hz 8비트 모노      |
| Stars            | Sound Blaster Pro를 스스로 찾음 | DSP 시간 상수 D2h, 21,739Hz 8비트 모노      |

데모의 설정 화면은 사람이 아니라 스크립트가 답한다.
환경 변수 `UNREAL_KEYS`에 프레임 번호와 키를 적어 두면,
엔진이 에뮬레이션한 8042 키보드 컨트롤러로 그 키를 넣는다.
Second Reality는 설정 화면이 26번 프레임에 키보드 버퍼를 비우므로,
40번 프레임까지 기다렸다가 오른쪽 화살표 세 번과 Enter를 넣는다.
Crystal Dream II는 560번과 720번 프레임에 키를 넣어 그래픽 설정 화면을 넘긴다.
이 스크립트가 끝난 뒤에야 사용자의 키가 데모에 닿으므로,
Crystal Dream II의 끝 메뉴는 방향키와 Enter로 직접 조작할 수 있다.

## 원본을 바꾸는 선택 기능

### Smooth City

Second Reality의 도시 비행 장면에만 있는 선택 기능이며 기본은 꺼져 있다.
켜면 카메라 애니메이션 기록 사이에 보간한 기록을 하나씩 넣은 125KB짜리 데이터
`U2E_2X.0AB`를 쓴다.
원래 초당 35장이던 그림이 70장이 되고, 그동안은 CPU도 더 빠르게 돈다.
다각형을 정수 픽셀로 반올림하지 않고 투영해 느린 움직임에서 모서리가 한 픽셀씩
튀지 않게 하고, 구로 셰이딩 색도 픽셀마다 보간한다.
카메라 롤을 다시 만든 버전과 그 이전 버전이 함께 들어 있다.
사이트는 꺼진 상태가 원본이라고 분명히 적는다.

### Crystal Dream II AI Remaster

Crystal Dream II에는 AI Remaster 체크 상자가 있다.
이것은 재컴파일한 원본이 아니라 `cd2-recomp`라는 별도 프로젝트에서 만든
재구성판이다.
사이트 설명으로는 데모를 파트별로 C로 다시 만들어 화면 해상도와 주사율에 맞춰
그리고, 그림은 AI로 확대한 비트맵을 쓴다.
엔진 주석에 따르면 WebGL2로 장치 픽셀 해상도에서 매 `requestAnimationFrame`마다
그리고, 소리는 같은 wasm의 두 번째 인스턴스가 워커에서 섞는다.
같은 `CD2.EXE`를 읽는다.

`build/wasm/cd2-remaster/upscaled/`의 설명 파일 37개 중 36개는
모델 `realesrgan-x4plus-anime`, 배율 4를 적고 있고,
나머지 하나는 글자용 `letters`다.
상자를 체크하기 전에는 아무것도 내려받지 않고,
체크하면 모든 비트맵을 내려받아 디코딩하고 GPU에 올린 뒤에야 시작 버튼이
돌아온다.
커밋 메시지에는 와이드스크린 장면, 화면 가장자리까지 그리는 별 배경,
팔레트 섞기 제거 같은 변경이 적혀 있다.

### 그 밖의 옵션

| 옵션          | 내용                                                                      |
| ------------- | ------------------------------------------------------------------------- |
| Section       | 데모가 원래 갖고 있던 시작 지점에서 실행, DOS 명령 줄 인자로 넘긴다       |
| Fullscreen    | VGA 모니터처럼 4:3으로 표시                                               |
| CRT Scanlines | 어두운 주사선과 약간의 흐림, 꺼진 상태가 원본                             |
| Pause         | 화면을 탭하거나 클릭해 정지, 정지 중 카메라 버튼으로 원래 해상도 PNG 저장 |

원래 출력이 70Hz이므로 사이트는 70Hz 또는 140Hz 이상 화면에서 가장 부드럽게
보인다고 안내한다.

## 저작권과 공개 범위

크레딧은 네 작품의 제작 그룹을 밝히고, 모두 데모신에 무료로 공개된 작품이라고
적는다.
처음에는 네 작품 모두 프리웨어(freeware)로 공개되었다고 적었는데,
10월 7일과 8일 커밋이 이를 지금 문구로 바꾸었다.
두 커밋 메시지는 문서로 프리웨어임이 확인된 것은 Future Crew 작품뿐이라고 이유를
남겼다.
Triton과 NoooN 작품의 배포 조건은 작성자도 문서로 확인하지 못했다는 뜻으로
읽힌다.
제작 그룹에게 허락을 받았다는 언급은 저장소와 사이트 어디에도 없다.
원본 실행 파일은 수정 없이 저장소 `original/`에 그대로 들어 있고,
사이트가 이를 내려받아 돌린다.
사이트 글꼴은 VileR의 IBM VGA 8x16이며 CC BY-SA 4.0 라이선스 파일을 함께 둔다.

방문 기록에 대해서는 IP 주소, 추적 쿠키,
개인 식별자 없이 익명으로 센다고 적었다.
`bbs.js`의 방문 기록은 시작 버튼을 누를 때와 페이지를 떠날 때 이벤트를 보내지만,
쿠키나 저장된 ID 없이 이벤트끼리 연결하지 않는다고 주석에 적혀 있다.
`telemetry.js`의 디버그 원격 측정은 `*.trycloudflare.com` 터널에서만 켜지고,
공개 사이트에서는 돌지 않는다.

## AI로 만들었는가

README와 사이트는 이 변환을 사람이 했는지 에이전트가 했는지 밝히지 않는다.
AI라는 말이 나오는 곳은 Crystal Dream II의 AI Remaster와 AI로 확대한 그림뿐이다.
작성자는 HN 스레드에 한 번 답했는데, 이 데모들이 90년대 초에도 지금도 놀랍다는
감사 인사였고 제작 방식에는 답하지 않았다.[^treylorswift]

그런데도 HN 토론의 상당 부분은 이 프로젝트가 AI로 만들어졌다는 전제 위에서
진행됐다.
Retr0id는 How It Works의 네 번째 단계를 인용하며,
LLM이 테스트 절차 문서를 사용자용 설명에 흘려 넣는 것이 재미있다고
꼬집었다.[^Retr0id]
bananaboy는 최근 본 AI 역컴파일·재컴파일 프로젝트가 모두 이 방식이었다며,
비교해서 고른 방식이라기보다 AI로 이식을 밀어붙이기 쉬운 방식으로 보인다고
했다.[^bananaboy]
공개된 JavaScript 주석이 내부 노트 번호(`SECOND_NOTES 15`,
`NOTES 57`)와 단계 이름(Phase 1, Phase 2 capture)을 자주 언급하는 것도 이런
추측과 어울리지만, 이것만으로 제작 방식을 단정할 수는 없다.
이 판단은 해석이며 저장소가 확인해 주는 사실은 아니다.

## 비평

### 검증했다는 주장을 검증할 수단이 공개되지 않았다

이 프로젝트의 가장 강한 주장은 결과를 에뮬레이터와 이벤트 단위로 대조했다는
것이다.
하지만 변환기, 기준 에뮬레이터, 대조 로그,
하드웨어 모델 소스가 모두 저장소 밖에 있다.
사용자가 확인할 수 있는 것은 빌드된 wasm과 화면에 보이는 결과뿐이다.
주석이 가리키는 `SECOND_NOTES`나 `CD2.md` 같은 문서가 공개되지 않는 한,
사이클 타이밍을 그대로 담았다는 말은 출처의 설명으로만 받아들여야 한다.
게다가 CPU 속도 자체를 참조 영상에 맞춰 장면별로 조정했다는 점은,
정확성의 기준이 특정 기계가 아니라 특정 녹화 영상이라는 뜻이기도 하다.

### 기록한 경로만 옮기는 방식의 한계를 말하지 않는다

실행 중에 CPU가 실제로 지나간 블록만 기록해 옮긴다면,
기록 때 지나가지 않은 코드는 결과물에 없다.
Retr0id는 이 방식이 항상 같은 코드를 실행하는 비대화형 프로그램에서만 통한다고
지적했다.[^Retr0id-2]
네 작품은 대체로 정해진 순서로 흐르는 데모라 이 한계가 잘 드러나지 않지만,
Crystal Dream II의 끝 메뉴처럼 사용자가 조작하는 부분이 있다.
기록하지 않은 경로에 들어가면 어떻게 되는지,
메뉴의 모든 분기를 기록했는지는 사이트 어디에도 나오지 않는다.
설정 화면을 키 스크립트로 넘기는 것도 같은 맥락으로 읽힌다.
기록할 때와 같은 입력을 같은 프레임에 넣어야 같은 경로를 탄다는 해석이
가능하지만, 저장소가 이를 설명하지는 않는다.

### 이미 있는 도구 대신 이 방식을 고른 이유가 없다

Retr0id는 사이클 정확 에뮬레이션과 비교해 무엇이 나은지 물었다.[^Retr0id]
pjc50은 사이클 정확성은 최적화를 막아 비싸며,
설명대로라면 결국 사이클 정확 에뮬레이션을 사전 컴파일(AOT)한 것 아니냐고
되물었다.[^pjc50]
whizzter는 느린 에뮬레이션에서 하드웨어 체크포인트를 얻어 두고,
그 사이를 일괄 처리하는 이점을 짐작하면서도,
그럴 바엔 영상을 녹화하면 되지 않느냐고 농담했다.[^whizzter]
petterroea는 이미 WebAssembly DOS 에뮬레이터가 있다며 더해진 가치가 적다고
봤다.[^petterroea]
프로젝트는 이 질문에 답하지 않는다.
DOSBox 계열을 브라우저에서 돌리는 것과 비교해 무엇이 다른지,
예를 들어 CPU 부하나 타이밍 일관성에서 어떤 이득이 있는지를 수치로 보여 주지
않으니 방식의 가치는 독자가 짐작해야 한다.

### 원본을 그대로 보여 준다는 약속과 원본 바꾸기가 한 페이지에 있다

사이트는 꺼진 상태가 원본이라는 말을 여러 옵션에서 반복하며,
원본 충실성을 앞세운다.
그런데 같은 페이지에서 Smooth City는 카메라 데이터를 바꾸고,
AI Remaster는 그림을 생성 모델로 다시 그린다.
velo_aprx는 30년 가까이 데모신에서 활동했다며,
AI가 데모신에 들어오지 않았으면 한다고 했다.
특히 AI Remaster 옵션이 싫다며,
원래 그렇게 보이거나 들리도록 만든 작품이 아니라고 했다.[^velo_aprx]
jasomill은 도구를 쓴 스피드런과 쓰지 않은 스피드런이 공존하듯 둘 다 설 자리가
있지만, 어느 쪽인지 속이지 않는 것이 핵심이라고 답했다.[^jasomill]
기본값을 원본으로 두고 이름표를 붙인 점은 jasomill의 기준을 지킨다.
하지만 원작자의 허락 여부를 밝히지 않은 채 리마스터를 얹는 일이
데모신 관례에서 어떻게 받아들여지는지는 별개의 문제로 남는다.

## 트레이드오프

### 영상 대신 실행하는 이유

이 프로젝트가 녹화 영상보다 나은 점은 화질이다.
Sharlin이 사람의 노력이 없는데 무슨 의미가 있느냐,
넘쳐나는 영상을 보면 되지 않느냐고 묻자,
Karliss는 일부 데모 효과는 어떤 영상 인코더로도 감당이 안 되어,
직접 실행해야 제대로 볼 수 있다고 답했다.[^Karliss]
Retr0id도 대부분의 녹화본이 원래 프레임률이 아니고 압축 왜곡이 있다고
거들었다.[^Retr0id-3]
mrob은 더 큰 문제로 CRT의 깜빡임이 없다는 점을 들었다.
샘플 앤 홀드 방식의 흐림 때문에 스크롤 글자가 읽기 어려워지며,
프레임을 두 배로 늘리고 한 장씩 검게 비우는 소프트웨어 블랙 프레임 삽입으로
보완할 수 있다고 했다.[^mrob]
사이트의 70Hz 안내는 이 문제의 절반만 다루는 셈이다.

### 정확한 타이밍과 당시 하드웨어의 다양성

vardump는 1993년 PC는 386SX-16부터 Pentium 66MHz까지 성능 차이가
20배가 넘었으므로,
사이클 정확성이 이 시대 데모에는 별 도움이 안 된다고 했다.[^vardump]
EvanAnderson은 Second Reality에서 칼이 물 위로 얼마나 올라오는지가,
CPU와 비디오 카드 성능의 척도였다고 기억했다.
음악에 맞춰 넘어가는 데모는 빠른 기계에서 효과를 더 많이 보여 줬다고
덧붙였다.[^EvanAnderson]
demoscene-recomp가 CPU 속도를 참조 영상의 DX4-100이나 Pentium 120에 맞춘 것은
결국 여러 정답 중 하나를 고른 것이다.
그 선택 덕분에 재현은 일관되지만, 사용자가 보는 것은
그 기계에서의 한 가지 실행이다.

### 브라우저에서 돌리는 비용

mrweasel은 Second Reality가 1993년 PC에서 아마 8MB 이하의 메모리로 돌았을 텐데
브라우저에서는 그 20배는 쓸 것이라고 했다.[^mrweasel]
bananaboy는 Second Reality가 리얼 모드에서 XMS나 EMS 없이 640KB로 돈다고
정정했다.[^bananaboy-2]
Second Reality의 wasm만 10.5MB이니,
원본 실행 파일 약 1.4MB와 데이터 약 1MB에 비해 상당히 커진 것은 사실이다.
AI Remaster는 모든 확대 비트맵을 시작 전에 내려받아 GPU에 올리므로,
처음 체크할 때 내려받는 양과 GPU 메모리 부담이 더 크다.

## 함정

- GUS 음원은 들을 수 없다. GUS를 지원하는 작품도 Sound Blaster 계열로 재생하므로 당시 GUS로 듣던 소리와 다르다.
- 첫 페이지 How It Works는 1992년과 1993년 작품이라고 적지만 Stars는 1995년 작품이다. README는 1992 to 1995로 고쳤다.
- 첫 페이지 아래쪽 키 안내는 1부터 3까지 선택한다고 적지만 메뉴에는 네 작품이 있고, 스크립트는 4번 키도 받는다.
- AI Remaster를 켠 상태는 원본이 아니다. 화면 비율, 그림, 일부 효과가 바뀐다.
- 저장소에는 라이선스가 없고 원본 실행 파일이 그대로 들어 있다. 포크하거나 다른 곳에 다시 올릴 때 배포 조건을 따로 확인해야 한다.
- momocowcow는 BBS 화면의 ASCII 아트에 Trade War 2002가 보이는데 크레딧이 없다고 지적했다.[^momocowcow] 저장소 크레딧에는 글꼴 외의 ASCII 아트 출처가 적혀 있지 않다.
- 소스와 설명에서 확인한 내용이다.

## 기억할 원칙

### 보존 프로젝트는 무엇을 원본으로 삼았는지를 함께 남겨야 한다

이 프로젝트에서 원본은 하나가 아니다.
원본 실행 파일이 있고, 그 파일이 돌던 수많은 기계가 있고,
작성자가 기준으로 삼은 참조 영상이 있다.
demoscene-recomp는 실행 파일을 손대지 않고 내놓은 대신,
어떤 기계를 흉내 낼지는 영상에 맞춰 골랐고,
사운드 카드는 Sound Blaster로 고정했다.
이런 선택은 보존 작업에서 피할 수 없지만,
그 선택을 소스 주석 깊숙이 두면 사용자는
자기가 보는 것이 원작의 어느 판인지 알 수 없다.
재현 결과를 내놓을 때는 기준 기계, 기준 장치,
그리고 그 기준을 검증한 방법까지 사용자가 볼 수 있는 곳에 적어야
원본 충실성이라는 약속이 의미를 갖는다.

---

[^treylorswift]: <https://news.ycombinator.com/item?id=50003653>

[^Retr0id]: <https://news.ycombinator.com/item?id=50003310>

[^bananaboy]: <https://news.ycombinator.com/item?id=50003815>

[^Retr0id-2]: <https://news.ycombinator.com/item?id=50004041>

[^pjc50]: <https://news.ycombinator.com/item?id=50004162>

[^whizzter]: <https://news.ycombinator.com/item?id=50004745>

[^petterroea]: <https://news.ycombinator.com/item?id=50005597>

[^velo_aprx]: <https://news.ycombinator.com/item?id=50004677>

[^jasomill]: <https://news.ycombinator.com/item?id=50012632>

[^Karliss]: <https://news.ycombinator.com/item?id=50003769>

[^Retr0id-3]: <https://news.ycombinator.com/item?id=50003687>

[^mrob]: <https://news.ycombinator.com/item?id=50004911>

[^vardump]: <https://news.ycombinator.com/item?id=50003510>

[^EvanAnderson]: <https://news.ycombinator.com/item?id=50005971>

[^mrweasel]: <https://news.ycombinator.com/item?id=50003521>

[^bananaboy-2]: <https://news.ycombinator.com/item?id=50003994>

[^momocowcow]: <https://news.ycombinator.com/item?id=50005376>
