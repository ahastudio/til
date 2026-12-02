# 오케스트레이터-서브에이전트 병렬 처리와 병합 비교

하나의 작업을 여러 서브에이전트(subagent)에게 나눠 동시에 진행하고,
끝난 조각을 하나의 결과로 합쳐 완료 시간을 줄이는 기능을
Cursor를 비롯한 여러 도구에서 비교한다.
Anthropic은 이 구조를
오케스트레이터-서브에이전트(orchestrator-subagent) 패턴이라 부른다.
비교의 중심은 서브에이전트의 병렬 실행과 결과의 병합(merge)이다.
워크트리(worktree) 격리는
동시에 편집하는 조각끼리 부딪히지 않게 하는 수단의 하나로만 다룬다.
각 서브에이전트가 서로 다른 일을 하는 병렬 세션이 아니라,
한 작업의 조각을 맡는 경우를 기준으로 삼는다.
쪼개기부터 검증까지 한 도구가 모두 맡는 경우는 드물고,
대부분의 도구는 합치기 앞이나 뒤에서 멈춘다.
도구마다 쓰는 공식 표현이 달라서
비교표에는 각 도구가 쓰는 이름을 그대로 적었다.

## 목차

- [비교 기준](#비교-기준)
- [정립된 용어](#정립된-용어)
  - [오케스트레이터-서브에이전트(orchestrator-subagent)](#오케스트레이터-서브에이전트orchestrator-subagent)
  - [parallelization과 orchestrator-workers](#parallelization과-orchestrator-workers)
  - [scatter-gather와 fork-join](#scatter-gather와-fork-join)
  - [이 문서의 용어 선택](#이-문서의-용어-선택)
- [한눈에 보기](#한눈에-보기)
- [속도와 비용](#속도와-비용)
  - [속도를 내는 조건](#속도를-내는-조건)
  - [속도에 따르는 비용](#속도에-따르는-비용)
- [다른 자료가 부르는 이름과 구성](#다른-자료가-부르는-이름과-구성)
- [병렬 실행의 세 가지 모양](#병렬-실행의-세-가지-모양)
- [쓸 때와 피할 때](#쓸-때와-피할-때)
- [병목과 비용을 줄이는 방법](#병목과-비용을-줄이는-방법)
- [실험과 측정이 보여 주는 것](#실험과-측정이-보여-주는-것)
- [배포 전에 정할 결정](#배포-전에-정할-결정)
- [Cursor](#cursor)
  - [공식 표현](#공식-표현)
  - [공식 기능과 부품](#공식-기능과-부품)
  - [쪼개기](#쪼개기)
  - [병렬 실행과 충돌 방지](#병렬-실행과-충돌-방지)
  - [합치기](#합치기)
  - [다른 공식 조율 기능](#다른-공식-조율-기능)
  - [병합용 외부 도구](#병합용-외부-도구)
  - [도구를 고르는 기준](#도구를-고르는-기준)
  - [쓸 때의 주의](#쓸-때의-주의)
  - [Cursor에 없는 것](#cursor에-없는-것)
  - [이름에 대한 메모](#이름에-대한-메모)
- [Claude Code](#claude-code)
  - [`/batch`](#batch)
  - [서브에이전트의 워크트리 격리](#서브에이전트의-워크트리-격리)
  - [에이전트 팀(agent teams)](#에이전트-팀agent-teams)
  - [동적 워크플로(dynamic workflows)](#동적-워크플로dynamic-workflows)
- [GitHub Copilot CLI의 `/fleet`](#github-copilot-cli의-fleet)
- [Gemini CLI](#gemini-cli)
- [Codex](#codex)
- [독립 오케스트레이터 도구](#독립-오케스트레이터-도구)
  - [분해에서 병합까지 있는 도구](#분해에서-병합까지-있는-도구)
  - [조각이 아니라 독립 작업을 돌리는 도구](#조각이-아니라-독립-작업을-돌리는-도구)
- [정리](#정리)
  - [어디까지 되는가](#어디까지-되는가)
  - [모든 자료가 공통으로 말하는 조건](#모든-자료가-공통으로-말하는-조건)
  - [속도의 원천](#속도의-원천)
  - [상황별 선택과 실패 조건](#상황별-선택과-실패-조건)


## 비교 기준

한 작업이 결과가 되기까지 네 단계를 지나고,
충돌 방지는 병렬로 도는 조각이 서로를 덮어쓰지 않게 하는 장치다.
도구마다 이 다섯 가지 가운데 어디까지 맡는지가 갈린다.

```text
작업 → 쪼개기 → [조각 A | 조각 B | 조각 C] 병렬 실행 → 합치기 → 검증 → 결과
                  └─ 충돌 방지: 조각이 서로 덮어쓰지 않게 하는 장치 ─┘
```

1. 쪼개기(decompose): 도구가 작업을 자동으로 분해하는가.
2. 병렬 실행(parallel execution): 조각을 동시에 돌리는가, 의존 순서를 지키는가.
3. 합치기(combine): 조각이 하나의 결과로 모이는가, 조각마다 PR이 되는가.
4. 검증(verification): 합치기 전에 테스트나 검토 단계가 있는가.
5. 충돌 방지(conflict avoidance): 동시에 편집하는 조각이 서로 덮어쓰지 않게 하는
장치가 있는가.

이 문서에서 합치기는 조각의 결과가 하나로 모이는 단계 전체를 가리킨다.
병합(merge)은 그 가운데 Git 브랜치를 합치는 일이고,
종합(synthesis)은 서브에이전트가 돌려준 결과를
오케스트레이터가 하나의 답으로 정리하는 일이다.

## 정립된 용어

한 작업을 쪼개 병렬로 돌리고 합치는 흐름에는 분야마다 자리 잡은 이름이 있다.
서브에이전트를 쓰는 이 문서의 대상에는 에이전트 분야의 이름을 쓴다.

### 오케스트레이터-서브에이전트(orchestrator-subagent)

Anthropic은 멀티 에이전트 조율 방식 다섯 가지 중 하나로
오케스트레이터-서브에이전트를 든다.[^anthropic-patterns]
리드 에이전트가 작업을 계획하고 하위 작업을 서브에이전트에게 위임하며
결과를 종합하고,
서브에이전트는 맡은 일을 끝내고 결과를 돌려준다.[^anthropic-patterns]
작업 분해가 분명하고 하위 작업끼리 의존이 적을 때 쓰라고 하며,
Claude Code가 이 방식을 쓴다고 밝힌다.[^anthropic-patterns]
서브에이전트는 각자 맥락 창(context window)을 갖고
정리한 결과만 돌려준다.[^anthropic-patterns]
한계로는 오케스트레이터가 정보 병목이 되는 점을 든다.[^anthropic-patterns]

### parallelization과 orchestrator-workers

Anthropic의 앞선 글은 두 가지를 구분한다.
parallelization은 하위 작업을 미리 정해 두고 동시에 돌리는
방식이다.[^anthropic-agents]
여기에는 작업을 독립된 하위 작업으로 나누는 sectioning과,
같은 작업을 여러 번 돌려 다양한 결과를 얻는 voting의 두 변형이
있다.[^anthropic-agents]
orchestrator-workers는 중앙 LLM이 작업을 그때그때 분해해
worker에게 맡기고 결과를 종합하는 방식이다.[^anthropic-agents]
글은 두 방식의 구조가 비슷하지만
orchestrator-workers에서는 하위 작업이 미리 정해지지 않고
입력에 따라 오케스트레이터가 정한다고 설명한다.[^anthropic-agents]
코딩에서 바꿔야 할 파일의 수와 변경의 성격이 작업마다 달라
예측하기 어려운 경우를 이 방식이 맞는 예로 든다.[^anthropic-agents]

### scatter-gather와 fork-join

분산 시스템의 scatter-gather는 작업을 여러 곳에 병렬로 보내
응답을 기다리고 결과를 하나로 모으는 패턴이다.[^aws-scatter]
AWS 규범 지침은 fan-out과 달리 응답을 기대하고,
결과를 합치고 비교하고 고르는 논리를 보통 적용하는 점이 다르다고
한다.[^aws-scatter]
그리고 에이전트의 병렬화가 이와 닮았다고 쓴다.[^aws-scatter]
병렬 컴퓨팅의 fork-join 모델은 실행이 병렬로 갈라졌다가 합류해
순차 실행으로 돌아가는 방식이며,
재귀로 겹치면 분할 정복의 병렬판이 된다.[^forkjoin]
둘 다 같은 모양을 가리키지만
서브에이전트가 아니라 서비스와 스레드를 대상으로 한 이름이다.

### 이 문서의 용어 선택

이 문서는 서브에이전트가 나오는 흐름 전체를
오케스트레이터-서브에이전트라 부른다.
Cursor는 부모 에이전트가 서브에이전트에게 맡기고
결과를 병합한다고 하므로,
부모 에이전트가 오케스트레이터에 해당한다.[^subagents-doc]
Cursor의 `/multitask`처럼 에이전트가 조각을 정하는 도구는
orchestrator-workers 변형에 해당한다고 본다.
`/best-of-n`처럼 같은 작업을 여러 번 돌려 고르는 도구는
voting에 해당한다고 본다.
이 대응은 이 문서의 해석이다.

## 한눈에 보기

아래 표는 도구별로 다섯 기준을 한 줄에 모은 것이다.
각 도구의 근거와 한계는 뒤의 절에서 다룬다.

| 도구                                 | 쪼개기(decompose)                                                        | 병렬 실행(parallel execution)                      | 합치기(combine)                                      | 검증(verification)                          | 충돌 방지(conflict avoidance)                                    |
| ------------------------------------ | ------------------------------------------------------------------------ | -------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------- | ---------------------------------------------------------------- |
| Cursor `/multitask`과 서브에이전트   | `/multitask`가 자동 분해, 계획의 Build in Parallel[^changelog][^arantic] | 비동기 서브에이전트 무리가 동시에[^changelog]      | 부모 에이전트가 각 브랜치를 병합한다[^subagents-doc] | 자동 검증 없음                              | 기본은 체크아웃 공유, 요청하면 브랜치와 워크트리[^subagents-doc] |
| Claude Code `/batch`                 | 5~30개 독립 단위로 자동 분해[^cc-commands]                               | 단위마다 백그라운드 서브에이전트[^cc-commands]     | 단위마다 PR을 열거나 결과를 보고한다[^cc-commands]   | 각 서브에이전트가 테스트 실행[^cc-commands] | 단위마다 워크트리[^cc-commands]                                  |
| Claude Code 서브에이전트             | 부모 에이전트가 정한다                                                   | 부모가 여럿을 띄운다                               | 문서에 병합 기능이 없다[^cc-worktrees]               | 없음                                        | `isolation: worktree`[^cc-worktrees]                             |
| Claude Code 에이전트 팀(agent teams) | 리드가 나눠 배정한다[^cc-agents]                                         | 여러 세션이 공유 작업 목록으로[^cc-agents]         | 팀원이 작업 목록을 공유한다[^cc-agents]              | 없음                                        | 없음, 파일 집합을 나눠 맡긴다[^cc-teams]                         |
| GitHub Copilot CLI `/fleet`          | 의존 관계가 있는 작업 항목으로[^fleet]                                   | 독립 항목을 한꺼번에, 의존 항목은 기다린다[^fleet] | 오케스트레이터가 결과를 종합한다[^fleet]             | 출력을 검증한다[^fleet]                     | 없음, 파일 시스템 공유[^fleet]                                   |
| Bernstein                            | LLM 플래너가 작업 그래프로[^bernstein]                                   | 작업 그래프에 따라 에이전트를 띄운다[^bernstein]   | 검증을 통과한 변경만 main에 병합한다[^bernstein]     | janitor가 린트, 타입, 테스트[^bernstein]    | 작업마다 워크트리[^bernstein]                                    |
| Augment Intent                       | 코디네이터가 스펙에서 작업으로[^intent]                                  | 구현자가 병렬로 실행[^intent]                      | 검증자 이후 사람이 diff를 보고 병합한다[^intent]     | 검증자가 스펙과 대조[^intent]               | 구현자마다 워크트리[^intent]                                     |

표의 마지막 두 도구가 쪼개기부터 검증까지 가장 넓게 맡는다.
다만 Bernstein은 beta이고 한 사람이 유지하며,[^bernstein][^augment-roundup]
Intent는 macOS 공개 베타라서 널리 쓰이는 도구는 아니다.[^intent]

## 속도와 비용

### 속도를 내는 조건

병렬화가 빠르게 해 주는 것은 서로 독립된 조각을 동시에 돌리는 부분뿐이다.
Cursor는 계획에서 독립된 단계는 동시에,
의존하는 단계는 순서대로 실행한다고 설명한다.[^arantic]
그리고 앞 단계의 결과가 필요한 조각은 병렬화가 맞지 않는다고 적는다.[^arantic]
Copilot `/fleet`도 병렬로 할 수 있는 항목과 기다려야 하는 항목을 가른다.[^fleet]

Anthropic은 오케스트레이터-서브에이전트에서
병렬로 돌리라고 명시하지 않으면 서브에이전트가 차례로 실행되어,
속도 이득 없이 멀티 에이전트의 토큰 비용만 든다고 경고한다.[^anthropic-patterns]
이 문서의 해석으로는 한 작업의 완료 시간이
가장 긴 의존 사슬과 병합과 검증에 걸리는 시간 아래로 내려가지 않는다.
조각을 늘려도 이 둘이 병목이면 빨라지지 않는다.

### 속도에 따르는 비용

Cursor 문서는 서브에이전트마다 자기 맥락과 토큰을 쓰므로
다섯 개를 돌리면 대략 다섯 배의 토큰이 든다고 한다.[^subagents-doc]
Gemini CLI 소개는 병렬 요청 때문에 사용량 한도에 더 빨리 닿는다고 한다.[^gemini]
조각이 겹치는 파일을 고치면 병합에서 충돌이 나서,
줄인 시간을 되돌려 받는다.
Cursor 문서를 옮긴 사이트는 병합할 때마다 테스트를 돌리라고 권하고,[^arantic]
Claude Code 문서는 팀원마다 다른 파일 집합을 맡도록 작업을 나누라고
한다.[^cc-teams]
두 권고 모두 조각의 경계를 파일 단위로 나누고 병합 뒤에 확인하라는 방향이다.

## 다른 자료가 부르는 이름과 구성

같은 골격을 여러 자료가 제 이름으로 부른다.
한 주체가 일을 쪼개 맡기고 끝난 결과를 모은다는 점은 같고, 무엇을 강조하는지가
다르다.

| 자료                   | 부르는 이름                                       | 구조와 강조점                                                                                  |
| ---------------------- | ------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Anthropic 조율 패턴 글 | 오케스트레이터-서브에이전트                       | 리드가 계획하고 위임하고 종합하며, 서브에이전트는 한정된 하위 작업을 끝내면 종료한다           |
| Anthropic 에이전트 글  | orchestrator-workers                              | 하위 작업을 미리 정하지 않고 입력에 따라 오케스트레이터가 그때그때 정한다                      |
| Oxotall                | 오케스트레이터-서브에이전트                       | 순차 보내기, sectioning, voting의 세 모양과 진행 중 재계획을 포괄한다                          |
| Akka                   | 위임형(delegative)                                | 코디네이터가 격리된 하위 작업을 워커에게 주고 결과를 합치며, 분해와 종합이 코디네이터에 몰린다 |
| Atlan                  | supervisor/worker                                 | 중앙 오케스트레이터가 전문 에이전트에게 작업을 라우팅하고 출력을 집계한다                      |
| AZD for Beginners      | 병렬(fan-out/fan-in), 계층형(관리자-워커)         | 병렬은 독립 작업을 동시에 돌리고 끝에서 합치며, 계층형은 위임을 여러 단으로 나눈다             |
| Splunk                 | 계층적 목표 분해(hierarchical goal decomposition) | 부모와 자식의 책임 사슬로 수평 잡담을 수직 인계로 바꾼다                                       |

Oxotall의 글은 Anthropic의 앞선 글을 참고 글로 들고,[^oxotall] Atlan의
supervisor/worker와 Akka의 위임형은 각자의 제품과 프레임워크 용어로 같은 구조를
설명한다.[^atlan][^akka]
AZD for Beginners의 병렬 패턴은 Azure에서 Service Bus로 작업을 흘리고 Cosmos
DB에 상태를 두는 구성으로 풀어 쓴다.[^azd]
Splunk는 이 구조를 에이전트 사이의 다툼과 순환을 막는 두 번째 전략으로 놓고,
NeurIPS 2024의 DEPART 프레임워크를 예로 든다. 나누고, 상태를 평가하고, 다음
action을 계획하고, 전문 에이전트로 수행하고, 돌아보고, 진행을 추적하는 여섯
단계다.[^splunk]

## 병렬 실행의 세 가지 모양

Oxotall은 이 패턴이 세 가지 흔한 모양을 포괄한다고 정리한다.[^oxotall]

| 모양        | 쓰는 때                                       | 예                                                                        |
| ----------- | --------------------------------------------- | ------------------------------------------------------------------------- |
| 순차 보내기 | 하위 작업이 서로의 출력에 의존할 때           | 메뉴 고르기, 부족한 재료의 장보기 목록 만들기, 가게별로 묶기              |
| sectioning  | 독립된 하위 작업이 작업의 다른 면을 맡을 때   | 중고차의 기계 상태, 차체와 도장, 가격, 정비 이력을 서브에이전트 넷이 점검 |
| voting      | 같은 작업을 독립적으로 여러 번 돌려 집계할 때 | 모호한 콘텐츠를 여러 분류기로 판정하고 다수결로 정한다                    |

sectioning과 voting은 Anthropic의 에이전트 구축 글이 말한 parallelization의 두
변형과 같다.[^anthropic-agents]
voting에서는 집계 규칙(다수결, 평균 점수, 가장 전문화된 에이전트 우선)이
voting의 실제 의미를 정한다고 한다.[^oxotall]
Cursor의 `/best-of-n`이 같은 작업을 여러 모델에 돌려 고르는 것은 이 가운데
voting에 해당한다.

오케스트레이터는 순차로 보낼지 병렬로 보낼지를 하위 작업 사이에 순서 의존이
있는지로 정한다.
진행 중에도 서브에이전트의 출력을 살펴 빈틈을 메울 후속 서브에이전트를 보내거나,
발견에 따라 원래 계획을 고치거나, 지금 결과로 충분하면 일찍 끝낼 수
있다.[^oxotall]

## 쓸 때와 피할 때

Anthropic은 작업 분해가 분명하고 하위 작업끼리 의존이 적을 때 이 패턴을 쓰라고
한다.
예는 자동 코드 리뷰다. PR이 오면 보안 취약점, 테스트 범위, 코드 스타일, 아키텍처
일관성을 서브에이전트마다 하나씩 맡기고, 오케스트레이터가 결과를 모아 하나의
리뷰로 종합한다.
각 서브에이전트가 자기 맥락 창에서 일하고 정리된 결과만 돌려주므로
오케스트레이터의 맥락이 주된 작업에 집중한다.[^anthropic-patterns]

피할 때는 서브에이전트들이 중간 발견을 많이 공유해야 할 때다.
한 서브에이전트가 찾은 정보를 다른 서브에이전트가 쓰려면 오케스트레이터를 거쳐야
하고, 그 과정에서 보통 요약되어 세부가 사라진다.
Anthropic은 여러 번 넘기는 사이에 핵심이 빠지곤 한다고
쓴다.[^anthropic-patterns][^oxotall]
서브에이전트가 여러 단계에 걸쳐 맥락을 쌓아야 하면 워커가 오래 사는 에이전트
팀이 맞고, 단계의 전체 순서를 실행 전에 적을 수 있으면 조율 패턴이 아니라
워크플로로 충분하다.[^anthropic-patterns][^oxotall]

## 병목과 비용을 줄이는 방법

오케스트레이터가 모든 흐름을 지나가는 구조라 병목과 단일 장애점이 생긴다.
자료들이 내놓는 완화책은 서로 다른 지점을 겨냥한다.

supervisor가 느리거나 멈추거나 라우팅을 잘못하면 하류 작업이 모두 영향을 받는다.
Atlan은 supervisor 중복, 반복되는 작업 유형의 라우팅 결정 캐시, 사전 검증된 하위
작업을 워커가 자율적으로 처리해 supervisor의 관여를 초기 라우팅과 최종 집계로
한정하는 방법을 든다.[^atlan]

오케스트레이터 하나가 문제를 맥락에 담지 못하면 계층형으로 단을 늘린다.
Oxotall은 단을 더하는 것을 오케스트레이터의 맥락이 병목임이 드러날 때만 하라고
한다. 단마다 정보 손실이 생기고 지연이 쌓이며, 토큰의 상당 부분이 단 사이로
정보를 나르는 데 쓰이면 계층이 문제에 맞지 않는다는 신호라는 것이다.[^oxotall]

비용은 토큰과 시간의 한도로 누른다.
Splunk는 전체 대화 턴을 제한하는 단계 수 상한, 제때 끝나게 하는 경과 시간 상한,
응답을 멈춘 에이전트를 없애는 유휴 시간 감시를 회로 차단기로 쓰라고 한다.
에이전트 사이의 무제한 맥락 공유가 이론상 필요한 것보다 여러 배 많은 토큰을 쓰게
한다는 연구도 인용한다.[^splunk]

하위 에이전트들이 같은 용어를 다르게 쓰면 오케스트레이터가 서로 맞지 않는 결과를
받는다.
Atlan은 매출 질의를 두 에이전트에 동시에 보냈는데 한쪽은 GAAP 인식 규칙으로,
다른 쪽은 계약일 기준으로 계산해 숫자가 갈리는 예를 든다. 두 에이전트는 각자
맞고, 해법은 둘이 같은 정의를 끌어오는 공유 맥락 계층이라고 한다.[^atlan]

## 실험과 측정이 보여 주는 것

Anthropic의 취약점 탐지 실험은 같은 문제를 독립 병렬 에이전트와 조율하는
스웜으로 돌려 비교했다.
Mythos Preview에서 독립 병렬은 650만 토큰으로 21개를, 스웜은 2,700만 토큰으로
266개를 찾았다.
스웜이 찾은 것의 절반가량은 독립 병렬에게 지정한 핵심 디렉터리 바깥이었고, 핵심
디렉터리로 한정하면 토큰당 취약점은 비슷했다.
두 방법이 공통으로 찾은 것은 12개뿐이라 서로를 대체하기보다 보완한다고
평가한다.[^anthropic-multiagent]
이 실험은 [멀티 에이전트는 저절로 협력하지 않는다](./multi-agent-patterns.md)에
따로 정리했다.

논문 하나는 조율 전략을 과제 유형에 따라 고르는 라우팅을 실험했다.
예측한 전략은 모든 모델 팔에서 관측된 최선과 0.10 품질 점수 안에 들었지만 정확한
최선은 아니었고, 구조화된 규정 준수 검증에서는 네 모델 모두 조율이 아니라 단일
에이전트가 최선이었다.
조율을 더하면 평가자가 틀렸다고 보는 외부 인용이 덧붙는다는 설명이다.[^arxiv]
이 논문은 [기업 멀티 에이전트의 조율 전략 동적
선택](./dynamic-coordination-strategy-selection.md)에 정리했다.

Databricks는 자사 보고서 안내에서 기업이 단일 챗봇에서 멀티 에이전트 시스템으로
옮겨 가며 그 시스템이 4개월이 안 되는 기간에 327% 늘었다고 쓴다.
무엇을 시스템 하나로 세는지는 이 안내에 나오지 않는다.[^databricks]

## 배포 전에 정할 결정

Oxotall은 어떤 패턴이든 배포 전에 명시적으로 정할 다섯 가지를 든다.[^oxotall]

| 결정      | 내용                                                                                                        |
| --------- | ----------------------------------------------------------------------------------------------------------- |
| 실패 처리 | 재시도, 대체 동작, 상향 보고, 타임아웃. 하나의 실패가 시스템을 세우는 오케스트레이터 패턴에서 특히 중요하다 |
| 종료 조건 | 반복 한도, 시간 예산, 수렴 규칙, 지정된 결정권자                                                            |
| 집계 전략 | 충돌하는 출력을 어떻게 조정할지                                                                             |
| 측정      | 멀티 에이전트 시스템과 견줄 단일 에이전트 기준선                                                            |
| 자원 예산 | 지연과 비용의 한도가 에이전트와 반복의 최대 수를 정한다                                                     |

작업을 큐로 흘리는 구현에는 더 구체적인 조건이 붙는다.
AZD for Beginners의 조율 패턴 문서는 Service Bus 전달이 최소 한 번이라 중복이
생기므로 작업과 단계마다 멱등성을 저장하고, 순환 의존을 만들지 말고 방향 비순환
그래프를 쓰며, 부분 실패는 오류 표시를 단 부분 결과로 돌려주고, 재시도는 최대 세
번 뒤 dead-letter queue로 보내라고 한다.[^azd]
이 과는 [AZD for Beginners의 멀티 에이전트 조율
패턴](./azd-multi-agent-coordination-patterns.md)에 정리했다.

## Cursor

하나의 작업을 나눠 여러 서브에이전트가 병렬로 처리하고
결과를 현재 브랜치로 합치는 방식을 Cursor의 공식 표현과 기능,
병합을 채우는 외부 도구의 순서로 정리한다.

### 공식 표현

Cursor 문서에는 이 흐름 전체를 가리키는 하나의 이름이 없고,
다음 표현들로 나뉘어 있다.

| 공식 표현                  | 위치              | 뜻                                                                                          |
| -------------------------- | ----------------- | ------------------------------------------------------------------------------------------- |
| Parallel execution         | 서브에이전트 문서 | 여러 서브에이전트를 동시에 띄워 코드베이스의 다른 부분을 맡긴다[^subagents-doc]             |
| Isolated project copies    | 서브에이전트 문서 | 격리를 요청하면 서브에이전트마다 프로젝트 사본(자기 브랜치의 환경)에서 돈다[^subagents-doc] |
| a fleet of async subagents | 3.2 changelog     | `/multitask`가 큰 작업을 작은 조각으로 나눠 비동기 서브에이전트 무리에 맡긴다[^changelog]   |
| Build in Parallel          | 계획(plan) 화면   | 계획에서 독립된 단계는 동시에, 의존하는 단계는 순서대로 실행한다[^arantic]                  |

서브에이전트 문서는 Isolated project copies 절에서
“각자의 환경에서 서브에이전트 무리(swarm)를 돌리라”는 프롬프트를 예로
든다.[^subagents-doc]
오케스트레이터-서브에이전트는 Cursor가 쓰는 말이 아니고,
이 문서가 앞의 정립된 용어에서 가져다 붙인 이름이다.

### 공식 기능과 부품

이 전체를 한 번에 해 주는 단일 기능은 공식 문서에 없다.
다만 부품이 세 개 있고, 이를 이어 쓰면 같은 흐름이 된다.

| 단계                     | Cursor의 부품                                                                               | 상태                                             |
| ------------------------ | ------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| 분해(위임할 조각 정하기) | `/multitask`의 자동 분해, 계획의 Build in Parallel[^changelog][^arantic]                    | 기본은 같은 체크아웃을 공유한다[^subagents-doc]  |
| 병렬 실행과 충돌 방지    | Isolated project copies: 서브에이전트마다 브랜치와 워크트리를 하나씩 받는다[^subagents-doc] | 공식 문서에 있다                                 |
| 병합(결과 종합)          | 부모 에이전트가 각 브랜치의 결과를 병합한다[^subagents-doc]                                 | 자동 병합 도구가 아니라 부모 에이전트의 작업이다 |

병합 쪽을 채우는 외부 도구로
mergesiding, git-worktree-toolbox, agentfleet이 있다.
어느 도구도 분해에서 병합까지를 하나의 기능으로 내놓지 않는다.
이 대응과 부품의 조합은 이 문서의 해석이다.

### 쪼개기

2026년 4월 24일의 Cursor 3.2에서 `/multitask`가 Agents Window에
들어왔다.[^changelog]
요청을 큐에 쌓는 대신 비동기 서브에이전트가 병렬로 처리하고,
큰 작업은 작은 조각으로 나눠 서브에이전트 무리(fleet)가 동시에 맡게
한다.[^changelog]
계획(plan)에서는 Build in Parallel을 눌러
독립된 단계는 동시에, 의존하는 단계는 순서대로 실행하게 할 수 있다고
Cursor 문서를 옮긴 사이트가 설명한다.[^arantic]

중요한 한계는 충돌을 막는 장치가 없다는 점이다.
Cursor 직원은 `/multitask`의 첫 버전을 v0이라 부르며
에이전트끼리 부딪히지 않게 막는 장치가 따로 없다고 답했다.[^multitask-forum]
같은 답에서 시험에는 에이전트들이 변경을 잘 조율했다고 했다.[^multitask-forum]
agentpatterns.ai는 `/multitask`가 맥락(context)만 따로 둘 뿐
같은 체크아웃에 편집이 쌓이므로,
겹치는 파일에는 `/worktree`와 함께 쓰라고 정리한다.[^agentpatterns]

### 병렬 실행과 충돌 방지

Cursor의 서브에이전트 문서에 이 부분이 있다.
워크트리는 동시에 편집하는 조각이 서로 덮어쓰지 않게 하는 수단이다.
서브에이전트는 기본으로 부모의 체크아웃을 공유하므로
여럿이 동시에 편집하면 서로의 변경을 덮어쓸 수 있고,
격리를 요청하면 각자 프로젝트 사본에서 돈다.[^subagents-doc]
문서의 예시 프롬프트는 불안정한 테스트 다섯 개를
서브에이전트 무리가 각자의 환경에서 고치게 하는 것이다.[^subagents-doc]
각 서브에이전트는 자기 브랜치를 가진 환경을 받는데,
같은 기기의 격리된 Git 워크트리이거나
전용 VM과 저장소 복제본을 가진 클라우드 환경이다.[^subagents-doc]
문서는 변경이 각 서브에이전트의 브랜치에 남아 있다가
부모 에이전트가 결과를 병합한다고 적는다.[^subagents-doc]

Cursor 직원도 서브에이전트 무리에는
부모 에이전트에게 서브에이전트마다 워크트리를 만들게 해
각자 자기 브랜치에서 돌게 하라고 안내했고,
클라우드 서브에이전트를 다른 선택지로 들었다.[^branch-thread]
워크트리에는 의존성과 `.env`가 없으므로
`.cursor/worktrees.json`의 `setup-worktree` 명령으로
설치와 파일 복사를 하게 한다.[^worktrees-doc]

### 합치기

공식 문서가 말하는 합치기의 주체는 부모 에이전트다.[^subagents-doc]
따라서 사람이 병합을 맡는 구조가 아니라
부모 에이전트에게 병합을 시키는 구조이고,
이를 자동으로 수행하는 별도의 병합 명령은 없다.

사용자 보고 가운데 이 흐름과 가장 가까운 것은 포럼의 cxmplex가 쓴 방식이다.
서브에이전트를 워크트리별로 두고 `run_in_background: False`로 돌려
부모가 끝날 때까지 기다리게 하며,
같은 요청으로 모두 한꺼번에 띄운다.[^cxmplex]
각 서브에이전트가 자기 워크트리를 만들고 프롬프트를 받아 일하며,
셋이 모두 끝나면 부모가 각 변경을 검토한 뒤 적용한다.[^cxmplex]
이 방식은 공식 기능이 아니라 한 사용자의 운영 방식이다.

명령별로 합치는 방식이 다르다.
`/apply-worktree`는 워크트리의 변경을 내 체크아웃으로 가져온다.
두 워크트리 사이의 충돌은 해결하지 않으므로
브랜치를 하나씩 병합하며 매번 테스트를 돌리라고
Cursor 문서를 옮긴 사이트가 권한다.[^arantic]
`/best-of-n`은 같은 작업을 여러 모델이 각자 워크트리에서 하게 한다.
부모 에이전트가 결과를 논평하고,
서로 다른 구현의 일부를 한 커밋으로 합치게 시킬 수도 있다.[^best-of-n]
다만 공식 문서는 이 명령이 실행을 비교만 하고 병합하지 않는다고도
적는다.[^worktrees-doc]
조각을 나눠 맡기는 것이 아니라 같은 일을 여럿이 해서 고르는 것이라,
오케스트레이터-서브에이전트보다 voting에 가깝다.

### 다른 공식 조율 기능

Cursor에는 병렬 에이전트를 조율하는 공식 기능이 둘 더 있고,
둘 다 워크트리 병합과는 다르다.

Projects는 큰 일을 맡는 코디네이터 에이전트와 대화하는 방식이다.
코디네이터는 코드를 직접 쓰지 않고 계획해 에이전트들에게 맡기며,
끝난 일을 돌려받아 확인하게 한다.[^projects]
Cloud Agents 위에서 돌고,
기능, 이전, 앱 전체 같은 큰 작업에 맞다고 설명한다.[^projects]
워크트리가 아니라 클라우드 환경에서 도는 방식이다.

Cursor 연구 글의 planner와 worker 구조는
planner가 코드베이스를 탐색해 작업을 만들고,
worker가 맡아 끝낸 뒤 변경을 푸시한다.[^research]
수백 개 worker가 같은 브랜치에 푸시하면서 충돌이 적었다고 쓴다.[^research]
제품 기능이 아니라 실험이다.

### 병합용 외부 도구

병합 쪽을 채우는 외부 도구는 네 가지이고 성격이 다르다.

| 도구                 | 형태                                   | 합치는 방식                                                   | 검증과 충돌 대응                                             | 유지 상태                                                                              |
| -------------------- | -------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------- |
| mergesiding          | CLI이자 MCP 서버[^mergesiding]         | `integrate`로 끝난 작업을 한 번에 하나씩 합친다[^mergesiding] | 병합 전에 `verify` 명령이 돌고 실패하면 멈춘다[^mergesiding] | MIT 라이선스, 별 0개, 마지막 푸시 2026년 9월 28일[^mergesiding-api]                    |
| git-worktree-toolbox | MCP 서버이자 CLI(`gwtree`)[^toolbox]   | `grab`으로 워크트리의 변경을 가져온다[^toolbox]               | 검증이나 순서 관리가 없다[^toolbox]                          | 라이선스 표시 없음, 별 21개, npm 최신 0.5.1(2025년 10월 29일)[^toolbox-api][^registry] |
| agentfleet           | 튜토리얼의 Python 스크립트[^shattered] | `merge`가 깨끗한 브랜치를 통합 브랜치에 모은다[^shattered]    | 브랜치 쌍마다 병합을 시험해 충돌을 찾는다[^shattered]        | 배포되는 패키지가 아니다[^shattered]                                                   |
| mestrecs/skills      | 스킬[^mestre]                          | 채팅마다 PR을 만들고 한 번에 하나씩 병합한다[^mestre]         | 공유 테스트 큐와 다른 모델의 교차 검토[^mestre]              | Cursor는 지원 대상이 아니다[^mestre]                                                   |

#### mergesiding

작업(task)마다 프로젝트 옆 폴더에 워크트리를 만들고,
끝난 작업을 `main`이나 지정한 브랜치에 한 번에 하나씩 합치는
CLI이자 MCP 서버다.
흐름은 `mergesiding start --slug foo`로 폴더를 받고
그 안에서 작업과 커밋을 한 뒤,
`mergesiding ready --slug foo`로 끝을 알리고
`mergesiding integrate`(여러 개는 `--all`)로 병합하는 것이다.[^mergesiding]
저장소 루트의 `.mergesiding.json`에 `integrationBranch`와 `verify` 명령을 두면
병합 전에 검증 명령이 돌고, 실패하면 병합이 멈춘다.[^mergesiding]
MCP 역할은 둘로 나뉜다.
writer는 start, ready, status, abort, cleanup을 쓰고 병합은 못 하며,
scheduler는 integrate를 쓴다.[^mergesiding]
`integrate`는 모든 코딩 에이전트가 아니라
사람이나 작은 스케줄러가 쓰도록 만들어졌다고 밝힌다.[^mergesiding]
이 구조는 서브에이전트 여럿(writer)과 병합을 맡는 하나의 주체(scheduler)를
나누는 orchestrator-workers의 모양과 가장 가깝다.

Cursor에서는 MCP만으로 `/mergesiding` 명령이 생기지 않는다.
README는 동반 스킬을 Cursor의 사용자 스킬 폴더에 설치하거나
규칙 조각(cursor-rule-snippet)을 User Rules에 붙여야 한다고
안내한다.[^mergesiding]

#### git-worktree-toolbox

워크트리를 관리하는 MCP 서버이자 CLI(`gwtree`)다.
10개 도구 가운데 이 용도에 쓰이는 것은
`new`(워크트리와 브랜치 생성),
`changes`(변경 검토와 선택적 커밋, 푸시),
`grab`(특정 워크트리의 변경을 가져옴),
`pr`(PR 링크 생성),
`archive`와 `clean`(정리)이다.[^toolbox]
`gwtree prompt setup --cursor`를 하면
워크트리를 만들 때 Cursor Agent가 작업 맥락과 함께 자동으로 뜨고,
세션이 워크트리에 묶여 나중에 재개할 수 있다.[^toolbox]
병합은 `grab`으로 가져오는 단계이고 검증이나 순서 관리는 없다.
이 도구를 쓴 Medium 글은
[Cursor 서브에이전트와 Git 워크트리 병렬
실행](../cursor/subagents-git-worktrees.md)에
정리했다.

#### agentfleet

Shattered의 튜토리얼에서 만드는 Python 스크립트이며 배포되는 패키지가
아니다.[^shattered]
작업마다 워크트리를 만들고(`up`),
시작 전에 에이전트가 맡은 경로가 겹치는지 경고하고(`plan`),
진행을 보고한다.[^shattered]
브랜치 쌍마다 `git merge-tree --write-tree`로 메모리에서 병합을 시험해
충돌을 찾고,
깨끗한 브랜치를 통합 브랜치에 모은다(`merge`).[^shattered]
통합 브랜치는 임시 워크트리에서 만들어 메인 체크아웃이 움직이지 않으며,
병합이 실패하면 중단하고 그 작업을 건너뛴 것으로 표시한다.[^shattered]
Git 2.38 이상이 필요하다.[^shattered]
글은 이 스크립트가 Cursor를 대체하는 것이 아니라 옆에서 돈다고 설명하고,
Agents Window, 에디터 채팅, 서브에이전트 어디서 띄워도 같다고 한다.[^shattered]
충돌을 병합 전에 쌍으로 검사하는 점이 앞의 두 도구에 없는 부분이다.

#### mestrecs/skills

`parallel-worktree-pr-merge-end-to-end` 스킬은 채팅마다 워크트리를 준다.
공유 테스트 큐, PR 생성, 다른 모델의 교차 검토,
한 번에 하나씩 병합하는 관문, 배포 확인과 정리까지 맡는다.[^mestre]
같은 저장소에서 여러 채팅이 동시에 일할 때 충돌을 막는 용도이며
한 작업의 분해는 하지 않는다.[^mestre]
README는 Claude Code, Codex, Gemini CLI용이라고 밝히고
Cursor는 지원 대상으로 적지 않는다.[^mestre]
채팅마다 PR이 생기므로,
이 문서가 다루는 한 작업의 조각을 하나로 합치는 용도와는 다르다.

### 도구를 고르는 기준

병합 순서와 검증을 도구에 맡기고 싶으면 mergesiding이 맞다.
병합 전 검증 명령(`verify`)과 직렬 통합이 있기 때문이다.
충돌을 병합 전에 알고 싶으면 agentfleet의 쌍별 충돌 검사 방식을 가져오는 편이
낫다.
워크트리 생성과 Cursor Agent 연결만 필요하면 git-worktree-toolbox로 충분하다.
어느 도구를 쓰든 조각이 건드리는 파일이 겹치지 않아야 한다.

### 쓸 때의 주의

#### 조각의 경계와 의존 관계

작업 조각은 건드리는 파일이 겹치지 않게 나눠야 한다.
같은 파일이면 워크트리를 써도 병합에서 충돌한다.
Cursor 문서를 옮긴 사이트는 각 에이전트가 소유한 경로를 프롬프트에 적고
공유 파일은 건드리지 말라고 쓰라고 권한다.[^arantic]
서브에이전트가 앞 단계의 결과를 받아야 하는 의존 관계면 병렬화가 맞지
않는다.[^arantic]

#### 비용과 외부 도구

서브에이전트마다 자기 맥락과 토큰을 쓰므로
다섯 개를 돌리면 대략 다섯 배의 토큰이 든다.[^subagents-doc]
앞의 외부 도구는 모두 작거나 개인이 유지하는 프로젝트이므로,
쓰기 전에 병합 동작을 별도 저장소에서 시험해야 한다.

#### 워크트리 자동 정리

자동 정리가 워크트리를 지운다.
기기 전체에서 25개를 넘으면 오래된 것부터 지우며,
이 정리는 `git status`를 읽지 않아
커밋하지 않은 변경이 있는 워크트리도 지운다.[^worktrees-doc]
그러므로 조각이 끝나면 바로 커밋하거나 푸시해야 한다.

#### Agents Window의 결과 가져오기

Agents Window에서는 한동안 `/apply-worktree`가 없어서,
직원이 워크트리의 브랜치를 터미널에서 cherry-pick하거나 병합하라고
안내했다.[^apply-missing]
지금 문서에는 Agents Window에서 결과를 검토한 뒤
커밋이나 PR을 만들거나 메인 작업 공간으로 가져오는 길이 적혀
있다.[^worktrees-doc]

### Cursor에 없는 것

Cursor의 어느 문서도 쪼갠 조각의 병합 순서와 충돌 해결을
도구가 자동으로 맡는다고 약속하지 않는다.
병합 뒤에 결과가 전체로 맞는지 확인하는 단계도 약속하지 않는다.
쪼개는 일 자체의 품질도 보장하지 않으며,
`/multitask`가 쓸 만한 조각을 주는지는 포럼의 사용자 보고마다
다르다.[^multitask-forum]

현재 가장 안전한 방식은 다음 순서다.

1. 사람이 조각의 경계(소유 파일)를 프롬프트로 정한다.
2. 서브에이전트마다 워크트리를 받게 한다.
3. 부모 에이전트가 하나씩 병합하며 매번 테스트를 돌리게 한다.

### 이름에 대한 메모

2026년 11월의 공식 문서는 Cursor가 Grok Build로 이름이 바뀐 것으로 보이는 표기를
쓰고,
같은 기능을 Agents Window와 Terminal UI의 두 화면으로 나눠
설명한다.[^worktrees-doc]
앞의 내용에서 `/worktree`와 `/apply-worktree`는 IDE의 에이전트에서 쓰이고,
Agents Window에서는 UI의 워크트리 기능이 쓰인다.

## Claude Code

Claude Code는 같은 목적에 네 가지 방식을 내놓고,
합치기가 방식마다 다르다.
`/batch`는 단위마다 PR로,
서브에이전트는 합치기 없이,
에이전트 팀(agent teams)은 공유 작업 목록으로,
동적 워크플로(dynamic workflows)는 스크립트 변수로 결과가 모인다.

### `/batch`

`/batch`는 코드베이스 전반의 큰 변경을 5개에서 30개의 독립된 단위로 나누는
스킬이다.[^cc-commands]
코드베이스를 조사하고 단위로 분해한 뒤 계획을 보여 주고,
승인하면 단위마다 격리된 워크트리에서
백그라운드 서브에이전트를 하나씩 띄운다.[^cc-commands]
각 서브에이전트는 자기 단위를 구현하고 테스트를 돌린 뒤
PR을 열거나 무슨 일이 있었는지 보고한다.[^cc-commands]
Git 저장소나 워크트리를 만드는 `WorktreeCreate` 훅이 필요하다.[^cc-commands]
문서는 이것을 서브에이전트와 워크트리를 묶어 쓰는 것일 뿐
별도의 조율 방식은 아니라고 설명한다.[^cc-agents]

여기서 합치기는 단위마다 PR이다.
한 브랜치로 모이는 병합 단계가 아니므로,
PR을 병합하는 일은 사람이나 다른 도구의 몫이다.

### 서브에이전트의 워크트리 격리

사용자 정의 서브에이전트의 프런트매터에 `isolation: worktree`를 쓰면
서브에이전트가 임시 Git 워크트리에서
저장소의 격리된 사본을 가지고 일한다.[^cc-worktrees]
기본으로는 부모 세션의 HEAD가 아니라 기본 브랜치에서 분기하고,
설정의 `worktree.baseRef`를 `"head"`로 하면 현재 작업에서
분기한다.[^cc-worktrees]
서브에이전트가 끝났을 때 변경 파일이나 새 커밋이 있으면 워크트리가 남고,
깨끗하면 바로 지울 수 있다.[^cc-worktrees]
문서는 병합 단계를 제공하지 않으며,
같은 문서의 정리 설명은 남은 워크트리를 일정 기간 뒤 정리하는
쪽이다.[^cc-worktrees]

### 에이전트 팀(agent teams)

에이전트 팀은 리드가 작업을 나눠 배정하고
여러 세션이 공유 작업 목록과 메시지로 조율하는 실험 기능이며,
기본은 꺼져 있다.[^cc-agents]
팀원을 워크트리에 격리하지 않으므로
같은 파일을 두 팀원이 고치면 덮어쓴다고 문서가 경고한다.[^cc-teams]
그래서 팀원마다 다른 파일 집합을 맡도록 작업을 나누라고 한다.[^cc-teams]

### 동적 워크플로(dynamic workflows)

동적 워크플로는 Claude가 쓴 JavaScript 스크립트가
서브에이전트를 한 번에 수십에서 수백 개 돌리는 방식이다.[^cc-workflows]
중간 결과가 Claude의 맥락이 아니라 스크립트 변수에 있고,
독립된 에이전트가 서로의 발견을 검토하거나
여러 관점으로 계획을 쓰게 할 수 있다.[^cc-workflows]
코드베이스 전체 점검이나 500개 파일 이전 같은 일이 예로 나온다.[^cc-workflows]
오케스트레이터를 스크립트가 맡는 방식과 가장 닮았다.
다만 이 문서(workflows)에는 워크트리 격리나 Git 병합 이야기가
없다.[^cc-workflows]

## GitHub Copilot CLI의 `/fleet`

`/fleet`은 작업을 의존 관계가 있는 개별 작업 항목으로 분해한다.[^fleet]
병렬로 할 수 있는 것과 기다려야 하는 것을 가르고,
독립된 항목을 백그라운드 서브에이전트로 한꺼번에 보낸다.[^fleet]
완료를 확인해 다음 묶음을 보내고,
마지막에 출력을 검증해 최종 산출물을 종합한다.[^fleet]
서브에이전트는 각자 맥락 창을 갖지만 같은 파일 시스템을 공유하며,
서로 직접 대화하지 못하고 오케스트레이터만 조율한다.[^fleet]
분해와 종합은 있지만 워크트리 격리가 없어서,
같은 파일을 겹쳐 고치는 조각이면 충돌을 도구가 막아 주지 않는다.

## Gemini CLI

Google은 Gemini CLI가 같은 서브에이전트를 여러 개 동시에 띄울 수 있다고
소개한다.[^gemini]
그러면서 코드 편집이 많은 작업에는 주의하라고 적는다.[^gemini]
여러 에이전트가 동시에 코드를 고치면 충돌과 서로의 덮어쓰기가 생길 수 있고,
병렬 요청 때문에 사용량 한도에 더 빨리 닿는다는 것이다.[^gemini]
이 소개에는 워크트리 격리나 병합 기능이 나오지 않는다.

## Codex

Codex 앱의 워크트리 문서는 워크트리를
서로 간섭하지 않는 독립된 채팅을 같은 프로젝트에서 여러 개 돌리는 도구로
설명한다.[^codex-worktrees]
Local과 Worktree 사이에 채팅을 옮기는 Handoff가 있고,
Codex가 Git 작업을 맡는다.[^codex-worktrees]
브랜치는 한 곳에서만 체크아웃할 수 있어서
워크트리가 쓰는 브랜치를 Local에서 동시에 쓸 수 없다는 점도
설명한다.[^codex-worktrees]
한 작업을 분해해 조각을 워크트리에 나눠 맡기고 합치는 기능은 이 문서에 없다.

## 독립 오케스트레이터 도구

Cursor나 코딩 에이전트와 별개로
에이전트 여럿을 워크트리에서 돌리는 도구가 있다.
한 비교 글은 이런 도구가 모두 병렬 실행을 Git 워크트리로 풀고,
조율의 깊이가 가장 크게 갈린다고 정리한다.[^augment-roundup]
이 글은 Augment가 자사 제품(Cosmos)을 포함하는 사이트에 쓴 것이라
평가에는 그 입장이 섞여 있다.[^augment-roundup]

### 분해에서 병합까지 있는 도구

Bernstein은 한 번의 실행을 네 단계로 소개한다.
매니저가 작업, 역할, 완료 신호로 분해하고,
에이전트를 격리된 워크트리에 띄우고,
janitor가 테스트와 타입과 린트를 확인하고,
검증된 diff만 병합한다.[^bernstein]
스케줄러는 모델을 부르지 않는 결정적인 Python 코드이고,
사이트는 이것이 계획을 같은 작업 그래프로 다시 재생하게 한다고
설명한다.[^bernstein]
Augment 비교 글은 소규모 리팩터링에서
한 에이전트가 만든 타입 오류를 janitor가 병합 대기열 앞에서 잡았다고
적는다.[^augment-roundup]
한계로는 어댑터마다 동작이 달라 검증된 세 개(Claude Code, Codex,
Gemini CLI)를 권하는 점과
한 사람이 유지하는 점을 든다.[^augment-roundup]
이 도구가 요청한 흐름을 가장 직접 구현하지만 사이트도 beta라고
밝힌다.[^bernstein]

Augment Intent는 코디네이터가 스펙을 쓰고 작업으로 분해하며,
구현자가 병렬 워크트리에서 실행하고,
검증자가 결과를 스펙과 대조한다고 소개된다.[^intent]
사람이 diff를 검토하고 PR을 만들어 병합하며,
스펙, 작업, diff의 세 지점에서 사람이 확인한다.[^intent]
Apple Silicon의 macOS에서만 공개 베타로 동작하고
Augment 계정이 필요하다.[^intent]

### 조각이 아니라 독립 작업을 돌리는 도구

다음 도구는 분해된 한 작업이 아니라
서로 독립된 작업을 워크트리별로 돌리는 쪽이다.

| 도구                | 하는 일                                                                                             |
| ------------------- | --------------------------------------------------------------------------------------------------- |
| Agent Orchestrator  | 세션마다 워크트리와 PR을 갖고 CI 실패와 리뷰 댓글에 에이전트가 스스로 대응한다[^augment-roundup]    |
| Emdash              | 여러 CLI 에이전트를 데스크톱 앱으로 워크트리에서 돌리고 작업마다 포트를 따로 준다[^augment-roundup] |
| Claude Squad        | 터미널에서 세션을 관리하고 사람이 변경을 검토해 적용한다[^augment-roundup]                          |
| Crystal             | 2026년 2월에 지원이 끝나고 Nimbalyst로 이어졌다[^augment-roundup]                                   |
| Vibe Kanban         | 칸반 보드로 워크트리 작업을 관리하고 MCP로 카드를 만들어 작업을 분해할 수 있다[^augment-roundup]    |
| Microsoft Conductor | YAML로 병렬 그룹을 정의하는 워크플로 도구다[^augment-roundup]                                       |

이 도구들은 에이전트끼리 조율하지 않거나
작업 의존 그래프가 없다고 비교 글이 짚는다.[^augment-roundup]

## 정리

### 어디까지 되는가

쪼개기, 병렬 실행, 합치기, 검증을 한 도구가 모두 하는 것은
Bernstein과 Intent 정도이고, 둘 다 초기 단계다.
주류 코딩 에이전트의 기능은 한 단계 앞에서 멈춘다.
Claude Code `/batch`는 조각마다 PR을 주고,
Copilot `/fleet`은 병합 없이 결과 종합까지 하며,
Cursor는 부모 에이전트가 브랜치를 병합하는 흐름을 준다.

### 모든 자료가 공통으로 말하는 조건

조각이 건드리는 파일이 겹치지 않아야 한다.
병합 뒤 전체가 맞는지는 별도 검증이 필요하다.
Cursor 문서를 옮긴 사이트, Claude Code 에이전트 팀 문서, Gemini CLI 소개는
같은 파일을 겹쳐 고치면 덮어쓰거나 충돌한다는 점을 각자
경고한다.[^arantic][^cc-teams][^gemini]
워크트리 격리가 있어도 같은 파일이면 병합에서 충돌하므로,
격리는 충돌을 늦출 뿐 없애지 않는다.

### 속도의 원천

워크트리는 충돌을 줄이는 수단이고 속도의 원천이 아니다.
속도는 독립된 조각을 동시에 돌리는 데서 나온다.
합치는 시점의 충돌과 검증은 사람이나 검증 단계가 맡는다.

### 상황별 선택과 실패 조건

| 상황                                         | 선택                                                 | 실패하는 조건                                                         |
| -------------------------------------------- | ---------------------------------------------------- | --------------------------------------------------------------------- |
| 조각마다 PR로 받아도 된다                    | Claude Code `/batch`                                 | PR을 병합하고 병합 뒤 전체를 확인하는 일은 사람 몫이다                |
| 조각이 서로 의존한다                         | Copilot `/fleet`이나 Cursor 계획의 Build in Parallel | 워크트리 격리가 없으면 같은 파일을 고친 조각이 충돌한다               |
| 병합 순서와 검증을 도구에 맡기고 싶다        | mergesiding의 `verify`와 직렬 통합, 또는 Bernstein   | 도구가 작거나 한 사람이 유지하므로 별도 저장소에서 먼저 시험해야 한다 |
| 충돌을 병합 전에 알고 싶다                   | agentfleet의 쌍별 충돌 검사 방식                     | 조각의 경계를 파일 단위로 나누지 않으면 검사가 계속 실패한다          |
| 워크트리 생성과 Cursor Agent 연결만 필요하다 | git-worktree-toolbox                                 | 검증과 순서 관리가 없어 병합은 사람이 맡아야 한다                     |

이 결론을 바꿀 관찰은 두 가지다.
Cursor나 Claude Code가 병합 순서와 병합 뒤 검증을 공식 기능으로 내놓으면,
주류 도구가 한 단계 앞에서 멈춘다는 판단이 달라진다.
조각 수를 늘려도 완료 시간이 줄지 않는 사례가 반복해서 나오면,
속도가 가장 긴 의존 사슬과 병합과 검증에 묶인다는 해석이 맞는 것이 된다.

---

[^cc-commands]: Anthropic, [Commands - Claude Code Docs](https://code.claude.com/docs/en/commands)

[^cc-agents]: Anthropic, [Run agents in parallel - Claude Code Docs](https://code.claude.com/docs/en/agents)

[^cc-worktrees]: Anthropic, [Run parallel sessions with worktrees - Claude Code Docs](https://code.claude.com/docs/en/worktrees)

[^cc-teams]: Anthropic, [Orchestrate teams of Claude Code sessions - Claude Code Docs](https://code.claude.com/docs/en/agent-teams)

[^cc-workflows]: Anthropic, [Orchestrate subagents at scale with dynamic workflows - Claude Code Docs](https://code.claude.com/docs/en/workflows)

[^fleet]: Matt Nigh, Brian LaFlamme, [Run multiple agents at once with /fleet in Copilot CLI](https://github.blog/ai-and-ml/github-copilot/run-multiple-agents-at-once-with-fleet-in-copilot-cli/), GitHub Blog, 2026-04-01

[^gemini]: Google Developers Blog, [Subagents have arrived in Gemini CLI](https://developers.googleblog.com/subagents-have-arrived-in-gemini-cli/)

[^codex-worktrees]: OpenAI, [Worktrees - Codex app](https://developers.openai.com/codex/app/worktrees)

[^augment-roundup]: Augment Code, [9 Open-Source Agent Orchestrators for AI Coding (2026)](https://www.augmentcode.com/tools/open-source-agent-orchestrators)

[^bernstein]: Bernstein, [Bernstein - an open-source governance layer for AI agents](https://bernstein.run/)

[^intent]: Augment Code, [Intent Walkthrough: From Prompt to Merged PR](https://www.augmentcode.com/guides/intent-walkthrough-prompt-to-merge)

[^changelog]: Cursor, [Multitask, Worktrees, and Multi-root Workspaces](https://cursor.com/changelog/04-24-26), 2026-04-24

[^arantic]: Arantic Documentation(Cursor 문서를 옮긴 사이트), [Parallel Agents & Worktrees](https://docs.arantic.com/cursor/parallel-agents)

[^multitask-forum]: Cursor Community Forum, [/multitask in Agents Window](https://forum.cursor.com/t/multitask-in-agents-window/158955), 2026-04-27

[^agentpatterns]: AgentPatterns.ai, [Cursor /multitask: Async Subagent Dispatch in the Editor](https://agentpatterns.ai/tools/cursor/multitask-subagents/), 2026-05-27

[^subagents-doc]: Cursor Docs, [Agents Window subagents](https://cursor.com/docs/subagents)

[^branch-thread]: Cursor Community Forum, [Sessions silently switch git branch when another session opens a different branch](https://forum.cursor.com/t/sessions-silently-switch-git-branch-when-another-session-opens-a-different-branch/165286)

[^worktrees-doc]: Cursor Docs, [Agents Window worktrees](https://cursor.com/docs/configuration/worktrees), 2026-11-23

[^cxmplex]: Cursor Community Forum, [/multitask in Agents Window](https://forum.cursor.com/t/multitask-in-agents-window/158955), 2026-05-17, cxmplex의 댓글

[^best-of-n]: Cursor Community Forum, [Cursor 3: Worktrees & Best-of-N](https://forum.cursor.com/t/cursor-3-worktrees-best-of-n/156507), 2026-04-02

[^apply-missing]: Cursor Community Forum, [No “/apply-worktree” in new Agent Window](https://forum.cursor.com/t/no-apply-worktree-in-new-agent-window/158490), 2026-04-21

[^projects]: Cursor Docs, [Projects](https://cursor.com/docs/agent/projects)

[^research]: Wilson Lin, [Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents), Cursor

[^mergesiding]: sunChenXuan, [mergesiding](https://github.com/sunChenXuan/mergesiding), GitHub

[^mergesiding-api]: GitHub, [sunChenXuan/mergesiding](https://api.github.com/repos/sunChenXuan/mergesiding)

[^toolbox]: ben-rogerson, [Git Worktree Toolbox](https://github.com/ben-rogerson/git-worktree-toolbox), GitHub

[^toolbox-api]: GitHub, [ben-rogerson/git-worktree-toolbox](https://api.github.com/repos/ben-rogerson/git-worktree-toolbox)

[^registry]: npm 레지스트리, [git-worktree-toolbox](https://registry.npmjs.org/git-worktree-toolbox)

[^shattered]: Elena Marchetti, [Cursor Parallel Agents: 12 Steps, 70 Min](https://shattered.io/cursor-parallel-agents-git-worktrees-12-steps-2026/), Shattered, 2026-11-21

[^mestre]: mestrecs, [skills](https://github.com/mestrecs/skills), GitHub

[^forkjoin]: Wikipedia, [Fork–join model](https://en.wikipedia.org/wiki/Fork%E2%80%93join_model)

[^aws-scatter]: AWS Prescriptive Guidance, [Parallelization and scatter-gather patterns](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/parallelization-and-scatter-gather-patterns.html)

[^anthropic-agents]: Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

[^anthropic-patterns]: Anthropic, [Multi-agent coordination patterns: Five approaches and when to use them](https://claude.com/blog/multi-agent-coordination-patterns), 2026-04-10

[^oxotall]: Oxotall, [Multi-Agent Coordination Patterns](https://oxotall.medium.com/875469cfc6d2), Medium, 2026-06-08

[^akka]: Akka, [Multi-agent coordination](https://doc.akka.io/concepts/ai-orchestration-patterns.html)

[^atlan]: Emily Winks, [3 Multi-Agent Coordination Patterns for Enterprise AI in 2026](https://atlan.com/know/multi-agent-coordination-patterns/), Atlan, 2026-05-12

[^splunk]: Pratik Bhavsar, [Multi-Agent Coordination: 10 Strategies to Prevent System Failures](https://www.splunk.com/en_us/blog/artificial-intelligence/multi-agent-coordination-strategies.html), Splunk, 2026-08-12

[^azd]: Microsoft, [Multi-Agent Coordination Patterns](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-06-pre-deployment/coordination-patterns.md), AZD for Beginners

[^anthropic-multiagent]: Anthropic, [Patterns and problems in multiagent systems](https://www.anthropic.com/research/multiagent-systems)

[^arxiv]: Thanh Luong Tuan, [Dynamic Coordination Strategy Selection for Enterprise Multi-Agent Systems](https://arxiv.org/abs/2606.00804), arXiv, 2026-06-04

[^databricks]: Databricks, [State of AI Agents](https://www.databricks.com/resources/ebook/state-of-ai-agents)
