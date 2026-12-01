# Anthropic 격자 논문 제목 트윗

트윗: [Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings](https://twitter.com/justalexoki/status/2127397764250456277)

HN 토론: <https://news.ycombinator.com/item?id=50701252> (529점, 713개 댓글)

GN 토론: <https://news.hada.io/topic?id=38145>

## 요약

taoki(@justalexoki)가 2026년 11월 30일에 올린 트윗이다.
본문은 논문 제목으로 보이는 한 줄이 전부이고, 제목은 Quasi-polynomial quantum
algorithms for integral lattices and module lattices of small rank over
power-of-two cyclotomic rings다.
트윗 아래에는 Nadim Kobeissi(@kaepora)의 앞선 트윗이 인용되어 있고, 이 트윗의 조회수는 11만 3,800회로 표시된다.

인용된 Kobeissi의 트윗은 같은 날 올라왔다.
그는 Anthropic이 이번 주에 공개할 계획인 암호 분석 결과의 사본을 입수했다고
쓴다.[^kaepora-1]
결과가 있고 매우 중요하지만, 저자들에게 무례하지 않도록 Anthropic이 공개하기
전에는 더 말하지 않겠다고 한다.
공개는 24시간 안에, 늦어도 이번 주 안에 이루어질 것이라고 한다.
그는 이 암호학적 결과가 전적으로 Claude에게 프롬프트를 주는 것으로 발견된 것처럼
보인다고 쓰고, 결과가 RSA에 관한 것이 아니라고 밝힌다.[^kaepora-1]
이어진 트윗에서는 이 결과가 현재 배포된 형태의 비트코인과 이더리움 같은 주요
암호화폐에 영향을 준다고 보지 않는다고 덧붙인다.[^kaepora-2]

이 트윗에 달린 답글은 세 개가 보인다.
Sir Lemmings는 암호학 전문가가 원상(preimage)에 솔트를 붙이지 않았다는 농담을
올렸고,[^sir_lemmings] jpberdel은 농담이라고 밝히는 한 줄을 적었다.[^jpberdel]
puddleduckable은 배포된 양자 내성 암호화가 이제 모두 양자에 취약해졌고 영향받지
않는 양자 내성 암호가 있지만 널리 쓰이지 않으며, 일반 사용자에게는 큰 일이
아니라고 요약했다.[^puddleduckable]
이어서 Anthropic이 이 일을 알리는 방식을 매우 강하게 비판했다.[^puddleduckable]

HN의 yetsira는 한 글을 인용해 이 제목의 출처를 설명했다.
Charles Hoskinson이 논문 제목의 암호학적 해시를 트윗해 내용을 밝히지 않고도
나중에 알고 있었음을 증명하는 약속으로 삼았는데, Michael DeBono가 Gemini와
Fable로 그럴듯한 제목을 모두 추측해 이 해시의 원상을 찾았다는
내용이다.[^yetsira]
Sir Lemmings의 농담은 이 일을 가리키는 것으로 읽힌다.

## 분석

### 제목 한 줄이 알려 주는 범위

제목은 세 가지 한정을 담는다.
알고리즘이 양자 알고리즘이고, 걸리는 시간이 준다항식(quasi-polynomial)이며,
대상이 정수 격자(integral lattice)와 2의 거듭제곱 원분체(power-of-two cyclotomic
ring) 위의 작은 rank 모듈 격자라는 점이다.
이 한정은 격자에 기반한 표준 양자 내성 암호가 쓰는 수학 구조와 겹쳐 보인다.
이는 제목에서 이끌어 낸 해석이며, 트윗은 어떤 암호 체계가 영향을 받는지 말하지
않는다.

### 앞선 소문과 이어지는 자리

이 트윗은 2026년 11월 26일부터 이어진 소문의 한 단계다.
처음에는 프런티어 연구소가 2048비트 RSA를 깼다는 소문이었고, 이후 Anthropic의
이론적 암호 분석 돌파구 주장이 나왔다.
Kobeissi의 트윗은 소문 가운데 RSA 부분을 부정하는 쪽으로 범위를 좁혔고, 이
트윗의 제목은 그 범위를 격자 문제로 옮긴다.
소문의 대상이 RSA에서 격자로 바뀌는 과정이 한 주 사이에 트윗 몇 개로 이루어진
셈이다.

HN에서 seydor는 Anthropic이 며칠 동안 소문을 방치하면서 권위 있는 발표를 하지
않은 것이 부끄럽다고 썼다.[^seydor]
SpicyLemonZest는 Anthropic이 몇 주 전에 비공개 암호학 학회에서 발표를 했으며,
지금의 소동은 지도부가 크게 알릴 의도가 없던 결과를 둘러싼 소셜 미디어의
전염으로 보인다고 답했다.[^SpicyLemonZest]
epistasis는 이런 큰 결과를 작은 전문가 집단에 먼저 알리는 것이 보통이라고
덧붙였다.[^epistasis]

### 공개된 논문과 맞춰 보면

이 트윗의 제목과 비슷한 내용의 논문이 Anthropic의 저장소에 올라 있다.
제목은 Galactic quasi-polynomial quantum algorithms for integral and module
lattices이고 날짜는 2026년 11월이다.[^paper]
초록은 준다항식 시간의 양자 알고리즘을 주장하며, 핵심 도구는 정수 격자의
쌍대에서 이산 가우시안을 표집하는 것이라고 한다.[^paper]
2의 거듭제곱 원분체 위의 polylogarithmic rank 모듈 격자에서는 SVP, SIVP, CVP를
차원에 선형인 인자로 근사하고, 짧은 비밀과 오류를 가진 Module-LWE의 무작위
사례를 푼다고 한다.[^paper]
트윗의 제목에는 있는 of small rank over power-of-two cyclotomic rings가 공개된 제목에는 없고, 공개된 제목에는 Galactic이 붙어 있다.

## 비평

### 해시를 풀어서 얻은 제목은 출처의 신뢰와 별개다

트윗은 제목을 어떻게 얻었는지 밝히지 않고 제목 외의 주장도 하지 않는다.
HN 댓글의 설명대로라면 이 제목은 유출이 아니라 공개된 해시를 거꾸로 푼 결과다.
haakon은 두 사람이 각각 제목의 해시(하나는 SHA3, 다른 하나는 SHA2-256)를
공개했고, 논문 제목처럼 범위가 좁은 문장은 원상을 찾을 수 있다고 썼다.[^haakon]
이 경로에서 제목이 논문의 것이라는 보증은 해시와 일치한다는 사실뿐이고, 해시를
올린 쪽이 실제로 논문을 봤다는 점은 여기서 따로 확인되지 않는다.
공개된 논문의 제목이 트윗의 제목과 다르다는 점은 이 제목이 초안 단계의 것이거나
다른 판본이라는 가능성과 해시를 만들 때의 제목이 달랐다는 가능성을 구별하게 해
주지 않는다.

### 127자짜리 문장을 추측으로 찾을 수 있다는 설명은 의심을 받았다

akersten은 이 정도로 단어가 많은 제목이 해시에서 복원되었다는 사실이 오히려
놀랍다고 썼고,[^akersten] superluserdo는 127자, 16단어의 문자열을 어떻게 그냥
추측하느냐고 물었다.[^superluserdo]
ivankra는 논문 제목이라는 강한 사전 지식으로 작은 언어 모델에서 문장을 생성하면
20~30비트 정도의 엔트로피이고, RTX 5090은 초당 약 2의 34제곱 번의 SHA-256을
계산하므로 집에서도 가능하다고 답했다.[^ivankra]
이 계산은 댓글 작성자의 추정이며 실제로 어떻게 복원했는지는 트윗에 없다.

### 영향을 단정한 답글은 논문의 초록과 맞지 않는다

puddleduckable은 배포된 양자 내성 암호화가 이제 모두 취약해졌다고 요약한다.
논문의 초록은 알고리즘이 galactic이어서 실행 시간의 한계가 점근적일 뿐이고,
ML-KEM과 ML-DSA의 파라미터 집합에는 실용적이지 않다고 밝힌다.[^paper]
초록의 문장은 점근적 결과와 실제 파라미터에서의 공격 가능성을 구별하는데, 답글의
요약은 그 구별을 지운다.
이 답글은 한 사용자의 의견이고 이 트윗의 주장은 아니다.

### 발견 과정에 대한 서술은 한 사람의 전언이다

Kobeissi는 결과가 전적으로 Claude에게 프롬프트를 주어 발견된 것처럼 보인다고
쓴다.[^kaepora-1]
사본을 본 한 사람의 인상이며, 연구 과정이 어땠는지는 논문이 밝히는 만큼만 알 수
있다.
트윗들이 이 서술을 반복하면 근거는 늘지 않고 노출만 늘어난다.

### 파급은 인용된 트윗에서 나온다

이 트윗의 조회수는 11만 3,800회이고 인용된 Kobeissi의 트윗은 260만 회로
표시된다.
제목만 담은 트윗의 영향은 인용한 원 트윗의 신뢰에 기대고 있어서, 이 트윗 자체의
정보량으로 읽을 수는 없다.

## 인사이트

### 해시로 약속한 제목은 공개 전에 검증 가능한 주장이었다

논문이 나오기 전에 제목이 먼저 돌면,
공개된 논문이 그 제목을 얼마나 맞히는지 따져 볼 수 있다.
이번에는 해시가 공개되어 있었으므로 맞춰 보는 일이 논문 공개를 기다리지 않아도
되었다.
복원한 제목의 해시가 원래 해시와 같다는 것은 계산으로 확인되지만, 그 제목이 실제
논문의 제목이라는 것은 해시를 올린 쪽의 말에 달려 있다.
핵심 용어(준다항식, 양자, 정수 격자, 모듈 격자, 2의 거듭제곱 원분체)가 공개된
논문에 대부분 나타나므로 제목은 실제 내용을 꽤 가리킨 셈이다.
다만 솔트 없이 짧고 범위가 좁은 문장의 해시를 올리면 제목이 풀린다는 점은
약속(commitment) 방식의 교훈이며, 이 사건이 유출이라기보다 약속의 실패로 보이는
이유다.

### 위험 판단은 파라미터와 상수로 갈린다

공개된 논문의 초록은 이 알고리즘이 점근적이며 현재의 표준 파라미터에는
실용적이지 않다고 스스로 밝힌다.
그러면 현장의 판단은 취약하다와 안전하다로 갈리지 않고, 점근적 결과가 구체적인
파라미터에서 얼마나 큰 자원을 요구하느냐로 갈린다.
이 판단을 바꿀 관찰은 구체적인 파라미터에 대한 자원 추정이 나오거나, 후속 연구가
점근적 상수를 줄이는 것이다.
그때까지 마이그레이션 계획은 소문의 강도가 아니라 후속 연구의 진행에 맞춰 점검
지점을 두는 편이 합리적이다.
이는 글에 없는 해석이다.

HN의 dhx는 5월의 한 논문이 ML-KEM-1024를 공격하는 다항 시간 양자 알고리즘을
주장했고 물리 큐비트 140만 개, 논리 큐비트 1,400개가 든다고 소개했다.[^dhx]
이전의 비슷한 주장 가운데 오류로 철회된 것도 있었다는 점은 평가에 같이 놓아야
한다.
ameliaquining은 Aaronson이 며칠 전에 이 결과가 곧바로 쓸 수 있는 공격은 아니라고
말했다고 전했다.[^ameliaquining]
j2kun은 Anthropic이 논문을 내놓기 전까지는 대부분 추측이라고 덧붙이면서, 격자
암호의 표준 선택이 더 약했다고 알려져 있었던 것은 아니고 성능과 보안의
절충이었다고 정리했다.[^j2kun]

### 범위가 한 주 사이에 계속 좁혀졌다

2048비트 RSA가 깨졌다는 소문에서 시작해, 결과는 RSA와 무관하다는 말을 거쳐, 격자
문제의 양자 알고리즘이라는 논문 제목으로 범위가 좁혀졌다.
소문이 구체적인 문서로 바뀔수록 주장은 작아지고 검증 가능해졌다.
같은 현상은 다른 소문에서도 반복되므로, 처음의 강한 형태가 아니라 구체적 문서가
나온 뒤의 형태를 기준으로 판단하는 것이 시간을 아낀다.

---

[^kaepora-1]: Twitter, [I've obtained a copy of the cryptanalytic result that Anthropic plans to publish this week.](https://twitter.com/kaepora/status/2127356379153211694), 2026-11-30

[^kaepora-2]: Twitter, [In order to help defuse economic uncertainty, which I think is a responsible thing to do, I will further disclose that I do not believe that this result affects major cryptocurrencies like Bitcoin or Ethereum as they are deployed today.](https://twitter.com/kaepora/status/2127377768606232665), 2026-11-30

[^paper]: Anthropic, [Galactic quasi-polynomial quantum algorithms for integral and module lattices](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf), 2026-11-30

[^sir_lemmings]: <https://twitter.com/sir_lemmings/status/2127421187785634025>

[^jpberdel]: <https://twitter.com/jpberdel/status/2127414664858398995>

[^puddleduckable]: <https://twitter.com/puddleduckable/status/2127407883633447200>

[^yetsira]: <https://news.ycombinator.com/item?id=50705228>

[^haakon]: <https://news.ycombinator.com/item?id=50701699>

[^akersten]: <https://news.ycombinator.com/item?id=50704211>

[^superluserdo]: <https://news.ycombinator.com/item?id=50705924>

[^ivankra]: <https://news.ycombinator.com/item?id=50706374>

[^seydor]: <https://news.ycombinator.com/item?id=50705234>

[^SpicyLemonZest]: <https://news.ycombinator.com/item?id=50705334>

[^epistasis]: <https://news.ycombinator.com/item?id=50705611>

[^dhx]: <https://news.ycombinator.com/item?id=50701805>

[^ameliaquining]: <https://news.ycombinator.com/item?id=50704734>

[^j2kun]: <https://news.ycombinator.com/item?id=50707402>
