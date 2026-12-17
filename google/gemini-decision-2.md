# Gemini Decision 2

원문: [Gemini Decision 2: A frontier decision model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

HN 토론: <https://news.ycombinator.com/item?id=50911482> (607점, 182개 댓글)

GN 토론: <https://news.hada.io/topic?id=39091>

## 요약

Google DeepMind의 Felix Yu와 Sarah McCarthy가 2026년 12월 15일에 쓴 글로,
의사결정 모델(decision model)의 새 버전 Gemini Decision 2를 소개한다.
의사결정 모델은 글을 한 글자씩 써 내려가는 생성 모델과 달리 텍스트,
이미지, 오디오, 영상, PDF 입력과 고정된 질문을
받아 각 선택지의 확률 점수를 한 번에 돌려준다.
하나의 공유 입력에 대해 예/아니오, 객관식,
루브릭 점수 질문 수백 개를 몇 밀리초 안에 물을 수 있다고 한다.

Google은 지난달 Gemini Decisions API를 내놓은 뒤 Google 안팎에서
300억 건 넘는 결정을 이 API로 처리했다고 밝힌다.
Decision 2는 Artificial Analysis Decision Index에서 79점으로 공동 1위이고,
이전 버전보다 13점 올랐으며, 종단 지연은 120~170ms로 줄었다고 한다.
가격은 입력 100만 토큰당 0.10달러, 출력 토큰은 0달러로 Decision 1과 같다.

### 개선된 영역

글은 다섯 가지를 꼽는다.
최대 256K 토큰의 계약서, PDF, 여러 차례의 에이전트 기록에 대한 장문 문서와
대화 평가, 클릭 전에 화면 상태를 확인하고 영상 프레임을 점수화하는
이미지와 영상 판단, AA-Omniscience-Decision과 MMLU-Pro 같은 지식 집약 과제의
빠른 채점과 질의 분류, 도구 호출 여부와 더 빠른 모델로의 분기 또는
심층 추론으로의 승격을 정하는 에이전트 라우팅, 검색과 RAG의 문서 재순위화다.
예시 코드는 `client.decisions.create(model="gemini-decision-2", ...)`로
영상 한 편에 대해 예/아니오(`noul` 유형), 선택(`choice`),
점수(`score`) 질문을 한 번의 호출로 보낸다.

### 내부 사례와 시작 방법

YouTube는 추천 시스템의 콘텐츠 품질 신호를 평가하는 데 Decisions API를 쓰고,
보정된 확률이 생성형 호출보다 빠르고 정확한 품질 신호를 준다고 한다.
Google Shopping 검색 팀은 10개가 넘는 품질 선호를 담은 긴 지시를
“이 제안이 구매자에게 좋은가”라는 하나의 결정으로 바꿨다.
외부 초기 사용자는 혼합 문서의 병렬 정책 및 분류 검사,
음성 통화의 품질과 규정 준수와 라우팅(음성을 텍스트로 바꾸는 별도 단계 없이),
이미지와 영상의 심각도 등급 매기기를 든다.
시작은 Google AI Studio의 API 키와 Decisions API Playground,
기업은 Gemini for business의 공개 미리보기다.
공유 입력은 질문이 몇 개든 요청당 한 번만 과금되고,
OpenRouter, LangChain, Vercel, LiteLLM, Pydantic AI,
Pipecat, LiveKit, OpenCode와 google-genai SDK에서 쓸 수 있다.

## 분석

### 생성 대신 점수를 매기는 이점

출력 토큰이 없으므로 생각 토큰의 변동 비용도
없다는 글의 설명이 비용 구조를 설명한다.
merlindru는 로봇, 컴퓨터 사용, 드라이브스루 봇처럼 닫힌 행동
집합을 가진 곳은 결정 모델이 자동화를 맡게 될 것이고
채팅형 언어 모델은 프로그래밍 같은 열린 과제에 맞는다고 썼다.[^merlindru]
arkaya-labs는 작은 LLM을 신뢰하기 어려운 곳에서 값싼 검증과
확인에 맞을 수 있다고 추측했다.[^arkaya]

### 문제 모양을 찾아야 한다

Alexander9는 결정 모델은 “결정 모델 모양의 문제”를 찾아야 쓸 수 있다고
하면서, Jev가 Qwen 3.5일 가능성이 높아 분포 밖 과제에서 성능이 좋지 않았지만
Google은 기초 역량에 집중해서 다르리라 기대한다고 했다.[^alexander9]
akoboldfrying은 이론상 일반 LLM에 줄 수 있는 어떤
프롬프트든 결정 모델 문제로 바꿀 수 있다고 반박했다.[^akobold]
jerrygoyal이 어떻게 쓰고 있느냐고 묻자 joker99는 보안 도구들이 내놓는
오탐과 나쁜 퍼지 매칭을 가려내는 데 쓴다고 답했다.[^jerrygoyal][^joker99]

### 실제 사용 사례의 편린

dgacmu는 동전의 종류와 연도를 알아보는 개인 과제에서 Google 모델만 잘하고,
Decision 2가 큰 데이터셋에서 연도와 종류 모두 약 93% 정확도를 냈지만
130개 후보를 한꺼번에 주었다고 했다.[^dgacmu]
kordlessagain은 100개 답을 주는 대신 스무고개처럼 범위를
좁혀 가는 질문을 하라고 조언했다.[^kordless]

## 비평

### 점수와 경쟁 비교는 자사와 제3자 지표다

“frontier”는 Artificial Analysis Decision Index에서 79점 공동 1위라는
근거이며, 글은 이 지수의 구성이나 상대 모델을 보여 주지 않는다.
robenheimer가 “frontier”의 정의를 물었고 seanhunter는 비용 대비 성능의
파레토 경계 위에 있는 모델이라고 답했다.[^robenheimer][^seanhunter]
13점 상승과 120~170ms는 이전 버전 대비 수치이고
경쟁 모델과의 지연 비교는 글에 없다.

### 가격과 가용성

Havoc는 점수가 좋아 보이지만 Jev의 두 배가 넘는 가격은
부담이라며, 결정 파이프라인 상당수는 코딩처럼 결정이
누적되는 일이 아니라 일회성 작업이라고 했다.[^havoc]
guiambros(Googler라고 밝힘)는 많은 회사가 값비싼 모델로 보내기 전에 결정 모델로
라우팅하므로 두 배 비용이 그 앞의 단계에서 상쇄될 수 있다고 답했다.[^guiambros]
aenis는 Vertex AI에 없다는 점을 지적했고
lemontheme도 같은 질문이라고 했다.[^aenis][^lemontheme]
글은 Gemini for business의 공개 미리보기만
언급해 Vertex AI에서의 제공 여부는 밝히지 않는다.

### 우위의 원인에 대한 추측

Kuyawa와 ttul은 Google이 검색, 이미지, 오디오,
영상, 책 등에서 모은 데이터가 유리하다고 했고,[^kuyawa][^ttul] misiti3780은
진지하게 AI 경쟁에서 이기려면 가격을 원가로 내려야 한다고 말했다.[^misiti]
글은 모델의 훈련 방식이나 데이터를 설명하지 않으므로 이런 설명은 추측이다.

## 인사이트

### 도입은 라우팅과 사전 필터링부터

결정 모델이 가장 맞는 곳은 비싼 생성 모델 앞에서
요청을 분류하고 걸러내는 단계다.
보정된 확률로 확실한 비해당 항목을 자동으로 걸러 내면 수동 검토가
줄어든다는 외부 사용자의 설명이 이 위치를 가리킨다.
이미 쓰는 LLM 파이프라인에서 “분류하고
점수 매기는 호출”이 어디에 있는지 찾는 것이 출발점이다.

### 질문을 설계하는 일이 일이 된다

결정 모델은 질문과 선택지, 루브릭을 고정해 주어야 하므로
사용자가 평가 기준을 미리 글로 정해야 한다.
Google Shopping이 긴 지시를 하나의 질문으로 줄인 사례가 보여 주듯,
질문을 어떻게 쪼개고 합치는지가 품질을 좌우한다.
스무고개 식으로 범위를 좁히라는 kordlessagain의 조언도 같은 맥락이다.

### 사용 후 검증은 자기 데이터로

dgacmu의 93%는 한 개인의 과제 결과다.
도입 전에는 자기 데이터로 정확도와 보정(confidence)이 쓸 만한지 시험해야 하고,
Jev나 다른 결정 모델과 같은 시험지로 비교해야 한다.

---

[^merlindru]: <https://news.ycombinator.com/item?id=50913405>

[^arkaya]: <https://news.ycombinator.com/item?id=50912067>

[^alexander9]: <https://news.ycombinator.com/item?id=50913270>

[^akobold]: <https://news.ycombinator.com/item?id=50915233>

[^jerrygoyal]: <https://news.ycombinator.com/item?id=50916205>

[^joker99]: <https://news.ycombinator.com/item?id=50917627>

[^dgacmu]: <https://news.ycombinator.com/item?id=50914132>

[^kordless]: <https://news.ycombinator.com/item?id=50919089>

[^robenheimer]: <https://news.ycombinator.com/item?id=50913610>

[^seanhunter]: <https://news.ycombinator.com/item?id=50915543>

[^havoc]: <https://news.ycombinator.com/item?id=50913004>

[^guiambros]: <https://news.ycombinator.com/item?id=50914472>

[^aenis]: <https://news.ycombinator.com/item?id=50914738>

[^lemontheme]: <https://news.ycombinator.com/item?id=50916050>

[^kuyawa]: <https://news.ycombinator.com/item?id=50912619>

[^ttul]: <https://news.ycombinator.com/item?id=50914956>

[^misiti]: <https://news.ycombinator.com/item?id=50912645>
