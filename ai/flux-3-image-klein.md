# FLUX 3 Image Klein: 오픈 웨이트 이미지 편집 모델

<https://bfl.ai/models/flux-3-image-klein>

<https://github.com/black-forest-labs/flux-3-image-klein>

HN 토론: <https://news.ycombinator.com/item?id=50105288> (7점, 1개 댓글)

GN 토론: <https://news.hada.io/topic?id=35517>

## 소개

FLUX 3 Image Klein은 Black Forest Labs가
공개한 5.6B 파라미터 open-weight 이미지 모델이다.
하나의 모델이 텍스트-이미지 생성, 최대 10장의 참조 이미지를 쓰는 편집,
bounding box로 배치를 지정하는 레이아웃 제어를 모두 맡는다.
저장소에는 이 모델의 참조 추론 코드가 들어 있고, 2026년 10월 15일에 만들어졌다.
2026년 12월 6일 기준 별은 218개, fork는 22개이고 열린 이슈는 7개다.
저장소의 코드는 Apache 2.0이고, 모델 가중치는 FLUX Kommunity License다.
제품 사이트는 상업적 사용을 위해 자체 호스팅 배포를
포함하는 별도 상업 라이선스를 안내한다.

사이트는 이 모델을 편집용으로 설계했고 빠르며
사용자가 직접 맞춤화할 수 있다고 소개한다.
FLUX 3 계열이 이미지, 비디오,
오디오에서 함께 배운 내용을 바탕으로 한다는 설명도 있다.
이 계열의 소개는 [FLUX 3](flux-3.md)에 있고,
이후 공개된 API용 모델은 [FLUX 3.1 Image](flux-3-1-image.md)에 있다.

### 모델 구성

저장소는 세 가지 가중치를 안내한다.
증류한 기본 모델은 16단계에 guidance가 없고,
같은 모델의 undistilled 판인 Base는 50단계에 CFG 4를 쓴다.
세 번째는 프롬프트를 상세한 설명으로 바꾸는 prompt upsampler로,
Apache 2.0이며 Qwen3.5-9B를 추가 학습한 9B 비전-언어 모델이다.
두 모델은 모두 최대 4K 해상도를 지원한다.

README는 용도별로 선택을 안내한다.
생성과 편집을 자체 호스팅으로 하려면 증류 판을,
추가 학습과 LoRA 학습, 연구에는 Base를 쓴다.
8 GB GPU(RTX 3070급)에서는 ComfyUI용 int8 파일을 쓴다.
H200 한 장에서 1 MP 이미지는 증류 판이 약 3초, Base가 약 12초다.

### 설치와 실행

설치는 Python 3.12 가상환경에서 `pip install -e .`로 한다.
Blackwell GPU라면 `.[nvfp4]`로 NVFP4까지 쓸 수 있다.
README는 B200에서 시험했다고 밝힌다.
증류 모델과 upsampler 가중치는 52 GB, 전부 받으면 107 GB다.
명령줄은 `scripts/cli.py`로 텍스트-이미지, 편집,
bounding box 배치를 모두 처리하고 Python에서는 `Models`와 `generate`를 쓴다.

```bash
python scripts/cli.py "put a red bandana around the dog's neck" \
  --image examples/inputs/3.png --out out.png --seed 22
```

bounding box는 `[y_min, x_min, y_max, x_max]`를
0에서 1 사이 값으로 적은 JSON이다.
편집용 박스는 참조 이미지의 위치와 결과에서 놓을 위치를 따로 지정한다.
GPU 메모리는 B200 1024×1024에서 증류 판이 bf16 31 GB, FP8 26 GB, NVFP4 25 GB다.
ComfyUI, Diffusers, SGLang, vLLM, TensorRT LLM용 안내도 README에 있다.

### 안전 장치

안전 검사는 기본으로 꺼져 있고 `--safety`로 켠다.
켜면 프롬프트, 참조 이미지, 결과물에서 저작권이 있는 캐릭터, 브랜드,
공인을 비전-언어 모델로 거르고 NSFW는 분류기로 거르며, 걸린 요청은 거부된다.
저장된 이미지에는 `Software: AI generated`와
`Make: Black Forest Labs` EXIF 태그가 붙는다.

## 분석

### 하나의 모델이 세 작업을 맡는다

