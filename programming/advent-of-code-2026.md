# Advent of Code 2026

<https://adventofcode.com/2026/>

HN 토론: <https://news.ycombinator.com/item?id=50698717> (374점, 515개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ckfcg1/advent_code_2026>

## 소개

Eric Wastl이 2015년부터 만들어 온 프로그래밍 퍼즐 이벤트의 2026년 회차다.
About 페이지는 이를 다양한 수준을 위한 작은 프로그래밍 퍼즐의 Advent 달력이라고
소개하며, 어떤 언어로 풀어도 된다고 한다.
면접 준비, 회사 교육, 대학 과제, 연습 문제, 속도 경쟁, 친구끼리의 도전 같은 여러 용도로
쓰인다고 적는다.
컴퓨터 과학 배경이나 좋은 컴퓨터가 필요 없고, 모든 문제에는 10년 된 하드웨어에서 최대
15초 안에 끝나는 해법이 있다고 한다.

2026년 회차에서 달라진 점을 About 페이지의 자주 묻는 질문이 설명한다.

| 항목               | 페이지의 설명                                                                                                                |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------- |
| 이벤트 일수        | 10년 동안 같은 일정을 유지한 뒤 변화가 필요해 일수를 바꿨다. 퍼즐은 12월 1일에 시작해 매일 나오며 12월 중순에 끝난다         |
| 전역 리더보드      | 10년 뒤 없앴다. 스트레스와 인프라 부담이 컸고 DDoS 공격까지 있었으며 자기가 못한다고 오해하는 사람도 많았다고 한다           |
| 비공개 리더보드    | 읽기 전용 보기를 공유할 수 있다. 이를 “새로운” 전역 리더보드를 만드는 데 쓰지 말라고 한다                                    |
| 자정 공개          | EST(UTC-5) 자정에 열린다. 그 시간에 안정적으로 대기할 수 있어서이고, 참가가 어려우면 지역별 비공개 리더보드를 쓴다           |
| 퍼즐 아이디어 제보 | 받지 않는다. 저작권과 귀속(attribution) 문제 때문에 메일도 읽지 않는다                                                       |
| 복사와 재배포      | 무료로 쓰되 복사는 안 된다. 퍼즐 본문과 입력은 저장소에 올리지 말고, 사이트를 닮은 웹사이트나 비슷한 이름도 쓰지 말라고 한다 |

인증은 GitHub, Google, Twitter, Reddit의 OAuth로만 하며, 해당 서비스에 로그인하고
Advent of Code는 고유 ID, 이름, URL, 이미지만 기억한다고 한다.
상단 메뉴에는 About, Events, Shop과 AoC++(직접 후원), 스폰서 목록이 있다.
첫 화면의 스폰서는 Technolution이고, 스폰서 페이지에는 Jane Street와 Jump Trading 등이
올라 있다.

### AI 사용에 대한 입장

About 페이지는 AI로 퍼즐을 풀어야 하느냐는 질문에 그렇지 않다고 답한다.
친구를 대신 헬스장에 보내면 내가 강해지느냐는 비유를 들며, 퍼즐은 사람이 풀기에 흥미롭게
설계되었고 AI가 풀 수 있는지는 고려하지 않는다고 한다.
AI에게 프롬프트하는 연습이 필요하면 그에 맞게 설계된 다른 연습이 더 낫다고도 쓴다.
비공개 리더보드에서 AI나 스트리머, 해법 스레드를 써도 되느냐는 질문에는 리더보드 운영자가
정할 일이라고 답한다.
빠른 시간을 노려야 하느냐는 질문에는 자신의 목표에 맞는 방식으로 하면 되고 속도를 완전히
무시해도 괜찮다고 하며, 속도 풀이는 코드 리뷰를 통과할 코드와 전혀 다르게 생기는 일이
많다고 짚는다.

## 분석

### 경쟁에서 개인의 연습으로 무게가 옮겨 갔다

전역 리더보드를 없애고 일수를 바꾸고 시간 압박을 풀어 주는 방향이 한 줄로 이어진다.
페이지는 속도를 무시해도 좋고 자기에게 유용한 방식으로 하라고 말한다.
HN에서 LanceH는 리더보드를 포기하지 못해 밤 11시에 최고 성능을 내려다 잠을 못 잤다며,
이제는 한 달을 한꺼번에 경쟁 없이 풀겠다고 했고,[^LanceH] brian626과 pyreko는 전역
리더보드가 이미 사라졌음을 알려 주었다.[^brian626][^pyreko]
abound는 리더보드가 없어졌으므로 망칠 것도 없고 이제 하는 이유는 게임에 대한 사랑뿐이라고
받았다.[^abound]

### 일수를 줄인 변화는 지난해에 시작되었고 평가가 갈린다

