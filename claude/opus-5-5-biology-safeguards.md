# Opus 5.5의 생물학 안전장치 false positive

Tell HN: [Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353)

GN 토론: <https://news.hada.io/topic?id=39320>

## 요약

생의학 연구 포스트닥(f6v)이 2026년 12월 19일에 HN에 올린 사용 보고다.
연구실은 사람 혈액 세포를 컴퓨터로 분석하며
자체 데이터로 딥러닝 모델을 정기적으로 학습시킨다.
글쓴이는 OpenAI와 OpenCode로 코드를 써 왔고, 과학자 팀에게 월 100달러 프로
구독을 크게 할인해 주는 Claude for Science를 받아 두 달 동안 잘 썼다고 한다.
같은 연구소의 여러 사람이 같은 상품에 가입했다.

며칠 전부터 상황이 달라졌다.
Opus 5.5가 코드에 손도 대지 않고, “안전장치가 세션을
표시했다”는 메시지와 `Details: [bio]`만 보여 준다고 한다.
글쓴이는 건강한 기증자의 정상 상태 데이터를 분석할 뿐이라서
생물안전 관점에서 표시될 이유가 없다고 쓴다.
아주 일반적인 생물정보학 도구를 개발할 컴퓨트 자원을
신청하는 연구비 제안서 조사도 Opus 5.5가 실패했다.
Fable 5.2는 아직 같은 작업을 한다.
글쓴이는 어느 AI 공급자에게도 충성심이 없고 언제든 중단될 수 있음을 안다며
“생물학용 머신러닝 코드”를 전부 거부한다는 한 줄로 요약한다.

### 댓글이 보탠 사례

생물학과 화학 쪽 사례가 이어졌다.
암 환자의 TCR 서열을 담은 공개 데이터베이스가 있느냐고 물었을 뿐인데 “답을
마무리할 수 없어 목록을 주지 않겠다”는 답이 돌아왔다는 보고가 있다.[^epistasis]
한 연구 중심 대학(R1)에서 AI 도구를 지원하는 IT 담당자는
Fable 5 이후 생물과 화학 연구자가 Claude를 사실상 쓰지 못하고
같은 작업이 되었다 안 되었다 하는 불안정성이 가장 큰 문제라고 전한다.[^rcr-anti]
미생물학 대학원생은 한 달 사이 습식 실험과
생물정보학 질문이 점점 더 많이 튕겼지만 기준이 일관되지 않다고 쓴다.
Opus 5는 박테리오파지 유전자를 증폭하는 범용 프라이머 설계를
흔쾌히 도왔다는 것이다.[^galenptacek]

차단 메시지의 문구를 보여 준 댓글도 있다.
Opus 5.5가 더 유능하고 안전장치가 더 강해서
생물학 연구에 인접한 작업이 가끔 표시될 수 있고,
Opus 5가 대신 답하거나 Opus 5.5로 다시 시도할 수 있다는 안내다.[^kasian]

## 분석

### 연구 도구가 신뢰를 잃는 방식은 거부의 빈도가 아니라 변동이다

글쓴이는 두 달 잘 쓰다가 며칠 전부터 막혔다고 썼고, R1 대학의 IT 담당자도 같은
작업이 되다가 안 되다가 한다는 점을 가장 큰 문제로 꼽았다.[^rcr-anti]
연구에서는 항상 거부하는 도구보다 가끔 거부하는 도구가 더 쓰기 어렵다.
파이프라인에 넣어 두었다가 어느 날 멈추는 일을 피할 수 없기 때문이다.
이 점은 거부 횟수를 세는 방식의 반론으로는 답이 되지 않는다.

### 거부 기준이 대상 영역의 단어에 반응하는 것처럼 보인다

TCR 데이터베이스를 묻는 평범한 질문,[^epistasis] 개인 의료 기록 저장소에서
간에 대한 항암제 영향을 묻는 질문,[^asa123] 이력서 정리에 쓰인 세균
유전자 조작 경력[^veninvidia-bio]까지 같은 안전장치에 걸렸다는 증언이 있다.
`Details: [bio]`라는 표시는 분류가 영역 단위로 이뤄진다는 단서다.
요청의 위험이 아니라 영역의 이름이 판단 기준이라면 의도가
선하다는 설명이 결과를 바꾸지 못한다.
글쓴이도 건강한 기증자 데이터라는 맥락이 소용없었다고 쓴다.

