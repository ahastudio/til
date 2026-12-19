# Opensky

<https://saadkamal.github.io/opensky/>

<https://github.com/saadkamal/opensky>

HN 토론: <https://news.ycombinator.com/item?id=50920909> (607점, 158개 댓글)

GN 토론: <https://news.hada.io/topic?id=39128>

## 소개

Opensky는 음성이나 텍스트로 데스크톱을 조작하는 무료 AI 에이전트이다.
macOS, Windows, Linux에서 앱을 열고,
버튼을 가리키고, 클릭하고, 스크롤하고, 입력한다.
프로젝트는 OpenAI의 Skydive에 대한 최고의 오픈 소스 대안이라고
자신을 소개하며, Skydive는 ChatGPT 데스크톱 앱의 macOS 26 이상 전용이고
Pro 요금제나 Business Premium 좌석에서만 쓸 수 있다고 비교한다.
MIT 라이선스이고, 저장소는 2026년 12월 14일에
만들어져 별이 5,700개를 넘었으며 언어는 JavaScript다.
최신 릴리스는 2026년 12월 18일의 0.9.2이다.

### 모델 연결

사용자가 모델을 고른다.
ChatGPT를 Codex 로그인으로 쓰거나,
Gemini Live로 화면을 실시간 공유하거나, OpenAI Realtime,
OpenRouter, TrustedRouter, OpenAI 호환 API, 로컬 모델을 쓸 수 있다.
오프라인에서는 Ollama나 MonstarX Studio의 비전 모델에
Whisper를 붙여 음성 제어를 한다.
계정이나 API 키 없이 기본 명령을 시험할 수 있다.
“label Hello”를 입력하면 화면에 라벨이 뜨고
“open downloads”는 다운로드 폴더를 연다.

### 사이트의 시연과 사용 흐름

프로젝트 사이트 첫 화면은 샘플 예산표로 만든 그림 시연이다.
“이번 달 예산 초과가 뭐야?”라고 물으면
표를 읽어 식비와 외식비가 각각 142, 141 넘었다고 답한다.
“어디인지 보여 줘”는 화면의 해당 칸을 짚고,
“샘이에게 알려 줘”는 메시지를 쓴 뒤 보내기 전에 허용 여부를 묻는다.
이 시연은 마이크나 네트워크를 쓰지 않는 그림이며 샘플 데이터라고 밝힌다.
사이트는 같은 내용을 질문, 직접 보여 주기, 대행의 세 단계로 나누고,
위험한 행동만 사용자에게 되묻는 구조를 보여 준다.

### 설정과 연결 방식

0.9.0은 새 디자인과 새 설정을 도입했다.
Mac과 Windows에서는 설치 직후 말로 쓸 수 있고, 설정 중에 마이크를 시험하고
권한을 하나씩 안내하며 세 가지 요청을 연습시킨다.
연결은 ChatGPT 로그인, 이 컴퓨터에서 모두 처리하는 로컬 모델,
API 키, 직접 운영하는 서버의 네 가지다.
로컬 모델은 한 번 1.9GB를 내려받으면
인터넷 없이 Qwen3-VL 2B로 스크롤과 버튼 찾기, 화면 설명까지 한다.
API 키는 OpenAI, Google, OpenRouter, Vercel, DeepSeek,
TrustedRouter 것을 붙여넣으면 어느 회사 키인지 알아본다.
Ollama, MonstarX Studio, LM Studio, vLLM,
Azure OpenAI처럼 OpenAI API를 따르는 서버는 주소만 넣어 쓴다.
이전 버전에서 연결해 둔 MiniCPM Live는 계속 작동하지만
새 설정에서는 고를 수 없다.

단축키는 Ctrl+Space(Mac은 ⌃Space)이고 메뉴 막대나 트레이에서도 열 수 있다.
0.9.1부터 앱은 하루에 한 번 GitHub에서 130~190MB짜리 새 버전을
내려받아 종료할 때 설치하고, 첫 확인 전에 안내 창으로 끌 수 있게 한다.
마우스를 쓰는 동안에도 작업이 멈추지 않도록
Mac과 Windows에서는 자체 파란 포인터를 쓰며, 키보드 입력과 Stop은 작업을 멈춘다.

