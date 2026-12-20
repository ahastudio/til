# LiteRT의 Gemma 4 데스크톱 가속 백엔드

원문: [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)

HN 토론: <https://news.ycombinator.com/item?id=50952346> (232점, 48개 댓글)

GN 토론: <https://news.hada.io/topic?id=39296>

## 요약

Google이 2026년 12월 17일 개발자 블로그에 올린 글이다.
Google AI Edge의 기기 내 추론 런타임 LiteRT에
데스크톱용 가속 백엔드 세 가지가 추가되었다.
LiteRT는 이미 Windows, macOS, Linux에서 Gemma 4를 돌리며,
기본으로는 오픈소스 백엔드인 CPU용 XNNPACK과 GPU용 ML Drift를 쓴다.
새 백엔드는 각 칩 업체와 함께 만들었고, 개발자는 같은 LiteRT API로 부르면 되며
업체별 재작성이나 엔진 직접 빌드가 필요 없다고 한다.
글은 기기에서 추론하면 오프라인 동작, 낮은 지연,
토큰당 클라우드 비용 절감, 민감 데이터의 기기 내 보관이 가능하다고 말한다.

### 세 가지 백엔드

| 백엔드              | 하드웨어                      | 모델            | 주장하는 결과                                                                    |
| ------------------- | ----------------------------- | --------------- | -------------------------------------------------------------------------------- |
| NVIDIA TensorRT RTX | GeForce RTX 5080              | Gemma 4 26B-A4B | 64k 컨텍스트에서 prefill 1.6배, decode 1.4배(llama.cpp 대비), 최대 256k 컨텍스트 |
| Apple Core AI       | M4 Pro MacBook Pro            | Gemma 4 E2B     | Neural Engine이 LiteRT의 GPU보다 1.5배 빠르고 에너지는 13.2분의 1                |
| OpenVINO            | Intel Core Ultra 9 386H의 NPU | Gemma 4 12B     | 통합 GPU 대비 decode 약 1.3배, SoC decode 토큰당 에너지 약 절반                  |

NVIDIA 백엔드는 TensorRT RTX 1.7이 첫 로드 때 모델을
GPU에 맞춰 JIT 컴파일하고 캐시한다.
가중치를 뺀 서브그래프와 CUDA 가상 메모리로 컴파일된 모델이
가중치 저장소를 공유해 디스크와 메모리를 줄인다.
mixture-of-experts 모델에는 양자화 연산, 전문가 라우팅,
어텐션용 CUDA 커널을 플러그인으로 더했다.
RTX 5080에서 64k 컨텍스트 프롬프트는 warm cache 상태에서 초당 7,157토큰으로
prefill되어 time to first token이 llama.cpp의 15.1초에서 9.0초로 줄고,
decode는 초당 108.2토큰에서 159.8토큰으로 늘었다.
전문가 가중치가 약 11.6GB여서 VRAM 16GB에서는 KV cache를 VRAM에 두고
넘치는 가중치를 호스트 매핑 메모리로 흘려보낸다.
Surface Laptop Ultra(RTX Spark)에서는 32k 컨텍스트 prefill이 초당 3,687토큰이다.

Apple 백엔드는 처음 로드할 때 Apple silicon과
OS 버전에 맞게 모델을 특수화해 캐시한다.
긴 프롬프트가 Neural Engine에서 매끄럽게 늘어나도록
어텐션을 작은 블록으로 계산한다.
측정은 약 24쪽 문서(16,000토큰)를 128토큰으로 요약하는 작업이다.

Intel 백엔드는 지원하는 그래프 연산을 OpenVINO로 넘기고, CPU 폴백을 유지한다.
짧은 대화형 프롬프트와 32k 입력을 한 배포에서 다루려고 한 모델 파일에
여러 컨텍스트 길이를 담고 런타임에 맞는 가장 작은 그래프를 고른다.
12B 모델은 NPU에서 32,640토큰 프롬프트 기준 prefill 초당 332.5토큰,
decode 초당 11.8토큰이다.

## 분석

### 비교 조건이 배포 기본값과 다르다

글의 수치는 모두 한 조건에서 나온 것이다.
NVIDIA 비교는 LiteRT의 블록 단위 INT4 QAT 모델과 llama.cpp의
Unsloth QAT UD-Q4_K_XL 모델이라는 서로 다른 양자화 구성이다.
Apple과 Intel 비교의 기준은 타사 도구가 아니라 LiteRT 자신의 GPU 백엔드다.
Intel 쪽은 설명 자체가 이 GPU 기준선이 현재 LiteRT의
성능일 뿐 GPU가 낼 수 있는 최선이 아니라고 적는다.
세 비교 모두 multi-token prediction 드래프터를 끄고 쟀다.
따라서 배율은 이 글의 설정 안에서의 값이다.

### 에너지가 속도보다 큰 메시지다