Lobste.rs에서 telemachus는 올해도 지난해처럼 짧아진 일정이며 이는
영구적인 변화로 계획된 것이라고 About 페이지의 설명을 인용해
알렸다.[^telemachus]

gerikson은 지난해 12일로 바뀐 것이 개인적으로 도움이 되었다고 했다.
마지막 두 주는 가족 일정과 겹쳐 집중하기 어려웠고 이전 문제의 밀린 목록도 남아
있다는 것이다.[^gerikson]

또한 핵심 인물의 번아웃을 막는 것이 중요하며 해마다 12개의 퍼즐이라도 더 나오는
편이 없는 것보다 낫다고 보았다.[^gerikson-2]

nemin은 지난해 퍼즐의 난이도가 더 고르게 분포했고 예전에는 쉽게 시작해 지수
곡선처럼 너무 어려워졌다고 하며 변화를 환영했다.[^nemin]

반면 Ambroisie는 난이도 곡선이 잘려 나가 쉬운 문제는 그대로이고 머리를 싸맬
문제가 거의 없어졌다고 비판했고,[^Ambroisie] 12일을 두 파트 퍼즐 12개와 25번째
보너스 별로 구성했으면 별 수도 깔끔했을 것이라는 아쉬움도 적었다.[^Ambroisie-2]

jo3_l은 전역 리더보드가 있고 LLM이 코딩에 서툴던 시절 자정에 일어나 순위권에
들려고 애쓰던 일을 향수로 회상했다.[^jo3_l]

### 이벤트의 존재 이유가 AI 시대의 물음으로 읽힌다

HN 댓글의 큰 흐름은 AI와 기술 퇴화(de-skilling)였다.
WesleyJohnson은 4개월에서 6개월 동안 AI에 크게 의존한 뒤 얼마나 녹슬었는지 놀랐고
일주일에 하루나 이틀은 손으로만 짜는 날로 두려 한다고 했다.[^WesleyJohnson]
rlt는 1년 동안 전적으로 vibe coding을 한 뒤 첫날을 AI 없이 풀었더니 코드를 쓰는 일이 아니라
무언가를 만드는 일을 좋아한다는 것을 알았다고 했다.[^rlt]
ArcHound는 연 1회라도 머리를 쓰라고 권하며, 리더보드가 없고 그날 풀지 않아도 퍼즐이 기다리니
스스로 만드는 즐거움을 되찾을 수 있다고 썼다.[^ArcHound]
ptmvp는 이 일이 공허하고 슬프다고 느꼈지만 오늘날 당연해진 것의 복잡함을 일깨우고 열정을
다시 불붙이는 역할을 할 수 있다고 보았다.[^ptmvp]

### 퍼즐을 푸는 방식의 실험이 커뮤니티의 놀이가 된다

thibsrn은 HTTP를 계산 모델 자체로 쓰거나 Git의 자료 구조에 계산을 맞추는 식의 특이한 제약을
걸자고 제안했고,[^thibsrn] terse-broccoli는 몇 해 전 Google Sheets의 내장 함수만으로
풀어 보았다고 했다.[^terse-broccoli]
xavdid는 해마다 자기 코드의 단계별 설명을 써서 올리는데 풀이보다 설명에 시간을 더 쓰지만
보람이 크다고 했다.[^xavdid]
PaulRobinson은 IDE 없이 간단한 편집기와 좋아하는 언어로 시작하는 것이 가장 좋다고
권했다.[^PaulRobinson]

## 비평

### AI 사용에 대한 입장이 강제되지 않는다

페이지는 AI를 쓰지 말라고 권하지만 이를 확인하거나 막는 장치는 없고, 공개 리더보드가 없는
지금은 쓸 이유도 줄었다고 본다.
HN의 bradley13은 AI 없이 짜고 싶어도 IDE 자동 완성이 이미 AI 기반이라 애매하다고 적었고,[^bradley13]
jezzamon은 지금 거의 모든 AI가 추가 입력 없이 이 퍼즐을 다 풀 수 있다고 알렸다.[^jezzamon]
oblo_mov는 코딩 에이전트에게 맡겨 두겠다고 농담했고,[^oblo_mov] app17은 로컬 LLM으로 돌려
한계를 알아보는 기회로 쓸 수 있다고 받았다.[^app17]
이는 입장 표명이 규칙이 아니라 요청에 가깝다는 점을 보여 준다.

### 퍼즐의 가치를 평가하는 기준이 서로 다르다

