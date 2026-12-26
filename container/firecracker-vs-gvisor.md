# Firecracker와 gVisor의 에이전트 샌드박스 비교

원문: [Firecracker vs. gVisor for AI Agent Sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)

HN 토론: <https://news.ycombinator.com/item?id=51028083> (217점, 108개 댓글)

## 요약

E2B의 Vaish Puri가 2026년 12월 17일에 쓴 글이다.
AI 에이전트가 데이터베이스를 띄우고 테스트를 돌리고
Docker 이미지를 빌드하려면 자기만의 Linux 커널이 필요하다고 주장한다.
E2B는 샌드박스마다 Firecracker microVM 하나를 띄운다.

### 고르는 기준

| 상황                                                | 권하는 쪽   |
| --------------------------------------------------- | ----------- |
| Docker, Docker Compose, 시스템 서비스를 안에서 실행 | Firecracker |
| 작업마다 도구 구성이 바뀌어 미리 시험할 수 없음     | Firecracker |
| ext4 같은 블록 파일 시스템이나 KVM이 필요           | Firecracker |
| Kubernetes에서 RuntimeClass로 격리를 넣고 싶음      | gVisor      |
| KVM이 없는 클라우드 VM                              | gVisor      |
| 지금 운영 환경에서 NVIDIA GPU가 필요                | gVisor      |
| 도구 구성이 고정되어 있고 gVisor에서 시험을 통과    | gVisor      |

AWS에서는 KVM 없이 Nitro Sandboxes로
Firecracker를 띄울 수 있지만, 일시 정지와 스냅숏은 안 된다.

### 격리 방식

[Firecracker](firecracker.md)는 Rust로 쓴 가상 머신 모니터이며
KVM 위에서 microVM마다 게스트 Linux 커널을 부팅한다.
설계 문서는 게스트 vCPU가 첫 명령부터 적대적 코드를 실행한다고 가정한다.
KVM 가상화 경계가 첫째 층이고, seccomp 필터, cgroup,
네임스페이스와 jailer로 Firecracker 프로세스를 가두는 것이 둘째 층이다.
게스트가 보는 장치는 virtio 네트워크와 블록 장치 등 소수이며,
네트워크 필터링은 하지 않아 송신 규칙을 호스트에서 걸어야 한다.

gVisor는 스스로를 애플리케이션 커널이라고 부른다.
핵심인 Sentry가 Linux 시스템 콜 인터페이스,
메모리 관리, 파일 시스템을 Go로 다시 구현해 사용자 공간에서 돌고,
샌드박스 프로그램의 모든 시스템 콜은 호스트 커널이 아니라 Sentry로 간다.
파일은 별도 프로세스인 Gofer가 관리한다.
기본 플랫폼 Systrap은 2023년 중반부터 쓰이며 VM 안에서도 동작한다.

### 호환성

gVisor는 Sentry가 구현한 것만 실행한다.
amd64 시스템 콜 385개 중 295개가 전부 또는 일부 구현되어 있고, 샌드박스 안에서
ext4 마운트가 안 되며 iptables는 부분 지원이고, io_uring은 기본으로 꺼져 있다.
gVisor의 호환성 문서는 애플리케이션을 시험해 보는 것이 지원 여부를
확인하는 유일하게 믿을 만한 방법이라고 적는다.
Docker를 안에서 돌리려면 `--net-raw` 등의 설정이 필요하고,
Docker 28 이상에 필요한 `--allow-packet-socket-write`는
샌드박스 코드가 임의의 네트워크 패킷을 만들 수 있게 한다.

글은 Google Cloud Run의 2세대 실행 환경이 시스템 콜 에뮬레이션 대신
완전한 Linux 호환성을 위해 microVM을 쓴다는 점을 같은 결론의 사례로 든다.

### 성능 수치의 범위

Firecracker의 125ms는 InstanceStart API 호출부터 게스트 `/sbin/init`
시작까지이며, 1 vCPU, 128MiB, 최소 커널과 루트 파일 시스템, 직렬 콘솔 끔,
m5d.metal 또는 m6g.metal 호스트에서 잰 상한이다.
프로세스 시작(6~60ms, 보통 약 12ms), 설정 API 호출,
네트워크 설정, 애플리케이션 시작은 빠져 있다.
5MiB 메모리 오버헤드는 VMM 스레드만 가리킨다.

