# LangCore Live2D Studio: 브라우저 Live2D 스튜디오

<https://langcore-live2d-studio.togetherconsider.workers.dev/>

<https://github.com/Misakago/langcore-live2d-studio>

## 소개

LangCore Live2D Studio는 캐릭터 설정화 한 장을 47개 파트로 나눠 브라우저에서
움직이는 Live2D 방식 캐릭터를 만드는 오픈소스 스튜디오다.
README는 이를 “Cubism SDK 없이 쓰는 WebGL2 Live2D 스튜디오”라고 소개한다.
파트 분해는 Nano Banana 3가 맡고, 4×4 3차 베지어 변형,
하드웨어 스텐실 마스킹, Physics3 결합 진자,
로컬 MediaPipe 얼굴 추적을 직접 구현한 엔진이 그 파트를 움직인다고 한다.
캐릭터 LangCore(语核酱)는 AI 기업 LangCore Tech(语核科技)의
마스코트에서 영감을 받았다고 README는 밝힌다.

2026년 12월 10일 GitHub API 기준으로 저장소는 별 1,466개,
포크 134개, 열린 이슈와 풀 리퀘스트 13개를 가졌다.
저장소 생성일은 2026년 12월 9일이고
언어는 TypeScript이며 같은 날 v1.0.0이 나왔다.
저장소 주인 Misakago의 프로필은 이름을 Yang Xiao,
소속을 agentbridges-ai로 적는다.
프로젝트 사이트는 README의 라이브 데모와 같은 주소이고,
브라우저에서 바로 열리는 스튜디오 화면이다.
화면에는 표정 칩(Neutral, Happy, Focused 등), 모음 입 모양(A, I, U, E,
O), 얼굴 추적 모드(Webcam, iPhone VTS), 파라미터·레이어·물리 탭이 있고,
LangCore 소개를 띄우는 안내창에는 “Don't show again” 단추가 달려 있다.

## 구성

### 47개 파트 rig

캐릭터 한 명은 알파가 있는 PNG 47개로 구성된다.
눈은 한쪽마다 7겹(공막, 홍채, 이중 하이라이트, 별 모양 덮개, 위아래 속눈썹,
쌍꺼풀, 감은 눈꺼풀)이고, 입은 AIUEO와 VBridger 모양을 합쳐 6겹이다.
귀 없는 얼굴 바탕에 시차가 큰 귀와 코를 따로 두고, 머리카락,
재킷, 주름치마, 끈, 리본, 빛나는 고양이 귀 장치가 이어진다.
`scripts/process_rig.mjs`가 픽셀 정렬된 RGBA 추출을 맡고,
`public/model/rig.json`에 정규화된 피벗과 그리기 순서가 들어간다.

### WebGL2 엔진과 물리

엔진(`src/engine/`)은 닫힌 소스 Cubism SDK에 기대지 않는다고 README는 밝힌다.
4×4 3차 베지어 곡면 변형(FFD), 1차원 베지어 경로 변형,
`Body → Neck → Head` 순기구학으로 머리와 목이 떨어지는 현상을 막는다.
애니메이션풍 렌더링으로 앞머리 위로 비치는 눈썹과 속눈썹,
앞머리가 이마에 드리우는 그림자를 그린다.
물리(`src/engine/physics.ts`)는 앞머리, 옆·뒷머리, 아호게,
고양이 귀, 눈 하이라이트, 속눈썹, 치마, 리본에 걸친 결합 진자 사슬 10개다.

### 얼굴 추적과 개인정보

추적은 MediaPipe Face Landmarker(ARKit 52)를 저장소에 포함해 로컬에서 돌리고,
채널마다 One-Euro 적응 필터를 걸며, 마이크 입 모양 동기화를 더한다.
개인정보 모드는 웹캠 영상을 숨기고 얼굴 랜드마크만 어두운 선으로 그린다.
README는 이를 “100% 로컬”이라고 부른다.

### 데스크톱 펫 모드와 UI

