# Sam Altman의 2027년 전망

원문: [AWS re:Invent 2026 - Customer Keynote OpenAI | AWS Events](https://www.youtube.com/watch?v=EvcQdDjC7-Y)

GN 토론: <https://news.hada.io/topic?id=40112>

## 요약

AWS re:Invent 2026에서 OpenAI CEO인 Sam Altman이
AWS CEO인 Matt Garman과 나눈 약 8분의 대담이다.
2026년 12월 2일에 공개됐다.

### 협업과 발표

Bedrock에서 OpenAI model의 수요가 예상보다 컸고,
JPMorgan Chase 보안 팀이 cyber model로 은행 software의 약점을 찾는다고 소개한다.
Altman은 OpenAI도 AWS의 고객이며 Graviton에서 작업이 빨라졌고,
agent 학습이 경우에 따라 10배가량 빨라졌다고 말한다.

발표 내용은 다음과 같다.

- GPT-6 Cyber를 당일부터 자격을 갖춘 Bedrock 고객에게 제공
- 앞으로 cyber model을 Bedrock에 같은 날 출시하는 것이 목표
- 자격 고객에게 최대 2,500만 달러의 AWS credit
- OpenAI, AWS, 고객 engineer가 함께 일하는 forward-deployed engineering

보안에서는 model이 버전마다 더 많은 문제를 찾으므로, 실제 실행 중이고
노출된 곳을 알아 우선순위를 정하는 것이 중요하다고 말한다.

### 2027년

ChatGPT 출시 4년이 지난 시점에서, 올해 속도가 빨라졌고
내년에 더 빨라질 것이라고 한다.
몇 년과 팀 전체가 필요하던 일을 startup이 주말이나 오후에
해내며, 좋은 아이디어와 AI를 다루는 법이 있으면
놀라운 것을 만들 수 있다는 것을 2027년에 사람들이 깨닫게 될 것이라고 전망한다.

## 분석

### 병목의 이동

발언을 이으면 병목이 실행에서 아이디어와 판단으로 옮겨 간다는 그림이다.
보안 예시도 같아서, 발견이 많아질수록 무엇을 먼저 고칠지 고르는 일이 중요해진다.

### 발표 자리의 구조

전망은 상품 발표 뒤에 이어진다.
빠른 실행이라는 주장은 Bedrock과 credit,
현장 engineering 지원으로 곧바로 연결된다.

## 비평

### 검증할 수 없는 크기

“몇 년 걸릴 일”과 “10배”에는 비교 대상이 없다.
어떤 startup의 어떤 일이었는지, 결과물이 운영 가능한 수준이었는지 알 수 없다.

### 빠진 조건

빠르게 만든 결과를 검토하고 유지하는 비용,
보안 model이 공격에도 쓰일 위험은 대담에 나오지 않는다.

## 인사이트

### 우선순위 정보의 가치

finding 목록보다 실행 중인 자산과 노출 경로를 아는 목록이 먼저 필요하다.
agent 검사를 늘리기 전에 자산 목록을 정리하면 결과를 쓸 수 있다.

### 전망의 확인 방법

2027년 말에 확인하려면 사례의 작업 범위와 기간,
운영 지속 여부를 함께 기록해야 한다.
