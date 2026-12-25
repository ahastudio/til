# 4.8GB 추론 모델 Neutrino-2

원문: [Neutrino-2: Frontier 26B Reasoning in 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/)

HN 토론: <https://news.ycombinator.com/item?id=51033885> (660점, 303개 댓글)

GN 토론: <https://news.hada.io/topic?id=39626>

## 요약

Fermion Research가 2026년 12월에 공개한 압축 모델의 발표문이다.
Thinking Machines Lab의 Inkling-2-Mini를 바탕으로 삼아,
매개변수 264억 개는 그대로 두고 가중치를 4.80GB 파일에 담았다.
16비트 가중치(52.14GB)의 11분의 1이고, 공식 배포판(19.53GB)의 4분의 1이다.

원래 모델은 가운데 층을 토큰마다 여러 번 되풀이해 실행하는 looped 모델이다.
발표문은 이 구조가 압축하기 가장 어렵다고 설명한다.
되풀이되는 층에 생긴 오차가 다시 같은 층으로 들어가 쌓이기 때문이다.

### 정확도

벤치마크 아홉 개, 문항 11,689개를 공식 배포판과 같은 조건에서 비교했다.

| 벤치마크        | Neutrino-2 | 공식 배포판 | accuracy retention |
| --------------- | ---------- | ----------- | ------------------ |
| MATH-500        | 98.40%     | 98.40%      | 100.00%            |
| GSM8K           | 96.36%     | 96.44%      | 99.92%             |
| HumanEval+      | 93.29%     | 92.68%      | 100.66%            |
| MGSM(11개 언어) | 89.78%     | 89.38%      | 100.45%            |
| IFEval(strict)  | 89.65%     | 92.98%      | 96.42%             |
| MMLU-Pro        | 82.20%     | 84.05%      | 97.80%             |
| GPQA-Diamond    | 78.79%     | 85.61%      | 92.03%             |
| BFCL            | 78.06%     | 76.13%      | 102.54%            |
| MBPP+           | 76.19%     | 76.46%      | 99.65%             |
| 평균            | 86.97%     | 88.01%      | 98.82%             |

accuracy retention은 압축한 모델의 점수를 원래 점수로 나눈 비율이다.
같은 문항을 푸는 동안 같은 말을 되풀이하며
멈추지 않는 일은 한 번도 없었다고 한다.

### 속도와 메모리

속도는 팬이 없는 16GB M5 MacBook Air에서 쟀다.

| 조건                                         | 초당 토큰 |
| -------------------------------------------- | --------- |
| draft head 사용, 목록·표·JSON 같은 정형 출력 | 102.1     |
| draft head 사용, 수학                        | 80.5      |
| draft head 없음                              | 44.4      |
| GPU를 끄고 CPU만 사용                        | 17.3      |

draft head는 다음 토큰 여러 개를 미리 추측하는 131MB짜리 보조 신경망이다.
추측한 토큰은 본 모델이 모두 확인하므로 정확도는 달라지지 않는다.
NVIDIA H100 한 장에서는 요청 288개를 묶어 처리할 때 초당 2,073토큰이 나온다.

함께 나온 Fermion-KV는 KV-cache compression 기술이다.
131,072토큰을 모두 채워도 모델과 KV cache를 합쳐 메모리 6.3GB에 들어간다.

### 사용 조건

실행 프로그램은 `pip install -U fermion-research`로 설치한다.
가중치는 Fermion Community License 1.1로 배포한다.
연구, 교육, 개인 용도는 무료이고, 연 매출과
투자금이 모두 100만 달러 미만인 회사는 등록하면 무료로 쓴다.
그보다 큰 회사는 상용 라이선스가 필요하다.

## 분석

### 파일 크기와 실행 중 메모리

작은 파일이 곧 빠른 모델은 아니다.
일반 실행 프로그램은 압축된 가중치를 16비트로 풀어서
계산하므로, 디스크에서 줄인 만큼의 이득이 실행 중에 사라진다.
Fermion은 압축된 상태 그대로 읽는 GPU kernel을 Metal,
CUDA, ARM64용으로 따로 썼다.

이 차이는 HN 댓글에서도 드러난다.
_visgean은 가중치를 GGUF로 옮기는 데 20분이 걸렸지만
파일이 약 17GB로 불어났다고 썼다.[^_visgean]
danslo는 llama.cpp의 Vulkan 경로에 맞춰 옮긴 코드를 공개하고
Radeon 8060S에서 초당 70토큰쯤 나온다고 했다.[^danslo]
두 사례를 나란히 놓으면, 4.8GB라는 숫자는 파일 하나의
성질이 아니라 파일과 전용 코드가 함께 내는 결과이다.

### 압축으로 가장 많이 잃은 능력

