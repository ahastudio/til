# AI 시대의 라이선스

Ask HN: [What is the point of LICENCE in the AI age?](https://news.ycombinator.com/item?id=50954030)

GN 토론: <https://news.hada.io/topic?id=39309>

## 요약

p-o가 Hacker News에 올린 질문이다.
모든 사람이 AI를 쓰고 있고 거의 모든 연구소가 사람이 만든 지식(데이터,
예술, 코드 등)을 라이선스와 관계없이 노골적으로 수집한다고 여겨지는데,
사회와 법의 관점에서 왜 누가 라이선스를 더 지켜야 하느냐는 물음이다.

답은 크게 일곱 갈래로 나뉜다.
AI 모델이 저작물을 훔치는 압축 편법이라는 주장, 지식은 재산이 아니고
저작권은 표현만 보호한다는 반론, AI로 재구현하면 라이선스가 무력해진다는 관찰,
그래서 오픈소스를 닫는다는 개인의 선택, 법이 원래 힘 있는 쪽에 유리했다는 회의,
저작권의 목적으로 돌아가자는 제안, 그리고 라이선스는 여전히 필요하다는 방어다.

## 분석

### 지식과 표현의 구분이 논쟁의 축이다

가장 많이 답을 받은 최상위 댓글은 현재의 모든 AI 모델이
저작물을 훔치는 압축 편법이므로 상용화하는
모델을 모두 퍼블릭 도메인으로 공개하게 해야 한다고 했다.[^jacobgold]
이에 대해 가장 길게 이어진 답은 그 주장이
사실이 아니라 증명되지 않은 가정이라고 했다.
저작권은 아이디어의 표현을 보호하고 특허는 특정 발명을 보호하며
그 밑의 지식과 원리는 모두에게 열려 있다는 것이다.[^wvenable]
다른 댓글도 같은 구분을 썼다.
저작권은 지식이 아니라 소스 코드나 바이너리 같은 구체적 표현에 관한 것이고,
읽은 지식을 바탕으로 새 작품을 만드는 것은 합법이며,
라이선스는 직접 하는 수고를 덜어 주는 가치를 가진다는 설명이다.[^layer8]
한 댓글은 수집(ingest) 자체는 저작권 침해가 아니고
모델의 가중치는 텍스트가 아니며, 모델이 원문과 실질적으로
비슷한 결과를 낼 때만 침해가 된다고 했다.[^skybrian]
이 댓글에는 그러면 해리 포터 PDF를 압축해 아무도 풀지 않는
한 배포해도 합법이냐는 반문이 이어졌다.[^nurettin]

### 재구현의 비용이 사실상 사라졌다

한 사용자는 AI에게 라이선스가 금지하는 저장소의 코드를 쓰려 했더니 직접
복사하지 않고 같은 로직을 다시 구현하겠다고 답했다고 전했다.[^233mhz]
이 행동이 파생 저작물인지는 법원이 정할 문제이고, 그래서
clean-room 구현이 존재한다는 지적이 따랐다.[^sharlin]
다른 댓글은 같은 것이 둘이라는 사실이 복제를 뜻하지 않으며
행위가 같다는 이유로 소프트웨어를 보호할 수는 없었는데
이제 구현이 싸고 빨라졌다고 말했다.[^nonethewiser]
극단적인 해석으로 GPL 코드도 다른 언어로 옮겼다가 되돌리면 되고
바이너리만 배포해도 사실상 허용 라이선스가 된다는 댓글도 있었다.[^fessguid]

### 집행 가능성이 규범을 갉아먹는다

라이선스의 집행 수단은 저작권법이고 변호사와 민사 소송이다.
한 댓글은 서버 IP 로그를 가진 자기 서버에 저장소를 두어야 증거를 낼 수 있고,
AI가 생성한 코드는 저작권이 없을 수 있다는 점까지 짚었다.[^infamouscow]
이 반응에서는 라이선스를 지키는 것이 의무라기보다 소송 비용을
감당할 수 있는 쪽의 선택이라는 냉소가 드러난다.

## 비평

### 질문의 전제가 입증되지 않았다

질문은 거의 모든 연구소가 라이선스를 무시하고 수집한다는 가정에서 출발한다.
이 가정에 대한 반론이 댓글에 있었다.
한 댓글은 봇이 이제 라이선스 제한을 따르도록 프로그래밍되어 있어 Anthropic,
OpenAI, Google이 사이트의 라이선스를 존중한다고 했다.[^measurablefunc]
수집이 합법인지가 법원에서 가려지는 중이라는 점에서, 모든 연구소가
불법으로 수집한다는 전제는 논쟁의 한쪽 결론을 이미 가정하고 있다.

### 다른 사람이 어긴다는 사실이 나의 의무를 없애지 않는다

한 댓글은 다른 사람이 범죄나 소송 대상인 행위로 빠져나갔다고 해서 나도 그럴 수
있는 것은 아니고, 자물쇠는 정직한 사람만 막는다는 격언과 같다고 했다.[^iaaan]
또 다른 댓글은 훔치기 쉬워졌다고 해서 라이선스 집행을 포기해서는 안 되며,
법이 개정되기 전까지는 스스로 방어해야 한다고 했다.[^ranger_danger]
반대로 문 자물쇠와 비교해 문이 잠겼다고
존중할 이유가 없다는 식으로 질문을 되받는 댓글도 있었다.[^thesuitonym]
라이선스를 지킬 이유가 도덕이냐 억지력이냐를
구분하지 않으면 논의가 서로 어긋난다.

### 개인 사례는 규모를 알 수 없다

한 댓글은 이전의 오픈소스 프로젝트를 모두 닫았고
법이 크게 바뀌지 않는 한 새로 열 계획이 없다고 했다.[^aozame]
다른 댓글은 AI로도 몇 년이 걸린 소프트웨어를 며칠 만에 복사할 수 있어 공개하는
것이 두렵고 공개하지 못하는 쪽이 자기도 사회도 손해라고 했다.[^jsutsgsgsishvsh]
이는 의미 있는 신호지만 한 사람의 선택이고, 이 반응이
오픈소스 전체의 공개 감소로 이어지는지는 글이 보여 주지 않는다.
같은 방향의 흐름을 다룬
[오픈소스 폐쇄에 관한 문서](ai-is-destroying-open-source.md)가 있다.

## 인사이트

### 라이선스가 사라지는 것이 아니라 보호 대상이 이동한다

라이선스가 하는 일은 코드를 사용한 쪽에 조건을 거는 것이다.
한 댓글은 LICENSE 파일이 사람이 학습하는 것을 막지 않고
그 프로그램으로 할 수 있는 일을 정한다고 하면서, AI가 코드를 쓸 수는 있지만
취약점이 많으므로 좋은 프로그램에는 검토자와 유지보수자가 필요하고
그래서 라이선스가 붙은 프로그램을 여전히 원한다고 했다.[^dwheeler]
이 관점에서 라이선스가 지키는 것은 코드의 복제 불가능성보다
유지보수와 신뢰가 있는 프로젝트라는 쪽에 가깝다.

### 입법 목적으로 돌아가자는 제안

한 댓글은 저작권의 목적은 복제를 막거나 부자를 만드는 것이
아니라 새로운 것의 창작을 장려하는 것이라는 헌법 문구로 돌아가야 하며,
지금의 저자 사후 70년 독점은 길을 잃었다고 했다.[^modeless]
이에 대해 그것은 한 사람의 의견일 뿐이라는 짧은 반응이 있었다.[^mathisfun123]
작은 창작자를 무엇이 지켜 주는지에 대한 반문도 있었다.[^harimau777]
이 대립은 AI 이전부터 있었던 저작권 정당화 논쟁이
AI가 비용 구조를 바꾼 지금 다시 열린 것이다.

### 분쟁은 라이선스 문구가 아니라 파생과 학습의 경계에서 풀린다

AI 모델의 학습, 결과물의 유사성,
재구현의 clean-room 요건이라는 세 경계가 모두 법원의 판단에 맡겨져 있다.
그때까지 라이선스 문구를 더 강하게 쓰는 것으로는 이 경계를 바꿀 수 없다.
한 댓글은 NO AI TRAINING 라이선스의 코드를 가져가는 사람을 향한 분노를
표했지만, 그 행위를 막을 수 없다는 점도 인정했다.[^rootnod3]
다른 댓글은 그런 항의가 라이선스를 존중하는 회사에게만 부담을 주고
존중하지 않는 회사는 그대로라고 지적했다.[^rytill]

---

[^jacobgold]: <https://news.ycombinator.com/item?id=50954860>

[^wvenable]: <https://news.ycombinator.com/item?id=50955792>

[^layer8]: <https://news.ycombinator.com/item?id=50954493>

[^skybrian]: <https://news.ycombinator.com/item?id=50955153>

[^nurettin]: <https://news.ycombinator.com/item?id=50960863>

[^233mhz]: <https://news.ycombinator.com/item?id=50955033>

[^sharlin]: <https://news.ycombinator.com/item?id=50955135>

[^nonethewiser]: <https://news.ycombinator.com/item?id=50955663>

[^fessguid]: <https://news.ycombinator.com/item?id=50954499>

[^infamouscow]: <https://news.ycombinator.com/item?id=50954500>

[^measurablefunc]: <https://news.ycombinator.com/item?id=50955311>

[^iaaan]: <https://news.ycombinator.com/item?id=50954444>

[^ranger_danger]: <https://news.ycombinator.com/item?id=50955096>

[^thesuitonym]: <https://news.ycombinator.com/item?id=50955242>

[^aozame]: <https://news.ycombinator.com/item?id=50957762>

[^jsutsgsgsishvsh]: <https://news.ycombinator.com/item?id=50958946>

[^dwheeler]: <https://news.ycombinator.com/item?id=50960216>

[^modeless]: <https://news.ycombinator.com/item?id=50959139>

[^mathisfun123]: <https://news.ycombinator.com/item?id=50965994>

[^harimau777]: <https://news.ycombinator.com/item?id=50955834>

[^rootnod3]: <https://news.ycombinator.com/item?id=50955561>

[^rytill]: <https://news.ycombinator.com/item?id=50955879>