### 같은 현상이 생물학에만 있지 않다

한 댓글은 보안 강화 작업을 요청해도 Anthropic과 OpenAI 모델이
화이트 해트 연구 프로그램에 가입하라고 한다고 전한다.[^fnordpiglet]
다른 댓글은 방어 쪽 보안 작업에 대한 이력서도 거부당하며,
깊은 위협 모델링을 요청하면 점검표 수준의 답에 그친다고 한다.[^goofy-coyote]
1980년대 게임을 역공학(reverse engineering)하던 한 사용자는
GTA-6 디컴파일이 퍼지자 새 프로젝트 작업이 막혔다고 썼다.[^zxcvbn]
영역이 바뀌어도 같은 구조가 반복되고, 이 글은 그 한 사례다.

## 비평

### 사례가 불만을 낸 쪽에 치우쳐 있다

글과 댓글은 거부당한 사람의 증언이다.
HN에는 거부가 드물다는 반대 보고도 함께 있다.
생물 관련 일을 하지만 거부는 드물고 Fable 5는 쓸 수 없었으나
5.1은 괜찮았다는 사용자,[^donsdiscount] 임상시험 데이터를 모아 메타분석을 하는데
문제가 없었다는 사용자,[^barbarian] 보안 강화에 Opus 5.5를 팀 전체가
대량으로 쓰고도 거부를 본 적이 없다는 사용자가 있다.[^semiquaver]
어느 쪽의 비율이 큰지는 이 글로 알 수 없다.
다만 false positive 비율이 낮아도 걸린 사람에게는 작업 전체가 멈추므로,
평균이 아닌 걸린 사람의 비용이 쟁점이다.

### 이유에 대한 해석은 증거 없이 갈린다

HN 댓글의 설명은 서로 부딪친다.
하나는 Anthropic이 값비싼 능력을 안전장치 뒤에 잠그고
기업 계약에서 열쇠를 팔려 한다는 가설이다.[^galenptacek]
다른 하나는 소규모 모델 학습처럼 자사 사업과
경쟁할 수 있는 개발을 막으려 한다는 해석이다.[^stymaar]
반대로 생물 무기에 대한 위기론 때문에 연구소가 홍보 효과를 위해 강하게 막는다는
설명도 있고,[^aurornis] 반독점 문제로 보는 댓글에는 안전 때문이라는
증거가 독립적으로 없고 믿음에 기대는 말이라는 반박이 달렸다.[^pishpash]
세 해석 모두 거부 로그나 정책 문서처럼 가려낼 증거를 내놓지 않았다.
따라서 이 논쟁은 해석 경쟁이고, 어느 쪽도 이 글이 입증한 내용은 아니다.

### 글쓴이가 쓴 상품이 공식 경로와 다르다

글쓴이는 할인된 과학자용 구독으로 Claude를 썼다.
한 댓글은 Anthropic이 생명과학 인증 프로그램(Life
Sciences Verification Program)을 운영하며
웹 세미나에서 심사 기간을 며칠로 줄이고 있다고 했다.[^packeted]
다른 댓글은 그 프로그램을 검토했지만
Claude Enterprise 라이선스에 비해 데이터 보관 같은 단서가 크다고 답했다.[^dekhn]
인증 제도가 보여 주기용이라 신청해도 소식이 없다는 증언도 있다.[^rcr-anti]
글쓴이의 상황은 인증 경로가 있다는 사실과 그 경로가 실제로 쓸 만하다는
사실 사이의 간극을 보여 주지만, 글은 신청해 보았는지를 말하지 않는다.

## 인사이트

### 안전장치의 비용은 사용자가 아니라 도구 선택이 치른다

