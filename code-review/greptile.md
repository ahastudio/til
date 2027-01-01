# Greptile AI 코드 검증 도구

<https://www.greptile.com/>

HN 토론: <https://news.ycombinator.com/item?id=48571851> (60점, 11개 댓글)

## 소개

Greptile은 pull request를 검토하고, 실행해 보고, 보안을 점검하는 서비스다.
제조사는 이 셋을 묶어 코드 검증(code validation)이라고 부른다.
AI가 코드를 쓰는 일이 빨라지면서 검증이 병목이 되었다는 것이 회사의 주장이다.
회사는 22,000개가 넘는 팀이 사용하고,
GitHub pull request의 2%를 매일 검토한다고 말한다.
저작권 표기의 법인명은 Tabnam, Inc.다.

도입은 코드 저장소 연결, pull request 검토, 자동 승인의 세 단계다.
GitHub, GitLab, Bitbucket에서 동작하며 자체 호스팅 팀에는 Perforce도 지원한다.
마지막 단계는 선택 사항으로, 문제가 없고
정해 둔 위험 한도 안에 있는 pull request를 Greptile이 승인한다.
나머지는 팀의 기존 리뷰 절차를 거친다.

## 주요 기능

### 코드 리뷰

Greptile은 저장소의 파일, 함수, 의존 관계를 그래프로 만들고,
여러 에이전트가 병렬로 변경을 살펴 diff 바깥의 영향까지 평가한다.[^agent]
코드와 함께 ticket, 문서, 팀 규칙을 읽어 변경이
제품의 원래 의도를 깨는지 판단한다고 설명한다.
다른 엔지니어의 리뷰 댓글에서 팀의 코딩 기준을 학습하는 기능도 있다.
리뷰에는 0~5점의 신뢰 점수, 순서도, 변경 요약,
코딩 에이전트로 보내는 수정 버튼이 함께 달린다.[^agent]

2026년 12월 23일에 발표한 v6는 강점과 약점이 다른 여러 프런티어 모델을
조합해, 한 모델이 놓치는 버그를 잡는다.[^v6]
발표 시점에는 일부 고객에게 적용되었고,
이후 몇 주에 걸쳐 전체에 배포한다고 밝혔다.[^v6]
리뷰의 단계마다 모델을 달리 골라, 어려운 판단은 프런티어 모델에 맡기고
속도가 필요한 일은 작은 모델에 맡긴다.

### 실행 검증과 보안

TREX는 pull request의 branch를 sandbox에서 실행한다.
필요한 서비스와 mock을 띄우고 화면을 직접 조작한 뒤,
로그와 화면 캡처, trace를 pull request에 남긴다.[^trex]
회사는 TREX를 더하면 리뷰만 할 때보다 버그를 약 20% 더 잡는다고 말한다.[^trex]

보안 쪽은 세 가지로 나뉜다.
Guard는 저장소별로 만든 위협 모델에 비추어 일상적인 변경을 점검하고,
Citadel은 인증이나 암호화처럼 위험이 큰 변경을 맡으며,
Radar는 매일 의존 패키지를 살펴 실제로 도달 가능한 취약점을 알린다.[^sec-review]

### 다른 도구와의 연결

Greptile은 코드를 작성한 도구와 분리된 검토자라는 점을 앞세운다.
지적 사항은 Fix in your IDE, MCP 서버,
Claude Code plugin을 통해 코딩 에이전트에게 넘길 수 있다.
`/greploop`은 신뢰 점수가 5점 만점이 되고
미해결 댓글이 없을 때까지 에이전트가 수정을 반복하게 한다.[^independence]

## 가격과 배포

요금은 credit 단위이며 1 credit은 $1다.[^pricing]

| 항목        | credit | 비고                       |
| ----------- | ------ | -------------------------- |
| Lite 리뷰   | 0.25   | Pro는 Auto 모드에서만 적용 |
| Base 리뷰   | 1      | 기본 단계                  |
| Plus 리뷰   | 3      | 더 오래 검토               |
| Apex 리뷰   | 10     | 가장 높은 단계             |
| Auto 리뷰   | 약 1.5 | 단계를 자동 선택           |
| TREX, Guard | 각 3   | 리뷰와 별도 과금           |

