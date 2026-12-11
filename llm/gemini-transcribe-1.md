# Gemini Transcribe 1과 Transcribe Live 1

원문: [Gemini Transcribe 1: Higher-accuracy AI speech-to-text](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)

HN 토론: <https://news.ycombinator.com/item?id=50841026> (414점, 236개 댓글)

GN 토론: <https://news.hada.io/topic?id=38759>

## 요약

Google은 2026년 12월 10일 음성 인식 모델 두 가지를 공개했다.
하나는 음성 에이전트와 전화 통화처럼 실시간 스트리밍을 맡는 Gemini Transcribe
Live 1이고, 다른 하나는 녹음된 오디오를 처리하는 Gemini Transcribe 1이다.
글쓴이는 Google의 Parisa Haghani와 Anton Beckerman이다.
두 모델은 이전에 나온 Gemini 3.5 Transcribe와 3.5 Transcribe Live의 후속이며,
Google이 새 이름 체계를 쓰는 첫 Gemini Audio 모델이라고 한다.

| 항목       | Gemini Transcribe Live 1                        | Gemini Transcribe 1            |
| ---------- | ----------------------------------------------- | ------------------------------ |
| 용도       | 실시간 스트리밍, 음성 에이전트, 전화 통화(8kHz) | 녹음된 오디오의 일괄 전사      |
| 길이       | 연결 하나당 최대 10분(세션 재개로 이어 붙임)    | 최대 8시간                     |
| 언어       | 88개                                            | 93개                           |
| 타임스탬프 | 발화 단위                                       | 단어 단위                      |
| 화자 분리  | 지원하지 않음                                   | 최대 8명, 15분 미만 녹음       |
| 모델 ID    | `gemini-transcribe-live-1`                      | `gemini-transcribe-1`          |
| 가격(분당) | 약 0.0064달러(시간당 0.38달러)                  | 약 0.0032달러(시간당 0.19달러) |

공통 기능은 도메인 용어를 최대 1,000개까지 넘기는
사용자 지정 어휘 편향(contextual biasing)이다.
글은 약 이름, 계좌 번호, 시끄러운 통화 속 짧은 대답 같은
“한 글자가 의미를 바꾸는” 경우를 주된 사용 사례로 든다.
두 모델 모두 말한 언어의 태그를 자동으로 돌려주어 호출 분류,
지역별 서식, 규정 준수 흐름을 자동화할 수 있다고 한다.

정확도는 외부 지표로 보고한다.
Voice Arena에서 Live 1은 스트리밍의 단어 오류율(WER)과
개체 정확도 모두 1위이고 녹음 부문은 3위다.
Artificial Analysis에서는 Live 1이 스트리밍 WER 2.6%로 전체 3위,
Transcribe 1이 비스트리밍 WER 2.2%로 이전의 2.6%에서 내려갔다.
FLEURS의 25개 주요 언어 가운데 19개에서 WER 또는 문자 오류율이 5% 미만이고,
12개 지역의 Simple Voice Queries 스트리밍 벤치마크에서
Live 1이 경쟁 모델을 앞선다고 한다.
Transcribe 1은 8시간 녹음을 한 요청으로 처리하고, 이전 모델보다 약 30% 빠르다.

공급은 개발자용(Gemini API, Google AI Studio), 기업용(Gemini for business,
일반 공급), 소비자용(Gemini 앱, YouTube 모든 영상의 자동 자막,
Chrome과 Google Antigravity는 순차 적용)으로 나뉜다.
Pipecat, Agora, LiveKit, Stream 같은
실시간 음성 플랫폼이 Live 1을 연동하는 중이라고 한다.

## 분석

### 스트리밍과 일괄 처리를 가르는 제약

