# 새 서버에서의 첫 단계

원문: [First Steps on a New Server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/)

HN 토론: <https://news.ycombinator.com/item?id=50876802> (429점, 201개 댓글)

## 요약

David Álvarez Rosa가 지난 10년간 여러 업체의 서버 수십 대를 다루며
다듬은 초기 설정 절차를 정리한 글이다.
자신의 참고용으로 썼지만 다른 사람에게도 쓸모가 있기를 바란다고 밝힌다.
뼈대는 Debian 서버에 쓸 수 있는 명령 모음이며,
마지막에 “여기까지가 기준선이고 이제 이 기계는 당신 것”이라고 맺는다.

### 단계

| 단계                        | 내용                                                                                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 하드웨어, 배포판, DNS       | 큰 루트 파티션 하나와 큰 스왑을 둔 깨끗한 Linux 설치. 서버에는 안정성과 긴 지원 기간 때문에 Debian이 낫다. 도메인에 A 레코드와 AAAA 레코드를 연결하고 `dig`로 확인한다.  |
| 첫 로그인                   | root로 접속해 비밀번호를 바꾸고 `apt full-upgrade`를 한 뒤, sudo 권한이 있는 일반 사용자를 만들어 이후에는 그 계정을 쓴다.                                               |
| 도트파일                    | 낯선 셸에서 디버깅하기 괴로우므로 일찍 설정한다. 홈 디렉터리를 Git 저장소로 써서 심볼릭 링크 없이 추적하고, zsh와 starship을 설치한다.                                   |
| SSH 키                      | `ssh-copy-id`로 공개 키를 복사하고, 비밀번호 없이 들어가지는지 확인한 뒤 적어도 root의 비밀번호 인증은 끈다. Debian 기본값은 이미 `PermitRootLogin prohibit-password`다. |
| 시간대, 로케일, 호스트 이름 | `timedatectl`로 시간대를 정하고 `en_US.UTF-8`을 기본으로 하며 호스트 이름을 정해 `/etc/hosts`와 맞춘다.                                                                  |
| 방화벽                      | `ufw`로 들어오는 트래픽을 모두 막고 필요한 포트만 연다. 활성화 전에 SSH를 먼저 허용하지 않으면 접속이 끊긴다.                                                            |
| 자동 보안 업데이트          | `unattended-upgrades`와 `apt-listchanges`를 설치해 보안 패치가 기억에 의존하지 않게 한다.                                                                                |
| 침입 방지                   | `fail2ban`이 인증 로그를 보고 무차별 대입으로 보이는 IP를 잠시 막는다.                                                                                                   |
| 웹 서버                     | nginx로 종단 간 동작을 확인하고 Certbot으로 Let's Encrypt HTTPS를 켠다. Apache를 오래 썼지만 nginx가 더 가볍고 동시 연결을 효율적으로 처리한다고 한다.                   |

## 분석

### 글의 가치는 순서에 있다

각 명령은 흔한 것이지만, 일반 사용자를 만든 뒤 도트파일,
SSH 키, 방화벽, 자동 업데이트, 침입 방지,
웹 서버 순으로 이어 쓰는 순서가 한 번에 따라 하는 기준선이 된다.
방화벽 항목의 각주처럼 접속이 끊길 수 있는 지점을 짚는 것도 실용적이다.

### 개인 참고 문서라는 성격이 선택을 설명한다

Arch를 쓰는 노트북과 달리 서버는 Debian을 고르고, 파티션은 하나로 두며,
도트파일을 Git으로 복원하는 선택은 저자의 반복 경험에서 나온 것이다.
글은 이를 일반 규범이 아니라 자신이 다듬은 절차로 소개한다.

## 비평

### 한 번에 실행하는 절차라서 자동화와 거리가 있다