Pro는 조직 전체가 credit을 나눠 쓰고 개발자 수 제한이 없다.[^pricing]
Core는 개발자 한 명에게 월 $100에 Lite 리뷰를 무제한 제공하고,
그 밖의 사용은 credit으로 낸다.[^pricing]
두 요금제 모두 2주 동안 유효한 100 credit을 무료로 준다.[^pricing]
조건을 갖춘 비상업 오픈소스 프로젝트는 무료이고,
초기 startup에는 할인이 있다.[^pricing]

Enterprise 고객은 Docker Compose나 Kubernetes로 자체 호스팅할 수 있고,
사용할 모델 endpoint를 직접 고른다.
사설 cloud, 사내 데이터센터, 망을 분리한 환경을 지원한다.

## 코드와 데이터

Greptile Cloud는 고객 코드를 AWS의 암호화된 filesystem에 저장한다.[^security]
코드는 코드 저장소 쪽에서 접근 권한을 거둘 때까지 cache에 남고,
거두면 서버에서 삭제된다.[^security]
회사는 고객 데이터를 익명화하고
집계해 AI 모델의 학습과 개선에 쓸 수 있다고 밝힌다.[^security]
조직 관리자는 설정에서 이를 끌 수 있다.[^security]
회사는 SOC 2 Type II를 준수한다고 밝힌다.[^security]

## 성능 주장의 근거

Greptile은 성능 근거로 직접 만든 Validation Bench를 제시한다.
36개 오픈소스 저장소의 pull request 168건과 검증된 버그 1,046개로
구성되며, 그중 227개가 P0, P1 등급의 심각한 버그다.[^vb]
recall(재현율)은 이 227개 중 잡아낸 비율이고,
precision(정밀도)은 남긴 댓글 중 실제 버그를 짚은 비율이다.[^vb]

| 도구        | 설정             | recall | precision | F1    | 리뷰당 가격 |
| ----------- | ---------------- | ------ | --------- | ----- | ----------- |
| Greptile v6 | Apex             | 83.3%  | 81.5%     | 82.4% | $10         |
| Greptile v6 | Plus             | 76.2%  | 87.1%     | 81.3% | $3          |
| Claude Code | Opus 5.5, xhigh  | 72.5%  | 53.7%     | 61.7% | $2.94       |
| Greptile v6 | Base             | 69.8%  | 84.1%     | 76.3% | $1          |
| Codex       | Astra 6.3, xhigh | 69.6%  | 86.1%     | 77.0% | $2.68       |
| Codex       | Sol 6.2, xhigh   | 68.7%  | 83.5%     | 75.4% | $0.82       |
| Devin       | Normal           | 54.5%  | 95.9%     | 69.5% | $0.56       |
| Qodo        | CLI, Auto        | 27.0%  | 79.8%     | 40.4% | $1.52       |
| Copilot CLI | Sonnet 5.5       | 12.3%  | 73.2%     | 21.1% | $0.16       |
| CodeRabbit  | CLI, deep        | 11.9%  | 73.8%     | 20.5% | $1          |

표의 수치는 회사가 공개한 결과다.[^benchmarks]
pull request마다 최대 세 번 실행해 시도별로 따로 채점했다.[^vb]
정답에 없는 지적은 서로 다른 계열의 두 판정 모델이
모두 인정해야 precision에 반영된다.[^vb]

## 분석

### 작성자와 검토자의 분리

Greptile의 위치 선정은 코드를 쓴 도구가 그 코드를
검사해서는 안 된다는 생각에 기대고 있다.
팀이 코딩 에이전트를 바꾸더라도 검토 기준과 리뷰 이력은
한곳에 남는다는 것이 회사가 내세우는 가치다.
Claude Code와 Codex는 경쟁 상대이면서
Greptile의 지적을 받아 코드를 고치는 연결 대상이기도 하다.

### 리뷰에서 승인으로의 확장

제품의 범위는 댓글을 다는 도구에서 병합 여부를 가르는 관문으로 넓어졌다.
실행 검증은 읽어서는 보이지 않는 결함을, 보안 에이전트는 공격 관점을 맡고,
저위험 변경의 자동 승인은 사람이 보는 pull request의 수를 줄인다.
검증이 병목이라는 진단에서 보면, 댓글을 더 잘 다는 것만으로는
병목이 풀리지 않고 사람의 승인 단계까지 다뤄야 한다.

