# Qwen4 35B 오픈 모델

<https://huggingface.co/Qwen/Qwen4-35B-A3B>

HN 토론: <https://news.ycombinator.com/item?id=50755448> (1026점, 250개 댓글)

## 소개

Qwen4-35B-A3B는 Qwen 팀이 Hugging Face에
공개한 오픈 웨이트(open-weight) 모델이다.
라이선스는 Apache-2.0이고, 입력은 텍스트와 이미지와 영상이며 출력은 텍스트다.
저장소는 2026년 12월 3일에 만들어졌고
2026년 12월 7일 기준 내려받기가 약 10만 2천 회, 좋아요가 약 5,900개다.
가중치는 33개 조각의 BF16이고 파라미터 수는 합쳐서 약 568억이다.
모델 카드는 Qwen3.8-Flash-Next 출시 뒤 커뮤니티가 Qwen4 구조를
로컬과 자체 호스팅에서 폭넓게 써 왔다고 말하며 시작한다.
같은 구조와 학습 기법 위에서 플래그십 [Qwen4-Max][max]를 만들었고,
이제 Qwen4 오픈 모델 시리즈가 나오고 있다는 설명이다.

### 구조

파라미터는 총 350억에 활성 30억이고,
여기에 N-gram 임베딩 200억과 MTP 20억이 더해진다.
은닉 차원은 2048, 층은 40개이며 배치는 다음과 같다.
Gated DeltaNet과 전문가 혼합(MoE) 층 세 개에 이어 Qwen
Sparse Attention과 MoE 층 하나를 한 묶음으로 열 번 반복한다.
선형 어텐션(linear attention)과 희소 어텐션(sparse attention)을 섞은 구조이고
컨텍스트 길이는 기본으로 1,048,576토큰이다.

| 요소                    | 값                                                          |
| ----------------------- | ----------------------------------------------------------- |
| Gated DeltaNet          | 선형 어텐션 헤드 V 32개와 QK 16개, 헤드 차원 128            |
| Qwen Sparse Attention   | Q 16개와 KV 2개, 헤드 차원 256, 예산 512블록 또는 2,048토큰 |
| 인덱서                  | MQA, 쿼리 헤드 4개와 공유 키 헤드 1개, 헤드 차원 128        |
| MoE                     | 전문가 256개, 라우팅 8개와 공유 1개, 전문가 중간 차원 512   |
| N-gram 임베딩           | 1천만 개의 바이그램과 트라이그램, 두 번째 층에 적용         |
| Gated Residual          | 가지 4개, 병목 차원 256                                     |
| MTP                     | 한 층, 여러 단계로 학습                                     |
| 토큰 임베딩과 출력 차원 | 248,320(패딩 포함)                                          |

모델 카드는 구조의 이점을 세 가지로 요약한다.
첫째, 선형 어텐션과 희소 어텐션의 혼합이 긴 시퀀스에서 추론을 빠르게 하고
캐시 크기를 크게 줄여 100만 토큰 컨텍스트를 가능하게 하며,
N-gram 임베딩은 추가 계산이나 가속기 메모리 부담 없이 품질을 높인다.
둘째, 지식 노동의 작업 흐름을 깊이 다루어 오래 이어지는 에이전트 작업이 좋아졌고
프런트엔드와 3D 모델링과 게임 개발 같은 시각적 산출물 코딩도 더 낫다.
셋째, 토큰 효율이 좋아져서 작업에 필요한 상호작용 횟수가 줄고
각 회차의 사고가 모든 노력 수준에서 더 간결하며 수준 사이의 구분도 뚜렷해졌다.

### 성능표

모델 카드의 그림은 12개 벤치마크에서 Qwen4-35B-A3B를 Qwen3.8-Flash-Next,
Qwen3.8-27B, Inkling2 Mini와 비교한다.
표의 값은 그림에 적힌 숫자다.

