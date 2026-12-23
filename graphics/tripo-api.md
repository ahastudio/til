# Tripo API 개발자 사이트

<https://developers.tripo3d.ai/>

## 소개

Tripo Developers는 Tripo의 3D 생성 API와 문서, 요금,
에이전트 연동 도구를 한곳에 모은 개발자 사이트다.
첫 화면의 문구는 하나의 API로 3D 생성, 가공, rigging,
애니메이션을 이어 붙여 AI 3D 워크플로를 처음부터 끝까지 만든다는 것이다.
소비자용 웹 서비스인 Tripo Studio는 [Tripo 서비스 문서](tripo.md)가
다루고, 이 사이트는 코드로 부르는 쪽을 맡는다.

### API의 구성

기본 주소는 `https://openapi.tripo3d.ai/v3`이고, 모든 요청은
`Authorization: Bearer` 헤더에 API 키를 실어 보낸다.[^intro]
생성 API는 비동기 작업 방식이다.
작업을 만드는 POST 요청이 `task_id`를 돌려주면,
`GET /v3/tasks/{task_id}`로 상태를 조회한다.
상태는 대기, 실행, 성공, 실패, 취소의 다섯 가지다.[^intro]
webhook을 설정하면 조회 없이 결과를 받을 수 있다.[^webhooks]

홈페이지의 예제는 `POST /v3/generation/text-to-model`에
프롬프트 “A cat wearing a spacesuit”와 모델 `v3.5-20261108`,
텍스처, PBR, 상세 텍스처 품질 옵션을 담아 보낸다.
홈페이지는 이 흐름의 단계를 텍스트에서 3D, 이미지에서 3D, multiview에서 3D,
AI 텍스처, 자동 분할, retopology, 자동 rigging과 애니메이션으로 나열한다.
각 단계가 별도 엔드포인트이고, 이를 조합해 워크플로를 만든다고 소개한다.

문서의 엔드포인트 표는 이 밖에 이미지 생성 네 가지(텍스트에서 이미지,
이미지에서 이미지, 이미지에서 multiview, multiview 편집)와 포맷 변환,
메시 완성, 작업 조회, 파일 업로드, 잔액 조회를 싣는다.[^intro]
문서 색인에는 이 밖에 이미지에서 Gaussian splat 생성,
스마트 UV, 대화형 분할 마스크도 있다.[^llms]

### 모델 계열

모델 페이지는 다섯 가지를 나열한다.[^models]
H3.5는 주력 모델로, 텍스트와 이미지에서 PBR 텍스처가 붙은
고정밀 메시를 만들며 소요 시간은 약 40초라고 한다.
P2는 네이티브 quad 토폴로지를 내는 모델로,
rigging과 편집이 쉬운 메시를 목표로 하며 면 제한은 최대 5만이다.
rigging은 휴머노이드나 생명체의 뼈대와 가중치를 약 30초에, 애니메이션은
rigging된 모델에 걷기, 달리기, 대기, 전투 같은 프리셋 모션을 약 5초에 적용한다.
텍스처는 기존 모델에 PBR 텍스처를 입히는 기능이고 최대 8K 해상도를 지원한다.

API 문서는 생성 모델을 H 시리즈와 P 시리즈로 나눈다.[^llms]
H 시리즈는 H3.1과 H3.0 같은 이전 버전을, P 시리즈는 P2와 P1을 포함한다.
P2는 삼각형 48개에서 5만 개, quad 48개에서 2만 5천 개까지 면 수를
지정할 수 있고, P1은 50개에서 2만 면의 로우폴리를 낸다.[^llms]

### 요금

요금은 종량제이고, 잔액을 충전해 모든 API 작업에 쓴다.[^pricing]
3D 생성의 기본 가격은 다음과 같다.
H3.5는 미리보기 가격이 적용 중이라고 표시되어 있다.[^pricing]

| 작업          | 모델 | 텍스처 없음 | 표준 텍스처 |
| ------------- | ---- | ----------- | ----------- |
| 텍스트에서 3D | H3.1 | $0.10       | $0.20       |
| 텍스트에서 3D | H3.5 | $0.30       | $0.40       |
| 텍스트에서 3D | P1   | $0.30       | $0.40       |
| 텍스트에서 3D | P2   | $1.00       | $1.10       |
| 이미지에서 3D | H3.1 | $0.20       | $0.30       |
| 이미지에서 3D | H3.5 | $0.30       | $0.40       |
| 이미지에서 3D | P1   | $0.40       | $0.50       |
| 이미지에서 3D | P2   | $1.00       | $1.10       |

