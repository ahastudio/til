# GPT-6.3 Astra의 영상 제작과 3D 모델링 사례

원문: [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)

HN 토론: <https://news.ycombinator.com/item?id=50899404> (899점, 429개 댓글)

GN 토론: <https://news.hada.io/topic?id=39024>

## 요약

Simon Willison이 2026년 12월 13일에 쓴 글이다.
GPT-6.3 Astra가 일반 공개된 지 약 48시간 뒤, 2D·3D 애니메이션과
모델링 능력이 가장 인상적인 점이라며 직접 해 본 실험을 정리한다.

첫 실험은 “Make the most AI-slop video you possibly can”라는 프롬프트다.
Matthew Berman이 올린 결과를 보고 같은 프롬프트를
ChatGPT iOS 앱의 새 Work 세션에서 GPT-6.3 Astra Ultra로 돌렸다.
OpenAI는 올해 영상 생성 모델 Sora를 종료했는데,
Astra는 코드와 정지 이미지 생성 모델을 조합해 영상을 만들었다.
먼저 `image_gen` 도구로 참조 이미지를 만들고,
30초 영상만을 위한 C++ 애니메이션 엔진을 직접 썼다고 설명한다.
이 도구는 내부 이미지 모델의 버전을 드러내지 않는데,
Willison은 11월 4일에 나온 ChatGPT Images 2.6일 것으로 짐작한다.
C++를 쓰고 싶어 하는 듯한 모델은 Astra가 처음이라고 적는다.
Willison은 이 빌드 스크립트를 GitHub 저장소로 올렸는데,
C++ 1,635줄, Python 660줄, JavaScript 158줄이다.
영상은 이미지 6장으로 만들었고, 각 이미지는 세 칸짜리 삼면화(triptych)다.
눈물 유체 시뮬레이션, 회전하는 동전과 지폐, 펠리컨 이미지의 다리 부분을
변형해 자전거를 타는 것처럼 보이게 하는 코드가 각각 따로 있다.
내레이션은 CMU의 Flite 음성 합성으로,
음악은 Python과 FluidSynth로, 자막은 Node 스크립트로 만들었다.

펠리컨이 자전거를 타는 장면은 Willison의
벤치마크를 모델이 가중치에서 알았기 때문이 아니라,
ChatGPT 메모리 기능이 대화에 기억을 보이지 않게 넣은 결과였다고 밝힌다.
그는 이 기능을 계속 싫어한다고 쓴다.
왜 펠리컨이었느냐고 묻자 Astra는 이전 대화에서 알게 된 벤치마크를 그를 위한
이스터 에그로 넣었다고 답했고, Willison은 이 건조한 유머가 마음에 든다고 한다.

두 번째는 게임이다.
Claude Opus 5.5가 주로 만든 Battle Drones RTS 프로젝트를
Codex에서 별도 워크트리 브랜치를 만들어 야심 차고
창의적으로 더 재미있고 그래픽도 크게 개선하라고 Astra에게 맡겼다.
결과는 개별 Goliath를 조종하는 Afterglow 아케이드
모드와 탱크 바퀴 자국 같은 그래픽 개선이다.
David Cramer가 공유한 다른 게임 프로젝트와 비슷하게 생겼다는 점에서,
Astra에게 게임 프로젝트의 뚜렷한 선호 미감이 있다고 본다.

세 번째는 Blender다.
Codex에서 kakapo 앵무새의 사실적인 3D 영상을 만들게 했더니 첫 프레임의
깃털은 인상적이었지만 재생하면 얼굴 움직임이 몸과 이어지지 않았다.
생성된 Blender 파일은 130MB였는데 Willison은 깃털 때문으로 짐작하고,
화면에 나오는 부분만 만들어져 있었다고 적는다.
글은 다른 사람이 Astra로 만든 3D 프로젝트 여덟 개도 소개한다.

## 분석

### 이미지 모델이 아니라 코드가 영상을 만든다

Sora가 종료된 상황에서 Astra가 영상을 만든 방식은
영상 생성 모델이 아니라 코드와 이미지 도구의 조합이다.
이는 이미지가 아닌 프로그램 안에서 장면을 구성하므로,
장면의 각 부분(눈물, 동전, 자전거 다리)이 따로 제어되고 수정 가능하다.
HN에서 dabinat은 코드가 싸고 버려도 되는 것이 된 지금 코드가 모든 문제의
해법이 되었으며, 예전 같으면 낭비로 보였을 일도 그렇다고 적었다.[^dabinat]
deadbabe는 코드만으로 어떤 이미지든 만들 수 있으니
diffusion은 곧 사라질 것이라고 썼다.[^deadbabe]

### 사용 한도와 비용이 실험을 가능하게 한다

Willison은 6.3의 사용 한도가 6.2의 3배라서
Ultra 모드를 기본으로 써도 월 200달러 요금제의 한도 안에 있다고 적는다.
HN에서 primitivesuave는 2차 세계대전 산업 설비의 3D 설계 작업에서 Claude Opus
5.5가 가장 좋았지만 이제는 Astra 6.3이 압도적이며, 예전에는 월 200달러 요금제의
일주일 치 토큰을 썼던 작업이 지금은 20~30%라고 썼다.[^primitivesuave]
이 증언은 한 사람의 작업 비교다.
aenis는 자동차 충돌 시뮬레이션 벤치마크를 Fable 5.2가 포화시켰다고
생각했는데 Astra 6.3이 그 생각이 틀렸음을 보여 줬다고 쓰고,
Astra 6.3의 작업이 48시간에 100달러 요금제의 80%를 썼다고 적었다.[^aenis]

