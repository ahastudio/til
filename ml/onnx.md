# ONNX 모델 교환 표준

<https://onnx.ai/>

<https://github.com/onnx/onnx>

HN 토론: <https://news.ycombinator.com/item?id=41256692> (52점, 11개 댓글)

## 소개

ONNX(Open Neural Network Exchange)는 머신러닝 모델을 저장하고
주고받기 위한 공개 표준이다.
한 프레임워크에서 학습한 모델을 다른 도구,
런타임, 컴파일러에서 쓸 수 있게 하는 것이 목표다.

표준이 정하는 것은 계산 그래프 모델,
표준 데이터 타입, 내장 operator의 세 가지다.
저장소는 명세와 함께 모델을 만들고 검사하는 Python 패키지를 제공한다.
LF AI & Data의 graduate 프로젝트이며 라이선스는 Apache-2.0이다.

ONNX는 실행 엔진이 아니다.
모델을 실행하는 일은 ONNX Runtime 같은 별도의 구현이 맡는다.

## 모델의 구조

모델 파일은 Protocol Buffers로 직렬화한 `ModelProto`다.

| 필드             | 내용                                     |
| ---------------- | ---------------------------------------- |
| `ir_version`     | 파일 형식의 버전                         |
| `opset_import`   | 모델이 쓰는 operator 집합과 버전         |
| `graph`          | 노드, 입력과 출력, 가중치(`initializer`) |
| `functions`      | 모델 안에 정의한 함수                    |
| `metadata_props` | 작성자, 라이선스 같은 임의의 메타데이터  |
| `training_info`  | 선택 사항인 학습 정보                    |
| `configuration`  | 여러 장치에 나누어 실행하기 위한 설정    |

그래프는 순환이 없는 SSA 형태이고, 노드는 위상 정렬된 순서로 놓인다.
추론 모델의 의미는 상태가 없는 함수여서,
난수 operator가 없으면 같은 입력에 같은 출력이 나와야 한다.

함수는 더 기본적인 operator로 풀어 쓴 본문을 가진다.
어떤 런타임에 해당 operator의 구현이 없어도 본문을 펼쳐서 실행할 수 있다.

### 데이터 타입

텐서 원소는 부동소수점, 정수, 복소수, 문자열, 불리언을 지원한다.
`bfloat16`, `float8`, `float4`, `int4`, `int2` 같은 저비트 타입도 들어 있다.
신경망이 아닌 고전 머신러닝 알고리즘은 ONNX-ML 변형의 operator 집합이 담당한다.

타입은 엄격해서 암묵적인 형 변환이 없다.
서로 다른 타입의 텐서를 더하려면 그래프에 `Cast`를 넣어야 한다.
희소 텐서는 2차원만 지원한다.

### 외부 데이터

Protocol Buffers의 크기 제한을 넘는 큰 모델은
가중치를 모델 파일 옆의 별도 파일에 둔다.
각 텐서는 상대 경로, offset, 길이, SHA1 체크섬을 기록할 수 있고,
경로에 `..`를 쓰는 것은 허용되지 않는다.

## 버전 체계

세 가지 버전이 서로 따로 움직인다.

- IR 버전: 파일 형식과 그래프 모델의 버전
- opset 버전: operator 정의 묶음의 버전
- 모델 버전: 모델 작성자가 붙이는 버전

`STABLE`로 공개한 operator의 의미는 바꾸지 않고,
바꿔야 하면 새 버전의 operator를 새 opset에 넣는다.
그래서 오래된 모델은 자신이 선언한 opset의 의미로 해석된다.

2026년 12월에 나온 1.24.0은 IR 14, `ai.onnx` opset 29다.
`Expm1`, `GeGLU`, `GroupedMatMul`, 저비트 양자화용 `Pack`과
`Unpack` 등 8개 operator가 새로 들어왔고, 최소 Python 버전은 3.11로 올랐다.

## 사용법

```bash
pip install onnx
```

### 모델 만들기

`relu.onnx`는 음수를 0으로 바꾸는 `ReLU` 노드 하나짜리 모델이다.
학습 프레임워크나 내려받은 모델 없이 만들 수 있다.

```python
import onnx
from onnx import TensorProto, helper

graph = helper.make_graph(
    [helper.make_node("Relu", ["X"], ["Y"])],
    "relu-example",
    [helper.make_tensor_value_info("X", TensorProto.FLOAT, [3])],
    [helper.make_tensor_value_info("Y", TensorProto.FLOAT, [3])],
)
model = helper.make_model(graph)
onnx.save(model, "relu.onnx")
onnx.checker.check_model(onnx.load("relu.onnx"))
```

직접 만든 모델은 프레임워크의 exporter나 converter로 내보내고,
checker로 검사한 뒤 런타임에서 실행하는 순서를 따른다.

### 모델 검사

```python
import onnx

model = onnx.load("model.onnx")
onnx.checker.check_model("model.onnx")

inferred = onnx.shape_inference.infer_shapes(model)
print(inferred.graph.value_info)
```

