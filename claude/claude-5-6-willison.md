# Claude 5.6 Sonnet과 Opus 사용기

원문: [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/)

HN 토론: <https://news.ycombinator.com/item?id=50999634> (721점, 121개 댓글)

GN 토론: <https://news.hada.io/topic?id=39486>

## 요약

Simon Willison이 2026년 12월 21일에 쓴 글이다.
Claude Sonnet 5.6과 Opus 5.6은 이전 모델과 가격이 같고
능력이 크게 나아진 것으로 보인다고 적는다.
구독자에게는 연휴 기간의 2배 사용 한도와 한 번의 초기화가 함께 주어졌다.

발표는 Anthropic의 연구 사용 제한에 가려졌다.
공동 창업자 Sam McCandlish는 다음 Opus부터 LLM 사전 학습 연구를 막겠다고 밝혔다.
필자는 안전 문제로 내세우지만 바깥 연구자가
따라오지 못하게 사다리를 치우는 것으로 보지 않기 어렵다고 말한다.

| 실험                   | 결과                                               |
| ---------------------- | -------------------------------------------------- |
| SFO 공항 거대 로봇     | Opus 5.6 중간 단계, 무게중심 표시 모드까지 추가    |
| AI 슬롭 영상           | 최대 단계에서 50분 동안 작업, 자산을 코드로만 생성 |
| 자전거 타는 펠리컨 SVG | 두 모델을 다섯 노력 단계 모두에서 시험             |

Sonnet 5.6은 무료 요금제에 제공되어,
무료로 쓸 수 있는 모델의 최전선이 되었다고 필자는 본다.

## 분석

이 글은 벤치마크 대신 직접 만든 결과물로 모델을 가늠한다.
영상 실험에서 Claude는 이미지 생성 모델과
오디오 입력이 없어 GPT-6.3 Astra보다 불리했다.
그런데도 소리를 이미지로 그려 시각 입력으로 음량을 확인했다는 관찰은,
없는 감각을 다른 수단으로 메우는 행동을 보여 준다.

HN의 tristanj는 3차원 모델링에서는 Opus 5.6이
Astra 6.3보다 세부와 물리 표현이 낫다고 말한다.[^tristanj]

## 비평

실험은 눈에 띄는 창작 과제에 몰려 있어
코딩이나 긴 작업의 성능은 판단하기 어렵다.
필자도 Sonnet 5.6을 오래 써 보지 않았다고 밝힌다.

결과물의 질에는 이견이 있다.
anonymous908213은 보행자만 보아도 살아 있는 것을
모델링하지 못하는 것이 드러난다고 말한다.[^anonymous908213]
jostmey는 흥미로운 지적 작업이 거의 다 막혀 성능을 누리기 어렵다고
불평하고, alphabettsy는 실제로 무엇이 막혔는지 되묻는다.[^jostmey]

## 인사이트

모델 발표의 평가에는 능력과 사용 조건이 함께 들어간다.
무엇을 잘하는지 만큼 어떤 작업을 맡길 수 있는지가 도구 선택을 가른다.

연구용으로 쓰는 팀이라면 새 모델로 옮기기 전에 자기 작업이
제한에 걸리는지부터 확인하는 편이 낫다.

---

[^tristanj]: <https://news.ycombinator.com/item?id=51000477>

[^anonymous908213]: <https://news.ycombinator.com/item?id=51000686>

[^jostmey]: <https://news.ycombinator.com/item?id=51000566>
