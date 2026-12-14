# 고향 마을을 3D 게임으로 만든 Echo Dot 프로젝트

원문: [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/)

HN 토론: <https://news.ycombinator.com/item?id=50876644> (312점, 147개 댓글)

## 요약

폴란드 체코 국경의 온천 마을
쿠도바즈드루이(Kudowa-Zdrój) 출신 저자가 Quesma 블로그에 쓴 글이다.
Meta가 메타버스에 800억 달러를 썼고 사람들이 싫어하지만, 자신은 Codex에
100달러를 써서 소파에 앉아 고향용 메타버스를 만들었다는 도발로 시작한다.
처음에는 마을 중심의 아름다움을 보여 주는 가상 지도를 만들려 했으나,
딸들이 걸어서 조부모 집에 갈 수 있느냐고 묻고 다른 시험자들이
자전거를 타거나 GTA처럼 차 안에서 라디오 채널을 바꿀 수 있느냐고
물으면서 AI의 한계를 시험하는 쪽으로 계획이 바뀌었다.
3주 뒤 게임은 144 km²를 덮었고, 온천 공원의
패러글라이딩에서 체코 마을 비행장의 글라이더까지 이어진다.

### “Alexa, open Jarvis”

저자는 아이언맨의 자비스를 갖고 싶었고, 게임 거의 전부를 음성으로 만들었다.
처음에는 Hugging Face의 Reachy Mini(약 400달러)를 생각했지만
3개월 대기에 단념하고 10년 된 Echo Dot을 되살렸다.
“Alexa, open Jarvis”라고 하면 맞춤 Alexa 스킬이 Cloudflare Tunnel을 거쳐 Mac
Studio에 닿고, 대화 루프는 Codex 구독으로 OpenClaw 하네스를 Fast 모드로 돌린다.
대화 루프는 프로젝트 상태와 결정을 Markdown 파일에 유지하고
구현은 Codex에 맡기며, 음성 응답은 VoxCPM2가 로컬로 만들어 Echo로 들려준다.
Echo의 빛 고리로 Jarvis가 바쁜지 입력을 받는지 본다.

### 게임을 만든 방법

게임을 거의 하지 않는 저자는 Piotr Migdał의
바르샤바 복셀 지도에서 아이디어를 얻었다.
GPT-6.2 Astra가 나오기를 기다려 Codex에서 비슷한 고향 지도를 만들게 했고,
이전에 인기를 끈 AI 프로젝트를 따라 Blender와 Three.js를 골랐다.
OpenStreetMap의 도로, 건물, 공원 길에서 출발했고, 폴란드와 체코의
경계를 가로질러 여러 자료를 잇는 일을 Astra가 Python으로 처리했다.
폴란드 쪽은 군 기록과 라이다 스캔이 상세한 형상을 주었고,
Blender가 모델을 내보내면 Three.js가 마을을 이동할 때 불러온다.

프롬프트 대부분은 게임 안을 걸으며 나왔다.
장소가 빠졌으면 추가하게 했고 건물이 알아보기 어려우면 새 사진을 찾게 했다.
최근에 생긴 운동 트레일이 지도에도 사진에도 없자 더 깊이 찾으라고
했더니 공공조달 포털에서 도면을 찾아냈다.
Astra는 자전거 물리도 추가했고, 일부 플레이어는 전기 자전거로
일반 자전거가 못 오르는 가파른 언덕을 오를 수 있음을 알아챘다.
가장 어려운 부분은 캐릭터가 자연스럽게 움직이게 하는 일이었다고 한다.
건물은 사진으로 고칠 곳을 보여 줄 수 있지만
누군가의 걸음걸이가 어디가 이상한지는 설명하기 어렵다.

### Astra가 몇 시간씩 시험 플레이

저자가 무엇을 확인할지 말해 주면 Astra가 Chrome에서 게임을 하며 시험했다.
어느 토요일 밤 Astra는 펌프룸에서 동행 8명과 개와
시작해 4시간 40분 동안 혼자 시험을 계속했다.
며칠 뒤 밋밋한 거리의 참고 자료를 보냈더니 7시간 51분 동안 건물 26채를 손봤고,
아침에 녹화 7개가 기다리고 있었다고 한다.
프롬프트 사이 가장 긴 실행은 마을 거리 7시간 51분,
마을 시험 플레이 4시간 54분, 자동차와 보행자 3시간 38분 순이다.

### 반응과 비용

첫 주에 지역 모임에 링크를 올린 뒤 약 1,000명이 했고,
아이들은 학교까지 운전했고 어른들은 자기 집을 찾았으며 지역 언론에도 실렸다.
관광용 전기 카트 Melex를 타는 투어가 있는데
실제 운전기사가 게임을 해 보고 댓글을 달았다.
마을 테니스장을 넣었더니 여름에 같이 치자는 초대를 받았고, 저자는 이것이
수익이라 자신의 메타버스가 이미 Zuckerberg의 것보다 수익성이 좋다고 농담한다.

비용은 Codex Pro 한 달에 100달러 못 미치게 들었고 약 3주의 여가 시간을 썼으며,
여러 번의 한도 초기화와 OpenAI 측정 버그로 할인된 토큰을 얻었다고 한다.
11월 19일부터 12월 3일까지 스레드 370개에서 모델이
75.4억 토큰을 처리했고 그중 74.1억이 캐시된 입력이며,
Astra와 Sol의 표준 단문맥 API 요금으로 추정하면 2,791달러다.

