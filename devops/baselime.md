# Baselime: 개발자용 클라우드 observability 플랫폼

<https://baselime.io/>

HN 토론: <https://news.ycombinator.com/item?id=33398622> (3점, 0개 댓글)

## 소개

Baselime은 로그, 지표, distributed tracing으로 사용자에게 영향이 가기 전에
문제를 탐지하고, 진단하고, 해결하게 해 주는 observability 플랫폼이다.
홈페이지의 문구는 개발자를 위해 만든 클라우드 observability라는 것이고,
검색용 설명에는 wide event도 함께 적혀 있다.
가입에는 신용카드가 필요 없고 무료라고 안내한다.

홈페이지 맨 위에는 Baselime이 Cloudflare에 합류했다는 공지 배너가 걸려 있다.
이 공지에 해당하는 Cloudflare의 글은 2024년 4월 5일에
Boris Tane과 Rita Kozlov의 이름으로 올라왔다.[^cloudflare]
홈페이지의 블로그 목록은 Boris Tane을 Baselime의 창업자로 소개한다.
그는 Cloudflare 글에서 Baselime을 2년 전에 시작했다고 썼고,
목표는 모든 개발자가 서버리스 애플리케이션을 만들고, 배포하고, 거기서
배우게 해 문제가 되기 전에 해결하는 것이었다고 설명했다.[^cloudflare]

## 주요 기능

### 탐지: 실시간 error tracking

홈페이지는 사용자가 버그를 알려 주기를 바라지 말라고 말한다.
Baselime이 로그, trace, wide event에서 오류를 실시간으로 자동 추적한다는 것이다.

error tracking 전용 페이지는 이를 SDK 없이 한다고 설명한다.
앱이 로그, trace, wide event를 내보내면 Baselime이 그 안의
오류를 맥락과 함께 뽑아 알려 주고,
오류를 낸 코드의 줄로 이어지는 링크도 준다고 한다.[^error-tracking]
SDK로 앱을 부풀리지 않는다는 점을 장점으로 내세운다.[^error-tracking]

### 조사: 빠른 쿼리 엔진

홈페이지는 수백만 개의 로그, 지표, trace를 밀리초 안에 검색한다고 한다.
이를 위해 ClickHouse 위에 쿼리 엔진을 만들었고, high cardinality와
high dimensionality 데이터에서도 아주 빠른 쿼리가 가능하다는 설명이다.

Cloudflare 글은 두 용어를 예로 풀어 쓴다.
high cardinality는 로그에 사용자 id나 요청 id처럼 수백만 가지 값을 가질 수 있는
필드가 있다는 뜻이고, high dimensionality는 요청의 헤더 하나하나와
데이터베이스 호출의 세부 사항까지 기록해 로그 하나가
수천 개의 키를 가질 수 있다는 뜻이다.[^cloudflare]
이 필드들로 질의할 수 있는 것이 현대 observability의
핵심이라는 것이 글의 입장이다.[^cloudflare]

### 해결: AI 코파일럿 Tux

Tux는 Observability AI Copilot으로 소개된다.
인사이트를 먼저 보여 주고, 함께 디버깅하고, 코드베이스의 수정안을 추천한다.

Tux 페이지의 예시는 느린 트랜잭션에 대한 대화다.
Tux가 trace와 연관된 로그, 아키텍처의 세부 사항을 모아 분석하고,
GET 호출의 P90이 612ms이고 특정 브라우저 사용자 에이전트에서
2288ms까지 튄다고 답한다.[^tux]
개선 방법으로는 큐로 보내는 페이로드의 크기를 점검하고, 큐, KV,
Durable Object 호출을 순차가 아닌 병렬로 하라는 제안이 나온다.[^tux]
같은 페이지는 사용 흐름을 문제 발견(Spot it), 파고들기(Dig it), 팀과
공유(Share it)의 세 단계로 나누고 영향받은 사용자 수와 다른 API 경로에서도 나는
오류인지, TypeScript로 수정을 제안해 달라는 질문을 예로 든다.[^tux]

### 제품 구성과 플랫폼

제품 메뉴는 AI Copilot Tux, Alerting, Custom Dashboards,
Distributed Tracing, Error Tracking, Logging, Observability as Code로 나뉜다.
플랫폼 항목은 Cloudflare, AWS Serverless, Vercel, OpenTelemetry다.
자료실에는 샌드박스, 문서, 블로그, 용어집, Datadog과의 비교 페이지가 있다.
라이브 샌드박스에서 제품을 먼저 써 볼 수 있다고 한다.