### 조작과 안전 장치

“point to the Search button”처럼 말하면 먼저 활성 창을 로컬에서 검사하고,
맞는 컨트롤이 있으면 새 스크린샷을 모델에 보내지 않고 가리킬 수 있다고 한다.
지원하는 버튼은 마우스를 움직이지 않고 클릭도 할 수 있다.
실행 전 검토 창에서 제안된 동작을 보고 한 번 허용하거나 취소한다.
“show numbers”로 활성 창의 컨트롤에 번호를 붙이고 “click 2”로 고를 수도 있고,
자주 하는 로컬 명령 순서는 워크플로로 저장해 다시 쓴다.
Esc를 누르면 작업이 멈추고, 1초 안에 다시 누르면 막대가 숨겨진다.

README는 Gemini Live와 MiniCPM Live가 조용할 때도
마이크와 기본 화면을 공유한다고 경고한다.
MiniCPM은 로컬에서 처리하고,
“실행 시 자동으로 듣기”를 켜면 앱을 열자마자 공유가 시작된다.
프로젝트는 공개 모델이 어떤 데이터를 받는지 SECURITY.md에 정리해 두었다.

### 배포와 측정

Mac과 Windows 설치 파일은 서명되어 있고 Mac 앱은 Apple 공증도 받았다.
0.7.0이 Windows에서 시작할 때 막힌 문제는 0.8.0에서
네이티브 모듈과 DLL에 서명하는 방식으로 고쳤다고 한다.
Linux는 AppImage와 tar.gz이며 Hyprland(Omarchy),
GNOME Wayland, niri와 Sway는 각각 제한과 설정 방법이 다르다.
인터페이스는 영어, 한국어, 중국어 간체와 번체를 포함하고,
README는 74개 언어로 제공된다.

사이트는 지연 시간 측정을 내세운다.
Mac의 화면 밖 테스트 창에서 “scroll down” 발화 끝부터 첫 화면 변화까지 266ms를
쟀고, 스크롤은 전부 컴퓨터 안에서 실행되었다고 한다.
Gemini Live에 시뮬레이션 화면의 색을 묻고 중간에 파란색에서 빨간색으로
바꾸는 시험은 모델마다 네 번씩 했고 여덟 답이 모두 빨간색이었다고 한다.
화면 속 컨트롤 일곱 개를 짚게 한 로컬 비전 모델 시험에서는
Qwen3-VL 2B(Ollama)가 중앙값 1.14초에 7개를 모두 맞혔다.
Gemma 3 4B는 1.58초에 1개, Qwen3-VL 8B는 4.94초에 7개를 맞혔다고 한다.
유료 API는 시간당 30개의 6초짜리 음성 명령을 가정한 추정 비용을 표로 낸다.
DeepSeek V4.1 Flash 비수기 요금이 1시간에 0.02달러이고,
Gemini Live에서 시간당 60분을 공유하면 3.08달러다.

## 분석

### 복제 속도가 신호가 된 사례

OpenAI의 발표는 12월 14일이고 저장소 생성도 같은 날이다.
jjice는 이틀 만에 커밋이 356개이고 사소한 변경이 아닌 분량이며
여러 사람의 기여라는 점을 가장 흥미로운 대목으로 꼽았다.[^jjice]
TobiasJacob은 기존 소프트웨어를 클린룸 방식으로 다시 구현하는 소규모 커뮤니티가
놀라운 속도로 움직이는 것을 자신도 보았다고 덧붙였다.[^tobias]
ricksunny는 오픈 소스가 거대 기업이
먼저 혁신한 뒤에야 대응하느냐고 물었다.[^ricksunny]

### 모델을 바꿔 끼우는 구조가 핵심 차이

