# Granite Docling V2 2B: 문서 변환 모델

<https://huggingface.co/ibm-granite/granite-docling-v2-2b>

HN 토론: <https://news.ycombinator.com/item?id=50719796> (2점, 2개 댓글)

GN 토론: <https://news.hada.io/topic?id=39386>

## 소개

Granite Docling V2 2B는 문서 페이지의 이미지를 구조가 있는
텍스트로 바꾸는 IBM의 vision-language 모델이다.
글자만 읽는 OCR과 달리 제목, 문단, 목록, 표, 수식,
코드, 그림의 설명을 읽는 순서와 위치까지 함께 내놓는다.
2026년 11월에 공개됐고 라이선스는 Apache 2.0이다.
한국어를 포함해 12개 언어를 지원 언어로 적고 있다.

모델은 DocLang이라는 표시 언어로 답한다.
`docling-core`를 쓰면 이를 Markdown, HTML, JSON으로 바꿀 수 있다.
작은 500M 모델도 따로 있다.

## 성능

IBM이 benchmark 10종의 20,502쪽으로 잰 결과다.
정확도는 페이지 전체 글자가 정답과 얼마나 같은지를 나타내며,
빠진 글과 지어낸 글을 모두 오류로 센다.
속도는 NVIDIA H100 한 장에서 1초에 처리한 쪽수다.

| 모델                        | 파라미터 | 정확도 | 쪽/초          |
| --------------------------- | -------- | ------ | -------------- |
| Granite Docling V2 2B       | 22억     | 95.8%  | 10.1 (MTP)     |
| Granite Docling V2 500M     | 5.4억    | 94.0%  | 18.5 (MTP)     |
| dots.mocr                   | 30억     | 93.5%  | 3.2            |
| MinerU 2.5 Pro              | 12억     | 93.0%  | 3.1            |
| Nemotron 3.5 Parse          | 6억      | 91.6%  | 20.4 (DFlash2) |
| Granite-Docling 258M (이전) | 2.6억    | 76.7%  | 12.9           |

## 사용법

### 한 쪽 변환하기

모델 카드의 예시를 줄인 것이다.
GPU 메모리는 bfloat16에서 약 6GB가 필요하다.

```bash
pip install "transformers>=5.23.0" torch torchvision pillow docling-core
```

```python
import torch
from docling_core.transforms.deserializer.doclang import DocLangDocDeserializer
from PIL import Image
from transformers import AutoModelForImageTextToText, AutoProcessor

model_id = "ibm-granite/granite-docling-v2-2b"
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForImageTextToText.from_pretrained(
    model_id, dtype=torch.bfloat16, device_map="cuda"
)

image = Image.open("page.png").convert("RGB")
messages = [{"role": "user", "content": [
    {"type": "image", "image": image},
    {"type": "text", "text": "<doclang>"},
]}]
inputs = processor.apply_chat_template(
    messages, add_generation_prompt=True, tokenize=True,
    return_dict=True, return_tensors="pt",
).to(model.device, dtype=torch.bfloat16)

output = model.generate(**inputs, max_new_tokens=16384, do_sample=False)
# 구조와 위치가 special token에 들어 있으므로 지우지 않고 해독한다
doclang = processor.decode(
    output[0, inputs["input_ids"].shape[1]:], skip_special_tokens=False
).removesuffix(processor.tokenizer.eos_token)

document = DocLangDocDeserializer().deserialize_str(doclang)
print(document.export_to_markdown())
```

PDF는 쪽마다 이미지로 바꾸어 넣는다.
모델 카드는 `pypdfium2`로 144 DPI에 맞추는 방법을 예로 든다.

### 필요한 것만 뽑기

| 프롬프트                         | 결과                      |
| -------------------------------- | ------------------------- |
| `<doclang>`                      | 페이지 전체               |
| `<doclang> [<table>]`            | 표만                      |
| `<doclang> [<table>, <formula>]` | 표와 수식                 |
| `<doclang> [<ocr>, <layout>]`    | 텍스트와 위치             |
| `<doclang> [<detailed>]`         | 전체와 그림마다 붙인 설명 |

