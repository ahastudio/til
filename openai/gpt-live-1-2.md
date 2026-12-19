# GPT-Live-1.2 출시

원문: [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/)

HN 토론: <https://news.ycombinator.com/item?id=50953208> (424점, 194개 댓글)

GN 토론: <https://news.hada.io/topic?id=39253>

## 요약

OpenAI가 2026년 12월 18일에 낸 음성 모델 GPT-Live-1.2의 발표문이다.
앞 버전 [GPT-Live-1](gpt-live.md)이 도입한 full-duplex 오디오 구조를
라이브 영상으로 넓혀, 모델이 듣고, 말하고, 보는 일을 동시에 한다고 소개한다.

### 무엇이 달라졌나

음성 대화 중에 모델이 카메라나 공유한 휴대폰 화면의 프레임을 계속 처리한다.
동시에 직접 말할 때와 더 복잡한 추론을
OpenAI의 frontier 모델에 넘길 때를 판단한다.
카메라는 사용자가 라이브 영상을 켰을 때만 켜지고,
사용자는 ChatGPT가 보는 것을 언제나 통제한다고 한다.
추론과 지시 따르기가 좋아졌고(응답의 자세한 정도, 끼어드는 때와 방식 포함),
억양이 더 일관되며, 시끄러운 곳에서도 화자를 구분하고
누가 무슨 말을 했는지 추적하며 자신이 불리고 있는지 알아챈다고 한다.

OpenAI는 평가 결과를 두 표로 보인다.
영상 벤치마크 5개 중 4개에서 비교 모델보다 높거나 같고,
음성 벤치마크 5개 중 4개에서는 모든 모델보다 높다는 설명이다.
평가 주석에 따르면 영상에서는 Gemini Live Duplex 1을
Gemini Live API의 기본 시스템 지침과 medium thinking 수준으로 평가했다.
Gemini 4 Live는 ProactiveVideoQA의 WEB+EGO 부분집합 결과만 공개해서,
같은 부분집합에서 GPT-Live-1.2는 50.6%라고 적었다.

### 사용 사례

발표문이 드는 사례는 다음과 같다.
식물이나 주차 표지판 같은 주변 사물에 대한 질문,
식기세척기 고장과 타이어 교체 같은 문제를 단계별로 안내받기,
요가 중 자세가 흔들리는 순간에 먼저 말을 거는 학습,
식당 메뉴와 거리 표지판 번역, 낯선 앱과 휴대폰 설정을 화면 공유로 안내받기다.
화면 공유는 음성 대화 중 + 메뉴의 “Share screen”으로 시작한다.

### 제공 범위

GPT-Live-1.2는 ChatGPT, Codex, Dots의 Plus, Pro,
Business, Enterprise 사용자의 기본 음성 모델이다.
Free와 Go 사용자의 기본 모델은 GPT-Live-1.2 Quip으로,
GPT-Live-1.1보다 지능과 오디오 인식, 지시 따르기가 낫다고 한다.
라이브 영상과 화면 공유는 iOS와 Android의 유료 사용자에게 제공되고,
이달 초 종료한 Advanced Voice는 더 이상 이 기능을 구동하지 않는다.
ChatGPT에 새 음성 15개를 더해 11개 언어 41개가 되었다.

API에서도 영상을 포함해 쓸 수 있고, 새 음성 10개를 더해 API 음성은 40개다.
개발자는 `speech_eagerness` 매개변수로 응답 속도를 조절한다.
높이면 오가는 대화가 빨라지고, 낮추면 사용자가 멈추고 생각할 시간이 늘어난다.

### 고객 후기와 접근성

Fin은 음성 생성의 환각이 10배 줄고
답변 신뢰도가 GPT-Live-1.1보다 약 20% 올랐다고 한다.
HubSpot은 음성 요청 80건 중 79건을 CRM 작업으로 위임하는 데 성공했고,
Sable은 라이브 통화 중 브라우저 동작의 타이밍을 94% 맞췄다고 한다.
noon은 인터럽트와 정정 처리, 방언별 아랍어 숫자 인식이 나아졌다고 말한다.
Be My Eyes는 시각장애인과 저시력자가 주변을 안내받는 데 시험 중이고,
한 사용자는 라이브 영상의 안내로 처음 눈 화장을 했다고 전한다.

### 안전과 한계

영상 입력을 위한 안전 훈련을 추가하고,
녹화 영상과 합성 영상으로 새 평가를 만들었다.
오디오 안전 평가 대부분에서 GPT-Live-1.1보다,
영상 안전 평가에서는 Advanced Voice보다 낫다고 한다.
OpenAI는 라이브 영상에서 빠른 움직임을 놓치고, 작은 글씨를 잘못 읽고,
사용자가 건너뛴 단계를 했다고 말할 수 있다고 한계로 밝힌다.

## 분석

### “full-duplex video”라는 말의 범위

HN에서 가장 먼저 갈린 것은 이 표현의 뜻이었다.
lookeey는 아바타 같은 영상을 모델이 내보낼 줄 알았다고 했고,[^lookeey]
1dom은 full duplex라면 영상을 동시에 보내고 받아야 하는데
발표문에는 모델이 영상을 보낸다는 말이 없다고 지적했다.[^1dom]
tantalor는 “듣고 말하고 보는 일을 동시에” 한다는 뜻의 full duplex 채팅에
영상을 입력으로 얹은 것이며 양방향 영상은 아니라고 풀었다.[^tantalor]
발표문 자체의 정의는 모델이 듣고,
말하고, 보는 세 가지가 한꺼번에 이루어진다는 것이다.

### 위임 구조

