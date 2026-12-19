# Sculta: AI 에이전트용 3D 모델링 엔진

<https://wrong.systems/sculta>

<https://github.com/wrong-nebula/sculta>

HN 토론: <https://news.ycombinator.com/item?id=50745757> (3점, 0개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50758319> (5점, 1개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50836105> (3점, 0개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50884637> (1점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=39145>

## 소개

Sculta는 AI 에이전트가 쓰도록 만든 순수 Rust 3D 모델링 엔진이다.
저장소 설명은 이를 “헤드리스 Blender의 독립 대안”이라 부르고,
README는 Blender의 메시 모델링, 불리언,
스튜디오 미리보기 작업을 하나의 정적 바이너리로 대체한다고 밝힌다.
제작자는 GitHub 사용자 wrong-nebula이고, 프로젝트는 이전에 Forma라는 이름이었다.
프로젝트 사이트는 이름을 바꾼 사실과 함께 현재 버전 v0.4.6,
라이선스 GPL-3.0-or-later를 안내한다.

2026년 12월 11일 GitHub API 기준으로 저장소는 별 1만 7,349개,
포크 1,396개, 열린 이슈와 풀 리퀘스트 194개를 가졌고,
12월 19일에는 별 3만 2,448개, 포크 2,473개, 열린 이슈 297개로 늘었다.
12월 14일에는 v0.4.7이 나왔는데 사이트의 버전 표기는 v0.4.6에 머물러 있다.
저장소 생성일은 2026년 12월 2일이고 주 언어는 Rust다.
프로젝트 사이트 wrong.systems/sculta는 같은 제작자의 3D 도구 모음 중 하나로
Sculta를 소개하고, 홈페이지는 이 모음을 Rust 엔진 여섯 개(Sculta,
Hullyeah, BoneDry, Jolteon, Rootcause, Clipen)로 구성한다.[^wrong-systems]

## 구성

### 언어와 커널

Sculta는 `Sculta-Pipe`라는 선언형 파이프 언어로 모델을 기술한다.
`box | bevel | shell | cut`처럼 기본 도형과 연산을 이어 붙이고, `vertical`,
`top_rim`, `outer_rim` 같은 의미 기반 선택자로 모서리와 면을 고른다.
README는 정수 꼭짓점 번호 없이 쓰는 방식이라고 설명한다.
커널은 배정밀도 다면체 메시이고, 불리언은 기본적으로
엄격(strict) 모드에서 다양체(manifold) 검사를 통과해야 하며,
실패하면 트랜잭션 스냅샷으로 이전 상태로 돌아간다.[^why-sculta]
지원하는 연산은 불리언, 모따기(bevel), 셸, Catmull-Clark 세분화,
파이프, 로프트, 나사산, 스윕, 3D 텍스트, 선형·방사 패턴 등이다.

### 관측과 검사

에이전트가 이미지를 해석하지 않아도 되도록
각 단계가 짧은 텍스트 관측을 돌려준다.
관측에는 꼭짓점·면 수, 수밀성, 비다양체 모서리 수, 종수(genus),
부피, 경계 상자, 직전 상태와의 차이가 들어간다.[^why-sculta]
`sculta inspect`는 평면, 구멍과 돌출부, 대칭, 벽 두께 같은 기하 사실을
뽑아 주고, `sculta lint`는 부품 간 교차·접촉·근접 틈·분리를 판정한다.
스튜디오 렌더러는 GPU 없이 4면 PNG를 약 2.8밀리초에 그리고,
`sculta draw`는 치수가 들어간 SVG 청사진을 만든다.

### 입출력 형식

가져오기는 `.glb`, `.obj`, `.stl`을 받는다.
내보내기는 `.glb`, `.step`(AP214), `.3mf`, `.stl`, `.obj`, `.svg`,
`.png`이고 `.blend`는 선택적 로컬 Blender 연결을 통해서만 내보낸다.
STEP은 평면, 원통, 원뿔, 구, 원환 곡면을 해석적 곡면으로 올리고,
변형된 메시에는 수밀 평면 면으로 되돌아가는 대체 경로를 둔다.
단위는 `units("mm")`로 선언하며 기본은 미터다.

