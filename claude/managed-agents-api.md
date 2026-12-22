# Claude Managed Agents API 개요

원문: [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview)

HN 토론: <https://news.ycombinator.com/item?id=47697641> (40점, 24개 댓글)

## 소개

Claude Managed Agents는 관리형 인프라에서
도는 사전 구성형 에이전트 하네스(harness)다.
에이전트 루프(agent loop), 도구 실행, 런타임을 직접 만드는 대신 Claude가 파일을
읽고, 명령을 실행하고, 웹을 탐색하고, 코드를 돌릴 수 있는 환경을 통째로 받는다.
하네스에는 프롬프트 캐싱(prompt caching)과
compaction 같은 성능 최적화가 내장되어 있다.

Anthropic은 Claude로 개발하는 방법을 둘로 나눈다.
Messages API는 모델에 직접 프롬프트를 보내는 방식이고,
맞춤형 에이전트 루프와 세밀한 제어가 필요할 때 맞는다.
Managed Agents는 오래 걸리는 작업과 비동기 작업에 맞는다.
제품 소개와 가격은 [Claude Managed Agents](claude-managed-agents.md)에,
상시 가동 에이전트를 만드는 방법은
[상시 가동 에이전트 구축](building-always-on-agents.md)에 따로 정리했다.

## 핵심 개념

Managed Agents는 네 가지 개념으로 구성된다.

| 개념        | 설명                                                                                           |
| ----------- | ---------------------------------------------------------------------------------------------- |
| Agent       | 모델, 시스템 프롬프트, 도구, MCP 서버, 스킬                                                    |
| Environment | 세션이 실행되는 곳의 설정. Anthropic이 관리하는 클라우드 샌드박스이거나 자체 인프라의 샌드박스 |
| Session     | 환경 안에서 특정 작업을 수행하고 결과물을 만드는 실행 중인 에이전트 인스턴스                   |
| Events      | 애플리케이션과 에이전트가 주고받는 메시지(사용자 턴, 도구 결과, 상태 업데이트)                 |

## 동작 방식

흐름은 다섯 단계다.

1. Agent를 만든다.
2. Environment를 만든다.
3. Session을 시작한다.
4. 이벤트를 보내고 응답을 스트리밍으로 받는다.
5. 조종(steer)하거나 중단한다.

Agent에는 모델, 시스템 프롬프트, 도구, MCP 서버, 스킬을 정의한다.
한 번 만들면 ID로 여러 세션에서 참조한다.
Environment는 클라우드 샌드박스에서 돌릴지,
자체 호스팅 샌드박스에서 돌릴지 정한다.
Session은 만들어 둔 agent와 environment를 가리키는 세션을 띄운다.
사용자 메시지를 이벤트로 보내면 Claude가 도구를 알아서 실행하고
결과를 서버 전송 이벤트(SSE, server-sent events)로 돌려준다.
이벤트 기록은 서비스가 보관하고, 전체를 다시 가져올 수 있다.
에이전트가 도는 동안 사용자 이벤트를 더 보내 방향을
안내하거나, 중단해서 방향을 바꾼다.

Agent를 한 번 정의해 두고 여러 Session이 참조한다는 점이 구조의 핵심이다.
설정은 Agent에, 실행 위치는 Environment에, 한 번의 작업은
Session에 나뉘어 있어서 같은 에이전트를 다른 환경에서
돌리거나 다른 에이전트를 같은 환경에서 돌릴 수 있다.

## 내장 도구

Claude가 쓰는 내장 도구는 네 가지다.

| 도구               | 하는 일                                                                          |
| ------------------ | -------------------------------------------------------------------------------- |
| Bash               | 샌드박스에서 셸 명령 실행                                                        |
| 파일 작업          | 샌드박스의 파일 읽기, 쓰기, 편집, glob, grep                                     |
| 웹 검색과 가져오기 | 웹 검색과 URL 내용 가져오기. 허용 목록이나 차단 목록으로 도메인을 제한할 수 있다 |
| MCP 서버           | 외부 도구 제공자에 연결                                                          |

전체 목록과 설정 옵션은 문서의 Tools 페이지가 다룬다.

## 쓰기 좋은 경우

문서는 다음 요구가 있는 워크로드에 Managed Agents가 맞는다고 말한다.

- 장시간 실행: 여러 번의 도구 호출로 몇 분에서 몇 시간 걸리는 작업
- 클라우드 인프라: 패키지가 미리 설치되고 네트워크가 되는 보안 샌드박스
- 자체 호스팅 실행: 규정 준수나 데이터 상주 요건을 맞추는 자체 샌드박스
- 자체 호스팅 서비스: 서비스 전체를 자체 인프라에서 운영
- 최소한의 인프라: 에이전트 루프, 샌드박스, 도구 실행 계층을 만들 필요가 없음
- 상태 유지 세션: 여러 상호작용에 걸쳐 유지되는 파일 시스템과 대화 기록
- 예약 실행: scheduled deployments로 cron 일정에 따라 반복 실행

## 베타 접근

Managed Agents는 베타이고, 모든 엔드포인트에
`managed-agents-2026-04-01` 베타 헤더가 필요하다.
SDK는 이 헤더를 자동으로 붙인다.
Anthropic은 출력 품질을 높이려고 릴리스 사이에 동작을 다듬을 수 있다고 밝힌다.

시작하려면 세 가지가 필요하다.

