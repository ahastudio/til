# Qwen-Image-2.1

<https://huggingface.co/Qwen/Qwen-Image-2.1>

<https://github.com/QwenLM/Qwen-Image-2.1>

## 소개

Qwen-Image-2.1은 Qwen 팀이 공개한 텍스트에서 이미지 생성과
이미지 편집을 한 모델로 합친 이미지 모델이다.
저장소 설명은 Qwen의 가장 강력한 오픈소스 이미지 생성 모델이라고 한다.
시각 생성 부분이 7B 파라미터(싱글 스트림 DiT 32층)이고,
생성 품질과 추론 효율과 다용도의 균형을 내세운다.

GitHub의 `homepage` 필드는 비어 있다.
README 맨 위가 가리키는 모델 페이지(Hugging Face와 ModelScope), 블로그, 데모가
프로젝트 사이트 역할을 하고, 헤더에는 Hugging Face 모델 페이지를 사이트로 둔다.
2026년 12월 3일 기준 저장소는 2026년 9월 14일에 만들어졌고
별 2,307개, 포크 169개, 열린 이슈 26개이며 언어는 Python이다.
마지막 푸시는 10월 14일이다.
Hugging Face 모델은 다운로드 약 28만 회와 좋아요 3,714개를 보인다.
블로그 발표문은
[Qwen-Image 2.1 발표문](../llm/qwen-image-2-1.md)에 따로 정리했다.

## 주요 기능

- 컴팩트하고 효율적이다.
  혼합 입자도(mixed-granularity) 어텐션과
  prefix KV 캐시 재사용으로 낮은 계산 비용에서 좋은 품질을 낸다고 한다.
- 투명도를 기본으로 지원한다.
  텍스트로 일반 또는 투명(RGBA) 이미지를 만들고
  투명 레이어를 편집하며 사진에서 피사체를 추출한다.
- 편집이 다양하다.
  참조 이미지를 최대 10장까지 쓰고, 원이나 손으로 그린 표시나 별도
  마스크로 국소 편집을 지정하고, 사람과 제품의 정체성을 보존한다.
- 질감과 미감을 다듬었다.
  타이포그래피, 인물 조명, 세부 묘사를 개선했다고 한다.

### Turbo와 API

2026년 10월 9일에 8번의 디노이징 단계만 쓰는 Qwen-Image-2.1-Turbo가 나왔고,
같은 날 Pro와 Turbo API가 Alibaba Cloud Model Studio에서 정식으로 열렸다.
Turbo는 같은 7B 시각 생성 구조를 쓰고 권장 샘플링 일정이
체크포인트에 들어 있어 Diffusers가 자동으로 읽는다.
`num_inference_steps`만 바꿔서는 Turbo의
저장된 일정이 바뀌지 않는다고 README가 적는다.

## 빠른 시작

요구 사항은 `torch>=2.4.0`, `transformers>=5.17`,
Diffusers 소스 설치, `accelerate`, `pillow`다.
Diffusers는 `QwenImage21Pipeline`으로 텍스트 생성과
이미지 조건 생성을 한 파이프라인에서 처리한다.
아래 코드는 원본 체크포인트의 텍스트-이미지, 투명 이미지 생성이다.

```python
import torch
from diffusers import QwenImage21Pipeline

pipe = QwenImage21Pipeline.from_pretrained(
    "Qwen/Qwen-Image-2.1", torch_dtype=torch.bfloat16
).to("cuda")

image = pipe(
    prompt="A panoramic mountain landscape",
    width=2048,
    height=2048,
    num_inference_steps=40,
    generator=torch.Generator("cuda").manual_seed(42),
).images[0]
image.save("t2i_example.png")

# 투명 이미지는 권장 문장 형식을 쓴다
rgba = pipe(
    prompt="This is an RGBA image with transparency. A cute cartoon dragon sticker. "
           "The image has alpha channel and the background is transparent.",
    num_inference_steps=40,
).images[0]
rgba.save("transparent_example.png")
```

