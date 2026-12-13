# Oracle EBS Cloud Manager의 OpenTofu 전환

원문: [Oracle goes vegan: Dumps Terraform for OpenTofu](https://www.thestack.technology/oracle-dumps-terraform-for-opentofu/)

HN 토론: <https://news.ycombinator.com/item?id=40365198> (255점, 183개 댓글)

GN 토론: <https://news.hada.io/topic?id=14853>

## 요약

The Stack은 2024년 5월 14일 기사에서 Oracle이 E-Business Suite(EBS) Cloud
Manager의 내부 도구를 Terraform에서 오픈소스 포크 OpenTofu로 바꿨다고 전한다.
EBS는 CRM과 구매, 공급망 소프트웨어를 묶은 기업용 업무 애플리케이션 제품군이고,
Cloud Manager는 EBS 고객이 Oracle Cloud로 옮겨 갈 때 쓰는 주된 도구로 소개된다.
리눅스 기반 환경의 이전과 새 환경 프로비저닝, 수명 주기 관리에 쓰인다.

Oracle의 EBS 제품 이사 Terri Noyes는 블로그에서
Cloud Manager 24.1.1.1 업데이트를 알리며 “곧 있을
Terraform 라이선스 변경 때문에” Terraform에서 OpenTofu로 바꿨다고 적었다.
고객은 2024년 6월 30일까지 반드시 이 버전으로 올려야 하고, 같은 릴리스에서
보안 수준(security level)과 지원 가능성을 위해 다른 구성 요소도 갱신했다고 한다.
기사는 Cloud Manager가 Terraform 엔진 위에
Oracle 이름을 씌운 도구로 보인다고 덧붙인다.

배경은 HashiCorp가 2023년에 Terraform과 다른 제품의
라이선스를 MPL 2.0에서 더 제한적인 BSL 1.1로 바꾼 일이다.
이에 OpenTofu 포크가 빠르게 나왔고 Linux Foundation이 맡았으며, 2024년 3월에
나온 1.7이 처음으로 기업이 쓸 만한 버전이라는 평가를 받았다고 기사는 적는다.
같은 해 4월 말에는 IBM이 HashiCorp를 67억 달러에 인수하기로 했다.

## 분석

### 하위 구현의 교체와 그 신호

기사는 이 전환을 가장 허용적인 IaC(Infrastructure as Code) 도구를 쓰면서
라이선스 문제를 피하려는 단순한 결정으로 본다.
OpenTofu는 Terraform의 거의 그대로 대체되는 도구라서
복잡한 EBS 환경을 클라우드로 옮기려는 고객에게는 사소한 구현 세부 사항에 가깝다.
그러나 대기업이 포크를 충분히 견고하다고
판단했다는 신호이기도 하다고 기사는 말한다.

### 시점이 만든 의미

공지의 시한은 6월 30일이고 이유는 “곧 있을” 변경이다.
IBM의 HashiCorp 인수가 발표된 직후라는 점은 기사가 전하는 사실이고,
인과 관계를 단정하는 것은 기사가 아니라 독자의 해석이다.
기사 자체가 단정하지 않는 부분이므로,
라이선스 변경의 내용과 인수 사이를 이어 읽는 것은 별도의 추정이다.

## 비평

### 근거가 공급자 쪽 한 문장이다

기사에서 전환 이유의 직접 근거는 Oracle 블로그의 한 문장이다.
어떤 라이선스 조항이 문제였는지, Oracle의 사용 방식이 BSL의
제한에 걸리는지, 대안 평가에 무엇을 비교했는지는 나오지 않는다.
라이선스 위험에 대한 서술은 기사의 해석이며,
확인할 수 있는 공급자 서술은 “라이선스 변경 때문에”라는 이유뿐이다.

### 단순화된 동기 서술

Lockal은 같은 논리라면 Oracle이 MySQL도
MariaDB로 바꿔야 하지 않느냐고 반문했다.[^Lockal]
Oracle이 자사 제품에서는 오픈소스 라이선스 이점을
그대로 누리는 쪽이라는 비대칭을 짚은 것이다.
rswail도 Oracle 자신의 라이선스 집행 방식을 생각하면
라이선스를 이유로 드는 것이 아이러니하다고 적었다.[^rswail]
기사의 동기 설명은 Oracle의 다른 제품과 일관성을 따지지 않는다.

## 인사이트

### 경쟁사의 선택이 인수 가치에 미치는 영향

jph는 이 전환이 Oracle에 IBM을 상대로 한 큰 경쟁상의 논거가 되고,
IBM이 인수한 HashiCorp의 가치와 Oracle 고객층 안의
Terraform 발판을 함께 깎는다고 읽었다.[^jph]
라이선스를 바꾼 회사의 가장 큰 고객 가운데 하나가
이탈할 수 있다는 점이 비용의 크기를 보여 준다.
도구 한 개의 교체가 아니라 상용 파트너십과 인수 논리를 건드리는 선택이다.

### 포크의 위험을 재는 기준

8organicbits는 프로젝트가 비오픈소스로 재라이선스될 위험을 기여자 다양성과 상표
소유, 기여자 계약, 라이선스 조건으로 가늠할 수 있다고 제안했다.[^8organicbits]
Linux 커널 같은 프로젝트는 낮은 위험으로 꼽힌다.
OpenTofu가 재단 아래에 있다는 점은 같은 기준에서
Oracle 같은 대기업이 안심하는 근거와 맞닿는다.

### 두 도구 중 어느 쪽이 받아들여질지는 열려 있다

GeekNews의 bus710은 OpenTofu 지지자들이 HashiCorp의 경고와 여론전을
불쾌하게 여긴다고 전하면서도, IaC가 처음부터 상업적 사용을 염두에 둔 도구이고
사용자도 비싼 클라우드 서비스를 쓰는 상황이라 어느 쪽이
더 널리 받아들여질지는 지켜봐야 한다고 적었다.[^bus710]

### 포크 쪽의 참여

OpenTofu 기여자 cube2222는 더 많은 기업, 특히 큰 기업이
OpenTofu를 쓰는 것을 반기며 1.7 릴리스의 종단 간 State 암호화와
provider 정의 함수 개선을 소개했다.[^cube2222]
이는 사용자 확보 경쟁이 기능 격차 만들기와 함께 진행되고
있음을 보여 주는 당사자의 서술이다.

---

[^Lockal]: <https://news.ycombinator.com/item?id=40365450>

[^rswail]: <https://news.ycombinator.com/item?id=40365649>

[^jph]: <https://news.ycombinator.com/item?id=40365393>

[^8organicbits]: <https://news.ycombinator.com/item?id=40365778>

[^cube2222]: <https://news.ycombinator.com/item?id=40368409>

[^bus710]: <https://news.hada.io/topic?id=14853#cid25341>