저자는 상상력이 병목일지 모른다며 시청이 투자 계획을 짓기 전에
걸어 볼 수 있게 하거나 식당과 박물관이 가상 투어를 제공하는 쓰임을 든다.

## 분석

### 음성 인터페이스는 상태 확인과 비시각 작업에 쓰였다

Echo Dot은 화면 없이 상태를 묻고 작업 완료를 알리는 양방향 장치다.
HN에서 글쓴이 kotrys_bartas는 Codex Voice가 일방향이고
되돌려 말하지 않아 작업이 끝난 것을 알리거나 작업을 조율하지 못하며, ChatGPT의
음성 기능은 시간 제한이 있고 토큰을 많이 먹는다고 답한다.[^kotrys-voice]
thehamkercat는 이 맥락에서 Echo Dot의 의미를 묻고,[^thehamkercat]
wiether는 글이 Echo Dot을 값싼 양방향 음성 장치로 쓰는 법과 열린 세계를 만든
법이라는 서로 다른 두 이야기를 섞고 있어 각각 따로 쓸 만했다고 말한다.[^wiether]

### 사람의 일은 판단과 참고 자료 제공이다

저자는 프롬프트를 직접 길게 치지 않고 게임을 걸으며
부족한 곳을 말했고, 빠진 건물은 사진, 거리는 참고 자료로 보강했다.
기계가 몇 시간씩 시험하고 고치는 동안 사람은 결과를 보고 방향을 정했다는 구도다.

## 비평

### 수치와 비교의 근거가 약하다

ch0wn은 이 800억 달러라는 숫자가 지겹고, 이 금액은 3D 게임이
아니라 VR 헤드셋, 혼합 현실 안경, Meta Ray-Ban 안경, 시제품,
LLM 연구까지 포함한 Reality Labs 전체 예산이라고 지적한다.[^ch0wn]
저자의 100달러도 위 비용 절에서 밝히듯 한 달 구독료이고,
토큰 사용량을 API 요금으로 환산하면 2,791달러다.
someothherguyy는 글쓴이가 쓴 비용을 과장했다고
보는데 그 근거로 글이 언급한 토큰 사용 결함을 든다.[^someothherguyy]

### 게임으로서의 품질에 대한 회의가 있다

yellow_lead는 아직 좋은 품질의
바이브 코딩 게임을 보지 못했다고 한다.[^yellow-lead]
freetonik는 대부분이 영혼이 없다고
느끼며 자기 생각을 정리한 글을 링크한다.[^freetonik]
com2kid는 좋은 게임플레이는 게임을 설계할 줄 아는 사람이 필요하고
비(非)AAA 게임에서 코드 작성은 원래 어려운 부분이 아니었으며
재미있게 만드는 일이 큰 작업이라고 한다.[^com2kid]
zellyn은 이웃이 즐겼다는 사실이 품질에
대한 부정적 댓글에 대한 답이 된다고 반박한다.[^zellyn]

## 인사이트

### 같은 일을 하는 다른 방식과 비용이 드러난다

post-it은 고향으로 같은 작업을 하고 있는데 건물당 Sonnet은 약 0.50달러,
Opus는 약 10달러가 들고 Claude Ultra에서 주 1,000달러를 써도 도시 전체를
만드는 데 오래 걸린다며 OpenAI 모델이 3D에 더 낫거나 저자가
토큰 효율이 훨씬 좋은 방법을 찾은 것 같다고 한다.[^post-it]
kotrys_bartas는 Anthropic 모델이 3D 작업에는 비싸고 Astra만 못하다고 답하며
Codex와 Astra 6.3, 또는 Astra 6.2의 높은 노력 수준을 권한다.[^kotrys-reply]
nrjames는 4~5개월째 Unreal Engine으로 1983년경 베를린 주변 64 x 64 km를 재현하고
있으며 Nanite와 성능 최적화 문제를 겪는다고 한다.[^nrjames]

### 누구나 만든 세계를 공유하는 모델이 열린다

zellyn은 다른 사람이 개선에 기여하게 할지 묻고,
모두가 계속 고칠 수 있지만 내용 조정과 훼방꾼 문제가 생긴다고 짚는다.[^zellyn]
저자는 글 끝에서 각자 자란 마을을 만든 것들이
모여 플레이할 수 있는 나라가 될 수 있다고 쓴다.

---

[^kotrys-voice]: <https://news.ycombinator.com/item?id=50877199>

[^thehamkercat]: <https://news.ycombinator.com/item?id=50877101>

[^wiether]: <https://news.ycombinator.com/item?id=50881279>

[^ch0wn]: <https://news.ycombinator.com/item?id=50879326>

[^someothherguyy]: <https://news.ycombinator.com/item?id=50880404>

[^yellow-lead]: <https://news.ycombinator.com/item?id=50877488>

[^freetonik]: <https://news.ycombinator.com/item?id=50878712>

[^com2kid]: <https://news.ycombinator.com/item?id=50879663>

[^zellyn]: <https://news.ycombinator.com/item?id=50877953>

[^post-it]: <https://news.ycombinator.com/item?id=50876980>

[^kotrys-reply]: <https://news.ycombinator.com/item?id=50877281>

[^nrjames]: <https://news.ycombinator.com/item?id=50877561>
