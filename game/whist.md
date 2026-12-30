# 휘스트 웹 카드게임

<https://whist.wjkoh.com/>

<https://github.com/wjkoh/whist>

Show GN: [휘스트 - Go와 WebAssembly로 만든 싱글 플레이 웹 카드게임](https://news.hada.io/topic?id=39983)

## 소개

4인 2대2 트릭테이킹 게임인 휘스트를
AI 파트너와 상대 둘을 두고 혼자 하는 웹 게임이다.
Go로 작성한 규칙·AI 엔진을 WebAssembly로
빌드해 Web Worker에서 실행하며, 서버 없이 동작한다.
라이선스는 MIT다.

## 주요 기능

- 숨겨진 패를 보지 않고 공개된 카드와 파트너의 신호로 읽는 AI
- 세트 결과에 따라 오르내리는 6단계 난이도
- 추천 카드와 예상 승률을 보여 주는 힌트
- 한국어·영어 전환, 튜토리얼, 인쇄용 규칙·점수판 PDF
- MCP와 OpenAPI 3.1 서버 `whist-mcp`, 에이전트 스킬

## 규칙

52장을 13장씩 나누고, 딜러의 마지막 카드가 으뜸패(trump)를 정한다.
6트릭을 넘는 트릭마다 1점이며, 5점을 먼저 얻으면
세트, 두 세트를 먼저 얻으면 매치를 이긴다.

## 사용법

```bash
go install github.com/wjkoh/whist/cmd/whist-mcp@latest
task dev
```

개발에는 Go 1.24 이상, Node.js 20 이상, Task 등이 필요하다.

## 분석

### 하나의 엔진을 여러 곳에서

같은 Go 코드가 브라우저, MCP 서버, 모의 대국 도구에 쓰인다.
에이전트가 대국해도 규칙과 숨겨진 패는 엔진이
관리하므로 언어 모델이 규칙을 지어낼 여지가 줄어든다.

## 비평

### AI 실력의 근거

결정화 PIMC와 난이도 단계를 설명하지만 난이도별 승률 같은 결과는 소개에 없다.
저장소에는 비교용 시뮬레이션 명령이 있어 결과를 함께 공개하면 판단하기 쉬워진다.

## 인사이트

### 게임 엔진은 에이전트 실험장이 된다

규칙을 서버가 강제하고 정보가 일부만 보이는 게임은
에이전트의 추론과 도구 사용을 시험하기 좋다.
wenger01은 게임이 좋다고 짧게 평하고,[^wenger01]
holdem1은 우리 팀이 자꾸 방해한다고 농담한다.[^holdem1]
파트너 AI의 납득되는 행동이 재미를 좌우한다.

---

[^wenger01]: <https://news.hada.io/topic?id=39983#cid72594>

[^holdem1]: <https://news.hada.io/topic?id=39983#cid72601>
