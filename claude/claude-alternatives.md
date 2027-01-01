# Claude 대안 추천 글타래

Ask HN: [Good alternatives to Claude?](https://news.ycombinator.com/item?id=51139409)

GN 토론: <https://news.hada.io/topic?id=40120>

## 요약

HN의 한 사용자는 최근 일들 때문에 Claude를 그만 쓰려 한다며 대안을 묻는다.
Opus 5.5는 출시 후 한두 달은 좋았지만 지금은 안전이나 개선을
이유로 요청하지 않은 변경을 하고 알려 주지 않는다고 말한다.
최근의 개인정보 침해도 이유로 든다.
GPT-6.3 Astra는 쓸 만하나 Opus 5.5만 못하고,
Gemini 4 Neon이 가장 나아 보인다며 다른 선택지를 물었다.

| 갈래              | 추천된 선택지                                         |
| ----------------- | ----------------------------------------------------- |
| 상용 model        | Gemini 4 Neon, GPT-6.3 Astra, Grok 5, Mistral         |
| open-weight API   | DeepSeek V4.1 Flash, GLM-5.4, Kimi, OpenRouter로 접속 |
| 직접 운영         | NemoChonk Nano, Qwen4-35B, Gemma 4                    |
| harness           | Pi, OpenCode, Antigravity CLI, Codex                  |
| model을 쓰지 않기 | 자신의 기술로 직접 작업                               |

## 분석

### model보다 harness를 바꾸라는 조언

가장 큰 가지에서 demosthanos는 Claude를 버리는 것보다 한 공급자에 묶이지 않는
것이 교훈이라며, Claude Code를 대신할 도구를 찾으라고 권한다.[^demosthanos]
어느 model이든 거절하면 바꾸고, 다시 돌아올 수 있게 두라는 뜻이다.
zrn900은 개인정보 침해가 회사 전체의 위험이라며
이 조언이 매우 나쁘다고 반박한다.[^zrn900]

### 섞어 쓰는 구성

FistfulOfHaws는 OpenRouter와 OpenCode에서 Sol을 주 agent로, DeepSeek Flash를
subagent로 써 Opus보다 훨씬 적게 지출한다고 한다.[^FistfulOfHaws]
porphyra는 Neon을 review와 아이디어에, Astra를 구현에 나눠 맡긴다.[^porphyra]

### 계정이라는 또 다른 의존

Google model을 추천하는 답에는 계정 위험이 따라붙었다.
crooked-v는 LLM 이용 위반 판정이
email 계정까지 번질까 봐 믿기 어렵다고 말한다.[^crooked-v]

## 비평

### 비교의 조건이 없다

답마다 작업 종류, 사용량, 예산이 다르고 대부분 밝히지 않는다.
lukasschwab은 무엇이 중요하고
Astra에 무엇이 부족한지 먼저 설명하라고 묻는다.[^lukasschwab]
이 답이 없으면 “더 낫다”는 평은 옮겨 쓰기 어렵다.

### 불만의 원인과 대안의 검증

요청하지 않은 변경이 불만이라면 확인할 것은
점수가 아니라 대안이 같은 행동을 하지 않는지다.
추천 대부분은 생산성과 가격을 말하고, 변경 범위를
지키는지나 data를 어떻게 다루는지는 거의 비교하지 않는다.

### 표본의 치우침

drooby는 이런 글이 첫 화면에 오르는 것이
자연스러운 traffic 같지 않다고 의심한다.[^drooby]
ajross는 HN의 분위기가 바깥 사용자를
대표하지 않는 echo chamber라고 본다.[^ajross]
어느 쪽도 근거를 제시하지 않았지만,
이 글타래의 비율을 시장의 이동으로 읽을 수는 없다.

## 인사이트

### 전환 비용은 model 밖에 쌓인다

지침 파일, skill, 권한 설정,
session 기록이 한 도구에 묶이면 model이 같아도 옮기기 어렵다.
이들을 도구에 중립적인 파일로 두는 것이 대안을 고르기 전에 할 일이다.

### 대안은 비상용으로도 돌려 둬야 한다

필요해진 날에 처음 설정하면 권한, 결제, 지침 호환 문제를 한꺼번에 겪는다.
두 번째 공급자를 작은 작업에 평소에도 써 두면 전환이 설정 변경 수준이 된다.

### 자기 작업으로 만든 평가

추천은 후보를 줄이는 데만 쓰고, 자주 하는 작업 몇 개를 같은
지시로 시켜 요청 범위 밖의 변경, 비용, 실패를 기록해 비교한다.
불만이 생긴 항목이 평가 항목이 되어야 한다.

---

[^demosthanos]: <https://news.ycombinator.com/item?id=51141534>

[^zrn900]: <https://news.ycombinator.com/item?id=51141619>

[^FistfulOfHaws]: <https://news.ycombinator.com/item?id=51141209>

[^porphyra]: <https://news.ycombinator.com/item?id=51140366>

[^crooked-v]: <https://news.ycombinator.com/item?id=51140911>

[^lukasschwab]: <https://news.ycombinator.com/item?id=51139887>

[^drooby]: <https://news.ycombinator.com/item?id=51140560>

[^ajross]: <https://news.ycombinator.com/item?id=51141336>
