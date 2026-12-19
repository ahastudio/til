# Muse Glimmer 1.5

<https://dev.meta.ai/models/muse-glimmer>

HN 토론: <https://news.ycombinator.com/item?id=50957517> (453점, 142개 댓글)

GN 토론: <https://news.hada.io/topic?id=39267>

## 소개

Muse Glimmer 1.5는 Meta가 내놓은 300억 파라미터 dense model이다.
이미지와 영상 입력을 받는 멀티모달 모델이고,
개발자 페이지는 지원하는 GPU나 호환되는 Mac에서 돌릴 수 있는
Meta가 지금까지 낸 가장 강한 로컬 오픈 모델이라고 소개한다.
같은 크기에서 에이전트와 코딩 성능이 최고 수준이라는 것이 핵심 문구다.
Meta AI Research는 2026년 12월 18일에 출시 글을 냈다.[^research]
1.0은 [별도 문서](muse-glimmer.md)에서 다룬다.

### 모델과 라이선스

개발자 문서는 1.5가 Muse Wonder에서 증류한 최신 버전이라고 설명한다.[^docs]
1.0은 [Muse Spark](muse-spark.md)에서 증류했다.[^docs]
1.5는 1.0에 없던 영상 입력과 1,048,576 토큰의 컨텍스트 창, 양자화를 고려해
훈련한 NVFP4와 INT4 체크포인트, Muse Spark Open 대화 형식을 더했고, 새 가중치와
새 비전 인코더와 새 대화 템플릿을 쓰지만 텍스트 디코더 구조는 1.0과 같다.[^docs]
구조는 비전 인코더를 내장한 디코더 전용 트랜스포머이고,
52개 디코더 층이 슬라이딩 윈도 어텐션과 13개의 전체 어텐션 층을 섞으며
전체 어텐션 층만 컨텍스트 전체의 KV cache를 가진다.[^docs]
가중치는 Apache 2.0으로 공개한다.[^docs]

페이지는 이 모델의 용도를 세 가지로 소개한다.
도구 호출이 믿을 만하고 재시작해도 상태가 유지되며
스스로 기억을 관리해 몇 시간짜리 세션에서도 에이전트가 일하게 한다는 것,
화면과 문서를 읽고 연결된 도구로 앱을 쓴다는 것,
가중치를 받아 미세 조정하고 양자화해 어디든 배포할 수 있다는 것이다.

### 벤치마크

표는 Meta가 페이지에 낸 값이다.
1.5와 비교 모델 세 개는 xhigh 설정이고 1.0만 high 설정이다.

| 분야     | 벤치마크                       | 1.5 (xhigh) | 1.0 (high)  | Inkling 2 Mini | Qwen 3.8-27B | Qwen4-35B-A3B |
| -------- | ------------------------------ | ----------- | ----------- | -------------- | ------------ | ------------- |
| 에이전트 | AA-Briefcase v1.1 Elo          | 1,547       | 480         | 1,263          | 1,391        | 1,485         |
| 에이전트 | GDP.pdf-AA                     | 26.8        | 10.0        | 16.8           | 16.4         | 15.6          |
| 에이전트 | AutomationBench-AA             | 65.0        | 6.8         | 41.8           | 48.2         | 57.9          |
| 에이전트 | Terminal-Bench-Science 0.1-AA  | 18.1        | 0.0         | 1.4            | 0.5          | 5.2           |
| 에이전트 | Agents' Last Exam v1.1         | 39.7        | 13.2        | 20.7           | 24.8         | 28.9          |
| 코딩     | DeepSWE v1.1                   | 74.1        | 4.4         | 48.2           | 49.1         | 63.0          |
| 코딩     | FrontierCode-AA 2.0            | 26.2        | 1.3         | 15.1           | 14.9         | 16.1          |
| 코딩     | Terminal-Bench 4.1-AA          | 34.9        | 0.5         | 5.6            | 5.6          | 21.2          |
| 멀티모달 | OSWorld v2.1                   | 32.1        | 1.9         | 10.0           | 22.4         | 17.2          |
| 멀티모달 | ScreenSpot Pro                 | 72.6 / 83.9 | 60.4 / 53.7 | 76.5 / 87.7    | 60.2 / 43.3  | 70.0 / 71.4   |
| 멀티모달 | Chartography                   | 29.8 / 78.0 | 13.0 / 13.5 | 22.1 / 72.5    | 14.5 / 51.2  | 20.5 / 67.7   |
| 멀티모달 | VideoMME v2                    | 66.0        | 52.3        | 56.6           | 61.1         | 62.8          |
| 다국어   | Omnilingual GAIA 영어 / 비영어 | 84.0 / 73.0 | 73.2 / 62.4 | 72.2 / 59.0    | 72.2 / 61.3  | 78.3 / 63.9   |
| 다국어   | Multiloko 평균 EM / 격차 EM    | 74.9 / 46.4 | 58.9 / 72.4 | 73.1 / 49.2    | 60.7 / 68.8  | 46.3 / 66.0   |
| 추론     | HLE Diamond-AA                 | 24.7        | 9.1         | 15.2           | 15.3         | 11.1          |
| 추론     | AA-Omniscience v1.1            | -5.9        | -32.0       | -9.0           | -6.0         | 2.0           |
| 추론     | MLCR-AA                        | 23.3        | —           | —              | 22.8         | 5.6           |

