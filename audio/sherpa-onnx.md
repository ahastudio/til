# sherpa-onnx 음성 처리 툴킷

<https://k2-fsa.github.io/sherpa/onnx/index.html>

<https://github.com/k2-fsa/sherpa-onnx>

HN 토론: <https://news.ycombinator.com/item?id=41444861> (2점, 0개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/kcijdq/speech_text_text_speech_speaker>

GN 토론: <https://news.hada.io/topic?id=39466>

## 소개

sherpa-onnx는 음성 인식, TTS, 화자 분리 같은 음성 처리를
인터넷 연결 없이 기기 안에서 실행하는 툴킷이다.
차세대 Kaldi를 만드는 k2-fsa 프로젝트의 일부이며,
추론에는 PyTorch 대신 ONNX Runtime을 쓴다.
라이선스는 Apache-2.0이고 핵심 코드는 C++로 작성되어 있다.

2026년 10월에 2.0.0이, 12월에 2.0.4가 나왔다.

## 지원 범위

### 기능

| 분류          | 기능                                            |
| ------------- | ----------------------------------------------- |
| 인식          | 스트리밍·비스트리밍 음성 인식, keyword spotting |
| 합성          | TTS, 음성 복제(ZipVoice, PocketTTS)             |
| 화자          | 화자 분리(diarization), 화자 식별과 검증        |
| 오디오 분석   | VAD, 언어 식별, audio tagging, forced alignment |
| 오디오 가공   | speech enhancement, source separation           |
| 텍스트 후처리 | 문장 부호 추가, 오프라인 기계 번역              |

### 플랫폼과 언어

- 운영체제: Linux, macOS, Windows, Android, iOS, HarmonyOS, WebAssembly
- CPU: x86, x86_64, 32비트와 64비트 ARM, RISC-V
- NPU: Rockchip, Qualcomm, Ascend, Axera, Intel(OpenVINO)
- API: C/C++, Python, JavaScript를 비롯한 12개 언어

나머지 언어는 Java, C#, Kotlin, Swift, Go, Dart, Rust, Object Pascal이다.
지원하는 조합은 플랫폼과 아키텍처마다 다르다.
예를 들어 RISC-V는 Linux에서만 지원한다.

## 구조

C++ 코어 `sherpa-onnx/csrc/` 위에 C API를 두고,
언어별 바인딩과 예제를 얹는 구조다.

음성 인식기를 만드는 `OfflineRecognizerImpl::Create()`는 설정에
채워진 모델 경로와 `model_type` 값을 보고 모델 계열에 맞는 구현 클래스를 고른다.
`model_type`이 비어 있으면 ONNX 파일을 열어 종류를 알아낸다.
Transducer, Paraformer, CTC, Whisper,
Moonshine 등 서로 다른 모델이 같은 API 뒤에 놓인다.

NPU는 같은 팩토리에서 `provider` 값으로 갈라진다.
다만 NPU마다 돌릴 수 있는 모델이 정해져 있어서,
비스트리밍 인식의 RKNN 경로는 SenseVoice와 Paraformer만 받는다.

## 사용법

### 설치

Python에서는 미리 빌드한 wheel을 설치하는 방법이 가장 짧다.
기본 wheel은 CPU 전용이고, CUDA용 wheel은 따로 있다.

```bash
pip install sherpa-onnx sherpa-onnx-bin
```

