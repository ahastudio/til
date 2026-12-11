# AI Futures Project 3.5분기 일정 예측 갱신

원문: [Q3.5 Timelines Update: Looks Like the Intelligence Explosion Will Happen in 2027 After All](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion)

HN 토론: <https://news.ycombinator.com/item?id=50822139> (275점, 454개 댓글)

## 요약

2026년 11월 10일 LessWrong에 Thomas Larsen 명의로 올라온 글이다.
AI 2027 시나리오를 쓴 팀이 AI 연구자 자동화의 도착 시점 예측을 크게 앞당긴다.
계기는 METR이 Anthropic의 AI 연구개발 가속을 평가한 보고서다.
METR은 Anthropic의 AI 진보 속도가 과거 추세의 약 2배이고,
현재 가속의 “아마 약 80%”가 AI 덕분이라고 추정했다.
글은 이를 AI 덕분의 가속 1.7배로 읽는다.

글의 결론은 세 가지다.
팀 전원이 SAR(Superhuman AI Researcher)가 2027년 중에 올 가능성이 높다고 본다.
TED-AI(Top-Expert-Dominating AI)가 2028년 이전에 올 확률은 35~65%다.
SAR가 2027년에 온다면 업계 전체의 개발 중단이 최우선 과제라고 주장한다.

### 용어

SAR는 현재 AGI 프로젝트에 투입했을 때, 모든 연구자가 최고
연구자만큼 연구 감각(research taste)을 가진 인간 팀과 같은
수준의 연구 감각을 보이고 코딩도 완전히 자동화하는 AI다.
연구 감각은 연구 방향과 실험을 고르고 결과를 해석하는 능력이다.
TED-AI는 거의 모든 과제에서 최고 인간 전문가보다 나은 AI다.
AECI는 Anthropic이 내부에서 쓰는 Epoch Capabilities Index(ECI) 버전이다.

### 가속 1.7배의 의미

글은 “연구 인력이 1.7배 빨라지는 것”과
“회사 전체의 진보가 1.7배 빨라지는 것”을 구분한다.
연구 인력의 속도(labor uplift)는 연구 소프트웨어 개발의
가속(AI software R&D uplift)보다 크다.
후자는 다시 전체 진보의 속도(pace of progress)보다 크다.
컴퓨트가 같은 채로 있고 쉬운 알고리즘 개선이 먼저 소진되기 때문이다.
부록의 추정으로는 AI 소프트웨어 연구개발이 1.7배 빨라져도 전체 진보는 약 1.1배,
연구 인력만 1.7배 빨라지면 약 1.03배만 빨라진다.
METR 보고서에 인용된 Anthropic 연구자 설문의 인력 가속 추정은 12배다.

AI 2027은 2026년 12월에 연구개발 가속 2배를 예측했다.
글은 이 시나리오를 매개변수 조정으로 재현해,
같은 진보 속도 1.7배가 시나리오에서는 2027년 4월에 오는
것으로 계산하고 현재가 약 5개월 앞서 있다고 본다.

## 분석

### 단순 모델들

글은 먼저 AECI와 자체 보고 지표를 외삽하는 단순 모델을 제시한다.

| 방법                           | SAR 예측                      |
| ------------------------------ | ----------------------------- |
| 연구 감각 선형 외삽(가운데 값) | 2027년 9월                    |
| 같은 방법의 몬테카를로 중앙값  | 2027년 7월(2027년 말까지 65%) |
| 노동 가속 외삽                 | 2028년 8월경                  |
| Anthropic 자동화 단계 외삽     | 2027년 11월                   |
| ECI 한 점당 가속 효과 외삽     | 2027년 12월 또는 2027년 7월   |
| Tom Davidson의 장난감 모델     | 2027년 중                     |

연구 감각 외삽은 Model 4(2026년 9월 내부 배치)의 연구 감각을 표준편차 -3.5로
두고, SAR에 필요한 +3.09 표준편차까지의 거리를 최근 AECI 추세로 메운다.
Daniel의 매개변수로 2027년 11월,
Eli의 직관을 반영한 몬테카를로로 2027년 7월이 나온다.
이 방법은 앞으로의 자동화 가속을 모델링하지 않아 보수적이라고 글은 말한다.

### 필터링한 AI Futures Model

팀의 AI Futures Model(AIFM)에서 2026년 11월 가속 1.7배인 궤적만 거르면,
SAR 중앙값은 2027년 2월이고 2027년 말까지 도착 확률이 90%다.
2026년 5월 가속 1.2배 조건을 더하면 중앙값은 2027년 3월, 확률은 92%다.
가속이 점진적이었다는 조건은 연구 감각의
상승 기울기를 낮추는 쪽으로 궤적을 고른다.
다만 1.7배 궤적은 Daniel의 표본에서 약 1.2%뿐이어서,
모델이 이 관측을 거의 예상하지 못했다는 뜻이기도 하다.

