# CI와 병합 검증의 위치

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

변경이 많아지면 병합 전에 모든 조합을 확인할 수 없다.
그래서 질문은 검증을 하느냐가 아니라 어느 시점에 두느냐가 된다.

## 세 가지 정책

| 정책           | 방식                                     | 맞는 조건                       | 실패하는 모습                   |
| -------------- | ---------------------------------------- | ------------------------------- | ------------------------------- |
| 병합 전에 검증 | merge queue에서 순서대로 확인            | 병합 간격이 검증 시간보다 길 때 | 줄이 길어져 병합이 멈춤         |
| 묶어서 검증    | 여러 변경을 한 번에 돌리고 실패하면 나눔 | 실패율이 낮을 때                | 한 건의 실패가 묶음 전체를 늦춤 |
| 병합 뒤에 검증 | 먼저 병합하고 깨지면 되돌리거나 고침     | 되돌리기 쉽고 감시가 빠를 때    | 깨진 상태가 다음 변경으로 번짐  |

어느 것을 쓸지는 병합 간격과 검증 시간의 비율로 정할 수 있다.
초당 0.35건이 병합되고 검증에 10분이 걸리면 늘 210건쯤이 동시에 확인을
기다린다([에이전트 시대의 git push](../../git/git-push-in-the-agent-era.md)).
반대로 10명 미만에 CI가 15분보다 짧고 하루 pull request가 20건 미만이면 GitHub의
기본 merge queue로 충분하다는 기준이 있다([Mergify](../../devops/mergify.md)).

## 같은 회사 안에서도 답이 다르다

Anthropic의 monorepo는 merge queue를 포기하고 병합 뒤와 배포 전의
테스트로 옮겼다([Scion](../../version-control/scion.md)).
저장소 전체를 잠그는 순서가 하루 3만 건을 감당할 수 없었기 때문이다.
그런데 같은 회사의 Claude Code 팀은 따로 둔 저장소에서
merge queue로 두 변경의 충돌을
잡는다([Claude Code 팀의 리뷰](../../code-review/claude-code-team-review.md)).
정책은 회사의 철학이 아니라 저장소마다의 병합 속도를 따라간다고 읽을 수 있다.

merge queue도 틀릴 수 있다.
GitHub의 merge queue는 squash 처리 버그로 658개 저장소의
pull request 2,092건에 잘못된 병합을 만들었고, 일부는 자동으로 복구할 수
없었다([에이전트 시대의 git push](../../git/git-push-in-the-agent-era.md)).

## CI를 빠르게 하는 일의 순서

빨라진 사례들이 먼저 한 일은 더 빠른 기계를 사는 것이
아니라 시간이 어디에 쓰이는지 나누어 보는 것이었다.
Ramp의 가장 큰 이득 두 가지, 곧 테스트의
스타일 계산과 매번 다시 만들던 앱은 아무도 문제 목록에
올리지 않았던 것이었다([Ramp의 CI](../../devops/ramp-ci-3x-faster.md)).
Linear도 테스트마다 드는 고정 비용을 먼저 줄인 뒤 병렬로
나누었다([Linear의 CI](../../devops/linear-ci-bottleneck.md)).

속도를 위해 정확성을 내주는 지점도 함께 드러난다.
Linear는 테스트 사이의 격리를 풀어 가장 큰 절감을 얻었지만
그것이 가장 큰 위험이기도 했다.
Boardy에서는 바뀐 부분만 골라 도는 설정이 실제로는 돌지 않은 검사를
통과로 표시했다([CI 20배 단축](../../devops/ci-20x-faster.md)).
Ramp는 pull request에서는 관련 테스트만 돌리되 병합 직전에
전체를 돌리는 규칙을 먼저 정해 이 위험을 막는다.

## 에이전트가 가리는 문제

사람은 느리고 불안정한 CI를 참지 못해 고치지만
에이전트는 불평하지 않고 다시 돌린다.
Boardy의 캐시는 1년 동안 제대로 동작하지 않았는데,
에이전트가 재시도로 넘어가서 아무도 몰랐다.
간헐적으로 실패하는 테스트를 다시 돌리는 정책은 테스트가 늘수록 전체 실패율을
끌어올린다([고장 난 테스트](../../test/broken-not-flaky.md)).
그러므로 에이전트 환경에서는 재시도
횟수와 캐시 적중률을 따로 재서 사람에게 보여야 한다.
CI를 맡은 에이전트에게는 고치는 일만 맡기고 통과 여부를 바꾸는 권한은
주지 않는 편이 안전하다([Cloudflare CI](../../cloudflare/cloudflare-ci.md)).

## 병합 뒤의 안전장치

병합 전 검증을 줄이려면 되돌리는 수단이 먼저 있어야 한다.
일부 사용자에게 먼저 내보내는 카나리 배포(canary release)는
확인할 지표와 되돌리는 기준을 미리 정할 때만
작동한다([카나리 서버](../../devops/canary-servers.md)).
사람이 읽지 않은 코드에 대한 신뢰는 테스트 결과와
프로덕션에서 관측한 동작이 함께 쌓여야 생긴다는 주장도 같은
방향이다([읽지 않은 코드의 신뢰](../../devops/trusting-unread-code.md)).
데이터베이스 구조 변경이나 결제처럼 되돌릴 수 없는 변경은 이 경로에서 빼야 한다.

관련: 되돌릴 수 없는 사고의 사례는
[돌이킬 수 없는 사고들](../agentic-coding-failure-patterns/irreversible-incidents.md)에,
리뷰를 병합 전후로 옮기는 논의는
[리뷰를 어디로 옮기는가](../ai-era-code-review/shifting-review.md)에 있다.

## 출처

- [git/git-push-in-the-agent-era.md](../../git/git-push-in-the-agent-era.md)
- [devops/mergify.md](../../devops/mergify.md)
- [version-control/scion.md](../../version-control/scion.md)
- [code-review/claude-code-team-review.md](../../code-review/claude-code-team-review.md)
- [devops/ramp-ci-3x-faster.md](../../devops/ramp-ci-3x-faster.md)
- [devops/linear-ci-bottleneck.md](../../devops/linear-ci-bottleneck.md)
- [devops/ci-20x-faster.md](../../devops/ci-20x-faster.md)
- [test/broken-not-flaky.md](../../test/broken-not-flaky.md)
- [cloudflare/cloudflare-ci.md](../../cloudflare/cloudflare-ci.md)
- [devops/canary-servers.md](../../devops/canary-servers.md)
- [devops/trusting-unread-code.md](../../devops/trusting-unread-code.md)
