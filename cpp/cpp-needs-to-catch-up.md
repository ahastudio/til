# Vinnie Falco의 C++ 생태계 글

원문: [C++ Needs to Catch Up, and Fast](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast)

HN 토론: <https://news.ycombinator.com/item?id=50712143> (316점, 327개 댓글)

GN 토론: <https://news.hada.io/topic?id=38203>

## 요약

C++ Alliance의 회장 Vinnie Falco가 2026년 12월 1일 자기 서브스택에 올린 글이다.
부제는 메모리 안전만으로는 빠진 스택이 만들어지지 않는다는 뜻이다.
Falco는 Boost.Beast를 쓰고 Boost.JSON과 Boost.URL을 함께 만들었으며, 지난 한 해 팀과
Boost.Capy와 Boost.Corosio(2026년 9월 Boost에 조건부 승인된 C++20 코루틴 전용 I/O와
네트워킹 라이브러리)를 만든 사람이다.

글의 출발은 자기 경험이다.
2026년 7월 28일에 오픈소스 AI 프롬프트 런타임, 추론 게이트웨이, 플러그인 ABI, 데스크톱
IDE인 Runvil을 만들면서 C++이 아니라 Rust로 썼다고 한다.
Rust를 몇 년 피했고 C++로 만들고 싶었지만, WG21 표준 논문과 책 다섯 권, 컴파일러 채용,
Boost 심사 같은 일정과 겹쳐 C++로는 물리적으로 불가능했다고 한다.
50일 안에 크레이트 45개, Rust 21만 줄, 테스트 3,400개, Windows, macOS, Linux 설치
파일에 이르렀다고 한다.
이 속도의 대부분은 코딩 에이전트의 타자 속도보다 남의 라이브러리를 `Cargo.toml` 한 줄로
가져온 데서 왔고, C++에는 그런 라이브러리가 없거나 공통 타입이 없거나 CMake 수술
몇 주가 필요하다는 것이 글의 출발 주장이다.

글은 여섯 단계로 이어진다.

### 소켓을 여는 일이 1998년 같다는 증거

MCP의 공식 SDK 열 개 언어(Python, TypeScript, Go, C#, Rust, Java, PHP, Swift, Kotlin,
Ruby)에 C++이 없고, OpenAI와 Anthropic의 SDK 목록에도 없다고 한다.
글은 이 언어들이 속도나 빌림 검사기(borrow checker)가 아니라 표준 패키지 관리자, 비동기 HTTP/2와 SSE,
라우터, JSON 직렬화, JSON Schema 검증을 이미 갖고 있어서 공식 SDK를 얻었다고 본다.
가장 별이 많은 독립 C++ MCP 라이브러리(`hkr04/cpp-mcp`)가 `httplib.h`와 `json.hpp`
1.27MB를 복사해 넣고, 블로킹 소켓 스레드와 꺼진 TLS와 10ms 폴링을 쓰고, 프로토콜
헤더가 2025-03-26에 머문 예를 든다.
Runvil에서는 같은 일(Streamable-HTTP MCP 지원)이 `rmcp` 한 줄이었고 세 운영체제에서
첫 빌드에 컴파일되었다고 한다.
crates.io 390,000개 이상의 크레이트 가운데 37.3%가 `serde`에 직접 의존하고
85,000개 이상이 `tokio`를 공유하는 반면, vcpkg는 2,877개 포트이고 ConanCenter는
1,983개 레시피다.
JetBrains의 2025년 조사와 2026년 5월 C++ 개발자 조사, 2024년 ISO C++ 조사에서 라이브러리
의존성이 가장 큰 고통(81.9%, 큰 고통 45.4%)으로 나온 수치도 든다.

### AI가 C++을 구해 주지 않는다

두 가지 위안을 반박한다.
하나는 AI 코딩 에이전트가 빈 라이브러리 생태계를 메운다는 생각인데, 글쓴이는 2,500시간의
경험에서 오히려 LLM이 언어 생태계의 풍요와 통일성을 배가한다고 말한다.
Zero2Repo 벤치마크에서 에이전트 18개 설정의 56.2%가 인수 시험을 통과하지 못했고,
SWE-bench Multilingual에서 SWE-agent가 Rust에서 가장 높고(58.1%) C/C++에서 가장
낮았다(28.6%)는 수치를 근거로 든다.
다른 하나는 C++이 AI의 언어라는 이야기인데, GitHub Octoverse 2025에서 AI 저장소
중 C++은 약 7,800개로 Python의 582,196개의 1.3%에 불과하고, llama.cpp와 whisper.cpp는
`extern "C"` 헤더만 열고, Ollama는 75.3%가 Go이며, Codex CLI 같은 도구는 C++ 비율이
0%라고 한다.
과학 계산에서 Fortran이 SciPy의 잎사귀 커널로 물러난 이력을 같은 길의 선례로 든다.

