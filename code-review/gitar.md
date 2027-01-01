# Gitar AI 코드 검증 에이전트

<https://www.sonarsource.com/products/gitar/>

<https://try.gitar.ai/>

## 소개

Gitar는 Sonar의 코드 변경 검증 에이전트다.
pull request를 검토하고, CI 실패의 원인을 찾고,
수정을 만들어 CI가 통과할 때까지 반복하는 것을 일로 삼는다.
제조사는 AI로 코드 작성의 제약이 사라지면서 검증이 새 병목이 되었다고
말하고, “리뷰만 하지 말고 출시하라”는 문구를 앞세운다.

Sonar는 2026년 5월 21일 Gitar 인수를 발표했다.[^press]
Gitar는 Uber의 개발자 플랫폼을 함께 만든 Ali-Reza Adl-Tabatabai와 Gautam
Korlam이 이끌던 회사로, 두 사람은 Sonar에 합류해 개발을 이어 간다.[^press]
제품은 단독으로도, SonarQube와 묶어서도 판매한다.[^press]

## 주요 기능

### 리뷰에서 병합 준비까지

리뷰는 댓글을 하나로 모으고 필요한 곳에만 inline 댓글을 단다.
제조사는 오탐을 줄이도록 조정했다고 설명한다.
CI 실패는 실제 결함, flaky test, 인프라 문제로 나눠 원인을 분석한다.
문제를 찾으면 수정을 만들어 요청할 때 commit하고,
Pro와 Enterprise에서 auto-apply를 켜면 자동으로 commit한다.
CI가 통과할 때까지 반복하며 통과한 경우에만 commit한다고 말한다.

팀은 무엇을 검토하고, 고치고, 병합을 막고,
승인할지를 자연어 규칙으로 저장소에 둔다.
병합 차단, 자동 승인, 자동 병합은 선택 기능이며 Pro 이상에서 쓴다.

### 분석 대시보드

대시보드는 병합까지 걸린 시간, 리뷰 반복 횟수, CI 실패 유형,
flaky test 비율, Gitar가 처리한 수정 작업량을 저장소 전체에 걸쳐 보여 준다.
팀이 리뷰와 CI 과정의 병목을 분기마다 비교해 고치게 하려는 기능이다.

### 위험 등급

모든 pull request를 Low, Medium, High로 나눈다.[^risk]
결함의 심각도와 별개로, 바뀐 코드가 영향을 미칠 수 있는 범위를 본다.
좁은 변경은 Low, 인증, 결제,
migration처럼 민감하거나 넓은 영향은 High가 기본값이다.[^risk]
저장소의 `.gitar/config/risk.md`는 등급을 올릴 수만 있고
조직의 평가를 낮추지 못한다.[^risk]
영향이 불확실하면 Medium, 평가를 끝내지 못하면
High로 매겨 낮은 위험 규칙을 통과하지 않게 한다.[^risk]

### 저장소와 pull request 사이의 분석

Cross-Repo Analysis는 같은 소유자의 다른 저장소에서 깨질 저장소,
파일, 함수를 지목한다.[^cross]
route, event 이름, database column처럼 package 의존 관계로는
드러나지 않는 계약을 대상으로 한다.[^cross]
pull request를 읽는 사람이 볼 수 있는 저장소만 비교해,
공개 pull request에 비공개 저장소의 내용이 실리지 않게 한다.[^cross]
Cross-PR Analysis는 따로는 문제없이 병합되지만
함께 들어가면 깨지는 열린 pull request를 찾는다.
두 기능은 Enterprise 요금제에 들어 있다.

### 에이전트 지시 파일 검토

Agentic Security는 `SKILL.md`, `AGENTS.md`,
`CLAUDE.md`와 그것들이 부르는 script의 변경을 함께 본다.[^security]
자격 증명이나 비공개 코드의 외부 전송, 숨긴 명령 실행, 승인 단계 우회,
리뷰어에게 결과를 숨기라는 지시를 찾는다.[^security]
검사 대상을 실행하지 않고 읽어서 판단한다.[^security]
Enterprise에 포함된다.[^security]

### 지원 범위

