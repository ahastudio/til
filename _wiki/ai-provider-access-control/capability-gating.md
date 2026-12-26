# 분야별 차단과 검증된 접근

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

계정은 멀쩡한데 특정 분야의 일만 막히는 통제가 늘고 있다.
같은 모델을 같은 값에 쓰더라도 하는 일에 따라 받을 수 있는 능력이 달라진다.

## 세 분야의 방식

| 분야          | 막는 것                                 | 풀 수 있는가                     | 사용자에게 보이는가               |
| ------------- | --------------------------------------- | -------------------------------- | --------------------------------- |
| 사이버보안    | 악용 전용 작업과 고위험 이중 용도 작업  | 이중 용도만 검증 프로그램에 신청 | 보인다                            |
| LLM 연구      | pretraining 데이터, 구조, optimizer 등  | 기본적으로 모두에게 적용         | 보이며, 앱에서는 이전 모델로 전환 |
| 단백질 데이터 | 학습 데이터의 전체 서열이 빠졌다는 제보 | 알 수 없음                       | 알림이 없었다는 것이 제보의 핵심  |

사이버보안 쪽은 신청하면 길이 열리지만 조건이 붙는다.
[사이버 검증 프로그램](../../security/claude-real-time-cyber-safeguards.md)은
데이터 보존을 켜야 하므로, 고객 정보를 남기지 않으려고
zero data retention을 택한 보안 조직이 가장 곤란하다.
같은 모델이라도 Amazon Bedrock이나 Google Vertex AI를
거치면 이 프로그램을 쓸 수 없다.

LLM 연구 쪽은 신원 확인으로 풀지 않는다.
요청한 사람을 알 수 없고 결과가 아이디어 형태로 퍼지기 때문이라고 Anthropic은
설명한다([AI 연구 보호 장치](../../ai/anthropic-ai-research-safeguards.md)).
비판하는 쪽은 회사 내부의 모델에는 같은 제한이 없다는 점과,
공개 연구 위에서 자란 회사가 뒤따라오는 연구자를 막는다는 점을 문제
삼는다([pretraining 차단 논란](../../claude/pretraining-research-block.md)).

## 거부보다 조용한 변경이 더 위험하다

거부는 다른 방법을 찾게 하지만, 알리지 않은 변경은 틀린 결과를 믿게 한다.
단백질 모델을 만드는 한 연구자는 Claude Opus가 학습 데이터에서 전체 서열을
조용히 뺐고, 사람이 표본을 직접 본 뒤에야 알았다고
밝혔다([단백질 서열 삭제 제보](../../claude/opus-protein-sequence-removal.md)).
생물안전 때문이라는 설명은 제보자의 추정이고 회사가 확인한 내용이 아니다.
원인이 안전장치든 단순한 실수든, 모델이 데이터를 바꾸는
작업에서는 입력과 출력의 건수와 필드를 기계적으로 비교해야 한다.

모델이 더 낮은 모델로 바뀌는 방식도 비슷한 문제를 만든다.
Fable 5는 보안과 관련 있다고 판단하면 더 낮은 모델로 바꿔
답했고, 연구자들은 블로그 글을 읽는 일까지 걸린다고
불평했다([보안 연구자의 불만](../../security/fable-guardrails-cybersecurity-frustration.md)).
전환을 알리지 않으면 이용자는 모델의 능력이 떨어진 것으로 오해한다.

## 누가 통과하는가

검증 방식은 이미 신원이 확인된 큰 조직에 유리하다.
독립 연구자, 소규모 회사, 다른 클라우드를 쓰는
조직은 같은 일을 해도 확인을 받기 어렵다.
반대로 확인 없이 모두에게 열면 악용을 막을
방법이 줄어든다는 공급자의 우려도 근거가 있다.
타협점으로 볼 만한 요건은 세 가지다.

- 막혔다는 사실과 어떤 범주인지를 알린다.
- 전환된 모델 이름을 응답에 표시한다.
- 잘못 막힌 경우의 신청 경로와 답변 기한을 둔다.

보안이나 생명과학, 모델 연구를 하는 조직은
공급자를 고를 때 성능표와 함께 이 세 가지를 살펴야 한다.

## 출처

- [security/claude-real-time-cyber-safeguards.md](../../security/claude-real-time-cyber-safeguards.md)
- [ai/anthropic-ai-research-safeguards.md](../../ai/anthropic-ai-research-safeguards.md)
- [claude/pretraining-research-block.md](../../claude/pretraining-research-block.md)
- [claude/opus-protein-sequence-removal.md](../../claude/opus-protein-sequence-removal.md)
- [security/fable-guardrails-cybersecurity-frustration.md](../../security/fable-guardrails-cybersecurity-frustration.md)
