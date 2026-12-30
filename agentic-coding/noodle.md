# Noodle: 스킬 기반 에이전트 orchestration 도구

<https://poteto.github.io/noodle/>

<https://github.com/poteto/noodle>

## 소개

Noodle은 Lauren Tan이 Go로 만든 MIT 라이선스의 에이전트 orchestration 도구다.
프로젝트 사이트는 “Skills that run themselves”라는 문구로 이 도구를 소개한다.
사용자가 Markdown 파일인 스킬(skill)에 작업 방법을 적으면,
scheduler 에이전트가 언제 어떤 스킬을 실행할지 정한다.

2026-12-30 기준 저장소의 star는 1,492개, fork는 171개다.
저장소는 2026-02-22에 만들어졌고 마지막 push는 2026-03-19이다.
최신 릴리스는 2026-03-03의 v0.1.5이며 macOS,
Linux, Windows용 파일을 제공한다.[^release]

## 동작 방식

### 루프

Noodle의 루프는 다음 순서를 반복한다.[^scheduling]

1. backlog와 에이전트 상태를 `mise.json`에 모은다.[^scheduling]
2. scheduler가 이를 읽고 `orders-next.json`에 지시를 쓴다.[^scheduling]
3. Noodle이 지시를 검증해 `orders.json`으로 반영한다.[^scheduling]
4. 단계마다 별도 git 워크트리에서 에이전트 세션을 실행한다.[^scheduling]
5. 끝난 변경은 merge queue에서 하나씩 병합된다.[^scheduling]

지시 하나는 여러 단계를 가지며, 단계마다 provider,
모델, 실행 환경을 따로 지정한다.[^scheduling]
같은 `group` 번호의 단계는 병렬로 실행되고,
한 group이 모두 끝나야 다음 group이 시작된다.[^scheduling]

### 스킬과 `schedule` 필드

frontmatter에 `schedule` 필드가 있는 스킬은
루프가 자동으로 실행하는 대상이 된다.[^skills]
필드가 없는 스킬은 에이전트가 필요할 때 직접 호출하는 일반 스킬이다.[^skills]
scheduler는 이 값을 기계적으로 파싱하지 않고 문장으로 읽어 판단한다.[^skills]

```yaml
---
name: quality
schedule: >
  After each agent session completes
---
```

최소 구성은 backlog를 읽어 지시를 쓰는 `schedule` 스킬과,
작업을 수행하는 `execute` 스킬 두 개다.[^install]

## 설치와 설정

설치는 에이전트에게 `INSTALL.md`를 따르라고
요청하는 방식을 먼저 안내한다.[^getting-started]
macOS에서는 다음 명령으로 직접 설치할 수 있으며,
Git과 에이전트 CLI가 필요하다.[^getting-started]

```bash
brew install poteto/tap/noodle
noodle --version
noodle start
```

설정은 프로젝트 루트의 `.noodle.toml`에 둔다.[^configuration]

| 항목                          | 기본값               | 뜻                      |
| ----------------------------- | -------------------- | ----------------------- |
| `mode`                        | `supervised`         | 사람이 개입하는 수준    |
| `routing.defaults.provider`   | `claude`             | 에이전트 provider       |
| `skills.paths`                | `[".agents/skills"]` | 스킬을 찾는 경로        |
| `concurrency.max_concurrency` | `4`                  | 동시에 실행하는 세션 수 |
| `server.port`                 | `3000`               | 웹 UI 포트              |

에이전트마다 토큰을 따로 쓰므로, 설정 문서는
처음에는 동시 실행 수를 1이나 2로 시작하라고 권한다.[^configuration]

## 실행 모드

| 모드         | 스케줄 | 실행 시작 | 병합 |
| ------------ | ------ | --------- | ---- |
| `auto`       | 자동   | 자동      | 자동 |
| `supervised` | 자동   | 자동      | 사람 |
| `manual`     | 사람   | 사람      | 사람 |

세 모드는 같은 루프와 스킬을 쓰며, 각 단계를 누가 시작하는지만 다르다.[^modes]

## 실행 환경과 연동