gVisor 프로젝트는 시작 시간과 메모리 수치를 내지 않는다.
checkpoint 복원 글에서는 2GiB 데이터를 든 Python 프로세스가 콜드 디스크에서
939ms, 페이지 캐시에 있을 때 71ms에 첫 출력을 냈다.
글은 API 호출부터 첫 명령 출력까지를 같은 이미지와 메모리 크기로,
콜드와 스냅숏 양쪽에서 p50과 p99로 직접 재라고 권한다.

### 2026년에 공개된 취약점

| 대상        | 취약점                  | 공개        | 영향과 수정                                |
| ----------- | ----------------------- | ----------- | ------------------------------------------ |
| Firecracker | PwnEscape               | 2026년 10월 | 호스트 루트 탈출, 시연은 jailer 없이       |
| Firecracker | CVE-2026-122192         | 2026년 11월 | 복원한 VM의 게스트 root가 VMM 메모리 접근  |
| gVisor      | CVE-2026-96812          | 2026년 9월  | CUSE를 켠 호스트에서 루트 획득             |
| gVisor      | Systrap과 directfs 연쇄 | 2026년 12월 | 기본 설정에서 호스트 루트, directfs는 미완 |

PwnEscape는 호스트 커널의 virtio-net과 TAP 패킷 경로 버그이며,
AWS는 Lambda와 Fargate가 영향받지 않는다고 밝혔다.
자세한 내용은 [PwnEscape 문서](../security/cve-2026-99999-pwnescape.md)에 있다.
CVE-2026-122192는 v1.16.2와 v1.17.0에서 고쳤고,
E2B는 userfaultfd 메모리 backend로 복원해 노출되지 않았다고 한다.

Copy Fail(CVE-2026-31431)은 AF_ALG 소켓으로 읽을 수 있는
파일의 페이지 캐시에 4바이트를 써 루트를 얻는 결함이다.
일반 컨테이너는 취약하고, Firecracker는 게스트 안에 가두며,
gVisor도 Sentry가 소켓 호출을 처리해 막는다.

### GPU, 일시 정지, 제공사

Firecracker의 VFIO passthrough는 v1.19.0의 개발자 미리 보기이고
장치가 붙은 동안 스냅숏을 뜰 수 없다.
gVisor는 nvproxy로 T4, A100, A10G, L4, H100을 지원하지만,
통과시킨 ioctl에 대한 NVIDIA 드라이버 버그는 막지 않는다.
둘 다 메모리를 포함한 저장과 재개가 가능하다.

글에 따르면 E2B, AWS Lambda, Fly.io, Vercel Sandbox는 Firecracker를, GKE
Sandbox, Anthropic의 claude.ai 코드 실행, OpenAI의 고위험 작업은 gVisor를 쓴다.
Modal은 기본이 gVisor이고 Docker 등에는 VM 런타임을 쓴다.

## 분석

### 결론은 보안보다 호환성에서 나온다

글은 둘 다 일반 컨테이너보다 강하게 격리하고
둘 다 2026년에 호스트를 노출한 취약점이 있었다고 인정한다.
그래서 선택을 가르는 근거는 에이전트가 무엇을 설치하고
실행할지 미리 알 수 없다는 점이다.
도구 구성이 고정된 작업에는 gVisor를 권하므로,
주장은 범용 코딩 에이전트에 한정해 읽어야 한다.

### 보안 비교는 공격 표면의 크기에 둔다

Firecracker는 CPU가 강제하는 경계 뒤의 KVM과 소수의 virtio 장치를 내놓고,
gVisor는 메모리 안전 언어로 다시 구현한 Linux 시스템 콜 전체를 내놓는다.
글은 gVisor 보안 FAQ의 반대 입장, 곧 장치 에뮬레이션과 VMM 코드도 공격 표면이고
하드웨어 가상화만으로 안전을 판단할 수 없다는 말도 함께 싣는다.

HN에서 tptacek은 다른 조건이 같으면 Firecracker가 더 격리되지만,
nested KVM은 일반 KVM보다 상당히 위험하며 사람들이 gVisor를 쓰는 것은
최선이어서가 아니라 그럴 수밖에 없어서인 경우가 많다고 적었다.[^tptacek]

## 비평

### 글쓴 곳이 한쪽 방식의 제공사다