권장 해상도는 네이티브 2K이고 비율별 크기는 1:1이 2048×2048,
4:3이 2400×1792, 3:2가 2528×1696, 16:9가 2752×1536과 그 세로형이다.
기본값은 40단계와 2048×2048이다.
참조 이미지는 `image=[...]`에 리스트로
넘기면 최대 10장까지 다중 참조 합성을 한다.
메모리가 모자라면 `pipe.enable_model_cpu_offload()`를 쓴다.

## 프롬프트 재작성

짧은 프롬프트를 자세한 설명으로 늘려 주는 공식 재작성 모델이 두 가지 있다.
Qwen3.5-VL 9B를 미세 조정한 체크포인트이고
하나는 텍스트-이미지용(`Qwen-Image-2.1-PE-T2I`),
하나는 편집용(`Qwen-Image-2.1-PE-I2I`)이다.
`prompt_rewrite/` 디렉터리의 통합 코드가 `--task t2i`와
`--task edit` 중 입력을 보고 모드를 고른다.

- `run_transformers.py`는 배치 크기 1의 로컬 추론이다.
- `run_vllm.py`는 vLLM 오프라인 배치이고 대량 처리에 권장된다.
- `serve.sh`와 `client.py`는 vLLM 서버와 클라이언트다.
- 출력은 `rewritten_prompt`와 `wh_ratio`(모델이 고른 새 종횡비) 또는
  편집에서 `ratio_follow`(입력 이미지의 종횡비를 따름)다.

## 추론 엔진과 하드웨어

| 항목             | 내용                                                                                                                             |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| vLLM-Omni        | prefix KV 캐시, CUDA Graph 디코드, FP8 양자화, 텐서와 Ulysses 병렬을 지원하고 `vllm serve Qwen/Qwen-Image-2.1 --omni`로 서빙한다 |
| SGLang-Diffusion | `sglang generate`로 텍스트 생성, 다중 이미지 편집, 투명 RGBA 출력을 지원한다                                                     |
| LightX2V         | 텍스트-이미지와 편집을 지원하고 macOS용 LightX2V-Mac-App으로 Apple Silicon에서 Turbo를 돌린다                                    |
| ComfyUI          | Day 0 네이티브 지원, 호환 가중치와 예제 워크플로가 있다                                                                          |
| Intel            | OpenVINO로 Arc Pro B70과 Core Ultra Series 3 내장 GPU의 로컬 추론을 지원한다                                                     |
| AMD              | ROCm, PyTorch, Diffusers로 Radeon GPU에서 실행한다                                                                               |
| FlagOS           | Triton 기반 FlagGems와 Torch-FL 플러그인으로 8개 칩 플랫폼의 사전 빌드 이미지와 가중치를 FlagRelease에 올렸다                    |

## 아키텍처

- 트랜스포머는 32층 7B 파라미터의 싱글 스트림이고 블록 인과 어텐션을 쓴다.
  텍스트는 토큰 단위 인과 마스크, 이미지는 청크 단위 양방향 마스크다.
- 텍스트 인코더는 Qwen3-VL 8B이고
  텍스트 지시와 조건 이미지를 하나의 표현으로 인코딩한다.
- VAE는 64채널 RGBA 오토인코더이고
  공간 압축이 16배라 네이티브 투명도를 지원한다.
- 스케줄러는 Euler 이산 스케줄링과 동적 시프트를 쓰는 Flow Matching이다.

혼합 입자도 어텐션 덕분에 입력 이미지와 텍스트 지시를
첫 디노이징 단계에서 한 번만 계산해 이후 모든 단계에서 재사용한다.
README는 `causal_condition: true`(기본)일 때 이 캐시가 자동으로 작동하며
조건 이미지가 여럿인 편집에서 속도 향상이 크다고 설명한다.

## 라이선스

저장소는 Qwen Research License Agreement를 따른다.
2026년 9월 20일자이고 허가자는
Hangzhou Tongyi Laboratory Technology Co., Ltd.다.
핵심은 비상업 목적(연구나 평가) 한정의 사용과 재배포 허가다.
상업적 사용은 별도의 상업 라이선스를 이메일로 요청해야 한다.
재배포 때는 라이선스 사본과 수정 표시, 정해진 Notice 문구를 포함해야 한다.
이 재료나 출력으로 AI 모델을 만들거나 개선해 배포하면
관련 문서에 “Built with Qwen” 또는 “Improved using Qwen”을 표시해야 하고,
파생물의 주된 이름으로 “Qwen”을 쓸 수 없다.
재료나 출력이 지식재산을 침해한다고 소송을 제기하면 허가가 종료된다.
준거법은 중국법이고 항저우 인민법원이 전속 관할이다.

