# DeepSeek 커널 개발자의 2026년 회고

원문: [Inside the Mind of a DeepSeek Engineer](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)

HN 토론: <https://news.ycombinator.com/item?id=51093131> (526점, 263개 댓글)

GN 토론: <https://news.hada.io/topic?id=39896>

## 요약

Fred Gao가 2026년 12월 28일에 소개하고
AI의 도움을 받아 영어로 옮긴 Liu Shengyu의 연말 회고다.
Liu는 DeepSeek의 커널 개발·최적화 연구자이며
2025년 4월에 합류해 DeepSeek V4.1의 주요 attention 커널을 맡았다.

상반기에는 NVIDIA용 Core Attention 커널을 총괄하고
Huawei용 커널에서 텐서 유닛 활용률 98% 이상을 냈다.
하반기에 AI가 주변 작업에서 시작해 커널 설계와 구현의 핵심까지 들어왔다.
그는 손으로 커널을 최적화하던 시절의 기술이 바다 밑에 잠긴 오두막처럼 묻혔다고
비유하고, 칼날은 여전히 날카로워도 이 시대에는 칼을 쓰는 사람이 없다고 쓴다.

그럼에도 모델에게 커널 작성을 가르치는 일에 매달린다.
agent trajectory를 검토하고 훈련 데이터를 만들고 skill을 다듬는다.
DeepSeek 모델이 커널 작성을 제대로 익히는 날이
자신이 묻힐 날이라는 것을 알면서도, 태평양 건너의
누군가에게 묻히는 것보다 스스로를 뒤엎는 편이 낫다고 말한다.

「잠이나 자며 더 좋은 모델을 기다리자」는 대수면론(大睡理論)도 다룬다.
지금 하는 일의 상당수가 몇 달 안에 쓸모없어진다는 점은 인정하지만,
지금 그 일을 하지 않으면 그 모델 자체가 나오지 않는다.
그래서 이 순환 때문에 자신은 깨어 있어야 한다고 적는다.

회사에 남는 이유는 모델의 발전이 평범한 사람의 삶의 질 향상으로 이어지기를
바라는데, DeepSeek의 이상이 그 소망에 가장 가깝다고 보기 때문이다.
소개글은 그가 9월에 쓴 글에서 폐쇄 모델 회사의 기술 독점을 경계하며
Anthropic을 강하게 비난했다는 점도 전한다.

## 분석

글의 긴장은 자기 일을 없애는 일에 자발적으로 참여한다는 데 있다.
그는 이 선택을 개인의 생존보다 경쟁과 가치의 언어로 설명한다.
진보는 막을 수 없으니 누가 주도하느냐가 중요하고,
공개하는 쪽이 이기는 것이 낫다는 논리다.

RSI(재귀적 자기 개선)가 사람을 고리에서 빼낼 것이며
사람이 남은 곳이 진화 속도의 병목이 된다는 전망도 담겨 있다.
그러면서도 6개월 뒤를 거의 볼 수 없고
어떤 사회 형태가 바람직한지 판단할 만큼 알지 못한다고 한다.

HN의 Xunjin은 로컬에서 도는 공개 모델이 충분히 좋아지면 거대 기업과
대형 데이터센터에 덜 기대게 될 것이라고 본다.[^Xunjin]
0c3ca83은 사람의 사고 가치 위에 세운 사회에서 사람보다 잘 생각하는
기계가 나오면 공개 모델이어도 디스토피아가 된다고 반박한다.[^0c3ca83]

## 비평

이 글은 번역본이며 원문과 뉘앙스가 다를 수 있다.
dwohnitmok는 마지막의 「황금기」 문장이 원문에서는
황금기라는 착각이라고 명시한다고 지적한다.[^dwohnitmok]
caminanteblanco는 번역에 해석이 꽤 들어갔다고 보고
더 직역에 가까운 판을 따로 만들었다.[^caminanteblanco]

공개와 폐쇄를 선악으로 가르는 구도도 따져야 한다.
fasterik는 DeepSeek 모델이 특정 역사 사건이나 정부 비판에 답하지 않는다며,
Anthropic이 나쁘다는 것이 DeepSeek이 좋다는 뜻은 아니라고 말한다.[^fasterik]
hnav는 성장 단계의 회사는 드러난 악행을 잘 하지 않는다고 덧붙인다.
[^hnav]
글쓴이는 당사자이고, 소개자도 미중 경쟁에 관한 자신의 견해를
붙였으므로 사실 보고가 아니라 한 연구자의 시각으로 읽어야 한다.

Anthropic을 향한 비난은 강한 비유를 쓰지만
이 글 안에서 근거를 따로 세우지는 않는다.
연구 제한 정책의 내용과 이유는
[별도 문서](../ai/anthropic-ai-research-safeguards.md)에 정리되어 있다.

## 인사이트

전문성이 자동화되는 국면에서 사람에게 먼저 남는
일은 그 전문성을 검수하고 가르치는 일이다.
궤적 검토, 데이터 생성, skill 정리는 모두 무엇이 좋은
결과인지 아는 사람이 해야 한다.
이 일도 영원하지 않다는 것을 알고 다음에 옮겨 갈 곳을 정해 두는 편이,
기다리며 아무것도 하지 않거나 영원할 것처럼 붙드는 것보다 낫다.

---

[^Xunjin]: <https://news.ycombinator.com/item?id=51094456>

[^0c3ca83]: <https://news.ycombinator.com/item?id=51094441>

[^dwohnitmok]: <https://news.ycombinator.com/item?id=51095520>

[^caminanteblanco]: <https://news.ycombinator.com/item?id=51096661>

[^fasterik]: <https://news.ycombinator.com/item?id=51095179>

[^hnav]: <https://news.ycombinator.com/item?id=51095325>