ScreenSpot Pro와 Chartography는 앞이 원래 값,
뒤가 Python 사용 시 값이고, Multiloko의 격차 EM은 낮을수록 좋다.

### 토큰 효율

출시 글은 1.5가 더 적은 토큰으로 과제를 푼다고 강조한다.
Artificial Analysis 지능 지수 v5.0.2에서
1.5(xhigh)는 출력 토큰 8,865만 개로 34점을 받아,
비교한 오픈 웨이트 모델 15개와 함께 놓은 도표에서 효율 쪽에 있다.[^research]
같은 도표에서 Alibaba의 두 모델은 1억 2,780만 토큰에
20점과 1억 7,460만 토큰에 25점이다.[^research]
추론 노력은 low부터 xhigh까지 조절하며
1.0의 하네스와 스캐폴드와 호환된다.[^research]

### 로컬 실행

양자화 체크포인트는 두 가지다.[^research]
INT4는 Apple Silicon, Blackwell 이전의 NVIDIA와 AMD와 Intel GPU, CPU를 겨냥하고,
NVFP4는 Blackwell 이후의 NVIDIA GPU(RTX 50 시리즈)를 겨냥한다.[^research]
가중치와 100만 토큰 KV cache를 합친 메모리는 INT4가 약 22.1GiB,
NVFP4가 약 21.8GiB이고, 평균 정확도 저하는
16개 벤치마크 기준 각각 2.0%와 1.3%다.[^research]
런타임 연산과 활성화 버퍼에 2.5~3.5GiB가 더 들고, 24GiB GPU는
512K 컨텍스트를 담거나 비전 인코더를 CPU로 내리면 100만을 담는다.[^research]
KV cache를 4비트로 양자화하면
RAM 32GB로 100만 토큰 컨텍스트가 가능하다고 한다.[^research]
모든 체크포인트에는 DFlash-2 draft model이 함께 들어 있고
DFlash 방식의 speculative decoding으로 디코딩을 빠르게 한다.[^research]
디코딩에서 목표 모델이 한 번에 검증하는 토큰은
M5 Max에서 8개, 다른 장치에서 16개다.[^research]

Meta는 로컬 서버를 띄우는 오픈소스 추론 엔진 muse-inference도 함께 냈다.
PyTorch와 ExecuTorch와 Helion으로 만들었고 Apple Silicon과
NVIDIA와 AMD GPU에서 도구 호출과 다중 세션을 지원한다.[^research]
llama.cpp와 ExecuTorch를 지원하고 vLLM과 SGLang으로 대규모 서빙을,
TorchTitan으로 미세 조정을 한다고 밝힌다.[^research]
페이지는 가중치 내려받기와 함께 프롬프트 가이드, 양자화,
speculative decoding, vLLM, llama.cpp, ExecuTorch 문서를 연결한다.

### 안전과 공개 방침

출시 글은 Meta Superintelligence Scaling Framework에
따라 가장 심각한 위험을 평가했고 공개에 필요한 기준을 충족했으며
결과는 모델 카드에 있다고 밝힌다.[^research]
미국의 오픈소스 AI가 창업자의 진입 장벽을 낮추고 개발자의 배포 통제력을 높이며
모델에 대한 검증을 넓힌다는 논거도 낸다.[^research]

## 분석

### 같은 구조에서 후속 훈련으로 올린 성능

1.5는 1.0과 텍스트 디코더 구조가 같다.[^docs]
구조가 같으므로 개선은 새 가중치에서 나온 것으로 보이며,
증류 교사도 Muse Spark에서 Muse Wonder로 바뀌었다.
페이지의 표에서 1.0이 거의 0에
가까운 항목(Terminal-Bench 4.1-AA 0.5)이 1.5에서는 34.9가 된다.

### 토큰 효율이 속도 논쟁을 바꾼다