### 에이전트 연동

연동 경로는 MCP 서버, CLI, Agent Skill(`SKILL.md`),
GBNF 제약 디코딩 문법 네 가지다.
MCP 서버는 `eval`, `inspect`, `tx`, `export` 네 도구를 가진다.
README는 도구 스키마가 `o200k` 토큰 900개라고 밝힌다.
`npx -y -p sculta-3d sculta-mcp`로 실행하고, README는 Claude Code나 Codex에
안내문 한 줄을 붙여 넣어 설치를 맡기는 방법도 제시한다.
`sculta spec`은 언어 참조를 약 485토큰으로 돌려준다.

### 실행 환경

npm 패키지 `sculta-3d`는 약 0.8MB의 WASM 모듈로 Node.js,
Cloudflare Workers, Vercel Edge, 브라우저에서 돈다고 README는 설명한다.
정적 `musl` 리눅스 바이너리와 `FROM scratch` Docker 이미지,
네트워크가 막힌 샌드박스용 오프라인 묶음(ChatGPT VM 포함)도 제공한다.
선택 사항인 HTTP 서버 `sculta-server`는 핵심 CLI와 분리된 별도 crate다.

### 개발 현황

v0.4.1부터 v0.4.6까지 여섯 개 버전이
2026년 12월 2일부터 7일 사이에 나왔다.[^release]
GitHub 기록상 커밋은 2026년 12월 10일 시점에 286개 이상이다.
v0.4.7은 12월 14일에 나왔다.[^release-047]
npm의 목록 문법 지원 외에 Linux, macOS, Windows용 네이티브 CLI와 MCP 내려받기가
처음 생겼고, 각 압축본에 SHA-256 파일이 붙으며 설치기가 체크섬을 검증한다.
MCP는 `--root`로 파일 접근을 제한할 수 있게 되었고,
GLB 가져오기는 장면 구조와 텍스처 정보를 더 보존한다.[^release-047]

기여 방식은 같은 날 바뀌었다.
CONTRIBUTING은 기여를 GitHub 이슈로만 받고 풀 리퀘스트는 꺼 두며, 아키텍처
일관성과 코드 품질을 위해 유지관리자가 직접 구현한다고 적는다.[^contributing]
릴리스는 개발이 활발한 동안 월요일마다 변경을 검토해 낸다고 한다.[^contributing]

이슈 362는 기여자 31명의 목록을 올리고
그중 21명이 동의 표시를 했다고 적는다.[^relicense]
12월 19일에도 저장소의 라이선스는 GPL-3.0이고 이슈는 열려 있으며,
목록의 동의 표시는 21명 그대로이고 마지막 댓글은 12월 9일의 것이다.[^relicense]
npm 주간 다운로드는 2026년 12월 3일부터 9일까지
1만 4,083회로 집계되었다.[^npm-downloads]
로드맵은 `sculta-print`(3D 프린팅 설계 검사),
`sculta-ue`(Unreal Engine·OpenUSD) 같은 선택 crate를 다음 과제로 둔다.[^roadmap]

## 성능 수치

아래는 README와 프로젝트 사이트가 밝힌 값이며 모두 제작자가 직접 측정한 것이다.

| 지표                          | Blender 5.3 헤드리스(`bpy`) | Sculta                  | 제작자가 말하는 비율 |
| ----------------------------- | --------------------------- | ----------------------- | -------------------- |
| 콜드 스타트 평가 + GLB 출력   | 1,306.8ms                   | 15.3ms (8개 모델 묶음)  | 약 77–89배 빠름      |
| 완성 토큰(12개 모델 평균)     | 총 29만 4,661개             | 총 8만 4,551개          | 3.49배 적음          |
| 통과율(12개 모델, 9개 연구소) | 79.1%                       | 95.5%–100%              | +16.4%p              |
| 설치 용량                     | 953MB                       | 약 1.7–1.8MB (네이티브) | 약 530배 작음        |
| 최대 메모리                   | 223MB                       | 약 6–14MB               | 약 16–36배 적음      |

