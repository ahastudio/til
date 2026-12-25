# 미국 오픈소스 AI 진영의 의회 대응 연합

원문: [Open-source AI backers are organizing for a Washington fight](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight)

HN 토론: <https://news.ycombinator.com/item?id=51027595> (1362점, 479개 댓글)

GN 토론: <https://news.hada.io/topic?id=39642>

## 요약

Semafor의 J.D. Capelouto 기자가 2026년 12월 23일에 낸 단독 보도다.
오픈소스 AI를 지지하는 연구자, 비영리 단체,
기술 기업이 워싱턴에서 한목소리를 내려고 모이고 있다는 내용이다.
이들은 새로 구성될 의회에 오픈소스 AI를 설명하고, 잘못되었다고
보는 법안에 반대하고, 자신들의 대안을 내놓는 방법을 논의해 왔다.
Anthropic과 OpenAI처럼 자금이 많은
frontier lab에 맞설 목소리를 만들려는 목적도 있다.

실무를 묶는 곳은 Finney Foundation이다.
Bitcoin Policy Institute에서 이름을 바꾼 단체로,
여러 갈래의 지지자가 모이는 Slack 채널을 열었다.
사무총장 Conner Brown은 지금이 연합을 만드는 단계라고 말했다.

| 참여자                       | 기사에 나온 역할                                           |
| ---------------------------- | ---------------------------------------------------------- |
| Finney Foundation            | Slack 채널을 열어 여러 갈래를 조직                         |
| Hugging Face                 | CEO Clément Delangue가 중심인물로 참여, 정책 담당자와 대화 |
| DeFi Education Fund          | 1월 중순 사이버 보안 행사에 의원과 보좌진을 초청           |
| Open Intelligence Foundation | 대표 Matt White가 중심인물로 참여                          |
| Mozilla                      | 중심 참여자로 거론                                         |

이들이 특히 반대하는 법안은 하원의 초당적 법안인 TRACE Act다.
중국, 이란, 북한 같은 나라의 특정 AI 모델을 올리거나 내려받는 사람의
신원을 Hugging Face와 GitHub 같은 플랫폼이 확인하게 하는 내용이다.
Semafor의 앞선 보도에 따르면 세부 규칙은 상무부가 만들고,
과태료는 플랫폼에 최대 5만 달러, 이용자에게 최대 1만 달러다.[^trace]

Hugging Face에는 다른 현안도 있다.
Nvidia는 9월에 이 회사를 130억 달러 가까운 금액에 사기로 했고,
거래는 2027년에 끝날 예정이다.[^delangue]
Elizabeth Warren 상원의원이 이 인수를 비판하자 Delangue는 규제 검토가
한 주 늘어날 때마다 오픈소스 AI가 더 어려워진다고 반박했다.

오픈소스 AI의 가장 강력한 우군이던 Nvidia와
Jensen Huang CEO는 조사와 의회의 추궁에 묶여 있다.
기사는 다른 이들이 그 빈자리에 나설 기회를 보고 있다고 전한다.
오픈소스 진영의 우군은 의회보다 백악관에 더 많아 보인다고도 적는다.
미국 인사관리처장은 오픈소스 AI를 권력 집중에
대한 자유 시장의 해독제라고 불렀다.

## 분석

### 하나의 법안이 묶은 서로 다른 이해관계

이 연합에는 암호화폐 정책 단체, 모델 플랫폼, 브라우저 재단, 연구자가 함께 있다.
이들이 원하는 AI의 모습은 같지 않다.
공통점은 신원 확인과 등록이라는 규제 방식이
자기 영역에도 들어올 수 있다는 걱정이다.
암호화폐 단체는 금융에서 같은 규제를 먼저 겪었고,
주최 측이 표현의 자유 단체까지 찾아가는 이유도 여기에 있다.

그래서 이 연합은 찬성하는 것보다 반대하는 것이 훨씬 또렷하다.
TRACE Act에 반대한다는 목표는 구체적이지만,
대신 내놓겠다는 법안의 내용은 기사에 나오지 않는다.
반대로 뭉친 연합은 빨리 만들어지는 대신,
대안을 쓰기 시작할 때 처음으로 서로의 차이를 만난다.

### Nvidia가 비운 자리

지금까지 오픈 모델의 정치적 무게는 Nvidia 한 회사에 크게 기대고 있었다.
그 회사가 수사와 청문에 묶이자 진영 전체의 발언력이 함께 약해졌다.
기사에 인용된 스타트업 쪽 로비스트가 Huang을 향한 비판이
open-weight 논의에 번져서는 안 된다고 말한 것도 같은 사정을 보여 준다.

