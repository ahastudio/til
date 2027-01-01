# Claude Desktop의 Sift 전송 기록

<https://github.com/DavidBellamy/claude-sift-beacon-evidence>

HN 토론: <https://news.ycombinator.com/item?id=51130170> (995점, 371개 댓글)

GN 토론: <https://news.hada.io/topic?id=40071>

## 소개

David Bellamy가 macOS용 Claude Desktop의 캐시에서 꺼낸 파일을 공개한 저장소다.
사기 탐지 회사 Sift의 스크립트가 `s-cdn.anthropic.com` 주소로 불려 왔고,
비공개 대화의 제목이 계정 식별자와 함께 평문으로 전송되었다고 주장한다.
저장소에는 별도의 프로젝트 사이트가 없다.

Anthropic은 공개 하위 처리자(subprocessor) 목록에 Sift를
사기·남용 탐지 용도로 올려 두었다고 저장소는 적는다.
저장소가 문제로 삼는 것은 두 가지다.
`s-cdn.anthropic.com`이 Sift 쪽 호스트 `b-0.hexagon-cdn.com`을 가리키는
CNAME이라는 점과, 기본 페이지 조회 신호에 대화 제목이 실렸다는 점이다.
같은 신호에 대화 본문은 들어 있지 않았다고 명시한다.

## 공개된 자료

| 파일                 | 내용                                          |
| -------------------- | --------------------------------------------- |
| `198745b96454e578_0` | 2026년 9월 11일의 신호 요청에 대한 캐시 응답  |
| `2fc9766c30157916_0` | `s-cdn.anthropic.com/s.js`의 캐시 (11월 24일) |
| `SHA256SUMS.txt`     | 두 파일의 체크섬                              |

첫 파일의 요청에는 건강 관련 질문이 담긴 대화 제목, 대화 주소,
계정과 세션 식별자, 약 75개의 기기·브라우저 지문 값이 있었다고 설명한다.
응답은 1×1 GIF였고, Sift Science 명의의 TLS 인증서 정보가 함께 저장되어 있었다.

HN에서 qwertox는 Chrome으로 claude.ai에서 새 대화를 열 때도 같은
도메인으로 요청이 간다고 적고, 주소에 실리는 값을 정리했다.[^qwertox]
페이지 제목과 주소, 사용자 식별자로 보이는 값, 화면 크기, 시간대,
글꼴과 오디오 지문, 자동화 도구와 광고 차단기 여부가 그 목록에 있다.[^qwertox]

## 확인 방법

저장소는 `shasum -a 256 -c SHA256SUMS.txt`로 체크섬을 맞추고,
`strings`로 요청 주소와 인증서 이름을 찾으라고 안내한다.
자기 Mac의 `~/Library/Application Support/Claude/Cache/Cache_Data`에서
`s-cdn.anthropic.com/images/` 문자열을 검색하는 명령도 제공한다.
검색 결과를 남에게 보일 때는 `S`, `ui`, `uu` 값을 지우라고 당부한다.

저장소의 한 이슈 작성자는 12월 31일에 두 파일의 체크섬이 맞고,
CNAME과 Sift 명의 인증서도 다시 확인했다고 적었다.[^issue6]
Windows에서도 스크립트와 신호가 캐시에 남았다는 보고가
올라왔지만, 그 작성자의 신호는 새 대화 화면의 것이어서
대화 제목이 전송되는지는 확인할 수 없었다고 한다.[^issue7]

## 분석

### 제목이 실리게 된 경로

Sift 같은 업체의 SDK는 보통 페이지 제목을 기본으로 수집하므로,
웹 화면의 제목이 대화 제목이면 따로 코드를 쓰지 않아도 함께 실릴 수 있다고
benregenspan은 설명했다.[^benregenspan]
그는 이번 일이 실제로 그랬다고 단정하지는 않는다.[^benregenspan]
이 설명이 맞다면 쟁점은 제목을 보내기로 결정했는지보다 기본 설정으로
무엇이 나가는지를 누가 점검했는지에 있다.

### CNAME 위장에 대한 두 시각

자사 도메인의 CNAME으로 외부 업체에 연결하는 방식은 광고
차단을 피하려고 업계가 흔히 권하는 것이라는 반응이 있었다.
ryx는 2018년 GDPR 시행 뒤 널리 쓰인 두 방법 가운데 하나라고 설명하면서,
EU에서도 같은 일을 했다면 명백한 GDPR 위반이라고 주장했다.[^ryx]
흔한 기법이라는 사실은 사용자가 알 수 있었는지라는 물음에는 답하지 못한다.

### 업계 전반의 현상

AI 대화 서비스 42곳의 웹 화면을 조사한 연구는 대화 내용의
맥락이 제3자 스크립트로 새는 경로를 다룬다.[^penny]
steinwinde는 이 연구에서 21곳이 대화 제목을 제3자 추적기에
보냈다는 대목을 인용하며 업계의 문제라고 지적했다.[^steinwinde]

