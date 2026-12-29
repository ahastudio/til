# Fraude Anthropic 비판 기록 모음

<https://edison-land.github.io/fraude/>

<https://github.com/edison-land/fraude>

HN 토론: <https://news.ycombinator.com/item?id=51093899> (496점, 95개 댓글)

GN 토론: <https://news.hada.io/topic?id=39897>

## 소개

Fraude는 Anthropic을 둘러싼 비판 자료를 모은 사이트이며,
부제는 “Anthropic Wall of Shame”이다.
영어와 중국어를 지원하고, 메일함처럼 생긴 화면에서 항목을 넘겨 본다.
수록 기간은 2023년 10월부터 2026년 12월까지다.
저장소는 GitHub Issue와 pull request로 새 자료를 받는다.

## 구성

항목은 52건이며 1차 자료와 커뮤니티 제보가 각각 26건이다.

| 분류        | 건수 | 수록 사례의 예                                             |
| ----------- | ---- | ---------------------------------------------------------- |
| Policy      | 26   | 사용 한도와 요금 변경, 외부 도구 차단, 사전 학습 연구 제한 |
| Legal       | 9    | 저작권 소송과 15억 달러 합의 고지, Reddit의 소송           |
| Reliability | 7    | 서비스 장애, Claude Code 충돌, 프롬프트 캐시 수명 단축     |
| Quality     | 3    | 코딩 품질 저하에 대한 Anthropic의 사후 분석                |
| Safety      | 7    | 계정 제한 제보, 모델 악용 보고서                           |

위 사례는 사이트가 붙인 분류와 제목을 요약한 것이다.
개별 주장의 사실 여부는 각 항목의 근거 자료로 따져야 한다.

## 라이선스

저장소는 `MITNC-1.0`(MIT + NO CLAUDE License)을 쓴다.
Anthropic과 계열사, 그 임직원의 업무상 이용,
Anthropic이 운영하는 크롤러와 모델에는 어떤 권리도 주지 않는다.
그 밖의 이용자에게는 MIT와 비슷한 권리를 주되,
재배포물과 파생물에도 같은 제외 조항이 따라가야 한다.
독립된 이용자가 자기 목적으로 원하는 도구를 쓰는 것은 막지 않는다고 적는다.
제외 대상을 둔 라이선스이므로 통상의 오픈소스 정의에는 맞지 않는다.

## 분석

### 흩어진 불만을 한 목록으로 만드는 방식

요금 변경 공지, 법원 문서, 장애 기록, 개인의 게시물은 성격이 다르다.
사이트는 이를 같은 메일 목록에 놓고 1차 자료와 커뮤니티 제보를 구분해 붙인다.
시간순으로 훑으면 2026년 상반기의 요금과 접근 정책 변경,
12월의 연구 제한 반발이 몰려 있는 것이 보인다.

### 비판이 모인 지점

HN의 redanddead는 2024년부터 비판이 늘어난 이유를 회사가
사용자 문제에 답하지 않는 데서 찾는다.[^redanddead]
toomim은 선두 모델로 여겨지기 때문에 비판이 몰린다고 보고,
[^toomim]
smsm42는 이용자가 실제로 옮겨 가고 있으며
모델이 원하는 일을 하지 않아 비판받는다고 반박한다.[^smsm42]

## 비평

### 선별 기준이 한 방향이다

부제와 목적이 비판 수집이므로 반론, 회사의 해명,
이후의 정정은 체계적으로 담기지 않는다.
항목 수는 문제의 크기나 빈도를 재는 값이 아니다.
`Primary Source` 표시는 자료의 출처를 말할 뿐,
편집자가 붙인 제목의 해석까지 보증하지 않는다.
예를 들어 장애 기록과 법원 판단, 유명인의 평가는 증거력이 같지 않다.

### 갱신과 검증

stingraycharles는 2026년 12월 20일까지의 정적 스냅샷이며
몇 시간 만에 바이브 코딩으로 만든 것처럼 보인다고 평한다.
[^stingraycharles]
mentalgear는 OpenAI와 Grok 등 다른 연구소도 같은 방식으로
모아야 객관적인 비교가 가능하다고 제안한다.[^mentalgear]
hmartin은 비판의 전제에 공감하면서도 이런 증오 사이트가
왜 HN 첫 화면에 오르는지 묻는다.[^hmartin]

## 인사이트

### 기록 사이트를 읽는 순서

항목의 제목보다 먼저 원문 링크를 열고,
날짜와 이후의 변경을 확인한 다음 판단하는 편이 안전하다.
철회된 가격 시험과 확정된 법원 고지는 지금 미치는 영향이 다르다.

### 라이선스가 의사 표시의 수단이 되고 있다

특정 회사를 제외하는 조항은 법적 집행 가능성과 별개로
기여자들이 무엇에 반대하는지를 코드와 함께 배포한다.
이런 조건이 늘면 의존성을 고를 때 라이선스
이름뿐 아니라 누가 제외되는지까지 읽어야 한다.

---

[^redanddead]: <https://news.ycombinator.com/item?id=51095984>

[^toomim]: <https://news.ycombinator.com/item?id=51096236>

[^smsm42]: <https://news.ycombinator.com/item?id=51096328>

[^stingraycharles]: <https://news.ycombinator.com/item?id=51097195>

[^mentalgear]: <https://news.ycombinator.com/item?id=51096589>

[^hmartin]: <https://news.ycombinator.com/item?id=51095929>