### 표준화 골드 러시

Rust는 `core::future::Future`라는 아주 작은 좁은 허리를 표준에 넣고 런타임(`tokio`)은
표준 밖에 두어서, 사용자 공간에서 경쟁하고 API를 깨며 성숙할 수 있었다고 한다.
C++에는 한 줄짜리 패키지 흐름이 없어서 표준 라이브러리가 유일한 배포 경로로 여겨지고,
대형 논문을 표준에 올리는 일이 이력의 트로피가 된다는 것이 글의 진단이다.
컴파일러와 표준 라이브러리 구현자 18명이 속도를 늦추자는 P3962R0에 서명하고,
WG21 36년 역사의 첫 DIS 투표 실패가 났다는 서술을 든다.
미숙한 라이브러리가 표준에 들어가면 `std::regex`처럼 ABI에 굳는다고 한다.

### std::execution(P2300)의 비용

P2300(Senders and Receivers)은 컴파일러 도움 없이 순수 C++20 라이브러리로 되는데도
C++26 표준에 고정했다고 본다.
2005년 N1925부터 21년째 표준 소켓이 없고, 2021년 9월 P2464R0 이후 표준 네트워킹을
P2300 위에 짓기로 하며 Networking TS를 접었고, 2025년 2월에 철회 표결이 났으며,
2026년 기준 송신자 기반 네트워킹의 공개 상용 배포 사례가 없다고 한다.
P2300R10이 코루틴을 표준 비동기의 토대로 삼기에는 나쁜 선택이라고 쓴 문장을 인용하고,
Rust의 프레임이 보이는 코루틴과 C++20의 프레임이 불투명한 코루틴의 절충을 비교한다.
GCC 16과 MSVC 19.52가 아직 HALO를 구현하지 않았고, C++ 개발자의 65.9%가 현재
프로젝트에서 C++20 코루틴을 운영에 쓸 계획이 없다고 답했다는 수치도 든다.
`std::execution::task`가 C++20 코루틴이자 P2300 송신자라는 두 주인을 섬겨 생긴 문제로
프레임 할당자(P3980R1, 모든 코루틴 첫 인자의 `std::allocator_arg_t`), 라이브러리
간 `co_await` 비호환(P4089R1), 루프에서의 스택 오버플로(P3801R0, P2583R4), HTTP
한 번에 40개의 추가 송신자 연산(P4123R0)을 든다.

### 메모리 안전만 보고 숲을 놓친다

NSA, CISA, Five Eyes, 백악관 ONCD의 권고 이후 메모리 안전이 키노트와 위원회의 산소를
다 쓴다고 본다.
C++ Alliance는 Sean Baxter의 Safe C++(P3390R0)를 후원하고 Stroustrup의 Profiles를
독립된 안전 틀로 지킨다고 하며, Google의 하드닝 libc++이 운영 환경에서 세그폴트를 30%
줄이고 버그 1,000건 이상을 0.30% 성능 비용으로 잡았다는 수치를 든다.
그러나 100% 증명 가능한 메모리 안전 버튼이 있어도 다음 날 아침 팀은 여전히 표준 라이브러리로
소켓을 열 수 없고 SSE, 라우터, JSON Schema, MCP를 못 쓴다고 쓴다.

### Geneva를 기다리지 말라

`tokio`, `serde`, `reqwest`, `axum`, `rmcp`는 ISO 위원회의 표결이 필요 없었다는 것이
결론의 근거다.
C++20이 이미 좁은 허리(`co_await`, `std::coroutine_handle<>`, `std::stop_token`,
`std::span`, 컨셉)를 주었으므로 지금 사용자 공간에서 사실상의 표준을 만들자고 한다.
제안은 세 가지다.
C++20 코루틴을 컴파일러부터 동적 작업 큐까지 일급으로 만들 것, Boost.Capy와 Corosio 위에
C++20 웹과 AI 스택(HTTP/2 클라이언트, 라우터, JSON Schema, MCP와 OpenAI와 Anthropic
SDK, SQLite 바인딩, 도구 인터프리터, 네이티브 웹뷰 셸)을 공통 어휘로 세울 것, 복사해
쓰는 프로젝트 템플릿(`vcpkg.json`, `CMakePresets.json`)과 자동 의존성 점검을 낼 것이다.
`fetch_page` 코루틴 예제로 Corosio가 `[ec, n]` 값 쌍과 `co_await`로 TCP를 다루는 모습을
보이고, C++이 베어메탈(bare metal), 저지연 거래, 게임 엔진, GPU 추론 커널, 바이너리 ABI 안정성을
여전히 쥔다는 말로 맺는다.