## 비평

### 한 건의 요청과 수백 건의 주장

저장소가 공개한 신호 요청은 9월 11일의 것 하나다.
게시자는 더 많은 요청이 있고 이 파일이 가장 민감한 것도 아니라고
적지만, 그 가운데 몇 건에 대화 제목이 실렸는지는 자료로 알 수 없다.

The Next Web은 파일이 변조되지 않았는지, Sift가 무엇을 보관하고
어떻게 썼는지를 독자적으로 확인할 수 없었다고 전한다.[^tnw]
같은 기사에 따르면 Chubby라는 다른 이용자가 9월 27일부터 12월 30일 사이의
Sift 요청 14건을 살폈는데, 12월의 11건에는 계정 식별자는 있었지만
비공개 대화의 제목이나 주소가 없었다.[^tnw]
그는 12월 30일 시점의 앱 코드가 대화 화면을 기록하지 않도록
설계된 것으로 보인다고 했으나, 언제 바뀌었는지는 알 수 없다.[^tnw]
The Next Web은 이 반증도 검증하지 않았다고 밝힌다.[^tnw]
9월의 기록만으로 지금도 제목이 전송된다고 말하기는 어렵다.

### 목록에 있다는 것과 알렸다는 것

하위 처리자 목록에 ‘사기·남용 탐지’라고 적은 것은 업체의 존재를 알린다.
AlanYx는 그 문구만으로는 대화 제목까지 Sift에 간다고
합리적인 사람이 짐작하기 어렵다고 보았다.[^AlanYx]
The Next Web에 따르면 개인정보 처리방침은
Sift나 대화 제목을 언급하지 않는다.[^tnw]
반대로 demosthanos 등은 Sift가 2025년부터 목록에 있었고
처리방침에 따른 것이라고 반론했다.[^demosthanos]

법적 평가도 갈렸다.
NavinF는 GDPR을 비롯한 여러 법이 사기 방지를 예외로 둔다고 했고,[^NavinF] gorm은
정당한 이익이 있어도 처리가 비례적이고 꼭 필요해야 적법하다고 답했다.[^gorm]

### 사기 탐지의 필요와 수집 범위

Sift에서 일했다는 dmarcantonio는 이런 서비스가 평소와 다른 행동을
점수로 매겨 추가 인증을 띄우는 사기 방지 도구라고 설명했다.[^dmarcantonio]
기기 지문을 모으는 목적은 이해할 수 있다.
그러나 대화 제목이 그 목적에 왜 필요한지는 공개된 설명이 없다.
The Next Web이 기사를 낼 때까지 Anthropic과 Sift의 공개 답변은 없었다.[^tnw]

## 인사이트

### 제목이라는 민감 정보

대화 본문을 보내지 않았다는 말은 사용자를 충분히 안심시키지 못한다.
자동으로 붙는 대화 제목은 본문의 요약이어서
병명이나 법률 문제가 한 줄에 드러날 수 있다.
LLM 서비스에서는 `document.title`처럼 평범한 값도
개인정보로 다뤄야 한다는 점을 이 사례가 보여 준다.

### 외부 스크립트의 점검 단위

외부 스크립트를 넣는 팀은 업체를 승인할 때 끝내지 말고
실제로 나가는 요청의 값을 주기적으로 확인해야 한다.
새 화면이 생기거나 제목 규칙이 바뀌면 같은 스크립트가 보내는 정보도 달라진다.
CI에서 네트워크 요청을 가로채 허용한 항목만 나가는지 검사하면
이런 변화를 배포 전에 발견할 수 있다.

---

[^qwertox]: <https://news.ycombinator.com/item?id=51132798>

[^issue6]: [Suggested next checks: canary test on current build](https://github.com/DavidBellamy/claude-sift-beacon-evidence/issues/6)

[^issue7]: [Also present on Windows (Claude Desktop)](https://github.com/DavidBellamy/claude-sift-beacon-evidence/issues/7)

[^benregenspan]: <https://news.ycombinator.com/item?id=51133799>

[^ryx]: <https://news.ycombinator.com/item?id=51131153>

[^penny]: [Penny for Your Prompts](https://arxiv.org/abs/2610.37467)

[^steinwinde]: <https://news.ycombinator.com/item?id=51132139>

[^tnw]: The Next Web, [Claude’s Mac app sent chat titles to an outside firm](https://thenextweb.com/news/claude-chat-titles-sift-mac-app-bellamy)

[^AlanYx]: <https://news.ycombinator.com/item?id=51131352>

[^demosthanos]: <https://news.ycombinator.com/item?id=51133856>

[^NavinF]: <https://news.ycombinator.com/item?id=51130882>

[^gorm]: <https://news.ycombinator.com/item?id=51131641>

[^dmarcantonio]: <https://news.ycombinator.com/item?id=51134291>
