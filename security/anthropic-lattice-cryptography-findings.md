# Anthropic 격자 암호 분석 결과 초기 평가

원문: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/)

HN 토론: <https://news.ycombinator.com/item?id=50707834> (748점, 392개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/zoulel/initial_assessment_anthropic_s_findings> (20점, 9개 댓글)

GN 토론: <https://news.hada.io/topic?id=38160>

## 요약

암호 사고 검토 그룹(Cryptography Incident Review Group, CIRG)이 2026년 11월
30일에 낸 첫 성명이다.
11월 16일에 Anthropic이 CIRG 회원 몇 명에게 격자 암호에 관한 수학 결과 모음을
전달했고, 성명은 그 결과를 평가한다.
격자 암호는 양자 컴퓨터에 견디도록 설계된 양자 내성 암호(post-quantum
cryptography, PQC)의 대표 계열이다.
Anthropic의 결과는 구조화된 격자와 비구조화 격자 두 종류를 다룬다.
구조화된 격자 가운데 모듈 격자(module lattice)는 NIST가 표준으로 정한 여러 PQC의
바탕이다.

핵심 결과는 모듈 격자 문제의 일부, 곧 Ring-LWE와 Module-LWE의 일부 변형을
공격하는 양자 준다항식 시간 알고리즘이다.
반면 Anthropic은 주류 격자 암호 체계에 대한 고전적 공격의 개선은 없다고
보고했고, 비구조화 격자에 대한 양자 공격의 개선도 없다고 했다.
성명은 보고서의 다른 결과가 비구조화 격자 암호의 이론적 토대를 강화한다고 보고,
이를 양자 내성 안전성을 뒷받침하는 의미 있는 증거로 평가한다.

NIST 표준 ML-KEM과 ML-DSA에 대해서는 이 공격이 지금까지 알려진 최선의 공격보다
훨씬 많은 계산을 요구한다고 한다.
기존 공격도 이미 실용 범위를 크게 벗어나는데, 새 공격의 규모는 성명이
'은하급(galactic)'이라고 부를 정도다.
대규모 양자 계산이 필요하고, 이는 같은 크기의 고전 계산보다 훨씬 비싸다.
의미는 점근적이다. 표준을 특정 방식으로 키우면 양자 안전성이 예상보다 느리게
늘어난다는 뜻이다.
성명은 이 공격이 곧 개선될 것으로 예상하며, 개선이 NIST 표준이나 실용 구조화
격자 체계의 공격 비용을 실제로 낮추는지가 남은 질문이라고 한다.

성명의 권고는 일곱 가지다.
첫째, PQC로의 전환을 계속한다.
전환을 미루면 훨씬 적은 양자 자원으로 깨지는 체계에 더 오래 의존하게 된다.
둘째, 연구자는 이 기법이나 다른 기법이 표준을 위협하는지 계속 평가한다.
셋째, 현행 NIST 표준을 쓰는 쪽은 응용이 지원하는 가장 높은 보안 수준을 고른다.
넷째, 수학적 기반이 서로 다른 방식을 묶은 하이브리드를 쓴다.
다섯째, 개별 방식을 빠르게 교체할 수 있게 시스템을 민첩하게 설계한다.
여섯째, NIST 등은 효율을 다소 잃더라도 다양한 설계의 공개 키 체계를 추가로
표준화한다.
일곱째, 선도 AI 연구소는 암호 커뮤니티와 함께 현재와 미래의 체계를 평가하고,
무엇을 시도했고 어떤 체계가 버텼으며 얼마나 노력이 들었는지 공유한다.

각주 세 개가 수치를 덧붙인다.
점근적 실행 시간은 2의 거듭제곱 차수 n의 원분체(cyclotomic ring) 위 계수 k인
모듈 격자에 대해 n^poly(k)·log(n)이고, k가 고정되면 n^O(log n)이다.
이 결과는 OpenAI의 지수 시간 가설 반증에 기대는 최근의 고전적 준지수 시간
공격과는 별개라고 한다.
AI 모델은 공격을 최적화하고 비용을 추정하는 데 쓰였다.
가장 작은 매개변수 집합인 ML-KEM-512와 ML-DSA-44에 대해서도 공격 비용은 양자
연산 2^1000회조차 훨씬 밑돈다고 비교한다.
점근적 속도 향상은 각 구조 성분의 차수 n이 커질 때 적용되는데, ML-KEM과 ML-DSA는
n을 256으로 고정하고 계수 k를 키워 보안 수준을 올린다.

