# Nano Banana 3

원문: [Nano Banana 3 brings precise creative control to your images](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)

HN 토론: <https://news.ycombinator.com/item?id=50810966> (1294점, 585개 댓글)

GN 토론: <https://news.hada.io/topic?id=38617>

## 요약

Google DeepMind의 Bea Alessio와 Nicole Segaran이
2026년 12월 8일 Nano Banana 3를 소개했다.
Google은 이를 자사의 “가장 정확한 이미지 모델”이라 부르며,
지난 1년간 사용자 피드백의 상위 항목, 곧 더 세밀한 제어와 투명 배경과
안정적인 캐릭터 일관성과 여러 차례 이어지는 편집을 직접 겨냥했다고 설명한다.

새 기능의 중심은 이미지 안의 개체를 따로 다루는 능력이다.
탭이나 낙서나 글로 지정한 개체의 픽셀 경계를
분리해 그 개체만 고치고 나머지 장면은 그대로 둔다.
평평한 이미지를 배경, 개체, 텍스트 레이어로 나누고,
각 레이어 뒤에 가려져 있던 부분을 채워 준다.
개체 색을 16진수 색상 코드로 바꾸고, 글꼴 이름을 불러 텍스트 모양을 바꾸며,
스티커와 아이콘용 투명 배경도 만든다.
API나 Google Flow에서 SVG 출력을 요청하면 편집 가능한 텍스트와,
그림자가 움직이고 라벨이 곡면에 맞고 물 위 반사가 배경에
반응하는 장면 인식 효과가 담긴 레이어 파일을 받는다.

개선 항목으로는 여러 차례 편집해도 구도가 유지되는 일관성, 장면 사이에서
인물과 제품이 알아볼 만하게 이어지는 일관성, 또렷한 텍스트 렌더링과
이미지 안 문구 번역, 기본 1K와 2K 출력에서 4K와 8K까지의 확대가 꼽힌다.
여러 참고 이미지로 한 디자인 시스템 안의 스타일을 유지하고,
Gemini의 실세계 지식과 웹 검색에 기대어 실제 대상을 더 정확하게 그린다고 한다.

배포는 같은 날 전 세계에서 시작했다.
일반 사용자는 Gemini 앱, Google 검색, Gemini Notebook에서, 창작자는
Google Flow와 Adobe, Comfy, Figma Weave, Unreal Engine 연동에서, 개발자는
Google Antigravity와 Gemini API 유료 등급과 Google AI Studio에서 쓸 수 있다.
기업용으로는 Gemini for business와 일부 Workspace 구독, Google Ads에 들어간다.
생성하거나 편집한 모든 이미지에는 눈에 보이지 않는 SynthID 워터마크와
C2PA Content Credentials가 붙고, 출처와 편집 이력은 Gemini 앱과
Google 검색과 Chrome의 Gemini, SynthID Detector에서 확인한다.

## 분석

### 생성에서 편집으로 옮긴 초점

글이 스스로 내세우는 결론은 마지막 문장에 있다.
Nano Banana 3가 이미지 생성을 “진짜 편집 작업 흐름”으로 바꾼다는 것이다.
앞선 세대가 프롬프트 한 번으로 그림 한 장을 만드는 도구였다면,
이번 모델은 만든 결과를 부품 단위로 다시 만지는 도구를 지향한다.

이 방향은 사용자가 한 장의 결과에 만족하지 않고
고치는 데 시간을 쓴다는 관찰에서 나온다.
글이 예로 드는 작업은 포스터 제목 교체, 제품 이동에 따른 조명 변화, 정확한 색
코드 지정, 투명 배경 로고 내보내기이고, 모두 이미 있는 결과물을 다듬는 일이다.

### 레이어와 벡터라는 출력 형식

중요한 변화는 출력의 형식이다.
평평한 비트맵 대신 레이어와 SVG를 내놓으면
결과가 디자인 도구의 작업 파일이 된다.
Adobe와 Figma Weave, Comfy,
Unreal Engine 연동이 처음부터 함께 나오는 이유가 여기에 있다.
모델이 디자이너의 작업대 안으로 들어가고,
모델의 출력이 그 작업대가 이미 다루는 형식을 따르는 구조다.

