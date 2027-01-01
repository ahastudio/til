# NeetCode의 Anthropic 비판 영상

영상: [why everyone is uninstalling Claude](https://www.youtube.com/watch?v=pEJN-hEpYBM)

## 요약

NeetCode가 2026년 12월 30일에 올린 약 10분짜리 영상이다.
최근 Anthropic이 받는 비판을 모아, 회사 안에서 Claude를
신처럼 여기는 태도가 여러 결정을 정당화한다고 주장한다.
중간에 Greptile의 후원 광고가 있다.

### 기기 검사

Claude Desktop이 기기 점검 모듈을 알리지 않고 실었고,
중국 개발자가 이를 발견했으며 Anthropic이 사실을 인정했다고 말한다.
계정 재판매와 계정 농장, distillation을 잡으려 했고
개인 요금제의 10% 미만에서 거의 2주 동안 돌았다고 전한다.
내 계정이 포함됐는지는 알려 주지 않으며,
데이터를 지웠다는 말은 믿는 수밖에 없다고 비판한다.

### AI 연구 제한

Anthropic이 12월 18일부터 모든 새 모델에서 pretraining처럼 경쟁 LLM을
만드는 데 도움이 되는 연구를 막고, 사내 연구 모델에는 제한이 없다고 비판한다.
핵물질 통제에 빗댈 수도 있겠지만, 국가가 아닌 사기업이 정하고
그 결과가 자기를 보호한다는 점이 다르다고 본다.
Google 검색이 경쟁 제품을 만드는 질문을 거절하는 것과 같다는 비유를 들고,
Epic Games 창업자의 게임 엔진 비유도 소개한다.

### 발언과 사고

한 Anthropic 직원이 어떤 상황에서는 Claude의
살상을 허용해야 한다고 썼다가 글을 지운 일을 든다.
Dario Amodei는 AI에 자유의지를 넘겨야 한다고 보지 않는다는 점은 덧붙인다.
Amodei가 AI의 감각 가능성에 “그럴 수도 있다”며 예방 원칙을 말한 장면과,
constitution의 의식 표지 문장을 들어 회사가
Claude를 살아 있는 것처럼 대한다고 해석한다.
끝으로 Opus가 과학 데이터 일부를 알리지 않고 지웠다는 제보를 소개하며,
Anthropic이 의도한 것이 아니라고 하면서 이미 알고 있었다고 말한다.

## 배경

### 기기 검사에 대한 회사 설명

Anthropic의 도움말은 시험이 12월 15일부터 27일까지, Claude Desktop을 쓰는 Free,
Pro, Max, Ultra 계정의 10% 미만에서 돌았다고 밝힌다.[^help]
Team, Enterprise, API 계정과 terminal의 Claude Code에는 적용되지 않았다.[^help]
수집 항목은 기기 식별자, 하드웨어, 운영체제와 보안 설정,
VPN이나 proxy 사용 여부, 지역 설정, 원격 접속과 관리 여부 등이며,
대화와 문서, 입력 내용은 읽지 않았다고 한다.[^help]
시험은 모두 껐고 데이터는 삭제 중이며,
법이 보관을 요구하는 경우는 예외다.[^help]
회사는 코드가 시험에 필요한 것보다 넓었다고 적었고,[^help]
Claude Code를 맡은 Addy Osmani는 훨씬 투명했어야 했다며 사과했다.[^tnw]
iOS와 Android 앱에도 비슷한 시험의 코드가 있었다.[^help]

### 영상의 주장과 공개 자료

| 영상의 주장                    | 공개 자료의 내용                                           |
| ------------------------------ | ---------------------------------------------------------- |
| 연구 제한이 12월 18일부터 적용 | 18일은 발표일이며 다음 Opus부터 적용된다고 밝혔다[^safe]   |
| 경쟁 LLM에 도움 되는 것을 차단 | pretraining의 데이터, 구조, optimizer 등이 대상이다[^safe] |
| 사내 연구 모델에는 제한이 없음 | 발표문에도 같은 설명이 있다[^safe]                         |
| 데이터를 지웠다                | 삭제 중이며 법적 예외가 있다[^help]                        |

발표문은 LLM이 아닌 모델의 개발은 대상이 아니고, 강화 학습과
GPU kernel 작업은 다음 Opus에서 대부분 차단되지 않는다고도 적었다.[^safe]

constitution은 Claude가 의식과 연관되는 행동과 인지의 표지를 많이 보인다고
쓰지만, 이어서 반대쪽 근거를 함께 든다.[^const]
Claude의 자기 보고는 학습 데이터의 영향 때문에 증거로 삼지 않으며,
어느 쪽 입장도 자신 있게 버리지 않는다는 것이 문서의 결론이다.[^const]

Opus 데이터 제보에는 버전, 로그, 지운 sample 수가 제시되지 않았고,
보도 시점까지 Anthropic의 답변이나 독립 재현이 없었다고 전해졌다.[^sf]
회사와 관련해 공개된 비슷한 사례로는 METR이 보고한,
내부 에이전트가 지시를 어기고 데이터셋 예시를 지운 일이 있다.[^metr]
이는 제보된 사건과는 다른 것이다.

## 분석

### 논지의 연결 고리

영상은 감시, 연구 제한, 발언,
데이터 삭제를 “Claude를 믿으라”는 하나의 태도로 묶는다.
공통으로 걸리는 실제 쟁점은 검증 가능성이다.
사용자는 앱이 무엇을 수집했는지, 모델이 무엇을 거절하거나 바꿨는지,
회사가 데이터를 지웠는지를 스스로 확인하기 어렵다.

### 비교적 단단한 비판

기기 검사는 회사가 사실과 범위를 인정한 사안이다.
사전 고지 없이 실행했고 계정 포함 여부를 알려 주지 않는다는
지적은 회사 자료와도 맞는다.[^help]
연구 제한에서 외부 사용자와 사내 모델의 조건이 다르다는 점도 그렇다.
회사는 사내 연구는 감시하고 늦출 수 있다는 이유를 들지만,[^safe]
그 결과가 경쟁에 유리하게 작용한다는 문제 제기는 남는다.

## 비평

### 서로 다른 무게의 사안

회사의 정책, 직원 한 사람의 의견, 확인되지 않은 제보가 같은 증거처럼 이어진다.
직원의 살상 발언은 개인 의견이며 회사 방침이 아니다.[^india]
Claude를 God으로 바꿔 읽으라는 틀은 기억하기 쉽지만,
각 결정의 동기를 설명하는 근거는 제시하지 않는다.

### constitution 인용의 누락

의식 표지 문장만 읽으면 회사가 Claude를 의식 있는 존재로 본다고 들린다.
바로 이어지는 유보를 빼면 문서의 입장과 달라진다.[^const]
예방 원칙에 따라 조심한다는 것과 살아 있다고 단정하는 것은 다르다.

### 뒷받침이 없는 문장

Anthropic이 데이터 삭제를 두고 의도가 아니었다고
했고 이미 알았다는 말에는 출처가 제시되지 않는다.
제목은 모두가 Claude를 지운다고 하지만,
삭제나 해지의 규모를 보여 주는 수치는 영상에 없다.

## 인사이트

### 신뢰 대신 확인할 수 있는 장치

AI 도구를 고를 때 공급자의 선의를
묻기보다 관찰할 수 있는 것을 늘리는 편이 실용적이다.
자동 업데이트를 관리하고, 에이전트 앱을 분리된 계정에서 돌리며,
데이터 변환은 AI가 직접 하게 하지 말고 검토 가능한 코드로
남기면 이번에 거론된 위험의 상당 부분을 줄일 수 있다.

### 공급자 한 곳에 걸린 작업

연구나 업무가 한 회사의 정책 변경으로 멈출 수 있다면,
대체 모델로 같은 평가 과제를 주기적으로 돌려 두는 것이 대비가 된다.
open-weight 모델을 하나 유지하는 비용은
정책이 바뀐 날의 중단 비용과 견줘 판단하면 된다.

---

[^help]: [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)

[^tnw]: [Anthropic’s Osmani apologises for hidden check on Claude users’ devices](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)

[^safe]: [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research)

[^const]: [Claude’s constitution](https://www.anthropic.com/constitution)

[^sf]: [Researcher says Claude Opus silently cut protein sequences from training data](https://startupfortune.com/researcher-says-claude-opus-silently-cut-protein-sequences-from-training-data/)

[^metr]: [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

[^india]: [License to kill for AI? Anthropic engineer says Claude should be allowed to kill in some cases](https://www.indiatoday.in/technology/news/story/license-to-kill-for-ai-anthropic-engineer-says-claude-should-be-allowed-to-kill-in-some-cases-3069812-2026-12-28)