두 모델은 이름은 같은 가족이지만 제공하는 기능이 서로 겹치지 않는다.
Google Cloud 문서의 기능 표에 따르면 Live 1은 발화 단위 타임스탬프와 엔드포인팅
민감도 조절을 지원하고 단어 단위 타임스탬프와 화자 분리를 지원하지 않는다.
Transcribe 1은 단어 단위 타임스탬프(강제 정렬 방식)와 화자 분리를 지원하지만
발화 단위 타임스탬프와 엔드포인팅은 지원하지 않는다.[^cloud-doc]
스트리밍은 Gemini Live API의 한 연결이 10분으로 제한되어 있어서,
연속 스트리밍에는 세션 재개를 켜야 한다.[^cloud-doc]
8시간 녹음은 Interactions API의 `background=True`로
비동기 처리해야 클라이언트 요청 시간 초과를 피한다.[^cloud-doc]
따라서 “한 모델의 두 모드”가 아니라 서로 다른 제품 두 개로 읽는 편이 맞다.

### 철자와 개체를 겨냥한 설계

글은 평균 오류율과 함께 개체 오류를 강조한다.
약 이름, 계좌 번호, 티커, 판례 인용처럼 한 글자가
틀리면 기록의 뜻이 바뀌는 항목이다.
이 요구에 대한 기능이 사용자 지정 어휘 편향이고,
두 모델 모두 요청 하나에 최대 1,000개 용어를 넘길 수 있다.
HN에서 eleventen은 시의회 회의를 전사하는데 Cohere 2에는 화자 이름과
전문 용어를 위한 어휘 목록이 없어 LLM으로 두 번째 교정을 돌리고 있으며,
Gemini Transcribe가 그 단계를 없앨 수 있을 것 같다고 했다.[^eleventen]
asa123은 Qwen ASR 계열도 용어 목록을 지원하고
무료이며, 수학 용어에도 잘 듣는다고 답했다.[^asa123]
어휘 편향이 점점 음성 인식 모델의 기본 기능이 되어 가는 것이고,
차별점은 목록의 크기와 얼마나 정확히 쓰이느냐에 달려 있다.

### 스마트 전사

글에는 나오지 않지만 Google Cloud 문서에는 `mode`가 있다.
기본값인 `VERBATIM`은 “음”, “어” 같은 군말과 반복과 말 더듬을 그대로 적고,
`SMART`는 군말을 지우고, 말로 한 정정(“화요일, 아니 수요일 2시”)을 최종 형태로
바꾸고, 문단과 번호 목록과 날짜와 통화 서식으로 구조화한다.[^cloud-doc]
`SMART`는 단어 단위 타임스탬프와 화자 분리와 함께 쓸 수 없으므로, 자막이나
회의록처럼 시간과 화자가 필요한 작업은 `VERBATIM`으로 돌려야 한다.[^cloud-doc]
기존 문서를 말로 고치는 음성 편집 기능(`source_text`,
최대 64KB)도 `SMART`에서 실험 단계로 제공된다.[^cloud-doc]
전사와 후처리를 한 모델에 묶는 방향은 전사 뒤에
LLM을 붙이던 파이프라인을 줄일 수 있다.
levocardia는 Whisper에 LLM 교정을 더하면
전사는 사실상 해결되었다고 썼는데,[^levocardia]
이는 같은 일을 두 단계로 하느냐 한 모델이 하느냐의 선택이다.

### 값과 이전 세대

문서의 가격표는 오디오 토큰 기준이며, 오디오는 초당 25토큰,
출력은 분당 175토큰으로 환산한다.[^pricing]

| 모델                       | 입력(100만 토큰) | 출력(100만 토큰) | 분당 합계    | 시간당 합계 |
| -------------------------- | ---------------- | ---------------- | ------------ | ----------- |
| Gemini Transcribe 1        | 1.25달러         | 7.50달러         | 0.0032달러   | 0.19달러    |
| Gemini Transcribe Live 1   | 2.50달러         | 15.00달러        | 0.0064달러   | 0.38달러    |
| Gemini 3.5 Transcribe      | 2.00달러         | 12.00달러        | 약 0.005달러 | 약 0.30달러 |
| Gemini 3.5 Transcribe Live | 3.50달러         | 21.00달러        | 약 0.009달러 | 약 0.54달러 |

새 모델은 이전 세대보다 싸다.
Transcribe 1의 분당 약 0.0032달러는 3.5 Transcribe의 약 0.005달러보다 낮고, Live
1의 단가는 이전 Live 모델의 입력 3.50달러, 출력 21.00달러보다 낮다.[^pricing]
무료 등급은 입력 데이터가 제품 개선에 쓰이고
유료 등급은 쓰이지 않는다고 표에 표시되어 있다.[^pricing]