로컬 개발 모드(`npm run dev`)에서 툴바의 Desktop Pet을
누르면 현재 캐릭터가 테두리 없는 투명 Windows 창으로 떠서 항상 위에 놓인다.
픽셀 단위 클릭 통과, Ctrl+클릭 잠금, 비례 크기 조절,
시스템 트레이 메뉴, 백그라운드 얼굴 추적이 들어 있다.
UI는 Material Design 3와 Apple HIG를 따르며 간체 중국어, 번체 중국어,
영어, 일본어, 한국어를 지원하고 모바일에서는 멀티터치와 하단 시트를 쓴다.
각 레이어를 50%에서 500%까지 확대해 투명 RGBA를 살피고
PNG로 내려받는 확대 보기도 있다.

### 에이전트 스킬

저장소에는 `nb3-live2d-studio`라는 에이전트 스킬이 포함되어 있다.
SKILL.md는 이를 여섯 단계 작업 흐름으로 정의한다.[^skill]
1단계는 정면 기본 시트(3:4 캔버스, 예를 들어 864×1152)를 정하고
Nano Banana 3로 47개 파트를 나눈 뒤 알파, 가짜 체크무늬,
크기, 알파 경계를 검사하는 것이다.[^skill]
이어서 WebGL2 리그와 물리, 얼굴 추적과 개인정보 모드, 데스크톱·모바일 UI,
Playwright 화면 검증, Cloudflare Workers 배포 단계가 이어진다.[^skill]
README는 스킬 폴더를 작업 공간의 `.agents/skills/`에 복사하고
캐릭터 참고 시트를 건네 에이전트(Antigravity,
Claude Code, Cursor 등)가 스킬을 따르게 하라고 안내한다.

### 실행과 배포

`npm install`과 `npm run dev`로 개발 서버를 열고,
`npm run build`는 외부 CDN 없이 자체 완결된 정적 번들(`base: './'`)을 만든다.
`npm run deploy`는 Cloudflare Workers Static Assets로 배포하고,
릴리스를 게시하면 GitHub Actions가 같은 배포를 돌린다.

### 기여와 갤러리

기여는 이슈를 먼저 열고 풀 리퀘스트 본문에 `Fixes #N`을 적어야 하며,
이 조건이 없는 풀 리퀘스트는 CI가 거절한다.[^contributing]
Dependabot만 예외다.[^contributing]
README의 창작 공방(Community Workshop)은 이 저장소로
만든 캐릭터를 모으는 토론 글이고, 갤러리는 선착순이다.
상단 막대의 캐릭터 캡슐에 새 캐릭터를
올리려면 `src/characters/`에 팩을 추가하는 풀 리퀘스트를 낸다.

### 라이선스

코드(`src/`, `scripts/`, `.agents/`, 설정)는 AGPL-3.0이다.[^assets-license]
캐릭터 아트와 모델 자산(`public/model/`, `public/characters/`, 시연 이미지)은
CC BY-NC-ND 4.0이고, 비상업 학습과 시연에만 쓸 수 있다.[^assets-license]
MediaPipe 자산(`public/mediapipe/`)은 Apache-2.0을 유지한다.[^assets-license]
LangCore와 Noumi의 이름과 로고에는 상표권이 별도로 있다.[^assets-license]
폐쇄 소스 상용 제품이나 비공개 SaaS에 쓰려면 메인테이너에게
상용 라이선스를 문의하라고 안내한다.[^assets-license]

## 분석

### 분해를 이미지 모델에 맡기고 엔진은 움직임에 집중한다

Live2D 제작에서 오래 걸리는 일은 그림을 입, 눈,
머리카락 같은 겹으로 나누는 작업이다.
이 프로젝트는 그 작업을 Nano Banana 3에 맡기고
결과의 품질을 검사하는 규칙을 단계 1에 둔다.
알파가 진짜인지, 그림으로 그려 넣은 체크무늬가 아닌지,
크기가 정확한지, 알파 경계가 기본 시트와 1–2픽셀 안에 드는지가 기준이다.[^skill]
엔진은 이렇게 나온 파트를 받아 변형, 그리기 순서,
물리를 맡으므로 사람의 일은 설정화와 검사로 줄어든다.

