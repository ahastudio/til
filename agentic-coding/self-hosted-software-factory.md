# Self-hosted software development factory 구성

원문: [Self-hosted software development factory](https://kudmitry.com/articles/self-hosted-software-development-factory/)

HN 토론: <https://news.ycombinator.com/item?id=50693617> (320점, 177개 댓글)

GN 토론: <https://news.hada.io/topic?id=38118>

## 요약

kudmitry.com의 블로거가 2026년 11월 29일에 쓴 글이다.
저자는 노트북에서 VM 여러 개를 돌리느라 발열과 배터리 문제가 생기자, 집에 항상
켜 둔 기계를 두고 VPN으로 접속해 LLM 에이전트 여러 개를 24시간 부리는 환경을
만들었다고 한다.
앞선 글에서 이런 기계를 사면 좋겠다고 쓴 뒤 실제로 만든 결과를 설명한다.
저자는 이 글을 AI 요약 도구 시대에 사람이 읽을 일이 많지 않다는 점을 알면서,
자신이 한 일을 스스로 이해하고 사람이 쓴 글을 읽는 이들이 실험해 보도록 쓴다고
밝힌다.

목표는 다섯 가지다.
작업을 노트북에서 집의 항상 켜진 기계로 옮기고, 프로젝트마다 VM 하나에 Claude
Code 같은 에이전트 하네스를 돌리며, 모든 것을 가능한 한 격리해 VM이 망가져도
쉽게 다시 만들고, 수작업 설정 없이 자동화하며, 쓰는 서비스를 전부 자체 호스팅해
공개 서비스와 구독에 기대지 않는 것이다.
맞춤 하네스와 제어 프로그램을 빼면 맞춤 앱을 만들지 않고 기존 서비스를 최대한
재사용한다는 원칙도 있다.
기존 에이전트 제어 패널은 대부분 vibe coding으로 만들어졌거나 벤처 투자를 받은
것이라서 쓰지 않기로 했다고 한다.

구성은 아래에서 위로 쌓인다.
기반은 Intel Core i5-13500T와 32GB RAM의 중고 Dell Optiplex Micro 7010이고
Proxmox를 운영체제로 쓴다.
이미 가진 Lenovo ThinkCentre Tiny도 Proxmox이므로 Proxmox Datacenter Manager로
두 호스트를 관리하고 pulse로 감시한다.
네트워크는 보조 서비스를 두는 srv VLAN과 개발 VM을 두는 dev VLAN으로 나누고
필요한 곳에만 ACL 구멍을 낸다.
침해된 VM이나 에이전트가 할 수 있는 최악의 일은 자기 VLAN의 다른 VM을 나열하고
개발용 웹 화면에 접근하는 정도라고 한다.

서비스 쪽에서 Technitium이 DNS와 DHCP를 맡아 새 개발 VM마다
`[host].dev.[domain].net` 이름을 자동으로 만든다.
라우터에 DHCP 릴레이가 없어서 dev VLAN의 LXC에서 dnsmasq가 릴레이한다.
Git 저장소와 UI는 Forgejo이고 Forgejo Actions 러너는 다른 VLAN에 두어 인터넷에서
받은 코드가 나머지 망을 위협하지 못하게 한다.
배포는 원래 Forgejo Actions로 했지만, Forgejo 비밀값에 운영 서버의 SSH 개인 키가
들어가서 에이전트가 비밀을 덤프하는 워크플로를 만들 수 있었으므로 Semaphore UI로
옮겼다.
Semaphore가 키를 갖고 main에 끝난 Forgejo 실행의 웹훅이 오면 맞춤 배포
스크립트로만 배포한다.
API 키는 Infisical의 agent-vault가 프록시로 맡아 에이전트가 키를 가질 일이 없고,
이 프록시는 srv VLAN의 별도 LXC에 있어 에이전트가 우회할 수 없다고 한다.

VM은 소모품이다.
최초 프로비저닝은 Proxmox 템플릿의 cloud-init, 이후는 Ansible이고, 둘을 엮는
맞춤 프로그램이 kamino다.
저자의 Mac에서 도는 대화형 CLI가 Proxmox 호스트와 VM 크기를 묻고 관리자 Forgejo
토큰으로 클론할 저장소를 고르며, Forgejo에 봇 사용자를 만들어 협업자로 넣고,
비밀번호 관리자의 비밀을 agent-vault에 넣고, chezmoi로 dotfile을 복사한다.

작업 흐름은 두 가지다.
즉시 작업은 VM에 들어가 tmux 창에서 Claude를 worktree로 시작하거나, Forgejo
이슈에 `status/ready` 라벨을 붙여 Claude 인스턴스가 집어가게 하는 것이다.
`stage/research`, `stage/plan`, `stage/implement` 라벨로 흐름을 나누며, 세션은
이슈가 열려 있는 동안 살아 있고 VM이 재부팅되면 Forgejo 이슈의 고정 ID로 `claude
--resume`을 한다.
반복 작업은 저장소의 `.agents/jobs/<job>.md` 파일에 cron이나 OnCalendar 패턴과
설명을 적고, GitHub Agentic Workflows에서 빌려 온 safe-outputs 개념으로 출력의
상한(예: PR 하나, 이슈 셋)을 적는다.
이를 처리하는 맞춤 하네스가 tipoca이며, Forgejo 웹훅을 듣고 규칙에 따라 tmux
세션을 띄우고 systemd 타이머를 만든다.
반복 작업은 외부 입력을 받을 수 있어 더 위험하므로 sudo 없는 다른 리눅스
사용자로 돌고 Forgejo에 접근하지 못하며, 하고 싶은 일(이슈나 PR 만들기)을
tipoca에 알리면 tipoca가 검증해 대신 한다.
Sentry는 밖에서 웹훅을 받을 수 없어서 tipoca가 주기적으로 조회해 이슈마다 Claude
인스턴스를 띄운다.
실패는 Pushover로 알리고 휴대폰의 Forgejo 앱으로도 이슈를 올릴 수 있다고 한다.

지식은 프로젝트 안에 둔다.
Claude의 내부 메모리는 VM을 다시 만들면 사라지므로 chezmoi로 각 VM의
`~/.claude/CLAUDE.md`를 심어 기억할 가치가 있으면 짧은 것은 프로젝트의
`AGENTS.md`에, 한두 문단을 넘으면 `docs/`의 마크다운에 쓰게 한다.
저자는 99%를 vibe coding으로 만들었다고 하고, 무거운 작업과 큰 프로젝트는 이
원격 환경으로 옮기되 로컬 개발도 계속한다고 한다.

## 분석

### 격리와 비밀 분리가 설계의 중심이다

저자가 구성한 것의 대부분은 에이전트를 믿지 않는 전제 위에 있다.
VLAN으로 에이전트가 망을 훑지 못하게 하고, 러너를 따로 두고, 비밀값은 에이전트가
가진 환경 밖의 프록시와 배포 도구가 쥔다.
Forgejo 비밀에 SSH 키를 두었다가 에이전트가 워크플로로 덤프할 수 있다는 것을
알고 Semaphore로 옮긴 사례는 이 전제가 실제 경험에서 나왔음을 보여 준다.
남는 위험은 main에 들어가는 변경을 저자가 검토한다는 것 하나에 모인다.

### 새 앱 대신 기존 서비스에 얹는다

저자는 맞춤 웹 인터페이스를 만들겠다는 처음의 생각을 버리고 tmux와 Forgejo의
이슈와 라벨을 제어면으로 썼다.
이슈는 작업 큐이자 상태 기계이고 휴대폰 앱까지 이미 있다.
맞춤 코드는 kamino와 tipoca 둘이고, 하나는 VM을 만들고 다른 하나는 웹훅을 받아
세션을 띄운다.
HN의 jFriedensreich는 이 구성을 소프트웨어 포지(forge)로 돌아온 것이라고 보고,
에이전트 전용으로 모든 것을 다시 만드는 프로젝트가 싫다고 썼다.[^jFriedensreich]
저자는 얇은 클라이언트가 원격 서버에 붙던 옛 구조가 서드파티 의존과 24시간 켜진
기계의 필요 때문에 돌아온다고 답했다.[^skwee357-circle]

### 반복 작업의 권한을 요청 권한으로 줄인다

반복 작업은 외부의 검증되지 않은 입력(Sentry 이슈)을 읽는 만큼 이슈에서 시작한
작업보다 낮은 권한으로 돈다.
다른 사용자로 돌고 sudo도 Forgejo 접근도 없으며, 만들고 싶은 PR이나 이슈를
tipoca에 요청하면 tipoca가 검증해 실행한다.
이는 쓰기 권한 대신 요청 권한을 주는 구조다.
상한(PR 하나, 이슈 셋)이 쉽게 표현되는 정책이지만, 더 풍부한 정책을 어떻게
적는지는 글에 나오지 않는다.

### 노트북 발열이 출발점인 사람이 많다

저자가 환경을 옮긴 계기는 노트북에서 VM을 돌리다 생긴 발열과 배터리 문제였다.
GN의 vibenow도 노트북을 켜 둔 채 에이전트를 돌리다 발열 때문에 그만두었는데 이
글을 읽고 다시 고민된다고 썼다.[^vibenow]
개인 사용자에게 항상 켜진 집 기계는 이런 문제의 직접적인 대안으로 읽히지만, 글이
요구하는 VLAN과 DNS와 CI 운영의 부담을 감수할 만한지는 사용자마다 다르다.

## 비평

### 완료와 인수를 확인하는 방법이 약하다

HN의 sroerick는 오케스트레이션 루프, 여러 단계 검토, 인수 확인, 완료 판단,
에이전트의 역할 같은 흥미로운 부분의 설명이 빠졌다고 물었다.[^sroerick]
저자는 웹훅 수신기와 systemd 타이머로 이루어진 루프라고 답하면서, 인수를
확인하는 부분은 약하고 에이전트를 믿는 것 외에는 하지 않는다고
인정했다.[^skwee357-reply]
가장 큰 장애물은 에이전트가 올리는 PR과 이슈의 바다에서 초점을 잃지 않고
건성으로 승인하는 사람이 되지 않는 것이라고도 했다.[^skwee357-reply]
글의 보안 구조가 main의 검토에 기대는데 그 검토의 부담이 가장 큰 어려움이라고
스스로 밝히는 셈이다.

### 성과의 근거가 없다

글은 봇이 PR 댓글에 반응하고 실패한 검사를 고치고 이슈를 닫는 것을 보고 기뻤다고
쓰지만 수치는 없다.
몇 개의 VM과 에이전트가 동시에 도는지, 32GB RAM으로 얼마나 버티는지, 완료된
이슈의 비율, 토큰 비용은 나오지 않는다.
이 시스템이 무엇을 만들었느냐는 질문에 저자는 자신의 사이드 프로젝트라고
답했다.[^skwee357-reply]
HN의 simplesocieties는 factory나 완벽한 하네스를 만들어서 매출이나 시간 절약이
측정 가능하게 개선된 적이 없고 그냥 열어서 출시한다고 썼다.[^simplesocieties]
이 비교가 맞는지는 글의 자료로 판단할 수 없다.

### 야심의 크기가 구성의 규모와 맞는지 의문이 나온다

HN의 eterm은 이 글을 읽는 데 시간을 썼지만 야심이 매우 제한적으로 보이고, Claude
데스크톱도 VM과 SSH 환경, 분기 세션, 예약 작업을 지원한다고 지적했다.[^eterm]
siscia는 software factory가 워크플로 자동화의 마케팅 용어에 가깝다고
썼다.[^siscia]
글은 직접 만든 이유로 자체 호스팅과 구독 없음과 격리를 든다.
기존 제품이 이 요구를 충족하는지는 비교하지 않는다.

### 제어 패널을 거부한 이유가 자기 선택에도 적용된다

저자는 기존 제어 패널이 vibe coding이거나 벤처 투자를 받았다는 이유로 쓰지
않았지만, 자신도 99%를 vibe coding으로 만들었다고 한다.
HN의 serious_angel은 이 문장을 인용해 이 프로젝트도 다르지 않아 보인다고
썼다.[^serious_angel]
저자의 기준이 투자 구조와 작성 방식이라면 자신의 도구가 그 기준에서 어디에
있는지 답해야 하는데, 글은 직접 쓸 시간과 능력이 있었다는 이유만 든다.

### 공개되지 않은 부분이 많다

kamino와 tipoca는 글의 핵심인데 글에 저장소 주소가 나오지 않는다.
읽는 사람은 구성을 이해할 수는 있지만 재현하려면 직접 다시 만들어야 한다.
agent-vault는 단독 사용이 더 이상 권장되지 않고 Infisical이 자사 플랫폼을
권한다고 저자가 밝히며, mitmproxy를 감싸는 방식으로 바꿀 생각이라고 한다.
핵심 보안 구성 요소 하나가 이미 교체 예정이라는 점은 구성이 아직 안정되지
않았음을 보여 준다.

## 인사이트

### VM은 소모품이고 작업의 정체성은 이슈에 둔다

저자는 세션을 Forgejo 이슈의 고정 ID에 묶어 VM이 재부팅되어도 같은 맥락으로 다시
시작한다.
컴퓨트는 버려도 되고 작업의 정체성과 기록은 이슈 트래커에 오래 남는 구조다.
이는 쿠버네티스에서 파드는 지워도 영속 저장소가 남는 것과 닮았다.
이 구조의 부작용은 이슈 트래커가 감사 기록이자 단일 장애점이 된다는 것이고,
Forgejo가 멈추면 모든 에이전트의 작업이 함께 멈춘다.
이는 글에 없는 해석이다.

### 지식을 프로젝트 안에 두면 기억이 검토 대상이 된다

저자는 에이전트가 배운 것을 프로젝트의 `AGENTS.md`와 `docs/`에 쓰게 한다.
HN의 hasteg는 무엇이 가치 있는 것인지 어떻게 정하느냐고 물었고, chrikrah는
모델이 가치를 판단하는 것이 아니라 자신이 교정할 때나 모델이 가정을 반증할 때
기록하며 항상 최신으로 유지되는 색인이 필요하다고 답했다.[^hasteg][^chrikrah]
기억이 저장소 안의 파일이면 PR로 검토되고 되돌릴 수 있으며 VM을 다시 만들어도
남는다.
반대로 가치 있다는 판단의 기준이 모호하면 파일이 불어나 컨텍스트를 채울 수
있다는 위험이 있다.

### 병목은 토큰 속도에서 사람의 이해로 옮겨 간다

HN의 bob1029는 비동기 에이전트 무리에 끌리는 이유는 토큰 생성이 느리기 때문이고
빨라지면 사람이 조종사처럼 개입하는 방식이 열린다고 썼고,[^bob1029] dlisboa는
병목은 이미 토큰 속도가 아니라 사람의 이해 속도이며 컨텍스트 전환이 큰 문제라고
반박했다.[^dlisboa]
저자가 밝힌 가장 큰 어려움(PR의 바다에서 건성 승인)은 dlisboa의 쪽을 지지한다.
에이전트를 늘릴수록 사람이 맡는 검토 건수가 늘어나므로, 이 구성의 한계는
하드웨어가 아니라 검토자의 주의력에서 먼저 올 수 있다.
이는 글에 없는 해석이다.

---

[^jFriedensreich]: <https://news.ycombinator.com/item?id=50697176>

[^skwee357-circle]: <https://news.ycombinator.com/item?id=50698204>

[^sroerick]: <https://news.ycombinator.com/item?id=50694139>

[^skwee357-reply]: <https://news.ycombinator.com/item?id=50697918>

[^simplesocieties]: <https://news.ycombinator.com/item?id=50694870>

[^eterm]: <https://news.ycombinator.com/item?id=50694162>

[^siscia]: <https://news.ycombinator.com/item?id=50694661>

[^serious_angel]: <https://news.ycombinator.com/item?id=50693841>

[^hasteg]: <https://news.ycombinator.com/item?id=50694031>

[^chrikrah]: <https://news.ycombinator.com/item?id=50694159>

[^bob1029]: <https://news.ycombinator.com/item?id=50699059>

[^dlisboa]: <https://news.ycombinator.com/item?id=50701322>

[^vibenow]: <https://news.hada.io/topic?id=38118#cid70893>
