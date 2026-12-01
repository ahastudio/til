# Cursor 서브에이전트와 Git 워크트리 병렬 실행

원문: [How to Run Cursor Subagents in Parallel with Git Worktrees](https://medium.com/@shahsoumil519/b8d7d5d298fc)

## 요약

Soumil Shah가 2026년 3월 14일에 Medium에 쓴 4분 분량의 실습 글이다.
티켓 하나에서 테스트 추가와 문서 갱신을 동시에 해야 할 때, 한 브랜치에서
에이전트 하나가 전부 고치면 자기 변경과 충돌한다.
글은 Git 워크트리를 둘 만들고 Cursor의 서브에이전트(subagent) 둘을
각각 붙여 병렬로 일하게 하는 방법을 보여 준다.
각 에이전트는 자기 브랜치에서 커밋하고, 관심사마다 PR 하나가 생기며, main으로의
병합이 단순해진다고 한다.
도구는 git-worktree-toolbox와 Cursor이다.

## 워크트리와 도구

워크트리는 같은 저장소를 다른 폴더에 다른 브랜치로 하나 더 체크아웃한 것이다.
`.git`은 하나라서 이력을 공유하고, 폴더마다 다른 브랜치를 열어 두므로 stash 없이
A 브랜치와 B 브랜치를 동시에 다룰 수 있다.
예로 main을 `~/project`에, `DATA-1234-tests`와 `DATA-1234-docs`를
`~/project/.worktrees/` 아래에 둔다.

git-worktree-toolbox는 워크트리와 AI 작업 흐름을 쉽게 하는 CLI이자 MCP 서버다.
워크트리를 한 명령으로 만들고, Cursor Agent와 연동해 워크트리를 만들면서 작업
맥락과 함께 에이전트를 시작하고, CLI에서 커밋과 푸시와 PR 생성을 하며,
워크트리별 에이전트 세션을 나중에 재개한다.
Cursor는 MCP나 `gwtree` CLI로 이 도구를 쓸 수 있고, 글은 CLI와 Cursor
서브에이전트(`unit-test-writer`, `documentation-writer`)를 쓴다.[^registry]

## 준비 (한 번만)

설치는 `npm install -g git-worktree-toolbox`이다.
Cursor와의 연결은 `gwtree prompt setup --cursor`로 하는데, 워크트리를 만들거나
재개할 때 맞는 워크트리와 작업 맥락으로 Cursor가 자동으로 뜨게 하는 선택
사항이다.
Cursor의 MCP 설정에 서버를 추가할 수도 있다.

```json
{
  "mcpServers": {
    "git-worktree-toolbox": {
      "command": "npx",
      "args": ["-y", "git-worktree-toolbox@latest"]
    }
  }
}
```

추가하면 Cursor에게 워크트리 목록이나 새 워크트리 생성을 요청할 수 있다.

## 흐름

전체 흐름은 main 하나에서 워크트리 둘이 갈라지고, 에이전트 둘이 병렬로 일해
커밋과 PR을 거쳐 main으로 합쳐진다.

1. main을 깨끗한 상태로 두거나 관심 있는 코드가 있는 상태에서 시작한다.
2. 워크트리 둘을 만든다(예: `DATA-1234-tests`, `DATA-1234-docs`). 각각 자기
폴더와 브랜치를 갖는다.
3. 테스트 워크트리에서 서브에이전트 A를 돌린다. 예: `Lab1/handlers/*`에 대한
종합 단위 테스트를 만들게 한다. 에이전트는 그 워크트리의 파일만 보고 고친다.
4. 문서 워크트리에서 서브에이전트 B를 돌린다. 예: `Lab1/README.md`에 프로젝트
개요, 아키텍처, 설치, 배포를 갱신하게 한다.
5. 각 워크트리에서 커밋한다. `gwtree changes <worktree> -c`로 커밋과 푸시를 한
번에 할 수도 있다.
6. PR을 연다. 각 워크트리에서 `gwtree pr`을 쓰거나 GitHub와 GitLab에서 브랜치로
만든다.
7. UI나 로컬에서 main에 병합하고 워크트리를 지우거나 보관한다.

## 하나의 프롬프트로 위임하기

워크트리 생성과 서브에이전트 위임을 한 프롬프트로 적을 수 있다.
글의 예(티켓 DATA-1234)는 아래와 같다.

```text
Ticket DATA-1234:

Use git-worktree-toolbox.

Create two worktree from main:
- `<ticket>-tests`
- `<ticket>-docs`

Run in parallel:

- Subagent A (unit-test-writer) in `<ticket>-tests`: create comprehensive unit
tests for all `Lab1/handlers/*`.
- Subagent B (documentation-writer) in `<ticket>-docs`: update `Lab1/README.md`
with project overview, architecture, setup, and deployment steps.

Return worktree paths, changed files, summaries, and suggested commit messages.
```

티켓이 DATA-1234이면 브랜치와 워크트리는 `DATA-1234-tests`와 `DATA-1234-docs`가
된다.
Cursor가 워크트리를 만들고 단위 테스트 에이전트와 문서 에이전트를 각각의
워크트리에서 돌린다.
각 에이전트가 자기 워크트리의 파일만 고치므로 서로의 편집과 충돌하지 않는다.

## 이점으로 든 것

- 병렬성: 둘 이상의 에이전트가 별도 워크트리에서 동시에 일한다.
- 격리: 같은 브랜치에서 편집이 겹치지 않는다. 워크트리 하나가 관심사 하나다.
- 추적성: 브랜치 이름과 PR이 작업과 대응한다.
- 재사용성: 어느 티켓에서나 워크트리를 만들고 에이전트를 나눠 맡기고 커밋과 PR과
병합으로 이어 가는 같은 패턴을 쓴다.

## 비평

### 격리가 충돌을 없애는 것은 작업이 겹치지 않을 때뿐이다

글의 예는 테스트와 문서처럼 서로 다른 파일을 고치는 두 작업이다.
이 조건에서는 파일 충돌이 없는 것이 당연하고, 같은 모듈을 두 에이전트가 고쳐야
하는 일이나 한쪽의 결과가 다른 쪽의 입력인 일은 글에 나오지 않는다.
테스트는 구현이 바뀌면 함께 바뀌어야 하므로, 이 구도에서는 병합 시점이 아니라
테스트가 대상 코드와 어긋나는 순간에 문제가 생긴다.

### 병렬 에이전트를 검토하는 비용은 다루지 않는다

PR이 관심사별로 둘로 나뉘면 검토할 것도 둘이 된다.
에이전트 병렬화가 늘릴수록 사람의 검토량이 병목이 된다는 점은 이 글의 범위
밖이다.
산출물의 품질(테스트가 실제로 통과하는지, 문서가 코드와 맞는지)을 확인하는
단계도 글의 흐름에 없다.

### 도구의 출처와 성숙도가 글에 나오지 않는다

글은 git-worktree-toolbox를 소개하면서 만든 사람이나 버전, 유지 상태를 밝히지
않는다.
npm 레지스트리에서 이 패키지는 ben-rogerson의 MIT 라이선스 저장소로 표시되고
최신 버전은 0.5.1이며 마지막 게시는 2025년 10월 29일이다.[^registry]
글은 Cursor 자체의 워크트리 기능과 이 도구를 비교하지 않는다.
Cursor 전반의 변화는 [Cursor 3](./cursor-3.md) 문서에 있다.

### 서브에이전트 정의가 설명되지 않는다

`unit-test-writer`와 `documentation-writer`가 어떻게 정의되었는지, 어떤 지시문과
권한을 갖는지는 글에 나오지 않는다.
따라서 위 프롬프트를 그대로 따라 해도 같은 결과가 나온다는 보장이 없다.

## 기억할 원칙

에이전트 둘을 병렬로 돌릴 때 먼저 정할 것은 작업이 서로의 파일을 건드리지
않는지다.
파일이 겹치지 않는 작업은 워크트리 하나에 하나씩 맡기고, 관심사마다 브랜치와
PR을 따로 만든다.
겹치는 작업은 병렬로 나누지 말고 순서를 정한다.
병렬화의 이득은 에이전트 수가 아니라 검토하고 병합하는 사람이 소화할 수 있는 PR
수에서 먼저 한계가 온다.

---

[^registry]: npm 레지스트리, [git-worktree-toolbox](https://registry.npmjs.org/git-worktree-toolbox)
