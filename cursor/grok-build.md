# Grok Build 통합 발표

원문: [Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build)

HN 토론: <https://news.ycombinator.com/item?id=50703930> (42점, 4개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50703885> (35점, 13개 댓글)

GN 토론: <https://news.hada.io/topic?id=38215>

## 요약

2026년 11월 30일에 Grok 사이트의 뉴스로 올라온 글이다.
읽는 데 3분이 걸린다고 표시되고, SpaceXSI와 Cursor의
AI 코딩 제품을 Grok Build라는 이름 하나로 묶는다는 내용이다.
글에 따르면 Cursor는 Grok Build 데스크톱 앱이 되고,
기존 Grok Build TUI는 그 동반 터미널 제품이 되며
Cursor의 에이전트 하네스(harness)와 서드파티 모델이 들어간다.
앱의 핵심 경험, 곧 IDE와 에이전트 세션과
서드파티 모델은 이전과 같게 동작한다고 적는다.

배경은 8월에 SpaceX가 Cursor 인수를 마쳤다는 서술이다.
SpaceXSI와 Cursor의 제품 팀과 ML 팀을 한 곳에 모았고,
한 팀으로서 브랜드를 Grok 아래로 정리했다고 한다.

| 이름        | 글이 붙인 설명                  |
| ----------- | ------------------------------- |
| Grok        | 범용 대화 어시스턴트            |
| Grok Build  | 개발자와 기업 팀을 위한 코딩 앱 |
| Grok Bot    | 일반 지식 업무를 위한 AI 팀원   |
| Grok API    | 음성, 이미지 등을 위한 제품     |
| Grok Origin | 에이전트 우선 코드 저장소       |

### 새 Agents Window

이번 릴리스에서 Grok Build의 주 인터페이스인
Agents Window를 완전히 다시 썼다고 한다.
글이 내세우는 수치는 더 빨리 뜨고, 메모리를 덜 쓰고, 반응이 3배 빠르다는 것이다.
긴 에이전트 대화 사이를 전환하는 데 몇 초가 걸리던 것이 즉각적이 되었다고 한다.
이를 위해 무거운 작업을 별도 워커 스레드로 옮겨 렌더러가 사용자 동작에 먼저
반응하게 했고, Agents Window는 더는 IDE의 VS Code 내부 위에 만들어지지 않으며
수십, 수백 개의 에이전트를 병렬로 관리하도록 처음부터 설계했다고 설명한다.
웹의 Grok Build도 같은 기반에서 돌아서, 클라우드 에이전트와
Projects가 브라우저에서도 데스크톱처럼 동작한다고 한다.

재작성 자체도 Grok Build Projects로 했다고 한다.
엔지니어, PM, 디자이너로 이루어진 작은 팀이 하나의 팀 프로젝트에서
공유 컨텍스트와 팀원 사이의 멀티 에이전트 조율로 일했고,
처음 잡은 몇 달 대신 몇 주에 끝났다는 것이다.

최근 몇 주 동안 더한 기능은 다섯 가지다.

- Projects: 여러 팀원이 공유 컨텍스트에서
  에이전트와 함께 일하도록 다시 만들었다.
- Apps: 만든 것을 호스팅 앱으로 배포하고 URL로 공유한다.
- Agents SDK: Grok Build와 같은 하네스 위에서 자체 에이전트와 앱을 만든다.
- 컴퓨터 사용(computer use): 에이전트가 데스크톱 앱을 조작하고
  UI 작업을 확인하며, 로컬과 클라우드 VM에서 모두 된다.
- SSH 위의 에이전트는 노트북을 닫아도 계속 일한다.

새 Agents Window는 오픈 베타로 오늘 공개되고
앞으로 몇 주에 걸쳐 넓게 배포된다고 한다.

### 새 Grok Build TUI

터미널 제품은 기존 Grok Build TUI의 인터페이스를 유지하면서
내부에서는 Cursor 에이전트 하네스의 새 개선판을 돌린다.
Cursor CLI 사용자는 에이전트 사이 조율,
워크플로, 메모리 같은 기능을 새로 얻는다고 한다.

| 기능                 | 글의 설명                                                                                                       |
| -------------------- | --------------------------------------------------------------------------------------------------------------- |
| 서드파티 모델        | Anthropic, Google, 오픈 모델의 최신 모델을 터미널에서 쓴다                                                      |
| Code mode와 워크플로 | 큰 작업을 자동으로 쪼개 수백 에이전트로 병렬 실행하고 검증해 하나의 보고서로 요약한다                           |
| 동적 메모리          | 에이전트가 세션에서 배운 것을 이어 받아 다음 세션이 지난 세션이 끝난 곳에서 시작한다                            |
| 에이전트 간 메시징   | 세션 안의 서브에이전트(subagent)가 서로 직접 말해 조율하고, 사용자는 어느 층에서든 조종(steer)한다              |
| 원격 제어            | 노트북에서 시작한 세션을 Grok Build 모바일 앱에서 계속 조종하며, 명령과 파일 수정과 테스트는 내 컴퓨터에서 돈다 |

