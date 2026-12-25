# Crush: Charm의 터미널 코딩 에이전트

<https://crush.charm.land/>

<https://github.com/charmbracelet/crush>

HN 토론: <https://news.ycombinator.com/item?id=44736176> (367점, 235개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50856699> (264점, 163개 댓글)

GN 토론: <https://news.hada.io/topic?id=38845>

GN 토론: <https://news.hada.io/topic?id=22277>

## 소개

Crush는 Charm이 만든 터미널 기반 코딩 에이전트로,
거의 모든 모델과 쓸 수 있다고 소개된다.
저장소 설명은 “모두를 위한 매혹적인 에이전틱 코딩”이고,
Go로 쓰였으며 2025년 5월 21일에 만들어졌다.
2026년 12월 14일 기준 별 29,667개, 포크 2,427개,
열린 이슈와 pull request 합계 626건이다.
정적으로 링크된 작은 바이너리이고 macOS, Linux, Windows,
FreeBSD, OpenBSD를 일급으로 지원하며, 기본은 TUI이지만
헤드리스로도 강력하다고 릴리스 노트가 설명한다.[^v100]
프로젝트 문서 사이트는 사람과 에이전트가 함께 읽도록
`llms.txt`와 `llms-full.txt`를 제공한다고 밝힌다.

## 주요 기능

README가 드는 기능은 다음과 같다.

| 기능      | 내용                                                                          |
| --------- | ----------------------------------------------------------------------------- |
| 멀티 모델 | OpenAI나 Anthropic 호환 API로 다양한 LLM을 고르거나 직접 추가한다.            |
| 유연성    | 세션 중간에 모델을 바꿔도 컨텍스트가 유지된다.                                |
| 세션 기반 | 프로젝트마다 여러 작업 세션과 컨텍스트를 둔다.                                |
| LSP 보강  | 사람처럼 LSP로 추가 맥락을 얻는다.                                            |
| 확장성    | MCP(`http`, `stdio`, `sse`)로 기능을 더한다.                                  |
| 채널      | MCP 서버가 CI 실패나 웹훅 같은 이벤트를 세션에 밀어 넣는다.                   |
| 어디서나  | macOS, Linux, Windows, Android, FreeBSD, OpenBSD, NetBSD의 터미널을 지원한다. |

시작하는 가장 빠른 길은 모델 선택기에서
Charm의 공식 제공자 Hyper 모델을 고르는 것이다.
Hyper는 오픈 웨이트 모델 기반이며 구독과 선불 옵션,
데이터 보존 없음(ZDR), GDPR 준수를 내세운다.
Anthropic, OpenAI, Gemini, OpenRouter, Bedrock, 로컬 모델도 쓸 수 있고,
설치는 Homebrew, npm, winget, Go 등으로 한다.
`ctrl+l`로 모델 선택기를 열어 API 키를 붙여 넣는다.

## 릴리스 소식

### v1.0.0 (2026년 12월 10일)

Charm은 v1.0.0을 상징적인 릴리스라고
하면서도 사용자 기여로 만들어졌다고 감사를 전한다.[^v100]
핵심 변경은 다섯 가지다.

문서 사이트가 처음 생겼고, 문서가 저장소 안에 있어서
오탈자 수정을 pull request로 보낼 수 있다.
실제 터미널 인계(terminal handover)가 들어왔다.
에이전트와 사람이 모두 편집기 위에 붙은 실제 터미널을 쓸 수 있어서
`git commit`, Python REPL, `gh auth login`,
전체 화면 TUI처럼 키보드를 요구하는 프로그램이 멈추지 않는다.
에이전트가 터미널을 직접 조작하는 동안 사람의
패널은 읽기 전용이고, 커밋 메시지나 비밀번호,
2FA처럼 사람이 할 부분은 키보드를 넘겨받으며 `ctrl+t`로 주도권을 바꾼다.

세션 압축(compaction)이 개선되었다.
압축할 때 최근 대화는 원문 그대로 두고 그 이전만 요약하며,
컨텍스트가 차면 오래된 도구 출력을 줄인다.
`crushrc`로 자동 요약 임계값(예: 90%), 보존할 최근 토큰 수(기본은
컨텍스트의 15%), 압축 사이에 결정과 제약을 기억하는
옵션(턴마다 작은 모델 호출 한 번의 비용), 도구 출력 정리 여부를 정한다.
채팅에는 몇 개 메시지를 대체했는지 보여 주는 요약 카드가 뜨고
전체 대화는 파일로 저장된다.

모드 선택기는 클릭하거나 `alt+m`으로 여는 메뉴가 되었고,
기본 모드를 `option default-mode yolo` 같은 설정으로 정한다.
내장 coreutils인 Turtle(Go로 구현한 `cp`, `mv`, `rm`, `grep`,
`sed` 등)이 Windows에서만 기본이던 것이 모든 플랫폼의 기본이 되었다.
에이전트의 셸 명령, `!` 명령, 훅에 적용되고 `coreutils` 설정으로 끌 수 있다.
Plan 모드에서 끝낸 계획은 `.crush/plans/`에 Markdown으로
조용히 저장되며 `option save-plans false`로 끈다.

