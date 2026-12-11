# Blender sculpting 스킬

<https://blender-skills.vercel.app/>

<https://github.com/arjun988/blender-skills>

<https://github.com/arjun988/blender-skills/blob/main/.claude/skills/sculpting/SKILL.md>

## 소개

arjun988의 blender-skills는 Cursor, Claude Code, Kiro,
Codex가 Blender 작업을 하도록 돕는 스킬 모음이다.
프로젝트 사이트와 README는 스킬 95개, 참조 파일 175개 이상,
워크플로 12개 이상을 소개하며 버전은 1.3.0, 라이선스는 MIT다.
저장소는 2026년 7월 5일에 만들어졌고 12월 10일에 마지막으로
갱신되었으며, 별 약 6,700개와 포크 605개를 받았다.
모든 스킬은 BlenderMCP 애드온을 거쳐 실행 중인
Blender에서 직접 동작한다고 설명한다.

이 문서가 다루는 `sculpting` 스킬은 그 가운데 제작(production) 범주의 하나다.
Dyntopo, 멀티레스(Multires), 브러시, 알파, 주름과 손상 표현으로
고주파 표면 디테일을 만드는 방법을 에이전트에게 알려 주고,
리토폴로지(retopology) 전에 필요한 작업이라고 위치를 정한다.
`SKILL.md`는 약 100줄이고 `references/brush-guide.md`가 설정 수치를 덧붙인다.
프로젝트 사이트는 이 모음의 효과에 대한 벤치마크나 측정 결과를
내놓지 않고 기능과 범위만 설명한다.

## 구성

### 메타데이터

머리말(frontmatter)에는 이름, 설명, 라이선스, 작성자,
버전(1.0.0), 영역(`blender`), 역할(`specialist`)이 있다.
`triggers`는 sculpt, dyntopo, multires, brush, wrinkle, damage,
organic detail, surface detail, alpha이고 `related-skills`는 retopology,
character-artist, creature-artist, blender-modeler다.
설명문은 “리토폴로지 전에 고주파 표면 디테일이
필요할 때 BlenderMCP를 거쳐 쓴다”는 사용 시점까지 적는다.

### 본문의 판단 틀

| 절                       | 내용                                                                                                                                                                            |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 조각할 때와 하지 않을 때 | 유기적 주름과 피부, 손상과 마모, 영웅 에셋의 미세 디테일은 조각하고, 하드서피스 패널 라인과 모듈러 키트와 로우폴리 스타일은 조각하지 않는다                                     |
| 워크플로                 | 베이스 메시, 멀티레스나 Dyntopo, 주요 형태, 이차 디테일, 삼차와 미세 디테일, 맵 베이크, 필요하면 리토폴로지                                                                     |
| 방식 선택                | 멀티레스는 통제된 디테일 단계와 베이크 흐름에, Dyntopo는 자유로운 탐색과 손상 작업에, Voxel Remesh는 조각 중 토폴로지를 초기화할 때. 기본값은 제작에 멀티레스, 탐색에만 Dyntopo |
| 브러시                   | Draw, Clay Strips, Crease, Grab, Inflate/Deflate, Scrape, Dam Standard, Layer의 용도                                                                                            |
| 디테일 순서              | 주요(Grab, Clay), 이차(Clay Strips, Crease), 삼차(Draw, 알파), 미세(알파, Dam Standard)                                                                                         |
| 손상과 마모              | 긁힘은 Dam Standard, 찍힘은 Inflate 음수와 스무스, 이가 빠진 모서리는 Scrape와 Crease                                                                                           |
| 성능                     | 관련 없는 오브젝트 숨기기, matcap, 필요한 부위만 서브디비전, 멀티레스를 베이크 후 줄이기                                                                                        |

### MCP 통합과 인계

MCP 통합 절은 다섯 단계다.
베이스 메시를 조각용 컬렉션에 복제하고, 멀티레스 모디파이어를 추가하며,
서브디비전 단계마다 폴리 수를 조회하고, 고해상도 메시를
베이크용으로 내보내며, 조각 메시와 게임용 메시를 분리해 둔다.
리토폴로지 인계 때는 최고 멀티레스 단계의 최종 조각,
리토폴로지 참고용으로 줄인 버전, 깨끗한 루프가 필요한 변형 부위 목록,
맵을 먼저 베이크하는 흐름이면 베이크된 맵을 넘겨야 한다고 적는다.

### 제약

해야 할 일은 깨끗한 베이스 메시에서 시작하기,
큰 디테일에서 작은 디테일로 작업하기, 파괴적 변경 전에 복제하기,
게임 에셋은 디테일 베이크하기, 카메라 거리에 맞는 디테일 수준 정하기다.
하지 말아야 할 일은 로우폴리 스타일 에셋 조각, 애니메이션되는 게임 캐릭터의
리토폴로지 생략, 메시 전체를 균일하게 6단계 이상 서브디바이드하기,
Dyntopo 메시를 최종 게임 에셋으로 두기, 레퍼런스 없는 조각이다.