다른 코딩 CLI와의 호환도 내세운다.
`/import-claude`는 Claude Code의 권한, 환경 변수,
MCP 서버, 훅을 한 번에 가져오고, `/resume-claude`와
`/resume-codex`는 이전 Claude Code나 Codex 세션을 Grok Build에서 이어 간다.

### 이름 변경과 전망

12월 7일부터 Slack, GitHub, Linear,
Jira 같은 앱에서 `@Cursor` 대신 `@Build`를 쓴다.
명령줄과 API 자동화에서 `agent`를 부르는 호출은 그대로 동작한다고 한다.
글은 2027년에 컴퓨트 10GW를 추가로 가동하고 첫 Starmind 위성을
쏘아 우주 기반 컴퓨트를 현실로 만들 계획이라고 쓰며, 12월 3일 워크숍을 안내한다.

### 제품 페이지의 소개

제품 페이지는 Grok Build를 “AI 엔지니어링 팀원”으로 소개하고,
일을 맡긴 뒤 돌아온 결과를 검토하는 방식을 앞세운다.[^product]
Grok, Anthropic, OpenAI, open-weight 모델을 쓸 수 있으며,
요청마다 성능과 비용을 따져 모델을 골라 보낸다고 설명한다.[^product]
클라우드 에이전트는 Mac, Windows, Linux VM을 하나씩 받아 코드와
테스트를 실행하고 증거를 붙인 pull request를 돌려준다.[^product]

리뷰 에이전트는 네 가지다.[^product]

- Bugbot: pull request의 버그를 찾는다.
- Security Review: 취약점과 수정안을 낸다.
- Change Monitors: 반영되는 위험한 변경을 살핀다.
- Incident Management: 무엇이 왜 고장 났는지 알린다.

활용 사례에는 다음 수치가 붙어 있다.[^product]

| 사례             | 제품 페이지의 수치                  |
| ---------------- | ----------------------------------- |
| 버그 분류와 해결 | 주 2,000건의 자율 에이전트 실행     |
| 코드 리뷰        | 월 2,000건의 pull request 리뷰      |
| 새 기능 개발     | 주간 production commit 3배          |
| 마이그레이션     | 한 핵심 마이그레이션에서 75% 빨라짐 |
| 자동 테스트      | flaky test 850개에서 0개            |

기업용으로는 무보존(zero data retention), 고객 데이터 학습 금지,
SAML SSO, SCIM, SOC 2 Type 2 인증, 연간 침투 테스트,
저장 시 AES-256과 전송 시 TLS 1.2 이상의 암호화를 내세운다.[^product]
설치는 `curl -fsSL https://grok.com/product/build/install.sh | bash`로 하며,
데스크톱 앱과 CLI를 macOS, Linux, Windows에서 쓴다.[^product]

## 분석

### 브랜드 통합은 제품보다 이름의 정리가 먼저다

글이 반복하는 문장은 핵심 경험이 바뀌지 않는다는 것이다.
Cursor 앱은 이름이 Grok Build로 바뀌고, 사용자가 맡기는 일(IDE,
에이전트 세션, 서드파티 모델)은 이전과 같다.
바뀌는 것은 이름과 호출 방식(`@Build`)이고, 자동화 호출은 유지된다.
Grok, Grok Build, Grok Bot, Grok API, Grok Origin의 다섯 이름은 제품 군을
한 줄로 세우는 구도이며, 코딩은 그 가운데 개발자와 기업 팀용 하나다.

### 이전 마찰을 낮추는 호환 명령이 눈에 띈다

`/import-claude`와 `/resume-claude`,
`/resume-codex`는 다른 도구에서 설정과 세션을 가져오는 명령이다.
쓰던 도구의 권한, MCP 서버, 훅까지 옮겨 주면 갈아타는
비용이 설정 파일을 다시 쓰는 수준에서 명령 한 줄로 내려간다.
에이전틱 코딩 도구 사이의 경쟁이 모델 성능뿐
아니라 이식 비용에서도 벌어지고 있음을 글이 보여 준다.

### 에이전트 간 메시징은 오케스트레이터-서브에이전트(orchestrator-subagent)의 한계를 건드린다

글은 세션 안의 서브에이전트가 서로 직접 말해 조율하고
막힌 서로를 풀어 준다고 설명한다.
[오케스트레이터-서브에이전트 병렬 처리와 병합 비교][orch]에서 정리한 기본 구조는
서브에이전트가 오케스트레이터에게만 결과를 돌려주는 모양이므로,
서브에이전트끼리의 직접 대화는 그 구조에 메시지 통로를 더하는 변형이다.
글은 이 통로가 어떤 조율 비용(coordination tax)을 만드는지는 설명하지 않는다.
이는 글에 없는 해석이다.