`check_model`은 명세를 지켰는지 검사하고,
`infer_shapes`는 실행하지 않고 중간 값의 shape를 추론한다.
2GB가 넘는 모델은 객체가 아니라 파일 경로를 넘겨야 한다.
checker는 구조를 검사할 뿐, 추론을 실행하거나 예측 정확도를 확인하지 않는다.

### 관련 도구

| 작업                     | 도구                                                |
| ------------------------ | --------------------------------------------------- |
| opset 버전 올리고 내리기 | `onnx.version_converter`                            |
| 그래프 최적화            | [onnx/optimizer](https://github.com/onnx/optimizer) |
| 그래프 시각화            | [Netron](https://netron.app/)                       |
| 다른 형식에서 변환       | 프레임워크별 exporter와 converter                   |

## 커뮤니티

ONNX는 공개 거버넌스로 운영되며, 주제별 SIG와 Working Group이 명세를 다룬다.
첫 유럽 밋업은 핵심 시스템(critical system)을 주제로
2026년 12월 10일 프랑스 툴루즈와 온라인 일정을 잡았다.
Airbus, Thales, CEA 등의 발표가 예정되었고,
상호운용성과 함께 검증과 정확도가 의제에 올랐다.

SONNX Working Group은 핵심 시스템에 쓸 수 있도록
operator를 형식 명세로 정의하고 증명, 구현, 시험하는 작업을 한다.
저장소의 로드맵은 2027년 2분기까지 operator 묶음을
분기마다 나누어 다루는 계획을 적고 있다.

## 비평

### 형식의 호환과 실행의 호환

파일이 명세에 맞아도 모든 런타임이 실행할 수 있는 것은 아니다.
런타임은 모델이 선언한 opset을 지원하지 않으면
모델을 거부해야 하고, opset이 올라갈 때마다 구현이 따라와야 한다.
사이트의 소개 페이지는 ONNX를 지원하는 모든 프레임워크가
내장 operator의 구현을 제공한다고 적었지만, 시작하기 페이지는
checker 통과만으로는 런타임 호환이 보장되지 않는다고 안내한다.
실무에서는 뒤의 설명을 기준으로 삼아야 한다.
프로젝트의 지원 도구 페이지는 도구 이름을 모아 보여 줄 뿐 어느 opset과
데이터 타입까지 되는지는 알려 주지 않는다.
모델을 옮기기 전에 대상 런타임의 지원 opset을 먼저 확인해야 한다.

표준 operator만으로 표현하기 어려운 처리도 있다.
공식 개념 문서도 기본 domain의 텍스트용 operator는
필요를 거의 채우지 못한다고 인정한다.
한 Hacker News 사용자는 문자열 조작 같은 작업에는
custom operator나 연결 코드가 필요하다고 말한다[^tajd].
다른 사용자는 평가하던 당시 scikit-learn의
`feature_extraction` 일부를 옮길 수 없었다고 했다[^bunderbunder].
전처리까지 한 파일에 담으려는 계획이라면 이 부분을 먼저 확인할 만하다.

### 모델 파일의 신뢰

ONNX 파일은 pickle처럼 임의의 Python 코드를 담는 형식이 아니지만,
파일을 처리하는 코드의 결함은 별개의 문제다.
2026년에도 셰이프 추론의 out-of-bounds 접근[^ghsa-oob]과
압축된 저비트 텐서를 풀 때의 서비스 거부[^ghsa-dos] 같은 보안 권고가 공개되었다.

프로젝트의 보안 정책도 모델과 입력을 신뢰할 수 있다고
보장하지 않으며, 신뢰할 수 없는 작업에는 격리와 자원 제한을 요구한다.
보안 수정은 최신 릴리스에만 들어가므로, 외부에서 받은 모델을 처리하는 서비스는
버전을 고정해 두기보다 빠르게 올릴 수 있는 절차를 갖추는 편이 안전하다.

### 쓰임새

Netron으로 어떤 ONNX 모델이든 열어 볼 수 있다는 점은
실무에서 자주 도움이 된다[^netron].
모델 배포에서는 안정성을 높이 평가하는 의견도 있는데[^vishnu],
이 평가는 형식 자체보다 ONNX Runtime이라는 구현에 관한 것이다.

## 기억할 점

- ONNX는 모델 형식의 표준이고 실행은 런타임이 맡는다.
- 호환 여부는 opset과 데이터 타입 단위로 확인한다.
- 신뢰할 수 없는 모델은 최신 버전에서 격리해 처리한다.

---

[^tajd]: <https://news.ycombinator.com/item?id=41257144>

[^bunderbunder]: <https://news.ycombinator.com/item?id=41257003>

[^ghsa-oob]: GitHub, [GatherND shape inference (opsets 11-13) reads out of bounds on a negative batch_dims attribute or a negative indices dim](https://github.com/onnx/onnx/security/advisories/GHSA-45c2-8qgc-cgpc), 2026-12-21

[^ghsa-dos]: GitHub, [Denial of service via unchecked expansion of packed sub-byte tensors in ONNX Python APIs](https://github.com/onnx/onnx/security/advisories/GHSA-q69g-f4f5-v8m7), 2026-10-20

[^netron]: <https://news.ycombinator.com/item?id=41256914>

[^vishnu]: <https://news.ycombinator.com/item?id=41256865>
