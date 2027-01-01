# CodeRabbit의 PR 관리 기능

영상: [AI Code Review at Scale: CodeRabbit Triage, Explain & Secure](https://www.youtube.com/watch?v=Jd67vE3iNPg)

## 내용

CodeRabbit의 DevX 팀에서 일하는 Hendrik이
2026년 11월에 올린 약 3분짜리 소식 영상이다.
background 에이전트를 monorepo에 풀어 두었더니 하룻밤 새 merge queue에
pull request가 1,000건 넘게 쌓였고, 병합 버튼을 누를 사람조차 모자랐다고 말한다.
줄 단위 리뷰는 여전히 중요하지만 그것만으로는 부족하다는 것이다.

소개하는 기능은 세 가지다.

| 기능    | 영상의 설명                                                  |
| ------- | ------------------------------------------------------------ |
| Triage  | 사람이 볼 것, 빠르게 넘길 것, 닫을 것을 가르는 PR inbox      |
| Explain | 파일을 층과 묶음으로 정리해 먼저 볼 곳을 알려 주는 화면      |
| Secure  | zero-day 취약점과 새 공격 경로를 계속 감시하는 보안 에이전트 |

Explain은 영상에서 Change Stack이라고 부른다.
영상은 리뷰의 버그 지적에서 우선순위, 설명, 영향 범위, 구조 영향,
보안 감시까지를 하나의 변경 관리 흐름으로 묶어 제시한다.

## 제품 페이지의 보충 설명

### Triage

PR은 Kanban 화면에 놓이고 각 항목에 우선순위의 이유가 붙는다.[^triage]
겹치거나 더는 필요 없는 PR을 표시하고,
조건을 정하면 자동 수정, 병합, 알림을 실행할 수 있다.[^triage]
reviewer 후보는 code ownership과 기여, 리뷰 이력으로 제안한다.[^triage]
기존 리뷰를 대체하지 않으며,
설명된 public beta는 조직별로 켜는 GitHub Cloud용이다.[^triage]

### Explain

큰 변경을 관련 작업 묶음(cohort)으로 나누고,
각 묶음을 순서가 있는 층과 특정 줄 범위에 연결한다.[^explain]
예시에서는 data model, API와 메일, UI 순서로 읽게 한다.[^explain]
필요하면 sequence diagram, state machine, ER diagram을 만들고,
댓글과 승인은 GitHub 리뷰 화면과 양방향으로 동기화한다.[^explain]

### Secure

PR 검토와 저장소 전체의 Deep Scan을 함께 제공한다.[^secure]
발견마다 도달 가능성, 악용 가능성, 영향의 세 가지를 분석하고, npm과
PyPI package를 각각 10,000개 넘게 악성 release 감시 대상으로 둔다.[^secure]
Deep Scan의 수정은 PR 초안으로 만들며 사람이 검토하고
병합하고, CodeRabbit이 스스로 병합하지 않는다.[^secure]
Supply Chain Protection은 사용량 기반인 Deep Scan과 함께 제공되고,
일부 PR 보안 기능은 상위 요금제에 들어 있다.[^secure]

회사 블로그는 Triage를 Agentic Change Management라고
부르는 변경 관리 체계의 우선순위 층으로 설명한다.[^blog]
판단 근거가 충분한 PR에는 P0부터 P3까지의 우선순위를 매기며,
점수는 결정론적으로 계산하고 그 근거를 카드에 보여 준다.[^blog]

## 비평

### 문제 제기의 근거

하룻밤 1,000건은 이 회사 내부의 일화다.
그중 쓸모 있었던 비율, 왜 그렇게 많이 열렸는지,
에이전트 실행 조건을 좁히는 것만으로 줄일 수 있었는지는 나오지 않는다.
쌓인 PR을 분류하는 도구와 함께 애초에 덜 열게 하는 관문도 선택지다.

### 분류를 믿는 조건

“닫아야 할 것”을 고르는 판단이 틀리면 필요한 수정이 조용히 사라진다.
영상은 분류의 정확도나 되돌리는 방법을 말하지 않는다.
점수가 결정론적이라는 설명은 같은 입력에 같은 결과가
나온다는 뜻일 뿐, 그 순위가 옳다는 근거는 아니다.
자동 병합까지 쓰려면 어떤 경로와 위험 등급은
항상 사람이 보게 할지 팀이 먼저 정해야 한다.

### 한 회사에 모이는 고리

리뷰, 분류, 설명, 보안 검사, 수정 제안이 한 제품에 모인다.
사람이 설명 화면만 보고 승인하면, 설명에서 빠진 변경은 검토에서도 빠진다.
위험이 큰 PR은 원본 diff도 함께 보는 규칙이 있어야 한다.

---

[^triage]: [CodeRabbit Triage | Prioritize pull requests](https://www.coderabbit.ai/triage)

[^blog]: [CodeRabbit Triage: Know Which Pull Request to Review Next](https://www.coderabbit.ai/blog/coderabbit-triage)

[^explain]: [CodeRabbit Change Stack | Code explainability for massive diffs](https://www.coderabbit.ai/explain)

[^secure]: [CodeRabbit Secure | AI Code Security & Software Supply Chain Protection](https://www.coderabbit.ai/secure)