HN에서 cube00은 명령 목록보다 Ansible이 낫고,
`ansible-playbook` 한 번이면 새 서버가 준비되며 재설치가 큰 일이 아니어서
Debian보다 새로운 배포판도 쓸 수 있다고 한다.[^cube00]
nickjj는 12년째 부트스트랩과 공통 플레이북을 모든 서버에 돌려 사용자, 셸,
sysctl, 스왑, 로그 회전, 로케일, sshd 등을 맡긴다고 덧붙인다.[^nickjj]
dist-epoch는 이 글이 10년 넘게 갱신되지 않은 듯하며 cloud-init이 절반을
자동화하고 Caddy가 nginx와 certbot을 대신할 수 있다고 말한다.[^dist-epoch]

### 몇몇 기본값에 대한 이견이 있다

harshreality는 시스템 시간대를 바꾸지 말고 UTC를 쓰라고 하는데,
시간대는 애플리케이션 설정에 두는 것이 맞고 시스템 전체에 바꾸면 로그와
이벤트 타임스탬프를 맞춰 보기 어려워지기 때문이다.[^harshreality]
이에 orthoxerox는 팀이 전 세계에 흩어져 있으면 UTC가 맞지만
한 나라에 모여 있으면 그 나라의 시간대가 낫다고 답한다.[^orthoxerox]
breakwaterlabs는 큰 파티션 하나가 `noexec` 같은 마운트 옵션을 쓰지 못하게 하고
`/var`와 루트를 분리하지 못해 로그가 폭주하면 시스템이 흔들릴 수 있다고 지적하며
Red Hat 파티션 STIG의 논리를 이해해 둘 만하다고 말한다.[^breakwaterlabs]
aitchnyu는 최신 OpenSSH가 무차별 대입을 스스로 늦추는데
fail2ban이 여전히 필요한지 묻고,[^aitchnyu] 글쓴이 dalvrosa는
자신의 경우 fail2ban이 SSH뿐 아니라 메일 서버도 지킨다고 답한다.[^dalvrosa]

## 인사이트

### 노출 면 자체를 줄이는 쪽으로 논의가 옮겨 간다

BoppreH는 SSH를 WireGuard 뒤에 두어 내 기기가 아니면 접속 시도조차 못 하게 하고,
WireGuard는 UDP 기반이라 인증에 실패하면
응답이 없다는 점을 장점으로 든다.[^boppreh]
icedchai는 fail2ban에 더해 공개 차단 IP 목록을 매일 받아 막아 시도가
20분의 1쯤으로 줄었다고 한다.[^icedchai]
방화벽에서 포트를 여는 접근과 처음부터 공개 인터넷에
서비스를 두지 않는 접근 사이의 선택이 이 스레드의 큰 갈래다.

### 서버 보안의 기본선은 사람마다 다르다

tokenping은 직장의 서버 보안 강화 문서가 150쪽에 이르며, 핵심은 필요 없는
것을 모두 제거하고 충분히 조사한 뒤에만 켜는 것이라고 요약한다.[^tokenping]
이 글의 한 화면짜리 기준선이 소규모 개인 서버에는
충분해 보이지만 조직의 기준과는 층위가 다르다.

---

[^cube00]: <https://news.ycombinator.com/item?id=50877035>

[^nickjj]: <https://news.ycombinator.com/item?id=50877480>

[^dist-epoch]: <https://news.ycombinator.com/item?id=50877027>

[^harshreality]: <https://news.ycombinator.com/item?id=50877532>

[^orthoxerox]: <https://news.ycombinator.com/item?id=50881964>

[^breakwaterlabs]: <https://news.ycombinator.com/item?id=50877169>

[^aitchnyu]: <https://news.ycombinator.com/item?id=50876984>

[^dalvrosa]: <https://news.ycombinator.com/item?id=50877001>

[^boppreh]: <https://news.ycombinator.com/item?id=50878760>

[^icedchai]: <https://news.ycombinator.com/item?id=50877663>

[^tokenping]: <https://news.ycombinator.com/item?id=50880704>