생성, 편집, 레이아웃 제어는 대개 서로 다른 모델이나 도구가 맡는 작업이다.
Klein은 이 세 작업을 한 벌의 가중치로 처리하게 해서
배포해야 할 모델의 수를 줄인다.
8 GB GPU에서 돌릴 수 있게 한 int8 파일과 ComfyUI 지원은
소비자용 하드웨어에서 돌릴 수 있다는 약속을 뒷받침한다.

HN의 vunderba는 FLUX 2 Klein 9B가 텍스트-이미지에서 손 같은 해부 구조에
문제가 있었다며, 5B급으로 작아진 이번 모델에서 그 부분이
나아졌는지 지켜보겠다고 적었다.[^vunderba]
그는 Klein의 중심이 편집이며 원본 영역과 목표 영역을 두 박스로
지정해 사물을 옮기는 세밀한 제어가 눈에 띈다고도 평했다.[^vunderba]

### prompt upsampler가 모델의 일부다

README는 upsampler 없이 쓰지 말라고 두 번 강조한다.
모델이 이 upsampler가 쓰는 캡션 형식으로 학습되었고,
입력한 문장을 그대로 보내면 결과가 눈에 띄게 나빠지기 때문이다.
그래서 사용자가 보는 모델은 사실상 두 모델의 조합이다.
메모리 계산도 이를 반영한다.
upsampler가 GPU의 0.35를 예약하고, 함께 올라가지 않으면
따로 돌려 결과를 넘기는 우회 경로가 안내된다.

### 증류 판과 Base를 나누는 이유

Base는 50단계와 CFG가 필요해 느리지만 추가 학습과 연구의 출발점이 된다.
증류 판은 같은 모델을 16단계에
guidance 없이 돌려 약 6배 빠르다고 README는 말한다.
이 구분은 사용자에게 추론과 학습 중 무엇을 하려는지부터 정하게 한다.

## 비평

### 성능 주장은 회사 내부 평가에 기댄다

README는 open-weight 모델 중 품질과 속도에서 앞서며
Elo와 지연의 파레토 경계에 있다고 말한다.
그래프 아래 주석은 Elo가 자체 내부 평가이고
지연은 1 MP 이미지의 API 중앙값이라고 밝힌다.
평가 방법과 비교 조건은 글로 설명되어 있지 않다.
내부 평가로 얻은 순위는 다른 평가자가 재현하기 어렵다.

### 오픈 웨이트의 조건이 이름보다 좁다

가중치는 Apache 2.0이 아니라 FLUX Kommunity License이고,
상업적 배포는 회사와의 별도 라이선스를 안내한다.
자체 호스팅 상업 배포가 라이선스 대상이라는 점은 사이트가 직접 밝힌다.
open-weight라는 표현은 받아서 돌릴 수 있다는
뜻이지 제약 없이 상업적으로 쓸 수 있다는 뜻이 아니다.

### 필수 구성 요소가 설치를 무겁게 한다

권장 구성은 upsampler와 안전용 분류기를 포함해 52 GB의 가중치를 받는 것이다.
코드에는 int8 경로가 없어서
RTX 30 시리즈 이하의 GPU는 ComfyUI 파일을 따로 써야 한다.
FP8은 Ada 이상, NVFP4는 Blackwell만 쓸 수 있어 하드웨어에 따라 길이 갈린다.
README의 시험 환경은 B200 한 종류다.

## 인사이트

### 입력을 바꿔 주는 모델이 사용자 경험의 열쇠가 된다

사용자가 쓴 짧은 문장을 모델이 이해하는 상세한 문장으로 바꾸는 단계가
성능의 상당 부분을 좌우한다는 점은 이 모델의 설계가 보여 주는 경향이다.
모델 하나를 개선하는 일보다 입력을 모델의 학습 분포에
맞추는 일이 품질에 더 직접적일 수 있다.
다만 이 구조에서는 upsampler가 만든 문장이 결과를 정하므로,
결과가 마음에 들지 않을 때 무엇을 고쳐야 하는지 사용자가 판단하기 어려워진다.

### 상업 서비스는 자체 호스팅 판과 API 판으로 나뉘어 간다

같은 계열의 API 모델은 속도와 가격을 앞세우고,
가중치 공개판은 맞춤화와 자체 운영을 앞세운다.
같은 회사가 두 방향을 함께 운영하는 것은 오픈 웨이트를 광고가
아니라 상업 라이선스 영업의 입구로 쓰는 방식으로 읽힌다.
개인이나 연구자는 가중치로, 규모가 큰 기업은 계약으로 들어오게 된다. 

---

[^vunderba]: <https://news.ycombinator.com/item?id=50105565>
