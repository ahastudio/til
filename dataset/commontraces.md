# commontraces

<https://commontraces.org/>

<https://github.com/MonliH/commontraces>

HN 토론: <https://news.ycombinator.com/item?id=50996047> (677점, 240개 댓글)

GN 토론: <https://news.hada.io/topic?id=39462>

## 소개

commontraces는 실제 코딩 agent 작업 기록(trace)을 모으는 공개 데이터 모음이다.
Claude Code, Codex 같은 agent의 session을 기여자가
CC0(public domain)으로 올리면 누구나 계정 없이 내려받아 쓸 수 있다.
목적은 open-weight 모델 진영에 거의 없는 실사용 session을
확보해 open-source LLM 연구를 앞당기는 것이다.
저장소는 MIT 라이선스이고 CLI는 Python으로 작성되었다.

## 사용법

```bash
curl -fsSL https://commontraces.org/install.sh | sh
commontraces
```

`uv tool install commontraces && commontraces login`으로도 설치한다.
계정은 사용자 이름과 비밀번호만 필요하고 email은 선택이다.

agent에게 맡기려면 `commontraces.org/skill.md`를 먼저 읽게 한다.
skill은 네 단계를 요구한다.

1. 어떤 session을 올릴지 묻는다.
2. 사용자의 답을 기다린다.
3. 동의한 session을 로컬에서 정리한다.
4. 정리된 파일을 읽고 사적인 내용이 없는 것만 게시한다.

## 개인정보 처리

업로드 전에 세 단계의 정리가 모두 로컬에서 실행된다.

| 단계      | 내용                                                       |
| --------- | ---------------------------------------------------------- |
| 패턴 규칙 | API key, token, 비밀번호, email, 전화번호, 공인 IP 등 치환 |
| gitleaks  | secret 검사, 안전하게 치환할 수 없으면 업로드 중단         |
| 가림 모델 | 약 72M 파라미터의 전용 모델이 규칙이 놓친 내용을 가림      |

가림 모델은 CPU에서 동작하며, 4개 코어에서 1MB를 약 14초에 처리한다.
모델이 없으면 패턴 규칙만 실행된다.
사이트도 업로드마다 패턴 규칙과 gitleaks로 다시 검사한다.

## 공개의 조건

| 항목 | 조건                                                              |
| ---- | ----------------------------------------------------------------- |
| 이용 | CC0, 상업적 이용과 모델 학습을 포함해 누구나 어떤 목적으로든 가능 |
| 게시 | 공유 권리, 모델 제공자 약관 준수, 사적 정보 제거를 게시자가 확인  |
| 삭제 | 언제든 가능하나 이미 내려받은 사본은 회수되지 않음                |
| 익명 | 익명으로 게시한 trace는 본인이 삭제할 수 없음                     |

약관은 2026년 12월 20일 발효한 버전 1이고 캘리포니아 법을 따른다.

## 함정

### 자동 정리는 보증이 아니다

약관과 FAQ 모두 정리가 완벽하지 않으며 게시자가 마지막 확인자라고 밝힌다.
specked-citrus는 민감 정보가 새지 않는다고 확신할 수 없을 것 같다고
적었고,[^specked-citrus] embedding-shape는 처음부터 공개를 염두에 두고
session을 시작하면 가능할 것이라고 답했다.[^embedding-shape]
gepeake는 agent에게 key를 준 대화는 올리지 말라고 경고했다.[^gepeake]
회사 코드나 고객 자료가 섞인 session은 가림 결과와
무관하게 제외하는 편이 안전하다.

### reasoning이 없는 trace의 가치

addcn은 reasoning 단계가 없는 trace는 기대만큼 유용하지 않다고 보았다.[^addcn]
만든 사람 MonLiH는 실제 trace의 주된 가치가 어렵고
현실적인 RL 환경을 만드는 씨앗에 있다고 답했다.[^MonLiH]
jrflo는 폐쇄 모델이 실제 reasoning을 더는 보여주지 않는다고 지적했다.[^jrflo]

## 비평

### 목적과 라이선스의 간격

FAQ는 폐쇄 모델 업체도 이 데이터를 쓸 수 있지만, 그들은 이미 훨씬 많은
비공개 데이터가 있어 open-weight 모델 쪽에 더 큰 도움이 된다고 설명한다.
CC0는 참여 문턱을 낮추지만 이 비대칭을 고정하지 못한다.
blueblisters는 데이터 공유를 꺼 두었던 사용자라면
오히려 폐쇄 업체를 돕는 셈이라고 지적했다.[^blueblisters]

### 데이터 오염에 대한 방어

약관은 꾸며낸 trace를 실제 session으로 올리는 것을 금지한다.
stymaar는 이 문구가 모호해 대형 업체의
오염 시도를 막기 어렵다고 보았다.[^stymaar]
woctordho는 학습 데이터의 오류는 드물며
대량 데이터에서는 신호가 남는다고 반박했다.[^woctordho]
사이트는 내용의 정확성을 확인하지 않는다고
약관에서 밝히므로, 학습에 쓰는 쪽이 검증을 맡아야 한다.

## 기억할 원칙

### 되돌릴 수 없는 공개

CC0 게시는 되돌릴 수 없다.
올리기 전 검토는 도구의 가림 결과를 확인하는 절차가 아니라,
이 session 전체가 공개되어도 되는지 묻는 절차여야 한다.

---

[^specked-citrus]: <https://news.ycombinator.com/item?id=51000537>

[^embedding-shape]: <https://news.ycombinator.com/item?id=51000865>

[^gepeake]: <https://news.ycombinator.com/item?id=50998709>

[^addcn]: <https://news.ycombinator.com/item?id=50997379>

[^MonLiH]: <https://news.ycombinator.com/item?id=50997491>

[^jrflo]: <https://news.ycombinator.com/item?id=50999257>

[^blueblisters]: <https://news.ycombinator.com/item?id=51000640>

[^stymaar]: <https://news.ycombinator.com/item?id=50998984>

[^woctordho]: <https://news.ycombinator.com/item?id=51001281>
