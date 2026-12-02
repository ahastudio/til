# SculptForge

<https://sculptforge.app/>

<https://github.com/islandmed/SculptForge>

## 소개

SculptForge는 Windows, macOS, Linux에서 돌아가고 Android 초기 테스트 빌드도 있는
무료 오픈소스 3D sculpting 앱이다.
저장소의 설명은 조밀한 메시, remesh, 페인팅, 내장 AI(이미지와 텍스트에서 3D로),
Unreal로 보내기, 게임용 LOD, Gaussian splat, OpenUSD를 내세운다.
계정도 구독도 없고 앱 안의 기능은 유료로 막히지 않는다고 README는 말한다.

2026년 12월 2일 기준으로 저장소는 2026년 10월 21일에 만들어졌고, 별 821개와 포크
105개를 가졌다.
언어 비중은 C++ 81.8%, HTML 10.3%, Python 5.3%다.
커밋 목록의 마지막 쪽 번호가 4,959이고 최근 릴리스는 v0.15.2(12월 2일),
v0.15.1과 v0.15.0(12월 1일), v0.14.8에서 v0.14.6(11월 30일)이다.
라이선스는 GPL-3.0 이상에 SculptForge Scripting Exception을 더한 것이다.

저장소의 홈페이지 필드는 `islandmed.github.io/SculptForge/`이고 이 주소는
`sculptforge.app`으로 이동한다.
사이트 문구는 이 앱을 VFX와 애니메이션과 게임을 위한 sculpting 앱으로 소개한다.

## 주요 기능

| 영역                | 내용                                                                                                                                    |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| sculpting           | Standard, Clay, Smooth, Move, Inflate, Crease, Flatten, Pinch 등의 브러시, X/Y/Z 대칭, 펜 압력, 스트로크 종류와 알파                    |
| 마스크와 파트       | 모든 브러시가 존중하는 마스크, face group과 가시성 제어, 파트(Part)별로 따로 undo 이력을 가진 여러 메시                                 |
| 토폴로지            | voxel remesh, Quad Remesh(목표 개수, 대칭, face group 따르기), Project Detail, Loop subdivision, quadric decimation, 다단계 subdivision |
| 페인트              | vertex paint, UV 맵 위의 텍스처 페인팅(xatlas 자동 UV, 1K에서 8K 텍스처, 페인트 레이어와 블렌드 모드)                                   |
| layer와 blend shape | sculpt layer가 blend shape로 동작하고 가중치와 재생을 지원한다                                                                          |
| 폴리곤 모드         | 점, 모서리, 면을 골라 Extrude, Inset, Bevel, Edge loops를 쓴다(0.14에서 추가)                                                           |
| 의류                | 실제 크기의 재봉 패턴을 cloth 브러시로 드레이프한다                                                                                     |
| 프로젝트            | `.sfproj` 프로젝트 파일, 자동 저장, 무제한 undo                                                                                         |

경험 있는 sculptor를 위해 첫 실행에서 Classic sculpting keys를 고를 수 있고,
OBJ, FBX, glTF, USD와 GoB 형식을 따르는 Bridge로 모델을 가져온다.

## 파이프라인과 자동화

- LOD 체인을 한 번에 만들고 blend shape가 모든 단계에 남는다.
- Send to Unreal은 플러그인 없이 실행 중인 Unreal Editor(같은 컴퓨터나 LAN)에
  에셋을 보내거나 갱신한다.
- FBX(LOD 그룹, blend shape), glTF/GLB(morph target), OpenUSD(UsdSkel blend
  shape), OBJ, PLY, STL을 내보낸다.
- Blender 4.2 이상 add-on으로 Blender와 SculptForge 사이를 오가며 변환과 재질과
  modifier를 유지한다.
- Gaussian splat은 폰 캡처를 참조로 열거나 watertight 메시로 바꾼다.
- ComfyUI와 양방향으로 연결되고, ComfyUI-SculptForge 노드로 remesh와 LOD와
  내보내기를 돌린다.