모델은 패키지에 들어 있지 않다.
[릴리스 페이지](https://github.com/k2-fsa/sherpa-onnx/releases)에서
용도에 맞는 압축 파일을 내려받는다.

### 음성 인식

SenseVoice 모델 하나로 중국어, 광둥어, 영어, 일본어, 한국어를 인식한다.
아래는 저장소 예제를 줄인 코드다.

```python
import sherpa_onnx
import soundfile as sf

d = "./sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17"
recognizer = sherpa_onnx.OfflineRecognizer.from_sense_voice(
    model=f"{d}/model.int8.onnx",
    tokens=f"{d}/tokens.txt",
    use_itn=True,
)

audio, sample_rate = sf.read(
    f"{d}/test_wavs/ko.wav", dtype="float32", always_2d=True
)
stream = recognizer.create_stream()
stream.accept_waveform(sample_rate, audio[:, 0])
recognizer.decode_stream(stream)
print(stream.result)
```

실시간 자막처럼 말하는 도중에 결과가 필요하면
`OfflineRecognizer`가 아니라 `OnlineRecognizer`와 스트리밍 모델을 쓴다.
SenseVoice 같은 비스트리밍 모델은 VAD로 발화 구간을 잘라 넘기는
방식으로 마이크 입력을 처리할 수 있다.

### 한국어

| 용도            | 모델                                      |
| --------------- | ----------------------------------------- |
| 스트리밍 인식   | `streaming-zipformer-korean-2024-06-16`   |
| 비스트리밍 인식 | `zipformer-korean-2024-06-24`, SenseVoice |
| TTS             | SupertonicTTS 3(31개 언어에 한국어 포함)  |

스트리밍 Zipformer 한국어 모델은 KsponSpeech로
학습한 체크포인트를 변환한 것이며 한국어만 지원한다.

### 서버와 앱

WebSocket 서버와 클라이언트가 함께 제공되고,
Android, Flutter, Tauri용 미리 빌드한 앱이 있다.
설치 전에 시험하려면 Hugging Face Spaces의 WebAssembly 데모를 쓸 수 있다.

## 2.0의 변화

2.0.0은 음소 변환에 쓰던 espeak-ng와 piper-phonemize를 제거했다.
espeak-ng는 GPL이어서, 이를 정적으로 묶어 배포하는
앱에는 Apache-2.0과 다른 조건이 함께 걸렸다[^pr4055].

이제 TTS의 텍스트 처리는 두 가지다.

- lexicon: 발음 사전에서 찾는 방식으로, 추가 의존성이 없다
- phonemize: 바깥에서 음소로 바꿔 `phoneme_codepoints`로 넘긴다

TTS 설정의 `data_dir`는 ABI 자리만 남고 무시된다[^pr4055].
1.x에서 올리는 코드는 빌드가 되더라도 발음 결과를 다시 확인해야 한다.

## 비평

### 사전에 없는 단어

espeak-ng가 빠지면서 사전에 없는 단어는 소리 없이 사라질 수 있다.
한 사용자는 2.0.1의 Kokoro 영어 처리에서
숫자와 낯선 이름이 빠진 채 읽히는 사례를 보고했다[^oov].
관리자는 OOV 단어를 무시하는 것이 방침이며,
사전에 항목을 더하거나 앱에서 토큰화해 넘기라고 답했다[^oov].
내장 G2P 모델은 언어마다 유지해야 하는 부담이 있다는 이유였다[^oov].

라이선스를 단순하게 만든 대가가 앱 개발자에게 넘어간 셈이다.
숫자는 저장소의 영어 TN 규칙(FST)으로 보완할 수 있지만,
사람 이름이나 신조어가 나오는 읽어 주기 앱은 자체 G2P를 준비해야 한다.
접근성 도구처럼 빠진 단어가 뜻을 바꾸는
용도라면 배포 전에 이 점부터 시험하는 것이 좋다.

### 모델 라이선스

저장소의 Apache-2.0은 코드에 대한 조건이고 모델에는 따로 조건이 붙는다.
SupertonicTTS 3은 OpenRAIL[^supertonic],
SenseVoiceSmall은 자체 모델 라이선스[^sensevoice],
Reverb 화자 분리 모델은 별도 라이선스와 접근 승인을 둔다[^reverb].

README의 모델 표는 이름, 언어, 설명만 담고 라이선스 열이 없다.
상업용 앱에서는 모델마다 원 배포처의 조건을 따로 확인해야 하므로,
릴리스 파일마다 라이선스를 한 곳에 모은 목록이 있으면 좋겠다.
관리자도 런타임에 GPL 의존성이 없다고
답했을 뿐이며[^license], 모델의 조건까지 보증한 것은 아니다.

### 넓은 범위와 문서

기능, 플랫폼, 언어 바인딩의 곱이 매우 커서 README는
지원 여부를 표의 체크 표시로만 보여 준다.
어느 모델이 어느 NPU와 언어에서 검증되었는지는
문서의 모델별 페이지를 따라가야 알 수 있다.
처음에는 쓸 플랫폼의 예제 디렉터리와 모델 한 개를
정해 그 조합만 먼저 확인하는 편이 빠르다.

## 기억할 점

- 코드는 Apache-2.0이지만 모델 라이선스는 모델마다 다르다.
- 2.0부터 TTS는 사전에 없는 단어를 읽지 않을 수 있다.
- 실시간 인식에는 `OnlineRecognizer`와 스트리밍 모델이 필요하다.

---

[^pr4055]: GitHub, [Remove espeak-ng and piper-phonemize from sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/pull/4055), 2026-10-16

[^oov]: GitHub, [Kokoro lexicon frontend drops numbers and out-of-vocabulary words: open to a GPL-free fallback?](https://github.com/k2-fsa/sherpa-onnx/issues/4139), 2026-10-29

[^license]: GitHub, [License clarification for using sherpa-onnx 2.x with Piper VITS in a closed-source Android app](https://github.com/k2-fsa/sherpa-onnx/issues/4257), 2026-11-20

[^supertonic]: Hugging Face, [Supertone/supertonic-3](https://huggingface.co/Supertone/supertonic-3), 2026-05-18

[^sensevoice]: Hugging Face, [FunAudioLLM/SenseVoiceSmall](https://huggingface.co/FunAudioLLM/SenseVoiceSmall), 2026-12-21

[^reverb]: Hugging Face, [Revai/reverb-diarization-v1](https://huggingface.co/Revai/reverb-diarization-v1), 2024-10-10
