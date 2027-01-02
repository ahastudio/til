# Werner Vogels의 2027년 이후 기술 예측

원문: [Tech predictions for 2027 and beyond](https://www.allthingsdistributed.com/2026/11/tech-predictions-for-2027-and-beyond.html)

HN 토론: <https://news.ycombinator.com/item?id=50681878> (105점, 37개 댓글)

GN 토론: <https://news.hada.io/topic?id=40108>

## 요약

Amazon CTO인 Werner Vogels가 2026년 11월 24일에 쓴 연례 예측이다.
다섯 가지 흐름을 다룬다.

| 예측                   | 내용                                                     |
| ---------------------- | -------------------------------------------------------- |
| 생물학을 닮은 연산     | 저장과 연산을 한곳에서 하고 쓰면서 배우는 구조           |
| 스스로 방어하는 시스템 | 개발 전 단계와 운영 중에 agent가 계속 공격을 시험        |
| 비기능 요구사항인 주권 | data 위치, key 소유, model 선택을 배포마다 증명          |
| 과학자와 agent의 협업  | 2020년대 안에 지금은 관리만 하는 질병 하나의 치료법 발견 |
| 읽히는 마음            | 수술 없는 뇌-컴퓨터 interface가 일상에 진입              |

### 생물학을 닮은 연산

Cortical Labs의 CL1은 silicon chip 위에서 사람의
neuron 약 20만 개를 유지하며 25~30W로 작동한다.
neuromorphic chip과 agent의 기억 설계도 같은 방향으로,
중요한 기억을 강화하고 오래된 기록을 압축하고 버린다.
Vogels는 에너지 비용이 이 분야를 밀어붙일 것이라고 본다.

### 스스로 방어하는 시스템

취약점을 찾아 공격으로 만드는 비용이 급락했다는 것이 근거다.
Anthropic은 Claude Mythos Preview 1,000개를 OpenBSD에
투입해 2만 달러 미만으로 27년 된 TCP stack 결함을 찾았다고 밝혔고, Microsoft는
Linux kernel crash의 개념 증명이 성공 건당 평균 21.5분, 3.61달러였다고 보고했다.
Vogels는 agent가 설계 문서부터 pull request까지 검토하고, production 전에
환경 사본을 공격하며, 알려진 결함이 있으면 배포를 막게 될 것이라고 전망한다.

### 주권과 과학, 뇌 interface

주권은 비용처럼 설계 단계에서 절충하는 요구사항으로 다뤄야 한다고 한다.
모든 workload를 가장 제한적인 환경에 가두면 비용과 복원력을 잃으므로,
workload마다 필요한 수준을 정하라고 권한다.

과학에서는 agent가 후보를 수천 개 제안하고 순위를 매기며,
과학자가 방향을 정하고 결과를 검증하는 분업을 그린다.
뇌 interface에서는 뇌 바깥의 자기 신호로 타이핑 단어를
61% 정확도로 해독한 연구를 초기 증거로 든다.

## 분석

### 비용 곡선에 근거한 예측

다섯 전망 가운데 보안이 가장 구체적이다.
이미 측정된 건당 비용이 있고, 그 비용이 낮으면
공격자가 수천 번 시도하고 한 번만 성공해도 된다는 논리가 따라온다.
방어도 같은 비용으로 가능해지므로, 보안 전문가의 수가
아니라 agent를 운영하는 절차가 제약이 된다.

### 검증 가능성으로 옮겨 가는 요구

주권 전망의 핵심은 위치 자체보다 증명이다.
agent가 몇 분 만에 다른 region에 복제본을 만들거나 model을
바꿀 수 있으면, 사후 감사는 변화를 따라가지 못한다.
그래서 배포 pipeline이 규칙을 강제하고 증거를 남겨야 한다는 결론이 나온다.

## 비평

### 공급자의 위치

Vogels는 AWS를 운영하는 회사의 CTO이며, Autonomous Threat Analysis,
AWS Continuum, AWS European Sovereign Cloud를 해법의 예로 든다.
문제 진단이 타당해도 해법의 선택지는 이 글 바깥에서도 비교해야 한다.

### 증거의 거리

뇌 interface의 61% 정확도는 90시간 녹음한 타이핑 실험의 결과다.
생각을 자유롭게 읽는다는 증거가 아니며,
자기뇌파 scanner는 일상에서 쓰는 장비가 아니다.
질병 치료 전망은 병의 종류를 특정하지 않아 2030년에 맞고 틀림을 판정하기 어렵다.

### 자동 배포 차단의 전제

알려진 결함이 있으면 모두 배포를 막는다는
구상은 탐지 결과가 정확하다는 전제에 선다.
글은 agent의 오탐률과 차단이 쌓일 때의 우선순위를 다루지 않는다.

### 발견 뒤에 남는 일

Hacker News의 avantnova는 agent가 결함을 찾으면
일이 줄지 않고 옮겨 간다고 지적했다.[^avantnova]
누군가 오탐을 거르고 수정하고 수정 결과를 검토해야 하며, agent가 pull request를
먼저 읽으면 junior 개발자가 검토를 배울 기회가 줄지 않느냐는 물음도 덧붙였다.
iLoveOncall은 Amazon의 자동 code review 댓글 가운데 80%가량이
틀렸다고 주장했다.[^iLoveOncall]
익명 계정의 경험담이지만, 확인되면 배포 차단 구상의 비용을 크게 바꾼다.

### 지난 예측의 성적

torginus는 전년도 예측을 함께 봐야 한다며,
AI 동반자 예측은 맞지 않았다고 평가했다.[^torginus]
연례 예측은 새 전망과 함께 지난 전망의 결과를 확인하며 읽는 것이 낫다.

## 인사이트

### 공격 시험의 상시화

agent에게 배포 전 공격을 맡기려면 먼저 격리된 환경 사본과 공격 범위,
발견 항목을 처리하는 담당자가 있어야 한다.
도구보다 이 준비가 도입 속도를 정할 것이다.

### 예측을 읽는 기준

각 전망에 관측 가능한 지표를 붙이면 내년에 평가할 수 있다.
보안은 배포 전 agent 시험의 채택률,
주권은 배포 증적의 자동화 비율이 후보가 된다.

---

[^avantnova]: <https://news.ycombinator.com/item?id=50682035>

[^iLoveOncall]: <https://news.ycombinator.com/item?id=50682708>

[^torginus]: <https://news.ycombinator.com/item?id=50690348>
