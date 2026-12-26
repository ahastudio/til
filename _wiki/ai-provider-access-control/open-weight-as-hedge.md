# open-weight 모델의 효과와 한계

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

내려받은 가중치는 회사나 정부가 원격으로 끌 수 없다.
이것이 open-weight 모델의 가장 분명한 장점이고,
나머지 장점은 어디서 어떻게 돌리느냐에 달려 있다.

## 위험별로 본 효과

| 위험                       | 직접 운영할 때       | 다른 회사가 돌려 주는 API로 쓸 때         |
| -------------------------- | -------------------- | ----------------------------------------- |
| 구독과 약관 변경           | 라이선스 조건만 남음 | 그 회사의 약관을 따름                     |
| 계정 정지                  | 해당 없음            | 같은 모델을 파는 다른 회사로 옮길 수 있음 |
| 모델 폐기와 버전 교체      | 원하는 만큼 유지     | 다른 제공사를 찾아야 할 수 있음           |
| 이미 받은 모델의 수출 통제 | 계속 돌릴 수 있음    | 제공사가 있는 나라의 규제를 받음          |
| 앞으로 나올 모델의 중단    | 줄어들지 않음        | 줄어들지 않음                             |

표의 마지막 줄이 자주 잊힌다.
새 open-weight 모델의 상당수는 중국 연구소에서 나오므로,
공개가 멈추거나 이용이 규제되면 기존 제품은 돌아가도 개선은
늦어진다([미국의 오픈 모델 패러독스](../../ai/american-open-model-paradox.md)).

## 성능 격차는 줄었지만 재는 방식마다 다르다

Sebastian Raschka의 계산에서 대표 open-weight 모델은 상용 최전선보다 대략
2~6개월 늦게 나왔다([격차 추이](../../llm/open-weight-lag.md)).
IBM의 CEO는 비용은 10~25%이고 성능은 90%라고
말했지만, IBM은 회사 안에 설치하는 AI 장비를 파는
쪽이다([온프레미스 open-weight](../../llm/open-weight-on-prem.md)).
Mozilla의 보고서는 개발자의 79%가 오픈 모델을 쓰지만
프로덕션으로 가는 비율은 51%로 폐쇄형의 63%보다 낮다고
했다([오픈소스 AI 현황](../../open-source/state-of-open-source-ai-2026.md)).
이유로 꼽힌 것은 모델의 능력이 아니라 운영 도구와 규정 준수였다.

## 사용량과 지출이 다른 말을 한다

OpenRouter에서 open-weight 모델이 처리한 토큰의
비중은 1년 사이 31%에서 78%로 늘었다.
그런데 지출의 4분의 3 가까이는 여전히 폐쇄형 모델로
갔다([State of AI 2026](../../ai/openrouter-state-of-ai-2026.md)).
많이 쓰는 단순한 일은 싼 모델로 옮겼지만
값을 많이 치르는 일은 남아 있다고 읽을 수 있다.
이 비중은 한 중개 서비스의 고객에게서
나온 것이므로 시장 전체의 비율로 옮겨 읽으면 안 된다.

위험 분산의 관점에서는 이 구분이 유용하다.
이미 싼 모델이 맡는 분류, 추출, 요약은 open-weight로 옮겨도 잃는 것이 적다.
대체하기 어려운 일을 공급자 하나에 맡겨 두었다면 전체 토큰의
대부분이 open-weight라도 핵심 위험은 줄지 않는다.

## 새로 떠안는 부담

직접 운영하면 공급자가 하던 일을 넘겨받는다.
GPU를 묶고, 결과를 캐시하고, 모델을 갱신하고, 안전장치를 두는 일이다.
가중치를 갖고 있어도 숨은 백도어가 없다는 것을 증명할 수는 없다.
모델을 만든 곳과 돌리는 곳은 따로 정할 수 있으므로,
데이터가 걱정이면 믿는 지역의 제공사를 고르는 중간 방법도
있다([AI 비용 관리](../../llm/ai-tokenomics-for-cfos.md)).

유럽에서는 만든 나라까지 따지는 요구가 있다.
Aleph Alpha의 [Kolibri](../../llm/kolibri.md)는 독일과 핀란드의 설비에서
학습하고 가중치를 공개해 외국의 통제에서 벗어났다는 점을 내세운다.
디지털 주권이 중요한 공공 기관에는 최고 성능보다 이 조건이 먼저일 수 있다.

## 규제가 open-weight로 향할 가능성

OpenAI와 Anthropic은 중국산 open-weight 모델의 위험을 정책 담당자에게
경고했고([두 회사의 공통 입장](../../ai/openai-anthropic-unite-against-china-open-models.md)),
Nvidia와 Microsoft와 Meta를 포함한 기업들은 성급한 규제에 반대하는 서한을
냈다([공동 서한](../../ai/tech-giants-letter-open-weight-models.md)).
양쪽 모두 자기 사업에 유리한 입장이라는 점을 감안해 읽어야 한다.
공개된 가중치는 거둬들일 수 없다는 사실이
한쪽에는 위험이고 다른 쪽에는 이점이다.

관련: 여러 공급자를 실제로 함께 쓰는 방법은
[공급자 이중화의 설계](provider-redundancy.md)에서 다룬다.

## 출처

- [ai/american-open-model-paradox.md](../../ai/american-open-model-paradox.md)
- [llm/open-weight-lag.md](../../llm/open-weight-lag.md)
- [llm/open-weight-on-prem.md](../../llm/open-weight-on-prem.md)
- [open-source/state-of-open-source-ai-2026.md](../../open-source/state-of-open-source-ai-2026.md)
- [ai/openrouter-state-of-ai-2026.md](../../ai/openrouter-state-of-ai-2026.md)
- [llm/ai-tokenomics-for-cfos.md](../../llm/ai-tokenomics-for-cfos.md)
- [llm/kolibri.md](../../llm/kolibri.md)
- [ai/openai-anthropic-unite-against-china-open-models.md](../../ai/openai-anthropic-unite-against-china-open-models.md)
- [ai/tech-giants-letter-open-weight-models.md](../../ai/tech-giants-letter-open-weight-models.md)
