# Freehand: 모델에게 결정을 맡기는 에이전트 하네스

원문: [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://microsoft.github.io/FreeHand/)

HN 토론: <https://news.ycombinator.com/item?id=50770612> (449점, 205개 댓글)

GN 토론: <https://news.hada.io/topic?id=38425>

## 요약

Xi'an Jiaotong 대학, Zhejiang 대학, Fudan 대학,
Microsoft Research 소속 연구자들이 2026년 12월에 낸 논문의 프로젝트 페이지다.
논문은 arXiv 2612.02442로 인용되어 있고, 저자 일부는
Microsoft Research Asia 인턴 기간에 작업했다고 밝힌다.
핵심 주장은 bitter lesson, 곧 AI 시스템에 넣은 지식은
처음에는 도움이 되지만 결국 일반적 방법에 추월된다는
교훈이 이제 에이전트 하네스(harness)에도 왔다는 것이다.

저자들은 주류 하네스가 모델 대신 많은 것을 정한다고 본다.
프롬프트는 과제에 접근하는 방식을 지정하고, 도구 모음과 타임아웃은 행동 방식을
고정하며, 임계값 기반 compaction은 무엇을 기억할지 정한다.
이 결정은 모델이 과제를 보기 전에 정해지므로 약한 모델에게는 보조 장치지만
최전선 모델에게는 새장이 된다는 것이다.

### Freehand가 남기는 것

Freehand는 하나의 규칙으로 만든 범용 하네스다.
모델에게 셸, 자신의 기억, 계기판을 주고 나머지는 모델이 정하게 한다.

| 요소                 | 내용                                                                                                           |
| -------------------- | -------------------------------------------------------------------------------------------------------------- |
| 약 200단어 프롬프트  | 런타임이 어떻게 동작하는지만 설명하고 워크플로, 행동 규칙, 런타임 알림은 넣지 않는다.                          |
| 단일 bash 인터페이스 | 모델이 명령마다 타임아웃을 정하고 과제에 필요한 스크립트와 도구를 직접 만든다.                                 |
| 맥락 자기 관리       | 대화 기록이 모델이 고칠 수 있는 파일이어서 모델이 원할 때 오래된 출력을 지운다. 고정 임계값 compaction이 없다. |

### 결과

저자들은 5개 분야와 3개 최전선 모델 계열에서
Freehand가 더 낫고 더 싸고 더 빠르다고 보고한다.
각 모델 개발사의 자체 하네스(Codex, Claude Code,
Gemini CLI)를 11개 설정 모두에서 앞서고, 평균 5.1점 높고 비용은 45% 낮다고 한다.
통제된 나란히 재실험에서는 다른 하네스들이 17~62% 더 오래 걸렸다.
OpenCode, Pi, DeepSeek Harness, 워크플로와 타임아웃을
여전히 고정하는 bash 전용 하네스도 앞선다고 한다.
반면 낮은 등급 모델에서는 개발사의 하네스가 다시 이긴다.

한 벤치마크에서 모델만 바꾸는 비교는 이 전환을 보여 준다.
낮은 등급 세 모델에서는 개발사 하네스가 Freehand를 5.1~6.7점 앞서고,
최전선 세 모델에서는 순서가 뒤집혀 Freehand가 2.5~7.6점 앞선다.

### 요소를 하나씩 뺀 실험

논문은 GPT-6-astra로 Freehand의 요소를 바꾸어 보는 ablation도 했다.[^paper]
맥락 자기 관리를 90% 임계값 compaction으로
바꾸면 점수는 거의 같고 과제당 비용이 5~18% 늘었다.
Codex의 시스템 프롬프트와 도구를 되돌려 넣으면
점수가 2.5~3.8점 떨어지고 비용이 52~67% 늘었다.
저자들은 점수 하락과 비용 증가의 주된 원인이
지시형 프롬프트와 전용 도구라고 해석한다.[^paper]

API의 요청 크기 제한, 이미지 수 제한, 분류기 거부로 중단된 과제를 모두 빼고
다시 비교해도 Freehand는 개발사 하네스보다 평균 4.3점 앞섰다.[^paper]

### 설정별 점수와 비용

저장소 README의 표는 11개 설정에서 Freehand와
개발사 하네스의 점수와 과제당 비용을 나란히 적는다.[^repo]
Freehand가 모든 설정에서 점수가 가장 높고 비용이 가장 낮다.

| 벤치마크               | 모델            | Freehand        | 개발사 하네스                |
| ---------------------- | --------------- | --------------- | ---------------------------- |
| Terminal-Bench 4       | GPT-6-astra     | 57.1%, 3.34달러 | Codex 54.6%, 6.13달러        |
| Terminal-Bench 4       | Claude Opus 5.5 | 61.9%, 3.38달러 | Claude Code 54.9%, 4.91달러  |
| Terminal-Bench 4       | Gemini 4 Carbon | 57.1%, 8.76달러 | Gemini CLI 49.5%, 13.72달러  |
| Terminal-Bench Science | GPT-6-astra     | 63.8%, 8.54달러 | Codex 58.1%, 12.99달러       |
| Terminal-Bench Science | Claude Opus 5.5 | 55.2%, 8.16달러 | Claude Code 54.3%, 12.86달러 |
| Agents' Last Exam      | GPT-6-astra     | 67.5%, 2.06달러 | Codex 63.6%, 4.64달러        |
| Agents' Last Exam      | Claude Opus 5.5 | 66.5%, 1.20달러 | Claude Code 62.2%, 2.29달러  |
| OSWorld 2.1            | GPT-6-astra     | 76.2%, 4.51달러 | Codex 68.3%, 15.33달러       |
| OSWorld 2.1            | Claude Opus 5.5 | 80.1%, 2.09달러 | Claude Code 74.9%, 4.47달러  |
| AutomationBench        | GPT-6-astra     | 49.5%, 0.61달러 | Codex 44.8%, 0.89달러        |
| AutomationBench        | Claude Opus 5.5 | 54.4%, 0.19달러 | Claude Code 47.9%, 0.27달러  |

낮은 등급 모델에서는 Terminal-Bench 4의 순서가 뒤집힌다.[^repo]

| 모델                | 개발사 하네스          | Freehand |
| ------------------- | ---------------------- | -------- |
| GPT-6 Sol           | Codex 34.9%            | 29.2%    |
| Claude Sonnet 5.5   | Claude Code 41.6%      | 34.9%    |
| DeepSeek V4.1 Flash | DeepSeek Harness 28.9% | 23.8%    |

README는 Freehand가 최전선 모델을 위한 것이고
작은 모델에서는 그 모델 개발사의 하네스가 더 나을 수 있다고 안내한다.[^repo]

### 네 가지 사례

페이지는 네 개의 사례를 가까이서 보여 준다.
OSWorld의 한 과제에서 Codex는 20개 넘는 GUI 도구에
동작마다 호출을 써서 430번, 57.45달러를 쓰고 예약에 실패했다.
Freehand는 GUI 동작을 직접 쓴 스크립트로 묶고
오래된 스크린샷을 지우며 9.95달러에 예약을 마쳤다.
SEC 재무 파싱에서 OpenCode의 읽기 도구는 78쪽 신고서를 세 번째 호출에서
맥락에 올려 이후 모든 호출이 다시 보냈고 44번, 입력 909만 토큰, 13.09달러였다.
Freehand는 신고서를 디스크의 텍스트로 바꿔 필요한 재무제표만 검색해 27번,
116만 토큰, 2.66달러로 같은 점수를 냈다.
mini-swe-agent는 bash만 쓰지만 30초 고정 타임아웃에 긴 작업이 끊겨 확인하는
폴링이 334단계였고 호출은 403번, 71.45달러가 들었다.
Freehand는 타임아웃을 스스로 정해 한 번에 최대 24분을 기다리고
42번, 2.47달러에 끝냈다.
마지막 사례는 단백질 도킹 자세 순위를 매기는 무해한 구조 생물학 과제로, Codex의
시스템 프롬프트만 바꿔 넣었더니, 그 프롬프트에 생물 안전 조항이 없는데도 모델이
10번 중 10번 첫 턴에 거부했고 Freehand의 프롬프트에서는 10번 모두 수행했다.

저장소는 2026년 11월 17일에 만들어졌고 MIT 라이선스이며
2026년 12월 26일 기준 별 14,642개, fork 1,243개, 열린 이슈 611개다.[^repo]
README는 이 프로젝트를 Microsoft Research의 AgentOpt 시리즈의 하나로 소개한다.
이 시리즈는 에이전트 시스템의 부분마다 한 프로젝트씩 다루며 SkillLens,
SkillOpt, Resource2Skill, EnvOpt, EvalOpt, Freehand로 이루어진다.[^repo]

### 모델이 보는 것

README에 따르면 모델은 작업을 시작하기 전에 약 0.35K 토큰과 도구 하나만 본다.
매 턴이 끝난 뒤에는 맥락 크기, 캐시된 몫을 포함한 토큰,
비용, 경과 시간으로 이루어진 계기판을 본다.
자동 compaction은 선택 사항이며 기본은 꺼져 있고,
켜려면 설정의 Context 항목이나 `config.json`을 바꾼다.
이 compaction 구현은 pi에서 가져왔다.[^repo]

모델 쪽은 이렇게 작게 두고 사람 쪽은 완성해 두었다고 한다.
데스크톱 앱(베타), 브라우저 인터페이스(`freehand web`),
터미널 인터페이스가 있고, `freehand acp`는 같은 에이전트를
ACP v1로 편집기와 다른 로컬 클라이언트에 노출한다.[^repo]

### 설치와 사용

macOS, Linux와 미리보기 상태의 네이티브 Windows를 지원하고,
WSL2의 Linux에서도 돈다.
PyPI로 설치하려면 Python 3.10 이상이 필요하며,
PyPI의 0.1.6에는 Windows 지원이 들어 있지 않다.[^repo]

```bash
curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh
# 또는 PyPI에서 설치
pip install freehand-ai
```

시작하는 명령은 다음과 같다.[^repo]

```bash
freehand login                        # ChatGPT Plus·Pro 로그인, 또는 API 키
freehand                              # 현재 디렉터리에서 대화형 세션
freehand -c                           # 마지막 세션 이어 가기
freehand -p "fix the failing test"    # 비대화형 실행, 마지막 요약은 stdout
freehand web                          # 같은 세션을 브라우저 창에서
```

데스크톱 앱은 선택 사항이며 베타다.
서명하지 않은 미리보기 설치 파일(macOS Apple Silicon, Linux)이 GitHub Releases에
있고, 서명과 notarization을 거친 macOS 빌드는 아직 공개되지 않아서
Freehand.app을 Applications에 옮긴 뒤 격리 속성을 한 번 지워야 연다.[^repo]

### 지원하는 모델 제공자

| 제공자                                    | 로그인 방법                                                           |
| ----------------------------------------- | --------------------------------------------------------------------- |
| OpenAI(기본)                              | ChatGPT Plus·Pro 플랜으로 `freehand login`, 또는 API 키               |
| Anthropic                                 | `freehand login anthropic`                                            |
| GitHub Copilot(실험적)                    | 선택 SDK를 설치한 뒤 `freehand login copilot`                         |
| Amazon Bedrock                            | `freehand login bedrock`(Claude) 또는 `bedrock-openai`, API 키와 리전 |
| Azure OpenAI, Claude in Microsoft Foundry | `freehand login azure` 또는 `azure-claude`                            |
| Google Vertex AI                          | `freehand login vertex`(Gemini) 또는 `vertex-claude`                  |
| OpenAI 호환 Chat Completions API          | `--provider openai-chat`에 `--api-base`와 `--api-key-env`를 지정      |
| LiteLLM 같은 gateway                      | GPT, Claude, Gemini를 키 하나로 쓰는 방법이 docs/gateway.md에 있다    |

실행 중인 세션에서는 `/model`로 모델과 제공자를 함께 바꾼다.[^repo]

### 상태와 보안

README는 첫머리에서 상태가 알파이고 Freehand에는 sandbox가 없다고 밝힌다.
모델의 명령은 사용자의 권한으로 실행되고 먼저 묻지 않으며,
신뢰할 수 없는 코드는 컨테이너나 VM에서 돌리라고 안내한다.
저장소 내용은 신뢰할 수 없는 입력으로 다루고,
`AGENTS.md`와 프로젝트 스킬은 사용자가 신뢰한 폴더에서만 불러온다.
telemetry는 없고 설정한 모델 서비스와 MCP 서버하고만 통신한다.[^repo]

## 분석

### 하네스를 모델의 구속으로 다시 정의한다

논문은 하네스를 모델의 능력을 돕는 장치가
아니라 모델의 결정을 앞서 막는 장치로 본다.
이 정의에서는 하네스에 규칙이 많을수록 모델의 선택지가 줄어든다.
강한 모델일수록 과제를 보고
내리는 결정이 사전 규칙보다 낫다는 가정이 이 구도의 바탕이다.

### 모델 강도에 따라 순서가 뒤집힌다

가장 흥미로운 부분은 낮은 등급 모델에서는 개발사 하네스가 이기고
최전선 모델에서는 Freehand가 이긴다는 비교다.
단순한 하네스가 늘 낫다는 주장이 아니라 하네스의
최적점이 모델 능력에 따라 이동한다는 주장이다.
모델이 강해질수록 가장 적게 결정하는 하네스가 최선이라는 결론이 여기서 나온다.

### 비용의 절감은 호출 구조에서 나온다

사례의 비용 차이는 모델이 아니라 호출 구조에서 생긴다.
GUI 동작마다 호출하는 도구 모음, 파일 전체를 맥락에 올리는 읽기 도구,
고정 타임아웃은 모두 호출 수와 토큰을 늘린다.
Freehand는 이를 스크립트와 검색,
자체 타임아웃으로 바꿔 같은 일을 훨씬 적은 호출로 끝낸다.

## 비평

### 자체 평가이고 일부 사례는 한 번의 실행이다

점수와 비용은 저자들이 보고한 값이다.
페이지도 네 사례 가운데 앞의 세 개는 단일 실행이라고 밝힌다.
호출 수와 비용의 극적인 차이가 평균적 차이를
대표하는지는 한 번의 실행으로 알 수 없다.

HN의 pointlessone은 비용이 API 토큰 가격으로 계산되었지만
개발사 하네스는 크게 할인된 토큰으로 제공된다며,
그 점을 반영한 비용 비교가 궁금하다고 적었다.[^pointlessone]
agentdev001은 캐시 재사용을 걱정했고,
논문이 편집으로 접두를 바꿀 때 부분 캐시 재구축을 치른다고
하면서 그 비용이 시험에서 얼마였는지 밝히지 않았다고 했다.[^agentdev001]
richardcrng는 캐시를 깨고도 총비용이 싸다는 점이
흥미로운 발견이라고 답했다.[^richardcrng]

### 하네스 비교에서 설정의 공정성이 보이지 않는다

ablation은 프롬프트와 도구를 되돌렸을 때의 손해를 보여 주지만
GPT-6-astra와 벤치마크 두 개에 한정된다.[^paper]
프롬프트와 도구를 한꺼번에 되돌렸으므로
둘 가운데 어느 쪽의 영향이 큰지는 나뉘지 않는다.
비교 대상 하네스마다 최적 설정을 찾았는지도 분명하지 않다.

HN의 carlosneves는 가장 비슷한 하네스인 mini-swe-agent가
모든 막대 그래프에 들어가지 않은 이유를 물었다.[^carlosneves]
akho는 비교 대상이 모두 벤치마크에 맞추는 개발사 하네스이고 비용을 줄이려는
노력은 하지 않는다며, 실제로 노력하는 하네스와 비교하면 어떨지 물었다.[^akho]
darkxanthos는 선택한 LLM이 이길 가능성을 가장 크게 주려는
설계라고 해석했다.[^darkxanthos]
maltalex는 Codex와 Claude Code는 시험했는데
Microsoft의 자체 GitHub Copilot은 빠졌다는 점이 흥미롭다고 적었다.[^maltalex]
veeti는 자사 하네스를 뺀 나머지 중에서는 Pi가
5개 벤치마크 가운데 4개에서 점수가, 5개 모두에서 비용이 가장 낫다고
읽었고, 시험에서 code mode를 켰는지도 궁금해했다.[^veeti]

### 거부 사례가 보여 주는 범위

zdock 사례에서 Codex의 프롬프트에는 생물 안전 조항이 없었는데도
모델이 무해한 과제를 거부했다.
논문은 긴 지시형 프롬프트가 거부의 경계를 옮긴다고 해석한다.[^paper]
과제 하나를 10번 실행한 결과이므로,
긴 프롬프트가 언제나 과잉 거부를 늘린다고 말하기는 어렵다.
짧은 프롬프트가 위험한 요청에서는 어떻게 동작하는지도 이 사례로는 알 수 없다.
README가 sandbox가 없고 명령이 묻지 않고 실행된다고
경고하는 만큼, 안전 장치는 실행 환경에서 따로 마련해야 한다.[^repo]

### 캐시 만료와 실제 비용

Misha Strebkov는 NATS 서버의 버그 두 개를 Claude Fable 5.2로
고치게 하여 Freehand 0.1.4와 Claude Code를 비교했다.[^strebkov]
두 하네스는 6번씩 모두 성공했지만
Freehand가 시간은 81%, 비용은 16% 더 들었다.[^strebkov]
모델이 긴 테스트를 7~14분씩 기다리는 동안 5분짜리 프롬프트 캐시가 만료되어,
대화 전체를 다시 쓰는 비용이 생겼기 때문이다.[^strebkov]
이 실험은 셀마다 3번 실행한 작은 규모이고,
Freehand 0.1.6은 명령이 도는 동안 캐시를 유지하는 수정을 넣었다.[^strebkov]
타임아웃을 모델에게 맡기려면 그 결정의 비용을
모델이나 하네스가 알아야 한다는 사례다.

HN의 kluyg는 Fable 5.2에서 Freehand가 개발사 하네스보다 못했다며,
독립적인 검증을 기다려야 한다고 적었다.[^kluyg]

### 모델 개발사 하네스를 기준선으로 삼는다

기준선이 모델 개발사의 하네스인 이유는 같은
모델에 맞춘 최선이라는 가정 때문이다.
그러나 그 하네스가 벤치마크 과제에 맞춰 설계되지 않았을 수 있고,
제품으로서의 안전과 다기능을 함께 고려한 결과일 수 있다.
같은 잣대에서의 점수 비교가 제품 가치의
비교와 같지 않다는 점을 글은 다루지 않는다.

## 인사이트

### 하네스의 일은 줄이는 방향이 아니라 계기판을 주는 방향이다

Freehand의 세 요소 가운데 가장 특징적인 것은
모델에게 비용과 시간과 맥락의 계기판을 준다는 점이다.
규칙을 줄이는 대신 모델이 자기 상태를 알 수 있게 하는 정보를 준다.
결정을 모델에게 넘기려면 결정에 필요한 정보도 함께 넘겨야 한다는 조건이 보인다.

### 모델이 강해질수록 평가 기준도 바뀐다

낮은 등급에서 개발사 하네스가 이기는 현상은
하네스 비교가 모델 등급에 의존한다는 뜻이다.
하네스를 비교한 결과를 모델 세대가 바뀐 뒤에도 쓸 수 있다고
가정하면 오판할 수 있다.
따라서 하네스 평가는 모델 세대별로 다시 해야 한다.

### 안전 장치의 위치가 하네스에서 다른 곳으로 옮겨 간다

하네스가 결정을 적게 할수록 안전을 위한 제약은
모델 자체나 실행 환경으로 옮겨 간다.
하네스를 얇게 만들면 그 책임을 누가 지는지가 비어 버린다.
이 이동을 의도적으로 설계하지 않으면 안전이 빠진 채 성능만 남는다.

kzrdude는 이런 에이전트가 얼마나 문제를 일으킬 수 있는지 설명하지 않고
잘 모르는 사람에게 설치를 말리지도 않는다며, docker 같은 해법을
기본으로 제공해야 한다고 했고 자신은 podman을 쓴다고 했다.[^kzrdude]
README의 경고와 컨테이너 안내가 이 요구에 어느 정도 답하지만
기본 실행 환경이 격리되어 있지는 않다.
kixiQu는 허용할 것은 자동 승인하고 나머지는 사람에게 묻는 일이
bash를 분석하는 방식으로는 구조화된 인터페이스보다 어렵다고 썼다.
같은 일을 반복할 때 비싼 모델이 같은 맥락을 매번 다시 찾지 않게 하는
스킬이나 기억 관리도 가치가 있어서, 이런 평가가
하네스의 요점을 대표하는지 의심스럽다고 했다.[^kixiQu]

선행 사례를 짚는 반응도 있었다.
leobg는 셸, 기억, 계기판을 주고 나머지를 모델에 맡긴다는 규칙이 Zechner가
Pi를 만들 때의 통찰과 같고 Pi는 기억까지 깎아 냈다고 적었다.[^leobg]
andai는 24줄짜리 PHP 도구, Zechner의 최소 코딩 에이전트,
mini-swe-agent 팀의 50줄 Python 에이전트를 선행 사례로 들었다.[^andai]
richardcrng는 Freehand의 수정 가능한 기억이 캐시 적중보다 모델의
자율을 앞세워 다음 턴에 들어갈 기록을 에이전트가
고치게 하는 것이라고 정리했다.[^richardcrng-memory]
신규성은 개별 요소보다 이들의 결합과 측정에 있다는 해석으로 이어진다.

pshirshov는 가벼운 도구 모음은 좋지만 자체 인프라에서는
도구가 탐색을 줄여 줘서 bash보다 값지다고 썼고,
20편 넘는 에이전트 기억 논문의 결과를 재현하지 못했다고 했다.[^pshirshov]
이는 범용 셸이 맞춤 도구보다 늘 낫지는 않다는 경계를 가리킨다.
schmuhblaster는 앞선 댓글이 소개한 Lisp 기반 Autolith와 같은 원리를
Prolog로 구현한 것이 DeepClause라고 덧붙였다.[^schmuhblaster]
실행 중에 에이전트가 하네스를 고치게 하는
발상이 여러 언어에서 따로 시도되고 있다는 뜻이다.

### 셸 중심 설계와 MCP의 자리

bash 하나를 주는 설계는 MCP를 어떻게 볼지라는 논쟁으로 이어졌다.
lelanthran은 샌드박스를 어떻게 하느냐는 질문이 모든 에이전트에
MCP 클라이언트를 어떻게 주느냐는 질문과 같다는 주장이 순환 논리라고 반박했다.
에이전트가 bash로 어떤 명령이든 실행할 수 있다면 MCP가 정말 필요한지 되물었고,
MCP가 막다른 길이라는 확신이 들기 시작했다고 썼다.[^lelanthran]
noahjk는 도구 여러 개를 스크립트 실행 도구 하나로
바꾼 Cloudflare의 code mode 글에 공감하면서, code mode에서
MCP 도구 발견이 왜 불리한지는 이해하지 못하겠다고 물었다.[^noahjk]

Freehand 자체는 MCP를 배제하지 않는다.
README는 Freehand가 설정한 MCP 서버하고도 통신한다고 적는다.[^repo]
따라서 쟁점은 MCP의 유무가 아니라 도구 목록을 모델이 보기 전에 미리 정해 두느냐,
모델이 스크립트로 직접 만들게 하느냐다.
앞의 사례에서 GUI 동작마다 도구를 호출한 Codex와 스크립트로 묶은
Freehand의 비용 차이가 이 쟁점의 비용을 보여 준다.

---

[^repo]: GitHub, [microsoft/FreeHand](https://github.com/microsoft/FreeHand), 2026-12-26

[^paper]: arXiv, [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/html/2612.02442), 2026-12-09

[^strebkov]: Misha Strebkov, [Don't sleep on it: Freehand vs Claude Code on two real bug fixes](https://strebkov.dev/posts/freehand-vs-claude-code/), 2026-12-09

[^kluyg]: <https://news.ycombinator.com/item?id=50838515>

[^pointlessone]: <https://news.ycombinator.com/item?id=50779440>

[^agentdev001]: <https://news.ycombinator.com/item?id=50773035>

[^richardcrng]: <https://news.ycombinator.com/item?id=50773656>

[^carlosneves]: <https://news.ycombinator.com/item?id=50771753>

[^akho]: <https://news.ycombinator.com/item?id=50776251>

[^darkxanthos]: <https://news.ycombinator.com/item?id=50775441>

[^leobg]: <https://news.ycombinator.com/item?id=50771653>

[^andai]: <https://news.ycombinator.com/item?id=50779006>

[^richardcrng-memory]: <https://news.ycombinator.com/item?id=50771775>

[^pshirshov]: <https://news.ycombinator.com/item?id=50774567>

[^maltalex]: <https://news.ycombinator.com/item?id=50780073>

[^veeti]: <https://news.ycombinator.com/item?id=50783592>

[^kzrdude]: <https://news.ycombinator.com/item?id=50782439>

[^kixiQu]: <https://news.ycombinator.com/item?id=50785301>

[^schmuhblaster]: <https://news.ycombinator.com/item?id=50783830>

[^lelanthran]: <https://news.ycombinator.com/item?id=50781977>

[^noahjk]: <https://news.ycombinator.com/item?id=50780277>
