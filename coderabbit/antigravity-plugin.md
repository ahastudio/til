# CodeRabbit의 Antigravity 플러그인

영상: [Google Antigravity: Review and Fix AI Code with the CodeRabbit Plugin](https://www.youtube.com/watch?v=xpH26FFM6Uw)

## 내용

CodeRabbit이 2026년 10월에 올린 약 1분 30초짜리 소개 영상이다.
Google Antigravity에서 코드를 만든 에이전트가 CodeRabbit의 리뷰를 받고
고친 뒤 다시 리뷰받는 흐름을 로그인 기능 예제로 보여 준다.

예제의 요청은 다음을 한 번에 시킨다.

1. rate limiting, session 처리, password reset이 있는 로그인을 만든다.
2. CodeRabbit으로 변경을 리뷰한다.
3. critical과 major 지적을 고친다.
4. 다시 리뷰하고 해결하지 못한 것을 보고한다.

영상은 reset token을 다시 쓸 수 있는지, 반복 시도에 rate limiting이
제대로 동작하는지 같은 질문을 리뷰가 살피는 예로 든다.
플러그인은 CodeRabbit CLI를 실행하게 안내하고,
리뷰는 주변 codebase를 문맥으로 삼아 설명이 붙은 지적을 돌려준다.
무엇을 내보낼지는 pull request를 열기 전에 사람이 정한다.

## 설치와 사용

### 설치

CodeRabbit CLI를 먼저 설치하고
터미널에서 `coderabbit auth login`으로 직접 로그인한다.[^docs]
플러그인은 Antigravity App의 marketplace나 다음 명령으로 설치한다.[^docs]

```bash
agy plugin install coderabbit
```

### 포함된 기능

| skill               | 하는 일                                  |
| ------------------- | ---------------------------------------- |
| `code-review`       | 로컬 변경을 리뷰한다                     |
| `autofix`           | 승인한 pull request 리뷰 수정을 적용한다 |
| `coderabbit-config` | 저장소 설정을 검사하거나 고친다          |

플러그인은 MIT license의 오픈 소스다.[^docs]
기본 리뷰 범위는 commit한 것, staged, 추적 중인 unstaged 변경이며,
Git에 추가하지 않은 새 파일은 요청해야 포함된다.[^docs]

### 권한과 비용

리뷰를 하면 범위 안의 diff가 CodeRabbit으로 전송된다.[^docs]
sandbox가 켜져 있으면 CLI가 네트워크와
로그인 정보에 닿지 못해 sandbox 밖 실행을 승인해야 한다.[^docs]
포함된 리뷰 횟수를 다 쓴 조직은 유료 리뷰 전에
파일 수와 최대 가격을 안내받는다.[^docs]
다만 `review` 명령을 allow 규칙에 넣으면 `--use-credits`가 붙은 유료 실행도
함께 허용되므로, 막으려면 `ask` 규칙에 두라고 문서는 안내한다.[^docs]

`status: review_skipped`에 지적 0건이면 리뷰가 실행되지 않은 것이며
코드가 깨끗하다는 뜻이 아니다.[^docs]

## 비평

### 영상이 보여 주지 않는 결과

영상은 흐름을 설명하지만 실제로 나온 지적의 수,
틀린 지적, 남은 문제를 보여 주지 않는다.
token 재사용과 rate limiting은 리뷰가 살필 질문으로 제시될 뿐,
예제에서 결함을 찾아 고쳤다는 결과가 아니다.

### 리뷰 통과의 의미

만든 에이전트가 지적을 고치고 같은 도구가 다시 확인하는 고리다.
도구가 놓치는 종류의 결함은 두 번째 리뷰에서도 남는다.
인증 코드는 token 재사용과 반복 시도를 직접 검증하는 테스트를 함께 두어야 한다.

---

[^docs]: [Antigravity integration](https://docs.coderabbit.ai/cli/antigravity)