## 분석

### 결과의 크기는 실용이 아니라 점근에 있다

성명이 밝히는 비용은 기존 공격보다 훨씬 크고, 표준 매개변수에서의 구체적인 해독
비용은 제시되지 않는다.
HN의 mswphd는 몇 달 전 HAWK 사례의 공격은 실용적이었지만 이번 공격은 이론상의
실행 시간에만 의미가 있다고 짚었다.[^mswphd]
성명의 각주 3이 말하듯 ML-KEM과 ML-DSA는 n을 256으로 고정하므로, n이 커질 때
성립하는 점근 결과가 표준의 안전 여유를 바로 줄이지는 않는다.
다만 점근 속도가 느려진다는 사실 자체가 설계 가정에 대한 정보다.
Lobste.rs의 david_chisnall은
이 공격이 우주에 들어가지 않을 크기의 양자 컴퓨터를 요구하고,
그런 기계가 있다면 같은 자원으로 고전 컴퓨터를 병렬로 늘려
AES 키를 먼저 무차별 대입할 수 있다고 썼다.
병렬 ALU의 비용은 개수에 거의 비례하지만 큐비트는 얽혀 있어야 해서 개수가 늘수록
어려워진다는 설명이다.[^david_chisnall]
bfiedler는 그래도 양자 내성 암호 공동체가 안전하다고 믿은 알고리즘이
점근적으로는 안전하지 않다고 드러난 것은 흥미로운 이론 결과이며, 이런 발견이
실용 공격으로 이어지는지는 열린 질문이라고 했다.[^bfiedler]

### 구조화 격자는 이미 약한 고리로 지목되어 왔다

HN의 bri3d는 이 결과가 실용적 의미는 없어도 흥미롭다고 했다.
양자 이후(post-quantum)라는 이름의 요점이 양자에 견디는 것이었는데 상당수가
그렇지 않을 수 있고, 구조화 격자가 가장 약한 선택이라는 지적이 이미 있었다는
것이다.[^bri3d]
adrian_b는 SSH에는 이미 sntrup761x25519-sha512 같은 대안이 있고 NTRU Prime은
이런 공격을 처음부터 염두에 두고 설계되었다고 썼다.[^adrian_b]
성명의 여섯째 권고, 곧 다양한 설계의 표준화는 이 지적과 같은 방향이다.

### 하이브리드가 이 상황의 실무 해법이다

commandersaki는 하이브리드 키 교환만 쓰이는 한 ML 계열이 고전 계산으로 무너져도
신경 쓰지 않았을 것이라고 썼다.[^commandersaki]
HN의 dathinab에 따르면 TLS에는 X25519MLKEM768이라는 하이브리드가 표준화되어
지원되며, 두 키 교환의 비밀을 이어 붙여 TLS 키 스케줄러에 넣는다.[^dathinab]
성명의 넷째 권고가 말하는 하이브리드는 이 구조이고, 한쪽이 깨져도 다른 쪽이
남는다.

## 비평

### 성명은 위험도를 판단할 수치를 주지 않는다

공격이 은하급이라는 것과 곧 개선된다는 것이 한 글에 함께 있지만, 개선 여지를
가늠할 근거는 나오지 않는다.
HN의 londons_explore는 Anthropic이 AI로 공격 개선을 시도했을 텐데 찾지 못했다면
뚜렷한 개선이 없을 가능성이 크다고 짚었다.[^londons_explore]
성명은 이 점을 다루지 않고, 각주 2에서 AI가 비용 추정에 쓰였다고만 밝힌다.

### 공개 과정이 비판의 중심이 되었다