## 비평

### 사례는 선택된 성공이다

글이 보여 주는 결과는 글쓴이가 고른 실험이며, 실패한 시도의 수는 알 수 없다.
글 안에서도 kakapo 영상은 얼굴이 몸과 어긋났고, 게임은 같은 미감으로 수렴한다.
HN에서 kart23은 3D 프린팅 같은 실용 용도의
3D 모델링에는 홍보 글에 비해 많이 실망했다고 적었다.[^kart23]
반대로 peteforde는 렌즈와 회절 격자를 담는
출력용 지그를 한 번에 STEP 파일 9개로 받았다고 했다.[^peteforde]
두 증언이 갈리는 만큼, 작업 종류에 따라 결과가 크게 다르다.

### 평가 방식에 대한 의심이 있다

postalcoder는 AI 연구소들이 홍보를 위해 창작 생성에
과적합하게 학습하고 있다는 의심이 든다고 적었다.
제대로 된 평가는 만들고 돌리고 유지하는 비용이 크고
트위터에서 반응도 적다는 이유다.[^postalcoder]
XenophileJKO는 주말에 20분짜리 애니메이션을 만들었더니 비평가 같은 메타 구조가
없으면 최대 노력을 지시해도 낮게 잡는다고 했다.[^XenophileJKO]
akbarian은 모델이 야수라면 사람들이
알아챌 텐데 과장 글이 많아 오히려 믿기 어렵다고 썼다.[^akbarian]
daveguy는 글의 “슬롭 미감에 대한 능숙한 이해”라는 표현이 사용자가
쓰레기를 대단하다고 믿게 만드는 것으로도 읽힌다고 지적했다.[^daveguy]

### 학습 자료에 대한 추측은 근거가 없다

the_duke는 OpenAI가 대형 게임 스튜디오의 C++ 코드와 자산을
샀거나 받았을 것이라고 추측했고,[^the_duke] xpct는 기존 게임과
영화를 복제하는 RL 환경으로 학습했을 것이라고 상상했다.[^xpct]
글은 C++를 쓰고 싶어 하는 듯한 첫 모델이라고만 적고 이유는 밝히지 않았다.
두 가설 모두 글이나 공개 자료로 뒷받침되지 않는다.

## 인사이트

### 사용자의 기억이 결과를 바꾼다

펠리컨이 등장한 이유가 ChatGPT 메모리의 보이지 않는 주입이었다는 점은
벤치마크 결과가 사용자별 문맥에 오염될 수 있음을 보여 준다.
같은 프롬프트라도 다른 사용자의 계정에서는 다른 영상이 나온다.
이런 기능은 개인화를 늘리지만, 어떤 정보가 모델에
들어갔는지 사용자에게 보이지 않을 때 결과를 평가하기 어렵게 만든다.

### 창작 생산의 단가가 내려가는 효과는 직업 구도에도 닿는다

AnneTrotter는 디지털카메라가 사진을 전문 기술에서
누구나 하는 일로 바꾼 것에 비유해, 몇 년 뒤에는
연기와 영화 제작도 생계 수단이 되기 어려울 것이라고 적었다.[^AnneTrotter]
이는 예측이며, 글은 이런 주장을 하지 않는다.
다만 한 사람이 주말에 20분짜리 영화를 만들었다는
XenophileJKO의 증언은 제작 단가가 내려간 쪽을 가리킨다.

### 결과의 수렴은 도구 선택의 신호다

Astra가 만든 게임이 서로 비슷하다는 관찰은
모델이 기본값으로 고르는 미감이 생겼다는 뜻이다.
사용자가 다른 결과를 원하면 참조와 제약을 명시해야 하며,
글쓴이도 kakapo 영상에서 참조 영상을 찾게 했다면 나아졌을 것이라고 본다.
기본값이 강한 도구일수록 그것을 벗어나는 프롬프트가 작업의 핵심이 된다.

---

[^dabinat]: <https://news.ycombinator.com/item?id=50899537>

[^deadbabe]: <https://news.ycombinator.com/item?id=50899880>

[^primitivesuave]: <https://news.ycombinator.com/item?id=50899945>

[^kart23]: <https://news.ycombinator.com/item?id=50899847>

[^peteforde]: <https://news.ycombinator.com/item?id=50900744>

[^postalcoder]: <https://news.ycombinator.com/item?id=50900078>

[^XenophileJKO]: <https://news.ycombinator.com/item?id=50899863>

[^akbarian]: <https://news.ycombinator.com/item?id=50901477>

[^the_duke]: <https://news.ycombinator.com/item?id=50899808>

[^xpct]: <https://news.ycombinator.com/item?id=50901658>

[^AnneTrotter]: <https://news.ycombinator.com/item?id=50900008>

[^aenis]: <https://news.ycombinator.com/item?id=50901134>

[^daveguy]: <https://news.ycombinator.com/item?id=50900063>
