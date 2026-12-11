# GitLab AI Gateway API 키 유출 취약점

원문: [2026년 2월, GitLab의 Claude, OpenAI API KEY가 유출된 사건에 대하여](https://new-blog.ch4n3.kr/gitlab-llm-api-key-leak/)

## 요약

Seokchan Yoon이 2026년 12월 1일에 올린 글이다.
2026년 2월에 GitLab의 AI Gateway에서 SSRF(서버 측 요청 위조) 취약점을 찾았고,
gitlab.com 프로덕션 환경의 Anthropic과
OpenAI API 키를 실제로 빼낼 수 있었다고 설명한다.
필요한 것은 Duo Pro 라이선스가 있는 gitlab.com 계정 하나와
유효한 TLS 인증서가 있는 HTTPS 서버 하나였다고 한다.
저자에 따르면 취약점은 HackerOne으로 GitLab 보안팀에 제보되었고 패치되었다.

### 발견까지

저자는 LLM으로 취약점을 찾는 작업을 몇 달 이어 왔고,
프레임워크와 라이브러리에서는 더는 건질 버그가 없다고
느껴 코드베이스가 큰 GitLab으로 돌아왔다.
GitLab 본체(Rails)는 15년이 넘은 성숙한 코드베이스이지만,
AI Gateway는 2024년에 본격적으로 개발된 FastAPI 서비스여서 성숙도가 달랐다.
GitLab 보안 릴리스의 1-day diff를 LLM에 주고 비슷한 패턴을 찾게 했고,
SSRF 경로를 물었을 때 `model_endpoint` 필드가 나왔다고 한다.

### 구조

Duo는 GitLab의 AI 기능(코드 자동완성, 생성, 채팅)이고 그 백엔드가 AI Gateway다.
IDE 요청은 GitLab Rails를 거쳐 AI Gateway로 가고,
AI Gateway는 LiteLLM으로 Anthropic, OpenAI 같은 공급자에 요청을 보낸다.
공급자 API 키는 `ANTHROPIC_API_KEY`,
`OPENAI_API_KEY` 같은 환경 변수에 들어 있다.

코드 자동완성 요청의 본문에는 `model_endpoint`,
`model_api_key`, `model_identifier` 필드가 있다.
원래는 자체 호스팅 GitLab의 관리자가 자기 LLM 서버를 쓰게 하려는 기능이다.
`model_endpoint`는 `ModelMetadata`를 거쳐 LiteLLM의 `api_base`가 되고,
URL 형식만 검사하는 `AnyUrl` 검증 외에 사설 IP 차단이나 허용 목록이 없다.

### 두 공격 경로

| 경로             | 내용                                                                                                                                                                                       | gitlab.com |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- |
| A, Rails API     | Rails가 `unsafe_passthrough_params`로 선언되지 않은 파라미터까지 AI Gateway에 그대로 넘긴다. 로컬 개발 환경(GDK)에서는 사용자가 넣은 `model_endpoint`가 살아남아 공격자 서버로 요청이 갔다 | 막힘       |
| B, Direct Access | IDE가 속도를 위해 Rails를 건너뛰고 AI Gateway에 직접 요청하게 하는 JWT를 발급한다. JWT에는 `model_endpoint`를 제한하는 클레임이 없고 AI Gateway는 scope만 확인한다                         | 성공       |

A가 gitlab.com에서 막힌 것은 보안 설계 때문이 아니었다고 저자는 분석한다.
코드 생성 경로에서는 서버가 만든 `model_metadata`가 병합에서
사용자 값을 덮어썼고, 자동완성 경로에서는 사용자 값이 본문에 도달했지만
AI Gateway의 v2 핸들러가 `model_metadata`를 무시하고 하드코딩된 팩토리를 썼다.
모델 라우팅 로직의 부산물이 우연히 막고 있었다는 것이다.
B는 Rails를 거치지 않으므로 이 우연한 방어가 전혀 적용되지 않는다.
`forbid_direct_access?`는 일반 gitlab.com 계정에서 대개 false이고,
Duo Pro 라이선스만 있으면 Direct Access가 허용된다.

### SSRF에서 키 유출로

SSRF 자체보다 심각한 부분은 `model_identifier`다.
`"anthropic/codestral"`처럼 보내면 `custom_llm_provider`가
`anthropic`으로 정해져 LiteLLM이 그 공급자 방식으로 인증 헤더를 만든다.
그런데 `model_api_key`를 보내지 않으면
`custom_openai`만 더미 키를 받고 나머지 공급자는 `api_key`가 비어 있다.
LiteLLM은 키가 없으면 환경 변수에서 찾으므로 실제 프로덕션 키가
공격자가 정한 `api_base`로 가는 요청 헤더에 실린다.

저자는 자기 HTTPS 도메인에 들어오는 요청의 헤더를 기록하는 서버를 두고 확인했다.
유효한 응답을 돌려주어 AI Gateway가 정상 응답으로
여기게 했고, 세 요청이 모두 HTTP 200을 받았다.
`anthropic/codestral`은 `x-api-key`로 Anthropic 키를,
`openai/codestral`은 `Authorization: Bearer`로 OpenAI 프로젝트 키를 내보냈고,
`fireworks_ai/codestral`은 인증 헤더가 없었다.
각 키는 `max_tokens: 1`로 한 번씩만 호출해 유효함을 확인했다고 한다.

### 근본 원인 셋과 우회된 방어

| 원인          | 내용                                                                                                      |
| ------------- | --------------------------------------------------------------------------------------------------------- |
| URL 검증 없음 | `model_endpoint`가 `Optional[str]`이고 `AnyUrl`은 형식만 본다. 사설 주소 차단과 DNS rebinding 방어가 없다 |
| 키 대체       | `custom_openai` 외 공급자에서 `model_api_key`가 없으면 환경 변수의 실제 키로 폴백한다                     |
| JWT 제한 없음 | 허용된 `model_endpoint` 범위가 토큰에 없다                                                                |

AI Gateway에는 `custom_models_enabled`가
false면 커스텀 endpoint를 막는 방어가 있었다.
그러나 이 방어는 옛 `from_model_name()` 경로에서만 호출되고,
프롬프트 레지스트리 기반의 v2 completions, v3, v4에는 적용되지 않았다.
모델 이름 검증은 `codestral`이 `models.yml`에 있어서 통과한다.

### 영향과 일정

저자는 CVSS v3.1을 AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:L/A:N, 8.5(High)로 평가했다.
Anthropic과 OpenAI 프로덕션 키 유출은 gitlab.com에서 실증했고, 클라우드
메타데이터 접근은 SaaS가 HTTPS와 POST로만 보내서 확인하지 못했다고 한다.
일정은 2월 12일 발견과 HackerOne 제보, 2월 13일 GDK 재현이
없다는 이유로 Informative 종료, 2월 17~21일 전체 환경과
GDK 재현 자료를 만들어 재제출, 2월 22일 Direct Access 경로 발견,
2월 23~24일 gitlab.com에서 SSRF와 키 유출 실증과 추가 보고다.

## 분석

### 신뢰하지 않는 입력이 설정 필드로 들어왔다

`model_endpoint`는 자체 호스팅 관리자를 위한 설정이었는데
같은 필드가 일반 사용자 요청 본문에도 열려 있었다.
설정과 요청 입력이 같은 모델에 섞이면 어느 쪽이
신뢰할 수 있는 값인지 코드가 구분하지 못한다.
Rails의 `unsafe_passthrough_params`가 선언되지 않은
파라미터를 그대로 넘기는 것도 같은 문제의 다른 얼굴이다.

### 우연한 방어는 경로가 늘면 사라진다

A가 gitlab.com에서 막힌 이유를 저자가 풀어 쓴 대목이 글의 핵심 교훈이다.
막고 있던 것은 보안 장치가 아니라 모델 라우팅의 부산물이었고,
다른 경로(Direct Access)가 생기자 그 방어는 건너뛰어졌다.
검증이 한 층에만 있고 다음 층이 그것을 믿는
구조에서는 경로 하나를 추가하는 것만으로 방어가 사라진다.

### 안전하지 않은 기본값이 키를 내보냈다

`custom_openai`만 더미 키를 주고 나머지는 비워 두는 분기는,
키가 없을 때의 기본 동작을 환경 변수 폴백으로 둔 설계다.
LiteLLM의 폴백은 편의 기능이지만, 요청 대상 주소를
사용자가 정할 수 있는 곳에서는 자격 증명을 그 주소로 보내는 통로가 된다.
저자도 기본값을 안전하지 않게 설계하면 안 된다는 점을 짚는다.

## 비평

### 모든 사실이 저자의 보고에 기대고 있다

실증 결과, 코드 경로 분석, 키의 유효성은 저자가 직접 밝힌 것이고,
GitLab 측의 확인이나 수정 내용은 글에 나오지 않는다.
패치되었다는 문장만 있을 뿐 어떻게 고쳐졌는지,
키가 폐기된 시점과 실제 오용 여부는 적혀 있지 않다.

### 영향 범위가 확인된 부분과 추정이 섞여 있다

표는 클라우드 메타데이터 접근을 미검증,
내부 네트워크 스캔을 응답 차이를 이용한 blind SSRF 가능성(△)으로 구분한다.
이 구분은 정직하지만, 요약의 “내부 접근도
가능”처럼 읽힐 수 있는 표현은 없는 편이 낫다.
키 유출만 gitlab.com에서 실증했고 나머지는 가능성이다.

### 제보 과정이 길었던 이유는 글에서 부분적으로만 보인다

HackerOne 분석가가 재현 환경을 요구하며 Informative로 닫은 경위가 일정에 있다.
GDK 환경에서의 재현을 요구하는 것이 합리적인 확인 절차였는지,
취약점 보고 절차의 문제였는지는 글이 평가하지 않는다.
저자가 GDK와 전체 환경을 직접 구축해 재현 자료를
만들어야 했다는 사실만 기록한다.

### 책임 있는 수준의 노출 범위

글은 키 일부를 가려서 싣고 개념 증명 스크립트 전체를 싣는다.
패치된 뒤의 공개이므로 위험이 낮아졌다고
해도, 같은 패턴(요청이 대상 주소와 공급자를 정하게 하는
LiteLLM 기반 서비스)을 쓰는 다른 곳에는 그대로 쓸 수 있는 설명이다.

## 인사이트

### 사용자 요청이 대상 주소를 정하는 기능에는 자격 증명을 붙이지 않는다

요청이 `api_base` 같은 대상 주소를 바꿀 수 있다면,
그 요청에 서버의 환경 변수 키가 자동으로 붙지 않게 해야 한다.
주소를 사용자가 정하는 경우에는 키도 사용자가 가져오게 하고,
없으면 거부하는 쪽이 안전한 기본값이다.

### 보안 장치는 경로가 아니라 진입 지점에 둔다

`custom_models_enabled`가 옛 경로에만 있었던 것처럼,
장치가 특정 함수 안에 있으면 새 경로가 생길 때 빠진다.
허용 목록이나 사설 주소 차단은 모든 경로가 거치는 공통 층에 두고,
새 경로에 적용되는지 시험으로 지킨다.

### 토큰에는 허용 범위를 넣는다

Direct Access JWT가 scope만 담고 endpoint 범위를 담지 않은 것은,
토큰이 무엇을 할 수 있는지 서버가 다시 판단하지 않는 구조였다.
발급 때 허용된 대상 범위를 토큰에 넣고
검증 때 확인하면 요청 본문의 값이 권한을 넓힐 수 없다.

### 1-day diff는 같은 유형의 이웃 취약점을 찾는 출발점이다

저자는 보안 릴리스의 패치 주변에서 비슷한 패턴을
LLM에게 찾게 하는 방식으로 이 필드에 닿았다.
방어하는 쪽도 자기 패치 주변에서 같은
유형이 남아 있는지 같은 방식으로 점검할 수 있다.
