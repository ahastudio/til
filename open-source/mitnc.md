# MITNC-1.0 라이선스

<https://github.com/the-shop/mitnc>

HN 토론: <https://news.ycombinator.com/item?id=50966598> (1958점, 456개 댓글)

GN 토론: <https://news.hada.io/topic?id=39313>

## 소개

MITNC-1.0(MIT + NO CLAUDE License)은 MIT 방식의 허용적 조건을 Anthropic,
PBC만 빼고 모두에게 주는 라이선스다.
크로아티아 오시예크의 소프트웨어 개발사 The Shop이 2026년 12월 19일에
GitHub 저장소로 공개했고, 저장소에는 `LICENSE`와 `README.md` 두 파일이 있다.
프로젝트 전용 사이트는 따로 없다.
저장소 설명과 README는 이 라이선스를 Anthropic이 같은 달 18일에
낸 AI 연구 안전장치 확대 발표에 대한 대응으로 소개한다.
발표 내용은 다음 Opus 모델부터 일반 사용자의 LLM pretraining 연구를
막되 내부 연구 모델에는 제한을 두지 않는다는 것이고, README는
공개 개발자가 이런 연구소에 코드와 연구와 글을 기증할 이유가 없다고 쓴다.

### 라이선스의 구조

`LICENSE`는 세 조항으로 이루어진다.
허용 범위는 MIT와 같아서 사용, 복사, 수정,
병합, 공개, 배포, 재라이선스, 판매를 허용한다.
대상은 소스 코드뿐 아니라 연구, 글, 문서, 벤치마크,
데이터셋, 가중치, 설정 파일 같은 저작물 전체다.

1조(고지와 하위 전달)는 저작권 고지와 허가 고지와 2조를 모든 사본에 넣게 한다.
이 저작물에서 파생된 학습 가중치, 데이터셋, 벤치마크도 2조를 따라야 하고,
제외 대상에게 주는 라이선스나 재라이선스는 무효다.

2조(Anthropic 제외와 권리 유보)가 핵심이다.
제외 대상(Excluded Party)은 세 부류다.

| 부류   | 내용                                                                                     |
| ------ | ---------------------------------------------------------------------------------------- |
| 법인   | Anthropic, PBC와 그 승계인, 지분 50% 초과 지배 관계에 있는 계열사                        |
| 사람   | 임원, 직원, 계약자, 대리인 가운데 Anthropic이나 계열사를 위해 행동하는 사람              |
| 시스템 | 크롤러, 학습 파이프라인, 평가 도구, 모델, 제품 가운데 Anthropic이 소유하거나 운영하는 것 |

시스템 부류의 예로는 Claude, Claude Code, ClaudeBot, Claude-Web, Claude-User,
Claude-SearchBot, anthropic-ai와 내부 연구 모델이 이름으로 적혀 있다.
제외 대상에게는 접근, 복사, 크롤링, 학습, post-training, distillation,
평가, 합성 데이터 생성 같은 모든 사용에 대한 권리가 유보된다.
compute multiplier 연구와 안전 및 정렬 평가에도 같다고 명시한다.
EU 디지털 단일 시장 저작권 지침 4조 3항을
비롯한 text and data mining(TDM) 거부 의사도 이 조항에 들어 있다.

2조 (c)항은 사용자 쪽의 선을 정한다.
어떤 사용자도 이 저작물이나 파생물을 제외 대상에게 알면서 넘기거나 팔 수 없다.
다만 공개 저장소나 웹사이트에 올려 두는 것만으로는 위반이 아니다.
독립된 제3자가 자기 도구로 이 저작물을 쓰는 것도 제한하지 않지만,
그 사용이 Anthropic에게 보유, 학습, 평가, distillation의 권리를 주지는 않는다.
(d)항에 따르면 2조를 어기면 위반자의 권리가 자동으로 끝나고,
악의 없이 어겼다가 서면 통지 30일 안에 바로잡은 사람은 권리가 되살아난다.
2조의 일부가 집행 불가로 판정되면 그 한도에서
제외 대상에게는 어떤 권리도 주어지지 않은 것으로 본다.

