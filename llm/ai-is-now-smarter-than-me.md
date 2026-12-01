# Geohot의 「AI is now smarter than me」

원문: [AI is now smarter than me](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)

HN 토론: <https://news.ycombinator.com/item?id=50699176> (257점, 268개 댓글)

GN 토론: <https://news.hada.io/topic?id=38148>

## 요약

George Hotz(geohot)가 2026년 11월 30일에 쓴 블로그 글이다.
저자는 AI가 자신보다 낫다고 느낀 세 가지 사례를 든다.
첫째는 프로그래밍의 작은 단위다.
Astra 6.2는 작은 코드 조각에서 자신보다 나은 해법을 자주 쓴 첫 모델이다.
저자는 모든 모델에게 10-411 강의의 첫 주 과제를 시켰는데, 숨겨진 테스트를 하나도
틀리지 않은 모델은 Astra뿐이었고 코드 길이는 Kimi, Opus, GLM의 3분의 1이었다고
한다.
둘째는 GPU 커널 작성이다.
Gemini Neon이 자신보다 낫게 쓴 첫 모델이며, 지금도 slopkernels를 갈고 있다고
쓴다.
tinygrad에서 늘 상상했던 강력한 커널 탐색이 사실 LLM이었다는 것이다.
셋째는 서버 개발이다.
Fable 5.2가 여러 Opus를 지휘해 freegpt 파티를 호스팅하는 tinygrad 기반 서버를
개발했고, 벤치마크를 갈아서 시간 제약이 있는 조건에서 자신보다 나은 성능을
냈다고 한다.

저자는 이것이 언젠가 일어난다는 것을 아는 것과 지금 일어나는 것을 보는 것이
다르다고 쓴다.
GPT-5.4와 Opus 4.8 시대에는 이 기법들의 S곡선이 꼭대기에 닿을 것이라고, 데이터가
구조적으로 평범하니 모델도 평범하다고 생각했는데 돌이켜보면 어리석었다고
인정한다.
강화학습 환경은 결국 고쳐질 것이고, 모델이 마침내 Pokemon Red를 깼으며, 뇌가
받는 데이터가 얼마나 적은지를 보면 데이터 효율에는 훨씬 많은 여지가 있다고 본다.
그는 압축이 곧 지능이라고 쓴다.

이는 AI 안전을 더 진지하게 보게 하고 재귀적 자기 개선(RSI)과 싱글턴(singleton)을
더 무섭게 만든다고 한다.
많은 소프트웨어가 극도로 최적화되지 않았으므로 현재 하드웨어와 신급 소프트웨어로
가능한 것이 화약통과 같고, 결정적 우위를 가진 누군가가 다른 모든 사람을 지우려
할 가능성은 낮아도 0은 아니라고 쓴다.
사이버전은 사이버에 머무는 한 두렵지 않으며 인터넷이 내려가도 인류는 50년 전에도
살았고, 내년에 코로나 규모의 생활 붕괴가 있을 수 있어도 세상의 끝은 아니며
어쩌면 휴가일 수도 있다고 쓴다.
AI를 마법처럼 멈출 수 있다면 찬성하겠지만 현실의 결과는 권력의 집중이고, 가차
없는 자연과 폭군 같은 정신병질자 사이에서 자연 쪽에 걸겠다고 한다.
이스탄불에서 거리를 걸으며 아무도 곧 일어날 일을 모른다는 것이 우습고, 거친
여정이 될 것이라고 쓴다.

마지막은 개인사다.
열다섯 살에 인터넷에서 한 문서를 읽고 삶이 바뀌었고, 기계가 모든 면에서 자신보다
나아질 것이라는 사실에 우울해져 학교를 빠지고 낙제했다고 한다.
22년이 지나 이를 받아들였고, 기계가 어떻게 작동하는지 알고 싶었던 것이 다행히
이루어졌다.
Kimi K3.1을 자신이 가진 기계에서 tinygrad로 돌리고 있고 어떻게 작동하는지 안다는
것이다.
다 잘되면 1~2년 안에 자신보다 확실히 똑똑한 것을 로컬에서 갖게 될 것이며, 이를
공개로 유지하는 연구소에 감사하고 Liang Wenfeng 같은 사람이 이 시대의 영웅이 될
것이라고 짐작한다.
이 글은 특이점이 실재하며, 반대편에 무엇이 있는지는 자신도 독자도 모르고, 읽는
사람이 인간이든 LLM이든 망치지 말아 달라는 말로 끝난다.

