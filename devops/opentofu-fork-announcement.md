# OpenTofu의 Terraform 포크 발표

원문: [OpenTofu Announces Fork of Terraform](https://opentofu.org/blog/opentofu-announces-fork-of-terraform/)

HN 토론: <https://news.ycombinator.com/item?id=37262440> (1711점, 486개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/zs5mut/hashicorp_terraform_opentf> (42점, 40개 댓글)

GN 토론: <https://news.hada.io/topic?id=10549>

## 요약

2023년 8월 25일 OpenTofu 이니셔티브가 Terraform을 포크했다고 발표했다.
HashiCorp가 Terraform을 비롯한 핵심 제품의 라이선스를
BSL(Business Source License)로 바꾸겠다고 밝힌 지 2주 뒤다.
이니셔티브는 그 사이 오픈소스 유지를 호소하는 매니페스토를 냈고,
100개 넘는 회사와 10개 프로젝트, 개인 400명이 시간과 자원을 약속했으며
매니페스토 저장소의 별은 4,000개를 넘었다고 한다.

매니페스토는 두 단계였다.
먼저 HashiCorp에 라이선스 변경을 되돌리라고 요청하고,
되돌리지 않으면 Terraform을 OpenTofu라는 이름으로 포크한다는 것이다.
되돌림도 그럴 의사 표명도 없었으므로 포크를 만들었다고 글은 말한다.

OpenTofu가 지키겠다는 원칙은 다섯 가지다.
신뢰할 수 있는 널리 알려진 라이선스 아래의 진짜 오픈소스, 공개 RFC 절차로 변경을
제안하고 풀 리퀘스트를 실력으로 받아들이는 커뮤니티 주도, 특정 벤더에 미치는
영향과 무관하게 가치로 판단하는 중립성, 그 위에 도구를 쌓을 수 있는 계층적이고
모듈식인 구조, 기존 코드가 오래 쓰이도록 하는 하위 호환성이다.

재단 문제도 다룬다.
Linux Foundation에 들어가기 위한 문서를 모두 마쳤고,
최종 목표는 CNCF(Cloud Native Computing Foundation)의 일부가 되는 것이다.
재단이 맡아야 도구가 진짜 오픈소스이자 벤더 중립으로 남는다는 논리다.

로드맵 현황은 이렇다.
저장소 전체의 이름 변경이 거의 끝났고, 초기 운영위원회 위원을 골랐으며,
커뮤니티 문서를 정리했고, 종단 간 테스트와 스냅숏 테스트로
하위 호환성을 확인하는 CI/CD 파이프라인을 초록으로 만들었다.
저장소는 공식적으로 재단에 들어가고 기본 절차가 갖춰지면 곧 공개한다.
엔지니어 10명 이상이 여러 회사에서 이미 일주일 넘게 작업했는데,
HashiCorp가 결정을 되돌렸다면 일주일 치 작업을 잃는 데 그치고, 되돌리지
않았으므로 OpenTofu 1.6.0 릴리스를 가능한 한 빨리 내놓을 수 있다는 설명이다.
진행 상황은 공개 저장소에서 추적하며, 포크가 공개될 때 알림을 받을 수 있다.

## 분석

### 이름과 구조: 포크를 예고된 두 번째 단계로 제시한다

글은 포크를 급작스러운 반응이 아니라 매니페스토에
적은 두 번째 단계의 실행으로 서술한다.
먼저 호소하고, 응답이 없으면 포크하는 순서를 미리 공개해
둠으로써 포크의 책임을 HashiCorp의 무응답에 돌린다.
첫 문장에서 라이선스 변경이 BSL이라고 밝히고,
곧바로 참여 규모를 숫자로 제시하는 것도 같은 구성이다.

### 약속의 무게가 재단에 있다

다섯 원칙 가운데 오픈소스 라이선스와 중립성은 어느 한 회사의
선의가 아니라 소유 구조로만 보장된다.
글이 재단 이전을 로드맵 맨 앞이 아니라 별도 절을 세워 강조하는 이유다.
라이선스가 바뀐 사건에서 얻은 교훈이 “회사를 믿지 말고
구조에 맡겨라”라는 점을 포크 발표 자체가 보여 준다.

### 선행 작업의 공개 방식

저장소를 아직 열지 않고 마일스톤 추적용
저장소만 공개한 것은 두 목표 사이의 절충이다.
재단 가입과 기본 지침이 갖춰지기 전에 코드를 공개하면
첫 기여자와 이름 사용이 관리되지 않을 수 있다.
반면 진행 상황은 숨기지 않아 신뢰를 쌓겠다는 판단이다.

## 비평

### 중립성 주장은 참여 회사의 이해관계와 함께 읽어야 한다

글은 특정 벤더에 미치는 영향과 무관하게 변경을 받아들이겠다고 약속한다.
sontek은 초기 최상위 기여 조직이 Scalr, Gruntwork, Massdriver, Spacelift,
Digger 같은 Terraform 주변 사업자이며, Terraform 자체의 기여 이력이
확인되지 않은 곳이 많은데 좋은 관리자가 될 수 있느냐고 물었다.[^sontek]
참여 회사 다수가 Terraform 위에서 제품을 파는
사업자라는 점은 중립성의 반대편 위험이기도 하다.
재단 이전이 이를 완화하지만, 발표문은 위원회의
구성과 의사결정 규칙을 구체적으로 적지 않는다.

### CLA와 재라이선스 위험이 비어 있다

Pannoniae는 글이 기여자 라이선스 계약(CLA,
Contributor License Agreement)에 한마디도 하지 않는다고 짚었다.
CLA에 저작권 양도가 들어가면 재단이 있어도 재라이선스가 가능하므로,
이 프로젝트가 막으려는 바로 그 일이 일어날 수 있다는 것이다.[^Pannoniae]
이에 lars_francke는 Linux Foundation이나 Eclipse, ASF와 맺는 CLA와
순수한 영리 기업과 맺는 CLA를 구분해야 한다고 답했다.[^lars_francke]
Lobste.rs에서도 colonelpanic이 CLA의 유일한 목적은 코드를 가두는
것이므로 가능하면 CLA가 걸린 프로젝트를 피하라고 적었다.[^colonelpanic]
발표문이 신뢰의 근거로 내세우는 “바뀌지 않을
라이선스”는 기여 계약 조건까지 같이 공개해야 완성된다.

### 포크의 정당성에 대한 이견

SebastianStadil은 라이선스를 비오픈소스로 바꾼 쪽이 포크이고,
OpenTofu는 같은 MPL 라이선스에 이름만 바꾼 것이라고 했다.[^SebastianStadil]
이는 코드의 연속성을 기준으로 한 시각이며,
글이 말하는 커뮤니티의 연속성과는 다른 기준이다.
어느 쪽을 본류로 볼지는 이후 누가 생태계의 provider와
사용자를 끌어오느냐에 달렸고, 발표 시점에는 근거가 약하다.

### provider와 주변 도구의 호환성은 남은 문제다

re-thc는 Terraform이 프로토콜과 인터페이스를 바꾸면 provider가
최신 프레임워크를 따라가는 동안 OpenTofu와 어긋날 수 있으며
provider도 포크해야 하느냐고 물었다.[^re-thc]
하위 호환을 원칙으로 내세웠지만 발표문은 provider와 언어 서버,
CDK 같은 주변 도구의 처리 방침을 적지 않는다.

## 인사이트

### 선행 사례가 포크의 성공 조건을 보여 준다

pxc는 Oracle이 Sun을 인수한 뒤 닫아 간 프로젝트들의 사례를 들었다.
Hudson은 죽었고 OpenOffice는 존재감이 없으며
Oracle ZFS는 관심을 끌지 못한 반면, Jenkins와 LibreOffice와
OpenZFS처럼 커뮤니티 중심으로 간 포크가 앞서거나 살아남았다는 것이다.[^pxc]
OpenTofu가 이 목록에 들려면 원칙의 선언보다 포크 직후의 속도가 중요하다.
pxc는 같은 자리에서 Terraform에서 방치된 인기 풀 리퀘스트를
되살려 빠르게 병합하라고 제안했는데,
공개 RFC 절차가 기능 속도를 늦출 수 있다는 점도 함께 짚었다.[^pxc-rfc]

### 긍정을 앞세운 메시지가 설득력을 키웠다

danpalmer는 발표가 라이선스와 HashiCorp에 대한 비난보다 빠른 시작과
곧 나올 릴리스, 공개 로드맵, 엔지니어링 약속 같은
긍정적인 내용에 무게를 둔다는 점을 높게 평가했다.[^danpalmer]
장기적으로 라이선스 변경 자체에 신경 쓰는 사람은 많지 않을
것이므로 사용자가 얻는 것을 말해야 한다는 판단이다.
글이 일주일 먼저 시작한 이유를 “되돌렸으면
일주일 치를 잃을 뿐”이라고 설명한 대목도 같은 어조다.

### 재단 선택은 예상된 수순이었다

mkl95는 Linux Foundation에 이어 CNCF까지 가겠다는 목표를 두고
가장 좋은 선택이며, 이미 있는 재단에 들어간다고
했을 때부터 예견된 일이라고 적었다.[^mkl95]
새 재단을 세우는 대신 기존 재단의 거버넌스와 신뢰를
빌리는 길은 포크의 정당성을 빠르게 확보하는 방법이다.
반대로 재단의 선택은 이후 상표와 CLA 같은 조건을 재단이
정한다는 뜻이기도 해서, 앞의 CLA 문제로 돌아간다.

---

[^sontek]: <https://news.ycombinator.com/item?id=37267448>

[^Pannoniae]: <https://news.ycombinator.com/item?id=37262833>

[^lars_francke]: <https://news.ycombinator.com/item?id=37262869>

[^colonelpanic]: <https://lobste.rs/s/zs5mut/hashicorp_terraform_opentf#c_cqwwgq>

[^SebastianStadil]: <https://news.ycombinator.com/item?id=37262513>

[^re-thc]: <https://news.ycombinator.com/item?id=37262914>

[^pxc]: <https://news.ycombinator.com/item?id=37263664>

[^pxc-rfc]: <https://news.ycombinator.com/item?id=37263343>

[^danpalmer]: <https://news.ycombinator.com/item?id=37263040>

[^mkl95]: <https://news.ycombinator.com/item?id=37262792>
