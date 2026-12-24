# OpenAI Skydive

원문: [Meet Skydive | OpenAI](https://openai.com/index/meet-skydive/)

HN 토론: <https://news.ycombinator.com/item?id=50895017> (1231점, 1082개 댓글)

GN 토론: <https://news.hada.io/topic?id=39001>

## 요약

OpenAI는 2026년 12월 14일 Skydive를 소개했다.
말하거나 입력한 요청을 컴퓨터 조작으로 바꿔 주는 새 인터페이스이며,
OpenAI는 ChatGPT의 기존 computer use보다 10배 넘게 빠르다고 설명한다.
macOS용 ChatGPT 데스크톱 앱에서 쓰고,
화면을 보면서 앱 안에서 클릭, 입력, 이동을 한다.
사용자는 작업이 진행되는 것을 지켜보다가 피드백을
주거나 방향을 바꿀 수 있고, 음성만으로도 작업을 할 수 있다.

### 사용 방식

처음에는 ChatGPT 데스크톱 앱 왼쪽 아래의 새 아이콘을 누른다.
그 뒤에는 앱의 아이콘, 독의 같은 아이콘, 단축키 중 하나로 세션을 시작한다.
요청은 글이나 음성으로 하며, 한 세션에서 둘을 오갈 수 있다.
OpenAI는 Skydive가 요청을 다 듣기 전에
첫 단계부터 일을 시작하는 경우가 많다고 쓴다.

Skydive는 화면 위에 오버레이로 글, 그림, 주석을 띄워 소통한다.
예를 들어 사진 편집 도구의 레이어 마스크 사용법을 물으면
클릭할 위치에 동그라미를 그려 준다.
화면의 정지 버튼, Esc 두 번, 시작 때와 같은
단축키 중 어느 것으로든 즉시 멈출 수 있다.
마우스 속도도 조절할 수 있다.

### 속도와 측정 결과

OpenAI는 같은 모델(GPT-6.1 Terra, Fast 단계)을 기존 ChatGPT computer use로
쓸 때와 견주어, 새 정보를 보고 클릭하기까지의 응답 시간이
Default 단계에서 17배, Fastest 단계에서 26배 빠르다고 밝힌다.
OSWorld 2.1에서는 정확도가 비슷하고, 한 과제에 걸리는
시간이 11분에서 약 2분으로 줄어 5배 넘게 빨라졌다.
OSWorld 2.1의 인간 중앙값은 과제당 1.6시간으로 보고되어 있다고 덧붙인다.

속도를 위해 computer use 구현을 처음부터 다시 만들었다고 한다.
이전에는 스크린샷을 요청하고 모델에 보낸 뒤 다시 스크린샷을 찍는 순환이었는데,
Skydive는 데스크톱 전체의 실시간 영상을 보낸다.
음성은 오디오 토큰의 스트림으로 모델에 직접 들어간다.
이 변화로 모델이 시간의 흐름을 이해하게 되었다고 한다.

### 안전과 개인정보

안전장치는 Skydive가 말하거나 실행하려는 것을 실시간으로 검사하고,
안전하지 않다고 판단하면 응답을 막거나 행동을 멈춘다.
OpenAI는 Skydive 앱을 쓰는 동안의 화면 이미지와 영상,
마이크 음성을 어떤 이유로도 저장하지 않는다고 쓴다.
안전 검사가 우려를 표시한 경우에는 요청과 발화의 전사본,
화면에 있던 내용의 텍스트 요약, Skydive의 행동 기록을 보관할 수 있다.
사용자 입력은 항상 에이전트 입력보다 우선하며,
메시지 전송이나 파일 영구 삭제 같은 일부 행동은 검토를 요청하고 몇 초 멈춘다.

### 제공 범위와 사용 한도

Skydive는 유럽경제지역, 영국, 스위스를 제외한 모든 Pro 사용자와 전 세계의
Business Premium 사용자에게 macOS에서 먼저 제공된다.
Windows와 해당 지역의 Pro 사용자는 곧 제공하려고 준비 중이라고 한다.
Skydive는 기존 ChatGPT와 Codex 사용 한도에서 차감되며,
한도를 전부 Skydive에 쓸 경우의 사용 시간은 다음과 같다.

| 요금제           | 주당 사용 시간 |
| ---------------- | -------------- |
| Pro 100          | 5시간          |
| Pro 200          | 10시간         |
| Pro 500(Default) | 25시간         |
| Pro 500(Fastest) | 2.7시간        |
| Business Premium | 5시간          |

한계로는 앱이나 웹사이트의 응답을 사람과 똑같이 기다려야 한다는 점,
일부 앱은 조작 속도를 제한할 수 있다는 점을 든다.

## 분석

### 같은 모델의 이전 방식과 비교한 속도

OpenAI가 내세운 17배와 5배는 모두 같은
모델을 기존 computer use와 Skydive 방식으로 돌렸을 때의 비교다.
따라서 이 수치가 말하는 것은 모델의 우위가 아니라 연결 방식의 차이다.
스크린샷을 주고받는 순환에서 연속 영상과 음성 스트림으로
바뀌면서 대기 시간이 줄었다는 것이 핵심이다.
HN의 nilsherzig도 생방송에서 입력을 모델의
CoT 중간에 끼워 넣어 턴 단위 상호작용을 없앴고,
오디오와 영상을 모델이 직접 처리한다고 설명했다고 전했다.[^nilsherzig]

armcat는 속도가 너무 빨라서 내부에 의사결정 모델(decision model)이
쓰였는지 궁금해했고,[^armcat] spongebobstoes는 글에 GPT-6 계열을 쓴다고
되어 있으니 아주 빠른 추론이라고 보는 편이 맞다고 답했다.[^spongebob]

### 사용 한도로 읽는 가격

Skydive는 별도 요금 없이 기존 한도에서 빠진다.
causal은 표의 시간을 보고 비싸다고 했고,[^causal] enether는 월 500달러 요금제로
주당 25시간을 쓰는 것이라면 1000달러에는 전일 근무자 한 명 분이 되고,
조금 더 똑똑한 모델이 나오면 많은 직원에게 위협이 된다고 계산했다.[^enether]
ygouzerh는 경쟁사가 따라올 때까지 가격을
높게 고정하려는 것으로 보았다.[^ygouzerh]
GN의 hhkkkk는 Pro 200에서 이 방식만으로
주당 최대 10시간이면 쓰기 애매하다고 했다.[^hhkkkk]
Fastest 단계가 Default의 10분의 1에 가까운 시간(2.7시간 대
25시간)만 제공되는 점은 속도가 비용으로 거래된다는 뜻이다.

## 비평

### 시연과 실제 작업의 거리

mrluckysmith는 시연에서 주인공이 무엇을 할지 확신하고
있지만 실제 창작에는 망설임과 탐색이 따른다고 지적했다.[^mrluckysmith]
키보드와 마우스는 몸의 연장처럼 흐름에 들어가게 해 준다는 것이다.
as-22는 컴퓨터 앞에서 보내는 시간 대부분은 읽기와 조사이고,
계속 명령을 내리는 방식이 표준이 되기는 어렵다고 보았다.[^as-22]
mathisfun123은 소프트웨어 개발자의 관점이며
Photoshop이나 Figma 사용자를 관찰해 보라고 했다.[^mathisfun123]

음성 입력의 불편도 여러 갈래로 나왔다.
pkulak은 마이크, 핫키, 그래픽 카드에 올려둔 음성 인식 모델을
갖추고도 쓰지 않으며, 입력하는 편이 생각을 정리하기 쉽다고 했다.[^pkulak]
delillos는 AI에게 말할 때 수행 불안을 느끼고
생각이 전부 말로 바뀌는 점이 불안하다고 했다.[^delillos]
brap은 AI가 잠깐의 침묵을 발화의 끝으로 받아들여 바로
답하는 점이 부자연스럽게 만든다고 보았다.[^brap]
neutralino1은 사무실에서 주위 사람들이 내가 컴퓨터에
시키는 일을 듣는 문제를 들었다.[^neutralino1]
jesse_dot_id는 시연의 작업은 같은 속도로 직접 할 수 있고, 복잡한 작업일수록 AI가
요청을 오해할 가능성이 커서 오류율이 높을 것이라 했다.[^jesse]
다만 장애가 있는 사람에게는 좋겠다고 덧붙였다.
emadabdulrahim은 예전에 명령행 대신 GUI를 쓸 이유를 묻던 것과 같다며,
극히 낮은 지연 시간에서 새 상호작용이 나온다고 반박했다.[^emadabdulrahim]

### 화면 접근 범위에 대한 우려

metabagel은 개인 이메일과 채팅을 클라우드 모델이 읽는 것이
불편해 늦게 쓰겠다고 했다.[^metabagel]
slg는 AI가 다른 어떤 기술보다 사람들이
사생활을 쉽게 포기하게 만드는 점이 의아하다고 했다.[^slg]
6thbit은 좁은 범위로 이 도구를 몰 수 있게 하고 공유하지 않을 것을 막는
운영체제 수준의 권한과 시각 접근 메커니즘이 필요하다고 보았다.[^6thbit]
bearinmind는 가격이 0이어도 프라이버시와 보안이 한계이고
완전한 오프라인 해법으로 어느 정도 풀 수 있다고 했다.[^bearinmind]
이에 tokioyoyo와 e63f67dd-065b는 사람들이 이미 Gmail 등을 봇에 연결하고 있고
편의가 프라이버시를 앞선 사례가 많다고 반박했다.[^tokioyoyo][^e63f]

leventhorizon은 AI에 말할 때는 사람이 듣고
있을 수도 있다고 경고했다.[^leventhorizon]
'zero retention'이라고 부르는 API도
신고된 내용은 사람 검토자에게 보낸다는 주장이다.
OpenAI의 글은 이 점을 직접 다루고 있다.
안전 검사가 우려를 표시하면
전사본, 화면 요약, 행동 기록을 보관할 수 있다고 쓴다.

### 홍보 글 성격과 직원 댓글

anx21은 이 제품이 처음으로 널리 쓸 수 있는 Jarvis 같은 도구이며,
자신이 OpenAI에서 일한다고 밝혔다.[^anx21]
alexgoodhart는 광고 게시물의 첫 댓글에 광고가
필요하지 않다고 비판했다.[^alexgoodhart]
이해 관계를 밝힌 점은 평가할 만하지만,
이 댓글은 사용 후기로 읽을 때 그 한계를 고려해야 한다.

## 인사이트

### 기다리지 않게 된 뒤의 사용법

느린 에이전트에게는 한 번에 많은 것을 정확히 말해야 했다.
틀리면 몇 분을 버리기 때문이다.
2분이 아니라 몇 초 만에 첫 동작이 보이면 대충 말하고 고쳐 주는 편이 낫다.
emadabdulrahim이 낮은 지연 시간에서 새 상호작용이 나온다고
한 것이 이런 변화다.[^emadabdulrahim]

이 변화는 지시문을 잘 쓰는 능력의 값을 낮추고,
틀린 방향을 빨리 알아채는 능력의 값을 높인다.
화면을 보다가 멈추는 사람이 긴 설명을 쓰는 사람보다 유리해진다.
같은 도구를 익힐 때도 첫 지시를 다듬는 대신,
중간에 한마디로 방향을 바꾸는 연습이 더 쓸모 있을 것이다.

### 사람이 느려지는 자리

실행이 열 배 빨라지면 남는 시간은 대부분 사람이 정하는 시간이다.
mrluckysmith가 지적한 것처럼 창작에는 망설임과 탐색이 따른다.[^mrluckysmith]
무엇을 원하는지 모르는 시간은 손이 느려서
생긴 것이 아니므로 빠른 도구로 줄지 않는다.

도구가 잘 맞는 일을 고르는 기준이 여기서 나온다.
끝난 모습을 이미 알고 있고 거기까지 가는 클릭이 귀찮은 일이라면 큰 도움이 된다.
만지작거리면서 답을 찾는 일이라면 손으로 하는 편이 생각에 가깝다.
하루의 일을 둘로 나누어 보면 요금제를
고르기 전에 실제로 쓸 시간을 가늠할 수 있다.

### 화면이라는 넓은 권한

파일 하나나 API 하나를 여는 권한은 범위를 말할 수 있다.
화면 전체를 보는 권한은 그 순간 무엇이 떠 있는지에 따라 달라진다.
작업 중에 메신저 알림이 뜨면 상대방의 말도 함께 전송된다.
허락한 사람은 나이지만 드러나는 사람은 내가 아닐 수도 있다.

6thbit이 바란 운영체제 수준의 제한이 생기기 전까지는
환경을 나누는 방법이 현실적이다.[^6thbit]
작업용 사용자 계정이나 별도의 데스크톱에 필요한 앱만 띄우고 알림을 끈다.
권한을 줄일 수 없다면 보이는 것을 줄이는 셈이다.

### 사람을 위한 화면을 쓰는 비용

Skydive는 API가 없는 앱도 다룰 수 있다.
사람용 화면이 모든 프로그램의 공통 연결 방식이 되기 때문이다.
대신 사람과 똑같이 화면이 뜨기를 기다리고, 단추 위치가 바뀌면 다시 찾아야 한다.

그래서 한 번 할 일과 반복할 일을 나누는 편이 좋다.
한 번뿐이라면 화면을 조작하게 하고,
매주 반복할 일이라면 그 과정을 보고 스크립트나 API로 옮긴다.
주당 사용 시간이 정해진 요금에서는 반복 작업을
화면으로 계속하는 것이 가장 비싼 방법이다.

### 먼저 크게 달라질 사람

많은 댓글은 말로 시키는 것이 자기에게 더 나은지를 물었다.
hbn은 키보드가 더 정확하다고 했고,
ramijames는 말하는 일이 피곤하다고 했다.[^hbn][^ramijames]
이 비교는 키보드와 마우스를 자유롭게 쓰는 사람에게만 성립한다.

손을 쓰기 어려운 사람에게 비교 대상은 빠른 키보드가 아니라 할 수 없던 일이다.
화면에 표시를 그려 위치를 알려 주는 기능도 처음 쓰는
프로그램 앞에서 막막한 사람에게 더 쓸모 있다.
익숙한 사용자가 불필요하다고 느낀다는 사실만으로
도구의 값을 정하면, 가장 많이 얻을 사람이 계산에서 빠진다.

---

[^nilsherzig]: <https://news.ycombinator.com/item?id=50896301>

[^armcat]: <https://news.ycombinator.com/item?id=50895045>

[^spongebob]: <https://news.ycombinator.com/item?id=50895099>

[^causal]: <https://news.ycombinator.com/item?id=50895237>

[^enether]: <https://news.ycombinator.com/item?id=50896263>

[^ygouzerh]: <https://news.ycombinator.com/item?id=50895272>

[^mrluckysmith]: <https://news.ycombinator.com/item?id=50896722>

[^as-22]: <https://news.ycombinator.com/item?id=50895884>

[^mathisfun123]: <https://news.ycombinator.com/item?id=50896423>

[^pkulak]: <https://news.ycombinator.com/item?id=50897178>

[^delillos]: <https://news.ycombinator.com/item?id=50896056>

[^brap]: <https://news.ycombinator.com/item?id=50896506>

[^neutralino1]: <https://news.ycombinator.com/item?id=50896398>

[^jesse]: <https://news.ycombinator.com/item?id=50895460>

[^emadabdulrahim]: <https://news.ycombinator.com/item?id=50895557>

[^metabagel]: <https://news.ycombinator.com/item?id=50895475>

[^slg]: <https://news.ycombinator.com/item?id=50895812>

[^6thbit]: <https://news.ycombinator.com/item?id=50896353>

[^bearinmind]: <https://news.ycombinator.com/item?id=50897495>

[^tokioyoyo]: <https://news.ycombinator.com/item?id=50898642>

[^e63f]: <https://news.ycombinator.com/item?id=50899568>

[^leventhorizon]: <https://news.ycombinator.com/item?id=50896486>

[^anx21]: <https://news.ycombinator.com/item?id=50895263>

[^alexgoodhart]: <https://news.ycombinator.com/item?id=50895306>

[^hbn]: <https://news.ycombinator.com/item?id=50895628>

[^ramijames]: <https://news.ycombinator.com/item?id=50896937>

[^hhkkkk]: <https://news.hada.io/topic?id=39001#cid71713>