## 비평

### 순위는 고른 지표의 일부다

글이 내세운 순위는 Voice Arena에서 스트리밍 1위, 녹음 3위이고,
Artificial Analysis에서는 Live 1이 스트리밍 3위다.
같은 모델이 지표에 따라 1위, 3위, 3위로 갈린다.
글은 경쟁 모델의 이름이나 점수를 한 곳도 적지 않으며, Simple Voice
Queries 벤치마크에서는 “경쟁 모델을 앞선다”고만 쓰고 수치를 주지 않는다.
[MAI Transcribe 2.5](mai-transcribe-2-5.md) 문서가
정리한 Microsoft의 주장에서는 MAI Transcribe 2.5가
FLEURS 64개 언어 평균 WER 4.5%이고 Gemini 3.5 Transcribe는 6.5%다.
평가 집합과 언어 수와 정규화 방식이 다르므로 이 숫자를
Google의 2.2%와 곧바로 비교할 수는 없다.
각 사가 자기에게 유리한 시험을 고르는 상황에서, 한 모델이
앞선다는 결론은 독립된 같은 조건의 비교가 있어야 내릴 수 있다.

### 헤드라인 기능과 출시 단계가 다르다

글은 “최대 8명의 화자를 한 요청에서 분리한다”고 쓰지만,
Google Cloud 문서는 3명 이상의 화자 구분을 실험(Experimental) 단계로 표시하고
15분 이하 오디오에서만 지원한다고 적는다.[^cloud-doc]
스마트 전사와 음성 편집도 실험 단계다.[^cloud-doc]
글이 내세우는 8시간 단어 타임스탬프와 사용자 지정 어휘 편향,
언어 자동 감지는 지원(Supported) 단계다.
기능마다 신뢰도가 다르다는 점은 문서에서만 알 수 있어서, 글만 읽고
계획을 세우는 팀은 화자 분리를 안정 기능으로 오해할 수 있다.

### 정확도 자료는 일부 언어만 보여 준다

FLEURS의 결과는 93개 언어 중 25개 주요 언어에 대한 것이다.
나머지 언어의 성능은 글에서 알 수 없다.
HN에서 latchkey는 베트남어 같은 성조 언어에서 얼마나 잘 되느냐고 물었고,
pazimzadeh는 페르시아어 같은 다른 언어도 궁금하다고 보탰다.[^latchkey]
lclc는 스위스 독일어 방언을 알아듣는 모델을 기대한다고 했고, freqbayes는
현지 상용 솔루션이 여러 스위스 방언에서 WER이 나쁘다고 했다.[^lclc][^freqbayes]
글의 7개 억양에 대한 Voice Arena 결과가 있지만 방언까지 말해 주는 것은 아니다.

### 가격 비교의 기준이 다르다

HN에서 daemonologist는 자체 호스팅한 Parakeet나 Cohere 2가 10배 가까이 싸므로,
정말 그 정확도(WER)가 필요하지 않다면 정당화하기 어렵다고 했다.[^daemonologist]
chopete3는 한 사례에서 자체 호스팅 Whisper나 Parakeet가
호출 수 기준으로 10배 쌌다고 했다.[^chopete3]
rahimnathwani는 두 모델 모두 스트리밍을 지원하지 않는다고 바로잡으며,
시간당 20달러 이상 드는 사람을 대체하는 음성 에이전트라면 0.38달러의 추가
비용은 정당화될 수 있다고 했다.[^rahimnathwani]
xnorswap은 시간당 0.38달러를 “정당화하기 어렵다”고
부르는 것이 놀랍다고 했다.[^xnorswap]
[MAI Transcribe 2.5](mai-transcribe-2-5.md)는 한 시간에 0.10달러이고
[Voxtral 3](../ai-tool/voxtral-3.md)의
Mini Transcribe 3는 분당 0.0035달러(시간당 0.21달러)이다.
자체 호스팅은 서버와 운영 비용과 스트리밍 지원 여부를 따로 따져야 한다.

### 모든 대화가 기록되는 방향의 우려