HN 반응의 상당수는 수학이 아니라 공개 방식에 있다.
modeless는 최초 공개 뒤 두 주 동안 추측이 퍼졌는데 이를 책임 있는 공개라고 하기
어렵다고 썼다.[^modeless]
stackghost와 neuwirth는 사고 대응 그룹이라는 형식이 사건의 무게를 부풀린다고
보았다.[^stackghost][^neuwirth]
반대로 monocasa는 새 양자 공격의 존재는 하류 영향을 점검할 비공개 논의를
정당화한다고 했고,[^monocasa] hn_throwaway_99는 소문이 트위터에서 과장된 것이지
Anthropic이 책임 있는 공개를 하려 한 것은 정당하다고 옹호했다.[^hn_throwaway_99]
성명 자체는 이 논쟁에 답하지 않는다.

### 평가 주체의 독립성이 한계로 남는다

성명은 결과를 받은 CIRG 회원들의 평가이고, 원 결과는 Anthropic의 저장소에 있다.
mmooss는 수학 연구가 AI 제조사에서 나오고 있다면 더 가치 있는 연구를 내부에
두는지 물었다.[^mmooss]
성명의 일곱째 권고는 AI 연구소가 시도한 것과 버틴 체계를 공유하라는 것인데,
이것이 지켜지는지는 이후 성명에서 드러날 일이다.

## 인사이트

### 기대가 아니라 교체 가능성이 대비의 기준이다

성명의 다섯째 권고, 곧 개별 방식을 빠르게 바꿀 수 있는 설계는 이 결과가 크든
작든 성립하는 대비다.
결과가 더 개선되든 그렇지 않든, 어느 쪽이 맞는지 미리 알 수 없다는 것이 문제의
본질이다.
키 교환과 서명을 한 알고리즘에 묶지 않고 설정으로 바꿀 수 있게 해 두는 일은 지금
가능하고 비용이 작다.
이는 글에 없는 해석이다.

### 안전성 증거의 방향이 둘로 갈린다

같은 보고서에서 구조화 격자에는 새 공격이, 비구조화 격자에는 보강 증거가 나왔다.
효율이 좋은 구조를 얻는 대가가 가정의 강도라는 오래된 절충이 이번에도 드러난
셈이다.
표준이 하나의 계열에 몰려 있으면 이 절충의 위험이 한 번에 실현된다.
성명의 여섯째 권고가 효율 손실을 감수하라고 하는 이유가 여기에 있다.
이는 글에 없는 해석이다.

### 공개의 절차가 결과만큼 논의되었다

HN의 토론은 수학적 내용보다 시기와 형식, 홍보 의도에 훨씬 많은 줄을 썼다.
EGreg는 이번 일을 몇 달 전 HAWK의 경우와 같은 유형으로 읽었고,[^egreg] gojomo는
앞으로 이어질 성명 2, 3번이 후속 공개에서 나올 것이라고 예상했다.[^gojomo]
보안 결과를 다루는 새 기관의 첫 성명이 수학보다 절차의 신뢰를 시험받는다는 점은,
이런 그룹이 앞으로 무엇을 어떻게 공개할지가 공개된 기준으로 쌓여야 한다는
뜻이다.
이는 글에 없는 해석이다.

---

[^mswphd]: <https://news.ycombinator.com/item?id=50708066>

[^bri3d]: <https://news.ycombinator.com/item?id=50708321>

[^adrian_b]: <https://news.ycombinator.com/item?id=50708700>

[^commandersaki]: <https://news.ycombinator.com/item?id=50708926>

[^dathinab]: <https://news.ycombinator.com/item?id=50708132>

[^londons_explore]: <https://news.ycombinator.com/item?id=50708520>

[^modeless]: <https://news.ycombinator.com/item?id=50708322>

[^stackghost]: <https://news.ycombinator.com/item?id=50708658>

[^neuwirth]: <https://news.ycombinator.com/item?id=50713517>

[^monocasa]: <https://news.ycombinator.com/item?id=50709147>

[^hn_throwaway_99]: <https://news.ycombinator.com/item?id=50708495>

[^mmooss]: <https://news.ycombinator.com/item?id=50708315>

[^egreg]: <https://news.ycombinator.com/item?id=50707948>

[^gojomo]: <https://news.ycombinator.com/item?id=50708599>

[^david_chisnall]: <https://lobste.rs/s/zoulel/initial_assessment_anthropic_s_findings#c_b0lpz9>

[^bfiedler]: <https://lobste.rs/s/zoulel/initial_assessment_anthropic_s_findings#c_hazfke>