dense model은 같은 하드웨어에서 활성 파라미터가 적은 MoE보다 느리기 쉽다.
minimaxir는 벤치마크가 전날 나온 Mistral 5 Nano와 비슷하지만
이쪽은 dense 30B이고 Mistral은 활성 70억이라 더 느릴 수 있다고 했다.[^minimaxir]
bensyverson도 Qwen4 35B에 속도에서 뒤진다고 짚었다.[^bensyverson]
jeremyjjj는 Artificial Analysis의 과제당 토큰이 약 7만 5천 개로
Qwen4 35B-A3B의 27만 5천 개보다 훨씬 적어서,
dense가 느리다는 점만 볼 필요는 없다고 했다.[^jeremyjjj]
Wheen은 토큰을 3분의 1 이하로 쓰기 때문에
VRAM에 다 들어가면 Qwen4-35B보다 벽시계 시간이 빠를 것이라고 계산했다.[^wheen]
dofm은 1.5가 낮은 추론 설정에서 몇백 토큰만 생각하고 곧바로
macOS WebKit 래퍼가 처리하기 어려운 사용자 정의 컨텍스트 메뉴 해법을 냈는데,
Qwen 4 35B에서는 그 답을 얻으려고 강하게 밀어붙여야 했다고 전했다.[^dofm]
다만 M1 Max에서는 1.0이 빠르지 않았고,
dense 모델은 프리필이 느리다고 했다.[^dofm]

### 24GB급 GPU에서의 실행

arcfour는 RTX 4090에서 돌리고 있다고 답했고,[^arcfour]
sams99는 같은 4090에서 코드 생성 159 tok/s, 코드 편집 136 tok/s, 산문 81 tok/s,
12만 토큰 문맥 검색 105 tok/s이고 프리필은 2,565 tok/s라고 적었다.[^sams99]
a_e_k는 공식 GGUF와 llama.cpp 최신 소스로 컨텍스트 524,288을 할당하고
24GB GPU에서 약 2GB의 여유를 남겼다.[^a_e_k]
반면 unethical_ban은 LM Studio를 3090에 올렸을 때 권장 컨텍스트가
8192여서 쓸 만한 길이가 되는지 의문을 제기했다.[^unethical_ban]
jjcm은 NVFP4 체크포인트를 RTX 6000 Pro에서 스트림당 약 35 tok/s,
세 스트림 병렬로 합계 약 102~109 tok/s에 돌렸다.[^jjcm_speed]
sams99의 수치는 speculative decoding의
수용률에 따라 작업별로 달라진다고 한다.[^sams99]

### 로컬 모델의 쓸모

okdood64가 유료 클라우드 모델이 아니라 로컬 모델이 필요한 경우를 묻자,
ijustlovemath는 데이터 브로커나 frontier lab에 노출하고
싶지 않은 독점 지식재산이라고 했다.[^ijustlovemath]
dgellow는 사용량 한도가 없다는 점을,[^dgellow] teaearlgraycold는 Protonmail을
쓰기 때문에 이메일 작업을 로컬 모델로 한다고 했다.[^teaearlgraycold]
이들은 성능 순위와 무관하게 데이터 경계와 한도라는 이유로 로컬을 택한다.

## 비평

### 벤치마크는 Meta가 고른 비교다

표에서 ScreenSpot Pro는 Inkling 2 Mini가, AA-Omniscience는 Qwen4-35B-A3B가
1.5보다 높고 출시 글도 이 둘을 최고 결과로 표시한다.[^research]
비교 모델은 Meta가 고른 오픈 모델 세 개와 이전 버전이고,
이름에 AA가 붙은 Artificial Analysis 계열 항목이 많다.
1.0은 high, 나머지는 xhigh라서 추론 설정이 결과에 섞이고,
1.0이 0에 가까운 항목이 있어 1.5의 개선폭이 더 크게 보인다.
ekianjo는 Artificial Analysis가 컴팩션을
허용하지 않아 이 평가를 신뢰할 수 없다고 했다.[^ekianjo]

### 눈에 보이는 시각 능력의 한계

페이지는 화면과 문서를 읽는다고 내세우지만,
jjcm이 돌린 이미지를 HTML로 바꾸는 평가에서는 1.0보다 크게 좋아졌어도
이 작업에는 거의 쓸 수 없는 수준이라고 했다.[^jjcm_eval]
simonw는 DGX Spark에서 3D 펠리컨 장식 사진을 입력해 3D 모델을 얻어 보았고
로컬 모델치고 나쁘지 않다고 평가했다.[^simonw]

### 모델 계보에 대한 이견

thatsabadlook은 이제 집에서 Opus를 쓰는 셈이라고 했지만, garciasn은
Meta의 자체 수치를 믿는다면 Haiku 5.5 high와 xhigh 사이라고 했다.[^garciasn]
lern_too_spel은 Meta가 아직 frontier 모델을 만든 적이 없다며
지켜보겠다고 했다.[^lern_too_spel]
1.0도 Qwen3.6 27B를 앞섰다가 곧 3.8 27B에 밀린 전례를 anana_가 들며
1.5도 다음 Qwen에 밀릴 수 있다고 봤다.[^anana_]

### 접근 경로와 신뢰