E2B는 Firecracker 기반 샌드박스를 파는 회사이고 글은 가입 안내로 끝난다.
고객 사례로 든 Niteshift와 Lark의 말은 E2B 자신의 사례 연구에서 온 것이다.
반면 표의 근거는 대부분 두 프로젝트의 공식 문서여서
사실 항목과 선택의 권고를 나누어 읽을 만하다.

### PwnEscape에 대한 E2B의 노출 여부가 없다

글은 CVE-2026-122192와 Copy Fail에는 E2B가 노출되지 않았다고
쓰지만, PwnEscape에는 그런 문장이 없고 AWS의 입장만 옮긴다.
시연이 jailer 없이 이루어졌다는 점을 적으면서,
E2B의 구성으로는 네임스페이스, cgroup, seccomp 필터를 들 뿐 jailer를 쓰는지,
권한을 어떻게 내리는지는 밝히지 않는다.
호스트 커널의 버그라면 어느 구성이 막아 주는지가
사용자에게 가장 중요한데 그 판단 근거가 빠져 있다.

### 성능 비용의 비교가 없다

글은 수치가 서로 다른 구간을 잰다는 점을 잘 설명하지만,
같은 작업을 두 런타임에서 돌린 비교는 싣지 않는다.
HN의 Sinidir는 Python 테스트 805개를 4개 병렬로 돌렸을 때 runc 23초,
gVisor 47~61초, Kata microVM 33초였고,
gVisor의 부담이 너무 커서 Kata로 옮겼다고 적었다.[^Sinidir]
반면 smashed는 여러 런타임 시험에서 gVisor가 문제가 가장 적었고
5%만 느렸다고 적어, 작업에 따라 차이가 크다.[^smashed]

## 인사이트

### 격리 선택은 신뢰 경계를 누가 쓰는지에서 시작한다

jbellis가 자기 에이전트만 돌릴 때는 rootless podman으로
충분하지 않느냐고 묻자, tptacek은 자기 작업이라면 그렇고
파트너와 고객의 다중 테넌트 작업이라면 아니라고 답했다.[^jbellis][^tptacek-own]
boulos는 혼자 쓰더라도 headless browser처럼 외부 JavaScript를 실행하는 일은
사실상 의도한 원격 코드 실행이니 조심해야 한다고 덧붙였다.[^boulos]
에이전트가 읽는 외부 입력이 늘면 혼자 쓰는 환경도 경계가 흐려진다.
이는 글에 없는 해석이다.

### 샌드박스는 자격 증명의 사용까지 막지 않는다

smashed는 자격 증명을 프록시에서 주입하면
에이전트가 값은 못 봐도 그 토큰으로 행동할 권한은 그대로여서,
VM과 격리가 그 부분은 돕지 못한다고 적었다.[^smashed-token]
szmateusz는 에이전트가 커밋한 코드가 샌드박스 밖에서 실행되면 Firecracker가
막은 것은 그 호스트에서의 행동뿐이라고 짚었다.[^szmateusz]
런타임을 고른 뒤에도 송신 대상, 토큰 범위, 산출물 검토가 남는다.
이는 글에 없는 해석이다.

### 제3의 선택지가 있다

tptacek은 Cloud Hypervisor와 Firecracker가 코드까지 거의 같고,
전자는 하드웨어 지원이 넓고 후자는 보안 수정이 빠르다고 적었다.[^tptacek-ch]
MajesticHobo2는 샌드박스 안에서 VM을 돌려야 해서 KVM을 골랐고
gVisor 안에서는 그럴 수 없다고 적었다.[^MajesticHobo2]
요구 사항에 안에서의 VM 실행이 있으면 비교 대상을 넓혀야 한다.
이는 글에 없는 해석이다.

---

[^tptacek]: <https://news.ycombinator.com/item?id=51028687>

[^Sinidir]: <https://news.ycombinator.com/item?id=51029972>

[^smashed]: <https://news.ycombinator.com/item?id=51028922>

[^jbellis]: <https://news.ycombinator.com/item?id=51030083>

[^tptacek-own]: <https://news.ycombinator.com/item?id=51030090>

[^boulos]: <https://news.ycombinator.com/item?id=51032990>

[^smashed-token]: <https://news.ycombinator.com/item?id=51029140>

[^szmateusz]: <https://news.ycombinator.com/item?id=51030580>

[^tptacek-ch]: <https://news.ycombinator.com/item?id=51029021>

[^MajesticHobo2]: <https://news.ycombinator.com/item?id=51029071>