벤치마크 설계는 여섯 가지 치수 지정 과제(플랜지 판, 파이프 티,
모따기 케이스, 육각 너트, 세분화 머그, 받침 그릇)를 모델마다 `bpy`와
Sculta로 풀게 하고, `trimesh`와 `scipy`로 Chamfer 거리,
Hausdorff-99, 부피 IoU, 수밀성 등을 독립 채점한다.[^benchmark]
모델 12개는 2026년 9월에서 12월 사이 출시작이고,
짝지은 시도 67건을 합산한 결과다.[^benchmark]

## 분석

### 에이전트의 제약에서 거꾸로 만든 설계

Sculta의 설계 문서는 데스크톱 3D 도구와
AI 에이전트가 정반대의 제약을 가진다고 시작한다.
사람은 GPU 뷰포트를 보며 마우스로 면을 고르고 수백 메가바이트 설치를 견디지만,
에이전트는 헤드리스로 돌고 컨텍스트 윈도우의 토큰마다 비용을 내며
구조화된 기하 정보를 돌려받지 않으면 시각 피드백이 없다.[^why-sculta]
설계 문서는 `bpy` 스크립트가 에이전트 아래에서 실패하는 구조를 넷으로 든다.
정수 위상 번호의 깨짐, 장황한 명령형 보일러플레이트,
소리 없는 비다양체 실패, 무거운 배포 크기다.[^why-sculta]
문서는 설계 결정 넷을 이 실패 구조에 대한 답으로 제시한다.
의미 선택자, 기본값으로 켜진 수밀성 검사, 포인터만 복제하는
쓰기 시 복사(copy-on-write) 스냅샷, 약 100토큰의 관측 채널이다.[^why-sculta]

### 토큰 예산이 아키텍처 규칙이 된다

CONTRIBUTING은 기여자가 지켜야 할 네 가지 규칙에 크기와 토큰 예산을 넣는다.
핵심 바이너리는 약 1.7–1.8MB, MCP 표면은 800 `o200k` 토큰 미만으로 묶고,
수밀성을 기본으로 두고, 인쇄·UE5 같은 도메인 기능은
핵심에 넣지 않고 선택 crate로 나눈다.[^contributing]
토큰 수가 성능 지표를 넘어 코드 관리의 제약이 된 구조다.
MCP 도구의 스키마가 대화의 모든 턴마다 컨텍스트를
쓴다는 점이 이 규칙의 근거다.[^why-sculta]

### 벤치마크가 측정하는 것

벤치마크는 정확도(Pass@1, Pass@3,
IoU)와 비용(API 토큰, 완성 토큰, 달러)을 함께 잰다.
추론 수준을 `none`, `low`, `medium`, `high`로 바꿔 가며 측정한 결과도 있다.
수준별 Pass@3은 `bpy`가 83.3%로 같게 나오고 Sculta는 91.7%, 100%,
100%, 95.8%이며, 비용 감소는 3.05배에서 8.57배 사이다.[^benchmark]
작은 모델일수록 이득이 크게 나온다는 보고가 눈에 띈다.
`tencent/hy4-flash`는 `bpy`에서 1/6이던 첫 시도 통과가 Sculta에서 3/6으로 올랐고
완성 토큰이 14.03배 줄었다고 보고서는 적는다.[^benchmark]

## 비평

### 모든 측정이 제작자의 것이다