## 분석

### 도구 사용법이 아니라 판단 규칙을 담았다

이 스킬은 브러시 사용법을 가르치는 튜토리얼이 아니다.
무엇을 조각하고 무엇을 모델링이나 베이크로 풀지,
멀티레스와 Dyntopo와 Voxel Remesh 중 무엇을 기본값으로 삼을지를 표로 정해 준다.
“기본값은 제작에 멀티레스, 탐색에만 Dyntopo”라는 한 줄이
에이전트가 방식을 고를 때 흔들리지 않게 하는 장치다.
선택지마다 “쓸 때”와 “피할 때”를 나란히 적는
형식은 에이전트가 조건에 맞춰 분기하기 쉽게 만든다.

### 앞뒤 단계와 맞물리게 설계되었다

README의 게임 캐릭터 파이프라인은 character-artist, sculpting,
retopology, uv-workflow, texture-workflow, rigging 순이다.
이 스킬의 인계 목록(최종 조각, 줄인 버전, 변형 부위,
베이크 맵)은 다음 단계인 retopology 스킬이 요구하는 입력과 이어지도록
짜여 있고, retopology 스킬도 sculpting을 관련 스킬로 가리킨다.
스킬 하나가 독립된 문서가 아니라 오케스트레이터(blender-director)가
이어 붙이는 부품이라는 점이 이 모음의 설계 의도다.

### 금지 조항이 가장 구체적이다

“MUST NOT” 목록은 에이전트가 저지르기 쉬운 실수를 직접 막는다.
균일한 6단계 이상 서브디비전, Dyntopo 결과물을 최종 에셋으로 쓰기, 애니메이션
캐릭터의 리토폴로지 생략 같은 항목은 Blender 작업의 흔한 사고를 대표한다.
긍정 지시보다 금지가 더 검증하기 쉬워서, 이 절이 스킬의 가장 믿을 만한 부분이다.

### MCP 단계는 관리 작업에 한정된다

MCP 통합의 다섯 단계는 복제,
모디파이어 추가, 폴리 수 조회, 내보내기, 메시 분리다.
브러시 스트로크를 실제로 그리는 단계는 어디에도 없다.
스킬이 에이전트에게 맡기는 일은 조각 행위가 아니라 조각 주변의
준비와 점검과 인계라는 분업이 문서에 드러난다.

## 비평

### 존재하지 않는 브러시 이름이 섞여 있다

스킬은 긁힘과 손상, 미세 디테일에 “Dam Standard”를 쓰라고 하고
`brush-guide.md`는 강도 0.3을 제시한다.
Dam Standard는 ZBrush의 브러시로, 예리하고
깊은 균열과 주름을 새기는 데 쓰인다고 소개된다.[^dam]
Blender 매뉴얼의 기본 제공 브러시 목록에는 Draw, Draw Sharp,
Clay, Clay Strips, Clay Thumb, Layer, Inflate/Deflate, Blob,
Crease Polish와 Crease Sharp 등이 있고 Dam Standard는 없다.[^brushes]
가장 가까운 것은 Draw Sharp와 Crease Sharp이다.
이 차이는 단순한 이름 문제가 아니다.
매뉴얼은 Draw Sharp가 Dyntopo가 켜진 상태에서 표면을 리메시하지 않는다는
한계를 적고 Dyntopo에서는 Crease가 낫다고 안내한다.[^drawsharp]
스킬은 손상 작업에 Dyntopo를 권하면서
정작 그 조합에 맞는 브러시를 알려 주지 못한다.
에이전트가 이 표를 믿고 “Dam Standard를 고르라”고
사용자에게 안내하면 사용자는 존재하지 않는 브러시를 찾게 된다.

### Blender에 이미 있는 기능을 애드온이 필요하다고 적었다

“Trim brushes (if addon available)”라는 줄은
트림 도구가 애드온이라는 전제에서 쓰였다.
Blender 5.3 매뉴얼의 스컬프트 도구 목록에는
Trim Gesture Tools가 기본 도구로 들어 있다.[^tools]
`Layer (if available)`도 기본 브러시 목록에 있다.[^brushes]
대상 버전의 매뉴얼과 맞춰 보지 않고 일반적인 3D 조각 지식을 옮겨 적은 흔적이다.

### 수치가 근거 없이 놓여 있다