가공 작업은 따로 과금된다.[^pricing]
텍스처는 방식에 따라 $0.10에서 $0.30, 포맷 변환은 기본 $0.05와 고급 $0.10,
retopology는 버전에 따라 $0.10에서 $0.40이다.
자동 rigging은 $0.25이고 rigging 가능 여부 확인은 무료이며,
애니메이션 retarget은 하나에 $0.10이다.
이미지에서 Gaussian splat은 $0.30이다.
HD 텍스처와 8K 텍스처, 고해상도 지오메트리,
quad 메시, 파트 분리 생성 같은 추가 옵션은 기본 가격에 더해진다.

빌링 문서에 따르면 작업을 만들 때 필요한 크레딧이 잔액에서 먼저 동결되고,
성공하면 차감되며 실패하거나 취소되면 돌려받는다.[^billing]
2026년 12월 1일부터 콘솔은 가격과 잔액을 달러로 표시하고,
1크레딧은 1센트에 해당한다.[^billing]
요금 페이지는 최소 1달러부터 충전할 수 있고
결제는 Stripe로 한다고 안내한다.[^pricing]

### 운영 기능

속도 제한은 API 키 단위이고 동시 실행 제한은 계정 단위이며,
동시 실행은 작업 범주마다 독립된 풀을 가진다.[^rate]
기본 동시 실행 수는 H 시리즈 생성 10, P 시리즈 생성 5,
이미지 생성 1, 애니메이션 10, 모델 가공 5, 메시 작업 10이다.
한도를 넘으면 HTTP 429가 돌아오고 `Retry-After` 헤더가 대기 시간을 알려 준다.

webhook은 작업 완료, 작업 실패,
잔액 부족 세 가지 이벤트를 HTTPS 주소로 보낸다.[^webhooks]
서명 비밀 값으로 HMAC-SHA256 서명을 검증하고,
5초 안에 2xx로 응답하며, 배달 ID로 중복을 거르라고 권한다.
API로 만든 작업의 산출물은 Tripo 서버에 7일간만 보관되고
이후 자동으로 삭제된다.[^intro]

2026년 12월 변경 이력은 세 가지다.[^changelog]
포맷 변환에 내보내기 크기 지정(`scale_mode`, `scale_value`)이 추가되었고,
이미지에서 부위별 분할 마스크를 대화로 다듬는 기능이 새로 생겼으며,
작업 생성 때 `metadata`와 `external_task_id`로 태그를 붙일 수 있게 되었다.

### 에이전트 연동: MCP와 CLI

**Studio 구독이 있다면 먼저 볼 것은 [Tripo Studio MCP](tripo.md)다.** API 키
없이 OAuth로 연결하고 Studio 크레딧을 쓰는 공식 원격 MCP 서버다.[^studio-mcp]
아래의 CLI는 developer platform 계정의 별도 API 크레딧을 쓴다.

홈페이지는 에이전트에게 설치를 맡기는 프롬프트를 제공한다.
내용은 Node.js 20 이상을 확인하고 `npm install -g tripo-cli`를 실행한 뒤
`tripo login`으로 로그인하고 `tripo doctor`로 환경을 점검하라는 것이며,
API 키를 대화창에 붙여 넣게 하지 말라는 문장으로 끝난다.
홈페이지는 이와 함께 MiniMax Code용 Tripo 플러그인 출시를 알린다.

MCP와 CLI 페이지는 Kimi, WorkBuddy, Codex, DeepSeek Harness,
Hermes Agent, MiniMax Code를 연동 대상으로 든다.[^mcp]
에이전트가 쓰는 도구는 26개로, 생성, 텍스처와 편집, rigging과 애니메이션,
최적화와 내보내기, 파일과 작업과 크레딧 조회로 묶인다.
예시 대화에서는 에이전트가 먼저 계획과 비용을 보여 주고
크레딧을 쓰니 “confirm”이라고 답하라고 안내한 뒤 생성을 시작한다.
쇼케이스에는 해커톤 출품작과 커뮤니티 튜토리얼이 올라 있고,
예컨대 한 게임은 모델 162개 전부를 Tripo CLI로 만들었다고 소개된다.[^mcp]
CLI 문서는 CLI를 입문자와 바이브 코딩 도구용으로, API를 웹사이트나 앱,
자체 업무 시스템에 통합하는 전문 개발자용으로 구분한다.[^cli]

