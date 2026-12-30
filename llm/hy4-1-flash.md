# Tencent Hy4.1 Flash 모델

<https://hy.tencent.ai/research/hy4-flash>

<https://github.com/Tencent-Hunyuan/Hy4.1-flash>

HN 토론: <https://news.ycombinator.com/item?id=51053113> (198점, 66개 댓글)

GN 토론: <https://news.hada.io/topic?id=39729>

## 소개

Hy4.1 flash는 Tencent가 공개한 개방 가중치 모델이다.
텍스트와 이미지를 입력받아 텍스트를 생성하며 최대 100만 토큰 문맥을 지원한다.

## 구조

| 항목                 | 값                                             |
| -------------------- | ---------------------------------------------- |
| 전체 매개변수        | 2,200억 개(그중 Engram 640억 개)               |
| 토큰당 활성 매개변수 | 약 120억 개                                    |
| 층                   | 밀집 1개와 MoE 41개                            |
| 어텐션               | 희소(IndexPool)와 슬라이딩 윈도를 1:3으로 교차 |
| 전문가               | 512개 중 토큰당 16개와 공유 전문가 1개         |
| n-gram 임베딩        | 학습된 바이그램·트라이그램을 해시로 조회       |
| 추측 디코딩          | 내장 초안 모델 DFly2.1(8.5억 매개변수)         |

## 개선 영역

README는 지식 업무, 화면 개발, 컴퓨터 조작의 향상을 내세운다.
OSWorld 2.1 작업 성공률은 74.9%로 Hy4 flash보다 6.8%p 높다고 한다.
가격은 Hy4 flash와 같다.

## 라이선스

Tencent Hy License 1.0이다.
Apache 2.0에서 파생했지만 Apache 2.0은 아니며,
대규모 서비스형 모델(MaaS) 사업자에게 추가 상업 조건을 둔다.
INT4 양자화 가중치도 함께 공개됐다.

## 분석

### 활성 매개변수를 줄이는 설계

전체는 크지만 토큰마다 일부만 계산한다.
계산량은 낮추되 지식은 MoE와 Engram 표에 담는 방향이다.
다만 가중치 전체를 저장할 메모리는 필요하다.

### 에이전트 작업 겨냥

업무 도구와 컴퓨터 조작을 강화 학습에 넣은 점은
대화 점수보다 작업 완료를 목표로 함을 보여 준다.
InsideOutSanta는 중간 난이도 작업이나 상위 모델의
하위 에이전트로 알맞아 보인다고 평가한다.[^santa]

## 비평

### 사전 학습 지표의 후퇴

README의 사전 학습 표에서는 MMLU,
SimpleQA 등 여러 항목에서 Hy4 Base가 Hy4.1 flash Base보다 높다.
작은 모델이 지식 시험에서 뒤지는 지점이 있다는 뜻이다.

### 보안 능력과 자체 운영

SlavikCA는 모델 카드에 보안 관련 수치가 하나도 없다고 지적한다.[^slavik]
syntaxing은 앞선 4.0을 자체 호스팅할 때 큰 어려움을 겪었다고 적는다.
[^syntaxing]

## 인사이트

### 자체 운영의 확인 항목

latchkey는 AMD MI300x 두 장에서 요청 하나에 초당 41.13 출력 토큰,
네 개에 130.4 토큰을 냈다고 보고한다.[^latchkey]
개방 가중치를 고를 때는 점수와 함께 장비, 추론 도구 지원,
라이선스 조건을 먼저 맞춰 봐야 한다.

### 값싼 모델은 역할로 고른다

큰 모델이 계획하고 작은 모델이 실행하는
구성에서는 자기 작업의 성공률과 작업당 비용이 선택 기준이다.

---

[^santa]: <https://news.ycombinator.com/item?id=51053779>

[^slavik]: <https://news.ycombinator.com/item?id=51054674>

[^syntaxing]: <https://news.ycombinator.com/item?id=51054109>

[^latchkey]: <https://news.ycombinator.com/item?id=51069418>
