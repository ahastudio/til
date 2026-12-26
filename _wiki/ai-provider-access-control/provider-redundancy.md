# 공급자 이중화의 설계

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

공급자를 둘 이상 두는 것만으로는 부족하다.
무엇이 달라야 대체가 되는지는 막힌 이유에 따라 다르기 때문이다.

## 경로를 늘려도 줄지 않는 위험

모델 정지를 겪은 한 스타트업은 라우터 두 개와 제공업체 여섯 곳을 쓰고 있었다.
그런데 Claude Opus 5.5는 모든 경로에서 함께 막혔고,
서비스를 살린 것은 OpenAI 모델로 넘어가는
경로였다([모델 정지 보고](../../claude/anthropic-model-suspension-report.md)).

| 중단의 원인               | 같은 모델의 다른 경로 | 다른 회사의 모델 | open-weight 직접 운영 |
| ------------------------- | --------------------- | ---------------- | --------------------- |
| 서버 장애와 용량 부족     | 효과 있음             | 효과 있음        | 효과 있음             |
| 모델을 만든 회사의 판단   | 효과 없음             | 효과 있음        | 효과 있음             |
| 한 나라 정부의 통제       | 효과 없음             | 나라가 다를 때만 | 이미 받은 모델은 유지 |
| 결제나 중개 서비스의 문제 | 중개를 바꿀 때만      | 중개를 바꿀 때만 | 효과 있음             |

장애에 대해서는 다른 경로의 효과가 수치로도 보인다.
한 용량 부족 사건에서 타격이 큰 제공사들의 성공률은
18%까지 떨어졌지만 OpenRouter를 거친 요청은 97.3%가
끝났다([AI 비용 관리](../../llm/ai-tokenomics-for-cfos.md)).
OpenRouter 직원이 쓴 글의 수치라는 점은 감안해야 한다.

## 중개 서비스도 하나의 공급자다

gateway를 쓰면 모델을 바꾸기 쉬워지지만 gateway 자체에 묶인다.
Stripe가 OpenRouter를 인수한 뒤에는 결제와 모델 선택이 한 회사로
모이게 된다([Stripe와 OpenRouter](../../business/stripe-openrouter.md)).
[OmniRoute](../../ai-tool/omniroute.md) 같은
오픈소스 gateway는 이 의존을 줄이지만 운영은 직접 해야 한다.
무료 계정을 모아 한도를 늘리는 기능까지 쓰면 앞에서
본 [구독 로그인 문제](subscription-clients.md)로 되돌아간다.

접근 권한과 자격 증명을 모델 공급자가
아니라 조직이 직접 쥐는 구조도 도움이 된다.
DoorDash는 에이전트가 쓰는 도구를 사내 gateway 뒤에 모아,
어떤 에이전트를 쓰든 권한을 한곳에서 회수할 수 있게
했다([DoorDash gateway](../../mcp/doordash-agent-gateway.md)).

## 대체 모델은 평소에 시험해야 한다

대체 경로는 전환된 날 품질이 유지될 때만 쓸모가 있다.
프롬프트와 도구 설명은 특정 모델에
맞춰 다듬어지므로 다른 모델에서 결과가 달라진다.

- 회귀 테스트(regression test)를 주 모델과 대체 모델에서 함께 돌린다.
- 서버 오류는 다시 시도하고, 정책 차단은 다시 시도하지 않고 바로 옮긴다.
- 어느 요청이 어느 모델에서 처리되었는지 기록한다.
- 대화 기록과 평가 자료를 공급자 밖에 둔다.

정책 차단을 재시도하면 같은 요청이 쌓여 제한이 길어질 수 있다.

## 완전한 대체가 목표가 아닐 수도 있다

유럽연합 집행위원회는 Matrix를 Microsoft Teams의 대체가 아니라 예비 수단으로
준비한다([Matrix 시험](../../open-source/eu-commission-matrix-trial.md)).
모든 것을 옮기지 않고 멈췄을 때 최소한의 일을 이어 갈 방법만 두는 접근이다.
AI에서도 같은 기준을 쓸 수 있다.
멈추면 매출이 멈추는 기능에는 다른 회사의 모델을 자동 전환으로 두고,
하루쯤 기다릴 수 있는 작업에는 전환 절차만 적어 두면 된다.

반대 방향의 주장도 있다.
세쿼이아캐피털은 기업이 평가와 하네스(harness)와 추가 학습을 갖추어 모델까지
직접 소유하라고 권한다([지능 계층의 소유](../../ai/own-your-intelligence.md)).
사용량이 크고 독자적인 데이터가 있는 회사에는 맞을 수 있지만,
대부분의 조직에는 평가 자료를 갖추는 첫 단계만으로도 공급자를 바꿀 힘이 생긴다.

관련: 모델이 바뀌어도 남는 부분은
[모델이 좋아져도 하네스가 사라지지 않는 이유](../harness-engineering/why-harness-persists.md)에서 다룬다.

## 출처

- [claude/anthropic-model-suspension-report.md](../../claude/anthropic-model-suspension-report.md)
- [llm/ai-tokenomics-for-cfos.md](../../llm/ai-tokenomics-for-cfos.md)
- [business/stripe-openrouter.md](../../business/stripe-openrouter.md)
- [ai-tool/omniroute.md](../../ai-tool/omniroute.md)
- [mcp/doordash-agent-gateway.md](../../mcp/doordash-agent-gateway.md)
- [open-source/eu-commission-matrix-trial.md](../../open-source/eu-commission-matrix-trial.md)
- [ai/own-your-intelligence.md](../../ai/own-your-intelligence.md)