### 평가 도구를 직접 만드는 이유

회사는 자체 구축 대신 Greptile을 써야 하는 이유로 평가의 어려움을 든다.
새 모델이 나올 때마다 검토기를 다시 조정해야 하는데, 한 저장소에는
심각한 버그가 너무 적어 새 버전이 나아졌는지 알 수 없다는 것이다.
이 논리에서 팔리는 것은 모델 호출 자체보다 모델
조합을 계속 측정하고 바꾸는 운영이다.
Validation Bench와 2%의 pull request 데이터는 그 주장을 받치는 자산이다.

## 비평

### 가격대별 1위 주장의 범위

v6 발표는 Base, Plus, Apex가 각 가격대에서 recall이 가장 높다고 말한다.[^v6]
이 비교에는 Claude Sonnet 5.6과 Opus 5.6이 빠져 있다.
별도 문서의 결과를 보면 Opus 5.6 xhigh는 recall 82.53%에 $2.29, Sonnet 5.6
xhigh는 80.91%에 $1.57이고, Opus 5.6 high는 77.24%에 $1.23이다.[^claude56]
이 수치를 그대로 놓으면 Plus의 76.2%,
Base의 69.8%는 더 싼 설정에 뒤지고, Apex와의 차이는 1%p 안쪽이다.

제외 이유는 두 모델의 학습 마감이 2026년 10월이라 7월에서
10월 사이에 병합된 평가 대상을 학습했을 수 있다는 것이다.[^claude56]
타당한 우려이며, 실제로 학습했는지는 알 수 없다고 회사도 적었다.[^claude56]
평가에 쓴 v6 설정에서도 Greptile은 두 모델을 일부러 뺐다.[^vb]
두 모델의 precision은 63~80%로 Greptile보다 낮고, F1도 최고
72.61%여서 F1 우위는 이 수치를 넣어도 유지된다.[^claude56]
다만 recall 우위는 조건이 붙는 주장인데,
발표 글의 해당 문장에는 그 조건이 함께 적혀 있지 않다.

### 출제자와 응시자가 같은 평가

회사는 Greptile만 찾은 버그를 정답에서 빼고,
데이터와 채점기를 공개해 이의를 받는다.[^vb]
그러나 평가 대상 선정, 난이도 기준, 도구별 설정은 모두 회사가 정했다.
난이도 채점은 내부 기준표로 했고, 쉬운 쪽 약 30%는
모델이 쉽게 포화된다는 이유로 제외했다.[^vb]
도구 분포도 회사가 운영 환경에서 보는 pull request에 맞췄다.[^vb]
CodeRabbit, Qodo, Copilot, Devin의 결과는 외부 서비스 내부의 검색을
통제할 수 없어 오염되었을 수 있다고 회사가 밝혔다.[^reviewers]
CodeRabbit의 recall 11.9%처럼 차이가 매우 큰 값은
CLI와 호스팅 서비스의 구성 차이까지 감안해 읽어야 한다.

### 버그가 있는 pull request만 모은 표본

평가에는 심각한 버그를 들여온 pull request만 들어 있다.
회사는 무작위로 고른 pull request에는 심각한 결함이
훨씬 드물어 운영 환경의 precision이 다를 것이고, 결함 없는 변경에
잘못된 댓글을 얼마나 다는지는 측정할 수 없다고 적었다.[^vb]
자동 승인을 쓰려는 팀에 필요한 값은 통과시킨 변경 중에
결함이 남은 비율인데, 이 평가는 그 값을 주지 않는다.
가장 높은 Apex도 심각한 버그의 약 6분의 1을 놓쳤다.

### 근거가 함께 제시되지 않은 수치

TREX가 버그를 약 20% 더 잡는다는 수치에는
표본과 비교 조건이 붙어 있지 않다.[^trex]
보안 검토의 Guard 83.5%, Citadel 93.1%는 보고된 CVE가 있는
저장소로 만든 내부 benchmark의 값이다.[^sec-review]
Scale 사례의 100,000개 이상이라는 버그 수에는 어떤 지적을
버그로 셌는지가 적혀 있지 않다.[^scale]

