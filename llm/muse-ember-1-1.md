# Muse Ember 1.1

<https://dev.meta.ai/models/muse-ember>

HN 토론: <https://news.ycombinator.com/item?id=50925648> (227점, 91개 댓글)

GN 토론: <https://news.hada.io/topic?id=39176>

## 소개

Muse Ember 1.1은 Meta가 내놓은 가장 작고 비용 효율이 높은 멀티모달 모델이다.
개발자 페이지는 대량의 에이전트 작업, 곧 코드 수정과 도구 호출,
문서 추출을 병렬로 돌리는 용도라고 소개한다.
텍스트와 이미지, 음성, 영상을 기본으로 다룬다.
Meta AI Research는 2026년 12월 8일에 출시 글을 냈고,
지난달 나온 Muse Ember 1.0의 개선판이라고 설명한다.[^research]
1.0은 [별도 문서](muse-ember.md)에서 다룬다.

### 모델과 가격

모델 ID는 `muse-ember-1.1`이고 컨텍스트 창은 100만 토큰이다.
입력은 100만 토큰당 0.07달러, 캐시된 입력은 0.002달러, 출력은 0.35달러다.
출시 글에 따르면 신규 입력과 출력 가격은 1.0보다 30% 낮고,
캐시된 입력 읽기는 50% 낮다.[^research]
긴 프롬프트에 붙던 추가 요금도 없앴으며,
출력은 최대 51만 2천 토큰이다.[^research]
출시 후 12월 15일까지는 무료였고, 그 뒤에 이 가격을 적용한다고 한다.[^research]

### 효율 구조

출시 글은 더 효율적인 구조 덕분에 컨텍스트가 길어져도
토큰당 비용이 덜 늘어난다고 설명한다.[^research]
컨텍스트 256K에서 토큰당 비용이 1.0의 48K 수준과 비슷하다고 한다.[^research]
1.0의 32K 비용을 1로 놓았을 때 1M에서는 1.0이 약 12배에서 13배이고
1.1은 약 1.9배에서 3.5배다.[^research]
디코딩은 토큰당 최대 15ms다.[^research]

### 벤치마크

표는 Meta가 페이지에 낸 값이고, 추론 설정은 max다.
Claude Haiku 5.5는 Agent Arena Index와 Arena-3D에서만 high 설정이다.

| 분야     | 벤치마크                   | Ember 1.1 | Ember 1.0 | Haiku 5.5 | GPT-6 Luna |
| -------- | -------------------------- | --------- | --------- | --------- | ---------- |
| 에이전트 | AutomationBench-AA         | 42.2      | 37.8      | 13.9      | 20.2       |
| 에이전트 | Agents' Last Exam          | 66.4      | 61.6      | 57.0      | 57.1       |
| 에이전트 | Agent Arena Index          | 1,125     | 1,098     | 1,103     | 1,100      |
| 코딩     | Terminal-Bench 4.1-AA      | 54.0      | 41.9      | 33.3      | 12.6       |
| 코딩     | Coding Agent Index-AA      | 46        | 40        | 30        | 26         |
| 코딩     | FrontierCode 2.0.1-AA      | 29.7      | 27.0      | 34.9      | 25.2       |
| 멀티모달 | GDP.pdf-AA                 | 27.4      | 22.8      | 20.8      | 22.8       |
| 멀티모달 | PerceptionBench(도구 사용) | 84.2      | 80.6      | 78.6      | 62.8       |
| 일반     | Artificial Analysis Index  | 41        | 36        | 37        | 28         |
| 일반     | Vals Index                 | 61.7      | 58.1      | 57.0      | 50.3       |

Artificial Analysis 지능 지수 대비 과제당 비용 도표에서는
1.1(max)이 점수 40.8에 과제당 0.077달러다.[^research]
같은 도표에서 1.0은 34.2(0.116달러)에서 36.1(0.136달러),
Haiku 5.5는 24.6(0.092달러)에서 36.5(0.411달러),
Luna는 21.5(0.073달러)에서 27.9(0.152달러)다.[^research]

### 제공 경로

Muse Code와 Meta Model API에서 쓰고,
OpenAI SDK와 호환되는 클라이언트를 가리키면 된다고 안내한다.
Google Cloud, Cloudflare, Oracle, OpenCode,
OpenRouter, Vercel, Box에서도 제공한다.[^research]
Muse Code 구독은 월 5달러(Everyday), 15달러(High), 50달러(Power),
200달러(Maximum)이고 사용량이 각각 1배, 5배, 20배, 80배다.
페이지는 Box와 Cline, Oracle, Cloudflare, You.com의 후기를 싣는다.
Cloudflare는 비교 모델보다 꼬리 지연이 최대 30% 빨랐다고 하고,
You.com은 코딩 과제에서 p95 지연이 2.2초로 오픈 웨이트 모델보다 4배에서
13배 빠르고 출력 토큰이 36~48% 적었다고 한다.
출시 글은 안전 평가를 큰 모델과 같은
Meta Superintelligence Scaling Framework로 했고, 화학·생물, 사이버,
통제 상실 세 영역에서 완화 조치 후 높은 위험 기준 아래였다고 밝힌다.[^research]

## 분석

### 서브에이전트에 맞춘 포지셔닝

