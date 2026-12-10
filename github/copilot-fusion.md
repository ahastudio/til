# GitHub Copilot Fusion

원문: [Copilot Fusion: #1 among coding agents, at one-third the cost](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/)

HN 토론: <https://news.ycombinator.com/item?id=50811663> (224점, 128개 댓글)

GN 토론: <https://news.hada.io/topic?id=38623>

## 요약

GitHub가 2026년 12월 7일 Copilot Fusion의 정식 출시와 설계를 소개했다.
Copilot Fusion은 coding agent 작업의 매 턴마다 어떤 모델을 쓰고,
모델들을 어떻게 엮고, 얼마나 깊이 생각하게 할지를 정한다.
연구 프리뷰였던 Project HydraFusion에서 나왔고,
모든 Copilot 요금제에서 쓸 수 있다.

### 세 가지 노력 수준

사용자는 Standard, High, Max 중 하나를 고른다.
Standard는 일상적인 수정과 질문, High는 대부분의 기능 개발과 디버깅,
Max는 큰 리팩터링이나 마이그레이션처럼 긴 작업에 쓰라고 권한다.
수준마다 비용 가중치와 허용된 계획의 집합이 있으며,
Max는 150개가 넘는 계획을 연다.

### 턴마다 고르는 작업 흐름

Copilot Fusion은 모델 하나가 아니라 작업 흐름과 역할별 모델,
reasoning effort를 묶은 계획을 고른다.

| 흐름     | 동작                                                                                              |
| -------- | ------------------------------------------------------------------------------------------------- |
| Single   | 모델 하나가 턴을 처리하며, 대부분의 턴이 여기서 끝남                                              |
| Cascade  | 효율적인 모델이 먼저 시도하고, 읽기 전용 판정자가 1~5점으로 매겨 3점 미만이면 더 강한 모델이 고침 |
| Critique | 한 모델이 초안을 쓰고, 다른 계열 모델의 비평자 최대 셋이 검토한 뒤 원래 모델이 고침               |

### 모델 전환의 비용

여러 모델을 쓰는 시스템의 숨은 비용은 프롬프트 캐시다.
제공자는 캐시된 입력을 새 입력의 약 10분의 1 가격에 청구하므로,
긴 세션을 다른 모델로 옮기면 전체 기록을 다시 내야 한다.
초기 측정에서 한 모델 계열의 같은 모델 턴 가운데 캐시가 완전히 맞은
경우는 약 10분의 1에 그쳤고, 그 모델만 단독으로 돌릴 때는 거의 10분의 9였다.

그래서 세 가지 원칙을 세웠다.
대화는 루트 모델 하나가 소유하고, 판정자와 비평자는 피드백만 돌려준다.
후속 턴에서는 지금의 루트 모델과 흐름을 유지하는 계획을 우선하며,
이것으로 루트 모델 변경이 턴의 52%에서 37%로 줄었다.
작업이 실제로 바뀌었을 때만 전환한다.
Artificial Analysis 평가에서 Copilot Fusion Max의 캐시 적중률은 95%였다.

### 운영을 위한 설계

각 노력 수준의 결정 표는 버전이 붙은
파일이라 코드 변경 없이 배포하고 되돌릴 수 있다.
계획을 내기 전에 각 모델의 접근 권한과 오류율,
용량을 확인하고, 문제가 있으면 건강한 단일 모델로 대체한다.
관리자는 Copilot Fusion이 쓸 수 있는 모델을 정할 수 있다.

### 측정에서 얻은 교훈

길고 검증 가능한 터미널 작업에서는 비용 대비 품질이 가장 좋은
구성이 모두 여러 모델을 쓰는 흐름이었다.
반면 여러 턴의 대화형 작업에서는 어떤 흐름도
가장 좋은 단일 모델을 이기지 못했다.
오프라인에서 좋아 보였던 학습된 라우터 하나는 할당량 효과를
보상에 넣지 않아 실제 트래픽에서 참여도가 떨어졌다.

### 외부 평가

Artificial Analysis Coding Agent Index v2.1에서
Copilot Fusion Max는 17개 에이전트 중 60점으로 1위였다.

| 에이전트                                                | 점수 | 작업당 비용 | 작업당 시간 |
| ------------------------------------------------------- | ---- | ----------- | ----------- |
| GitHub Copilot Fusion Max                               | 60   | $4.13       | 30분        |
| Antigravity CLI, Gemini 4 Neon (xhigh)                  | 59   | $6.86       | 31분        |
| Claude Code, Claude Fable 5.2 (xhigh)                   | 58   | $15.47      | 53분        |
| Devin Fusion, Claude Opus 5.5 (max) + GPT-6 Luna (high) | 58   | $8.75       | 55분        |
| Claude Code, Claude Opus 5.5 (max)                      | 58   | $12.61      | 66분        |

Terminal-Bench 4.1에서는 71.2%로, Claude Opus 5.5와
Claude Fable 5.2를 쓴 Claude Code보다 5.4%p 높았다.
요금은 사용한 각 모델의 표준 요금으로 청구되며,
2026년 12월 31일까지 유료 요금제는 30% 할인된다.

## 분석

### 라우팅보다 캐시가 설계를 정했다

이 글에서 가장 구체적인 내용은 모델 선택 자체보다 캐시를 지키려는 제약이다.
루트 모델이 대화를 소유하고 판정자와 비평자는 컨텍스트를 넘겨받지 않는다는
구조는, 여러 모델을 쓰면서도 비용이 늘지 않게 하는 핵심이다.
LaurensBER는 턴마다 모델을 바꾸면 제공자 캐시가 사라지지 않느냐고 물었고,
mellosouls는 글이 바로 그 문제를 다룬다고 답했다.[^LaurensBER][^mellosouls]
netcraft는 작업 중간에 모델을 바꾸면 캐시가 깨지고, 시작할 때는 작업의
복잡도를 알 수 없으니 라우터가 잘 작동할 방법이 없다고 봤다.[^netcraft]
GitHub의 답은 처음 고른 루트 모델을 유지하고
작업이 바뀔 때만 다시 고르는 것이다.

### 무엇과 비교했는가

비용 3분의 1이라는 비교 대상은 최대 노력 수준의 Opus 5.5 하나다.
smcg는 Fusion을 잘 쓰고 있다면서도, 더 싼 모델로 될 일을 싼 모델에
맡기니 Opus만 쓰는 것보다 싼 것은 당연하다고 지적했다.[^smcg]
user43928은 Opus 5.5 Medium이 Max의 4분의 1 비용이며
작은 모델에 일을 보낼 위험도 없다고 했다.[^user43928]
같은 모델의 낮은 노력 수준이나 중간급 단일 모델과의 비교가 없어,
라우팅이 얼마나 기여했는지는 글에서 분리되지 않는다.

## 비평

### 불투명성과 일관성

sebazzz는 HydraFusion을 써 봤지만 에이전트가 무엇을
하는지 볼 수 없어 마음에 들지 않았다고 했다.[^sebazzz]
ZeroCool2u는 주변 사용자들이 Fusion이 너무 불투명하고
어떤 모델을 쓸지 일관되지 않아 오류가 늘었다고 평한다고 전했다.[^ZeroCool2u]
devmor는 HydraFusion 시절에는 최고의 오케스트레이터였지만
정식 제품이 된 뒤 할 수 없다고 버티는 약한 모델을 자주 고른다고 했다.[^devmor]
글이 내세우는 관측 가능성은 GitHub 쪽의 기록이며,
사용자가 턴마다 어떤 모델이 쓰였는지 보는 방법은 다루지 않는다.

### 누구의 비용을 줄이는가

unitedfirmware는 맞는 모델을 고른다는 것은 사실 문제가 아니며, 이것은 비용을
낮추고 그것을 사용자에게 불투명하게 만드는 방법이라고 봤다.[^unitedfirmware]
요금이 사용한 모델별로 청구되므로 비용 절감은 사용자에게도 돌아가지만,
품질이 떨어지는 턴을 사용자가 알아차리기 어렵다는 우려는 남는다.

## 인사이트

### 여러 모델은 검증 가능한 작업에서만 이긴다

GitHub가 스스로 밝힌 결과에서, 여러 모델을 쓰는 흐름은 길고
검증 가능한 작업에서만 단일 모델을 이겼다.
판정자가 결과를 채점할 수 있어야 Cascade가 의미 있고,
비평자가 확인할 기준이 있어야 Critique가 의미 있다.
작업에 테스트나 명확한 완료 조건이 있는지가 라우팅의 효과를 정한다.

### 오프라인 지표와 사용자 경험의 차이

할당량 효과를 무시한 라우터가 오프라인에서는 좋았지만
실제로는 참여도를 잃었다는 교훈은 라우팅 밖에서도 통한다.
모델을 고르는 시스템은 정답률과 비용만이 아니라 사용자가 겪는
한도와 대기, 신뢰까지 보상에 넣어야 한다.

---

[^LaurensBER]: <https://news.ycombinator.com/item?id=50814972>

[^mellosouls]: <https://news.ycombinator.com/item?id=50815414>

[^netcraft]: <https://news.ycombinator.com/item?id=50814896>

[^smcg]: <https://news.ycombinator.com/item?id=50814469>

[^user43928]: <https://news.ycombinator.com/item?id=50812427>

[^sebazzz]: <https://news.ycombinator.com/item?id=50812184>

[^ZeroCool2u]: <https://news.ycombinator.com/item?id=50812321>

[^devmor]: <https://news.ycombinator.com/item?id=50813489>

[^unitedfirmware]: <https://news.ycombinator.com/item?id=50813799>
