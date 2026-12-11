# Open Source Alternatives: 오픈소스 대안 디렉터리

<https://www.opensourcealternatives.to/>

HN 토론: <https://news.ycombinator.com/item?id=50241871> (2점, 0개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50457309> (2점, 0개 댓글)

## 소개

Open Source Alternatives는 유료 소프트웨어를
대신할 오픈소스를 모아 둔 디렉터리다.
사이트는 스스로를 “유료 소프트웨어의 손으로 고른 오픈소스 대안”이라고
소개하고, 검색창에는 Notion, Slack, 비밀번호 관리자 같은 예시 검색어를 띄운다.
홈 화면의 집계로는 프로젝트 1,448개, 카테고리 21개, 대안 가이드 21개가 있다.
같은 화면에 최근 7일 방문자 5만 8,436명이 표시된다.

홈 화면은 위에서 아래로 여섯 덩어리로 나뉜다.
추천(Featured) 목록에는 광고 칸과 편집 선정이 섞여 있고,
이번 주 급상승 프로젝트는 최근 7일 GitHub 별 증가량 순으로 줄을 세운다.
인기·신규 프로젝트는 별 수 순이고, 그 아래에 대안 가이드와 블로그 글 세 편,
프로젝트 제출 링크와 이메일 구독 안내가 이어진다.
사이트는 홈 화면에서 프로젝트 제출을 받는다고 안내하고,
제출은 github.com의 공개 저장소만 받는다.[^submit]

## 구성

### 카테고리와 규모

홈 화면에 표시된 카테고리별 프로젝트 수는 다음과 같다.

| 카테고리                      | 프로젝트 수 |
| ----------------------------- | ----------- |
| Developer Tools               | 681         |
| AI & Machine Learning         | 558         |
| Business & Productivity       | 349         |
| Security & Monitoring         | 214         |
| Communication & Collaboration | 170         |
| Design & Creative             | 169         |
| IT Management                 | 160         |
| Web Development               | 155         |
| LLMOps & AI Tooling           | 150         |
| DevOps & CI/CD                | 148         |

나머지 11개 카테고리는 Data & Analytics
125개부터 Web & App Development 3개까지 이어진다.
21개 카테고리의 숫자를 모두 더하면
3,561로 전체 프로젝트 수 1,448의 2.5배에 가깝다.
한 프로젝트가 여러 카테고리에 들어간다는 뜻으로 읽힌다.
Developer Tools가 전체 프로젝트의 약 47%,
AI & Machine Learning이 약 39%에 해당한다.

### 대안 가이드

대안 가이드는 유료 제품 하나를 정하고 오픈소스 대안을 순위로 매긴 글이다.
홈 화면에 드러난 가이드는 다음과 같다.

| 유료 제품       | 순위 수 | 검토일    | 상위 세 곳                            |
| --------------- | ------- | --------- | ------------------------------------- |
| Claude Code     | 11      | 12월 9일  | OpenCode, oh-my-pi, Kilo Code         |
| Jira            | 10      | 9월 10일  | Windshift, OpenProject, Plane         |
| Notion          | 9       | 8월 25일  | AppFlowy, AFFiNE, Outline             |
| Slack           | 8       | 9월 2일   | Mattermost, Rocket.Chat, Zulip        |
| Linear          | 8       | 9월 2일   | GitLab, OpenProject, Taiga            |
| Wispr Flow      | 8       | 9월 18일  | Handy, VoiceInk, FluidVoice           |
| Adobe Acrobat   | 5       | 12월 9일  | BentoPDF, Stirling PDF, PDF4QT        |
| Obsidian        | 6       | 12월 9일  | Zettlr, SilverBullet, Logseq          |
| 1Password       | 5       | 12월 9일  | Bitwarden, Vaultwarden, Passbolt      |
| Microsoft To Do | 7       | 11월 24일 | Super Productivity, Vikunja, OpenTodo |
| Conductor       | 13      | 11월 9일  | Orca, T3 Code, Nuphos                 |
| Arc             | 6       | 10월 27일 | Zen Browser, Floorp, Brave            |

이 밖에 Superhuman, Discord, Mailchimp, Airtable, Datadog,
Muse, Railway, Grok Bot, CapCut 가이드가 목록에 있다.