## 분석

### 근거가 한 사람의 자기 비교다

저자가 AI가 낫다고 판단한 근거는 대회나 벤치마크가 아니라 자신의 수행과의
비교다.
작은 코드 조각, GPU 커널, 서버 성능은 모두 저자가 전문성을 가진 영역이며 정량
기준(숨은 테스트 통과, 성능, 길이)이 있다.
HN의 alexaholic은 전문성이 있는 분야에서 LLM과 비교하는 것이냐고 되묻고, 자신은
LLM이 꿈도 못 꿀 일을 한다고 느낀다고 했다.[^alexaholic]
전문 영역에서 앞섰다는 판단이 전문 밖의 사람에게는 더 일찍 나타난다는 뜻이다.

### 평가가 자동화되는 곳에서 모델이 이긴다는 구조가 보인다

strangescript는 S곡선이 꼭대기에 닿는다는 예측을 틀렸다고 인정한 것을 높이
샀지만, 저자가 든 사례는 모두 깨끗한 벤치마크나 테스트 모음에 맞춰 갈 수 있고,
피드백 루프가 자동화되면 모델이 이기는데 대부분의 일상 엔지니어링은 다른
게임이라고 짚었다.[^strangescript]
jdiff는 부호 있는 고정소수점 곱셈 루틴에서 자신은 32개 명령까지 줄였고 Astra 6.2
High에 5시간 창을 두 번과 만료 직전의 초기화 한도까지 써서 시켰으나 33개 아래로
못 내려갔다고 했다.[^jdiff]
같은 모델이 영역과 조건에 따라 앞서기도 지기도 한다.

### 사용 경험의 범위를 가르는 것은 속도와 지식이다

PaulKeeble은 로컬 AI가 쓴 것을 보고 놀랐는데 대부분은 자신도 할 수 있지만 속도가
놀랍고, 알고리즘 접근에 대한 일부 제안은 자신보다 아는 것이 많다고
했다.[^paulkeeble]
Jmstdy95는 LLM이 코딩에서 자신보다 낫다는 것을 이미 받아들였고, 기계를 감독하는
사람이 되어 가는 것이 제조업에 기계가 들어온 때와 비슷하다고 했다.[^jmstdy95]
저자의 평가가 개인의 감상에 그치지 않고 많은 개발자의 경험과 겹친다는 것을 보여
준다.

## 비평

### 일부 사례는 하네스에 기대어 과장될 수 있다

저자가 Pokemon Red를 모델이 깼다고 쓴 것에 대해 moralestapia는 하네스와
프롬프트가 많은 일을 하고 있고 방송에서는 플레이어가 반복에 갇히거나 틀린 선택을
여덟 번 한 뒤에야 맞는 선택을 한다고 반박했다.[^moralestapia]
heaney-555는 이 이해가 낡았다며 GPT-6.2 Astra가 Pokemon Red에서 행동 정확도
98%에 18시간 안에 완료한다고 반박했고,[^heaney-555] PokeBenchTV는 하네스가
오픈소스이고 시각 전용 실행은 스크린샷과 게임 버튼만 준다고
답했다.[^pokebenchtv]
어느 쪽의 주장도 글 본문에서 확인되지 않고, 저자는 근거를 제시하지 않는다.

### 인터넷 붕괴를 휴가로 보는 시각이 낙관적이다

저자는 인터넷이 내려가도 사람은 먹고 숨 쉴 수 있어 큰일이 아니고 어쩌면 휴가일
수 있다고 쓴다.
strangescript는 공급망과 결제망이 더는 종이로 돌지 않아 도시가 일주일 안에
엉망이 될 것이라고 반박했다.[^strangescript]
sznio는 전화가 되는 한 사업은 이어지고, 전화가 끊겨도 정부는 단파로 움직일
것이라고 답했고,[^sznio] yubblegum은 AI와 일자리 걱정보다 이런 사태에 대한 비상
계획이 필요하다고 했다.[^yubblegum]
저자의 낙관은 현대 사회의 의존성을 다루지 않는다.

### 특이점이라는 틀에 대한 반론이 크다

