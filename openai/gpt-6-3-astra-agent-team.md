# GPT-6.3 Astra 에이전트 개발팀 구성 강좌

트윗: [GPT-6.3 Astra Agent Engineering: Build Your Own AI Development Team (Full Course)](https://twitter.com/beamnxw/status/2132619201038680210)

## 요약

beamnxw(`@beamnxw`)가 2026년 12월 15일에 올린 7분 분량의 Twitter Article이다.
조회수는 210만이고 팔로워는 2만 200명으로 표시된다.
글은 12월 11일에 나온 GPT-6.3 Astra를
Codex 저장소 안에서 돌리는 방법을 아홉 단계로 가르친다.

서두의 주장은 이렇다.
Codex를 제대로 연결하면 GPT-6.3 Astra가
저장소 안에서 역할 네 개짜리 개발팀으로 움직인다.
범위를 정하는 Architect, 깔끔한 diff를 만드는 Builder,
Chromium에서 데스크톱과 모바일 화면을 보는 UI Reviewer,
인계 전에 모든 시험 관문을 강제하는 QA Verifier다.
파일 일곱 개짜리 폴더를 15분 만에 만들고
잠들기 전에 첫 밤샘 작업을 시작할 수 있다고 한다.
글쓴이는 대다수가 빈 채팅창에 옛 모델용 규칙을 붙여 넣고
한 주치 한도를 20분 만에 태운다고 쓴다.

글이 모델에 대해 전하는 정보는 다음과 같다.
유료 요금제(Plus, Pro, Business)의 사용량 한도가 이전 Astra 모델의 3배이고,
컨텍스트 윈도우(context window)는 1,050,000토큰(입력 최대 922,000),
최대 출력은 128,000토큰, 지식 기준일은 2026년 5월 18일이다.
오디오와 비디오를 직접 입력으로 받고,
Codex에서는 최대 24시간 도는 Persistent mode를 쓸 수 있다.

아홉 단계는 다음과 같다.

| 단계 | 내용                                              |
| ---- | ------------------------------------------------- |
| 1    | Codex를 갱신하고 gpt-6.3-astra로 돌고 있는지 본다 |
| 2    | 모델을 세 레인(lane)으로 나눠 한도를 아낀다       |
| 3    | OpenAI의 세 가지 규칙으로 짧은 `AGENTS.md`를 쓴다 |
| 4    | 역할 네 개와 파일 일곱 개로 팀을 설계한다         |
| 5    | 프롬프트 한 번으로 90초 안에 파일을 만든다        |
| 6    | Playwright MCP로 화면을 보고 스스로 점검하게 한다 |
| 7    | Persistent mode로 첫 밤샘 작업을 시작한다         |
| 8    | 오늘 밤 돌릴 임무 세 가지를 붙여 넣는다           |
| 9    | Responses API로 24시간 팀을 자동화한다(보너스)    |

## 설정하기

### 모델과 도구를 먼저 갱신한다

옛 ChatGPT와 Codex 스레드는 gpt-6.2-astra에 묶여 있을 수 있다.
글은 네 가지를 점검하라고 한다.
Codex CLI를 0.177.1 이상으로 올리고, 새 스레드의 선택기에
GPT-6.3 Astra가 보이는지 보고, 위의 사양이 맞는지 모델 문서와
대조하고, 기존 프로젝트는 마이그레이션 명령으로 옮긴다.

```bash
npm i -g @openai/codex
```

```text
$openai-docs migrate this project to gpt-6.3-astra
```

### 모델을 세 레인으로 나눈다

최대 reasoning effort를 작은 수정에도 쓰면 주간 한도가 빨리 줄어든다.
글은 OpenAI의 모델 선택 가이드를 세 레인으로 옮겨 적는다.

| 레인      | 모델                           | 쓰는 일                                |
| --------- | ------------------------------ | -------------------------------------- |
| 빠른 반복 | gpt-6.2-sol                    | 서식, 상용구 스크립트, 작은 PR 수정    |
| 일상 작업 | gpt-6.3-astra(medium)          | 여러 파일 기능, 디버깅, UI, 리뷰       |
| 밤샘 작업 | gpt-6.3-astra(Persistent mode) | 몇 시간짜리 이전, 큰 리팩터링, 앱 전체 |

기본값은 medium이다.
high, xhigh, max와 Persistent는 자동 시험이 받쳐 주는
범위가 정해진 작업에만 쓴다.
근거로는 두 사례를 든다.
한 사용자는 20달러 요금제에서 medium으로 340만 토큰을 썼고,
다른 사용자는 200달러 요금제 한도의 2%로 50분 만에 3D 게임을 만들었다고 한다.

### `AGENTS.md`를 줄인다

옛 모델에서 복사한 400줄짜리 `AGENTS.md`는 오늘 줄이라고 한다.
글이 전하는 OpenAI 엔지니어 Eric Lim의 네 가지 조언은 이렇다.
옛 모델 때 쌓인 지시는 걷어내되 구조 규칙과 보안 경계는 남긴다.
구현 단계가 아니라 원하는 결과, 제약, 합격 기준을 적는다.
가정에 도전하고 실패를 조사하고 범위 안에서 대안을 시험하게 한다.
medium에서 시작해 복잡할 때만 올린다.

Codex는 `AGENTS.md`를 32 KiB까지 위에서 아래로 합친다.
순서는 `~/.codex/AGENTS.md`, 저장소 루트, 하위 폴더의 `AGENTS.md`다.
글은 OpenAI의 Codex 시스템 프롬프트에서 따왔다는 세 규칙을 넣은 틀을 준다.

```markdown
# Project AGENTS.md

## Stack & Commands
- Package manager: pnpm (never use npm or yarn)
- Dev server: pnpm dev
- Lint & typecheck: pnpm lint && pnpm typecheck
- Tests: pnpm test
- Build: pnpm build

## Team Execution Rules (OpenAI Codex Core)
1. On pushback: evaluate the feedback on its merits. If your reasoning still holds, defend it. If you were wrong, acknowledge the specific mistake and correct it.
2. On blockers: if your chosen approach creates an obstacle, change your approach within the task scope and continue.
3. On long runs: send a brief commentary update roughly every 60 seconds.

## Hard Boundaries
- Never read or print .env files, API keys, or credentials.
- Never run destructive database resets, force pushes, or external deploys without user confirmation.
- Stay inside repo scope. If an external call fails twice, log it in PROGRESS.md and use a testable mock.
- Leave lint, typecheck, and relevant tests green before handoff.
```

이미 있는 파일은 Codex에게 감사시킨다.
프롬프트는 스킬 트리거를 짧게 하고, 매번 시험과 문서 읽기를 되풀이시키는
문구를 지우고, 모호한 규칙을 금지 행동과 정확한 검증 명령으로 바꾸게 한다.
보안 규칙은 지우기 전에 반드시 물어보라고 덧붙인다.

### 역할 네 개와 파일 일곱 개

계획, 코딩, UI 검토, 최종 QA를 한 프롬프트에 섞으면
몇 시간짜리 실행이 느려진다고 글은 말한다.
그래서 저장소를 Codex 스킬(skill)로 나눈다.
루트에 `AGENTS.md`, `DONE.md`, `PROGRESS.md`가 있고,
`.agents/skills/` 아래에 역할마다 `SKILL.md`가 하나씩 있다.

| 역할        | 켜지는 때             | 하는 일                                                       |
| ----------- | --------------------- | ------------------------------------------------------------- |
| Architect   | 기능 범위를 정하기 전 | 진입점과 시험을 읽고, 측정 가능한 검사를 `DONE.md`에 쓴다     |
| Builder     | 마일스톤을 구현할 때  | 최소 diff를 만들고, 30분마다 `PROGRESS.md`에 적는다           |
| UI Reviewer | 프런트엔드를 고친 뒤  | 1440x900과 390x844 화면을 찍고 콘솔 오류를 본다               |
| QA Verifier | 최종 인계 전          | 전체 시험을 새로 돌리고 관측한 출력이 있을 때만 PASS로 적는다 |

각 `SKILL.md`는 짧은 트리거 설명을 달아서
지금 필요한 역할의 규칙만 로드되게 한다.
두 설계안 사이에서 망설일 때는 서브에이전트(subagent) 둘에게
안 A와 안 B를 따로 만들게 하고 결과를 나란히 비교한다.
Codex CLI의 `/subagents`로 자식 스레드를 보고 전환할 수 있다.

파일은 손으로 만들지 않고 프롬프트 한 번으로 만든다.
Codex가 저장소의 설정 파일에서 스택을
알아낸 뒤 세 가지를 한 번에 묻고 답을 기다린다.
앞으로 7일의 목표, 인계 전에 통과해야 하는 빌드·린트·시험 명령,
자동으로 건드리면 안 되는 파일과 행동이다.
답을 받으면 일곱 파일을 저장소에 맞게 만들고
최종 트리와 연결된 명령을 보여 준다.

### 모델에게 화면을 보여 준다

UI Reviewer에게 실제 브라우저를 주는 명령은 한 줄이다.

```bash
codex mcp add playwright -- npx @playwright/mcp@latest
```

그러면 UI Reviewer가 Chromium으로 앱을 열고, 콘솔 오류를 보고,
데스크톱과 모바일 화면을 찍어 깨진 레이아웃을 고친 뒤 인계한다.
글은 OpenAI의 Dominik Kundel이 6시간짜리 Persistent
프롬프트 하나로 직접 만든 렌더러를 완성한 사례를 든다.
모델이 자기 화면을 보고 시각적 오류를 스스로 고친 결과라고 한다.
녹화한 버그 보고나 통화는 `.mp4`로 넣으면 Builder가 실패한 시점을 재현한다.

### 첫 밤샘 작업을 시작한다

Codex 앱이나 ChatGPT 데스크톱에서 추론 노력 슬라이더 옆의
무한대(∞) 단추를 누르거나 `/persistent`를 입력한다.
Persistent mode는 검사를 통과할 때까지 가설을 시험하고
스스로 고치며 최대 24시간 돈다.
글은 아침에 끝난 코드를 보려면 네 가지를 지키라고 한다.

| 규칙               | 내용                                                                                            |
| ------------------ | ----------------------------------------------------------------------------------------------- |
| 검사를 먼저 적는다 | “대시보드를 개선해라” 대신 경로 4개가 200을 돌려주는지 같은 시험 가능한 관문을 `DONE.md`에 쓴다 |
| 30분마다 기록한다  | 한도 때문에 밤에 멈춰도 끝낸 중간 목표를 바로 알 수 있다                                        |
| 예산을 정한다      | 4시간에서 8시간으로 시작한다                                                                    |
| 중간에 조종한다    | 휴대폰에서 `PROGRESS.md`를 보고 지금 단계에 맞는 짧은 정정을 보낸다                             |

### 오늘 밤 돌릴 임무

글은 복사해 쓸 임무 세 가지를 붙인다.
모두 결과, 제약, 검증(먼저 `DONE.md`에 쓴다)의 세 칸으로 되어 있다.

| 임무                         | 역할                            | 검증                                                       |
| ---------------------------- | ------------------------------- | ---------------------------------------------------------- |
| MVP 기능이나 랜딩 페이지     | 네 역할 전체                    | lint, typecheck, build 통과, 화면에 콘솔 오류 0, 회귀 시험 |
| 저장소 정리와 죽은 코드 제거 | Architect, Builder, QA Verifier | 묶음마다 전체 시험 통과, 지운 줄 수를 `PROGRESS.md`에 기록 |
| A/B 시제품 비교              | 서브에이전트 둘과 UI Reviewer   | 둘 다 typecheck 통과, 화면 캡처와 장단점 요약              |

### API로 24시간 팀을 돌린다

CI나 Python 스크립트에서 시작하려면 Responses API의 Persistent 추론을 쓴다.
필수 조건은 `background=True`, `clock` 도구,
고정된 `reasoning.effort`의 생략이다.

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.3-astra",
    background=True,
    tools=[{"type": "clock"}],
    reasoning={"experimental": {"persistent": {"deadline": "24h"}}},
    input=(
        "Follow AGENTS.md and DONE.md in this repo. "
        "Refactor the billing webhook handler, add regression tests, "
        "and log milestones to PROGRESS.md."
    ),
)

