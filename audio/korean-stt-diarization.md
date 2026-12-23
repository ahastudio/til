# 한국어 화자 분리 STT 비교

## 목차

- [비교 범위](#비교-범위)
- [국내 리전에서 처리하는 서비스](#국내-리전에서-처리하는-서비스)
  - [데이터 처리와 보관](#데이터-처리와-보관)
  - [서비스별 사항](#서비스별-사항)
- [해외에서 처리하는 서비스](#해외에서-처리하는-서비스)
- [직접 운영하는 모델](#직접-운영하는-모델)
- [한국어 점수](#한국어-점수)
- [월 사용량별 요금](#월-사용량별-요금)
- [결론](#결론)
  - [가격 기준](#가격-기준)
  - [해외 서비스와의 비교](#해외-서비스와의-비교)

## 비교 범위

녹음 파일을 올려 처리하는 방식을 다루며, 사용량은 한 달 100시간까지로 본다.
요금은 화자 분리를 켠 정가이고 부가세를 뺐다.
달러 요금은 2026년 12월 23일 환율인 1달러 1,337.5원으로 바꾸었다.[^fx]

서비스는 음성을 처리하는 지역에 따라 국내와 해외로 나눈다.
정확도에는 다음 지표를 쓰며, CER, cpCER, DER은 낮을수록 좋다.

| 지표         | 뜻                                         |
| ------------ | ------------------------------------------ |
| CER          | 글자를 틀린 비율                           |
| cpCER        | 글자를 틀리거나 다른 화자의 말로 적은 비율 |
| DER          | 화자가 말한 시간을 틀리게 잡은 비율        |
| 화자 수 적중 | 녹음에 나온 화자 수를 맞힌 비율            |

## 국내 리전에서 처리하는 서비스

| 서비스                | 시간당 요금          | 파일 한도                        | 화자 수                          |
| --------------------- | -------------------- | -------------------------------- | -------------------------------- |
| Azure 배치, 한국 중부 | 241원[^azure-api]    | 화자 분리 시 240분[^azure-batch] | 36명 미만[^azure-batch]          |
| AWS Transcribe, 서울  | 482원[^aws-api]      | 8시간, 2GB[^aws-quota]           | 최대 30명[^aws-diar]             |
| RTZR(리턴제로)        | 1,000원[^rtzr-price] | 4시간, 2GB[^rtzr-file]           | 지정하거나 자동 예측[^rtzr-diar] |
| CLOVA Speech          | 1,680원[^clova]      | 6시간, 2GB[^clova]               | 최소와 최대 지정[^clova-api]     |

### 데이터 처리와 보관

| 서비스         | 원본 음성                                  | 결과                                    | 학습과 개선 활용                         |
| -------------- | ------------------------------------------ | --------------------------------------- | ---------------------------------------- |
| Azure 배치     | 고객이 지정한 저장소[^ms-privacy]          | 고객이 지정한 저장소[^ms-privacy]       | -                                        |
| AWS Transcribe | 서비스 개선용으로 저장될 수 있음[^aws-faq] | 삭제 API 제공[^aws-faq]                 | 옵트아웃 정책으로 제외 가능[^aws-optout] |
| RTZR           | 처리 후 즉시 삭제[^rtzr-privacy]           | AWS 서울 리전에 최대 3일[^rtzr-privacy] | 하지 않음[^rtzr-privacy]                 |
| CLOVA Speech   | 약관에 기간 없음[^clova-terms]             | 로그와 함께 7일[^clova-terms]           | 고객이 동의한 경우[^clova-terms]         |

### 서비스별 사항

Azure의 한국 중부 리전은 표준 모델의
빠른 전사와 배치 전사를 지원한다.[^azure-region]
MAI-Transcribe와 LLM Speech는 이 리전에서 제공하지 않는다.[^azure-region]
빠른 전사는 음성과 결과를 저장하지 않는다.[^ms-privacy]

AWS Transcribe의 요금에는 화자 분리가 들어 있다.[^aws-price]
기본 설정에서는 음성 일부가 서비스 개선을 위해 다른 리전에
저장될 수 있고, 옵트아웃하면 저장되지 않는다.[^aws-faq]

RTZR의 AI 전사 정제를 켜면 음성과 텍스트가 구글로,
AI 요약을 켜면 텍스트가 Anthropic으로 전송된다.[^rtzr-privacy]
이 기능을 쓰지 않으면 외부 AI 서비스로 보내지 않는다.[^rtzr-privacy]
요청이 몰리면 처리 시작까지 30분 이상 걸릴 수 있다.[^rtzr-file]
가입하면 10시간을 무료로 제공한다.[^rtzr-price]

CLOVA Speech의 지원 리전은 한국이다.[^clova-spec]
요금은 15초마다 인식 5원과 화자 인식 2원이고,
파일마다 15초 단위로 올림한다.[^clova]
결과 편집기를 제공하며, G.711 같은 전화망 코덱은 지원하지 않는다.[^clova]
Free 플랜은 매월 20분을 제공한다.[^clova]

다글로 API도 화자 분리를 지원한다.[^daglo-api]
개인정보 처리방침의 미국 이전 항목에 통화 녹음 파일이
들어 있어 위 표에서는 제외했다.[^daglo-privacy]

## 해외에서 처리하는 서비스

| 서비스                    | 시간당 요금             | 특징과 제한                                                     |
| ------------------------- | ----------------------- | --------------------------------------------------------------- |
| MAI-Transcribe-2.5        | 134원[^mai]             | 공개 미리보기,[^mai-blog] 화자 분리 시 길이 한도 축소[^mai-doc] |
| Grok Voice Transcribe 2.0 | 134원[^grok]            | 요금에 화자 분리 포함[^grok]                                    |
| Soniox                    | 약 134원[^soniox-price] | 처리 지역으로 미국, EU, 일본 선택[^soniox-res]                  |
| Muse Voice Transcribe 1.0 | 241원[^muse]            | 파일 10분까지, 단어별 시각 없음[^muse]                          |
| Gemini Transcribe 1       | 254원[^gemini-price]    | 화자 분리는 15분까지, 세 명 이상은 실험 단계[^gemini-doc]       |
| Scribe v3                 | 268원[^el-price]        | 최대 15시간, 화자 32명[^el-doc]                                 |
| Voxtral Mini 3.1          | 281원[^vox31]           | 공개 미리보기,[^vox31] 최대 60분[^mistral-limit]                |
| AssemblyAI STT 3.7        | 308원[^aai-price]       | 화자 분리는 추가 요금[^aai-price]                               |
| Voxtral Small 3.1         | 321원[^vox31]           | 공개 미리보기,[^vox31] 최대 60분[^mistral-limit]                |
| gpt-4o-transcribe-diarize | 약 482원[^openai-price] | 2027년 2월 26일 종료, 파일 25MB까지[^openai-stt]                |
| Deepgram Nova-3           | 약 546원[^dg-price]     | 화자 분리는 추가 요금[^dg-price]                                |
| Google Chirp 3            | 1,284원[^google-price]  | 한국어 화자 분리는 미국과 EU[^chirp-lang]                       |

MAI-Transcribe-2.5의 처리 지역은 동남아시아, 인도, 미국, 유럽이다.[^mai-doc]
Voxtral은 EU나 미국 주소로 지역을 정할 수 있고,
기본 주소는 지역을 약속하지 않는다.[^mistral-limit]
Scribe v3는 기본적으로 미국에 데이터를 저장하고,
EU, 인도, 싱가포르 환경을 별도로 제공한다.[^el-res]

OpenAI의 `gpt-transcribe`와 Cohere Transcribe 2는
화자를 나누지 않는다.[^openai-stt][^cohere]
Gladia Solaria-3는 한국어를 지원하지 않는다.[^gladia]

## 직접 운영하는 모델

가중치가 공개된 모델은 국내 리전의 GPU 서버에서 돌릴 수 있다.

| 모델                         | 라이선스               | 한 번에 처리하는 길이 |
| ---------------------------- | ---------------------- | --------------------- |
| Nemotron 3.5 Transcribe      | OpenMDW 1.1[^nemotron] | 1시간[^nemotron]      |
| MOSS-Transcribe-Diarize 0.9B | Apache 2.0[^moss]      | 90분[^moss]           |
| VibeVoice-ASR                | MIT[^vv]               | 60분[^vv]             |

Nemotron의 FP8 판은 L40S 48GB GPU에서 돌아간다.[^nemotron]
이 GPU를 쓰는 AWS g6e.2xlarge는[^g6e]
서울에서 한 시간에 2.757달러, 약 3,687원이다.[^ec2]
하루 한 시간씩 20일이면 약 73,700원, 30일 내내 켜 두면 약 265만 원이다.

## 한국어 점수

David AI의 DAIS-2는 원어민 두 사람의 대화를
21개 언어로 녹음해 채점한 평가다.[^dais]
아래는 2.3판의 한국어 결과를 cpCER 순서로 정리한 것이다.[^dais]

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
대화 길이는 최대 16분이고, 화자가 바뀌는 경계의
오차를 허용하지 않고 DER을 계산했다.[^dais]
세 명 이상의 회의는 이 평가에 들어 있지 않다.

RTZR, CLOVA Speech, Azure 표준 모델, Soniox,
Deepgram, Google Chirp 3는 이 표에 없다.

CLOVA Speech와 Azure의 한국어 CER은 다른 논문에 있다.
한 사람이 말한 평균 10.8초의 녹음 20개에서 CLOVA는 4.65%,
Azure는 5.76%였고, 엔진 사이의 차이는 통계적으로 유의하지 않았다.[^mdpi]
이 논문은 화자 분리 오류율을 수치로 제시하지 않는다.

VibeVoice-ASR는 개발사의 평가에서 한국어 cpCER 15.35%를 기록했다.[^vv-report]
MOSS-Transcribe-Diarize는 한국어를 포함한 14개 언어 대회의
화자 분리 전사 부문에서 1위를 했다.[^mlc]

## 월 사용량별 요금

| 구분 | 서비스                | 10시간   | 50시간   | 100시간   |
| ---- | --------------------- | -------- | -------- | --------- |
| 국내 | Azure 배치, 한국 중부 | 2,408원  | 12,038원 | 24,075원  |
| 국내 | AWS Transcribe, 서울  | 4,815원  | 24,075원 | 48,150원  |
| 국내 | RTZR                  | 10,000원 | 50,000원 | 100,000원 |
| 국내 | CLOVA Speech          | 16,800원 | 84,000원 | 168,000원 |
| 해외 | MAI-Transcribe-2.5    | 1,338원  | 6,688원  | 13,375원  |
| 해외 | Scribe v3             | 2,675원  | 13,375원 | 26,750원  |
| 해외 | Voxtral Small 3.1     | 3,210원  | 16,050원 | 32,100원  |

무료 제공량과 할인은 넣지 않았다.

## 결론

국내 클라우드에서 한국어 화자 분리까지 끝낼 수 있는 방법은 다섯 가지다.

| 항목             | Azure 배치                | AWS Transcribe                  | RTZR                                   | CLOVA Speech                            | Nemotron 3.5 직접 운영         |
| ---------------- | ------------------------- | ------------------------------- | -------------------------------------- | --------------------------------------- | ------------------------------ |
| 처리 지역        | 한국 중부[^azure-region]  | 서울[^aws-api]                  | AWS 서울[^rtzr-privacy]                | 한국[^clova-spec]                       | 서울 GPU 서버[^ec2]            |
| 시간당 요금      | 241원[^azure-api]         | 482원[^aws-api]                 | 1,000원[^rtzr-price]                   | 1,680원[^clova]                         | GPU 한 시간에 약 3,687원[^ec2] |
| 100시간 요금     | 24,075원                  | 48,150원                        | 100,000원                              | 168,000원                               | GPU를 켠 시간만큼              |
| 무료 제공        | -                         | 첫 12개월 매월 60분[^aws-price] | 가입 시 10시간[^rtzr-price]            | 매월 20분[^clova]                       | -                              |
| 파일 길이        | 240분[^azure-batch]       | 8시간[^aws-quota]               | 4시간[^rtzr-file]                      | 6시간[^clova]                           | 1시간[^nemotron]               |
| 원본 음성        | 고객 저장소[^ms-privacy]  | 개선용 저장 가능[^aws-faq]      | 처리 후 즉시 삭제[^rtzr-privacy]       | 약관에 기간 없음[^clova-terms]          | 직접 관리                      |
| 국내에 두는 조건 | 저장소도 한국 중부에 생성 | AI 서비스 옵트아웃[^aws-faq]    | AI 요약, 전사 정제 끄기[^rtzr-privacy] | 개선 활용에 동의하지 않음[^clova-terms] | 서버와 저장소를 국내에 생성    |
| 한국어 cpCER     | 공개 점수 없음            | 20.09%[^dais]                   | 공개 점수 없음                         | 공개 점수 없음                          | 8.94%[^dais]                   |

요금은 Azure가 가장 낮고, 데이터 삭제 조건은 RTZR가 가장 구체적이다.
결과 편집기는 CLOVA Speech에 있고,
공개된 한국어 점수는 Nemotron 3.5가 가장 좋다.
Azure, RTZR, CLOVA Speech의 정확도는 같은 녹음으로 비교해야 우열을 알 수 있다.

### 가격 기준

정확도가 비슷하다면 가격이 선택을 가르며,
이때는 Azure 한국 중부가 가장 유리하다.
100시간 기준으로 관리형 서비스의 요금 차이는 다음과 같다.

| 서비스         | 100시간 요금 | Azure와의 차이 | 같은 비용의 검수 시간 |
| -------------- | ------------ | -------------- | --------------------- |
| Azure 배치     | 24,075원     | -              | -                     |
| AWS Transcribe | 48,150원     | 24,075원       | 약 43초               |
| RTZR           | 100,000원    | 75,925원       | 약 2분 17초           |
| CLOVA Speech   | 168,000원    | 143,925원      | 약 4분 19초           |

마지막 열은 음성 한 시간당 요금 차이를
시간당 20,000원의 검수 인건비로 나눈 값이다.
음성 한 시간을 고치는 시간이 Azure보다 이만큼 넘게 줄어드는 서비스는,
요금이 더 비싸도 전체 비용이 낮다.
Azure 배치에 쓰는 저장소 요금은 넣지 않았다.

### 해외 서비스와의 비교

해외까지 넓히면 MAI-Transcribe-2.5의 cpCER이 3.58%로 가장 낮다.[^dais]
이 모델은 국내 리전에서 제공하지 않는다.[^azure-region]

---

[^fx]: ExchangeRate-API, [USD 환율](https://open.er-api.com/v6/latest/USD), 2026-12-23

[^azure-api]: Microsoft, [Azure Retail Prices API, Azure Speech 한국 중부](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20%27koreacentral%27%20and%20productName%20eq%20%27Azure%20Speech%27)

[^azure-batch]: Microsoft Learn, [Create a batch transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/batch-transcription-create)

[^aws-api]: AWS, [Amazon Transcribe 서울 리전 가격 목록](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/transcribe/current/ap-northeast-2/index.json), 2026-11-21

[^aws-quota]: AWS, [Amazon Transcribe endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html)

[^aws-diar]: AWS, [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html)

[^rtzr-price]: RTZR, [사용 요금](https://developers.rtzr.ai/docs/pricing/)

[^rtzr-file]: RTZR, [일반 STT](https://developers.rtzr.ai/docs/stt-file/)

[^rtzr-diar]: RTZR, [화자 분리](https://developers.rtzr.ai/docs/stt-file/diarization/)

[^clova]: NAVER Cloud Platform, [CLOVA Speech](https://www.ncloud.com/product/aiService/clovaSpeech)

[^clova-api]: NAVER Cloud Platform, [Object Storage 파일 인식](https://api.ncloud-docs.com/docs/ai-application-service-clovaspeech-longsentence)

[^ms-privacy]: Microsoft Learn, [Data, privacy, and security for Speech to text](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/speech-to-text/data-privacy-security)

[^aws-faq]: AWS, [Amazon Transcribe FAQs](https://aws.amazon.com/transcribe/faqs/)

[^aws-optout]: AWS, [AI services opt-out policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)

[^rtzr-privacy]: RTZR, [회원가입 화면의 개인정보 처리방침](https://developers.rtzr.ai/signup)

[^clova-terms]: NAVER Cloud Platform, [CLOVA Speech 서비스 이용약관](https://xv-ncloud.pstatic.net/images/provision/CLOVASpeech%EC%84%9C%EB%B9%84%EC%8A%A4%EC%9D%B4%EC%9A%A9%EC%95%BD%EA%B4%80_1605686254213.pdf), 2020-11-18

[^azure-region]: Microsoft Learn, [Supported regions for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/regions)

[^aws-price]: AWS, [Amazon Transcribe Pricing](https://aws.amazon.com/transcribe/pricing/)

[^clova-spec]: NAVER Cloud Platform, [CLOVA Speech 사용 준비](https://guide.ncloud-docs.com/docs/clovaspeech-spec)

[^daglo-api]: daglo, [STT 부가기능](https://developers.daglo.ai/guide/STT-Subfeatures.html)

[^daglo-privacy]: daglo, [개인정보처리방침](https://daglo.ai/d/ko/legal/developers-privacy)

[^mai]: Microsoft AI, [MAI Transcribe 2.5: The new frontier of speech recognition](https://microsoft.ai/news/mai-transcribe-2-5/), 2026-12-03

[^mai-blog]: Microsoft Foundry Blog, [MAI-Transcribe-2.5: #1 on multilingual accuracy and speed, at $0.10 per hour of audio](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/mai-transcribe-2-5-1-on-multilingual-accuracy-and-speed-at-0-10-per-hour-of-audi/4578746), 2026-12-03

[^mai-doc]: Microsoft Learn, [MAI-Transcribe](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe)

[^grok]: Grok, [Introducing Grok Voice Transcribe 2.0](https://grok.com/news/grok-voice-transcribe-2), 2026-09-18

[^soniox-price]: Soniox, [Speech-to-Text & Text-to-Speech API Pricing](https://soniox.com/pricing)

[^soniox-res]: Soniox, [Data residency](https://docs.soniox.com/data-residency)

[^muse]: Meta, [Speech to text with Muse Voice Transcribe](https://dev.meta.ai/docs/speech-to-text)

[^gemini-price]: Google AI for Developers, [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing), 2026-12-11

[^gemini-doc]: Google Cloud, [Gemini Transcribe 1](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1)

[^el-price]: ElevenLabs, [ElevenAPI Pricing For Creators And Businesses Of All Sizes](https://elevenlabs.io/pricing/api)

[^el-doc]: ElevenLabs, [Transcription](https://elevenlabs.io/docs/overview/capabilities/speech-to-text), 2026-12-18

[^vox31]: Mistral, [Voxtral 3.1 audio model family in Public Preview](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family), 2026-12-21

[^mistral-limit]: Mistral, [Known limitations](https://docs.mistral.ai/resources/known-limitations)

[^aai-price]: AssemblyAI, [Pricing](https://www.assemblyai.com/pricing)

[^openai-price]: OpenAI, [Pricing](https://developers.openai.com/api/docs/pricing)

[^openai-stt]: OpenAI, [Speech to text](https://developers.openai.com/api/docs/guides/speech-to-text)

[^dg-price]: Deepgram, [Deepgram pricing](https://deepgram.com/pricing)

[^google-price]: Google Cloud, [Speech-to-Text API Pricing](https://cloud.google.com/speech-to-text/pricing)

[^chirp-lang]: Google Cloud, [Cloud Speech-to-Text V2 supported languages](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages)

[^el-res]: ElevenLabs, [Data residency](https://elevenlabs.io/docs/overview/administration/data-residency), 2026-12-18

[^cohere]: Cohere, [Cohere Transcribe Speech Recognition Models](https://docs.cohere.com/docs/transcribe), 2026-12-07

[^gladia]: Gladia, [Supported languages](https://docs.gladia.io/chapters/language/supported-languages), 2026-09-09

[^nemotron]: Hugging Face, [nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)

[^moss]: Hugging Face, [OpenMOSS-Team/MOSS-Transcribe-Diarize](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize)

[^vv]: Hugging Face, [microsoft/VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR)

[^g6e]: AWS, [Amazon EC2 G6e Instances](https://aws.amazon.com/ec2/instance-types/g6e/)

[^ec2]: AWS, [Amazon EC2 서울 리전 가격 목록](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/ap-northeast-2/index.csv)

[^dais]: David AI, [DAIS-2: DAI-ASR-I18N-Scoreboard-2](https://research.withdavid.ai/blog/dais), 2026-12-08

[^mdpi]: Applied Sciences, [An Integrated STT-Based Multimodal Pre-Screening System for Korean Oral Presentations with an Analytics-Fitness Benchmark of Five Speech-to-Text Engines](https://www.mdpi.com/2076-3417/16/18/8936), 2026-09-09

[^vv-report]: arXiv, [VibeVoice-ASR Technical Report](https://arxiv.org/html/2601.18184)

[^mlc]: Nexdata, [Workshop on Multi-lingual Conversational Speech Language Model](https://www.nexdata.ai/competition/mlc-slm)