띄어쓰기와 쉼표까지 표와 같아야 한다.
자유로운 지시나 질문에는 답하지 않는다.

### 실행 환경 고르기

| 환경         | 맞는 경우             | 참고                                                 |
| ------------ | --------------------- | ---------------------------------------------------- |
| Transformers | 몇 쪽을 시험할 때     | 가장 단순함                                          |
| vLLM         | 많은 문서를 처리할 때 | MTP를 켜면 초당 약 7쪽에서 10쪽으로 늘고 결과는 같음 |
| MLX          | Apple Silicon Mac     | 8-bit로 줄이면 메모리 약 4GB                         |

## 분석

### 구조를 출력에 넣은 설계

DocLang은 태그와 좌표를 각각 token 하나로 나타낸다.
그래서 HTML로 표를 그리는 것보다 출력이 짧고,
결과가 형식에 맞는지 기계로 검사할 수 있다.
페이지에서 잘라 낸 근거를 원문 위에
표시하거나 표만 다시 읽히는 작업에도 위치 정보가 쓰인다.

### 크기보다 속도의 이점

정확도의 차이는 dots.mocr과 2.3%p지만 처리 속도는 세 배쯤 된다.
문서 수백만 쪽을 처리하는 회사에는 정확도
1%p보다 GPU 시간이 더 큰 차이일 수 있다.
500M 모델은 정확도 1.8%p를 내주고 속도를 두 배 가까이 올린다.

## 비평

### 직접 만든 채점 기준

모든 모델은 IBM이 DocLang으로 바꾸고 손으로 고친 정답으로 채점했다.
IBM도 원래 benchmark의 점수와 견줄 수 없다고 밝힌다.
다른 모델의 출력은 DocLang으로 변환한 뒤 채점했고,
읽지 못한 출력은 0점이 되었다.
자기 형식에 맞춘 평가라 유리할 여지가 있고,
10종 가운데 2종은 공개되지 않은 자료다.

### 한국어 점수의 부재

모델 카드는 한국어가 이전 모델보다 크게 나아졌다고
하지만 언어별 점수를 싣지 않는다.
한국어 공문서처럼 표가 겹치고
세로쓰기나 도장이 섞인 문서에서의 성능은 이 표로 알 수 없다.
전체 평균 95.8%를 한국어 성능으로 옮겨 쓰면 안 된다.

### 지어낸 글의 위험

이 계열의 모델은 글자를 베끼지 않고 생성한다.
흐린 숫자를 그럴듯한 다른 숫자로 채워도 결과는 깨끗해 보인다.
전체 글자의 4.2%가 다르다는 평균에는 조사 하나와
계약 금액 하나가 같은 무게로 들어간다.

## 인사이트

### 도입 전의 작은 시험

자기 문서 50쪽을 골라 표, 스캔, 손글씨, 두 단 편집이 고루 들어가게 한다.
전체 글자 정확도 대신 업무에 쓰는 항목,
예를 들어 금액과 날짜, 표의 칸이 맞는지를 센다.
500M과 2B를 같은 자료로 견주면 큰 모델의 값을 치를 만한지 바로 드러난다.

### 검사할 수 있는 출력의 쓰임

위치가 함께 나오므로 원문과 대조하는 절차를 자동으로 만들 수 있다.
중요한 숫자는 해당 영역을 잘라 다시 읽혀 두 결과가 다르면 사람에게 보낸다.
모델 하나를 더 정확하게 만드는 것보다,
틀린 곳을 드러내는 흐름이 업무에서는 더 큰 효과를 낸다.

### 검색보다 앞에 있는 병목

사내 문서로 답하는 AI의 품질은 검색 모델보다 문서를 읽는 단계에서 먼저 정해진다.
표가 한 줄로 뭉개지면 뒤의 모델이 아무리 좋아도 맞는 칸을 찾지 못한다.
답이 자주 틀린다면 모델을 바꾸기 전에 변환된 Markdown부터 열어 보는 것이 빠르다.
