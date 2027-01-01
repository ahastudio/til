# CodeRabbit의 ARR 1억 달러 기념 영상

영상: [Our first investor is back... and he wants a job](https://www.youtube.com/watch?v=yda55mz0uzU)

## 내용

CodeRabbit이 2026년 11월 12일에 올린 73초짜리 콩트 영상이다.
연간 반복 매출(ARR) 1억 달러 돌파를 알리며,
회사가 너무 커져 첫 투자자까지 일자리를 원한다는 설정이다.

첫 투자자는 입사 면접을 보면서도 CodeRabbit이 무슨 일을 하는지 잘 알지 못한다.
면접관도 설명하지 못해 Sarah에게 전화해 묻는다.
Sarah는 CodeRabbit이 AI가 쓴 코드를 누가 믿기 전에 확인하고,
찾은 문제를 고치도록 돕는다고 답한다.

투자자가 자기는 Claude로 코드를 쓴다고 하자,
Claude로 쓴다면 그 코드를 확인할 다른 것이 필요하지 않냐고 되묻는다.
투자자는 좋은 지적이라며 다시 Sarah에게 묻자고 하고, Sarah는 전화를 끊어 버린다.
정작 Sarah는 바로 문밖에 있었다는 것이 마지막 웃음이다.

영상 설명란에는 매출이 1년 남짓 만에 10배가 되어 1억 달러를 넘었고,
매주 300만 건이 넘는 pull request가 들어온다고 적혀 있다.
그 이유로 코드를 쓴 에이전트가 승인까지 해서는 안 된다는 말을 든다.

## 함께 나온 발표

회사 blog와 보도자료의 수치는 다음과 같다.

| 항목              | 발표 수치                    |
| ----------------- | ---------------------------- |
| ARR               | 1년 남짓 만에 10배, 1억 달러 |
| 고객              | 20,000곳 이상[^blog]         |
| 월간 활성 사용자  | 400,000명 이상[^blog]        |
| 일간 활성 사용자  | 120,000명[^news]             |
| 주간 pull request | 300만 건 이상[^blog]         |
| 누적 발견 문제    | 1억 건 이상[^blog]           |
| 지원 open source  | 300,000개 이상[^news]        |

blog는 추적한 사용자 집단의 주간 pull request가
1년 새 128% 늘었고 크기도 커졌다고 말한다.[^blog]
2026년 6월 New Relic 조사에서 기술 책임자의 62%가 AI 생성 코드를
줄 단위 리뷰 없이 production에 내보내는 일이 잦다고 답한 것도 인용한다.[^blog]
CEO Harjot Gill은 에이전트 규모에서는 사람이 모든 줄을 판단할 수 없으므로
검증 층이 필요하며, 그 층이 코드를 쓴 에이전트일 수는 없다고 말한다.[^news]

## 비평

### 영상이 전하는 것

콩트는 “AI가 쓴 코드는 다른 것이
확인해야 한다”는 한 문장을 기억시키는 데 집중한다.
제품 기능이나 확인의 정확도는 보여 주지 않는다.
투자자와 면접관이 회사를 설명하지 못하는 설정은 설명이
쉽다는 것을 Sarah의 한 문장과 대비시키는 장치다.

### 독립 검증이라는 주장

작성 모델과 검토 모델을 나누면 같은 가정을 반복할 위험이 줄 수 있다.
그러나 CodeRabbit도 frontier model을 쓰고 발견한 문제의 수정까지 돕는다.[^blog]
독립성을 말하려면 모델 계열이 겹칠 때의 맹점과,
직접 고친 결과를 누가 다시 확인하는지를 함께 밝혀야 한다.

### 성장 수치의 성격

ARR은 현재 매출을 연 단위로 환산한 값이며 회사 자체 발표다.
ARR의 산정 기준, 해지율, 유료와 무료 사용자의 비중은 발표에 없다.[^blog]
누적 발견 1억 건은 실제 결함의 수나 받아들여진 지적의 비율을 말해 주지 않는다.
고객 팀의 배포 속도가 두 배가 되었다는 말도 비교 방법이 제시되지 않았다.[^blog]

---

[^blog]: [CodeRabbit Passes $100 million in ARR](https://www.coderabbit.ai/blog/coderabbit-100-million-arr)

[^news]: [CodeRabbit tops $100M in annual recurring revenue](https://www.coderabbit.ai/newsroom/coderabbit-tops-100m-arr-governance-agentic-software-development)