페이지는 큰 모델 Muse Wonder가 계획하고
Muse Ember가 물량을 처리하는 조합을 반복해서 내세운다.
가격표도 캐시된 입력이 가장 싸서,
같은 컨텍스트를 계속 읽는 반복 호출 구조에 맞춘 것이다.
mackwell은 무료 기간에 6.2-Sol이 Ember 1.1 일꾼 열두 개를 계속 돌리며
검토와 병합을 했고, 나중에는 Ember가 검토까지 맡게 해서
Sol을 상위 검토에 아꼈다고 전했다.[^mackwell]
nchmy는 일주일에 약 400억 토큰을 썼고 캐시 적중률이 99%였다고 한다.[^nchmy]

### 긴 컨텍스트 비용을 낮춘 방식

가격에서 긴 프롬프트 할증을 없앤 것은 구조 개선과 한 짝이다.
컨텍스트 길이에 따른 비용 곡선이 완만해서
에이전트가 오래 쌓는 컨텍스트를 감당할 수 있다는 논리다.

### 1.0과 달라진 점

1.0과 비교하면 가격이 내려가고 점수가 올랐다.
Terminal-Bench 4.1-AA는 41.9에서 54.0으로,
Artificial Analysis Index는 36에서 41로 올랐다.
이 개선이 같은 달 안에 이루어졌다는 점이 발표의 핵심 메시지다.

## 비평

### 벤치마크의 범위

페이지 표에서 Haiku 5.5가 앞서는 것은
FrontierCode 2.0.1-AA 하나이고 29.7 대 34.9다.
출시 글도 이 항목의 최고 결과를 Haiku로 표시한다.
Haiku의 두 항목은 max가 아닌 high 설정이어서 설정 차이가 결과에 섞인다.
대부분의 점수는 Meta 내부 평가이거나 Artificial
Analysis 수치이고, 비교 모델은 Meta가 골랐다.
Personal Superintelligence Index의 Luna 점수는
페이지에서는 37.0이고 출시 글에서는 37.8로 서로 다르다.

### 독립 시험과의 차이

jbellis는 같은 체급의 모델을 오염되지 않은 Rust 과제로 시험했는데,
1.1은 1.0의 절반 비용이지만 더 똑똑하지는 않았다고 했다.
Luna보다 싸고 낫고, Haiku high 수준인데 30배 싸지만
Haiku xhigh나 max에는 못 미친다고 한다.
또 이런 소형 모델은 추론 노력을 높이면 풀이가
나빠질 수 있다고 덧붙였다.[^jbellis]
Meta의 벤치마크가 가리키는 방향과 독립 시험이 반드시 같지는 않다.

### 첫 토큰까지의 시간

habosa는 Luna 대신 제품에 넣을 모델을 찾았는데, 더 싸고 똑똑하고
빠르지만 첫 토큰까지의 시간이 길어서 체감 속도가 느리다고 했다.[^habosa]
페이지의 “빠르다”는 설명은 처리량과 꼬리 지연 이야기이고,
대화형 제품의 첫 응답 속도와는 다른 지표다.

### 경쟁 모델과의 가격 비교

MrBuddyCasino는 1.1이 DeepSeek 1017보다 낫지만 1214보다 낫다고는 단언하기
어렵다고 하면서, 1214의 피크와 비피크, 배치 요금을 표로 나란히 놓았다.[^casino]
비용 우위의 크기는 어떤 요금제와 비교하느냐에 따라 달라진다.

### 계정과 정책 위험

thomasss는 Meta 모델로 탐지 규칙을 개선하다가 사전 안내 없이
계정이 403으로 막혔고, 지원 요청에도 답이 없었다고 썼다.[^thomass]
가격과 성능 말고도 계정 정책의 예측 가능성이 도입 판단에 들어간다.

## 인사이트

### 반복 작업에서 비용을 먼저 본다

코드 수정과 문서 추출처럼 호출이 많고
결과를 검증하는 일은 가장 똑똑한 모델이 필요하지 않다.
캐시된 입력 가격이 낮은 모델에 일꾼을 맡기고
큰 모델은 계획과 검토에 쓰는 구성을 시험해 볼 만하다.
sieve는 명세가 있으면 구현은 잘하지만 명세를 함께 다듬는 일은 더 직접
개입해야 하며, 적대적 검토를 몇 번 거치면 모순이 드러난다고 했다.[^sieve]

### 자기 작업으로 속도와 품질을 잰다

발표의 점수와 독립 시험, 체감 속도가 서로 다르게 나온다.
처리량과 첫 토큰 시간, 추론 노력별 품질을
자기 작업 몇십 건으로 재는 편이 안전하다.

### 무료 기간 이후의 가격으로 계산한다

무료 일주일이 끝난 뒤의 가격 기준으로 도입 비용을 계산해야 한다.
경쟁 모델과 비교할 때는 요금제 기준(피크, 비피크, 배치)을 같게 맞춘다.

---

[^research]: Meta AI Research, [Muse Ember 1.1: Pushing the Intelligence-Efficiency Frontier](https://research.meta.ai/blog/muse-ember-1-1), 2026-12-08

[^mackwell]: <https://news.ycombinator.com/item?id=50928633>

[^nchmy]: <https://news.ycombinator.com/item?id=50928962>

[^jbellis]: <https://news.ycombinator.com/item?id=50926577>

[^habosa]: <https://news.ycombinator.com/item?id=50930442>

[^casino]: <https://news.ycombinator.com/item?id=50928758>

[^thomass]: <https://news.ycombinator.com/item?id=50928600>

[^sieve]: <https://news.ycombinator.com/item?id=50929196>
