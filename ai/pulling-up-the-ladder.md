# AI 연구소의 모델 사용 제한 비판

원문: [Pulling Up the Ladder, Locking Down the Future](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/)

HN 토론: <https://news.ycombinator.com/item?id=51074546> (1327점, 583개 댓글)

GN 토론: <https://news.hada.io/topic?id=39805>

## 요약

Josh Strange가 2026년 12월 27일에 쓴 글이다.
Anthropic과 OpenAI의 최근 발표가 안전을
내세워 자사 모델로 경쟁 모델을 만드는 길을 막는다고 비판한다.

기술은 큰 회사와 개인이 비슷한 재료를 쓰는 평등화 장치였는데,
몇몇 회사가 무엇이 허용되는지를 정하게 되었다고 말한다.
사이버 보안처럼 제한이 덜한 모델은 별도 프로그램의 몫이며,
개방형 가중치 모델까지 금지될 수 있다고 우려한다.

감시 카메라 Flock의 예를 들어,
법을 어길 여지가 전혀 없는 사회는 정체된다고도 주장한다.
남은 길은 개방형 모델이라고 맺는다.

### 기술과 평등에 대한 전제

글쓴이에게 기술은 늘 평등화 장치였다.
충분한 시간과 노력을 들이면 어떤 것이
어떻게 만들어졌는지 알아내어 따라 만들 수 있다고 믿었다.
고등학교 때는 원리가 궁금해 작은 Facebook 복제본을 만들었고,
어떻게 할 줄 아느냐는 친구의 물음에 「모르지만
Facebook이 하고 있으니 가능하다」고 답했다고 한다.
큰 회사가 자원이 더 많아도 CPU 자체는
크게 다르지 않았으므로 경쟁의 길이 있다고 여겼다.

LLM은 사람의 어눌한 입력을 이해하고 긴 작업을
끝내는 가장 변혁적인 기술 가운데 하나라고 평가한다.
모델이 숫자 덩어리이고 아무것도 이해하지 않는다는 말을 알지만,
에이전트가 해낸 놀라운 일과 끔찍한 일을 모두 보았다고 쓴다.

### 비판의 대상

Dario와 Sam 같은 사람들이 모델의 용도를 정하는 심판관이 되었다고 말한다.
모델이 사용자보다 회사의 이익을 따른 예로 세 가지를 든다.
설명도 인정도 없이 에이전트의 Amazon 접근을 막은 일,
LLM이나 그와 관련된 것을 만드는 데 돕지 않게 한 일,
자기 코드의 버그를 찾거나 고치는 것까지 막는 안전장치이다.

안전 논거를 통째로 무시하지는 않지만, 무엇이 허용되는지를
몇몇 민간 회사나 정부가 정하는 것은 거의 신뢰하지 않는다고 밝힌다.
오늘은 사전 학습 금지지만 내일은 어떤 에이전트 도구든 금지될 수 있다는 것이다.
칩 설계를 감지한 Intel이 CPU를 꺼 버리는 것과 같다고 비유한다.

사이버 보안을 이미 벌어진 사례로 든다.
두 회사는 일반 사용자에게 없는, 안전장치를 덜 건 모델을 특별 프로그램으로
제공하며 그것도 내부에서 쓰는 모델에는 미치지 못한다고 한다.
신뢰받는 협력사만 접근하게 해 더 비싼 요금벽 뒤에
두려는 이윤 동기도 있을 것으로 본다.

### 앞날에 대한 우려

언젠가 가격 때문에 뒤통수를 맞으리라 예상했지만
모델 학습 제한은 더 거슬린다고 쓴다.
매우 반경쟁적이며 제대로 작동하는 정부라면 막았을 텐데,
오히려 정부가 규제 포획에 동조할 것이라고 비관한다.
가진 자와 못 가진 자의 격차는 늘 있었지만
LLM은 그것을 평평하게 만드는 듯했다는 아쉬움이다.