Skydive가 OpenAI 모델에 묶이는 것과 달리 Opensky는 연결을 고르게 한다.
mentalgear는 Skydive의 가장 큰 우려가 장치의 모든 데이터에 대한 접근을 모델
제공자에게 주는 것이며 로컬 모델을 허용하는 것이 의미 있다고 썼다.[^mentalgear]
FloatArtifact는 음성 인식을 일상 업무에 쓰는 접근성 사용자로서 어떤 제공자에게도
영혼을 팔 생각이 없고 로컬 추론이 필요하다고 했다.[^floatartifact]
FinnKuhn은 Ollama와 Whisper를 쓰면 로컬 추론이 가능하다고 짚었다.[^finnkuhn]

### 로컬 검사로 지연을 줄이는 설계

README는 컨트롤을 찾는 일을 먼저 로컬에서 처리하고,
필요할 때만 스크린샷을 모델로 보낸다고 설명한다.
266ms는 이 로컬 경로(스크롤)의 수치이며
모델을 거치는 지연과는 구분해서 읽어야 한다.

### 속도보다 안정을 먼저 두는 개발 방침

저장소의 ANNOUNCEMENT는 2026년 12월 31일까지 새
기능보다 버그 수정에 집중하자고 제안한다.
이미 보낸 pull request를 닫을 수 있다는 양해도 구했고,
유지보수자가 직접 고치며 기여자에게 크레딧을 주겠다고 한다.
이유는 이 앱이 컴퓨터를 클릭하고 입력하는 만큼 들어오는 코드를 하나하나 검토해야
하는데, AI로 코드를 만드는 일은 빠르지만 검증은 느리기 때문이라고 설명한다.
같은 글은 Skydive가 화면의 실시간 영상을 보는 데 비해 Opensky는
스크린샷을 보내는 방식이어서 지금은 같은 속도를 낼 수 없다고
먼저 밝히고, 좋은 공개 모델이 나오기 전에는 속도를 쫓지 않겠다고 한다.
동기로는 OpenAI가 Sora와 Atlas를 접었던 것처럼 Skydive도 접힐 수 있으므로
누구나 쓸 수 있는 오픈 솔루션을 남기고 싶다는 점을 든다.
ROADMAP도 Windows 11의 Smart App Control을 켠 상태에서의 실행 결과와
Linux 공유 종료 확인 같은 검증을 우선 과제로 둔다.

## 비평

### 지연 시간 비교의 한계

ricardobeat는 소리와 영상을 직접 소화하는 모델과 경쟁할 수 있느냐고 물었다.
그의 지적은 지연을 밀리초로 재지만 이는 전사 시간이고
단계가 순차적이라는 점이다.[^ricardobeat]
manlymuppet은 OpenAI가 발화가 끝나기 전에 동작하게 하는 새 모델 구조가 있는지가
대안에서 아직 없는 기능이라고 짚었고,[^manly] jcoc611은 OpenAI가 몇 달 전에
실시간 모델에서 턴 기반 추론을 없앴다는 글을 연결했다.[^jcoc]
leojuriolli7은 첫날 지연에서 OpenAI와 겨룰 수 없어도
오픈 소스로 매일 개선되는 것이 의미라고 보았다.[^leojuriolli7]
README의 266ms는 로컬 스크롤이고 Gemini Live 시험은 색 하나를 맞히는 과제라서,
복잡한 데스크톱 작업의 종단 지연은 별도로 알아야 한다.
paxy는 33초 데모가 73초 실행을 줄이고 목소리와 음악을 덧입힌 것이며,
이 사실이 README 깊은 곳에 있다고 지적했다.[^paxy]
그는 실시간 양방향 텍스트·오디오·영상 모델이 없는 한 오픈 소스 Skydive 경쟁작은
나오기 어렵고, 일반 모델의 컴퓨터 사용은 이미 수없이 만들어졌다고 보았다.[^paxy]
1dom도 Skydive의 강점은 오디오와 화면을
컴퓨터 사용에 맞춰 학습한 모델에 바로 넣는 속도이고,
Ollama와 Whisper 조합은 변환 단계가 하나 더 있어 느리다고 썼다.[^1dom]
사이트의 데스크톱 데모도 여러 번의 실행을 합치고
대기 시간을 줄여 확대와 자르기 윤곽, 음성 해설과 음악을 입힌 것이라고 밝힌다.
게임 사이트는 녹화 설정에서 미리 지정했고
Webb 사이트 이름도 요청에 직접 넣었다고 한다.
프로젝트 스스로도 가장 가까운 선택지는 Gemini Live이며
화면 변화를 초당 한 번 정도 확인해 지연이 생긴다고 인정한다.
데모 설명이 로컬 스크롤, 시뮬레이션 화면,
편집된 영상이라는 한계를 밝히는 한 이 논쟁은 표현의 문제로 남는다.
로컬 Qwen4 35B로 직접 Skydive 비슷한 앱을 만드는 sznio는
R9700 한 장에서 초당 약 170토큰으로 꽤 빠르지만 아직 다소 둔하고,
Mac에서 완전 로컬은 내년쯤에야 가능할 것이라고 했다.[^sznio]