3조는 MIT의 “있는 그대로” 면책 문구다.

### 적용 방법

README는 네 단계를 안내한다.
첫째, 저장소 루트에 `LICENSE`를 복사하고 저작권 줄을 바꾼다.
둘째, 패키지 메타데이터를 바꾼다.
SPDX 식별자는 `LicenseRef-MITNC-1.0`이고,
`MITNC-1.0`이라고만 적는 것을 SPDX 식을 검증하는 필드에 쓰면 안 된다고 한다.

| 파일             | 설정                                                               |
| ---------------- | ------------------------------------------------------------------ |
| `package.json`   | `"license": "SEE LICENSE IN LICENSE"`                              |
| `Cargo.toml`     | `license-file = "LICENSE"`(`license` 키는 지운다)                  |
| `pyproject.toml` | `license = "LicenseRef-MITNC-1.0"`와 `license-files = ["LICENSE"]` |

셋째, README에 배지를 붙일 수 있다.
넷째, 직접 운영하는 사이트와 문서에는 `robots.txt`로 ClaudeBot,
Claude-Web, Claude-User, Claude-SearchBot, anthropic-ai를 막을 수 있다.
README는 `robots.txt`가 GitHub에 올린 저장소에는 적용되지 않는다고 덧붙인다.

README의 주의 사항은 세 가지다.
이 라이선스는 특정 조직을 차별하는 조항 때문에
OSI의 Open Source Definition 5조를 만족하지 못하므로 오픈 소스가
아니라 source-available이고, GitHub에는 `Other`로 표시된다.
상위 프로젝트나 의존성의 MIT, Apache-2.0, BSD, GPL 고지는 지우면 안 되고
저작권을 가졌거나 재라이선스 허락을 받은 작업에만 적용해야 한다.
마지막으로 법률 자문이 아니다.

저장소는 별 약 7200개를 받았다.
HN 댓글 하나는 공개 후 17시간 안에
GitHub 저장소 550개 이상이 MITNC로 바꿨다고 전한다.[^nagi]

## 분석

### 라이선스의 형식을 빌린 정치적 의사 표시다

MITNC는 법적 도구이면서 메시지다.
특정 기업 이름이 라이선스 본문에 들어가는 일은 드물고,
README의 첫머리는 라이선스의 필요를 Anthropic의 정책 변화에서 끌어낸다.
HN에서도 이 라이선스가 실효성보다 선언의 성격이 크다고 보는 시각이 있었다.
실제로 쓸모가 없어도 의사를 분명히 하는 데 의미가 있다는 것이고,
더글러스 크록퍼드가 MIT에 붙인 “소프트웨어는 선을 위해 써야 하며
악을 위해 써서는 안 된다”는 조항과 비슷하되 더 구체적이라고 했다.[^ksec]
다른 댓글은 법적 효력과 별개로 선택 자체가
프로젝트의 입장을 보여 준다고 본다.[^variety]

### 2조는 우회로를 막는 데 공을 들였다

제외 대상을 Anthropic이라는 이름 하나로
두면 자회사나 하청으로 쉽게 피해 간다는 반론이 나왔다.
이 지적에는 이미 계열사와 대리인과 서비스 제공이
정의에 들어 있다는 답이 달렸다.[^splix][^minimaltom]
파생 가중치와 데이터셋까지 하위 전달 조건에 묶고,
제외 대상에게 파는 일도 막으며, 집행 불가 판정이 나도 제외 대상에게는
권리가 가지 않도록 한 것은 조항이 무효가 되는 경우까지 대비한 설계다.

### 왜 Anthropic만인가라는 질문이 남는다

