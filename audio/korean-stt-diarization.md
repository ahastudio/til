# 한국어 화자 분리 STT 비교

## 목차

- [비교 기준](#비교-기준)
- [서비스와 모델](#서비스와-모델)
  - [국내 리전의 관리형 서비스](#국내-리전의-관리형-서비스)
  - [국내 서버에 설치하는 공개 모델](#국내-서버에-설치하는-공개-모델)
  - [해외 서비스](#해외-서비스)
  - [비교에서 뺀 서비스](#비교에서-뺀-서비스)
- [정확도](#정확도)
  - [국내 서비스의 CER](#국내-서비스의-cer)
  - [화자까지 채점한 점수](#화자까지-채점한-점수)
  - [점수가 비어 있는 부분](#점수가-비어-있는-부분)
- [비용](#비용)
  - [월 사용량별 요금](#월-사용량별-요금)
  - [교정비를 더한 비용](#교정비를-더한-비용)
  - [요금 차이를 넘는 정확도 차이](#요금-차이를-넘는-정확도-차이)
- [데이터와 운영 조건](#데이터와-운영-조건)
  - [보관과 학습 활용](#보관과-학습-활용)
  - [음성이 해외로 나갈 수 있는 설정](#음성이-해외로-나갈-수-있는-설정)
  - [Azure의 전사 방식](#azure의-전사-방식)
  - [처리 시간과 기능](#처리-시간과-기능)
- [실제 녹음으로 비교하는 절차](#실제-녹음으로-비교하는-절차)
- [결론](#결론)
  - [국내에서 처리하는 방법](#국내에서-처리하는-방법)
  - [해외까지 넓힐 때](#해외까지-넓힐-때)

## 비교 기준

녹음 파일을 올려 받아쓰는 방식만 다루고, 사용량은 한 달 100시간까지로 본다.
요금은 화자 분리를 켠 정가이며 부가세를 뺐다.
달러 요금은 2026년 12월 23일 환율인 1달러 1,337.5원으로 바꾸었다.[^fx]

모델 칸에는 API에 넣는 이름을 적고,
회사가 이름이나 버전을 밝히지 않으면 비공개로 적는다.
정확도 지표는 네 가지이며, 화자 수 적중만 높을수록 좋고 나머지는 낮을수록 좋다.

| 지표         | 뜻                                         |
| ------------ | ------------------------------------------ |
| CER          | 글자를 틀린 비율                           |
| cpCER        | 글자를 틀리거나 다른 화자의 말로 적은 비율 |
| DER          | 화자가 말한 시간을 틀리게 잡은 비율        |
| 화자 수 적중 | 녹음에 나온 화자 수를 맞힌 비율            |

## 서비스와 모델

### 국내 리전의 관리형 서비스

| 서비스                 | 모델                                                         | 처리 지역                | 시간당 요금          | 파일 한도                        | 화자 수                          |
| ---------------------- | ------------------------------------------------------------ | ------------------------ | -------------------- | -------------------------------- | -------------------------------- |
| Azure 배치 전사        | `ko-KR` 기본 모델, 버전 비공개[^azure-batch]                 | 한국 중부[^azure-region] | 241원[^azure-api]    | 화자 분리 시 240분[^azure-batch] | 36명 미만[^azure-batch]          |
| Azure 빠른 전사        | Azure Transcribe, 버전 비공개[^ms-fast]                      | 한국 중부[^azure-region] | 482원[^azure-page]   | 5시간 미만, 500MB 미만[^ms-fast] | 최대 수를 지정[^ms-fast]         |
| Amazon Transcribe 배치 | `ko-KR` 표준 모델, 이름과 버전 비공개[^aws-lang]             | 서울[^aws-api]           | 482원[^aws-api]      | 8시간, 2GB[^aws-quota]           | 최대 30명[^aws-diar]             |
| RTZR 일반 STT          | `sommers`[^rtzr-model]                                       | AWS 서울[^rtzr-privacy]  | 1,000원[^rtzr-price] | 4시간, 2GB[^rtzr-file]           | 지정하거나 자동 예측[^rtzr-diar] |
| CLOVA Speech 장문 인식 | 엔진 이름 비공개, 버전은 응답의 `version`에 표시[^clova-api] | 한국[^clova-spec]        | 1,680원[^clova]      | 6시간, 2GB[^clova]               | 최소와 최대 지정[^clova-api]     |

RTZR는 OpenAI Whisper를 한국어로 추가 학습한 `whisper` 모델도 같은
요금으로 제공한다.[^rtzr-model][^rtzr-price]
CLOVA Speech의 요금은 15초마다 인식 5원과 화자 인식 2원이며,
파일마다 15초 단위로 올림한다.[^clova]

### 국내 서버에 설치하는 공개 모델

가중치가 공개된 모델은 국내 리전의 GPU 서버에서 돌릴 수 있다.
모델 칸에는 Hugging Face 저장소 이름을 적는다.

| 모델                                            | 라이선스               | 한 번에 처리하는 길이 |
| ----------------------------------------------- | ---------------------- | --------------------- |
| `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` | OpenMDW 1.1[^nemotron] | 1시간[^nemotron]      |
| `OpenMOSS-Team/MOSS-Transcribe-Diarize`(0.9B)   | Apache 2.0[^moss]      | 90분[^moss]           |
| `microsoft/VibeVoice-ASR`                       | MIT[^vv]               | 60분[^vv]             |

Nemotron의 8비트 판은 이름 끝에 `-FP8`이 붙으며,
L40S 48GB GPU에서 돌아간다.[^nemotron]

### 해외 서비스

| 회사       | 모델                                     | 시간당 요금             | 특징과 제한                                                     |
| ---------- | ---------------------------------------- | ----------------------- | --------------------------------------------------------------- |
| Microsoft  | `MAI-Transcribe-2.5`[^mai-doc]           | 134원[^mai]             | 공개 미리보기,[^mai-blog] 화자 분리 시 길이 한도 축소[^mai-doc] |
| xAI        | `grok-voice-transcribe-2.0`[^grok-doc]   | 134원[^grok]            | 요금에 화자 분리 포함[^grok]                                    |
| Soniox     | `stt-async-v6`[^soniox-model]            | 약 134원[^soniox-price] | 처리 지역으로 미국, EU, 일본 선택[^soniox-res]                  |
| Meta       | `muse-voice-transcribe-1.0`[^muse]       | 241원[^muse]            | 파일 10분까지, 단어별 시각 없음[^muse]                          |
| Google     | `gemini-transcribe-1`[^gemini-doc]       | 254원[^gemini-price]    | 화자 분리는 15분까지, 세 명 이상은 실험 단계[^gemini-doc]       |
| ElevenLabs | `scribe_v3`[^dais-code]                  | 268원[^el-price]        | 최대 15시간, 화자 32명[^el-doc]                                 |
| Mistral    | `voxtral-mini-transcribe-3-1`[^vox31]    | 281원[^vox31]           | 공개 미리보기,[^vox31] 최대 60분[^mistral-limit]                |
| AssemblyAI | `assemblyai-stt-3-7`[^aai-lang]          | 308원[^aai-price]       | 화자 분리는 추가 요금[^aai-price]                               |
| Mistral    | `voxtral-small-transcribe-3-1`[^vox31]   | 321원[^vox31]           | 공개 미리보기,[^vox31] 최대 60분[^mistral-limit]                |
| OpenAI     | `gpt-4o-transcribe-diarize`[^openai-stt] | 약 482원[^openai-price] | 2027년 2월 26일 종료, 파일 25MB까지[^openai-stt]                |
| Deepgram   | `nova-3`와 화자 분리 모델 `v2`[^dg-diar] | 약 546원[^dg-price]     | 화자 분리는 추가 요금[^dg-price]                                |
| Google     | `chirp_3`[^chirp-lang]                   | 1,284원[^google-price]  | 한국어 화자 분리는 미국과 EU[^chirp-lang]                       |

`MAI-Transcribe-2.5`의 처리 지역은 동남아시아, 인도, 미국, 유럽이다.[^mai-doc]
Voxtral은 EU나 미국 주소로 지역을 정할 수 있고,
기본 주소는 지역을 약속하지 않는다.[^mistral-limit]
`scribe_v3`는 기본적으로 미국에 데이터를 저장하고,
EU, 인도, 싱가포르 환경을 별도로 제공한다.[^el-res]

### 비교에서 뺀 서비스

| 서비스                  | 뺀 이유                                                                        |
| ----------------------- | ------------------------------------------------------------------------------ |
| OpenAI `gpt-transcribe` | 화자를 나누지 않음[^openai-stt]                                                |
| Cohere Transcribe 2     | 화자를 나누지 않음[^cohere]                                                    |
| Gladia Solaria-3        | 한국어를 지원하지 않음[^gladia]                                                |
| 다글로 API              | 화자는 나누지만,[^daglo-api] 통화 녹음이 미국 이전 항목에 포함[^daglo-privacy] |

## 정확도

### 국내 서비스의 CER

다음은 국내 서비스를 한국어로 비교한 두 자료의 결과다.
음성과 채점 조건이 서로 달라, 같은 열 안에서만 비교할 수 있다.

| 서비스            | 독립 연구, 회의[^mdpi2] | RTZR 운영사, 7종 평균[^rtzr-bench] | RTZR 운영사, 회의[^rtzr-bench] | RTZR 운영사, 상담[^rtzr-bench] | RTZR 운영사, 저음질 전화망[^rtzr-bench] |
| ----------------- | ----------------------- | ---------------------------------- | ------------------------------ | ------------------------------ | --------------------------------------- |
| RTZR              | -                       | 5.91%                              | 6.74%                          | 3.51%                          | 4.40%                                   |
| CLOVA Speech      | 6.56%                   | 7.52%                              | 7.63%                          | 4.91%                          | 6.49%                                   |
| Azure             | 8.46%, 실시간 API       | 10.88%, 배치 전사                  | 9.95%                          | 7.80%                          | 9.87%                                   |
| Amazon Transcribe | -                       | 11.11%                             | 9.65%                          | 7.78%                          | 7.59%                                   |

독립 연구는 2026년 12월에 나온 논문으로,
AI Hub의 회의 180건에서 뽑은 발화 1,000개를 썼다.[^mdpi2]
CLOVA Speech와 Azure의 차이는 1.89%포인트이고,
95% 신뢰구간은 1.48~2.32%포인트다.[^mdpi2]
정답의 표기 규칙을 바꾸면 차이가 0.80%포인트까지 줄지만
순서는 바뀌지 않는다.[^mdpi2]
Azure는 한국 중부의 실시간 API인 conversation v1로 호출했다.[^mdpi2]

RTZR 운영사인 리턴제로는 AI-Hub 데이터셋마다 문장 3,000개를 뽑아 쟀고,
2025년 8월에 마지막으로 갱신했다.[^rtzr-bench]
Azure와 Amazon Transcribe의 평균은 ‘주요 영역별 회의’ 데이터에서
18.19%와 25.98%로 크게 나빠진 영향을 받았다.[^rtzr-bench]
자사 제품이 들어 있는 비교이며,
리턴제로 항목이 `sommers`인지는 표에 적혀 있지 않다.

다른 두 논문도 CLOVA Speech에 유리한 결과를 냈다.
저음질 전화 음성으로 다섯 API를 비교한 논문은 CLOVA,
Whisper, RTZR를 권했다.[^kci]
국회 본회의 영상을 쓴 논문에서는 CLOVA Speech의 평균 CER이
6.18%로 세 모델 가운데 가장 낮았다.[^jbe]

### 화자까지 채점한 점수

David AI의 DAIS-2는 원어민 두 사람의 대화를 녹음해 채점한 평가다.[^dais]
다음은 2.3판의 한국어 결과를 cpCER 순서로 적은 것이다.[^dais]

| 시스템                       | cpCER  | CER    | DER    | 화자 수 적중 |
| ---------------------------- | ------ | ------ | ------ | ------------ |
| MAI-Transcribe-2.5           | 3.58%  | 2.75%  | 23.93% | 99.62%       |
| MAI-Transcribe-2             | 4.16%  | 2.65%  | 27.22% | 98.87%       |
| Voxtral Small Transcribe 3.1 | 6.09%  | 3.82%  | 32.76% | 98.11%       |
| Voxtral Mini Transcribe 3.1  | 6.10%  | 3.92%  | 32.82% | 99.62%       |
| Nemotron 3.5 Transcribe      | 8.94%  | 5.95%  | 19.19% | 99.62%       |
| Scribe v2                    | 11.47% | 6.13%  | 31.40% | 100%         |
| Gemini Transcribe 1          | 11.70% | 5.87%  | 38.83% | 100%         |
| Scribe v3                    | 12.08% | 5.21%  | 31.34% | 100%         |
| Muse Voice Transcribe 1.0    | 16.69% | 6.23%  | 43.71% | 98.87%       |
| Gemini 3.5 Transcribe        | 17.78% | 6.18%  | 31.02% | 97.74%       |
| AssemblyAI STT 3.7           | 18.56% | 6.36%  | 40.45% | 100%         |
| Grok Voice Transcribe 2.0    | 18.98% | 5.17%  | 25.21% | 99.62%       |
| AWS Transcribe               | 20.09% | 5.28%  | 34.97% | 93.96%       |
| gpt-4o-transcribe-diarize    | 20.58% | 13.63% | 41.39% | 72.45%       |
| Azure LLM Speech             | 24.95% | 5.18%  | 36.04% | 78.49%       |

CER은 화자별로 따로 녹음한 채널에서,
나머지 지표는 두 채널을 하나로 섞은 음성에서 쟀다.[^dais]
대화는 최대 16분이고, 세 명 이상의 회의는 들어 있지 않다.[^dais]
AWS Transcribe는 미국 `us-east-2` 리전에서,
Nemotron은 8비트 판이 아닌 원본으로 쟀다.[^dais-code]

DAIS-2에 없는 모델의 한국어 결과는 다음과 같다.

| 모델                                    | 결과                                | 조건                                  |
| --------------------------------------- | ----------------------------------- | ------------------------------------- |
| Azure `ConversationTranscriber`         | CER 10.32%, cpCER 23.97%[^vv-paper] | 실시간 API, 미국 `eastus2`[^vv-paper] |
| `microsoft/VibeVoice-ASR`               | cpCER 15.35%[^vv-report]            | 개발사의 자체 평가[^vv-report]        |
| `OpenMOSS-Team/MOSS-Transcribe-Diarize` | 화자 분리 전사 부문 1위[^mlc]       | 한국어를 포함한 14개 언어 대회[^mlc]  |

### 점수가 비어 있는 부분

위 평가들에는 다음 네 가지의 한국어 화자 분리 점수가 없다.

- Azure 배치 전사의 `ko-KR` 기본 모델
- Azure 빠른 전사의 Azure Transcribe
- RTZR의 `sommers`
- CLOVA Speech의 장문 인식 엔진

짧은 한국어 녹음 20개를 쓴 논문이 CLOVA Speech의 화자 분리에 가장 높은 등급을,
Azure에 그다음 등급을 주었지만 수치는 적지 않았다.[^mdpi]

## 비용

### 월 사용량별 요금

| 처리 지역 | 서비스                         | 10시간   | 50시간   | 100시간   |
| --------- | ------------------------------ | -------- | -------- | --------- |
| 국내      | Azure 배치 전사                | 2,408원  | 12,038원 | 24,075원  |
| 국내      | Azure 빠른 전사                | 4,815원  | 24,075원 | 48,150원  |
| 국내      | Amazon Transcribe 배치         | 4,815원  | 24,075원 | 48,150원  |
| 국내      | RTZR 일반 STT                  | 10,000원 | 50,000원 | 100,000원 |
| 국내      | CLOVA Speech 장문 인식         | 16,800원 | 84,000원 | 168,000원 |
| 해외      | `MAI-Transcribe-2.5`           | 1,338원  | 6,688원  | 13,375원  |
| 해외      | `scribe_v3`                    | 2,675원  | 13,375원 | 26,750원  |
| 해외      | `voxtral-small-transcribe-3-1` | 3,210원  | 16,050원 | 32,100원  |

무료 제공량, 할인, Azure 배치 전사에 쓰는 저장소 요금은 넣지 않았다.
RTZR는 가입할 때 10시간을,[^rtzr-price]
CLOVA Speech의 Free 플랜은 매월 20분을 무료로 준다.[^clova]

직접 설치할 때는 사용량이 아니라 서버를 켠 시간에 요금이 붙는다.
L40S를 쓰는 AWS g6e.2xlarge는[^g6e] 서울에서 한 시간에 약 3,687원이다.[^ec2]
하루 한 시간씩 20일이면 약 73,700원, 30일 내내 켜 두면 약 265만 원이다.

### 교정비를 더한 비용

받아쓴 글을 사람이 고친다면 정확도 차이도 비용이 된다.
다음 세 가지를 가정하면 CER 1%포인트는 음성 한 시간당 약 2,500원이다.

- 음성 한 시간에 15,000자
- 틀린 글자 하나를 고치는 데 3초
- 검수 인건비 시간당 20,000원

100시간의 요금과 교정비를 더하면 다음과 같다.

| 서비스                 | 요금      | 합계, 독립 연구의 CER        | 합계, RTZR 운영사의 CER |
| ---------------------- | --------- | ---------------------------- | ----------------------- |
| RTZR 일반 STT          | 100,000원 | -                            | 약 158만 원             |
| CLOVA Speech 장문 인식 | 168,000원 | 약 181만 원                  | 약 205만 원             |
| Azure 배치 전사        | 24,075원  | 약 214만 원, 실시간 API 점수 | 약 274만 원             |
| Amazon Transcribe 배치 | 48,150원  | -                            | 약 283만 원             |

화자를 잘못 나눈 부분을 고치는 비용은 들어 있지 않다.

### 요금 차이를 넘는 정확도 차이

다음은 Azure 배치 전사보다 CER이
얼마나 낮아야 비싼 요금이 상쇄되는지 계산한 값이다.

| 글자당 교정 시간 | RTZR 일반 STT | CLOVA Speech 장문 인식 |
| ---------------- | ------------- | ---------------------- |
| 1초              | 0.91%포인트   | 1.73%포인트            |
| 3초              | 0.30%포인트   | 0.58%포인트            |
| 5초              | 0.18%포인트   | 0.35%포인트            |

RTZR 운영사의 측정에서는 RTZR가 4.97%포인트,
CLOVA Speech가 3.36%포인트 낮아 모든 기준을 넘는다.[^rtzr-bench]
독립 연구에서 CLOVA Speech가 낮은 폭은 1.89%포인트이며,[^mdpi2]
글자당 1초일 때는 기준을 조금 넘는 정도다.
받아쓴 글을 고치지 않고 쓰면 교정비는 없지만 오류가 그대로 남는다.

## 데이터와 운영 조건

### 보관과 학습 활용

| 서비스            | 원본 음성                                  | 결과                                                              | 학습과 개선 활용                         |
| ----------------- | ------------------------------------------ | ----------------------------------------------------------------- | ---------------------------------------- |
| Azure 배치 전사   | 고객이 지정한 저장소[^ms-privacy]          | 고객 저장소 또는 Microsoft 관리 저장소에 6시간~31일[^azure-batch] | -                                        |
| Azure 빠른 전사   | 저장하지 않음[^ms-privacy]                 | 저장하지 않음[^ms-privacy]                                        | -                                        |
| Amazon Transcribe | 서비스 개선용으로 저장될 수 있음[^aws-faq] | 삭제 API 제공[^aws-faq]                                           | 옵트아웃 정책으로 제외 가능[^aws-optout] |
| RTZR              | 처리 후 즉시 삭제[^rtzr-privacy]           | AWS 서울 리전에 최대 3일[^rtzr-privacy]                           | 하지 않음[^rtzr-privacy]                 |
| CLOVA Speech      | 약관에 기간 없음[^clova-terms]             | 로그와 함께 7일[^clova-terms]                                     | 고객이 동의한 경우[^clova-terms]         |

### 음성이 해외로 나갈 수 있는 설정

국내 리전을 골라도 설정에 따라 데이터가 해외로 나갈 수 있다.
Amazon Transcribe는 기본 설정에서 음성 일부를 서비스 개선용으로 다른 리전에
저장할 수 있고, 옵트아웃하면 저장하지 않는다.[^aws-faq]
RTZR는 AI 전사 정제를 켜면 음성과 텍스트를 구글로,
AI 요약을 켜면 텍스트를 Anthropic으로 보낸다.[^rtzr-privacy]

### Azure의 전사 방식

배치 전사는 모델이 아니라 처리 방식의 이름이다.
저장소에 올린 파일을 작업으로 등록하면 순서대로 처리하고,
끝난 뒤 결과를 가져간다.[^azure-batch-overview]
빠른 전사는 파일을 보내면 같은 요청에서 결과를 돌려준다.[^ms-fast]

| 모델                                 | 한국 중부           |
| ------------------------------------ | ------------------- |
| `ko-KR` 기본 모델(배치 전사)         | 가능[^azure-region] |
| Azure Transcribe(빠른 전사)          | 가능[^azure-region] |
| Custom Speech(기본 모델을 추가 학습) | 가능[^azure-region] |
| Azure LLM Speech                     | 불가[^azure-region] |
| MAI-Transcribe-2, MAI-Transcribe-2.5 | 불가[^azure-region] |
| Whisper(배치 전사용)                 | 불가[^azure-region] |

배치 전사와 빠른 전사는 모두 한국어를 지원한다.[^azure-lang]
배치 전사는 모델을 지정하지 않으면 언어별 최신 기본 모델을 쓴다.[^azure-model]
구독 키로 기본 모델 목록 API를 호출하면
모델의 이름과 생성일을 볼 수 있다.[^azure-models-api]

### 처리 시간과 기능

| 서비스            | 처리 시간                                                                 | 기능                                                    |
| ----------------- | ------------------------------------------------------------------------- | ------------------------------------------------------- |
| Azure 배치 전사   | 혼잡할 때 시작까지 최대 30분, 완료까지 최대 24시간[^azure-batch-overview] | 요금에 화자 분리 포함[^azure-page]                      |
| RTZR              | 혼잡할 때 시작까지 30분 이상[^rtzr-file]                                  | 전사 정제와 요약은 선택 기능[^rtzr-privacy]             |
| Amazon Transcribe | -                                                                         | 요금에 화자 분리 포함[^aws-price]                       |
| CLOVA Speech      | -                                                                         | 결과 편집기 제공, G.711 같은 전화망 코덱 미지원[^clova] |

## 실제 녹음으로 비교하는 절차

국내 서비스는 화자 분리 점수가 비어 있어,
실제 녹음으로 재야 순서를 정할 수 있다.

1. 실제로 처리할 녹음에서 약 100분을 고른다
2. 화자 수, 음질, 말 겹침이 다른 녹음을 섞는다
3. 사람이 화자 이름까지 적은 정답 전사를 만든다
4. 정답과 결과에 같은 표기 규칙을 적용한다
5. 서비스마다 CER, cpCER, 화자 수 적중을 잰다
6. 틀린 곳을 고치는 데 걸린 시간을 함께 잰다

100분은 음성 102.6분을 쓴[^mdpi2-repo] 독립 연구의 규모에 맞춘 것이다.
표기 규칙을 맞추지 않으면 점수가 크게 달라진다.
그 연구에서 정답의 표기 기호를 정리하지 않자 전체 CER이
9.38%에서 13.29%로 올라갔다.[^mdpi2]
국내 관리형 서비스 다섯 가지에 100분을 모두 넣는 요금은 약 6,500원이다.

## 결론

### 국내에서 처리하는 방법

| 방법                      | 모델                            | CER, 독립 연구            | CER, RTZR 운영사    | cpCER, DAIS-2 | 100시간 요금         | 국내에 두는 조건            |
| ------------------------- | ------------------------------- | ------------------------- | ------------------- | ------------- | -------------------- | --------------------------- |
| RTZR 일반 STT             | `sommers`                       | -                         | 5.91%[^rtzr-bench]  | -             | 100,000원            | AI 요약, 전사 정제 끄기     |
| CLOVA Speech 장문 인식    | 엔진 이름 비공개                | 6.56%[^mdpi2]             | 7.52%[^rtzr-bench]  | -             | 168,000원            | 개선 활용에 동의하지 않음   |
| Azure 배치 전사           | `ko-KR` 기본 모델               | 8.46%, 실시간 API[^mdpi2] | 10.88%[^rtzr-bench] | -             | 24,075원             | 저장소도 한국 중부에 생성   |
| Azure 빠른 전사           | Azure Transcribe                | -                         | -                   | -             | 48,150원             | 한국 중부 리소스로 호출     |
| Amazon Transcribe 배치    | `ko-KR` 표준 모델               | -                         | 11.11%[^rtzr-bench] | 20.09%[^dais] | 48,150원             | AI 서비스 옵트아웃          |
| 서울 GPU 서버에 직접 설치 | Nemotron 3.5 Transcribe 30B-A4B | -                         | -                   | 8.94%[^dais]  | 한 시간에 약 3,687원 | 서버와 저장소를 국내에 생성 |

‘-’는 해당 평가에 점수가 없다는 뜻이며,
정확도는 같은 열 안에서만 비교할 수 있다.

RTZR는 CLOVA Speech보다 싸고 CER도 낮지만, 근거가 운영사의 측정이다.
CLOVA Speech는 가장 비싸지만,
Azure보다 정확하다는 결과가 독립 연구에서도 나왔다.[^mdpi2]
Azure 배치 전사는 요금이 가장 싸지만, 결과를 사람이
고친다면 교정비까지 더한 비용은 두 서비스보다 높게 계산된다.

GPU 서버를 운영할 수 있다면 Nemotron 3.5 Transcribe도 후보다.
국내에서 쓸 수 있으면서 화자까지 채점한 점수가
있는 방법 가운데 cpCER이 가장 낮다.[^dais]

남은 변수는 RTZR, CLOVA Speech,
Azure의 화자 분리 정확도이며, 실제 녹음으로 비교해야 알 수 있다.

### 해외까지 넓힐 때

| 모델                           | cpCER         | 100시간 요금 |
| ------------------------------ | ------------- | ------------ |
| `MAI-Transcribe-2.5`           | 3.58%[^dais]  | 13,375원     |
| `voxtral-small-transcribe-3-1` | 6.09%[^dais]  | 32,100원     |
| `scribe_v3`                    | 12.08%[^dais] | 26,750원     |

`MAI-Transcribe-2.5`는 DAIS-2에서 cpCER이 가장 낮고, 국내 서비스보다 싸다.
음성을 해외로 보내도 된다면 이 모델이 첫 비교 대상이다.

---

[^fx]: ExchangeRate-API, [USD 환율](https://open.er-api.com/v6/latest/USD), 2026-12-23

[^azure-batch]: Microsoft Learn, [Create a batch transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/batch-transcription-create)

[^azure-region]: Microsoft Learn, [Supported regions for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/regions)

[^azure-api]: Microsoft, [Azure Retail Prices API, Azure Speech 한국 중부](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20%27koreacentral%27%20and%20productName%20eq%20%27Azure%20Speech%27)

[^ms-fast]: Microsoft Learn, [Use the fast transcription API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/fast-transcription-create)

[^azure-page]: Microsoft, [Pricing - Azure Speech in Foundry Tools](https://azure.microsoft.com/en-us/pricing/details/speech/)

[^aws-lang]: AWS, [Supported languages and language-specific features](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html)

[^aws-api]: AWS, [Amazon Transcribe 서울 리전 가격 목록](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/transcribe/current/ap-northeast-2/index.json), 2026-11-21

[^aws-quota]: AWS, [Amazon Transcribe endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html)

[^aws-diar]: AWS, [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html)

[^rtzr-model]: RTZR, [음성인식 모델](https://developers.rtzr.ai/docs/stt-file/model/)

[^rtzr-privacy]: RTZR, [회원가입 화면의 개인정보 처리방침](https://developers.rtzr.ai/signup)

[^rtzr-price]: RTZR, [사용 요금](https://developers.rtzr.ai/docs/pricing/)

[^rtzr-file]: RTZR, [일반 STT](https://developers.rtzr.ai/docs/stt-file/)

[^rtzr-diar]: RTZR, [화자 분리](https://developers.rtzr.ai/docs/stt-file/diarization/)

[^clova-api]: NAVER Cloud Platform, [Object Storage 파일 인식](https://api.ncloud-docs.com/docs/ai-application-service-clovaspeech-longsentence)

[^clova-spec]: NAVER Cloud Platform, [CLOVA Speech 사용 준비](https://guide.ncloud-docs.com/docs/clovaspeech-spec)

[^clova]: NAVER Cloud Platform, [CLOVA Speech](https://www.ncloud.com/product/aiService/clovaSpeech)

[^nemotron]: Hugging Face, [nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)

[^moss]: Hugging Face, [OpenMOSS-Team/MOSS-Transcribe-Diarize](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize)

[^vv]: Hugging Face, [microsoft/VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR)

[^mai-doc]: Microsoft Learn, [MAI-Transcribe](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe)

[^mai]: Microsoft AI, [MAI Transcribe 2.5: The new frontier of speech recognition](https://microsoft.ai/news/mai-transcribe-2-5/), 2026-12-03

[^mai-blog]: Microsoft Foundry Blog, [MAI-Transcribe-2.5: #1 on multilingual accuracy and speed, at $0.10 per hour of audio](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/mai-transcribe-2-5-1-on-multilingual-accuracy-and-speed-at-0-10-per-hour-of-audi/4578746), 2026-12-03

[^grok-doc]: SpaceXSI Docs, [Speech to Text](https://docs.grok.com/developers/model-capabilities/audio/speech-to-text), 2026-12-16

[^grok]: Grok, [Introducing Grok Voice Transcribe 2.0](https://grok.com/news/grok-voice-transcribe-2), 2026-09-18

[^soniox-model]: Soniox, [Models](https://docs.soniox.com/stt/models)

[^soniox-price]: Soniox, [Speech-to-Text & Text-to-Speech API Pricing](https://soniox.com/pricing)

[^soniox-res]: Soniox, [Data residency](https://docs.soniox.com/data-residency)

[^muse]: Meta, [Speech to text with Muse Voice Transcribe](https://dev.meta.ai/docs/speech-to-text)

[^gemini-doc]: Google Cloud, [Gemini Transcribe 1](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1)

[^gemini-price]: Google AI for Developers, [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing), 2026-12-11

[^dais-code]: GitHub, [withdavid-ai/dai-asr-i18n](https://github.com/withdavid-ai/dai-asr-i18n)

[^el-price]: ElevenLabs, [ElevenAPI Pricing For Creators And Businesses Of All Sizes](https://elevenlabs.io/pricing/api)

[^el-doc]: ElevenLabs, [Transcription](https://elevenlabs.io/docs/overview/capabilities/speech-to-text), 2026-12-18

[^vox31]: Mistral, [Voxtral 3.1 audio model family in Public Preview](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family), 2026-12-21

[^mistral-limit]: Mistral, [Known limitations](https://docs.mistral.ai/resources/known-limitations)

[^aai-lang]: AssemblyAI, [Supported Languages](https://www.assemblyai.com/docs/pre-recorded-audio/supported-languages), 2026-12-22

[^aai-price]: AssemblyAI, [Pricing](https://www.assemblyai.com/pricing)

[^openai-stt]: OpenAI, [Speech to text](https://developers.openai.com/api/docs/guides/speech-to-text)

[^openai-price]: OpenAI, [Pricing](https://developers.openai.com/api/docs/pricing)

[^dg-diar]: Deepgram, [Speaker Diarization](https://developers.deepgram.com/docs/diarization), 2026-11-07

[^dg-price]: Deepgram, [Deepgram pricing](https://deepgram.com/pricing)

[^chirp-lang]: Google Cloud, [Cloud Speech-to-Text V2 supported languages](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages)

[^google-price]: Google Cloud, [Speech-to-Text API Pricing](https://cloud.google.com/speech-to-text/pricing)

[^el-res]: ElevenLabs, [Data residency](https://elevenlabs.io/docs/overview/administration/data-residency), 2026-12-18

[^cohere]: Cohere, [Cohere Transcribe Speech Recognition Models](https://docs.cohere.com/docs/transcribe), 2026-12-07

[^gladia]: Gladia, [Supported languages](https://docs.gladia.io/chapters/language/supported-languages), 2026-09-09

[^daglo-api]: daglo, [STT 부가기능](https://developers.daglo.ai/guide/STT-Subfeatures.html)

[^daglo-privacy]: daglo, [개인정보처리방침](https://daglo.ai/d/ko/legal/developers-privacy)

[^mdpi2]: Applied Sciences, [Reference Markup Changes How Far Apart Korean Speech-to-Text Engines Appear: A 1000-Utterance, 180-Meeting Benchmark of Five Commercial Engines](https://www.mdpi.com/2076-3417/16/23/12127), 2026-12-07

[^rtzr-bench]: GitHub, [rtzr/Awesome-Korean-Speech-Recognition](https://github.com/rtzr/Awesome-Korean-Speech-Recognition), 2025-08-15

[^kci]: 한국학술지인용색인, [저음질 한국어 전화 상담에서의 상용 자동 음성 인식 API 성능 비교 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003053349), 2024-02

[^jbe]: 방송공학회논문지, [국회방송 환경에서 AI 음성 인식 모델의 다중 구간 성능 비교 및 폐쇄 자막 자동 생성 연구](https://ksbe-jbe.org/_common/do.php?a=full&b=13&bidx=4562&aidx=50969), 2026-09

[^dais]: David AI, [DAIS-2: DAI-ASR-I18N-Scoreboard-2](https://research.withdavid.ai/blog/dais), 2026-12-08

[^vv-paper]: arXiv, [VibeVoice-ASR-Streaming Technical Report](https://arxiv.org/html/2609.02812), 2026-09-10

[^vv-report]: arXiv, [VibeVoice-ASR Technical Report](https://arxiv.org/html/2601.18184)

[^mlc]: Nexdata, [Workshop on Multi-lingual Conversational Speech Language Model](https://www.nexdata.ai/competition/mlc-slm)

[^mdpi]: Applied Sciences, [An Integrated STT-Based Multimodal Pre-Screening System for Korean Oral Presentations with an Analytics-Fitness Benchmark of Five Speech-to-Text Engines](https://www.mdpi.com/2076-3417/16/18/8936), 2026-09-09

[^g6e]: AWS, [Amazon EC2 G6e Instances](https://aws.amazon.com/ec2/instance-types/g6e/)

[^ec2]: AWS, [Amazon EC2 서울 리전 가격 목록](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/ap-northeast-2/index.csv)

[^ms-privacy]: Microsoft Learn, [Data, privacy, and security for Speech to text](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/speech-to-text/data-privacy-security)

[^aws-faq]: AWS, [Amazon Transcribe FAQs](https://aws.amazon.com/transcribe/faqs/)

[^aws-optout]: AWS, [AI services opt-out policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)

[^clova-terms]: NAVER Cloud Platform, [CLOVA Speech 서비스 이용약관](https://xv-ncloud.pstatic.net/images/provision/CLOVASpeech%EC%84%9C%EB%B9%84%EC%8A%A4%EC%9D%B4%EC%9A%A9%EC%95%BD%EA%B4%80_1605686254213.pdf), 2020-11-18

[^azure-batch-overview]: Microsoft Learn, [Batch transcription overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/batch-transcription), 2026-06-25

[^azure-lang]: Microsoft Learn, [Language and Voice Support for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support)

[^azure-model]: Microsoft Learn, [Model lifecycle of custom speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-custom-speech-model-and-endpoint-lifecycle)

[^azure-models-api]: Microsoft Learn, [Models - List Base Models](https://learn.microsoft.com/en-us/rest/api/speechtotext/models/list-base-models?view=rest-speechtotext-2025-10-15)

[^aws-price]: AWS, [Amazon Transcribe Pricing](https://aws.amazon.com/transcribe/pricing/)

[^mdpi2-repo]: GitHub, [AeCeCi/STT-Meeting-CER-Benchmark](https://github.com/AeCeCi/STT-Meeting-CER-Benchmark)
