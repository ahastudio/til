# Bifrost

<https://www.getmaxim.ai/>

<https://github.com/maximhq/bifrost>

## 소개

Go로 작성된 초고속 엔터프라이즈 AI 게이트웨이다.
OpenAI, Anthropic, AWS Bedrock, Google Vertex AI 등 23개 이상의
AI 제공자를 단일 OpenAI 호환 API로 통합한다.
추가 지연시간 11µs, 5,000 RPS에서 100% 성공률을 성능 지표로 제시한다.
Apache 2.0 라이선스.

저장소가 홈페이지로 등록한 주소는 www.getmaxim.ai이다.

## 주요 기능

### 라우팅 및 안정성

- 여러 API 키와 제공자 간 지능형 부하 분산
- 자동 장애 조치로 다운타임 없는 페일오버
- 시맨틱 유사도 기반 응답 캐싱으로 비용·지연시간 절감

### 멀티모달 지원

텍스트, 이미지, 오디오, 스트리밍을 모두 지원한다.
MCP(Model Context Protocol)를 통해 AI가 외부 도구를 사용할 수 있다.

### 엔터프라이즈 기능

- 계층적 예산 관리 및 비용 제어
- Google·GitHub SSO 통합 인증
- Prometheus 메트릭, 분산 추적, 포괄적 로깅
- HashiCorp Vault 통합

## 아키텍처

```text
core/            핵심 기능 (providers/, schemas/)
framework/       데이터 지속성 (configstore/, logstore/, vectorstore/)
transports/      HTTP 게이트웨이
plugins/         확장 시스템
```

언어 구성: Go 74.6%, TypeScript 16.9%, Python 4.8%.

## 시작하기

```bash
npx -y @maximhq/bifrost
```

또는 Docker로 배포 후 `http://localhost:8080` 웹 UI에서 구성한다.
기존 OpenAI SDK 코드에서 엔드포인트만 변경하는 드롭인 교체 방식을 지원한다.

## 분석

LiteLLM 대비 50배 빠르다는 주장은 Go 기반 구현의 이점에서 온다.
LiteLLM이 Python으로 작성되어 있어 단순 프록시 레이어에서도
인터프리터 오버헤드가 있는 반면, Bifrost는 컴파일 언어로 레이턴시를 최소화한다.
시맨틱 캐싱은 단순 키-값 캐시와 달리 의미론적으로
유사한 요청을 같은 캐시 항목으로 처리해 캐시 히트율을 높인다.

## 비평

README는 t3.xlarge에서 5,000 RPS로 잰 추가 지연 11µs를 제시하지만,
50배라는 비교는 상대의 설정과 부하 조건이 함께 있어야 판단할 수 있다.
시맨틱 캐싱은 벡터 유사도 계산 자체에 비용이 들기 때문에
짧은 요청이 많은 워크로드에서는 오히려 역효과가 날 수 있다.
AI 게이트웨이 시장은 LiteLLM, Portkey, OpenRouter, AWS API Gateway 등 경쟁자가
많고, 오픈소스 프로젝트로서 장기 유지보수 지속성은 미지수다.

## 인사이트

### 게이트웨이 속도의 작은 몫

README의 같은 시험에서 제공자의 응답까지 합친 평균 지연은 1.61초다.
게이트웨이가 더한 11µs는 그 십만분의 일도 되지 않는다.
비교 대상이 50배 느려 550µs를 쓴다고 해도 사용자는 차이를 느끼지 못한다.
이 수치가 뜻을 갖는 곳은 응답 속도가 아니라 같은 서버로 처리할 수 있는 요청
수이고, 대부분의 팀에는 장애 전환이 정확히 동작하는지가 더 중요한 선택 기준이다.

### 비용 절감이 정확성 문제로 바뀌는 지점

semantic caching은 뜻이 비슷한 질문에 저장된 답을 돌려주므로,
비용 기능처럼 보여도 답의 내용을 바꾼다.
vCache 논문은 모든 요청에 같은 유사도 기준을 쓰는 방식이 정확성을
보장하지 못하고 예상하지 못한 오류율을 낳는다고 지적한다.[^vcache]
“환불되나요”와 “환불 안 되나요”처럼 표현은 가깝고
답은 달라야 하는 질문이 문제가 된다.
Bifrost 문서는 의미 검색 모드에서 guardrail보다 캐시가 먼저 실행되어,
가려야 할 내용까지 embedding 제공자에게 전달된다고 밝힌다.[^bifrost-cache]
기본은 완전히 같은 요청만 재사용하는 방식으로 두고,
의미 기반 재사용은 틀려도 되는 용도에만 켜는 편이 맞다.

### 제공자 장애와 게이트웨이 장애의 교환

여러 제공자를 한 곳에서 다루면 제공자 하나의 장애에는 강해진다.
그 대신 모든 요청과 모든 API 키가 지나는
게이트웨이가 새로운 단일 장애 지점이 된다.
보안에서도 같은 일이 생긴다.
GitLab의 AI Gateway에서는 요청 목적지를 바꿀 수 있는 취약점으로 Anthropic과
OpenAI의 프로덕션 키를 빼낼 수 있었다고 한 연구자가 보고했다.[^gitlab-key]
게이트웨이를 도입한다면 모델 전환보다 먼저 목적지 주소의 허용 목록,
키별 지출 한도, 게이트웨이가 멈췄을 때의 우회 경로를 정해야 한다.

---

[^vcache]: arXiv, [vCache: Verified Semantic Prompt Caching](https://arxiv.org/abs/2502.03771), 2025-02-06

[^bifrost-cache]: Bifrost, [Semantic Caching](https://docs.getbifrost.ai/features/semantic-caching)

[^gitlab-key]: Seokchan Yoon, [2026년 2월, GitLab의 Claude, OpenAI API KEY가 유출된 사건에 대하여](https://new-blog.ch4n3.kr/gitlab-llm-api-key-leak/), 2026-12-01