## 비평

### 성능 수치에 측정 조건이 없다

3배 반응성, 더 빠른 로딩, 더 적은 메모리는 비교 대상과 작업,
기기를 밝히지 않은 서술이다.
전환이 몇 초에서 즉각으로 바뀌었다는
표현도 어떤 길이의 대화에서 잰 것인지 나오지 않는다.
재작성을 몇 주에 마쳤다는 말도 처음 계획한 몇 달과 비교한 자체 보고여서,
같은 작업을 다른 방식으로 했을 때의 기준선이 없다.

### 변하지 않는다는 말과 바뀌는 구조가 함께 있다

글은 앱의 핵심 경험이 그대로라고 하면서 Agents Window를 처음부터 다시 쓰고
IDE의 VS Code 내부 위에서 떼어 냈다고 한다.
이 변경이 VS Code 확장이나 기존 설정에 어떤 영향을 주는지는 쓰이지 않았다.
오픈 베타이고 앞으로 몇 주에 걸쳐 배포된다는 문장은,
지금 쓰는 사용자 모두가 같은 앱을 보지는 않는다는 뜻이다.

### 사례 수치의 출처와 기준

제품 페이지의 2,000건, 3배, 75%, 850개라는 수치에는 기간의 시작점,
비교 기준, 측정 방법이 붙어 있지 않다.[^product]
주 2,000건의 실행은 사용량일 뿐 해결한 버그의 수가 아니며, flaky test가
0이 된 것도 고친 결과인지 지우거나 건너뛴 결과인지 수치만으로는 구분되지 않는다.


### 전망의 근거가 제품 글에 붙어 있다

2027년의 10GW와 위성은 코딩 도구의 기능과 직접 이어지지 않는 계획이고,
더 똑똑한 모델과 더 유능한 에이전트로 이어진다는 서술이 근거 없이 놓여 있다.
제품 공지에서 장기 계획은 방향의 표시로 읽어야 한다.

### 이름이 바뀌는 것에 대한 사용자의 반응은 아쉬움이다

HN에서 andrewlin247은 Cursor가 훨씬 나은 이름이었다고 했고,[^andrewlin247]
rearview는 Grok Build가 Cursor만큼 멋져 보이지 않는다고 했다.[^rearview]

실사용 경험을 든 반응도 있다.
약 9개월 동안 Cursor를 많이 썼다는 ryx는 다른 모델용 credit은 며칠 만에 떨어지고
Grok 사용량은 한 달 내내 20% 아래였다며,
Grok이 코딩과 계획에서 Claude에 못 미친다고 떠날 뜻을 밝혔다.[^ryx]
jdlyga는 앱이 이전 중인 상태처럼 느껴지며
새 agent window의 베타에 버그가 많다고 했다.[^jdlyga]

GeekNews에서 hmmhmmhm은 한때 Cursor를 주력으로 썼는데
지금은 Claude와 ChatGPT만 쓴다고 했고,[^hmmhmmhm] mse9000은 설정을
옮기기 귀찮아 무과금으로 Codex 변경 보기 도구로 쓰고 있었다고 했다.[^mse9000]

이름과 앱의 핵심 경험이 같다는 글의 설명과 별개로,
이름 변경이 기존 사용자의 애착이나 이탈 계기로 읽히는 반응이다.

## 인사이트

### 도구의 이름보다 하네스가 제품의 정체성이 된다

Cursor의 에이전트 하네스가 터미널 제품의 밑바탕이 되고,
같은 하네스가 Agents SDK로 열린다.
앱과 TUI와 웹이 같은 기반을 쓰는 구조는, 에이전틱 코딩 제품이 모델을
고르는 쪽에서 하네스를 고르는 쪽으로 넘어간다는 흐름과 맞닿는다.
이는 글에 없는 해석이다.

### 같은 날 이름이 바뀌는 만큼 연결된 자동화는 점검 대상이다

12월 7일에 `@Cursor` 호출이 `@Build`로 바뀐다고 하므로,
Slack과 GitHub 같은 곳에 걸어 둔 멘션 규칙과 팀 문서가 영향을 받는다.
명령줄과 API 호출은 유지된다고 하니 점검은 멘션 기반 연동에 집중하면 된다.
이는 글에 없는 해석이다.

---

[^product]: [Grok Build: Autonomous AI coding agents | Grok](https://grok.com/product/build)

[^andrewlin247]: <https://news.ycombinator.com/item?id=50704213>

[^rearview]: <https://news.ycombinator.com/item?id=50707446>

[^ryx]: <https://news.ycombinator.com/item?id=50705313>

[^jdlyga]: <https://news.ycombinator.com/item?id=50707297>

[^hmmhmmhm]: <https://news.hada.io/topic?id=38215#cid70954>

[^mse9000]: <https://news.hada.io/topic?id=38215#cid70953>

[orch]: ../agentic-coding/orchestrator-subagent.md
