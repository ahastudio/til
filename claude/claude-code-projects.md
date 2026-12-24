# Claude Code Projects

원문: [Let Claude coordinate ongoing work with Projects - Claude Code Docs](https://code.claude.com/docs/en/claude-projects)

HN 토론: <https://news.ycombinator.com/item?id=50492141> (101점, 99개 댓글)

## 소개

Claude Code의 프로젝트는 Claude와 이어 가는 대화 하나이다.
사용자가 그 대화에 할 일을 적으면 Claude가 작업마다 thread를
하나씩 시작하고, 진행 상황을 추적해 결과를 알려 준다.
thread는 저마다 독립된 Claude Code 세션이며 여러 개가 동시에 돈다.
기본값은 클라우드에서 도는 cloud session이라 노트북을 덮어도 작업이 계속된다.

Anthropic은 2026년 9월 17일에 이 기능을 일부 Pro,
Max 사용자에게 베타로 공개했다.[^blog]
현재는 Pro, Max, Ultra, Team, Enterprise 요금제에서 public beta로 제공한다.
Claude Code 팀의 Boris Cherny는 사람들이 세션을 여러 개 띄우기 시작하면서
주의가 쪼개지고 관리가 어려워진 것이 출발점이었다고 설명한다.[^bcherny]

### 이름이 같은 두 기능

claude.ai에는 예전부터 프로젝트라는 기능이 있었다.
Anthropic은 예전 것을 classic project라고 부른다.
두 기능은 이름만 같고 하는 일이 다르다.

| 구분   | classic project                  | 새 프로젝트                           |
| ------ | -------------------------------- | ------------------------------------- |
| 정체   | 대화와 참고 파일을 묶은 공간     | Claude가 작업을 나눠 맡기는 대화 하나 |
| thread | 없음                             | 있음                                  |
| 결과물 | 대화 속 답변                     | 브랜치, pull request, 파일            |
| 공유   | Team, Enterprise에서 가능[^help] | 불가능, 만든 사람만 사용              |

**New project** 창에 **Project coordinator** 스위치가
보이면 켜 두어야 새 프로젝트가 된다.
끄면 classic project가 만들어진다.

### 쓸 수 있는 곳

claude.ai/code, 데스크톱 앱의 Code 탭, iOS와 Android의 Claude 앱에서 쓴다.
터미널 CLI, VS Code 확장, JetBrains 플러그인에서는 쓸 수 없다.
Cherny는 2026년 11월에 CLI 지원을 작업하고 있다고 답했다.[^bcherny-cli]

| 요금제          | 상태                                                                             |
| --------------- | -------------------------------------------------------------------------------- |
| Pro, Max, Ultra | 단계적으로 공개 중. 메뉴가 없으면 waitlist에 등록                                |
| Team            | Owner가 켜고 끈다. 조건이 맞는 조직은 2026-12-17부터 기본으로 켜지기 시작[^team] |
| Enterprise      | Owner가 켜야 한다. Lite를 제외한 seat에서 사용                                   |

메뉴는 왼쪽 사이드바의 **Projects**이고, 보이지 않으면 **More** 안에 있다.
브라우저에서는 <https://claude.ai/code/projects/browse>로 바로 갈 수 있다.

## 구성 요소

| 요소              | 하는 일                                                                    |
| ----------------- | -------------------------------------------------------------------------- |
| 프로젝트 대화     | Claude가 coordinator로서 요청을 받고, thread로 나누고, 추적한다            |
| thread            | 작업 하나를 맡는 별도 세션. 자기 context window를 갖고, 끝나면 보고한다    |
| Overview          | thread를 상태별로 모아 보여 주는 옆 창                                     |
| Context           | 사용자가 넣은 파일과 thread가 만든 파일을 모은 탭                          |
| 프로젝트 지침     | 모든 새 thread와 coordinator에게 전달하는 글                               |
| 프로젝트 메모리   | 요구 사항, 결정, 주의점을 파일로 쌓아 두는 곳                              |
| cloud environment | thread의 네트워크 접근, 환경 변수, network secret, 설치 도구를 정하는 설정 |

coordinator는 thread가 보고한 내용을 읽을 뿐,
중간 과정을 하나하나 보지는 않는다.
그래서 자세한 결과를 확인하거나 방향을 바로잡으려면 해당 thread를 열어야 한다.

cloud thread는 저장소를 각자의 sandbox에 복제하고 자기 브랜치에서 작업한다.
파일을 서로 덮어쓰지 않으므로 워크트리가 필요 없다.
다만 두 thread가 같은 코드를 고치면 일반 pull
request처럼 병합 충돌이 나고, 그때 해결해야 한다.[^blog]

## 언제 쓰는가

세션 하나로 끝나지 않는 목표가 있고, 거기서 할 일이 계속 나올 때 맞는다.

| 잘 맞는 일                | 예                                                  |
| ------------------------- | --------------------------------------------------- |
| 여러 저장소에 걸친 목표   | 모든 서비스를 새 린트 설정으로 옮기기               |
| 계속 일이 들어오는 영역   | 한 서비스의 버그, 스택 트레이스, 리뷰 요청          |
| 세션보다 큰 구현이나 이전 | 명세대로 만들기, 지원이 끝나는 ORM 걷어내기         |
| 코드가 아닌 일            | 계약서 묶음이나 고객 문의 자료를 두고 계속 질문하기 |

다음 경우에는 다른 기능이 낫다.

| 상황                                   | 대신 쓸 것                      |
| -------------------------------------- | ------------------------------- |
| 세션 하나로 끝나는 일                  | cloud session을 직접 시작       |
| 모든 작업에 내 컴퓨터가 필요한 일      | 로컬 세션, 여러 개면 agent view |
| 대화 없이 주기적으로 반복하는 일       | 클라우드 예약 작업              |
| 여러 사람이 Slack에서 함께 지시하는 일 | Claude Tag                      |

작업 일부만 내 컴퓨터가 필요하다면 프로젝트를 그대로 쓰고,
그 thread만 [내 컴퓨터에서 실행](#내-컴퓨터에서-thread-실행하기)하면 된다.

### 다른 병렬 기능과의 차이

여러 작업을 동시에 돌리는 방법은 다섯 가지이다.[^agents]
누가 나누고 추적하는지, 어디서 도는지가 다르다.

| 기능                     | 조율하는 쪽      | 특징                                                                 |
| ------------------------ | ---------------- | -------------------------------------------------------------------- |
| 서브에이전트(subagent)   | 세션 안의 Claude | 곁가지 작업을 하고 요약만 돌려준다                                   |
| agent view               | 사용자           | 내 컴퓨터의 백그라운드 세션을 한 화면에서 본다                       |
| 에이전트 팀(agent teams) | 리더 세션        | 작업 목록을 공유하고 서로 메시지를 보낸다. 실험 기능이며 기본은 꺼짐 |
| dynamic workflow         | 스크립트         | 많은 서브에이전트를 돌리고 결과를 교차 확인한다                      |
| 프로젝트                 | coordinator      | 며칠에서 몇 주 이어지는 일을 클라우드에서 돌린다                     |

thread도 자기 안에서 서브에이전트를 쓸 수 있다.
일이 많다는 이유만으로 프로젝트가 필요한 것은 아니다.
세션을 직접 띄우고 챙기는 부담을 Claude에게 넘기고 싶을 때 쓴다.

## 시작하기

### 준비

코드를 다루는 프로젝트라면 GitHub 설정이 먼저이다.

1. 저장소에 푸시 권한이 있는 GitHub 계정을 claude.ai에 연결한다.
2. 저장소에 Claude GitHub 앱을 설치한다(조직 저장소는 조직 소유자만 가능).
3. 조직이 SAML SSO를 강제하면 GitHub를 다시 연결하면서 Claude 앱을 승인한다.

저장소는 github.com에 있어야 한다.
GitHub Enterprise Server, GitLab, Bitbucket은 지원하지 않는다.
저장소 없이 문서만 올려도 프로젝트를 쓸 수 있다.

기본 cloud environment는 흔한 패키지 저장소에 이미 접속할 수 있다.
다른 도메인, 비밀 값, 추가 도구가 필요할 때만 손보면 된다.

### 만들기

1. **Projects**에서 **New project**를 누른다.
2. 이어지는 일 한 갈래로 범위를 잡고 이름을 적는다.
3. 목표를 한 줄로 적는다(나중에 넣어도 됨).
4. **Context**에 저장소, 파일, 폴더, Google Drive 폴더를 추가한다.
5. **Create project**를 누른다.

첫 프로젝트에서는 만들자마자 Claude가 먼저 움직일 수 있다.
저장소를 살펴보는 thread를 시작하거나,
추가할 저장소와 예약 작업을 **Setup recommendations**로 제안한다.
이 동작도 사용량에 들어가며, 사용자가 먼저 메시지를 보내면 일어나지 않는다.

제안 항목은 모두 켜진 상태로 나온다.
필요 없는 것을 끈 다음 **Update setup**을 눌러야 원하는 것만 들어간다.

### 첫 작업을 보내기 전에

1. [프로젝트 지침](#프로젝트-지침)을 쓴다.
2. 작은 일감 하나만 보내고, 끝나면 thread를 열어 결과를 읽는다.
3. 설정의 **Threads**에서 모델과 reasoning effort를 확인한다.
4. Claude에게 thread를 먼저 제안하고 한 번에 두세 개만 돌리라고 말한다.

읽을 때는 thread가 무엇을 가정했고 어떻게 보고했는지를 본다.
결과가 마음에 들면 동시 실행 제한을 푼다.

접근 권한이나 지침에 빈틈이 있으면 모든 thread가 같은 곳에서 틀린다.
하나로 먼저 확인하면 그 비용을 한 번만 치른다.

### 하던 일 옮기기

| 메뉴                    | 동작                                         | 원본                |
| ----------------------- | -------------------------------------------- | ------------------- |
| **Continue in project** | Claude가 세션을 읽고 프로젝트에서 이어받는다 | 그대로 남는다       |
| **Move to project**     | 채팅이나 세션의 사본이 thread가 된다         | 보관함으로 옮겨진다 |

**Continue in project**는 Team과 Enterprise에서 보이지 않고,
**Move to project**는 Enterprise에서 쓸 수 없다.
Enterprise에서는 세션의 브랜치를 푸시하고
저장소를 프로젝트에 추가한 뒤 브랜치 이름을 알려 준다.

**Move to project**로 보관된 원본은 빠르면 14일 뒤에 자동으로 지워진다.
cloud session은 14일 안에 보관을 풀면 남길 수 있지만,
채팅은 삭제를 막을 수 없다.

데스크톱 앱에서 로컬 세션을 옮기면 대화만 넘어가고
도구 출력과 폴더의 코드는 넘어가지 않는다.
옮기기 전에 브랜치를 푸시하고 저장소를 추가해야 한다.

## 일 시키기

### 요청이 나뉘는 방식

- 간단한 질문은 대화에서 바로 답한다.
- 새 일은 새 thread나 그 영역을 맡고 있던 thread로 간다.
- 서로 무관한 일을 한 메시지에 적으면 각각 다른 thread가 된다.

배정이 마음에 들지 않으면 대화에서 말하면 된다.
자주 쓸 만한 지시는 다음과 같다.

| 바꾸고 싶은 것 | 지시 예                                       |
| -------------- | --------------------------------------------- |
| 시작 방식      | thread를 먼저 제안하고 내 승인을 기다려 줘    |
| 동시 실행 수   | 한 번에 두 개까지만 돌려 줘                   |
| thread 재사용  | 같은 영역의 후속 작업은 기존 thread에 맡겨 줘 |
| 보고 빈도      | 끝났거나 막혔을 때만 알려 줘                  |
| pull request   | 계획을 보여 주기 전에는 열지 마               |
| 조사만 하기    | 문제만 알려 주고 아직 고치지 마               |
| 바로 답하기    | thread를 만들지 말고 여기서 답해 줘           |

Claude는 이런 선호를 프로젝트 메모리에 저장하고 이후 cloud thread에서도 따른다.
그러나 지시일 뿐 강제 설정이 아니어서,
동시 실행 수를 정해도 엄격한 상한이 되지는 않는다.

### Overview에서 확인하기

| 묶음                 | 들어 있는 thread                      | 할 일              |
| -------------------- | ------------------------------------- | ------------------ |
| **Ready for review** | pull request가 리뷰를 기다림          | 리뷰한다           |
| **Waiting on you**   | 답변이나 승인을 기다리거나 실패함     | 열어서 답한다      |
| **Working**          | 실행 중                               | 없음               |
| **Landing**          | merge queue에 있거나 자동 병합 승인됨 | 없음               |
| **Idle**             | 끝났고 기다리는 것이 없음             | 결과를 읽는다      |
| **Resolved**         | 완료 처리됨                           | 필요하면 다시 연다 |

일주일 동안 활동이 없는 thread는 자동으로 **Resolved**가 된다.
데스크톱 앱은 대화에 글이 올라오거나, thread에서 오류가 나거나,
사용자의 입력이 필요할 때 알림을 보낸다.
브라우저에서는 옆 창 버튼에 찍힌 점으로 확인한다.

### thread에 직접 들어가기

thread를 열면 Claude의 메시지를 읽고, 바로 지시하고, **Stop**으로 멈출 수 있다.
다음 두 경우에는 thread를 직접 여는 것이 맞다.

첫째는 권한 승인이다.
승인 창은 그 thread 안에만 뜬다.
프로젝트 대화에서 진행하라고 말해도 thread는 계속 기다린다.

둘째는 정확한 후속 지시이다.
프로젝트 대화에 쓴 말은 Claude가 어느 thread 이야기인지 맞혔을 때만 전달된다.

thread는 쓸 수 있는 경우 auto mode로 돌기 때문에
도구 호출 대부분은 묻지 않고 실행된다.

### pull request

cloud thread는 저장소의 기본 브랜치에서 새 브랜치를 만들어 작업한다.
요청받으면 pull request를 열고,
버그 수정처럼 내용이 분명한 변경이면 스스로 열기도 한다.

연 뒤에는 계속 지켜본다.
CI가 실패하면 수정을 푸시하고, 리뷰 댓글에 대응하고, 검사를 통과하면 알려 준다.
이때 GitHub에 다는 답글은 사용자 계정으로 올라가며,
Claude Code가 썼다는 표시가 붙는다.[^web]
기준 브랜치나 pull request를 여는 시점을 바꾸려면 지침에 적는다.

### 예약 작업과 다른 프로젝트

일정에 맞춰 돌릴 일은 대화에서 부탁하면 Claude가 클라우드 예약 작업으로 만든다.
실행 결과는 이 프로젝트의 thread로 나타나고,
Overview의 **Scheduled tasks**에서 볼 수 있다.

Pro, Max, Ultra에서는 프로젝트끼리 메시지를 주고받을 수 있다.
“결제 API 프로젝트에 v2 엔드포인트가 열렸다고 전해 줘”처럼 이름을 대고 부탁한다.
처음 보낼 때는 내용을 보여 주고 허락을 받으며,
설정에서 기능 자체를 끌 수도 있다.

## 맥락 주기

알려 줄 내용은 어디까지 적용되는지에 따라 둘 곳이 달라진다.

| 내용                           | 둘 곳                   | 읽는 쪽                       |
| ------------------------------ | ----------------------- | ----------------------------- |
| 모든 작업에 적용할 규칙        | 프로젝트 지침           | coordinator와 모든 새 thread  |
| 진행하며 알게 된 결정과 주의점 | 프로젝트 메모리         | coordinator와 cloud thread    |
| 저장소 하나의 빌드 명령과 규칙 | 그 저장소의 `CLAUDE.md` | 그 저장소를 가진 cloud thread |
| 접속할 도메인, 비밀 값, 도구   | cloud environment       | cloud thread                  |

지침, 저장소, 환경을 설정에서 바꾸면 새 thread부터 적용된다.
이미 돌고 있는 thread에는 반영되지 않는다.

### 프로젝트 지침

16,000자까지 쓸 수 있고,
**Project settings > General > Project instructions**에 넣는다.
문서가 권하는 내용은 다섯 가지이다.

1. 프로젝트의 목적
2. 작업 위치: 저장소, 기준 브랜치, pull request 이름 규칙
3. 끝났다고 말하기 전에 확인하는 방법
4. 필요한 것이 없을 때 할 일
5. 먼저 승인받아야 하는 일

문서의 예시를 바탕으로 다시 쓰면 이런 모양이 된다.

```text
이 프로젝트는 주문 API의 응답 시간을 관리한다. 저장소는 orders-api이다.

- main에서 브랜치를 만들고, thread마다 draft pull request를 하나씩 연다.
- 작업을 마치기 전에 테스트와 린트를 돌리고 마지막 메시지에 결과 요약을 붙인다.
- 저장소, 비밀 값, API, connector에 접근할 수 없으면 무엇이 없는지 첫 메시지에
  적고 멈춘다. 가짜 값으로 대신하거나 추측하지 않는다.
- 묻지 않고 병합, 강제 푸시, CI 설정 변경을 하지 않는다.
```

접근할 수 없으면 멈추라는 규칙이 특히 중요하다.
이 규칙이 없으면 권한이 없는 thread가 막혔다고
알리는 대신 가정을 세우고 끝까지 진행할 수 있다.

### 프로젝트 메모리

대화나 cloud thread에서 기억하라고 말하면 파일로 저장된다.
cloud thread는 시작할 때 색인인 `MEMORY.md`를 읽고,
나머지 파일은 필요할 때 연다.
thread의 실수를 바로잡았다면 그 내용도 기억하라고
말해야 다음 thread가 되풀이하지 않는다.

**Project settings > Memory**에서 파일을 읽고
지울 수 있으며, `MEMORY.md`는 지울 수 없다.
로컬 세션의 auto memory와는 별개이다.
claude.ai 설정에서 메모리를 꺼 두면 프로젝트 메모리도 동작하지 않는다.

coordinator도 대화 전체를 계속 들고 있지는 않는다.
최근 메시지, 최근 thread, 메모리를 바탕으로
일하므로 오래 유지할 내용은 메모리에 남겨야 한다.

### 저장소

프로젝트에 추가한 저장소는 작업과 관계가 없어도 모든 cloud thread가 복제한다.
거의 모든 작업이 건드리는 한두 개만 추가하고,
나머지는 지침에 이름만 적는 편이 낫다.
thread는 필요할 때 다른 저장소를 스스로 추가할 수 있고,
그 저장소는 그 thread에만 적용된다.
이때도 Claude GitHub 앱과 푸시 권한은 필요하다.

### 저장소에서 읽는 것과 읽지 않는 것

로컬에서 쓰던 설정이 모두 따라오지는 않는다.

| 저장소 안의 항목                                   | cloud thread                                          |
| -------------------------------------------------- | ----------------------------------------------------- |
| `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/` | 읽는다. 경로 조건이 붙은 규칙은 시작할 때 읽지 않는다 |
| `.claude/`의 스킬, 에이전트, 명령                  | 읽는다                                                |
| `.mcp.json`의 MCP 서버                             | 읽지 않는다                                           |
| `.claude/settings.json`의 권한 규칙                | 적용하지 않는다                                       |
| `.claude/settings.json`의 hook                     | 실행하지 않는다                                       |
| `.claude/settings.json`의 `env`                    | 적용하지 않는다                                       |

스킬, 에이전트, 명령은 2026년 10월 1일 이전에
시작한 thread와 자체 호스팅 환경에서는 읽지 않는다.

특히 권한 규칙과 hook이 빠진다는 점을 확인해야 한다.
로컬에서 위험한 명령을 막던 deny rule과
검사용 hook이 cloud thread에서는 작동하지 않는다.
빠진 것은 다음 방법으로 채운다.

| 필요한 것           | 방법                                    |
| ------------------- | --------------------------------------- |
| MCP 도구            | claude.ai 계정의 connector로 연결       |
| 플러그인, 개인 스킬 | claude.ai 계정에서 켜기                 |
| 환경 변수, 비밀 값  | cloud environment에 등록                |
| 명령줄 도구, 패키지 | cloud environment의 setup script로 설치 |
| hook, 권한 규칙     | 내 컴퓨터에서 thread 실행               |

### 파일과 폴더

- 한 번에 최대 1,000개, 2GB까지 올릴 수 있고 파일 하나는 480MB까지이다.
- 폴더는 Google Drive 폴더를 합쳐 10개까지이다(낱개 파일은 제외).
- 숨김 파일과 `node_modules`는 올라가지 않는다.

올린 파일은 사본이다.
컴퓨터에서 고쳤다면 다시 올리고 **Replace**를 골라야 한다.

## 내 컴퓨터에서 thread 실행하기

로컬 데이터베이스, 기기 에뮬레이터,
VPN 안쪽 API처럼 내 컴퓨터에만 있는 것이 필요할 때 쓴다.
thread가 Remote Control로 연결된 로컬 세션으로 돈다.

| 구분                | cloud thread      | 내 컴퓨터의 thread                          |
| ------------------- | ----------------- | ------------------------------------------- |
| 도구와 설정         | cloud environment | 그 컴퓨터의 파일, MCP 서버, hook, 권한 규칙 |
| 프로젝트 지침       | 전달됨            | 전달됨                                      |
| 프로젝트 메모리     | 시작할 때 읽음    | 읽지 않음                                   |
| 컴퓨터가 잠들면     | 계속 돈다         | 멈춘다                                      |
| 프로젝트를 정지하면 | 멈춘다            | 계속 돈다                                   |

1. Claude Code v2.1.302 이상을 준비한다.
2. 아래 두 방법 중 하나로 폴더를 연결한다.
3. 대화의 **+** 메뉴에서 **Work locally**를 고르고 할 일을 적는다.
4. 폴더 허용 카드가 나오면 확인하고 허락한다.

| 연결 방법   | 설정                                                                            |
| ----------- | ------------------------------------------------------------------------------- |
| 데스크톱 앱 | Remote Control을 새 세션을 시작할 수 있는 값으로 두고 폴더를 **Folders**에 추가 |
| 터미널      | 폴더에서 `claude remote-control`을 실행하고 켜 둠                               |

데스크톱 앱에서는 메뉴 이름이 **Work in a local folder**이다.

같은 폴더에서 thread 두 개가 돌면 서로의 변경을 덮어쓸 수 있다.
Git 저장소라면 카드에서 **Worktree**를 켜거나,
터미널에서 `--spawn worktree`를 붙인다.

여기서도 auto mode가 기본이어서 명령 실행과 파일 수정을 매번 묻지 않는다.
민감한 폴더라면 `disableAutoMode`를 `"disable"`로 둔 설정 파일을
`--settings`로 넘기고 권한 모드를 따로 정한다.
Remote Control 자체는 [별도 문서](claude-code-remote-control.md)에서 다룬다.

## 사용량

별도 요금은 없고 요금제의 사용량을 함께 쓴다.
세션 하나를 쓸 때보다 한도에 빨리 닿으며, 문서는 특히 Pro에서 그렇다고 적는다.

| 사용량을 쓰는 것               | 이유                                        |
| ------------------------------ | ------------------------------------------- |
| 실행 중인 thread               | 하나하나가 온전한 세션이다                  |
| 프로젝트 대화                  | 보고를 읽고 다음 일을 정하는 데 토큰이 든다 |
| pull request를 지켜보는 thread | CI 실패나 리뷰 댓글이 올 때마다 깨어난다    |

줄이는 방법은 다음과 같다.

1. **Project settings > Usage**에서 어떤 thread가 많이 썼는지 본다.
2. 새 thread의 모델이나 reasoning effort를 낮춘다.
3. 동시 실행 수를 줄이고, 작은 질문은 대화에서 답하게 한다.
4. 병합까지 볼 필요가 없는 pull request는 그 thread에 그만 지켜보라고 말한다.
5. 오래 쉰 thread에 새 일을 붙이지 말고 새 thread를 시작한다.

다섯 번째는 캐시 때문이다.
캐시 수명이 지난 thread에 말을 걸면 이전 대화 전체를 다시 읽는다.
이 수명은 요금제 사용량 안에서는 1시간,
usage credit으로 넘어간 뒤에는 5분이 기본값이다.[^cache]

한도에 닿은 thread는 기다렸다가 한도가 풀리면 스스로 이어서
하고, 그만큼 다음 한도를 쓴다.
원하지 않으면 초기화 전에
**Continue threads automatically when usage limits reset**을 끈다.

Cherny는 내부 A/B 테스트와 평가에서 coordinator의 추가 토큰이
세션을 직접 돌릴 때보다 10% 미만이었다고 밝혔다.[^bcherny-cost]
이 수치는 조율에 드는 비용만 말한다.
thread를 더 많이 띄워서 늘어난 사용량은 별개이다.

## 멈추기와 지우기

| 동작        | thread                                                            | 되돌리기                                |
| ----------- | ----------------------------------------------------------------- | --------------------------------------- |
| **Pause**   | 실행 중인 cloud thread를 중단하고 새 thread와 예약 실행을 막는다  | **Resume** 후 thread에 메시지를 보낸다  |
| **Archive** | cloud thread를 보관하며 멈춘다. pull request도 더 지켜보지 않는다 | **Unarchive** 후 이어 갈 일을 알려 준다 |
| **Delete**  | thread, 메모리, 파일을 영구 삭제한다                              | 불가능                                  |

프로젝트를 삭제해도 GitHub에 올라간 브랜치와 pull request는 남는다.
내 컴퓨터에서 도는 thread는 정지나 보관으로 멈추지 않는다.
thread 위쪽의 노트북 아이콘에서 **Disconnect**를 눌러야 한다.

## 조직에서 켜기

Owner가 다음 순서로 세 설정을 켠다.

1. **Organization settings > Claude Code**의 **Cloud sessions**
2. **Organization settings > Capabilities**의 **Chat and Cowork unified**
3. **Organization settings > Projects**의 **Project coordinator**

내 컴퓨터에서 thread를 돌리려면 Remote Control도 켜야 한다.
Team과 Enterprise에서는 기본으로 꺼져 있다.[^team]

HIPAA 구성, zero data retention,
고객 관리 암호화 키를 쓰는 조직에서는 사용할 수 없다.
일부 사용자 지정 데이터 보존 설정도 마찬가지이다.
새 프로젝트는 아직 데이터 내보내기에 포함되지 않으므로,
기록 보존 의무가 있는 조직은 먼저 확인해야 한다.[^team]

Enterprise에서 사용자 지정 역할을 쓴다면 권한 여섯 개가 필요하다.
**Chat**, **Code execution and file creation**, **Chat and Cowork unified**,
**Projects**, **Claude Code**, **Claude Code cloud sessions**이다.
**Projects**는 베타라서 **All generally available**을 골랐어도 따로 켜야 한다.

나중에 **Project coordinator**를 꺼도 이미 도는 thread는 멈추지 않는다.
구성원이 각자 프로젝트를 정지해야 한다.

### classic project의 전환

Team과 Enterprise에서는 만든 사람이 프로젝트를 하나씩 골라 전환한다.
전환하면 지침, 파일, 메모리가 복사된 새 프로젝트가 생기고 원본은 보관된다.
건너뛴 항목은 새 프로젝트의 `UPGRADE-NOTES.md`에 적힌다.
공유 중인 프로젝트는 전환할 수 없다.

Pro, Max, Ultra에서는 Anthropic이 일부 사용자의 프로젝트를 차례로 옮기고 있다.
최근 30일 안에 쓴 프로젝트라면 옮기기 전에 메일로 알린다.
옮긴 뒤에도 원본을 지우면 안 된다.
원본을 지우면 그 안의 대화가 새 프로젝트에서도 영구히 사라진다.[^help]

## 함정

### 커밋하지 않은 변경이 사라질 수 있다

cloud thread의 sandbox는 차례 사이에 멈췄다가 다시 열린다.
다시 열지 못하면 저장소를 새로 복제해서
이어 가므로 커밋하지 않은 변경을 잃을 수 있다.
긴 작업에는 중간 결과를 커밋하고 푸시하라고 지침에 적는다.

### 지침은 차단 장치가 아니다

병합하지 말라는 지침은 Claude가 따르는 부탁이지 시스템이 막는 규칙이 아니다.
저장소의 권한 규칙과 hook도 cloud thread에는 적용되지 않는다.
절대 일어나면 안 되는 일은 GitHub의
브랜치 보호 규칙과 계정 권한으로 막아야 한다.

### 여러 thread가 같은 가정을 틀린다

여러 thread가 잘못된 가정을 세우거나 막혔다면 원인은
작업이 아니라 공통 설정일 때가 많다.
먼저 “열린 thread마다 무엇을 맡겼고, 무엇을 가정했거나 접근하지 못했고,
무엇을 기다리는지 정리해 줘”라고 묻는다.
지침이나 환경을 한 번 고친 뒤 thread 하나로 확인하고 나머지를 다시 보낸다.

### 무거운 빌드에는 cloud environment가 작을 수 있다

cloud session의 자원은 약 4 vCPU, 메모리 16GB, 디스크 30GB이다.[^env]
HN의 Merad는 컴파일이나 컨테이너 여러 개를 쓰는
통합 테스트에서 이 사양이 쉽게 병목이 된다고 지적한다.[^merad]
이런 작업은 내 컴퓨터의 thread로 보내는 편이 낫다.

### 프로젝트와 thread는 옮길 수 없다

프로젝트는 다른 사람과 공유할 수 없고, 두 프로젝트를 합칠 수도 없다.
thread를 다른 프로젝트로 옮기거나 독립된 세션으로 빼내는 것도 안 된다.
그래서 처음에 범위를 이어지는 일 한 갈래로 잡는 것이 중요하다.

## 문제 해결

| 증상                                      | 조치                                                                |
| ----------------------------------------- | ------------------------------------------------------------------- |
| thread가 멈춘 것처럼 보임                 | 대개 작업 중이다. 열어서 승인 창이 떠 있는지 본다                   |
| “Claude's replies aren't getting through” | **Restart Claude**를 누른다. thread에는 영향이 없다                 |
| “Claude doesn't have GitHub access”       | 저장소에 Claude GitHub 앱을 설치하고 새 thread를 시작한다           |
| “Unable to access your repository”        | 저장소 이름, 기준 브랜치, 접근 권한을 확인한다                      |
| “Setup script failed”                     | setup script를 고친 뒤 새 thread로 다시 실행한다                    |
| “Claude ran out of context on this turn”  | 새 세션으로 이어진다는 안내가 없으면 남은 일을 새 thread에 맡긴다   |
| “Lost contact with your folder”           | 컴퓨터를 깨우고 데스크톱 앱이나 `claude remote-control`을 다시 켠다 |
| “Claude is out of date on your device”    | 그 컴퓨터의 Claude Code를 v2.1.302 이상으로 올린다                  |

## 비평

### 조율은 넘겨도 검토는 남는다

프로젝트는 세션을 띄우고 추적하는 일을 줄여 주지만,
결과를 판단하는 일은 줄여 주지 않는다.
HN의 pranavs98은 작업자가 다섯만 되어도 검토가 어렵다며,
coordinator의 요약 대신 diff와 실행한 테스트를 받고 싶다고 했다.[^pranavs98]
coordinator가 thread의 보고만 읽는 구조에서는 타당한 요구이다.
지침에 테스트 결과를 붙이라고 적으면
도움이 되지만, 그 역시 thread가 스스로 쓴 보고이다.
동시에 돌릴 thread 수는 사용량뿐 아니라 하루에
검토할 수 있는 양에도 맞춰야 한다.

### coordinator의 역할이 좁다

설정에서 thread는 모델과 reasoning effort를 모두 고르지만
coordinator는 모델만 고른다.
enraged_camel은 결과물을 최종 검토하고
전체에 맞는지 판단하는 선임 엔지니어를 원하는데,
지금의 coordinator는 말을 전하는 관리자에 가깝다고 평했다.[^enraged_camel]
russellbeattie는 thread가 무엇을 하는지 보기 어려워, 강한 모델이
서브에이전트를 직접 지휘하는 방식으로 돌아갔다고 썼다.[^russellbeattie]
두 의견은 2026년 11월의 것이지만, coordinator가 보고만 받는 구조는 지금도 같다.
통합 검토가 필요하면 그 일만 맡는 thread를 따로 두는 편이 안전하다.

### 클라우드가 기본인 데 따르는 비용이 있다

로컬 실행은 지원되지만 폴더 허용과 승인이 더 필요하고,
프로젝트 메모리도 읽지 않는다.
solanky는 coordinator를 거쳐 온 승인이
인정되지 않아 파일 저장이 막힌 사례를 전했다.[^solanky]
승인이 thread 안에서만 유효하다는 문서의 설명과 맞는 동작이며,
안전을 위한 제약이 불편으로 드러난 경우이다.
throwaway13337은 실행 환경까지 한 회사가
통제하게 되는 것을 걱정한다.[^throwaway13337]
코드와 pull request는 GitHub에 남지만
프로젝트를 삭제하면 thread와 메모리도 함께 지워진다.
오래 남길 결정은 저장소의 문서에도 적어 두는 것이 좋다.

## 기억할 원칙

### 하나로 확인한 뒤 늘린다

병렬 실행은 좋은 설정도 나쁜 설정도 그대로 여러 배로 만든다.
작은 작업 하나로 지침과 권한을 확인한 다음 동시 실행 수를 늘린다.

### 부탁할 것과 막을 것을 나눈다

보고 방식과 작업 순서는 지침에 적는다.
병합과 배포처럼 되돌리기 어려운 일은 GitHub와 계정 권한에서 막는다.

### 남길 것은 대화 밖에 둔다

대화는 줄어들고 thread는 끝난다.
다음 작업에도 필요한 내용은 지침, 메모리,
저장소의 `CLAUDE.md` 가운데 적용 범위에 맞는 곳에 옮겨 둔다.

## 관련 문서

- [Claude Projects 소개와 활용 가이드](claude-projects-guide.md)
- [Claude Code Remote Control](claude-code-remote-control.md)
- [Claude Code 예약 작업](claude-code-routines.md)
- [Claude Code agent view](claude-code-agent-view.md)

---

[^blog]: Anthropic, [Projects redesigned: from folder to conversation](https://claude.com/blog/projects-redesigned), 2026-09-17

[^team]: Claude Help Center, [Turn on the new version of projects for your Team or Enterprise organization](https://support.claude.com/en/articles/18672918-turn-on-the-new-version-of-projects-for-your-team-or-enterprise-organization)

[^help]: Claude Help Center, [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)

[^agents]: Claude Code Docs, [Run agents in parallel](https://code.claude.com/docs/en/agents)

[^web]: Claude Code Docs, [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)

[^cache]: Claude Code Docs, [Prompt caching](https://code.claude.com/docs/en/prompt-caching)

[^env]: Claude Code Docs, [Configure cloud environments](https://code.claude.com/docs/en/cloud-environments)

[^bcherny]: <https://news.ycombinator.com/item?id=50492893>

[^bcherny-cli]: <https://news.ycombinator.com/item?id=50493819>

[^bcherny-cost]: <https://news.ycombinator.com/item?id=50493125>

[^merad]: <https://news.ycombinator.com/item?id=50494085>

[^pranavs98]: <https://news.ycombinator.com/item?id=50517899>

[^enraged_camel]: <https://news.ycombinator.com/item?id=50495995>

[^russellbeattie]: <https://news.ycombinator.com/item?id=50494093>

[^solanky]: <https://news.ycombinator.com/item?id=50496083>

[^throwaway13337]: <https://news.ycombinator.com/item?id=50493084>
