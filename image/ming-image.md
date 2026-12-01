# Ming Image: 디자인 이미지 모델 계열

<https://github.com/inclusionAI/Ming-Image>

## 소개

Ming Image는 inclusionAI가 공개한 시각 디자인 생성과 편집 가능한 레이어 분해용
모델 계열이다.
inclusionAI는 Ant Group이 만든 오픈소스 AI 조직이다.
저장소에는 홈페이지가 등록되어 있지 않고, 설명과 토픽도 비어 있다.
코드는 Python이고 라이선스는 MIT이며, 2026년 9월 17일에 만들어져 11월 26일에
마지막으로 갱신되었다.
2026년 12월 1일 기준 별 273개, 포크 15개, 열린 이슈 8개다.

저장소 README는 모델을 세 개로 나눈다.
Ming-Image-0.2-Design은 최신 Design 모델이고 0.1 Design과 같은 추론 코드를 쓴다.
Ming-Image-0.1-Design은 이전 세대의 시각 디자인 생성 모델이다.
Ming-Image-0.1-Design-Layer는 평평한 디자인 이미지를 독립적으로 편집할 수 있는
투명 레이어로 나누는 모델이다.
세 모델 모두 DiT(diffusion transformer) 파라미터가 6B라고 표에 적혀 있다.

개발자는 Design 모델이 UI, 인포그래픽, 포스터, 글자가 많은 구성과 투명 배경
이미지를 만든다고 설명한다.
Hugging Face의 0.2 모델 카드는 0.2가 복잡한 구도, 조명, 글자 렌더링을 개선했고
전자상거래 대표 이미지, UI 시안, 공간 렌더링에 쓸 수 있다고 쓴다.[^hf-card]
같은 카드는 이번 업그레이드가 레이어 분해를 글자 단위 부품까지 더 잘게
나눈다고도 적는다.[^hf-card]

## 구성

### 코드와 체크포인트

저장소는 `infer.py` 하나로 두 작업(`text-to-image`, `layer-decompose`)을
실행하는 구조다.
`diffusion/` 아래에 오토인코더, 생성기, 패딩, 파이프라인, 트랜스포머가 있고,
최상위에 Bailing MoE 계열 LLM과 비전 인코더 모델링 파일이 있다.
Hugging Face 쪽 체크포인트는 `mllm`, `connector`, `mlp` 같은 하위 폴더로 나뉘어
있다.[^hf-card]

README의 체크포인트 계약은 각 체크포인트가 `transformer/config.json`에 두 필드를
선언하게 한다.
텍스트 투 이미지는 `alignment_padding_mode`가 `"zero_masked"`이고
`multi_frame_output`이 `false`이며, 레이어 분해는 각각 `"learned"`와 `true`다.
두 필드는 함께 있어야 하고 VAE는 4채널 `AutoencoderKLQwenImage`여야 한다.
누락되거나 알 수 없는 값은 오류이며 로더는 디렉터리 이름으로 동작을 추측하지
않는다.

### 실행 조건과 기본값

검증된 최소 배포는 메모리 80GiB 이상의 GPU 한 장에서 BF16으로 돌리는 구성이다.
Python 3.10 이상과 CUDA를 쓸 수 있는 PyTorch가 필요하고, `requirements.txt`는
torch 2.4.0, transformers 4.57.1, diffusers 0.36.0 등을 정확한 버전으로
고정한다.
attention은 기본이 `eager`이고 FlashAttention 2는 선택이며, `sdpa`를 고르면 로드
시점에 실패하도록 해 두었다.

| 작업             | 단계 | CFG | 크기 입력                | 기본 또는 권장값                                |
| ---------------- | ---- | --- | ------------------------ | ----------------------------------------------- |
| 텍스트 투 이미지 | 12   | 1.0 | `--width`와 `--height`   | 2048 × 2048 (기본), 2560 × 1440, 2432 × 1824 등 |
| 레이어 분해      | 12   | 2.0 | `--resolution` 작업 크기 | 입력 비율 유지, 1024 권장, 512는 더 빠름        |