그 밖의 작은 변경으로는 보조키 없이 클릭되는 링크,
응답 완료 시각 표시, 키 힌트의 기호 표기,
게이트웨이용 세션 친화 헤더, 거절·취소된 도구 호출을 경고로 표시하기,
256KiB를 넘는 도구 결과를 잘라 파일로 저장하기, `alt+enter` 줄바꿈이 있다.
추론 모델과의 다중 턴 대화가 다시 재생될 때 실패하던 문제와
`Assisted-by` 트레일러가 실제 모델 이름을 쓰게 한 수정도 포함된다.

## 분석

### 터미널 인계가 에이전트의 가장 큰 제약을 푼다

터미널 에이전트는 입력을 기다리는 프로그램에서 멈추는 일이 잦았다.
v1.0.0은 실제 터미널을 에이전트와 사람이 번갈아 쓰게 해 이 한계를 직접 다룬다.
사람이 맡아야 할 비밀번호나 2FA를 사람에게 넘기는 구조는
에이전트에게 모든 일을 맡기지 않는다는 권한 경계의 한 예이기도 하다.

### 압축은 최근 맥락을 원문으로 보존하는 쪽으로 간다

기존 압축이 전체를 요약해 세부를 잃는 문제가 있었다면,
Crush는 최근 부분을 그대로 두고 이전만 요약한다.
이는 에이전트가 방금 한 작업의 정확한 상태를 잃지 않게 하는 선택이다.
옵션을 `crushrc`로 노출하는 방식은
비용(작은 모델 호출)과 품질을 사용자가 맞바꾸게 한다.

## 비평

### v1.0은 상징적인 숫자라고 스스로 밝힌다

릴리스 노트가 상징적인 릴리스라고 적듯,
1.0이 호환성이나 안정성의 약속인지는 노트에 나오지 않는다.[^v100]
설정 옵션과 기본값이 한 번에 많이 바뀌는 릴리스(coreutils 기본 전환 등)라서
업그레이드 영향의 범위가 숫자에서는 읽히지 않는다.

### Hyper의 정책 변경에 대한 사용자의 불만이 있다

HN에서 dcss_gardener는 Hyper의 요금제 개편과
데이터 보존 없음(ZDR) 중단이 다음 결제 주기부터 적용되어 대체 제공자를 찾을
시간이 3일뿐이었다고 말한다.[^dcss_gardener]
가격 인상 자체는 보조금 때문이라 이해하지만 통지와 시점이 아쉬웠다는 지적이다.
Charm이 Hyper를 공식 제공자로 앞세우는 만큼 제공자 정책의
안정성이 도구에 대한 신뢰와 이어진다.

## 인사이트

### 하네스 선택은 락인을 얼마나 피하느냐의 문제다

HN에서 tibbon은 Claude Code만 쓰면 Crush나 Pi 같은
도구에서 무엇을 놓치느냐고 묻는다.[^tibbon]
soltrixstudios는 Anthropic에 묶이지 않고 모델과 제공자를 바꾸거나 로컬 모델을
쓰거나 오픈소스 Go 바이너리를 쓰려는 사람이 고른다고 답한다.[^soltrixstudios]
trees101은 Pi에서는 모델을 바꿔도 같은 훅과
도구를 유지할 수 있다는 점을 든다.[^trees101]
GeekNews의 kaydash는 Claude Code도 환경 변수로 다른 엔드포인트와
모델을 쓸 수 있다고 덧붙인다.[^gn-kaydash]
이 논의에서 차별점은 기능보다 모델과
제공자를 바꿀 자유와 도구의 이식성으로 모인다.

### TUI의 화려함과 기본기는 별개의 평가 축이다

2025년 스레드에서 jsnell은 터미널 코딩 에이전트가 여백, 선 그림,
그라데이션 같은 화려함에 힘을 쏟으면서 기대되는 키 바인딩, 탭 완성,
일관된 스크롤백, 깜빡임 없는 렌더링은 갖추지 못한다고 지적한다.[^jsnell]
Charm의 브랜딩은 tyre가 “가장 영혼 있는 기술 회사”라고 칭찬하는 반면
ambicapter는 귀여운 스타일 이상의 깊이는 못 느낀다고 말한다.[^tyre][^ambicapter]
v1.0.0의 터미널 인계와 모드 메뉴는 이 지적에 대한 기능 쪽 답으로 읽을 수 있다.

---

[^v100]: GitHub, [Crush v1.0.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0), 2026-12-10

[^dcss_gardener]: <https://news.ycombinator.com/item?id=50857583>

[^tibbon]: <https://news.ycombinator.com/item?id=50857304>

[^soltrixstudios]: <https://news.ycombinator.com/item?id=50857414>

[^trees101]: <https://news.ycombinator.com/item?id=50859581>

[^gn-kaydash]: <https://news.hada.io/topic?id=38845#cid71658>

[^jsnell]: <https://news.ycombinator.com/item?id=44737008>

[^tyre]: <https://news.ycombinator.com/item?id=50857395>

[^ambicapter]: <https://news.ycombinator.com/item?id=50862629>