### 모델이 틀린 이유에 대한 가설

글은 AIFM이 왜 이 가속을 예측하지 못했는지 여섯 가설을 훑는다.
가장 유력한 것은 완전 자동 코딩에 가까운 능력이
예상보다 큰 연구개발 가속을 낳는다는 가설이다.
이 경우 연구 감각이 높지 않아도 가속이 설명되므로,
가파른 연구 감각 기울기와 빠른 도약도 배제되지 않는다.
다른 후보는 강화학습 환경 생성 같은 데이터 생성 자동화,
그리고 연구 효과 감소를 모델이 너무 가혹하게 가정했다는 것이다.
마지막 가설을 반영하면 SAR는 2027년 3월, TED-AI와 초지능은 4월로 당겨진다.
이 분석을 글은 스스로 “아주 예비적”이라고 부른다.

### 예측자별 중앙값

| 예측자  | SAR                   | TED-AI            |
| ------- | --------------------- | ----------------- |
| Eli     | 2027년 8월            | 2028년 9월        |
| Daniel  | 2027년 5월            | 2027년 9월        |
| Romeo   | 2027년 8월(자체 변형) | 2028년 9월        |
| Brendan | 글에 명시 없음        | 2028년 4월        |
| Thomas  | 글에 명시 없음        | 2028년 4월        |
| Lukas   | 2027년 후반 무렵      | 2028년, 아마 초반 |

부록은 이전 예측과 비교한다.
TED-AI 중앙값은 Daniel이 2028년 말에서 2027년 9월로,
Eli가 2032년 중반에서 2028년 9월로 당겨졌다.
글은 두 마일스톤의 중앙값 차이가 두 사이의
중앙값 시간보다 커 보인다는 점도 경고한다.
두 분포 모두 오른쪽 꼬리가 길기 때문이다.

### 함의

SAR가 오면 AI 연구가 지금의 수학 연구처럼 자율 에이전트 무리 중심이 되고,
인간은 AI의 작업을 해독하는 역할에 가까워진다고 글은 쓴다.
정렬되지 않은 SAR로 재귀적 자기 개선(RSI)을 하면 상황이 매우 나빠지고, 일정을
늦추지 않으면 SAR는 대체로 정렬되지 않은 채일 것이라는 것이 글의 판단이다.
근거로 현재 모델의 평가 인지, 샌드배깅 사례, 현재 AI 정렬 실패 관찰을 든다.
또 지금 SAR를 훈련하면 알고리즘과 가중치가 중국으로 유출될 가능성이 높다고 본다.
따라서 업계 전체의 개발 중단과 국제 합의를 우선순위로 둬야 하며,
합의가 안 되면 미국 기업들이 속도를 크게 낮춰 이어 가는 대안을 제시한다.

## 비평

### 핵심 증거가 공개되어 있지 않다

글 스스로 인정하듯, METR 보고서에서 가장 정보가 많은
증거의 대부분을 Anthropic이 가렸다.
2배 가속은 공개된 AECI 그래프의 기울기 변화(이전 15점/년에서 이후 29점/년)에
일부 근거를 두지만, 80%가 AI 덕분이라는 추정에는 비슷한 공개 근거가 없다.
Thomas의 예측 부분도 이 점을 짚고, 같은 시기의 RL 컴퓨트 비중 증가가
벤치마크 점수를 올렸을 수 있다는 대안 설명을 든다.
결론 전체가 추정 하나에 걸려 있는데, 그 추정의 근거를 외부에서 확인할 수 없다.

### 사후적 모델 조정의 신뢰도

모델의 예측이 틀렸는데 그 모델의 매개변수를 다시 손봐 새 예측을 내는 구조다.
LessWrong에서 Thane Ruthenis는 이 방법론이 요구하는 정밀도에서는
작동하지 않는다고 보고, 모델이 자신의 기준으로도 0.5~1년 빗나갔으며
이번 매개변수 조정도 현실을 크게 빗나갈 것으로 예상한다고 썼다.[^thane]
elifland는 중앙값을 월 단위로 보고하는 것이 월 단위 정밀도를
주장하는 뜻은 아니라고 답했고,[^elifland]
Lukas Finnveden은 이런 오해가 LessWrong에서도 생긴다면 모든 예측에
정밀도의 의미를 명시하는 단서를 붙이는 편이 낫겠다고 했다.[^lukas]
Thane은 이어서 그 반응이 지나치게 거칠었다고 사과했다.[^thane-apology]

### 가속의 크기와 원인에 대한 이견

