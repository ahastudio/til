# Cursor 3.2 멀티태스크와 워크트리

원문: [Multitask, Worktrees, and Multi-root Workspaces](https://cursor.com/changelog/04-24-26)

## 요약

2026년 4월 24일에 나온 Cursor 3.2의 변경 내역이다.[^ko]
릴리스는 세 가지를 소개한다. 비동기 서브에이전트로 멀티태스크를 하는 것, Agents
Window에서 개선된 워크트리, 그리고 여러 저장소에 걸친 변경을 위한 멀티루트
워크스페이스다.

첫째는 Agents Window의 `/multitask`다.
요청을 큐에 쌓는 대신 비동기 서브에이전트가 병렬로 처리하게 하고, 큰 작업은 더
작은 조각으로 나눠 서브에이전트 무리가 동시에 맡게 한다.
큐에 이미 메시지가 있다면 현재 실행이 끝나기를 기다리지 않고 멀티태스크로
처리하라고 시킬 수 있다.

둘째는 Agents Window의 워크트리다.
서로 다른 브랜치에서 격리된 작업을 백그라운드로 돌리고, 테스트할 준비가 되면
어느 브랜치든 한 번의 클릭으로 로컬 포그라운드로 옮긴다.

셋째는 멀티루트 워크스페이스다.
한 에이전트 세션이 여러 폴더로 이루어진 재사용 가능한 작업 공간을 대상으로 삼을
수 있다.
이로써 에이전트가 저장소 사이를 옮겨 갈 때마다 대상을 다시 지정하지 않고도
프런트엔드, 백엔드, 공유 라이브러리에 걸친 변경을 할 수 있다고 한다.

페이지 상단에는 Cursor가 이제 Grok Build라는 안내 배너가 붙어 있다.

다음 날인 4월 25일에 공식 계정(@build)이 같은 내용을 트윗 스레드로 올렸다.
첫 트윗은 Cursor 3의 새 화면에서 `/multitask`를 소개하며, 비동기 서브에이전트가
요청을 큐에 넣는 대신 병렬로 처리하고, 이미 큐에 있는 메시지도 현재 실행이
끝나기를 기다리지 않고 멀티태스크로 처리하라고 시킬 수 있다고 쓴다.[^tweet]
이어지는 트윗은 워크트리(백그라운드 격리 작업, 한 번의 클릭으로 로컬
포그라운드로 이동)와 멀티루트 워크스페이스(여러 폴더로 이루어진 재사용 가능한
작업 공간)를 같은 문구로 설명하고, 마지막 트윗은 이 기능들을 써 보려면 Cursor
3.2를 내려받으라고 안내한다.
첫 트윗의 조회수는 437.1K로 표시된다.
트윗은 changelog와 달리
새 기능이 Cursor 3의 새 인터페이스(Agents Window)에서 쓰는 것이라고 밝힌다.

## 분석

### 멀티태스크는 병렬화와 분해를 한 명령에 묶는다

`/multitask`의 두 동작은 큐 병렬화와 자동 분해다.
앞의 것은 이미 사용자가 던진 독립된 요청을 동시에 돌리고, 뒤의 것은 하나의 큰
요청을 Cursor가 조각내 나눠 준다.
둘 다 비동기 서브에이전트로 처리되고, 서브에이전트는 자기 맥락 창을 가지며 이전
대화를 보지 못한다고 정리한 자료가 있다.[^agentpatterns]
릴리스 문구는 분해가 어떤 기준으로 이루어지는지는 말하지 않는다.

### 워크트리는 격리를, 멀티태스크는 병렬성을 준다

같은 릴리스에 두 기능이 함께 들어온 것은 서로를 보완하기 때문이다.
AgentPatterns.ai는 `/multitask`가 맥락만 격리하고 편집은 포그라운드 체크아웃에
쌓이므로, 파일이 겹치는 병렬 편집에는 `/worktree`와 함께 쓰라고
정리한다.[^agentpatterns]
이 조합의 공식 표현과 병합 방법은 [오케스트레이터-서브에이전트 병렬 처리와 병합
비교](../agentic-coding/orchestrator-subagent.md)의 Cursor 절에 정리했다.

### 멀티루트는 에이전트의 작업 범위를 저장소 밖으로 넓힌다

한 세션이 폴더 묶음을 대상으로 삼으면 프런트엔드와 백엔드를 함께 고치는 일이 한
흐름이 된다.
포럼 직원 답변에 따르면 워크트리는 한동안 단일 루트 작업 공간이 필요했고,
멀티루트 작업 공간의 모든 저장소에 워크트리를 만드는 것은 계획 단계로
남았다.[^multiroot]
릴리스의 세 기능은 서로 완전히 합쳐진 것이 아니다.

## 비평

### 변경 내역이 동작의 경계를 밝히지 않는다

릴리스는 `/multitask`가 충돌을 어떻게 다루는지 적지 않는다.
포럼에서 한 사용자가 서브에이전트가 서로의 코드 변경을 덮어쓰지 않게 하는 장치가
있느냐고 묻자, Cursor 직원은 첫 버전(v0)이라 특별한 장치가 없고 시험에서는
에이전트들이 변경을 잘 조율했다고 답했다.[^multitask-forum]
릴리스 문구만 읽은 사용자는 이 한계를 알 수 없다.

### 분해 품질과 비용 통제가 빠져 있다

작업을 조각내는 품질을 어떻게 판단하는지, 서브에이전트 수나 비용의 상한이
있는지는 릴리스에 없다.
포럼에서는 멀티태스크가 필요한지 과한 것인지 어떻게 아느냐는 질문과,
서브에이전트가 각자 패널로 나뉘지 않아 추적하기 어렵다는 의견이
나왔다.[^multitask-forum]

### 워크트리에서 결과를 가져오는 방법이 처음에는 빠져 있었다

릴리스는 어느 브랜치든 한 번의 클릭으로 로컬 포그라운드로 옮긴다고 하지만, 한
사용자는 Agents Window에서 변경을 메인 디렉터리에 적용할 수 없다는 버그를
보고했다.[^apply-missing]
Cursor 직원은 Agents Window의 워크트리 지원을 다시 만들고 있으며 그동안
워크트리의 브랜치를 터미널에서 cherry-pick하거나 병합하라고 안내했다.
또 이 보고자는 한 번의 클릭으로 브랜치를 옮기는 기능이 활성 Git 브랜치를 바꿔
자신의 도구와 맞지 않는다고 덧붙였다.

## 인사이트

### 세 기능은 서로 다른 격리 수준을 준다

릴리스의 세 기능을 격리의 단위로 보면 `/multitask`는 맥락, 워크트리는 파일
시스템, 멀티루트는 저장소 범위를 다룬다.
어느 것을 쓸지는 작업이 겹치는 정도에 달려 있어, 독립된 읽기 위주 작업은
멀티태스크만으로 충분하고 편집이 겹치면 워크트리가 필요하다.
이는 글에 없는 해석이다.

### 병렬 에이전트의 병목은 합치는 쪽에 있다

릴리스는 쪼개고 실행하는 쪽을 늘렸지만, 포럼 보고는 결과를 가져와 합치는
단계에서 불편이 나왔다.
작업이 쪼개질수록 사람이나 부모 에이전트가 맡는 병합과 검토의 양이 늘어난다.
이는 글에 없는 해석이다.

---

[^agentpatterns]: AgentPatterns.ai, [Cursor /multitask: Async Subagent Dispatch in the Editor](https://agentpatterns.ai/tools/cursor/multitask-subagents/), 2026-05-27

[^multiroot]: Cursor Community Forum, [Multitask, Worktrees, and Multi-root Workspaces](https://forum.cursor.com/t/multitask-worktrees-and-multi-root-workspaces/158954)

[^multitask-forum]: Cursor Community Forum, [/multitask in Agents Window](https://forum.cursor.com/t/multitask-in-agents-window/158955), 2026-04-27

[^apply-missing]: Cursor Community Forum, [No “/apply-worktree” in new Agent Window](https://forum.cursor.com/t/no-apply-worktree-in-new-agent-window/158490), 2026-04-21

[^tweet]: Grok Build(@build), [Introducing /multitask in the new Cursor 3 interface](https://twitter.com/build/status/2047764651363180839), 2026-04-25

[^ko]: Cursor, [멀티태스킹, 워크트리, 멀티 루트 워크스페이스](https://cursor.com/ko/changelog/04-24-26), 2026-04-24, 한국어판
