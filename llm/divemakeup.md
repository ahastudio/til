# Dive Makeup

<https://dive.makeup/>

<https://github.com/web-casa/divemakeup>

HN 토론: <https://news.ycombinator.com/item?id=50947359> (281점, 122개 댓글)

GN 토론: <https://news.hada.io/topic?id=39246>

## 소개

Dive Makeup은 OpenAI의 [Skydive](openai-skydive.md)에
대한 오픈소스 대안을 표방하는 데스크톱 AI 도우미다.
화면을 실시간으로 관찰하고 음성으로 안내하면서 화면 위에 주석 원을 그려 주며,
사용자가 허용하면 컴퓨터를 직접 조작하기도 한다.
사이트의 첫 문구는 허용한 화면만 관찰하고
마우스와 키보드 쓰기를 격리된 잠금 뒤에 둔다는 약속이다.
순수 Go와 [MyGo](https://github.com/egoist/mygo) 네이티브 GPU로 구현했고
Electron이나 WebView 없이 상주 메모리 약 30MB를 쓴다고 한다.
macOS 14 이상, Windows 10/11,
Linux(Wayland와 X11)를 지원하며 라이선스는 Apache-2.0이다.
저장소는 2026년 12월 17일에 만들어졌고 v0.5.2가 12월 19일에 릴리스되었으며,
프로젝트 사이트와 README에는 비교 대상인 Skydive와 ChatGPT가
OpenAI의 상표이고 이 프로젝트는 OpenAI와 무관하다는 문구가 있다.

### 사이트의 구성

프로젝트 사이트는 화면에서 대상 컨트롤을
눌러 읽기 전용 Whiteboard DSL v2가 그리는 60fps 주석을 보고,
M1.5로 전환해 350밀리초 승인 잠금을 체험하는 데모를 제공한다.
설치는 서명되고 공증된 .dmg와 Windows,
Linux 패키지를 받는 방식이며, 사이트는 3분 안에 설치된다고 소개한다.
Claude Desktop, Cursor, Codex에는 `dive-launcher --mcp-stdio`를 실행하도록
하는 `mcpServers` 설정 JSON 한 덩어리로 연결하고, 화면은 8개 언어로 제공된다.
자주 묻는 질문에는 키 없이 써 볼 수 있는지, 설치 직후 마우스와
키보드를 제어하는지, 자신의 주석을 되먹임으로 다시 보지 않는 방법,
API 키와 스크린샷의 저장 위치, OpenAI와의 관계가 있다.

### Skydive와의 비교

프로젝트의 비교표는 Skydive가 출시 시점에 macOS 26 이상만 지원하고
ChatGPT Pro와 Business에 묶인 폐쇄형 동반자라고 서술한다.
Dive Makeup은 이를 지원 운영체제, 오픈소스 감사 가능성,
사용자 소유 키(BYOK)로 쓰는 모델, 기본 권한, 안전 검증,
외부 에이전트와의 연동 여섯 가지 축에서 차별화한다.
이 표는 프로젝트 쪽의 서술이며 Skydive 쪽 칸은 프로젝트가 정리한 것이다.

### 모델 구성

모델은 네 단계로 나뉘고 각 단계는 사용자가 따로 고를 수 있다.
실시간 주 모델은 Qwen Omni, Gemini Live, OpenAI Realtime,
Doubao-Seed-Realtime, 사용자 지정 중에서 고른다.
L1 의사결정 계층은 로컬 규칙, Gemini Decision 2, Cloudflare Clef,
OpenAI Decisions, TypeSafe Jev 같은 decision model을 쓴다.
L2 접지 계층은 접근성 API(AX와 UIA)의 `ParentTitle > Name` 정보에
Set-of-Mark 겹침과 시각 언어 모델을 섞어 화면 요소를 찾는다.
L3 계획 계층은 DeepSeek, Claude, Ollama 같은 모델을 계획자로 쓴다고 사이트가
소개하며, 독립 음성 인식과 합성, 그리고 CLI 구독 브리지가 그 위에 놓인다.
사이트는 이 구성을 Free Cloud, Hybrid, Local,
Flagship 네 가지 프로필로 묶어 한 번에 바꿀 수 있다고 설명한다.
API 키는 운영체제 키체인에 보관하고, v0.5.2는 내장 llama-server와 Ollama,
LM Studio를 묶은 Local Engine을 주 모델과 각 역할에 쓸 수 있게 했다.
내장 Local Engine은 Ollama를 따로 설치하지 않아도 관리형 loopback llama-server를
띄워 Qwen3-VL이나 Gemma 4 같은 비전 모델을 오프라인으로 돌린다고 한다.
키 없이 시험할 수 있도록 오프라인 연습용 샌드박스 3개와
비용이 들지 않는 로컬 GuideMode도 들어 있다.

## 안전 구조

기본값은 읽기 전용 M1이며, 이 모드의 UI 바이너리에는
운영체제 쓰기 패키지가 링크되어 있지 않다고 한다.
마우스와 키보드로 쓰기 조작을 하는 M1.5는 사용자가 명시적으로 켜야 하고,
조작은 별도 프로세스인 `dive-broker`가 맡는다.
승인은 또 다른 운영체제 프로세스인 `dive-approval`의 창에서 이루어지며,
내용을 끝까지 읽고 350밀리초 동안 무장된 새 포인터 클릭을 해야 하고
키보드 활성화는 막혀 있다.
어떤 승인으로도 풀리지 않는 `window_close` 하한이 있어서
Cmd+Q, Alt+F4 같은 창 닫기 조작을 막는다.
비밀번호 관리자, 운영체제 인증 창, SecureInput 필드, 잠금 화면이 포커스를 받으면
캡처를 멈추거나 가리며, Private Mode는 관찰을 한 앱의 프로세스로 제한한다.
자기 자신의 LiveBar와 주석 창은 macOS의 `SCContentFilter`,
Windows의 `WDA_EXCLUDEFROMCAPTURE` 같은 운영체제 필터로 캡처에서 뺀다.
적대적 보안 시험 S01–S32와 Go 퍼징, 골든 프로토콜 픽스처,
실제 운영체제 E2E 검증이 이를 받친다고 설명한다.

외부 에이전트와는 공식 Go MCP SDK 기반의 `dive-mcp`가 stdio와
루프백 HTTP/SSE로 연결되고, 먼저 관찰하게 하는 Observe-First 보호와
15ms 이내의 선제 중지, 되돌리기 가능한 `ActionJournal`을 갖는다.
7개 바이너리(`dive-launcher`, `dive`, `dive-broker`,
`dive-approval`, `dive-supervisor`, `dive-runtime`,
`dive-mcp`)가 모두 `CGO_ENABLED=0`으로 6개 대상에 빌드된다.

## 시작하기

Go 1.27.5가 필요하고 `go build -o bin/ ./cmd/...`로
7개 바이너리를 만든 뒤 `./bin/dive-launcher --lang en`으로 실행한다.
`--doctor --json`은 네트워크 없이 읽기 전용으로 상태를 점검하고,
`--bench --json`은 로컬 마이크로 벤치마크를,
`--eval`은 오프라인 평가를, `--print-mcp-config`는 Claude Desktop과
Cursor와 Codex에 붙일 MCP stdio 설정 JSON을 출력한다.
macOS는 `.dmg`와 `.app.tar.gz`(Apple 공증 포함),
Windows는 `.msix`와 포터블 zip(SignPath Foundation 승인 전까지 서명 없음),
Linux는 `.deb`와 `.rpm`과 `.tar.gz`로 GitHub Releases에서 받는다.
프로젝트는 코드와 자산을 모두 처음부터 썼다는
clean-room 출처 문서와 ADR 6건, 코드 서명 정책 문서를 함께 공개한다.

## 분석

### 속도와 모델이 Skydive의 차별점이라는 지적

HN에서 f1ay는 Skydive가 다른 computer use 도구와 다른 점은 엄청난 속도이고
프로젝트 설명은 이를 정확히 담지 못한다고 했다.[^f1ay]
aussieguy1234는 Skydive가 화면을 계속 녹화하는 모델을 쓰므로
비슷한 모델이 나오기 전에는 오픈소스 재구현이 늘 더 느릴 것이라고
했고,[^aussieguy1234] oh_no도 이런 오픈소스 도구들이 Skydive를 독특하고
비싸게 만드는 부분을 복제하지 않는다고 했다.[^oh_no]
reassess_blind는 이런 로컬 복제본이 외부 실시간 API를 부르거나 스크린샷을
한 장씩 받는 일반 로컬 LLM을 쓸 뿐 Skydive의 스트리밍 영상 방식이 아니라고
설명했고,[^reassess_blind] Onavo는 하네스와 통합은 여전히 필요하며
오픈 모델이 몇 달 안에 따라잡을 것이라고 답했다.[^onavo]
Dive Makeup이 내세우는 부분은 모델이 아니라 안전한 하네스,
크로스 플랫폼, BYOK이며, 속도는 사용자가 고른 모델에 좌우된다.

### 설계의 무게중심이 모델이 아니라 권한 경계에 있다

프로젝트가 가장 공을 들인 것은 프로세스 분리, 읽기 전용 기본값,
격리된 승인 창, 사람이 개입하면 바로 멈추는 선제 중지다.
화면을 보고 마우스와 키보드를 움직이는 에이전트에서 위험은
오작동할 수 있는 쓰기 권한에 몰려 있다는 판단이 구조에 그대로 드러난다.
mikeperry212026은 컴퓨터를 조종하는 도구에
그만큼 많은 접근을 주는 것이 망설여지고 은행 계좌가
비워질 수도 있어 너무 위험하다고 했는데,[^mikeperry212026]
이 프로젝트의 읽기 전용 기본값은 정확히 그 우려를 겨냥한다.

## 비평

### 설계 우려는 도구가 아니라 접근 방식에 대한 것이다

LinXitoW는 Skydive가 기술적으로 인상적이지만,
앱이 MCP나 API나 접근성 기능을 구현하게 하는 편이
AI가 매 프레임 버튼 위치를 “보는” 것보다 훨씬 효율적이라고 했다.[^LinXitoW]
이에 bko는 영상이 궁극의 인터페이스이고 세상은 사람이 본다는 전제로 지어졌다며
스마트 도로와 카메라 달린 자율주행차 비유를 들었고,[^bko]
oliwary도 유지되지 않는 기업 소프트웨어까지 자동화할 수 있다는 점에서
도로를 새로 깔지 않고 지금 도로를 달리는 차를 만드는 것과 같다고 했다.[^oliwary]
cortesoft는 AI용 인터페이스와 사람용 인터페이스를 나누면 사람이 할 수 있고
AI가 못 하는 틈이 늘 남는다고 했고,[^cortesoft] SoftTalker는 모델이 앱의
API 지원보다 빨리 좋아질 것이라는 bitter lesson의 변형으로 읽었다.[^SoftTalker]
wodenokoto는 반론으로, 앱 제공자는 사람의 주의와
구독으로 돈을 벌기 때문에 자동화를 원하지 않으며
LinkedIn이나 Photoshop을 API로 열 리가 없다고 했다.[^wodenokoto]
Dive Makeup은 같은 원리를 쓰면서 MCP 서버도 함께 내놓아 두 방식을 겹쳐 놓는다.
결국 이 논쟁에서 프로젝트의 몫은 화면 기반 조작의
효율이 아니라 그 위험을 얼마나 줄이느냐에 있다.

### 감시 모델 자체에 대한 거부감

monksy는 Windows Rewind를 둘러싼 반발을 떠올리며
컴퓨터 전체를 AI로 자동화하고 추론 제공자에게 노출하는 이유를 물었다.[^monksy]
NitpickLawyer는 Rewind가 미움을 받은 것은 데이터가
Microsoft로 간다고 믿지 못했기 때문이며 데이터가 컴퓨터를
떠나지 않게 할 수 있다면 기술에는 가치가 있다고 답했다.[^NitpickLawyer]
mococa는 앱마다 MCP만 있으면 되고
화면을 계속 훑는 것은 원하지 않는다고 했다.[^mococa]
Dive Makeup의 로컬 엔진과 Private Mode,
비밀 자동 일시정지는 이 우려에 대한 응답이지만, 클라우드 모델을
고르면 화면 내용이 그 제공자로 간다는 사실은 사용자의 선택에 남는다.

### 출처와 일관성에 대한 의심

risyachka는 이것이 Skydive를 디컴파일해 LLM이 다른 언어로 다시 쓴 것이냐고
물었고, hebelehubele는 글에서 clean-room 구현이라고
밝힌다고 답했다.[^risyachka][^hebelehubele]
clean-room이라는 주장은 저장소의 출처 문서가 밝히는 프로젝트 쪽 설명이다.
또 jetbalsa는 OpenSky가 더 낫다고 추천했는데,
TomasEkeli는 OpenSky라는 이름의 서로 다른 프로젝트가 여럿 있어 혼란스럽고
상표 문제가 생길 수 있다고 지적했다.[^jetbalsa][^TomasEkeli]
이름이 Skydive를 직접 가리키는 프로젝트가 늘고
있어 사용자가 무엇을 설치하는지 구분하기 어렵다.

### 쓰임새와 비용

maxrev17은 단축키와 마우스가 있는데 컴퓨터에 천천히 말을 거는 이유를 모르겠다고
했고, 접근성 도구로는 훌륭하다고 덧붙였다.[^maxrev17]
dsdungeon은 Skydive가 같은 요금제에서 사용량 한도를 훨씬 빨리 소진한다고
했고, easytiger는 영상을 비전 모델에 계속 스트리밍하므로 지금 사용량도 많은
보조금을 받고 있을 것이라고 짐작했다.[^dsdungeon][^easytiger]
BYOK 모델에서는 비용이 사용자가 고른 제공자의 청구로 이동하는데, 프로젝트는
일일 지출 한도를 두고 있지만 연속 화면 관찰이 얼마나 드는지는 알려 주지 않는다.

## 인사이트

### 화면 조작 에이전트는 인터페이스 이론이 아니라 권한 모델로 평가된다

효율이나 우아함을 두고 벌이는 논쟁과 별개로 사용자가 물을 것은 이 도구가
무엇까지 할 수 있고 누가 그것을 멈출 수 있는가이다.
Dive Makeup의 구조는 쓰기 권한을 별도 프로세스에 두고
승인에 신체적 제스처를 요구하며 일부 조작은 아예 막는다.
이는 다른 computer use 도구를 비교할 때도 쓸 수 있는 질문 목록이 된다.

### 대안 프로젝트의 홍수는 이름과 출처의 신뢰 문제를 낳는다

Skydive 대안이 며칠 사이에 여럿 나오고 같은 이름을 쓰는 프로젝트까지 생겼다.
이 상황에서 소스 공개와 clean-room 주장은 출발점일 뿐이고, 서명된 릴리스,
재현 가능한 빌드, 외부 감사처럼 검증할 수 있는 신뢰의 근거가 차별점이 된다.
프로젝트가 코드 서명 정책과 라이선스 감사 스크립트를 공개하는 것은 이 방향이다.

### 화면 조작과 MCP는 경쟁이 아니라 계층이다

화면을 보는 방식은 API가 없는 앱을 위한 마지막 수단이고,
MCP나 접근성 API는 있을 때 쓰는 빠른 길이다.
Dive Makeup이 접근성 정보와 Set-of-Mark와 시각 모델을 순서대로 쓰고
MCP 서버도 내놓는 것은 이 계층 구조를 설계에 반영한 것이다.
따라서 앞으로의 경쟁은 어느 하나를 고르는 것이
아니라 상황에 따라 가장 싼 경로를 고르는 라우팅의 품질에서 날 것이다.

---

[^f1ay]: <https://news.ycombinator.com/item?id=50947756>

[^aussieguy1234]: <https://news.ycombinator.com/item?id=50948156>

[^oh_no]: <https://news.ycombinator.com/item?id=50952153>

[^reassess_blind]: <https://news.ycombinator.com/item?id=50947672>

[^onavo]: <https://news.ycombinator.com/item?id=50947812>

[^mikeperry212026]: <https://news.ycombinator.com/item?id=50959350>

[^LinXitoW]: <https://news.ycombinator.com/item?id=50949303>

[^bko]: <https://news.ycombinator.com/item?id=50949788>

[^oliwary]: <https://news.ycombinator.com/item?id=50949778>

[^cortesoft]: <https://news.ycombinator.com/item?id=50954189>

[^SoftTalker]: <https://news.ycombinator.com/item?id=50954158>

[^wodenokoto]: <https://news.ycombinator.com/item?id=50950902>

[^monksy]: <https://news.ycombinator.com/item?id=50947866>

[^NitpickLawyer]: <https://news.ycombinator.com/item?id=50948081>

[^mococa]: <https://news.ycombinator.com/item?id=50951532>

[^risyachka]: <https://news.ycombinator.com/item?id=50948760>

[^hebelehubele]: <https://news.ycombinator.com/item?id=50949916>

[^jetbalsa]: <https://news.ycombinator.com/item?id=50947575>

[^TomasEkeli]: <https://news.ycombinator.com/item?id=50949108>

[^maxrev17]: <https://news.ycombinator.com/item?id=50948524>

[^dsdungeon]: <https://news.ycombinator.com/item?id=50948092>

[^easytiger]: <https://news.ycombinator.com/item?id=50948441>
