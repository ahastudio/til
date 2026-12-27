# Mirage: 22MB 소형 비전 모델

<https://cactuscompute.com/blog/mirage>

<https://huggingface.co/Cactus-Compute/mirage>

HN 토론: <https://news.ycombinator.com/item?id=50785139> (83점, 14개 댓글)

GN 토론: <https://news.hada.io/topic?id=39650>

## 소개

Mirage는 Cactus Compute가 2026년 11월 6일에 공개한 소형 비전 모델이다.
장면 설명, 객체 탐지, 글자 읽기, 분할 마스크, 관계 파악,
선택지 판단을 한 번에 처리해 JSON으로 돌려준다.
매개변수는 5,130만 개이고 2비트 양자화로 약 22MB이며, 라이선스는 Apache 2.0이다.

제작사는 Galaxy S26에서 처음부터 끝까지 NPU로 74ms,
CPU로 107ms가 걸린다고 밝힌다.
설명 언어는 영어, 독일어 등 7개이고
한국어는 없으며, 글자 읽기는 라틴 문자만 된다.

## 사용법

```sh
pip install -U cactus-compute
```

```python
import cactus

vision = cactus.Mirage()
print(vision.describe("photo.jpg"))
```

처음 쓸 때 엔진과 가중치를 내려받고, 이후의 추론은 기기에서 실행된다.

## 분석

인코더 하나를 상자, 마스크, 글자 읽기가 함께 쓰고
언어 디코더는 설명만 만드는 분업 구조이다.
생성해야 할 토큰이 줄어 작은 크기가 가능해진다.

결과를 텍스트 모델에 넘기는 시험에서는 Qwen3-0.6B가 VQAv2 256문항에서
31.3점을 얻었고, 다른 이미지의 기록을 주면 22.2점이었다.
추론 흔적을 뺀 쪽이 33.1점으로 더 높아 그 이득은
확인되지 않았다고 제작사는 적는다.

## 비평

제작사의 글에는 널리 쓰는 비전 모델과의 정확도 비교가 드물다.
HN의 fzysingularity는 일반화 성능이 나쁘다고
말하고,[^fzysingularity] sky2224는 글자 인식은
RapidOCR 같은 전용 모델이 20MB 미만으로 훨씬 낫다고 평한다.[^sky2224]

c0wb0yc0d3r는 x86 브라우저에서 1초쯤에 돌렸지만 모델이
이미지를 줄여 받는 탓에 자기 용도에서는 결과가 나빴다고 말한다.[^c0wb0yc0d3r]

## 인사이트

여러 기능을 한 파일에 담은 모델은 정확도보다 구성의 단순함을 사는 선택이다.
카메라 앱의 첫 거름 단계처럼 틀려도 다시 확인할 수 있는 자리에 맞는다.

한국어 글자를 다뤄야 하면 이 모델의 글자 읽기는
쓸 수 없으므로 전용 OCR을 함께 두어야 한다.

---

[^fzysingularity]: <https://news.ycombinator.com/item?id=50785938>

[^sky2224]: <https://news.ycombinator.com/item?id=50788722>

[^c0wb0yc0d3r]: <https://news.ycombinator.com/item?id=50790185>
