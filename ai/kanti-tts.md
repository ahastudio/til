# Kanti TTS

<https://kantiai.com/>

<https://github.com/kantiai/kanti-tts>

Show HN: [Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model](https://news.ycombinator.com/item?id=51104266) (247점, 88개 댓글)

## 소개

Kanti Tiny는 engine까지 254KB(260,241 byte)인 영어 TTS다.
순수 C99로 작성됐고 memory 할당 없이 24kHz mono 음성을 만든다.
code, weight, 문서는 Apache-2.0이다.

## 크기와 구성

| 항목              | byte    |
| ----------------- | ------- |
| voice weight      | 189,893 |
| lookup table      | 2,417   |
| voice engine code | 12,700  |
| 사전과 규칙       | 35,440  |
| 단어 규칙 code    | 19,791  |

작은 neural network가 길이, 높낮이, 소리의 모양을 예측하고
C로 작성한 고전적 parametric 합성기가 파형을 만든다.
작업 memory는 약 0.5MB다.
5.4MB인 Kanti Small은 weight를 곧 공개하겠다고 한다.

## 사용법

```sh
git clone https://github.com/kantiai/kanti-tts
cd kanti-tts
make kanti
./kanti "Your coffee is ready." kanti.wav
make test
```

Python은 `pip install kanti-tts`, web과 Node는 `npm install kanti-tts`다.

## 실제 board 성능

| board    | 음성 1초당 처리 시간 | 상태   |
| -------- | -------------------- | ------ |
| ESP32-P4 | 0.5초(2 core)        | 실측   |
| ESP32-C3 | 6초                  | 실측   |
| ESP32-S3 | 0.56~1.09초          | 추정치 |

## 분석

### 녹음으로 풀 수 없는 문장

문장을 미리 알면 녹음 파일을 넣으면 되지만,
사용자가 장치에 입력한 이름은 TTS가 있어야 읽을 수 있다.
project가 노리는 자리는 network 없이 그런 문장을 읽는 작은 장치다.

## 비평

### 정확도와 지원 범위

영어만 지원하며, 시험에서 드문 단어는 약 5개 중 1개,
드문 이름은 3개 중 1개 넘게 잘못 읽었다고 밝힌다.
비교표의 음성은 blind 청취 평가를 거치지 않아 음질 우열은 정해지지 않았다.
nlkingthree는 Android에서 이런 CPU TTS로 책을 읽을 수 있는지 물었고
제작자는 무료 오픈소스 build를 만들겠다고 답했다.[^nlkingthree]

### 비교 설명

ks2048은 새 TTS가 많으니 무엇을 바탕으로 했고
무엇이 새로운지 직접 비교해 달라고 요청했다.[^ks2048]
willwade는 embedded에서 이미 동작하는 PicoTTS 대신 neural TTS를 쓰는
이유를 물었고,[^willwade] 제작자는 network가 설정값만 예측하고
음성은 parametric 합성기가 만든다고 답했다.[^saretup]

## 인사이트

### 도입 판단

ESP32-C3에서는 말하기 전에 기다려야 하므로 즉시 응답이
필요하면 P4급 성능이 필요하다.
제품에 넣기 전에 실제로 읽을 이름과 단위를 모아 시험해야 한다.
이용자 haarts는 P4의 실시간 2배 속도가 기다리던 결과라고 평가했다.[^haarts]

---

[^nlkingthree]: <https://news.ycombinator.com/item?id=51104902>

[^ks2048]: <https://news.ycombinator.com/item?id=51105443>

[^willwade]: <https://news.ycombinator.com/item?id=51105713>

[^saretup]: <https://news.ycombinator.com/item?id=51105791>

[^haarts]: <https://news.ycombinator.com/item?id=51108314>
