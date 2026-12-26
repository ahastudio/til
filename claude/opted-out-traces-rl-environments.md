# 학습 거부 Claude trace의 RL 환경 활용 논쟁

Ask HN: [Does Anthropic use opted-out Claude traces to build RL environments?](https://news.ycombinator.com/item?id=51050528)

## 요약

dmitriisn이 2026-12-25에 Hacker News에 올린 질문이다.
Anthropic의 개인정보 처리방침을 읽어 보니, 한 조항은 입력과 출력을 모델 학습을
제외한 서비스 개선과 연구에 쓴다고 하고, 다른 조항은 계정 설정에서
거부하지 않으면 모델 학습과 개선에 쓴다고 한다는 것이다.
여기서 거부한 사용자의 trace을 바탕으로, 그 사용자가 풀던 것과
비슷한 문제를 푸는 강화학습(RL) 환경을 만들 수 있는지를 묻는다.
질문자는 월 20달러나 200달러짜리 구독이
보조를 받는 이유가 여기에 있을 수 있다고 덧붙였다.

이어진 설명에서 질문자가 말하는 시나리오는 사용자가 Claude로 X를 만들고,
코딩 에이전트 무리가 그 trace를 설계도로 삼아 환경을 재현하고,
그 환경에서 모델을 학습시키는 것이다.[^dmitriisn]
형식상 데이터를 학습에 넣지 않고
파생물만 환경에 쓰는 경우를 묻는 것이다.[^dmitriisn]

답은 갈렸다.
l1n은 그렇게 하지 않는다고 짧게 답했다.[^l1n]
gpm은 l1n의 프로필에 링크된 사이트를 근거로
Anthropic의 Systems Team Lead라고 짚었다.[^gpm]
changoplatanero는 거부하면 비슷한 문제를 푸는 데도 데이터를 쓰지 않는다고
답했으나, 그 가운데 일부는 추측의 어조로 적었다.[^changoplatanero]
여러 댓글은 회사의 설명을 믿기 어렵다고 반응했다.

## 분석

### 질문이 겨냥한 빈틈

질문의 핵심은 학습이라는 단어의 범위이다.
원본 trace를 학습 데이터에 넣는 것과,
trace에서 문제의 형태를 뽑아 새 과제를 만드는 것은 기술적으로 다르다.
TZubiri는 RL 과정이나 benchmark와 test의 구성처럼 사용자 내용으로
모델을 개선하는 모든 방식이 학습에 포함되어야 한다고 보면서도,
현재 문구로는 회사가 학습이 아니라고 주장할 여지가 있다고 적었다.[^TZubiri]

whatshisface는 실제 대화를 직접 학습 데이터로 쓰는 가치는
on-policy rollout이 필요해 제한되므로, 간접적인 예외가 있다면 세션을
유용하게 만드는 기술적 필요와 맞아떨어진다고 주장했다.[^whatshisface]
이 주장이 맞다면 관심의 대상은 원문 보관보다 파생물의 생성과 사용이다.

### 거부해도 남는 예외

Anthropic의 개인정보 도움말은 소비자 제품에서
채팅과 코딩 세션을 모델 개선에 쓰는 조건으로 사용자의 허용,
안전 검토 표시, 별도의 명시적 참여를 든다.[^privacy]
안전 검토로 표시된 대화는 Safeguards 팀이 쓰는
모델의 학습에도 쓸 수 있다고 적는다.[^privacy]
엄지 평가 같은 피드백을 보내면 해당 대화 전체가 최대 5년 보관되고
학습에도 쓰일 수 있다.[^privacy]

API 문서는 보관한 데이터를 명시적 허락 없이
모델 학습에 쓰지 않는다고 한다.[^retention]
그러나 Zero Data Retention 계약이 있어도 자동 안전 시스템이
표시한 입력과 출력은 최대 2년 보관될 수 있다.[^retention]
andoando와 areoform도 이 안전 예외를 문제로 지적했다.[^andoando][^areoform]

## 비평

### 단정과 증거의 차이

거부한 데이터로 RL 환경을 만든다는 증거는 질문에도 댓글에도 제시되지 않는다.
과거의 저작권 분쟁이나 다른 회사의 사례를 들어 그럴 것이라고
본 댓글은 신뢰의 문제를 말할 뿐 이 행위가 있었다는 근거가 되지 않는다.
반대로 l1n의 부정도 회사의 공식 발표가
아니라 한 직원으로 보이는 사용자의 댓글이다.
whatshisface는 직무 밖의 기술적 기밀까지 아느냐고 되물었다.[^whatshisface-know]

### 조항 사이 관계의 모호함

질문자가 인용한 두 조항은 서로 다른 목적을 설명한다.
하나는 학습을 뺀 개선과 연구, 다른 하나는 거부하지 않았을 때의 학습이다.
문제는 두 목적 사이에 있는 작업, 곧 trace에서 평가 과제나 환경을
만드는 일이 어느 쪽인지 질문이 인용한 문구만으로는 정해지지 않는다는 점이다.
회사가 이 작업의 분류를 직접 밝히면 풀릴 수 있는 모호함이다.

### 구독 가격에서 끌어낸 추론

구독이 손해를 감수하는 가격이라는 전제는 댓글에서도 다툼이 있다.
k0dyn은 API 가격과의 비교 외에 구독이 보조를
받는다는 근거가 있느냐고 물었다.[^k0dyn]
전제가 맞더라도 낮은 가격은 시장 점유율 확보로도 설명되므로,
데이터 활용의 증거가 될 수 없다.

## 인사이트

### 데이터가 아니라 파생물에 대한 약속

학습에 쓰지 않겠다는 약속은 원본을 가리키는 것처럼 읽힌다.
합성 과제, 평가 항목, 요약된 실패 유형처럼 원본에서
나온 것까지 포함하는지는 따로 써야 한다.
민감한 작업을 맡기는 조직은 학습 거부 여부와 함께 파생물의 생성,
보관 기간, 사용 목적을 계약에서 확인해야 한다.

### 검증할 수 없는 설정의 한계

vb-8448은 화면의 토글 하나를 정말 믿느냐고 물었다.[^vb-8448]
사용자는 설정이 지켜지는지를 밖에서 확인할 방법이 거의 없다.
그래서 신뢰는 설정 화면보다 감사(audit) 가능성과 위반했을 때의 책임에 달려 있다.
검증이 필요한 수준의 기밀이라면 직접 통제하는
하드웨어에서 open-weight 모델을 쓰는 선택이 남는다.

### 안전 검토라는 분류의 영향

거부 설정과 별개로 표시된 대화에는 다른 규칙이 적용된다.
분류기의 오탐이 늘면 사용자가 거부했다고 생각한 대화가 더 오래 보관되고
안전 목적의 학습에 쓰일 수 있는 범위도 넓어진다.
따라서 거부 설정의 실효성을 따질 때는 분류기가 무엇을
표시하는지와 이의를 제기할 방법이 있는지를 함께 봐야 한다.

---

[^dmitriisn]: <https://news.ycombinator.com/item?id=51052458>

[^l1n]: <https://news.ycombinator.com/item?id=51050606>

[^gpm]: <https://news.ycombinator.com/item?id=51051118>

[^changoplatanero]: <https://news.ycombinator.com/item?id=51050738>

[^TZubiri]: <https://news.ycombinator.com/item?id=51052445>

[^whatshisface]: <https://news.ycombinator.com/item?id=51050854>

[^privacy]: Anthropic Privacy Center, [Is my data used for model training?](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)

[^retention]: Claude Platform Docs, [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)

[^andoando]: <https://news.ycombinator.com/item?id=51051025>

[^areoform]: <https://news.ycombinator.com/item?id=51051805>

[^whatshisface-know]: <https://news.ycombinator.com/item?id=51051033>

[^k0dyn]: <https://news.ycombinator.com/item?id=51050988>

[^vb-8448]: <https://news.ycombinator.com/item?id=51051257>