## 인사이트

### 자동 승인의 판단 기준

Scale의 사례는 승인 범위를 좁게 시작한 예다.
약 650명의 엔지니어가 사용하지만 거의 모든 pull request는
여전히 사람이 보고, fixture나 log 한 줄처럼 단순하고
위험이 낮은 일부 변경만 Greptile의 승인으로 다음 release에 들어간다.[^scale]
도입 초기에는 성가시고 잡음이 많다는 반응이
있었다는 점도 함께 적혀 있다.[^scale]

자동 승인을 켤 때 볼 것은 recall 순위보다 팀 저장소에서의 미탐률이다.
처음에는 승인 권한 없이 댓글만 달게 하고, 승인 조건을
통과했을 변경에서 나중에 되돌린 건수를 세면 근거가 생긴다.
HN에서는 외부 의존성이 많은 프로젝트에서 실행 검증이
어떻게 동작하는지 묻는 댓글이 나왔다.[^ygouzerh]
S3나 secret manager, 외부 API에 기대는 저장소라면 TREX가
mock으로 대신한 부분이 승인 범위에서 빠지는지 먼저 확인할 만하다.

### 실행 권한이 넓어질수록 커지는 검토 대상

검토기가 코드를 실행하면 검토기 자체가 보안 검토 대상이 된다.
TREX 발표를 두고 HN에서는 누가 이를
뚫기까지 얼마나 걸리겠느냐는 반응이 나왔다.[^elzair]
pull request는 외부인이 내용을 정할 수 있는 입력이다.
오픈소스 저장소에 연결할 때는 sandbox의 network 접근과
주입하는 secret의 범위를 먼저 정해야 한다.

반대편에는 실행해 보는 방식의 효과를 말한 경험담도 있다.
한 HN 사용자는 sandbox 실행과 화면 확인이 에이전트가 복잡한 codebase를
고칠 때의 feedback loop에 있던 큰 구멍을 메운다고 적었다.[^deet]

### 사용량 과금과 리뷰 습관

리뷰 단계마다 가격이 다르면 팀은 어떤 변경을 깊게 볼지 예산으로 결정하게 된다.
2026년 4월의 HN 가격 논쟁에서는 오픈소스 기여자에게
사용료가 청구된 사례가 언급되었다.[^dnlzro]
같은 댓글은 경쟁 도구도 결국 비슷한 가격 변경을 할 것이라고 보았다.[^dnlzro]
push마다 리뷰를 돌리는 설정과 `/greploop` 같은 반복 수정은 사용량을
빠르게 늘리므로, 실행 조건과 반복 횟수에 상한을 두는 편이 안전하다.

---

[^agent]: [The code reviewer that catches real bugs](https://www.greptile.com/agent)

[^v6]: [Introducing Greptile v6](https://www.greptile.com/blog/greptile-v6)

[^trex]: [AI code review that runs your code](https://www.greptile.com/trex)

[^sec-review]: [Automate your security program](https://www.greptile.com/security-review)

[^independence]: [The independent code validator](https://www.greptile.com/independence)

[^pricing]: [Greptile Pricing](https://www.greptile.com/pricing)

[^security]: [Security Practices](https://www.greptile.com/security)

[^vb]: [Introducing Validation Bench v0.1](https://validationbench.com/#launch-post)

[^benchmarks]: [AI Code Review Benchmarks](https://www.greptile.com/benchmarks)

[^claude56]: [Validation Bench v0.1 · Claude 5.6](https://github.com/greptileai/validation-bench/blob/main/results/claude-5.6.md)

[^scale]: [Scale turned Greptile off for two days. Their engineers asked for it back.](https://www.greptile.com/customers/scale)

[^reviewers]: [How we ran each reviewer](https://github.com/greptileai/validation-bench/blob/main/REVIEWERS.md)

[^ygouzerh]: <https://news.ycombinator.com/item?id=48575213>

[^elzair]: <https://news.ycombinator.com/item?id=48574026>

[^deet]: <https://news.ycombinator.com/item?id=48574626>

[^dnlzro]: <https://news.ycombinator.com/item?id=47967883>