1. Claude Console에서 발급한 Claude API 키
2. 모든 요청의 `managed-agents-2026-04-01` 베타 헤더
3. Managed Agents 접근 권한(모든 API 계정에 기본 제공)

베타 안에서도 MCP 터널과 dreaming은 더 제한된 연구 프리뷰이고,
쓰려면 접근을 따로 신청해야 한다.
dreaming은 [에이전트 메모리 dreaming](agent-memory-dreaming.md)에서 다룬다.

## 지원 범위

### 모델과 플랫폼

문서는 Managed Agents가 모든 모델에서 베타라고 적는다.
지원 모델 목록에는 Fable 5.2, Mythos 5.2, Opus 5.5,
Sonnet 5.5, Haiku 5.5를 포함한 Claude 5 계열과 Opus 4.8,
4.7, 4.6, Sonnet 4.6, Haiku 4.5 같은 Claude 4 계열이 오른다.
플랫폼은 Claude API, Amazon Bedrock, AWS의 Claude Platform,
Google Cloud의 Claude 모델(Anthropic 관리형)이고 전부 베타다.
Bedrock 등 다른 플랫폼에서는 일부 기능과 세션 동작이
Claude API와 달라서 각 플랫폼 문서를 따로 봐야 한다.

### 데이터 처리

Managed Agents는 설계상 상태를 가진다.
세션은 오래 실행되고, 멈췄다가 깔끔하게 재개되며,
대화 기록과 샌드박스 상태와 결과물을 서버에 저장한다.
그래서 Zero Data Retention(ZDR)과 HIPAA BAA 대상이 아니다.
예외는 자체 호스팅 Managed Agents의 ZDR로, 그 경우 데이터를 직접 저장한다.
사용자는 API로 세션을 언제든 삭제할 수 있고, 올려 둔 파일도 따로 삭제할 수 있다.

해당 엔드포인트는 `/v1/agents`, `/v1/sessions`, `/v1/environments`다.

## 비평

### 상태를 서버에 두는 설계가 규정 준수의 문턱이 된다

이벤트 기록, 샌드박스 상태, 결과물을 서버가 보관하는
구조는 세션 재개와 다시 가져오기를 가능하게 하는 대가이기도 하다.
같은 구조 때문에 ZDR과 HIPAA BAA를 쓸 수 없어서,
의료나 엄격한 데이터 보존 정책이 있는 조직은 자체 호스팅 형태를 택해야 한다.
개요 문서는 이 선택지를 한 문단으로 짚고 자세한 내용을 다른 페이지로 넘긴다.

### 한도와 가격은 개요 밖에 있다

속도 제한과 브랜딩 지침은 reference 페이지로,
도구 설정은 Tools 페이지로 넘겨진다.
개요만 읽어서는 도입 비용과 동시 세션 수를 가늠할 수 없다.
요금 구조는 제품 소개 페이지에 있으며,
같은 서비스인데도 두 곳에서 서로 다른 성숙도를 말한다.
제품 소개는 Amazon Bedrock에서 공개 프리뷰라고
적고, 개요 페이지는 모든 플랫폼을 베타로 적는다.

### 하네스의 정체를 묻는 시선

qwertyuiop_는 에이전트가 원격 LLM과 통신하는 파이썬 스크립트에
프롬프트와 .md 파일의 메모리를 얹은 것 아니냐고 물었다.[^qwertyuiop_]
개요 문서의 설명도 이 질문에 가깝다.
에이전트 루프, 도구 실행, 샌드박스,
이벤트 기록 보관을 묶어 관리형으로 제공한다는 점이 개요가
내세우는 가치의 전부이고, 모델 외의 마법을 주장하지 않는다.
따라서 도입 판단은 이 묶음을 직접 만드는 비용과 비교하는 일이다.

### 제품 가짓수와 하네스 품질에 대한 우려

potsandpans는 Anthropic이 석 달마다 수십 가지 제품을
내놓는 것을 두고 장기 지원이 어떻게 될지 걱정하며,
우수한 하네스를 다듬는 일로 돌아가길 바란다고 적었다.[^potsandpans]
bad_haircut72는 Anthropic의 하네스가 낫지 않다고
평가했는데, Someone1234는 여러 하네스를 써 봤지만
Anthropic 것이 많은 것보다 낫다고 반박했다.[^bad_haircut72][^Someone1234]
베타 헤더에 날짜가 들어 있고 릴리스 사이에
동작이 바뀔 수 있다는 문서의 고지는 이 우려를 그대로 보여 준다.

## 체크리스트

- 베타 헤더 `managed-agents-2026-04-01`가 모든 요청에 붙는가(SDK 사용 시 자동)
- Agent를 한 번 만들고 ID로 재사용하고 있는가
- 세션 데이터가 서버에 남아도 되는가(아니면 자체 호스팅)
- 세션과 업로드 파일을 지우는 절차가 있는가
- 사용하려는 기능이 연구 프리뷰(MCP 터널, dreaming)가 아닌가
- Bedrock이나 Google Cloud에서 쓴다면 그 플랫폼 문서의 차이를 확인했는가

---

[^qwertyuiop_]: <https://news.ycombinator.com/item?id=47703214>

[^potsandpans]: <https://news.ycombinator.com/item?id=47700060>

[^bad_haircut72]: <https://news.ycombinator.com/item?id=47698601>

[^Someone1234]: <https://news.ycombinator.com/item?id=47699092>
