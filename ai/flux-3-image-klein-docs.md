# FLUX 3 Image Klein 개발자 문서

<https://docs.bfl.ai/flux_3/flux3_image_klein>

## 소개

Black Forest Labs의 개발자 문서에서 FLUX 3 Image Klein을 설명하는 페이지다.
문서는 Klein을 FLUX 3 Image의 작고 open-weight인 판이며
이미지 편집용으로 설계했다고 소개한다.
편집 지시문 쓰기, 텍스트로 이미지 만들기, 최대 10장의 참조 이미지 결합,
bounding box로 레이아웃 안내를 할 수 있다.
소비자용 GPU에서 돌아가며 문서가 적은 하한은 RTX 3090이다.
모델 자체는 [FLUX 3 Image Klein](flux-3-image-klein.md)에 정리되어 있다.

문서가 한 줄로 못 박은 규칙은 항상 prompt upsampler를 쓰라는 것이다.
모델이 upsampler가 쓰는 캡션 형식으로 학습되어서
입력한 문장을 그대로 보내면 결과가 눈에 띄게 약해진다고 한다.

## 사양

Klein은 두 가지 변형으로 나온다.

| 항목           | Klein (Distilled)           | Klein Base                 |
| -------------- | --------------------------- | -------------------------- |
| 파라미터       | 5.6B                        | 5.6B                       |
| 최대 해상도    | 4K                          | 4K                         |
| 추론 단계      | 16                          | 50                         |
| Guidance (CFG) | 1                           | 3.5                        |
| bounding box   | 지원                        | 지원                       |
| 적합한 용도    | 빠른 편집과 생성, 로컬 배포 | 추가 학습, LoRA 학습, 연구 |
| 라이선스       | FLUX Kommunity License      | FLUX Kommunity License     |
| 제공 방식      | API, Hugging Face           | Hugging Face               |

API 가격은 출력 해상도별로 이미지 한 장 단위로 매긴다.
텍스트-이미지와 편집의 가격은 같다.

## 사용하는 방법

### API

Klein 엔드포인트 `https://api.bfl.ai/v1/flux-3-image-klein`에 요청을 보내고,
응답으로 받은 `polling_url`을 `status`가 `Ready`가 될 때까지 조회한다.
API는 prompt upsampler를 자동으로 돌린다.
요청 필드는 FLUX 3 Image와 같고 `seed`, `steps`, `output_format`이 더해진다.
편집 결과의 크기는 기본적으로 첫 번째 참조 이미지와 같아서
Klein에는 `match_input`이 없다.
`width`와 `height`는 64픽셀부터 시작한다.

```bash
curl --request POST \
  --url https://api.bfl.ai/v1/flux-3-image-klein \
  --header "x-key: $BFL_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
  "prompt": "Make it a winter night: snow on the roof, the lake is frozen.",
  "images": ["https://example.com/cabin.webp"]
}'
```

### Diffusers와 ComfyUI

Hugging Face에서 모델 라이선스에 동의한 뒤 Diffusers의
`ModularPipeline`으로 로컬에서 돌린다.
이 파이프라인은 텍스트-이미지와 편집 모두에서 upsampler를 매 요청마다 실행하고,
같은 참조 이미지를 upsampler와 모델에 함께 넘긴다.
upsampler는 9B 모델이라 GPU 메모리에 포함해서 계산해야 한다.
ComfyUI는 최신 버전으로 올리고
Hugging Face에서 가중치를 받아 준비된 워크플로를 불러온다.

upsampling을 따로 운영하는 시스템이라면 완성된 장면 캡션을
이미지 단계에 넘길 수 있다.
편집에서는 이미지 단계가 upsampler와 같은 참조 이미지를 써야 한다.
이는 두 단계를 분리하는 방법이지 upsampling을 짧은
지시문으로 대체하는 방법이 아니다.

## LoRA 학습

