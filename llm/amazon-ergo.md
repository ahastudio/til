# Amazon Ergo 출시

원문: [Introducing Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo)

HN 토론: <https://news.ycombinator.com/item?id=50718402> (958점, 402개 댓글)

GN 토론: <https://news.hada.io/topic?id=38205>

## 요약

Amazon이 AWS re:Invent 2026 기간에 공개한 에이전트 추론 모델 Ergo의 소개 글이다.
Amazon은 Ergo를 실제 업무용 에이전트 추론 모델이라고 부르며, 기업의 에이전트와 소프트웨어
개발 작업에 강하면서 가장 빠르고 값싼 모델 가운데 하나로 설계했다고 한다.
가중치를 전부 공개(open-weights)하며, 고객이 자기 하드웨어에서 돌리거나 자기 데이터로
맞춤화할 통제권을 주려는 것이라고 설명한다.

### 성능에 대한 주장

일반 에이전트 벤치마크 세 개에서의 순위는 아래와 같다.

| 벤치마크                   | Ergo | 순위 | 비교 대상의 점수                                    |
| -------------------------- | ---- | ---- | --------------------------------------------------- |
| DeepSWE (pass@1)           | 74.2 | 2위  | Kimi K3.1 Pro 77.9, Opus 5.5 71.3, GPT-6 Astra 71.2 |
| AutomationBench-AA         | 70.0 | 2위  | Kimi K3.1 Pro 73.3, Opus 5.5 69.5, GPT-6 Astra 68.5 |
| Terminal-Bench Science 0.1 | 21.3 | 4위  | GPT-6 Astra 67.9, Opus 5.5 61.2, Kimi K3.1 Pro 35.7 |

글은 보고하는 코딩 벤치마크 일곱 개 모두에서 미국 오픈 가중치 모델 가운데 1위이고,
비교한 오픈 가중치 모델 전체에서는 1위 또는 2위라고 한다.
그 밖에 DeepSWE 74.2%(미국 오픈 가중치 1위), FrontierSWE v2 31.5%(오픈 가중치 1위),
Terminal-Bench 4.0 46.2%(미국 오픈 가중치 1위)를 든다.
AutomationBench-AA와 일부 점수는 독립적으로 운영되는 공개 리더보드의 결과이고, 표시가
없는 것은 Amazon이 직접 돌린 결과다.

Amazon 사업 전반(소매부터 칩 설계까지)에서 뽑은 보류(held-out) 과제, 곧 학습 데이터에서
빼 둔 과제도 쓴다.
Amazon이 가장 객관적인 척도라고 믿는다는 이 세트(FMR-Bench, AI SWE)에서 Ergo는 65.4점으로,
비교한 오픈 가중치 모델 가운데 가장 높고(Kimi K3.1 Pro 58.6) 이전 세대 폐쇄 모델인
GPT-5.5(55.3)와 Opus 4.8(40.8)보다 높다.
현재 세대 폐쇄 모델인 Opus 5.5(85.3)와 GPT-6 Astra(80.8)에는 못 미친다.

속도와 비용은 AI SWE에서 과제당 평균 14.3분과 1.41달러로, Kimi K3.1 Pro(21.7분,
1.58달러)보다 약 50% 빠르고 비용이 약 10% 낮다고 한다.
Amazon Bedrock에서는 Trainium3 위에서 초당 400토큰이 넘게 출력하며 비교 가능한 모델의
두 배가 넘는다고 한다.
가격은 입력 100만 토큰당 1달러, 캐시 입력 0.03달러, 출력 100만 토큰당 3달러다.
제한 미리 보기인 터보 모드는 Trainium3SR(Trainium3와 SRAM 기반 특수 칩을 짝지은
구성)에서 초당 2,200토큰으로, 기본 속도의 거의 5배이고 가격은 나중에 발표한다.

### 구조와 학습