자동화의 중심은 이름 붙은 명령 레지스트리다.
`sculptforge-cli`가 모든 작업을 headless로 돌리고, 내장 MCP
서버(`sculptforge-cli --mcp`)가 Claude Code, Claude Desktop, Codex CLI 같은 MCP
클라이언트에 같은 명령을 도구로 내보낸다.
로드맵은 모든 동작이 UI와 스크립트와 AI에서 부를 수 있는 이름 붙은 명령이라는
점을 차별점으로 꼽는다.

명령 예는 다음과 같다.

```sh
# LOD 체인
sculptforge-cli -c 'open path=rock.obj; export_lods path=out/rock.glb levels=4 ratio=0.5'

# 정적 메시를 LOD 4단계로 Unreal에 보내기
sculptforge-cli -c 'open path=statue.obj; unreal_send destination=/Game/Props height_cm=200 lods=4'

# 폰 캡처에서 watertight 기본 메시 만들기
sculptforge-cli -c 'open path=scan.ply; splat_transform rotate_x=180 fit=true; splat_clean; splat_to_mesh resolution=256; export_glb path=base.glb'
```

## AI 기능과 개인정보

AI 기능은 선택이고 쓰기 전에는 꺼져 있다.
앱은 텔레메트리도 계정도 자체 서버도 없고, 하루에 한 번 새 버전이 있는지
웹사이트의 작은 파일을 받는 확인만 한다.
이 확인은 Preferences의 Updates에서 끈다.

AI 기능은 세 가지다.
Brush Lab은 “dry cracked mud” 같은 설명을 슬라이더가 달린 레시피 브러시로 만들고
말로 다듬게 한다.
기본은 Pollinations.ai가 호스팅하는 오픈 모델이고, 로컬 Ollama가 오프라인
대체다.
Claude나 OpenAI 호환 엔드포인트도 쓸 수 있다.
Generate 3D는 스케치나 콘셉트 아트나 설명을 sculpt할 수 있는 모델로 바꾸며,
Hugging Face Spaces의 Hunyuan3D, TRELLIS.2, Stable Fast 3D를 무료로 쓰거나
fal.ai, Meshy, Hyper3D, Tripo, 자신의 ComfyUI를 쓴다.
세 번째는 Claude Code 같은 AI 도구가 열려 있는 창에서 큰 형태를 잡는 live
mode다.[^ai-page]

live mode는 코드를 보여 주고 사용자가 누를 때까지 아무것도 하지 않고, 모든
단계가 “AI:”라는 이름의 undo 한 번으로 남으며, 프로젝트 밖의 파일이나 스크립트
실행이나 네트워크는 먼저 묻는다고 설명한다.[^ai-page]
외부 서비스에 처음 요청하기 전에는 무엇이 어디로 가고 누가 비용을 내는지 보여
주고 Allow를 눌러야 하며, API 키는 운영체제 키체인에 둔다.
AI가 만든 파트에는 제공자와 모델과 날짜와 앱 버전을 담은 출처 태그가 붙고 glTF와
USD에 남는다.
Preferences의 Enable AI features 스위치나 `SF_AI=off`, `--no-ai`가 AI를 끄고
잠근다.

모델마다 라이선스가 따로 있어서 예를 들면 Tencent의 Hunyuan3D는 EU, UK, 한국에서
사용이 허가되지 않는다고 사이트가 밝힌다.[^ai-page]

## 설치

Windows 설치 파일, macOS dmg, Linux AppImage가 릴리스에 있고 `.deb`, `.rpm`,
ARM64, 포터블 zip, Arch 패키지도 `install/`에 있다.
Android는 앱 스토어에 없고 `.apk`를 직접 설치하며, 테스트 빌드마다 서명 키가
달라서 기존 앱을 지우고 새로 설치해야 한다.
빌드는 아직 코드 서명이 되어 있지 않아서 macOS에서는 앱을 우클릭해 Open을,
Windows에서는 SmartScreen에서 More info 다음 Run anyway를 고른다.

한 줄 설치 명령도 있다.

```sh
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/islandmed/SculptForge/main/install/install.sh | sh

# Windows (Scoop)
scoop bucket add sculptforge https://github.com/islandmed/scoop-sculptforge
scoop install sculptforge
```

## 라이선스와 후원 모델

