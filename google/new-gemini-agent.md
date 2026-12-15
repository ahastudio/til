# 새로운 Gemini agent

원문: [Meet the new Gemini agent, built to stay steps ahead](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)

원문: [늘 한발 앞서 움직이는 새로운 ‘제미나이 에이전트’를 만나보세요](https://blog.google/intl/ko-kr/company-news/technology/new-gemini-agent-kr/)

HN 토론: <https://news.ycombinator.com/item?id=50893169> (482점, 236개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50892974> (9점, 2개 댓글)

GN 토론: <https://news.hada.io/topic?id=38998>

## 요약

Google은 2026년 12월 14일 Gemini 앱에 새 Gemini agent를 도입한다고 발표했다.
Josh Woodward가 쓴 글이며, 질문, 진행 중인 계획,
백그라운드 작업을 하나의 연속된 대화에서 처리하는 개인 비서라는 설명이다.
미국, 캐나다, 호주, 한국에서 모바일, 웹, macOS,
Windows에 먼저 무료로 내놓고, 더 많은 나라로는 내년 초에 넓힌다고 한다.
Gemini Live에는 새 에이전트 기능을 전 세계에 무료로 도입한다.

### 연속된 대화

새 “Agent” 탭에서는 간단한 질문부터 진행 중인 계획,
백그라운드 작업까지 한 대화에 이어진다.
박물관 개관 시간을 물은 뒤 티켓 예매를 맡기고 다른 일을 해도 된다는 예가 나온다.
기존의 개별 채팅은 그대로 남고, 복잡한 문제나 코딩,
Notebooks에 집중하고 싶을 때 쓸 수 있다.
앞으로 Chat과 Tasks가 이 탭에 합쳐져서,
모드를 전환하지 않아도 프롬프트만 보고 필요한 일을 판단하게 하겠다고 한다.

### 선제적 도움

매일 아침 받은편지함과 캘린더를 바탕으로 우선순위,
겹치는 일정, 주요 소식을 정리한 브리핑이 대화에 올라온다.
낮에는 알릴 가치가 있을 때만 알린다.
연체료가 붙기 전의 미납 청구서, 이중 예약, 답장이 급한 이메일,
호텔 숙박에 맞춰 아직 잡지 않은 렌터카 같은 경우다.
어떤 소식에 집중할지는 평소 말투로 바꿀 수 있다.
작업 상태는 Gemini 로고가 듣기, 생각하기, 백그라운드 작업,
입력 대기에 따라 움직여 보여 주고, 앱을 넘나들 때는 Gmail,
Calendar, Shopping 같은 아이콘으로 바뀐다.

### 하는 일

Google은 별도 설정 없이 Gmail, Calendar, Drive, Photos,
저장된 로그인이 이미 한 계정 아래 있어서 바로 쓸 수 있다고 쓴다.
사용자가 고른 Google 앱의 정보를 잇는 Personal Intelligence가 일정,
선호, 진행 중인 계획을 이해하게 한다.
소개된 기능은 다음과 같다.

| 기능        | 내용                                                                                                                             |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------- |
| 앱 넘나들기 | 마감과 집안 관련 이메일을 Calendar에 올리고, Gmail 답장 초안을 만들고, 웹에서 제품과 가격을 조사한다.                            |
| 로그인      | 로그인 화면이 나오면 사용자의 허락 아래 Google Password Manager로 비밀번호를 노출하지 않고 로그인한다.                           |
| 구매        | 제품의 할인을 지켜보다가 행사가 시작되면 Google Pay로 결제한다. 일부 제품은 곧 Universal Commerce Protocol(UCP) 결제를 지원한다. |
| 전화        | 사용자의 지시에 따라 업체에 전화해 견적, 재고, 예약을 알아보고 요약을 채팅에 남긴다.                                             |
| 문자        | Android에서 곧 베타로 Google Messages를 연결해 문자에서 정보를 가져오고 답장 초안과 전송을 돕는다.                               |

### 안전장치

사용자는 Activity에서 진행 상황을 실시간으로 보고,
화면 제어를 직접 넘겨받을 수 있다.
메시지 전송이나 결제 같은 중요한 작업은
간단한 음성 또는 한 번의 탭으로 승인한다.
백그라운드 웹 작업은 Google Cloud의 Agent Compute Engine이
구동하는 전용 가상 머신에서 실행되며, 하드웨어 수준으로 격리된다고 한다.
개인정보 설정에서는 기록과 연결된 앱을 각각 관리한다.

### Gemini Live의 에이전트 기능

Android와 iOS의 Gemini Live에는 새 Gemini 4
Live 모델 기반의 에이전트 기능이 들어간다.
70개 이상의 언어와 방언에서 무료이며, Google은 대화하고 보여 주고
전화를 끊은 뒤에도 이어질 작업을 맡길 수 있는 유일한 곳이라고 쓴다.
카메라나 화면을 공유해 매장에서 본 물건을 위시리스트로 만들거나,
선반 속 수납함을 훑어 Google Sheets에 재고 목록을 만들 수 있다.
말을 멈추거나 도중에 바꿔도 Gmail, Calendar, Drive, Docs, Sheets, 웹에서 병렬로
일하며, 화면을 잠그거나 회의에 들어가도 작업은 이어지고 끝나면 알림이 온다.

## 분석

### 하나의 대화창으로 모으는 설계

이 발표의 중심은 개별 기능보다 대화의 형태다.
질문, 계획, 백그라운드 작업을 한 스레드에
두면 사용자가 모드를 고를 필요가 없어진다.
HN의 ipsum2는 이 제품이 Gemini Spark와 같은 것인지 물었고,
jjaksic은 Spark와 Tasks가 Gemini에 통합되어 에이전트가
Agent로 드러난 것이라고 답했다.[^ipsum2][^jjaksic]
neodymiumphish는 Spark, Tasks, Gemini Agent 순으로 이름이 바뀐 흐름이라며
몇 주 뒤에 또 바뀔지 모른다고 덧붙였다.[^neodymiumphish]
bushbaba는 Google이 제품 이름을 반년마다 바꾸는 탓에 사용자가 다시 배워야 해서
도입이 줄고 있고, 자신도 직장에서 Google 제품 추천을 멈췄다고 했다.[^bushbaba]

### 선제적 기능의 실제 사용 감각

tfsh는 이 에이전트가 자신이 신경 쓰는 일을 놀랍도록 잘 알고,
잊고 있던 관련 소식을 때때로 채팅으로 보내 준다고 했다.[^tfsh]
이는 자체 호스팅 에이전트와 비슷한 것을 일반 사용자에게 가져온 것이라는 평가다.
tensegrist는 자체 호스팅 버전을 상상해 볼 만하지만,
많은 사람에게는 개인 데이터에 관한 결정을 감당하기 어렵다고 말했다.[^tensegrist]
armcat는 유럽에서 OpenAI Dot을 쓰며 학교 공지, 대중교통 지연,
논문 부록의 오류까지 알려 받았다고 했고,[^armcat] joshuawertheim은
배송 추적 페이지를 주기적으로 확인하게 맡긴 사례를 들었다.[^joshuawertheim]
adammarples는 새 차를 살 때 원하는 조건을 말해 두고
몇 달 동안 지켜보게 하고 싶다고 했다.[^adammarples]

## 비평

### 사용 가능 범위와 이름 외의 불확실성

발표문은 미국, 캐나다, 호주, 한국의 이용 대상자에게 순차적으로 내놓는다고 쓴다.
pflenker는 독일에서 링크가 일반 Gemini 소개 화면으로 연결된다고
했고, AnonC는 출시 국가가 아니면 그렇게 보이며 개인 Google 계정의
만 18세 이상에게 제공된다는 문구를 인용했다.[^pflenker][^anonc]
tomrod는 소비자 계정부터 내놓고
Workspace를 뒤로 미룬 점이 이상하다고 했다.[^tomrod]
jen20은 Workspace에 비용을 내는 쪽이 다른 모든 것에서
더 나쁜 경험을 얻는 사례라고 비꼬았다.[^jen20]
발표문이 다루지 않는 부분은 외부 도구와의 연결이다.
tomrod는 서드파티 연동이나 MCP를 언급하지 않는다고 지적했고,
jackfreeman은 프런티어 연구소 중 클라우드의 Gemini에 직접 MCP를
연결하지 못하는 곳은 Google뿐이라고 했다.[^jackfreeman]
unbrice는 정말 MCP가 안 되는지 시험해 보았느냐고 되물었다.[^unbrice]

### 계정 잠금과 신뢰

brandon272는 오래된 Gmail 계정이 모호한 이유로 잠기는 문제가 해결됐는지가
Google의 AI 제품을 쓰지 못하게 하는 첫째 이유라고 했다.[^brandon272]
WarmWash는 이유가 명확하다며, 구독 토큰을 서드파티 클라이언트에 쓰거나 신규
사용자용 프로모션을 위해 계정을 새로 만들면 정지된다고 설명했다.[^warmwash]
jtrn과 tartoran은 Google Reader 종료 이후의 불안정함과 계정 잠금에
대한 두려움 때문에 Google 제품을 멀리한다고 말했다.[^jtrn][^tartoran]
plaidfuji는 어떤 AI 회사든 자기 이름으로 자율 행동을 하게 맡길 만큼 신뢰하기
어렵고, 가치가 있는 일일수록 민감한 정보와 접근이 필요하다고 했다.[^plaidfuji]
km3r는 캘린더 권한만 준 에이전트와 외부로 데이터가
나가지 못하게 막은 로컬 설정을 병행한다고 설명했다.[^km3r]
이에 비해 bagacrap은 아이가 생긴 뒤로는 손이 자유롭지 않아서
디지털 작업을 맡기고 싶어졌다고 했다.[^bagacrap]
saaaaaam은 Workspace를 쓰는 소규모 사업자로서 일반 사용자가 Gemini에 가입하는
길을 모르겠고 계정이 잠겼다는 보고가 많아 시도하기 겁난다고 했다.[^saaaaaam]
caconym_은 Workspace는 기업 대상이고 개인 계정으로 가입하는 일반 경로는
매우 간단하다고 답했고,[^caconym] browningstreet는 Gemini 구독이
Gmail 계정에는 열리고 Workspace 계정에는 열리지 않는데 Workspace 화면에도
Gmail이라고 적혀 있어 혼동이 생긴다고 설명했다.[^browningstreet]
jjcm도 Workspace 계정과 일반 Gmail 계정의
Gemini 구독에는 큰 차이가 있다고 했다.[^jjcm]
unbrice는 Google이 사용 정책을 어긴 경우 해당 서비스만 정지하고
다른 계정 접근에는 영향을 주지 않는다는 방침을 인용했다.[^unbrice-policy]
sbrother는 Google이 로그인 하나를 Chrome 프로필에 묶으려 해서
iOS에서 접속하지 못하는 계정이 생겨 Safari로 옮겼다고 했다.[^sbrother]
WarmWash는 구독 계정에서는 Gemini CLI를 감싸는 래퍼를 쓸 수 없고
API 요금제에서만 가능하다고 했고,[^warmwash-wrapper] fragebogen은
오픈소스 코딩 에이전트가 아직 허용되지 않는 이유를 궁금해했다.[^fragebogen]

### 무료의 의미

notatoad는 정말 무료인지, 유료 요금제에 추가 비용이
없다는 뜻인지, 사용 한도는 어떤지를 물었다.[^notatoad]
happycube는 사용자에게는 무료지만 광고주가 비용을 낸다고 했고,
kQq9oHeAz6wLLS는 데이터를 수집하는 방식일 것이라고 추측했다.[^happycube][^kqq9]
발표문은 사용 한도와 수익 구조를 다루지 않으며, 두 의견은 추측이다.
djeastm은 광고 회사가 생활 속으로 더 들어오는 것이 불편하고, Google Sheets에
내장된 AI의 품질이 낮아서 같은 수준이면 곤란하다고 했다.[^djeastm]

### 연동 품질에 대한 사용자 경험

NothingAboutAny는 매일 이메일을 훑어 청구서를 캘린더에 넣는 봇을 원했지만,
휴대폰에서 앱을 열어 둔 때가 아니면 권한이
없다는 오류가 났다고 했다.[^nothingaboutany]
my002는 Google이 제품 간 연동에 늘 서툴렀고 조직 문제라고 짐작했다.[^my002]
kevinsf90은 한 계정으로 여러 Gmail 받은편지함과 캘린더를
지원하지 못하는 것이 Claude Duet에 머무는 이유라고 했다.[^kevinsf90]
발표문은 이 제약을 다루지 않는다.

## 인사이트

### 한 계정 아래 모인 데이터가 핵심 자산이다

발표문은 Gmail, Calendar, Drive, Photos,
저장된 로그인이 이미 한곳에 있어 설정이 필요 없다는 점을 장점으로 든다.
같은 이유로 계정이 잠기거나 연동이 끊기면 에이전트 전체가 영향을 받고,
여러 계정을 쓰는 사용자에게는 이 장점이 약점이 된다.
단일 계정 전제가 에이전트의 편의와
위험을 함께 키운다는 점이 댓글의 걱정과 겹친다.
saratogacx는 Google이 사용자의 모든 맥락을 하나의 신원으로 보고 싶어 하며
여러 사용자로 쓰는 경험은 목표가 아니라고 풀이했다.[^saratogacx]

### 누가 사용하는가는 아직 열려 있는 질문이다

nickandbro는 이런 연속 대화 제품이 코딩 제품의 일반인용 버전처럼 보이며
선제성만 다르다고 했고,[^nickandbro] Alexander9는 일반 사용자가 장보기,
세금 같은 현실의 일을 맡기는 쓰임이 많다고 반박했다.[^alexander9]
dominotw는 일반 대중은 에이전트가 필요하지 않다고 했고,[^dominotw]
pantulis는 자동화와 연결 방법을 이미 아는 사람은 쓸모를 못 찾지만
새 에이전트는 그냥 요청만 하면 된다는 점이 차이라고 설명했다.[^pantulis]
어느 쪽이 맞는지는 발표문의 예(일정, 청구서, 전화,
위시리스트)가 실제로 얼마나 반복되는 일인지에 달려 있다.

### 승인 지점이 신뢰의 단위가 된다

이 발표에서 신뢰를 다루는 장치는 실시간 진행 확인,
직접 인수, 중요 작업의 1탭 승인이다.
결제나 메시지 전송처럼 되돌리기 어려운 일에서 사람이 한 번 확인하는 구조다.
plaidfuji의 우려처럼 가치가 큰 일이 민감한 접근을 요구한다면, 사용자가 어떤 일을
승인 없이 두고 어떤 일을 승인하게 할지 정하는 세분화가 다음 과제가 된다.

---

[^ipsum2]: <https://news.ycombinator.com/item?id=50894320>

[^jjaksic]: <https://news.ycombinator.com/item?id=50894443>

[^neodymiumphish]: <https://news.ycombinator.com/item?id=50896433>

[^bushbaba]: <https://news.ycombinator.com/item?id=50895114>

[^tfsh]: <https://news.ycombinator.com/item?id=50894152>

[^tensegrist]: <https://news.ycombinator.com/item?id=50894713>

[^armcat]: <https://news.ycombinator.com/item?id=50894351>

[^joshuawertheim]: <https://news.ycombinator.com/item?id=50894397>

[^adammarples]: <https://news.ycombinator.com/item?id=50894956>

[^pflenker]: <https://news.ycombinator.com/item?id=50894109>

[^anonc]: <https://news.ycombinator.com/item?id=50894355>

[^tomrod]: <https://news.ycombinator.com/item?id=50894413>

[^jen20]: <https://news.ycombinator.com/item?id=50897338>

[^jackfreeman]: <https://news.ycombinator.com/item?id=50894677>

[^unbrice]: <https://news.ycombinator.com/item?id=50897617>

[^brandon272]: <https://news.ycombinator.com/item?id=50894484>

[^warmwash]: <https://news.ycombinator.com/item?id=50895882>

[^jtrn]: <https://news.ycombinator.com/item?id=50894823>

[^tartoran]: <https://news.ycombinator.com/item?id=50898017>

[^plaidfuji]: <https://news.ycombinator.com/item?id=50897804>

[^km3r]: <https://news.ycombinator.com/item?id=50898551>

[^bagacrap]: <https://news.ycombinator.com/item?id=50898544>

[^notatoad]: <https://news.ycombinator.com/item?id=50898675>

[^happycube]: <https://news.ycombinator.com/item?id=50898764>

[^kqq9]: <https://news.ycombinator.com/item?id=50899148>

[^djeastm]: <https://news.ycombinator.com/item?id=50894933>

[^nothingaboutany]: <https://news.ycombinator.com/item?id=50894616>

[^my002]: <https://news.ycombinator.com/item?id=50894649>

[^kevinsf90]: <https://news.ycombinator.com/item?id=50894501>

[^nickandbro]: <https://news.ycombinator.com/item?id=50894339>

[^alexander9]: <https://news.ycombinator.com/item?id=50894631>

[^dominotw]: <https://news.ycombinator.com/item?id=50894853>

[^pantulis]: <https://news.ycombinator.com/item?id=50896938>

[^saaaaaam]: <https://news.ycombinator.com/item?id=50894605>

[^caconym]: <https://news.ycombinator.com/item?id=50896823>

[^browningstreet]: <https://news.ycombinator.com/item?id=50897757>

[^jjcm]: <https://news.ycombinator.com/item?id=50894965>

[^unbrice-policy]: <https://news.ycombinator.com/item?id=50897569>

[^sbrother]: <https://news.ycombinator.com/item?id=50894772>

[^warmwash-wrapper]: <https://news.ycombinator.com/item?id=50897821>

[^fragebogen]: <https://news.ycombinator.com/item?id=50898676>

[^saratogacx]: <https://news.ycombinator.com/item?id=50896802>
