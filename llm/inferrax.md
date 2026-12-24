# Inferrax: Apple Silicon용 LLM 추론 엔진

<https://github.com/erfanzar/inferrax>

Show HN: [Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://news.ycombinator.com/item?id=51022963)

## 소개

Inferrax는 Apple Silicon Mac에서 LLM을 돌리는 추론 전용 엔진이자 서버다.
erfanzar가 Rust와 Metal 4.1로 만들어 2026년 12월에 공개했다.
MLX 형식의 SafeTensors 파일을 바로 읽으며,
Python과 MLX 실행 환경, llama.cpp가 필요 없다.
라이선스는 MIT이고 2026년 12월 24일 기준 star는 177개다.
저장소에 홈페이지가 등록되어 있지 않다.

핵심 주장은 디스크에서 46.55GiB인 Mistral 5 95B-A7B를
메모리 약 23GiB로 돌린다는 것이다.
이 모델은 mixture-of-experts라서
전체 950억 개 가운데 token마다 70억 개쯤만 쓴다.

## 동작 방식

보통의 실행 도구는 모델 전체를 메모리에 올린다.
개발자는 층마다 있는 expert 512개 가운데 token마다 10개만 쓰이고,
실제 대화에서는 쓰이는 것이 한쪽으로 몰린다는 점을 이용했다.

1. 모델 파일을 읽기 전용으로 연결하고, 공유 가중치만 줄여서 올린다.
2. 먼저 어떤 expert가 필요한지만 계산한다.
3. 메모리에 없는 expert를 SSD에서 읽는 동안 GPU는 다른 계산을 한다.
4. 자주 쓰는 expert는 정해진 크기의 GPU 메모리에 남긴다.
5. MTP나 DFlash2로 다음 token을 미리 짐작하고 본 모델로 확인한다.

## 사용법

```bash
cargo build --release --locked

# 95B 모델: expert 보관 공간을 19GiB로 제한
./target/release/inferrax serve /path/to/Mistral-Large-5-95B-A7B \
  --quant mxfp4 --expert-cache-mib 19456 \
  --max-model-len 131072 --cc 4 --port 8085

# Claude Code에서 로컬 서버로 연결
ANTHROPIC_BASE_URL=http://127.0.0.1:8085 ANTHROPIC_API_KEY=local claude
```

OpenAI와 Anthropic 형식의 API를 모두 제공한다.
Hugging Face의 `hf` 명령으로 모델을 받을 때는
`--local-dir`를 쓰는 편이 안전하다.
기본 방식으로 받으면 파일이 symlink로 연결되는데,
heywire는 Inferrax가 이를 따라가지 못해 오류가 났다고 했다.[^heywire]

## 측정 결과

개발자가 M5 Max(GPU 40코어, 메모리 64GiB)에서 128 token을 생성해 잰 값이다.

| 모델과 설정                    | 생성 속도      | 첫 token까지 | 최대 메모리  |
| ------------------------------ | -------------- | ------------ | ------------ |
| Mistral 5 95B, MLX 전체 적재   | 58.8 token/초  | 72~82ms      | 42.62GiB     |
| Mistral 5 95B, 보관 공간 12GiB | 25.5 token/초  | 572ms        | 16.08GiB     |
| Mistral 5 95B, 보관 공간 16GiB | 52.8 token/초  | 253ms        | 20.32GiB     |
| Mistral 5 95B, 보관 공간 19GiB | 91.1 token/초  | 166ms        | 23.19GiB     |
| Mistral 5 95B, 보관 공간 28GiB | 160.1 token/초 | 105ms        | 24.95GiB     |
| Qwen4 35B, MLX 전체 적재       | 81.5 token/초  | 55.4ms       | 19.72GiB     |
| Qwen4 35B, 기본                | 182.8 token/초 | 71.0ms       | 11.0~12.5GiB |
| Qwen4 35B, DFlash2             | 274.9 token/초 | 74.3ms       | 12.51GiB     |

## 분석

### 용량 문제를 cache 문제로 바꾸기

메모리에 모델이 들어가느냐는 질문을 자주 쓰는
부분이 들어가느냐로 바꾼 것이 핵심이다.
운영체제가 디스크의 일부를 메모리에 두는 방식과 닮았다.
다만 운영체제는 다음에 필요한 부분을 모르지만,
MoE 모델은 계산 초반에 필요한 expert를 알려 주므로 미리 읽을 수 있다.

### 보관 공간이 정하는 속도

같은 모델이 보관 공간에 따라 초당 25.5에서 160.1 token까지 달라진다.
12GiB에서 19GiB로 늘리면 메모리는 7GiB쯤 더 들지만 속도는 3.6배가 된다.
작업에서 자주 쓰는 expert가 공간에 다 들어가는 지점을 넘으면
빨라지고, 모자라면 SSD를 기다린다.

## 비평

### 짧은 시험으로 본 성능

모든 비교는 128 token을 만드는 짧은 작업이고,
가중치가 이미 메모리에 올라온 상태에서 잰 값이다.
주제가 자주 바뀌는 긴 대화에서는 필요한 expert도 바뀌어 SSD를 더 자주 읽는다.
Phemist는 여러 작업을 함께 돌리면 성능이
이만큼 나오지 않을 것이라고 짐작했다.[^phemist]
긴 context와 동시 요청의 측정이 있어야 이 방식의 약한 곳을 알 수 있다.

### 속도와 바꾼 정확도

95B의 빠른 수치는 공유 가중치를 MXFP4로 줄인 결과다.
개발자의 측정에서 이 형식은 원본과 가장 유력한 다음 token이 86.5%만 일치했다.
INT8 형식은 98.0%로 원본에 훨씬 가깝다.
수치를 공개한 점은 좋지만, 이 차이가 코딩이나 추론의
정답률을 얼마나 떨어뜨리는지는 나오지 않는다.
MLX와의 비교도 서로 다른 정밀도의 비교라는 점을 감안해야 한다.

### M5에 맞춘 이점

빠른 경로의 일부는 M5의 전용 연산에서만 켜진다.
shagrath는 M3 MacBook Pro에서 돌려 보니 Splash보다 느렸다고 했다.[^shagrath]
README는 이전 칩에서도 동작한다고 하지만 속도는 적지 않는다.
Linux에서 쓰려면 GPU 코드를 다시 써야 한다는 것이 개발자의 답이다.[^erfanzar]

## 인사이트

### SSD를 메모리처럼 쓰는 시대의 구매 기준

이런 엔진이 자리 잡으면 Mac을 고를 때 메모리 용량만 보던 기준이 바뀐다.
필요한 expert를 읽어 오는 속도, 곧 SSD의 성능이 함께 중요해진다.
그래도 자주 쓰는 부분은 메모리에 있어야 하므로,
작은 메모리를 SSD로 모두 대신할 수는 없다.

### 전용 엔진이 늘어나는 까닭과 비용

모델과 칩에 맞춘 작은 엔진이 빠르게 늘고 있다.
freakynit은 이런 엔진을 모은 사이트를 운영하며, 써 본 여섯 가지가
대체로 내세운 수치의 20% 안에서 동작했다고 했다.[^freakynit]
범용 도구보다 빠른 대신 지원하는 모델이 적고, Inferrax도 세 계열만 지원한다.
새 모델이 나올 때마다 개발자가 직접 맞추어야 하므로
한 사람이 만든 엔진의 수명은 모델의 세대와 묶인다.
업무에 쓴다면 표준 API 뒤에 두어 언제든 바꿀 수 있게 하는 편이 낫다.

### 직접 재 볼 순서

자기 장비에서 확인할 때는 먼저 원본 정밀도로 실제 작업의 답을 저장해 둔다.
그다음 보관 공간을 늘려 가며 속도가 더 오르지 않는 지점을 찾는다.
마지막으로 가중치 형식을 줄이고 답이 얼마나 달라지는지 견준다.
이 순서로 하면 속도의 이득과 품질의 손실을 따로 볼 수 있다.

---

[^heywire]: <https://news.ycombinator.com/item?id=51025105>

[^phemist]: <https://news.ycombinator.com/item?id=51023805>

[^shagrath]: <https://news.ycombinator.com/item?id=51024741>

[^erfanzar]: <https://news.ycombinator.com/item?id=51024445>

[^freakynit]: <https://news.ycombinator.com/item?id=51025287>