GitHub, GitLab, Bitbucket, Azure DevOps의 리뷰를 지원한다.
CI는 GitHub Actions, GitLab Pipelines 등에 더해 CircleCI,
Buildkite, Jenkins, TeamCity 등과 연결한다.
Jira, Linear, Slack 연동도 제공한다.
직접 운영하는(self-managed) GitLab은 Enterprise에서 지원한다.
기능은 요금제, 코드 저장소, CI에 따라 다르다.

## 가격과 데이터

| 요금제     | 연간 결제 시 월 요금 | 주요 차이                                  |
| ---------- | -------------------- | ------------------------------------------ |
| Core       | 사용자당 $20         | 리뷰, CI 진단, 요청 시 수정, 위험 등급     |
| Pro        | 사용자당 $40         | 자동 수정 반복, 자동 승인과 병합 차단      |
| Enterprise | pull request당 계약  | cross-repo, Knowledge, SSO, 자체 모델 계정 |

월 단위로 결제하면 Core는 $25, Pro는 $50이다.[^pricing]
Core와 Pro는 50명까지이고, 14일 무료 trial이 있다.[^pricing]
OSI 승인 license의 공개 프로젝트에는 Pro 기능을 무료로 준다.[^pricing]

제조사는 코드를 격리된 임시 container에서 처리하고
보관하지 않으며, 모델 학습에 쓰지 않는다고 말한다.
SOC 2 Type II, ISO 27001, GDPR 표시를 내걸지만,
FAQ의 표현은 통제 항목이 SOC 2 Type II와 ISO 27001에 맞춰져 있다는 것이다.

Enterprise는 좌석이 아니라 pull request당 결과에 과금하며,
pull request당 반복 횟수에 제한이 없다고 안내한다.
5인 스타트업부터 대규모 조직까지 rate
limit이나 성능 저하 없이 확장된다고도 말한다.

## SonarQube와의 관계

SonarQube는 규칙과 data flow 분석으로 검토해 같은
입력에 같은 판정을 내리는 결정적 층이다.
Gitar는 생성형 AI로 변경의 논리와 의도를 읽는 층이다.
제조사는 둘이 서로를 대체하지 않으며 함께 쓸 때 더 많이 잡는다고 설명한다.

## 분석

### 리뷰 도구의 경쟁 지점 이동

Gitar가 내세우는 차이는 지적의 질보다 지적 이후의 일이다.
수정, CI 실행, flaky test 재시도, 승인 규칙까지 한 고리로 묶는다.
댓글을 코딩 에이전트에게 넘기는 방식과 달리,
검토 도구가 branch에 직접 commit한다.
그만큼 도구가 가져가는 권한과 책임도 커진다.

### CI를 판정 기준으로 삼는 방식

Gitar는 자체 sandbox에서 새로 시험하기보다 팀이 이미 운영하는 CI를 읽는다.
도입이 쉽고 팀의 기존 관문을 그대로 쓰는 장점이 있다.
반면 CI가 확인하지 않는 동작은 green이어도 검증되지 않는다.
“검증된 변경”의 범위는 팀 테스트의 범위를 넘지 못한다.

### 인수의 의미

Sonar는 결정적 분석을 가진 회사이고, Gitar는 맥락을 읽는 리뷰를 가진 회사였다.
인수는 AI 리뷰의 판정이 실행마다 달라질 수 있다는
약점을 규칙 기반 관문으로 받치는 조합이다.
고객에게는 SonarQube의 quality gate를
유지한 채 에이전트 리뷰를 얹는 경로가 된다.

## 비평

### 작성과 검증의 결합

Gitar는 문제를 지적하고, 고치고, 통과를 확인한 뒤 승인할 수 있다.
한 도구가 작성자와 검토자를 겸하면 독립 검토라는 전제가 약해진다.
Sonar는 SonarQube를 독립 검증 층으로 소개하지만,
Gitar가 직접 만든 수정을 누가 다시 보는지는 팀의 승인 규칙에 맡겨진다.
CI를 통과시키는 것이 목표인 반복은 테스트를 약하게 고치는
방향으로도 통과할 수 있는데, 이를 막는 장치는 소개에 나오지 않는다.

### 경쟁사 비교의 시점