Ergo는 mixture-of-experts 트랜스포머로, 총 파라미터가 1.1조이고 토큰마다
550억을 쓴다.
컨텍스트 창은 100만 토큰이고 최대 출력은 12만 8천 토큰이다.
학습용 인프라를 11개월 만에 처음부터 만들었고, 사전 학습은 AWS의 대형 GPU 클러스터에서,
사후 학습은 Trainium을 포함한 여러 가속기에서 했다고 한다.
사전 학습 인프라는 내결함성이 있고 비트 단위로 결정적이며 96%의 goodput을
달성했다고 한다.

컴퓨트 효율은 고정 손실(바이트당 nats)에 이르는 데 필요한 연산량의 비율로 정의한다.
Amazon의 추정으로 Ergo 기본 모델은 Kimi K2 Base보다 코드에서 19.6배, 문서에서 5.9배
효율적이다.
손실은 AI 코딩 에이전트가 널리 쓰이기 전 시점의 코드 스냅샷과 문서의 두 보류 데이터셋에서
쟀고, 둘 다 비공개이며 학습 데이터와 중복을 제거했다고 한다.
코드에서 Ergo 기본 모델의 손실은 0.1559로 후학습된 Kimi K3.1 Pro와 Kimi K3(0.1564)보다
낮고, 문서에서는 Kimi K3보다 0.0002 뒤진다.
작은 모델들로 맞춘 스케일링 법칙은 가장 큰 모델의 손실을 코드에서 0.1562, 문서에서
0.4311로 예측했고 실제 값은 0.1559와 0.4301이었다고 한다.
사전 학습은 손실 급등 없이 끝났다고 한다.

### 사용 방법과 안전

가중치는 Hugging Face에서 내려받아 SGLang이나 vLLM으로 돌리며 첫날부터 지원한다.
Claude Code, Codex, OpenCode, Kiro 같은 코딩 도구와 함께 쓸 수 있고, Amazon SageMaker
AI에서 미세 조정과 호스팅이 되며, Kiro에서는 오늘 쓸 수 있다.
Bedrock에서는 무보관(zero data retention)이고 프롬프트와 출력을 저장하거나 학습에 쓰지
않으며, 운영자 접근이 없는 AWS Nitro System 위에서 돈다고 한다.

안전은 유해 콘텐츠, 에이전트 행동, 프라이버시 세 영역에서 출시 전에 평가했다고 한다.
역할극이나 허구, 권위 주장으로 위장한 요청에도 거절하고, 위험한 행동 전에는 멈춰서
묻고, 읽는 내용에 심은 악의적 지시에 저항하도록 학습했다고 한다.
특화 업체와 함께 Amazon의 Frontier Model Safety Framework에 따라 공격적 사이버 작전,
CBRN, 통제 상실, 유해한 조작을 평가했고 AI Service Card와 곧 나올 Frontier Model
Safety Report에서 자세히 읽을 수 있다고 한다.
자체 호스팅하는 고객은 자기 배포의 평가와 보호를 스스로 책임진다고 적는다.
라이선스는 Amazon Ergo Open-Weights License이고, 무료이며 실행, 미세 조정, 수정,
재배포와 상용 제품에의 포함을 허용하되 허용 가능 사용 정책을 따라야 한다.

## 분석

### 주장의 구조는 순위와 효율의 두 축이다

글이 세우는 이야기는 두 갈래다.
하나는 오픈 가중치 중 최고(미국 오픈 가중치 1위)라는 순위이고, 다른 하나는 같은 성능대에
견준 속도와 비용의 우위다.
두 갈래를 잇는 설명은 모델과 하드웨어와 소프트웨어를 함께 설계했다는 것으로, 이는
Trainium3와 Bedrock이라는 Amazon 자체 스택에 모델을 맞췄다는 서술이다.

### 순위 표시가 구성에 따라 달라진다

같은 모델이 DeepSWE에서 2위, Terminal-Bench Science 0.1에서 4위이면서 미국 오픈
가중치 안에서는 1위로 표시된다.
비교군을 어디서 자르느냐(오픈 가중치 전체, 미국 오픈 가중치, 현재 세대 폐쇄 모델 포함)에
따라 순위의 의미가 달라지고, 글은 현재 세대 폐쇄 모델과의 격차를 그래프에 그대로
보인다.

### 효율 주장은 직접 잰 값과 자체 보고 값을 나눠 표시한다

