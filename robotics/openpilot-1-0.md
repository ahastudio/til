# openpilot 1.0

원문: [OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/)

HN 토론: <https://news.ycombinator.com/item?id=50909348> (631점, 238개 댓글)

GN 토론: <https://news.hada.io/topic?id=39068>

## 요약

comma.ai는 운전자 보조 소프트웨어 openpilot의 1.0 버전을 발표했다.
핵심은 학습 방식이다.
openpilot 1.0은 사람이 운전하는 영상을 보고 “이 영상에서 사람은 어떻게 조향하고
가속할까”라는 질문 하나로 훈련되었고, 빨간불에서 서기, 차선 안에 머물기,
곡선에서 감속하기 같은 규칙을 아무도 쓰지 않았는데
1,000만 분의 사람 운전에서 스스로 익혔다고 한다.

회사가 내세우는 특징은 네 가지이다.

- 주의를 기울이는 운전자가 있으면 몇 시간 동안 해제 없이 주행할 수 있다.
  시각 기반 운전자 모니터링이 주의를 유지하도록 돕고,
  1.0부터는 openpilot이 켜져 있지 않을 때도 졸음 감지가 항상 작동한다.
- 26개 브랜드의 335개 차종을 지원한다.
  Toyota, Hyundai, Ford, Rivian 등이 포함되며,
  comma four를 쓰면 5분 만에 차에 연결된다.
- 연구, 데이터셋, 코드가 처음부터 공개되어 있고
  누구나 무료로 쓰고 포크하고 출시할 수 있다.
- 실제 사용자에게 출시된 첫 종단 간 주행 정책(end-to-end driving policy)이다.
  조향은 2021년, 가속은 2022년 베타였고 1.0에서 둘 다 들어갔다.

글은 NVIDIA의 자체 주행 벤치마크에서 NVIDIA Alpamayo,
Qwen-Drive 같은 오픈소스 주행 모델보다 최고 성능을 낸다고 주장한다.

## 분석

### 규칙 없이 데이터로 배운다는 설계가 제품의 중심이다

글의 첫 문단은 규칙을 쓰지 않았다는 점을 자랑으로 내세운다.
모델은 영상에서 사람의 조향과 가속을 흉내 내도록
학습되고, 신호등이나 차선에 대한 별도 코드가 없다.
이 방식은 규칙 목록을 손으로 늘리는 방식과 달리 데이터가
늘수록 행동이 좋아진다는 논리에 기댄다.
반면 이 논리는 모델이 데이터에서 배우지 못한 상황에서
어떻게 행동하는지를 말해 주지 않는다.

### 제품은 운전자 감시 위에서 완결된다

“Hands off. Eyes on.”이라는 소제목이 제품의 위치를 말해 준다.
글은 완전 자율 주행이 아니라,
운전자가 주의를 유지한다는 조건 아래의 장시간 주행을 약속한다.
졸음 감지가 항상 켜져 있는 것도 운전자의 상태를 시스템의 일부로 보는 설계이다.

### 차를 만들지 않고 이미 가진 차에 얹는다

글은 자율 주행에서 차 쪽은 문제가 아니었다고
보고, 지원 차종 335개로 이를 뒷받침한다.
CarPlay가 지도와 음악을 업그레이드하듯 크루즈 컨트롤을
업그레이드하는 장치라는 비유가 이 위치를 보여 준다.
이 전략은 차종별 지원 범위가 기능 범위를 좌우한다는 제약을 함께 안고 있다.

## 비평

### 안전에 대한 수치가 글에 없다

글에는 충돌, 해제 빈도, 사고율 같은 안전 지표가 없다.
HN에서 druidsbane는 openpilot이 적어도 2건의 충돌과 3명의
사망에 연루되었다고 NHTSA 문서를 들었다.[^druidsbane]
karlosvomacka는 해당 문서가 고속도로 속도에서 정지했거나 느린 차량을
보고도 제동하지 못한 사례로 묶인다고 인용했다.[^karlosvomacka]
rco8786은 안전의 기준이 충돌 0이 아니라 사람이
운전할 때의 마일당 충돌률이어야 한다고 응수했다.[^rco8786]
JumpCrisscross도 1.0의 데이터 규모는 이해하지만
충돌과 운전자 개입 통계가 더 궁금하다고 썼다.[^jumpcrisscross]
이 비교를 하려면 마일당 지표가 있어야 하는데, 글은 이를 제시하지 않는다.

### “규칙을 쓰지 않았다”는 말의 양면

teraflop은 규칙 없이 학습한다는 것이 기계 학습에 대해서는 인상적이지만
제품에 대해서는 좋은 신호가 아니라고 했다.
데이터가 아무리 많아도 “교통법규상 빨간불에서 정지해야 한다”는
명시적 규칙이 있으면 더 낫다는 것이다.[^teraflop]
ibejoeb도 도로 규칙을 기본으로 심는 것이 합리적이며,
1,000만 분이라는 표현이 홍보용 숫자 부풀리기로 읽힌다고 했다.[^ibejoeb]
dosshell은 결정론적 알고리즘이 검증하고 추론하기 쉬운데 ASIL-B 같은
안전 등급을 이 방식으로 받을 수 있는지 물었다.[^dosshell]
roeles는 항공기 제어기에도 작은 검증된 감시 장치가
AI를 지켜보는 구조가 있다고 답했다.[^roeles]
cyberax는 Tesla가 Mobileye 하드웨어에서 전환할 때 비슷한 방식이
기본 차선 유지에서도 신통치 않았다고 했다.[^cyberax]

### 데이터의 규모에 대한 시각차