print(response.id, response.status)
```

글이 경고하는 조용한 함정은 세 가지다.
`effort: "none"`을 보내면 HTTP 400이 난다.
유효한 값은 low, medium, high, xhigh, max뿐이다.
`reasoning.effort`와 persistent를 함께 보내면 안 된다.
`mode: "pro"`는 제거되었고 `service_tier: "ultrafast"`는
지원되지 않으므로 `"fast"`를 쓰거나 생략한다.

## 비평

### 수치와 “공식”이라는 표지에 출처가 없다

서두의 “90%”는 어디서 나온 비율인지 밝히지 않는다.
세 규칙이 OpenAI의 Codex 시스템 프롬프트에서
온 것이라는 말에도 원문 링크가 없다.
규칙의 문구는 따옴표 없이 풀어 쓴 형태여서 원래 문장과 같은지 가릴 수 없다.
3배 한도도 Codex 책임자의 확인이라고 전할 뿐이다.
같은 모델을 다룬
[GPT-6.3 Astra 프롬프트 가이드](gpt-6-3-astra-prompting-guide.md)는
3배를 Business 요금제에 적는데, 이 글은 Plus와 Pro까지 포함한다.

컨텍스트 윈도우도 다르게 읽힌다.
이 글은 1,050,000토큰을 모델의 사양으로 적고
Codex에서 얼마를 쓰는지는 말하지 않는다.
앞의 프롬프트 가이드 문서는 API 컨텍스트가 105만이지만
Codex는 기본으로 27만 2천 토큰으로 돌린다고 적는다.
저장소 작업을 설계하는 독자에게 중요한 숫자는 뒤쪽인데 이 글에는 없다.

### 역할을 나눠도 판정자는 같은 모델이다

네 역할은 한 모델이 읽는 네 개의 지시문이다.
QA Verifier는 Builder가 만든 결과를 같은 모델의 시선으로 점검한다.
역할마다 권한이 다르지도 않다.
`Hard Boundaries`는 `AGENTS.md`에 적은 문장일 뿐이어서
`.env`를 읽지 말라는 부탁은 샌드박스나 승인 설정 없이는 강제되지 않는다.
글은 Codex의 샌드박스와 승인 모드를 한 번도 언급하지 않는다.

그래서 “QA Verifier가 시험 관문을 강제한다”는 표현은 과하다.
강제하는 것은 `DONE.md`에 적힌 시험 명령과 그 명령의 종료 코드이고,
역할은 그 명령을 돌리라고 상기시키는 문구에 가깝다.
역할을 나눈 효과를 같은 일을 한 프롬프트로 돌린 결과와 견주는 비교는 글에 없다.

### 붙여 넣기 권유가 가장 큰 위험을 숨긴다

글은 서두에서 이 글 자체를 Codex에 붙여 넣으라고 거듭 권한다.
에이전트가 페이지의 지시문을 그대로 따르는 구조는
프롬프트 인젝션(prompt injection)이 노리는 지점이다.
글 안에는 전역 설치(`npm i -g`)와 고정하지 않은
`npx @playwright/mcp@latest`, MCP 서버 추가 같은 명령이 있다.
글쓴이를 의심할 근거가 있다는 뜻이 아니다.
다만 같은 문장이 다른 사람의 글에 들어 있을 때와
구별하는 장치가 없다는 점이 문제다.
붙여 넣기만으로 설정이 끝나는 흐름에서는
사람이 명령을 읽고 고르는 단계가 빠진다.

### 성공 사례는 시험이 있는 일에 몰려 있다

인용된 사례는 3D 게임, 렌더러, 25만 줄 정리, 서브에이전트 617개를 쓴 한 주다.
모두 실행되거나 컴파일되는지로 성공을 가릴 수 있는 일이다.
취향이 판정자인 일이나 시험이 빈약한 오래된 저장소에서
이 구성이 어떻게 되는지는 보여 주지 않는다.
실패한 밤샘 작업과 날려 버린 한도의 사례도 없다.

## 인사이트

### 역할보다 파일이 남는 부분이다

이 글에서 역할 이름을 지우고 남는 것은 `DONE.md`와 `PROGRESS.md`다.
하나는 끝의 정의이고 다른 하나는 중단 지점의 기록이다.
같은 글쓴이가 Claude Code용으로 쓴
[Opus 5.5 하니스 글](../agentic-coding/opus-5-5-harness-setup.md)의 핵심 주장도
완료를 점검 가능한 증거로 정의하라는 것과 진행 상황을 파일에 남기라는 것이다.
모델과 도구가 바뀌어도 같은 두 가지가 반복된다는 점은 이 두 파일이
특정 제품 기능이 아니라 긴 작업의 구조적 필요라는 뜻이다.
역할 구성은 모델이 바뀌면 다시 짜야 하지만 이 두 파일은 그대로 옮겨 간다.

### 한도가 설계의 제약이다

세 레인, medium 기본값, 4시간에서 8시간의 예산,
30분 기록은 모두 사용량 한도를 어떻게 쓸지에서 나온 규칙이다.
능력이 아니라 소비를 설계하는 글이라는 뜻이다.
한도가 밤 사이에 소진돼 실행이 멈추는 일을 전제하고
`PROGRESS.md`로 이어서 시작할 자리를 마련해 두는 것이 그 증거다.
요금제 한도가 바뀌면 이 구성의 최적점도 움직인다.
한도가 3배로 늘었다는 사실이 레인 구분을 덜 중요하게 만드는지,
더 큰 일을 맡길 여유를 줄 뿐인지는 글이 답하지 않는다.

### 밤샘 실행의 신뢰는 검사 명령의 질에 달려 있다

QA Verifier가 같은 모델이라는 약점은 시험 명령으로 보완해야 한다.
`DONE.md`의 검사가 종료 코드를 돌려주는 명령일수록 판정자가 모델에게서 멀어진다.
반대로 “화면이 깔끔해 보인다” 같은 항목은 모델의 취향이 판정하게 된다.
[GPT-6.3 Astra 프롬프트 가이드](gpt-6-3-astra-prompting-guide.md)의
성공 사례도 모두 스스로 확인할 수 있는 무엇이 있었다.
이 구성을 쓰려는 사람은 역할 문서를 다듬기 전에 검사 명령 세 개를 먼저 쓰고,
그것이 사람의 판단 없이 PASS와 FAIL을 가르는지 보면 된다.
