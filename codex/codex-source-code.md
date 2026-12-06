# Codex CLI 소스 코드 분석

<https://developers.openai.com/codex>

<https://github.com/openai/codex>

HN 토론: <https://news.ycombinator.com/item?id=43708025> (516점, 289개 댓글)

## 소개

Codex CLI는 OpenAI가 컴퓨터에서 로컬로
돌리는 코딩 에이전트로 만든 오픈소스 프로젝트다.
저장소의 홈페이지 필드는 비어 있고
README는 문서 사이트를 `developers.openai.com/codex`로 안내한다.
이 주소는 지금 ChatGPT 문서 사이트(`learn.chatgpt.com`)로 이어진다.
저장소는 2025년 4월 13일에 만들어졌고 Apache 2.0 라이선스다.
2026년 12월 6일 기준 별은 137,436개, fork는 21,770개, 열린 이슈는 29,561개다.
소스 코드 설명의 기준은 같은 날 05:46 UTC의 커밋 `4a7cc49`다.
CLI의 사용 옵션은 [Codex CLI](codex-cli.md)에서 다룬다.

README는 설치 방법으로 `curl` 설치 스크립트, PowerShell 스크립트,
`npm install -g @openai/codex`, `brew install --cask codex`를 안내한다.
ChatGPT 계정으로 로그인하는 방식이 권장이고 API 키도 쓸 수 있다.
IDE 확장, 데스크톱 앱(`codex app`),
클라우드 에이전트 Codex Web은 별도 제품으로 구분한다.

## 저장소 구성

### 규모

저장소 최상위에는 Rust 작업 공간 `codex-rs`, npm 래퍼 `codex-cli`,
Python과 TypeScript SDK(`sdk/`), 문서(`docs/`), Bazel과 Nix 빌드 파일이 있다.
핵심은 `codex-rs`다.

| 항목         | 값                                             |
| ------------ | ---------------------------------------------- |
| Rust 소스    | 6,343개 파일, 약 253만 줄                      |
| Cargo 패키지 | 181개                                          |
| Rust 툴체인  | 1.99.1 고정                                    |
| 시험         | `_tests.rs` 파일과 `tests` 디렉터리 약 1,908개 |
| 릴리스 빌드  | thin LTO, 디버그 줄 표 유지, 스트립 안 함      |

패키지별 줄 수에서 상위는 다음과 같다.

| 패키지                | 줄 수   | 역할                                           |
| --------------------- | ------- | ---------------------------------------------- |
| `tui`                 | 581,572 | 터미널 UI                                      |
| `core`                | 569,927 | 세션, 턴 루프, 도구, 승인, 압축                |
| `app-server`          | 230,710 | JSON-RPC 서버                                  |
| `exec-server`         | 76,609  | 하위 프로세스를 만들고 제어하는 JSON-RPC 서버  |
| `core-plugins`        | 53,767  | 플러그인                                       |
| `rmcp-client`         | 49,095  | MCP 클라이언트                                 |
| `cli`                 | 47,788  | `codex` 멀티툴 진입점                          |
| `thread-store`        | 43,059  | 스레드 저장 경계(트레이트와 로컬, 메모리 구현) |
| `config`              | 40,786  | 설정 계층                                      |
| `app-server-protocol` | 38,777  | 앱 서버 프로토콜 타입                          |
| `network-proxy`       | 38,349  | 네트워크 정책 프록시                           |

`core`는 `codex-core` 라이브러리로, 가장 큰 파일은
`session/mod.rs`(6,796줄)와 `session/turn.rs`(4,130줄)다.
`session/tests.rs` 하나가 13,653줄이다.
`ext/` 아래에는 확장 패키지 17개(goal, memories, skills, web-search,
image-generation, queue, guardian-v2, guardian-v3 등)가 별도로 있다.
`windows-sandbox-rs`, `linux-sandbox`, `sandboxing`,
`network-proxy`, `execpolicy`, `apply-patch`,
`shell-command`처럼 안전과 실행을 맡는 패키지가 따로 분리되어 있다.

