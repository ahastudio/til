# Bob의 회사

원문: [Bob’s Company](https://lucumr.pocoo.org/2026/11/28/bob/)

HN 토론: <https://news.ycombinator.com/item?id=50712373> (371점, 208개 댓글)

GN 토론: <https://news.hada.io/topic?id=38194>

## 요약

Armin Ronacher가 2026년 11월 28일에 올린 짧은 우화 같은 글이다.
주인공 Bob은 자동차를 좋아하는 전직 소프트웨어 엔지니어다.
1999년 스물한 살에 물건을 하나 만들어 몇천 개를 팔았고, 27년 동안 자동차
애호가와 정비사를 위한 틈새 소프트웨어를 파는 작은 회사를 키워 엔지니어 16명을
두고 있다.
20년 동안 직접 코드를 짜지 않았고, 직원에게 높은 보수를 주지 않았지만 한 명도
해고하지 않아 안정된 일터였다.
Bob 개인은 소프트웨어 판매로 단순한 백만장자가 되어 포르셰를 샀고, 결혼해 아이를
두었으나 지금은 이혼을 앞두고 사업도 서서히 기울고 있다.

지난 9개월 동안 Bob은 Claude와 Codex에 빠져 곁다리로 온갖 것을 vibe coding으로
만들었다.
연말에 장부를 보다 직원 한 명당 매출이 좋지 않다는 점을 깨닫고 가장 뛰어난
엔지니어 세 명만 남기고 모두 해고했다.
남은 세 명은 하루를 Bob과 그의 AI가 보낸 PR을 검토하며 보낸다.
Bob은 주말에 에이전트에게 요청을 구술하고, 엔지니어들은 월요일에 쏟아진 결과물을
맞는다.
Bob은 2000년대 중반 이후 처음으로 다시 만드는 느낌이 들어 좋아한다.

글은 이 틈새가 붐비지 않았던 이유를 설명한다.
너무 작아서 남들이 뛰어들 이유가 없었고, 특수한 지식과 역공학(reverse
engineering)할 의욕, 맞는 자동차에 대한 접근이 필요했다.
이제 모델은 몇 년이 걸려 알아낸 것의 대부분을 이미 알고, Bob이 엔지니어를
대체한다고 믿는 같은 도구가 Bob의 사업 전체를 다른 사람이 대체하게도 만든다.
남은 세 엔지니어도 이를 알고 있어 의욕이 낮고 떠날 수 있다.
글은 Bob이 더 날씬하고 나은 회사를 얻을 수도 있고, 줄어드는 고객과 함께 혼자
남아 사업이 없어질 수도 있다고 맺는다.
이런 Bob이 얼마나 있는지는 모르지만 하나도 없다면 크게 놀랄 것이라고 덧붙인다.

## 분석

### 도구가 해자를 허무는 방향은 둘이다

글의 핵심 모순은 같은 도구가 비용도 줄이고 진입 장벽도 낮춘다는 것이다.
틈새 시장의 해자는 특수 지식과 역공학 의욕과 접근권이었는데, 모델이 지식의 많은
부분을 이미 안다.
HN의 fxtentacle은 AI 회사들이 전문 지식을 빨아들여 특화 소프트웨어 회사가 해자를
잃고, 모델이 본 것은 학습에 쓰이므로 출시 전에 비법이 물어질 수도 있다고
썼다.[^fxtentacle]
sebastiangrill은 한 회사의 인사와 근태 소프트웨어를 하루 만에 AI로 대체했다고
하며, 틈새 시장이 법과 지식의 장벽에 기대던 오래된 회사는 많이 죽을 것이라고
보았다.[^sebastiangrill]
submeta는 조카가 두 해 전 SAP 컨설턴트로서 모델이 SAP 세계를 모른다고 했는데
지금은 AI가 SAP를 잠식해 불안해한다고 전했다.[^submeta]

### 검토자의 위치가 구조적으로 불리하다

세 엔지니어는 Bob의 요청에서 나온 결과를 검토한다.
luke5441은 이 시나리오에서 엔지니어가 책임을 떠안는 장치라고 보았다.
잘못되면 검토를 제대로 하지 않은 그들의 책임이고 잘되면 Bob의 업계 지식의
성과라는 것이다.[^luke5441]
tazjin은 현실에서는 다른 에이전트가 코드를 괜찮다고 말하면 Bob이 곧바로 trunk에
올리고, 엔지니어들은 월요일 아침이 아니라 경보가 울리는 아무 때나 운영의
결과물을 해석하게 된다고 썼다.[^tazjin]
kator는 월요일에 요구 사항의 벽을 만나는 일은 오래된 이야기이지만, 예전에는
티켓을 쓰는 사람이 현실에 막혀 생각하고 비용을 치렀다는 차이가 있다고
했다.[^kator]

### 기존의 지혜가 다시 쓰인다

PaulRobinson은 Bob의 잘못이 자신이 아끼는 일을 남에게 맡긴 것이고, 제품을 만들고
싶은 사람은 제품을 직접 만지는 것을 일로 삼고 나머지는 계약하거나 채용하라고
썼다.[^paulrobinson]
alexaholic은 Bob의 미래가 엔지니어를 대체하는 것이 아니라 사업이 왜 기우는지
알아내는 데 달려 있으며, AI는 끝없는 만들 거리를 주어 더 어려운 일을 피하게
한다고 했다.[^alexaholic]
두 사람 모두 AI 도입 여부가 아니라 사업의 원인 진단과 소유한 일의 범위를 문제로
본다.

## 비평

### 사례가 인물 설정에 기대어 일반화되기 어렵다

글은 Bob의 사정, 곧 이혼과 포르셰와 소규모 틈새를 구체적으로 정해 두었고 결론은
이런 Bob이 있을 것이라는 추정에 그친다.
HN의 larodi는 코드를 직접 짜지 않은 사람이 자기 PR을 검토할 전문가를 두는 구도가
어떤 소프트웨어 회사에서도 작동하지 않는다고 했다.[^larodi]
surgical_fire는 백만장자인 Bob이 비용을 줄이거나 문을 닫고 투자하면 되므로 이
상황이 절박해 보이지 않는다고 썼고,[^surgical_fire] petercooper는 반대로 이혼
때문에 수입을 유지해야 할 수 있다고 읽었다.[^petercooper]
글이 상황 정보를 적게 준 탓에 독자는 각자 가정을 채워 서로 다른 결론에 닿는다.

### 이 글의 표현이 독자를 갈랐다

sobiolite는 이런 글이 뾰족한 머리 상사 대 엔지니어라는 Dilbert 구도를 사 오는
것이라고 지적했고,[^sobiolite] freehorse는 주인공이 비기술 경영자가 아니라 기술
창업자이며 CTO가 AI로 다시 손을 대는 일화와 비슷하다고 반박했다.[^freehorse]
klodolph는 AI가 보낸 PR을 가리키는 비하 표현의 유행이 불편하다고
했다.[^klodolph]
이 글의 설득력이 사례 자체보다 어느 쪽에 감정이 이입되는지에 좌우된다는 뜻이다.

### 반대 시나리오와의 비교가 빠졌다

HN의 cuu508은 Bob이 AI에 빠지지 않고 예전처럼 갔다면 전망이 어땠을지
물었다.[^cuu508]
글은 해고의 결과를 두 갈래로 말할 뿐 해고하지 않은 경우의 결과를 말하지 않는다.
lproven은 은퇴할 때까지 고객과 직원을 최대한 돌보고, 사업이 줄면 줄어드는 대로
두며 성장이 전부는 아니라고 답했다.[^lproven]
yuppiepuppie는 소프트웨어가 전부가 아니니 틈새에서 경쟁력을 유지하고 열심히 하면
괜찮을 것이라고 보았다.[^yuppiepuppie]

## 인사이트

### 해고의 근거인 지표가 문제의 진단을 대신한다

Bob은 직원당 매출이 낮다는 지표를 보고 직원을 줄였다.
이 지표는 분모를 줄이면 나아지지만 매출이 줄어드는 이유는 설명하지 못한다.
alexaholic이 짚은 대로 이유를 모르는 채 분모만 줄이면, 남은 사람이 짊어지는 일의
양과 위험이 커진다.
이는 글에 없는 해석이다.

### 소유권이 책임의 위치를 정한다

HN 댓글 가운데 책임을 다룬 것은
모두 누가 결과물에 이름을 거는가의 문제로 모인다.
Bob이 요청을 만들고 엔지니어가 승인하는 구조에서는 이름이 엔지니어에게만 남고,
요청의 질은 책임 밖에 놓인다.
에이전트 개발을 도입하는 조직이 검토의 병목 못지않게 검토자의 권한과 거부권을
설계해야 하는 이유다.
이는 글에 없는 해석이다.

### 우화의 마지막 문장이 질문을 독자에게 넘긴다

Ronacher는 이런 Bob이 있을 것이라고만 쓰고, 어느 선택이 맞는지는 쓰지 않는다.
HN의 almostarockstar는 현실에서는 Bob이 장난감 프로젝트가 빨리 만들어지는 것을
보고 직원을 재촉하다 사기를 꺾을 가능성이 크다고 보았다.[^almostarockstar]
그 길에서도 결과는 회사의 쇠퇴다.
따라서 이 글의 쓸모는 결론이 아니라, 자기 조직에서 같은 구도가 이미 작동하는지
점검하는 틀에 있다.
이는 해석이다.

---

[^fxtentacle]: <https://news.ycombinator.com/item?id=50712627>

[^sebastiangrill]: <https://news.ycombinator.com/item?id=50713643>

[^submeta]: <https://news.ycombinator.com/item?id=50713578>

[^luke5441]: <https://news.ycombinator.com/item?id=50713890>

[^tazjin]: <https://news.ycombinator.com/item?id=50715052>

[^kator]: <https://news.ycombinator.com/item?id=50713394>

[^paulrobinson]: <https://news.ycombinator.com/item?id=50714182>

[^alexaholic]: <https://news.ycombinator.com/item?id=50713547>

[^larodi]: <https://news.ycombinator.com/item?id=50713315>

[^surgical_fire]: <https://news.ycombinator.com/item?id=50714151>

[^petercooper]: <https://news.ycombinator.com/item?id=50713286>

[^sobiolite]: <https://news.ycombinator.com/item?id=50713651>

[^freehorse]: <https://news.ycombinator.com/item?id=50713993>

[^lproven]: <https://news.ycombinator.com/item?id=50713580>

[^yuppiepuppie]: <https://news.ycombinator.com/item?id=50712612>

[^almostarockstar]: <https://news.ycombinator.com/item?id=50713544>

[^klodolph]: <https://news.ycombinator.com/item?id=50713328>

[^cuu508]: <https://news.ycombinator.com/item?id=50713343>