### 실제 컴퓨터 전체를 건드리는 에이전트

GeekNews의 vakeeshmoorthy는 데모 속도보다 에이전트가 실제 컴퓨터 전체를 만진다는
점이 마음에 걸리며, 격리된 VM 안의 데스크톱에서 먼저 돌리는 것이 편하다고 썼다.
자신이 Sandscale에서 일해 편향된 의견일 수 있다고 밝혔다.[^vakeesh]
giancarlostoro는 AI 에이전트가 파일 시스템을 돌아다닌다는
점에서 운영체제를 크게 잠가야 한다고 했다.[^giancarlo]
Opensky는 검토 프롬프트와 Esc 중단을 두지만,
허용 한 번의 범위나 권한 모델 자체는 사용자가 판단해야 한다.
V__는 개인 정보와 비밀이 있는 기기에 이런 앱을 올리는 것을 이해하기 어렵다며,
새 AI 제품이 나올 때마다 숨겨진 공격 경로를 넣은 오픈 소스 대안을
내놓는 것이 공격자의 전략일 수 있다고 우려했다.[^v__]
SECURITY 문서는 이 위험을 일부 인정하고
기여 검토 표에서 클릭·입력·재생, 승인 화면, 제공자와 캡처,
의존성과 릴리스를 건드리는 변경마다 확인할 항목을 정해 둔다.
avinoth는 오픈 소스의 힘은 소프트웨어가 아니라 공동체이며,
만든 사람의 관심이 식거나 모두가 다음 유행으로 옮겨 가면 이런 프로젝트가
어떻게 될지 지켜봐야 한다고 말했다.[^avinoth]
저장소가 정식 거버넌스 문서와 12월 31일까지의 버그 수정 기간을
둔 것은 이 질문에 대한 프로젝트 쪽 대답으로 읽힌다.

### 문서와 이름

brunooliv는 이런 복제 프로젝트가 방대하고
지나치게 자세한 README를 만든다고 지적했고,[^brunooliv]
mcbuilder는 24시간 만에 바이브 코딩으로 만든 흔적이라고 보았다.[^mcbuilder]
zX41ZdbW는 이름이 ADS-B 데이터의 OpenSky Network와 겹친다고 했다.[^zx41]
steve1977의 “무엇이 최고냐”는 질문에 wat555는
검색과 LLM 노출용 문구라고 답했다.[^steve]
README 제목의 “가장 좋은 오픈 소스 대안”은
그 비교 근거를 표의 기능 항목 정도로만 제시한다.

## 인사이트

### 선택은 데이터 경로로 한다

Opensky를 쓰기 전에 화면과 마이크가 어디로 가는지 결정해야 한다.
로컬 모델은 개인 정보를 지키지만 성능이 낮을 수 있고,
Gemini Live나 ChatGPT는 반응이 좋지만 화면이 외부로 간다.
ndriscoll은 생산성 면에서 싼 미니 PC에 전용 컴퓨터를 따로 두고
접근 범위를 조절하는 방법을 제안했다.[^ndriscoll]