홈페이지에 실린 후기는 sst.dev의 핵심 유지 관리자, Vendr의 AI 책임자, Ampt의
CEO, StackFix와 Trilo의 CTO, Momento의 에코시스템 엔지니어에게서 나온 것이다.
주로 Lambda 실행의 가시성,
Vercel 앱의 디버깅과 상태 모니터링, Ask AI 기능을 칭찬한다.

## 가격

가격 페이지에는 Free 플랜 하나가 있다.
월 0달러에 월 최대 10억 개의 이벤트, 구성원,
환경, 알림 모두 무제한이고 데이터 보존은 7일이다.[^pricing]
분산 추적, 로그 관리, error tracking, 애플리케이션과 시스템 지표,
Slack과 GitHub 같은 서드파티 연동이 포함되고
지원은 기술 지원과 Baselime Slack 커뮤니티다.[^pricing]

Cloudflare 글은 이 무료화를 합류와 함께 발표했다.
Baselime을 쓰는 개발자는 계속 쓸 수 있고 지원도 받으며,
유료 기능을 모두 완전히 무료로 한다는 내용이다.[^cloudflare]

## Datadog 비교 주장

비교 페이지는 Baselime을 Datadog과 항목별로 맞세운다.
회사는 Baselime이 로그, trace, 지표, 이벤트를 하나의 화면에서 보여 주는
반면 Datadog은 15개 넘는 탭에 나눠 보여 준다고 주장한다.[^compare]
서버리스에 맞춘 OpenTelemetry 기본 지원과 엣지에서의
유일한 네이티브 OpenTelemetry 제공자라는 점도 내세운다.[^compare]
쿼리는 모든 것을 기본으로 색인해 수십억 행을 밀리초에 검색하는 반면,
색인되지 않은 데이터의 질의는 몇 시간이 걸릴 수 있다고 쓴다.[^compare]
기본 데이터 보존은 30일이고 Datadog은 trace에 15일이라고
하며, 가격은 이벤트 기준이라는 설명이다.[^compare]

## 분석

### 탐지, 조사, 해결의 세 단계가 제품의 뼈대다

홈페이지는 문제가 되기 전에 해결한다는 문장 아래 Detect,
Troubleshoot, Resolve를 나란히 둔다.
탐지는 실시간 오류 추적, 조사는 빠른 쿼리 엔진, 해결은 AI 코파일럿이 맡는다.
각 단계가 한 사람의 디버깅 흐름을 그대로 따라가며,
모든 단계의 사용자는 사람이다.

Cloudflare 글에서 Tane은 observability를 행동 없이는
저장일 뿐이라고 적었다.[^cloudflare]
비싼 도구가 쓰이지 않는 로그와 지표를 쌓는 이유가
불투명성이라는 진단이고, 그래서 파내려 가게 하지 않고
인사이트를 먼저 보여 주는 탐색형 도구를 지향했다고 한다.[^cloudflare]
세 단계는 이 방향을 화면 구성으로 옮긴 것이다.

### 높은 카디널리티를 기본으로 받는 설계

제품의 기술적 차별점은 high cardinality와
high dimensionality 데이터를 다루는 방식이다.
이벤트에 필드를 얼마든지 붙일 수 있고 모든 필드를
기본으로 색인한다는 설명이 비교 페이지에 있다.[^compare]
가격도 이벤트 수에 매겨지므로 필드가 많아져도
비용이 늘지 않는다는 구조다.[^compare]
쿼리 엔진이 ClickHouse 위에 있다는 점은 이 설계를
컬럼 저장소의 속도에 기대어 구현했다는 뜻이다.

이 방식은 wide event라는 로그 스타일과 맞물린다.
요청 하나의 모든 맥락을 이벤트 하나에 담으면 질의의 단위가 요청이 되고,
Cloudflare 글은 특정 사용자의 모든 오류와 요청을 찾고, 그 요청의 소요 시간을
계산하고, 지역별로 묶는 일을 하나의 도구에서 할 수 있다고 쓴다.[^cloudflare]

### SDK 없는 수집과 서버리스, 엣지 중심의 위치