컴퓨트 효율 그림은 Amazon이 직접 잰 값과 각 연구소가 자기 데이터에서 자체 보고한 값을
구분한다.
Muse Spark(3.3배)와 Kimi K3(2.5배)는 자체 보고로 표시되고, 각주로 출처(Meta AI 블로그,
arXiv 2607.24653)를 단다.
측정 방식이 다르면 비교선이 달라진다는 점을 글이 스스로 표시한 것이다.

### Amazon이 오픈 가중치로 가는 이유를 두고 상품화 논리가 나온다

HN에서 Havoc이 Amazon의 갑작스러운 오픈 모델 전환의 전략적 이유를 묻자, dgemm은
모델이 상품이 되는 세계에서 하이퍼스케일러가 큰 승자라고 답했고[^dgemm]
bryanlarsen은 보완재의 가격을 낮춰 주력 상품의 가치를 높이는 전략이라고
설명했다.[^bryanlarsen]

hodder는 오픈 가중치 모델이 Bedrock의 마진을 높이며, 소수 연구소의 과점이 덜한
생태계에서 연구소 지출이 줄면 Bedrock 지출이 늘어난다고 보았다.[^hodder]

charm137은 허깅페이스의 구조를 보면 은닉 차원 8192, 어휘 262k의 표준 MoE와
평범한 어텐션이라 토요타 코롤라 같은 모델이라고 평했다.[^charm137]

cefboud는 단순한 구조가 새 칩에서 지원하기 쉽고 커널이 적어 자체 칩의 경쟁력을
증명하려는 목표에 맞는다고 해석했다.[^cefboud]

## 비평

### 핵심 평가가 Amazon의 비공개 과제 모음에 있다

Ergo가 가장 높은 점수를 얻는 FMR-Bench와 보류 과제는 Amazon 내부 과제이며 데이터를 공개하지
않는다.
글은 이를 가장 객관적인 척도라고 믿는다고 쓰지만, 외부에서 재현하거나 확인할 수 없는
평가가 순위 주장의 중심이다.
공개 벤치마크에서는 1위가 아니거나 4위여서 보류 세트의 우위와 공개 벤치마크의 위치가
다르게 읽힌다.

### 속도와 비용의 비교가 한 모델과 한 과제 모음에 한정된다

50% 빠르고 10% 싸다는 수치는 Kimi K3.1 Pro 하나와 AI SWE 하나에서 나온다.
속도도 Amazon의 칩에서 Amazon의 서비스로 잰 것이고, 다른 공급자의 같은 모델 서비스와의
비교는 없다.
과제당 비용 차이(1.41달러 대 1.58달러)는 작고, 가격 경쟁력을 말하려면 토큰 단가와
품질당 비용이 더 필요하다.

### 안전 서술이 검증 방법을 싣지 않는다

거절 능력, 위험 행동 전 확인, 악의적 지시 저항을 시험했다고 하지만 지표와 수치는 글에
없고 AI Service Card와 아직 안 나온 보고서로 미룬다.
외부 검토 업체의 이름과 결과도 쓰이지 않았다.

### 라이선스의 범위가 한 줄이다

가중치를 자유롭게 쓸 수 있다고 하지만, 허용 가능 사용 정책의 내용과 한계가 이 글에는
없다.
오픈 가중치라는 표현이 어디까지 열려 있는지는 라이선스 본문을 봐야 정해진다.

### 성능과 라이선스와 데이터 주장에 반론이 나온다

A_D_E_P_T는 벤치마크와 가격이 인상적이라고 했는데, seizethecheese는
OpenRouter에서 지금 초당 258토큰이 나오며 출시 뒤 속도가 떨어지는 경우가 많아
400토큰보다 이 값이 현실적일 수 있다고 지적했다.[^A_D_E_P_T][^seizethecheese]

simonw는 추론 수준을 low부터 max까지 바꿔 보았지만 소요 시간과 토큰 수가 수준과
깔끔하게 대응하지 않았다고 보고했고,[^simonw] scsmithr는 모델 카드에 추론 수준이
고정이며 항상 추론한다고 적혀 있음을 알려 주었다.[^scsmithr]