실행 환경은 로컬 프로세스와 Sprites 클라우드 sandbox 두 가지다.[^runtimes]
기본 동시 실행 상한은 로컬이 4개, Sprites가 50개다.[^runtimes]

GitHub Issues나 Linear 같은 외부 시스템은
adapter로 backlog에 연결한다.[^adapters]
`sync`와 `done`은 루프가 호출하지만,
`add`와 `edit`는 아직 계획 단계다.[^adapters]
CI나 배포 스크립트는 `noodle event emit`으로
루프에 이벤트를 보낼 수 있다.[^events]
세션 사이의 기억은 별도 패키지인 brainmaxxing으로 추가하며,
Noodle은 이것 없이도 동작한다.[^brain]

## 비평

### 문장 조건 스케줄의 예측 가능성

조건을 문장으로 적으면 cron으로 표현하기 어려운 상황도 다룰 수 있다.
반면 같은 프로젝트 상태에서 scheduler가 늘 같은 지시를 내린다는 근거는 없다.
어떤 스킬이 왜 실행되지 않았는지 확인할 기준도 문장의 해석에 의존하므로,
`auto` 모드를 쓰기 전에 `supervised` 모드에서 지시 내용을 살펴볼 필요가 있다.

### 직렬 병합이 막는 범위

스케줄링 문서는 병합을 직렬화해 충돌을 피한다고 설명한다.[^scheduling]
하지만 같은 지점에서 갈라진 두 워크트리가 같은 줄을 고치면,
하나씩 병합해도 두 번째 병합에서 충돌이 날 수 있다.
이벤트 목록에도 `merge.conflict`가 있어,
충돌 처리는 여전히 운영자의 몫이다.[^events]

### 설치 과정의 접근 범위

설치 지침은 스킬을 쓰기 전에 `~/.claude/`와
`~/.codex/`의 대화 기록을 읽으라고 한다.[^install]
개인 기록에는 프로젝트와 무관한 내용이나 비밀 값이 섞일 수 있는데,
지침에는 읽기 전에 사용자에게 동의를 구하는 절차가 없다.[^install]
설정 문서의 예시에는 `--dangerously-skip-permissions`와
`--full-auto`도 들어 있다.[^configuration]
예시를 그대로 옮기면 에이전트의 권한 확인이 줄어든다.

### 문서 사이의 불일치

README가 안내하는 문서 주소 `noodle-run.github.io/noodle`은 저장소에
등록된 홈페이지와 다르며, 2026-12-30 기준 404 응답을 돌려준다.
기본 backlog 파일도 adapter 문서는 `brain/todos.md`라고
적었지만,[^adapters] v0.1.5는 기본 경로를 `todos.md`로 바꾸었다.[^release]
처음 설치하는 사용자는 문서보다 변경 기록과
실제 설정 파일을 기준으로 삼는 편이 안전하다.

---

[^release]: GitHub, [Release v0.1.5](https://github.com/poteto/noodle/releases/tag/v0.1.5), 2026-03-03

[^scheduling]: Noodle, [Scheduling](https://poteto.github.io/noodle/concepts/scheduling), 2026-12-30

[^skills]: Noodle, [Skills](https://poteto.github.io/noodle/concepts/skills), 2026-12-30

[^install]: GitHub, [Install Noodle](https://github.com/poteto/noodle/blob/main/INSTALL.md), 2026-12-30

[^getting-started]: Noodle, [Getting Started](https://poteto.github.io/noodle/getting-started), 2026-12-30

[^configuration]: Noodle, [Configuration](https://poteto.github.io/noodle/reference/configuration), 2026-12-30

[^modes]: Noodle, [Modes](https://poteto.github.io/noodle/concepts/modes), 2026-12-30

[^runtimes]: Noodle, [Runtimes](https://poteto.github.io/noodle/concepts/runtimes), 2026-12-30

[^adapters]: Noodle, [Adapters](https://poteto.github.io/noodle/concepts/adapters), 2026-12-30

[^events]: Noodle, [Events](https://poteto.github.io/noodle/concepts/events), 2026-12-30

[^brain]: Noodle, [Self-Learning](https://poteto.github.io/noodle/concepts/brain), 2026-12-30
