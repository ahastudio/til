# Hacker News의 문서화되지 않은 기능 목록

<https://github.com/minimaxir/hacker-news-undocumented>

HN 토론: <https://news.ycombinator.com/item?id=51022690> (354점, 105개 댓글)

GN 토론: <https://news.hada.io/topic?id=12549>

## 소개

Hacker News의 공식 가이드라인과 FAQ에 없는 기능과 관행을 모은 문서다.
2012년부터 HN을 써 온 Max Woolf(minimaxir)가 관리하며,
HN이나 Y Combinator와는 관계가 없다고 밝힌다.
2018년 2월에 만든 저장소로,
2026년 12월 24일 기준 star는 4,023개, 라이선스는 MIT다.
저장소에 홈페이지가 등록되어 있지 않다.

GeekNews를 운영하는 xguru는 GeekNews의 여러 기능도
이 목록을 많이 참고했다고 밝혔다.[^xguru]

## karma에 따라 열리는 기능

| 필요한 karma | 열리는 기능                                                     |
| ------------ | --------------------------------------------------------------- |
| 31           | 글과 댓글에 flag 달기, `[dead]`가 된 글과 댓글을 vouch로 살리기 |
| 251          | 프로필에서 상단 막대 색 바꾸기                                  |
| 501          | 댓글에 downvote 하기                                            |

글에는 downvote가 없고, flag가 그보다 강한 역할을 한다.
flag가 많이 쌓이면 순위가 크게 떨어지거나 `[flagged]`로 내려간다.
`[flagged]` 없이 `[dead]`만 붙은 글은 운영자나 소프트웨어가 내린 것이며,
프로필에서 `showdead`를 켠 사람에게만 보인다.

댓글 점수는 1점에서 시작해 작성자에게만 보인다.
최저 점수는 -4점이지만, 그 뒤의 downvote도 작성자의 karma는 계속 깎는다.
내 댓글에 달린 직접 답글과 24시간이 지난 댓글에는 downvote를 할 수 없다.

## 시간 제한

| 동작               | 제한                            |
| ------------------ | ------------------------------- |
| 글과 댓글 수정     | 작성 뒤 2시간                   |
| 글과 댓글 삭제     | 작성 뒤 2시간, 답글이 없을 때만 |
| 투표 취소          | 투표 뒤 1시간                   |
| 댓글에 downvote    | 댓글 작성 뒤 24시간             |
| 초록색 사용자 이름 | 계정을 만든 뒤 2주              |

댓글이 세 단계 이상 깊어지면 답글 링크가 한동안 숨는다.
댓글의 시각을 눌러 개별 페이지로 가면 바로 답할 수 있다.

## 특별한 표시

12월 25일(UTC)에는 상단 막대가 짙은 빨간색으로 바뀌고,
글의 순위 번호가 빨간색과 초록색으로 번갈아 나온다.
과학기술계의 중요한 인물이 세상을 떠나면 화면 맨 위에 가는 검은 줄이 생긴다.

## 순위에 영향을 주는 장치

댓글 수가 점수를 넘으면 과열된 토론으로 보고 순위를 낮추는 경향이 있다.
운영자는 정상적인 토론이라고 판단하면 이 조치를 되돌릴 수 있다.
서로 투표를 몰아주는 행위를 찾아내는 장치도 있어,
`/newest`로 보내 투표를 부탁하는 우회 방법은 통하지 않는다고 한다.

URL이 없는 글, 튜토리얼, 정치 관련 글은 순위에서 불리하다.
URL이 있는 글을 올리고 설명을 첫 댓글로 다는 편이 더 잘 보인다고 권한다.

반응을 얻지 못한 좋은 글은 second-chance pool에서 다시 기회를 얻는다.
운영자가 제출 시각을 새로 고쳐 첫 화면에 다시 올리거나,
작성자에게 이메일로 재등록을 권한다.
abixb는 처음 올린 Show HN이 이 목록에
들어간 뒤 4점에서 40점 이상으로 올랐다고 했다.[^abixb]

## 유용한 주소