SDK는 JavaScript와 Go, Rust, Java가 V3,
Python이 V2이고, ComfyUI 노드는 11개다.[^llms]
홈페이지의 파트너 목록에는 Tencent, ByteDance, Alibaba, Sony, Unity,
Unreal Engine, Blender, Bambu Lab, Replit, fal 등이 올라 있다.
중국 본토 사용자는 별도의 `developers.tripo3d.com`을 쓰도록 안내된다.[^intro]

## 분석

### 3D 생성을 단계별 엔드포인트로 쪼갠 구조

이 사이트에서 생성은 파이프라인의 첫 단계일 뿐이다.
생성 결과에 텍스처, retopology, 분할, rigging, 애니메이션,
포맷 변환이 각각 엔드포인트와 가격을 가진 후속 단계로 붙는다.
홈페이지가 단계를 조합해 워크플로를 만든다고 소개하는 것도 같은 이유다.

이 구조는 과금과 장애 처리가 단계 단위로 나뉜다는 뜻이기도 하다.
속도 제한과 동시 실행 풀이 범주별로 따로 있고,
실패한 작업은 동결된 크레딧이 돌아온다.
한 단계가 실패해도 앞 단계의 결과와 비용은 남으므로,
호출하는 쪽이 파이프라인의 중간 상태를 관리해야 한다.

### H와 P로 나뉜 모델 계열

H 시리즈는 디테일을, P 시리즈는 토폴로지를 목표로 삼는다.
홈페이지 문구도 H3.5는 시각 정확도와 구조 정밀도를,
P2.0은 게임과 실시간 파이프라인용 네이티브 quad 토폴로지를 내세운다.
두 목표는 같은 모델이 동시에 만족하기 어렵다고 보고 계열을 나눈 것으로 읽힌다.

가격에 그 차이가 드러난다.
텍스처 없는 텍스트에서 3D 기준으로 P2는 $1.00이고 H3.5는 $0.30이다.
quad 메시를 H3.5의 부가 옵션으로 얻을 수는 없고(H3.5에서는 quad 메시와
스마트 로우폴리가 지원되지 않는다), quad가 필요하면 P2를 골라야 한다.[^pricing]
동시 실행 기본값도 H 시리즈 10에 P 시리즈 5로,
토폴로지 쪽이 더 무거운 작업으로 취급된다.

### 에이전트를 일차 사용자로 둔 설계

홈페이지의 첫 화면 한가운데에 에이전트용 설치 프롬프트가 있다.
키를 대화에 붙여 넣지 말라는 지시,
로그인 때 사람이 직접 인증 코드를 승인하는 절차, 생성 전에 비용을 보여 주고
확인을 받는 대화 흐름이 모두 에이전트가 돈을 쓰는 상황을 전제로 한 안전장치다.
요금을 달러로 바꾸고 작업마다 `cost_amount`를 돌려주는 변경도,
에이전트가 비용을 사람에게 설명하기 쉽게 하는 방향과 맞는다.[^billing]

## 비평

### 홈페이지의 가격 문구가 예제 모델의 가격과 다르다

홈페이지 H Series 탭의 텍스트에서 3D 가격은 $0.10에서 $0.20,
이미지에서 3D는 $0.20에서 $0.30이다.
요금 페이지에서 이 범위는 H3.1의 가격이다.
같은 홈페이지의 예제 코드와 모델 소개는 H3.5를 앞세우는데,
H3.5의 가격은 $0.30에서 $0.40이고 미리보기 가격이라고 표시되어 있다.[^pricing]
P2는 $1.00부터다.
처음 보는 개발자가 예제 코드 그대로 호출하면
홈페이지에서 본 숫자의 두 배 안팎을 낸다.

### 같은 시리즈의 폴리곤 상한이 페이지마다 다르다