## 분석

### 글의 중심은 안전이 아니라 조합 가능성이다

메모리 안전 논의를 부정하지 않고 우선순위를 바꾸는 구성이다.
글이 세는 기준은 새 프로젝트를 시작하는 팀이 첫 주에 만나는 마찰이다.
다섯 계층 깊이로 남의 크레이트 위에 올리는 일이 되는 언어와 안 되는 언어의 차이가
빌림 검사기 같은 언어 기능보다 선택을 가른다는 주장이다.

### 일화가 수치로 이어지는 순서다

Runvil 한 프로젝트의 경험(50일, 21만 줄)에서 출발해 MCP SDK 목록, 레지스트리 크기,
설문, 벤치마크, 저장소 통계로 근거를 넓힌다.
각 수치는 다른 출처를 가지며 한 방향의 증거로 쌓인다는 것이 글의 설득 방식이다.

### 두 번째 논점은 표준화 과정 비판으로 이어진다

글의 앞 절반은 생태계 격차의 진단이고 뒤 절반은 WG21 과정의 비판(P2300, 할당자,
코루틴 최적화)이다.
둘을 잇는 고리는 패키지 흐름의 부재가 표준 라이브러리를 유일한 배포 경로로 만든다는
인과 주장이다.

### 빌드와 의존성의 고통을 겪은 개발자들이 글의 진단에 공감한다

HN에서 teh는 금융권에서 5년 동안 C++과 싸웠다며 20분이면 될 일이 CMake 몇
시간으로 불어나고, 깊은 의존성의 abseil이 C++ 버전을 감지해 `std::string_view`가
호환되지 않아 세그폴트가 난 일을 들었다.[^teh]

filipdobro는 헤더 전용에 의존성 없음을 자랑으로 내거는 풍토가 글이 말한 좌절을
요약한다고 했고, vcpkg는 개선과 채택이 더 필요하다고 보았다.[^filipdobro]

locknitpicker는 오랜 C와 C++ 개발자로서 Rust를 돋보이게 하는 것은 빌림 검사기나
안전이 아니라 개발자 경험의 개선이라고 글에 동의했다.[^locknitpicker]

다만 mort96은 Microsoft의 vcpkg를 만지고 싶어 하지 않는 C++ 사용자가 늘 많을
것이라 했고,[^mort96] happyweasel은 Windows에서 매니페스트 모드의 vcpkg가
대부분의 문제를 풀었다고 답했다.[^happyweasel]

## 비평

### 저자의 이해관계와 경쟁 제안이 글의 틀을 정한다

저자는 C++ Alliance 회장이고 비판하는 대상(P2300 계열)에 맞서는 자기 제안(Boost.Capy와
Corosio, P4003R3, P4166R0)을 가진 당사자다.
글이 이를 첫머리에서 밝히고 Boost 저자로서의 편향을 말하지만, P2300 쪽 저자의 반론은
글에 없다.
P2300과 코루틴 논쟁의 서술은 한쪽 시선으로 읽어야 한다.

### 한 프로젝트의 경험을 언어의 일반 결론으로 올린다

Runvil의 속도는 Rust 생태계 덕분이라는 설명이 중심인데, 같은 기간 개발자의 숙련도와
에이전트 활용과 문제의 성격(네트워크가 많은 플랫폼)도 작용했을 것이다.
C++로 만들 때 어디서 얼마나 걸렸는지는 비교 실험이 아니라 추정이다.
50일이라는 숫자는 Rust 쪽 결과이고 C++ 쪽 대조군이 없다.

### 인용한 수치들의 출처가 글 안에서 일률적이지 않다

설문 비율, 저장소 언어 비율, 벤치마크 점수가 한 문단에 연달아 나오지만 연도와 표본이
각각 달라서 하나의 비교선에 놓기 어렵다.
예를 들어 AI 저장소 수와 사용 비율은 AI의 언어라는 주장을 반박하는 데 쓰이지만,
기반 엔진이 C++이라는 사실을 부정하지 않는다.

### 해결책의 비용이 보이지 않는다

