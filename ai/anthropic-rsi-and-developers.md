# Anthropic의 RSI 목표와 개발자 고객

Tell HN: [Anthropic doesn't need you forever](https://news.ycombinator.com/item?id=51025030)

GN 토론: <https://news.hada.io/topic?id=39585>

## 요약

HN 사용자 ianmatson이 올린 글이다.
2026년 12월 25일 기준 259점을 받았고 댓글은 359개다.
Anthropic이 Claude 5.6 모델에서 pretraining 연구를 제한한 뒤,
구독을 끊고 경쟁사로 옮겨 압력을 주자는 움직임이 일었다.
글은 그 압력이 생각만큼 통하지 않을 수 있다고 말한다.

논거는 회사의 최종 목표다.
개발자는 지금 고객의 큰 부분이지만 Anthropic의 종착점은 아니라는 것이다.
글은 Dwarkesh Patel의 12월 에세이를 빌려, 이런 회사를
사용자에게 서비스도 하는 RSI 회사로 보아야 한다고 설명한다.
RSI는 AI가 다음 AI를 개선하는 재귀적 자기 개선을 가리킨다.

RSI의 보상이 개발자 시장 전체보다 크다면,
평판을 잃더라도 제한을 풀 경제적 이유가 작다.
글쓴이는 회사가 그 목표에 가까워질수록 개발자를,
나중에는 일반 대중까지 덜 배려하게 될 것으로 예상한다.
결론은 Claude를 계속 쓰라는 것이 아니라,
상황이 나빠진 뒤로 미루지 말고 지금 대안을 준비하라는 것이다.

## 분석

### 고객 압력이 듣는 조건

불매가 효과를 내려면 잃는 매출이 회사가 지키려는 것보다 커야 한다.
글의 핵심은 그 비교 대상이 이번 분기의 매출이
아니라 RSI의 기대 이익일 수 있다는 지적이다.
bilater는 돈이 필요한 지금은 접근을 허용하지만,
내부 모델로 직접 제품과 발견을 만들어 수익을 낼 수 있게 되면 외부 접근을
서서히 줄일 것이라고 내다본다.[^bilater]
smartician은 의학 연구나 사이버 보안처럼 특정 능력을 따로
제한하는 변화가 이미 시작되었다고 본다.[^smartician]

### 개발자가 만든 현재의 위치

jwr은 Anthropic을 지금의 자리에 올린 것이 개발자였다고 반박한다.
Claude Code로 개발자가 몰려든 것이 기업 계약으로 이어졌다는 설명이다.[^jwr]
toddmorey는 개발자들이 도구를 쓰며 여러 분야의
업무와 문제 해결 방법까지 알려 주었다고 덧붙인다.[^toddmorey]
Rabbit504030201은 사용자의 작업 과정을 학습에 썼다는
주장에는 구체적 근거가 적다고 맞선다.[^Rabbit504030201]
두 주장을 구분하면, 매출과 확산에 대한 개발자의 기여는 분명하고
학습 데이터에 대한 기여는 추측으로 남는다.

### 토큰 판매와 직접 사업의 비교

siliconc0w는 앞선 연구소들이 토큰 경쟁보다 제품이나 분야별 모델의
독점 제공으로 옮겨 갈 것으로 예상한다.[^siliconc0w]
jmull은 법률 회사를 예로 들어, 자격과 책임, 사람 사이의 관계가 필요한 사업을
직접 하기보다 모든 회사에 토큰을 파는 편이 낫지 않으냐고 묻는다.[^jmull]
hyperpape는 최고의 모델을 내부에만 둔다면 다른 회사가 같은
기회를 갖지 못한다고 답한다.[^hyperpape]
결국 쟁점은 모델이 답을 잘하느냐보다 사업 전체를 운영할 수 있느냐로 옮겨 간다.

## 비평

### RSI라는 전제

글의 논리는 RSI가 가까이 있고 그 보상이 압도적이라는 전제에 기댄다.
layer8은 지능을 재는 좋은 척도가 없으면
AI가 스스로 무엇을 향해 개선할지 정할 수 없다고 지적한다.[^layer8]
vintermann은 새 칩을 새 칩 설계에 써 온 역사도 넓게 보면 RSI라며
정의가 흐릿하다고 말한다.[^vintermann]
transdev12는 RSI가 지수적 성장을 뜻하지는 않으며,
다음 개선이 얼마나 어려울지 아무도 모른다고 본다.[^transdev12]
반대로 astro1234는 RSI의 도래를 거의 확실하게 보고
안전을 유일한 병목으로 꼽는다.[^astro1234]
글은 이렇게 갈리는 전제를 확정된 사실처럼 놓고 회사의 행동을 예측한다.

### 경쟁자가 있는 시장

hand2note는 이 시나리오가 독점을 가정한다고 짚는다.
바로 뒤에 경쟁자가 있으면 Anthropic도 그 경쟁자의
가장 큰 고객보다 커지기 어렵다는 것이다.[^hand2note]
한 회사가 접근을 줄이면 다른 회사가 그 고객을 얻는다.
따라서 개발자가 버려질 가능성은 Anthropic의 의도뿐 아니라,
비슷한 성능의 모델을 파는 회사가 계속 있는지에도 달려 있다.

### 빠진 회사의 설명

글은 pretraining 제한의 이유를 경제적 이해로만 풀이한다.
Anthropic은 학습 효율을 높이는 방법이 한번 퍼지면 거두어들일 수 없다는
안전상의 이유를 들었고, 이 제한에 상업적 비용이 따른다고도 밝혔다.[^anthropic]
이 설명을 받아들일 의무는 없다.
다만 반박하지 않고 빼놓으면, 같은 결정을 안전 때문에
내렸을 가능성과 이익 때문에 내렸을 가능성을 독자가 견주어 볼 수 없다.

## 인사이트

### 동기를 몰라도 쓸 수 있는 신호

회사의 속마음은 바깥에서 확인할 수 없지만 행동은 볼 수 있다.
내부 모델과 공개 모델의 출시 간격이 벌어지는지, 주제별 제한이 늘어나는지,
가격이 그대로인데 할 수 있는 일이 줄어드는지를 보면 된다.
세 가지가 함께 나타나면 글의 예측에 힘이 실리고,
간격이 유지되고 제한이 풀리면 약해진다.
논쟁을 믿음의 문제에서 관찰의 문제로 바꾸는 것이 고객에게 더 쓸모 있다.

### RSI 없이도 성립하는 위험

AlanYx는 이런 결말에 RSI가 필요하지 않다고 본다.
내부 모델로 먼저 발견해 특허를 확보하고,
규제로 시장의 자리를 굳히는 것만으로 충분하다는 주장이다.[^AlanYx]
Anthropic의 의도에 관한 부분은 추측이지만,
여기서 얻을 교훈은 전제를 바꾸어도 남는다.
공급자가 고객과 같은 시장에 들어올 수 있으면,
공급자의 기술이 얼마나 발전하느냐와 별개로 고객의 처지는 약해진다.
공급 계약을 볼 때는 모델 성능보다 공급자가
내 사업을 직접 할 이유가 있는지를 먼저 물어야 한다.

### 검증하기 어려운 일의 완충

hackam은 AI의 영향이 결과를 확인하는 비용, 학습 데이터의 양,
실수를 되돌리기 쉬운 정도에 달려 있다고 정리한다.[^hackam]
이 기준을 뒤집으면 공급자가 쉽게 대신할 수 없는 일이 보인다.
현장에서 확인해야 하고, 자료가 적고, 되돌릴 수 없는 책임이 따르는 일이다.
개발자에게는 코드를 만드는 능력보다 이런 일을
맡아 끝까지 책임지는 관계가 더 오래가는 자산이다.

### 떠나는 것보다 떠날 수 있는 상태

글의 권고에서 가장 쓸 만한 부분은 전환을 미루지 말라는 말이다.
이것이 꼭 오늘 해지하라는 뜻일 필요는 없다.
평가용 과제와 프롬프트, 작업 규칙을 특정 회사의 기능에서 떼어 두고,
분기에 한 번 다른 모델로 같은 과제를 돌려 보면 전환 비용을 숫자로 알 수 있다.
언제든 옮길 수 있는 고객은 남아 있더라도 협상력을 갖고,
옮길 수 없는 고객은 불만이 커도 압력이 되지 못한다.

---

[^anthropic]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18

[^bilater]: <https://news.ycombinator.com/item?id=51027336>

[^smartician]: <https://news.ycombinator.com/item?id=51027982>

[^jwr]: <https://news.ycombinator.com/item?id=51026635>

[^toddmorey]: <https://news.ycombinator.com/item?id=51026785>

[^Rabbit504030201]: <https://news.ycombinator.com/item?id=51027451>

[^siliconc0w]: <https://news.ycombinator.com/item?id=51027538>

[^jmull]: <https://news.ycombinator.com/item?id=51027448>

[^hyperpape]: <https://news.ycombinator.com/item?id=51027502>

[^layer8]: <https://news.ycombinator.com/item?id=51027410>

[^vintermann]: <https://news.ycombinator.com/item?id=51026602>

[^transdev12]: <https://news.ycombinator.com/item?id=51026577>

[^astro1234]: <https://news.ycombinator.com/item?id=51026593>

[^hand2note]: <https://news.ycombinator.com/item?id=51028132>

[^AlanYx]: <https://news.ycombinator.com/item?id=51026699>

[^hackam]: <https://news.ycombinator.com/item?id=51027574>