peri-cl은 라이선스가 거절을 끄도록 가중치를 수정하는 일을 금지하므로 오픈 가중치
라이선스가 아니라고 주장했고,[^peri-cl] ipsum2는 이미 거절을 제거한 abliterated
변형이 올라왔다고 알렸다.[^ipsum2]

rpdillon은 가격과 속도를 Deepseek v4.1과 견주었고,[^rpdillon] Vax-는 DeepSWE
점수만 보면 그 모델이 77로 Ergo의 74.2와 비슷하다고 반박했다.[^Vax-]

kyledrake는 Amazon이 차단된 사이트에 AWS 인프라의 크롬 흉내 봇으로 다시 접근하는
비밀 봇으로 학습한다는 보고서를 같은 날 냈다고 주장했다.[^kyledrake]

flowerlad는 데이터 학습이 걱정되어 Bedrock에서 Claude를 써 왔는데 AWS에 자체
모델이 생겨 Bedrock 호스팅이 더는 추가 안심이 되지 않는다고 했고,[^flowerlad]
stusmall은 AWS의 평판과 컴플라이언스 가치가 어떤 데이터 더미보다 크다고
답했다.[^stusmall]

davidyhlee는 중국 오픈 모델과 겨루는 미국산 오픈 가중치 모델이라는 점이 대기업의
문화적 편향과 보안 우려에 맞는다고 보았다.[^davidyhlee]

## 인사이트

### 모델의 경쟁이 가중치에서 서비스 묶음으로 옮겨 간다

가중치를 공개하면서 Bedrock의 무보관, Trainium3 속도, 터보 모드, Kiro 통합을 함께
내놓는 구성은 모델 자체보다 모델 위의 서비스 묶음으로 차별화한다는 뜻이다.
오픈 가중치가 선택지를 넓혀도 가장 빠른 길은 Amazon의 서비스로 이어진다.
이는 글에 없는 해석이다.

### 폐쇄 모델의 이전 세대와 오픈 가중치의 현재 세대가 겹친다

글의 그래프에서 Ergo는 현재 세대 폐쇄 모델에는 못 미치고 이전 세대 폐쇄 모델은 넘는다.
오픈 가중치가 폐쇄 모델의 한 세대 뒤를 따라가는 구도로, 한 세대 아래가 과제에 충분한지가
채택의 기준이 된다.
이는 글에 없는 해석이다.

### 같은 날 정지 사건이 말하는 공급자 분산의 가치

[Anthropic 모델 정지 사례 보고](../claude/anthropic-model-suspension-report.md)의 글쓴이는 다른
모델 계열로의 대체 경로가 서비스를 지켰다고 쓴다.
오픈 가중치 모델은 한 공급자의 정지와 무관한 대체 경로의 후보가 된다.
이는 글에 없는 해석이다.

---

[^dgemm]: <https://news.ycombinator.com/item?id=50721403>

[^bryanlarsen]: <https://news.ycombinator.com/item?id=50719838>

[^hodder]: <https://news.ycombinator.com/item?id=50718906>

[^charm137]: <https://news.ycombinator.com/item?id=50720522>

[^cefboud]: <https://news.ycombinator.com/item?id=50721278>

[^A_D_E_P_T]: <https://news.ycombinator.com/item?id=50718916>

[^seizethecheese]: <https://news.ycombinator.com/item?id=50719825>

[^simonw]: <https://news.ycombinator.com/item?id=50721512>

[^scsmithr]: <https://news.ycombinator.com/item?id=50721659>

[^peri-cl]: <https://news.ycombinator.com/item?id=50722288>

[^ipsum2]: <https://news.ycombinator.com/item?id=50722878>

[^rpdillon]: <https://news.ycombinator.com/item?id=50719055>

[^Vax-]: <https://news.ycombinator.com/item?id=50720758>

[^kyledrake]: <https://news.ycombinator.com/item?id=50721115>

[^flowerlad]: <https://news.ycombinator.com/item?id=50719772>

[^stusmall]: <https://news.ycombinator.com/item?id=50721420>

[^davidyhlee]: <https://news.ycombinator.com/item?id=50721190>
