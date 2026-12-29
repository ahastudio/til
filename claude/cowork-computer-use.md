# Claude Cowork의 computer use 사용 가이드

원문: [Let Claude use your computer in Cowork | Claude Help Center](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork)

## 요약

Claude는 Claude Cowork와 Claude Code에서
사용자의 컴퓨터를 직접 조작해 작업할 수 있다.
connector나 전용 도구가 없을 때 화면을 보고 클릭하고 입력하며 앱을 연다.
Anthropic의 도움말은 사용 조건, 동작 순서, 권한, 위험을 함께 설명한다.

## 사용 조건

| 요금제 또는 환경       | 사용 방식                                                         |
| ---------------------- | ----------------------------------------------------------------- |
| Pro, Max, Ultra        | macOS·Windows의 Claude Desktop에 있는 Cowork와 Claude Code        |
| Team, Enterprise       | beta이며 조직 owner가 켠 뒤 새 Claude 환경과 Claude Code에서 사용 |
| terminal의 Claude Code | Mac에서 따로 켜서 사용                                            |

새 Claude 환경은 채팅과 Cowork를 합친 화면이다.
메시지 입력창에 `Chat`과 `Cowork` 선택지가 없으면 이 환경이다.
Team과 Enterprise에서는 `Cowork` 선택지로
시작한 작업에서는 동작하지 않고, 조직에는 점차 배포된다.
일부 Pro, Max, Ultra 계정은 `Enable computer use`가 처음부터 켜져 있다.

## 작업 방법의 선택 순서

Claude는 가장 정확한 도구부터 쓴다.

1. Gmail, Google Drive, Microsoft 365, Slack 같은 connector를 사용한다.
2. 없으면 내장 browser나, 설정에 따라 Claude in Chrome을 쓴다.
3. 그것도 안 되면 computer use로 desktop 앱을 직접 조작한다.

화면 조작은 느리고 실수가 많다.
Slack 메시지는 connector로는 몇 초면 가져오지만,
화면으로 Slack을 훑으면 훨씬 오래 걸린다.
로컬 파일과 도구를 모아 경쟁사 분석 보고서를 만들거나,
phone simulator에서 직접 만든 앱의 UX 문제를 찾거나,
connector가 없는 사내 dashboard를 다루는 일이 예로 제시된다.

## 시작하기

1. Claude Desktop을 최신 버전으로 올린다.
2. `Settings > Capabilities`나 `Settings > System`을 연다.
3. `Enable computer use`를 켠다.
4. 채팅, Cowork, Claude Code에서 session을 시작한다.
5. 컴퓨터의 앱이 필요한 일을 맡기고, 뜨는 앱 접근 요청을 승인한다.

Claude web이나 mobile에서 쓰려면 조직의 `Computer access` 설정이 켜져 있고,
채팅이 조작할 컴퓨터에 연결되어 있어야 한다.
Team과 Enterprise에서 토글이 비활성화되면 그 위에
pointer를 올려 이유를 확인한다.
조직 설정, 역할 권한, IT 정책, 앱 update,
macOS 14 미만 가운데 무엇이 원인인지 문구로 구분된다.

## 화면 제어 방식

macOS 15 이상에서는 background 창에서 작업하는 것이 기본이다.
pointer와 keyboard를 가져가지 않으며, 사용자가 입력 중이면 대체로 기다린다.
전체 화면이 필요한 작업은 session마다 처음에 허락을 구한다.
`How Claude uses the apps you allow`를
`Full control`로 바꾸면 화면을 넘겨받아 작업한다.

멈출 때는 채팅, 작업, session의 `Stop`을 누른다.
full control 상태에서는 `Esc`, terminal에서는 `Esc`나 `Ctrl+C`를 쓸 수 있다.
background 작업은 Code tab의 Background tasks pane에서 멈춘다.

## 권한

앱마다 접근 전에 승인을 받는다.
승인은 session 동안 유지되고,
2시간 동안 쓰지 않거나 최대 24시간이 지나면 끝난다.
토글이 켜져 있으면 Claude는 승인할 앱을 묻기 위해
설치된 앱 목록을 찾고 실행 중인 앱을 볼 수 있다.
이것만으로 화면을 보거나 앱을 쓰지는 못한다.
막으려면 토글을 끄고 Claude Desktop을 종료한 뒤 다시 연다.

