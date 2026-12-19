# Gemini Live 1과 Gemini Live Duplex 1

원문: [Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

HN 토론: <https://news.ycombinator.com/item?id=50925298> (362점, 142개 댓글)

GN 토론: <https://news.hada.io/topic?id=39142>

## 요약

Google DeepMind는 2026년 12월 16일에 실시간 음성·영상 대화 모델 둘을 발표했다.
둘은 Gemini 4 Live의 개선된 기반을 공유하고,
Gemini Transcribe 1에서 도입한 새 이름 체계를 따른다.

Gemini Live 1은 음성 에이전트를 대규모로 운영하기 위한 모델이다.
70개 이상의 언어와 2,000개 이상의 목소리를 지원하며, 여러 단계의 도구 호출을
실행하는 동안 말이 더 자연스럽고 다국어 작업 완료율이 높아졌다고 한다.
Sierra의 Tau-Bench 3.0 Voice에서 작업 완료율이 이전 모델의
79.2%에서 88.0%로 올랐다고 적는다.

Gemini Live Duplex 1은 Google의 첫 전이중(full-duplex) 모델이다.
보고, 듣고, 말하는 일을 동시에 하며,
주로 영어에 맞춰졌고 목소리는 2,000개 이상이다.
사용자가 생각을 소리 내어 말하거나 중간에 멈추거나 “응” 같은 짧은
맞장구를 넣어도 모델이 말을 멈추지 않는다.
모델도 “음-음” 같은 듣는 신호를 보내고, 틈이 보이면 끼어들며,
실수를 잡거나 토론에서 반박하려고 먼저 끼어들 수도 있다고 한다.
영상은 사용자의 영상, 사용자의 오디오,
모델의 오디오 세 줄기가 멈춤 없이 병렬로 흐르는 하나의 연속 스트림으로 처리해서,
모델이 말하는 동안에도 계속 본다고 설명한다.

Google은 평가 결과도 함께 낸다.
Artificial Analysis Speech-to-Speech Index에서
Duplex 1이 전체 1위로 데뷔하고 Live 1이 3위라고 한다.
Hume의 Real World VoiceEQ 종합 순위에서도 두 모델이 앞선다고 한다.
Duplex 1은 끼어들기와 듣는 신호, 배경 대화를 평가하는
Full-Duplex-Bench v1.5에서 평균 88.4%로 1위라고 한다.
Google은 영상이 흐르는 동안의 대화 자연스러움과
시각 이해를 재는 새 벤치마크 LiveAV-Bench도 공개했다.

두 모델 모두 암묵적 컨텍스트 캐싱(caching)을 지원하고,
캐시된 입력 토큰은 95% 할인된다.
모든 오디오에는 사람이 알아채지 못하는 SynthID 워터마크가 들어간다.
Google AI Studio에서 오늘부터 시험할 수 있고,
Live Interactions API로 만들 수 있으며, Live 1은 모바일 Gemini 앱에도 적용된다.
Agora, Fishjam, LiveKit, Pipecat, Stream Agents,
Vercel 같은 플랫폼도 통합을 제공한다.

## 분석

### 말 차례를 없애는 설계

기존 음성 모델은 사용자가 말을 끝내면 모델이 답하는 차례 교대 구조이고,
모델이 말하는 도중 사용자가 끼어들면 모델이 갑자기 멈춘다.
Duplex 1은 입력 스트림을 모델이 말하는 동안에도 받아서,
짧은 맞장구와 실제 방향 전환을 구분하는 일을 모델에 맡긴다.
같은 문제를 Fish Audio의 [Realtime1-Mini](../ai/fish-audio-realtime1-mini.md)도
맞장구와 끼어들기의 구분으로 다룬다.

### 영상까지 넣은 이중 스트림

영상을 멈춤 없는 스트림으로 넣는 구조는 모델이
말하는 동안 화면에서 일어나는 일을 놓치지 않게 한다.
스케치가 그려지는 동안 추측을 고쳐 가는 데모가 그 예다.
다만 모든 입력이 한 줄로 이어진 연속 스트림이라는 설명이
계산이 정말 동시에 이루어진다는 뜻인지는 글에 없다.

### 두 모델의 역할 분담

Live 1은 안정적인 운영과 다국어를, Duplex 1은 새 상호작용 방식을 맡는다.
개발자는 용도에 따라 고르게 되고, jtrn은 어느 모델이 어떤 능력을
갖는지 아무도 이해하지 못할 것이라고 썼다.[^jtrn]

## 비평

### 순위 주장의 기준

1위라는 주장은 Artificial Analysis 지수와 Full-Duplex-Bench v1.5에 기댄다.
Fish Audio가 같은 12월 13일 기준으로 내놓은 지수 순위에는
Gemini 4 Live가 1위로 나와 있어서, 이 순위는 날짜에 따라 바뀐다.
LiveAV-Bench는 같은 발표에서 Google이 새로 만든 벤치마크여서, 다른 모델과의
비교가 독립적으로 재현되기 전까지는 제작사 자체 평가로 읽어야 한다.

### 구조가 정말 새로운가

HN에서 jrflo는 OpenAI가 일주일 전에 영상·음성·문자를 동시에
처리하는 모델을 냈는데 Google도 곧바로 냈다고 놀랐다.[^jrflo]
BoorishBears는 Google 모델이 올해 내내 영상, 음성,
문자를 동시에 받았고 여기서 새로운 것은 듣는 동안 말하는 전이중이며
OpenAI의 Astra는 이를 기본으로 갖추지 않았다고 정리했다.[^boorish]
porridgeraisin은 내부는 여전히 자기회귀 모델이고 여러 스트림을
하나의 순서로 펴서 계산을 겹치는 기법을 쓸 뿐이라고 했다.[^porridge]
발표가 “동시”라고 부르는 것은 사용자에게
보이는 동작이지 계산 구조의 설명이 아니다.

### 사용 중에 나온 문제

AI Studio에서 직접 써 본 사람들의 보고가 몇 가지 있다.
rahimnathwani는 몇 분 뒤 음성이 자막보다 두어 문장 뒤처졌다고
했고,[^rahim] diwank는 Duplex 1의 지연이 예측하기 어렵고
한 번은 다음 패킷에 14초가 걸렸다고 했다.[^diwank]
mchusma는 정확히 세 단어로 답하라는 요청을
모델이 거듭 어겼다고 전했다.[^mchusma-three]
collabs는 이어폰 없이 스피커와 마이크를 쓰면 모델이 자기 목소리를 듣고
스스로와 대화하게 되고, 모델이 문제를
알아채면서도 자기 목소리를 분리하지 못했다고 한다.[^collabs]
WarmWash는 여러 사람이 말하는 자리에서 누가
비서에게 말하는지 구분하는지를 물었다.[^warmwash]

### 가격과 사용 가능성

mchusma는 Duplex 1이 실제로는 시간당 약 6달러 정도로 보이며,
일반 용도가 열리려면 1달러 아래가 필요하다고 했다.[^mchusma-price]
GCP 플랫폼에서는 이 모델이 아직 쓰이지 않는다는 불만이 나왔고,[^aenis] 유료
계정에서도 Gemini Live 호출에 429 응답이 계속 온다는 경험도 올라왔다.[^vikrant]
이런 접근성 문제는 발표문의 성능 수치와 별개로 도입 판단에 들어간다.

### 상호작용 방식에 대한 반감

winstonschen은 “음, 아” 같은 사람 흉내와 사람 같은
상호작용을 AI 비서에 원하지 않는다고 했다.[^winston]
keyle은 끼어들기와 거짓 맞장구가
아이들의 관계 맺기에 미칠 영향을 걱정했다.[^keyle]
Google은 맞장구가 해로운 내용을 인정하는
것처럼 들리지 않게 하는 문제를 안전 평가에 포함했다고 적지만,
이용자가 느끼는 위화감은 안전 평가와는 다른 층위의 반응이다.

## 인사이트

### 끼어들기를 업무 전화에서 시험한다

짧은 맞장구를 무시하고 방향 전환에는 멈추는
능력은 전화 상담에서 가장 쓸모가 크다.
데모의 토론이나 스케치 맞히기보다, 번호를 불러 주거나 이름의 철자를
말하는 도중에 맞장구가 섞이는 통화로 시험하는 편이 도입 판단에 가깝다.

### 모델 이름이 아니라 실행 조건을 비교한다

Live 1과 Duplex 1은 지원 언어, 영상 처리, 캐싱, 제공 경로가 다르다.
시간당 비용, 지연의 분포, 429 응답률, 사용 가능한 플랫폼을 같은 표에 놓고
비교해야 하고, 한 번 측정한 지연 시간 하나로는 판단하기 어렵다.

### 스피커 환경에서 자기 목소리를 처리한다

모델이 말하는 동안에도 듣는 구조에서는 자기 출력이
입력으로 되돌아오는 문제가 생긴다.
이어폰이나 에코 제거를 전제하는 제품과,
스피커 환경을 전제하는 제품은 요구 조건이 다르다.

---

[^jrflo]: <https://news.ycombinator.com/item?id=50926285>

[^boorish]: <https://news.ycombinator.com/item?id=50927726>

[^porridge]: <https://news.ycombinator.com/item?id=50927264>

[^rahim]: <https://news.ycombinator.com/item?id=50927897>

[^diwank]: <https://news.ycombinator.com/item?id=50932327>

[^mchusma-three]: <https://news.ycombinator.com/item?id=50926310>

[^collabs]: <https://news.ycombinator.com/item?id=50927407>

[^warmwash]: <https://news.ycombinator.com/item?id=50926171>

[^mchusma-price]: <https://news.ycombinator.com/item?id=50926173>

[^aenis]: <https://news.ycombinator.com/item?id=50931120>

[^vikrant]: <https://news.ycombinator.com/item?id=50930166>

[^winston]: <https://news.ycombinator.com/item?id=50929763>

[^keyle]: <https://news.ycombinator.com/item?id=50928409>

[^jtrn]: <https://news.ycombinator.com/item?id=50937939>
