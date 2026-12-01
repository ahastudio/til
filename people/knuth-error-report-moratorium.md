# 도널드 커누스의 오류 제보 검토 중단

원문: [Moratorium](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html)

HN 토론: <https://news.ycombinator.com/item?id=50674452> (615점, 408개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports> (93점, 20개 댓글)

GN 토론: <https://news.hada.io/topic?id=37999>

## 요약

Donald Knuth가 자신의 홈페이지에 올린 짧은 공지다.
50년 넘게 독자가 보낸 책의 오류 제보를 받아 새 인쇄본이 나오기 전에 고쳐 왔는데,
LLM이 보급되면서 독자들의 생산성이 크게 올라 제보가 읽는 속도보다 훨씬 빨리
들어온다고 한다.
그는 이 내용이 자신에게 매우 중요해서 책임지고 모든 것을 꼼꼼히 검증하려 하며,
검증에는 시간이 드는데 가용 시간이 지금은 0보다 작다고 적는다.
최근 몇 주간 들어온 제보를 무작위로 살핀 결과 대다수는 다른 사람이 이미 낸
문제의
반복이었다.

임시 정책은 다음과 같다.
2026년 11월 25일 이후에 낸 오류 제보는 해당 책의 알려진 오류 목록을 갱신해
게시할 때까지 보지 않는다.
제보를 받는 책은 페이지의 목록에서 확인하게 되어 있고, 공지 시점에는 목록이
비어 있으며 곧 항목을 추가하길 바란다고 적혀 있다.
그는 처음부터 오류를 낸 것과 한 번에 한 가지밖에 처리하지 못하는 것을 사과하고,
기존 제보를 인간적으로 가능한 한 빨리 처리하겠다고 한다.

## 분석

### 비용의 비대칭

제보를 만드는 비용은 LLM으로 크게 줄었지만 제보를 확인하는 비용은 그대로다.
GeekNews의 dkseq5는 이 점을 짚으며 대다수가 중복이라면 알려진 오류 목록이
갱신되어 공개되는 것만으로도 부담이 꽤 줄지 않을까 하고 보았다.[^dkseq5]
Knuth의 정책이 바로 이 구조를 따른다.
목록을 갱신하기 전에는 새 제보를 보지 않는다는 것은 중복을 걸러 낼 기준 자료를
먼저 만들겠다는 뜻이다.
HN의 amzok은 같은 오류를 여럿이 보고하는 것이 문제의 핵심이며,
Knuth가 아직 공식 오류 목록에 반영하지 못한 데서 양쪽 모두에게 생긴 문제라고
정리했다.[^amzok]

### 접수 중단이 아니라 접수 순서의 변경

mmahemoff는 Knuth가 제보를 받는 일을 닫은 것이 아니라 같은 문제가 반복되는 것을
막으려는 것이며 공개 이슈 트래커나 에이전트로 걸러 내는 방법이 필요할 것이라고
썼다.[^mmahemoff]
fallingbananna는 이미 알려진 오류 목록이 있고 공지가 그것을 갱신하겠다고 했다고
짚었다.[^fallingbananna]
공지의 문장도 이 해석과 맞는다.
금지하는 것은 영구적인 접수가 아니라 목록 갱신 전의 확인이다.

## 비평

### 책임은 누구에게 있는가

HN의 hackermailman은 문제는 LLM이 아니라 이미 알려진 오류를 확인하지도 않고
보내는 사람들이라고 했고,[^hackermailman]
perching_aix는 이미 보고된 것인지 알려면 에이전트가 먼저 확인해야 하느냐고
되물으며 보내는 사람의 책임인지 따졌다.[^perching_aix]
gspr은 이런 방식이 LLM을 많이 쓰는 사람들이 모든 일을 하는 방식과 닮았고,
스스로 돌아보게 하기가 불가능하다고 썼다.[^gspr]
공지가 비난의 대상을 정하지 않은 만큼, 이 논쟁은 기술의 문제인지 사용 습관의
문제인지에서 갈렸다.

### 직접 걸러 내면 되지 않느냐

astrobe_는 LLM이 중복 제보를 쉽게 찾을 수 있을 것이라고 했고,[^astrobe_]
nazgul17은 자체 호스팅 모델로 제보를 걸러내는 것은 작은 모델도 하는 일이라고
썼다.[^nazgul17]
ithkuil은 커뮤니티가 만든 오류 중복 제거 파이프라인을 소개했다.[^ithkuil]
이에 대한 반론은 Lobste.rs의 gerikson이 달았다.
팀을 관리하는 일이 Knuth가 일찍 은퇴한 이유 자체이며,
그가 은퇴한 이유는 TAOCP를 마치려면 최소 20년의 전업이 필요하다고 보았기
때문이라고
썼다.[^gerikson]
bitshift는 그가 1990년 1월 1일부터 이메일 주소가 없는 것으로 유명하다고
알렸다.[^bitshift]
작업을 위임하는 해법은 그의 일하는 방식과 맞지 않는다는 지적이다.
thephyber는 에이전트로 걸러 내는 일이 유지보수자에게 부과되는 또 하나의
세금이라고
했다.[^thephyber]

