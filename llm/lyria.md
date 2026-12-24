# Lyria - Google DeepMind의 AI 음악 생성 모델

<https://deepmind.google/models/lyria/>

## 소개

Google DeepMind가 만드는 음악 생성 모델이다.
글이나 사진이나 연주를 받아 노래와 여러 악기가 담긴 음원을 만든다.
2023년 11월의 첫 모델은 YouTube Shorts의 배경 음악을 위한 도구였다.
2026년 12월 15일에 나온 Lyria 4는 이미 만든 곡의
일부를 고치는 편집 기능을 앞세운다.

## 모델과 이용 경로

| 모델         | 공개             | 길이        | 입력                      | 쓰는 곳                             |
| ------------ | ---------------- | ----------- | ------------------------- | ----------------------------------- |
| Lyria 4      | 2026년 12월 15일 | 45초~5분    | 글, 노래가 없는 연주 음원 | Google Flow Music, Google AI Studio |
| Lyria 3.5    | 2026년 9월 3일   | 최대 약 3분 | 글, 사진                  | Gemini 앱, Gemini API               |
| Lyria 3 Clip | 미리보기 판      | 30초        | 글, 사진                  | Gemini API                          |

이 표의 길이와 입력은 Gemini API 문서의 값이다.[^api]
API에서 Lyria 4는 유료 등급에서만 쓸 수 있고,
편집을 포함한 요청 한 번에 0.10달러이다.[^api]
실시간으로 음악을 이어 만들던 Lyria RealTime API는
2026년 12월 15일에 종료되었다.[^api]
Gemini 앱의 음악 생성은 18세 이상만 쓸 수 있다.

## 주요 기능

### 만들기

Lyria 4는 글로 적은 설명과 직접 쓴 가사로 곡 전체를 만든다.
흥얼거린 가락을 악기 연주로 바꾸거나,
악기 하나의 소리를 바탕으로 나머지 편곡을 채울 수도 있다.
다만 API에서는 참고 음원으로 노래나 말소리가 없는 연주만 받는다.[^api]

### 고치기

- 짧은 음원이나 주제를 최대 5분 길이의 곡으로 늘린다.
- 곡의 한 부분만 다시 만들거나 빈 곳을 채운다.
- 가락과 창법을 유지하면서 가사를 바꾸거나 다른 언어로 옮긴다.
- 드럼, 베이스, 보컬처럼 나뉜 stem(악기별 음원)을 따로 떼거나 바꾼다.
- 가락과 보컬을 유지하면서 장르를 바꾼다.

복잡한 박자 변화, 긴 전환부,
일부 언어의 가사 발음은 아직 개선하고 있는 부분이라고 밝힌다.

## 저작권과 안전장치

### 만든 음악의 권리

Google 서비스 약관은 서비스로 만든 독창적인 콘텐츠에
대해 Google이 소유권을 주장하지 않는다고 적는다.[^tos]
이는 Google과 사용자 사이의 약속이며,
그 음악이 저작권으로 보호받는지는 별개의 문제다.
미국 저작권청은 사람이 표현 요소를 충분히 정한 경우에만 생성형 AI의 결과가
보호받을 수 있고, 프롬프트를 제공한 것만으로는 부족하다고 결론지었다.[^usco]

### YouTube 수익

YouTube의 수익 정책은 독창적이고 진정성 있는 콘텐츠를 요구하고,
대량으로 만들거나 반복적인 콘텐츠를 수익 대상에서 뺀다.[^yt]
AI로 만든 음악인지보다 그런 방식으로 찍어 낸 채널인지가 이 정책의 기준이다.

### 워터마크와 모방 방지

모든 음원에는 귀로 구별할 수 없는 SynthID 워터마크가 들어간다.
API로 만든 Lyria 4의 음원에는 출처를 기록하는 C2PA 메타데이터도 붙는다.[^lyria4]
Lyria 3를 발표할 때 Google은 특정 가수의 이름을 넣으면
비슷한 분위기를 내는 넓은 영감으로 받아들인다고 설명했다.[^lyria3]
Lyria 4의 API 문서는 특정 가수나 목소리나 기존 곡을
흉내 내라는 요청이 막힐 수 있다고 적는다.[^api]

## 변화 과정

### 2023년의 Lyria와 Dream Track

첫 Lyria는 YouTube와 함께 공개되었다.[^first]
Dream Track은 Charlie Puth, John Legend, Sia 등 참여에 동의한 가수의
목소리 스타일로 Shorts용 30초 음악을 만드는 실험이었다.[^first]
YouTube의 Music AI Incubator에서는 가수와
작곡가와 프로듀서가 도구에 의견을 냈다.[^first]

### 2026년 2월의 Lyria 3

2026년 2월 18일 Gemini 앱에 들어간 Lyria 3는 설명이나 사진이나 영상으로
30초 곡을 만들고 가사와 표지까지 붙였다.[^lyria3]
Google은 이 곡의 목표가 음악 걸작이 아니라 재미있고
독특한 자기표현이라고 썼다.[^lyria3]

### 2026년 초의 경쟁 서비스