### 스킬이 제품의 일부로 배포된다

저장소는 코드와 아트에 더해 에이전트가 같은
작업을 새 캐릭터로 되풀이하는 방법을 담은 스킬을 함께 둔다.
스킬은 파트 분해, 렌더링, UI·추적, 패키징·QA 네 가지 참조 문서로 나뉘어 있다.
README가 안내하는 사용법도 스킬 폴더를 복사해 에이전트에게 따르게 하는 방식이다.
창작 공방 참여 방법도 스튜디오의 “You next 🍌” 단추가
복사해 주는 프롬프트를 Antigravity에 붙여 넣는 흐름이다.
소프트웨어를 사용자가 직접 설치하는 대신 사용자의
에이전트가 설치하고 확장하는 배포 방식이다.

### 저장소가 홍보 채널을 겸한다

README는 데모, Bilibili 영상, Twitter 쇼케이스, QQ 그룹,
Discord, 창작 공방 링크, 별 기록 그래프를 한 화면에 모은다.
LangCore Tech와 Noumi를 소개하는 링크에는 출처 표시로
보이는 `?s=misaka` 매개변수가 붙어 있다.
라이브 데모에는 LangCore 소개 안내창이 뜨고, 커밋 기록에도 “모든 방문에서
브랜드 소개 안내를 보여 준다”는 변경이 있다.[^referral-commit]
GitHub 트렌딩을 겨냥해 배지와 시각 자료를 정리한 커밋도 있다.[^trending-commit]
오픈소스 저장소가 기업 마스코트의 홍보 통로를 겸하는 구조이고,
코드와 홍보가 함께 움직인다.

## 비평

### 라이선스 서술이 커밋 기록과 어긋난다

README의 라이선스 절과 LobeHub에 올린 이슈는 코드가 AGPL-3.0, 아트가 CC
BY-NC-ND 4.0이며 이 이중 라이선스를 “처음부터” 써 왔다고 한다.[^lobehub-issue]
커밋 기록은 다르다.
첫 커밋(2026년 12월 9일 12:17 UTC)에는 `LICENSE` 파일이 없다.
같은 날 16:37 UTC의 커밋 “GitHub Trending 최적화”가
MIT 라이선스 파일과 README의 MIT 배지를 넣었다.[^trending-commit]
AGPL-3.0과 CC BY-NC-ND로 바꾼 것은 12월 10일 01:58 UTC의 커밋이고
풀 리퀘스트 18은 02:03에 병합되었다.[^license-commit]
LobeHub 저장소는 17:06 UTC에 만들어졌으므로
MIT 파일이 이미 있던 시점이다.[^lobehub-readme]
그 저장소의 NOTICE가 쓴 “라이선스 파일이 없다”는 문장은 MIT 파일이 생긴 뒤에도,
AGPL로 바뀐 뒤에도 사실과 맞지 않는다.[^lobehub-notice]
양쪽 서술 모두 정확하지 않다.
일반적으로 MIT 조건으로 받은 사본은 이후 라이선스가 바뀌어도 받은 시점의 조건을
유지하므로, AGPL을 근거로 한 요구가 어느 시점의 코드에 대한 것인지가 중요해진다.
README도 이 공지가 UI, UX, 문구에 관한 것이며
`src/`를 붙여 넣었다는 법원의 판단이 아니라고 밝힌다.

### UI 유사성 주장은 캡처 비교에 기대고 있다