### 출처 표시를 기본으로 둔 배포

SynthID와 C2PA가 모든 출력에 기본으로 붙는다는 서술은 편집 기능과 짝을 이룬다.
편집이 정교해질수록 어디까지가 원본이고 어디부터가 변형인지가 중요해지고,
편집 이력을 담는 C2PA가 그 질문에 대한 답으로 제시된다.

### Gemini 앱의 새 이미지 경험

Google은 같은 날 Gemini 앱의 이미지 화면도 새로 열었다.[^gemini-app-blog]
갤러리에서 템플릿이나 스타일을 골라 시작할 수 있고, 한 번의 프롬프트로 최대 네
장(AI Pro와 Ultra는 열 장)을 만들어 구도를 견줄 수 있다.[^gemini-app-blog]
참고 이미지를 올리거나 색과 글꼴을 저장해 스타일을 만들고,
프롬프트에서 @로 불러 쓴다.[^gemini-app-blog]
스타일은 공유할 수 있고 일부는 작가와 함께 만들었다.[^gemini-app-blog]
몰입형 편집기는 이미지 속 개체를 알아보고 골라서 바꾸고
크기를 조정하고 지우게 해 준다.[^gemini-app-blog]
이 경험은 gemini.google.com/images에서 열리고 18세 이상 모든 Gemini 사용자가
쓸 수 있으며, 한도는 구독 등급에 따라 다르다.[^gemini-app-blog]

### 개발자용 사양

모델 ID는 `gemini-nano-banana-3`이고
안정(stable) 버전 하나만 있다.[^aistudio-doc]
입력은 텍스트, 이미지, 영상이고 출력은 이미지와 텍스트다.
입력 토큰 한도는 131,072개, 출력 토큰 한도는 65,536개다.[^aistudio-doc]
출력 해상도는 기본 1K에 2K, 4K, 8K이며
`generateContent`와 Interactions API로 받는다.[^aistudio-doc]
사고 수준(thinking level)은 `minimal`,
`medium`(기본), `high` 셋이다.[^aistudio-doc]

| 기능                | 내용                                                                               | 요청 방법 (`generateContent`)                                   |
| ------------------- | ---------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 투명 배경           | RGBA PNG 생성과 알파를 보존하는 편집                                               | `imageConfig.background`에 `auto`, `opaque`, `transparent` 지정 |
| 레이어 분해         | 한 번의 요청으로 전체 캔버스 크기의 래스터 레이어 3–6개                            | —                                                               |
| object segmentation | 단일·다중 개체와 시각 표시로 고른 개체를 투명 배경에 오려 냄                       | —                                                               |
| 조밀 시각 인식      | 픽셀에 맞춘 RGB 맵, 조밀 인스턴스 분할, 조절 가능한 단안 미터법 깊이, 3D 표면 법선 | —                                                               |
| 화질 개선           | 구도와 화면비를 지킨 채 2K, 4K, 8K로 확대                                          | `imageConfig.task`를 `UPSCALE`로 지정                           |
| 레이어 나눈 SVG     | 살아 있는 `<text>`와 `<g>` 묶음을 가진 `image/svg+xml`과 평면 PNG 미리보기         | `imageConfig.task`를 `SVG_LAYERING`으로 지정                    |
| 하드 마스크 편집    | 이진 PNG 마스크로 마스크 밖 픽셀을 그대로 보존                                     | `reference_type`을 `BASE_IMAGE`와 `MASK`로 지정                 |
| grounding           | Google 웹 검색과 이미지 검색에 근거를 둠                                           | —                                                               |

Interactions API에서는 같은 기능을 `response_format.background`,
`task: "upscale"`, `task: "svg_layering"` 같은 이름으로 부른다.[^aistudio-doc]
지원하지 않는 항목은 오디오 생성, 코드 실행, context caching,
file search, 함수 호출, Google Maps grounding, Live API,
구조화된 출력, URL context, Flex와 Priority 추론이다.[^aistudio-doc]
무료 등급은 없다.[^aistudio-doc]
블로그가 말한 투명 배경과 레이어 분리가
개발자 쪽에서는 요청 옵션 하나로 열린다는 점이 특징이다.
반대로 함수 호출과 구조화된 출력이 빠져 있어서,
이 모델을 에이전트 도구 호출 흐름 안에서 직접 부르는 방식은 막혀 있다.