flexagoon은 Advent of Code가 고용 가능성의 신호였던 적이 있느냐고 물으며, 자신에게는 늘 지적
도전이었고 고용 신호를 원한 사람은 LeetCode로 갔다고 했다.[^flexagoon]
ChrisRR는 사람들이 퍼즐을 즐기고 Claude로 30초에 답을 얻는 것도 그들의 선택일 뿐이라고
했고,[^ChrisRR] rvz는 AI가 망칠 것이므로 계속할 이유가 없다고 했으나,[^rvz] abound는 전역 리더보드가 이미 사라져 망칠 것이
없다고 반박했다.[^abound]
퍼즐의 쓸모를 신호, 즐거움, 연습 가운데 어디에 두느냐에 따라 같은 사실이 위협으로도 무관한
일로도 읽힌다.

### 진입 장벽과 로그인 요건이 맞물린다

tito는 여러 해 시도했지만 정신적 도약이 너무 커 멀리 가지 못했고 올해는 Claude와 함께 거리를
줄여 보겠다고 했는데,[^tito] jezzamon은 AI가 문제를 통째로 풀어 버리므로 배우려면 작은 질문으로
나눠 물으라고 조언했다.[^jezzamon-reply]
bitbasher는 GitHub, Google, Twitter, Reddit 가운데 하나로 로그인해야 한다는 점이 걸린다고
했고,[^bitbasher] mister_mort는 로그인 처리를 큰 서비스에 맡긴 것이라고 설명했다.[^mister_mort]

## 인사이트

### 기술이 녹슬었다는 증언이 가장 구체적인 근거다

AI로 코딩하는 사람들이 손으로 푸는 퍼즐 앞에서 느끼는 둔함을 스스로 보고하는 점이 댓글의
공통 분모다.
이는 개인의 후기이고 통계는 아니지만, 정기적으로 손으로 짜는 시간을 두려는 시도(WesleyJohnson,
djoume의 일일 연습[^djoume])가 같은 필요에서 나온다.
이는 글에 없는 해석이다.

### 사이트의 방침이 AI 시대의 교육용 도구가 가야 할 방향을 보여 준다

퍼즐이 AI를 고려하지 않고 사람에게 흥미롭게 설계된다는 방침과, 경쟁을 줄이고 개인의 목표에
맞추라는 안내는, AI가 풀 수 있는 문제라는 이유로 가치가 없어지지 않는다는 입장이다.
[Lemire의 학술 출판 단상](../thinking/paper-writing-no-longer-a-signal.md)이 말하는 산출물의 신호
가치 하락과 겹쳐 보면, 풀었다는 결과보다 푸는 과정이 남는 가치라는 쪽으로 무게가 옮겨 간다.
이는 글에 없는 해석이다.

---

[^LanceH]: <https://news.ycombinator.com/item?id=50715828>

[^brian626]: <https://news.ycombinator.com/item?id=50718018>

[^pyreko]: <https://news.ycombinator.com/item?id=50718048>

[^abound]: <https://news.ycombinator.com/item?id=50715335>

[^WesleyJohnson]: <https://news.ycombinator.com/item?id=50715302>

[^rlt]: <https://news.ycombinator.com/item?id=50720242>

[^ArcHound]: <https://news.ycombinator.com/item?id=50719598>

[^ptmvp]: <https://news.ycombinator.com/item?id=50712255>

[^thibsrn]: <https://news.ycombinator.com/item?id=50715447>

[^terse-broccoli]: <https://news.ycombinator.com/item?id=50715961>

[^xavdid]: <https://news.ycombinator.com/item?id=50716502>

[^PaulRobinson]: <https://news.ycombinator.com/item?id=50715456>

[^bradley13]: <https://news.ycombinator.com/item?id=50715239>

[^jezzamon]: <https://news.ycombinator.com/item?id=50722793>

[^oblo_mov]: <https://news.ycombinator.com/item?id=50715097>

[^app17]: <https://news.ycombinator.com/item?id=50716038>

[^flexagoon]: <https://news.ycombinator.com/item?id=50714525>

[^ChrisRR]: <https://news.ycombinator.com/item?id=50713593>

[^rvz]: <https://news.ycombinator.com/item?id=50715319>

[^tito]: <https://news.ycombinator.com/item?id=50716077>

[^jezzamon-reply]: <https://news.ycombinator.com/item?id=50722793>

[^bitbasher]: <https://news.ycombinator.com/item?id=50715363>

[^mister_mort]: <https://news.ycombinator.com/item?id=50715897>

[^djoume]: <https://news.ycombinator.com/item?id=50717940>

[^telemachus]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_mnjikd>

[^gerikson]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_gtqrtq>

[^gerikson-2]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_jvef4o>

[^nemin]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_8oidal>

[^Ambroisie]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_cyiiow>

[^Ambroisie-2]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_eyqbbb>

[^jo3_l]: <https://lobste.rs/s/ckfcg1/advent_code_2026#c_ep0jxp>
