# Comfy Tatami

<https://blog.comfy.org/p/comfy-tatami-open-weight-pbr-material>

<https://huggingface.co/Comfy-Org/Comfy-Tatami>

HN 토론: <https://news.ycombinator.com/item?id=50939378> (3점, 0개 댓글)

## 소개

Comfy Tatami는 평면 texture image 한 장에서
PBR material map 다섯 개를 추정하는 open-weight model이다.
ComfyUI에서 실행하며, 상업적 사용을 허용하는 Apache-2.0으로 공개했다.

## 만드는 map

| map               | 내용                            |
| ----------------- | ------------------------------- |
| base color        | 조명과 그림자를 뺀 표면 색      |
| normal            | DirectX 방식의 미세한 표면 방향 |
| height            | parallax, tessellation용 변위   |
| roughness         | 반사의 선명함                   |
| ambient occlusion | 틈과 오목한 곳의 부드러운 그늘  |

metalness는 이번 release에서 예측하지 않는다.

## 학습 방법

map마다 Marigold V2의 LoRA를 하나씩 fine-tuning해 모두 다섯 개다.
data는 Quixel Megascans 3,543개와 MatSynth 2,869개 material이며,
Blender에서 2048px로 위에서 본 모습을 render해 썼다.
base color와 ambient occlusion은 Megascans만 사용했다.

## 반복 무늬와 사용법

함께 나온 seamless tiling node로 가장자리가 이어지는
texture를 만든 뒤 Comfy Tatami에 넣으면 map도 이어진다.
ComfyUI 0.49.0 이상의 template library에서
`Comfy Tatami: Image to Material`을 연다.
blog는 RTX Spark에서 prompt부터 map까지 130초가 걸린다고 적었다.

## 분석

### 비어 있던 자리

저자는 weight를 받을 수 있으면서
상업적으로 쓸 수 있는 base material 추정 model이 없었다고 설명한다.
Ubisoft의 CHORD는 연구용 license이고 Patina는 hosted service다.
Megascans의 AI 학습 허용과 Marigold V2 공개가 겹쳐 가능해졌다고 한다.

## 비평

### 평가 근거

비교는 같은 입력의 결과를 눈으로 보는 방식이고 정량 수치는 없다.
저자는 CHORD 개발에 참여한 이력을 밝히고 있다.

### 입력과 출력의 한계

top-down material render로 학습해 평면 texture를 전제한다.
height는 sample마다 정규화하므로 형태는 주지만 실제 깊이는 주지 않아,
자갈과 천의 변위 크기는 작업자가 정해야 한다.
metal이 섞인 material의 metalness map은 직접 만들어야 한다.

## 인사이트

### 도입 판단

game asset에 쓰기 전에 조명을 바꿔 render하며
base color에 그림자가 남는지, 반복할 때 경계가 보이는지 확인한다.
model의 license와 별개로 base model과
생성 image model의 조건도 함께 검토해야 한다.