gslepak은 Meta 페이지가 모델 링크를 목록에 두지 않았다며
Hugging Face 직접 링크를 올렸고,[^gslepak] easterncalculus는
내려받기에 로그인을 요구하는 것이 기만적이라고 했다.[^easterncalculus]
이에 smartestroom은 페이지 아래에 주요 추론 프레임워크 세 가지의
안내가 있다고 반박했다.[^smartestroom]
thoughtpeddler는 오픈 웨이트에 백도어가 있을 가능성을 지적했고,[^thoughtpeddler]
metalspot은 기술적으로는 쉬워도 걸리면 브랜드가
돌이킬 수 없이 무너져 위험이 크지 않다고 답했다.[^metalspot]

## 인사이트

### 메모리가 연산보다 귀할 때 dense 30B가 맞는다

israrkhan은 지금은 메모리가 연산보다 부족해서 48GB MacBook에는
활성 파라미터가 많은 MoE보다 Glimmer가 맞는다고 했다.[^israrkhan]
daemonologist는 VRAM이 적고 시스템 메모리가 큰 오래된 게임용 PC에서는
MoE가 훨씬 빠르다고 보탰다.[^daemonologist]
어느 모델이 좋으냐는 속도와 메모리 한도 가운데 무엇이 병목인지에 달렸다.

### 양자화를 훈련에 넣어 크기와 품질을 맞췄다

akazantsev는 이 4비트 체크포인트가 단순한 사후 양자화가
아니라 더 큰 모델이 가르친 Gemma 4 QAT 같은 것이라고 이해했다.[^akazantsev]
Meta는 INT4와 NVFP4를 모두 내고 평균 정확도 저하를 2.0%와 1.3%로 밝혔으며,
skohan은 FP8을 건너뛴 것이 흥미롭다고 했다.[^skohan]
로컬 사용자가 결국 보는 것은 원본 점수가 아니라 양자화 뒤에도 남는 품질이다.

### 로컬 모델의 가치는 데이터 경계와 한도에서 나온다

로컬을 쓰는 이유가 점수가 아니라 한도와 비공개라는 증언들이 반복된다.
이는 클라우드 모델이 앞서 가는 동안에도 로컬 오픈 모델이 쓰이는 이유가 된다.
그래서 이 모델의 평가는 얼마나 똑똑한가뿐 아니라 내
컴퓨터에서 어떤 길이와 속도로 도는가를 함께 봐야 한다.

---

[^research]: Meta AI Research, [Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models](https://research.meta.ai/blog/muse-glimmer-1-5), 2026-12-18

[^docs]: Meta, [Muse Glimmer - Meta Model API](https://dev.meta.ai/docs/muse-glimmer)

[^minimaxir]: <https://news.ycombinator.com/item?id=50958026>

[^bensyverson]: <https://news.ycombinator.com/item?id=50958994>

[^jeremyjjj]: <https://news.ycombinator.com/item?id=50959471>

[^wheen]: <https://news.ycombinator.com/item?id=50959416>

[^dofm]: <https://news.ycombinator.com/item?id=50960161>

[^arcfour]: <https://news.ycombinator.com/item?id=50959168>

[^sams99]: <https://news.ycombinator.com/item?id=50961901>

[^a_e_k]: <https://news.ycombinator.com/item?id=50960538>

[^unethical_ban]: <https://news.ycombinator.com/item?id=50959648>

[^jjcm_speed]: <https://news.ycombinator.com/item?id=50959349>

[^ijustlovemath]: <https://news.ycombinator.com/item?id=50960708>

[^dgellow]: <https://news.ycombinator.com/item?id=50961049>

[^teaearlgraycold]: <https://news.ycombinator.com/item?id=50960811>

[^ekianjo]: <https://news.ycombinator.com/item?id=50959514>

[^jjcm_eval]: <https://news.ycombinator.com/item?id=50959305>

[^simonw]: <https://news.ycombinator.com/item?id=50961452>

[^garciasn]: <https://news.ycombinator.com/item?id=50959117>

[^lern_too_spel]: <https://news.ycombinator.com/item?id=50961547>

[^anana_]: <https://news.ycombinator.com/item?id=50958447>

[^gslepak]: <https://news.ycombinator.com/item?id=50958017>

[^easterncalculus]: <https://news.ycombinator.com/item?id=50960881>

[^smartestroom]: <https://news.ycombinator.com/item?id=50961837>

[^thoughtpeddler]: <https://news.ycombinator.com/item?id=50959678>

[^metalspot]: <https://news.ycombinator.com/item?id=50961356>

[^israrkhan]: <https://news.ycombinator.com/item?id=50960398>

[^daemonologist]: <https://news.ycombinator.com/item?id=50960911>

[^akazantsev]: <https://news.ycombinator.com/item?id=50959684>

[^skohan]: <https://news.ycombinator.com/item?id=50958550>