### 의존성에서 보이는 선택

화면은 `ratatui` 0.30과 OpenAI가 포크한 `crossterm`으로 그린다.
비동기 런타임은 `tokio`이고 저장은 `sqlx` 0.9와 SQLite다.
MCP는 `rmcp`를 특정 커밋으로 고정해 쓴다.
셸 명령 분석에는 `tree-sitter`와 `tree-sitter-bash`,
`tree-sitter-powershell`을 쓰고 정책 언어에는 `starlark`를 쓴다.
샌드박스에는 `landlock`과 `seccompiler`가 들어가며
`v8` 의존성과 `code-mode` 계열 패키지 네 개도 있다.
`crossterm`, `tokio-tungstenite`,
`sqlx`는 저장소의 포크나 특정 커밋을 가리키도록 패치되어 있다.

## 코드 구조

### 진입점과 프런트엔드

`codex` 하나가 여러 하위 명령을 가진 멀티툴이다.
`exec`, `review`, `login`, `logout`, `mcp`, `plugin`, `app-server`,
`remote-control`, `app`, `doctor`, `sandbox`, `debug`, `execpolicy`,
`resume`, `fork`, `archive`, `features`, `responses-api-proxy`,
`exec-server` 같은 명령이 `cli/src/main.rs`에 선언되어 있다.
TUI와 `exec` 같은 표면은 `codex-app-server-client`를
통해 같은 앱 서버를 프로세스 안에서 호출한다.
이 크레이트의 설명대로 시작 핸드셰이크, 요청과 알림 전달, 서버 요청 응답,
순서가 보장되는 이벤트 소비, 종료를 한곳에서 맡는다.
`protocol` 패키지는 코어와 TUI 사이의 내부 타입과 앱 서버가 쓰는 외부 타입을
함께 정의하며, 의존성을 최소로 하고 비즈니스 로직은 넣지 않는다는 방침이다.

### 턴 루프

`core/src/session/turn.rs`의 `run_turn`이 중심이다.
주석에 따르면 모델의 응답은 함수 호출 요청이거나 어시스턴트 메시지다.
함수 호출이 오면 실행해서 결과를 다음 샘플링 요청에 보내고,
어시스턴트 메시지만 오면 기록하고 턴을 끝낸다.
루프의 각 반복은 다음 순서로 돈다.

먼저 사용자가 모델이 도는 동안 UI로 넣은 대기 입력을
큐에서 꺼내고 훅을 돌려 입력을 기록한다.

다음으로 요청의 한 시점을 고정한 스텝 컨텍스트를 만든다.
컨텍스트, 노출할 도구, 도구 호출이 같은 요청 보기를 공유하게 하려는 것이다.

그다음 시간 알림과 세계 상태 변화를 기록하고 필수 스킬을 검증하며
추론 강도 재정의를 기록한 뒤 모델에 보낼 입력을 캡처한다.

마지막으로 `run_sampling_request`로 모델을 호출한다.

`ModelClientSession`은 턴 단위로 만들어 같은 턴의 재시도 사이에 재사용한다.
`core/src/client.rs`의 설명대로 Responses WebSocket 연결을
필요할 때 열어 캐시하고 고정 라우팅 상태를 저장한다.
프리워밍은 `generate=false`인 `response.create`를 먼저 보내고
완료를 기다리는 방식이며, 헤더 값은 `responses_websockets=2026-02-06`이다.
HTTP 스트리밍 경로(`stream_responses_api`)도 함께 있고,
WebSocket을 더 쓰지 않게 표시하는 플래그가 있다.
`responses_retry`가 스트림 오류의 재시도를 맡는다.

### 도구 실행: 승인, 샌드박스, 재시도