Claude Code 가이드는 11개 도구를 GitHub 별 수와
라이선스와 함께 소개한다.[^claude-guide]
OpenCode(별 23만 1,800개, MIT)가 1위이고 oh-my-pi, Kilo Code, Goose,
Codex, Pi, Cline, Aider, OpenHands, fx, jcode가 뒤를 잇는다.[^claude-guide]
가이드는 Claude Code를 떠나는 이유를 사용량 한도 공유, Claude 외 모델로의
라우팅 부재, 무료 요금제의 CLI 제외 셋으로 든다.[^claude-guide]
선택 기준은 구독 재사용, 터미널 작업 흐름, IDE 사용,
CLAUDE.md 이전, 세션 가져오기 다섯 가지 필요로 묶는다.[^claude-guide]
각 도구에 장단점이 붙고, jcode의 메모리 비교(51.3배 적다)는
자체 보고한 벤치마크라고 밝힌다.[^claude-guide]
Aider는 마지막 커밋이 201일 전이라는 표시가 붙는다.[^claude-guide]

### 프로젝트 항목에 담기는 정보

Discord 가이드에 실린 항목에는 별 수(반올림), 라이선스, 활동 신호(이번 주 활동,
마지막 커밋 날짜), 로고와 스크린샷, 카테고리와 태그,
호스팅 방식과 설치 요건, 요금 안내가 있다.[^discord-guide]
각 항목은 한 줄 “Best for” 요약 뒤에 주요 기능, 장점, 단점,
라이선스와 호스팅, 추천 대상 절로 구성된다.[^discord-guide]
추천 대상 절은 그 도구를 건너뛰어야 할 때와 대신 쓸 도구를 함께 적고
일부는 1인칭으로 쓰였다.[^discord-guide]
가이드 끝에는 순위에 오르지 않은 17개 항목이 짧은 설명, 별 수,
라이선스와 함께 “전체 디렉터리”로 붙는다.[^discord-guide]

### 추천과 광고의 구조

추천 목록에는 광고 칸 다섯 곳(Tuff, Windshift, Jade Hosting,
Hi.Events, Rakazo)과 편집 선정 열네 곳(Paperclip,
Buzz, OpenClaw, Hermes Agent, n8n 등)이 함께 놓인다.
홈 화면에는 “Advertise your product” 후원 카드가 사이트 전반에 노출된다.
사이트는 프로젝트의 무료 등록을 받고,
광고와 추천 노출은 유료 요금제로 판다.[^submit]
유료 요금제는 7일(Pro), 30일(Sponsored),
90일(Ultra) 단위의 일회성 결제이고 갱신되지 않는다.[^terms]
결제 대행은 Dodo Payments가 맡는다.[^terms]
광고 페이지는 홈 화면, 항목 페이지,
대안 가이드에 광고를 낸다고 안내한다.[^advertise]

### 방문 규모

통계 페이지에 따르면 최근 30일 방문자는 25만 2,568명이고
4월 28일 이후 누적 방문은 73만 274회다.[^stats]
국가별로는 인도 3만 7,758명, 미국 2만 7,855명,
싱가포르 1만 3,248명, 독일 1만 952명, 브라질 8,850명 순이다.[^stats]
유입 경로는 Google 62%, DuckDuckGo 4%, Brave Search 3%, Bing 2%다.[^stats]
데이터는 사이트가 공개한 Umami 대시보드에서 읽어 오며
분 단위로 갱신된다.[^stats]

## 분석

### 가격표에서 거꾸로 만든 색인

이 디렉터리의 기본 단위는 프로젝트가 아니라 유료 제품이다.
검색창의 예시가 Notion과 Slack이고
가이드의 제목이 제품 이름인 것에서 이 구조가 드러난다.
사용자는 “무엇을 쓰고 있나”에서 출발하고,
사이트는 그 제품을 떠난 사람에게 후보를 내민다.
Claude Code 가이드는 이 구조를 잘 보여 준다.
떠나는 이유를 사용량 한도, 모델 선택 폭,
요금제 제한으로 먼저 정리하고 그다음에 도구를 놓는다.[^claude-guide]

### 별 수는 순위의 기준이 아니다