GPL-3.0 이상 라이선스에 SculptForge Scripting Exception 1.0이 붙는다.
이 예외는 GPLv3 7조의 추가 허가이고, Python API(`sculptforge` 모듈), 명령줄, MCP
서버, plug-in SDK로만 SculptForge와 상호작용하는 스크립트와 add-on과 도구는 어떤
라이선스든 쓸 수 있다는 내용이다.
프로그램 자체와 그 바인딩은 GPLv3로 남고, 만든 모델은 사용자의 것이다.

모든 릴리스는 모두에게 무료이고 버그와 보안 수정은 같은 날 모두에게 나간다.
Member는 월 5달러나 연 48달러로, 다음 버전을 먼저 받고(2027년부터는 릴리스마다
약 2주 먼저) 월간 기능 투표와 한 달에 한 번의 보장된 요청을 얻는다.
처음 100명은 Founding Member이고 가격이 고정된다.
Studio는 개별 견적으로 격리된 빌드와 고정 버전과 오프라인 서명 설치 파일과
지원을 준다.
외부 풀 리퀘스트는 한 번의 Contributor Licence Agreement 동의가 필요하다.

## 만드는 방식

사이트의 “How SculptForge is built” 페이지는 작은 팀이 AI 에이전트 무리를
지휘한다고 설명한다.
에이전트가 계획하고 코드를 쓰고 테스트하고 리뷰하며, 사람은 방향을 정하고 중요한
결정을 한다.[^how-built]
변경은 Windows, macOS, Linux의 자동 테스트와 NVIDIA GPU가 있는 실제 Windows PC,
병합 전 코드 리뷰, 파일 형식과 네트워크 부분의 보안 리뷰, 브러시 감각의 아티스트
QA를 거친다고 한다.[^how-built]
큰 변경은 짧은 계획서를 먼저 리뷰하고, 새 코드의 복붙과 긴 함수와 안 쓰는 설정과
테스트 없는 파일을 검사하며, 매주 영역별 건강 보고서와 매월 단순화와 삭제만 하는
정리 작업을 한다.[^how-built]
돈과 법적 조건과 보안은 에이전트의 말만으로 나가지 않고 사람이 정한다고
쓴다.[^how-built]

## 분석

### 제품의 축은 속도, 완결성, 개방성의 조합이다

로드맵은 이기려는 지점을 다섯 가지로 쓴다.
시작이 즉각적이고 수천만 폴리곤에서도 반응하는 sculpt 전용 도구, 일급 Linux
지원, 경험 있는 sculptor에게 익숙한 조작, 모든 동작이 이름 붙은 명령인 스크립팅,
무료 AI(내장 또는 직접 연결)다.
반대로 모든 sculpting 앱의 모든 기능과 렌더링과 애니메이션(Blender를 쓰라고
한다)은 아직 겨루지 않는다고 밝힌다.
범위를 sculpt와 그 앞뒤 파이프라인으로 좁혀서, 기능 목록 경쟁 대신 Unreal과
Blender와 USD로 이어지는 연결에 힘을 싣는 구성이다.

### 이 저장소에서 에이전트는 개발 방식이면서 제품 인터페이스다

에이전트는 두 곳에 나온다.
만드는 쪽에서는 에이전트 무리가 코드를 쓰고, 쓰는 쪽에서는 MCP 서버와 live
mode로 AI 도구가 앱을 조작한다.[^how-built][^ai-page]
두 사용이 같은 명령 레지스트리를 공유하므로 UI의 모든 동작이 곧 에이전트용
API라는 구조다.
이는 이 문서의 해석이다.

### 후원 모델은 소스와 릴리스를 열어 두고 시간과 영향력을 판다

소스는 GPL로 열려 있고 모든 릴리스가 무료이며, 멤버십은 다음 버전을 먼저 받고
기능 투표와 요청에 영향을 주는 권리를 판다.
스튜디오 쪽은 격리된 빌드와 정책 파일과 지원이다.
기능을 막는 것이 아니라 일정과 방향에 대한 접근을 파는 구조로 읽힌다.

## 비평

### 품질 보증의 근거가 프로젝트 스스로의 서술이다

