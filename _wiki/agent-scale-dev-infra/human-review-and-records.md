# 사람의 리뷰와 작업 기록

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

하루 수만 건의 변경을 사람이 한 줄씩 읽을 수는 없다.
사람의 리뷰는 사라지기보다 대상과 시점이 바뀌고
있으며, 그 변화에 맞춰 무엇을 기록으로 남길지도 달라진다.

## 줄을 읽는 일에서 결정을 내리는 일로

Claude Code 팀은 “누가 읽었는가”를 “무엇이
잘못될 수 있고 어떤 검사가 그것을 잡는가”로
바꾸었다([Claude Code 팀의 리뷰](../../code-review/claude-code-team-review.md)).
사람에게 남긴 일은 만들어야 하는지의 판단, 위험한 코드,
다른 코드가 따라 할 구조, 증거 읽기, 결과에 대한 책임이다.
Anthropic의 monorepo에서도 사람은 코드 줄이 아니라 변경의
의도를 본다([Scion](../../version-control/scion.md)).

## 사람 없이 통과시키는 세 가지 방식

| 방식               | 사례       | 사람이 빠지는 조건                          | 규칙이 빠졌을 때            |
| ------------------ | ---------- | ------------------------------------------- | --------------------------- |
| 자격을 얻으면 통과 | Imprint    | 1,000줄 미만, 작성자 경험, 허용된 서비스 등 | 리뷰가 느려질 뿐이다        |
| 걸리지 않으면 통과 | HN의 한 팀 | 위험 경로에 해당하지 않음                   | 위험한 변경이 그대로 나간다 |
| 병합 뒤 표본 검사  | Lauren Tan | 에이전트가 스스로 검증하고 병합             | 검증도 같은 맹점을 공유한다 |

Imprint는 초기 변경의 약 10%가 자격을 얻었고, 막히면 침묵해 원래의 사람 리뷰로
돌려보낸다([small-change](../../code-review/small-change.md)).
Tan은 병합된 결과를 표본으로 보고, 여러 에이전트가
되풀이하는 문제를 코드의 구조로
막는다([직접 병합하는 에이전트](../../agentic-coding/agents-merge-their-own-code.md)).
표본 검사는 공정이 안정되어 있다는 가정에 기대므로,
처음 시작하는 팀에게는 규칙이 빠져도 안전한 첫 번째 방식이 맞다.

## 자동 리뷰를 늘리는 것만으로는 부족하다

GitHub 프로젝트 207개를 본 연구에서 LLM 리뷰를 급격히 늘린 프로젝트는
효율이 유의하게 좋아지지 않았고 나쁜 리뷰 징후는
늘었다([AI 시기별 리뷰 품질](../../code-review/review-quality-across-ai-eras.md)).
다만 이 연구가 센 징후에는 같은 리뷰어가 반복해서
보는 것도 들어 있어, 모든 변경을 보는 AI 리뷰어에게 불리한 기준이다.
점진적으로 도입한 프로젝트와 에이전트 리뷰를
급격히 도입한 프로젝트에서는 리뷰 시간이 줄었다.

## 변경의 단위를 사람에 맞춘다

에이전트가 만든 큰 변경을 사람이 볼 크기로 나누는 도구가 늘고 있다.
GitHub는 의존하는 변경을 작은 pull request로 쌓아 순서대로 보게
하고([stacked pull request](../../github/github-stacked-pull-requests.md)),
Adapt는 먼저 다 만든 뒤 드러난 경계를 따라 나누자고
한다([넓게 만들고 좁게 출하하기](../../agentic-coding/build-wide-ship-narrow.md)).
함수나 클래스 단위로 차이를 보여 주는
[sem](../../git/sem-semantic-version-control.md) 같은 접근도 있지만,
이름을 바꾼 함수를 추정으로 맞추는 만큼 틀린 짝을 보일 수 있다.

## 무엇을 기록으로 남길 것인가

코드를 읽지 않게 되면 왜 그렇게 바뀌었는지를 다른 곳에서 찾아야 한다.
Zed의 DeltaDB는 편집 하나하나와 에이전트의 대화를 연결해 저장하자고
제안한다([DeltaDB](../../agentic-coding/deltadb-conversation-as-source.md)).
대화는 다시 돌려도 같은 코드가 나오지 않으므로 소스보다는 증거에 가깝다.
기록이 풍부해질수록 관리할 것도 는다.
대화에는 버린 생각과 민감한 정보가 섞이고, 그 기록이 한 도구 안에만 있으면
코드는 옮겨도 이유는 두고 떠나게 된다.

실무에서는 두 종류를 나누는 편이 낫다.
쌓이는 기록에는 변경의 의도와 돌린 검사와 그 출력을 남기고,
덮어쓰는 문서에는 제품이 지금 어떻게 동작해야 하는지를 적는다.
pull request 설명을 아무리 모아도 현재의 모양은 나오지 않기 때문이다.

관련: 사람 리뷰어의 자격과 책임은
[책임은 누구에게 있는가](../ai-era-code-review/accountability.md)과
[AI 리뷰어는 어디까지 하는가](../ai-era-code-review/ai-reviewers.md)에서,
자율성이 검증을 약하게 만드는 양상은
[자율성이 검증을 잠식하는 구조](../agentic-coding-failure-patterns/autonomy-erodes-verification.md)에서 더 자세히 다룬다.

## 출처

- [code-review/claude-code-team-review.md](../../code-review/claude-code-team-review.md)
- [version-control/scion.md](../../version-control/scion.md)
- [code-review/small-change.md](../../code-review/small-change.md)
- [agentic-coding/agents-merge-their-own-code.md](../../agentic-coding/agents-merge-their-own-code.md)
- [code-review/review-quality-across-ai-eras.md](../../code-review/review-quality-across-ai-eras.md)
- [github/github-stacked-pull-requests.md](../../github/github-stacked-pull-requests.md)
- [agentic-coding/build-wide-ship-narrow.md](../../agentic-coding/build-wide-ship-narrow.md)
- [git/sem-semantic-version-control.md](../../git/sem-semantic-version-control.md)
- [agentic-coding/deltadb-conversation-as-source.md](../../agentic-coding/deltadb-conversation-as-source.md)