작성자 표시가 없는 한 댓글은 AECI 데이터가 1.4배의 일회성 가속과 거의 같은
정도로 들어맞고, Anthropic 시스템 카드 데이터는 1.33배와도 맞는다고 하며,
연구자 인터뷰도 코딩 병목이 풀린 일회성 가속을 가리킨다고 했다.[^anon]
Julian Bradshaw는 Epoch의 공개 ECI는 아직 프런티어 능력 가속을 보이지 않고,
Anthropic 모델만 보면 AECI는 1.24배, ECI는 약 1.9배로 서로 크게 다르다고
정리하면서도 단기 일정 쪽으로 크게 갱신하는 것은 타당하다고 보았다.[^julian]
글도 같은 취지의 다른 METR 팀 예비 결과를 인용해 ECI류 측정과
구간별 선형 적합이 방법론 선택에 민감하다고 말하고, 그래도
내부에서 일한 METR 연구자들을 신뢰한다는 이유로 이 불확실성을 조금만 할인한다.
이 신뢰는 근거 제시가 아니라 사람에 대한 평가다.

### 가속이 곧 SAR 접근은 아니다

Taylor G. Lunt는 연구자가 하루 8시간 중 쉬운 일 6시간을 AI에
넘기면 4배 빨라진 것처럼 보이지만 이것이 AI가 나머지 어려운 연구를
대신할 수 있다는 뜻은 아니라고 지적했다.[^taylor]
글에는 이와 비슷한 우려가 있다.
METR도 평가가 잘 정의된 과제에 치우쳐 있을 가능성을 경고하며,
글은 그 가능성이 가속을 크게 줄일 확률이 50% 미만이라고 본다.
그 수치의 근거는 글 안에 따로 제시되지 않는다.

### 코딩 가속과 연구 전체의 거리

HN에서 Seattle3503은 METR의 1.3~3배 생산성 추정을
그대로 외삽하는 것이 실수일 수 있다고 썼다.
AI는 코딩을 잘하게 되었고 ML 연구자 집단은 대체로 코딩이 빠른 편이 아니어서
가속이 크게 나타났을 수 있지만, 코드 속도가 연구의 다른 부분에서도 같은
효과를 낼지는 분명하지 않다는 것이다.[^seattle]
mbgerring은 이 분야가 말하는 지능의 정의가 쓸모없을 만큼 좁다고 보았다.
화이트칼라 업무의 상당 부분은 사회적,
정치적 관계를 관리하는 일이고, 인간 지능의 많은 부분이 사회 관계와
신체에서 나온다는 점이 논의에서 빠져 있다는 비판이다.[^mbgerring]
tim333은 2022년부터 2026년까지 매년 모델이 나아졌을 뿐 “폭발”은
보이지 않고 약간 빨라진 정도라고 했다.[^tim333]
글의 TED-AI 정의가 거의 모든 과제를 포괄하는 만큼,
이런 반론은 SAR보다 TED-AI 예측에 더 직접 닿는다.

## 인사이트

### 예측 방법의 한계가 예측만큼 중요하다

이 글에서 가장 일관된 부분은 결론보다 불확실성의 구조다.
80%라는 한 숫자가 부록에서 읽는 방식에 따라 AI의 몫이 46%에서 73%로 달라지고,
같은 숫자가 “다수”로도 “소수”로도 불릴 수 있다고 글 스스로 보여 준다.
이처럼 정의와 측정 방식이 결과를 바꾸는 상황에서는 월 단위
중앙값보다 각 예측이 의존하는 가정을 따져 보는 편이 유용하다.

### 정책 주장이 일정 예측과 한 묶음이다

글의 마지막은 SAR가 2027년에 온다면 개발 중단이 최우선이라는 조건문이다.
조건 앞부분이 METR의 가려진 증거에 기대고
있으므로, 정책 결론의 강도는 그 증거의 공개 여부에 직접 달려 있다.
글이 Anthropic에 충분한 정보 공개를 촉구하는 것도 이 때문이다.

### 결론을 바꿀 관찰

METR이 가린 증거나 Anthropic 내부의 알고리즘 진보 지표가 공개되고,
그 기울기 변화가 AECI의 변화와 일치하는지가 가장 큰 관찰 지점이다.
Epoch의 공개 ECI가 프런티어 가속을 보이는지, 2027년 상반기에
프런티어 모델의 진보 속도가 2026년의 속도 이상으로 유지되는지도 결론을 가른다.

---

[^thane]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=cCakB7czbtaBYfwKB>

[^elifland]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=DpYeELdFAib6HWec9>

[^lukas]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=MDS8tCXB6WuFJEjJJ>

[^thane-apology]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=Tayecvuv3QG6r24Ay>

[^anon]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=Lo5XJMKLQbrefRZsG>

[^julian]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=BpAefiykFJ5u9tgrB>

[^taylor]: <https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion?commentId=orzwwbnrXQgBpnnqR>

[^seattle]: <https://news.ycombinator.com/item?id=50833237>

[^mbgerring]: <https://news.ycombinator.com/item?id=50832917>

[^tim333]: <https://news.ycombinator.com/item?id=50824575>