만드는 방식 페이지는 자동 테스트, 코드 리뷰, 보안 리뷰, 아티스트 QA, 건강
보고서를 나열하지만 수치는 싣지 않는다.
커밋 수와 릴리스 간격이 빠르다는 점은 저장소에서 보이지만 결함률이나 회귀 빈도나
테스트 범위는 사이트와 README에 없다.
사이트의 사용 후기도 프로젝트가 고른 문장이다.

### “무료” 약속과 멤버 선공개 사이에 긴장이 있다

README는 앱 안의 어떤 것도 유료로 막히지 않고 모든 릴리스가 모두에게 무료라고
말한다.
동시에 멤버는 2027년부터 릴리스마다 약 2주 먼저 받는다.
소스가 공개되어 있어서 기다리면 같은 것을 얻지만, 일정에 쫓기는 스튜디오에게
2주는 가치 있는 차이다.
무료의 범위가 기능이 아니라 시간으로 갈린다는 점을 문구가 바로 드러내지는
않는다.

### 무료 AI 경로는 외부 서비스와 모델 라이선스에 기댄다

기본 Brush Lab은 Pollinations.ai의 호스팅 모델에, 기본 Generate 3D는 Hugging
Face Spaces의 무료 데모에 의존한다.
이 서비스들의 제공 조건이 바뀌면 무료 경로도 바뀐다.
모델 라이선스도 지역에 따라 갈려서 Hunyuan3D는 EU와 UK와 한국에서 허가되지
않는다고 사이트가 밝힌다.[^ai-page]
한국의 사용자는 이 기본 경로의 한 모델을 쓸 수 없다는 뜻이다.

### 프로젝트가 젊고 배포 보안이 초기 단계다

저장소는 6주 남짓 되었고 빌드는 코드 서명이 되어 있지 않으며 Android 서명 키는
테스트 빌드마다 바뀐다.
한 줄 설치는 `curl ...
| sh` 형태로 스크립트를 바로 실행한다.
체크섬 파일을 제공하지만(Android) 설치 스크립트 경로의 검증 방식은 README에
설명이 없다.

## 인사이트

### 에이전트가 짓는 오픈소스에서는 릴리스 속도가 신뢰의 문제가 된다

새 버전이 거의 매일 나가는 프로젝트는 사용자가 따라가야 할 변경량도 같이 늘린다.
그래서 만드는 방식 페이지가 강조하는 게이트(계획 리뷰, 자동 검사, 정리 작업)는
속도를 늦추는 장치가 아니라 속도를 유지하게 하는 장치로 읽힌다.
이 접근이 오래가는지는 정리 작업이 실제로 기술 부채를 줄이는지에 달려 있고,
6주의 이력으로는 가릴 수 없다.
이는 이 문서의 해석이다.

### copyleft 본체와 느슨한 경계의 조합은 add-on 생태계를 겨냥한다

GPL은 본체를 열어 두고, Scripting Exception은 Python API와 명령줄과 MCP와
plug-in SDK 바깥의 도구를 어떤 라이선스로도 내게 한다.
이 경계 덕분에 상용 스튜디오 도구와 에이전트가 소스 공개 의무 없이 붙을 수 있다.
GCC 런타임 라이브러리 예외처럼 copyleft 프로그램의 인터페이스를 느슨하게 여는
설계와 같은 계열이다.
이는 이 문서의 해석이다.

### MCP를 일급 인터페이스로 둔 앱은 UI 밖에서도 완결되어야 한다

모든 동작이 이름 붙은 명령이면 앱은 사람의 UI 없이도 쓸 수 있어야 하고, 그러려면
상태와 undo와 파일 형식이 명령 단위로 정리되어야 한다.
live mode가 단계마다 undo 하나를 남기는 것이 그 예다.
에이전트가 조작하는 데스크톱 앱의 승인과 감사 장치가 어떤 모양이어야 하는지에
대한 초기 사례로 볼 수 있다.
이는 이 문서의 해석이다.


---

[^how-built]: SculptForge, [How SculptForge is built](https://sculptforge.app/how-its-built.html), 2026-12-02

[^ai-page]: SculptForge, [AI tools in SculptForge](https://sculptforge.app/ai.html), 2026-12-02
