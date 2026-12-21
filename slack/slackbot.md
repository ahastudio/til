# Slackbot

<https://www.salesforce.com/slack/slackbot/>

## 목차

- [소개](#소개)
- [동작 방식](#동작-방식)
  - [개인 에이전트와 권한](#개인-에이전트와-권한)
  - [대화하는 방법](#대화하는-방법)
  - [연결되는 도구와 에이전트](#연결되는-도구와-에이전트)
- [기능](#기능)
  - [업무 보조](#업무-보조)
  - [파일 지원](#파일-지원)
  - [Skills](#skills)
  - [Deep research와 Big Mode](#deep-research와-big-mode)
  - [Slackbot Mini](#slackbot-mini)
  - [Workflow Builder 연동](#workflow-builder-연동)
- [Tasks](#tasks)
  - [만드는 방법](#만드는-방법)
  - [트리거](#트리거)
  - [실행 한도와 승인](#실행-한도와-승인)
  - [관리](#관리)
- [관리자 기능](#관리자-기능)
- [요금과 한도](#요금과-한도)
  - [요금제별 접근](#요금제별-접근)
  - [Business+의 주간 메시지 한도](#business의-주간-메시지-한도)
  - [Free와 Pro의 체험](#free와-pro의-체험)
  - [Flex Credits](#flex-credits)
  - [Enterprise+의 정액 가격](#enterprise의-정액-가격)
  - [Standard와 Advanced 작업](#standard와-advanced-작업)
- [활용 사례](#활용-사례)
- [출시 경과](#출시-경과)
- [비평](#비평)
  - [한도의 숫자가 문서마다 다르게 보인다](#한도의-숫자가-문서마다-다르게-보인다)
  - [무료 체험의 분량이 공개되지 않는다](#무료-체험의-분량이-공개되지-않는다)
  - [정액 가격의 근거는 Slack의 계산이다](#정액-가격의-근거는-slack의-계산이다)
  - [Advanced 작업의 한도는 예고된 변경이다](#advanced-작업의-한도는-예고된-변경이다)
- [인사이트](#인사이트)
  - [Tasks가 Slackbot을 질문 도구에서 상주 에이전트로 바꾼다](#tasks가-slackbot을-질문-도구에서-상주-에이전트로-바꾼다)
  - [권한을 그대로 물려받는 구조가 도입의 전제가 된다](#권한을-그대로-물려받는-구조가-도입의-전제가-된다)
  - [정액제는 사용량 걱정을 도입 장벽에서 지운다](#정액제는-사용량-걱정을-도입-장벽에서-지운다)

## 소개

Slackbot은 Slack에 내장된 개인 업무 에이전트다.
사용자가 평범한 말로 부탁하면 워크스페이스의 대화와 파일을 검색하고, 연결된
앱에서 작업하며, 필요하면 다른 AI 에이전트를 불러 하나로 합친 답을 돌려준다.
Salesforce가 만들고 Slack 안에서 움직인다.
Slack은 Slackbot이 Claude로 움직인다고 밝힌다.[^tokenless]

핵심은 사용자가 이미 가진 접근 권한 안에서만 일한다는 점이다.
Slackbot은 사용자가 Slack에서 볼 수 있는 정보에 근거해서만 답한다.[^howto]
Business+와 Enterprise+에서 제공되고, Free와 Pro에는 체험만 열려 있다.
월간 활성 사용자는 200만 명을 넘는다고 Slack은 밝힌다.[^everyone]

## 동작 방식

### 개인 에이전트와 권한

Slackbot은 직원마다 하나씩 주어지는 개인 에이전트다.
사용자의 역할과 워크스페이스 권한이 허용하는 정보만 보여 주고,
사용자와의 대화는 비공개로 유지한다.
Salesforce를 다룰 때는 Salesforce의 사용자 권한,
공유 규칙, 필드 수준 보안을 그대로 물려받는다.
고객 데이터를 대형 언어 모델의 학습에 쓰지 않고,
모델은 Slack의 가상 사설 클라우드 안에서 돈다.
권한을 지키는 틀로는 Slack AI Guardrails라는 내장 보안 체계가 있다.[^howto]
공유 채널에서 Slackbot을 태그해 부르는 기능은 준비 중이다.

### 대화하는 방법

Slackbot과의 대화는 Slack 안에서 하고, 이전 대화는 다시 열어 이어 간다.
대화 이름은 자동으로 붙고 데스크톱에서는 고칠 수 있다.
프롬프트를 전달하면 받은 사람이 같은 대화를 시작한다.
음성 받아쓰기로 프롬프트를 입력할 수도 있다.
영어에 맞춰져 있고 음성은 저장하지 않는다.[^howto]
작은 창과 메뉴 막대 아이콘으로 Slack 밖에서
부르는 방법은 Slackbot Mini 절에서 다룬다.

### 연결되는 도구와 에이전트

| 대상                | 연결의 내용                                                        |
| ------------------- | ------------------------------------------------------------------ |
| Salesforce          | 레코드 검색과 수정, 지원 티켓 종료, 캠페인 성과 확인               |
| Agentforce, Tableau | 위험한 거래 표시와 서비스 건 분류, 대시보드와 차트를 대화로 가져옴 |
| MCP 앱              | Figma, Canva, Jira, Box, DocuSign, Linear, Zoom 등 20여 개 파트너  |
| 다른 AI 에이전트    | Claude, ChatGPT, Gemini, Agentforce, Cursor를 필요할 때 불러옴     |
| Google, Microsoft   | 캘린더, Google Docs와 Slides, OneDrive 파일                        |

MCP 서버는 Deep research의 조사 범위에도 들어간다.[^howto]
Slackbot은 Salesforce Lightning 안에도 나타난다.
Box는 `app.box.com`으로 시작하는 직접 링크만 읽는다.[^howto]

## 기능

### 업무 보조

도움말이 꼽는 기능은 다음과 같다.[^howto]

| 기능          | 내용                                                        |
| ------------- | ----------------------------------------------------------- |
| 캘린더와 회의 | Google이나 Outlook 캘린더를 보고 회의 준비를 돕는다         |
| 일일 요약     | 중요한 메시지와 남은 할 일을 요약해 보낸다                  |
| 콘텐츠 생성   | 프레젠테이션, canvas, list, 오디오 클립, 문서 초안을 만든다 |
| 문서 분석     | canvas, list, CSV·TXT, PDF, 이미지를 읽고 요약한다          |
| Salesforce    | Salesforce를 검색하고 작업한다                              |
| 자동화        | 반복 업무를 자동화하고 여러 단계의 Skills를 실행한다        |
| 인터넷 검색   | 관리자가 켜 둔 경우 웹을 검색한다                           |

10월 업데이트는 소소한 기능도 더했다.
Slackbot의 답장이 활동(Activity)에서 스레드를 안 읽음으로 표시하고,
초안을 찾고 지우고 예약한다.
최대 100MB의 오디오와 영상을 전사하거나 요약한다.
Google이나 Outlook의 캘린더 초대를 최대 20개까지 수락,
잠정 수락, 거절하는데 건마다 사용자 승인을 받는다.
24시간 안에 지워진 canvas는 권한 확인과 승인을 거쳐 복원한다.[^proactive]

### 파일 지원

| 구분          | 형식과 크기                                                                       |
| ------------- | --------------------------------------------------------------------------------- |
| 읽기          | canvas, list, CSV·TXT(1MB), PDF(4.5MB 또는 100쪽)                                 |
| 이미지 읽기   | PNG, JPG, 정지 GIF, WebP, HEIC(30MB, 3.75MB 초과는 크기를 줄임)                   |
| 만들기와 편집 | canvas, list, 오디오 클립, Google Docs와 Slides, OneDrive의 Excel·PowerPoint·Word |

Google 파일은 Google 계정을,
OneDrive 파일은 Microsoft 계정을 연결해야 한다.[^howto]

### Skills

Skills는 여러 단계로 된 작업을 이름 붙여 저장한 것이다.
기술 설정 없이 프롬프트로 직접 만들 수 있고,
필요할 때 실행하거나 일정에 맞춰 실행한다.
10월 업데이트로 만든 Skills는 “My skills”에,
Slack과 동료의 Skills는 “Discover”에 분류별로 나온다.
처음 여는 사용자에게는 Slack이 만든 추천 Skills가 보인다.
승인된 앱은 Skills API로 Skills를 만들고, 고치고, 게시하고, 자동 배정한다.
GitHub 저장소에서 CI로 올리는 방식이 예다.[^proactive]

8월 업데이트는 Skill Sets를 더했다.
관련 Skills를 한 묶음으로 만들어 사용자 그룹, 채널, 조직에 한 번에 공유한다.
관리자는 다른 Slack 조직에도 Skill Sets를 공유한다.
작성자는 링크를 만들어 다른 조직 사용자가
Skill을 자기 라이브러리로 복사하게 할 수 있다.[^deepwork]

### Deep research와 Big Mode

Deep research는 채널, 파일, 인터넷, Salesforce,
연결된 MCP 서버를 가로질러 보고서를 쓴다.
데스크톱에서만 되고 최대 10분이 걸린다.[^howto]
내부 데이터와 공개 웹을 함께 찾아 출처를 단 보고서를 만든다.[^deepwork]

Big Mode는 긴 조사, 분석, 파일 생성, 초안 작성을 위한 전체 화면 작업 공간이다.
같은 대화 안에서 쓰며, 완성한 문서는 Surface로 보내 채널에 고정한다.[^deepwork]
Surface는 팀이 함께 쓰는 앱 같은 화면이다.

### Slackbot Mini

Slackbot Mini는 문서, 통화, 다른 앱 곁에 떠 있는 작은 창과 메뉴 막대 아이콘이다.
Slack을 열지 않고 질문하고, 조사를 돌리고, Skill을 시작한다.
macOS와 Windows에서 쓰고 Linux는 뒤따른다고 Slack은 밝힌다.[^proactive]

### Workflow Builder 연동

Workflow Builder의 Start Conversation with Slackbot 단계는 프롬프트,
워크플로 변수, Skills, 지식 출처를 써서 Slackbot을 부르고
구조화된 결과를 워크플로에 돌려준다.[^proactive]

## Tasks

Tasks는 Slackbot이 정해진 때나 사건이
생겼을 때 스스로 일을 하게 만드는 기능이다.
Slackbot 사이드바의 Tasks 탭에서 관리한다.
Slackbot에 접근할 수 있는 모든 구성원이 쓰고,
모든 요금제에서 제공되지만 한도는 요금제에 따라 다르다.[^tasks]

### 만드는 방법

원하는 일을 평범한 말로 설명하면 Slackbot이 Task 초안을 만든다.
사용자는 언제 실행하고, 얼마나 자주 하고, 언제 멈출지를 지정한다.
**Create task**를 누르기 전에 Slackbot에 수정을 요청할 수 있다.
직접 처음부터 만드는 방법도 있다.[^tasks]

### 트리거

도움말이 적는 트리거는 다음과 같다.

- 정해진 시각
- 채널에 누군가 합류함
- 채널에 누군가 글을 올림
- 채널에서 누군가 이모지 반응을 붙임
- list 항목이 갱신됨

10월 28일에 나온 이벤트 트리거 Tasks 이전에는
Task가 일정이나 요청에 따라서만 돌았다.
이제 메시지 게시, 반응 추가, list 항목 갱신, 채널 생성에 맞춰 시작한다.
트리거도 평범한 말로 설명하면 Slackbot이 설정한다.
실행 전에 “먼저 물어보기”와 “자동 승인” 중 고른다.[^proactive]

### 실행 한도와 승인

Task는 개수에 제한 없이 만든다.
자동 실행은 하루 15회이고 한도는 구성원의 시간대로 0시에 초기화된다.
한도를 넘으면 Slackbot이 수동으로 실행할지 묻는다.[^limits]

Task가 canvas를 만들거나 list를 고칠 때는 실행 중에 승인을 요청한다.
이번 실행에만 승인, 이후 모든 실행에 승인, 거절 중 하나를 고른다.[^tasks]

### 관리

Tasks 탭에서 Task를 편집하고, 일시 중지하고, 삭제한다.
일시 중지된 Task는 다시 시작하기 전까지 돌지 않는다.
모바일에서는 Slackbot에 Task의 수정, 중지, 삭제를 요청한다.[^tasks]
8월 26일 업데이트는 예약된 Task를 보고,
실행하고, 관리하는 탭 기능을 강화했다.[^deepwork]

## 관리자 기능

도움말은 관리자가 Slackbot 접근을 제한하고
인터넷 검색을 켜고 끈다고 적는다.[^howto]
12월 9일에는 관리자 기능이 더 나왔다.[^everyone]

| 기능               | 내용                                                                          |
| ------------------ | ----------------------------------------------------------------------------- |
| Slackbot 관리 화면 | 접근, 콘텐츠 생성, 정보 출처 세 묶음으로 설정을 한곳에 모음                   |
| Salesforce 제어    | Slackbot이 Salesforce 레코드를 읽고, 만들고, 고치고, 지울 수 있는 사람을 정함 |
| Trace API          | Skills, 도구, MCP 서버의 성능과 대화별 사용량을 보여줌                        |
| Feedback API       | 직원의 좋아요·싫어요와 의견을 모아 Skills와 MCP 서버 개선에 씀                |

Salesforce 제어는 접근을 줄이기만 하며 기존 Salesforce 권한은 그대로 적용된다.
Trace API와 Feedback API는 Enterprise Grid 조직 소유자만 쓴다.

10월 업데이트에서는 관리자가 신뢰할 Skills를 검증하고
팀에 자동 배정하는 대시보드를 얻었다.
Enterprise Grid 관리자는 조직 카탈로그에 Skills를 게시하고
사용자 그룹에 자동 배정한다.
캘린더와 이메일 접근은 “Slackbot 접근과 설정 관리”에서 정한다.[^proactive]
8월에는 사용 통계, 관리 제어,
권한 감사를 갖춘 Skills 관리자 대시보드가 먼저 나왔다.[^deepwork]

## 요금과 한도

Slackbot은 별도 상품이 아니라 유료 요금제에 묶여 있다.

### 요금제별 접근

| 요금제      | 월 결제(사용자당) | 연 결제(월 환산) | Slackbot 접근           |
| ----------- | ----------------- | ---------------- | ----------------------- |
| Free        | $0                | 해당 없음        | 체험                    |
| Pro         | $8.75             | $7.25            | 체험                    |
| Business+   | $18               | $15              | 사용자당 주 15개 메시지 |
| Enterprise+ | 영업팀 문의       | 영업팀 문의      | 주간 메시지 한도 없음   |

Pro와 Business+는 팀을 만든 뒤 7일 안에
온라인으로 사면 첫 3개월에 50% 할인이 붙는다.
연간 요금제와 Enterprise+에는 이 할인이 적용되지 않는다.
Free는 메시지 기록을 90일, 앱 연동을 10개까지 허용한다.

### Business+의 주간 메시지 한도

Business+의 각 구성원은 한 주에 Slackbot에 메시지를 15개까지 보낸다.
한 주는 월요일에 시작해 일요일에 끝나고, 한도에 닿으면
월요일 0시(구성원의 시간대)에 초기화된다.
Slack AI 추가 상품이 붙은 구형 Business+ 요금제도 같은 한도를 가진다.[^limits]
한도를 넘기려면 영업팀에 문의해 늘리거나 Flex Credits를 쓴다.

### Free와 Pro의 체험

Free와 Pro는 정식 접근이 아니라 체험(preview)이다.
체험 메시지를 다 쓰면 요금제를 올리거나 Flex Credits를 켜야 한다.
한도는 요금제를 올리기 전에는 초기화되지 않는다.[^limits]
Skills는 Flex Credits를 쓰지 않는 한 Free에서 열리지 않는다.[^limits]

### Flex Credits

Free, Pro, Business+ 워크스페이스에 Salesforce 조직을 연결하면
요금제 한도를 넘는 Slackbot 사용에 Flex Credits를 쓴다.
Slack의 워크스페이스 소유자나 관리자와 Salesforce 관리자가 둘 다 켜야 한다.
요금은 Flex Credits 요율표를 따르며,
작업이 Standard인지 Advanced인지에 따라 달라진다.[^limits]

### Enterprise+의 정액 가격

Enterprise+ 구성원에게는 주간 메시지 한도도 평생 한도도 없다.
Enterprise Select와 Enterprise Grid에 Slack AI 추가 상품이 붙은 조직도 같다.
사용은 Slack의 전체 이용 정책에만 묶인다.[^limits]

Slack은 이를 “tokenless AI” 가격이라 부른다.
Slackbot의 AI가 들어간 Enterprise+ 라이선스가 사용자당 연 $540이고,
토큰이나 요청 단위의 추가 요금이 없다.
월 $45를 연 결제로 내는 금액과 같다.
이 이름은 가격을 가리킬 뿐 기술은 여전히 토큰을 쓴다고
Slack은 덧붙인다.[^tokenless]
12월 9일 블로그는 Enterprise+가 “사람 단위이지 프롬프트 단위가
아니다”라고 정리한다.[^everyone]

Slack은 연방준비은행 애틀랜타의
조사값인 직원 1인당 AI 지출 평균 $2,068을 비교 기준으로 든다.
1만 명 회사라면 연 $540만 대 $2,068만이고,
차액 $1,528만, 약 75% 절감이라는 계산이다.
Slack은 절감액이 회사마다 다르다고 단서를 단다.[^tokenless]

### Standard와 Advanced 작업

Slack은 작업을 Standard와 Advanced로 나눈다.

| 구분     | 포함하는 작업                                                                 |
| -------- | ----------------------------------------------------------------------------- |
| Standard | 검색, Salesforce 레코드·canvas·list·캘린더 읽기와 쓰기, 메시지, MCP 도구 호출 |
| Advanced | Deep research, Surface 생성, 서드파티 슬라이드·문서·스프레드시트 생성과 편집  |

Salesforce MCP 도구 호출은 과금 대상이 아니다.
Advanced 작업에는 지금 한도가 없지만 Slack이 나중에 둘 수 있다.[^limits]
Flex Credits가 없으면 사용량은 요금제의
메시지 한도와 하루 Task 실행 한도에 걸린다.[^limits]

Enterprise+는 출시 시점에 Advanced 기능의 한도가 없고,
한도를 도입하기 30일 전에 알리겠다고 Slack은 약속한다.
표준 Slackbot 대화는 Enterprise+에서 계속 무제한이다.[^deepwork]

## 활용 사례

제품 소개 페이지는 팀별 쓰임을 이렇게 정리한다.

| 팀     | 쓰임                                                             |
| ------ | ---------------------------------------------------------------- |
| 영업   | 거래와 파이프라인 요약, 계정 활동, 우선순위를 매긴 후속 조치     |
| 서비스 | 비슷한 과거 사례 찾기, 해결 단계 제안, 지식 베이스 검색          |
| 운영   | 반복 워크플로 자동화, 부서 간 프로젝트 추적, 여러 도구의 데이터  |
| 마케팅 | 크리에이티브 브리프, 고객 사례 수집, 출시와 자산 질문, 접촉 추천 |

12월 9일 블로그가 드는 도입 사례는 모두 Slack이 밝힌 것이다.[^everyone]

| 회사            | 내용                                                |
| --------------- | --------------------------------------------------- |
| Salesforce      | 직원의 83%가 5개월 안에 쓰기 시작했고 교육은 없었다 |
| Dynatrace       | 2주 안에 직원의 약 3분의 1이 40가지 용도로 사용     |
| Nubank          | 연 100만 시간 절약                                  |
| Taylor Rose     | 도입 몇 주 만에 사용량이 233배로 증가               |
| Exemplar Luxury | 12주 동안 도입이 60% 증가                           |
| Mural           | 반복 워크플로 하나가 매주 1시간 이상을 아낌         |

## 출시 경과

| 시기      | 내용                                                                       |
| --------- | -------------------------------------------------------------------------- |
| 6월       | Slackbot이 사용자를 알아보고 시스템에 연결되는 변화                        |
| 8월 26일  | Big Mode, Skill Sets, Deep research, Tasks 탭 강화, Skills 관리자 대시보드 |
| 9월       | Dreamforce에서 Slackbot이 Salesforce 레코드를 만들고 고치는 기능이 소개됨  |
| 10월 28일 | 이벤트 트리거 Tasks, Slackbot Mini, Skills 개편과 Skills API               |
| 11월 25일 | Enterprise+ 정액 가격 $540가 보도됨                                        |
| 12월 9일  | 관리 화면, Salesforce 제어, Trace API, Feedback API                        |

## 비평

### 한도의 숫자가 문서마다 다르게 보인다

Tasks 도움말은 자동 실행이 최대 15회라고 적고
한도에 닿으면 멈추지만 수동 실행은 된다고 설명한다.
기간을 밝히는 곳은 한도 문서로, 하루 15회이고 0시에 초기화된다고 한다.
Tasks 도움말만 읽는 사용자는 15회를 누적 한도로 읽을 수 있다.
한도 문서의 설명이 기준이라고 보는 편이 맞다.

### 무료 체험의 분량이 공개되지 않는다

Free와 Pro의 체험 메시지가 몇 개인지는 어느 페이지에도 없다.
한도는 요금제를 올릴 때까지 초기화되지 않는다.
쓰기 전에는 분량을 모르고 쓴 뒤에는 되돌릴 수 없는 구조다.
Business+ 도입을 검토하는 팀이 체험으로 가치를 가늠하기 어렵다.

### 정액 가격의 근거는 Slack의 계산이다

75% 절감은 Slack이 직접 놓은 가정에서 나온 계산이다.
비교 기준인 $2,068은 AI 전반의 평균 지출이고
Slackbot이 대신하는 범위는 그중 일부다.
Slack도 전체 직원의 약 15%는 전문 도구가 필요하다고 말한다.[^pricingrank]
$540는 Slackbot이 들어간 Enterprise+ 라이선스 전체 가격이어서
Slackbot만의 가격으로 읽으면 안 된다.
공정 사용과 서비스 한도가 여전히 적용되는데
그 내용은 공개되지 않았다.[^pricingrank]

### Advanced 작업의 한도는 예고된 변경이다

Deep research, Surface 생성, 서드파티 문서 생성은 지금 한도 없이 쓸 수 있다.
그러나 Slack은 나중에 한도를 둘 수 있다고
밝혔고, Enterprise+에는 30일 전 공지를 약속했다.
Business+가 같은 약속을 받는지는 어디에도 없다.
지금의 무제한을 전제로 업무를 짜면 한도가 생기는 날 비용이 달라진다.

## 인사이트

### Tasks가 Slackbot을 질문 도구에서 상주 에이전트로 바꾼다

이벤트 트리거가 생기면서 Slackbot은 부르지 않아도 일한다.
글 게시, 이모지 반응, 채널 생성이 곧 업무의 시작점이 된다.
승인 단계가 “먼저 물어보기”와 “자동 승인”으로 나뉘는 것도
상주 에이전트가 해야 할 권한 설계를 제품이 직접 묻는다는 뜻이다.
처음에는 “먼저 물어보기”로 돌려 보고
결과를 신뢰할 수 있을 때 자동 승인으로 옮기는 순서가 안전하다.

### 권한을 그대로 물려받는 구조가 도입의 전제가 된다

Slackbot은 사용자가 볼 수 있는 것만 보고,
Salesforce에서는 기존 권한과 공유 규칙을 따른다.
에이전트용 권한 체계를 따로 만들 필요가 없어서 도입이 빨라진다.
반대로 Slack과 Salesforce의 권한이 느슨하게 관리된 조직에서는
Slackbot이 그 느슨함을 그대로 검색 결과로 드러낸다.
도입 전에 채널 공개 범위와 Salesforce 권한을 점검하는 일이 첫 작업이다.

### 정액제는 사용량 걱정을 도입 장벽에서 지운다

Tempo의 영업 운영팀은 요청마다 드는 비용을 걱정하지 않고
Slackbot에 먼저 묻는다고 Slack은 소개한다.[^everyone]
토큰 요금제는 쓸수록 비싸지는 구조여서 쓰기를 망설이게 하는데,
정액제는 그 망설임을 없애는 대신 한도와 공정 사용 조항에 비용을 숨긴다.
Business+의 주 15개 메시지는 질문 서너 개 분량이어서
Slackbot을 일상 도구로 쓰려는 팀은 Enterprise+나 Flex Credits로 가게 된다.
도입을 검토한다면 한 팀에 먼저 시험하고
공정 사용 조건을 계약 전에 문서로 받는 것이 현실적이다.

---

[^howto]: Slack Help, [How to work with Slackbot](https://slack.com/help/articles/202026038-How-to-work-with-Slackbot)

[^limits]: Slack Help, [Slackbot limits and credit usage](https://slack.com/help/articles/53579676130195-Slackbot-limits-and-credit-usage)

[^tasks]: Slack Help, [Automate recurring tasks with Slackbot](https://slack.com/help/articles/56644676445715-Automate-recurring-tasks-with-Slackbot)

[^proactive]: Slack, [Slackbot proactive AI updates](https://slack.com/blog/news/slackbot-proactive-ai-updates), 2026-10-28

[^deepwork]: Slack, [Slackbot AI workspace for deep work](https://slack.com/blog/news/slackbot-ai-workspace-for-deep-work), 2026-08-27

[^everyone]: Slack, [Slackbot AI for every employee](https://slack.com/blog/news/slackbot-ai-for-every-employee), 2026-12-09

[^tokenless]: Slack, [Tokenless AI: Slackbot Powered by Claude](https://slack.com/resources/why-use-slack/tokenless-ai-slackbot)

[^pricingrank]: PricingRank, [Slack Drops the Token Meter](https://pricingrank.org/slack-tokenless-ai-pricing-slackbot-enterprise-540-november-2026/), 2026-11-25
