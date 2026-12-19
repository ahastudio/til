# OpenCode 2.6.0 데스크톱 전환

원문: [Goodbye Electron: Native Desktop and Web on Rune](https://opencode.ai/changelog/v2.6.0)

HN 토론: <https://news.ycombinator.com/item?id=50936753> (1023점, 611개 댓글)

GN 토론: <https://news.hada.io/topic?id=39184>

## 요약

코딩 에이전트 OpenCode의 2026년 12월 17일자 릴리스 노트다.
데스크톱 앱과 내장 웹 UI가 Electron과 SolidJS를 버리고
Rust 기반 Rune으로 옮겨 갔다는 것이 핵심이다.
노트는 최대 100배 빠르고, Windows 작업 관리자에서 CPU 메모리 최저 40MB와
GPU 메모리 최저 90MB로 보이며, 설치 파일이 최대 40% 작다고 한다.
실행할 때 Chromium을 띄우지 않고, v2.5.1에서 자동으로 이전되며,
같은 앱을 브라우저에서도 쓸 수 있다고 한다.

### 새 기능

GUI 플러그인은 빌드 없이 쓰는 일반 JavaScript 파일과
`plugin.toml` 매니페스트로 만드는 Psychoscript 방식이 된다.
`opencode plugin add`로 설치하고 권한을 승인하며,
`--plugin-hot`으로 즉시 다시 불러올 수 있다.
자동화(automation)는 전체 폭 작업대에서 스크립트와 인자를 보며
고칠 수 있고, 30초 코드 제한이 사라져 시간 제한을 직접 정한다.
서브에이전트(subagent)는 기본 중첩이 1단계에서 2단계로 늘어서
서브에이전트가 자기 서브에이전트에 일을 넘길 수 있다.
긴 세션 압축(auto-compaction)은 100만 컨텍스트 Claude 모델에서
약 36만 7천 토큰 근처에서 시작해 Anthropic 기본값에 맞췄고,
OpenAI API 키로 쓰는 GPT-6.1 이상 Sol과 Terra는 50만 토큰으로 제한한다.

탭은 창 밖으로 끌어내 새 창으로 만들 수 있고,
닫은 창과 초안 탭은 되살릴 수 있다.
이미지 생성은 참조 이미지를 16장까지 받고,
내장 브라우저는 격리된 샌드박스에서 H.264, AAC, HEVC를 재생한다.
업데이트는 전체를 다시 받지 않고
검증된 바이너리 델타를 적용하며, MCP 서버가 자체 스킬을 노출한다.

### 호환성을 깨는 변경

기존 Electron 및 레거시 GUI 플러그인은 Psychoscript로 바꿔야 하고,
서버와 TUI 진입점은 그대로 동작한다.
레거시 사이드바와 Inbox 레이아웃, 베타 채널이 없어지고,
웹 링크는 OS 기본 브라우저에서 열린다.
요구 사양은 macOS 13.0, Windows 10 1803, Linux glibc 2.31 이상이다.
내장 브라우저를 켜면 약 134~186MB의
브라우저 엔진을 시작 직후 백그라운드로 내려받는다.
내장 웹 UI는 WebAssembly JSPI가 필요해서 Chrome이나 Edge 137 이상,
Firefox 153 이상, Safari 27 이상이 있어야 하고,
`opencode_session` 쿠키는 더는 쓰지 않아서 브라우저 세션을 다시 연결해야 한다.
Nix의 CLI 패키지는 일시적으로 웹 UI를 빼고 빌드한다.

## 분석

### 성능 주장의 범위

노트의 숫자는 “최대”와 “최저”로 적혀 있어서 대표값이 아니라 가장 좋은 경우다.
seizethecheese는 100배의 근거를 찾아 깃허브를 뒤졌고,
Windows 웜 스타트에서 첫 화면이 Electron 556ms, Rune 38.1ms(14.6배),
입력 준비가 597ms 대 40.0ms(14.9배)인 자료가 가장 가까웠다고 했다.[^seize]
gexla는 이 문구가 Rune을 홍보하는 글이 아니라 OpenCode 변경 기록이고,
높은 메모리 사용으로 불편을 겪던 사용자에게 “알고 있고
줄이고 있다”는 신호라고 읽었다.[^gexla]

### 접근성과 새 GUI 계층

Electron을 버린다는 것은 브라우저가
공짜로 주던 접근성과 입력기 지원을 새로 만든다는 뜻이다.
jarjoura는 메뉴가 바뀐 것을 계기로 접근성이 크게 후퇴했다고 하며,
네이티브 소프트웨어를 쓸 생각이면 SwiftUI처럼 진짜 네이티브로 쓰지 않고
새 GUI를 처음부터 만드는 것은 Electron을 다시 만드는 일이라고 했다.[^jarjoura]
지금 가볍고 빠른 것은 십 년 치 사소한 세부가 아직 없어서라는 지적이다.

### 에이전트가 시험하기 쉬운 UI

k9294는 Rune의 헤드리스 모드가 가장 인상적이라고 했다.
리눅스 서버에서 그래픽 환경 없이 앱을 빌드하고
클릭과 컴포넌트 트리 내보내기, 화면 캡처까지 끝에서 끝까지 시험할 수 있어서,
에이전트가 앱 상태를 눈으로 보며 고칠 수 있다.[^k9294]
eats_indigo도 사내 도구를 Rune으로 만들며
에이전트에게 QA를 맡기기 편했다고 한다.[^eats]

## 비평

### 측정의 기준

searealist는 시작 직후 자기 컴퓨터에서 255MB였고, 그 대부분이 UI를
그리는 4K 이미지 버퍼일 것이며 40MB는 오해를 부른다고 했다.[^sea]
하루 동안 여러 스레드로 일한 뒤의 메모리가 더 중요하다는 점도 지적했다.
faangguyindia는 하네스(harness)가 대부분 모델 응답을
기다리므로 창이 무엇으로 그려지는지가 체감에 미치는 영향이 작고,
Rust로 쓴 Codex Desktop이 Node 기반 하네스보다 자원을 더 쓴다고 했다.[^faang]
노트가 어떤 환경과 시점에서 쟀는지가 적혀 있지 않은 것은 출처의 한계다.

### 배포와 개발 속도

Lean-Andre는 Electron의 강점이 배포이고
Rust는 플랫폼마다 빌드를 만들어야 해서 번거롭다고 했다.[^lean]
tasoeur는 네이티브와 Electron을 놓고 정당화하던 대형 회사 경험에서,
Electron은 개발 속도 때문에 쓰였고 그 대가로 앱이 부풀었다고 했다.[^tasoeur]
이번 선택은 에이전트가 코드를 쓰면 속도의 이점이 줄어든다는 전제에 기댄다.
slashtom은 메모리 가격이 오르면서
메모리를 아끼려는 개발자가 돌아오고 있다고 했다.[^slash]

### 신뢰와 보안

jFriedensreich는 에이전트가 만든 앱을 에이전트가 만든 프레임워크 위에서
컴퓨터에 직접 돌리는 것이 맞느냐며, 에이전트 하네스는
샌드박스 안에서만 돌려야 하는데 그것은 웹 앱일 때 현실적이라고 했다.[^jfried]
somewhatrandom9는 저장소에 단위 테스트가 없다고 했다.[^somewhat]
노트에는 이를 반박할 근거가 없다.

### 변경 범위

한 번에 플러그인 규약, 레이아웃, 브라우저 정책, 쿠키 방식, 환경 변수가 바뀐다.
노트의 호환성 목록이 길어서 업그레이드 비용이 작지 않다.

## 인사이트

### 도구를 고르기 전에 숫자의 조건을 본다

“최대 100배” 같은 문구는 가장 유리한 지표를 가리킨다.
자기 환경의 시작 시간과 하루 쓴 뒤의 메모리를 직접 재야 한다.

### 에이전트 친화적인 UI 시험 경로가 새 평가 기준이다

헤드리스 실행과 컴포넌트 트리 내보내기는 에이전트가 UI를 시험하는 길이다.
UI 도구를 평가할 때 사람이 쓰는 성능과 별개로 에이전트가 검증하기 쉬운지를 본다.

### 접근성은 이전 계획에 넣는다

웹 엔진을 버리면 스크린 리더와 입력기 같은 기능을
어떻게 이어 갈지가 이전 계획에 들어가야 한다.
출시 노트의 항목이 아니면 실제로 빠진 채 나가기 쉽다.

---

[^seize]: <https://news.ycombinator.com/item?id=50939556>

[^gexla]: <https://news.ycombinator.com/item?id=50945779>

[^jarjoura]: <https://news.ycombinator.com/item?id=50941982>

[^k9294]: <https://news.ycombinator.com/item?id=50950408>

[^eats]: <https://news.ycombinator.com/item?id=50937486>

[^sea]: <https://news.ycombinator.com/item?id=50941422>

[^faang]: <https://news.ycombinator.com/item?id=50947523>

[^lean]: <https://news.ycombinator.com/item?id=50939562>

[^tasoeur]: <https://news.ycombinator.com/item?id=50948131>

[^slash]: <https://news.ycombinator.com/item?id=50938889>

[^jfried]: <https://news.ycombinator.com/item?id=50948624>

[^somewhat]: <https://news.ycombinator.com/item?id=50940697>
