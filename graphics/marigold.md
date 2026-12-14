# Marigold

<https://marigoldmonodepth.github.io/>

<https://github.com/prs-eth/marigold>

HN 토론: <https://news.ycombinator.com/item?id=38580569> (2점, 1개 댓글)

## 소개

Marigold는 ETH 취리히 연구진이 만든 컴퓨터 비전 방법으로, 사전 학습된 잠재 확산
모델(latent diffusion model)을 이미지 분석 과제에 맞게 미세 조정한다.
처음에는 CVPR 2024에서 구두 발표(Oral)로 채택되고 최우수 논문 후보에
오른 논문 〈Repurposing Diffusion-Based Image Generators for Monocular
Depth Estimation〉으로 단안 깊이 추정(monocular depth estimation)을 다뤘다.
이후 후속 논문 〈Marigold: Affordable Adaptation of Diffusion-Based Image
Generators for Image Analysis〉에서 표면 법선(surface normal) 예측과
고유 이미지 분해(intrinsic image decomposition)로 확장했다.
저장소는 Apache License 2.0이고, 모델 가중치는 RAIL++-M 라이선스이다.

### 핵심 아이디어

Stable Diffusion이 이미지 생성을 학습하면서 쌓은 시각 지식을 깊이
같은 밀집 예측(dense prediction)에 다시 쓰자는 것이 출발점이다.
구조 변경은 최소로 한다.
입력 이미지와 정답 깊이를 Stable Diffusion의 VAE로 잠재 공간에 올리고,
U-Net만 표준 확산 목적 함수로 미세 조정한다.
이미지 조건은 두 잠재 코드를 이어 붙여 U-Net에 넣는
방식이며, 이를 위해 U-Net의 첫 층만 바꾼다.

추론할 때는 입력 이미지의 잠재 코드에 깊이
잠재 코드를 이어 붙여 매 노이즈 제거 단계에 넣고,
정해진 단계 수를 마친 뒤 디코딩한 3채널 결과를 평균해 깊이를 얻는다.
연구진은 합성 데이터만으로 학습하고도 실제 깊이 샘플을 한 번도 보지 않은
채 제로샷으로 여러 벤치마크에서 기존 방법을 대체로 앞섰다고 밝힌다.
후속 논문은 작은 합성 데이터셋과 GPU 한 장으로 며칠 학습한다고 설명한다.

### 제공하는 모델

| 과제                   | 체크포인트                   | 출력                           |
| ---------------------- | ---------------------------- | ------------------------------ |
| 깊이                   | marigold-depth-v1-1          | 깊이 맵                        |
| 표면 법선              | marigold-normals-v1-1        | 법선 맵                        |
| 고유 이미지 분해(외관) | marigold-iid-appearance-v1-1 | 알베도, 거칠기, 금속성         |
| 고유 이미지 분해(조명) | marigold-iid-lighting-v1-1   | 알베도, 확산 음영, 비확산 잔차 |

깊이 v1.1은 2025년 5월 15일에 노이즈 스케줄러 설정(zero-SNR,
후행 타임스텝)과 증강을 바꿔 다시 공개했다.
이전에는 잠재 일관성 모델(LCM) 체크포인트가 2024년 3월 23일에,
학습 코드가 2024년 5월 28일에 올라왔다.
Marigold 파이프라인은 2024년 5월 27일 diffusers
0.28.0부터 핵심 라이브러리에 들어 있다.

### 사용 방법

가장 쉬운 길은 Hugging Face의 온라인 데모와
diffusers 튜토리얼, Google Colab이다.
로컬에서는 `nvidia-docker2`가 있는 GPU 환경에서 도커 이미지로
데모를 띄우거나, 저장소를 내려받아 설치해 쓴다.
코드는 Ubuntu 22.04, Python 3.10.12, CUDA 11.7,
GeForce RTX 3090에서 시험했다고 한다.
Windows에서는 WSL2를 권장한다.

```bash
git clone https://github.com/prs-eth/Marigold.git
cd Marigold
python -m venv venv/marigold
source venv/marigold/bin/activate
pip install -r requirements.txt
```

깊이 추론은 다음과 같이 실행한다.

```bash
python script/depth/run.py \
    --checkpoint prs-eth/marigold-depth-v1-1 \
    --input_rgb_dir input/in-the-wild_example \
    --output_dir output/in-the-wild_example \
    --fp16
```

법선은 `script/normals/run.py`, 고유 이미지 분해는
`script/iid/run.py`로 같은 형식의 인자를 받는다.

### 추론 설정

| 옵션                | 뜻                                                                  | 기본값          |
| ------------------- | ------------------------------------------------------------------- | --------------- |
| `--fp16`            | 반정밀도로 속도를 높이고 VRAM을 줄이지만 결과가 다소 나빠질 수 있다 | 끔              |
| `--ensemble_size`   | 앙상블 추론 횟수. 클수록 평가 결과가 좋아지고 느려진다              | 1               |
| `--denoise_steps`   | 노이즈 제거 단계 수                                                 | 체크포인트 설정 |
| `--processing_res`  | 처리 해상도. 0이면 입력 해상도 그대로 처리한다                      | 모델 설정       |
| `--resample_method` | 크기 조정 방식(bilinear, bicubic, nearest)                          | bilinear        |
| `--seed`            | 재현성을 위한 난수 시드                                             | 없음            |
| `--color_map`       | 깊이 시각화 컬러맵                                                  | Spectral        |
| `--apple_silicon`   | Apple Silicon MPS 가속                                              | 끔              |