프로젝트 사이트는 벤치마크가 전부 제작자 자신의 측정이고
독립 감사가 아니라고 스스로 밝힌다.
사이트가 나열한 단서는 여럿이다.
설치 용량 측정은 Apple M1 한 대에서 한 번 돌린 값이고, 최대 메모리 비교는 서로
다른 과제를 비교한 것이며, 일부 시도는 표의 행으로만 남아 있고(67건 중 24건),
이후 재시험의 Pass@2 24/24는 Pass@3 기준선과 비교할 수 없다고 한다.
크기와 시간 로그 중 일부는 비공개 저장소에 있다고도 적는다.
단서를 스스로 밝히는 점은 장점이지만,
독자가 숫자를 독립적으로 재현할 수 있는지는 별개의 문제로 남는다.

### 비교 대상이 Blender 하나뿐이다

기준선은 헤드리스 Blender(`bpy`)뿐이다.
Blender는 모델링, 리깅, 렌더링, 컴포지팅을 모두 담은 953MB짜리 제작 도구인데,
Sculta는 그중 메시 모델링 일부와 청사진, 간이 렌더링을 맡는 1.7MB짜리다.
비교표의 용량과 메모리 배율은 이 범위 차이를 그대로 안고 있다.
코드로 모델을 쓰는 다른 도구(예를
들어 OpenSCAD나 CadQuery)와의 비교는 문서에 없다.
프로젝트 사이트의 비교 문서는 Blender가 더 나은 영역으로
사람의 조각 작업, 지오메트리 노드, 기존 `.blend` 자산,
영화 수준의 합성을 스스로 든다.[^vs-blender]
따라서 이 수치는 “에이전트가 짧은
모델링 작업을 하는 좁은 상황”에서의 비교로 읽어야 한다.

### 같은 항목의 수치가 문서마다 다르다

핵심 수치가 README, 저장소 설명, 설계 문서, 프로젝트 사이트에서 서로 다르다.

| 항목                   | README                              | 다른 위치의 값                                                             |
| ---------------------- | ----------------------------------- | -------------------------------------------------------------------------- |
| 네이티브 바이너리 크기 | 약 1.7–1.8MB                        | 저장소 설명 1.2MB, 설계 문서 1.3–1.8MB, 프로젝트 사이트 2.3MB[^why-sculta] |
| WASM 크기              | 약 0.8MB                            | 프로젝트 사이트 1.4MB(gzip 531KB)                                          |
| MCP 도구 스키마        | 900 `o200k` 토큰                    | CONTRIBUTING과 설계 문서 723토큰, 한도 800 미만[^contributing]             |
| 설치 용량 배율         | 약 530배 작음                       | 프로젝트 사이트 407배, 스택 전체 비교 문서 177배[^vs-blender]              |
| 평가 시간              | 15.3ms(8개 모델 묶음), 77–89배 빠름 | 프로젝트 사이트 중앙 평가 지연 25.9ms, 약 50배                             |

프로젝트 사이트는 WASM이 1.4MB로 측정되는데
README는 여전히 0.8MB라고 쓴다고 스스로 인정한다.
MCP 토큰은 CONTRIBUTING이 “800 미만을 지킨다”고
정해 둔 한도를 README의 900이 넘는다.
설치 용량 배율은 분모가 되는 크기가 문서마다 다르다.
릴리스 자산의 크기도 한 가지 단서를 준다.
v0.4.6의 x86_64 musl 압축본은 약 1.50MB이고,[^release] README는 같은
정적 빌드를 약 1.3MB라고 쓰므로 압축 전 크기가 더 크다고 보는 편이 맞다.

### v0.4.6의 릴리스 자산 이름이 README와 달랐다

README는 네트워크가 막힌 샌드박스용으로 릴리스에서
`sculta-sandbox-linux-x86_64.zip`을 받으라고 안내한다.
v0.4.6 릴리스의 자산 이름은 `forma-sandbox-linux-x86_64.zip`이고,
릴리스 본문의 풀 리퀘스트 링크도 `forma` 저장소를 가리킨다.[^release]
이름 변경이 끝나기 전의 상태로 보이며,
안내문을 그대로 따르면 파일을 찾지 못할 수 있었다.
v0.4.7의 자산은 `sculta-sandbox-linux-x86_64.zip`과
`sculta-sandbox-linux-aarch64.zip`이라 README의 안내와 맞는다.[^release-047]

