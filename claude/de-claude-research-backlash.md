# Anthropic 연구 제한과 de-Claude 반발

원문: [De-Claude backlash: Why scientists are protesting Anthropic’s AI restrictions](https://indianexpress.com/article/explained/explained-ai/de-claude-backlash-anthropic-ai-research-restrictions-11018484/)

GN 토론: <https://news.hada.io/topic?id=39840>

## 요약

The Indian Express의 Anagha Jayakumar가 쓴 해설 기사로,
2026년 12월 27일에 갱신되었다.
Anthropic이 12월 18일에 AI 연구 제한을 발표하자 연구자들이 Claude 구독을
해지하기 시작했고, 이 움직임이 de-Claude로 불린다는 내용이다.
제한은 12월 21일 Claude Opus 5.6 출시와 함께 적용되었고,
차단된 요청은 Sonnet 5.5와 Opus 5.5로 넘어간다.

발표의 핵심은 모델 크기와 관계없이 최신 Opus에서
LLM pretraining 연구를 막는 것이다.
학습 코드 작성과 GPU 사용 최적화는 할 수 있지만,
같은 능력을 더 적은 연산으로 얻게 하는 compute multiplier 연구는 제한된다.
Anthropic은 AI가 후속 모델 개발을 가속하는 recursive self-improvement를
우려한다고 설명하며, 무관한 정상 연구가 막힐 수 있다는 점도 인정했다.

기사가 전한 반응은 다음과 같다.

| 인물 또는 기관                     | 주장                                                               |
| ---------------------------------- | ------------------------------------------------------------------ |
| Chenyan Xiong(Carnegie Mellon)     | 연구 대부분이 제한에 걸려 그룹의 Claude 구독을 모두 해지함         |
| Nvidia                             | 연구를 제한하려는 시도가 혼란스럽다고 Twitter에 적음               |
| Martin Steinegger(서울대)          | 2025년부터 제한을 겪었고 2026년에 심해져 일상 연구에 쓰기 어려워짐 |
| Arul Scaria(인도 국립 로스쿨 대학) | 과학과 사회에 나쁜 조치이며 기존 지식을 널리 활용한 기업의 위선임  |
| Shilpi Bhattacharya(Jindal 로스쿨) | 경쟁법상 문제 가능성이 있으나 지배적 지위의 입증은 간단하지 않음   |

Steinegger의 연구실은 9월에 Life Sciences Verification Program에
지원했지만 아직 접근 권한을 받지 못했다.
그는 Anthropic이 외부 연구자의 계산생물학 사용은 좁히면서
같은 분야의 자체 연구는 빠르게 넓힌다며 이해 상충을 우려했다.
예로 든 것은 Claude Conjectures에서 발표된 FRIDGE 효소 계열이다.
Anthropic은 이 발견에 Steinegger 연구실의
공개 software인 Foldseek를 썼고 임시 특허도 출원했다고 한다.
기사는 Nature를 인용해 Claude Conjectures 270건 가운데 8건이
기존 특허 출원과 연결되어 있었다고도 전한다.

Steinegger의 연구실은 open-weight 모델을
자체 연산 환경에서 운영하는 쪽으로 옮기고 있다.
Steinegger는 대학과 공공 연구비 기관이 공유 연산 기반에 투자해야 한다고 말했다.

Bhattacharya는 인도 경쟁법 4조가 지배적 지위를 가진 기업의
차별적 조건과 기술 발전 제한을 금지한다고 설명했다.
경쟁 당국은 관련 시장을 정의하고, 안전상의 이유가 제한을 정당화하는지,
덜 제한적인 방법이 있었는지를 따져야 한다고 보았다.
2022년 인도 경쟁위원회가 Google의 Android 관련 행위에 과징금을 부과하며
보안 명분을 따져 물은 사건을 참고 사례로 들었다.

## 분석

### 안전 조치와 경쟁 제한의 겹침

Anthropic의 논리는 내부 연구는 감시하고 늦출 수 있지만
외부 연구는 그럴 수 없다는 것이다.[^safeguards]
이 논리는 위험 관리의 범위를 설명하지만, 같은 구분이
제품을 파는 회사만 연구 능력을 유지하는 결과도 만든다.
비판자들이 문제 삼는 것은 안전이라는 목적보다 그 결과의 비대칭이다.
기사에 나온 생물학 사례와 pretraining 사례는
분야가 달라도 같은 구조의 불만을 담고 있다.

### 가장 강한 반론의 근거

이해 상충 주장 가운데 확인 가능한 부분은 도구와 특허의 관계다.
외부 연구실이 만든 공개 도구로 회사가 발견을 하고 특허를 출원했는데,
그 연구실은 같은 종류의 작업에서 모델을 쓰기 어렵다면 상호성이 깨진다.
다만 이것만으로 제한이 경쟁을 막으려고 설계되었다는 결론까지 나오지는 않는다.
접근 심사의 처리 기간과 거절 사유, 회사 내부 연구에
적용하는 기준이 공개되어야 의도와 결과를 가를 수 있다.

## 비평

### 반발의 규모

기사 제목은 과학자들의 반발이라고 하지만,
구독 해지를 밝힌 사례로 이름이 나온 것은 Xiong의 연구 그룹이다.
해지 수, 차단된 요청의 비율, 영향을 받은 연구 분야의 분포는 제시되지 않았다.
de-Claude가 널리 퍼진 흐름인지 눈에 띈 몇 건의
선언인지는 이 기사만으로 판단할 수 없다.

### 서로 다른 제한의 혼합

생물학 안전장치, pretraining 차단, 연구비의 권리 포기 조건,
저작권 소송의 해적판 취득 문제가 한 기사에 이어진다.
각각은 근거와 적용 대상이 다르다.
특히 음악 출판사 소송의 내용은 연구 제한이 타당한지를 직접 말해 주지 않고,
회사의 태도에 대한 평가를 보탤 뿐이다.

### 회사 설명의 분량

Anthropic의 근거는 발표 내용을 정리한 형태로 실려 있고,
비판에 대한 회사의 답변은 없다.
Claude Conjectures의 소유권에 대해서는 참여 기관이
데이터와 발명의 권리를 가진다는 회사 설명이 있지만,
Steinegger가 말한 상황은 참여 기관이 아닌 도구 제작자의 경우다.

## 인사이트

### 연구 의존성의 관리

상용 모델은 공급자의 정책이 바뀌면 같은
날부터 연구 절차의 일부가 작동하지 않을 수 있다.
연구실은 어느 단계가 특정 모델에 의존하는지 적어 두고,
대체 모델로도 통과하는 평가를 만들어 두어야 한다.
Steinegger의 선택처럼 open-weight 모델을 자체 운영하면
접근 정책의 위험은 줄지만 연산 비용과 운영 부담이 생긴다.

### 판단을 바꿀 자료

접근 심사에서 승인된 외부 연구의 비율과 처리 기간이
공개되면 제한이 안전 목적에 맞게 운영되는지 가늠할 수 있다.
정상 연구의 차단률이 낮고 빠르게 해제된다면 비판은 약해진다.
반대로 외부의 신청은 지연되는데 회사의 같은 분야 성과가 계속 늘어난다면,
비대칭에 대한 우려가 더 강한 근거를 얻는다.

---

[^safeguards]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18