| 항목   | [Suno](https://suno.com/) | [Udio](https://www.udio.com/) |
| ------ | ------------------------- | ----------------------------- |
| 출시   | 2023년 말                 | 2024년 4월                    |
| 강점   | 속도와 편의성             | 음질과 제어                   |
| 음반사 | WMG와 합의                | UMG와 합의                    |

## 분석

### 생성에서 편집으로 옮긴 중심

Lyria 3는 친구에게 보낼 30초 곡을, Lyria 4는 작업실에서 다듬을 곡을 겨냥한다.
둘을 가르는 것은 길이보다 처음부터 다시 만들지 않고 고칠 수 있는지이다.
한 번에 만들어진 곡은 마음에 들거나 버리거나 둘 중 하나지만,
부분을 바꿀 수 있는 곡은 작업의 재료가 된다.

### 두 갈래의 사용자

Gemini 앱은 음악을 모르는 사람에게 완성된 곡을 주고,
Flow Music과 API는 음악을 아는 사람에게 조절할 부분을 준다.
같은 기술이지만 앞쪽에서는 선택지가 적을수록,
뒤쪽에서는 많을수록 좋은 도구가 된다.

## 비평

### 학습 자료에 대한 설명의 빈칸

Google은 Lyria 3를 학습시키며
저작권과 협력사와의 계약에 매우 유의했다고 밝힌다.[^lyria3]
그러나 어떤 음원을 어떤 조건으로 썼는지는 말하지 않는다.
출력을 막는 필터와 워터마크는 결과에 대한 장치이며,
학습에 쓰인 음악가가 동의하고 보상을 받았는지에 답하지 않는다.

### 협력자의 추천으로 채운 품질 근거

모델 페이지는 작곡가와 회사 대표의 칭찬을 싣지만
다른 모델과 비교한 청취 평가는 제시하지 않는다.
추천한 사람들이 미리 써 본 협력자라는 점도 함께 고려해야 한다.

## 인사이트

### 고칠 수 있어야 생기는 작가의 몫

편집 기능은 편리함을 넘어 권리와도 이어진다.
미국 저작권청의 기준에서는 프롬프트만으로 부족하고,
사람이 결과를 창의적으로 배열하거나 고친 부분은 보호받을 수 있다.[^usco]
구간을 고르고 가사를 쓰고 악기를 다시 연주해 넣는
과정이 많을수록 사람이 정한 표현도 늘어난다.
이런 도구로 만든 곡을 발표할 사람은 완성본만이 아니라 어디를
어떻게 바꾸었는지 작업 기록을 남겨 두어야 한다.
나중에 자신의 몫을 설명할 근거는 프롬프트가 아니라 그 기록이다.

### 소유권을 주장하지 않는다는 말의 크기

Google이 소유하지 않는다는 말을 내가 소유한다는 뜻으로 읽기 쉽지만 둘은 다르다.
아무도 독점할 수 없는 곡이라면 다른 사람이 가져다 써도 막기 어렵다.
개인 영상의 배경 음악에는 문제가 되지 않지만,
상표처럼 쓸 광고 음악이나 게임의 주제곡에는 큰 차이가 된다.
음악을 어디에 쓸지에 따라 필요한 것이
사용 허락인지 독점권인지 먼저 나누어야 한다.

### 배경 음악에서 먼저 사라지는 일

30초 곡과 0.10달러짜리 요청이 가장 먼저 대신하는 것은 유명 가수의 노래가 아니다.
이름 없이 영상과 매장과 광고에 쓰이던 음악이다.
이런 일은 많은 연주자와 작곡가가 경력을 시작하고 생계를 잇던 자리이기도 하다.
Google은 AI가 창작자를 대신하지 않고 돕기를 바란다고
말하지만, 그 결과는 모델의 기능이 아니라 음악을 사는 쪽의 선택에서 정해진다.
전문가용 편집 기능의 발전과 신인이 설 자리의 감소는 동시에 일어날 수 있다.

### 닫힌 모델 위에 쌓는 작업의 수명

Lyria RealTime API는 다음 모델로 자동으로 이어 주지 않고 종료되었다.[^api]
실시간 연주에 이 API를 쓰던 작품은 다른 방법을 찾아야 한다.
악기는 수십 년 뒤에도 같은 소리를 내지만
서비스로 제공되는 모델은 회사의 일정에 따라 사라진다.
오래 공연하거나 유지할 작품이라면 결과 음원과 stem을 직접 보관하고,
실시간 기능에는 공개 모델인 Magenta RealTime처럼 서비스 종료의
영향을 받지 않는 것을 쓰는 편이 안전하다.

---

[^first]: Google DeepMind, [Transforming the future of music creation](https://deepmind.google/blog/transforming-the-future-of-music-creation/), 2023-11-16

[^api]: Google AI Studio, [Generate and edit music with Lyria - Gemini API](https://ai.google.dev/gemini-api/docs/music-generation)

[^tos]: Google, [Google Terms of Service](https://policies.google.com/terms)

[^usco]: U.S. Copyright Office, [Copyright Office Releases Part 2 of Artificial Intelligence Report](https://www.copyright.gov/newsnet/2025/1060.html), 2025-01-29

[^yt]: YouTube Help, [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392)

[^lyria4]: Google AI Studio, [Lyria 4 - Gemini API](https://ai.google.dev/gemini-api/docs/models/lyria-4)

[^lyria3]: Google, [Use Lyria 3 to create music tracks in the Gemini app](https://blog.google/innovation-and-ai/products/gemini-app/lyria-3/), 2026-02-18