레이어 분해는 요청한 레이어 수에 더해 맨 앞에 합성 전체 이미지 한 장을 더
반환하고, CLI는 그 첫 장을 건너뛰고 `layer_01.png`부터 저장한다.
레이어 수는 프롬프트의 `Decompose this image into N layers` 또는 `Number of
layers: N` 문구에서 읽는다.

### 프롬프트 재작성기

README는 더 나은 결과를 위해 Figma 스타일의 구조화된 프롬프트를 권장한다.
짧은 캡션을 지시를 잘 따르는 VLM이 `canvas_settings`와 `layers` 두 키를 가진
JSON으로 바꾸고, 각 레이어에는 설명, 정규화된 좌표 문자열(`cx`, `cy`, `w`, `h`),
계층 관계, 색상 목록을 적는다.
화면에 그릴 문자열은 한 글자도 바꾸지 않고 한 레이어가 정확히 한 번만 소유한다.
이 재작성은 `infer.py` 바깥의 전처리이며 `Ling-3.0-flash-VL` 또는
`qwen3.8-27B`를 쓸 수 있다고 적혀 있고, 시스템 프롬프트 전문이 저장소에 실려
있다.

레이어 분해에도 별도의 재작성이 있다.
사용자의 거친 레이어 계획을 받아 맨 앞 레이어부터 배경까지 같은 수의 레이어로
다시 쓰며, 글자는 맨 앞에 원문 그대로 인용하고 글자를 받치는 카드나 배지는 따로
레이어로 두고 배경이 나머지 받침면을 흡수한다.
투명 배경 이미지를 만들 때는 README가 제시한 고정 문구 열 개(중국어 다섯 개,
영어 다섯 개) 중 하나만 프롬프트 맨 앞에 붙이라고 한다.

### 함께 쓰는 skill과 배포

README는 두 가지 에이전트 skill을 소개한다.
Ling UI Design은 생성한 시각 참조와 레이어 분해를 이용해 에이전트가 UI 코드를
만들고 눈으로 확인하게 돕고, Image to Editable PPT는 생성한 슬라이드 이미지 한
장을 편집 가능한 PowerPoint 한 장으로 다시 만든다.
둘은 별도의 워크플로이며 의존성과 호환 모델 서비스는 각 skill의 안내를 따르라고
한다.
서빙은 vLLM-Omni를 권장한다.

## 분석

### 생성과 분해를 한 쌍으로 묶는 디자인

Ming Image는 디자인 이미지를 생성하는 모델과, 그 이미지를 투명 레이어로 되돌리는
모델을 같은 계열로 내놓는다.
생성 쪽은 Figma 스타일 레이어 목록을 입력으로 권장하고, 분해 쪽은 레이어별
명세를 입력으로 받는다.
두 입력이 모두 위에서 아래로 쌓인 레이어 목록이라는 점에서, 이 계열은 이미지를
한 장의 결과가 아니라 레이어로 이루어진 문서로 다루는 방향을 택했다.
PPT 변환 skill이 슬라이드 이미지를 편집 가능한 요소로 바꾸는 것도 같은 방향의
사용처다.

### 모델 하나가 아니라 파이프라인이 제품이다

README의 권장 경로는 VLM 재작성기를 거친 JSON 프롬프트를 모델에 넣는 것이다.
재작성은 `infer.py` 밖에 있고, 재작성에 쓰는 모델도 따로 골라야 한다.
그래서 결과의 품질은 6B DiT 하나가 아니라 재작성기, 프롬프트 형식, 모델의 조합에
달린다.
저장소가 시스템 프롬프트와 가이드 프롬프트 전문을 싣는 것은 이 조합을 재현할 수
있게 하려는 선택으로 읽힌다.

### 재현성을 위한 엄격한 계약