도구는 `core/src/tools/`가 맡는다.
`handlers/`에는 apply_patch, MCP, 다중 에이전트(v1과 v2),
계획, 사용자 입력 요청, 권한 요청, 도구 검색, 이미지 보기,
통합 실행(unified exec), 컨텍스트 창 조회 같은 핸들러가 있다.
도구 사양은 `tools` 패키지가 JSON 스키마, 출력 스키마,
네임스페이스, Responses API 형식으로 만든다.

`tools/orchestrator.rs`의 `ToolOrchestrator::run`이 승인,
샌드박스 선택, 샌드박스 거부 뒤 재시도를 조율한다.
순서는 다음과 같다.

첫째, 도구가 승인 요구 사항을 계산한다.
값은 `Skip`, `NeedsApproval`, `NeedsHumanApproval`, `Forbidden`이다.

둘째, `Forbidden`이면 바로 거부하고 `Skip`이면 설정 기반 승인으로 기록한다.
나머지는 세션에 승인을 요청한다.

셋째, 선택한 샌드박스 아래에서 첫 시도를 한다.
필요하면 `SandboxOverride`로 제한이 남은 상승 권한을 쓴다.

넷째, 샌드박스 거부가 나면 재시도를 위해 다시 승인을 받는다.
파일 상단 주석은 샌드박스 시도를
상승시키려면 재시도에 대한 새 검토가 필요하다고 적는다.

승인 정책 `AskForApproval`은 네 가지다.
`untrusted`(신뢰하지 않는 프로젝트의 내부 정책), 기본값인 `on-request`(모델이
묻는 시점을 정함), `granular`(샌드박스 상승, 규칙, 스킬, 권한 요청,
MCP 유도 같은 흐름별 허용 여부), `never`(묻지 않고 실패를 모델에 돌려줌)다.
승인 검토를 사람이 아닌 별도 모델에 맡기는 guardian이
`core/src/guardian/`과 `ext/guardian-*`에 있다.
코어는 필수 검토와 권한을 강제하고
확장은 정책과 증거를 고른다는 역할 분담이 주석에 적혀 있다.

### 샌드박스

`SandboxType`은 `None`, `MacosSeatbelt`, `LinuxSeccomp`,
`WindowsRestrictedToken`, `WindowsMxc`다.
`get_platform_sandbox`가 플랫폼에 따라 고른다.
macOS는 Seatbelt, Linux는 seccomp, Windows는 활성화한 경우에만 제한 토큰이다.
macOS는 `seatbelt_base_policy.sbpl` 기본 정책 파일을 쓴다.
Linux 헬퍼는 bubblewrap으로 파일 시스템과 네임스페이스를 격리하고
seccomp로 시스템 호출을 거른다.
`PR_SET_NO_NEW_PRIVS`를 설정하며 예전 Landlock 파일 시스템 구현도 남아 있다.
README에 따르면 투명 TCP 모드는 배포판 `bwrap`,
사용자와 네트워크 네임스페이스, IPv6, `/dev/net/tun` 접근이 필요하다.
`network-proxy`는 HTTP(127.0.0.1:3128)와 SOCKS5(127.0.0.1:8081) 프록시로
허용과 거부 정책, 읽기 전용에 해당하는 limited 모드를 강제한다.
파일 시스템 정책은 `permissions`에서 경로
항목과 접근 모드, 읽기 거부 매처를 정의한다.

### 명령 정책과 패치

`execpolicy`는 Starlark로 쓰는
`prefix_rule(pattern, decision, justification, match, not_match)`
규칙을 평가한다.
결정은 `allow`, `prompt`, `forbidden`이고 기본은 `allow`다.
`match`와 `not_match`는 로드 때 검증되는 예시여서 규칙의 단위 시험 역할을 한다.
README는 이 버전이 접두 규칙 하위 집합이며 더 풍부한 언어가 이어진다고 말한다.
관리형 `requirements.toml`의 `prompt-user` 결정은
세션이나 영구 승인으로 대신할 수 없는 사람의 즉석 결정을 요구한다.
`shell-command`는 bash와 PowerShell 명령을 구문 분석하고 위험한 명령을 판별한다.