error tracking 페이지는 별도 SDK 없이 로그와
trace에서 오류를 뽑는다고 말한다.[^error-tracking]
비교 페이지는 서버를 위해 만든 비대한 SDK가 서버리스에 맞지 않는다고 하며
콜드 스타트와 지연에 영향이 없는 OpenTelemetry 계측을 내세운다.[^compare]
계측 부담을 줄이는 것을 서버리스와 엣지에서
observability를 도입하는 핵심 조건으로 본다는 뜻이다.

플랫폼 목록의 구성도 같은 위치를 보여 준다.
Cloudflare, AWS Serverless, Vercel은 서버리스와 엣지 배포 환경이고
OpenTelemetry는 표준 계측이다.
Cloudflare 합류는 이 위치를 한 플랫폼 안으로 가져간 사건이다.

### 무료화가 가격 구조에 남긴 것

가격 페이지의 단일 Free 플랜은 이벤트 10억 건과
무제한 구성원을 포함한다.[^pricing]
Cloudflare 글은 이를 유료 기능의 완전 무료화로 설명했다.[^cloudflare]
독립 제품으로서 가격표가 사실상 사라진 것이다.

글이 그 뒤의 계획으로 든 것은 핵심 기능을 Cloudflare 생태계로 가져오는 것이다.
OpenTelemetry, 실시간 error tracking, 개발자 경험 기능부터 옮기고
Cloudflare 밖의 애플리케이션을 위한 개선도 계속한다고 했다.[^cloudflare]
제품은 Cloudflare 대시보드 안에서 관측할 수 있게 되면 Baselime 제품을
종료할 예정이라고 글은 예상했다.[^cloudflare]

## 비평

### 비교 페이지의 주장에 근거와 일관성이 부족하다

비교 페이지의 Datadog 항목은 15개 넘는 탭, 색인되지 않은 데이터는 몇 시간,
15일 보존, 14일 제한 체험처럼 구체적이지만 출처와 측정 조건이 없다.[^compare]
경쟁사가 같은 조건으로 확인할 수 있는 수치인지는 페이지에서 알 수 없다.

Baselime 자신의 수치도 페이지마다 다르다.
비교 페이지는 기본 데이터 보존을 30일이라 하고 무료로 이벤트 2천만 건을 준다고
쓰지만, 가격 페이지의 Free 플랜은 보존 7일에 월 10억 건이다.[^compare][^pricing]
한쪽이 오래된 정보일 수 있고, 어느 쪽이 현재 조건인지 독자가 가려낼 방법이 없다.

### 속도 주장에 조건이 없다

수백만 개의 로그를 밀리초 안에 검색하고 수십억 행을 밀리초에 질의한다는 문장은
데이터 크기, 쿼리의 종류, 동시 사용자 수, 하드웨어를 밝히지 않는다.[^compare]
높은 cardinality에서 빠르다는 주장의 설득력은 어떤 쿼리가
빠르고 어떤 쿼리가 느린지에 달려 있다.
후기들도 한 줄의 칭찬이어서 속도를 뒷받침하지는 않는다.

### Tux의 능력이 대화 하나로 제시된다

Tux 페이지의 근거는 느린 트랜잭션에 대한 대화 한 건이다.[^tux]
제안된 개선은 페이로드 크기 확인과 I/O 병렬화로,
그럴듯하지만 일반적인 조언에 가깝다.
홈페이지는 코드베이스의 수정을 추천한다고 하는데 예시에는 코드 변경이 없고,
추천이 얼마나 자주 맞는지, 어떤 종류의 문제에서 틀리는지에 대한 정보도 없다.

### 현재 서비스 상태를 페이지에서 알기 어렵다

홈페이지는 Cloudflare 합류 공지를 달고
있으면서 가입 버튼, 무료 문구, 가격 페이지를 그대로 둔다.
Cloudflare 글은 2024년 말쯤 Baselime 제품을
종료할 것으로 예상한다고 했다.[^cloudflare]
그 예상 시점과 홈페이지의 현재 문구 사이의 관계는 페이지에 적혀 있지 않다.
도입을 고민하는 사람에게는 제품이 계속되는지,
어디로 옮겨 가는지가 가장 먼저 필요한 정보다.

## 인사이트

### 같은 세 단계가 사람용 도구에서 에이전트 제품으로 이어진다