### Google Cloud 쪽 사양과 과금

Google Cloud 문서는 이 모델을 정식 출시(GA) 단계로 올렸고
`global` 위치에서만 제공한다.[^cloud-model]
지역·다중 지역 엔드포인트는 404를 돌려준다.[^cloud-guide]
화면비 프리셋은 `1:1`부터 `8:1`까지 14개이고,
프리셋에 없는 1:8–8:1 사이 비율은 프롬프트로 요청한다.[^cloud-model]
픽셀 크기를 직접 지정하는 값은 약 512×512에서 약 2048×2048까지만
허용하고 `aspectRatio`와 함께 쓸 수 없다.[^cloud-model]
참조 이미지는 프롬프트당 14장까지 넣을 수 있다.[^cloud-guide]
`temperature`, `topP`, `topK`, `seed`,
`logprobs`를 보내면 HTTP 400이 돌아온다.[^cloud-guide]
출시 시점에 데이터 거주(data residency)와 CMEK는 지원하지 않는다.[^cloud-model]

기능별 조건은 다음과 같다.[^cloud-guide]

| 기능             | 조건                                                                             |
| ---------------- | -------------------------------------------------------------------------------- |
| 투명 PNG         | `imageConfig.background`를 `TRANSPARENT`로 하고 PNG로 출력                       |
| 레이어 분해      | 투명 PNG 작업 흐름을 쓰고, 사고 수준은 `HIGH`가 필요                             |
| 레이어 나눈 SVG  | `imageConfig.task`를 `SVG_LAYERING`으로 지정. 기본 2K이고 내장 래스터는 2K까지   |
| 하드 마스크 편집 | `BASE_IMAGE`와 이진 PNG `MASK`. 2K까지                                           |
| 화질 개선        | `imageConfig.task`를 `UPSCALE`로 지정. 사고 수준은 받지만 무시하고 사고 토큰은 0 |

8K 출력은 Cloud Storage로 직접 내보내거나 제한 시간 300초 이상의
`streamGenerateContent`로 받아야 한다.[^cloud-guide]
과금에서는 레이어 분해가 레이어마다 이미지 한 장으로 계산되고,
화질 개선은 사고 토큰 없이 렌더링한 등급 값으로 계산되며,
레이어 나눈 SVG의 미리보기 PNG는 무료다.[^cloud-model]
출력 토큰 한도는 이전 모델의 32,768개에서 65,536개로 늘었고, 기본 사고
수준은 `HIGH`가 아니라 `MEDIUM`이며 사고 요약은 꺼져 있다.[^cloud-guide]

### 공식 가격표

| 항목                        | 표준    | 배치    |
| --------------------------- | ------- | ------- |
| 입력 100만 토큰             | $1.50   | $0.75   |
| 텍스트·사고 출력 100만 토큰 | $7.50   | $3.75   |
| 이미지 출력 100만 토큰      | $30.00  | $15.00  |
| 1K (1024×1024, 1,120토큰)   | $0.0336 | $0.0168 |
| 2K (2048×2048, 1,680토큰)   | $0.0504 | $0.0252 |
| 4K (4096×4096, 3,780토큰)   | $0.113  | $0.0567 |
| 8K (8192×8192, 11,340토큰)  | $0.3402 | $0.1701 |

위 값은 Google AI Studio 문서의 가격표다.[^aistudio-doc]
8K는 4K의 세 배 토큰이라 값도 세 배이고,
배치는 모든 항목이 표준의 절반이다.[^aistudio-doc]
SVG 출력도 같은 요율이다.[^aistudio-doc]
검색 grounding은 월 5,000건까지 무료이고(Gemini 3 이후 모델이 함께 쓴다),
이후 1,000건당 14달러이며 하루 1,500건 상한이 있다.[^aistudio-doc]
SiliconANGLE는 입력 100만 토큰 1.50달러와 출력 100만 토큰 30달러가
이전 모델과 같다는 Google의 설명을 전했다.[^siliconangle]
OpenRouter에는 같은 모델이 올라와 있고
1K 한 장이 약 0.04달러로 표시된다는 보고가 있다.[^minimaxir]