평균 98.8%는 고르게 나뉜 값이 아니다.
수학과 짧은 코딩 문제에서는 손실이 거의 없고,
대학원 수준 과학 문제인 GPQA-Diamond와 지시 준수를 보는 IFEval에 몰려 있다.
틀린 비율로 바꾸면 차이가 더 또렷하다.
GPQA-Diamond의 오답은 14.4%에서 21.2%로,
IFEval의 오답은 7.0%에서 10.4%로 늘어 둘 다 원래보다 절반 가까이 많아졌다.

HN에서는 지식과 추론을 나누어 보는 설명이 나왔다.
vintermann은 지식을 덜어 내고 추론만 남기는 접근에 대해,
역사나 언어는 추론으로 알아낼 수 없고
추론할 수 있는 것도 매번 다시 발명해야 할 수 있다고 지적했다.[^vintermann]
Neutrino-2의 손실 분포는 이 설명과 어긋나지 않지만,
IFEval은 지식 시험이 아니므로 지식 손실만으로 전부 설명되지는 않는다.

### 측정 조건에 따라 달라지는 속도

제목에 가까운 자리에 놓인 초당 102.1토큰은 정형 출력에서 나온 값이다.
draft head는 다음에 올 내용을 맞히기 쉬울수록 이득이 크다.
그래서 같은 기기에서도 수학은 80.5, 추측이 없으면 44.4가 된다.
코드를 읽고 고치는 작업이 어느 쪽에 가까운지는 표에 나오지 않는다.

기기에 따른 차이도 크다.
etrvic은 M5 MacBook Pro에서 draft head 없이 초당 50.3토큰을 얻었고
나머지 수치도 발표와 같았다고 보고했다.[^etrvic]
anttiharju의 M1 Pro에서는 명령줄 대화가 초당 16토큰,
VS Code의 Copilot 대화창에 연결했을 때는 1.9토큰이었다.[^anttiharju]
발표문도 M1과 M2가 가장 크게 느려진다고 밝힌다.

## 비평

### 시험 조건과 기본 설정의 차이

정확도 표는 생각에 쓰는 토큰을 30,000개까지 허용하고 얻은 결과이다.
설치 후의 기본 설정은 추론 강도가 중간이고 생각 토큰은 4,096개이며,
생각이 되풀이되면 강제로 끊는 장치가 켜져 있다.
사용자가 처음 만나는 모델은 표에 나온 모델보다 덜 생각하는
모델인 셈인데, 기본 설정에서의 점수는 제시되지 않았다.

반복이 한 번도 없었다는 주장도 이 문항들에 한정된다.
HN에서 mobilemidget은 OpenCode에 연결해 쓰니 확인할 코드를 두고
같은 생각을 거듭했다고 썼고,[^mobilemidget]
teebot도 아주 사소한 일에서 같은 현상을 겪었다고 했다.[^teebot]
thatsabadlook은 공개 직후의 가중치와 배포 설정에는 이런 문제가 흔하고
KV cache를 양자화한 탓일 때도 있다며 기다려 보자고 했다.[^thatsabadlook]
원인은 아직 갈리지 않았지만, 한 번에 답하는 시험과
도구를 여러 번 부르는 작업은 다른 조건이라는 점은 분명하다.

### 작은 파일에 유리한 밀도 지표

발표문은 평균 점수를 파일 크기로 나눈 값을 ‘지능 밀도’라 부르고,
GB당 16.8점으로 공개 모델 가운데 가장 높다고 한다.
이 지표에서는 작기만 해도 순위가 오른다.
여기에 쓰인 MMLU-Pro는 보기가 최대 열 개,
GPQA-Diamond는 네 개이므로 무작위로 찍어도 평균 17점쯤 나온다.
1GB짜리 파일이 찍기만 해도 GB당 17점으로 Neutrino-2를 넘는다는 뜻이다.
크기와 정확도를 함께 보려면 나눗셈 하나보다 발표문의
첫 그림처럼 두 축을 그대로 두는 쪽이 정확하다.

### 비교 대상의 선택

Bonsai 2.5, Majorana-1S,
Loyal의 accuracy retention은 각 회사가 자기 시험으로 잰 값이다.
표에 ‘reported’라고 적혀 있기는 하지만, 시험이 다르면 순위를 매길 수 없다.
같은 시험으로 잰 상대는 Majorana-1과 LookAtMyQuant v4 둘이고,
그중 Majorana-1과의 차이는 98.8% 대 98.3%이다.

phillc73은 Mistral 5가 이미 나왔는데
Mistral 3와 4를 비교 대상으로 삼은 점을 아쉬워했다.[^phillc73]
lostmsu는 크기가 비슷한 Qwen 9B의 4비트 판이 빠졌고
터미널 작업 벤치마크 결과도 없다고 지적했다.[^lostmsu]
이 두 비교가 있어야 같은 메모리에서 무엇을 고를지 판단할 수 있다.