### 보상 제도와의 관계

Lobste.rs의 gir는 Knuth에게 오류를 제출하는 것은 지적 능력을 보이는 일이고
그가 수표를 주어 인정하는 것인데 LLM이 찾은 것을 제출하는 것은 속임수에 가깝다고
썼다.[^gir]
mariusor는 그가 그렇게 보는 것 같지 않고 단지 책의 오류가 줄기를 바랄 뿐이라고
답했다.[^mariusor]
mitsuhiko는 이 보상을 만든 것이 Knuth이며 사소한 오타에도 수표를 주었다는 점을
짚었다.[^mitsuhiko]
공지는 보상에 대해 언급하지 않으며, 중단의 이유로 중복과 시간만 든다.
보상 구조가 제보량의 증가에 영향을 주었는지는 공지만으로 알 수 없다.

## 인사이트

### 자동화된 기여가 유지보수자에게 오는 방식

이 사례는 오픈소스 이슈 폭주와 같은 구조다.
기여를 만드는 비용이 내려가면 기여의 평균 품질이 아니라 중복이 먼저 늘어난다.
thephyber는 이것을 유지보수자를 향한 사실상의 DDoS라고 불렀고,
swiftcoder는 거의 90세인 사람이 수십 년 전에 낸 책의 오류 제보에 직접 답하고
있다는
점을 들어 LLM으로 쓴 스크립트가 그에게 휴식을 주기를 바랐다.[^swiftcoder]
petesergeant는 버그 바운티 프로그램을 운영하는데 이를 다루는 방법은
데이터베이스와
에이전트 외에 없다고 썼다.[^petesergeant]
같은 압력을 받는 프로그램에서는 접수 창구가 아니라 알려진 문제의 공개 목록이 첫
번째
방어선이 된다.

### 한 사람의 검증이라는 기준

Knuth가 모든 제보를 직접 검증한다는 원칙을 유지하기 때문에 병목이 생긴다.
novedevo는 사람이 오류를 찾았다면 책을 매우 꼼꼼히 읽었다는 뜻이어서 기쁨의
이유가
되지만 기계가 찾은 오류, 특히 그럴듯하지만 틀린 제보 속에 묻힌 것은 기쁨이 없을
것이라고 썼다.[^novedevo]
jamesw는 50년간 아무에게도 문제가 되지 않은 오류를 전부 찾아 Knuth를 귀찮게 할
가치가 있느냐고 의학의 과잉진단에 비유했다.[^jamesw]
이 논쟁의 바탕에는 오류를 모두 없애는 것이 목적인지, 책을 꼼꼼히 읽는 사람의
공동체가
목적인지의 차이가 있다.
공지는 전자에 가까운 문장(정확성에 대한 개인적 책임)으로 쓰였지만,
정책은 후자의 방식(사람이 읽는 속도에 맞추기)을 지킨다.

---

[^dkseq5]: <https://news.hada.io/topic?id=37999#cid70767>

[^amzok]: <https://news.ycombinator.com/item?id=50676217>

[^mmahemoff]: <https://news.ycombinator.com/item?id=50675924>

[^fallingbananna]: <https://news.ycombinator.com/item?id=50676927>

[^hackermailman]: <https://news.ycombinator.com/item?id=50675910>

[^perching_aix]: <https://news.ycombinator.com/item?id=50675980>

[^gspr]: <https://news.ycombinator.com/item?id=50676164>

[^astrobe_]: <https://news.ycombinator.com/item?id=50675832>

[^nazgul17]: <https://news.ycombinator.com/item?id=50683131>

[^ithkuil]: <https://news.ycombinator.com/item?id=50686805>

[^gerikson]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_d9nhct>

[^bitshift]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_1n2jjz>

[^thephyber]: <https://news.ycombinator.com/item?id=50675996>

[^gir]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_obswzm>

[^mariusor]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_rbivqz>

[^mitsuhiko]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_56p4e6>

[^swiftcoder]: <https://news.ycombinator.com/item?id=50676030>

[^petesergeant]: <https://news.ycombinator.com/item?id=50676198>

[^novedevo]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_q1akkm>

[^jamesw]: <https://lobste.rs/s/xkvuyy/knuth_moratorium_on_bug_reports#c_bn1gfn>
