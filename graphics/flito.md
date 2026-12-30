# FLiTo 단일 단계 이미지 3D 생성 모델

<https://apple-aiml-research.github.io/ml-flito/>

<https://huggingface.co/apple/FLiTo>

<https://github.com/apple-aiml-research/ml-flito>

HN 토론: <https://news.ycombinator.com/item?id=50998269> (2점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=39903>

## 소개

FLiTo는 Apple과 UC Riverside 연구진의 ICLR 2027 논문 모델이다.
사진 한 장에서 한 번의 생성 단계로 3D 물체의 잠재 토큰을 만들고,
LiTo 디코더가 3D 가우시안과 메시로 복원한다.

## 성능

| 모델            | B200      | M5 Max  | 가중치 크기 |
| --------------- | --------- | ------- | ----------- |
| FLiTo 1단계     | 0.2초     | 3.2초   | 4.1GB       |
| FLiTo 4단계 2종 | 0.3~0.4초 | 8.5~9초 | 3.6~4.1GB   |
| LiTo 교사 모델  | 5.1초     | 188초   | 3.6GB       |

시간은 입력 이미지에서 3D 가우시안까지이며 배경 제거와 저장은 뺀 값이다.
프로젝트 페이지는 가장 강한 1단계 비교 모델보다 FID를 47% 낮췄다고 말한다.

## 사용법

```bash
pixi run python demos/flito/fastapi_flito_demo.py --port 8000
```

macOS(Apple Silicon)와 NVIDIA GPU를 갖춘 Linux를 지원한다.

## 라이선스

가중치는 Apple Machine Learning Research Model 라이선스로, 연구 목적에 한정된다.
데모의 기본 배경 제거 모델 BRIA RMBG-2.0도 비상업용이다.

## 분석

### 2차원 감독으로 단계 줄이기

논문은 입력 사진 재구성과 교사 분포 정합을 하나의 목적식으로 묶고,
특징 분포, 의미 일관성, 사람 선호 감독을 더한다.
단계를 줄일 때 무너지는 품질을 2차원 신호로 보완하는 접근이다.

### 도구로서의 속도

프로젝트 페이지는 사진 7장의 휴게실을 Claude가 three.js로 만들고,
FLiTo를 도구로 불러 물체를 하나씩 생성한 예를 보인다.
초 단위 생성은 에이전트의 작업 흐름에 넣기 좋다.

## 비평

### 수치의 범위

3.2초는 50개 물체의 평균이며
시험 물체의 범위 밖에서의 품질은 따로 확인해야 한다.
속도 비교도 기기와 측정 구간을 맞춰 읽어야 한다.

### 쓸 수 있는 범위

가중치와 배경 제거 모델 모두 상업 이용에 제한이 있어 제품에 넣기 어렵다.

## 인사이트

### 빠른 3D는 장면 구성의 부품이 된다

물체를 하나씩 만들면 나중에 옮기고 교체할 수 있다.
게임 시안이나 공간 배치 검토에 먼저 시험해 볼 만하다.