### 비용의 기준점이 달라진다

Daring Fireball을 인용한 한 댓글은 Skydive가 월 100달러 Pro 요금제부터이고,
100달러에서는 느린 버전을 주 5시간, 200달러에서는 10시간, 500달러에서는 25시간
쓰며, 같은 500달러로 빠른 버전은 주 2.7시간이라고 정리했다.[^johannesrexx]
Opensky의 비용 표는 같은 일을 시간당 0.02~3.08달러의
API 요금이나 무료 로컬 모델로 옮기는 선택지를 보여 준다.
비교 기준은 성능이 같다는 뜻이 아니라, 지불 방식이 구독 한도에서
사용량 과금이나 자체 하드웨어로 바뀔 수 있다는 점이다.
어떤 구성이 맞는지는 얼마나 자주 쓰는지와
화면을 어디까지 외부로 보내도 되는지로 가른다.

### 에이전트를 격리해서 먼저 쓴다

데스크톱 제어 에이전트는 기본 계정과 분리한 VM이나 보조 컴퓨터에서 시험하고
익숙해지면 범위를 넓히는 것이 안전하다.
첫 실행에서 계정 없이 “label”, “open” 같은 로컬 명령부터 시험하면
에이전트가 화면에 무엇을 하는지 볼 수 있다.

### 접근성 용도와 자동화 시장

FloatArtifact는 화면 스트림만이 아니라 텍스트와 메뉴 항목 같은
화면 밖 맥락이 접근성 백엔드에 필요하다고 말했다.[^floatartifact2]
rexreed가 물은 RPA 시장의 미래도 같은 질문에 이어진다.[^rexreed]
화면을 보고 클릭하는 방식과 접근성 API로 구조를 읽는 방식 가운데 어디에
무게를 둘지가 이런 도구의 장기 설계 쟁점이다.

---

[^jjice]: <https://news.ycombinator.com/item?id=50921190>

[^tobias]: <https://news.ycombinator.com/item?id=50921415>

[^ricksunny]: <https://news.ycombinator.com/item?id=50925187>

[^mentalgear]: <https://news.ycombinator.com/item?id=50921578>

[^floatartifact]: <https://news.ycombinator.com/item?id=50921621>

[^finnkuhn]: <https://news.ycombinator.com/item?id=50921896>

[^ricardobeat]: <https://news.ycombinator.com/item?id=50921361>

[^manly]: <https://news.ycombinator.com/item?id=50921780>

[^jcoc]: <https://news.ycombinator.com/item?id=50922404>

[^leojuriolli7]: <https://news.ycombinator.com/item?id=50929064>

[^vakeesh]: <https://news.hada.io/topic?id=39128#cid71854>

[^giancarlo]: <https://news.ycombinator.com/item?id=50923774>

[^brunooliv]: <https://news.ycombinator.com/item?id=50921581>

[^mcbuilder]: <https://news.ycombinator.com/item?id=50921607>

[^zx41]: <https://news.ycombinator.com/item?id=50922178>

[^steve]: <https://news.ycombinator.com/item?id=50921456>

[^ndriscoll]: <https://news.ycombinator.com/item?id=50922148>

[^floatartifact2]: <https://news.ycombinator.com/item?id=50921698>

[^rexreed]: <https://news.ycombinator.com/item?id=50921290>

[^paxy]: <https://news.ycombinator.com/item?id=50921397>

[^1dom]: <https://news.ycombinator.com/item?id=50923106>

[^sznio]: <https://news.ycombinator.com/item?id=50933261>

[^v__]: <https://news.ycombinator.com/item?id=50934713>

[^avinoth]: <https://news.ycombinator.com/item?id=50924140>

[^johannesrexx]: <https://news.ycombinator.com/item?id=50958042>
