# AI 시대 개발자의 계급의식

원문: [Why is everyone excited to be unemployed? - naivefoal](https://foal.neocities.org/post/llm_programming)

HN 토론: <https://news.ycombinator.com/item?id=51092087> (102점, 107개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed> (69점, 79개 댓글)

GN 토론: <https://news.hada.io/topic?id=39970>

## 요약

naivefoal의 글은 LLM 코드 생성에 직접 이해관계가 없는
개발자들까지 열광하는 이유를 개발자와 고용주의 관계에서 찾는다.
글은 2026-12-24에 게시됐고 12-28에 수정됐다.
저자는 직장에서 임원들이 무인 소프트웨어 공장에 참여하지 않는 개발자를
해고하겠다고 말하고, 동료들의 반응은 환호부터 체념까지 갈린다고 적는다.

저자에 따르면 개발자의 높은 급여는 숙련 인력의
부족과 소프트웨어의 높은 이익률에서 나왔다.
사무실의 맥주나 낮잠 캡슐 같은 혜택은 개발자의 힘을 보여 주는
증거가 아니라, 흩어진 개인을 달래는 관리 수단이었다.
협상력은 단결과 집단행동에서 나오는데 개발자들은 이를 충분히 쓰지 않았다.
신입 채용, 마감, 성과 지표, 의료보험과 고용의
연결도 조직화를 어렵게 하는 장치로 설명한다.

LLM은 소유 계급에게 개발자의 협상력을 한꺼번에 없앨 수단이다.
저자는 LLM 코드의 품질이 나빠서 쓰지 않는 것이 아니며,
2026년에는 충분히 쓸 만하다고 인정한다.
설계와 검토 같은 병목도 빨라지거나 사라질 수 있다고 본다.
생성 코드를 이해하는 사람이 없어지면 다시 LLM에 기대게 되고,
검토까지 LLM이 맡으면서 사람이 참여하는 개발은 밀려난다고 예측한다.

후반부는 산업과 정치로 넓어진다.
저자는 AI 업체가 과점을 지키려 `rogue agent`를 빌미로 한 규제를 끌어내고,
로컬 모델은 하드웨어 가격으로 제약될 것이라고 주장한다.
SAFE AI Act와 TRACE Act를 그 사례로 들며,
TRACE Act를 추진한 의원들이 Anthropic과 금전 관계가 있다고 적는다.
결론은 자신의 생계를 허무는 일을 계속하거나,
노동 계급과 함께 생성 AI 사용을 거부하거나 둘 중 하나라는 것이다.

## 분석

### 품질 논쟁에서 협상력 논쟁으로

글의 특징은 반대의 근거를 코드 품질에 두지 않는 데 있다.
품질이 좋아져도 반론이 사라지지 않고,
오히려 협상력을 더 빨리 잃는다는 구조가 된다.
고객이 받아들이는 최소 품질이 기준이 되면,
개발자의 장인 정신은 고용을 지키는 근거가 되기 어렵다.

### 개인의 만족과 집단의 위치

저자는 재작성이나 기술 선택 논쟁을 허용하는
일까지 개발자를 붙잡아 두는 방식으로 읽는다.
이 관점에서 LLM의 즐거움은 개인에게는 실제여도 직군의 위치를 설명해 주지 않는다.

HN의 arjie는 컴퓨터로 무언가를 만드는 일이 좋고
저자와 가치관이 달라 함께 파업하지 않겠다고 답했다.[^arjie]
같은 곳에서 mikojan은 노동 조직의 핵심이 돈보다 통제권이며,
개발자에게 유리할 때에는 일하는 방식의 자유도 컸다고 반박했다.[^mikojan]

## 비평

### 예정된 결말과 저항 호소의 긴장

글은 시장 경쟁 때문에 기업에 선택권이 거의 없다고 말한 뒤,
전 세계의 모든 AI 사용을 함께 거부하자고 요청한다.
두 주장이 함께 서려면 경쟁 압력을 이길 경로가 필요한데,
본문은 노동조합과 산별교섭 읽을거리를 드는 데서 멈춘다.
Lobste.rs의 henrycatalinismith는 조직화 경험에서 이길 수 있는 계획이 없으면
사람을 모으기 어렵다고 지적했다.[^henrycatalinismith]

### 기술과 결정 주체의 구분

Lobste.rs의 chobeat는 해고하고 일을 비숙련화하는 주체는 AI가 아니라 경영자와
자금이며, 사회 문제에는 조합 같은 사회적 해법이 필요하다고 했다.[^chobeat]
글도 고용 관계를 길게 다루지만, 결론에서는 용도와
관계없이 모든 생성 AI 사용을 비윤리적이라고 본다.
Lobste.rs의 Quin은 시각장애인으로 보조 기술을 만든다며,
수익이 안 돼 방치됐던 소프트웨어 목록이 AI로 줄었다고 적었다.[^quin]
이런 용도까지 거부해야 하는 이유는 글에서 따로 다뤄지지 않는다.

### 근거가 약한 예측

협상력 상실, 품질 저하, 사람 참여 개발의 소멸은 모두 강한 예측이지만,
고용이나 급여의 변화를 보여 주는 수치는 제시되지 않는다.
`rogue agent`를 위장 공격에 쓸 것이라는 주장은 특히 무거운데,
계획이나 실행을 보여 주는 자료가 없다.
Lobste.rs의 tonyg는 저자가 OpenAI의 사고
보고서에 나온 `warning shot` 표현을 가리킨 것으로 읽었다.[^tonyg]
사고를 규제의 계기로 삼는 것과 사고를 꾸미는 것은 다른 주장이어서
이 해석만으로 위장 공격 예측이 뒷받침되지는 않는다.

### 로컬 모델의 제약

저자는 휴대전화에서 로컬 모델을 돌리려면 큰 돌파구가 필요하다고 본다.
Lobste.rs의 mxey는 Apple과 Google이 이미 휴대전화에서
작은 로컬 모델을 제공한다고 지적했다.[^mxey]
이에 dvogel은 큰 모델은 전력과 배터리의 제약이 남는다고 답했다.[^dvogel]
로컬 모델이 과점을 견제하는지는 모델 크기와 쓰임을 나눠 따져야 한다.

## 인사이트

### 사용 여부보다 넓은 협상 의제

도구를 쓸지 말지의 선택만으로는 일하는 조건이 정해지지 않는다.
생성 코드의 책임자, 검토 시간, 배포 중단 권한, 절감분의 배분,
신입의 학습 기회는 도입한 팀도 협상할 수 있는 항목이다.
사용을 거부하는 사람과 받아들이는 사람이 함께 다룰 수 있는 지점이기도 하다.

### 이해를 가진 사람의 가치

저자가 말한 것처럼 누구도 코드의 구조를 모르게 되면,
장애 대응과 변경은 모델 제공자에게 더 의존한다.
이해를 유지하는 시간을 낭비로 볼지 위험 관리 비용으로
볼지는 조직이 정해야 할 문제다.
설명할 수 있는 사람이 있는 영역을 기록하면 의존의 범위가 드러난다.

### 공개 자산에 대한 관점

글은 현대 프로그래밍이 대체로 무급인 오픈 소스 노동 위에 섰다고 말한다.
Lobste.rs의 michiel은 그 공유 자산의 상당 부분이 개발자를 위한 것이었고,
이제 사용자가 직접 원하는 일을 하게 되면 반갑다고 했다.[^michiel]
접근을 넓히는 이익과 개발자의 소득을 지키는 이익은 같지 않으므로,
둘을 한 구호로 묶지 않고 따로 설계할 필요가 있다.

---

[^arjie]: <https://news.ycombinator.com/item?id=51093101>

[^mikojan]: <https://news.ycombinator.com/item?id=51093474>

[^henrycatalinismith]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_yhukvp>

[^chobeat]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_fr24fh>

[^quin]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_xvuwun>

[^tonyg]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_q5uih3>

[^mxey]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_fg9lc3>

[^dvogel]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_yu375q>

[^michiel]: <https://lobste.rs/s/b4ne78/why_is_everyone_excited_be_unemployed#c_suvzwi>