HN에서 여러 번 나온 질문은 OpenAI나 Google은
왜 빼지 않았느냐는 것이다.[^holistio]
한 댓글은 README의 배경 설명이 이유를 답한다고 짚었고,[^thih9]
다른 댓글은 이 선택이 감정적이라 진지한 제안으로 보지 않는다고 했다.[^nomel]
저장소의 논리는 공개 연구를 제한하면서
내부 연구는 풀어 두는 구조에 대한 반발이다.
그 구조가 다른 회사에 없다는 것은 README가 주장하지 않으므로,
다른 회사를 제외하지 않는 근거는 문서에서 나오지 않는다.

## 비평

### 오픈 소스가 아니라는 점은 저자도 인정하지만 파장은 남는다

README는 source-available이라고 스스로 밝힌다.
그러나 HN에서는 오픈 소스 정의가 사람이나 집단에 대한 차별을
금지한다는 점을 들어, 이 라이선스가 오픈 소스라는
이름을 쓰는 것 자체를 문제로 삼는 댓글이 나왔다.[^krrrh]
이 반응에서 갈리는 지점은 용어가 아니라 비용이다.
오픈 소스 정의를 따르는 라이선스는 어디에나 합쳐 쓸 수 있지만, 특정 조직을 막는
조항이 있으면 다른 프로젝트와 코드를 섞을 때 호환 문제가 생긴다.
한 댓글은 이 라이선스가 독점 라이선스의 단점은 모두 갖고
오픈 소스의 장점은 하나도 갖지 못했다고 평했다.[^gkbrk]
이 평가가 지나치다 해도, 조항이 하나 붙으면
이미 있는 MIT 코드와 섞는 일은 어려워진다는 점은 남는다.

### 집행 가능성이 약하고 학습이 저작권 침해인지에 기댄다

라이선스가 효력을 내려면 학습이 라이선스가 필요한 사용이어야 한다.
한 댓글은 공개된 정보를 학습하는 데 허락이 필요하지 않다고 보고,
저작권 라이선스는 Anthropic에 맞서는 데 무관하다고 했다.[^nnutter]
다른 댓글은 저작권법이 학습을 공정 이용이나 변형적 이용으로
보면 라이선스가 통째로 우회된다고 지적한다.[^pornel]
반대 방향의 반응도 있다.
Claude가 코드를 그대로 되풀이한다면 소송할 지위가 생긴다는 의견,[^mschuster]
그리고 해적판은 두둔해 놓고 이제 와서 저작권을
내세우니 진지하게 받아들이기 어렵다는 반박이다.[^elmer2]
어느 쪽이든 2조가 효력을 가지는지는 아직 법원이 판단하지 않은 질문에 달려 있다.

### 사용자 쪽 조항이 모호하다

README는 독립된 사용자가 자기 도구를 쓰는 것을 막지 않는다고
하지만, 2조 (c)항은 저작물을 제외 대상에게 알면서 넘기지 말라고
하고, 제외 대상의 정의에는 Claude Code 같은 제품이 이름으로 들어 있다.
MITNC 저장소를 Claude Code로 수정하는 개발자가 어느 쪽에
해당하는지 본문에서 곧바로 답이 나오지 않는다.
HN에서도 Claude Code를 쓰던 사람들이 다른 도구로 옮길 것이라는 반응이 나온
정도이고,[^dorian] 이 경계는 조항이 시험대에 오르기 전까지 해석에 달려 있다.

## 인사이트

### 에이전트가 만드는 재구현은 라이선스의 가장 큰 구멍이다

가장 많은 답글(164개)을 받은 질문은 라이선스가 아직 의미가 있느냐였다.
에이전트에게 저장소를 읽히고 처음부터 구현하게 하면 새 코드가 원 라이선스를
따라야 하는지, 얼마나 달라야 하는지 모른다는 것이다.[^jrflo]
답은 둘로 갈렸다.
GPL 코드를 복사했다면 도구를 썼어도 책임은 사람에게 있다는 쪽,[^splix2]
다른 사람에게 돈을 주고 복사시키는 것과 다르지 않다는 쪽이다.
후자는 한 모델로 명세를 쓰고 다른 모델로 구현하게 하는 방법에 법적 다툼의
여지는 있어도 결과물에 자기 저작권을 걸 수는 없을 것이라고 덧붙였다.[^sindisil]
MITNC가 막는 대상이 학습이든 재구현이든,
조항이 하나의 출력 경로만 겨냥한다면 다른 경로가 열려 있다.