음성 모델이 직접 말할 때와 frontier 모델에 넘길 때를
정하는 구조는 앞 버전에서 이어진다.
Lucasoato는 최신 OpenAI 모델에서 음성 모드의 성능이 떨어진 것 같다고
했는데, pama는 앱에서 이 모델이 뒤에서 상위 모델과 상호작용하므로 올바르게
구현되었다면 단순한 시험에서 실수가 안 보여야 한다고 답했다.[^lucasoato][^pama]
HubSpot의 사례(79/80 위임 성공)는 이 위임을 정량화한 드문 수치이지만
고객사가 자체 시험에서 얻은 것이다.

## 비평

### 마케팅 데모와 실제 사용의 거리

tgtweak은 발표 영상의 사용 예가 이 기능을
보이기에 가장 어리석은 예라고 평했다.[^tgtweak]
james_marks는 영상 0:37에 나오는 밸브가 주 수도 차단 밸브가 아니라고 지적하며,
자신 있게 틀리는 AI의 안내를 따르면 큰일이 날 수 있다고 했다.[^james_marks]
OpenAI도 단계를 하지 않았는데 했다고 말할 수 있다는 한계를 적었으므로,
가정 안의 설비처럼 잘못 따랐을 때 피해가 큰 일에서는 이 한계가 곧 위험이다.

### 비교 평가의 조건

verst는 Gemini Live를 medium thinking으로 비교한 점이 이상하다고 했다.[^verst]
평가 주석은 이 설정을 적었고, 그 결과가 설정 선택의
영향을 얼마나 받는지는 발표문에서 알 수 없다.
Gemini 4 Live는 일부만 공개한 부분집합 결과만 있어 같은
조건으로 비교하지 못했다는 점도 한계다.
또 d1algo12는 Gemini Live가 이미 1년 넘게 음성과 영상을 지원했다고
했고,[^d1algo12] low_tech_punk는 Gemini Live가 영상을 초당 1프레임으로
샘플링해 성능이 나쁜데 OpenAI는 다른지 궁금하다고 했다.[^low_tech_punk]
발표문은 프레임 처리 방식을 설명하지 않는다.

### 개인정보와 제어

soundworlds는 로컬이나 오프라인 모델이 되기 전에는 자신의
경험을 OpenAI로 계속 스트리밍하지 않겠다고 했다.[^soundworlds]
발표문은 카메라가 사용자가 켰을 때만 활성화된다고 하지만
영상이 어디에 저장되고 어떻게 쓰이는지는 다루지 않는다.

### 모델이 소리를 얼마나 듣는가

nater5000은 음성 모드가 효과음을 듣고 설명하지 못했다고
했고,[^nater5000] sp1nningaway는 기타를 쳐 보았지만
모델이 소리를 듣지 못했다고 했다.[^sp1nningaway]
발표문이 말하는 향상은 화자 구분과 억양 같은 음성 쪽이며,
음악이나 효과음의 이해는 주장하지 않는다.

## 인사이트

### 데모가 아니라 실패했을 때의 비용으로 용도를 고른다

운전 중이나 요리 중처럼 손이 묶인 상황에서 안내가 필요할 때는 효용이 크다.
simonw는 새 3D 프린터의 터치스크린이 중국어로 설정되어 있을 때 영어로
바꾸는 화면 이동을 안내받았다고 했다.[^simonw]
반면 수도나 전기처럼 틀린 안내의 비용이 큰 일에는
안내를 따르기 전에 확인할 방법을 따로 둔다.

### 에이전트가 화면을 보는 인터페이스의 확장

mpeg는 PS5용으로 직접 만든 MCP에 GPT-Live-1.2를
연결하자 게임 동료가 생겼다고 적었다.[^mpeg]
이전에는 화면 녹화에서 프레임을 뽑아 의사결정 모델로 거칠게 판단한 뒤
필요할 때만 LLM을 불렀지만, 이제는 H.264 영상 스트림 전체를 모델에 준다.
Isaackoz는 그러면 게임의 의미가 사라지지 않느냐고 물었다.[^isaackoz]
화면을 보는 에이전트가 앱 안내를 넘어 앱을 직접 조작하는
쪽으로 가고, 그 쓰임의 가치 판단은 사용자가 정한다.

### 속도 조절 매개변수가 제품 경험을 가른다

`speech_eagerness`는 모델이 말을 끊는 정도를 개발자가 정하게 한다.
콜센터 같은 빠른 응대와 생각할 시간이 필요한 학습은 같은
모델에서도 이 값을 다르게 두는 편이 맞다.

---

[^lookeey]: <https://news.ycombinator.com/item?id=50953885>

[^1dom]: <https://news.ycombinator.com/item?id=50954000>

[^tantalor]: <https://news.ycombinator.com/item?id=50954325>

[^lucasoato]: <https://news.ycombinator.com/item?id=50953623>

[^pama]: <https://news.ycombinator.com/item?id=50953684>

[^tgtweak]: <https://news.ycombinator.com/item?id=50956512>

[^james_marks]: <https://news.ycombinator.com/item?id=50957214>

[^verst]: <https://news.ycombinator.com/item?id=50955750>

[^d1algo12]: <https://news.ycombinator.com/item?id=50956465>

[^low_tech_punk]: <https://news.ycombinator.com/item?id=50955611>

[^soundworlds]: <https://news.ycombinator.com/item?id=50960889>

[^nater5000]: <https://news.ycombinator.com/item?id=50953386>

[^sp1nningaway]: <https://news.ycombinator.com/item?id=50954204>

[^simonw]: <https://news.ycombinator.com/item?id=50962032>

[^mpeg]: <https://news.ycombinator.com/item?id=50955382>

[^isaackoz]: <https://news.ycombinator.com/item?id=50955543>