### 공개의 범위

압축 방법은 거의 설명되지 않는다.
발표문은 표준 저비트 형식이 looped 구조에 맞지 않았다고만 하고
대신 무엇을 했는지는 밝히지 않는다.
thrtythreeforty는 방법을 영업 비밀로 보는 듯하다며, 큰 회사의 사용을 막는
라이선스 때문에 open-weight라고 부르기도 어렵다고 썼다.[^thrtythreeforty]
원래 모델은 Apache 2.0이지만, NitpickLawyer의 설명대로 이 라이선스는
수정본을 다른 조건으로 내는 것을 허용한다.[^NitpickLawyer]
karakanb은 투자금 100만 달러 기준이면 초기
스타트업 상당수가 빠진다고 보았다.[^karakanb]

‘frontier’라는 표현도 오해를 낳았다.
LPisGood은 크기와 성능의 Pareto frontier를 뜻한다고 풀이했고,[^LPisGood]
throwup238은 그렇다면 Pareto frontier라고 썼어야 한다고 했다.[^throwup238]

## 인사이트

### 16GB 노트북에서 바뀌는 선택

공식 배포판은 약 20GB라서 16GB 기기에는 올라가지 않는다.
이런 기기의 사용자에게 98.8%는 핵심 비교가 아니다.
원래 모델은 선택지에 없었으므로,
비교할 상대는 같은 기기에서 돌던 더 작은 모델이다.
메모리가 넉넉한 사람에게는 결론이 달라진다.
lrytz는 48GB M5 Pro에서 Qwen4-35B-A3B의
4비트 판을 일반 문장 기준 초당 105토큰으로 쓴다고 했다.[^lrytz]
그 자리에서는 더 심하게 압축한 모델을 고를 이유가 줄어든다.

### 평균 점수가 가리는 위험

압축 모델을 업무에 넣을 때는 평균보다 가장 많이 떨어진 항목을 먼저 볼 만하다.
지시 준수와 전문 지식에서 오답이 절반 가까이 늘었다면,
형식을 정확히 지켜야 하는 자동화나 과학 질의에서 그 차이를 먼저 만나게 된다.
반대로 짧은 함수 작성이나 정해진 형식의 도구 호출은 손실이 작았다.
freakynit은 4비트보다 낮은 모델이 가벼운 코딩에는 충분하지만
맥락이 길어지고 도구 호출이 많아지면 크게 흔들려
전문적인 코딩에는 쓰지 않는다고 했다.[^freakynit]
경계는 모델의 크기보다 작업의 길이에 놓여 있다.

### 가중치에서 실행 코드로 옮겨 가는 경쟁력

바탕 모델은 누구나 받을 수 있고, 가중치도 내려받을 수 있다.
Fermion이 닫아 둔 것은 압축 방법과 더 빠른 데이터센터용 kernel이며,
발표문은 이 kernel의 라이선스와 맞춤 post-training을 판다고 적는다.
공개 모델이 늘수록 돈을 받는 자리는
모델에서 실행 비용을 낮추는 기술로 옮겨 간다.
다만 공개 며칠 만에 다른 실행 환경으로 옮긴 코드가 나온 것을 보면,
파일 형식을 닫아 두는 것만으로는 이 우위를 오래 지키기 어렵다.

---

[^_visgean]: <https://news.ycombinator.com/item?id=51035924>

[^danslo]: <https://news.ycombinator.com/item?id=51036105>

[^vintermann]: <https://news.ycombinator.com/item?id=51036859>

[^etrvic]: <https://news.ycombinator.com/item?id=51035059>

[^anttiharju]: <https://news.ycombinator.com/item?id=51034828>

[^mobilemidget]: <https://news.ycombinator.com/item?id=51035510>

[^teebot]: <https://news.ycombinator.com/item?id=51035634>

[^thatsabadlook]: <https://news.ycombinator.com/item?id=51035593>

[^phillc73]: <https://news.ycombinator.com/item?id=51035958>

[^lostmsu]: <https://news.ycombinator.com/item?id=51036367>

[^thrtythreeforty]: <https://news.ycombinator.com/item?id=51033964>

[^NitpickLawyer]: <https://news.ycombinator.com/item?id=51036086>

[^karakanb]: <https://news.ycombinator.com/item?id=51034610>

[^LPisGood]: <https://news.ycombinator.com/item?id=51039638>

[^throwup238]: <https://news.ycombinator.com/item?id=51035709>

[^lrytz]: <https://news.ycombinator.com/item?id=51035532>

[^freakynit]: <https://news.ycombinator.com/item?id=51038918>
