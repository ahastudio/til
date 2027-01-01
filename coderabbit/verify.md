# CodeRabbit Verify 애플리케이션 테스트 에이전트

영상: [CodeRabbit Verify: AI Testing for Your Running Application](https://www.youtube.com/watch?v=hekcPkCgi_4)

HN 토론: <https://news.ycombinator.com/item?id=50552635> (2점, 1개 댓글)

## 요약

CodeRabbit이 2026년 11월에 공개한 약 2분짜리 출시 시연이다.
Verify는 QA 엔지니어처럼 애플리케이션을 실행해 보는 AI 테스트 에이전트다.
user journey(사용자가 목적을 이루려고 거치는 흐름)를 정리하고,
무엇이 동작했고 무엇이 동작하지 않았는지를 증거와 함께 보여 준다.

검증 방식은 두 가지다.
병합 전에 pull request의 변경을 테스트하거나,
저장해 둔 journey를 돌려 애플리케이션 전체의 regression을 확인한다.
journey는 에이전트가 저장소에서 뽑아 제안하고,
사람은 단계별로 검토해 성공 조건을 정한다.
필요할 때 실행하거나 일정에 맞춰 실행한다.

### 시연 흐름

예시는 대학 교수가 학생용 대화형 시뮬레이션을 만드는 교육 앱이다.
먼저 저장소를 연결하고, 앱이 평소에 쓰는 의존성, 환경 변수,
secret을 갖춘 테스트 환경을 구성한다.
이 구성은 에이전트가 도울 수 있다.

계정 생성부터 학생 과제 검토까지의 journey를
테스트하자 채점 분류에서 버그가 발견된다.
결과에는 재현 절차, 화면 캡처, 테스트 녹화가 붙는다.
사용자는 내용을 살펴본 뒤 ticket을 만들거나 CodeRabbit의
에이전트에게 바로 수정을 맡길 수 있다.

pull request에서는 바뀐 동작을 중심으로
scenario를 만들고 병합 전에 결과를 알린다.
자격 증명이 없어 journey를 실행하지 못한 경우처럼 테스트가
막힌 것은 버그와 구분하며 통과로 처리하지 않는다.
영상 시점에는 beta 기간이라 무료라고 안내했다.

### 제품 페이지의 결제 예시

제품 페이지는 `SAVE20` 쿠폰을 100달러 주문에
적용하는 pull request를 예로 든다.[^product]
PR 변경, 코드, 문서를 바탕으로 만든 scenario 세 개 가운데 두 개에서
버그가 나오고 하나가 통과한다.[^product]

| scenario                | 관찰 결과                                  |
| ----------------------- | ------------------------------------------ |
| 결제 시 할인 적용       | 화면은 80달러, 모의 청구는 100달러 (버그)  |
| 새로고침 뒤 할인 유지   | 할인이 사라져 합계가 100달러로 복귀 (버그) |
| 유효하지 않은 쿠폰 거절 | 거절하고 합계를 100달러로 유지 (통과)      |

발견 사항에는 재현 절차, 기대값, 관찰값과 함께 테스트한 revision, 환경,
증거가 담기며, 이 묶음을 코딩 에이전트에게 수정 요청으로 넘긴다.[^product]
수정 작업마다 첫 번째 Coding Agent turn은 무료이고,
이어지는 turn은 사용량에 따라 Carrot을 쓴다.[^product]
제품 페이지는 Verify가 기존 테스트와 QA 팀을 대체하지 않고
첫 번째 테스트를 맡는다고 설명한다.[^product]

## 동작 방식

### 실행 단계와 결과

공식 문서에 따르면 Verify는 격리된 sandbox에서 앱을 띄우고,
주로 browser로, 필요하면 CLI나 HTTP API로 사용해 본다.[^index]
실행은 대기, 환경 준비, scenario 생성,
테스트, 결과 게시 순으로 진행된다.[^index]
미리 만든 환경의 snapshot에서
시작하므로 설치 과정을 매번 반복하지 않는다.[^setup]

| 결과         | 뜻                                           |
| ------------ | -------------------------------------------- |
| Bugs         | 테스트 증거가 있는 제품 결함이 있다          |
| Blockers     | 자격 증명, 권한, 데이터 등이 없어 제한되었다 |
| Blocked      | 실행이나 환경 오류로 테스트를 마치지 못했다  |
| Passed       | 테스트한 범위의 기준을 통과했다              |
| Inconclusive | 믿을 만한 판단을 내리기에 관찰이 부족하다    |
| Skipped      | 고른 scenario가 없어 테스트하지 않았다       |

Passed는 앱의 모든 부분을 테스트했다는 뜻이 아니며,
Skipped와 Inconclusive는 통과가 아니다.[^results]

### 실행 조건

pull request에 `@coderabbitai verify` 댓글을 새로 달면 실행된다.[^pr]
댓글 뒤에 지시를 덧붙여 확인할 동작을 정할 수 있다.[^pr]
자동 실행을 켜면 pull request마다 기본으로 서로 다른 commit 두 개까지 돌고,
그다음부터는 직접 요청해야 한다.[^pr]
문서, CI, build 도구만 바꾼 변경이나 동작을
유지하는 refactoring은 자동 실행에서 제외된다.[^pr]
push하기 전의 local 변경은 CLI의 `coderabbit verify`로 확인할 수 있고,
코딩 에이전트가 MCP 서버를 통해 호출할 수도 있다.[^index]

GitHub, GitLab, Bitbucket, Azure DevOps Services를 지원하지만
CodeRabbit Cloud 전용이며 native mobile 앱은 테스트하지 않는다.[^index]

### 환경 설정

환경은 setup script와 startup script, 환경 변수, secret으로 이뤄진다.[^setup]
장비 크기는 4 vCPU와 8GB부터 16 vCPU와 32GB까지 세 가지다.[^setup]
startup script에는 migration, 테스트 데이터 적재,
서비스 시작, 준비 확인을 넣도록 안내한다.[^setup]

### 출시 상태와 비용

2026년 11월 18일 public beta로 발표되었고,
12월 9일에 정식 제공으로 바뀌었다.[^blog]
trial 동안의 실행은 무료이고
이후에는 사용량에 따라 Carrot이라는 credit으로 과금한다.[^blog]

## 분석

### diff 읽기에서 실행으로

코드 리뷰 도구는 변경을 읽지만,
깨진 흐름이나 동작하지 않는 화면은 실행해야 드러날 수 있다.
CodeRabbit이 Verify를 내놓은 배경은 에이전트가 만드는 변경이
사람이 직접 눌러 볼 수 있는 양을 넘었다는 진단이다.[^blog]
리뷰 회사가 테스트와 수정까지 맡으면 발견,
재현, 수리의 고리가 한 제품 안에서 닫힌다.

### 기대 결과의 출처

실행 테스트의 어려움은 무엇이 옳은 결과인지 정하는 데 있다.
회사는 기대 결과를 의도한 동작, 문서, 기존 테스트에서
가져와 새 구현이 스스로의 정답이 되지 않게 한다고 설명한다.[^blog]
사람이 journey의 성공 조건을 승인하는 단계는 이 문제를 사람에게 넘기는 장치다.
승인된 journey는 팀이 동작을 적어 둔 regression 테스트 목록이 된다.

### 막힘을 따로 보고하는 설계

자동 테스트에서 위험한 것은 실행하지 못한 검사가 성공처럼 보이는 일이다.
Verify는 버그, 전제 조건 부족, 실행 오류, 판단 불가를 나눠 보고한다.
영상이 짧은 분량에서도 이 구분을 언급한 것은
결과의 신뢰가 통과의 정의에 달려 있기 때문이다.

## 비평

### 화면 너머의 검증

결제 예시의 핵심 버그는 화면의 80달러와 기록된 100달러의 차이다.[^product]
화면만 따라가는 테스트로는 잡기 어려운 결함이라 내부
기록까지 확인한다는 점이 설득력 있는 장면이다.
다만 예시는 제품을 설명하려고 만든 것이어서, 외부 결제 서비스처럼 내부 기록을
읽기 어려운 시스템에서도 같은 확인이 되는지는 보여 주지 않는다.


### 병합을 막지 않는 결과

영상은 병합 전에 결과를 알려 준다고 말한다.
문서를 보면 Verify는 check run이나 commit status를 남기지 않아,
실패했거나 끝나지 않은 실행도 병합을 막지 않는다.[^pr]
발견을 기각하거나 버그가 아니라고 표시하는 기능도 없다.[^results]
댓글을 읽지 않으면 버그가 그대로 병합될 수 있으므로,
관문으로 쓰려면 팀이 별도 절차를 만들어야 한다.

### 정확도 근거의 부재

시연은 버그를 하나 찾는 장면을 보여 주지만,
놓치는 비율과 잘못 보고하는 비율은 영상과 발표 글에 나오지 않는다.[^blog]
QA 엔지니어처럼 실행한다는 비유를 평가하려면 알려진 버그를 얼마나 재현하는지,
같은 변경을 다시 돌렸을 때 결과가 얼마나 같은지가 필요하다.
예시 앱도 시연자가 직접 만든 것이라
복잡한 기존 codebase에서의 동작은 알 수 없다.

### 환경 구성에 따르는 노출

영상은 평소 앱이 쓰는 환경 변수와 secret을 넣으라고 말한다.
문서는 테스트 에이전트가 실행 중에 이 값을 읽을 수 있으므로
테스트 계정과 운영용이 아닌 값만 쓰라고 경고한다.[^setup]
text 증거의 값은 가려지지만 8자 미만은 대상이 아니고,
화면 캡처와 녹화는 가려지지 않는다.[^results]
pull request가 startup script를 바꿀 수 있으므로,
신뢰하지 않는 코드를 돌리는 환경에는 secret을 두지 말라고도 적혀 있다.[^setup]
시연의 한 문장만 따라 운영 secret을 넣지 않도록 주의가 필요하다.

## 인사이트

### journey 목록의 관리 비용

에이전트가 journey를 제안해 주면 작성 비용은 줄지만,
의도한 동작이 바뀔 때마다 목록을 고치는 일은 남는다.
문서는 의도적으로 바꾼 동작을 기대하는 scenario는
수정하거나 지우라고 안내한다.[^results]
저장한 scenario는 이후 실행에서 모두 다시 돌기 때문에
오래된 항목이 쌓이면 시간과 비용이 함께 늘어난다.[^pr]
핵심 흐름 몇 개에 담당자를 두고 시작하는 편이 관리하기 쉽다.

### 테스트 데이터가 결과를 가른다

Blockers의 흔한 원인은 자격 증명과 테스트 데이터의 부족이다.[^trouble]
startup script에서 계정과 데이터를 재현 가능하게 만드는
작업이 도구 도입의 실제 일감이 된다.
이 작업은 Verify를 쓰지 않더라도 사람의 QA와 E2E 테스트에 그대로 도움이 된다.

### 도입 전 확인할 지표

먼저 최근에 되돌린 pull request 몇 건을 다시 돌려,
당시의 버그를 찾는지 보면 팀 codebase에서의 값을 가늠할 수 있다.
문서의 환경 시험 기능은 최근 pull request를 세 개까지 골라 실행한다.[^setup]
그다음에는 Bugs로 보고된 것 중 실제 결함의 비율,
Blockers와 Inconclusive의 비율, 실행당 비용을 함께 본다.
자동 실행의 commit 한도 때문에 마지막 commit이 검증되지 않았을
수 있으니 병합 직전의 tested commit도 확인해야 한다.[^pr]

---

[^product]: [CodeRabbit Verify | Agentic application testing and AI QA](https://www.coderabbit.ai/verify)

[^index]: [CodeRabbit Verify](https://docs.coderabbit.ai/verify/index)

[^setup]: [Set up CodeRabbit Verify](https://docs.coderabbit.ai/verify/setup)

[^pr]: [Test pull requests with CodeRabbit Verify](https://docs.coderabbit.ai/verify/pull-requests)

[^results]: [Verify results and bugs](https://docs.coderabbit.ai/verify/results)

[^trouble]: [Troubleshoot CodeRabbit Verify](https://docs.coderabbit.ai/verify/troubleshooting)

[^blog]: [Introducing CodeRabbit Verify: Agentic application testing and AI quality assurance](https://www.coderabbit.ai/blog/introducing-coderabbit-verify)