최고의 모델이 이미 지나간 것은 아닌지, 앞으로의 모델은
역공학 능력이 훈련에서 제거되어 쓸모를 잃는 것은 아닌지 묻는다.
LLM으로 기기와 소프트웨어의 통제권을 되찾을 수 있다고
기대했지만 연구소들이 손을 내저으며 막아섰다고 표현한다.
연구소가 안전의 이름으로 이를 관철하면
개방형 가중치 모델의 금지 가능성도 크게 커진다고 본다.
소수가 통제하는 LLM은 불편한 진실을 숨기거나 비틀기 쉽고,
위험한 생각을 훈련에서 지우거나 반체제 인사를 찾기 쉬워진다.
중국 모델이 천안문을 말하지 않는다고
농담하면서 미국 연구소의 비슷한 일은 보지 않는다고 꼬집으며,
Anthropic이 자사 비판을 학습 자료에서 뺐다는 문서를 근거로 든다.

### 감시와 법

Fritz 칩은 복사할 것을, 앱 스토어는 실행할 것을 통제했고 LLM은 배우거나 만들
수 있는 것을 통제할 수 있다며, 컴퓨팅의 미래에 대한 실존적 위협이라고 말한다.

Flock은 전국의 카메라망으로, 안전을 내세우지만
스토킹을 포함해 알려진 남용만 200건이 넘는다고 한다.
단서가 없던 강력 범죄가 Flock 자료로만 풀렸다는 이야기를 믿는다고
하면서도, 사회에 해가 더 크다는 생각은 그대로이다.
사회의 적정 범죄량은 0이 아니라며 스스로를 「범죄에 무르다」고 표현한다.
강력 범죄만 겨냥할 수 없는 것은 「착한 사람만」 쓰는
백도어를 만들 수 없는 것과 같다.

노예제 폐지, 인종 분리 철폐, 여성 참정권, 선택권,
동성혼은 당시의 법을 어기지 않고 어떻게 이루었겠느냐고 묻는다.
법에 반대하는 것 자체를 불법으로 만들고, 컴퓨터가 감시해 보고하며, 기자에게
자료를 보낼 방법을 묻는 내부 고발자를 AI가 신고하는 세상을 원하느냐고 되묻는다.

개방형 모델이 유일한 길이며 그들이 그것마저 노리지만 실패하기를 바란다고 쓴다.
글은 진보가 불복종과 반란을 통해 이루어졌다는 Oscar Wilde의 말로 끝난다.
저자는 이 블로그의 모든 글을 직접 쓰며, LLM은 검토와 의견에만 쓴다고 밝힌다.

## 배경

### Terence Tao와 개방형 모델

HN의 dw_arthur는 Terence Tao가 개방형 모델에
수학을 묻는 화면을 보고 우울해졌다고 말한다.
미국 몇 회사의 맞는 부서에 고용되지 않으면 연구를 할 수 없게 될까 걱정하며,
2026년이 일반인이 쓸 수 있는 AI의 정점이 아니기를 바란다.[^dw_arthur]

Refefer는 Tao가 2025년 9월 SAIR를 공동 설립해 완전 공개 모델을
만들려 한다며, 업계의 본보기가 되기를 기대한다.
robotresearcher는 연구를 못 하게 된다는 말은 과장이며
LLM 자체가 LLM 없이 발명되었다고 반박한다.[^Refefer][^robotresearcher]

### 규제 포획과 카르텔

xyzzy123은 카르텔과 규제 포획이 「모델 고르기」 목록을
안전 승인을 받은 비슷한 모델로 제한할 것을 우려한다.
독립만으로는 부족하고 의미를 유지할 힘이 필요하다는 것이다.[^xyzzy123]
CoolestBeans는 독재 카르텔과 AI 파국의
양자택일이 연구소의 메시지 전략이라고 본다.
기술이 곧 압도적으로 강해진다는 가정과 지금 선택해야 한다는
긴박감을 심는다는 것이다.[^CoolestBeans]
prngl은 국가만이 큰 외부 효과를 가진 집중된 것을 다룰 수 있으므로 중간 길에는
국가의 역량과 정당성 회복이 필요하다고 말한다.[^prngl]
iaaan은 업계 전체의 노동자 통제를 대안으로 든다.[^iaaan]

parsimo2010은 나쁜 모델에는 더 나은 모델로 경쟁하면 되지만, 비싼 시험과 인증을
의무화하는 로비가 성공하면 경쟁사가 먼저 망할 수 있다고 지적한다.[^parsimo2010]
jstummbillig는 여러 사법 관할이 있어 개방형 모델을 한꺼번에 막을 수 없고,
비결도 갈수록 덜 비밀스러워진다며 독점 가능성을 낮게 본다.
초지능이라면 가중치 공개 여부와 관계없이
통제해야 한다고도 덧붙인다.[^jstummbillig]