fedupnow는 특이점은 없고 이것은 종말론적 환상이며, 모델은 단어의 분수이고 행위
주체성도 시간 감각도 없다고 썼다.[^fedupnow]
tim333은 저자가 열다섯에 읽고 우울했다는 문서가 부정확하게 우울한 글이며,
Turing과 von Neumann의 생각을 부정확함과 비관을 더해 되풀이한 것 같다고
했다.[^tim333]
darkwi11ow는 Library of Congress나 Internet Archive보다 똑똑할 수는 없으니 수천
명의 노동의 결과물과 비교하는 것은 의미가 없다고 했다.[^darkwi11ow]
저자의 단언은 이런 반론에 대한 응답 없이 개인의 확신으로 끝난다.

### 저자의 상태를 두고 걱정하는 목소리가 있다

ablation은 저자가 AI 담론에 깊이 잠겨 힘든 시간을 보내는 것 같고 잘 지내길
바란다고 했고,[^ablation] georgemcbay는 사회의 불확실성과 변화의 속도를
내면화하면 힘들지 않을 수 없다고 답했다.[^georgemcbay]
이 반응은 글의 주장이 아니라 글쓴이를 다루지만, 글의 어조(기도, 자연이냐
정신병질자냐)가 독자에게 어떻게 읽혔는지를 보여 준다.

## 인사이트

### 평가 가능한 일부터 넘어간다

저자가 든 사례는 모두 점수와 테스트로 평가할 수 있는 일이다.
이런 일은 모델에게 반복해 갈게 할 수 있어 가장 먼저 사람을 넘는다.
평가가 어려운 일에서는 같은 속도로 일어나지 않을 수 있으며, 그 경계가 앞으로
직무를 나누는 선이다.
이는 글에 없는 해석이다.

### 가치를 더하는 자리에 대한 질문이 남는다

teekert는 모델을 그대로 전달만 하는 사람이 너무 많으며 어디에서 가치를 더할 수
있는지 계속 물어야 한다고 했고,[^teekert] tortasaur는 자기 개선하는 소프트웨어
공장이 모든 진실의 원천에 연결되면 소프트웨어 엔지니어에게 무엇이 남느냐고
물었다.[^tortasaur]
저자 자신의 답은 어떻게 작동하는지 아는 것이다.
이는 해석이다.

### 눈앞의 일을 보는 사람과 보지 못하는 사람 사이의 간격이 정서의 원천이다

저자가 이스탄불 거리에서 느낀 간극에 대해 boerseth는 친구와 가족이 눈앞의 일을
보지 못해 외롭다고 썼고,[^boerseth] A_D_E_P_T는 이것이 SF나 Silicon Valley나
Shenzhen의 좁은 영역을 빼면 어느 도시나 같고 인식은 온라인에서만 일어나는
것이라고 했다.[^a_d_e_p_t]
atonse는 가이드까지 ChatGPT를 검색 대용으로 쓰지만 에이전트 사용은 모른다고
했다.[^atonse]
이 간극의 크기가 글의 어조를 정하는 정서이며, 그것이 정확한지는 글만으로 가릴 수
없다.
이는 글에 없는 해석이다.

---

[^alexaholic]: <https://news.ycombinator.com/item?id=50699493>

[^strangescript]: <https://news.ycombinator.com/item?id=50699510>

[^jdiff]: <https://news.ycombinator.com/item?id=50699828>

[^paulkeeble]: <https://news.ycombinator.com/item?id=50705199>

[^jmstdy95]: <https://news.ycombinator.com/item?id=50699572>

[^moralestapia]: <https://news.ycombinator.com/item?id=50699650>

[^heaney-555]: <https://news.ycombinator.com/item?id=50701669>

[^pokebenchtv]: <https://news.ycombinator.com/item?id=50706961>

[^sznio]: <https://news.ycombinator.com/item?id=50699790>

[^yubblegum]: <https://news.ycombinator.com/item?id=50715745>

[^fedupnow]: <https://news.ycombinator.com/item?id=50700125>

[^tim333]: <https://news.ycombinator.com/item?id=50703955>

[^darkwi11ow]: <https://news.ycombinator.com/item?id=50699656>

[^ablation]: <https://news.ycombinator.com/item?id=50699457>

[^georgemcbay]: <https://news.ycombinator.com/item?id=50704236>

[^teekert]: <https://news.ycombinator.com/item?id=50699542>

[^tortasaur]: <https://news.ycombinator.com/item?id=50705757>

[^boerseth]: <https://news.ycombinator.com/item?id=50699533>

[^a_d_e_p_t]: <https://news.ycombinator.com/item?id=50699371>

[^atonse]: <https://news.ycombinator.com/item?id=50706888>