버전 고정, 누락 시 실패하는 체크포인트 계약, `sdpa`를 막는 로더, 가중치 없이
도는 계약 테스트는 같은 쪽을 향한다.
요구 파일 첫머리의 주석은 이 의존성 집합이 2026년 9월 16일에 두 체크포인트
계열에서 끝까지 검증된 환경이며 더 넓은 호환 행렬이 아니라고 밝힌다.
호환 범위를 넓히는 대신 검증한 한 점을 보장하는 방식이다.

## 비평

### 순위 주장은 열린 가중치 안에서만 성립한다

README는 0.2 Design이 Artificial Analysis의 AA-Image-T2I v2.1 종합 순위에서 열린
가중치 모델 중 1위라고 쓴다.
Artificial Analysis의 순위표에서 이 모델은 전체 24위(23위에서 25위 구간)이고
Elo는 1095±12, 표본은 4,996개이며, 1위 GPT Image 2.6 Sunburst(max)의 Elo는
1266이다.[^aa-leaderboard]
같은 페이지는 열린 가중치 부문에서 Ming-Image-0.2-Design이 H3-Image와
Qwen-Image-2.1을 앞선다고 설명한다.[^aa-leaderboard]
문장은 틀리지 않지만 비교 집단이 열린 가중치 모델로 좁혀져 있다는 점이 순위
화면에 드러나지 않는다.
또 이 순위는 일반 텍스트 투 이미지의 선호 투표이므로, 모델이 내세우는 글자
정확도나 레이아웃 충실도를 직접 재는 것은 아니다.

### 0.2의 근거 자료가 얇다

0.2 행의 Blog와 Demo 칸은 비어 있다.
0.1 때 기술 보고서를 문의하는 이슈가 2026년 9월 29일에 열렸고 댓글 없이 열려
있다.[^issue-6]
0.2의 개선 주장(복잡한 구도, 조명, 글자 렌더링)을 뒷받침하는 수치는 순위
스크린샷이 전부이며, 모델 카드는 그 결과를 11월 23일의 예비 평가라고 부르고
README는 11월 25일 기준이라고 적는다.[^hf-card]
학습 데이터와 방법, 글자 렌더링 평가는 저장소에 없다.

### 레이어 모델이 0.1에 머물러 있다

모델 카드는 이번 업그레이드가 레이어 분해를 글자 단위 부품까지 더 정밀하게
나눈다고 쓴다.[^hf-card]
그런데 README의 모델 표에는 0.2 레이어 모델이 없고, 레이어 분해는 계속
0.1-Design-Layer를 쓴다고 적혀 있다.
Ant Ling의 Twitter 스레드는 0.2-Design-Layer를 함께 소개하면서 Layer는 다음 주에
오픈소스로 공개할 계획이라고 썼다.[^ant-ling-thread]
모델 카드의 개선 문장은 이 아직 공개되지 않은 가중치를 가리키는 것으로 읽히고,
공개 전까지는 저장소의 표에 0.1만 있다.

### 하드웨어와 환경의 문이 좁다

검증된 구성은 80GiB GPU 한 장이다.
고정된 torch 2.4.0은 NVIDIA Blackwell(`sm_120`)에서 돌지 않는다는 이슈가 열려
있고, 이슈 작성자는 문서화된 eager 대체 경로도 중간에 FlashAttention 2를 켜려
한다고 보고했다.[^issue-4]
API 제공자를 찾는다는 이슈도 있어 작성자는 제공자 한 곳이 모델을 내렸다고
적었으며, Artificial Analysis의 이 모델 가격 칸은 준비
중이다.[^issue-10][^aa-leaderboard]
직접 돌릴 수 있는 사람의 범위가 README가 말하는 열린 가중치보다 좁다.

### 투명 배경 프롬프트는 안정성 근거가 없다

README는 투명 배경을 위해 열 개의 고정 문구 중 하나를 맨 앞에 붙이라고 하지만
성공률이나 실패 조건은 적지 않는다.
이슈 하나는 `isolated subject, alpha matte, no background`를 붙였는데 효과가
없었다며 레이어 모델을 써야 하는지, 알파 생성이 불안정한 것인지
물었다.[^issue-5]
문구 목록이 잘 되는 조합의 목록인지 시도해 볼 후보 목록인지 구별되지 않는다.