Apple의 13.2배와 Intel의 절반이라는 수치는 속도가 아니라 에너지다.
NPU는 지속 부하에서 전력을 덜 쓰면서
GPU를 화상 통화나 렌더링에 비워 두는 용도로 제시된다.
한 HN 댓글은 이 벤치마크가 16k 토큰을 128토큰으로 요약하는
prefill 중심 작업이라 NPU가 decode에서 GPU보다 약하다는
알려진 특성과 맞아떨어지는 선택이라고 짚었다.[^herf]
decode 전력 벤치마크가 필요하다는 이 지적에 다른 댓글이
llama.cpp의 초안 PR을 소개했다.[^nikwen]

### 이식성 주장의 범위

개발자가 같은 API로 칩을 고른다는 것이 핵심 가치다.
Apple 쪽은 macOS와 iOS가 한 모델을 공유하고,
NVIDIA 쪽은 수동 모델 컴파일이 필요 없다.
다만 첫 로드 때 JIT 컴파일과 캐시가 필요하고,
모델은 허깅페이스의 LiteRT 커뮤니티가 미리 변환한 것을 쓰는 것이 전제다.

## 비평

### 가속 배율의 해석

한 댓글은 Intel 항목의 약 1.30배를 1.3배 빠르다는 뜻으로 읽어야 하며
130% 개선이 아니라 30% 개선이라고 짚었다.[^tmoertel]
글도 1.3배라고 쓰므로 틀리지는 않지만, 헤드라인의 최대 1.6배는
NVIDIA의 prefill 값이고 decode는 1.4배라는 점을 같이 읽어야 한다.

### 누가 Gemma 4를 아직 쓰는가

한 댓글은 지금 Gemma 4를 누가 쓰느냐고 물었다.[^tjwebbnorfolk]
답글은 코드 작성에는 아니지만 수학, 과학, 문서 검토, 이미지 해석에 쓴다고
했고,[^thatsabadlook] 또 다른 답글은 하루 약 150억 토큰을 분석,
추출, 분류 파이프라인에 돌리며 더 새로운 모델보다 낫다고 했다.[^jedjonesuk]
글은 Gemma 4 성능 평가를 다루지 않고 실행 속도만 다룬다.
같은 계열에서 작은 모델이 코딩 중심 평가에 가려졌다는 지적도 있었다.[^dofm]

### llama.cpp 비교의 한계

llama.cpp가 가장 느린 추론 엔진이라는 댓글에 대해 모든 설정(NVIDIA,
AMD, Vulkan, CPU, SSD 오프로드)과 다양한 양자화를 지원하는
유일한 엔진이라는 반론이 있었다.[^lesspassiveobse]
LiteRT의 이점은 지원하는 하드웨어 조합 안에서 나온다.
AMD 하드웨어가 빠졌다는 지적도 있었다.[^ilaksh]

## 인사이트

### 로컬 추론은 칩마다 다른 경로로 열린다

세 칩 업체 모두 자기 가속기용 백엔드를 LiteRT에 붙였다.
GPU는 TensorRT RTX, Apple은 Core AI, Intel은 OpenVINO를 통해서다.
앱 개발자가 이 모두를 직접 지원하는 비용은 크기 때문에,
공통 API 뒤에 업체 백엔드를 두는 구조가 로컬 추론의 배포 단위가 된다.
한 댓글은 2027년이 로컬 모델이 주류가 되는 해일 것이라고 했지만,[^dgellow]
이에 대해 RAM과 GPU 가격이 여전히 높을 것이라는 반론이 나왔다.[^hamuko]

### 모바일에서는 에너지 수치가 더 중요해진다

한 댓글은 노트북에서는 1.5배 지연 차이로 보이는 것이
iPhone에서는 열 제한과 메모리 한도 때문에
지속 GPU decode가 몇 분 안에 막히는 문제가 된다고 짚었다.[^xuli_dev]
같은 댓글은 LiteRT의 ANE 델리게이트가 동적 시퀀스 길이를 어떻게 다루는지 물었다.
글은 블록 어텐션을 언급할 뿐 이 질문에 답하지 않는다.
macOS와 iOS가 한 모델을 공유한다는 주장이 시험받는 곳이 여기다.

---

[^herf]: <https://news.ycombinator.com/item?id=50955197>

[^nikwen]: <https://news.ycombinator.com/item?id=50960714>

[^tmoertel]: <https://news.ycombinator.com/item?id=50964824>

[^tjwebbnorfolk]: <https://news.ycombinator.com/item?id=50955185>

[^thatsabadlook]: <https://news.ycombinator.com/item?id=50955397>

[^jedjonesuk]: <https://news.ycombinator.com/item?id=50955525>

[^dofm]: <https://news.ycombinator.com/item?id=50953839>

[^lesspassiveobse]: <https://news.ycombinator.com/item?id=50958486>

[^ilaksh]: <https://news.ycombinator.com/item?id=50954186>

[^dgellow]: <https://news.ycombinator.com/item?id=50963393>

[^hamuko]: <https://news.ycombinator.com/item?id=50966293>

[^xuli_dev]: <https://news.ycombinator.com/item?id=50954593>
