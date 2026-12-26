# 구독 로그인과 외부 클라이언트

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

정액 구독으로 받은 로그인을 공식 도구가
아닌 곳에서 쓰는 일은 2026년 내내 충돌을 낳았다.
논쟁은 규칙이 정당한지와 집행이 정당했는지를 섞어서
자주 엇갈렸으므로, 둘을 나누어 보는 편이 낫다.

## 충돌의 뿌리는 가격이다

월 정액 구독은 같은 사용량을 API로 살 때보다 훨씬 싸다.
한 사용자는 월 200달러 구독으로 API라면 1,000달러가 넘을 토큰을 쓰기 쉽다고
계산했다([Claude Max와 OpenCode](../../openclaw/opencode-claude-max-blocked.md)).
이 할인은 사람이 공식 도구 앞에 앉아 쓰는 속도와,
사용자가 그 도구에 머무는 것을 전제로 한다.
에이전트가 쉬지 않고 호출하거나 다른 도구가
자리를 차지하면 두 전제가 함께 깨진다.

캐시도 비용을 가른다.
외부 도구가 매 요청의 앞부분을 바꾸면 이미 계산한 입력을
다시 쓰지 못해 같은 대화도 공급자에게 훨씬
비싸진다([Gemini OAuth](../../openclaw/gemini-oauth-account-restriction.md)).
그래서 사용량이 같아 보여도 공급자가 특정 도구를 문제 삼을 경제적 이유가 있다.

## 클라이언트를 가려내기는 어렵다

로그인 토큰은 사용자가 누구인지 증명하지만
어떤 프로그램이 보냈는지는 증명하지 못한다.
Anthropic의 차단은 새 권한 범위와 요청의 특징을 함께 썼고,
약 네 시간 만에 우회 수정이 나왔다.
남는 방법은 사용 양상으로 추정하는 것인데, 추정은 규칙을 지킨 사용자도 잡는다.
Google의 제한에서는 외부 도구를 쓴 적이 없다는 사용자도 막혔다고 말했다.

## 회색 지대에 있는 도구들

| 도구                                         | 하는 일                                         | 다른 점                          |
| -------------------------------------------- | ----------------------------------------------- | -------------------------------- |
| [openai-oauth](../../openai/openai-oauth.md) | ChatGPT 로그인을 OpenAI API 형식으로 바꿈       | 개인용 비공식 프로젝트           |
| [CLIProxyAPI](../../ai-tool/cliproxyapi.md)  | 여러 구독 계정을 표준 API로 내보냄              | 여러 공급자를 한꺼번에 다룸      |
| [TeamClaude](../../claude/teamclaude.md)     | 본인의 여러 계정을 한도에 따라 바꿔 씀          | 공식 CLI를 그대로 쓰고 한 사람용 |
| [Sub2API](../../web-api/sub2api.md)          | 구독 계정을 묶어 다른 사람에게 API 키로 나눠 줌 | 결제 기능까지 갖춘 재판매용      |

공급자의 가격 전제를 가장 크게 어기는 것은 맨 아래의 재판매다.
기술적으로는 비슷해 보여도 본인의 계정을 본인이 쓰는 일과
할당량을 되파는 일은 약관상의 위험이 전혀 다르다.

## 정식 경로가 생기고 있다

공급자가 막기만 하는 것은 아니다.
Anthropic은 외부 도구의 직접 로그인은 막으면서
자사 Agent SDK를 거치는 길은 열어 두었다.
OpenAI의 [ChatGPT로 로그인](../../openai/sign-in-with-chatgpt.md)은
사용자가 따로 동의하면 앱의 AI 요청을 사용자의 요금제 한도로 처리한다.
이 방향이 자리 잡으면 기준은 “어느 도구인가”에서
“공급자가 승인한 경로인가”로 옮겨 간다.
사용자에게는 예측 가능성이 커지지만,
어떤 앱을 승인할지는 여전히 공급자가 정한다.

## 도구를 고를 때의 기준

외부 도구를 업무에 쓴다면 API 키로 연결하는 것이 가장 안전하다.
구독 로그인을 쓰는 도구라면 그 연결이 공급자 문서에 나온 방식인지 확인해야 한다.
도구가 사용자에게 알리지 않고 구독 로그인으로 바꿔 쓰는
경우도 있었으므로 실제 인증 방식도 점검 대상이다.
여러 계정을 나누어 쓸 때는 어느 계정으로 요청이 나가는지 정하는 우선순위를 먼저
알아야 한다([Claude Code 다중 계정](../../claude/claude-code-multi-account.md)).

관련: 하네스(harness)와 모델 공급자의 관계는
[모델이 좋아져도 하네스가 사라지지 않는 이유](../harness-engineering/why-harness-persists.md)에서 다룬다.

## 출처

- [openclaw/opencode-claude-max-blocked.md](../../openclaw/opencode-claude-max-blocked.md)
- [openclaw/gemini-oauth-account-restriction.md](../../openclaw/gemini-oauth-account-restriction.md)
- [openai/openai-oauth.md](../../openai/openai-oauth.md)
- [ai-tool/cliproxyapi.md](../../ai-tool/cliproxyapi.md)
- [claude/teamclaude.md](../../claude/teamclaude.md)
- [web-api/sub2api.md](../../web-api/sub2api.md)
- [openai/sign-in-with-chatgpt.md](../../openai/sign-in-with-chatgpt.md)
- [claude/claude-code-multi-account.md](../../claude/claude-code-multi-account.md)
