# Cohere Transcribe 2 음성 인식 모델

원문: [Introducing Transcribe 2 — the new frontier for open-weight speech recognition](https://cohere.com/blog/transcribe-2)

HN 토론: <https://news.ycombinator.com/item?id=50799662> (267점, 93개 댓글)

GN 토론: <https://news.hada.io/topic?id=38563>

## 요약

Cohere가 2026년 12월 7일에 낸 음성 인식(ASR) 모델 발표 글이다.
Transcribe 2(20억 파라미터)와 Transcribe 2 Nano(4억 5천만 파라미터)를
Apache 2.0 라이선스의 open-weight 모델로 공개했고, Hugging Face Open
ASR Leaderboard에서 open-weight 모델 가운데 가장 정확하다고 주장한다.
글은 정확도와 처리 속도, 새 기능, 배포 방법을 차례로 설명한다.

### 모델 개요

| 항목    | Transcribe 2                 | Transcribe 2 Nano            |
| ------- | ---------------------------- | ---------------------------- |
| 모델 ID | `cohere-transcribe-2.0`      | `cohere-transcribe-2.0-nano` |
| 크기    | 2B                           | 450M                         |
| 구조    | conformer 기반 인코더-디코더 | 같음                         |
| 학습    | 처음부터 학습                | 같음                         |

공통 사양은 다음과 같다.
입력은 오디오 파형을 로그 멜 스펙트로그램으로 바꾼 것이고
출력은 텍스트와 타임스탬프다.
구조는 FastConformer 변형(RoPE, RMSNorm, SwiGLU)에 GQA 디코더를 붙였다.
학습 목표는 출력 토큰에 대한 지도 교차 엔트로피이고,
타임스탬프 예측에는 Bayes Risk CTC를 쓴다.
지원 언어는 14개다.
영어, 프랑스어, 독일어, 이탈리아어, 스페인어, 포르투갈어, 그리스어,
네덜란드어, 폴란드어, 중국어(만다린), 일본어, 한국어, 베트남어, 아랍어다.
자동 언어 감지와 verbatim과 clean 모드를 지원한다.

### 정확도 주장

글은 정확도를 word error rate(WER)로 비교한다.

| 시험                                         | 글의 결과                                                                                                                                  |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Open ASR Leaderboard 영어(데이터셋 7개 평균) | Transcribe 2는 4.39%다. 이전 Cohere Transcribe(2026년 3월판)보다 1.87%포인트, Whisper large-v3보다 3.45%포인트 낮다.                       |
| 같은 시험, Nano                              | 5.22%로 ElevenLabs Scribe v3와 Mistral Voxtral Mini Transcribe 3보다 낮다.                                                                 |
| 유럽 6개 언어 평균                           | Transcribe 2는 2.55%로 MAI-Transcribe-2의 2.79%보다 낮다. 표에서 ElevenLabs Scribe v3는 2.45%다.                                           |
| FLEURS(14개 언어 평균)                       | Transcribe 2는 2.99%로 Whisper large-v3와 Nemotron 3.5 Transcribe보다 40% 넘게 낮고, MAI-Transcribe-2와 Scribe v3와는 0.3%포인트 안쪽이다. |
| Open Universal Arabic ASR Leaderboard        | Transcribe 2는 19.96%, Nano는 22.29%다.                                                                                                    |
| CHiME-6(far-field 다자 대화)                 | Transcribe 2는 13.26%로 Scribe v3보다 38%, Whisper large-v3보다 35% 낮다.                                                                  |
| 긴 녹음(영어 6개 데이터셋 평균)              | Transcribe 2는 7.77%, Nano는 8.20%다.                                                                                                      |
| code-switching 시험 SwitchLingua             | Transcribe 2는 7.05%로 Nemotron 3.5 Transcribe보다 64% 적게 틀린다. CS-FLEURS에서는 MAI-Transcribe-2만 앞선다.                             |

사람 평가에서는 open-weight 모델과의 모든 비교에서 Transcribe 2가 선호되었고,
Voxtral Mini Transcribe 3와 Gemini 3.5 Transcribe 같은
상용 모델 몇 개와의 비교에서도 선호되었다고 한다.
자동 언어 감지를 켜도 WER 변화는 어느 다국어 시험에서든 0.37%포인트 이내다.

### 속도 주장

배치 오프라인 처리에서 Transcribe 2는 실시간의 8,700배 넘게,
Nano는 20,000배 넘게 처리한다고 한다.
H200 GPU에서 Fast-GPU-ASR 엔진으로 잰 값이다.
글은 두 모델이 open-weight 음성 인식의 새 Pareto frontier를 만들었다고 한다.
이 말은 시험한 open 모델 가운데 둘보다 빠르면서 더 정확한 것이 없다는 뜻이다.
vLLM 온라인 서빙에서는 H100 한 장에서
Transcribe 2가 4,310배, Nano가 8,120배를 낸다.
타임스탬프를 켜면 처리량이 Transcribe 2는 8%, Nano는 20% 줄어든다.

### 새 기능과 배포

새 기능은 단어 단위 타임스탬프, 자동 언어 감지, verbatim과 clean 전사 모드다.
가중치는 Hugging Face에서 받을 수 있고, Cohere API와
관리형 추론 서비스인 Model Vault, North와 Compass 고객에게 제공된다.
Superwhisper, Handy, Spokenly 같은 음성 받아쓰기 앱에서도 쓸 수 있다고 한다.
글은 2026년 12월 14일에 Twitch에서 다중 모달 팀의 질의응답을 연다고 알린다.

### 잡음, 원거리, 억양, code-switching 결과

글은 CHiME-6(먼 거리 마이크로 녹음한 다자 대화)에서
Transcribe 2가 평가한 모든 모델을 앞선다고 한다.
표에서 Transcribe 2는 13.26%, Voxtral Mini Transcribe 3는 14.21%,
Nano는 14.92%, MAI-Transcribe-2는 15.47%다.
같은 표의 URGENT 2024(소음, 잔향, 잘림, 대역 제한으로
망가진 음성)에서는 Transcribe 2가 6.76%이고 MAI-Transcribe-2가 6.64%다.
Voices-in-the-Wild-Bench에서는 Transcribe 2가 4.86%이고
MAI-Transcribe-2는 3.44%, ElevenLabs Scribe v3는 4.73%다.
글은 이 벤치마크에서 Transcribe 2와 Nano가
NVIDIA Nemotron 3.5 Transcribe와 Whisper large-v3를 앞선다고만 적는다.

Treble Technologies와 Hugging Face의 Far-Field ASR 리더보드에서는
Transcribe 2가 1위이고, 다음 경쟁자인 Ishiki Labs의
Ishiki-ASR-1.0보다 2.21%포인트 앞선다고 한다.
Ishiki-ASR-1.0은 Cohere Transcribe를 포함한 여러 open-weight 모델을
한 구조에 묶은 133억 1천만 파라미터의 앙상블이다.
이전 Cohere Transcribe(2026년 3월판)에서는 7%포인트 가까이 나아졌다.

억양 시험에서 Transcribe 2는 EdAcc(수십 개 억양의 영어 대화)에서
비교 모델 중 가장 낮은 11.99%를 냈고, MAI-Transcribe-2는 12.17%다.
인도 영어 대화 Monsoon en-IN에서는 2.81%로 평가한 모든 상용 API를 앞선다고 한다.
code-switching에서는 SwitchLingua 7.05%와 CS-FLEURS 21.16%를 냈다.
글은 이것이 open-weight 모델 가운데 큰 차이로 가장 강하다고
하지만, 같은 표에서 SwitchLingua는 MAI-Transcribe-2가 5.31%,
Scribe v3가 5.50%로 더 낮고 CS-FLEURS는 MAI-Transcribe-2가 18.96%로 더 낮다.

### Nano와 1B 미만 모델 비교

글은 Nano가 평가한 1B 미만 open-weight 모델
가운데 여섯 벤치마크 중 다섯에서 가장 정확하다고 한다.
더 큰 NVIDIA Parakeet TDT 0.6B v3와
Alibaba Qwen3-ASR-0.6B는 여섯 모두에서 앞선다고 한다.
다섯 개는 영어 리더보드 5.22%, EdAcc 12.84%,
Monsoon en-IN 2.95%, 긴 녹음 8.20%, Voices-in-the-Wild-Bench 5.57%다.
나머지 하나인 CHiME-6에서는 Reson8 Rumble-2-Flash(5억
파라미터)가 14.52%로 Nano의 14.92%보다 낮다.
같은 표의 Parakeet TDT 0.6B v3는 영어 리더보드 6.38%,
Qwen3-ASR-0.6B는 6.60%, IBM Granite Speech 5.0 470M TurboCTC는 6.84%다.
Nano는 verbatim 모드에서 언어 자동 감지(`language=auto`)를 켠 상태로 쟀고,
Rumble-2-Flash는 5분 단위로 잘라 돌렸다고 밝힌다.

### 속도 비교의 상대 수치

배치 오프라인에서 Transcribe 2는 두 번째로
정확한 모델인 Ishiki-ASR-1.0보다 30배 넘게 빠르다고 한다.
Nano는 Parakeet TDT 0.6B v3보다 40% 넘게 빠르면서 오류가 20% 적다고 한다.
vLLM 서빙에서는 Cohere가 모델 구조를 vLLM에 직접 구현해 긴 오디오 처리량을
시작점보다 정확도 손실 없이 2.5배로 올렸다고 한다.
그 결과 Transcribe 2의 4,310배는 Whisper large-v3-turbo의 3,479배보다 빠르고,
Nemotron 3.5 Transcribe(FP8)의 880배보다 거의 다섯 배 빠르며,
이전 Cohere Transcribe보다 1.56배 빠르다.
글은 forced-alignment 방식의 단어 단위 타임스탬프를
vLLM에 처음 가져왔다고도 적는다.

### 타임스탬프와 언어 감지

단어 단위 타임스탬프는 FA-Bench(Olewave) 공개 리더보드의 강제 정렬과
타임스탬프 있는 ASR 두 부문에서 공개 모델과 상용 모델을 통틀어 가장 낫다고 한다.
평가는 TIMIT와 Buckeye의 깨끗한 음성과 잡음 음성 네 조건에서
단어 시각 F1을 20ms 허용 오차로 평균한 값이다.
Cohere Compass의 Video Intelligence는 이 타임스탬프로 영상 보관함을 색인해,
회의에서 결정이 내려진 분을 바로 찾아 준다고 한다.

언어 감지를 켜면 WER 변화가 어느 다국어 벤치마크에서나 0.37%포인트 이내다.
영어 리더보드는 4.40%에서 4.38%, FLEURS 평균은 2.99%로 같고,
중국어는 6.83%에서 6.84%, 긴 녹음은 7.75%에서 7.77%가 된다.
SwitchLingua는 7.42%에서 7.05%로 오히려 0.37%포인트 낮아지고,
아랍어 리더보드는 20.93%에서 20.80%가 된다.

### 아랍어와 사용자 후기

아랍어는 방언이 많아 가장 어려운 언어 중 하나라고 글은 말한다.
Transcribe 2와 Nano는 7월에 출시되어 리더보드
선두였던 Cohere Transcribe Arabic를 모두 앞서므로,
아랍어 사용자가 더 이상 전용 모델이 필요하지 않다는 것이다.
AI71의 Sirocco-ASR-v1은 Cohere Transcribe Arabic를
미세 조정한 파생 모델이라고 도표 설명이 밝힌다.

글은 사용자와 파트너의 후기를 여럿 인용한다.
NAMAA의 Omar Najar는 사우디 방언부터 현대 표준 아랍어까지의
다양성에서 인상적이라고 했고, TypeWhisper의 Marco Hillger는 독일어,
프랑스어, 스페인어, 이탈리아어, 포르투갈어, 네덜란드어에서
이만큼 정확한 open-weight 모델이 없어 로컬 받아쓰기에 추천한다고 했다.
Whisper Memos의 Vojtech Rinik는 10개 언어의 실제 음성 메모에서
다른 open 모델의 3분의 1 정도만 틀렸다고 했고,
Lemon의 Harras Mansoor는 영어 이외 언어에서 단연 최고였다고 했다.
Superwhisper, Handy, OpenWhispr, Spokenly의 창업자도 후기를 실었다.
이 후기는 모두 Cohere가 골라서 인용한 것이다.

### 시작하기

체험은 Hugging Face Space에서 무료로 할 수 있고,
가중치는 Hugging Face에서 받아 Transformers 빠른 시작을 따라 돌릴 수 있다.
API는 요청 제한이 있는 무료 시험용 키를
받아 쓰거나 전용 Model Vault를 마련해 쓴다.
요청은 다음과 같다.

```bash
curl https://api.cohere.com/v2/audio/transcriptions \
  -H "Authorization: Bearer $CO_API_KEY" \
  -F model=cohere-transcribe-2.0 \
  -F language=auto \
  -F response_format=verbose_json \
  -F 'timestamp_granularities[]=word' \
  -F file=@your-audio.wav
```

세부 벤치마크 결과와 방법론은 기술 보고서로 따로 공개된다고 글이 안내한다.

## 분석

### 같은 정확도를 4분의 1 크기로 내겠다는 주장이 중심이다

글이 모델 두 개를 나란히 내놓는 이유는 배포 환경이 다르기 때문이다.
Transcribe 2 Nano는 원래 Cohere Transcribe와 같은 정확도를 크기 4분의 1로 낸다고
하며, 영어에서 상용 API 둘을 앞선다고 한다.
HN에서 simonw는 노트북에서 두 모델을 모두 돌려 보니 Nano가
대부분의 입력에서 큰 모델과 같은 결과를 냈다고 적었다.[^simonw]
ipsum2는 MacBook Pro에서 Parakeet에서 Transcribe 2로,
다시 Nano로 바꿔 쓰고 있고 잘 된다고 했다.[^ipsum2]
이런 일화는 글의 주장과 같은 방향이지만 표본은 작다.

### 타임스탬프가 받아쓰기를 편집 재료로 만든다

글은 단어 단위 타임스탬프를 가장 많이 요청된 기능으로 소개한다.
HN에서 ventedmouse는 로컬 받아쓰기 모델로 얻은 타임스탬프 달린 텍스트를
Claude나 Codex에 주어 동영상을 편집하게 하는 용도를 들었다.
이 일에는 타임스탬프와 대충 맞는 텍스트, 그리고
군더더기 말까지 필요하다고 했다.[^ventedmouse]
edot는 며칠 전 같은 방식의 도구를 직접 만들었고
한 시간짜리 영상을 세 시간 만에 만들었다고 적었다.[^edot]
글이 말하는 verbatim과 clean 모드 구분도 이 용도와 닿는다.
verbatim은 군더더기까지 남기고 clean은 정리된 문장을 낸다.

### 서빙 비교의 조건이 글 안에 적혀 있다

글은 vLLM 서빙 비교의 조건을 밝혀 두었다.
Cohere의 두 모델은 Cohere의 공식 vLLM Docker 이미지로,
다른 모델은 upstream vLLM 0.33으로 돌렸다고 한다.
오프라인 비교에는 Fast-GPU-ASR이라는 GPU 최적화 엔진을 썼다.
HN에서 daemonologist는 이 엔진의 저자가 Cohere와
분명한 관련이 없고 잘 알려진 엔진도 아닌데 어떻게 고르고
공식 지원까지 했는지 궁금해했다.[^daemonologist-engine]
이 조건들은 속도 수치를 읽을 때 같은
엔진에서 잰 값끼리만 비교해야 한다는 뜻이다.

## 비평

### 비교표에 최신 경쟁 모델이 없다

글의 비교표에는 MAI-Transcribe-2가 있다.
HN에서 wahnfrieden은 오래된 버전과만 비교했으니 새 비교에서는
이만큼 인상적이지 않을 것이라고 썼고,[^wahnfrieden] jjcm은 하루 전에 나온 MAI
Transcribe 2.5의 수치가 반영되지 않았으며 Cohere의 장점은 open-weight라는 점이고
결과는 MAI Transcribe 2.5가 나아 보인다고 했다.[^jjcm]
[MAI Transcribe 2.5 음성 인식 모델](mai-transcribe-2-5.md)이 그 글이다.
lostmsu는 MAI의 새 모델은 open이 아니라고 짚으며,
open 중에서는 Nemotron 3.5 Transcribe가 최고인 줄 알았는데
이 모델이 벤치마크에서 훨씬 앞서고 훨씬 작다고 보았다.[^lostmsu]
Reubend는 MAI Transcribe 2.5가 싸고 좋아 보이는데도 open-weight가 아니어서
흥분하지 못했다가 이 모델이 나와 반갑다고 썼다.[^reubend]
따라서 글이 내세우는 open-weight 안에서의 선두라는 말은 좁은 범위에서 맞고,
상용 모델과의 전체 비교는 비교 대상과 시점에 따라 달라진다.
유럽 6개 언어 표에서도 ElevenLabs Scribe v3가
2.45%로 Transcribe 2의 2.55%보다 낮다.
글 안의 다른 표에서도 같은 양상이 보인다.
Voices-in-the-Wild-Bench에서 MAI-Transcribe-2는 3.44%로
Transcribe 2의 4.86%보다 낮고, SwitchLingua에서는
MAI-Transcribe-2와 Scribe v3가 모두 Transcribe 2보다 낮다.
글이 모든 모델을 앞선다고 쓴 것은 CHiME-6 한 곳이며,
Far-Field ASR 리더보드의 직접 경쟁자 Ishiki-ASR-1.0은 Cohere Transcribe를
포함한 앙상블이어서 독립된 경쟁 모델이라고 보기 어렵다.

### 리더보드 수치와 실제 사용 결과가 어긋났다는 보고가 있다

nxtfari는 받아쓰기를 업무로 하는
사람으로서 이런 새 모델은 모두 벤치마크에 맞춰 조정된 듯하고
실제로는 환각이 심해 4년 전의 Whisper v3에도 밀린다고 썼다.[^nxtfari]
ShameWow는 지연이 낮아야 하고 특정 분야 용어가 많은 유료 고객용 내부 시험에서
이 모델이 stock Whisper v3보다 많이 못했다고 했다.[^shamewow]
driverdan은 경찰과 소방 무전을 받아쓰는 장비에서 작은
수작업 라벨 표본으로 재 보니 WER이 Whisper large-v3의 약 두 배였는데,
자신이 시험한 것 중에서는 가장 나은 값이라고 했다.[^driverdan]
vardalab는 자신의 목소리 약 900개 표본으로 조금 학습시킨 Qwen ASR이
기술 용어가 많은 전사에서 괜찮지만 완벽하지는 않고
Parakeet이나 Nemotron이나 Whisper보다는 낫다고 했다.[^vardalab]
반대 방향의 증언도 많았다.
boomskats는 Cohere Transcribe를 매일 온종일 쓰며 자신이 낮게 중얼거리는
빠른 기술 용어도 놀랍도록 정확히 잡는다고 했고,[^boomskats]
stavros는 전문가가 찍은 그리스어 영상에서 결과가 아주 좋았다고 했다.[^stavros]
이 증언들은 서로 모순이 아니다.
벤치마크는 평균을 재고 사용자는 자기 입력의 분포를 보기 때문이다.
글의 수치는 공개 시험의 평균이며, 개별 환경의 결과는 별도로 알아봐야 한다.

### 시험을 닫을 수 없다는 구조적 한계가 논의되었다

howunfortunate는 벤치마크 회사들이 벤치마크 최적화에
왜 이렇게 속수무책이냐고 물었다.[^howunfortunate]
cogman10은 평가 대상이 가중치와 하네스를 내놓지 않는 한 시험 문항을
격리하기 어렵고, 시험 문제는 다음 세대 모델이 쉽게 학습하는
집에서 푸는 시험이 되고 만다고 설명했다.[^cogman10]
bscphil은 사소한 변형만으로도 벤치마크 최적화의 상당 부분이
무너진다는 자료를 걸었다.[^bscphil-maxx]
이 논의는 음성 인식 전반에 대한 것이고 Cohere를 지목한 것은 아니다.
글이 인용하는 공개 시험도 구조상 같은 한계를
피하기 어렵다는 것은 이 논의에서 이끌어 낸 추론이다.

### 화자 분리가 없다

글의 기능 목록에는 diarization(누가 말했는지 구분하는 일)이 없다.
HN에서 lostmsu가 diarization을 지원하는지 묻자 daemonologist는 지원하지 않고
별도 모델인 Nemotron 3 Diarization이 괜찮다고 답했다.
따로 돌리면 단어 단위 시각이 어긋나고 화자 분리 자체의
오류도 있다는 단서가 붙었다.[^daemonologist-diar]
bscphil은 지금까지 로컬 모델에서 쓸 만한 diarization을 얻은 적이 없고
전사보다 diarization의 개선이 자신에게는 더 크다고 했다.[^bscphil-diar]
vladkens는 ASR 모델은 각자 한 가지 일만 하며
VAD와 diarization을 위한 모델이 따로 필요하다고 보았다.
Nemotron 3 Diarization을 AMI 시험셋에서 재 보니 말의 0.7%만 엉뚱한 사람에게 갔고
pyannote community-1은 4%였다고 한다.[^vladkens]
이 부분은 Cohere가 글에서 약속하지 않은 영역이므로
결함이라기보다 용도에 따른 조합의 문제다.

## 인사이트

### 모델 선택은 자기 입력의 분포로 마무리한다

공개 리더보드에서 이긴 모델이 내 입력에서도 이긴다고 보장되지는 않는다.
위 증언들이 갈린 지점은 대체로 입력의 성격이다.
기술 용어, 억양, 무전, 다국어 섞임, 마이크 배치가 결과를 바꾼다.
HN에서 kshmir은 Nemotron에 대한 불만이 사용법의 문제일 뿐이라고
농담했고,[^kshmir] blurbleblurble은 ASR 모델에
문맥과 관련 용어 목록을 조금만 줘도 효과가 크고
전사를 후처리용 LLM에 한 번 더 통과시킨다고 했다.[^blurbleblurble]
이런 방식은 context biasing이라고 부른다.
고를 때는 자기 녹음 수십 개로 후보 두세 개를 재 보고,
용어 목록을 주는 방식까지 함께 시험하는 편이 안전하다.

### 속도와 크기가 쓰임새를 먼저 정한다

Nano는 4억 5천만 파라미터로 노트북에서 즉시 돌아간다는 사용기가 있었다.
글에 인용된 Handy의 CJ Pais는 Mac에서 Nano가 즉시 반응하고
일상 받아쓰기에는 거의 완벽하다고 했다.
HN에서 foobarqux는 Apple M 시리즈에서 Fluidaudio의 Phonon-2나 parakeet-mlx가
Cohere Transcribe 2 Nano의 CoreML 버전보다 훨씬 빠르다고 했다.[^foobarqux]
같은 모델이라도 실행 환경에 따라 체감이 갈린다는 뜻이다.
로컬 받아쓰기를 쓰려는 사람은 모델 점수만큼 자기
기기에서 도는 구현을 확인해야 한다.

### 사람의 검토 비용은 AI의 정확도와 독립적으로 남는다

스레드의 곁가지에서 UN 통역사의 일자리가 화제가 되었다.
wrs는 검증이 사소한 일이 아니며 번역가의 일 대부분이 검증이라고
반박했고,[^wrs] pornel은 모델 환각이 국제 사건이 되기를 아무도 원하지 않으므로
번역의 정확성을 책임질 사람이 마지막까지 필요하다고 했다.[^pornel]
CamperBob2는 번역 모델의 정확도가 99.9%이고 교정 모델의 오류 발견율도 같다면
최종 사본에는 백만 단어당 한 단어 정도의 오역이 남는다고 계산했다.[^camperbob2]
이 계산은 두 모델의 오류가 서로 독립이라는 가정에 기대는데, 같은 계열의
모델은 비슷한 곳에서 틀릴 수 있으므로 그 가정이 성립하는지는 별도 문제다.
음성 인식의 정확도가 더 오르더라도 결과를 누가 책임지고
확인하는지는 따로 정해야 한다.

---

[^simonw]: <https://news.ycombinator.com/item?id=50801426>

[^ipsum2]: <https://news.ycombinator.com/item?id=50802024>

[^ventedmouse]: <https://news.ycombinator.com/item?id=50802688>

[^edot]: <https://news.ycombinator.com/item?id=50803139>

[^daemonologist-engine]: <https://news.ycombinator.com/item?id=50801973>

[^wahnfrieden]: <https://news.ycombinator.com/item?id=50800116>

[^jjcm]: <https://news.ycombinator.com/item?id=50800682>

[^lostmsu]: <https://news.ycombinator.com/item?id=50801125>

[^reubend]: <https://news.ycombinator.com/item?id=50801528>

[^nxtfari]: <https://news.ycombinator.com/item?id=50800331>

[^shamewow]: <https://news.ycombinator.com/item?id=50800397>

[^driverdan]: <https://news.ycombinator.com/item?id=50803318>

[^vardalab]: <https://news.ycombinator.com/item?id=50803326>

[^boomskats]: <https://news.ycombinator.com/item?id=50801003>

[^stavros]: <https://news.ycombinator.com/item?id=50803285>

[^howunfortunate]: <https://news.ycombinator.com/item?id=50800441>

[^cogman10]: <https://news.ycombinator.com/item?id=50800551>

[^bscphil-maxx]: <https://news.ycombinator.com/item?id=50800979>

[^daemonologist-diar]: <https://news.ycombinator.com/item?id=50801588>

[^bscphil-diar]: <https://news.ycombinator.com/item?id=50801501>

[^vladkens]: <https://news.ycombinator.com/item?id=50802571>

[^kshmir]: <https://news.ycombinator.com/item?id=50800543>

[^blurbleblurble]: <https://news.ycombinator.com/item?id=50802328>

[^foobarqux]: <https://news.ycombinator.com/item?id=50802569>

[^wrs]: <https://news.ycombinator.com/item?id=50800841>

[^pornel]: <https://news.ycombinator.com/item?id=50802343>

[^camperbob2]: <https://news.ycombinator.com/item?id=50801123>