`brush-guide.md`는 브러시별 강도 범위를 적고 “Dyntopo 디테일 크기 8~12는 주요,
4~6은 미세”, 멀티레스 단계 0~1은 주요 형태, 4 이상은 미세라고 한다.
Blender의 Dyntopo는 상대 디테일, 일정 디테일, 브러시 디테일, 수동 디테일 같은
방식에 따라 디테일 값이 픽셀이나 비율, Blender 단위의 약수로 달라진다.[^dyntopo]
방식을 말하지 않은 “8~12”는 어느 단위인지 알 수 없다.
멀티레스 단계별 용도도 모델의 해상도와 형태에 따라 다른 경험칙이어서
출처가 없는 규칙으로 읽어야 한다.

### 서브디비전 조언의 실행 방법이 비어 있다

성능 절은 필요한 부위(얼굴, 손)만 서브디바이드하라고
하고, 제약 절은 전체를 균일하게 6단계 이상 올리지 말라고 한다.
Blender의 멀티레스는 뷰포트, 스컬프트, 렌더 단계를
모디파이어 전체의 설정으로 두는 방식이다.[^multires]
부위별 서브디비전을 어떻게 멀티레스로 하는지,
아니면 다른 방식(Dyntopo의 부분 적용 등)을 뜻하는지는 설명이 없다.

### 규모의 신호와 내용의 깊이는 다르다

저장소의 소개 문구는 스킬이 94개라고 하고 README는 95개라고
하며, 커밋은 18개이고 릴리스는 올라 있지 않다.
5개월 만에 별 6,700개를 받은 것은 이 접근에 대한 관심이 크다는 뜻이지만,
스킬 하나하나가 대상 Blender 버전에서 시험되었다는 뜻은 아니다.
같은 주제의 다른 모음인 [Blender Agent Skills](blender-skills.md)가
모든 스크립트를 실제 Blender에서 시험했다고 밝히는 것과 대비된다.
이 스킬의 `SKILL.md`에는 시험이나 대상 버전을 밝힌 부분이 없다.

## 인사이트

### 좋은 스킬은 판단 표와 금지 목록으로 이루어진다

이 문서에서 배울 점은 형식이다.
선택지마다 쓸 때와 피할 때를 나란히 적고,
기본값을 한 줄로 못 박으며, 이전 단계에서 받을 것과 다음 단계로 넘길 것을
목록으로 만들고, 하지 말아야 할 일을 따로 모았다.
이 형식은 모델이 상황에 맞는 항목을 찾아 적용하기 쉽고 사람이 검토하기도 쉽다.
다만 형식이 내용의 정확성을 보증하지 않는다는 점이 같은 문서에서 드러난다.

### 대상 소프트웨어의 용어와 어긋나면 에이전트가 존재하지 않는 것을 지시한다

사람이 읽는 튜토리얼에서는 ZBrush 브러시 이름이 섞여도 독자가 가려서 읽는다.
스킬은 에이전트가 그대로 사용자에게 옮기거나 도구 호출의 근거로 쓰는 문서여서
용어 한 개의 오류가 존재하지 않는 도구를 찾게 하는 실패로 이어진다.
스킬을 쓰는 쪽은 대상 버전의 매뉴얼과 브러시,
모디파이어 이름을 한 번 대조하는 절차를 갖춰야 하고,
스킬을 만드는 쪽은 매뉴얼의 이름을 그대로 쓰는 편이 안전하다.

### 조각은 사람의 손이 있어야 하는 일이고 스킬은 그 주변을 맡는다

MCP 단계가 관리 작업에 한정된다는 사실은 이 영역의 현재 분업을 보여 준다.
브러시로 형태를 빚는 일은 사람이 하고,
에이전트는 복제와 모디파이어와 폴리 수 점검과 인계 목록 작성을 맡는다.
이 스킬이 실제로 쓸모를 가지려면 조각 중에 판단 기준을
알려 주는 코치 역할과 인계 점검표 역할이 정확해야 하고,
그 점에서 브러시 이름과 수치의 정확성이 핵심이다.

### 결론을 바꿀 관찰

대상 Blender 버전에서 이 스킬로 만든 결과를 시험한 기록이 공개되는지,
브러시 이름이 기본 브러시 목록에 맞게 고쳐지는지, MCP 단계에
구체적인 도구 호출이 추가되어 스트로크까지 다루는지가 이 평가를 바꾼다.

---

[^dam]: NOVEDGE, [ZBrush Tip: DamStandard: Precision Carving and Crease Control](https://novedge.com/blogs/design-news/zbrush-tip-damstandard-precision-carving-and-crease-control), 2026-12-11

[^brushes]: Blender Manual, [Mesh Sculpt Brush Assets](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/brushes.html), 2026-12-11

[^drawsharp]: Blender Manual, [Draw Sharp](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/draw_sharp.html), 2026-12-11

[^tools]: Blender Manual, [Tools](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/tools/index.html), 2026-12-11

[^dyntopo]: Blender Manual, [Dyntopo](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/tool_settings/dyntopo.html), 2026-12-11

[^multires]: Blender Manual, [Multiresolution Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/multiresolution.html), 2026-12-11
