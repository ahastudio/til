# Ansible Galaxy 서비스 장애

<https://status.ansible.community/>

HN 토론: <https://news.ycombinator.com/item?id=51079983> (155점, 64개 댓글)

## 상황

Ansible Community Status는 Ansible 커뮤니티 서비스의 가용성을 알리는 페이지이며,
Red Hat의 공식 상태 페이지는 아니라고 스스로 밝힌다.
이 페이지에 “Ansible Galaxy is down”이라는 장애 항목(#42)이 열렸다.
Ansible Galaxy는 Ansible 컬렉션과 역할(role)을 내려받는 저장소다.

Ansible 포럼에는 2026년 12월 26일 16시 25분(UTC)에 galaxy.ansible.com이
점검(maintenance)으로 중단됐으며 그 글을 갱신하겠다는 공지가 올라왔다[^notice].
12월 27일 11시에는 여전히 작업 중이고
복구 예정 시각은 없다는 답이 달렸다[^noeta].
12월 28일 오전까지도 원인과 복구 예정 시각은 나오지 않았다[^rvdh].

### 그동안의 우회 방법

포럼과 HN에서 나온 방법은 세 가지다.

- GitHub 저장소를 직접 지정하고 `--no-deps`로 설치한다[^zaharsk].
- 의존성을 직접 나열하고 릴리스 태그로 고정한다[^felix].
- 별도의 정적 인덱스를 쓰는 alai로 바꾼다[^jborean][^geerling-alai].

첫 방법은 `requirements.yml`에 `type: git`으로 적어 Galaxy 호출을 피한다.
alai는 Ansible 핵심 maintainer 한 사람이 관리하며 인덱스를 Cloudflare에 둔다.

## 분석

### 장애의 크기는 의존하는 시점에 달렸다

Galaxy는 설치 시점에만 필요하다.
이미 받아 둔 컬렉션을 쓰는 곳은 멀쩡하고,
CI 작업마다 새로 내려받는 곳은 바로 멈춘다.
happyPersonR은 Galaxy를 제대로 쓴다면 버전을 고정하고 방화벽 안에 미러를 두며,
운영으로 올리는 절차를 따로 가져야 한다고 말한다[^happy].
geerlingguy는 CI가 실패하는 것은 괜찮지만 운영 배포를 못 하게 되는
것은 다른 문제라며 운영 의존성을 캐시하라고 권한다[^geerling-cache].

### 연휴가 대응을 드러내는 방식

장애는 Red Hat이 전사 휴무를 하는 시기에 일어났다.
2023~2024년 무렵까지 Galaxy 팀의 기술 리드였던 newswangerd는
당시에는 연휴에도 늘 당직이 있었다며,
2025년 7월에 퇴사해 지금 정책은 모른다고 말한다[^newswangerd].
fencepost는 원격 자동화 스크립트를 뿌리는 플랫폼이라면 문제가
의심될 때 내리는 편이 낫고, 조치할 사람과 발표 권한이 있는
사람이 연휴에 어긋났을 수 있다고 본다[^fencepost].

## 비평

### ‘점검’이라는 표현이 상황을 흐린다

예고된 점검에는 시간대와 되돌릴 계획이 있다.
이번에는 둘 다 없었고, 첫 공지의 “점검” 표현은 하루 넘게 바뀌지 않았다.
포럼 이용자 5a0xcb는 예정에 없던 중단을 점검이라 부르면 책임이 흐려지고,
기다릴지 작업 방식을 바꿀지 결정해야 하는 사용자를 오도한다고 말한다[^5a0xcb].
원인을 밝힐 수 없는 상황이라도 ‘예정에 없던 중단’과
‘다음 갱신 시각’은 알릴 수 있다.

### 상태 페이지가 원인과 범위를 말하지 않는다

항목은 서비스가 내려갔다는 사실만 담는다.
데이터가 안전한지, 배포된 컬렉션이 변조됐는지 알 수 없어 추측이 번진다.
보안 사고라는 추정은 댓글에 여러 번 나왔지만, 그렇게 확인한 공지는 없다.
추정을 사실처럼 전해서는 안 되지만, 내려받은 컬렉션을
점검할지 말지 결정하려는 사용자에게는 운영자의 한 문장이 필요하다.

### 무료 서비스라는 말이 소통 부족을 덮지는 못한다

geerlingguy는 돈을 내지 않으므로 99.999% 가용성을 요구할 처지는
아니라면서도 소통은 부족하다고 말한다[^geerling-cache].
thorian93은 커뮤니티 프로젝트 성격을 들어 현장 사람을 탓하지 말고
조직을 비판하라고 말하고, jon-nfc는 Ansible은 Red Hat 제품이라
커뮤니티 딱지로 책임을 피할 수 없다고 반박한다[^thorian][^jon].
가용성의 약속과 알릴 의무는 다른 문제다.

## 인사이트

### 공개 패키지 저장소는 빌드의 운영 의존성이다

무료로 제공되는 저장소라도 배포 절차 안에
들어오면 사내 서비스와 같은 무게를 갖는다.
그런데 계약도 당직 연락처도 없다.
npm, PyPI, 컨테이너 레지스트리에도 같은 구조가 있으며, 대비의 형태는 대개 같다.
버전 고정, 내부 미러, 그리고 외부가 끊긴 상태에서 배포해 보는 연습이다.

### 우회로는 새 신뢰 대상을 만든다

GitHub에서 직접 받거나 다른 인덱스를 쓰면 장애는
피하지만, 검증하던 경로가 바뀐다.
급하게 바꾼 설정은 장애가 끝난 뒤에도 남기 쉽다.
우회 설정에는 태그 고정과 되돌릴 날짜를 함께 적는 편이 낫다.

### 이중화는 저장소 쪽보다 소비자 쪽이 싸다

anttiharju는 CI 작업마다 Galaxy에서 의존성을 받던 구성을 캐시로
바꿔 훨씬 빨라졌다고 말하며, 좋은 API 이용자가 되자고 덧붙인다[^anttiharju].
캐시는 평소에는 저장소의 부담을 줄이고 장애 때는 이용자를 지킨다.
같은 조치가 양쪽에 이익이라는 점에서, 장애를 기다리지 않고 해 둘 만하다.

---

[^notice]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/1>

[^noeta]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/7>

[^rvdh]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/26>

[^zaharsk]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/8>

[^felix]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/9>

[^jborean]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/23>

[^geerling-alai]: <https://news.ycombinator.com/item?id=51081337>

[^happy]: <https://news.ycombinator.com/item?id=51081817>

[^geerling-cache]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/21>

[^newswangerd]: <https://news.ycombinator.com/item?id=51081481>

[^fencepost]: <https://news.ycombinator.com/item?id=51080541>

[^5a0xcb]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/15>

[^thorian]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/11>

[^jon]: <https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041/12>

[^anttiharju]: <https://news.ycombinator.com/item?id=51082567>