## 인사이트

### 이미지가 문서가 되면 산출물의 단위가 바뀐다

생성과 분해가 짝을 이루면 결과물은 한 장의 PNG가 아니라 `layer_01.png` 같은
레이어 묶음이 된다.
디자이너의 작업 흐름에서 이는 래스터 이미지를 받아 윤곽을 다시 따는 수고를
레이어 분해가 대신한다는 뜻이다.
그 위에서 PPT 변환과 UI 코드 생성 skill이 이어지는 것은, 모델 출력이 최종 결과가
아니라 편집기와 에이전트로 넘어가는 중간 형식이 된다는 신호다.

이 구조에서 어려운 점은 레이어 수와 역할을 사용자가 먼저 정해야 한다는 것이다.
분해 모델은 레이어 계획을 입력으로 받고, 그 계획을 다듬는 일도 재작성기라는 또
다른 모델이 맡는다.
분해의 품질은 계획이 이미지에 맞느냐에 달려 있어서, 계획을 잘못 세우면 모델이
맞는 답을 낼 길이 없다.
이는 글에 없는 구조에서 이끌어 낸 해석이다.

### 재작성기를 거친 입력과 거치지 않은 입력은 다른 모델이다

README는 짧은 프롬프트를 쓰는 경로와 구조화된 JSON을 쓰는 경로를 모두 보여 주고
후자를 권장한다.
순위표의 점수가 어느 입력으로 얻어졌는지는 저장소에 나와 있지 않다.
도입하려는 쪽은 같은 모델에 자기 프롬프트를 그대로 넣었을 때와 재작성기를 거쳤을
때의 결과를 나란히 비교해 봐야 한다.
재작성기가 더 큰 VLM이라면 개선분의 일부는 DiT가 아니라 재작성기에서 올 수 있다.

### 고정된 의존성은 새 하드웨어 세대에서 먼저 깨진다

정확한 버전 고정은 한 환경에서의 재현을 보장하는 대가로 환경이 바뀔 때 가장 먼저
걸림돌이 된다.
Blackwell 이슈와 torch를 2.4.0에서 올리자는 의존성 갱신 요청이 열려 있는 것이 그
예다.
검증 범위를 좁게 선언한 저장소는 정직하지만, 사용자가 쓰는 GPU가 바뀌는 속도가
검증을 갱신하는 속도보다 빠르면 선언된 환경과 실제 환경 사이의 거리는 계속
벌어진다.
80GiB 한 장이라는 요구까지 더하면 이 모델은 당분간 서버급 환경에서 도는 모델로
남는다.

---

[^hf-card]: Hugging Face, [Ming-Image-0.2-Design](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design), 2026-11-26

[^aa-leaderboard]: Artificial Analysis, [AA-Image-T2I v2.1 Leaderboard - Top AI Image Models](https://artificialanalysis.ai/image/leaderboard/text-to-image), 2026-12-01

[^issue-6]: GitHub, [Technical Report](https://github.com/inclusionAI/Ming-Image/issues/6), 2026-09-29

[^issue-4]: GitHub, [Blackwell (sm_120) support: PyTorch pin and eager attention fallback](https://github.com/inclusionAI/Ming-Image/issues/4), 2026-09-24

[^issue-10]: GitHub, [Can't find available API for this model!](https://github.com/inclusionAI/Ming-Image/issues/10), 2026-11-22

[^issue-5]: GitHub, [Transparent-background generation 提示词不起效果？](https://github.com/inclusionAI/Ming-Image/issues/5), 2026-09-28

[^ant-ling-thread]: Twitter, [We're introducing Ming-Image-0.2-Design and Ming-Image-0.2-Design-Layer.](https://twitter.com/AntLingAGI/status/2125916926048358827), 2026-11-26
