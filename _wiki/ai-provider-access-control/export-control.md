# 정부의 수출 통제

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

2026년 6월 미국 정부는 이미 출시된 상용 AI 모델의
접근을 수출 통제 권한으로 멈췄다.
공급자가 계속 팔고 싶어 해도 모델이 사라질 수 있다는 것을 보여 준 사건이다.

## 3주 동안 일어난 일

| 날짜     | 일어난 일                                                                               |
| -------- | --------------------------------------------------------------------------------------- |
| 6월 4일  | SK텔레콤이 보안 컨소시엄 참여와 Mythos 조기 접근을 발표                                 |
| 6월 12일 | 외국인 접근을 막으라는 지시, Anthropic이 Fable 5와 Mythos 5를 모든 고객에게 중단        |
| 6월 26일 | 미국 기관 100여 곳에 Mythos 5 재개, 같은 날 OpenAI가 GPT-5.6을 승인된 파트너에게만 공개 |
| 6월 30일 | 두 모델의 통제 전면 해제 통지, 다음 날부터 복구 시작                                    |

지시는 외국인을 향한 것이었지만
국적을 확인할 방법이 없어 미국 고객까지 함께 막혔다.
대상이 좁은 규제도 구분할 수단이 없으면 전면 중단이 된다는 뜻이다.

## 이유에 대한 설명은 하나가 아니다

- 탈옥(jailbreak): 정부는 안전장치를 우회하는 방법을 근거로 들었다([접근 중단](../../claude/fable-mythos-access-ban.md)).
- 중국 연계 의혹: 접근 권한을 받은 SK텔레콤을 미국 관리들이 문제 삼았고, 회사는 강하게 부인했다([SK텔레콤](../../claude/sk-telecom-mythos-export-controls.md)).
- 정치적 동기: 행정부와 Anthropic의 불편한 관계를 이유로 보는 해석이 있다([정치적 그림자](../../ai/fable-mythos-ban-political-shadow.md)).

보안 전문가 Katie Moussouris는 문제의 프롬프트가 “이
코드를 고쳐 줘”에 가까운 평범한 방어 작업이었다고
반박했다([Fix this code](../../security/feds-fable-5-fix-this-code-not-jailbreak.md)).
다만 근거가 된 논문이 공개되지 않아 이 반박도 밖에서 확인하기 어렵다.
해제할 때도 무엇이 달라졌는지는 알려지지
않았으므로([통제 해제](../../claude/fable-mythos-export-control-lifted.md)),
이용자는 다음 중단의 조건을 예측할 수 없다.

## 동맹국 이용자의 위치

한국의 참여 기관은 SK텔레콤에 대한 의혹 때문에 Samsung Electronics,
SK 하이닉스, 한국인터넷진흥원(KISA)까지 한꺼번에 접근을 잃었다.
개별 위험이 아니라 국적이 기준이 된 셈이다.
유럽 관리들도 접근 시점을 미국이 혼자 정하는 데 불만을
나타냈다([Mythos 5 통제](../../claude/mythos5-export-control.md)).

이 빈자리를 겨냥한 제품도 나왔다.
일본의 Sakana AI는 수출 통제 위험이 없다는 점을
내세웠다([아시아 기업의 대응](../../ai/asian-ai-fills-anthropic-export-ban-gap.md)).
그러나 여러 모델을 API로 조율하는 제품이라면 그 아래의
모델이 막힐 때 함께 영향을 받을 수 있다.
다른 나라 회사의 제품이라는 사실과 미국 통제에서
자유롭다는 사실은 따로 확인해야 한다.

## 남은 변화

OpenAI는 정부의 사전 접근 절차가 기본값이 되어서는 안 된다고
하면서도 따랐다([GPT-5.6 프리뷰](../../openai/gpt-5-6-sol-preview.md)).
사건은 끝났지만 정부가 멈추라고 하면 멈춘다는 선례와,
파트너 목록을 정부가 보는 절차는 남았다.
미국 밖의 조직에는 최신 모델을
업무의 필수 단계로 두지 않는 것이 현실적인 대비다.

관련: 이런 중단에 대비하는 수단의 효과는
[open-weight 모델의 효과와 한계](open-weight-as-hedge.md)에서 다룬다.

## 출처

- [claude/fable-mythos-access-ban.md](../../claude/fable-mythos-access-ban.md)
- [claude/mythos5-export-control.md](../../claude/mythos5-export-control.md)
- [claude/fable-mythos-export-control-lifted.md](../../claude/fable-mythos-export-control-lifted.md)
- [claude/sk-telecom-mythos-export-controls.md](../../claude/sk-telecom-mythos-export-controls.md)
- [ai/fable-mythos-ban-political-shadow.md](../../ai/fable-mythos-ban-political-shadow.md)
- [security/feds-fable-5-fix-this-code-not-jailbreak.md](../../security/feds-fable-5-fix-this-code-not-jailbreak.md)
- [ai/asian-ai-fills-anthropic-export-ban-gap.md](../../ai/asian-ai-fills-anthropic-export-ban-gap.md)
- [openai/gpt-5-6-sol-preview.md](../../openai/gpt-5-6-sol-preview.md)