`apply-patch`는 모델이 내는 편집 형식의 파서와 적용기다.
형식은 `*** Begin Patch`로 시작해서 `*** End Patch`로 끝난다.
그 사이에 `Add File`, `Delete File`, `Update File`(`Move to`) 묶음이 들어간다.
소스 상단의 Lark 문법이 형식을 정의하며, 파서는 gpt-4.1이
필요로 하는 예외 때문에 모든 모델에 관대한 모드로 동작한다.
`core/src/safety.rs`의 `assess_patch_safety`는 패치를 `AutoApprove`,
`AskUser`, `Reject` 중 하나로 판정한다.
프로젝트 밖에 쓰거나 읽기 전용 샌드박스에서 쓰는
패치는 승인 설정에 따라 거부된다.

### 컨텍스트, 훅, 확장

컨텍스트 압축(compaction)은 `compact.rs`와 `compact_remote_v2.rs` 계열에 있다.
사전과 사후 훅(`PreCompact`, `PostCompact`)이 압축 전후에 돈다.
훅 이벤트는 14가지다.
`PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`,
`PostCompact`, `SessionStart`, `SessionEnd`, `UserPromptSubmit`,
`SubagentStart`, `SubagentStop`, `Stop`, `Interrupt`, `PreModelRequest`,
`PostModelRequest`이고, 핸들러 종류는 `Command`, `McpTool`, `Prompt`, `Agent`다.
상태는 `state` 패키지의 SQLite에 저장하며 마이그레이션 파일이 64개다.
세션 기록은 `rollout`이 맡는다.
스킬, 메모리, 목표, 대기열, 웹 검색, 이미지 생성 같은 기능은
`ext/` 확장 패키지로 나뉘어 `extension-api`를 통해 코어에 붙는다.

## 분석

### 안전을 층으로 나눈 구조다

승인 정책, 명령 정책, 패치 안전 판정, 샌드박스,
네트워크 프록시, guardian 검토가 각각 다른 패키지에 있다.
도구 하나는 승인 요구를 계산하고, 정책이 허용하지 않으면 사람이나 guardian에
묻고, 승인되면 샌드박스 안에서 시도하고, 거부되면 새 검토를 거쳐 상승한다.
하나의 판단에 의존하지 않고 판단과 강제를 나눈 설계다.

### 앱 서버가 모든 표면의 공통 프로토콜이다

TUI, `exec`, IDE 통합이 같은 앱 서버와 프로토콜 타입을 쓴다.
`codex app-server`가 JSON 스키마와 TypeScript 타입 생성(`generate-ts`,
`generate-json-schema`)을 제공하는 것도 같은 맥락이다.
표면이 달라도 승인, 이벤트, 스레드 의미가 한 곳에서 정의된다.

### 모델 호출이 턴 단위로 최적화되어 있다

턴 범위의 클라이언트 세션이 WebSocket 연결과 고정 라우팅을 재사용하고,
프리워밍으로 첫 요청의 지연을 줄인다.
대기 입력을 큐로 받아 샘플링 사이에 합치는 구조는
모델이 도는 동안 사용자가 방향을 바꿀 수 있게 한다.

## 비평

### 코드의 규모와 중심 패키지의 크기가 부담이다

`core`가 약 57만 줄이고 한 파일이 6,796줄이며 시험 파일 하나가 13,653줄이다.
`tui`는 58만 줄이다.
기능마다 v1과 v2, guardian v1부터 v3, 원격 압축 v2처럼 병존하는
세대가 보여 실험과 이행이 코드에 함께 남아 있다.
기여자가 어떤 경로가 현재 경로인지 판단하는 비용이 크다.

### 열린 이슈가 2만 9천 건을 넘는다