글쓴이는 충성심이 없다며 이미 OpenAI를 쓰던 사람이었다.
그런 사용자에게 거부의 비용은 낮고, 다른 도구로 돌아가면 된다.
HN에는 같은 방향의 증언이 많다.
생물 쪽은 OpenAI가 대체로 잘 작동하고,[^rcr-anti] 다른 사용자는
DeepSeek 계열 모델이 값싸고 오픈 소스여서 안심된다고 했다.[^levkk]
다만 학계는 개인 GPU에 여섯 자릿수 금액을 쓸 수 없다는 현실도 있다.[^f6v-gpu]
결국 거부의 부담은 대체재를 살 수 없는 사용자에게 몰린다.

### 도구가 스스로 작동 여부를 정한다는 규범이 쟁점이다

한 댓글은 rsync, grep, ImageMagick이 파일 내용에 따라 작업을 거부한다면 아무도
받아들이지 않을 텐데 클라우드 LLM에는 왜 받아들이느냐고 물었다.[^ryandrake]
이에 도구가 아닌 서비스라는 점이 다르다는 반론이 가능하지만, 공공 자금으로 만든
대형 공개 과학 모델이 있어야 한다는 제안도 같은 문제의식에서 나왔다.[^seydor]
글쓴이의 답은 현실적이었다.
다들 알지만 연구실의 예산은 언제나 가격에서 막힌다는 것이다.[^f6v-gpu]
공공 인프라와 민간 서비스의 경계가 AI에서는 아직 정해지지 않았다.

### 해결책으로 공익 사업 규제가 나오지만 대가가 따른다

두 번째로 많은 답글을 받은 댓글은 Anthropic을
전기 같은 공익 사업으로 규제하자는 것이다.[^odyssey7]
이에 맞선 댓글은 사실상 국유화여서 미국 AI 산업을 무너뜨리고
선두를 중국에 넘길 것이라고 했고,[^logicchains] 다른 댓글은 정부가 지금 논의
중인 규제가 오히려 신원 확인과 접근 제한을 늘리는 쪽이라고 짚었다.[^aurornis]
접근을 넓히려는 목적과 규제가 실제로 가져오는 방향이 다를 수 있다는 지적이다.
이 논쟁은 안전장치의 문제를 제도의 문제로 옮기지만,
제도가 접근을 넓힐지 좁힐지는 아직 모른다.

---

[^epistasis]: <https://news.ycombinator.com/item?id=50968728>

[^rcr-anti]: <https://news.ycombinator.com/item?id=50968657>

[^galenptacek]: <https://news.ycombinator.com/item?id=50969940>

[^kasian]: <https://news.ycombinator.com/item?id=50968992>

[^asa123]: <https://news.ycombinator.com/item?id=50968756>

[^veninvidia-bio]: <https://news.ycombinator.com/item?id=50969554>

[^fnordpiglet]: <https://news.ycombinator.com/item?id=50968768>

[^goofy-coyote]: <https://news.ycombinator.com/item?id=50968903>

[^zxcvbn]: <https://news.ycombinator.com/item?id=50974170>

[^donsdiscount]: <https://news.ycombinator.com/item?id=50968773>

[^barbarian]: <https://news.ycombinator.com/item?id=50968777>

[^semiquaver]: <https://news.ycombinator.com/item?id=50969171>

[^stymaar]: <https://news.ycombinator.com/item?id=50970283>

[^aurornis]: <https://news.ycombinator.com/item?id=50969650>

[^pishpash]: <https://news.ycombinator.com/item?id=50970780>

[^packeted]: <https://news.ycombinator.com/item?id=50968842>

[^dekhn]: <https://news.ycombinator.com/item?id=50969197>

[^levkk]: <https://news.ycombinator.com/item?id=50968798>

[^f6v-gpu]: <https://news.ycombinator.com/item?id=50969235>

[^ryandrake]: <https://news.ycombinator.com/item?id=50969146>

[^seydor]: <https://news.ycombinator.com/item?id=50969157>

[^odyssey7]: <https://news.ycombinator.com/item?id=50968955>

[^logicchains]: <https://news.ycombinator.com/item?id=50969255>
