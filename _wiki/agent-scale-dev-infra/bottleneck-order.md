# 부하가 무너뜨리는 순서

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

에이전트가 만드는 변경이 늘면 인프라 전체가 한꺼번에 느려지지 않는다.
한 곳을 넓히면 그다음으로 좁은 곳이 드러나며, 지금까지의 사례에서는
대체로 저장소 읽기, CI, 병합 지점, 사람의 주의 순으로 나타났다.

## 읽기가 쓰기보다 먼저 무너진다

병합 수가 화제가 되지만 서버를 먼저 누르는 것은 읽기다.
Anthropic은 하루 병합이 5월 약 2,500건에서
9월 3만 건 이상으로 늘 때 CI가 하루 약 2,500만 번 저장소를 가져갔다고
보고했다([Scion](../../version-control/scion.md)).
초당으로 바꾸면 병합은 0.35건, 가져오기는 290건으로 약 830배 차이가
난다([에이전트 시대의 git push](../../git/git-push-in-the-agent-era.md)).
수백 대의 내부 복제 서버를 두고도 따라가지 못한 까닭이 이 비율에 있다.

읽기를 늘리는 원인은 변경 하나가 만드는 뒷일이다.
GitHub에서는 기본 브랜치에 push 한 번이 들어오면 그 브랜치를
향한 모든 열린 pull request의 시험 병합을 다시 계산하므로, 바쁜 저장소에서는
참조 갱신이 백 건 넘게 따라 나온다([Spokes](../../git/stretching-spokes.md)).
열린 pull request와 push가 함께 늘면 이 뒷일은 둘의 곱으로 커진다.

## 호스팅 서비스의 용량 계획이 어긋난다

GitHub는 월 커밋이 넉 달 만에 14억 건에서 29억 건으로 늘었고,
2026년 8월 17일 장애를 용량 확장 실패로
설명했다([8월 17일 장애](../../github/august-17-outage.md)).
같은 사고의 원인 분석 문서에는 자동 확장 정책의 설정 오류와,
토큰 요청을 약 10배로 늘린 VS Code의 재시도 버그도 적혀 있다.
부하만으로 모든 것이 설명되지는 않는다는 뜻이다.

증가의 모양도 고르지 않다.
사용량 제한이 없는 항목은 10배 가까이, 요금을 매기는 항목은 2배쯤 늘었다는
관찰이 있다([GitHub의 부하](../../github/github-is-sinking.md)).
이 관찰이 맞다면 부하의 일부는 기술이 아니라 가격 정책의 결과이며,
저장 방식을 바꾸는 것과 별개로 요금과 한도가 대응 수단이 된다.

## CI가 그다음 한계가 된다

Linear는 테스트가 연초의 약 4배로
늘었고([Linear의 CI](../../devops/linear-ci-bottleneck.md)),
Anthropic의 CI 작업량은 여섯 달 동안 25배가
되었다([CI 시장의 분화](../../devops/ci-market-split-into-three.md)).
코드를 만드는 시간이 짧아질수록 검증을 기다리는 시간의 비중이 커지므로,
전에는 참을 만하던 몇 분이 전체 속도를 정한다.
Ramp가 빌드 1분이 모든 변경에 곱해진다고 말한 것도 같은
뜻이다([Ramp의 CI](../../devops/ramp-ci-3x-faster.md)).

## 마지막에 남는 것은 사람의 주의다

CI를 40분에서 2분으로 줄인 Boardy는 다음 병목으로 병합 단추를
누르는 사람을 꼽았다([CI 20배 단축](../../devops/ci-20x-faster.md)).
718개 기업을 본 연구에서는 에이전트 도입 뒤 코드 줄 수가 30% 늘었지만
리뷰 시간도 평균 49% 늘었고, 해결된 이슈 수에는 유의한 변화가
없었다([코드 증가와 소프트웨어 산출](../../agentic-coding/more-code-not-more-software.md)).
열어 둔 pull request가 많아지면 대부분의 시간은
작성자가 다시 봐 주기를 기다리는 데 쓰인다는 관찰도
있다([PR 동시 진행량](../../agentic-coding/makers-schedule-agents-schedule.md)).

PostgreSQL에서는 같은 일이 버그 보고에서 일어났다.
LLM 덕분에 버그를 찾는 속도가 고치는 속도를
앞질러 출시가 늦어졌다는 것이 Robert Haas의 해석이다.
다만 같은 프로젝트의 Tomas Vondra는 되돌린 기능을
하나씩 살펴본 뒤 AI를 직접 원인으로 보는 설명에
반대했다([PostgreSQL 19 지연](../../postgresql/postgres-19-delay-and-llm-bug-reports.md)).

## 이 순서를 적용할 때의 조건

위 순서는 저장소가 크고 변경이 한곳에 모이는 조직에서 나온 것이다.
저장소가 작거나 여럿으로 나뉘어 있으면 읽기 단계는 건너뛰고
CI나 리뷰에서 바로 막힐 수 있다.
Scion을 소개한 원문도 대부분의 조직은 이 문제를 당장 겪지 않는다고
말한다([Anthropic의 Git 재구축](../../agentic-coding/anthropic-rebuilt-git.md)).
그러므로 먼저 할 일은 pull request 하나가 열려서
배포될 때까지의 시간을 읽기, CI, 병합 대기, 리뷰 대기로 나누어 재는 것이다.

관련: 리뷰가 왜 병목이 되는지는
[리뷰가 병목이 되다](../ai-era-code-review/bottleneck.md)에서, 병목을 넓힌 뒤
검증을 어디에 둘지는 [CI와 병합 검증의 위치](ci-and-merge.md)에서 다룬다.

## 출처

- [version-control/scion.md](../../version-control/scion.md)
- [git/git-push-in-the-agent-era.md](../../git/git-push-in-the-agent-era.md)
- [git/stretching-spokes.md](../../git/stretching-spokes.md)
- [github/august-17-outage.md](../../github/august-17-outage.md)
- [github/github-is-sinking.md](../../github/github-is-sinking.md)
- [devops/linear-ci-bottleneck.md](../../devops/linear-ci-bottleneck.md)
- [devops/ci-market-split-into-three.md](../../devops/ci-market-split-into-three.md)
- [devops/ramp-ci-3x-faster.md](../../devops/ramp-ci-3x-faster.md)
- [devops/ci-20x-faster.md](../../devops/ci-20x-faster.md)
- [agentic-coding/more-code-not-more-software.md](../../agentic-coding/more-code-not-more-software.md)
- [agentic-coding/makers-schedule-agents-schedule.md](../../agentic-coding/makers-schedule-agents-schedule.md)
- [postgresql/postgres-19-delay-and-llm-bug-reports.md](../../postgresql/postgres-19-delay-and-llm-bug-reports.md)
- [agentic-coding/anthropic-rebuilt-git.md](../../agentic-coding/anthropic-rebuilt-git.md)
