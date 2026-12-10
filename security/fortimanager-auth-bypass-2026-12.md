# FortiManager 관리 인터페이스 인증 우회

원문: [Authentication bypass in administrative interface](https://www.fortiguard.com/psirt/FG-IR-26-290)

HN 토론: <https://news.ycombinator.com/item?id=50831882> (180점, 38개 댓글)

## 요약

Fortinet PSIRT가 2026년 12월 9일 공개한 권고 FG-IR-26-290이다.
FortiManager와 FortiAnalyzer의 관리 GUI에
부적절한 인증(CWE-287) 결함이 있어, 인증하지 않은 공격자가
조작한 HTTP나 HTTPS 요청으로 권한 없는 코드나 명령을 실행할 수 있다.
CVE 번호는 CVE-2026-147577, CVSSv3 점수는 9.6, 심각도는 Critical이다.
Fortinet 제품 보안팀의 Theo Leleu가 내부에서 발견했다.

권고는 이 취약점이 FortiManager에서 실제로 악용되었다고
밝히고, 다음 침해 지표를 공개했다.

- 공격 IP: 166.88.100.226, 13.193.195.208, 96.126.191.254, 107.149.105.246
- 추가된 파일: `/tmp/a_auth_keys.bak`
- 확인 명령: `diagnose system filesystem list tmp`

### 영향 버전

FortiManager, FortiAnalyzer와 각각의
Cloud 제품 모두 같은 버전 범위가 영향을 받는다.

| 계열     | 영향 버전   | 조치                      |
| -------- | ----------- | ------------------------- |
| 8.0      | 8.0.1~8.0.2 | 8.0.3 이상으로 업그레이드 |
| 7.6      | 7.6.8       | 7.6.9 이상으로 업그레이드 |
| 7.4, 7.2 | 영향 없음   | 해당 없음                 |

### 우회 방법

업그레이드할 수 없으면 세 가지 방법이 있다.

1. local-in policy로 관리자 IP만 허용한다.
2. 모든 관리자에게 trusted host를 설정해 접속 IP를 제한한다.
3. HTTP나 HTTPS 관리 인터페이스를 끈다.

trusted host는 한 명이라도 빠지면 효과가 없다.
제한 없는 관리자가 하나라도 있으면
관리 접근이 켜진 모든 인터페이스에서 접속 시도를 받기 때문이다.
가상 패치는 제공되지 않는다.

## 분석

### 중앙 관리 장비가 노리는 대상이 되는 이유

FortiManager는 여러 FortiGate 방화벽의 설정을 한곳에서 관리하는 장비다.
이 장비를 장악하면 관리받는 방화벽 전체의 설정에 손이 닿는다.
침해 지표로 나온 파일 이름이 인증 키 백업처럼 보인다는 점도
공격자가 관리 장비를 발판으로 삼으려 했음을 짐작하게 한다.
다만 권고는 공격자가 그 파일로 무엇을 했는지는 밝히지 않는다.

### 영향 범위가 좁은 편이다

영향 버전은 8.0.1~8.0.2와 7.6.8뿐이고, 7.4 이하는 영향이 없다.
최신 버전을 빨리 따라간 조직만 노출된 셈이다.
업데이트를 미루는 조직이 이번에는 오히려 안전했다는
점은 패치 정책을 단순하게 정하기 어렵게 만든다.

## 비평

### CVSS 9.6이 실제 위험을 과장하는가

dhx는 모든 보안 표준이 FortiManager 같은 시스템을 네트워크의
나머지 부분과 분리하고 관리자는 배스천 호스트(bastion host)로만 접근하라고
권한다며, 9.6점은 실제 위험을 과장한 것일 수 있다고 봤다.[^dhx]
zamadatix는 자신이 다뤄 본 FortiManager 가운데 제대로 격리된 것은 5~10%쯤이었고,
대부분 규제가 강한 업계였다고 반박했다.[^zamadatix]
mikeweiss도 인터넷에 노출되지만 않아도 다행이라고 했다.[^mikeweiss]
표준이 권하는 구성과 현장의 구성 사이의 거리가 크다면,
점수는 표준이 아니라 현장 기준으로 읽는 것이 맞다.

### 우회 방법의 예시가 불완전하다

권고의 local-in policy 예시에는 `set src` 뒤에 허용할 주소가 비어 있고,
두 번째 항목에는 차단 동작이 적혀 있지 않다.
관리자가 이 예시를 그대로 붙여 넣으면
의도한 화이트리스트가 만들어지지 않을 수 있다.
실제 악용이 확인된 상황에서 우회 방법은
복사해 바로 쓸 수 있을 만큼 정확해야 한다.

## 인사이트

### 평판과 실사용 경험의 간극

댓글은 Fortinet 제품 전반에 대한 불만으로 흘렀다.
Hobadee는 대규모 도입을 앞두고 비판이 많은 이유를 물었고,
etherlink는 Cisco, Aruba, Unifi, Juniper를 모두 써 봤지만
지금은 전부 Fortinet이며 대체로 안정적이라고 답했다.[^Hobadee][^etherlink]
BobbyTables2는 Fortigate를 이런 취약점 소식으로만 안다고 했다.[^BobbyTables2]
보안 장비 업체의 평판은 제품의 평소 품질보다 공개된 사고의 빈도로 정해지기 쉽다.

### 관리 인터페이스는 인터넷에 두지 않는다

이번 결함은 관리 GUI에 있다.
우회 방법 세 가지가 모두 관리 인터페이스에 닿을 수 있는
주소를 줄이는 것이라는 점이 핵심을 말해 준다.
관리 평면을 분리해 두었다면 패치가 늦어도 노출 범위는 처음부터 작다.

---

[^dhx]: <https://news.ycombinator.com/item?id=50832830>

[^zamadatix]: <https://news.ycombinator.com/item?id=50833961>

[^mikeweiss]: <https://news.ycombinator.com/item?id=50833778>

[^Hobadee]: <https://news.ycombinator.com/item?id=50833308>

[^etherlink]: <https://news.ycombinator.com/item?id=50833346>

[^BobbyTables2]: <https://news.ycombinator.com/item?id=50833523>