| 벤치마크                 | Qwen4-35B-A3B | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
| ------------------------ | ------------- | ------------------ | ----------- | ------------- |
| DeepSWE v1.1             | 61.8          | 58.7               | 42.2        | 48.2          |
| Terminal Bench 4.1       | 21.2          | 24.2               | 5.6         | 5.6           |
| FrontierCode-AA 2.0      | 16.1          | 27.1               | 14.9        | 15.1          |
| NL2Repo                  | 51.7          | 48.1               | 42.3        | 41.8          |
| Work360                  | 42.9          | 43.7               | 37.1        | 30.4          |
| APEX Agents v1.1         | 59.0          | 61.0               | 47.5        | 50.9          |
| AA-Briefcase v1.1 (Elo)  | 1486          | 1567               | 1391        | 1263          |
| AutomationBench-AA       | 57.9          | 55.9               | 48.2        | 41.8          |
| HealthBench Professional | 47.4          | 34.8               | 29.8        | 45.7          |
| GPQA                     | 86.9          | 91.7               | 89.2        | 86.9          |
| Chartography             | 27.8          | 24.6               | 27.8        | 22.1          |
| VideoIndex               | 52.9          | 51.4               | 51.9        | 44.0          |

그림 아래의 주석은 출처를 밝힌다.
Terminal Bench 4.1과 FrontierCode-AA 2.0, AA-Briefcase v1.1,
AutomationBench-AA의 점수는 Artificial Analysis에서 인용했고
APEX-Agents v1.1은 Mercor 리더보드에서 인용했다.
Work360은 산업과 전문 업무 흐름의 능력을 재는 Qwen 팀의 자체 벤치마크다.
Chartography의 점수는 `min_pixels`를 4096×32×32로 두고 얻었다.

### 사용 방법

서빙은 SGLang과 vLLM, TokenSpeed를 쓰라고
권하고 각각의 쿡북과 레시피를 연결한다.
로컬 배포는 llama.cpp, ollama, unsloth, mlx-vlm, LiteRT-LM이 지원한다.
관리형 추론은 Qwen Cloud의 `qwen4-35b-a3b`이며
공식 내장 도구 같은 기능이 더 있다고 한다.
토크나이저는 참조 구현을 함께 내놓는데, `tiktoken`에 의존하고
생성할 때 `trust_remote_code=True`가 필요하다.
Jinja 채팅 템플릿은 하위 호환용으로만 두었고, 같은 텍스트를 만들지만 참조 구현이
제어 토큰과 일반 토큰을 ID 수준에서 구분하므로 토큰 ID는 다를 수 있다.

사고 제어는 `reasoning_effort`와 `preserve_thinking`으로 한다.
기본값은 `high`와 `preserve_thinking` 켜기다.
추론 노력 수준(reasoning effort)은 네 단계다.

| 수준    | 쓰임                           |
| ------- | ------------------------------ |
| `xhigh` | 품질이 가장 중요한 복잡한 작업 |
| `high`  | 일반 작업(기본값)              |
| `low`   | 사고를 최소로 한 빠른 응답     |
| `off`   | 사고를 완전히 끔               |

`enable_thinking=False`는 `reasoning_effort="off"`와 같다.
모델이 단순하다고 판단하면 `off`가 아닌 수준에서도 사고 없이 바로 답할 수 있다.
카드는 여러 회차에 걸친 에이전트 작업에서는 노력 수준을 낮춘다고
전체 완료 시간이 줄지는 않는다고 경고한다.
회차마다는 빠르더라도 분석이 부족해 실패와
재시도가 늘어 전체 지연과 토큰 소비가 커질 수 있다는 것이다.

권장 샘플링은 사고 모드에서 `temperature=1.0`,
`top_p=0.95`, `top_k=20`이고 `presence_penalty=0.0`이다.
사고하지 않는 모드에서는 `temperature=0.7`,
`top_p=0.80`, `top_k=20`이고 `presence_penalty=1.5`다.
`presence_penalty`는 0에서 2 사이로 조절해 끝없는 반복을 줄일 수 있지만
높이면 언어가 섞이고 성능이 조금 떨어질 수 있다고 한다.
100만 토큰 컨텍스트 안에서 사고에 최대 262,144토큰,
최종 응답에 최대 131,072토큰을 할당하라고 권한다.
긴 영상은 `video_preprocessor_config.json`의
`longest_edge`를 469,762,048(영상 토큰 22만 4천 개에 해당)로
올리면 시간 단위 영상에서 더 높은 프레임 속도로 표집할 수 있다고 한다.
영상 프레임 표집은 vLLM에서만 되고 기본값은 `fps=2`다.

