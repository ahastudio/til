# 코딩 agent 오케스트레이션 패턴 5가지

원문: [5 agent orchestration patterns backed by research](https://medium.com/google-cloud/5-agent-orchestration-patterns-backed-by-research-54be9f79171d)

GN 토론: <https://news.hada.io/topic?id=39396>

## 요약

YK가 2026년 11월 20일 Google Cloud Community에 쓴 글이다.
여러 agent를 감으로 운영하는 대신, 연구 결과가 있는 다섯 패턴을
골라 언제 단일 agent보다 나은지와 바로 쓸 프롬프트를 제시한다.
Antigravity, Claude Code 등 어떤 코딩 agent에도 적용할 수 있다고 한다.

## 패턴

| 패턴            | 방법                              | 맞는 상황                    |
| --------------- | --------------------------------- | ---------------------------- |
| 구현자와 검증자 | 새 thread의 agent가 결과를 검증   | 중요한 변경                  |
| 작업 구역 분할  | 부분마다 소유자를 두고 병렬 실행  | 깔끔하게 나뉘는 작업         |
| Best of N       | 여러 번 실행해 테스트가 선택      | 자동 검사가 있는 작업        |
| 모델 council    | 여러 모델의 제안을 익명 투표·병합 | 검사가 없는 설계·디자인      |
| 검토자 팀       | 읽기 전용 검토자에게 역할 하나씩  | UX, 보안 등 관점이 다른 검토 |

## 근거로 든 수치

| 연구             | 결과                                                     |
| ---------------- | -------------------------------------------------------- |
| 코딩 과제 652개  | 겹치는 코드를 두 agent가 맡으면 성공이 약 30% 적음       |
| Google과 MIT     | 독립 부분이 있는 금융 과제에서 팀이 최대 80.8% 높음      |
| Google과 MIT     | 단계가 의존하는 계획 과제에서 팀이 39~70% 낮음           |
| 2024년 Best of N | 실제 GitHub issue 해결률이 1회 15.9%, 250회 56%          |
| 2024년 Best of N | 자동 검사 없이 투표나 채점 모델로 고르면 약 100회에 정체 |
| 1995년 사람 검토 | 역할을 나눈 팀이 공통 checklist 팀보다 약 35% 더 발견    |

## 프롬프트

```text
Start one fresh subagent as a read-only verifier.
Have it check whether this diff does what I asked for.
```

```text
Start three subagents in parallel: one for the frontend in web/,
one for the backend in api/, and one for docs in docs/.
Each one edits only files in its own folder.
When all three finish, check that the parts work together.
```

검토자 패턴은 UX, 코드 단순성, edge case, 보안의 네 검토자를 병렬로 띄우고,
고친 뒤 새 검토자로 네 명이 모두 승인할 때까지 반복한다.

## 함정

### 겹치는 파일

sophion99는 결국 작업을 독립적으로 쪼갤 수 있는지가
병렬 agent를 쓸지 가르는 기준이라며, 현실에서는 파일이 겹치는
작업이 많아 경계 나누기가 가장 어려울 것 같다고 적었다.[^sophion99]
같은 이유로 작은 버그 수정에는 병렬 subagent가 도움이 되지 않았다.

### 호출 수의 비용

Best of N의 통과율 상승은 시도 수가 수백, 수천일 때의 결과다.
원문은 비용과 시간을 다루지 않으므로, N을 늘리기 전에 과제당 비용을 재야 한다.

## 비평

### 인용 연구의 거리

인용한 연구는 사람의 검토, 경쟁 프로그래밍, 금융 과제처럼 조건이 다양하다.
그 수치를 저장소의 코딩 작업에 그대로 옮길 근거는 글에 없다.
패턴은 확정된 규칙이 아니라 자기 평가 모음으로 검증할 가설로 읽는 것이 좋다.

## 기억할 원칙

### 검사 가능성이 패턴을 정한다

통과와 실패를 자동으로 가를 수 있으면 여러 번 시도해 고를 수 있다.
그럴 수 없으면 관점이 다른 검토자나 모델을 모아야 하고,
마지막 판단은 사람에게 남는다.

---

[^sophion99]: <https://news.hada.io/topic?id=39396#cid72049>
