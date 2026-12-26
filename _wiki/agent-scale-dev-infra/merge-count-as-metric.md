# 병합 수와 생산성 지표

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

병합 수는 인프라가 받는 부하를 재는 데는 좋은 숫자이고,
팀이 만든 가치를 재는 데는 맞지 않는 숫자다.
두 용도를 섞을 때 논쟁이 생긴다.

## 병합 수가 말해 주는 것

하루 3만 건이라는 숫자는 저장소와 CI를 얼마나 크게 만들어야
하는지 알려 준다([Scion](../../version-control/scion.md)).
Imprint가 한 사람당 병합 수가 2년 전의 4배가 되었다고
밝힌 것도 리뷰 시간 중앙값이 33분에서 77분으로 늘어난 까닭을
설명하는 데 쓰인다([small-change](../../code-review/small-change.md)).
이 맥락에서는 숫자가 늘어난 이유가 무엇이든 상관없다.

## 병합 수가 말해 주지 않는 것

같은 숫자를 성과로 읽으려면 빠진 정보가 많다.
Scion의 원문은 되돌린 비율이나 충돌을 고친 병합의 비중을 밝히지 않았다.
Lauren Tan이 한 달에 낸 pull request는 발표와 트윗에서 2,000건과
2,500건으로 엇갈리고, 상당수는 기능이 아니라 코드를 정리하는
일이었다([직접 병합하는 에이전트](../../agentic-coding/agents-merge-their-own-code.md)).
제시된 숫자가 맞더라도 변경의 크기와 가치와 되돌림 비율은 그 안에
없다([에이전트를 위한 주방](../../agentic-coding/michelin-kitchen-for-agents.md)).

David Curlewis는 “AI가 쓴 코드의 비율” 같은 주장이 틀릴 수 없는
주장이라는 점을 짚는다([코드 물량 주장](../../ai/ai-code-volume-claims.md)).
제품이 나아지지 않아도 숫자는 오르기 때문이다.

## 산출이 늘었다는 증거는 갈린다

| 자료                | 대상                    | 늘어난 것        | 늘지 않은 것                  |
| ------------------- | ----------------------- | ---------------- | ----------------------------- |
| Harvard 연구        | 718개 기업              | 코드 30%, PR 23% | 이슈 해결 수, 고용            |
| Linear 보고서       | 자사 고객               | PR 111%          | 계획 시간, 사업 성과는 모름   |
| PR 동시 진행량 분석 | 한 코드베이스의 수백 명 | 처리량 40% 이상  | 열린 PR이 많을 때의 완료 속도 |
| Claude Code 팀      | 자사 저장소             | 병합 PR 2배 이상 | 되돌림 비율은 40% 넘게 감소   |

Harvard 연구는 해결한 이슈를 산출로 보았으므로
이슈 하나의 완성도가 올라간 효과는 잡지
못한다([코드 증가와 소프트웨어 산출](../../agentic-coding/more-code-not-more-software.md)).
PR 동시 진행량 분석에서는 처리량이 늘었지만 열어 둔 PR이
많을수록 완료가 늦어졌다([PR 동시 진행량](../../agentic-coding/makers-schedule-agents-schedule.md)).
Linear는 출력 증가가 사업 성과로 이어졌는지 알 수 없다고 스스로
밝힌다([Linear의 AI 사용 자료](../../agentic-coding/linear-ai-usage-data.md)).
Claude Code 팀의 숫자는 가장 좋은 방향이지만,
같은 기간 모델과 작업 종류가 어떻게 바뀌었는지는 나와 있지
않다([Claude Code 팀의 리뷰](../../code-review/claude-code-team-review.md)).
종합하면 변경의 양이 늘었다는 데는 이견이 없고,
가치가 함께 늘었다는 증거는 아직 약하다.

## 목표로 삼으면 부채를 늘린다

코드 생성이 싸지면 코드가 더 많이 만들어지고,
유지해야 할 양도 함께 는다는 주장이
있다([AI 코드의 제본스 역설](../../agentic-coding/jevons-paradox-of-ai-code.md)).
수요가 그만큼 탄력적이라는 근거는 이 글에
없으므로 법칙이 아니라 경고로 읽는 편이 맞다.
그래도 병합 수를 목표로 정하면 변경을 잘게 나누고
정리 작업을 부풀릴 이유가 생긴다는 점은 분명하다.

## 대신 볼 숫자

병합 수는 다른 숫자와 짝지을 때 쓸모가 생긴다.

- 되돌림 비율과 장애 수: 속도를 얻으며 무엇을 잃었는지
- 사이클 타임(cycle time): pull request를 열어서 병합할 때까지 걸린 시간
- 통과하는 기능의 수: 인수 테스트를 모두 통과하는 기능이 몇 개인지([Running Tested Features](../../agile/running-tested-features.md))
- 병합 한 건에 드는 CI와 리뷰 시간: 인프라 투자 근거

통과하는 기능의 수도 에이전트가 기능과 테스트를 함께 쓰면 독립성을 잃는다.
어느 숫자든 팀을 평가하는 목표가 아니라 이상을
알리는 계기로 써야 오래 쓸 수 있다.

관련: 리뷰가 늘어난 코드를 흡수하지 못하는 구조는
[부하가 무너뜨리는 순서](bottleneck-order.md)에서,
생산성 주장이 감원의 근거로 쓰이는 문제는
[개발자 일자리](../ai-industry-cost-and-labor/developer-jobs.md)에서 다룬다.

## 출처

- [version-control/scion.md](../../version-control/scion.md)
- [code-review/small-change.md](../../code-review/small-change.md)
- [agentic-coding/agents-merge-their-own-code.md](../../agentic-coding/agents-merge-their-own-code.md)
- [agentic-coding/michelin-kitchen-for-agents.md](../../agentic-coding/michelin-kitchen-for-agents.md)
- [ai/ai-code-volume-claims.md](../../ai/ai-code-volume-claims.md)
- [agentic-coding/more-code-not-more-software.md](../../agentic-coding/more-code-not-more-software.md)
- [agentic-coding/linear-ai-usage-data.md](../../agentic-coding/linear-ai-usage-data.md)
- [agentic-coding/makers-schedule-agents-schedule.md](../../agentic-coding/makers-schedule-agents-schedule.md)
- [code-review/claude-code-team-review.md](../../code-review/claude-code-team-review.md)
- [agentic-coding/jevons-paradox-of-ai-code.md](../../agentic-coding/jevons-paradox-of-ai-code.md)
- [agile/running-tested-features.md](../../agile/running-tested-features.md)