별 13만 7천 개에 열린 이슈가 29,561건이라는 숫자는 관심의
크기를 보여 주지만 이슈 처리가 따라가지 못한다는 신호이기도 하다.
이슈의 성격과 처리 속도는 숫자만으로 알 수 없다.

### 명령 정책 언어가 아직 제한적이다

`execpolicy`는 접두 규칙 하위 집합만 지원하고,
README도 더 풍부한 언어가 이어진다고 밝힌다.
명령 접두로 표현할 수 없는 조건, 곧 인자의
내용이나 경로에 따른 정책은 이 언어로 쓸 수 없다.
그래서 `shell-command`의 위험 판별과 샌드박스가 이를 메운다.

### 패치 파서가 모델 한 종류의 예외를 모두에게 적용한다

관대한 파싱은 gpt-4.1 때문이지만 호출처마다 엄격도를 전달하는
번거로움을 피해 모든 모델에 적용된다고 소스가 적는다.
엄격 모드 상수가 꺼진 채여서 다른 모델의 형식 오류도 조용히 받아들여질 수 있다.

### 포크와 고정 커밋에 대한 의존이 있다

`crossterm`, `tokio-tungstenite`,
`sqlx`는 포크나 특정 커밋을 가리키고, `rmcp`도 커밋으로 고정되어 있다.
상류 변경을 따라가는 비용과 보안 패치 반영 속도가 이 선택의 대가다.

### 출시 때의 반응과 지금의 구조가 크게 다르다

2025년 4월 공개 당시 HN에서 shekhargulati는 CLI에
React를 쓴 이유를 모르겠다고 적었다.[^shekhargulati]
jwrallie는 Windows에서 직접 돌지 않고 WSL2가 필요하다는 안내를 읽고
이런 경향이 길게는 네이티브 개발의 범위를 줄인다고 썼다.[^jwrallie]
est는 로컬 모델이 아니라 코드를 온라인 API에 올리는
도구이니 공개하고 싶지 않은 코드에는 조심하라고 했다.[^est]
지금의 저장소는 핵심이 Rust 작업 공간이고 Windows 제한 토큰 샌드박스 패키지가
따로 있으며, 처음 공개한 구조의 지적 일부는 코드에서 사라졌다.
다만 코드를 모델 API로 보낸다는 사실은 그대로이고
로컬 모델 연동 패키지(`ollama`, `lmstudio`)가 따로 생겼다.

## 인사이트

### 승인은 기능이 아니라 상태 기계다

`NeedsApproval`, `NeedsHumanApproval`, `Forbidden`,
`Skip`과 샌드박스 재정의, 재시도 시 새 검토까지 이어지는 흐름은
승인을 한 번의 질문이 아니라 상태가 전이되는 기계로 다룬다.
이 구조가 사람, guardian, 정책을 같은 틀에 끼워 넣을 수 있게 한다.

### 프로토콜 패키지를 작게 유지해 표면을 늘린다

`protocol`은 의존성을 최소로 하고 로직을 넣지 않는다.
표면이 늘어도 타입을 한 곳에서 생성할 수 있어서
CLI, TUI, IDE, SDK가 같은 계약 위에 선다.
이 규율이 `core`의 비대함과 대조된다.

### 에이전트 코드의 안전은 실행 경계에서 완성된다

모델의 판단을 믿는 정렬보다 명령과 패치를 실행하는
경계의 정책과 샌드박스가 피해 범위를 정한다.
이 저장소에서 안전에 쓰는 패키지의 수와 줄 수가 이 점을 보여 준다.
도구를 쓰는 에이전트를 만드는 쪽은 모델이
아니라 실행 경계에 공을 들여야 한다는 사례다. 

---

[^shekhargulati]: <https://news.ycombinator.com/item?id=43714112>

[^jwrallie]: <https://news.ycombinator.com/item?id=43711413>

[^est]: <https://news.ycombinator.com/item?id=43712178>