기본값에는 Stable Diffusion이 768×768에서 가장 잘 동작한다는 점이 반영되어,
입력을 처리 해상도로 줄이고 결과를 원래 크기로 되돌린다.
논문과 같은 조건으로 비교하려면 깊이는 `--denoise_steps 1 --ensemble_size 10`,
법선은 `--denoise_steps 4 --ensemble_size 10`을 쓴다.
시드를 정해도 하드웨어에 따라 결과가 조금 달라질 수 있다고 한다.

### 평가와 학습

평가 데이터셋은 깊이와 법선용을 따로 내려받아 `BASE_DATA_DIR`에 두고,
`script/depth/eval/` 아래의 추론 스크립트와 평가 스크립트를 차례로 실행한다.
학습은 Stable Diffusion v2 체크포인트가 필요하며, 학습 데이터는 과제마다 다르다.

| 과제                   | 학습 데이터                     |
| ---------------------- | ------------------------------- |
| 깊이                   | Hypersim, Virtual KITTI 2       |
| 법선                   | Hypersim, Interiorverse, Sintel |
| 고유 이미지 분해(외관) | Interiorverse                   |
| 고유 이미지 분해(조명) | Hypersim                        |

학습에서 갱신되는 것은 U-Net과 스케줄러 설정뿐이라, 결과물을 쓰려면 체크포인트의
`unet` 폴더와 `scheduler/scheduler_config.json`을 바꿔 끼운다.
학습이 오래 걸려 시작하지 않으면 tar 대신 폴더 형태의 데이터를 쓰라고 안내한다.

### 후속 작업과 반응

프로젝트 사이트는 깊이 완성(Marigold-DC), 영상 깊이 추정(Rolling Depth, CVPR
2025), 거친 예측의 정제(Better Depth, NeurIPS 2024)를 관련 후속 연구로 소개한다.
사이트의 추천 글 모음에는 ComfyUI 통합, Replicate 공개,
깊이 맵을 Blender나 Godot 장면과 3D 출력에 쓴 사례가 올라와 있다.

## 분석

### 생성 모델을 분석 모델로 돌려 쓴다

Marigold는 생성 모델의 사전 지식이
이미지 이해에도 쓸모 있다는 가정 위에 서 있다.
구조를 거의 바꾸지 않고 U-Net 한 부분만 다시 학습하므로 비용이 작고,
같은 틀을 깊이, 법선, 고유 이미지 분해로 옮길 수 있었다.
후속 논문이 세 과제를 한 방법으로 묶은 것은 이 틀의 확장성을 보여 주는 사례이다.

### 합성 데이터와 제로샷 일반화가 결합된다

학습 데이터는 합성이라 정답이 정확한 대신 실제 장면과 거리가 있다.
연구진은 생성 모델이 이미 본 실제 이미지의 지식이 이 간격을 메운다고 주장한다.
깊이 맵에 정확한 실제 정답을 대기 어려운 만큼 이 구성은 실용적이다.

### 확산 모델이라서 속도와 품질의 선택지가 생긴다

노이즈 제거 단계 수와 앙상블 크기가 품질과 속도의 손잡이로 노출된다.
논문 재현용 설정은 깊이 1단계, 앙상블 10회이고, 원래 CVPR 버전은 50단계였다.
v1.1에서 단계 수가 크게 줄어든 점은 같은 방법이 개선되며
추론 비용이 내려왔음을 보여 준다.

## 비평

### 생성 모델의 비결정성이 따라온다

확산 기반이라 시드에 따라 결과가 달라질 수 있고,
README도 같은 시드에서 하드웨어에 따라 결과가 조금 다를 수 있다고 적는다.
앙상블로 이를 줄이지만 그만큼 추론이 느려진다.
깊이 값이 측정이 아니라 추정이라는 점은
로보틱스나 측량처럼 절대 정확도가 필요한 용도에서 따로 따져야 한다.

### 모델 라이선스가 코드와 다르다

코드는 Apache-2.0이지만 모델 가중치는 RAIL++-M이다.
상업적으로 쓰려는 쪽은 두 라이선스를 따로 읽어야 하며,
모델이 Stable Diffusion에서 파생되었다는 점도 조건에 영향을 준다.

### 비교 수치는 자체 보고이다

프로젝트 사이트의 최신 최고 성능(state-of-the-art) 표현과
비교표는 연구진이 직접 고른 벤치마크 결과이다.
사이트는 같은 방법이 이후 다른 모델에 어떻게 추월되었는지를
다루지 않으며, 최신 비교는 후속 연구와 함께 보아야 한다.

## 인사이트

### 확산 모델은 만드는 도구이면서 보는 도구이다

이미지 생성 모델 하나가 깊이, 법선, 재질 분해까지 맡을 수 있다면,
생성 파이프라인의 중간 산물을 같은 계열 모델이 공급하게 된다.
Blender나 Godot 장면에 깊이 맵을 쓴 사례처럼,
2D 생성물을 3D 작업에 연결하는 입구로 쓸 수 있다.

### 작게 시작해 확장하는 연구 방식의 본보기이다

단안 깊이 추정이라는 하나의 과제에서 시작해 사전 학습 모델의
재사용이 통한다는 것을 보인 뒤, 같은 틀로 다른 과제를 붙였다.
도입하려는 쪽은 자신의 과제에 맞는 체크포인트부터 시험하고,
부족하면 같은 방식으로 미세 조정하는 순서가 자연스럽다.