arrsingh는 1,000만 분이 많지 않고
예외 상황이 학습 데이터에서 빠질 것이라고 했다.[^arrsingh]
jstanley는 그것이 주 40시간 80년어치로 한 사람이 평생 보는 양보다 많다고
반박했고,[^jstanley] JumpCrisscross는 Waymo의 2025년 주행에
비해 한 자릿수 작지만 1.0으로는 비교적 공정하다고 했다.[^jumpcrisscross]
adeebshihadeh는 현재 openpilot이 하루 100만(분) 주행하고 그중 약 15%를
데이터센터로 수집하며 덜 흥미로운 데이터를 순환시킨다고 답했다.[^adeeb-data]
데이터의 양보다 상황의 다양성이 쟁점이라는
점에서 이 논쟁은 같은 숫자를 서로 다르게 읽은 것이다.

### 레벨 2로서의 위치

enragedcacti는 comma가 레벨 2에 자리 잡았고
가까운 미래에 그 이상으로 갈 계획이 없다고 보았다.
레벨 3의 책임까지 지려면 설치 기반이 아주 커지거나 대형 자본의
인수가 필요하다는 것이다.[^enragedcacti]
실사용자의 평도 이와 맞는다.
Exmoor는 아주 좋은 어댑티브 크루즈 컨트롤에 가깝고
운전자가 계속 개입해야 한다고 했고,[^exmoor] chunkyks는
정체 구간 출퇴근에서 삶의 질이 가장 크게 오른 장치라고 했다.[^chunkyks]
다만 Exmoor는 얼굴 추적이 지나치게 민감해 고개를
조금만 돌려도 경고한다고 불편을 말했다.

### 릴리스 정보와 버전 번호

1970-01-01은 0.11에서 1.0으로의 도약이 큰데 변경 기록이 없고
마케팅 같다고 했다.[^1970]
eightysixfour는 회사의 입장이 1.0을 단일 모델로 하는 종단 간 주행으로 삼는
것이었고, 그 모델이 제공되어 버전을 올렸다고 설명했다.[^eightysixfour]
따라서 1.0은 성숙도 선언이 아니라 아키텍처 전환의 표시라는
해석이 맞아 보이지만, 글 자체는 이 의미를 설명하지 않는다.

### 공개 범위

글은 연구와 데이터셋과 코드가 모두 공개라고 쓰지만,
surround는 훈련 데이터셋과 파이프라인은 오픈소스가 아니며
운전 데이터는 옵트아웃하지 않으면 수집된다고 짚었다.[^surround]
adeebshihadeh는 가장 큰 주행 데이터셋을 곧 공개하려 하며
그때까지 Hugging Face의 데이터, 월드 모델, 훈련 스택 일부,
장치 코드가 공개되어 있다고 답했다.[^adeeb-open]
“모든 것이 공개”라는 문장은 현재 시점에서는 과장이고,
회사 쪽도 이를 부분적으로 인정한 셈이다.

## 인사이트

### 보조 시스템의 평가는 마일당 지표로 한다

충돌 몇 건이라는 절대 수치는 비교 기준이 되지 못한다.
rco8786의 지적대로 같은 거리당 사람의 충돌률과 비교해야 하고,
그러려면 사용 거리, 운전자 개입, 충돌이 공개되어야 한다.[^rco8786]
이런 지표가 공개되면 이 비교가 가능해지고,
공개되지 않으면 안전 논쟁은 일화 싸움으로 남는다.

### 학습으로 얻은 행동에는 규칙 기반 안전망을 별도로 둔다

roeles가 소개한 항공기 제어기의 방식, 즉 작은 검증된 감시 장치가
복잡한 알고리즘을 지켜보는 구조는 학습 모델의 한계를 보완한다.[^roeles]
teraflop과 ibejoeb의 지적도 같은 방향이다.[^teraflop]
모델이 규칙을 배웠다는 설명과 별개로, 어떤 상황에서도
어기지 않는 최소 규칙을 검증 가능한 층에 두는 설계를 요구할 수 있다.

### 주행 보조의 가치는 운전자의 개입을 전제로 따진다

사용자들의 평가는 장시간 단조로운 운전의 피로를 줄이는 쪽에 모여 있다.[^exmoor]
계속 주의해야 한다면 시간을 아끼지 못한다고
보는 사람도 있어서 가치는 사용 패턴에 따라 달라진다.
장거리 운전이 잦은 사람에게 이득이 크다는 경험이 이 구분을 보여 준다.

---

[^druidsbane]: <https://news.ycombinator.com/item?id=50910160>

[^karlosvomacka]: <https://news.ycombinator.com/item?id=50910316>

[^rco8786]: <https://news.ycombinator.com/item?id=50910945>

[^jumpcrisscross]: <https://news.ycombinator.com/item?id=50909762>

[^teraflop]: <https://news.ycombinator.com/item?id=50910189>

[^ibejoeb]: <https://news.ycombinator.com/item?id=50910433>

[^dosshell]: <https://news.ycombinator.com/item?id=50910059>

[^roeles]: <https://news.ycombinator.com/item?id=50910109>

[^cyberax]: <https://news.ycombinator.com/item?id=50911694>

[^arrsingh]: <https://news.ycombinator.com/item?id=50909603>

[^jstanley]: <https://news.ycombinator.com/item?id=50909745>

[^adeeb-data]: <https://news.ycombinator.com/item?id=50911599>

[^enragedcacti]: <https://news.ycombinator.com/item?id=50909819>

[^exmoor]: <https://news.ycombinator.com/item?id=50910650>

[^chunkyks]: <https://news.ycombinator.com/item?id=50909862>

[^1970]: <https://news.ycombinator.com/item?id=50909898>

[^eightysixfour]: <https://news.ycombinator.com/item?id=50910190>

[^surround]: <https://news.ycombinator.com/item?id=50913840>

[^adeeb-open]: <https://news.ycombinator.com/item?id=50913876>