Claude Code 가이드의 순위는 별 수 순서와 다르다.
별이 가장 많은 도구는 1위 OpenCode이지만,
2위 oh-my-pi의 별 4만 700개는 11개 중 여덟 번째로 많다.[^claude-guide]
별 13만 7,600개의 Codex는 5위이고 4,200개의 fx는 10위다.[^claude-guide]
Discord 가이드도 별이 가장 많은 Zulip이 10위라고
밝혀 순위가 지표가 아니라 편집 판단임을 드러낸다.[^discord-guide]
홈 화면은 서로 다른 세 가지 신호를 나란히 둔다.
편집 순위, 최근 7일 별 증가량(이번 주 급상승), 누적 별 수(인기)가 그것이다.
이번 주 급상승 1위 Orca는 7일 동안 별이 1만 7,852개 늘었고,
누적 별 수 상위에는 Godot Engine, Immich, Supabase가 올라 있다.

### 검토일을 다는 방식으로 신선도를 보인다

가이드마다 검토일이 붙고, Claude Code 가이드에는
확인일(11월 16일)도 따로 있다.[^claude-guide]
도구 소개에는 마지막 커밋 시점 같은 활동 신호가 같이
실린다.[^claude-guide][^discord-guide]
Claude Code, Adobe Acrobat, Obsidian,
1Password 가이드는 홈 화면 기준 12월 9일에 검토됐다.
이 사이트에서 목록은 한 번 쓰고
끝나는 글이 아니라 날짜를 달고 다시 손보는 문서다.

## 비평

### 순위의 근거가 공개되어 있지 않다

사이트는 대안을 “손으로 고른” 것이라고 소개하지만
순위를 매기는 기준표는 공개하지 않는다.
Claude Code 가이드는 목록을 “편집 순위(editorial ranking)”라 부르면서 점수
기준을 적지 않고, 선택의 길잡이만 다섯 가지 필요로 갈라 놓는다.[^claude-guide]
Discord 가이드도 필자의 비교에서 나온 선정이라고
말할 뿐 공식 방법은 설명하지 않는다.[^discord-guide]
별 수와 다르게 매긴 순위가 옳은지 판단하려면 독자가
항목의 장단점 서술을 직접 읽어야 한다.

### 광고 칸과 추천 순위가 한 화면에서 겹친다

홈 화면의 Jira 가이드는 1위로 Windshift(별 545개)를 올리고
2위 OpenProject(별 1만 8,078개), 3위 Plane(별 6만 3,901개)을 뒤에 둔다.
Windshift는 같은 홈 화면의 추천 목록에서 “Sponsored” 표시가 붙은 광고
칸에도 Jira 대안으로 올라 있다.
순위가 별 수와 다르다는 점은 이 사이트의 순위가 편집 판단이라는
설명과 맞지만, 별이 가장 적은 광고주가 1위라는
사실은 독자가 순위를 읽을 때 같이 알아야 할 정보다.
반대 사례도 있다.
광고 칸의 Tuff는 Linear 대안으로 올라 있지만 같은 화면의
Linear 가이드 상위 세 곳(GitLab, OpenProject, Taiga)에는 들지 않는다.
광고주와 1위가 겹친다는 사실만으로 순위가
광고에 영향을 받았다고 단정할 수는 없다.
다만 이용약관은 회사가 등록을 수정, 거절,
삭제할 재량을 가진다고만 정하고 편집의 독립성에 관한 문장은 없다.[^terms]
Discord 가이드에는 후원 블록에 Jade Hosting, Rakazo,
Windshift가 들어가고, “Deploy on Hostinger” 버튼과
외부 링크에는 제휴 및 추적 매개변수가 붙는다.[^discord-guide]
광고가 순위에 관여하는지 여부를 설명하는 문장이
어디에도 없어 독자가 이를 직접 가늠해야 한다.
Windshift의 창업자도 광고 페이지에서 “요즘은 쏟아지는
소프트웨어 사이에서 눈에 띄기 어렵다”고 말한다.[^advertise]

### “대안”의 범위가 넓어서 목록의 성격이 흐려진다

카테고리 수치에서 가장 큰 두 카테고리는 프로젝트의 약 47%와 약 39%를 차지한다.
홈 화면의 인기 목록에는 대안 대상을 적은 항목과 적지 않은 항목이 섞여 있다.
Rust와 Angular에는 대안 대상 대신 “In Web
Development” 같은 카테고리만 적혀 있다.
대안 대상을 적은 항목에도 종류가 다른 짝이 있다.
FastAPI는 AWS API Gateway의 대안으로, RuView는 AWS IoT의 대안으로,
Neovim은 Sublime Text의 대안으로 적혀 있다.
언어와 프레임워크, 관리형 클라우드 서비스, 편집기가 같은 “대안” 목록에
놓이면 “유료 소프트웨어의 대안”이라는 기대와 실제 구성 사이에 간격이 생긴다.
인기 목록은 대안 탐색보다 오픈소스 별 순위에 가까워진다.