README의 “이것은 우연이 아니다” 절은 LobeHub, PixTV,
Mixel의 화면을 나란히 놓고 표정 칩, 파라미터·레이어·물리 탭,
“슬라이더를 두 번 눌러 초기화” 문구, 60 FPS 표시가 같다고 주장한다.
그중 PixTV 쪽은 겹치는 부분이 구체적이다.
PixTV 페이지에는 같은 탭 이름과 “Double-click a slider to reset it” 문구,
기본값 smoothing 0.35, head gain 1.15,
expression gain 1.15가 있고,[^pixtv] 라이브 데모의 기본값도 같다.
다만 표정 칩과 파라미터·레이어·물리 구성은
Live2D류 도구에서 널리 쓰이는 배치일 수 있다.
README는 이 구성이 LangCore의 독자 설계라고
주장하지만, 비교 대상은 뒤에 나온 세 곳의 제품뿐이다.
먼저 나온 다른 Live2D 도구와의 비교는 실려 있지 않다.
LobeHub의 README는 얼굴 추적, 오디오 입 모양 동기화, 메시 편집기가 없고
Cubism 형식을 쓰지 않는다고 스스로 적어 기능 범위가 다르다.[^lobehub-readme]
공개 저장소의 README에 상업 서비스를 이름으로 지목한 공지를 넣는
방식은 협의가 끝나기 전에 평가를 먼저 내놓는다.
이슈 1은 12월 10일에 열려 아직 댓글이 없다.[^lobehub-issue]

### “상업 수준” 작업 흐름과 비상업 자산 조건이 같은 저장소에 있다

SKILL.md의 설명은 이 작업 흐름을 “commercial-grade”라고 부른다.[^skill]
반면 캐릭터 파트와 리그 설정은 비상업·변경 금지 조건(CC BY-NC-ND 4.0)이고
상업 사용에는 서면 허가가 필요하다.[^assets-license]
창작 공방은 사용자가 같은 작업 흐름으로 만든 새 캐릭터를 올리게 하고,
올리는 아트도 같은 조건을 요구한다.
코드를 상업에 쓰려면 AGPL을 지키거나 상용 라이선스를 받아야 하고,
아트는 서면 허가가 있어야 상업에 쓸 수 있다.
기능을 쓰려는 사람은 코드, 샘플 캐릭터,
직접 만든 캐릭터에 각각 다른 조건이 걸린다는 점을 따로 읽어야 한다.

### 숫자와 서술이 문서마다 조금씩 다르다

입 파트는 README가 6겹이라고 쓰고
SKILL.md의 1단계 설명은 5겹이라고 쓴다.[^skill]
SKILL.md는 Nano Banana 3 분해를 `image-generator` 하위 에이전트로 하거나,
할당량이 모자라면 Google AI Studio의
`gemini-3-pro-image-preview`로 하라고 안내한다.[^skill]
Google 문서가 밝히는 Nano Banana 3의 모델 ID는
`gemini-nano-banana-3`이어서 두 이름은 서로 다르다.[^aistudio]
스킬이 가리키는 모델이 실제로 같은 결과를 내는지는 문서만으로 알 수 없다.
“100% 로컬”이라는 표현은 얼굴 추적에 대한 것이고, 캐릭터를 만드는
분해 단계는 외부 이미지 모델 서비스를 거친다는 점이 문서에 함께 놓여 있다.

## 인사이트

### 파트 분해가 한 번에 끝나지 않는다는 점이 작업 흐름의 모양을 정한다

Google AI Studio 문서는 Nano Banana 3의 layer 분해를 한 번의
요청에서 전체 캔버스 크기의 래스터 layer 3–6개로 설명한다.[^aistudio]
이 프로젝트의 47개 파트는 그 한 번의 한도를 훨씬 넘는다.
그래서 작업 흐름은 파트를 여러 장의 시트로 나눠 요청하고, 각 시트의
알파와 경계를 검사하고, 추출 스크립트로 합치는 형태로 짜인 것으로 보인다.
이미지 모델의 기능 한도가 파이프라인의 구조,
곧 시트 분할과 검사 단계를 결정한 셈이다.
모델이 한 번에 나누는 layer 수가 늘면 이 단계들은 줄어들 수 있다.

### 늦게 붙인 라이선스는 이미 퍼진 사본에 소급되지 않는다