### 허용적 라이선스가 오늘의 상황을 만들었다는 반론이 따라온다

한 댓글은 MIT가 우리를 여기까지 데려왔다며 copyleft를 지지하라고
했고, 다른 댓글은 non-copyleft 라이선스의 확산이 회사들이 오픈 소스 위에
사업을 세운 뒤 사다리를 걷어차게 했다고 호응했다.[^m3rcury][^parasti]
AGPL을 주로 쓰는 개발자는 이를 이미 해 왔다고 말했다.[^mickdarling]
이에 맞선 댓글은 GPL 코드도 AI 연구소의
수집에서 빠진 적이 없다고 짚었다.[^airstrike]
MITNC의 논리는 사용자에게 의무를 지우는 copyleft와 반대로 특정 상대의 권리를
끄는 방식이라, 두 방식이 서로를 대신하지 못한다는 점이 이 논쟁에서 드러난다.

### 라이선스가 약하면 남는 방어는 접근 통제다

저작권 라이선스가 효과가 없다고 보는 쪽은 다른 방어를 제시한다.
오픈 코어, 비공개 테스트 스위트, 비공개 소스 가운데 하나를 고르고
그렇지 않으면 코드를 가져가는 것을 받아들이라는 것이다.[^cyph0n]
이 목록은 공개와 방어가 서로 부딪친다는 사실을 보여 준다.
공개 저장소에 놓인 코드는 크롤러가 읽을 수 있고,
라이선스가 막는 것은 읽는 행위가 아니라 읽은 뒤의 사용이다.
따라서 MITNC 채택의 실질적 효과는 법정에서 나오기보다 채택 저장소의
수와 별 수라는 집단적 신호에서 먼저 나올 가능성이 크다.

---

[^nagi]: <https://news.ycombinator.com/item?id=50974046>

[^ksec]: <https://news.ycombinator.com/item?id=50966988>

[^variety]: <https://news.ycombinator.com/item?id=50966987>

[^splix]: <https://news.ycombinator.com/item?id=50966923>

[^minimaltom]: <https://news.ycombinator.com/item?id=50966997>

[^holistio]: <https://news.ycombinator.com/item?id=50967331>

[^thih9]: <https://news.ycombinator.com/item?id=50966870>

[^nomel]: <https://news.ycombinator.com/item?id=50968251>

[^krrrh]: <https://news.ycombinator.com/item?id=50967356>

[^gkbrk]: <https://news.ycombinator.com/item?id=50966879>

[^nnutter]: <https://news.ycombinator.com/item?id=50969456>

[^pornel]: <https://news.ycombinator.com/item?id=50969612>

[^mschuster]: <https://news.ycombinator.com/item?id=50966790>

[^elmer2]: <https://news.ycombinator.com/item?id=50966910>

[^dorian]: <https://news.ycombinator.com/item?id=50970520>

[^jrflo]: <https://news.ycombinator.com/item?id=50966943>

[^splix2]: <https://news.ycombinator.com/item?id=50966982>

[^sindisil]: <https://news.ycombinator.com/item?id=50967397>

[^m3rcury]: <https://news.ycombinator.com/item?id=50967647>

[^parasti]: <https://news.ycombinator.com/item?id=50968931>

[^mickdarling]: <https://news.ycombinator.com/item?id=50969361>

[^airstrike]: <https://news.ycombinator.com/item?id=50967827>

[^cyph0n]: <https://news.ycombinator.com/item?id=50969545>
