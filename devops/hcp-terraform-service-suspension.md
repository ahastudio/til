# HCP Terraform 서비스 중단

원문: [HashiCorp Services Status](https://status.hashicorp.com)

HN 토론: <https://news.ycombinator.com/item?id=50889233> (598점, 370개 댓글)

GN 토론: <https://news.hada.io/topic?id=38990>

## 요약

HashiCorp의 서비스 상태 페이지는 HCP Terraform(이전 이름 Terraform Cloud,
Terraform SaaS) 환경에서 무단 접근을 확인했다고 알린다.
조사는 사고 대응 절차에 따라 진행 중이며,
활동을 차단하려고 HCP Terraform 서비스를 중단했다고 한다.
이 사고는 5일째 진행 중으로 표시되고,
영향 범위는 HCP Waypoint와 HCP Terraform이다.

### 영향을 받지 않는 제품

HashiCorp는 Vault, Terraform, Packer, Boundary, Consul,
Nomad 같은 자체 운영(self-managed)과 온프레미스 제품은
이번 무단 접근의 영향을 받지 않았고 범위 밖이라고 밝힌다.
공개된 커뮤니티 제품이나 엔터프라이즈 제품 릴리스가
침해되었다는 증거도 찾지 못했다고 한다.
영향을 받은 고객이 확인되면 알리겠다고 약속한다.

### 복구 계획

12월 14일 19시 39분(UTC)의 갱신은 복구 계획을 알렸다.
HashiCorp는 HCP Terraform의 서비스 복구를 준비하고 있으며, 미국 동부 시각
12월 14일 월요일 오후 8시(태평양 시각 오후 5시)까지 복구하겠다고 예상했다.
서비스를 중단한 뒤에는 고객이 자신의
테넌트(tenant) 운영을 직접 다시 켜야 하는 기능을 도입하고 있다.
고객이 재개 시점을 스스로 정하고 통제할 수 있게 하려는 것이다.

### 복구 완료

HashiCorp의 보안 공지는 12월 15일 5시 33분(UTC)에 HCP Terraform 서비스를
완전히 복구했고 고객이 작업을 재개할 수 있다고 알렸다.[^hcsec]
통제된 재개를 위해 모든 실행과 워크스페이스의 `auto-apply`를 꺼 두었고,
고객이 로그인해서 자동 승인을 직접 다시 켜야 한다.
복구 이후의 상태 페이지에는 HCP Terraform 사고가 더는 올라 있지 않고,
HCP Infragraph와 HCP Vault Dedicated의
성능 저하 두 건만 3일째 진행 중으로 남아 있다.

### 같은 시기의 다른 장애

상태 페이지에는 이번 사고와 별개로 두 건의 성능 저하가
3일째 진행 중이라고 표시된다.
HCP Infragraph에서는 일부 스냅샷이 영향을 받아 기존 데이터는
조회할 수 있지만 새 스냅샷 예약은 실패한다.
HCP Vault Dedicated에서는 기존 클러스터는 계속 동작하고 재해 복구 장애 조치도
가능하지만, 백업으로 클러스터를 복원하거나, 장애 조치 뒤 원래 클러스터로
돌아가거나, 새 클러스터를 만들고 확장하고 업그레이드하는 일은 할 수 없다.

### 앞선 경과

12월 9일 16시 13분(UTC)에 첫 공지가 올라왔고,
12월 11일에는 영향을 받은 고객이 일부이며 그들에게 직접 알렸다는 갱신이 있었다.
HashiCorp의 보안 공지 HCSEC-2026-64는 12월 5일에
CI 시스템에서 악성 활동을 확인했다고 밝힌다.[^hcsec]

## 분석

### 서비스 중단이 곧 통제권 상실이 되는 구조

HCP Terraform은 상태 파일(state file)과 실행 환경을 대신 보관하는 서비스다.
서비스가 멈추면 계획과 적용을 할 수 없을 뿐 아니라,
상태를 꺼내 다른 곳으로 옮기는 일도 막힐 수 있다.
HN의 dangoodmanUT는 Twitter에서 설정이나 DNS를 바꾸려고 해도
접속할 수 없어 서비스를 떠나지 못한다는 보고를 들었다고 전했다.[^dangoodman]
Atreiden은 주말이 지나도 서비스가 내려가 있어 월요일 오전 11시면 5일 연속 중단이
되며, 상태를 다시 구성하고 이전하기 시작했느냐고 물었다.[^atreiden]
semiquaver는 상태를 직접 운영하는 DynamoDB나 S3에 두는 일이
IBM에 비용을 내야 할 만큼 어려운지를 되물었다.[^semiquaver]

### 비상 경로의 설계

danielmartins는 자동화가 멈추는 비상 상황(break-glass)에 대비해 계획을
세우고, 핵심 시스템의 순환 의존을 찾아내는 일이 중요하지만
신경 쓰는 팀이 많지 않다고 했다.[^danielmartins]
hinkley는 CI가 멈춰도 배포할 수 있는 방법을 끝까지 남겨 두는 것이 자신의
배포 목표이고, CI는 그럴 필요가 없어질 때까지 필수여야 한다고 썼다.[^hinkley]
seniorThrowaway는 실제 로직을 저장소의 스크립트에 두고
CI 파이프라인은 그 스크립트를 부르기만 하게 해서
CI를 최대한 단순하게 유지한다고 했다.[^seniorthrowaway]
strickjb9는 Terraform을 GitHub Actions나 GitLab CI 같은 자체 CI에서 돌리는
방법을 제안했고,[^strickjb9] solatic은 상태 파일 접근 보호와 서버 측 plan과
apply까지 갖춘 대안으로 Terrakube를 꼽았다.[^solatic]

## 비평

### 상태 페이지가 말하지 않는 것

상태 페이지는 무단 접근이 일어났고 서비스를 멈췄다는
사실과 복구 예정 시각을 알리지만, 어떤 경로로 접근했는지,
무엇이 접근되었는지, 영향을 받은 고객이 얼마나 되는지는 밝히지 않는다.
앞선 12월 11일 갱신에는 일부 고객이 영향을 받았다는 표현이 있었고,
12월 14일 갱신은 복구 절차에 집중한다.
영향 범위는 계속 조사 중이라는 문장으로만 남아 있어서
고객이 스스로 위험을 평가하기 어렵다.

nicce는 얼마나 심각한지보다 열린 태도로 자주 소통하는 것이
중요한데 그러지 않은 것으로 안다고 비판했다.[^nicce]
alberth는 Mitchell Hashimoto의 Twitter 글을 연결했고, codethief는
IBM CEO가 소통을 거부했다는 취지의 다른 Twitter 글을 인용했다.[^codethief]
현직 직원이라고 밝힌 ashtronaut는 직원들이 소통하려 하지만
제지당한다고 썼다.[^ashtronaut]
이 주장들은 상태 페이지에서 확인되지 않으며 댓글 작성자의 신원도 확인할 수 없다.

### 사고 소통을 맡을 사람과 법무의 제약

사고 중 소통이 없었다는 지적에는 현업 경험담이 이어졌다.
wvh는 컨설팅 회사에서 이런 상황을 자주 다뤄 왔다며 고객 소통을 책임질 사람을
한 명 정해야 하고, 엔지니어는 시간이 얼마가 걸리든 고치는 일에 몰두하므로
고객을 기다리게 두는 데서 분노와 신뢰 상실의 절반이 나온다고 했다.[^wvh]
stouset은 사고 대응 한가운데서는 소통 담당이 계속 던지는 질문이 거슬리지만
이번 일을 기억하겠다고 했고,[^stouset] 소통 담당이 사고
채널에서 질문을 퍼붓는 것은 방해이므로 쉬고 있는 엔지니어 한 명을
소통팀 연락 담당으로 붙이는 것이 낫다고 덧붙였다.[^stouset-liaison]
unionpivo는 원인을 모르면 일정을 줄 수 없고 작은
회사에서 커진 중간 규모 회사가 특히 이 문제를 겪는다고 했다.[^unionpivo]
moduspol은 일정을 몰라도 소통은 할 수 있다고 보았다.[^moduspol]

법무의 역할에 대해서는 의견이 갈렸다.
bearjaws는 침해가 일어나면 법무가 들어와 소통 계획이 사라지고
서면 승인 없이는 복구 팀 밖의 누구에게도 말할 수 없다고 했다.[^bearjaws-legal]
maccard와 pcl은 법무가 하지 말라고 못 박은 적은 없고
권고했을 뿐이며 기업 내부에서 무엇을 말할지 결정한 것은
현업의 책임자들이었다고 반박했다.[^maccard][^pcl]
chippiewill는 이전 직장에서 CEO가 변호사의
조언을 넘어 고객에게 투명하게 알렸다며,
IBM의 자회사인 HashiCorp에는 그런 여유가 없을 것이라고 추측했다.[^chippiewill]
mediaman은 IBM CEO가 소통을 직접 막았다고 주장했는데,[^mediaman]
이는 상태 페이지에서 확인되지 않는 댓글 속 주장이다.

### 추측과 사실의 구분

댓글에는 공격자가 모든 비밀 값을 가졌을
것이라거나 데이터를 전부 지웠을 것이라는 짐작이 있었다.
tommyvan은 공격자가 유출 경로 중 하나로 자신의 서비스를
썼다는 사실을 영상으로 알았다고 했고, SteveNuts는 이번 사고가
유출 공격이라는 공식 정보를 본 적이 없다고 되물었다.[^tommyvan]
공식 문구에는 무단 접근이라고만 적혀 있어서,
유출 여부와 경로는 근거가 확인된 정보가 아니다.

### 장기 평가는 사고 외적 요인과 섞여 있다

nailer는 HashiCorp가 IBM에 인수되고, 오픈 소스 라이선스를 바꿨고,
유지보수 모드에 있었다는 점을 예고된 일로 정리했다.[^nailer]
이는 이번 사고의 원인을 보여 주는 증거가 아니라 회사의 장기 방향에 대한 평가다.
상태 페이지와 공지는 사고의 원인과 회사 전략을 연결하는 정보를 담고 있지 않다.

## 인사이트

### 관리형 서비스의 정지는 데이터 이동 경로의 정지이기도 하다

사용자가 선택한 해법은 이전, 자체 운영, 대체 도구로 갈렸다.
dudus는 사고 전에 alchemy.run으로 전환을 마쳤고
코드베이스가 TypeScript라 수월했다고 했다.[^dudus]
JohnMakin은 IaC는 설정이라 실제 코드를 쓸 이유가 없다고 반박했다.[^johnmakin]
어느 쪽이든 서비스가 내려가 있을
때 이전하려면 상태를 미리 내보낼 수 있어야 한다.
결국 중요한 질문은 대체재가 무엇인가보다,
서비스가 멈췄을 때 자신의 상태를 꺼내 갈 수 있는가이다.

### 복구 뒤의 재개를 고객에게 맡기는 설계

HashiCorp가 고객이 테넌트 운영을 직접 다시 켜게 하는
이유는 상태 페이지에 설명되어 있지 않다.
다만 서비스 중단 뒤에 일괄 재개하지 않고 고객이 시점을 정하게 한다는 점은,
고객이 재개 전에 자신의 계정과 비밀 값을 점검할 시간을 준다는 효과를 낳는다.
12월 15일 보안 공지는 이 기능을 모든 실행과 워크스페이스의
`auto-apply`를 끈 상태로 돌려주는 방식으로 구현했다고 알린다.

### 중단된 서비스에서 데이터를 꺼내는 길

robomc는 이런 규모의 회사라면 포렌식으로 환경을
잠그더라도 최근 백업에서 새로 세워 고객이 자기 데이터를
내려받게 할 재해 복구 계획이 있어야 한다고 보았다.[^robomc]
andix는 모든 설정과 비밀 값을 고객에게 안전하게 전달하고
서비스를 닫으면 된다고 했지만, 공격자가 계정 사이에 비밀 값을
복사해 빼돌렸을 수 있다는 문제를 스스로 덧붙였다.[^andix]
esseph는 상태 파일이 필요 없다는 주장에, 현재 존재하는 것과
존재해야 하는 것의 차이를 추적하려면 상태가 필요하다고 답했다.[^esseph]
서비스가 멈춘 동안 고객이 상태를 가져갈 경로가
없었다는 점이 이 논의의 공통 출발점이다.

### 가용성 수치는 사고 후에 다시 계산된다

bearjaws는 업타임이 일주일 만에 99.95%에서 98.6%로 떨어졌다고 썼다.[^bearjaws]
5일 연속 중단은 한 달 가용성 약정을 크게 밑도는 길이다.
계약상의 보상 여부는 서비스 수준 협약에 달려 있으며 글에 나와 있지 않다.

---

[^hcsec]: [HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems (Updated: December 15, 2026)](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-14-2026/78844)

[^dangoodman]: <https://news.ycombinator.com/item?id=50890042>

[^atreiden]: <https://news.ycombinator.com/item?id=50889234>

[^semiquaver]: <https://news.ycombinator.com/item?id=50890181>

[^danielmartins]: <https://news.ycombinator.com/item?id=50892258>

[^hinkley]: <https://news.ycombinator.com/item?id=50894889>

[^seniorthrowaway]: <https://news.ycombinator.com/item?id=50895360>

[^strickjb9]: <https://news.ycombinator.com/item?id=50890439>

[^solatic]: <https://news.ycombinator.com/item?id=50892596>

[^nicce]: <https://news.ycombinator.com/item?id=50890238>

[^codethief]: <https://news.ycombinator.com/item?id=50891801>

[^ashtronaut]: <https://news.ycombinator.com/item?id=50895829>

[^tommyvan]: <https://news.ycombinator.com/item?id=50892933>

[^nailer]: <https://news.ycombinator.com/item?id=50891551>

[^dudus]: <https://news.ycombinator.com/item?id=50890084>

[^johnmakin]: <https://news.ycombinator.com/item?id=50893526>

[^bearjaws]: <https://news.ycombinator.com/item?id=50890226>

[^wvh]: <https://news.ycombinator.com/item?id=50890910>

[^stouset]: <https://news.ycombinator.com/item?id=50892494>

[^stouset-liaison]: <https://news.ycombinator.com/item?id=50893426>

[^unionpivo]: <https://news.ycombinator.com/item?id=50893346>

[^moduspol]: <https://news.ycombinator.com/item?id=50894625>

[^bearjaws-legal]: <https://news.ycombinator.com/item?id=50890300>

[^maccard]: <https://news.ycombinator.com/item?id=50892322>

[^pcl]: <https://news.ycombinator.com/item?id=50890853>

[^chippiewill]: <https://news.ycombinator.com/item?id=50891218>

[^mediaman]: <https://news.ycombinator.com/item?id=50893344>

[^robomc]: <https://news.ycombinator.com/item?id=50896255>

[^andix]: <https://news.ycombinator.com/item?id=50891512>

[^esseph]: <https://news.ycombinator.com/item?id=50890528>