| 주소                    | 내용                                   |
| ----------------------- | -------------------------------------- |
| `/active`               | 지금 토론이 활발한 글                  |
| `/best`                 | 최근 점수가 높은 글                    |
| `/bestcomments`         | 최근 점수가 높은 댓글                  |
| `/highlights`           | 골라 모은 좋은 댓글                    |
| `/pool`                 | 다시 기회를 얻은 글                    |
| `/invited`              | 재등록을 권유받은 글                   |
| `/front?day=2012-03-24` | 특정한 날의 첫 화면                    |
| `/over?points=100`      | 점수가 100점을 넘은 글                 |
| `/latest?id=<글 번호>`  | 한 글의 댓글을 최신순으로 표시         |
| `/from?site=<도메인>`   | 특정 도메인에서 올라온 글              |
| `/classic`              | 초기 사용자의 투표만 세어 만든 첫 화면 |
| `/lists`                | HN이 직접 정리한 목록 모음             |

`/classic`은 2008년 2월 13일 이전에 가입한 사람의 투표만 센다.
글쓴이의 가입일을 가리지는 않으므로,
최근에 가입한 사람의 글도 나올 수 있다.[^zevra]

RSS는 첫 화면용 `/rss`와 Show HN용 `/showrss`가 있다.
대량 분석에는 매일 갱신되는 BigQuery 공개 데이터셋이
API를 긁는 것보다 낫다고 권한다.

## 목록에 더할 만한 동작

HN은 제출된 제목을 자동으로 고친다.
예를 들어 “10 Ways to use AI”에서 앞의 숫자를 지운다.[^united857]
어색하게 바뀌었다면 제출자가 바로 수정해 되돌릴 수 있다.[^charlesw]

계정에 댓글 속도 제한이 걸리기도 한다.
juped는 여러 해 동안 하루 네댓 개로 제한되었다고 하고,[^juped]
ocdtrekkie는 세 시간에 다섯 개쯤으로 본다고 했다.[^ocdtrekkie]
제한값을 알려 주지 않는다는 점은 BeetleB의 불만이다.[^beetleb]

second-chance pool에 든 글은 댓글의 시각도 새 시각에 맞추어 바뀐다.
글보다 오래된 댓글이 보이면 더 혼란스럽다는 것이 운영자의 설명이다.[^aw1621107]
원래 시각은 `/submitted`나 `/from`에서 볼 수 있다.[^aw1621107-time]

## 비평

### 근거의 강도가 섞인 목록

운영자의 댓글을 링크한 항목과 관찰에서 나온 경험칙이 같은 말투로 적혀 있다.
투표 취소 시간은 운영자의 말에 근거하지만, 댓글 수가 점수를 넘으면
순위가 내려간다는 말은 저자도 어림 기준이라고 부른다.
tptacek은 flag와 vouch가 결과를 보장하지 않고,
그동안의 선택에 따라 반영 여부가 달라질 수 있다고 추정했다.[^tptacek]
vouch한 글이 살아난 적이 없다는 사람과[^robottoaster] 매번 바로
살아났다는 사람이[^romanhn] 함께 있는 것도 이런 가중치로 설명할 수 있다.
karma 기준을 넘었다고 해서 기능이 같은 효력을 갖는다고 읽으면 안 된다.

### 공개하지 않는 이유와 비용

hootz는 기능을 문서에 싣지 않는 것이 악용을
줄이는 데 효과가 있다고 보았다.[^hootz]
투표 조작 탐지나 순위 규칙에는 맞는 말이다.
그러나 제목 자동 수정, 댓글 속도 제한, 답글 링크의
지연은 악용과 거리가 멀고, 모르는 사람만 손해를 본다.
비공식 목록이 8년 넘게 읽히는 까닭은 이 두 종류가 구분되지 않은 데 있다.

---

[^xguru]: <https://news.hada.io/topic?id=12549#cid21753>

[^abixb]: <https://news.ycombinator.com/item?id=51024319>

[^zevra]: <https://news.ycombinator.com/item?id=51024378>

[^united857]: <https://news.ycombinator.com/item?id=51023053>

[^charlesw]: <https://news.ycombinator.com/item?id=51024599>

[^juped]: <https://news.ycombinator.com/item?id=51024326>

[^ocdtrekkie]: <https://news.ycombinator.com/item?id=51024446>

[^beetleb]: <https://news.ycombinator.com/item?id=51024750>

[^aw1621107]: <https://news.ycombinator.com/item?id=51023399>

[^aw1621107-time]: <https://news.ycombinator.com/item?id=51025138>

[^tptacek]: <https://news.ycombinator.com/item?id=51024143>

[^robottoaster]: <https://news.ycombinator.com/item?id=51022865>

[^romanhn]: <https://news.ycombinator.com/item?id=51024808>

[^hootz]: <https://news.ycombinator.com/item?id=51022871>
