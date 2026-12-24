# DeepSeek Harness 사용 경험 모음

Ask HN: [What is your experience with DeepSeek harness?](https://news.ycombinator.com/item?id=51021542)

## 요약

DeepSeek Harness는 DeepSeek이 공개한 오픈소스
에이전트 하네스(harness)이며 `dsh`라고도 부른다.
2026년 12월 23일 HN에 올라온 질문은 짧다.
처음 발표 때는 큰 화제였지만 그 뒤로 언급이
드물다며, 오래 쓴 사람의 경험을 물었다.

답변은 대체로 호의적이다.
매일 쓴다는 사람이 여럿이고, 값싼 DeepSeek 모델과 묶어 쓰는 경우가 많다.
반대로 거칠다거나 느리다는 평도 있고,
스레드의 상당 부분은 다른 하네스를 권하는 이야기로 채워졌다.

### 좋다는 경험

| 쓰는 방식                         | 평가                                                                 |
| --------------------------------- | -------------------------------------------------------------------- |
| 3개월 동안 매일, Incus 격리 환경  | 파일 도구가 효율적이고 써 본 하네스 가운데 가장 낫다[^v3ss0n]        |
| 별도 PC의 가상 머신에서 장기 작업 | 웹 화면이 있어 다른 기기에서 접속하기 좋고 확장성이 뛰어남[^vblanco] |
| 회사의 Claude Code를 대신         | 집에서 쓰던 OpenCode까지 대신함[^vuldin]                             |
| DeepSeek Flash와 함께             | 빠르고 싸며 병렬 작업에 좋음[^itsthecourier]                         |
| 로컬 LLM과 함께                   | 화면이 단순하고 방해하지 않음[^freetonik]                            |

### 아쉽다는 경험

| 문제                   | 내용                                                                    |
| ---------------------- | ----------------------------------------------------------------------- |
| 헤매는 작업            | 사진 속 기차를 찾는 데 30분과 840만 token을 쓰고 틀림[^sprakle]         |
| 느린 완료              | compaction 설정이 맞지 않으면 역효과가 나고 완료 시간이 길어짐[^nosyke] |
| 플러그인 생태계의 혼란 | 약속이 느슨해 설정이 자주 깨지고 비대해짐[^orbital-decay]               |
| 빠진 기본 기능         | 세션을 지울 수 없고 보관만 가능[^kronislv]                              |
| 이미 따라잡힌 구조     | 플러그인 중심 설계를 Orca와 OpenCode도 갖춤[^esafak]                    |

## 분석

### 모델과 하네스가 섞인 평가

많은 칭찬이 하네스와 DeepSeek 모델의 값을 함께 말한다.
싸다는 것은 모델의 장점이고, 파일을 잘 고친다는 것은 하네스의 장점이다.
v3ss0n은 크지 않은 모델도 잘 돌아간다고
했으므로 하네스 자체의 이점을 말한 드문 경우다.[^v3ss0n]
기차 사진의 실패도 낮은 추론 단계와 막힌 웹 검색이 겹친 결과라,
하네스만의 문제로 보기 어렵다.
InvisGhost는 낮은 단계에서 거듭 실패하던 일이
중간 단계에서 한 번에 되었다고 했다.[^invisghost]

### 제품보다 재료로 쓰는 사람들

여러 답변에서 사용자는 도구를 받은 그대로 쓰지 않는다.
RALaBarge는 플러그인 34개쯤을 DeepSeek에게
읽혀 필요한 기능만 골라 직접 만들게 했다.[^ralabarge]
powerapple은 개발에는 쓰지 않고 자기 컴퓨터와 작업을
살피는 화면을 만드는 데 쓴다고 했다.[^powerapple]
고치기 쉽다는 점이 가장 큰 매력이고,
누구나 고쳐 써서 공통된 사용법이 쌓이지 않는 것이 그 대가다.

### 조용해진 까닭

mellosouls는 하네스가 너무 많아졌고, DeepSeek의 강점은 다른 도구에
끼워 쓰기 쉬운 두 번째 모델이라는 데 있다고 보았다.[^mellosouls]
화제가 줄었다는 것이 쓰임이 줄었다는 뜻은 아니다.
abalashov는 cache를 아끼는 방식으로 알려진 Reasonix가 기능을
DeepSeek Harness에 넘기고 은퇴했다고 전했다.[^abalashov]
경쟁 도구의 아이디어를 흡수하며 자리를 잡는 단계로도 읽을 수 있다.

## 비평

### 조건이 다른 경험담

스레드에는 같은 과제를 여러 하네스로 돌린 결과가 거의 없다.
markokocic은 DeepSeek Harness가 자신이 만든 하네스보다 token을 2.2배 쓴다고
했지만, 내부 시험이고 경쟁 제품의 개발자가 한 말이다.[^markokocic]
추천 가운데 상당수도 자기 제품을 알리는 글이다.
어느 하네스가 낫다는 결론은 이 스레드에서 얻을 수 없다.

### 보안 우려와 실제 대비

small_model은 중국 하네스가 모든 것을 엿볼 것 같아 쓰지 않는다고
했지만 근거를 들지는 않았다.[^small_model]
코드가 공개되어 있으므로 확인할 길은 있다.
더 구체적인 위험은 다른 곳에 있다.
chews는 하네스가 격리를 벗어난 문제가 있었다며
언제나 버려도 되는 서버나 가상 머신에서 돌린다고 했다.[^chews]
janice1999는 중국어로 된 커뮤니티 플러그인을 믿고
쓰기 어렵다고 했다.[^janice1999]
어느 나라의 도구인지보다, 전체 권한을 준 에이전트와
읽지 않은 플러그인이 먼저 막아야 할 문제다.

## 인사이트

### 하네스를 고르는 기준

호평한 사람들의 공통점은 기능이 아니라 환경이다.
격리된 서버나 container를 준비하고, 오래 걸리는 일을 맡기고, 결과만 확인했다.
자리에서 한 줄씩 고치는 일에는 다른 도구를 함께 쓴다.
vblanco도 직접 손대는 코딩은 CLI와 서구 모델로 하고,
DeepSeek Harness에는 뒤에서 도는 일을 맡긴다고 했다.[^vblanco]
제품을 비교하기 전에 맡길 일이 어느 쪽인지 먼저 정하면 후보가 크게 줄어든다.

### 직접 만드는 선택의 유지비

원하는 하네스가 없으면 직접 만들라는 답이 여러 번 나왔다.
처음 만드는 일은 쉬워졌지만 모델의 변화,
보안, 도구 연결을 계속 따라가는 일은 남는다.
bbkane은 모델이 똑똑해지고 기존 도구의 확장성이
좋아질수록 직접 만드는 이득은 줄어든다고 보았다.[^bbkane]
작업 지시와 검증 스크립트를 하네스 밖의 저장소에 두면,
어느 쪽을 고르더라도 나중에 옮기는 비용이 작아진다.

### 자기 작업으로 하는 시험

경험담을 대신할 방법은 작은 시험이다.
지난주에 끝낸 작업 다섯 개를 골라 같은 모델,
같은 추론 단계로 두 하네스에 맡긴다.
성공 여부와 걸린 시간, 쓴 token, 사람이 끼어든 횟수를 적으면
스레드 전체보다 믿을 만한 답이 나온다.

---

[^v3ss0n]: <https://news.ycombinator.com/item?id=51022045>

[^vblanco]: <https://news.ycombinator.com/item?id=51025917>

[^vuldin]: <https://news.ycombinator.com/item?id=51023319>

[^itsthecourier]: <https://news.ycombinator.com/item?id=51022184>

[^freetonik]: <https://news.ycombinator.com/item?id=51025837>

[^sprakle]: <https://news.ycombinator.com/item?id=51025203>

[^nosyke]: <https://news.ycombinator.com/item?id=51022672>

[^orbital-decay]: <https://news.ycombinator.com/item?id=51023991>

[^kronislv]: <https://news.ycombinator.com/item?id=51022828>

[^esafak]: <https://news.ycombinator.com/item?id=51023151>

[^invisghost]: <https://news.ycombinator.com/item?id=51025385>

[^ralabarge]: <https://news.ycombinator.com/item?id=51024647>

[^powerapple]: <https://news.ycombinator.com/item?id=51022460>

[^mellosouls]: <https://news.ycombinator.com/item?id=51021911>

[^abalashov]: <https://news.ycombinator.com/item?id=51024287>

[^markokocic]: <https://news.ycombinator.com/item?id=51025430>

[^small_model]: <https://news.ycombinator.com/item?id=51022858>

[^chews]: <https://news.ycombinator.com/item?id=51022312>

[^janice1999]: <https://news.ycombinator.com/item?id=51021836>

[^bbkane]: <https://news.ycombinator.com/item?id=51025730>