### B-rep이라는 설명과 메시 커널의 간격

저장소 설명은 “B-rep modeling”을 내세우고
프로젝트 사이트 제목도 “3D B-rep CAD”라고 쓴다.
그러나 README의 커널 설명은 배정밀도 다면체 메시이며, STEP 내보내기는 평면과
곡면을 해석적으로 올리되 변형된 메시에서는 평면 면으로 되돌아간다고 적는다.
경계 표현(B-rep)의 곡면 정보를 처음부터 쥔 CAD 커널과
메시에서 곡면을 복원하는 방식은 같은 것이 아니다.
정밀한 곡면과 이력 편집이 필요한 CAD 작업에서 이 차이가
어디까지 중요한지는 문서가 구체적으로 답하지 않는다.

### 라이선스 변경 닷새 뒤에 재변경 제안이 나왔다

2026년 12월 3일 커밋 `2d6fa78`이 라이선스를
MIT에서 GPL-3.0-or-later로 바꾸고 v0.4.2를 냈다.
5일 뒤인 12월 8일 제작자는 이슈 362에서
MIT OR Apache-2.0으로의 재라이선스를 제안했다.[^relicense]
GPL로 바꾼 뒤 기여한 사람의 코드는 본인 허락 없이는 옮길 수 없으므로
제작자는 기여자 31명에게 개별 동의를 구했고, 동의 표시가 안 된 10명의
기여는 변경 전에 다시 쓰거나 제거하겠다고 적었다.[^relicense]
이슈 본문 기준 21명이 동의했다.
프로젝트 사이트의 Blender 비교 문서는 닫힌 소스 제품에
내장하기 전에 GPL 조건을 확인하라고 안내하는데, 같은 사이트가
에지와 서버리스 환경에 내장하는 사용을 전면에 둔다.[^vs-blender]
라이선스가 확정되기 전까지 이 용도로 도입하려는
사람은 어느 조건이 적용될지 확인해야 한다.

### 빠른 변화 속도와 성숙도

프로젝트는 0.4.7이며 12월 2일부터 14일 사이에 일곱 번 릴리스되었다.
열린 이슈와 풀 리퀘스트가 172개이고, 사이트가 스스로 밝힌 단서에도 제약 없는
퍼징에서 수밀 결과가 94.4%이고 엄격 모드에서만 100%라는 점이 있다.
`.glb` 가져오기가 지오메트리만 보존하고 텍스처, 법선, 색,
스킨, 모프, 애니메이션을 버리는 한계도 적혀 있다.
v0.4.7의 릴리스 노트는 GLB 가져오기가 장면 구조와 텍스처를 더 보존한다고
하므로 이 한계는 줄어들었을 수 있으나,
무엇이 아직 버려지는지는 노트에 나오지 않는다.[^release-047]
이 속도는 활발함의 신호이지만, 짧은 기간에 인터페이스가 바뀌는 도구를
에이전트 작업 흐름에 고정하면 업데이트마다 스크립트를 점검해야 할 수 있다.

## 인사이트

### 도구의 품질 기준이 토큰 수로 옮겨 간다

Sculta는 MCP 스키마 토큰 수, 문법 참조 토큰 수,
관측 토큰 수를 설계 지표로 올렸다.
사람이 쓰는 도구에서는 기능 수와 화면 반응이 품질의 기준이었지만,
에이전트가 쓰는 도구에서는 한 작업을 끝내는 데 드는 컨텍스트가 기준이 된다.
벤치마크 결과 중 완성 토큰이 줄었다는 보고가
정확도 향상보다 앞에 놓이는 이유가 여기에 있다.
앞으로 에이전트용 도구들은 기능표 옆에 토큰 예산을 함께 내놓고 경쟁할 수 있다.