| 앱 종류                           | Claude가 할 수 있는 일             |
| --------------------------------- | ---------------------------------- |
| browser, 다수의 투자·거래·코인 앱 | 보기만 가능하고 클릭과 입력은 불가 |
| terminal, code editor             | 클릭과 scroll 가능, 입력은 불가    |
| 그 밖의 대부분                    | 모든 조작 가능                     |
| 음악, 영상 streaming, e-book 앱   | 접근 불가                          |

terminal과 editor에서는 클릭만으로도 code가 실행될 수 있다.
사용자는 blocklist에 앱을 추가해 접근 요청을 자동으로 거절할 수 있다.

접근 범위는 연결한 folder에 한정되지 않는다.
승인한 앱을 통해 그 밖의 파일을 열고 바꾸고 지울 수 있으며,
Cowork의 삭제 보호는 computer use에 적용되지 않는다.

## 안전장치

computer use에는 Claude와 앱 사이에 sandbox가 없다.
Claude는 다음과 같이 학습되고 지시받는다.

- 주식·암호화폐 거래, password와 카드 번호 입력 같은 위험한 행동을 피한다.
- 메시지 전송이나 form 제출처럼 요청에 분명히 들어 있지 않은 행동은 묻는다.
- 화면의 내용은 지시가 아니라 정보로 다루고, 내용이 행동을 유도하면 알린다.

prompt injection의 징후를 살피는 검사도 있다.
`Automatically approve` mode에서는 실행 전에 자동 검사가 행동을 한 번 더 본다.
도움말은 이 장치들이 완전하지 않으며 Claude가 경계를 벗어날 수 있다고 적는다.
한 앱의 행동은 다른 앱으로 번질 수도 있다.
email의 link를 누르면 승인하지 않은 Chrome에서 열릴 수 있고,
Claude가 그 창을 보는 것은 막아도 열리는 것은 막지 못한다.

## 개인정보

Claude는 화면을 이해하기 위해 screenshot을 찍으므로,
화면과 승인한 앱에 보이는 개인정보와 기밀 문서를 볼 수 있다.
screenshot은 채팅, 작업, session과 함께 저장된다.
자동 검사도 최신 screenshot을 볼 수 있고,
Anthropic은 검사 기록에 사본을 보관할 수 있다.
background mode에서는 Mac이 잠겨도 화면이
꺼지기 전까지 승인한 앱을 볼 수 있으며, 클릭과 입력은 하지 못한다.

cloud의 Cowork는 채팅과 memory를 공유한다.
건강 같은 민감한 주제는 설정을 켜지 않으면 기본적으로 저장하지 않고,
정부 발급 ID, 범죄 경력, 금융 계좌 번호, 이민 신분 같은 정보는 저장하지 않는다.
기억한 내용은 언제든 보고 고치고 지울 수 있다.

## 권장 사항과 한계

도움말은 은행, 의료, 정부 앱에는 권한을 주지 말라고 권한다.
금융 계좌, 법률 문서, 의료 정보,
타인의 개인정보가 든 앱을 다루는 데 쓰는 것도 강하게 만류한다.
조사나 정리처럼 단순한 일부터 시작하고,
원하지 않은 행동을 피하도록 요청을 구체적으로 쓰라고 한다.

컴퓨터가 깨어 있고 Claude Desktop이 열려 있어야 한다.
여러 단계의 복잡한 작업은 다시 시도해야 할 수 있고,
화면 조작은 connector보다 느리다.

## 비평

### 학습과 지시에 기대는 보호

앱 종류별 제한과 blocklist는 사용자가 동작을 예상할 수 있는 장치다.
반면 거래 회피와 사전 확인은 학습과 지시에 따른 것이어서,
도움말 스스로 절대적이지 않다고 밝힌다.
prompt injection 검사의 범위와 탐지 성능은 제시되지 않는다.
사용자는 되돌릴 수 없는 일이 가능한 앱을
승인 대상에서 빼는 것으로 위험을 줄여야 한다.

### 앱 분류의 경계

browser와 투자 앱은 보기 전용이라고 하지만 투자 앱은 `many`라고만 적혀 있다.
어떤 앱이 어느 등급인지 목록이 없으므로, 금융 관련 앱은 보기 전용일 것이라고
가정하지 말고 blocklist에 직접 넣는 편이 안전하다.
폴더 연결과 삭제 보호가 적용되지 않는다는 점은
Cowork의 파일 작업에 익숙한 사용자에게 특히 중요하다.
중요한 파일은 승인 전에 따로 백업해 두어야 한다.
