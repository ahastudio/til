# AI 브라우저 게임의 획일화

원문: [Why is everyone making the same game?](https://hkattelu.com/blog/why-is-everyone-making-the-same-game/)

HN 토론: <https://news.ycombinator.com/item?id=51110905> (434점, 297개 댓글)

GN 토론: <https://news.hada.io/topic?id=39977>

## 요약

필자는 2026년 12월 소셜 피드에 브라우저 게임 게시물이
급증한 것을 보고 왜 결과물이 서로 닮았는지 살핀다.

### 급증의 배경

- 쓰지 않으면 사라지는 구독 사용량을 태우려는 심리를 원인으로 꼽는다.
- 12월 21일 Claude Opus 5.6 출시와 연말 사용량 2배 행사가 겹쳤다.
- 게임을 모르는 사람도 “AAA급 게임을 만들라”고 지시해 올린다.

### 닮은꼴의 증거

프롬프트가 공개된 43개 항목의 903쌍을 비교했더니 10단어 이상 이어서
같은 것은 세 쌍이었고, 서로 다른 계정 사이에서는 한 쌍이었다.
그런데도 게임 이름(Fall Line, Low Sun 등)과 화면 구성,
“게임 엔진 없음” 같은 문구가 반복된다.
필자는 질 낮은 프롬프트가 큰 규모의 수렴을 만든다고 추정한다.

### 플랫폼의 대상

브라우저 게임 게시 사이트 30곳을 조사하고, 플랫폼 회사가
노리는 것은 플레이어보다 남는 사용량을 가진 개발자라고 결론 내린다.
AIGameShare에서는 4주 사이 늘어난 목록 490개 중 463개가 운영자 계정에서 나왔다.

## 분석

### 복사 없이 생기는 수렴

프롬프트가 거의 겹치지 않는데 결과가 닮는다는 점이 핵심이다.
Dr_Birdbrain은 새 모델이 나오자 모두가 게임 아이디어를 물었고
비슷한 답을 받았을 것이라고 추정한다.[^birdbrain]
arjie는 사람들의 취향 자체가 평범해서
도구를 주면 비슷한 것을 만든다고 본다.[^arjie]

### 도구 이전에도 있던 현상

gyomu는 20여 년 전 RPG Maker 커뮤니티의
게임도 대부분 비슷했다고 회고한다.[^gyomu]
바뀐 것은 완성과 게시의 속도다.

## 비평

### 표본과 추정

비교한 프롬프트는 두 갤러리의 43개이고 일부는 발췌문이다.
사용량 소진이 급증의 큰 원인이라는 설명은 사례 인용에 기댄 추정이며,
proc0는 모델 능력 향상이 더 큰 공통 원인이라고 본다.[^proc0]
유지율 수치를 찾지 못했다는 점은 필자도 인정하는 한계다.

### 매몰 비용이라는 말

rustyhancock은 초기화되는 할당량을 쓰는 것은
매몰 비용 오류가 아니라고 지적한다.[^rusty]

## 인사이트

### 구체적인 의도가 차이를 만든다

지시가 비어 있는 자리는 모델의 흔한 선택으로 채워진다.
무엇을 빼고 무엇을 다르게 할지 정한 사람이 닮은 결과에서 벗어날 가능성이 크다.

### 첫 버전 다음의 작업

cousin_it은 쉽다면 왜 계속 빠르게 나아지는 게임이 없느냐고 묻는다.
[^cousin]
matheusmoreira는 몇 달을 들이고도 첫 시험 플레이에서
물리 오류를 고쳐야 했다고 적는다.[^matheus]
값이 싸진 것은 첫 모습이고 재미를 다듬는 일은 남아 있다.

---

[^birdbrain]: <https://news.ycombinator.com/item?id=51111541>

[^arjie]: <https://news.ycombinator.com/item?id=51111579>

[^gyomu]: <https://news.ycombinator.com/item?id=51111737>

[^proc0]: <https://news.ycombinator.com/item?id=51112067>

[^rusty]: <https://news.ycombinator.com/item?id=51111836>

[^cousin]: <https://news.ycombinator.com/item?id=51112080>

[^matheus]: <https://news.ycombinator.com/item?id=51111824>