## 분석

### 구조의 목표는 캐시와 메모리다

카드가 내세우는 이점 대부분은 긴 문맥의 비용을 줄이는 쪽에 있다.
선형 어텐션 층은 이전 내용을 고정 크기의 상태로 압축하고,
희소 어텐션 층은 인덱서가 고른 2,048토큰 안에서만 어텐션을 계산한다.
그래서 시퀀스가 길어져도 캐시와 계산량이 완만하게 늘어난다.
네 층 가운데 세 층이 선형 어텐션이라는 배치는 이 목표를 그대로 보여 준다.

### 총 파라미터 대비 활성 비율이 매우 낮다

활성 30억은 총 350억의 약 8.6%이고,
N-gram 임베딩을 합친 약 568억과 비교하면 더 낮다.
N-gram 임베딩은 모델이 짧은 토큰열마다 참조하는 표여서
계산량을 늘리지 않고 파라미터를 늘리는 수단이다.
카드는 이 임베딩이 가속기 메모리 부담을 더하지 않는다고 쓰는데,
가중치 파일 크기는 작아지지 않으므로 어디에 저장하느냐가 배포의 변수가 된다.

### 성능표는 이전 세대 소형 모델과의 비교다

비교 대상은 같은 팀의 Qwen3.8-Flash-Next와 Qwen3.8-27B, 그리고 Inkling2 Mini다.
Qwen4-35B-A3B는 12개 중 DeepSWE, NL2Repo, AutomationBench-AA,
HealthBench Professional, VideoIndex에서 앞서고
Chartography에서는 Qwen3.8-27B와 같은 값이다.
Terminal Bench, FrontierCode-AA, Work360, APEX Agents,
AA-Briefcase, GPQA에서는 Qwen3.8-Flash-Next가 앞선다.
새 모델은 표 안에서 모든 곳에서 이기는 모델이 아니고, 소프트웨어 공학과
저장소 개발 쪽에서 이득이 보이고 터미널과 추론 쪽에서는 이전 모델이 낫다.

### 사고 수준의 구분을 제품 기능으로 내세운다

카드는 `xhigh`부터 `off`까지 네 단계를 제공하고
수준 사이의 구분이 뚜렷해졌다고 말한다.
낮은 수준이 여러 회차 작업에서 오히려 느릴 수 있다는 경고도 직접 적는다.
같은 모델을 작업의 성격에 맞춰 쓰라는 안내여서,
사용자는 모델을 고르는 일에 더해 사고 수준을 고르는 일도 해야 한다.

## 비평

### 점수는 자체 평가와 인용이 섞여 있다

Work360은 Qwen 팀의 자체 벤치마크이고, 다른 점수는
Artificial Analysis와 Mercor에서 인용했다고 주석에 적혀 있다.
평가 조건(도구 구성, 시도 횟수, 샘플링)은 카드에 없고,
Chartography만 이미지 최소 해상도 조건을 밝힌다.
막대의 값만 있고 신뢰 구간이 없어서, 1~2점 차이를 순위로 읽기 어렵다.

### 이전 모델보다 나빠진 영역이 크다

FrontierCode-AA는 16.1 대 27.1로,
AA-Briefcase는 1486 대 1567로 Qwen3.8-Flash-Next에 뒤진다.
GPQA도 86.9 대 91.7이다.
카드는 이 차이를 설명하지 않고 개선된 영역을 앞세운다.
HN의 Izmaki는 새 모델이 이전 세대보다 낫다는 점을 왜 강조하느냐고
물었는데, 이 표는 그 말이 영역에 따라 맞지 않을 수 있음을 보여 준다.[^Izmaki]

### 로컬에서 쓸 만한지는 카드가 다루지 않는다

