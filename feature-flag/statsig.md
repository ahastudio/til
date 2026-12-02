# Statsig 실험·피처 플래그 플랫폼

<https://www.statsig.com/>

Show HN: [Show HN: Statsig – feature gates, dynamic config, experiments and more for devs](https://news.ycombinator.com/item?id=26629429) (13점, 1개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=48028790> (10점, 2개 댓글)

## 목차

- [소개](#소개)
- [OpenAI에서 Amplitude로](#openai에서-amplitude로)
  - [한눈에 보는 연표](#한눈에-보는-연표)
  - [2025년 9월 OpenAI의 인수 발표](#2025년-9월-openai의-인수-발표)
  - [발표 당일 HN의 반응](#발표-당일-hn의-반응)
  - [2026년 5월 Amplitude로의 이전](#2026년-5월-amplitude로의-이전)
  - [같은 사건을 부르는 이름](#같은-사건을-부르는-이름)
  - [두 발표의 비교](#두-발표의-비교)
  - [인계 0단계와 1단계 계획](#인계-0단계와-1단계-계획)
  - [통합 약속과 현재 상태](#통합-약속과-현재-상태)
  - [해석이 갈리는 지점](#해석이-갈리는-지점)
  - [인계 이후의 제품 업데이트](#인계-이후의-제품-업데이트)
- [주요 기능](#주요-기능)
- [가격과 사용](#가격과-사용)
- [고객 성과 지표](#고객-성과-지표)
- [Feature Flag와 Feature Gate](#feature-flag와-feature-gate)
  - [Feature Gate라는 이름](#feature-gate라는-이름)
  - [용어 정리](#용어-정리)
  - [플래그의 네 가지 용도](#플래그의-네-가지-용도)
  - [Gate와 Dynamic Config와 Experiment](#gate와-dynamic-config와-experiment)
  - [게이트 하나의 구성 요소](#게이트-하나의-구성-요소)
  - [플래그의 비용](#플래그의-비용)
- [Feature Gate는 이렇게 동작한다](#feature-gate는-이렇게-동작한다)
  - [평가는 결정론적이고 네트워크를 타지 않는다](#평가는-결정론적이고-네트워크를-타지-않는다)
  - [클라이언트 SDK와 서버 SDK는 평가 위치가 다르다](#클라이언트-sdk와-서버-sdk는-평가-위치가-다르다)
  - [클라이언트 초기화 전략이 첫 화면을 좌우한다](#클라이언트-초기화-전략이-첫-화면을-좌우한다)
- [시작하기: 게이트 하나를 코드까지 연결하기](#시작하기-게이트-하나를-코드까지-연결하기)
  - [콘솔에서 게이트를 만든다](#콘솔에서-게이트를-만든다)
  - [클라이언트 코드 (TypeScript와 React)](#클라이언트-코드-typescript와-react)
  - [서버 코드의 공통 구조](#서버-코드의-공통-구조)
  - [Node.js (Express)](#nodejs-express)
  - [Python (FastAPI)](#python-fastapi)
  - [Java (Spring Boot)](#java-spring-boot)
  - [테스트에서는 값을 고정한다](#테스트에서는-값을-고정한다)
- [서버 SDK에서 값이 바뀌는 시점](#서버-sdk에서-값이-바뀌는-시점)
  - [서버 SDK는 규칙을 내려받아 로컬에서 평가한다](#서버-sdk는-규칙을-내려받아-로컬에서-평가한다)
  - [변경이 서버 메모리에 닿기까지](#변경이-서버-메모리에-닿기까지)
  - [더 빠르게 받는 방법: 스트리밍과 Forward Proxy](#더-빠르게-받는-방법-스트리밍과-forward-proxy)
  - [인스턴스마다 다른 시점에 바뀐다](#인스턴스마다-다른-시점에-바뀐다)
  - [서버가 아직 규칙을 모를 때](#서버가-아직-규칙을-모를-때)
  - [운영 중 Statsig에 장애가 나면](#운영-중-statsig에-장애가-나면)
  - [프로세스를 나누는 서버](#프로세스를-나누는-서버)
  - [클라이언트로 값을 넘길 때](#클라이언트로-값을-넘길-때)
  - [이벤트는 다른 속도로 간다](#이벤트는-다른-속도로-간다)
  - [값이 바뀌는 시점 한눈에 보기](#값이-바뀌는-시점-한눈에-보기)
- [게이트 운영하기](#게이트-운영하기)
  - [점진적 출시와 kill switch](#점진적-출시와-kill-switch)
  - [환경과 정리](#환경과-정리)
- [다음 단계: 설정, 실험, 레이어](#다음-단계-설정-실험-레이어)
- [다른 제품은 언제 쓰나](#다른-제품은-언제-쓰나)
- [Sentry를 대신할 수 있는가](#sentry를-대신할-수-있는가)
  - [기능별 판정](#기능별-판정)
  - [OpenTelemetry 지원](#opentelemetry-지원)
  - [비용: 무료로 어디까지 쓸 수 있는가](#비용-무료로-어디까지-쓸-수-있는가)
  - [Sentry를 대체하기 전의 점검 항목](#sentry를-대체하기-전의-점검-항목)
- [트레이드오프와 함정](#트레이드오프와-함정)
- [도입 체크리스트](#도입-체크리스트)
- [분석](#분석)
  - [이 홈페이지의 핵심 메시지는 “도구 통합이 곧 속도다”라는 등식이다](#이-홈페이지의-핵심-메시지는-도구-통합이-곧-속도다라는-등식이다)
  - [인프라 수치는 신뢰가 아니라 규모의 증거로 배치되어 있다](#인프라-수치는-신뢰가-아니라-규모의-증거로-배치되어-있다)
  - [피처 플래그를 독립 제품이 아니라 진입점으로 배치한 전략](#피처-플래그를-독립-제품이-아니라-진입점으로-배치한-전략)
  - [Gate라는 이름은 제품의 계보를 드러낸다](#gate라는-이름은-제품의-계보를-드러낸다)
  - [서버 SDK의 설계는 최신성보다 가용성을 택한다](#서버-sdk의-설계는-최신성보다-가용성을-택한다)
- [비평](#비평)
  - [성과 배수는 출처와 기준선을 숨긴 채 제시된다](#성과-배수는-출처와-기준선을-숨긴-채-제시된다)
  - [8개 기능의 통합은 강점이자 잠금(lock-in)의 다른 이름이다](#8개-기능의-통합은-강점이자-잠금lock-in의-다른-이름이다)
  - [홈페이지는 “왜 통합이어야 하는가”를 끝내 논증하지 않는다](#홈페이지는-왜-통합이어야-하는가를-끝내-논증하지-않는다)
  - [홈페이지는 소유 구조가 두 번 바뀐 사실을 한 줄로만 말한다](#홈페이지는-소유-구조가-두-번-바뀐-사실을-한-줄로만-말한다)
  - [실시간이라는 표현에 반영 지연의 수치가 없다](#실시간이라는-표현에-반영-지연의-수치가-없다)
  - [서버 SDK의 문서와 패키지가 어긋나는 곳이 많다](#서버-sdk의-문서와-패키지가-어긋나는-곳이-많다)
- [인사이트](#인사이트)
  - [실험 플랫폼의 통합은 “데이터 중력”이 만드는 필연적 수렴이다](#실험-플랫폼의-통합은-데이터-중력이-만드는-필연적-수렴이다)
  - [“실험 속도”라는 지표는 측정 가능성이 만든 대리 목표다](#실험-속도라는-지표는-측정-가능성이-만든-대리-목표다)
  - [피처 플래그를 “공짜 입구”로 두는 전략은 메트칼프의 법칙을 노린다](#피처-플래그를-공짜-입구로-두는-전략은-메트칼프의-법칙을-노린다)
  - [제품과 팀이 갈라지면 남는 것은 계약과 이식성이다](#제품과-팀이-갈라지면-남는-것은-계약과-이식성이다)
  - [인수 발표의 약속은 소유자가 바뀌어도 이어지는 약속이 아니다](#인수-발표의-약속은-소유자가-바뀌어도-이어지는-약속이-아니다)
  - [kill switch의 속도는 동기화 방식이 정한다](#kill-switch의-속도는-동기화-방식이-정한다)

## 소개

Statsig는 스스로를 “modern product development platform”으로 소개하는 SaaS다.
피처부터 AI 기반 경험까지, 각 릴리스가 고객에게 어떻게 도달하는지를
테스트하는 것을 핵심 가치로 내세운다.
전통적으로 서로 다른 도구로 나뉘어 있던 실험(experimentation),
피처 관리(feature management), 제품 분석(product analytics)을
하나의 플랫폼으로 통합한 점이 특징이다.

홈페이지는 제품의 규모를 수치로 강조한다.
하루 1조(1+ trillion) 건 이상의 이벤트를 처리하고,
월간 고유 실험 대상자(unique monthly experiment subjects)는
25억(2.5 billion) 명,
API와 콘솔의 가동률은 99.99%, 초기화 이후 평가 지연은 1ms 미만이라고 밝힌다.
고객 사례로 Brex, Ancestry, Notion, Lime 네 곳의 수치를 내걸고,
후기에는 OpenAI의 ChatGPT 엔지니어링 관리자 등 마흔 건 가까운 말을 싣는다.

가격은 “업계에서
가장 관대한 무료 티어 또는 확장 가능한 엔터프라이즈 가격”이라고만
표현하며, 홈페이지에 구체적인 금액은 드러내지 않는다.
금액은 가격 페이지에 있다(아래 절).

이 제품의 소유자는 2025년과 2026년에 두 번 바뀌었다.
2025년 9월 OpenAI가 인수를 발표했고 2026년 5월 제품과 브랜드와 고객이
Amplitude로 넘어갔으며 원래 팀은 OpenAI에
남았다.[^oai][^amplitude-blog][^openai-blog]
경위는 [OpenAI에서 Amplitude로](#openai에서-amplitude로)에 따로 정리했다.

## OpenAI에서 Amplitude로

홈페이지 맨 위 띠는 Statsig가 Amplitude 가족의 일부라고 알린다.
이 한 줄 뒤에 소유자 교체가 두 번 있었다.
2025년 9월에 OpenAI가 Statsig를 인수한다고 발표했고, 2026년 5월에 제품과
브랜드와 고객이 Amplitude로 넘어갔다.
원래 팀은 OpenAI에 남았다.[^openai-blog]

### 한눈에 보는 연표

| 시점             | 일어난 일                                                                                                             |
| ---------------- | --------------------------------------------------------------------------------------------------------------------- |
| 2021년 2월       | Statsig 창업. 3월 29일에 첫 Show HN을 올렸다[^openai-blog][^vijayer]                                                  |
| 2022년           | 시리즈 B 4,300만 달러를 Sequoia 주도로 모았다. 당시 직원은 31명이었다[^geekwire]                                      |
| 2025년 5월       | 마지막 투자 라운드. 평가액이 11억 달러였다[^geekwire]                                                                 |
| 2025년 9월 2일   | OpenAI가 Statsig 인수를 발표했다. 금액은 11억 달러이고 전액 주식이다[^oai][^tc]                                       |
| 2026년 5월 5일   | Amplitude가 Statsig의 브랜드와 고객을 넘겨받는다고 발표했다. 원래 팀은 OpenAI에 남았다[^amplitude-blog][^openai-blog] |
| 2026년 5월 8일   | MarTech 보도를 옮긴 ORM 글이 고객이 걱정할 점을 정리했다[^orm]                                                        |
| 2026년 6월 17일  | Amplitude의 Statsig 책임자가 0단계 결산과 1단계 계획을 공개했다[^phase1]                                              |
| 2026년 10월 7일  | Statsig MCP v3를 냈다[^blog-index]                                                                                    |
| 2026년 11월 17일 | Agent Experimentation을 모두에게 열었고 Statbot의 전면 제공을 예고했다[^agentexp][^color-nov]                         |

### 2025년 9월 OpenAI의 인수 발표

2025년 9월 2일 OpenAI는 Statsig를 인수한다고 밝히면서 창업자 Vijaye Raji를 새
직책인 CTO of Applications에 임명한다고 알렸다.[^oai]
Raji는 8월 18일에 CEO of Applications로 일을 시작한 Fidji Simo에게
보고한다.[^verge]
맡는 일은 ChatGPT와 Codex의 제품 엔지니어링 총괄이고, 인프라와 Integrity 같은
핵심 시스템과 제품군이 여기에 든다.[^oai]

OpenAI 대변인은 TechCrunch에 금액이 11억 달러이고 전액 주식이라고 말했다.[^tc]
TechCrunch는 이를 OpenAI의 가장 큰 인수 가운데 하나로 쓰면서 당시 OpenAI의
평가액 3,000억 달러를 함께 적는다.[^tc]
GeekWire는 이 금액이 그해 5월 마지막 투자 라운드의 Statsig 평가액과 같아서
프리미엄이 없다고 지적하고, 이를 투자자들이 OpenAI 주식의 장기 성장을 기대한다는
신호로 읽는다.[^geekwire]
GeekWire는 이 인수가 기술 리더로서 창업자를 영입하는 일에 가깝다고도
쓴다.[^geekwire]
초기 투자자 Madrona의 Soma Somasegar는 Statsig가 독립 회사로 남아도 더 큰 가치를
만들 수 있었다고 말하면서도 결과에 크게 기뻐했다고 GeekWire에 밝혔다.[^geekwire]

OpenAI가 드는 이유는 두 가지다.
Statsig는 이미 OpenAI를 포함한 고객이 쓰는 실험 플랫폼이고, 사내로 들이면
Applications 조직 전체의 실험을 빠르게 할 수 있다는 것이다.[^oai]
같은 날 OpenAI는 경영진도 바꿨다.
Srinivas Narayanan은 CTO of B2B Applications가 되어 COO Brad Lightcap에게
보고하고, Kevin Weil은 새 조직 OpenAI for Science의 VP가 되었다.[^tc][^verge]

고객에게 한 약속은 OpenAI의 글과 Statsig의 글에 모두 있다.
인수가 끝나면 Statsig 직원은 OpenAI 직원이 되지만 제품은 시애틀 사무실에서
독립적으로 고객을 맡는다는 것이다.[^oai]
앞으로의 통합은 신중하게 접근하겠다고도 했다.[^oai]
Statsig의 글은 기존 고객에게 서비스를 계속 제공하고 핵심 제품에 계속 투자하며
고객이 최우선이라고 썼다.[^openai-blog]
인수는 규제 승인을 조건으로 했다.[^oai]
당시 Statsig는 직원 155명에 누적 투자 1억 5,300만 달러 이상이었고 2026년 초에
200명 가까이로 늘릴 계획이었다.[^geekwire]

### 발표 당일 HN의 반응

OpenAI의 발표 글은 HN에서 176점과 81개 댓글을 받았다.[^hn25-thread]
댓글은 제품의 앞날을 두고 갈렸다.

bertil은 핵심 인력이 다른 제품을 이끌러 가고 OpenAI가 내부용으로 샀으므로 외부
제품은 maintenance mode로 갈 것이라고 내다봤다.[^hn25-bertil]
_2d30은 현재 고객에게 행운을 빈다는 한 줄을 남겼다.[^hn25-2d30]
반대편에서 chambers는 Statsig가 Optimizely 같은 경쟁 제품보다 낫다고 평가하면서,
실험 제품은 시장이 작고 까다로워 독립 회사로 크기 어렵고 제품 분석 시장도
포화라서 인수가 옳은 선택이라고 썼다.[^hn25-chambers]
chambers가 비교 대상으로 든 회사가 Amplitude였고 그 시가총액을 14억 달러로
적었다.[^hn25-chambers]
그 회사가 8개월 뒤에 이 제품을 넘겨받았다.

navs는 LaunchDarkly의 대안으로 Statsig를 두 회사에 도입해 둘 다 만족했다며, 또
다른 큰 고객인 Anthropic이 이 인수를 어떻게 받아들일지 궁금하다고
썼다.[^hn25-navs]
경쟁 AI 회사가 벤더의 주인이 된 상황에서 고객이 가질 법한 걱정이 이 댓글에
드러난다.
이는 이 문서의 해석이다.

bertil의 예측은 OpenAI 안에서 외부 제품이 유지되는 구조를 가정했는데, 실제로는
제품 자체가 다른 회사로 넘어갔다.
이 사실은 예측을 검증하지도 반박하지도 않는다.
가정한 구조가 8개월 만에 바뀌었다는 점만 보여 준다.
이는 이 문서의 해석이다.

### 2026년 5월 Amplitude로의 이전

2026년 5월 5일 Amplitude의 CEO Spenser Skates는 Statsig와 전략적 파트너십을
맺는다고 발표했다.[^amplitude-blog]
핵심 문장은 세 가지다.
Amplitude가 Statsig의 브랜드와 고객을 맡는다.
클라우드와 데이터 웨어하우스에 걸친 현재 플랫폼을 기존 고객 지원까지 포함해
유지하고 발전시킨다.
앞으로 두 플랫폼을 더 통합한 로드맵을 만든다.[^amplitude-blog]
전환기에는 OpenAI에 있는 Statsig 팀과 가깝게 협력한다고 한다.[^amplitude-blog]

Skates가 드는 이유는 AI가 코드를 만드는 장벽을 낮췄는데도 그 코드를 배포 전에
평가하고 배포 후에 추적하고 언제 되돌릴지 정하는 일이 병목으로 남았다는
것이다.[^amplitude-blog]
AI 빌더가 코드를 만드는 속도가 그 효과를 이해하는 속도를 앞선다는
진단이다.[^amplitude-blog]
Amplitude는 2012년부터 제품 분석을, Statsig는 5년 동안 실험과 피처 관리를 만들어
왔으므로 둘을 합쳐 이 병목을 푼다는 논리다.[^amplitude-blog]

Amplitude가 연 안내 페이지는 기존 고객에게 제품과 기술 문의는 지금의 Statsig
지원 채널을 계속 쓰라고 알린다.[^amp-statsig-page]
발표문에는 거래 금액이나 조건, 넘어가는 인원이 없다.[^amplitude-blog]
HN의 발표 글 스레드는 10점에 댓글 2개로 작다.
dantihanyi는 OpenAI가 지난 9월에 11억 달러로 인수했다는 보도를
링크했고,[^dantihanyi] akikisai는 이 파트너십이 제품 분석 시장을 통합으로 이끌지
새 기회를 만들지 물었다.[^akikisai]

### 같은 사건을 부르는 이름

같은 5월의 사건을 글마다 다르게 부른다.

| 부르는 쪽                       | 부르는 말                                                                                                                      |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Amplitude CEO의 글              | 전략적 파트너십. Amplitude가 브랜드와 고객을 맡는다[^amplitude-blog]                                                           |
| Statsig 블로그의 머리말         | Amplitude가 5월 5일에 Statsig를 인수했다. 원래 팀은 OpenAI에 남고 제품과 브랜드와 고객은 Amplitude 가족이 되었다[^openai-blog] |
| HN에 따로 올라온 안내 페이지 글 | 제목이 OpenAI가 Statsig를 Amplitude에 판다는 문장이다[^hn26-sells]                                                             |
| ORM의 보도                      | 파트너십이라고 소개하되 OpenAI가 원래 팀을 보유한다는 점을 앞세운다[^orm]                                                      |

파트너십, 인수, 매각으로 이름은 갈리지만 가리키는 내용은 같다.
제품과 브랜드와 고객은 Amplitude로, 사람은 OpenAI에
남는다.[^amplitude-blog][^openai-blog]
인용한 글 어디에도 거래의 법적 구조는 적혀 있지 않다.

### 두 발표의 비교

| 항목           | 2025년 9월, OpenAI 발표                                        | 2026년 5월, Amplitude 발표                                                              |
| -------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| 넘어가는 것    | Statsig 회사와 직원. 창업자는 CTO of Applications가 된다[^oai] | Statsig의 브랜드와 고객. 현재 플랫폼은 Amplitude가 유지하고 발전시킨다[^amplitude-blog] |
| 사람           | 직원이 OpenAI 직원이 된다[^oai]                                | 원래 팀은 OpenAI에 남고 Amplitude 소속 약 50명이 제품을 맡는다[^openai-blog][^phase1]   |
| 운영 방식      | 시애틀 사무실에서 독립적으로 고객을 맡는다[^oai]               | Amplitude가 맡고 기존 Statsig 지원 채널을 계속 쓴다[^amplitude-blog][^amp-statsig-page] |
| 통합에 대한 말 | 앞으로의 통합은 신중하게 접근한다[^oai]                        | 두 플랫폼을 더 통합한 로드맵을 만든다[^amplitude-blog]                                  |
| 금액           | 11억 달러, 전액 주식[^tc]                                      | 발표문에 없다[^amplitude-blog]                                                          |
| 이유           | 이미 OpenAI가 쓰는 도구이고 사내 실험을 빠르게 한다[^oai]      | AI가 만든 코드의 효과를 평가하고 추적하는 병목을 푼다[^amplitude-blog]                  |

### 인계 0단계와 1단계 계획

Amplitude의 제품 관리 담당 부사장 Chris Yu는 6월 17일 글에서 Amplitude 소속 약
50명이 Statsig 플랫폼을 유지하고 고객을 지원하고 앞날을 계획한다고
썼다.[^phase1]
이 팀의 핵심 리더는 네 명이다.[^phase1]

- Curtis Liu는 Amplitude의 공동 창업자이자 CTO다.
- Larry Xu는 Amplitude 엔지니어링 시니어 디렉터로 실험, 세션 리플레이, SDK 팀을
  이끌었다.
- Eric Metelka는 Amplitude 실험 담당 디렉터이고 이전에 Eppo의 제품 총괄이었다.
- Vivian Magida는 Amplitude 글로벌 솔루션 아키텍트이고 이전에 Peacock의 제품 실험
  디렉터였다.

처음 여섯 주(Phase 0)는 배우면서 계속 내놓는 데 썼다.
원래 팀이 플랫폼과 코드베이스와 운영과 로드맵을 설명해 주었고, 몇 년 된 문서를
뒤져서까지 질문에 답했다고 한다.[^phase1]
고객과의 대화에서는 지금의 Statsig를 좋아하고 사라지기를 바라지 않는다는 말을
들었다고 쓴다.[^phase1]
이 기간에 MCP 버전 이력 도구 같은 고객 요청을 처리하고 버그를 고쳤다.[^phase1]
Statsig 제품 업데이트 목록의 6월 항목에 Version History Tools in MCP가
있다.[^updates]

1단계(Phase 1)의 우선순위는 세 가지다.
아래 표는 6월 글의 약속과 이후 공개된 항목을 나란히 놓은 것이다.

| 우선순위           | 6월 글의 약속                                                                                                            | 이후 공개된 항목                                                                                                                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 제어와 거버넌스    | MCP 거버넌스는 이미 공개했고 더 세분화된 권한과 API 제어를 넓히며 실험용 release pipelines를 한 달 반 안에 낸다[^phase1] | 9월에 MCP용 셀프서브 RBAC와 엔티티 단위 권한, 10월에 MCP용 Enterprise Auth가 나왔고[^updates] 11월 글은 MCP 읽기와 쓰기 권한을 프로젝트, 역할, 사용자 단위로 끄는 두 겹의 통제를 설명한다[^color-nov] |
| AI 중심 워크플로   | Evals와 LLM traces를 몇 달 안에 GA로, 그다음 AI 실험 보고서[^phase1]                                                     | 10월에 AI-Powered Experiment Reports가 나왔고[^updates] 11월 17일에 AI configs, 오프라인과 온라인 evals, 실험을 묶은 Agent Experimentation을 모두에게 열었다[^agentexp]                               |
| 플랫폼 규모와 성능 | Amplitude의 데이터 파이프라인 성능을 Statsig에 가져온다[^phase1]                                                         | 6월 글은 수치를 싣지 않았다[^phase1]                                                                                                                                                                  |

6월 글은 통계 엔진과 warehouse native를 Statsig를 유일하게 만드는 두 기둥이라고
부르며 더 강하게 만들겠다고 한다.[^phase1]
요청받은 것을 만드는 Statsig의 방식도 유지한다고 약속한다.[^phase1]
글의 끝에서 그리는 모습은 게이트에 가드레일이 붙어 나가고 결제 전환이 4%
떨어지면 자동으로 되돌리며 “1만 번 실행됐다” 대신 “3,200명이 영향을 받았다”고
알려 주는 흐름이다.[^phase1]

### 통합 약속과 현재 상태

6월 글은 앞으로 4개월 안에 두 제품을 데이터 계층에서 잇겠다고 했다.
Amplitude의 이벤트와 코호트를 Statsig 안에서 쓰고 Statsig 실험 결과가 Amplitude
안에 나타나게 해서, 3분기 말까지 두 제품의 고객이 하나를 고르지 않고 함께 쓸 수
있게 한다는 것이다.[^phase1]
그다음 단계(Phase 2)의 목표는 전체 상호 운용이고, 하나의 워크플로 안에서
안전하게 내놓고 시험하고 고침을 증명하는 것이다.[^phase1]

2026년 12월 2일 기준으로 Statsig 문서의 Amplitude 페이지는 연동을 다섯 가지로
나눈다.[^amp-docs]

| 연동                                | 방향                    | 옮기는 것                                  | 상태         |
| ----------------------------------- | ----------------------- | ------------------------------------------ | ------------ |
| Amplitude Native                    | Statsig에서 Amplitude로 | 노출과 사용자 정의 이벤트                  | early access |
| Amplitude events as a metric source | Amplitude에서 Statsig로 | Amplitude 이벤트를 Statsig 지표의 기반으로 | early access |
| Amplitude Experiment                | Amplitude에서 Statsig로 | Amplitude의 웹 실험과 피처 실험 정의       | early access |
| Amplitude cohort sync               | Amplitude에서 Statsig로 | 코호트를 ID 목록 세그먼트로                | GA           |
| Amplitude event streaming           | 양방향                  | 이벤트                                     | legacy       |

같은 페이지가 붙이는 조건이 있다.
Amplitude Native와 지표 소스와 Amplitude Experiment 연동은 모든 계정에 열려 있지
않아서 Statsig나 Amplitude의 계정 담당자에게 접근을 요청해야 한다.[^amp-docs]
Amplitude Native와 지표 소스와 Amplitude 대시보드의 Statsig 결과 카드는 두
조직을 일대일로 잇는 설정이 먼저 필요하다.[^amp-docs]
Amplitude Native와 지표 소스는 미국 데이터 센터의 프로젝트만 지원하고 EU 조직은
event streaming을 쓴다.[^amp-docs]
전달된 이벤트는 Amplitude가 받은 뒤 지울 수 없고 과거 데이터를 채우는 기능도
없어서 테스트 프로젝트에 먼저 연결하라고 안내한다.[^amp-docs]

약속한 두 방향을 이 표에 맞춰 보면 Amplitude에서 Statsig로 가는 코호트는 GA이고,
이벤트를 지표로 쓰는 연동과 Statsig에서 Amplitude로 가는 노출 전달은 early
access다.
Amplitude 대시보드의 Statsig 결과 카드는 문서가 설정 조건만 말하고 상태를 적지
않는다.[^amp-docs]
Amplitude Experiment 연동이 Amplitude의 실험 정의를 Statsig로 옮기는 방향이라는
점은 두 회사의 겹치는 실험 제품이 어느 쪽으로 모일지에 대한 단서일 수 있으나,
문서는 그 의도를 말하지 않는다.
이는 이 문서의 추정이다.

### 해석이 갈리는 지점

ORM의 글은 MarTech 보도를 옮겨 세 가지 위험을 든다.
OpenAI가 Statsig를 만든 엔지니어와 제품 책임자와 통계 전문가를 계속 보유한다는
점, Amplitude가 가격과 로드맵 우선순위와 데이터 구조를 바꾸면 고객이
불확실해진다는 점, Amplitude의 기존 실험 제품과 Statsig의 기능이 겹쳐서 한쪽이
정리될 수 있다는 점이다.[^orm]
ORM은 MarTech가 OpenAI가 인수 때는 자체 인프라 강화를 노렸고 지금은 엔터프라이즈
소프트웨어 사업이 아니라 내부 수요에 집중한다고 풀이했다고 전한다.[^orm]
경쟁사인 Optimizely CEO의 비유는 비평 절에서 다룬다.

2025년 글은 독립 운영과 신중한 통합을 약속했고 8개월 뒤 제품의 주인이 바뀌었다.
Amplitude의 글과 Statsig의 머리말 어느 쪽도 OpenAI가 제품을 넘긴 이유를 설명하지
않는다.[^amplitude-blog][^openai-blog]
이유를 말하는 것은 MarTech의 풀이를 전한 ORM의 글뿐이고, 그 풀이에는 당사자의
직접 발언이 없다.[^orm]

### 인계 이후의 제품 업데이트

Statsig 제품 업데이트 목록은 2025년 7월부터 2026년 3월까지 매달 항목이 있고
4월과 5월 항목이 없으며 6월부터 다시 이어진다.[^updates]
6월 항목에는 Amplitude의 글이 인계 기간에 처리했다고 말한 MCP 버전 이력 도구가
있다.[^updates][^phase1]
8월 11일의 PM 좌담 글은 Statsig + Amplitude의 PM 세 명이 나온다고 소개하고, 11월
글들의 필자 직함도 Statsig + Amplitude로
적힌다.[^blog-index][^color-nov][^agentexp]
목록에 항목이 없는 달이 있다는 사실만으로 개발이 멈췄다고 말할 수는 없다.
이는 이 문서의 해석이다.
Statsig 블로그에는 이후에도 10월 7일 MCP v3 같은 글이 계속
올라온다.[^blog-index]

Amplitude 쪽 제품 구성은 [Amplitude](../data/amplitude.md) 문서에 정리했다.

## 주요 기능

| 기능                  | 설명                             |
| --------------------- | -------------------------------- |
| Experimentation       | 고급 통계 분석 기반 A/B 테스트   |
| Feature Management    | 통제된 릴리스를 위한 피처 플래그 |
| Product Analytics     | 사용자 행동 추적 및 인사이트     |
| Session Replay        | 사용자 상호작용 시각화           |
| Web Analytics         | 웹사이트 성능 지표               |
| Infra Analytics       | 인프라 모니터링                  |
| Marketing Experiments | 전환(conversion) 테스트 도구     |
| Warehouse Native      | 데이터 웨어하우스 통합           |

피처 플래그는 이 묶음의 한 축이다.
Statsig에서 피처 플래그는 단순한 온/오프 토글이 아니라,
같은 시스템 안에서 곧바로 실험과 분석으로 이어지는 진입점으로 설계되어 있다.
플래그로 기능을 일부 사용자에게만 노출하고,
그 노출을 곧 실험 그룹으로 삼아 통계 분석을 돌리고,
제품 분석으로 영향을 측정하는 흐름이 하나의 플랫폼 안에서 닫힌다.

Warehouse Native 모드는 고객의 데이터 웨어하우스 위에서
직접 동작하는 배포 형태로,
이벤트 데이터를 Statsig로 복제하지 않고 고객 인프라 안에 두려는 조직을 겨냥한다.

## 가격과 사용

가격 페이지는 세 단계를 보여 준다.
Developer는 무료이고 신용카드가 필요 없다.
월 200만 이벤트, 무제한 플래그와 설정 확인,
월 5만 개 세션 리플레이, 무제한 좌석, 1년 분석 보존이 들어 있다.
Pro는 월 150달러이고 이벤트 500만 개를 포함하며 그 뒤에는 1,000개당 0.05달러다.
세션 리플레이 월 10만 개, 고급 실험과 고급 제품 분석, 무제한 분석 보존,
변경 검토와 승인, API 제어가 더해진다.
Enterprise는 맞춤 계약이고 웨어하우스 네이티브 배포,
외부 전송 통합, 웨어하우스 가져오기,
SSO와 역할 기반 접근 제어, 우선 지원, HIPAA 적격(BAA 필요)이 더해진다.
페이지는 고객의 90%가 무료로 쓴다고 밝힌다.[^pricing]

가격 페이지는 실험에서 쓰는 통계 기법도 목록으로 보여 준다.
베이지안과 빈도주의 분석, CUPED, 본페로니 보정, 윈저화, 벤자미니-호크버그 절차,
이질적 효과의 자동 탐지, 실험 간 상호작용 탐지,
층화 표집, 순차 검정, 스위치백 검정,
비열등성 검정이다.
홈페이지의 고급 통계 엔진이라는 말은 이 목록이 뒷받침한다.
요금제별로 어느 기법이 들어 있는지는 가격 페이지의 비교표를 따로 봐야
한다.[^pricing]
비용이 붙는 단위는 플래그 확인 횟수가 아니라 이벤트다.
자세한 계산은 아래 함정 절에 있다.[^pricing]
한 가지 눈에 띄는 점은 웨어하우스 네이티브가
모든 플랫폼에 포함된 항목으로 소개되면서
요금 비교에서는 Enterprise에만 들어 있는 것처럼 적혀 있다는 점이다.[^pricing]

## 고객 성과 지표

홈페이지는 고객 사례를 구체적 배수로 제시하고,
각 사례 페이지가 그 수치의 출처다.
사례 페이지를 열어 보면 기준선이 홈페이지가 보여 주는 것보다 구체적이다.

| 고객     | 홈페이지의 수치                            | 사례 페이지가 덧붙이는 기준선                                                   |
| -------- | ------------------------------------------ | ------------------------------------------------------------------------------- |
| Notion   | 실험 속도 30배, 기능 600개 이상            | 분기당 한 자릿수에서 수백 건으로, 활성화율 6% 증가. 이전에는 자체 도구[^notion] |
| Ancestry | 연 70건에서 600건 이상                     | 이전에는 수동 실험. 성장팀이 4명에서 25명으로 6배[^ancestry]                    |
| Brex     | 데이터 과학자 시간 50% 감소, 비용 20% 절감 | 이전에는 다른 플랫폼 사용. 실험 100건 이상[^brex]                               |
| Lime     | 환불 20% 감소, 취소 여행 5% 감소           | 이전에는 데이터 과학팀이 실험을 일일이 감독[^lime]                              |

## Feature Flag와 Feature Gate

이 장은 코드에 들어가기 전에 용어부터 정리한다.
Feature flag, feature toggle, Feature Gate가 같은 것인지, 그리고 왜 Statsig는
gate라고 부르는지를 먼저 다룬다.

### Feature Gate라는 이름

Statsig 문서는 feature flag를 코드를 다시 배포하지 않고 제품 동작을 실시간으로
바꾸는 모든 설정을 가리키는 포괄어로 쓴다.
Feature Gate와 Dynamic Config가 여기에 든다.[^ffoverview]
Feature Gate는 사용자마다 true나 false를 돌려주는 Boolean 플래그이고 가장 흔한
종류다.[^ffoverview]
문서의 소개문도 Feature Gate를 feature flag라고도 부른다고 적는다.[^ffoverview]
업계에서는 같은 것을 feature toggle이라고도 부른다.
Martin Fowler의 사이트에 실린 Pete Hodgson의 글 제목이 Feature Toggles (aka
Feature Flags)다.[^fowler]
그러므로 flag와 toggle은 업계의 일반 용어이고 gate는 Statsig 제품에서 Boolean
형태에 쓰는 이름이다.

Statsig 문서는 gate라는 이름을 고른 이유를 설명하지 않는다.
단서는 창업자 Vijaye Raji가 2021년 3월 17일에 쓴 글에 있다.
Raji는 Facebook의 내부 개발 도구 가운데 거의 모든 엔지니어가 매일 쓰는 셋을
꼽았고 그 첫째가 Gatekeeper였다.[^why-statsig]
Gatekeeper는 특정 사용자 집합에게만 보이는 기능을 만들게 해 주는
도구다.[^why-statsig]
글이 드는 쓰임은 네 가지다.[^why-statsig]

- 기능이 공개되기 전에는 dogfooder와 테스터에게만 열고, 작은 사용자군에게 넓혀
  검증한 뒤 전체에 낸다.
- 클라이언트와 서버처럼 릴리스 주기가 다른 코드는 기능을 꺼 둔 채 내보내고, 두
  버전이 호환되는 것을 확인한 뒤 켠다.
- 번역이 늦어지는 문구가 있으면 번역이 끝날 때까지 영어 사용자에게만 먼저 낸다.
- 문제가 생기면 언제든 기능을 실시간으로 끈다.

Meta의 엔지니어링 글도 같은 도구를 설명한다.
변경 상당수를 Gatekeeper 뒤에 두어 모바일과 웹의 코드 릴리스를 새 기능과 따로
내보내고, 문제가 발견되면 이전 버전으로 되돌리거나 고쳐서 앞으로 나가는 대신
gatekeeper를 끈다는 것이다.[^rapid-fb]
Statsig 창업 글은 이런 도구를 큰 회사만 쓰게 두지 말고 개발자와 데이터 과학자와
PM 모두에게 열겠다는 것을 동기로 밝힌다.[^why-statsig]

Statsig 문서가 이름의 유래를 Gatekeeper라고 밝힌 것은 아니다.
같은 창업자가 같은 기능(사용자 집합에게만 보이게 하는 것)을 같은 사용법(끄면
되돌릴 필요가 없다)으로 설명한다는 점이 겹쳐서, 이 문서는 Statsig의 Feature
Gate가 Facebook Gatekeeper의 계보에 있다고 본다.
이는 이 문서의 추정이다.

gate라는 은유는 SDK의 동작과도 맞는다.
코드가 문 앞에서 통과 여부를 묻는 일이 `checkGate`이고, Node 문서는 게이트가
기본으로 닫힘(CLOSED) 또는 꺼짐이며 `return false;`와 같다고 쓴다.[^nodecore]
규칙이 하나도 없는 게이트도 기본이 거짓이다.[^create]
문을 열려면 열 이유를 규칙으로 적어야 하는 구조다.

### 용어 정리

| 용어           | 뜻                                                         | 비고                                                                            |
| -------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Feature flag   | 코드를 다시 배포하지 않고 동작을 바꾸는 설정의 총칭        | Statsig에서는 Gate와 Dynamic Config를 포함한다[^ffoverview]                     |
| Feature toggle | feature flag와 같은 말                                     | Fowler의 글이 쓰는 용어다[^fowler]                                              |
| Feature Gate   | 사용자 한 명에게 true나 false를 돌려주는 Boolean 플래그    | Statsig의 이름이고 Facebook의 Gatekeeper와 닿아 있다[^ffoverview][^why-statsig] |
| Dynamic Config | 규칙과 조건에 따라 JSON 같은 구조화된 값을 돌려주는 플래그 | 크기 한도는 100KB다[^dynconfig]                                                 |
| Experiment     | 가설을 통계로 검증하는 구성                                | 게이트를 타기팅 조건으로 쓰고 그룹별 값을 돌려준다[^gatevsexp]                  |
| Kill switch    | 규칙을 0%로 내려 기능을 즉시 끄는 사용법                   | Fowler는 오래 유지되는 운영용 토글을 kill switch라고 부른다[^create][^fowler]   |
| Rollout        | 통과 비율을 단계적으로 올리는 일                           | 문서는 2%, 10%, 50%, 100%를 권한다[^cond]                                       |
| Exposure       | 사용자가 게이트나 실험을 평가받았다는 기록                 | 분석의 단위가 된다[^exposures]                                                  |

### 플래그의 네 가지 용도

Fowler의 글은 toggle을 용도에 따라 네 가지로 나눈다.[^fowler]
아래 표는 그 분류에 Statsig의 기능을 맞춰 본 것이다.

| 종류                 | 목적                                                                                 | 수명                                                                 | Statsig에서 쓰는 방법                                                          |
| -------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Release toggle       | 미완성 코드를 운영에 내보내되 켜지 않는다. 트렁크 기반 개발을 받친다[^fowler]        | 릴리스가 끝나면 코드에서 지운다[^bestp]                              | Feature Gate 하나. 짧게 쓰면 단순 if/else로 둔다[^bestp]                       |
| Experiment toggle    | 사용자를 코호트로 나눠 A/B나 다변량 시험을 한다[^fowler]                             | 유의한 결과를 얻을 만큼만. 몇 시간에서 몇 주다[^fowler]              | Experiment, 게이트의 Metric Impact 탭[^ffoverview]                             |
| Ops toggle           | 운영 측면의 동작을 제어한다. 성능이 불확실한 새 기능을 빠르게 끄거나 낮춘다[^fowler] | 대부분 짧고, 소수의 오래 가는 kill switch가 있다[^fowler]            | 0% 규칙, 지표가 나빠지면 알리는 Safeguards[^create][^safeguards]               |
| Permissioning toggle | 사용자에 따라 기능이나 경험을 달리한다. 유료 기능, 알파와 베타 기능이 예다[^fowler]  | 길다. Fowler는 수명이 긴 토글이 몇 년 유지될 수 있다고 쓴다[^fowler] | 세그먼트와 타기팅 규칙. 오래 가는 게이트는 Permanent로 표시한다[^cond][^stale] |

Fowler는 이 분류마다 특성이 다르므로 토글을 한 방식으로 다루지 말고 다르게
관리하라고 권한다.[^fowler]
Statsig가 게이트 정리 기준(30일, 60일, 7일)과 Permanent 표시를 따로 두는 것은
수명이 다른 플래그를 다르게 다루려는 장치로 읽을 수 있다.[^lifecycle][^stale]
이는 이 문서의 해석이다.

### Gate와 Dynamic Config와 Experiment

Statsig 문서는 게이트를 쓰지 말아야 할 때를 두 가지로 든다.
규칙에 따라 구조화된 값이나 여러 값을 돌려줘야 하면 Dynamic Config를 쓰고,
단순한 A/B를 넘는 가설을 시험하려면 Experiment를 쓰라는 것이다.[^ffoverview]
게이트에도 Metric Impact 탭이 있어서 별도 설정 없이 단순한 A/B를 돌릴 수 있다.
새 기능을 보는 사용자가 treatment 그룹이고, 게이트 대상이지만 아직 보지 못하는
사용자가 control 그룹이다.[^ffoverview]

| 상황                                            | 쓸 것                        | 이유                                                                                                                                                               |
| ----------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 기능을 일부에게만 열고 언제든 끌 수 있어야 한다 | Feature Gate                 | 사용자마다 참과 거짓을 돌려주고 0% 규칙이 kill switch가 된다[^create]                                                                                              |
| 문구, 숫자, 목록 같은 값을 배포 없이 바꾼다     | Dynamic Config               | 규칙에 따라 JSON 값을 돌려준다. Statsig의 LaunchDarkly 이전 안내는 불리언은 Gate로, 문자열과 숫자와 JSON은 Dynamic Config로 옮기라고 한다[^dynconfig][^migrate-ld] |
| 가설을 세우고 그룹별 결과를 통계로 비교한다     | Experiment                   | 단순한 A/B를 넘는 시험은 게이트가 아니라 실험이다[^ffoverview]                                                                                                     |
| 출시가 지표에 준 영향만 본다                    | Feature Gate와 Metric Impact | 게이트에 내장된 A/B로 충분하다[^ffoverview]                                                                                                                        |
| 여러 하위 기능을 한 번에 끄고 켠다              | 게이트 의존(chained)         | 상위 게이트가 하위 게이트를 한꺼번에 켜고 끈다. 전역 비상 스위치에 쓴다[^ffoverview]                                                                               |
| 코드는 게이트인지 실험인지 몰라도 된다          | Parameter Store              | 코드가 이름만 바라보게 한다[^paramstores]                                                                                                                          |

### 게이트 하나의 구성 요소

| 구성 요소            | 하는 일                                                                                                                                |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 규칙(rule)           | 조건과 통과 비율로 이뤄진다. 위에서 아래로 훑어 처음 맞는 규칙을 적용한다[^ev][^cond]                                                  |
| 조건(condition)      | 사용자 ID, 이메일, 국가, 앱 버전, 브라우저, 운영체제, 세그먼트, 다른 게이트 통과 여부, 환경 단계, 사용자 정의 필드, 시각을 쓴다[^cond] |
| 오버라이드(override) | 특정 ID를 항상 통과나 실패로 고정한다. 오버라이드된 사용자는 분석에서 빠진다[^overrides]                                               |
| 게이트 의존          | 다른 게이트의 통과 여부를 조건으로 쓴다[^cond][^ffoverview]                                                                            |
| 환경(environment)    | Development, Staging, Production마다 규칙을 달리 둔다[^envs]                                                                           |
| 예약 롤아웃          | 통과 비율을 15분 단위로 올리도록 미리 정한다[^sched]                                                                                   |
| 홀드아웃(holdout)    | 전체 사용자의 1~50%를 새 기능에서 빼 두고 누적 효과를 본다[^holdouts]                                                                  |
| 수명 상태            | Launched, Disabled, Archived, Permanent로 정리 대상을 가른다[^lifecycle][^stale]                                                       |
| 노출(exposure) 기록  | 코드가 확인을 부를 때 기록된다[^ev][^exposures]                                                                                        |

### 플래그의 비용

Fowler는 토글이 복잡성을 들여오므로 영리한 구현 방식으로 그 복잡성을 억제해야
한다고 쓴다.[^fowler]
Statsig의 모범 사례도 같은 방향이다.
게이트 하나는 기능 하나만 제어하고, 여러 부분이 함께 동작해야 하면 마스터
게이트가 자식 게이트를 제어하게 한다.[^bestp]
짧게 쓸 게이트는 단순한 if/else로 두고, 오래 쓸 것은 설정 파라미터로 두어 게이트
중첩을 피한다.[^bestp]
출시가 끝나면 코드에서 게이트를 지우고 그다음에 게이트를 끄거나
삭제한다.[^bestp]

Fowler는 토글 설정에 사람이 읽을 설명을 달라고 하고, 생성일과 담당 개발자와
만료일 같은 메타데이터를 넣는 팀도 있다고 쓴다.[^fowler]
Statsig에서는 게이트의 수명 상태와 오래된 게이트 알림이 같은 역할을
한다.[^lifecycle][^stale]
플래그는 켤 때보다 지울 때 비용이 든다는 점이 두 문헌의 공통된 경고다.
이는 이 문서의 요약이다.

## Feature Gate는 이렇게 동작한다

### 평가는 결정론적이고 네트워크를 타지 않는다

Feature Gate는 사용자 한 명에게 켜짐(true)이나
꺼짐(false)을 돌려주는 규칙 묶음이다.
같은 사용자와 같은 규칙이면 몇 번을 물어도 같은 답이 나온다.
판정은 사용자 ID와 규칙마다 다른 salt를 이어 붙인 문자열의 SHA256 해시를
10,000으로 나눈 나머지로 이뤄지고,
그 값이 규칙의 통과 비율보다 작으면 통과한다.[^ev]
오픈소스 Node 서버 SDK의 평가 코드도 같은 구조다.
통과 비율이 0%나 100%면 해시를 계산하지 않고 바로 답하고,
그 사이면 salt와 ID를 이어 붙인 해시를 10,000으로 나눈 나머지를
통과 비율의 100배와 비교한다.[^evaluator]
이 코드 저장소는 2026년 9월에도 갱신되었고
보관(archive) 상태가 아니다.[^evaluator]

게이트 하나 안에서 평가 순서는 정해져 있다.
먼저 ID 단위 오버라이드를 보고,
그다음 세그먼트나 다른 게이트를 조건으로 쓰는 오버라이드,
그다음 홀드아웃을 본다.
그 뒤에 규칙을 위에서 아래로 훑어 처음 조건이 맞는 규칙을 적용한다.[^ev]
규칙에 조건이 맞았는데 통과 비율에서 떨어진 사용자는
아래 규칙으로 넘어가지 않고 그 자리에서 거짓을 받는다.[^cond]
규칙이 하나도 없는 게이트는 기본이 거짓이다.[^create]

salt가 규칙마다 따로 있다는 점이 운영에서 중요하다.
통과 비율을 올리면 먼저 통과했던 사용자가 그대로 남고 새 사용자가 더해진다.
비율을 내리면 가장 늦게 들어온 구간부터 빠진다.
같은 규칙을 다시 쓰면 같은 사용자가 다시 노출되고,
재솔팅(resalt)을 하면 구간이 새로 섞인다.[^ev][^cond]

### 클라이언트 SDK와 서버 SDK는 평가 위치가 다르다

클라이언트 SDK는 초기화할 때 사용자 한 명의 모든 게이트 결과를
Statsig 서버에서 한꺼번에 받아 온다.
서버 SDK는 반대로 규칙 전체를 내려받아 메모리에 두고 요청마다 직접 계산한다.
초기화가 끝난 뒤에는 확인마다 네트워크 호출이 없고
1ms 미만이라고 문서는 말한다.[^ev]
서버 SDK는 사용자 속성을 기억하지 않으므로
호출마다 사용자 전체를 넘겨야 한다.[^ev]
노출(exposure) 이벤트는 코드가 `checkGate`나
`getExperiment`를 부를 때만 기록된다.[^ev]

| 구분             | 클라이언트 SDK                    | 서버 SDK                      |
| ---------------- | --------------------------------- | ----------------------------- |
| 키               | 공개되어도 되는 클라이언트 키     | 비밀 서버 키                  |
| 규칙 위치        | Statsig 서버가 평가해 결과만 전달 | 규칙 전체를 메모리에 내려받음 |
| 동기화           | 사용자를 바꿀 때 다시 요청        | 기본 10초 간격으로 폴링       |
| 이벤트 전송 주기 | 기본 10초                         | 기본 60초                     |

위 표의 키, 폴링, 전송 주기 항목은 문서 기준이다.[^init][^servercore][^cvs]

### 클라이언트 초기화 전략이 첫 화면을 좌우한다

클라이언트 초기화는 캐시 확인, 안정 ID(STATSIG_STABLE_ID) 생성,
캐시나 기본값으로 초기화 표시, 네트워크 요청, 응답 반영 순서로 진행된다.[^init]
문서는 네 가지 전략을 비교한다.

| 전략                | 속도 | 일관성 | 비고                                 |
| ------------------- | ---- | ------ | ------------------------------------ |
| 비동기, await       | 느림 | 높음   | 최신 값, 가장 단순                   |
| bootstrap           | 빠름 | 높음   | 서버가 값을 내려 주는 추가 작업 필요 |
| 비동기, await 안 함 | 빠름 | 낮음   | 화면이 깜빡일 수 있음                |
| 동기(캐시만)        | 빠름 | 낮음   | 첫 방문 사용자는 배정되지 않음       |

표의 평가는 문서의 비교를 줄인 것이다.[^init]
처음 쓴다면 await 방식으로 시작하고,
로딩 지연이나 깜빡임이 문제가 될 때
bootstrap으로 옮기는 것이 문서의 흐름과 맞다.
이 순서는 이 문서의 제안이다.

## 시작하기: 게이트 하나를 코드까지 연결하기

### 콘솔에서 게이트를 만든다

1. 콘솔의 Feature Gates에서 새 게이트를 만들고 이름을 정한다.
   이름은 표시용이고 ID는 만든 뒤에 바꿀 수 없다.[^create]
2. 규칙을 추가한다. 규칙은 조건과 통과 비율로 이뤄진다.
   조건에는 사용자 ID, 이메일, 국가, 앱 버전, 브라우저, 운영체제,
   세그먼트, 다른 게이트 통과 여부, 환경 단계(tier), 사용자 정의 필드,
   시각 같은 항목이 있다.[^cond]
3. 처음에는 규칙을 Everyone 100%로 두는 대신
   내부 직원 이메일 같은 조건과 100%로 시작하는 편이 안전하다.
   이 순서는 이 문서의 제안이다.
4. 필요하면 특정 ID를 항상 통과나 항상 실패로 고정하는 오버라이드를 넣는다.
   오버라이드된 사용자는 분석에서 빠진다.[^overrides]
5. 콘솔의 Test Gate 도구에 사용자 속성을 넣어 결과를 미리 확인한다.[^testgate]

Statsig 튜토리얼의 게이트 이름은 문서 안에서도 엇갈린다.
본문은 `example_gate`를 만들라 하고 코드는 `check_user`를 확인하며
화면의 이름은 “Example Gate”다.[^tutorial]
아래 예제는 실제 게이트 ID와 코드의 문자열이 같은지부터 확인하라는 뜻에서
`new_checkout`이라는 이름 하나로 통일했다.

### 클라이언트 코드 (TypeScript와 React)

React에서는 `@statsig/react-bindings` 3.33.8을 쓴다.[^npm-react]
튜토리얼은 `npm install @statsig/react`를 안내하지만 npm에는 그 이름의 패키지가
없다.[^tutorial]

```tsx
import * as React from 'react';
import {
  StatsigProvider,
  useClientAsyncInit,
  useStatsigClient,
} from '@statsig/react-bindings';

function Checkout() {
  const { client, checkGate, getExperiment } = useStatsigClient();
  const label = getExperiment('checkout_button').get('label', 'Buy now');
  return (
    <button
      onClick={() => {
        client.logEvent('checkout_click', 1, { surface: 'cart' });
        void client.flush();
      }}
    >
      {checkGate('new_checkout') ? 'New: ' : ''}
      {label}
    </button>
  );
}

export function App({ userID }: { userID: string }) {
  const { client, isLoading } = useClientAsyncInit('client-key', { userID });
  if (isLoading) return <div>Loading...</div>;
  return (
    <StatsigProvider client={client}>
      <Checkout />
    </StatsigProvider>
  );
}
```

React 바깥에서는 `@statsig/js-client` 3.33.8을 직접 쓴다.[^jssdk][^npm-jsclient]
아래 코드는 개발 환경 단계를 지정하고, `@statsig/js-local-overrides`로 로컬에서
게이트 값을 고정하고, `values_updated` 이벤트로 값이 바뀌는 순간을
본다.[^testing]

```ts
import { StatsigClient } from '@statsig/js-client';
import { LocalOverrideAdapter } from '@statsig/js-local-overrides';

const overrideAdapter = new LocalOverrideAdapter();
overrideAdapter.overrideGate('new_checkout', true);

const client = new StatsigClient(
  'client-key',
  { userID: 'u_123', email: 'dev@example.com' },
  { environment: { tier: 'development' }, overrideAdapter },
);

client.on('values_updated', (event) => {
  console.log('values updated', event.status);
});

await client.initializeAsync();

if (client.checkGate('new_checkout')) {
  // new checkout screen
}

// Values are fixed until the user changes or initialize runs again.
await client.updateUserAsync({ userID: 'u_456' });
await client.flush();
await client.shutdown();
```

`values_updated`는 초기화나 사용자 업데이트의 결과로 클라이언트의 내부 값이 바뀔
때 발생한다.[^npm-jsclient]
클라이언트의 값은 이 이벤트가 오는 순간에만 바뀌므로, 서버에서 규칙을 고쳐도
열려 있는 세션의 화면은 그대로다.[^cvs]

React 훅 `useGateValue`와 `useFeatureGate`는 렌더링할 때 노출을 기록한다고
문서가 경고한다.[^react]
같은 컴포넌트가 여러 번 렌더링되는 구조라면 노출이 부풀 수 있다.

### 서버 코드의 공통 구조

서버 SDK는 세 언어에서 모양이 같다.
프로세스를 시작할 때 인스턴스를 하나 만들어 초기화하고, 요청마다 사용자 객체를
만들어 게이트를 확인하고, 프로세스가 끝나기 전에 `shutdown`으로 이벤트를 비운다.
서버 SDK는 사용자 속성을 기억하지 않으므로 호출마다 사용자 전체를 넘겨야
한다.[^ev]
세 언어의 문서 모두 프로세스 전역에서 쓰는 공유 인스턴스(shared instance) 패턴을
설명한다.[^nodecore][^pycore-doc][^javacore-doc]

| 항목                 | Node.js                                                          | Python                                        | Java                                                            |
| -------------------- | ---------------------------------------------------------------- | --------------------------------------------- | --------------------------------------------------------------- |
| 패키지와 버전        | `@statsig/statsig-node-core` 0.24.2[^npm-nodecore]               | `statsig-python-core` 0.24.2[^pypi-pycore]    | `com.statsig:javacore` 0.24.0[^maven-java]                      |
| 초기화               | `await statsig.initialize()`가 `{ isSuccess, error }`를 돌려준다 | `statsig.initialize_with_details().result()`  | `statsig.initializeWithDetails().get()`                         |
| 게이트 확인          | `checkGate(user, name)`                                          | `check_gate(user, name)`                      | `checkGate(user, name)`                                         |
| 평가 이유            | `getFeatureGate(user, name).details.reason`                      | `get_feature_gate(user, name).details.reason` | `getFeatureGate(user, name).getEvaluationDetails().getReason()` |
| 종료와 이벤트 비우기 | `await statsig.shutdown()`                                       | `statsig.shutdown().wait()`                   | `statsig.shutdown().get()`                                      |
| 규칙 동기화 간격     | `specsSyncIntervalMs`                                            | `specs_sync_interval_ms`                      | `setSpecsSyncIntervalMs`                                        |
| 규칙 갱신 구독       | `subscribe('specs_updated', …)`                                  | 문서에 없다                                   | 문서에 없다                                                     |

Node 문서만 SDK 이벤트 구독(`subscribe`)을 설명하고, 그 이벤트 가운데
`specs_updated`가 SDK가 규칙을 갱신할 때 발생한다.[^nodecore]
이벤트에는 규칙의 출처(`source`, `source_api`)와, 콘솔에서 프로젝트를 마지막으로
바꾼 시각(`values.time`)이 들어 있다.[^nodecore]
이 시각을 이벤트를 받은 시각과 비교하면 콘솔 변경이 이 프로세스에 닿기까지 걸린
시간을 잴 수 있다.
이는 이 문서의 제안이다.

### Node.js (Express)

Node는 `@statsig/statsig-node-core`를 쓴다.[^npm-nodecore]
Next.js에서는 `next.config`의 `serverExternalPackages`에 이 패키지를 넣어야
한다.[^nodecore]
아래 코드는 ESM의 최상위 `await`를 쓴다.

```ts
import express from 'express';
import { Statsig, StatsigUser } from '@statsig/statsig-node-core';

const statsig = new Statsig(process.env.STATSIG_SERVER_KEY!, {
  environment: process.env.NODE_ENV === 'production' ? 'production' : 'development',
  initTimeoutMs: 3_000,
  specsSyncIntervalMs: 10_000,
});

const init = await statsig.initialize();
if (!init.isSuccess) {
  console.error('Statsig has no rules yet; every gate returns false:', init.error);
}

statsig.subscribe('specs_updated', (event) => {
  console.log('rules refreshed', event.data.source, event.data.values.time);
});

const app = express();

app.get('/checkout', (req, res) => {
  const user = new StatsigUser({
    userID: req.header('x-user-id') ?? 'anonymous',
    custom: { plan: 'pro' },
  });
  const gate = statsig.getFeatureGate(user, 'new_checkout');
  res.json({ view: gate.value ? 'new' : 'old', reason: gate.details.reason });
});

const server = app.listen(3000);

process.on('SIGTERM', async () => {
  server.close();
  await statsig.shutdown();
});
```

초기화가 실패해도 `initialize()`는 예외를 던지지 않으므로 `isSuccess`를 직접
봐야 한다.
응답에 평가 이유를 함께 담아 두면 운영 중에 모든 사용자가 `old`를 받는 상황이
`NoValues`(규칙을 받지 못함)인지 규칙상 거짓인지 바로 구분된다.
이는 이 문서의 제안이다.

Node 문서 일부는 `Statsig.overrideGate`를 대문자 정적 호출로 적지만, 0.24.2의
타입 정의에서 `overrideGate`는 인스턴스 메서드다.[^nodecore]
FAQ에는 `statsig.flush()`라는 이전 이름이 남아 있고 Node 코어에는
`flushEvents()`가 있다.[^faq]

### Python (FastAPI)

Python은 `statsig-python-core`를 쓰며 import 문에는 밑줄을, 설치 명령에는
하이픈을 쓴다.[^pycore-doc][^pypi-pycore]
아래 코드는 FastAPI의 lifespan에서 시작과 종료를 묶는다.

```python
import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, Request
from statsig_python_core import Statsig, StatsigOptions, StatsigUser

logger = logging.getLogger("app")


@asynccontextmanager
async def lifespan(app: FastAPI):
    options = StatsigOptions()
    options.environment = os.getenv("APP_ENV", "development")
    options.init_timeout_ms = 3_000
    options.specs_sync_interval_ms = 10_000

    statsig = Statsig(os.environ["STATSIG_SERVER_KEY"], options)
    details = statsig.initialize_with_details().result(timeout=5)
    if not details.is_config_spec_ready:
        logger.error("Statsig has no rules yet (source=%s); every gate returns False", details.source)
    app.state.statsig = statsig

    yield

    statsig.shutdown().wait()


app = FastAPI(lifespan=lifespan)


@app.get("/checkout")
def checkout(request: Request, x_user_id: str = Header()) -> dict[str, str]:
    statsig: Statsig = request.app.state.statsig
    gate = statsig.get_feature_gate(StatsigUser(x_user_id), "new_checkout")
    return {"view": "new" if gate.value else "old", "reason": gate.details.reason}
```

요청 처리 함수는 SDK 호출이 동기식이므로 `async def`가 아니라 일반 `def`로
두었다.
`initialize()`는 성공 여부로 `True`를 돌려줄 수 있으므로 규칙을 실제로
받았는지는 `initialize_with_details()`의 `is_config_spec_ready`로 본다.
`gunicorn`이나 Celery처럼 프로세스를 나누는 서버는 앞 절의 fork 안내를 먼저
따라야 한다.

### Java (Spring Boot)

Java는 `com.statsig:javacore`를 쓴다.
안정 버전은 0.24.0이고 0.24.1은 rc만 올라와 있다.[^maven-java]
Java 8 이상을 지원한다.[^javacore-doc]
문서가 권하는 설치는 모든 인기 플랫폼의 네이티브 라이브러리를 한 JAR에 담은 uber
JAR이며 `uber` classifier를 붙인다.[^javacore-doc]
일반 JAR은 운영체제와 아키텍처별 네이티브 라이브러리를 따로 의존성에 넣는 고급
설치 방식이다.[^javacore-doc]
Alpine 같은 musl 기반 컨테이너에서는 Dockerfile에 `RUN apk add --no-cache libgcc
gcompat`가 필요하다.[^javacore-doc]

```groovy
dependencies {
  implementation 'org.springframework.boot:spring-boot-starter-web'
  implementation 'com.statsig:javacore:0.24.0:uber'
}
```

SDK 인스턴스는 Spring 빈 하나로 만들고, 종료 시점에 `@PreDestroy`로 이벤트를
비운다.

```java
package demo;

import com.statsig.InitializeDetails;
import com.statsig.Statsig;
import com.statsig.StatsigOptions;
import jakarta.annotation.PreDestroy;
import java.util.concurrent.TimeUnit;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StatsigConfig {
  private static final Logger log = LoggerFactory.getLogger(StatsigConfig.class);

  private Statsig statsig;

  @Bean
  public Statsig statsig(
      @Value("${statsig.server-key}") String serverKey,
      @Value("${statsig.environment:development}") String environment)
      throws Exception {
    StatsigOptions options =
        new StatsigOptions.Builder()
            .setEnvironment(environment)
            .setInitTimeoutMs(3_000)
            .setSpecsSyncIntervalMs(10_000)
            .setEventLoggingFlushIntervalMs(10_000)
            .build();
    statsig = new Statsig(serverKey, options);

    InitializeDetails details = statsig.initializeWithDetails().get(5, TimeUnit.SECONDS);
    if (!details.getIsConfigSpecReady()) {
      log.error("Statsig has no rules yet (source={}); every gate returns false", details.getSource());
    }
    return statsig;
  }

  @PreDestroy
  void flushAndStop() throws Exception {
    if (statsig != null) {
      statsig.shutdown().get(5, TimeUnit.SECONDS);
    }
  }
}
```

```java
package demo;

import com.statsig.FeatureGate;
import com.statsig.Statsig;
import com.statsig.StatsigUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class CheckoutController {
  private final Statsig statsig;

  public CheckoutController(Statsig statsig) {
    this.statsig = statsig;
  }

  @GetMapping("/checkout")
  public String checkout(@RequestHeader("X-User-Id") String userId) {
    StatsigUser user = new StatsigUser.Builder().setUserID(userId).build();
    FeatureGate gate = statsig.getFeatureGate(user, "new_checkout");
    String view = gate.getValue() ? "new checkout" : "old checkout";
    return view + " (reason=" + gate.getEvaluationDetails().getReason() + ")";
  }
}
```

`initialize()`와 `shutdown()`은 `CompletableFuture`를 돌려주므로 `get()`으로
기다려야 한다.
기다리지 않고 종료하면 쌓인 이벤트가 나가지 않는다.[^javacore-doc]
초기화가 끝나면 게이트 확인은 네트워크를 타지 않는 동기 호출이다.[^javacore-doc]

Java 문서는 `StatsigUser.builder()`와 `checkGate(userID, "my_feature_gate")`처럼
사용자 ID 문자열을 바로 받는 형태를 예로 든다.[^javacore-doc]
0.24.0의 `StatsigUser`에는 `new StatsigUser.Builder().setUserID(...)`가 있고
`Statsig.checkGate`는 `StatsigUser`와 게이트 이름을 받는 형태만 있다.
예제를 복사하기 전에 쓰는 버전의 시그니처와 맞춰 봐야 한다.

### 테스트에서는 값을 고정한다

문서는 테스트에서 네트워크를 막는 `localMode`와
`overrideGate`, `overrideConfig`로 값을 고정하라고 안내한다.[^testing]
앞의 클라이언트 예제처럼 `LocalOverrideAdapter`를 쓰면
게이트 결과를 테스트마다 정할 수 있다.

## 서버 SDK에서 값이 바뀌는 시점

콘솔에서 게이트를 바꾸면 서버의 `checkGate`가 언제부터 새 답을 주는지는 실제
운영에서 가장 많이 묻는 질문이다.
답은 서버 SDK가 규칙을 어떻게 들고 있는지에서 나온다.

### 서버 SDK는 규칙을 내려받아 로컬에서 평가한다

클라이언트 SDK는 서버가 사용자 한 명의 결과를 미리 계산해 보내 주지만, 서버
SDK는 프로젝트의 모든 규칙을 내려받아 메모리에 두고 호출마다 직접
계산한다.[^cvs]
초기화는 비밀 키로 규칙 전체를 내려받는 네트워크 요청이고, 그 뒤에는 거의 모든
SDK 동작이 동기식이다.[^javacore-doc][^pycore-doc]
업데이트는 API 호출과 별개로 백그라운드에서 받는다.[^javacore-doc][^pycore-doc]
그래서 `checkGate`는 네트워크 비용이 없는 대신, 답의 최신성이 마지막 동기화
시점에 묶인다.

Server Core는 Rust로 쓴 평가 엔진을 모든 언어가 공유하며 네이티브 코드 SDK보다
3~5배 빠르다고 한다.[^servercore]
규칙 집합(ruleset)의 형식도 더 작은 새 형식이어서 규칙 파일을 직접 파싱하던
코드는 바꿔야 한다.[^servercore]

### 변경이 서버 메모리에 닿기까지

| 단계           | 일어나는 일                                                                                | 걸리는 시간                        |
| -------------- | ------------------------------------------------------------------------------------------ | ---------------------------------- |
| 콘솔에서 저장  | 프로젝트 설정이 바뀐다                                                                     | 문서에 수치가 없다                 |
| 규칙 집합 배포 | SDK는 `https://api.statsigcdn.com/v2/download_config_specs`에서 규칙을 받는다[^pycore-doc] | 문서에 수치가 없다                 |
| SDK의 폴링     | 백그라운드 스레드가 주기적으로 새 규칙을 요청한다[^fproxy]                                 | 기본 10초이고 설정할 수 있다[^cvs] |
| 메모리 반영    | 다음 `checkGate` 호출부터 새 규칙으로 계산한다                                             | 즉시                               |

콘솔에서 저장한 뒤 서버가 새 값을 쓰기까지 걸리는 시간은 앞 두 단계의 지연에
폴링 간격이 더해진 값이다.
앞 두 단계의 수치는 문서에 없다.
폴링 시점이 저장 시점과 무관하다고 보면 폴링이 평균 간격의 절반, 최악에는 간격
전체를 더하는 셈이다.
이는 이 문서의 계산이다.

간격을 바꾸는 옵션은 언어마다 이름이 다르다.

| SDK    | 규칙 동기화 간격 옵션                                              | 단위   |
| ------ | ------------------------------------------------------------------ | ------ |
| Node   | `specsSyncIntervalMs`[^nodecore]                                   | 밀리초 |
| Python | `specs_sync_interval_ms`[^pycore-doc]                              | 밀리초 |
| Java   | `StatsigOptions.Builder`의 `setSpecsSyncIntervalMs`[^javacore-doc] | 밀리초 |

세 언어의 옵션 표는 기본값 칸을 비워 두고, 기본 10초는 클라이언트와 서버 SDK를
비교한 문서에 있다.[^cvs]
크기가 1,000개를 넘는 ID 목록 세그먼트는 일반 규칙과 다른 경로로 받는다.
Node 문서에 따르면 이런 목록은 `enableIdLists: true`일 때 SDK 프로세스로
내려받고, ID 목록의 폴링 간격 `idListsSyncIntervalMs`는 기본이
60초다.[^nodecore]
큰 목록에 사용자를 추가했을 때 반영이 더디게 보이는 것은 이 별도 간격 때문일 수
있다.
이는 이 문서의 해석이다.

### 더 빠르게 받는 방법: 스트리밍과 Forward Proxy

기본은 폴링이지만 일부 서버 SDK는 Statsig Forward Proxy에 연결해 gRPC
스트리밍으로 변경을 받을 수 있다.[^cvs]
Forward Proxy는 자기 인프라에 띄우는 서비스다.
문서가 드는 이점은 Statsig 인프라 가용성에 대한 의존을 줄이고, 설정 내려받기를
클러스터 가까이로 옮기고, Statsig로 가는 요청과 비용을 줄이고, 설정의 일관성을
높이고, gRPC 스트리밍을 쓸 수 있다는 것이다.[^fproxy]
프록시는 최초 요청만 막히고 이후에는 백그라운드 루프가 설정을 최신으로
유지한다.[^fproxy]
Node, Python, Java를 포함한 Server Core SDK가 스트리밍을 지원하며 SDK의 spec
adapter를 `network_grpc_websocket` 타입으로 설정한다.[^fproxy]
프록시를 쓰는 SDK는 폴백 옵션으로 프록시가 막히면 Statsig의 기본 엔드포인트로
돌아가게 할 수 있다.
Node 문서의 옵션 표는 이 옵션을 `fallbackToStatsig`로 적고 같은 문서의 다른
대목과 타입 정의는 `fallbackToStatsigApi`로 적는다.[^nodecore]

### 인스턴스마다 다른 시점에 바뀐다

서버가 여러 대이면 각 인스턴스가 자기 주기로 폴링하므로 같은 변경이 인스턴스마다
다른 시점에 닿는다.
간격이 10초이면 같은 변경을 어떤 인스턴스는 먼저 보고 어떤 인스턴스는 최대 10초
늦게 본다.
로드 밸런서 뒤에서 같은 사용자의 연속 요청이 서로 다른 인스턴스로 가면 그 사이에
결과가 달라질 수 있다.
이는 이 문서의 추론이다.

비율을 올리는 변경에서는 이 어긋남의 영향이 작다.
통과 비율을 올리면 먼저 통과한 사용자는 그대로 남고 새 사용자가 더해지기
때문이다.[^ev][^cond]
비율을 내리거나 규칙을 바꾸는 변경에서는 빠지는 구간이 인스턴스마다 다른 시점에
정해진다.
같은 요청 안에서도 백그라운드 동기화가 두 호출 사이에 끼면 같은 게이트가 두 번
다른 답을 줄 수 있다.
그래서 한 요청 안에서는 게이트 결과를 한 번만 구해 변수에 담아 쓰는 편이
안전하다.
이는 이 문서의 제안이다.

kill switch의 속도도 같은 규칙을 따른다.
장애 중에 규칙을 0%로 내려도 서버가 다음 동기화를 받을 때까지는 켜진 채로
남는다.
더 빠른 차단이 필요하면 폴링 간격을 줄이거나 스트리밍을 쓰거나, 앱 안에 별도의
차단 장치를 두어야 한다.
이는 이 문서의 제안이다.

### 서버가 아직 규칙을 모를 때

초기화가 끝나기 전의 `checkGate`는 거짓이다.
문서도 게이트가 기본으로 닫혀 있다고 쓰고,[^nodecore] 평가 이유(reason)에는
초기화가 끝나지 않았다는 뜻의 `Uninitialized`가 있다.[^debugging]
초기화가 실패해도 마찬가지다.
Server Core 0.24.2(Node와 Python)와 0.24.0(Java)에서 규칙을 받지 못했을 때의
동작은 다음과 같다.

| SDK           | 초기화 전 `checkGate` | 실패 뒤 `checkGate`          | 실패를 알리는 방식                                                                                                            |
| ------------- | --------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Node 0.24.2   | 거짓                  | 거짓. 평가 이유는 `NoValues` | `initialize()`는 예외를 던지지 않고 `{ isSuccess: false, error }`를 돌려준다                                                  |
| Python 0.24.2 | 거짓                  | 거짓. 평가 이유는 `NoValues` | `initialize()`는 `True`를 돌려주고, `initialize_with_details()`의 `init_success`는 참이지만 `is_config_spec_ready`가 거짓이다 |
| Java 0.24.0   | 거짓                  | 거짓. 평가 이유는 `NoValues` | `initializeWithDetails()`의 `getIsInitSuccess()`는 참이고 `getIsConfigSpecReady()`가 거짓이다. 앱은 정상 기동한다             |

세 SDK가 공통으로 보여 주는 점은 초기화 실패가 앱의 기동을 막지 않는다는 것이다.
모든 사용자가 모든 게이트에서 거짓을 받고 앱은 그대로 뜬다.
그래서 실패를 알아채는 일은 코드의 몫이다.
Python과 Java에서는 초기화 성공 여부만 보면 성공으로 읽힐 수 있으므로 상세
정보의 규칙 준비 여부(`is_config_spec_ready`, `getIsConfigSpecReady()`)를 봐야
한다.

실패한 상태에서 모든 게이트가 거짓이 되는 것은 게이트의 의미에 따라 안전할 수도
위험할 수도 있다.
`new_checkout`처럼 켜면 새 기능이 나오는 게이트라면 거짓이 이전 동작이므로
안전하다.
반대로 `disable_legacy_path`처럼 켜면 무언가를 끄는 게이트는 규칙을 받지 못했을
때 반대 방향으로 작동한다.
게이트 이름을 켰을 때 새로운 일이 일어나는 쪽으로 짓고, 기동 시
`is_config_spec_ready` 같은 값을 준비 상태(readiness) 점검에 연결하는 것이
안전하다.
이는 이 문서의 제안이다.

### 운영 중 Statsig에 장애가 나면

이미 떠 있는 서버 SDK는 Statsig API가 장애여도 마지막으로 받은 값으로
`checkGate`와 `getConfig`와 `getExperiment`와 `getLayer`에 계속 답하고, 복구되면
자동으로 최신 규칙을 다시 받는다.[^datastore]
어려운 경우는 장애 중에 새 서버나 새 SDK 인스턴스가 뜨는 것이다.
그때는 받을 규칙이 없다.[^datastore]
이 경우를 위해 문서는 규칙을 Redis나 DynamoDB 같은 저장소에 캐시하는
DataStore(DataAdapter)를 제공한다.[^datastore]

문서가 권하는 구성은 웹 서버 쪽에서는 읽기 경로(`get`)만 구현하고 쓰기(`set`)는
비워 두는 것이다.
모든 인스턴스가 업데이트마다 저장소에 쓰면 경합과 중복이 생기기
때문이다.[^datastore]
쓰기는 SDK를 돌리는 별도 서비스나 Statsig CDN에서 설정을 받아 저장소를 갱신하는
주기 작업이 한 곳에서 맡는다.[^datastore]
Python 문서의 예시는 규칙의 출처를 둘로 두어 Statsig CDN을 우선 출처로, data
store를 보조 출처로 설정한다.[^pycore-doc]
Node 문서의 DataStore는 저장소 접근만 구현하면 캐시 키와 내려받기를 SDK가
관리하고, 초기화 때 캐시를 읽은 뒤 Statsig에서 계속 갱신할 수 있다고
설명한다.[^nodecore]

이벤트 쪽은 다르게 동작한다.
Server Core는 정상일 때 이벤트를 Statsig로 스트리밍하고 이벤트 로깅 엔드포인트에
장애가 나면 이벤트를 늦추거나 버려서 서비스가 먼저 건강하게 시작하도록
한다.[^servercore]
평가는 로컬이므로 이 장애가 게이트의 답에는 영향을 주지 않고 노출 기록만
줄어든다.
이는 이 문서의 해석이다.

### 프로세스를 나누는 서버

규칙은 프로세스 메모리에 있으므로 프로세스를 나누는 서버는 프로세스마다 SDK
인스턴스를 가진다.
Python Core 0.24.0 이상은 Unix 프로세스가 fork될 때 초기화된 인스턴스를 복구하는
로직을 가지고 있고, 이전 버전은 fork 뒤에 자식 프로세스마다 따로 초기화하라고
안내한다.[^pycore-doc]
Linux의 Celery prefork 풀에서는 `worker_process_init` 신호에 SDK가 핸들러를
등록하므로 SDK를 가져오기 전에 Celery를 먼저 import하고 풀을 만들기 전에
부모에서 초기화한다.[^pycore-doc]
문서는 이 라이프사이클 통합이 Python에만 있다고 밝힌다.
다른 언어 바인딩은 같은 Rust 복구 로직을 공유하지만 fork 전 초기화를 지원한다고
확립해 두지 않았다.[^pycore-doc]
Node 문서도 fork 뒤의 DataStore ID 목록 자동 복구는 지원하지 않으므로 자식
프로세스에서 저장소 연결과 어댑터와 SDK를 새로 만들라고 한다.[^nodecore]

gunicorn이나 pm2 cluster처럼 프로세스를 나누는 구성도 같은 범주로 보인다.
이는 이 문서의 해석이며, 문서가 이 서버들을 직접 말하는 것은 아니다.

### 클라이언트로 값을 넘길 때

서버 SDK는 캐시한 규칙으로 클라이언트 SDK의 초기값을 만들 수 있다.
Java와 Python과 Node 문서 모두 SSR이나 클라이언트의 첫 평가 요청을 없애는 데
쓰라고 설명한다.[^javacore-doc][^pycore-doc][^nodecore]
이 값은 서버가 들고 있는 규칙으로 계산되므로 서버의 동기화 지연이 그대로
클라이언트 화면에 반영된다.
클라이언트 SDK는 한 번 받은 값을 `initialize`나 `updateUser`를 다시 부를 때까지
바꾸지 않는다.[^cvs]
그래서 서버가 낡은 규칙으로 bootstrap한 페이지는 그 세션 동안 낡은 값을 쓴다.
이는 이 문서의 해석이다.
bootstrap 값이 다른 사용자의 프로필로 만들어졌으면 `InvalidBootstrap`이, 안정
ID가 다르면 `BootstrapStableIDMismatch`가 평가 이유로 나온다.[^debugging]

### 이벤트는 다른 속도로 간다

게이트의 평가는 로컬이라 즉시이지만 노출 기록은 모아서 보낸다.
서버 SDK는 이벤트를 기본 60초마다, 클라이언트 SDK는 10초마다 보낸다고 문서는
적는다.[^cvs]
Server Core 문서는 0.4.0부터 새 이벤트 로깅 구조를 쓰며 정상일 때 이벤트가
Statsig로 스트리밍된다고 설명한다.[^servercore]
두 문서가 같은 주기를 말하지는 않는다.
이벤트 주기는 옵션(`eventLoggingFlushIntervalMs`,
`event_logging_flush_interval_ms`, `setEventLoggingFlushIntervalMs`)으로
조정한다.[^nodecore][^javacore-doc]
스크립트나 엣지 워커처럼 금방 끝나는 프로세스는 종료 전에 이벤트를 비우지 않으면
노출이 사라지므로 `shutdown`이나 `flush`를 불러야 한다.[^faq][^servercore]

### 값이 바뀌는 시점 한눈에 보기

| 대상                   | 새 값을 받는 방식                       | 기본 주기                        | 더 빠르게 하는 법                                       |
| ---------------------- | --------------------------------------- | -------------------------------- | ------------------------------------------------------- |
| 서버 SDK의 규칙        | 백그라운드 폴링                         | 10초[^cvs]                       | 간격 옵션, Forward Proxy의 gRPC 스트리밍[^cvs][^fproxy] |
| 서버 SDK의 큰 ID 목록  | 별도 폴링                               | 60초(Node 문서)[^nodecore]       | `idListsSyncIntervalMs`                                 |
| 클라이언트 SDK         | `initialize`나 `updateUser`를 부를 때만 | 세션 동안 고정[^cvs]             | 다시 initialize, 사용자 변경                            |
| bootstrap된 클라이언트 | 서버가 캐시한 값을 받는다               | 서버 주기에 종속                 | 서버 쪽 간격 단축                                       |
| 이벤트                 | 배치 전송                               | 서버 60초, 클라이언트 10초[^cvs] | `flush`, `shutdown`, 간격 옵션                          |

## 게이트 운영하기

### 점진적 출시와 kill switch

출시 순서로 문서는 2%, 10%, 50%, 100%를 권한다.[^cond]
모범 사례 문서는 0%에서 시작하는 변형도 보여 준다.[^bestp]
규칙 하나를 Everyone 100%로 두면 모두에게 켜지고 0%로 내리면 모두에게 꺼진다.
이 0% 규칙이 곧 kill switch다.[^create]
코드를 다시 배포하지 않아도 되는 것이 게이트의 핵심 이점이다.

운영에서 쓰는 보조 기능은 다음과 같다.

- 예약 롤아웃은 15분 단위로 비율을 단계적으로 올리도록 미리 정한다.[^sched]
- 출시를 단계별로 나눠 순서대로 진행하는 일은 Release Pipelines로 짠다.
  이 기능은 Server Core에서만 되고
실험이나 예약 롤아웃과 같이 쓸 수 없다.[^relpipe]
- Safeguards는 지표가 나빠지면 알림을 보내는 장치이고
Pro 이상에서 쓴다.[^safeguards]
- 노출 로그는 Diagnostics의 Exposure Stream에서 바로 확인한다.[^exposures]

### 환경과 정리

환경은 Development, Staging, Production 세 단계가 기본이다.
SDK에 단계를 지정하지 않으면 production으로 간주한다.[^envs]
같은 게이트라도 단계마다 규칙을 달리 둘 수 있다.
개발 환경에서는 켜고 운영 환경에서는 끄는 식이다.[^envs]

게이트는 쌓이면 부채가 된다.
문서는 100%나 0%로 30일을 넘기면 Launched나 Disabled 상태로 바꾸고,
코드 참조는 60일이 지나면 지우고,
7일 동안 확인이 0건이면 보관(Archive)하라고 권한다.[^lifecycle]
보관되거나 삭제되거나 알 수 없는 게이트는 거짓을 돌려준다.[^ev]
그래서 코드에서 먼저 지우지 않고 콘솔에서 게이트를 지우면
그 기능이 갑자기 꺼진다.
수명이 긴 게이트는 Permanent로 표시해 정리 알림에서 빼고,
Stale 게이트는 월간 이메일이나 Slack으로 알려 준다.[^stale]

## 다음 단계: 설정, 실험, 레이어

게이트가 켜짐과 꺼짐이라면 Dynamic Config는 JSON 값을 돌려준다.
크기 한도는 100KB다.[^dynconfig]
Statsig의 마이그레이션 안내는 LaunchDarkly의 불리언 플래그를 Feature Gate로,
문자열과 숫자와 JSON 플래그를 Dynamic Config로 옮기라고 한다.[^migrate-ld]
즉 값의 모양으로 둘을 가른다.

실험은 게이트를 타기팅 조건으로 쓰고 그룹별 값을 돌려준다.
무작위 단위로는 사용자 ID, 안정 ID, 세션이 있다.[^gatevsexp]
한 가지 헷갈리는 점이 있다.
게이트의 통과 비율(pass %)과 실험의 할당
비율(allocation %)은 다른 개념이다.[^gatevsexp]
레이어는 1,000개 구간에 실험을 겹치지 않게 배정하고,
실험이 시작되면 그 레이어의 구조는 잠긴다.[^layers]
홀드아웃은 전체 사용자의 1~50%를 새 기능에서
빼 두고 누적 효과를 본다.[^holdouts]
Parameter Store는 코드가 게이트인지 실험인지 몰라도
되도록 이름만 바라보게 한다.[^paramstores]

## 다른 제품은 언제 쓰나

| 필요                      | 제품              | 문서가 말하는 쓰임                       |
| ------------------------- | ----------------- | ---------------------------------------- |
| 배포 위험 줄이기          | Feature Gates     | 점진 출시, kill switch                   |
| 효과 측정                 | Experiments       | 통계 분석, 레이어, 홀드아웃              |
| 변형을 자동으로 몰아주기  | Autotune          | 밴딧 방식(맥락 기반 포함)[^autotune]     |
| 사용자 행동 분석          | Product Analytics | 퍼널, 리텐션, 분포, 여정[^prodanalytics] |
| 화면에서 무슨 일이 있었나 | Session Replay    | rrweb 기반 녹화[^sessionreplay]          |
| 사이트 방문 지표          | Web Analytics     | 스크립트 태그와 자동 수집[^webanalytics] |
| 데이터를 웨어하우스에 둠  | Warehouse Native  | 분석을 고객 웨어하우스에서 실행[^whn]    |

이 표는 앞서 본 8개 기능 목록의 쓰임을 문서의 설명으로 풀어 쓴 것이다.
자동화에는 Console API(`https://statsigapi.net`, 헤더 `STATSIG-API-KEY`)와
CLI `@statsig/siggy`가 있다.[^consoleapi][^cli]
Console API의 변경 요청은 15분에 약 1,800회까지다.[^consoleapi]

## Sentry를 대신할 수 있는가

오류의 호출 스택 추적, 사용자 환경 정보,
분산 추적처럼 [Sentry](../devops/sentry.md)에서 자주 쓰던 기능을 Statsig로 얻을
수 있는지를 2026년 11월 7일 기준 공식 문서에서 확인했다.
결론부터 말하면 모두 확보되지는 않는다.
웹의 오류 스택과 환경 정보는 자동 수집으로 얻을 수 있고,
서버의 오류 스택은 직접 보내야 하며,
분산 추적은 제한 프리뷰다.

### 기능별 판정

| Sentry에서 쓰던 기능      | Statsig 문서에서 확인된 것                                                                                                          | 판정                          |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| 웹 JavaScript 오류와 스택 | 자동 수집 플러그인의 `auto_capture::error` 이벤트가 JavaScript 오류를 스택, 오류 메시지, 맥락과 함께 잡는다[^webanalytics]          | 확인됨                        |
| 콘솔 로그                 | `statsig::log_line` 이벤트가 로그 수준, 내용, 스택(있으면)을 담지만 기본은 꺼져 있어 설정으로 켜야 한다[^autocapture]               | 확인됨(켜야 함)               |
| 서버 오류와 스택          | 자동 수집 설명은 없고, SDK의 `forwardLogLineEvent`에 오류 메시지와 `err.stack`을 직접 넘기는 예시가 있다[^infra-start]              | 수동으로만                    |
| 소스맵과 난독화 해제      | 설명이 없다                                                                                                                         | 확인하지 못함                 |
| 이슈 그룹화와 담당자 지정 | 로그 탐색기는 검색, 필터, 시각화를 말할 뿐 오류를 이슈로 묶는다는 설명이 없다[^infra-overview]                                      | 확인하지 못함                 |
| 모바일 크래시 보고        | 설명이 없다                                                                                                                         | 확인하지 못함                 |
| 브라우저, OS, IP, 국가    | 사용자 객체가 userAgent(웹), ip, country, systemName, systemVersion, browserName, browserVersion(웹)을 SDK가 추론한다[^user-object] | 확인됨                        |
| 화면, 네트워크, 유입 경로 | 자동 수집 메타데이터에 화면과 뷰포트 크기, 연결 유형과 RTT, 로케일, 시간대, 리퍼러, UTM 값이 있다[^autocapture]                     | 확인됨                        |
| 기기 모델                 | 문서에 없다. `statsigMetadata`의 필드에도 없다[^user-object]                                                                        | 확인하지 못함                 |
| 사용자 식별과 속성        | `userID`, `email`, `custom`, `customIDs`가 있고 `privateAttributes`는 저장되지 않고 이벤트 기록에서 빠진다[^user-object]            | 확인됨                        |
| 릴리스와 버전 추적        | `appVersion` 필드를 모바일 SDK가 추론한다는 것이 전부이고 릴리스 추적이나 배포 표시는 설명이 없다[^user-object]                     | 일부                          |
| 분산 추적                 | OTLP로 트레이스를 보내 트레이스 탐색기에서 본다. 직접 전송은 TypeScript와 Node뿐이고 제한 프리뷰다[^infra-overview][^infra-traces]  | 일부(프리뷰)                  |
| 세션 리플레이             | rrweb으로 녹화하고 화면 내용에 개인정보 필터를 적용할 수 있다. 캡처 내용, 보존 기간, 한도는 설명이 없다[^sessionreplay]             | 확인됨(세부는 불명)           |
| 웹 성능                   | `auto_capture::web_vitals`가 CLS, FCP, LCP, TTFB, INP를 보낸다[^webanalytics]                                                       | 확인됨                        |
| 알림                      | 상위 지표 알림(Topline Alerts)이 로그와 지표를 조건으로 하고 PagerDuty, Slack, Datadog과 이어진다[^infra-overview][^integrations]   | 확인됨(오류 이슈 단위는 불명) |
| Sentry와의 연동           | 통합 개요에 Sentry가 없고 Bugsnag이 이벤트 전달 대상으로 이름만 있다[^integrations]                                                 | 문서에 없음                   |

웹 오류 수집은 같은 플러그인 한 줄로 켜는 자동 수집이다.
설정 방법은 앞의 Web Analytics 문서의 스크립트 태그나
`StatsigAutoCapturePlugin`을 `StatsigClient`에 넣는 방식이고,
콘솔 로그만 `consoleLogAutoCaptureSettings`처럼 따로 켜야
한다.[^webanalytics][^autocapture]
이벤트는 콘솔의 이벤트 화면과 지표 탐색기에서 본다.[^webanalytics]
`eventFilterFunc`로 특정 이벤트를 버릴 수 있고,
프로젝트 설정에서 이벤트 종류를 끌 수도 있다.[^webanalytics]

서버에서는 이 정도로 자동이 아니다.
문서의 예시는 `try`와 `catch`에서
`forwardLogLineEvent(user, 'error', 'unhandled error', {message, stack})`를 직접
부르는 방식이다.[^infra-start]
수준은 trace, debug, info, log, warn, error이고 이렇게 보낸 기록은 로그
탐색기에서 본다.[^infra-start]
처리되지 않은 예외를 자동으로 잡아 주는 설정은 문서에 없다.

### OpenTelemetry 지원

Statsig는 OTLP(OpenTelemetry Protocol) 수신 엔드포인트를 연다.
Infra Analytics의 시작하기와 트레이스 빠른 시작, 서버의 OpenTelemetry 가이드가
근거다.

| 항목             | 문서의 내용                                                                                                                                            |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 엔드포인트       | `https://api.statsig.com/otlp`이고 신호별 경로는 `/v1/traces`, `/v1/metrics`, `/v1/logs`다[^infra-start]                                               |
| 인증             | 요청 헤더 `statsig-api-key`에 서버 SDK 시크릿 키를 넣는다. 키는 콘솔의 Settings > Keys & Environments에서 만든다[^otel-k8s]                            |
| 인코딩           | OTLP 형식이되 JSON 인코딩을 받는다고 적고, Node 예시는 `OTEL_EXPORTER_OTLP_PROTOCOL=http/json`을 쓴다[^otel-k8s][^infra-start]                         |
| 직접 전송        | 앱에서 Statsig로 곧바로 보내는 것은 TypeScript와 Node뿐이다[^infra-traces]                                                                             |
| 다른 언어        | Collector로 보내고 Collector가 OTLP/HTTP로 Statsig에 전달한다. 문서의 Python과 Go 예시도 로컬 Collector 주소(`localhost:4318`)로 보낸다[^infra-traces] |
| Collector 조건   | `otlphttp` 내보내기의 `encoding: json`은 Collector v0.95.0 이상이 필요하다. Collector 쪽 수신은 gRPC와 HTTP가 모두 열려 있다[^infra-start]             |
| 로그             | pino와 winston 브리지로 보내거나 Statsig SDK의 `forwardLogLineEvent`를 쓴다. Vercel에서는 통합이 로그를 자동으로 전달한다[^infra-start]                |
| 쿠버네티스       | DaemonSet과 Deployment 두 Collector를 Helm 차트 0.75.1로 설치하는 안내가 있고, 로그와 지표 수집에 쓸 수신기와 프로세서를 나열한다[^otel-k8s]           |
| 브라우저 추적    | 별도의 웹 트레이서 설정이 필요하고 비밀 키를 클라이언트에 두면 안 되므로 Collector를 거치라고 한다[^infra-start]                                       |
| 상태             | 로그와 지표는 일반 안내이고 트레이스는 제한 프리뷰이며 Slack으로 접근을 요청해야 한다[^infra-overview]                                                 |
| 보존, 한도, 요금 | 페이지에 없다                                                                                                                                          |

OpenTelemetry의 형식 자체는 표준이지만 쓰는 조건에는 제약이 붙는다는 것이 이
문서의 읽기다.
JSON 인코딩만 설명되어 있고 Statsig로 gRPC 전송하는 방법은 적혀 있지 않다.
시크릿 키가 서버 SDK 키여서 브라우저에서 직접 보내기에는 맞지 않는다.
문서는 프로덕션에서 Collector를 권장하고, Collector를 두면 테일 기반 샘플링 같은
고급 샘플링을 더할 수 있다고 설명한다.[^infra-start]

서버의 OpenTelemetry 가이드는 머리글 설명에서 Statsig 서버 SDK를 계측해 SDK
초기화, 평가, 이벤트 기록의 스팬과 지표와 로그를 얻는다고 하지만,
본문은 쿠버네티스 Collector 설치와 Statsig 전송 설정만 다룬다.[^otel-k8s]
또 개요 페이지는 트레이스가 제한 프리뷰라고 하지만 트레이스 빠른 시작에는 그
말이 없고 일반 기능처럼 예제를 보여 준다.[^infra-overview][^infra-traces]
트레이스 ID, 스팬의 부모와 자식 관계, 워터폴 화면,
서비스 사이의 컨텍스트 전파를 설명하는 페이지는 문서 목록에 없다.
스팬을 만드는 코드만 있고 보는 화면은 설명이 없어서,
분산 추적으로 쓸 수 있는지는 문서만으로 가릴 수 없다.

### 비용: 무료로 어디까지 쓸 수 있는가

Sentry를 Statsig로 바꾸려는 이유가 비용이라면 무료 범위가 판단의 중심이다.
2026년 11월 7일 기준으로 각 사의 가격 페이지에 적힌 무료 범위를 나란히 놓았다.
단위가 서로 달라서 숫자를 직접 비교할 수는 없다.

| 항목          | Statsig Developer(무료)                        | Sentry Developer(무료)                       | GlitchTip Free(무료)                      |
| ------------- | ---------------------------------------------- | -------------------------------------------- | ----------------------------------------- |
| 월 이벤트     | 계량 이벤트 200만 개[^pricing]                 | 오류 5천 건[^sentry-pricing]                 | 이벤트 1,000개[^glitchtip-home]           |
| 로그          | 별도 한도가 적혀 있지 않다[^pricing]           | 5GB[^sentry-pricing]                         | 가격 페이지에 한도 없음                   |
| 트레이스      | 별도 한도가 적혀 있지 않다[^pricing]           | 스팬 500만 개[^sentry-pricing]               | 가격 페이지에 한도 없음                   |
| 세션 리플레이 | 월 5만 개[^pricing]                            | 50개[^sentry-pricing]                        | 없음                                      |
| 사용자(좌석)  | 무제한[^pricing]                               | 1명[^sentry-pricing]                         | 가격 페이지에 제한 없음                   |
| 보존          | 분석 1년[^pricing]                             | 30일 조회[^sentry-pricing]                   | 30일[^glitchtip-home]                     |
| 유료 첫 단계  | Pro 월 150달러, 이벤트 500만 개 포함[^pricing] | Team 월 26달러, 오류 5만 건[^sentry-pricing] | Small 월 15달러, 10만 건[^glitchtip-home] |

읽을 때 조심할 점이 셋 있다.
첫째, Statsig의 200만은 오류가 아니라 계량 이벤트(metered events)다.
가격 페이지 FAQ는 SDK로 기록한 로그 이벤트, 지표 가져오기, 부분 출시 플래그의 노출을 계량 이벤트로 정의한다.[^pricing]
`auto_capture::error` 같은 자동 수집 오류 이벤트가 이 계량에 들어가는지는 가격 페이지와 Infra Analytics 문서 어디에도 적혀 있지 않다.
들어간다면 오류 한 건이 이벤트 한 개를 쓰므로 같은 월 200만이 오류 수백만 건처럼 보이겠지만,
같은 한도를 페이지뷰와 클릭 같은 자동 수집 이벤트와 나누어 쓴다는 점이 함정이다.
이는 이 문서의 추정이다.
둘째, 무료 한도를 넘었을 때의 동작이 Sentry와 다르다.
Statsig FAQ는 Developer에서 한도를 넘으면 신용카드를 넣으라는 안내가 뜨고,
Developer에 머물면 게이트와 설정 타기팅은 계속 동작하되 지표 리프트 계산이 멈춘다고 적는다.[^pricing]
오류 수집 자체가 멈추는지는 적혀 있지 않다.
셋째, Statsig의 유료 첫 단계가 가장 비싸다.
오류 추적만 필요한 팀에게 Pro 월 150달러는 Sentry Team 월 26달러나 GlitchTip Small 월 15달러의 여러 배다.
Pro의 초과분은 이벤트 1,000개당 0.05달러, 곧 100만 개당 50달러다.[^pricing]
Sentry의 Team 초과 요금은 가격 페이지에 금액이 없어서 비교할 수
없다.[^sentry-pricing]

여기서 비용만 보고 나오는 결론은 이렇다.
무료 범위 안에서 웹 오류와 환경 정보를 제품 지표와 함께 보는 것이 목적이고 월 이벤트가 수백만 건 이하라면 Statsig Developer로 0원이 가능해 보인다.
다만 이는 오류 이벤트가 계량 한도 안에서 정상 수집된다는 가정 위에 있다.
오류를 이슈로 묶고 담당자를 지정하고 소스맵을 적용하는 일이 필요하다면,
앞 절의 판정처럼 그 기능이 확인되지 않아서 무료인 것이 곧 대체라는 뜻은 아니다.
오류 추적만을 싸게 하려는 목적이라면 Sentry 호환 SDK를 받는 GlitchTip이 월 15달러에 10만 건을 주고,
직접 호스팅하면 소프트웨어 비용은 없다.[^glitchtip-home]
GlitchTip은 [별도 문서](../devops/glitchtip.md)에 정리했다.

### Sentry를 대체하기 전의 점검 항목

문서만으로는 가릴 수 없는 것이 많아서 Sentry를 대신하기 전에 아래를 실제
계정에서 확인해야 한다.

- `auto_capture::error` 이벤트의 필드와 스택 형식이 운영 빌드(압축된 번들)에서 읽을 수 있는지, 소스맵이 적용되는지.
- 서버 예외를 `forwardLogLineEvent`로 보냈을 때 스택이 로그 탐색기에서 검색과 묶음이 되는지.
- 같은 오류가 반복될 때 이슈 단위로 세는 화면이 있는지, 오류율 알림을 건 수 있는지.
- 기기 모델과 앱 버전이 필요한 모바일 앱에서 어떤 값이 실제로 들어오는지, 크래시 보고를 받는지.
- 자동 수집 오류와 로그 이벤트가 계량 이벤트로 세어지는지, 사용량 화면(Usage & Billing)에서 오류 이벤트가 따로 보이는지, 월 200만을 넘으면 오류 수집이 멈추는지.
- 트레이스 프리뷰에 접근해 서비스 사이의 호출이 하나의 트레이스로 이어지는지, 보존 기간과 한도와 요금이 얼마인지.
- 기존 OpenTelemetry 설정이 JSON 인코딩과 `statsig-api-key` 헤더 조건에서 그대로 동작하는지.

이 중 앞의 셋이 만족되지 않으면 Statsig는 Sentry의 대체가 아니라 보완이다.
웹 오류와 환경 정보를 제품 지표와 한곳에서 보고 싶다는 목적에는 맞고,
오류를 이슈로 관리하고 서비스 사이의 호출을 따라가야 한다면 Sentry나 별도의 추적
도구를 함께 두는 편이 안전하다.
이는 이 문서의 해석이며, 문서가 이 용도를 보증하거나 부인한 것은 아니다.

## 트레이드오프와 함정

- 초기화 지연. 클라이언트에서 await 방식은 첫 화면이 늦고,
  await하지 않는 방식은 깜빡임을 만든다.[^init]
- 안정 ID 불일치. 로그인 전에는 안정 ID로, 후에는 사용자 ID로 배정하면
  같은 사람이 다른 그룹을 받을 수 있다.[^gatevsexp]
- 노출 잡음. 렌더링마다 노출이 기록되는 훅이 있다.[^react]
  또 0%와 100% 규칙은 기본으로 노출을 기록하지 않아서
  완전 출시 후에는 분석 데이터가 끊긴다.[^exposures]
- 오래된 게이트. 보관되거나 삭제된 게이트는 조용히 거짓이 된다.[^ev]
- 비용 구조. 가격 페이지 FAQ는 플래그와 설정 확인은 무제한이고,
  측정되는 이벤트는 지표 증가(Metric Lifts)를 켠 게이트의 부분 출시 노출과
  로그 이벤트와 지표라고 설명한다.
  노출은 클라이언트 60분, 서버 1분 단위로 중복을 제거한다.[^pricing]
  그런데 문서 FAQ는 게이트나 실험 확인과 이벤트가 모두 과금 대상이라고 적어
  두 설명이 어긋난다.[^faq]
  어느 쪽이 맞는지는 두 문서만으로 가릴 수 없다.
- 문서 오류. 앞서 본 패키지 이름, 게이트 이름, 메서드 이름의 불일치가 있어
  예제는 복사하기 전에 타입 정의와 맞춰 봐야 한다.[^tutorial][^faq]

- 반영 지연. 서버 SDK는 기본 10초 간격으로 폴링하므로 콘솔 변경이 인스턴스마다
  다른 시점에 닿는다.[^cvs]
- 조용한 초기화 실패. 규칙을 받지 못해도 앱은 뜨고 게이트는 기본으로 닫혀
  있다.[^nodecore]
- 장애 중의 신규 기동. 이미 뜬 서버는 마지막 값으로 버티지만 새 서버는 받을 규칙이
  없다.[^datastore]
- 프로세스 분기. fork하는 서버에서는 자식 프로세스의 SDK 초기화를 따로 챙겨야
  한다.[^pycore-doc]
- 큰 ID 목록의 별도 주기. 1,000개를 넘는 ID 목록 세그먼트는 기본 60초 간격으로
  갱신된다(Node 문서).[^nodecore]
- Java의 네이티브 라이브러리. uber JAR이 아니면 플랫폼별 의존성을 직접 넣어야
  한다.[^javacore-doc]

경쟁 제품과의 비교는 Statsig 자신의 마이그레이션 안내에서 확인한 만큼만 쓴다.
LaunchDarkly에서 옮길 때 플래그 소유자와 태그와 팀과 변경 이력은 옮겨지지 않고,
큰 ID 목록 세그먼트도 자동으로 옮겨지지 않는다.[^migrate-ld]

## 도입 체크리스트

- 클라이언트 키와 서버 키를 구분해 저장했는가.
- 초기화 전략과 로딩 중 화면을 정했는가.
- 코드의 게이트 문자열이 콘솔의 ID와 같은가.
- 환경 단계를 개발과 운영에서 다르게 지정했는가.
- 게이트마다 담당자와 정리 시한을 정했는가.
- 완전 출시 뒤 코드의 분기를 제거하는 작업을 일정에 넣었는가.
- 테스트에서 오버라이드로 값을 고정했는가.
- 노출 이벤트 양을 한 달 뒤 청구와 대조할 계획이 있는가.
- 서버 SDK의 규칙 동기화 간격이 kill switch에 허용하는 지연과 맞는가.
- 초기화 실패를 감지해 준비 상태 점검과 알림에 연결했는가.
- 게이트 이름이 켰을 때 새로운 일이 일어나는 방향인가.
- 서버에서 한 요청 안의 게이트 결과를 한 번만 구해 쓰는가.
- 프로세스를 나누는 서버에서 프로세스마다 SDK를 초기화하는가.
- Statsig 장애 중에 새 인스턴스가 뜨는 경우를 위한 DataStore나 Forward Proxy를
  정했는가.
- Java에서 uber classifier나 플랫폼별 네이티브 의존성을 넣었는가.
- 서버가 bootstrap으로 넘기는 값의 신선도를 SSR 페이지에서 따져 보았는가.

## 분석

### 이 홈페이지의 핵심 메시지는 “도구 통합이 곧 속도다”라는 등식이다

홈페이지가 나열한 8개 기능은 표면적으로는 서로 다른 제품 카테고리다.
실험 플랫폼, 피처 플래그 서비스, 제품 분석, 세션 리플레이는
각각 독립된 SaaS 시장을 이루고 있고, 카테고리마다 강력한 단독 경쟁자가 있다.
Statsig의 포지셔닝은 이들을 한 플랫폼에 모으는 것 자체를 가치로 제시한다.
Notion의 “30배”, Ancestry의 “9배” 같은 지표는 기능의 우수성이 아니라
통합이 만들어낸 속도를 증거로 내세운다.

이 등식에는 숨은 전제가 있다.
실험이 느린 이유가 도구의 성능이 아니라 도구 사이의 마찰이라는 가정이다.
피처 플래그, 실험 설정, 분석 대시보드가 서로 다른 시스템에 흩어져 있으면
한 번의 실험을 돌리는 데 여러 팀과 여러 도구를 거쳐야 한다.
Statsig는 그 왕복을 없애는 것을 팔고 있다.
“데이터 과학자 시간 50% 감소”라는 Brex 지표가 정확히 이 지점을 겨냥한다.

### 인프라 수치는 신뢰가 아니라 규모의 증거로 배치되어 있다

하루 1조 이벤트, 월 25억 실험 대상자, 99.99% 가동률, 1ms 미만 지연이라는
네 숫자는 단순한 자랑이 아니다.
실험 플랫폼을 도입하려는 조직이 가장 먼저 걱정하는 것은
“우리 트래픽 규모를 감당하는가”와 “평가 지연이 사용자 경험을 해치지 않는가”다.
1ms 미만 지연은 피처 플래그 평가가 요청 경로(request path)에 들어가도
체감되지 않는다는 약속이고, 99.99%는 플래그 시스템 장애가 곧 서비스 장애가 되는
공포에 대한 답이다.

이 수치 배치는 의도적이다.
홈페이지는 기능 설명보다 먼저 규모와 안정성을 제시함으로써,
“이미 검증된 인프라”라는 인상을 만든다.
후기에 OpenAI의 ChatGPT 엔지니어링 관리자의 말을 싣는 것도 같은 맥락이다.
가장 까다롭고 빠르게 움직이는 조직이 쓴다는 사실 자체가 기술 검증을 대신한다.
다만 OpenAI는 2025년 9월 이후 고객이 아니라 Statsig의 원래 팀이 합류한 회사이고,
제품은 다시 Amplitude로 넘어갔다.[^openai-blog][^amplitude-blog]
후기가 그 사이의 시간을 말해 주지 않는다는 점은 비평에서 다룬다.

### 피처 플래그를 독립 제품이 아니라 진입점으로 배치한 전략

Statsig는 피처 플래그를 8개 기능 중 하나로 나열하지만,
플랫폼 구조상 피처 플래그는 다른 모든 기능으로 들어가는 문이다.
플래그로 노출을 제어하는 순간, 그 노출 데이터가 곧 실험의 처리/대조군이 되고,
같은 데이터가 제품 분석과 세션 리플레이의 분석 단위가 된다.
즉 피처 플래그는 데이터를 플랫폼 안으로 끌어들이는 입구 역할을 한다.

이 설계는 경쟁 구도에서 중요하다.
LaunchDarkly도 플래그에 지표를 묶는 Experimentation 기능을 문서에 두고 있어서,
플래그 제품은 측정을 다른 도구로 넘긴다는 구분은 더 이상 맞지 않는다.[^ld-exp]
Statsig는 플래그를 입구로 삼아 실험과 분석까지 한 플랫폼에 묶는다.
홈페이지가 피처 플래그를 전면에 내세우지 않는 것은,
그것이 목적이 아니라 더 큰 통합으로 가는 경로이기 때문이다.

### Gate라는 이름은 제품의 계보를 드러낸다

Statsig 문서는 gate라는 이름의 이유를 설명하지 않지만, 창업자의 2021년 글은
Facebook에서 매일 쓰던 도구 셋 가운데 첫째로 Gatekeeper를 꼽는다.[^why-statsig]
나머지 둘은 빠른 실험과 지표 도구(Deltoid)다.[^why-statsig]
이 구성은 홈페이지의 8개 기능 통합과 닮았다.
이름과 제품 구성 모두 Facebook의 개발 인프라를 바깥에 파는 구조로 읽힌다.
이는 이 문서의 해석이다.

### 서버 SDK의 설계는 최신성보다 가용성을 택한다

서버 SDK는 규칙을 메모리에 두고 로컬에서 평가하므로 평가 호출이 네트워크에
의존하지 않는다.[^cvs]
Statsig API가 장애여도 마지막으로 받은 값으로 계속 답한다.[^datastore]
그 대가는 최신성이다.
변경은 폴링 간격만큼 늦게 닿고 인스턴스마다 시점이 다르다.[^cvs]
요청 경로에서 평가가 빠르고 안정적인 이유와 kill switch가 즉시 듣지 않는 이유가
같은 설계에서 나온다.
이는 이 문서의 해석이다.

## 비평

### 성과 배수는 출처와 기준선을 숨긴 채 제시된다

“30배”, “9배”, “50% 감소” 같은 숫자는 강력해 보이지만,
홈페이지 본문은 이 숫자가 무엇 대비 무엇인지를 밝히지 않는다.
사례 페이지를 열어 보면 기준선이 일부 나온다.
Notion의 “실험 속도 30배”는 분기당 한 자릿수에서 수백 건으로 늘어난 것이고,
이전에는 자체 도구가 있었는데 플래그를 일일이 붙이는 데 시간이 걸리고
겹치지 않게 실험을 돌리기 어려웠다고 한다.[^notion]
Notion은 도구가 아예 없던 팀이 아니었다.
비교 대상은 도구의 부재가 아니라 한계가 분명한 자체 도구다.
그래도 분기당 한 자릿수라는 기준선이 낮다는 사실은 남고,
기준선이 낮을수록 배수가 커진다는 점은 그대로다.

이런 배수는 마케팅 지표의 전형적 함정을 안고 있다.
기준선이 낮을수록 배수는 극적으로 커진다.
연 70건에서 600건으로 늘었다는 Ancestry 사례도,
실험 건수의 증가가 곧 제품 성과의 증가를 의미하지는 않는다.
같은 사례 페이지는 성장팀이 4명의 소규모 팀에서
25명으로 6배 커졌다고 적는다.[^ancestry]
실험이 9배 늘 때 실험을 설계하고 분석하는 사람도 6배 늘었다면,
증가의 얼마가 도구 덕분이고 얼마가 인력 덕분인지는 분리되지 않는다.
Brex의 “데이터 과학자 시간 50% 감소”도 이전에 쓰던 다른 플랫폼과의 비교이고,
도구 교체 효과와 통합 효과를 가르는 설명은 없다.[^brex]
의미 없는 실험을 600건 돌리는 것은 70건의 좋은 실험보다 나쁠 수 있다.
홈페이지는 “속도”를 미덕으로 전제하지만, 속도가 곧 가치라는 등식 자체가
검증되지 않은 채 제시된다.

### 8개 기능의 통합은 강점이자 잠금(lock-in)의 다른 이름이다

모든 기능을 한 플랫폼에 모으는 것은 마찰을 줄이지만,
동시에 그 플랫폼에서 빠져나오기를 극도로 어렵게 만든다.
피처 플래그, 실험 데이터, 분석 대시보드, 세션 리플레이가 한 시스템에 얽히면,
이 중 하나만 다른 도구로 옮기는 것이 거의 불가능해진다.
홈페이지가 자랑하는 “통합”은 고객 입장에서는 “전환 비용”이다.

이 잠금은 인프라 수치와 결합될 때 더 강해진다.
하루 1조 이벤트가 이미 Statsig를 통과하고 있다면,
그 데이터 파이프라인을 재구축하는 비용은 천문학적이다.
Warehouse Native 모드가 “데이터는 당신 것”이라는 인상으로 이 우려를 누그러뜨리려
하지만, 분석 로직과 실험 설계가 Statsig 플랫폼에 묶여 있는 한
데이터의 물리적 위치는 잠금의 본질을 바꾸지 못한다.

### 홈페이지는 “왜 통합이어야 하는가”를 끝내 논증하지 않는다

홈페이지의 모든 메시지는 통합이 좋다는 결론을 전제한다.
그러나 통합이 항상 옳은 선택은 아니다.
각 카테고리의 단독 강자(LaunchDarkly, FullStory 등)를 조합해 쓰는 것이
특정 조직에는 더 나을 수 있다.
각 영역에서 가장 깊은 기능을 쓰고, 필요한 부분만 연결하는 전략 말이다.

홈페이지는 이 대안을 전혀 언급하지 않는다.
통합 플랫폼의 약점은 각 기능이 단독 제품만큼 깊지 못할 수 있다는 점이다.
Statsig의 세션 리플레이가 FullStory만큼 정교한가?
제품 분석이 Amplitude만큼 풍부한가?
이 질문은 이제 같은 회사 안의 질문이 되었다. Amplitude가
Statsig를 넘겨받았기 때문이다.[^amplitude-blog]
홈페이지는 “다 된다”고 말할 뿐, 각 기능의 깊이를 단독 경쟁자와 비교하지 않는다.
“하나로 충분하다”는 주장은 매력적이지만, 그 충분함의 기준은 제시되지 않는다.

### 홈페이지는 소유 구조가 두 번 바뀐 사실을 한 줄로만 말한다

맨 위 띠의 Amplitude 가족이라는 말과, 후기 목록에 남은 OpenAI의 목소리와,
Statsig 블로그의 OpenAI 합류 글 머리말이 이 이력을 보여 주는 전부다.
홈페이지의 본문은 누가 제품을 만들고 있는지를 말하지 않는다.
정작 도입 판단에 영향을 주는 정보다.

Amplitude의 발표는 원래 팀을 OpenAI에 남기고
Amplitude가 브랜드와 고객을 가져온다고 밝힌다.[^amplitude-blog]
Optimizely의 CEO Alex Atzberger는 Amplitude가 코드는 받고 인재는
받지 못했다며 이를 운전자 없는 경주용 자동차에 견주었다고 한다.
이는 경쟁사 CEO의 말이고,
그 전달도 MarTech 기사를 옮긴 ORM News 글을 거쳤다.[^orm]
Amplitude 쪽 서술은 다르다.
원래 팀이 코드베이스와 운영을 설명해 주었고
Amplitude 소속 약 50명이 유지한다는 것이다.[^phase1]
어느 쪽이 맞는지는 두 서술만으로 판단할 수 없다.
다만 두 서술이 다르다는 점,
그리고 홈페이지가 그 차이를 다루지 않는다는 점은 분명하다.

후기도 시점이 다르다.
OpenAI 엔지니어링 관리자의 후기는 OpenAI를 고객으로 둔 시기의 말일 수 있다.
고객 후기에 날짜가 없어서
지금 읽는 사람은 어느 소유 구조 아래의 말인지 알 수 없다.

### 실시간이라는 표현에 반영 지연의 수치가 없다

Feature flag 개요는 코드를 다시 배포하지 않고 제품 동작을 실시간으로 바꾼다고
소개한다.[^ffoverview]
서버 SDK는 기본 10초 간격으로 폴링한다.[^cvs]
콘솔에서 저장한 뒤 SDK의 메모리에 닿기까지의 지연은 어느 문서에도 수치로 적혀
있지 않다.
kill switch에 의존하는 팀이 가장 알고 싶은 값이 빠져 있고, 실시간의 정의는 독자가
폴링 간격에서 추정해야 한다.

### 서버 SDK의 문서와 패키지가 어긋나는 곳이 많다

Java 문서는 `StatsigUser.builder()`와 사용자 ID 문자열을 받는 `checkGate`를 예로
들지만 0.24.0 패키지에는 그 시그니처가 없다.[^javacore-doc]
Node 문서는 `Statsig.overrideGate`를 정적 호출로 적지만 타입 정의에서는 인스턴스
메서드다.[^nodecore]
Node 옵션 표의 `fallbackToStatsig`는 같은 문서와 타입 정의에서
`fallbackToStatsigApi`로 나온다.[^nodecore]
가격 페이지와 FAQ는 과금 대상 정의가 다르다.[^pricing][^faq]
서버 SDK가 세대를 넘어가는 중이라 생긴 어긋남일 수 있으나, 예제를 복사해 쓰는
독자가 먼저 마주친다.

## 인사이트

### 실험 플랫폼의 통합은 “데이터 중력”이 만드는 필연적 수렴이다

Statsig가 8개 기능을 한 곳에 모은 것은 마케팅 선택처럼 보이지만,
더 깊은 차원에서는 데이터 중력(data gravity)의 결과다.
실험, 피처 플래그, 분석은 모두 같은 이벤트 스트림을 소비한다.
사용자가 무엇을 보고 무엇을 클릭했는가라는 동일한 데이터를,
서로 다른 도구가 각자 수집하면 정의가 어긋나고 중복이 쌓인다.
한 번 수집한 데이터를 여러 용도로 재사용하려는 압력이
자연스럽게 통합 플랫폼을 끌어당긴다.

이것이 가져올 2차 효과는 시장의 재편이다.
단독 카테고리 강자들도 인접 기능으로 확장할 수밖에 없다.
LaunchDarkly가 플래그에서 실험으로 넓어진 흐름과,
제품 분석 회사인 Amplitude가 2026년 5월
Statsig의 브랜드와 고객과 플랫폼을 가져간 일은
경쟁 대응이 아니라 데이터 중력에 대한 같은 반응이다.[^ld-exp][^amplitude-blog]
결국 이 시장은 여러 단독 제품의 공존이 아니라,
같은 데이터를 두고 통합 플랫폼들이 부딪히는 구도로 수렴한다.
Statsig의 포지셔닝은 그 수렴을 먼저 선언한 것이다.

### “실험 속도”라는 지표는 측정 가능성이 만든 대리 목표다

홈페이지가 자랑하는 “9배”, “30배”의 공통 단위는 실험 건수다.
왜 하필 건수인가?
제품 성과의 진짜 지표는 매출, 리텐션, 사용자 만족이지만,
이것들은 실험 도구 하나의 기여로 분리해 측정하기 어렵다.
반면 실험 건수는 깔끔하게 셀 수 있다.
측정 가능한 것이 목표가 되는 전형적인 굿하트의 법칙(Goodhart's law) 패턴이다.

이 대리 목표는 위험한 인센티브를 만든다.
“실험 속도”가 성공 지표가 되면, 조직은 실험을 많이 돌리는 것 자체를 추구한다.
질 낮은 실험, 통계적으로 무의미한 결과, 잘못 설계된 가설이 양산된다.
도구가 마찰을 없앨수록 나쁜 실험의 비용도 낮아지기 때문이다.
Statsig가 파는 “속도”는 좋은 실험 문화가 이미 있는 조직에서는 가속이지만,
실험 규율이 없는 조직에서는 쓰레기를 더 빨리 만드는 장치가 된다.
홈페이지는 도구가 문화를 대체할 수 없다는 이 한계를 말하지 않는다.

### 피처 플래그를 “공짜 입구”로 두는 전략은 메트칼프의 법칙을 노린다

Statsig의 “가장 관대한 무료 티어”는 단순한 가격 정책이 아니라
플랫폼 채택을 위한 침투 전략이다.
피처 플래그는 도입 장벽이 가장 낮은 기능이다.
개발자가 부담 없이 플래그 하나를 넣는 순간,
그 노출 데이터가 플랫폼으로 흘러들고,
한 번 데이터가 들어오면 실험과 분석으로 확장하는 것은 추가 설정만 남는다.

이 전략의 본질은 네트워크 효과를 조직 내부에 만드는 것이다.
한 팀이 플래그를 쓰기 시작하면, 그 데이터를 공유하는 인접 팀도 같은 플랫폼을
쓰는 것이 유리해진다.
실험 정의, 메트릭, 세그먼트가 한 곳에 모일수록 플랫폼의 가치가 제곱으로 커진다.
무료 티어로 입구를 넓게 열어두는 것은,
조직 안에서 임계 질량(critical mass)을 넘기면 잠금이 자동으로 완성되기 때문이다.
즉 Statsig의 가격 정책은 관대함이 아니라,
초기 마찰을 없애 데이터 중력과 네트워크
효과를 동시에 작동시키려는 정교한 설계다.

### 제품과 팀이 갈라지면 남는 것은 계약과 이식성이다

이번 사례는 소프트웨어 공급자의 인수에서 흔치 않은 모양이다.
브랜드와 고객과 코드는 한 회사로, 코드를 만든 사람들은 다른 회사로 갔다.
고객이 계약한 것은 제품이지만
고객이 의지해 온 것은 그 제품을 계속 고치던 팀이었다.
Amplitude가 6월 글에서 인계에 여섯 주를 쓰고
원래 팀에게서 문서를 받았다고 적은 것은
이 간극을 인정한 것으로 읽을 수 있다.[^phase1]

그러므로 도입 판단은 기능 비교에서 한 걸음 더 나아가야 한다.
누가 이 제품의 로드맵을 쥐는가,
공급자가 바뀌면 가격과 데이터 구조가 바뀔 수 있는가,
빠져나올 때 무엇을 가지고 나갈 수 있는가를 묻는 일이다.

이 점에서 앞서 본 잠금 논의가 구체적인 질문으로 바뀐다.
웨어하우스 네이티브 배포는 이벤트 데이터가 고객의 웨어하우스에 남는다는 점에서
이식성을 높인다.
오픈소스를 내세우는 SDK도 클라이언트 쪽의 이탈 비용을 낮춘다.
그러나 실험 정의와 메트릭과 세그먼트가 플랫폼에 있다면 그것은 가져갈 수 없다.
가져갈 수 있는 형식으로 내보내는 경로가 있는지를 도입 전에 시험해 보는 것이
소유 구조가 두 번 바뀐 제품을 쓰는 가장 현실적인 보험이다.
이는 이 문서의 제안이다.

### 인수 발표의 약속은 소유자가 바뀌어도 이어지는 약속이 아니다

OpenAI의 2025년 글은 Statsig가 독립적으로 운영되고 통합은 신중하게 이뤄진다고
약속했다.[^oai]
8개월 뒤 제품은 다른 회사의 소유가 되었고 새 소유자 Amplitude는 더 통합된
로드맵을 만들겠다고 말한다.[^amplitude-blog]
앞 소유자의 약속이 새 소유자를 묶는지는 발표문이 아니라 고객의 계약에 달려 있고,
두 발표문은 그 점을 다루지 않는다.
고객이 기댈 수 있는 것은 공급자의 발표가 아니라 계약서에 적힌 가격과 데이터
처리와 종료 조건이다.
이는 이 문서의 해석이다.

### kill switch의 속도는 동기화 방식이 정한다

플래그를 끈다는 말은 같아도 서버 SDK에서는 폴링 간격만큼, 클라이언트에서는
세션이 갱신될 때까지 걸린다.[^cvs]
그래서 kill switch의 설계는 콘솔의 버튼이 아니라 SDK의 동기화 주기와 장애 시
동작을 함께 보는 일이다.
허용 가능한 지연을 먼저 정하고 간격과 스트리밍과 앱 안의 차단 장치를 그 값에
맞춰 고르는 순서가 맞다.
이는 이 문서의 제안이다.

---

[^openai-blog]: Statsig, [Statsig is joining OpenAI](https://www.statsig.com/blog/openai-acquisition), 2025-09-02

[^amplitude-blog]: Amplitude, [Amplitude and Statsig partnership](https://amplitude.com/blog/amplitude-and-statsig-partnership), 2026-05-05

[^phase1]: Statsig, [Statsig + Amplitude: The drop on Phase 1](https://www.statsig.com/blog/statsig-amplitude-phase-1), 2026-06-17

[^blog-index]: Statsig, [Statsig Blog | The authoritative source for data-driven insights](https://www.statsig.com/blog)

[^orm]: ORM News, [Amplitude Partners with Statsig, Raising Customer Concerns](https://orm-tech.com/news/20260508-amplitude-acquires-statsig-assets-in-2026-partnership/), 2026-05-08

[^pricing]: Statsig, [Statsig | The modern product development platform](https://www.statsig.com/pricing)

[^notion]: Statsig, [Statsig customer story - Notion went from single-digit to hundreds of experiments per quarter](https://www.statsig.com/customers/notion)

[^ancestry]: Statsig, [Statsig customer story - Ancestry goes from 70 to 600 annual experiments](https://www.statsig.com/customers/ancestry)

[^brex]: Statsig, [Statsig customer story - How Brex’s data teams achieved a +50% time efficiency gain](https://www.statsig.com/customers/brex)

[^lime]: Statsig, [Statsig customer story - Lime decreased refunds by 20% and started measuring the impact of every rollout](https://www.statsig.com/customers/lime)

[^vijayer]: <https://news.ycombinator.com/item?id=26629439>

[^dantihanyi]: <https://news.ycombinator.com/item?id=48029407>

[^ev]: Statsig Docs, [How Evaluation Works](https://docs.statsig.com/sdks/how-evaluation-works)

[^cvs]: Statsig Docs, [Client vs Server SDKs](https://docs.statsig.com/sdks/client-vs-server)

[^init]: Statsig Docs, [Initialization](https://docs.statsig.com/client/concepts/initialize)

[^create]: Statsig Docs, [Create a Feature Gate](https://docs.statsig.com/feature-flags/create)

[^cond]: Statsig Docs, [Conditions](https://docs.statsig.com/feature-flags/conditions)

[^overrides]: Statsig Docs, [Overrides](https://docs.statsig.com/feature-flags/overrides)

[^testgate]: Statsig Docs, [Test Gate](https://docs.statsig.com/feature-flags/test-gate)

[^exposures]: Statsig Docs, [View Exposures](https://docs.statsig.com/feature-flags/view-exposures)

[^sched]: Statsig Docs, [Scheduled Rollouts](https://docs.statsig.com/feature-flags/scheduled-rollouts)

[^lifecycle]: Statsig Docs, [Feature Flags Lifecycle](https://docs.statsig.com/feature-flags/feature-flags-lifecycle)

[^stale]: Statsig Docs, [Permanent and Stale Gates](https://docs.statsig.com/feature-flags/permanent-and-stale-gates)

[^bestp]: Statsig Docs, [Best Practices](https://docs.statsig.com/feature-flags/best-practices)

[^gatevsexp]: Statsig Docs, [Feature Flags or Experiments](https://docs.statsig.com/guides/featureflags-or-experiments)

[^envs]: Statsig Docs, [Using Environments](https://docs.statsig.com/guides/using-environments)

[^testing]: Statsig Docs, [Testing](https://docs.statsig.com/guides/testing)

[^tutorial]: Statsig Docs, [Check a Gate](https://docs.statsig.com/guides/check-gate)

[^dynconfig]: Statsig Docs, [Dynamic Config](https://docs.statsig.com/dynamic-config/overview)

[^layers]: Statsig Docs, [Layers](https://docs.statsig.com/experiments/layers-overview)

[^holdouts]: Statsig Docs, [Holdouts](https://docs.statsig.com/experiments/holdouts-introduction)

[^paramstores]: Statsig Docs, [Parameter Stores](https://docs.statsig.com/client/concepts/parameter-stores)

[^servercore]: Statsig Docs, [Server Core](https://docs.statsig.com/server-core)

[^nodecore]: Statsig Docs, [Node Core](https://docs.statsig.com/server-core/node-core)

[^react]: Statsig Docs, [React](https://docs.statsig.com/client/React)

[^jssdk]: Statsig Docs, [JavaScript SDK](https://docs.statsig.com/client/javascript-sdk)

[^faq]: Statsig Docs, [FAQ](https://docs.statsig.com/faq)

[^safeguards]: Statsig Docs, [Safeguards](https://docs.statsig.com/feature-flags/safeguards-overview)

[^relpipe]: Statsig Docs, [Release Pipelines](https://docs.statsig.com/release-pipeline/overview)

[^consoleapi]: Statsig Docs, [Console API](https://docs.statsig.com/console-api/introduction)

[^cli]: Statsig Docs, [Statsig CLI](https://docs.statsig.com/statsigcli/introduction)

[^whn]: Statsig Docs, [Warehouse Native](https://docs.statsig.com/statsig-warehouse-native/introduction)

[^sessionreplay]: Statsig Docs, [Session Replay](https://docs.statsig.com/session-replay/overview)

[^prodanalytics]: Statsig Docs, [Product Analytics](https://docs.statsig.com/product-analytics/overview)

[^webanalytics]: Statsig Docs, [Web Analytics](https://docs.statsig.com/webanalytics/overview)

[^autotune]: Statsig Docs, [Autotune](https://docs.statsig.com/autotune/overview)

[^migrate-ld]: Statsig Docs, [Migrate from LaunchDarkly](https://docs.statsig.com/guides/migrate-from-launchdarkly)

[^evaluator]: GitHub, [statsig-io/node-js-server-sdk](https://github.com/statsig-io/node-js-server-sdk/blob/main/src/Evaluator.ts)

[^ld-exp]: LaunchDarkly Docs, [Experimentation](https://launchdarkly.com/docs/home/experimentation)

[^npm-react]: npm, [@statsig/react-bindings](https://www.npmjs.com/package/@statsig/react-bindings)

[^npm-nodecore]: npm, [@statsig/statsig-node-core](https://www.npmjs.com/package/@statsig/statsig-node-core)

[^pypi-pycore]: PyPI, [statsig-python-core](https://pypi.org/project/statsig-python-core/)

[^autocapture]: Statsig Docs, [Autocapture](https://docs.statsig.com/webanalytics/autocapture), 2026-11-07

[^user-object]: Statsig Docs, [User (StatsigUser) Object](https://docs.statsig.com/api/content/sdks/user), 2026-11-07

[^infra-overview]: Statsig Docs, [Infra Analytics Overview](https://docs.statsig.com/infra-analytics/overview), 2026-11-07

[^infra-start]: Statsig Docs, [Getting Started with OTEL + Statsig](https://docs.statsig.com/infra-analytics/getting-started), 2026-11-07

[^infra-traces]: Statsig Docs, [Traces Explorer Quick Start](https://docs.statsig.com/infra-analytics/send-traces), 2026-11-07

[^otel-k8s]: Statsig Docs, [Ingesting Open Telemetry Data](https://docs.statsig.com/server/concepts/open_telemetry), 2026-11-07

[^integrations]: Statsig Docs, [Integrations Overview](https://docs.statsig.com/api/content/integrations/introduction), 2026-11-07

[^sentry-pricing]: Sentry, [Pricing: Free Developer Plan, Pay as You Grow | Sentry](https://sentry.io/pricing/), 2026-11-07

[^glitchtip-home]: GlitchTip, [Open Source Error Tracking | GlitchTip](https://glitchtip.com/), 2026-11-07

[^oai]: OpenAI, [Vijaye Raji to become CTO of Applications with acquisition of Statsig](https://openai.com/index/vijaye-raji-to-become-cto-of-applications-with-acquisition-of-statsig/), 2025-09-02

[^tc]: TechCrunch, [OpenAI acquires product testing startup Statsig and shakes up its leadership team](https://techcrunch.com/2025/09/02/openai-acquires-product-testing-startup-statsig-and-shakes-up-its-leadership-team/), 2025-09-02

[^verge]: The Verge, [OpenAI starts building out its app team](https://www.theverge.com/openai/769325/openai-statsig-acquisition-executive-moves), 2025-09-02

[^geekwire]: GeekWire, [OpenAI acquires Statsig for $1.1B, names CEO to key role in surprise exit for Seattle-area unicorn](https://www.geekwire.com/2025/openai-acquires-statsig-for-1-1b-names-ceo-to-key-exec-role-in-surprise-exit-for-seattle-area-unicorn/), 2025-09-02

[^amp-statsig-page]: Amplitude, [Amplitude and Statsig partnership](https://amplitude.com/statsig), 2026-12-02

[^amp-docs]: Statsig Docs, [Amplitude](https://docs.statsig.com/integrations/data-connectors/amplitude), 2026-12-02

[^updates]: Statsig, [Product Updates](https://www.statsig.com/updates), 2026-12-02

[^color-nov]: Statsig, [Scaling up | Color Commentary, Nov 2026](https://www.statsig.com/blog/color-commentary-nov-2026), 2026-11-11

[^agentexp]: Statsig, [Introducing Agent Experimentation: From better evals to better products](https://www.statsig.com/blog/introducing-agent-experimentation), 2026-11-17

[^why-statsig]: Statsig, [Why we started Statsig](https://www.statsig.com/blog/why-we-started-statsig), 2021-03-17

[^rapid-fb]: Engineering at Meta, [Rapid release at massive scale](https://engineering.fb.com/2017/08/31/web/rapid-release-at-massive-scale/), 2017-08-31

[^fowler]: Pete Hodgson, [Feature Toggles (aka Feature Flags)](https://martinfowler.com/articles/feature-toggles.html), 2017-10-09

[^ffoverview]: Statsig Docs, [Feature Flags](https://docs.statsig.com/feature-flags/overview)

[^debugging]: Statsig Docs, [SDK Debugging](https://docs.statsig.com/sdks/debugging)

[^fproxy]: Statsig Docs, [Forward Proxy](https://docs.statsig.com/server/concepts/forward_proxy)

[^datastore]: Statsig Docs, [Server Data Stores / Data Adapter](https://docs.statsig.com/server/concepts/data_store)

[^javacore-doc]: Statsig Docs, [Java Server SDK](https://docs.statsig.com/server-core/java-core)

[^pycore-doc]: Statsig Docs, [Python Server SDK](https://docs.statsig.com/server-core/python-core)

[^npm-jsclient]: npm, [@statsig/js-client](https://www.npmjs.com/package/@statsig/js-client)

[^maven-java]: Maven Central, [com.statsig:javacore](https://central.sonatype.com/artifact/com.statsig/javacore)

[^hn25-thread]: <https://news.ycombinator.com/item?id=45106981>

[^hn25-bertil]: <https://news.ycombinator.com/item?id=45109491>

[^hn25-2d30]: <https://news.ycombinator.com/item?id=45109842>

[^hn25-navs]: <https://news.ycombinator.com/item?id=45111944>

[^hn25-chambers]: <https://news.ycombinator.com/item?id=45108733>

[^hn26-sells]: <https://news.ycombinator.com/item?id=48028647>

[^akikisai]: <https://news.ycombinator.com/item?id=48073588>