## 분석

### 모델 하나가 아니라 추론 생태계 전체를 함께 내놓았다

발표 당일 Diffusers, ComfyUI, vLLM-Omni, SGLang, LightX2V,
Intel OpenVINO가 모두 Day 0 지원을 내놓았다고 README는 적는다.
재작성 모델과 코드, Turbo 체크포인트, 호스팅 API,
8개 칩 플랫폼 이미지까지 함께 제공한다.
이는 모델 성능뿐 아니라 곧바로 돌릴 수 있는
경로를 배포 전략의 중심에 둔 구성이다.
이는 이 문서의 해석이다.

### 투명도와 다중 참조가 이 모델의 차별점으로 놓인다

RGBA 오토인코더로 투명도를 모델 안에 넣고 참조 이미지 열 장과 원,
마스크 기반 국소 편집을 한 모델에 합쳤다.
혼합 입자도 어텐션과 prefix KV 캐시 재사용은
이런 다중 조건 편집을 반복할 때 비용을 낮추는 설계다.
작은 모델을 쓰는 이유가 생성보다 편집 반복에 있다는 읽기가 가능하다.
이는 이 문서의 해석이다.

## 비평

### “오픈소스”라는 표현과 연구용 라이선스가 어긋난다

README는 오픈소스로 공개한다고 쓰지만 라이선스는 비상업 한정이고
GitHub도 이를 기타(NOASSERTION)로 분류한다.
상업 사용에는 별도 계약이 필요해서 일반적인 오픈소스 정의와 다르다.
반면 같은 모델의 Pro와 Turbo는 Alibaba Cloud의 유료 API로 제공된다.
공개 가중치가 연구용이고 상용 경로가 API라는 구조다.

### 품질을 보여 주는 것이 쇼케이스 이미지뿐이다

README의 품질 근거는 선별한 예시 이미지(투명도, 다중 참조, 국소 편집,
텍스트 렌더링, 파노라마, 스토리보드)이고 벤치마크 표나 비교 수치는 없다.
속도에 대해서도 Turbo가 8단계라는 점과 KV 캐시 재사용이 속도를
높인다는 서술만 있고 지연 시간이나 메모리 사용량 수치는 적혀 있지 않다.

### 요구 사항과 하드웨어 조건이 구체적이지 않다

필요한 VRAM이 README에 없다.
CPU 오프로딩을 권하지만 어느 GPU에서 어느 해상도가 되는지는 알 수 없다.
FlagOS 항목은 모든 플랫폼에서 추론 정확도가 공식 구현과 정렬되었다고
주장하지만 비교 방법과 수치를 싣지 않는다.
이 주장은 FlagOS 쪽 서술을 README가 옮긴 것이다.

## 인사이트

### 가중치가 열려도 쓰임은 라이선스가 정한다

연구용 라이선스의 의무(출처 문구 표시,
파생 AI 모델의 Built with Qwen 표기, 이름 사용 제한,
소송 시 허가 종료)는 파생물을 배포하는 사람의 행동을 구체적으로 묶는다.
모델을 서비스에 넣으려는 팀은 기술 평가 전에 라이선스의 상업 조항을 먼저
확인해야 하고, 그 확인 결과가 Pro API와 자체 호스팅 중 무엇을 고를지를 정한다.
이는 이 문서의 제안이다.

### Day 0 지원 목록이 새 모델의 채택 속도를 만든다

이미지 모델의 채택은 모델 품질보다 기존 도구 체인(ComfyUI,
Diffusers)에서 바로 돌아가는지에 좌우된다.
발표 날 여러 추론 엔진과 칩 벤더가 지원을 맞춘 것은 모델 공개가
생태계 사전 협력과 함께 이뤄진다는 신호다.
이는 이 문서의 해석이다.