### 개방형 모델의 현실

StuGoss가 분산 시스템으로 LLM을 만들 수 있느냐고 묻자,
semitones는 가능하지만 통신, 조율, 장비 차이, 고장의 손실 때문에
전용 데이터센터에 몇 자릿수 뒤처질 것이라고 답한다.[^semitones]
js8은 저작권 자료로 학습할 수 없고
배포자가 남용 책임을 질 수 있어 법적 장벽도 있다고 말한다.[^js8]

cybrexalpha는 만드는 능력과 이해를 통제할 수 없는 모델에
넘기면 아무것도 의미 있게 할 수 없게 되며, 로컬 모델도
학습에 남은 편향을 알 수 없어 해답이 아니라고 본다.[^cybrexalpha]
matheusmoreira는 손에 닿던 힘이 「우리를 위해」라는
정책과 임대료 뒤에 잠겼다고 한탄한다.[^matheusmoreira]

### 법과 불복종 논쟁

otterley는 법을 공개적으로 어기는 것이 법을 바꾸는 필수 조건은 아니며,
의원은 재선에 가장 신경 쓰므로 선거 쟁점으로 만드는 것이 효과적이라고 말한다.
jurgenburgen은 여성이 참정권을 얻으려 더 열심히 투표했어야 하느냐고
되묻고, term333은 소수자는 수가 모자라 압력을 넣기 어렵다고
한다.[^otterley][^jurgenburgen][^term333]
pmg101은 민주적 절차로 바뀐 법도 많다고 지적한다.[^pmg101]
westbywest는 형사 사법 개혁의 대부분이 범죄자에게 일어난 일에서
시작되었다며, 법 위반이 필수라는 추상적 주장에는 반대하지만
자주 불가피해진다고 본다.[^westbywest]

bluepeter는 개방형 LLM에 찬성하면서
Flock에도 찬성할 수 있다며 뒷부분이 어색하다고 말한다.
propter_hoc는 정부와 주요 계약자만 가진 강력한 모델이 전 시민을
실시간으로 보는 눈이 되는 것을 떠올리면 가진 자와 못 가진 자의
논의에서 자연스럽게 이어진다고 답한다.[^bluepeter][^propter_hoc]

## 분석

논점은 접근의 불평등과 통제의 집중 두 가지이다.
사용 약관의 제한이 규제 포획(regulatory capture)으로 이어지면,
선택이 아니라 법의 문제가 된다는 연결이다.

## 비평

어떤 요청이 왜 막혔는지의 구체적 사례는 적고, 장래에 대한 추측이 많다.
안전 논거를 무시하지 않는다고 하면서도 대안이 되는 판단 주체는 제시하지 않는다.

HN의 michaeldoron은 연구소들이 공개 연구와 코드 위에 섰으므로
사다리 치우기라기보다 준 도구를 다시 거두는 것에 가깝다고 본다.
leventhorizon은 직접 만들 수단까지 막는 것이라고
답한다.[^michaeldoron][^leventhorizon]

rayiner는 개방형 모델이 이만큼 선두에 가까운 기술은 드물다며
비관에 동의하지 않는다.[^rayiner]

글쓴이에게 azirbel은 민간 회사도 정부도
아니라면 누가 허용 범위를 정해야 하느냐고 묻는다.
빠른 도약과 정렬되지 않은 AI의 위험을 걱정하는
입장에서는 「풀어 두자」로 들린다는 것이다.[^azirbel]
dingaling911은 핵무기 제조법에 비유할 만한 안전 문제도 있다고 본다.
ipaddr는 핵무기 지식은 70년 동안 공개되어 있었고
병목은 재료라고 답한다.[^dingaling911][^ipaddr]

logicchains는 부의 집중을 탓하기 전에 보상이 없었다면 투자도
산업도 없었을 것이라고 주장한다.[^logicchains]
anon373839는 반대로 연구소가 공개 연구를 남의
돈으로 키운 뒤 독점하려 한다고 비판한다.[^anon373839]

## 인사이트

skybrian은 평등보다 의존을 줄이는 것을 목표로 삼고,
모델을 언제든 바꿀 수 있게 해 두라고 말한다.
agnosticmantis는 규제 로비를 생각하면
그것만으로는 모자란다고 지적한다.[^skybrian][^agnosticmantis]