### 날짜와 심사 시간 표기에서 어긋나는 곳이 있다

Claude Code 가이드의 제목은 “2027년”의 대안으로 되어 있는데
검토일은 2026년 12월 9일이다.[^claude-guide]
Discord 가이드의 제목은 “2026년”이다.[^discord-guide]
제목의 연도 표기가 가이드마다 다르면 독자는 어느 시점의
정보인지 제목만으로는 알기 어렵다.
심사 시간 안내도 두 곳이 다르다.
통계 페이지는 제출을 손으로 72시간 안에 심사한다고 쓰고,[^stats]
약관은 유료 등록을 구매 후 24시간 안에 심사한다고 쓴다.[^terms]
무료와 유료의 처리 속도가 다르다는 뜻으로 읽을 수 있으나
어느 쪽인지는 명시되어 있지 않다.

## 인사이트

### 오픈소스가 눈에 띄는 일도 사고파는 시장이 된다

이 사이트의 수입은 오픈소스를 홍보할 자리를 파는 데서 나온다.
프로젝트 등록은 무료이고, 7일, 30일,
90일짜리 노출을 유료로 판다.[^submit][^terms]
Inbox Zero와 Rakazo의 창업자는 이 사이트가
“좋은 트래픽 원천”이라고 말한다.[^advertise]
프로젝트 유지자에게는 코드를 공개하는 것만으로는 발견되지 않는다는
문제가 있고, 이 사이트는 그 문제를 상품으로 만들었다.
검색 엔진 유입이 62%인 사이트에서 노출은 곧 방문으로 이어질 수 있으므로,[^stats]
광고비를 낼 수 있는 프로젝트와 낼 수 없는 프로젝트의 발견 가능성이 갈린다.
앱 스토어와 검색 광고가 걸어온 길과 같은 방향이다.

### 대안 수요는 유료 제품의 변화에서 생긴다

Claude Code 가이드는 떠나는 이유를 사용량 한도 공유,
모델 선택 폭, 무료 요금제의 CLI 제외로 든다.[^claude-guide]
Discord 가이드는 떠나는 이유를 나이
확인과 웹 검색 색인 변경으로 설명한다.[^discord-guide]
두 가이드 모두 제품의 단점이 아니라 제품이 바꾼 조건에서 출발한다.
대안을 찾는 사람은 제품이 바뀌는 시점에 몰리므로,
이 사이트에서는 목록의 정확도만큼 갱신 속도가 중요하다.
홈 화면에서 Claude Code, Adobe Acrobat, Obsidian, 1Password 가이드의
검토일이 12월 9일에 몰려 있는 것도 이 갱신 속도의 한 표현으로 읽힌다.

### 이 목록은 출발점이고 결정은 프로젝트에서 내린다

가이드의 별 수와 순위는 후보를 좁히는 데 쓰고,
도입 여부는 프로젝트 자체에서 판단해야 한다.
라이선스, 마지막 커밋 시점, 호스팅 방식과 비용은 가이드가
요약한 항목이지만 도입 전에 원 저장소에서 다시 볼 수 있다.
추천 목록의 광고 칸은 광고로 읽고, 순위는 편집 판단으로 읽으며,
이번 주 급상승은 화제의 지표로 읽는 편이 맞다.
세 신호는 서로 다른 질문에 답한다.

---

[^submit]: Open Source Alternatives, [Submit your open source project - Open Source Alternatives](https://www.opensourcealternatives.to/submit)

[^claude-guide]: Open Source Alternatives, [11 Best Open Source Claude Code Alternatives in 2027](https://www.opensourcealternatives.to/alternative-to/claude-code)

[^discord-guide]: Open Source Alternatives, [Open Source Discord Alternatives: 11 You Can Self-Host in 2026](https://www.opensourcealternatives.to/alternative-to/discord)

[^advertise]: Open Source Alternatives, [Advertise your product - Open Source Alternatives](https://www.opensourcealternatives.to/advertise)

[^terms]: Open Source Alternatives, [Terms of Service - Open Source Alternatives](https://www.opensourcealternatives.to/terms)

[^stats]: Open Source Alternatives, [Stats](https://www.opensourcealternatives.to/stats)