카드는 로컬 배포를 지원한다고 쓰지만 속도나 메모리 요구량을 적지 않는다.
HN의 brunooliv는 이 모델이 로컬 우선인데 수백 GB의 RAM이 없으면
실제로는 쓸모없고, 양자화가 품질에 영향을 주며
대여섯 번 넘게 대화하면 메모리가 터진다고 썼다.[^brunooliv]
반대로 simonw는 M5 MacBook Pro에서 Unsloth의 Q4_K_S 파일(약 36GB)로
초당 약 84토큰이 나오고 이 모델이 빠르게 느껴진다고 했다.[^simonw]
nolok은 Strix Halo에서 Q6으로 100만 토큰 컨텍스트에 초당 45토큰이 나오고
결과가 27B를 넘고 Flash-Next에 거의 닿는다고 했다.[^nolok]
badsectoracula는 RX 7900 XTX에서 llama.cpp로 초당 35토큰을 넘기지 못하는데
Qwen 3.8 27B는 초당 50~60토큰이 나온다고
해서, 같은 모델이라도 환경에 따라 결과가 갈린다.[^badsectoracula]

### 실제 사용에서는 지시 이행이 아쉽다는 보고가 있다

gmerc는 RTX 6000 96GB에서 NVFP4와 DFlash2로 네 레인과
100만 컨텍스트를 초당 438토큰으로 돌렸고 코딩은 꽤 괜찮았다고 했다.
다만 일상용인 Qwen 3.8 Flash Next에는
복잡한 작업에서의 지시 이행이 크게 못 미친다고 썼다.[^gmerc]
이는 표에서 Flash-Next가 앞선 영역과 같은 방향이다.

## 인사이트

### 소형 모델의 가치는 점수보다 어디서 도는가에 있다

같은 활성 파라미터라도 속도는 하드웨어에 따라 크게 다르다.
3princip는 R9700 두 장에서 디코드 초당 300토큰,
프리필 초당 1만 토큰 이상이 나온다고 했고,[^3princip]
simonw의 초당 84토큰, badsectoracula의 초당 35토큰과 같은 모델의 숫자다.
이 모델을 고를 때는 점수표보다 자기 장비에서의
속도와 메모리 한계를 먼저 보는 쪽이 낫다.

### 메모리에 비용을 안 쓰는 파라미터가 늘고 있다

mekpro는 200억 개의 임베딩이 VRAM을 쓰지 않으므로
받아들일 만하다고 평했다.[^mekpro]
roger_는 모델이 코딩에 쓸 만해지기까지 가장 큰 간극이
원시 능력보다 제한된 지식에 있다고 보고, 더 큰 engram과
SSD 오프로딩과 MoE의 조합이 유망하다고 썼다.[^roger_]
계산량이 아니라 저장 용량으로 지식을 늘리는
방향이라는 해석이며, 이는 글에 없는 것이다.

### 벤치마크 점수의 의미는 지수 하나로도 갈린다

vopi는 Artificial Analysis의 Intelligence Index v5.0.2에서 이 모델이 25점이고,
비교로 Mistral Large 4가 26점, Qwen3.8-Flash-Next가 28점이라고 소개했다.[^vopi]
카드의 그림에서 Flash-Next가 앞서는 영역이 많은 것과 같은 결과다.
그럼에도 활성 파라미터가 3B인 모델이 그 값에
닿는다는 점이 이 모델의 요점이며, 이 해석은 글에 없는 것이다.

---

[max]: qwen4-max.md

[^Izmaki]: <https://news.ycombinator.com/item?id=50758072>

[^brunooliv]: <https://news.ycombinator.com/item?id=50757497>

[^simonw]: <https://news.ycombinator.com/item?id=50756539>

[^nolok]: <https://news.ycombinator.com/item?id=50760589>

[^badsectoracula]: <https://news.ycombinator.com/item?id=50759572>

[^gmerc]: <https://news.ycombinator.com/item?id=50757580>

[^3princip]: <https://news.ycombinator.com/item?id=50763662>

[^mekpro]: <https://news.ycombinator.com/item?id=50755672>

[^roger_]: <https://news.ycombinator.com/item?id=50756252>

[^vopi]: <https://news.ycombinator.com/item?id=50755735>