다만 새 연합이 Nvidia에서 독립한 것도 아니다.
중심인물인 Delangue의 회사는 곧 Nvidia의 자회사가 될 예정이다.
HN에서 ajross는 frontier급 모델을 돌리려면 거대한 데이터센터가 필요하므로,
오픈소스 지지의 실제 수혜자는 그 장비를 파는 Nvidia라고 보았다.[^ajross]
quantummagic은 한 사람이 쓰는 inference라면 수만 달러 정도의
장비로 가능하다고 반박했다.[^quantummagic]

### 의회의 관심과 어긋난 시간표

기사가 함께 소개한 Semafor의 다른 보도는 민주당의 우선순위를 다룬다.
중간선거에서 이긴 하원 민주당은 모델 자체의 규제만큼 AI가
일자리와 생활비에 미치는 영향을 앞세우고 있다.[^dems]
오픈소스 진영이 준비하는 설명은 보안과 경쟁, 자유에 집중되어 있다.
새 의회가 묻는 말이 “이 모델은 안전한가”에서 “이 기술의 이익은 누가
가져가는가”로 옮겨 간다면, 준비한 답과 받는 질문이 어긋날 수 있다.

## 비평

### 열거된 이름과 확인되지 않은 규모

기사는 참여자의 이름을 알려 주지만 연합의 크기를 알려 주지는 않는다.
예산, 상근 인력, 공동 성명, 합의한 요구 사항이 모두 빠져 있다.
Hugging Face와 Mozilla가 조직으로서 어디까지 약속했는지도 분명하지 않다.
현재 단계는 Slack 채널과 행사 초청이며,
제목의 “organizing”은 그 정도의 뜻으로 읽는 편이 정확하다.

상대편의 설명도 없다.
TRACE Act를 발의한 의원들이 어떤 피해를 막으려 하는지,
frontier lab이 이 움직임을 어떻게 보는지는 기사에 나오지 않는다.
독자는 법안이 지나치다는 주장만 듣고 그 법안이 답하려는 문제는 듣지 못한다.

### 공개할수록 안전하다는 주장의 빈 곳

HN에서 가장 길게 이어진 논쟁은 공개와 안전의 관계였다.
agnosticmantis는 닫힌 모델이 방어용 질문까지 거절하는 일이 늘어,
방어하는 쪽에 남는 선택지는 오픈 모델뿐이라고 주장했다.[^agnosticmantis]
smallnamespace는 모두가 공개하면 악의적인 쪽만 그 위에 자기 작업을
더해 숨길 수 있으므로, 오히려 그쪽이 유리해진다고 답했다.[^smallnamespace]

두 주장은 서로 다른 시점을 말한다.
앞의 주장은 이미 퍼진 능력에 대응하는 일이고,
뒤의 주장은 아직 퍼지지 않은 능력을 넘겨주는 일이다.
km3r은 이 차이를 시간으로 풀었다.
공개 모델은 있어야 하지만, 여섯 달쯤 뒤처져 있는 지금의
간격이 취약점을 먼저 고칠 시간을 준다는 것이다.[^km3r]
연합이 의회를 설득하려면 “공개는 안전하다”보다 “어느 정도
간격이면 안전한가”에 답해야 한다.

### 오픈소스라는 이름

기사는 오픈소스 AI라는 말을 정의하지 않고 쓴다.
otterley는 이 말이 원래의 오픈소스와 무엇을 공유하는지 물었다.[^otterley]
pessimizer는 실제로는 open-weight를 가리키며, 진짜 오픈소스라면 학습
데이터와 처리 과정까지 나누어야 한다고 답했다.[^pessimizer]

이 구별은 법안 앞에서 실무 문제가 된다.
가중치만 공개한 모델은 누구나 고쳐 쓸 수 있지만,
무엇으로 학습했는지는 밖에서 알 수 없다.
“누구나 검증할 수 있다”는 오픈소스의 오래된 근거를 가중치 공개에
그대로 옮기면, 그 틈을 지적받을 때 방어하기 어렵다.

## 인사이트

### 금지 조항 없이 사라지는 공개 모델

공개 모델을 없애는 데 공개를 금지하는 법은 필요하지 않다.
0xbadcafebee는 개발사에 모델을 완전히 안전하게 만들 책임을 지우면,
안전장치를 떼어 내는 일을 막을 수 없는 공개 모델은
결과적으로 불법이 된다고 설명했다.[^0xbadcafebee]
회수할 수 없는 물건에 회수 의무를 붙이는 것과 같다.

그러므로 법안을 읽을 때 “open”이라는 단어를 찾는 것으로는 부족하다.
배포한 뒤에도 통제할 수 있어야 지킬 수 있는 의무가 있는지를 보아야 한다.
회수, 차단, 이용자 확인, 사후 감시 같은 의무는 서버에서
제공하는 모델에는 비용이고, 내려받는 모델에는 금지다.
같은 조항이 두 방식에 전혀 다른 무게로
떨어진다는 점이 이 진영이 가장 먼저 설명해야 할 내용이다.