개인화 학습은 Klein Base로 한다.
문서는 몇 장의 이미지로 단일 GPU에서 학습한 rank 32
LoRA면 새 스타일이나 편집을 가르치기에 충분하다고 말한다.
Base에서 학습한 LoRA는 변환 없이 Distilled에서도 돌아간다.

| 설정              | 값                                         |
| ----------------- | ------------------------------------------ |
| 기반 모델         | Klein Base                                 |
| 데이터셋          | 이미지 20장, 캡션 끝에 트리거 `shtm style` |
| 해상도            | 약 1 MP, 원본 화면비                       |
| LoRA rank / alpha | 32 / 32                                    |
| 옵티마이저        | AdamW, betas (0.9, 0.95)                   |
| 학습률            | 1e-4, 워밍업 200단계 뒤 일정               |
| 단계              | 4000, 250단계마다 체크포인트               |
| 하드웨어          | GPU 1개, 약 4.5시간                        |

예시는 16세기 샤나메 필사본의 공개 도메인 그림 20점으로
학습한 페르시아 세밀화 스타일 LoRA다.
캡션은 내용만 설명하고 끝에 트리거를 붙인다.
AI Toolkit 설정은 UI에서 `FLUX.3 Image Klein (base)`를
고르거나 `arch: flux3`로 지정한다.

Distilled에서 쓸 때는 16단계, CFG 1을 유지하고 LoRA 배율을 조금 낮춘다.
문서의 시험에서는 0.75가 Base와 LoRA의 결과에 가장 가까웠고
0.5에서 1.0 사이면 동작한다.
스타일은 그대로 나오지만 같은 시드라도 Distilled는
머리색이나 달의 위상 같은 세부를 다르게 그린다.

## 비평

### 같은 모델에 대해 문서와 저장소 README가 다른 값을 적는다

이 문서는 Base의 CFG를 3.5로, Distilled의 guidance를 1로 적는다.
저장소 README는 Base가 CFG 4이고 Distilled는 guidance가 없다고 적는다.[^readme]
README는 8 GB GPU에서 int8 파일로 돌릴 수 있다고
하지만 문서가 적은 하한은 RTX 3090이다.[^readme]
두 값 가운데 어느 쪽이 맞는지 문서는 밝히지 않아서
LoRA 학습처럼 설정값이 중요한 작업에서는 어느 쪽을 따를지 사용자가 정해야 한다.

### 문서의 시험 결과는 한 가지 예시에 기댄다

LoRA 배율 0.75가 가장 가까웠다는 결과는
페르시아 세밀화 한 가지 스타일에서 얻은 값이다.
다른 스타일이나 편집 LoRA에서 같은 값이 통하는지는 문서에 없다.
학습 설정도 20장짜리 데이터셋, 4000단계라는 한 구성이고
데이터가 달라질 때 단계 수와 체크포인트를 어떻게 고를지는 별도 가이드로 넘긴다.

## 기억할 원칙

### 이 모델의 사용법은 upsampler를 포함해서 완성된다

API는 upsampler를 자동으로 돌리고, 로컬에서는 사용자가 직접 넣어야 한다.
같은 모델이라도 어디서 돌리느냐에 따라 입력 처리의 책임이 달라진다.
로컬에 옮길 때는 upsampler의 메모리와 같은
참조 이미지를 두 곳에 넘기는 조건을 함께 옮겨야 한다.

### 학습은 Base에서 하고 추론은 Distilled에서 하는 흐름이 기본이다

두 변형이 같은 구조라서 LoRA를 변환 없이 옮길 수 있고,
학습의 품질과 추론의 속도를 서로 다른 모델에서 얻는다.
이 흐름에서는 Distilled가 결과를 조금 다르게 그리기 때문에,
최종 결과를 확인하는 단계는 Distilled에서 하는 편이 안전하다.

---

[^readme]: GitHub, [black-forest-labs/flux-3-image-klein](https://github.com/black-forest-labs/flux-3-image-klein), 2026-12-06
