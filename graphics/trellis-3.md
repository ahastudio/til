# TRELLIS.3

<https://microsoft.github.io/TRELLIS.3/>

<https://github.com/microsoft/TRELLIS.3>

HN 토론: <https://news.ycombinator.com/item?id=51148915> (320점, 116개 댓글)

GN 토론: <https://news.hada.io/topic?id=40153>

## 소개

TRELLIS.3은 Microsoft Research와 Tsinghua University,
USTC 연구진이 낸 3D 생성 모델이다.
하나의 모델로 전체 형상 생성, 표면 세부 다듬기,
선택 영역 수정, 부품 생성, 장면 확장을 처리한다.

핵심은 모델 학습과 작업 흐름 설계를 분리한 것이다.
모델은 “지정한 3D 영역 안의 형상 생성”을 배우고, 어느 영역을 어떤 참고
자료로 작업할지는 추론 시점에 사람이나 에이전트가 정한다.
에이전트가 현재 형상을 살펴 고칠 곳을 정하고 모델을 다시 호출하는 방식이다.

## 동작 방식

### 대상 영역과 조건

3D 격자를 16³ 복셀(voxel) 블록으로 나누고,
생성할 블록 집합을 대상 영역으로 잡는다.
영역 밖의 값은 바꾸지 않는다.
여기에 세 가지 조건을 선택해서 준다.

| 조건      | 정하는 것               | 입력 예                              |
| --------- | ----------------------- | ------------------------------------ |
| semantic  | 무엇을 만들지           | 텍스트, 여러 각도 이미지, 확대 컷    |
| spatial   | 어디에 어떤 크기로 둘지 | point cloud, 3D에 고정한 이미지 특징 |
| geometric | 어느 표면을 이어 갈지   | 대상 주변의 기존 블록                |

### VAE 없는 형상 표현

각 복셀은 중심에서 가장 가까운 표면까지의 변위를 저장한다.
안팎 구분이 필요 없어 열린 표면과 non-manifold 형상도 표현할 수 있다.
생성 결과와 기존 형상이 같은 표현을 쓰므로,
수정할 때 VAE를 다시 거치며 생기는 오차가 없다.
백본(backbone)은 3.88B parameter의 sparse Transformer다.

## 저장소의 현재 상태

README 기준으로 지금 공개된 것은 형상 생성의 추론 코드다.
학습 코드는 예정이고, 사전 학습 가중치의 공개는 승인이 필요하다고 적혀 있다.
`configs/shape.json`은 구조 설명일 뿐 checkpoint가 아니므로,
가중치 없이는 실행할 수 없다.

| 항목     | 내용                                                 |
| -------- | ---------------------------------------------------- |
| 환경     | Linux, Python 3.12, BF16을 지원하는 NVIDIA GPU       |
| 입력     | 같은 물체의 참고 이미지 최대 8장, 선택 텍스트        |
| 해상도   | 512³, 1024³(기본), 2048³                             |
| 출력     | `mesh.ply`, MP4, 정지 이미지, `sample_metadata.json` |
| 라이선스 | 코드 MIT                                             |

함께 내려받는 Qwen3-VL, DINOv3, RMBG-2.0은 각자의 라이선스를 따른다.
README는 Bria의 공개 가중치가 비상업 용도라고 밝힌다.
따라서 코드가 MIT여도 전체 파이프라인을
상업에 쓸 수 있는지는 따로 확인해야 한다.

## 비평

### 가중치가 없는 공개

Hacker News의 rustyhancock은 구조만 있고
가중치가 없으면 어디에 쓰느냐고 물었다.[^rustyhancock]
lasajar는 Microsoft가 TRELLIS.2 때처럼 몇 주 뒤에
가중치를 내는 일이 많다고 답했다.[^lasajar]
과거 사례는 기대의 근거일 뿐이며,
지금은 프로젝트 페이지의 결과를 사용자가 재현할 수 없다.

### 표시된 해상도의 차이

sourweasel은 프로젝트 페이지의 4096³ 조각 예시와
저장소의 최대 2048³ 설명이 다르다고 물었다.[^sourweasel]
페이지의 예시는 여러 번의 국소 생성을 조합한 결과일 수 있지만,
한 번의 생성 해상도와 조합 결과의 해상도를 구분해 적어야 비교할 수 있다.

### 제작에 쓸 수 있는 mesh

mobiuscog는 와이어프레임(wireframe)이 하나도 보이지 않아 topology가
animation에 적합한지 알 수 없다고 했다.[^mobiuscog]
kodefreeze는 이런 3D 생성 모델의 결과가 멀리서는 좋아 보여도, 작업 흐름 없이는
게임에 바로 쓰기 어렵고 polygon이 많다고 경험을 말했다.[^kodefreeze]
게임이나 animation에 쓰려면 retopology와 texture 작업을 전제로 평가해야 한다.

thenewwazoo는 마을 모형의 길과 계단이 쓰임새와 맞지 않는다며,
세부는 많지만 의도가 없다고 평했다.[^thenewwazoo]
시각적 밀도와 설계의 타당성은 따로 봐야 한다.

---

[^rustyhancock]: <https://news.ycombinator.com/item?id=51149223>

[^lasajar]: <https://news.ycombinator.com/item?id=51149269>

[^sourweasel]: <https://news.ycombinator.com/item?id=51150983>

[^mobiuscog]: <https://news.ycombinator.com/item?id=51149391>

[^kodefreeze]: <https://news.ycombinator.com/item?id=51150787>

[^thenewwazoo]: <https://news.ycombinator.com/item?id=51149703>