이 저장소는 첫 4시간 20분 동안 라이선스 파일이 없었고,
그다음 9시간가량 MIT였으며, 이후 AGPL로 바뀌었다.
저장소는 생성 뒤 하루 반이 지나기 전에 별 1,466개와 포크 134개를 가졌다.
빠르게 퍼지는 저장소에서는 라이선스를 정하는
시점이 곧 누가 어떤 조건으로 코드를 받았는지를 정한다.
뒤늦게 조건을 강화해 상업 복제를 막으려면 그 이전 사본의 조건이 걸림돌이 된다.
처음 커밋에서 라이선스를 정하는 것이 가장 단순한 방어이고,
이는 도입하는 쪽에도 어느 시점의 커밋을 쓰는지가 의미를 가진다는 뜻이다.

### 에이전트를 사용자로 삼는 저장소가 늘어난다

이 저장소의 사용자는 사람이면서 에이전트다.
스킬 문서와 공방 참여 안내, README의 에이전트 항목이 에이전트가 읽도록 쓰여
있고, 이슈 54는 에이전트가 직접 캐릭터를 구동하게 하자는 제안이다.[^issue54]
문서가 에이전트를 독자로 삼으면 문서 안의 지시문도 에이전트에게 읽힌다.
이 저장소의 스킬은 공방에 올릴 글을 제안하되 사용자가
요청할 때만 올리라고 스스로 제한한다.[^skill]
에이전트가 읽는 문서에는 외부 행동을 제한하는
문장을 함께 두는 편이 안전하다는 사례다.

---

[^skill]: Misakago, [Nano Banana 3 → Commercial Web Live2D Studio Workflow](https://github.com/Misakago/langcore-live2d-studio/blob/main/.agents/skills/nb3-live2d-studio/SKILL.md)

[^contributing]: Misakago, [Contributing · 贡献指南](https://github.com/Misakago/langcore-live2d-studio/blob/main/.github/CONTRIBUTING.md)

[^assets-license]: Misakago, [Assets & Media License / 美术与模型资产协议](https://github.com/Misakago/langcore-live2d-studio/blob/main/docs/ASSETS_LICENSE.md)

[^referral-commit]: Misakago/langcore-live2d-studio, [feat: show brand referral guide on every page visit](https://github.com/Misakago/langcore-live2d-studio/commit/fa9390d), 2026-12-09

[^trending-commit]: Misakago/langcore-live2d-studio, [chore: optimize repo for GitHub Trending (badges, visual README, MIT license, linguist TypeScript & mobile header fix)](https://github.com/Misakago/langcore-live2d-studio/commit/b36f71f), 2026-12-09

[^license-commit]: Misakago/langcore-live2d-studio, [chore(license): switch code to AGPL-3.0 and isolate art assets under CC BY-NC-ND 4.0](https://github.com/Misakago/langcore-live2d-studio/commit/5606bbb), 2026-12-10

[^lobehub-readme]: lobehub, [lobehub/lobehub-live2d-studio](https://github.com/lobehub/lobehub-live2d-studio), 2026-12-09

[^lobehub-notice]: lobehub, [NOTICE](https://github.com/lobehub/lobehub-live2d-studio/blob/main/NOTICE.md)

[^lobehub-issue]: Misakago, [Friendly note: Studio UI resemblance and a NOTICE correction](https://github.com/lobehub/lobehub-live2d-studio/issues/1), 2026-12-10

[^pixtv]: PixTV, [AI Live2D Generator: Turn an Image into a Live2D Model | PixTV](https://www.pixtv.ai/ai-live-2d)

[^aistudio]: Google AI Studio, [Gemini Nano Banana 3](https://aistudio.google.com/docs/models/gemini-nano-banana-3), 2026-12

[^issue54]: 2217173240, [[Feature]: Support AI Agents as the Live2D “Nakanohito” (Neuro-sama-style autonomous driver)](https://github.com/Misakago/langcore-live2d-studio/issues/54)