사용자 공간 라이브러리가 사실상의 표준이 되려면 공통 어휘 타입과 상호 운용이 필요한데,
글의 제안은 한 프로젝트 군(Boost.Capy와 Corosio)에 중심이 있다.
이 제안이 libcurl, Drogon, Qt 같은 기존 라이브러리와 어떻게 만날지는 쓰이지 않았다.

### 해법과 전망을 두고 의견이 갈린다

nly는 C도 글이 든 문제의 대부분을 가졌지만 SDK 목록에 없고 범용 패키지 관리자도
없다며, 라이브러리가 아니라 API와 동작을 표준화해야 하고 보편적인 비동기 I/O를
찾으려는 C++의 노력은 고귀한 일이라고 보았다.[^nly]

rdong8은 빌드와 패키지 관리의 불만이 Bazel로 해결된다고 했고,[^rdong8] init은
Google이 ISO C++ 위원회에 있는데 글이 Bazel을 언급하지 않았다고 놀랐다.[^init]

im3w1l은 Nix를 비공식 패키지 관리자로 채택하자고 제안했으나, daemin은 사전
컴파일된 바이너리 패키지를 지원하느냐고 물었다.[^im3w1l][^daemin]

zarzavat은 C++이 죽어 가고 있고 AI가 Rust로 새 코드를 쓰고 기존 코드를 옮기고
C++ 코드를 공략하기 쉽게 만든다고 했고,[^zarzavat] fwsgonzo는 프로젝트 하나를
LLM으로 Rust로 옮겼는데 성능은 비슷했다고 동의했다.[^fwsgonzo]

반면 VadimPR은 AI로 기존 C++ 코드를 개선했고 아는 언어를 쓰는 편이 낫다고
보았다.[^VadimPR]

DrBazza는 저지연 거래에서 C++의 고유한 강점이 템플릿과 constexpr이므로 Rust가
같은 기능을 갖추면 C++을 계속 쓸 이유가 줄어든다고 했다.[^DrBazza]

글쓴이 vinniefalco는 스레드에서 위원회가 기업이 가진 틈새 문제가 아니라 사람들이
실제로 가진 문제를 풀어야 하며 계약과 `std::execution`은 라이브러리 추상화의
탑을 쌓는 데 도움이 되지 않는다고 거듭 말했다.[^vinniefalco]

## 인사이트

### 언어의 선택은 기능의 비교가 아니라 시작 비용의 비교다

글이 모은 증거는 모두 첫 MVP까지의 시간으로 모인다.
새 프로젝트가 언어를 고르는 시점에 생태계의 마찰이 가장 크게 작용하므로, 언어의
안전 기능이 개선되어도 시작 비용이 같으면 선택은 바뀌지 않는다는 해석이 가능하다.
이는 글에 없는 해석이다.

### 에이전트는 생태계의 격차를 줄이기보다 키운다는 주장은 검증할 만하다

LLM이 이미 풍부한 생태계에서 접착 코드를 빠르게 쓰는 일에 강하다는 관찰은, 작업 단위가
작은 언어일수록 에이전트의 이득이 커진다는 가설로 이어진다.
[Wilkinson의 소프트웨어 쇠퇴 에세이](../business/software-starving-to-death.md)가 말하는
소프트웨어 생산 비용 하락과 만나면, 생산 비용이 내려갈수록 재사용할 부품의 가용성이
언어의 경쟁력이 된다.
이는 글에 없는 해석이다.

---

[^teh]: <https://news.ycombinator.com/item?id=50713413>

[^filipdobro]: <https://news.ycombinator.com/item?id=50712381>

[^locknitpicker]: <https://news.ycombinator.com/item?id=50712860>

[^mort96]: <https://news.ycombinator.com/item?id=50712601>

[^happyweasel]: <https://news.ycombinator.com/item?id=50712772>

[^nly]: <https://news.ycombinator.com/item?id=50712530>

[^rdong8]: <https://news.ycombinator.com/item?id=50718170>

[^init]: <https://news.ycombinator.com/item?id=50720490>

[^im3w1l]: <https://news.ycombinator.com/item?id=50712397>

[^daemin]: <https://news.ycombinator.com/item?id=50714078>

[^zarzavat]: <https://news.ycombinator.com/item?id=50713348>

[^fwsgonzo]: <https://news.ycombinator.com/item?id=50713400>

[^VadimPR]: <https://news.ycombinator.com/item?id=50721561>

[^DrBazza]: <https://news.ycombinator.com/item?id=50713117>

[^vinniefalco]: <https://news.ycombinator.com/item?id=50714265>