Baselime의 Detect, Troubleshoot, Resolve는 Polylane의 Detect,
Troubleshoot, Fix와 같은 순서다.[^polylane]
Cloudflare 글은 앞으로의 계획으로 코드베이스와의 연결을 들었고, 로그와 trace의
오류에서 몇 분 안에 pull request까지 가는 것이 목표라고 적었다.[^cloudflare]
Polylane의 홈페이지는 수정을 pull request로
올리는 것을 제품의 마지막 단계로 소개한다.[^polylane]

달라진 것은 마지막 단계의 산출물이다.
Tux는 대화 안에서 수정을 추천하고,
그 제안을 코드에 반영하는 일은 사용자에게 남는다.
Polylane은 증거를 붙인 pull request를 연다.
Tane이 8월 글에서 조사의 유일하게 타당한 산출물은 diff라고
한 것도 같은 이동을 말한다.[^tane-on-call]
세 단계의 틀은 그대로인데 사람이 서 있던 자리가
해결의 마지막 칸에서 승인으로 옮겨 갔다.

### 빠른 쿼리 엔진의 가치는 질의하는 주체가 바뀌면 달라진다

Baselime의 핵심 자산은 사람이 높은 cardinality 데이터를
빠르게 탐색하게 하는 쿼리 엔진과 화면이었다.
질의하는 쪽이 에이전트가 되면 화면의
편의보다 기계가 읽을 수 있는 접근이 중요해진다.
Polylane의 가격 페이지가 MCP와 API 읽기를 모든 플랜에서 무제한이고
AI 크레딧을 쓰지 않는다고 적은 것은 이 변화를 반영한다.[^polylane-pricing]

그렇다면 밀리초 단위의 쿼리 속도는 차별점으로서 힘이 줄어든다.
에이전트는 한 번의 느린 질의보다 여러 번의 병렬 질의를 하고,
응답 시간보다 질의의 정확성과 비용이 병목이 된다.
관측 데이터를 저장하는 쪽의 경쟁이 어디서 이루어질지가 바뀐다.

### 독립 관측 제품과 플랫폼 기본 기능 사이의 긴장

Cloudflare 글은 모든 Worker, Queue, KV, Durable Object,
AI 호출에 observability가 기본으로 있어야 한다고 말했다.[^cloudflare]
플랫폼이 기본으로 관측을 제공하면
독립 관측 제품은 그 위에서 무엇을 더할지를 증명해야 한다.
같은 글이 Cloudflare 밖의 애플리케이션에도 개선을 계속한다고
약속한 것은 이 긴장을 인정한 것이다.[^cloudflare]

이후 Tane이 만드는 Polylane이 Cloudflare, AWS, Google Cloud, Vercel을
모두 연동 대상으로 내세우는 것은 이 질문에 대한 하나의 답으로 읽힌다.[^polylane]
관측과 수정을 한 플랫폼의 기본 기능으로 두지 않고
여러 클라우드를 가로지르는 층으로 두는 선택이다.
Tane은 3월 글에서 Baselime을 만들 때 조기 마이크로서비스,
확장하기 어려운 스키마, 새는 추상화 같은 실수를 했다고 적었다.[^tane-slop-creep]
Baselime을 만든 경험이 이후 글의 문제의식에 닿아 있음을 보여 주는 서술이다.

---

[^cloudflare]: Cloudflare, [Cloudflare acquires Baselime to expand serverless application observability capabilities | Cloudflare Blog](https://blog.cloudflare.com/cloudflare-acquires-baselime-expands-observability-capabilities), 2024-04-05

[^tux]: Baselime, [Baselime - Observability and Error-tracking Platform](https://baselime.io/tux)

[^pricing]: Baselime, [Baselime - Observability and Error-tracking Platform](https://baselime.io/pricing)

[^compare]: Baselime, [Baselime vs. Datadog](https://baselime.io/compare/baselime-vs-datadog)

[^error-tracking]: Baselime, [Real-time error tracking | Baselime Solution](https://baselime.io/product/error-tracking)

[^polylane]: Polylane, [Polylane · Find and fix production issues automatically](https://polylane.com/)

[^polylane-pricing]: Polylane, [Pricing: free plan, paid from $200/month · Polylane](https://polylane.com/pricing/)

[^tane-on-call]: Boris Tane, [On-Call Is Now Theatre | Boris Tane](https://boristane.com/blog/on-call-is-now-theatre/), 2026-08-22

[^tane-slop-creep]: Boris Tane, [Slop Creep: The Great Enshittification of Software | Boris Tane](https://boristane.com/blog/slop-creep-enshittification-of-software/), 2026-03-15