### 질감 비교에서 나온 차이

seizethecheese의 비교 앱에는 이미지 선호 투표와 함께 이유를 짚는 댓글이 달렸다.
여러 사람이 가리킨 차이는 배경이다.
Wyverald는 2.1이 배경 흐림이 더 많고 3은 배경이 전경만큼 또렷하다고
썼고,[^Wyverald] bibstha도 2.1의 얕은 피사계 심도 때문에
두 모델을 구별할 수 있다고 했다.[^bibstha]
memjay는 3이 색이 더 차분하고 자연스럽고 카메라 위치와 인물 위치가
덜 연출된 느낌이라 평범한 휴대전화로 찍은 사진 같다고 했다.[^memjay]
mazswojejzony는 채도가 낮은 쪽이 3이라고 짚었다.[^mazswojejzony]
jordan_gibbs는 3을 일관되게 고르기가 어렵고 이제 스타일이
품질보다 선호에 더 크게 작용한다고 했다.[^jordan_gibbs]

minimaxir는 Nano Banana 1과 Pro를 길게 시험한 사람으로서 이후 모델들에서는
“AI slop 미감”에서 벗어나게 할 수 없었는데 3은 같은 시험에서 훨씬 사실적이고
slop 느낌이 없으며 Pro보다 낫다고 썼다.[^minimaxir]
그는 AI 연구소들이 RLHF와 쌍대 ELO 신호에 과적합하고 있다고 보는데,
중앙값 사용자의 취향이 낮으면 그 신호가 소용없다는 논리다.[^minimaxir]
반대로 vunderba는 자신의 비교 사이트에서 Pro가 15개 시험 중 10개를 통과했다며
3도 이전 세대와 같은 시험에서 실패할 것으로 예상했다.[^vunderba]
세 갈래 증언을 합치면 3의 개선은 정확성보다 사진 같은
질감과 배경 처리에서 먼저 드러난다.

### 경쟁 모델과의 비교 보고

jjcm은 UI 디자인 도구에 이 모델을 붙여 시험한 결과가
gpt-image-2.6보다 낫고 2.5보다도 나을 수 있다고 썼다.[^jjcm]
평균 지연은 약 15초로, 같은 달 gpt-image의 평균 39초보다 빠르다.[^jjcm]
평면 색이 평면으로 나오고 gpt-image 특유의
“과하게 구운” 질감이 없다는 평가도 있다.[^jjcm]
반면 JayeshBhade는 인물 사진에서 얼굴 일관성은
GPT 이미지 모델이 더 낫다고 했다.[^JayeshBhade]
jjcm은 크기 지정 방식에는 불만이 있다.
“4K”는 긴 변이 4,000픽셀이라는 뜻이 아니라 약 1,600만 화소를 뜻해서
1:8 화면비로 4K를 요청하면 1408×11264 출력이 나온다는 것이다.[^jjcm]
픽셀 크기를 직접 지정하게 해 달라는 요청이다.[^jjcm]
공식 문서와 맞춰 보면 이 불만은 사실에 맞다.
문서는 4K를 4096×4096에 해당하는 면적(출력 3,780토큰)의 등급으로 매기고,
픽셀 크기를 직접 지정하는 방식은 2048×2048 안쪽만 허용한다.[^cloud-model]
1408×11264는 약 1,586만 화소로 4096×4096(약 1,678만 화소)과
비슷한 면적이어서 보고된 출력과 문서가 일치한다.

## 비평

### 가려진 부분을 채운다는 서술은 추측을 사실처럼 쓴다

글은 레이어 분리 기능을 설명하며
모델이 각 개체 뒤에 “가려져 있던 것을 채운다”고 쓴다.
HN에서 rafram은 이 문구가 위험하다고 지적했다.[^rafram]
모델이 알아내는 것이 아니라 가려졌을 법한 모습을 추측해 그린다는 뜻이다.
복원처럼 들리는 표현은, 가려진 부분이 실제로
어땠는지가 중요한 용도에서 오해를 낳는다.

### 개선의 크기를 보여 주는 수치가 글에 없다

