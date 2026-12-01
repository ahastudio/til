# Failover 상시 운용

원문: [If you want failover to work, use it often • Benjamin Cane](https://bencane.com/posts/2026-11-25-failover-often/)

HN 토론: <https://news.ycombinator.com/item?id=50689816> (392점, 89개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ofk8po/if_you_want_failover_work_use_it_often> (11점, 2개 댓글)

GN 토론: <https://news.hada.io/topic?id=38080>

## 소개

Benjamin Cane의 글로, 백업은 마지막으로 복원해 본 시점만큼만 믿을 수 있다는
오래된 말을 failover에 적용한다.
자주 쓰지 않는 failover는 필요할 때 동작하지 않을 수 있다는 것이 주장이다.
글은 warm standby와 액티브-액티브가 각각 왜 충분하지
않은지 보이고,
failover를 평소 운영, 특히 변경 배포에 끼워 넣는 방법을 제안한 뒤,
이 방법이 검증하지 못하는 것을 짚으며 끝난다.

## warm standby의 함정

warm standby는 애플리케이션이 떠 있고 인프라가 준비되어 있고 헬스 체크가
통과해서
트래픽을 받을 준비가 된 것처럼 보인다.
그러나 환경이 몇 달 동안 놀고 있으면 시작할 때 맺은 데이터베이스와 캐시 연결이
유휴 시간 제한이나 최대 연결 수명 없이 낡을 수 있다.
그 사이 의존 대상이 바뀌고 방화벽 규칙이 수정되고 자격 증명이 만료되어도 알 수
없다.
헬스 체크가 실제 트래픽과 같은 의존 대상, 네트워크 경로, 자격 증명을 쓰지 않으면
이런 문제를 놓친다.
그래서 운영 트래픽을 옮기는 순간에야 오래 숨어 있던 문제가 드러나고, 그것이 장애
중이라는 점이 최악이다.

## 액티브-액티브의 한계

액티브-액티브는 위 문제를 대부분 피하지만 만능이 아니다.
평소에는 트래픽이 환경들에 나뉘어 문제가 없어 보이지만,
failover하면 남은 환경이 훨씬 많은 트래픽을 받아야 한다.
용량 계획이 있는 것과 그 계획이 운영에서 실행되는 것은 다르다.
글은 환경이 셋 이상인 팀에서 이를 자주 본다고 한다.
정상 failover는 둘로 줄이는 것인데 가끔 예기치 않게 하나로 운영해야 하고, 그때
남은 환경이 전체 트래픽을 감당하지 못한다는 것이다.

HN의 hibikir는 같은 맥락에서, 일부 하드웨어가 전체 부하를 받아야 하는 실제
failover에서만 나타나는 오류 종류가 있으며 가용 영역(AZ)이나 리전 전체를 몇 시간
내려 보아야 드러난다고 보탰다.[^hibikir]
이에 매 요청이 곧 검증이라고 설명한 jiggawatts는 영역별로 순차 중단하며
배포하므로 자주 시험된다고 했지만,
자신이 다루는 시스템은 부하가 미미해 용량 문제가 없다고 밝혔다.[^jiggawatts]

## 변경 배포에 failover 넣기

글의 해법은 변경을 배포할 때마다 failover를 쓰는 것이다.
트래픽을 한 환경에서 빼서 옮기고, 그 환경에 변경을 배포하고 검증한 뒤, 트래픽을
되돌린다.
이 일이 계획된 failover가 되어 한 번 실행하면 동작하는지 바로 알 수 있다.
배포가 잦을수록 운영팀이 절차에 익숙해지고, 자주 쓸수록 자동화할 이유가 커지며,
결국 failover가 자동화되고 잘 이해된 아무 일도 아닌 것이 된다.
비상시에만 또는 몇 달에 한 번 연습으로 쓰는 절차와는 완전히 다르다는 것이 글의
요지다.

## 설계에 주는 질문

자주 failover한다면 세 가지를 자문해야 한다.
데이터는 일관되게 남는지, 복제 지연이 문제를 만들지 않는지.
진행 중인 트래픽은 실패하는지, 클라이언트가 재시도하는지, 사용자에게 영향이
있는지.
failover에 실제로 얼마나 걸리고 그 시간이 허용되는지.
failover가 표준 운영의 일부가 되면 이 문제를 풀거나 의식적으로 절충을 받아들여야
하고,
이것이 변경 때뿐 아니라 비상시의 플랫폼도 강하게 만든다고 글은 쓴다.

## 한계

글은 마지막에 계획된 변경 중 failover가 트래픽을 옮기는 능력은 검증하지만 예기치
않은 장애에서 무슨 일이 생기는지까지 검증하지는 않는다고 단서를 붙인다.
자동 장애 감지와 복구에 의존한다면 그 장치는 따로 시험해야 한다.
계획된 트래픽 이동과 예기치 않은 장애는 같지 않다는 것이다.
그래도 평소에 failover를 쓰면 통제할 수 있는 동안 문제를 발견하게 되며,
이상이 있으면 트래픽을 되돌리고 원인을 찾을 수 있다는 것이 글의 마무리다.

## 비평

### 비용과 동기의 문제

stackskipton은 회사들이 시험하지 않는 이유가 하고 싶지 않아서라고 보았다.
경영진의 추진력이 없고 시험하다 장애가 나면 엔지니어링 팀이 책임을 지며,
대부분의 회사는 말하는 만큼의 가동 시간이 필요하지도 않다는
것이다.[^stackskipton]
mlhpdx는 자신이 일한 거의 모든 회사에서 장애로 실제 금전적 손실이 있었고 SLA
위약금까지 겪었다고 반박했다.[^mlhpdx]
tonymet는 문제는 시험하자고 설득하는 것이 아니라 프로토콜을 개발하고 연습할
예산이라고 했고,[^tonymet]
simonw는 좋은 failover는 고객에게 영향이 없다고 짧게 답했으며,[^simonw]
solatic은 고객에게 영향이 나는 것은 변명이 되지 않으며 고객에게 노출되지 않는
병렬 환경에서 연습하면 된다고 했다.[^solatic]
이 병렬 환경의 한계는 thakoppno가 짚었는데, 실제 사용자 만 명의 네트워크 조건과
p99 행동을 흉내 내는 것이 어렵다는 것이다.[^thakoppno]
글은 이 비용을 다루지 않는다.

### 과도한 안전장치의 위험

bonoboTP는 사용자 열 명의 웹 앱에 탱크 수준의 견고함을 만드는 것이 시간 낭비가
될 수 있으며, 점검, 경보, 정기 연습이 쌓이면 아무도 이해하지 못하는 더미가 되고
경보 피로가 생긴다고 경고했다.[^bonoboTP]
Blackarea는 SRE 관행이 요구하는 카나리, failover, 훈련 때문에 몇 군데를 빼면
필요 없는 복잡성이 개발자에게 부과된다고 호소했다.[^Blackarea]
ianburrell은 신뢰성은 나중에 붙이기 어렵고 쿠버네티스가 이를 쉽게 만든다고
보았고,[^ianburrell]
bombcar는 1대에서 2대로 가는 단계가 가장 크며 처음부터 둘로 시작하면 이후 확장이
쉽다고 했다.[^bombcar]
글의 권고가 어느 규모부터 적용되는지는 글이 밝히지 않는다.

### 연습이 습관이 될 때의 부작용

hinkley는 배포가 줄면 애플리케이션이 평소보다 두세 배 오래 떠 있어 메모리 누수의
피드백 루프가 열린다고 짚었고,[^hinkley-leak]
xyzzy_plugh는 호스트를 최대 일주일마다 강제로 교체하되 누수를 가리는 용도로
쓰지는 말라고 권했다.[^xyzzy_plugh]
hinkley는 또 98% 동작하는 절차가 100% 동작한다는 착각을 부르고 안전장치가 풀리는
최신성 편향(recency bias)을 경고하며,
어떤 절차를 두 배 더 쓰게 하려면 네 배의 안정성을 목표로 해야 한다고
썼다.[^hinkley-recency]
자주 쓴다는 것이 곧 안전하다는 뜻은 아니라는 주의다.

## 기억할 원칙

### 쓰지 않는 것은 믿지 않는다

글의 첫 문장은 쓰지 않는 failover를 믿지 말라는 것이다.
UltraSane은 이중화 전환을 신뢰하려면 몇 년간 자주 전환해 유지해야 하며 최소
6개월마다는 해야 한다고 썼다.[^UltraSane]
torvald의 문장은 하기 두려우면 충분히 자주 하지 않는 것이라는 것이다.[^torvald]
Lobste.rs의 doctor_eval은 자신의 황금률이 실행되지 않으면 동작하지 않는다는
것이라고 썼다.[^doctor_eval]

### 배포에 끼워 넣어 비용을 낮춘다

stroebs는 회사가 매주 다른 데이터 센터로 failover하며,
수년 전 소프트웨어 배포에 8시간과 엔지니어 10~15명이 필요했는데 지금은 1~2분과
한 명으로 줄었다고 소개했다.[^stroebs]
computerdork는 같은 방식으로 릴리스하던 회사를 경험했다고 했다.[^computerdork]
rskeens는 매년 재해 복구의 날이 있었고 처음에는 계획대로 되는 것이 없었지만 몇
해 뒤에는 약간의 불안만 남았으며,
직원 문서의 사각지대를 이만큼 채워 준 것이 없었다고 썼다.[^rskeens]
반대로 jamesfinlayson은 연례 점검이 있었는데도 실제 재해에서 복구에 일주일이
걸린 사례를 들었다.[^jamesfinlayson]

### 계획된 이동은 장애 시험의 일부일 뿐이다

글의 단서대로 계획된 failover는 예기치 않은 장애를 대신하지 못한다.
dangoodmanUT는 FoundationDB가 정상 재구성과 복구 재구성을 나누지 않고 복구만
있는 설계라서 복구 경로가 늘 시험된다고 설명했다.[^dangoodmanUT]
romanhn은 PagerDuty의 Failure Fridays처럼 통제된 장애 주입으로 이를 보완한다고
했고,[^romanhn]
Lobste.rs의 polywolf는 서비스를 매주 failover하게 만든 경험에서 설계를 돌아보게 한다는 대목이 사실이라고 확인했다.[^polywolf]

---

[^hibikir]: <https://news.ycombinator.com/item?id=50692309>

[^jiggawatts]: <https://news.ycombinator.com/item?id=50691362>

[^stackskipton]: <https://news.ycombinator.com/item?id=50690173>

[^mlhpdx]: <https://news.ycombinator.com/item?id=50690737>

[^tonymet]: <https://news.ycombinator.com/item?id=50690399>

[^simonw]: <https://news.ycombinator.com/item?id=50690452>

[^solatic]: <https://news.ycombinator.com/item?id=50690467>

[^thakoppno]: <https://news.ycombinator.com/item?id=50690504>

[^bonoboTP]: <https://news.ycombinator.com/item?id=50691015>

[^Blackarea]: <https://news.ycombinator.com/item?id=50691238>

[^ianburrell]: <https://news.ycombinator.com/item?id=50694079>

[^bombcar]: <https://news.ycombinator.com/item?id=50694670>

[^hinkley-leak]: <https://news.ycombinator.com/item?id=50693137>

[^xyzzy_plugh]: <https://news.ycombinator.com/item?id=50693220>

[^hinkley-recency]: <https://news.ycombinator.com/item?id=50693119>

[^UltraSane]: <https://news.ycombinator.com/item?id=50690243>

[^torvald]: <https://news.ycombinator.com/item?id=50690475>

[^stroebs]: <https://news.ycombinator.com/item?id=50692396>

[^computerdork]: <https://news.ycombinator.com/item?id=50690490>

[^rskeens]: <https://news.ycombinator.com/item?id=50692237>

[^jamesfinlayson]: <https://news.ycombinator.com/item?id=50694108>

[^dangoodmanUT]: <https://news.ycombinator.com/item?id=50690495>

[^romanhn]: <https://news.ycombinator.com/item?id=50690731>

[^polywolf]: <https://lobste.rs/s/ofk8po/if_you_want_failover_work_use_it_often#c_ptvsqq>

[^doctor_eval]: <https://lobste.rs/s/ofk8po/if_you_want_failover_work_use_it_often#c_iywjbc>