글쓴이는 댓글에서 최전선 모델이 공공 영역에 속해야 한다는
이유는 분량 때문에 뺐다고 밝힌다.[^joshstrange]

krusher는 연구소가 가장 좋은 모델은 자신이 쓰고
사용자에게는 낮춘 판을 줄 것이라는 전망을 전한다.[^krusher]
xguru는 배우고 연구하는 일까지 AI에 맡기면 스스로 하는 힘이 약해진다며
개방형 AI를 지지할 이유로 든다.[^xguru]

black_rabbit_과 brushfoot은 법이 곧 정의는 아니라는 대목에 동의하고, sigmoid10은
진짜 성장은 권력의 꼭대기가 얼마나 바뀌는지로 재야 하며 자유 민주주의에서는
범죄 없이도 바꿀 수 있다고 반대한다.[^black_rabbit_][^brushfoot][^sigmoid10]

bloqs는 인류는 늘 적응해 왔으니 비관은 순진하다고 말한다.
saghm은 개선은 저절로 온 것이 아니라 많은 사람이 싸우고
희생해서 왔다고 답한다.[^bloqs][^saghm]
적응을 기다리기보다 모델 교체가 가능한 설계, 공개 모델을 만드는 조직,
규제 논의 참여를 함께 챙기는 것이 댓글에서 나온 실천 방향이다.

---

[^michaeldoron]: <https://news.ycombinator.com/item?id=51079195>

[^leventhorizon]: <https://news.ycombinator.com/item?id=51079264>

[^rayiner]: <https://news.ycombinator.com/item?id=51076134>

[^skybrian]: <https://news.ycombinator.com/item?id=51076027>

[^agnosticmantis]: <https://news.ycombinator.com/item?id=51076206>

[^joshstrange]: <https://news.ycombinator.com/item?id=51074660>

[^krusher]: <https://news.hada.io/topic?id=39805#cid72471>

[^xguru]: <https://news.hada.io/topic?id=39805#cid72437>

[^dw_arthur]: <https://news.ycombinator.com/item?id=51076087>

[^Refefer]: <https://news.ycombinator.com/item?id=51076756>

[^robotresearcher]: <https://news.ycombinator.com/item?id=51076565>

[^xyzzy123]: <https://news.ycombinator.com/item?id=51077053>

[^CoolestBeans]: <https://news.ycombinator.com/item?id=51076622>

[^prngl]: <https://news.ycombinator.com/item?id=51077528>

[^iaaan]: <https://news.ycombinator.com/item?id=51076944>

[^parsimo2010]: <https://news.ycombinator.com/item?id=51077314>

[^jstummbillig]: <https://news.ycombinator.com/item?id=51078602>

[^semitones]: <https://news.ycombinator.com/item?id=51077902>

[^js8]: <https://news.ycombinator.com/item?id=51079322>

[^cybrexalpha]: <https://news.ycombinator.com/item?id=51076248>

[^matheusmoreira]: <https://news.ycombinator.com/item?id=51076829>

[^otterley]: <https://news.ycombinator.com/item?id=51076072>

[^jurgenburgen]: <https://news.ycombinator.com/item?id=51076947>

[^term333]: <https://news.ycombinator.com/item?id=51076113>

[^pmg101]: <https://news.ycombinator.com/item?id=51078005>

[^westbywest]: <https://news.ycombinator.com/item?id=51076325>

[^bluepeter]: <https://news.ycombinator.com/item?id=51077216>

[^propter_hoc]: <https://news.ycombinator.com/item?id=51077674>

[^azirbel]: <https://news.ycombinator.com/item?id=51079727>

[^dingaling911]: <https://news.ycombinator.com/item?id=51075721>

[^ipaddr]: <https://news.ycombinator.com/item?id=51075828>

[^logicchains]: <https://news.ycombinator.com/item?id=51076346>

[^anon373839]: <https://news.ycombinator.com/item?id=51076398>

[^black_rabbit_]: <https://news.ycombinator.com/item?id=51078685>

[^brushfoot]: <https://news.ycombinator.com/item?id=51077183>

[^sigmoid10]: <https://news.ycombinator.com/item?id=51079030>

[^bloqs]: <https://news.ycombinator.com/item?id=51076701>

[^saghm]: <https://news.ycombinator.com/item?id=51076826>