글의 개선 주장은 대부분 “더 정확하다”,
“더 일관적이다” 같은 서술이고 평가 수치나 이전 모델과의 정량 비교가 없다.
이를 대신한 것이 사용자의 자체 측정이다.
seizethecheese가 만든 두 모델 비교 투표 앱에서 7천 표가 쌓인 시점에 새 모델이
60% 안팎의 선택을 받았다는 보고가 있다.[^seizethecheese]
이 값은 HN 방문자가 고른 선호이고 프롬프트도
무작위 동물과 행동 조합이라서, 글이 강조한 편집 기능을 재지는 않는다.
오히려 같은 댓글은 새 모델이 지게 되는 사례가 많다는 점도 전한다.

### 오래된 약점은 그대로 남아 있다는 보고

AM1010101은 가장 흔한 선박 매듭을 그려 달라는
요청에서 여전히 실패한다고 올렸다.[^AM1010101]
복잡한 구조를 정확히 그리는 일은 이 모델 계열에서 계속 어려운 영역으로 보인다.
반대로 scottlamb은 이전 모델이 차량 충돌 장면만 낳던 지퍼 합류 도해 프롬프트에서
이번에는 의미가 통하는 그림을 얻었다고 적었다.[^scottlamb]
경험이 갈리는 만큼, 글의 “정확성” 서사는 작업 종류에 따라 다르게 읽어야 한다.

### 제공 범위와 한도에 대한 엇갈린 설명

배포 대상은 첫인상과 달리 서로 어긋나지 않는다.
SiliconANGLE는 AI Pro와 Ultra 구독자에게 출시한다고 적으면서 같은 기사에서
무료·Plus 사용자도 프롬프트당 네 장까지 받는다고 전한다.[^siliconangle]
무료 사용자가 쓸 수 있다면 구독자 한정이 아니므로,
구독 등급 서술은 열 장까지 만드는 더 높은 한도를 가리키는 것으로 읽힌다.
이는 Gemini 앱 글의 설명, 곧 18세 이상 모든 사용자에게 열려 있고
한도가 구독 등급에 따라 다르다는 내용과 맞는다.[^gemini-app-blog]
Google 글이 Gemini 앱, 검색,
Gemini Notebook을 모두에게 열었다고 쓴 것과도 같은 이야기다.
등급별 한도 수치는 어느 글에도 나오지 않으니 체감은 사용 경로에 따라 갈린다.
EugeneOZ는 Pro 구독의 Antigravity에서 Nano Banana 3 한도가
5시간에 3장이라는 안내를 받았다고 올렸다.[^EugeneOZ]
출시 직후에는 evandena가 사용 화면에 여전히 “2.1로 생성 중”이라고
뜬다고 적어 단계적 적용 중임을 보였다.[^evandena]

### 새 모델이라기보다 도구를 입힌 것이라는 시각

ComfyUI로 매일 일하는 northernsausage는 이번 발표가 이미지 품질을
끌어올렸다기보다 사용자가 쓰는 도구 쪽으로 간 것으로 보인다고 썼다.
레이어 시스템과 프롬프트 기반 격리·보존 기능은 매번 생성 출력이라는
한계가 있어 필요할 때 훨씬 정밀하게 통제되는 Photoshop을 대신하기 어렵고,
Banana Pro에 도구를 입힌 것에 가깝다는 평가다.[^northernsausage]
KolmogorovComp도 레이어 분리는 훌륭하지만
인페인팅(inpainting)은 ComfyUI와 오픈 웨이트 모델로 수년 전부터 되는 일이고
나머지 개선은 모델보다 하네스(harness)와 UI에 가깝다고 봤다.[^KolmogorovComp]
satvikpendem은 중국 오픈 모델은 매우 구체적인 포즈와
LoRA로 작업 흐름을 짤 수 있고 워터마크도 없다고 비교했다.[^satvikpendem]
이 시각은 글이 “생성에서 편집으로”라고 내세운 방향 자체를 부정하지는 않고,
편집의 정밀도와 재현성에서는 아직 기존 도구가 앞선다고 지적한다.

### 신뢰 문제는 워터마크가 풀지 못한다