### 이념보다 오래가는 구매자의 불안

positron26은 과거 오픈소스가 자리를 잡은 까닭이 자유라는 구호가 아니라, 한
공급사에 묶이기 싫은 많은 기업의 이해가 겹쳤기 때문이라고 보았다.[^positron26]
이 관찰을 지금에 옮기면 연합의 명단에서 빠진 자리가 보인다.
기사에 나오는 참여자는 대부분 모델을 만들거나 나누거나 옹호하는 쪽이고,
모델을 사서 쓰는 은행과 병원, 제조사는 없다.

의원에게는 원칙을 말하는 단체보다 지역구에서
사람을 고용하는 기업의 불편이 더 크게 들린다.
한 회사가 가격을 올리거나 기능을 막았을 때 옮겨 갈 곳이
필요하다는 말은 AI를 잘 몰라도 이해할 수 있다.
연합의 다음 회원으로 가장 값진 쪽은 또 다른 AI 단체가 아니라 평범한 구매자다.

### 만들 돈이 없는 운동의 약점

과거의 자유 소프트웨어는 법이 불리해도 계속 만들 수 있었다.
필요한 것이 주로 사람의 시간이었기 때문이다.
curiousllama는 실제 비용이 사람일 때 오픈소스가 번성하고,
비용이 물리적 장비일 때는 고전한다고 적었다.[^curiousllama]

오늘의 오픈 모델은 큰 회사가 학습 비용을 치르고
결과를 나누어 주기로 결정한 덕분에 존재한다.
그 결정은 회사 사정에 따라 언제든 바뀐다.
법안을 막아 내는 것은 모델을 나눌 자유를 지키는 일이고,
계속 나눌 모델이 나오게 하는 일은 따로 남는다.
공공 컴퓨팅이나 공동 출자처럼 학습 비용을 마련하는
제안이 함께 있어야, 지킨 자유로 할 수 있는 일이 생긴다.

### 국경에서 끝나는 법과 끝나지 않는 파일

deepsquirrelnet은 미국이 open-weight 모델에서 선두가 아니라는
사실을 규제 논의가 알고 있는지 물었다.[^deepsquirrelnet]
mlyle은 미국이 막아도 공개 모델은 계속 나오므로,
공개 모델의 피해는 그대로 남고 독점의 피해가 더해진다고 보았다.[^mlyle]

이 논리는 다른 나라의 정책에도 쓸모가 있다.
한 나라의 규제가 바꿀 수 있는 것은 모델의 존재가 아니라,
자국민이 그것을 합법적으로 쓰고 고치고 연구할 수 있는지다.
규제의 효과를 따질 때 “위험한 모델이 줄어드는가”와 “그 모델을 다룰 줄 아는
우리 쪽 사람이 줄어드는가”를 나누어 물으면, 얻는 것과 잃는 것이 따로 보인다.

---

[^trace]: Semafor, [Bipartisan duo wants to trace AI model use](https://www.semafor.com/article/12/09/2026/bipartisan-duo-wants-to-trace-ai-model-use), 2026-12-09

[^delangue]: Semafor, [Hugging Face’s CEO on Jensen Huang, China, and the future of open-source AI](https://www.semafor.com/article/12/04/2026/hugging-faces-ceo-on-jensen-huang-china-and-the-future-of-open-source-ai), 2026-12-04

[^dems]: Semafor, [Democrats face tough choices on regulating AI](https://www.semafor.com/article/12/22/2026/democrats-face-tough-choices-on-regulating-ai), 2026-12-22

[^ajross]: <https://news.ycombinator.com/item?id=51042760>

[^quantummagic]: <https://news.ycombinator.com/item?id=51043393>

[^agnosticmantis]: <https://news.ycombinator.com/item?id=51042567>

[^smallnamespace]: <https://news.ycombinator.com/item?id=51044884>

[^km3r]: <https://news.ycombinator.com/item?id=51045607>

[^otterley]: <https://news.ycombinator.com/item?id=51041574>

[^pessimizer]: <https://news.ycombinator.com/item?id=51042678>

[^0xbadcafebee]: <https://news.ycombinator.com/item?id=51043493>

[^positron26]: <https://news.ycombinator.com/item?id=51046048>

[^curiousllama]: <https://news.ycombinator.com/item?id=51041365>

[^deepsquirrelnet]: <https://news.ycombinator.com/item?id=51042171>

[^mlyle]: <https://news.ycombinator.com/item?id=51046770>