### 작은 크기가 검증의 위치를 바꾼다

1MB대 WASM과 정적 바이너리는 3D 검증을 CI 러너, 에지 함수,
네트워크가 막힌 샌드박스 안으로 가져온다.
에이전트가 모델을 만든 뒤 수밀성과 비다양체 여부를 같은 환경에서 바로
판정할 수 있으면, 사람이 결과를 열어 보기 전에 기계가 거르는 단계가 생긴다.
이는 단위 테스트가 코드 생성 에이전트의 출력을 거르는 구조와 같은 모양이다.
검증 도구가 가벼울수록 에이전트 루프 안에서
매번 돌릴 수 있다는 점이 이 방식의 이점이다.

### 풀 리퀘스트를 닫으면 저작권이 한곳에 모인다

기여를 이슈로만 받고 유지관리자가 직접 구현하면,
앞으로 들어오는 코드의 저작권이 제작자 한 사람에게 모인다.
이슈 362의 동의 절차가 31명에게 개별 허락을
구해야 했던 이유가 기여자마다 저작권을 가졌기 때문이므로,
이 정책은 이후의 라이선스 변경 비용을 줄이는 방향이다.
다만 이미 들어온 기여의 문제는 그대로이고,
이는 정책 변경의 이유를 저장소가 밝히지 않은 상태에서의 해석이다.

### 빠르게 퍼진 프로젝트에서 라이선스 결정이 비용이 된다

별이 1만 7천 개를 넘는 데 열흘이 걸리지 않았고
17일 만에 3만 2천 개를 넘었으며, 그 사이에 기여자 31명이 생겼다.
처음 라이선스를 정하는 순간에는 기여자가 없어 바꾸는 비용이 없지만, 기여가
쌓인 뒤에는 한 사람씩 동의를 받아야 하고 동의하지 않은 코드는 다시 써야 한다.
Sculta의 사례는 라이선스를 정하는 시점이
프로젝트가 널리 퍼지기 전이어야 비용이 낮다는 것을 보여 준다.
도입을 검토하는 쪽도 같은 이유로 현재 라이선스뿐
아니라 이슈 362의 결과를 같이 봐야 한다.

---

[^wrong-systems]: wrong.systems, [wrong.systems | OSS tools and experiences for creatives, gamedevs and agents](https://wrong.systems/)

[^vs-blender]: wrong.systems, [Headless Blender Alternative in Pure Rust & WASM | wrong.systems](https://wrong.systems/vs/blender)

[^why-sculta]: wrong-nebula/sculta, [Why Sculta exists](https://github.com/wrong-nebula/sculta/blob/main/docs/explanation/why-sculta.md)

[^contributing]: wrong-nebula/sculta, [Contributing to Sculta](https://github.com/wrong-nebula/sculta/blob/main/CONTRIBUTING.md)

[^roadmap]: wrong-nebula/sculta, [Sculta Roadmap](https://github.com/wrong-nebula/sculta/blob/main/ROADMAP.md)

[^benchmark]: wrong-nebula/sculta, [Extended Benchmark Report: 12 Recent (Late-2026) Models Across 9 Labs & Reasoning-Effort Scaling](https://github.com/wrong-nebula/sculta/blob/main/docs/EXTENDED_BENCHMARK_REPORT.md)

[^release]: wrong-nebula/sculta, [v0.4.6](https://github.com/wrong-nebula/sculta/releases/tag/v0.4.6), 2026-12-07

[^release-047]: wrong-nebula/sculta, [v0.4.7](https://github.com/wrong-nebula/sculta/releases/tag/v0.4.7), 2026-12-14

[^relicense]: wrong-nebula/sculta, [Relicensing to MIT OR Apache-2.0: contributor consent needed](https://github.com/wrong-nebula/sculta/issues/362), 2026-12-08

[^npm-downloads]: npm, [Downloads API: sculta-3d, last week](https://api.npmjs.org/downloads/point/last-week/sculta-3d), 2026-12-09