Gitar의 Greptile 비교는 2026년 9월의 문서를 기준으로 한다.[^vsgreptile]
비교에는 Greptile Pro가 좌석당 $30에 50 credit이라고 적혀 있고,
병합 관리 기능은 문서에 없다고 되어 있다.[^vsgreptile]
Greptile의 현재 요금 안내는 구독 없이 credit당 $1를 내는
Pro와 월 $100의 Core를 보여 준다.[^greptile]
Greptile은 이제 위험 한도 안의 pull request를
승인하는 기능도 내세운다.[^greptilehome]
비교표의 비용 차이와 기능 유무는 그대로 인용하기 어렵다.

### 성과 근거

“오탐이 적다”는 설명에는 precision이나 recall 수치가 붙어 있지 않다.
화면의 병합 시간 38% 감소, 수정률 84%는 대시보드 예시로
제시되며 어느 고객의 측정값인지 알 수 없다.
고객 인용에는 유효하지 않은 댓글을 하나도 찾지 못했다는 말도 있지만,
표본과 기간이 없는 경험담이다.

### 자율 수정의 표현 범위

가입 페이지의 항목 제목은 감독 아래 수정을 자율 적용한다고 말한다.
같은 페이지의 FAQ에서 자동 적용은 Pro와 Enterprise의 선택 기능이고,
Core에서는 요청할 때 commit한다.
제목만 읽은 구매자는 모든 요금제에서 자동으로 고쳐진다고 여길 수 있다.

### 보관하지 않는다는 설명의 범위

요금 페이지는 처리 후 코드와 데이터를 보관하지 않는다고 말한다.[^pricing]
한편 Knowledge는 리뷰어의 설명과 연결한 자료를 배워 이후 리뷰에
인용하고, 분석 대시보드는 저장소별 추세를 보여 준다.
지역 cloud는 코드와 pull request 데이터를
해당 지역에서 처리하고 보관한다고 설명한다.
어떤 파생 데이터가 얼마 동안 남는지는 도입 전에 계약으로 확인할 사항이다.

## 인사이트

### 자동 수정 권한의 단계적 부여

처음에는 리뷰와 CI 진단만 쓰고,
진단이 실제 원인과 얼마나 맞는지 세어 보는 편이 안전하다.
다음에 요청 시 수정, 그다음에 format과 lint처럼 결과를
기계로 확인할 수 있는 항목의 자동 적용으로 넓힌다.
자동 승인은 위험 등급이 낮은 변경에만 두고,
테스트 파일과 CI 설정을 바꾸는 수정은 사람 검토로 돌리는 것이 좋다.

### 지시 파일도 배포물이라는 관점

에이전트가 읽는 지시 파일은 실행 결과를 바꾸는 설정이다.
Gitar를 쓰지 않더라도 `AGENTS.md`와 skill script의
변경에는 코드와 같은 owner와 리뷰 규칙을 두는 편이 낫다.
리뷰어에게 결함을 보고하지 말라는 문장은 AI 리뷰를 겨냥한 prompt
injection이므로, 검토 도구의 지시와 검토 대상의 내용을 분리해야 한다.

### 검증 고리의 비용 관리

좌석당 정액은 반복 횟수를 걱정하지 않게 해 주지만,
CI runner의 비용은 팀이 그대로 낸다.
CI가 통과할 때까지 반복하는 설정은 느린 pipeline에서
대기열과 비용을 늘릴 수 있다.
반복 상한, 재시도 횟수, 자동 적용 대상 branch를
먼저 정해 두면 효과를 측정하기도 쉬워진다.

---

[^press]: [Sonar acquires Gitar](https://www.sonarsource.com/company/press-releases/sonar-acquires-gitar/)

[^risk]: [Risk Triage](https://www.sonarsource.com/products/gitar/features/risk-triage/)

[^cross]: [Cross-Repo Analysis](https://www.sonarsource.com/products/gitar/features/cross-repo-analysis/)

[^security]: [Agentic Security](https://www.sonarsource.com/products/gitar/features/agentic-security/)

[^pricing]: [Gitar plans](https://www.sonarsource.com/plans-and-pricing/gitar/)

[^vsgreptile]: [Gitar AI code verification vs Greptile](https://www.sonarsource.com/comparison/gitar-vs-greptile/)

[^greptile]: [Greptile Pricing](https://www.greptile.com/pricing)

[^greptilehome]: [AI Code Review and Validation | Greptile](https://www.greptile.com/)