홈페이지의 H Series 탭은 최대 200만 폴리곤의 초정밀 모델을 만든다고 적는다.
MCP와 CLI 페이지의 옵션 표는 H3.5의 메시를 최대 500만으로 표시한다.[^mcp]
버전이 달라서일 수 있지만, 어느 숫자가 어느 모델에
해당하는지 페이지 안에서 알 수 없다.

### 품질과 속도의 근거가 제시되지 않는다

홈페이지는 몇 초 만에 프로덕션용 메시를,
진짜 8K 품질의 극사실 텍스처를 내세운다.
모델 페이지의 약 40초, 약 30초, 약 5초라는 소요 시간에도
입력의 종류나 옵션, 측정 조건이 붙어 있지 않다.
쇼케이스의 사례는 해커톤 출품자와 튜토리얼 작성자가 직접 밝힌 내용이다.
품질을 비교할 수 있는 벤치마크나 사례별 비용 내역은 사이트에 없다.

## 인사이트

### 산출물이 7일 뒤 사라지는 만큼 저장소가 파이프라인의 일부가 된다

API로 만든 파일은 7일 뒤 삭제되고, webhook 문서는 대기열 지연이나 재시도 때문에
내려받기 전에 만료될 수 있다고 경고한다.[^webhooks]
따라서 이 API를 쓰는 서비스는 `task.completed` 이벤트를 받는
즉시 파일을 자체 저장소로 옮기는 단계를 처음부터 설계해야 한다.
이 단계가 없으면 가공 단계가 며칠 뒤에 이어질 때 원본이 이미 없을 수 있다.

### 비용 확인을 도구 안에 넣는 방식이 에이전트 도구의 기본값이 된다

MCP 예시 대화는 계획과 비용을 먼저 보여 주고
사용자가 “confirm”이라고 답해야 생성을 시작한다.[^mcp]
작업당 수십 센트에서 1달러 남짓하고 실패하면 돌려받는 구조라 한 번의
오판이 크지는 않지만, 에이전트가 반복 호출하면 금액이 쌓인다.
에이전트가 유료 API를 부르는 도구를 만든다면,
동결과 차감 모델에 사전 확인 단계를 결합한 이 구성이 참고가 된다.

### 같은 기술에 접근하는 경로가 여럿이다

[Tripo 서비스 문서](tripo.md)가 다루는
Studio는 월 크레딧 구독이고, 이 사이트는 달러 종량제 충전이다.
이 저장소에는 공개 가중치 모델 [TripoSR](triposr.md)과 에이전트에서
Tripo를 부르는 중개 서비스 [Genex](../game/genex.md)의 문서도 있다.
같은 3D 생성 기술을 구독, 종량제 API, 직접 실행,
중개 서비스로 쓸 수 있으니, 사용 빈도와 통제 수준에 따라 경로를 고르게 된다.

---

[^intro]: Tripo, [Introduction — Tripo Developers](https://developers.tripo3d.ai/en/docs/introduction), 2026-12-19

[^webhooks]: Tripo, [Webhooks — Tripo Developers](https://developers.tripo3d.ai/en/docs/webhooks), 2026-12-19

[^llms]: Tripo, [Tripo3D API Documentation](https://developers.tripo3d.ai/llms.txt), 2026-12-19

[^models]: Tripo, [Models — Tripo Developers](https://developers.tripo3d.ai/en/models), 2026-12-19

[^pricing]: Tripo, [API Pricing — Tripo Developers](https://developers.tripo3d.ai/en/pricing), 2026-12-19

[^billing]: Tripo, [Billing — Tripo Developers](https://developers.tripo3d.ai/en/docs/billing), 2026-12-19

[^rate]: Tripo, [Rate Limits & Concurrency — Tripo Developers](https://developers.tripo3d.ai/en/docs/rate-limits), 2026-12-19

[^changelog]: Tripo, [Changelog — Tripo Developers](https://developers.tripo3d.ai/en/docs/changelog), 2026-12

[^mcp]: Tripo, [Tripo MCP & CLI — Tripo Developers](https://developers.tripo3d.ai/en/mcp), 2026-12-19

[^cli]: Tripo, [Tripo CLI — Tripo Developers](https://developers.tripo3d.ai/en/docs/cli), 2026-12-19

[^studio-mcp]: Tripo, [Tripo Studio MCP: Create 3D in Your AI Agent](https://www.tripo3d.ai/blog/tripo-studio-mcp), 2026-12-17
