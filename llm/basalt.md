# Basalt: NVIDIA Blackwell용 로컬 LLM 추론 엔진

<https://basaltllm.com/>

<https://github.com/jesdga95/basalt>

GN 토론: <https://news.hada.io/topic?id=39712>

## 소개

Basalt는 NVIDIA Blackwell GPU에서 대규모 언어 모델을 돌리는 로컬 추론 엔진이다.
VRAM에 다 들어가지 않는 MoE(Mixture of Experts) 모델의 전문가
가중치를 시스템 RAM에 두고 쓰며, GPU를 더해 나눌 수도 있다.
서버는 OpenAI와 Anthropic 형식의 API를 제공하고 웹 콘솔이 함께 온다.

Jesus Gulfo(@jesdga95)가 기여자들과 만드는 취미 프로젝트이고 라이선스는 MIT이다.
2026년 10월 Strata의 코드에서 시작해 거의 전부 다시 썼다.
저장소는 2026-12-26 기준 별 약 10,100개이다.

## 요구 사항

| 항목      | 조건                                                        |
| --------- | ----------------------------------------------------------- |
| GPU       | Blackwell(sm_120), DGX Spark와 RTX Spark의 내장 GPU(sm_121) |
| 운영체제  | Linux x86-64(AVX2), Windows 10 1903 이상, 해당 Arm64 기기   |
| 드라이버  | R580 계열 이상, CUDA 13 툴킷 또는 cuBLAS 패키지             |
| 메모리    | VRAM에 안 들어가는 전문가 가중치를 담을 시스템 RAM          |
| 소스 빌드 | CMake 3.30 이상과 GCC 13 이상 또는 Visual Studio 2022 이상  |

미리 빌드한 Linux 압축본은 glibc 2.38이 필요해 Ubuntu 22.04에서는 돌지 않는다.

## 설치와 실행

소스에서는 다음처럼 빌드하고 `doctor`로 환경을 점검한다.

```sh
git clone https://github.com/jesdga95/basalt
cd basalt
cmake --workflow --preset release
bin/basalt doctor
```

모델은 `.basalt` 파일 하나이고, 설정 파일에 경로를 적어 서버를 띄운다.

```sh
bin/basalt serve --config basalt_config.json
```

지원 모델에는 Qwen3.8, Qwen4, DeepSeek-V4.1-Flash,
Hy4, Gemma 4, GLM-5.3-Flash, Mistral 5 Nano 등이 있다.
일부 모델은 이미지와 영상을 읽는다.
설치 앱인 Basalt Desktop은 macOS(Apple silicon), Windows,
Linux에서 엔진을 설치하거나 네트워크의 GPU 기기에 접속한다.

## 성능

프로젝트 사이트는 RTX 5090 한 장(400W)에서
NVFP4 Qwen3.8-Flash-Next를 7개 엔진으로 잰 결과를 싣는다.

| 엔진      | 대화 디코드(tok/s) | 100K 프리필(tok/s) | 200K 첫 토큰(초) |
| --------- | ------------------ | ------------------ | ---------------- |
| Basalt    | 180                | 8,666              | 23.79            |
| Infernix  | 163                | 6,630              | 31.81            |
| llama.cpp | 39                 | 1,394              | 162.86           |

측정은 온도 0, 사고 끄기, 서버를 새로 띄운 뒤 첫 요청으로 했고,
시스템은 Ryzen 9 9950X와 RAM 121GB이다.

## 분석

설계의 핵심은 VRAM보다 큰 모델을 한 장의 GPU에서 쓸 만하게 만드는 데 있다.
MoE 모델은 토큰마다 일부 전문가만 쓰므로,
자주 쓰는 가중치는 VRAM에, 나머지는 RAM에서 흘려보낼 수 있다.

하드웨어를 Blackwell로 좁힌 것이 최적화의 전제이다.
NVFP4 같은 저정밀 형식을 GPU가 직접 다루는 세대만 대상으로 삼고,
모델마다 전용 팩과 정밀도 문서를 둔다.
범용성을 내주고 속도를 얻는 선택이다.

정밀도를 따로 기록하는 점도 눈에 띈다.
BF16 기준과의 KL 발산, top-1 일치를 모델별로 적어,
속도가 어느 반올림에서 오는지 확인할 길을 둔다.

## 비평

비교는 조건이 같지 않다.
각 엔진이 자기 도구로 체크포인트를 바꿨고, 라우팅 전문가를 빼면 층마다 정밀도가
다르며, 추측 디코딩용 드래프터(drafter)도 저마다 다르다.
llama.cpp는 다른 곳에서 만든 GGUF를 썼다.
따라서 표는 엔진만의 차이가 아니라 구성 전체의 차이를 보여 준다.

측정 주체가 개발 프로젝트이고 GPU 한 종, 모델 하나, 첫 요청 하나의 값이다.
예열 뒤의 반복 요청이나 동시 요청에서 순서가 유지되는지는 이 표로 알 수 없다.

지원 범위가 좁다.
Blackwell이 아닌 GPU에서는 쓸 수 없고,
RAM에 둔 전문가를 쓰면 CPU 메모리 대역폭이 속도를 좌우한다.
실행 위치에 따라 마지막 비트가 달라져 출력이 실행마다 다를 수 있다고
문서가 밝히므로, 결과 재현이 필요한 용도에서는 확인이 필요하다.

## 인사이트

로컬 추론의 경쟁은 범용 엔진에서 특정 세대의
GPU와 특정 모델에 맞춘 엔진으로 갈라지고 있다.
새 모델이 나올 때마다 전용 커널과 팩을 만들어야 하므로,
오래 가는 힘은 최고 속도보다 모델을 따라가는 속도에서 나온다.

도입을 따질 때는 공개 표보다 자기 카드와 자기 작업으로 재는 편이 낫다.
저장소가 `basalt-bench --community`로 실제 기기의 결과를
모으는 것도 한 대의 측정이 다른 환경을 대신하지 못하기 때문이다.