suddenlybananas는 이런 모델이 이미지를 믿을 수 있는
정도를 더 갉아먹는다고 한탄했다.[^suddenlybananas]
SynthID와 C2PA는 이를 줄이려는 장치이지만, 이 표시를 확인하는 곳이
Google 계열 앱과 검색에 한정되어 있다는 점은 글에서 해결되지 않은 부분이다.

## 인사이트

### 편집 가능한 출력이 재현성 논쟁에 다른 답을 준다

aizk은 이미지 생성이 이만큼 좋아졌어도 Blender의 파이썬이나 SVG,
JS로 그리는 방식이 여전히 좋다고 했다.
결과가 코드로 남아 재현 가능하기 때문이다.[^aizk]
Nano Banana 3의 SVG 출력은 이 두 방식 사이의 중간 지점에 선다.
모델이 만들되 결과는 편집 가능한 구조를
가진 파일이라 사람이 손봐서 고정할 수 있다.
앞으로 이미지 모델의 경쟁은 그림이 얼마나 좋으냐에서
출력이 얼마나 다룰 수 있는 구조이냐로 옮겨 갈 수 있다.

### 가격 동결이 8K에서만 값을 매긴다

beernet이 정리한 API 가격표에 따르면 Nano Banana 3는 4K까지 2.1과 같은 값이고,
8K 한 장만 0.3402달러로 새로 붙었다.[^beernet]
기존 해상도에서 값을 올리지 않고 새 기능을 얹은 뒤,
가장 비싼 해상도를 새 수익 구간으로 삼은 구조다.
레이어 분리와 투명 배경 같은 새 기능이 별도 요금이 아니라 같은 호출에
들어간다면, 편집 도구 업체가 모델을 직접 호출하는 것이 더 싸질 수 있다.

### 신뢰할 수 있는 이미지의 기준이 편집 이력으로 이동한다

글이 모든 출력에 C2PA를 붙이는 것은 진짜 사진과 가짜 사진의
구분을 포기하고 이력의 구분으로 옮기는 선택이다.
이미지가 만들어졌느냐가 아니라 누가 어떻게 고쳤느냐가 신뢰의 단위가 된다.
이 기준이 효과를 내려면 이력을 지우거나 새로 그려서
우회하는 경로가 막혀야 하고, 이력을 읽어 주는 도구가 널리 퍼져야 한다.
현재 글이 제시한 확인 경로가 자사 제품에 몰려 있어서,
표준이 외부 도구로 번지는지가 관건이다.

carterschonwald는 SynthID 같은 표시가 얼마나 견고한지 의문을 제기했다.
물리 기반 필름 그레인을 후처리로 입히기만 해도
스테가노그래피가 지워질 수 있다는 것이다.[^carterschonwald]
출처를 찾는 길도 불편하다.
skybrian은 Gemini에 “Nano Banana 3를 어떻게 쓰나”를 물었더니 그런 모델은
없다는 답이 돌아왔고, 어떤 모델이 만들었는지는 ‘생각 과정 보기’ 끝의
메뉴에서야 찾을 수 있었으며 EXIF에는 들어 있지 않다고 불평했다.[^skybrian]

### 반복 작업이 많은 디자인 업무가 먼저 영향을 받는다

raindropm은 사내 디자인팀이 맡던 광고 이미지의 규격 변환을 예로 들었다.
작은 글씨와 요소가 빽빽한 아시아식 광고 레이아웃은 한 건에 15분씩 걸렸는데,
Nano Banana 3는 이를 눈 깜짝할 사이에 거의 완벽하게 바꾸고
레이아웃이 지나치게 달라질 때만 작은 환각이 남는다는 증언이다.[^raindropm]
segfaultex는 그래픽 디자이너 지인들의 반응이 이 스레드와 다르다며
통째로 만드는 생성이 표준이 될지는 확신하지 못하지만
수정은 어디에나 퍼질 것이라고 했다.[^segfaultex]
게임·인터페이스 자산을 만드는 사람에게는 8K 사실 사진 시연보다 배경 제거 고생
없이 깨끗하게 분리된 이미지가 더 쓸모 있다는 의견도 있다.[^hizlikovboy27]
세 증언은 영향이 새 그림을 그리는 일보다 기존 그림을 변형하고
분리하는 반복 업무에서 먼저 나타난다는 점에서 겹친다.

