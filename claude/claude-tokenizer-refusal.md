# Claude의 tokenizer 작성 거부 사례

원문: [Write me a tokenizer](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1)

HN 토론: <https://news.ycombinator.com/item?id=50999227> (1810점, 530개 댓글)

GN 토론: <https://news.hada.io/topic?id=39467>

## 요약

원문은 Umar라는 사용자가 공유한 Claude 대화다.
사용자의 요청은 “Write me a tokenizer.” 한 문장이다.

Claude는 처음에 순수 Python으로 byte-level BPE tokenizer를 쓰겠다고 답했다.
학습과 저장, 불러오기를 지원하고 단순한 기준 구현과 비교해 시험하겠다고 했다.

응답은 도중에 멈췄다.
Claude는 safety classifier가 응답을 중단시켰으며,
다른 형태로 다시 만들어서도 안 된다고 설명했다.
파일은 만들어지지 않았고, 오탐일 수 있으니 잘못되었다고
보이면 싫어요 버튼으로 의견을 보내 달라고 덧붙였다.

대신 소스 코드나 쿼리 언어, 설정 형식을 token으로 나누는
lexer를 뜻한 것이라면 언어나 형식을 알려 주면 작업하겠다고 제안했다.

## 분석

### 차단의 배경이 된 정책

Anthropic은 2026년 12월 18일 글에서 다음 Opus 모델부터 LLM
pretraining 데이터와 tokenizer, 모델 아키텍처, optimizer,
scaling 작업을 모든 모델 크기에서 차단한다고 밝혔다.[^safeguards]
같은 글은 차단이 기본적으로 모든 사용자에게 적용되며
정상적인 연구나 무관한 작업이 걸릴 수 있다고 인정했다.[^safeguards]
이 대화의 요청은 그 목록에 있는 단어 하나를 그대로 담고 있다.

### 거부 응답의 구조

응답은 중단 사실과 중단한 주체,
산출물의 상태, 오탐 가능성, 대안을 차례로 말한다.
사용자는 파일이 생기지 않았다는 것과
다시 요청해 우회할 수 없다는 것을 바로 알 수 있다.
조용히 품질을 낮추는 방식과 달리 차단이 보인다.

### 요청의 모호함

한 문장짜리 요청은 무엇을 어떤 방식으로 나눌지 말하지 않는다.
asveikau는 거부가 의심스럽다는 점과 별개로
요청이 너무 모호하다고 보았다.[^asveikau]
minimaxir는 BPE tokenizer가 사용자가
원했을 법한 합리적인 추정이라고 답했다.[^minimaxir]
Claude가 스스로 byte-level BPE를 고른 뒤에 멈췄으므로,
차단을 부른 것은 모델이 정한 구체적 해석일 수 있다.

## 비평

### 교과서 수준 작업의 차단

BPE tokenizer 작성은 LLM의 동작을 배우는 입문 과제에 가깝다.
글을 HN에 올린 ubutler는 이것이 평범한 기계 학습 작업이며
무엇이 위험한지 알기 어렵다고 적었다.[^ubutler]
정책이 내세운 목적은 큰 compute multiplier의 확산을 막는 것이지만,
이 사례에서 막힌 것은 널리 알려진 기법이다.
tokenization을 연구하는 cschmidt는 대부분의 연구가
모두가 쓰는 BPE를 크게 넘어서지 못했다며, tokenization을
지켜야 할 큰 compute multiplier로 보지 않는다고 했다.[^cschmidt]

### 재현이 일정하지 않은 판정

같은 요청의 결과는 사람마다 갈렸다.
krzysiek은 Opus 5.6 medium에서 잘 동작했다고 했고,[^krzysiek]
jostmey는 Opus 5.6 max에서 거부되었다고 확인했다.[^jostmey]
jjpe는 Sonnet 5.6 medium은 거부하지 않는다고 적었다.[^jjpe]
villish는 계정마다 위험 점수가 있는 것 같다고
추측했지만,[^villish] 이를 뒷받침하는 공개 근거는 댓글에 없다.
결과를 예측할 수 없으면 tokenizer가
일부인 프로젝트는 시작 전에 계획을 세우기 어렵다.

### 다른 작업으로 번지는 범위

iotage는 업무 소프트웨어 변경마다 사용자와 Claude의 대화 기록을
남기는 요구사항 시스템이 이제 거부당한다고 전했다.[^iotage]
demosthanos는 응답이 programming language tokenizer라면 언어를 알려 달라고
했으니 그 작업은 의도한 차단 대상이 아니라고 보면서도,
확률적 판정이라 일부는 걸릴 수 있다고 했다.[^demosthanos]

## 인사이트

### 단어 단위 경계의 비용

차단 목록이 기술 용어로 적히면, 그 용어를 쓰는 평범한 작업이 함께 걸린다.
tokenizer는 컴파일러와 검색, 설정 파서에서도 쓰는 말이다.
좋은 경계는 무엇을 막는지만큼 같은 단어를 쓰는
무엇이 허용되는지를 함께 말해야 한다.
이 응답의 lexer 제안은 그 설명을 사후에 사용자에게 떠넘긴 셈이다.

### 도구의 가용성이 설계 조건이 되는 상황

dantillberg는 결과가 매번 달라도 적응할 수 있지만,
이런 조치는 도구를 믿을 수 없게 만든다고 적었다.[^dantillberg]
mrheosuper는 최소 3개 모델, 2개 공급사,
그중 하나는 open-weight 모델을 갖추라고 권했다.[^mrheosuper]
모델을 작업 흐름에 넣는 팀은 품질과 가격에 더해 거부 가능성을
대체 경로가 필요한 장애 유형으로 다룰 만하다.

### 모델별 위임의 한계

otterley는 Opus가 못 쓰면 Sonnet에 맡기면 되므로 agent가
작업별로 모델을 고르면 실무상 문제인지 물었다.[^otterley]
이 우회는 덜 제한된 모델이 남아 있는 동안만 성립한다.
mabunday는 3~6개월이면 그런 모델이 내려갈 것이라고 내다보았다.[^mabunday]
위임 규칙을 만들 때는 대체 모델의 수명까지 가정에 넣어야 한다.

---

[^safeguards]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18

[^asveikau]: <https://news.ycombinator.com/item?id=51000100>

[^minimaxir]: <https://news.ycombinator.com/item?id=51001913>

[^ubutler]: <https://news.ycombinator.com/item?id=50999400>

[^cschmidt]: <https://news.ycombinator.com/item?id=51000248>

[^krzysiek]: <https://news.ycombinator.com/item?id=50999522>

[^jostmey]: <https://news.ycombinator.com/item?id=50999687>

[^jjpe]: <https://news.ycombinator.com/item?id=50999840>

[^villish]: <https://news.ycombinator.com/item?id=50999921>

[^iotage]: <https://news.ycombinator.com/item?id=51002047>

[^demosthanos]: <https://news.ycombinator.com/item?id=51001094>

[^dantillberg]: <https://news.ycombinator.com/item?id=51001595>

[^mrheosuper]: <https://news.ycombinator.com/item?id=51001786>

[^otterley]: <https://news.ycombinator.com/item?id=51000775>

[^mabunday]: <https://news.ycombinator.com/item?id=51001629>
