# TinyASR: Telegram의 on-device 음성 인식

<https://dkaraush.github.io/tinyasr/web/>

<https://github.com/dkaraush/tinyasr>

<https://huggingface.co/TelegramMessenger/TinyASR>

HN 토론: <https://news.ycombinator.com/item?id=51036169> (2점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=39826>

## 소개

tinyasr는 기기 안에서 음성을 글로 바꾸는 library와 INT4 양자화 모델 모음이다.
Hugging Face에는 Telegram의 공식 계정으로 공개되어 있고,
Telegram-Android가 실제 연동 사례로 제시된다.
75개 언어와 표기 변형을 다루며,
모델 하나의 gzip 압축 크기는 약 30MiB에서 38MiB다.
INT4 weight를 양자화한 상태로 유지해 RAM에는 약 40MB에서 46MB를 올린다.

browser demo는 WebAssembly로 page 안에서 인식을 실행하고,
음성이 기기를 벗어나지 않는다.
녹음하거나 음성·영상 파일을 끌어다 놓아 써 볼 수 있다.

## 주요 기능

| 기능            | 내용                                                                |
| --------------- | ------------------------------------------------------------------- |
| 실시간 인식     | 말하는 중인 문장을 갱신하고, 끝난 녹음은 정확도가 높은 두 번째 처리 |
| 출력 정리       | 문장 부호, 대소문자, 단어별 시각, 긴 글의 문단 나누기               |
| 음성 구간       | Silero VAD와 발화 종료 감지                                         |
| 언어 식별       | 약 4MiB의 `tinylid`가 78개 언어를 식별                              |
| 배포 환경       | Rust library와 C API, ARM·x86_64·WebAssembly용 SIMD                 |
| 학습과 미세조정 | 40개 모델의 float32 checkpoint와 학습, fine-tuning, QAT 예제 script |

README가 밝힌 속도는 두 번째 처리 기준으로 Galaxy Z Fold7에서 실시간의 약 48배,
M5 Pro 4 thread에서 약 155배, 단일 thread WebAssembly에서 약 65배다.

## 사용법

native library는 다음 명령으로 build한다.

```bash
cargo build --release --features c-api
```

결과물은 `target/release/libtinyasr.a`이고
header는 `include/tinyasr.h`와 `include/tinylid.h`다.
모델이나 checkpoint는 필요한 것만 Hugging Face에서 받을 수 있다.

```bash
hf download TelegramMessenger/TinyASR models/en-ru-uk.tzf.gz --local-dir .
```

## 정확도

README의 표는 오류율을 비교하며 낮을수록 좋다.
한국어 모델은 36.0MiB다.

| 데이터          | tinyasr | MLKit | Apple Speech | Apple Dictation |
| --------------- | ------- | ----- | ------------ | --------------- |
| FLEURS          | 5.5     | 8.2   | 5.3          | 8.5             |
| Common Voice 17 | 5.1     | 11.9  | 6.4          | 15.9            |

영어는 WER과 CER이 FLEURS에서 7.8과 3.4로,
7.4와 3.2인 Apple Speech에 조금 뒤진다.
반면 러시아어, 우크라이나어, 힌디어,
아랍어처럼 비교 대상보다 오류율이 크게 낮은 언어도 있다.

## 라이선스

library와 모델, checkpoint는 모두 GPL-3.0 이상이다.
이를 넣은 앱을 배포하면 상업용이든 아니든 source code를 공개해 달라고 한다.
학습 데이터는 주로 Creative Commons YouTube 음성 모음인
YODAS v3(CC BY 3.0)이고, 음성 구간 검출의 Silero VAD는 MIT다.

## 분석

### 작은 크기의 의미

30MiB대 모델은 messenger 앱에 언어별로 내려받게 하기에 부담이 작다.
음성 메시지의 글 변환이나 영상 자막을 server 없이 처리하면
음성이 밖으로 나가지 않고, 사용량에 따른 추론 비용도 생기지 않는다.
Telegram-Android 연동이 앱 안의 언어 식별, 자막,
받아쓰기를 예로 드는 것도 이 용도와 맞는다.

### 모델만이 아닌 구성

언어 식별, 음성 구간 검출, 문장 부호, 문단 나누기까지 함께 제공하므로
앱 개발자는 인식 모델 주변의 처리를 따로 조립할 일이 줄어든다.
float32 checkpoint와 학습 script가 함께 공개된 점은 특정 분야의
어휘에 맞춰 다시 학습하려는 사용자에게 의미가 있다.

## 비평

### 저자가 구성한 비교

정확도와 속도 비교는 프로젝트가 직접 만든 benchmark다.
benchmark page의 평균 오류율은 모델마다 계산에 든 항목 수가
209개부터 10개까지 다르므로, 평균값끼리 바로 순위를 매길 수 없다.
같은 page의 속도는 Fold7 38.7배, macOS 120배로 README의 48배, 155배와도 다르다.
어느 build와 설정의 값인지 맞춰 보아야 인용할 수 있다.

### 실제 녹음 환경

FLEURS와 Common Voice는 문장을 읽어 녹음한 데이터다.
README의 대표 표에는 잡음, 겹친 발화, 대화체 음성의 결과가 없다.
messenger의 음성 메시지는 이런 조건이
흔하므로 대상 환경의 녹음으로 따로 평가해야 한다.

## 인사이트

### 도입 전 확인 순서

가장 먼저 볼 것은 라이선스다.
비공개 source 앱을 배포하는 회사라면 GPL 조건 때문에
정확도와 크기를 비교하기 전에 쓸 수 있는지가 정해진다.
그다음 browser demo에 대상 언어의 실제 녹음을
넣어 보면 build 없이도 품질을 가늠할 수 있다.

### on-device와 server의 분담

기기에서 먼저 인식하고 신뢰가 낮은 구간만 server의 큰 모델로
보내는 구성은 비용과 개인정보 노출을 함께 줄일 수 있다.
이때 보내는 구간의 기준과 사용자의 동의를 먼저 정해야,
on-device라는 설명과 실제 동작이 어긋나지 않는다.
