# Mistral 5 Nano와 Flash

원문: [Mistral 5. Nano and Flash](https://mistral.ai/news/mistral-5/)

HN 토론: <https://news.ycombinator.com/item?id=50940325> (1649점, 391개 댓글)

GN 토론: <https://news.hada.io/topic?id=39191>

## 요약

Mistral AI가 2026년 12월 17일에 낸 발표 글이다.
NVIDIA 및 Nemotron Coalition과 함께 만든 Mistral 5 계열의
미리보기 두 모델을 공개하며, 이 계열을 “NemoChonk”이라 부른다.
두 모델 모두 사전 학습은 Mistral과 Nemotron 팀이 함께 했고,
사후 학습은 Mistral이 했다고 한다.

### 두 모델

Nano는 전체 950억, 활성 70억 파라미터이고
Hopper GPU 한 장에서 돌릴 수 있다고 한다.
평균적인 최전선 모델의 약 10분의 1 크기에서
최전선급 지능을 낸다는 것이 회사의 주장이다.
Flash는 전체 4,220억, 활성 240억 파라미터이고
Artificial Analysis 지능 지수 40.4를 받았다고 한다.
DeepSeek, GLM, Qwen의 최신 모델에 맞먹으면서 더 작고,
미국에서 만든 어떤 오픈 웨이트 모델보다 낫다고 주장한다.

가격은 100만 토큰당 Flash가 입력 0.21달러, 캐시된 입력 0.025달러, 출력
0.60달러이고, Nano는 입력 0.105달러, 캐시된 입력 0.0125달러, 출력 0.30달러다.
가중치는 Hugging Face에서 받고,
OpenRouter와 Mistral 플랫폼, 유료 사용자의 Mistral Vibe에서 쓴다.
라이선스는 Mistral Ecosystem Open-Weight 5(수정된 MIT)이며,
모델을 호스팅하는 업체나 큰 돈을 버는 큰 회사가 아니면 자유롭게 쓴다고 설명한다.

### 자체 시험

회사는 모노레포의 병합된 pull request 200개를 학습에서 빼고
검증 가능한 코딩 과제로 바꾸어 시험했다.
지난 12개월 동안 해결률이 6%(Devstral 2)에서 60%(Mistral Large 4)를
거쳐 77%(Mistral 5 Flash)로 올랐고, Nano는 Large 4보다 15배 넘게 빠르다고 한다.
다회전 에이전트 과제 301개의 내부 벤치마크에서는
Flash가 Large 4보다 45퍼센트포인트 높다고 한다.
Surge AI의 제3자 평가에서 Flash는 Kimi K3.1에 68%,
DeepSeek 계열에 64%의 승률이라고 한다.

프런트엔드 디자인, 지식 노동(AA-Briefcase, GDP.pdf,
스프레드시트), 물리 시험 CritPt, NVIDIA의 칩 설계 시험 CVDP,
내부 CAD 시험에서 오픈 웨이트 모델 중 최상위권이라고 한다.
Flash는 CritPt에서 최고의 오픈 모델이고 Claude Fable 5.1보다도 높다고 한다.

### 사이버 방어

Artificial Analysis Cyber Index에서 Flash가 오픈 모델 중 가장 높고,
Nano는 28배 큰 Kimi K3.1과 같다고 한다.
CyberSecEval 4, StrongREJECT, JailbreakBench에서
악의적 요청 거부율이 오픈 웨이트 모델 중 가장 높다고 한다.
정당한 공격 보안 작업(레드팀, 침투 테스트)은 신원 확인(KYC)을
거친 파트너에게 Cyber Program으로 접근을 연다.

## 분석

### 크기 대비 성능을 내세운 발표

글의 중심은 성능의 절대 순위가 아니라 파라미터와 비용 대비 성능이다.
자체 모노레포 과제, 지능 지수, 사이버 지수, 가격표가 모두 같은 주장을 받친다.
stared는 Nano와 Flash를 DeepSeek 1214와 표로 나란히 놓았다.
전체 파라미터는 95.2B, 422.1B,
552B이고 지능 지수는 35.7, 40.4, 40.6이었다.[^stared]
Flash는 크기가 작은 대신 지능 지수가 거의 같다.

### 실제 작업에서의 인상

barrell은 언어 학습 앱의 RFC에서 논리의 빈틈을 찾게 했는데,
Flash가 거의 즉시 실제 빈틈 10개를 짚었고 몇 시간 쓴 뒤 Large 4나 GPT,
DeepSeek보다 낫다고 느꼈다고 했다.[^barrell]
chriddyp는 데이터 분석 시험 43문제에서 Flash가
41문제를 맞아 DeepSeek V4.1 Flash(A-), Muse Ember 1.1(B+),
Haiku 5.5(B)보다 낫고 시험 비용이 0.40달러였다고 한다.[^chriddyp]
Large 4가 두 달 전 “C” 학생이었다는 점이 개선 폭의 증거로 제시됐다.

### 상시 보안 검사

SwellJoe는 Nano가 AA 사이버 지수에서 Kimi K3.1과 같은 64점이라,
커밋마다 돌려도 될 만큼 싸고 빠르면서 공격자들이 쓰는
도구가 찾는 취약점을 잡을 만큼 똑똑하다고 보았다.[^swelljoe]
이 글의 방어 중심 서사와 이어지는 활용이다.

## 비평

### 자체 보고 수치

벤치마크의 많은 부분이 Mistral의 내부 시험이고,
그 구성은 글에 자세히 나오지 않는다.
segmondy는 최근 내려받은 Mistral 모델 4개가 벤치마크만큼 쓸 만하지 않았고,
지금도 Flash는 더 크면서 최신 DeepSeek보다 느리고
비싸고 덜 똑똑하다고 했다.[^segmondy]
그는 Nano가 같은 급의 Qwen보다 낫다는 점은 반갑다고 했다.

### 비용 비교의 범위

ttul은 Mistral이 파라미터 효율에서 큰 진전을 이뤘지만 Pareto frontier와는
여전히 멀고, GPT-6.2 Sol이 출력 토큰을 약 65% 덜 써서 토큰 단가가 16.7배인데도
과제당 비용은 22% 더 들 뿐이라고 했다.[^ttul]
cubefox는 이 계산이 맞지 않는다고 반박했다.
layoric은 캐시된 입력 가격이 DeepSeek 비피크의 약 4배이고
코딩에서는 캐시 비용이 지배적이라, 실제 코딩에서는
DeepSeek V4.1 Flash가 아직 더 싸다고 했다.[^layoric]

### 라이선스와 학습 주체

crimsoneer는 라이선스가 번거롭다고 했고,
pheggs는 SSPL 비슷한 변형이라고 평했다.[^crim][^pheggs]
throwa356262는 중국 연구소와 달리 Mistral에게는
모델 호스팅 외에도 기업 대상 수익 사업이 있다고 설명했다.
vineyardmike는 사전 학습을 NVIDIA와 함께 한다는 것이 Mistral이 사후 학습에
집중한다는 뜻 같아 아쉽고 유럽에는 처음부터 끝까지 학습하는 연구소가 줄었다고
했고, kergonath는 이 모델들에 한정된 이야기이고
작은 모델과 큰 모델은 여전히 독자적으로 개발한다고 답했다.[^vine]

### 거부율 홍보의 효과

scuppernong는 오픈 웨이트 모델이 거부율을 자랑해도 곧 거부 없는
변형이 Hugging Face에 올라올 것이라고 물었다.[^scupper]
가중치를 공개하는 이상 거부 훈련은 내려받는 사람이 되돌릴 수 있다.

## 인사이트

### 오픈 모델은 단가가 아니라 과제당 비용으로 본다

토큰당 가격이 싸도 많은 출력을 쓰면 과제당 비용이 달라진다.
같은 과제 몇십 건을 돌려 토큰 수와 캐시 적중률까지 포함한 비용을 재야 한다.

### 시험은 자기 작업으로 한다

Mistral 자체 시험, 제3자 평가, 사용자 경험이 서로 다르게 나온다.
바꾸려는 작업을 대표하는 문항으로 작은 시험을 먼저 만든다.

### 상시 보안 검사를 시험해 볼 만하다

Nano가 단일 GPU에서 돌고 사이버 지수가 높다는
조건은 커밋마다 도는 보안 검사에 맞는다.
다만 거부 훈련은 가중치를 공개하면
지켜지지 않을 수 있으므로 사내에서만 쓰는 구성으로 둔다.

---

[^stared]: <https://news.ycombinator.com/item?id=50938826>

[^barrell]: <https://news.ycombinator.com/item?id=50942137>

[^chriddyp]: <https://news.ycombinator.com/item?id=50942112>

[^swelljoe]: <https://news.ycombinator.com/item?id=50940616>

[^segmondy]: <https://news.ycombinator.com/item?id=50939587>

[^ttul]: <https://news.ycombinator.com/item?id=50943839>

[^layoric]: <https://news.ycombinator.com/item?id=50942983>

[^crim]: <https://news.ycombinator.com/item?id=50939440>

[^vine]: <https://news.ycombinator.com/item?id=50940288>

[^scupper]: <https://news.ycombinator.com/item?id=50942069>

[^pheggs]: <https://news.ycombinator.com/item?id=50942281>