### 투명 배경이 웹과 게임 자산 제작으로 이어진다

modeless는 모든 이미지 모델에서 가장 큰 불만이 알파 채널이었다며
투명 배경을 반겼다.[^modeless]
Google 직원이라고 밝힌 ftj는 동료가 투명 이미지 생성과 웹의
시차 스크롤을 합친 skill을 만들어 예전 프런트엔드 개발자 시절에는
몇 달이 걸렸을 사이트를 만들었다고 소개했다.[^ftj]
같은 스레드에서 dlcarrier는 배터리를 먹으면서
쓰기 어려운 페이지 유행을 쉽게 만들지 말아 달라고 했고,[^dlcarrier]
Hendrikto는 스크롤을 가로채는 효과를 싫어한다고 했다.[^Hendrikto]
기술이 만들 수 있게 해 주는 것과 사용자가
반기는 것은 다르다는 점이 이 대화에 드러난다.

---

[^rafram]: <https://news.ycombinator.com/item?id=50811146>

[^seizethecheese]: <https://news.ycombinator.com/item?id=50812110>

[^AM1010101]: <https://news.ycombinator.com/item?id=50812346>

[^scottlamb]: <https://news.ycombinator.com/item?id=50811205>

[^suddenlybananas]: <https://news.ycombinator.com/item?id=50811088>

[^aizk]: <https://news.ycombinator.com/item?id=50811215>

[^beernet]: <https://news.ycombinator.com/item?id=50811533>

[^gemini-app-blog]: Google, [Nano Banana 3 and a fresh new image experience in Gemini](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/), 2026-12-08

[^aistudio-doc]: Google AI Studio, [Gemini Nano Banana 3](https://aistudio.google.com/docs/models/gemini-nano-banana-3), 2026-12

[^siliconangle]: SiliconANGLE, [Google's Nano Banana 3 image model launches with more precise editing tools](https://siliconangle.com/2026/12/08/googles-nano-banana-3-launches-with-more-precise-editing-tools/), 2026-12-08

[^minimaxir]: <https://news.ycombinator.com/item?id=50811960>

[^Wyverald]: <https://news.ycombinator.com/item?id=50812347>

[^bibstha]: <https://news.ycombinator.com/item?id=50812402>

[^memjay]: <https://news.ycombinator.com/item?id=50812992>

[^mazswojejzony]: <https://news.ycombinator.com/item?id=50813531>

[^jordan_gibbs]: <https://news.ycombinator.com/item?id=50813273>

[^vunderba]: <https://news.ycombinator.com/item?id=50811542>

[^jjcm]: <https://news.ycombinator.com/item?id=50811675>

[^JayeshBhade]: <https://news.ycombinator.com/item?id=50812064>

[^EugeneOZ]: <https://news.ycombinator.com/item?id=50819600>

[^evandena]: <https://news.ycombinator.com/item?id=50811101>

[^northernsausage]: <https://news.ycombinator.com/item?id=50821302>

[^KolmogorovComp]: <https://news.ycombinator.com/item?id=50816520>

[^satvikpendem]: <https://news.ycombinator.com/item?id=50811810>

[^carterschonwald]: <https://news.ycombinator.com/item?id=50823174>

[^skybrian]: <https://news.ycombinator.com/item?id=50813370>

[^raindropm]: <https://news.ycombinator.com/item?id=50818330>

[^segfaultex]: <https://news.ycombinator.com/item?id=50822664>

[^hizlikovboy27]: <https://news.ycombinator.com/item?id=50819448>

[^modeless]: <https://news.ycombinator.com/item?id=50812424>

[^ftj]: <https://news.ycombinator.com/item?id=50811996>

[^dlcarrier]: <https://news.ycombinator.com/item?id=50812415>

[^Hendrikto]: <https://news.ycombinator.com/item?id=50812428>

[^cloud-model]: Google Cloud, [Gemini Nano Banana 3](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3), 2026-12-08

[^cloud-guide]: Google Cloud, [Develop with Gemini Nano Banana 3](https://docs.cloud.google.com/gemini/platform/models/guides/gemini-nano-banana-3), 2026-12