boplicity는 거의 모든 방의 거의 모든 대화가
전사되어 무기한 보관될 가능성이 점점 커진다고 썼다.[^boplicity]
글이 YouTube의 모든 영상 자동 자막에 이 모델이 쓰인다고
밝힌 만큼 이 우려는 제품 범위와 맞닿아 있다.
문서에는 실무 쪽 조건도 있다.
Gemini API의 무료 등급은 데이터가 제품 개선에 쓰인다고
표시되고,[^pricing] 세션 재개를 켜면 서버가 세션 맥락을 저장하므로
데이터 보존 제로(ZDR)가 필요한 곳에서는 켜면 안 된다.[^cloud-doc]
글은 이런 데이터 정책을 다루지 않는다.

## 인사이트

### 전사가 별도의 가격 계층이 된다

이전 세대의 분당 0.005달러에서 0.0032달러로 내렸고,
경쟁 제품은 시간당 0.10달러 안팎까지 내려와 있다.
전사는 이제 LLM에 딸린 기능이 아니라 분 단위로 값을 매기는 별도 상품이다.
이런 상품에서 가격과 함께 갈리는 것은 스트리밍 지연, 어휘 편향,
시간 정렬, 지원 언어처럼 용도마다 필요한 기능의 조합이다.
Google은 두 모델로 나누어 각 용도의 필수 기능만 담았고,
한 모델에 모든 기능을 넣지 않았다.

### 단계식 음성 에이전트가 여전히 유효하다

글은 Live 1을 “cascaded voice agents”, 곧 전사 모델, 언어 모델,
음성 합성 모델을 따로 잇는 방식을 위한 것이라고 밝힌다.
음성에서 음성으로 바로 가는 모델이 늘어도 전사와 응답을 나누는 방식이 남는
이유는 각 부품을 따로 교체하고 전사 결과를 기록으로 남길 수 있기 때문이다.
HN에서 btown은 소음 있는 전화선 데모의 지연이 인상적이라고
했고, mpalmer는 모델이 “Row fourrrrr...seat C”처럼 사람의
연기를 흉내 내는 것이 오히려 섬뜩하다고 했다.[^btown][^mpalmer]
이 데모에서 목소리를 내는 것은 응답 쪽이므로
전사 모델의 성능과는 구분해서 보아야 한다.

### 판단을 바꿀 관찰

독립 평가가 같은 시험으로 Gemini Transcribe 1과 MAI Transcribe 2.5,
Cohere Transcribe 2, Voxtral을 가격과 함께 비교하는
결과가 나오면 순위의 의미가 분명해진다.
스트리밍 지연과 개체 정확도를 같은 조건에서 비교한 수치도 필요하다.
화자 분리가 실험 딱지를 떼는 시점과,
25개 밖의 언어에 대한 오류율이 공개되는 시점이 다음 관찰 지점이다.

---

[^cloud-doc]: Google Cloud, [Gemini Transcribe 1 | Gemini platform | Google Cloud Documentation](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1), 2026-12-11

[^pricing]: Google AI for Developers, [Gemini Developer API pricing - Gemini API | Google AI Studio](https://ai.google.dev/gemini-api/docs/pricing), 2026-12-11

[^eleventen]: <https://news.ycombinator.com/item?id=50841557>

[^asa123]: <https://news.ycombinator.com/item?id=50841731>

[^levocardia]: <https://news.ycombinator.com/item?id=50842692>

[^latchkey]: <https://news.ycombinator.com/item?id=50842038>

[^lclc]: <https://news.ycombinator.com/item?id=50843358>

[^freqbayes]: <https://news.ycombinator.com/item?id=50843516>

[^daemonologist]: <https://news.ycombinator.com/item?id=50841140>

[^chopete3]: <https://news.ycombinator.com/item?id=50841488>

[^rahimnathwani]: <https://news.ycombinator.com/item?id=50841448>

[^xnorswap]: <https://news.ycombinator.com/item?id=50841559>

[^boplicity]: <https://news.ycombinator.com/item?id=50841594>

[^btown]: <https://news.ycombinator.com/item?id=50843834>

[^mpalmer]: <https://news.ycombinator.com/item?id=50844027>
