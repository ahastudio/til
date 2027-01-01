# Pipecat과 실시간 AI software의 구성 요소

영상: [What Comes After Apps? The 5 Primitives of AI-Native Software — Deepgram’s Kwindla Kramer](https://www.youtube.com/watch?v=Qsw8ZwEOick)

## 요약

podcast `Latent Space`에서 Daily의 공동 창업자이자 Pipecat을
만든 Kwindla Hultman Kramer가 나눈 76분 대담이다.
Deepgram이 Daily를 인수한 직후에 녹화했고,
Kramer는 Deepgram의 Head of Open Source가 되었다.
Daily의 발표 글은 2026년 10월 29일 자이며, Pipecat의 open source와
vendor 중립을 유지하고 독립 Pipecat Foundation을 세운다고 밝힌다.[^acquisition]

### Daily와 Pipecat

Daily는 2016년 YC 겨울 batch로 WebRTC 기반의 음성·영상 기반 시설을 만들었다.
투자자 15명가량에게 설명했을 때 12명 정도가 video call을 쓰지 않겠다고
답했고, 수요는 COVID 직전부터 늘었다.
GPT-4가 긴 대화와 구조화한 data 처리를 함께 해내자 사람과
LLM의 대화에 같은 기반 시설을 쓰기 시작했다(8~22분).
Pipecat은 음성과 영상 입출력, tool 호출, model 사이의 context 공유를 엮는
실시간 AI 처리 graph이며 2024년에 open source로 공개되었다.
Kramer는 plugin이 200개, 기여자가 400명을 넘는다고 말한다.

### 음성 agent에서 중요한 세 가지

| 항목       | 내용                                                   |
| ---------- | ------------------------------------------------------ |
| latency    | 사람이 끼어 있는 음성 channel에서는 지연이 바로 드러남 |
| 정확도     | 긴 multi-turn 대화에서 지시 이행과 tool 호출이 나빠짐  |
| 자연스러움 | 끼어들기 처리처럼 상대가 알아들었다고 느끼게 하는 것   |

음성 입력은 아직 typing보다 덜 다듬어졌지만,
Kramer는 곧 음성이 첫 번째 입력이 되고 typing이 두 번째가 된다고 본다.

### 평가의 어려움

음성 agent 전체를 재는 공개 benchmark는 만들기 어렵다고 한다.
실제로는 model이 아니라 자기 simulation을 재게 되기 쉽기 때문이다.
대신 고객별로 사용 사례에 맞춘 내부 benchmark와 관측 도구를 만든다.
자신이 만든 공개 benchmark에서 상위 model은 점수가 포화하지만,
첫 답 token의 P95를 1,500ms 아래로 맞추면 후보가 크게 줄어든다고 말한다.
production 음성에서 GPT-4.1이 여전히 가장 많이 쓰이는
이유도 추론 model의 지연 때문이라고 설명한다(25~33분).

### 음성 loop를 막지 않는 구조

핵심 원칙은 빠른 음성 loop를 어떤 일로도 막지 않는 것이다.
음성 loop는 speech-to-speech model이든 전사·LLM·음성 생성의 연결이든 상관없다.
그 옆에서 큰 추론 model, 오래된 기업 system,
guardrail용 작은 분류 model이 비동기로 돌고, 이들이 context를 나누는
표준으로 Real-time Context Standard(RCS)를 공개적으로 만들고 있다(36~39분).

speech-to-speech model은 앞으로 중요해지겠지만,
지금은 지시 이행, tool 호출 정확도, latency, 비용, 관측 가능성,
유연성에서 여러 model을 엮은 pipeline보다 못하다고 평가한다.
큰 연구소의 `model 하나가 다 한다`는 방식과 model을 조합하는
system 공학 방식을 대비하며, 당분간 2~3년은 후자로 만들겠다고 말한다.

### 다섯 가지 구성 요소

Kramer가 앞으로의 software를 이룬다고 꼽은 것은 다음 다섯 가지다.

1. 모든 곳의 음성 입력
2. 늘 돌아가는 수많은 subagent(서브에이전트) 추론 loop
3. 매우 긴 context
4. 지속 학습(continual learning)
5. model이 즉석에서 만드는 generative UI

긴 context는 compute 한계 때문에 model만으로
풀리지 않아 개발자용 구성 요소가 필요하다고 본다(47~49분).
Claude Code를 처음 공개한 행사에서 `compacting` 동안 입력이 막히는 것을 보고,
음성 agent는 이미 1년 반 전부터 막지 않는 compaction을 해 왔다고 회상한다.

### 긴 대화와 연구소의 우선순위

연구소에 긴 multi-turn tool 호출이 부족하다고 거듭 말해 왔지만,
학습 data가 적고 연구소의 관심은 coding agent에 쏠려 있다고 말한다.
model을 학습시키느라 직접 써 볼 시간이 줄어드는 것도 원인으로 꼽는다.
그래서 음성 분야는 다른 분야보다 open-weight model을 많이 쓰며
Nemotron 3와 Gemma를 post-training 한다(26~27분, 58~62분).

### model의 세 갈래

| 방향                  | 설명                                              |
| --------------------- | ------------------------------------------------- |
| speech-to-speech      | 이해·생각·음성 출력을 한 model이 학습             |
| 중간 크기 open LLM    | 사고를 줄이고 긴 대화의 tool 호출을 post-training |
| audio 입력, text 출력 | 음성 이해만 end-to-end로 두고 음성 출력은 분리    |

Deepgram 연구팀은 두 번째 방향으로 PhoneLLM을 냈다.
PhoneLLM Alpha 1은 Nemotron 3 Nano 30B-A3B를
fine-tuning 한 BSD license의 open-weight model이다.[^phonellm]
발표 글은 GPT-5.6 Terra와 비슷한 성능에 94% 싸고
P95 첫 token 시간이 1,300ms 빠르다고 주장한다.[^phonellm]

### local 추론의 scheduling

DGX Spark 같은 unified memory 기기는 memory 대역폭이 병목이다.
지금 필요한 token과 몇 초 뒤에 필요한 token을 구분해 전사,
음성 loop 안팎의 LLM, 음성 생성을 배치해야 한다.
음성 생성은 CPU로 옮기고, 첫 음성을 위해 LLM의 첫 문장만 가장 빨리 만든 뒤
나머지는 말하는 속도에 맞춰 천천히 만들면 된다(63~67분).

### 마무리 제안

작은 audio model 학습은 소비자용 GPU나 cloud의 RTX 6000과
coding agent로 시작할 수 있을 만큼 문턱이 낮다고 권한다.
구급차가 지나가 말이 묻혔다면 잠시 기다렸다가 다시 말해 달라고
하는 식의 처리를 음성 제품의 과제로 든다.

## 분석

### 핵심 주장

실시간 software의 경쟁력은 가장 큰 model 하나가 아니라 역할이
다른 model을 막힘없이 엮는 system 공학에서 나온다는 것이다.
지연이라는 제약이 음성 분야에 비동기 compaction과
병렬 추론을 먼저 배우게 했다는 설명이 근거다.

### 표준과 생태계

Kramer는 Pipecat을 React의 Next.js 같은 사실상 표준에 빗대며,
RTVI와 RCS 같은 표준을 생태계와 함께 정하려 한다.
foundation은 경쟁사를 포함한 운영 위원회를
두어 인수 뒤에도 중립을 지키겠다는 장치다.

## 비평

### 이해관계

말하는 사람은 Pipecat의 창시자이자 Deepgram의 직원이고,
진행자는 Deepgram이 이 podcast를 후원한 적이 있다고 밝혔다.
Pipecat과 PhoneLLM에 대한 평가는 당사자의 평가로 읽어야 한다.

### 검증하기 어려운 수치

PhoneLLM의 비교는 자체 benchmark인 PhoneBench에 기대며
LLM 판정단이 점수를 매긴다.[^phonellm]
공개 benchmark가 해를 더 끼친다고 말한 자신의
지적이 자사 benchmark에도 적용되는지는 대담에서 다뤄지지 않는다.

### 음성 우선의 전망

음성이 첫 번째 입력이 된다는 전망은 조용한 장소, 공개된 공간의 사생활,
긴 글 편집처럼 말로 하기 어려운 상황을 거의 다루지 않는다.
진행자가 skill 호출의 오류율을 묻자 공학 문제라고만 답한다.

## 인사이트

### 응답 loop와 작업의 분리

음성이 아니어도 agent 도구에서 입력을 받는 loop와 오래 걸리는 작업을
나누면 compaction이나 tool 호출 중에도 사용자가 말을 걸거나 멈출 수 있다.
이 분리를 처음 설계에 넣는 편이 나중에 붙이는 것보다 쉽다.

### model 선택의 기준

평균 benchmark 점수보다 P95 첫 token 시간과 긴 대화의
tool 호출 정확도를 같이 재야 실제 사용에 맞는 model이 걸러진다.
`예약했습니다`라고 말하고 tool을 부르지 않는
경우를 평가 항목에 따로 두는 것이 도움이 된다.

---

[^acquisition]: [Deepgram Is Acquiring Daily and Establishing an Independent Pipecat Foundation](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation/)

[^phonellm]: [Announcing Pipecat PhoneLLM Alpha 1](https://www.daily.co/blog/announcing-pipecat-phonellm-alpha-1/)
