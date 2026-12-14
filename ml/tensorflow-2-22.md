# TensorFlow 2.22 릴리스

원문: [What's new in TensorFlow 2.22](https://developers.googleblog.com/whats-new-in-tensorflow-222/)

HN 토론: <https://news.ycombinator.com/item?id=50860741> (178점, 47개 댓글)

GN 토론: <https://news.hada.io/topic?id=38874>

## 요약

Google Developers Blog에 2026년 12월 9일
Rodney Witcher가 올린 짧은 릴리스 공지다.
TensorFlow 2.22가 나왔고 주요 변화는 Python 3.14 지원,
NVIDIA `tensorflow-cuda13` 패키지, cuDNN 9.10과 9.12,
Intel oneDNN v3.14.1 업그레이드라고 알린다.
전체 변경 목록은 GitHub 릴리스 노트에서 보라고 안내한다.

글의 무게는 “커뮤니티 업데이트” 절에 있다.
앞으로 이 릴리스와 이후 릴리스에서 자원을
중대한 버그 수정과 의존성 갱신에만 쓴다는 것이다.
보안 취약점과 치명적 버그에는 필요한 만큼 마이너와 패치 버전을 내고,
새 Python 같은 의존성 지원에도 필요한 만큼 마이너 버전을 내며,
오픈소스 커뮤니티의 치명적 버그 수정 기여는 계속 검토해 받아들인다.
TensorFlow가 프로덕션의 안정성은 계속 제공하지만, 생성형 AI 신규 작업에는
Keras 3, JAX, TorchTPU의 최신 업데이트를 살펴보라고 권한다.
TensorFlow Lite 사용자는 새로운 온디바이스 ML 워크로드를
위한 기능이 업그레이드된 LiteRT로 옮기기를 권한다.

### 릴리스 노트에 담긴 변경

GitHub의 v2.22.0 릴리스(2026년 11월 30일)가 구체적인 내용을 담는다.[^release]

| 구분        | 내용                                                                                                                                                                                                                                                              |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 호환성 파괴 | TensorBoard 의존성이 기본으로 포함되지 않는다. `tf.summary.*`나 `tf.keras.callbacks.TensorBoard`를 쓰면 `tensorboard`를 따로 설치해야 하고, 그렇지 않으면 `ImportError`가 난다. C 실험 파일시스템 인터페이스에서는 `TF_TransactionToken`과 관련 API가 제거되었다. |
| Python      | 3.14(`cp314`)를 Linux, macOS, Windows에서 공식 지원한다. 지원 범위는 3.10부터 3.14까지다.                                                                                                                                                                         |
| CUDA        | `tensorflow-cuda13` 패키지로 CUDA 13.0과 cuDNN 9.12를 초기 지원하며, 기본 휠은 CUDA 12.5와 cuDNN 9.10이다.                                                                                                                                                        |
| 라이브러리  | Intel oneDNN을 v3.14.1로 올려 합성곱과 전치 커널을 최적화했고, `keras-nightly` 대신 안정판 `keras >= 3.12.0`을 고정한다.                                                                                                                                          |
| `tf.lite`   | `Dequantize`의 QUI4(부호 없는 4비트), `Unpack`의 FP16과 BF16, `Transpose`와 `DynamicUpdateSlice`의 FP16을 지원한다. `Transpose`는 8차원 텐서까지, 데이터 형식은 `FLOAT8_E4M3FN`과 `FLOAT8_E5M2`까지 지원한다.                                                     |

버그 수정으로는 `CheckpointReader`가 동기 읽기 동안 Python GIL을
놓아 멀티스레딩의 데드락(deadlock)을 막고, oneDNN 커널이 차원이 맞지 않는
입력에서 프로세스를 중단하지 않고 `InvalidArgumentError`를 낸다.
`tf.data.Dataset.scan`의 상태 형태 검증,
`tf.image.adjust_contrast`의 누락된 기울기 등록, `tf.nn.softsign`의 2차 기울기,
`tf.image.non_max_suppression`의 빈 입력 분할 오류 수정도 들어 있다.

## 분석

### 공지의 방향은 기능 추가가 아니라 유지 관리의 선언이다

제목은 새 기능을 묻는 형식이지만 본문의 핵심은 앞으로
자원을 버그 수정과 의존성 갱신에만 쓴다는 방침이다.
릴리스의 실제 변경도 Python과 CUDA,
라이브러리 버전을 따라가는 의존성 작업과 버그 수정이 대부분이다.
신규 생성형 AI 작업은 다른 프레임워크로 안내하는 문장이 이 방침의 짝이다.

### 온디바이스 쪽 이동 경로가 같이 제시된다

TensorFlow Lite 사용자에게 LiteRT 이전을 권하는 문장은, 프레임워크 전체가
아니라 온디바이스 런타임이 별도 후계 제품으로 옮겨졌음을 알린다.
같은 릴리스의 `tf.lite` 항목이 새 데이터 형식을
지원하는 점은 이전이 끝나기까지의 유지 관리 성격으로 읽힌다.

## 비평

### 유지 관리라는 단어가 공지에 나오지 않는다는 지적이 있다

HN에서 lynndotpy는 제목이 “What's new”인데 본문에
maintenance라는 말이 없다는 점을 짚는다.[^lynndotpy]
anxman은 TensorFlow가 십 년째 유지 보수 모드였다고 말한다.[^anxman]
공지는 사실상 방침 변경을 담고 있으나
표현은 신규 릴리스의 하이라이트처럼 읽힌다는 평이다.

### 호환성 파괴를 겪어 온 사용자가 떠난 사례가 있다

ziofill은 TF 릴리스마다 하위 호환이 깨지는 일이 가장 답답했고,
그래서 TF에서 jax로 옮겼다고 한다.[^ziofill]
이번 릴리스도 TensorBoard 의존성을 기본에서 빼 `ImportError`가
날 수 있게 했다는 점에서 사용자가 이전과 비슷한 부담을 질 수 있다.

## 인사이트

### 프레임워크 위의 추상화 계층이 이탈 비용을 낮춰 왔다

olavgg는 십 년 동안 작업의 95%를 Keras로 했고 백엔드는
Keras 3 전까지 TensorFlow였다가 이후 JAX를 기본으로 삼았다고 쓴다.[^olavgg]
추상화 계층이 백엔드를 바꿔도 코드를 유지하게 해 주었다는 증언이며,
릴리스 노트가 `keras >= 3.12.0`을 고정하는 구도와도 맞는다.

### 온디바이스 대상의 선택지가 여전히 묻는 질문이다

saidinesh5는 YOLO를 스마트폰, 라즈베리 파이, 오래된 Intel GPU에서
완전 가속으로 돌리려면 요즘 무엇을 쓰느냐고 묻는다.[^saidinesh5]
공지가 LiteRT를 권하는 방향이지만, 이 질문이 스레드에서
나왔다는 사실은 권장 경로가 널리 알려져 있지 않음을 보여 준다.

---

[^release]: GitHub, [TensorFlow v2.22.0 릴리스](https://github.com/tensorflow/tensorflow/releases/tag/v2.22.0), 2026-11-30

[^lynndotpy]: <https://news.ycombinator.com/item?id=50862802>

[^anxman]: <https://news.ycombinator.com/item?id=50863670>

[^ziofill]: <https://news.ycombinator.com/item?id=50867502>

[^olavgg]: <https://news.ycombinator.com/item?id=50863970>

[^saidinesh5]: <https://news.ycombinator.com/item?id=50864028>
