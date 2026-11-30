# Tabernetes

<https://tabernet.es/>

<https://github.com/fzakaria/tabernetes>

HN 토론: <https://news.ycombinator.com/item?id=50672521> (220점, 75개 댓글)

GN 토론: <https://news.hada.io/topic?id=37996>

## 소개

Tabernetes는 브라우저 탭을 노드로 삼는 Kubernetes 클러스터다.
Farid Zakaria(fzakaria)가 만들었고, 저장소는 2026년 11월 27일에 만들어졌으며 MIT
라이선스다.
README는 이것을 브라우저 탭용 kubelet이라고 설명한다.
페이지를 열면 내 폰이 클러스터의 노드가 되고, 스케줄러가 파드를 보내면 탭 안에서
부팅한 Linux 커널 위에서 파드의 프로그램이 돈다.
탭을 닫으면 노드가 사라지고 Kubernetes가 그 파드를 다른 사람의 탭에서 다시
시작한다.

노드 목록의 예시는 다음과 같다.
아래 세 노드 중 앞의 둘은 탭(Android의 Chrome, Linux의 Chromium)이고 마지막은
컨트롤
플레인 머신이다.

```console
$ kubectl get nodes -o wide
NAME                  STATUS   VERSION        OS-IMAGE                   KERNEL-VERSION           CONTAINER-RUNTIME
pixel-11-pro-3145     Ready    v1.37.2+k3s1   Chrome 158 on Android 17   7.3.4-unkernel (arm64)   tabc://1.0.0
linux-chromium-ef05   Ready    v1.37.2+k3s1   Chromium 157 on Linux      7.3.4-unkernel (arm64)   tabc://1.0.0
tabernetes            Ready    v1.37.2+k3s1   Ubuntu 24.04.5 LTS         6.12.115 (amd64)         containerd://2.3.7-k3s1
```

컨트롤 플레인은 작은 머신 한 대의 k3s이고, 노드는 가입 페이지를 열어 둔
사람이다.

## 동작 방식

### 가입에서 파드 실행까지

README가 설명하는 순서는 여섯 단계다.

1. API 서버 옆에서 에이전트 하나가 돌며 모든 탭을 대신해 kubelet 역할을 한다.
2. 가입 페이지를 연 브라우저가 에이전트에 WebSocket을 유지하고, 에이전트가 기기
   이름을 딴 Node를 등록한다.
3. 스케줄러가 그 Node에 파드를 묶으면 에이전트가 파드에 네트워크 네임스페이스와
   머신 위의 주소를 주고, 브라우저 탭에서 컨테이너를 실행하는 런타임 tabc로
   컨테이너를 시작한다.
4. 에이전트가 페이지에 알리면 페이지가 컨테이너용 프레임을 열고, 프레임이
   WebAssembly로 컴파일한 Linux 커널 unkernel을 부팅해 프로그램을 실행한다.
5. 탭은 CPU와 메모리를 제공하고, 컨테이너의 파일과 네트워크는 머신에 남는다.
   프로그램의 모든 연결은 머신의 파드 주소에서 나가므로 Service가 폰 위의
   파드에도
   다른 파드처럼 닿는다.
6. 소켓이 닫히면 에이전트가 Node와 파드를 지우고, 컨트롤러가 다른 노드용 새
파드를
   만든다.

가입하면 약 5MB를 내려받고 탭이 열려 있는 동안 코어 하나로 작은 Linux 게스트가
돈다.
unkernel은 Pooya Parsa가 만든 프로젝트로, Linux 커널을 WebAssembly로 컴파일해
브라우저에서 실행하는 것이다.

### 파드가 탭을 요청하는 법

파드는 `runtimeClassName: tab` 한 줄로 탭을 요청하고 나머지는 평범한 파드다.
게스트는 모든 기기에서 aarch64이므로 이미지에 `linux/arm64` 변형이 있어야 한다.
저장소 예제 세 가지는 다음과 같다.

| 예제              | 내용                                             |
| ----------------- | ------------------------------------------------ |
| `counter.yaml`    | 모든 탭의 웹 서버와 방문 수를 세는 Redis         |
| `picture.yaml`    | 그 웹 서버들에 그림을 타일로 렌더링시키는 페인터 |
| `everywhere.yaml` | 모든 탭의 파드가 시각을 알려 주는 DaemonSet      |

사이트에서는 만델브로 집합을 64개 타일로 나눠 각 노드의 파드가 awk로 계산하게
하고,
타일마다 어느 기기가 그렸는지 보여 준다.
요청을 보내면 서비스 뒤의 파드 하나가 누군가의 폰에서 답하고 다른 사람 폰의
Redis에 방문을 센다.

### 탭 파드의 한계

- 컨테이너 하나, CPU 하나, 메모리 128~256MiB.
- 지원: `command`, `args`, `env`, `workingDir`, TCP 포트, `emptyDir`와
  `hostPath`
  볼륨, `restartPolicy`, HTTP `readinessProbe`, `kubectl logs`.
- 아직 안 되는 것: `kubectl exec`, init 컨테이너, ConfigMap, Secret.
- 다른 파드와 Service에만 말할 수 있다. 머신의 방화벽이 인터넷, API 서버, 머신
  자신에 대한 접근을 막는다.
- 비밀은 넣지 않는다. 탭이 파드의 메모리를 모두 읽을 수 있기 때문이다.

직접 운영하려면 systemd가 있는 x86-64 Linux 머신에서 `nix run`으로 배포하고
HTTPS를 앞에 둔다.
동시 노드는 `MAX_NODES`(기본 1000), 한 주소당 `MAX_NODES_PER_ADDRESS`(기본 4)로
제한하며, 노드 하나가 머신에 약 9MB를 쓰고 남은 메모리가 1GB 아래면 탭을
돌려보낸다.

## 분석

### 노드가 임시라는 전제

일반적인 Kubernetes 노드는 오래 살아 있다고 가정한다.
Tabernetes는 노드가 어느 순간이든 사라진다는 전제로 짜여 있다.
탭을 닫는 일이 노드 장애와 같으므로 이 클러스터에서는 파드가 옮겨 다니는 것이
정상 상태다.
그래서 상태가 있는 워크로드보다 어디서 돌아도 같은 결과가 나오는 작업(웹 서버,
타일 렌더링)이 어울린다.
HN의 bana-io가 퍼시스턴트 볼륨을 지원하느냐고 묻자 ma2kx는 juicefs를 짐작으로
들었고 rugsaw는 IndexedDB를 쓸 수 있을지 물었다.[^bana-io]
README는 현재 `emptyDir`와 `hostPath`만 나열한다.

### 지리적 분산과 컨트롤 플레인

throwaway894345는 Kubernetes가 지연이 수십 밀리초를 넘으면 곤란해지는데
지리적으로
분산된 클러스터를 어떻게 만드느냐고 물었다.[^throwaway894345]
chr-s는 컨트롤 플레인이 분산된 것이 아니라 워커만 분산된 것이고 워크로드가
지연에
관대하다고 답했다.[^chr-s]
구조가 이 답과 맞다.
컨트롤 플레인과 에이전트는 머신 한 대에 있고, 탭은 파드의 CPU와 메모리만
제공한다.

## 비평

### 보안 질문에 대한 답의 범위

HN 댓글에서 가장 많은 우려는 방문자 기기를 남이 쓰게 되는 점이었다.
whatever1은 페이지를 열면 봇넷에 가입해 JavaScript가 아닌 코드도 실행되는 것이
아니냐고 물었다.[^whatever1]
xg15는 이전에도 웹사이트가 JavaScript를 실행할 수 있었고 같은 샌드박스 안에서
돌기 때문에 보안 침해는 아니며 새로운 것은 Linux 커널 전체와 Kubernetes 구조를
에뮬레이션한다는 점이라고 답했고,[^xg15]
joshribakoff는 클러스터가 누구에게나 임의의 워크로드를 허용한다면 사용자의
IP에서
악성 트래픽이 나갈 수 있다고 반박했다.[^joshribakoff]
99harry는 탭의 파드가 내 집 네트워크를 거쳐 인터넷으로 나가는지, 서버를 거치는지
물었다.[^99harry]
README의 설계는 이 우려의 상당 부분에 답한다.
컨테이너의 네트워크가 머신에 있어 모든 연결이 머신의 파드 주소에서 나가고,
머신 방화벽이 파드에 인터넷을 막는다.
다만 탭이 CPU와 메모리를 내주는 것은 사실이며 이 범위가 무엇을 하는지는 사용자가
가입 전에 알아야 한다.
가입 페이지는 약 5MB를 내려받고 코어 하나로 탭이 열려 있는 동안 돈다고 명시한다.

### 탭의 셸

jetbalsa는 탭의 셸(Open a shell 버튼)에서 한 줄 명령으로 클러스터에서 돌고 있는
채팅방에 들어갈 수 있다고 알렸고,[^jetbalsa]
vibebingo는 샌드박스라고 했던 것 아니냐고 비꼬았다.
README는 셸이 `tabernetes.dev/shell: nobody` 주석으로 파드가 허용할 때만
열린다고
적는다.
셸은 의도된 기능이며 파드가 허용할 때만 열리지만,
공개 클러스터에서 셸을 열어 둔 파드가 어떤 범위까지 보이게 되는지는 README가
따로
설명하지 않는다.

### 세부 사용성

pcthrowaway는 어느 노드가 내 것인지 알 수 없었고, 탭 두 개를 열면 한 노드의 슬롯
두 개로 보일 줄 알았다고 썼다.[^pcthrowaway]
chaz6는 입력이 없으면 셸이 5분 뒤 닫혀 불편했다고 했다.[^chaz6]
user-는 노드에 Windows 사용자가 없고 대부분 Chrome의 macOS 사용자였다고
관찰했다.[^user-]
이는 노드의 구성이 가입한 방문자의 기기 분포에 좌우된다는 뜻이고,
파드가 어느 기기에서 돌지는 미리 정할 수 없다.

## 인사이트

### 구성 요소가 겹치며 빠르게 만들어지는 사슬

Tabernetes는 unkernel(Linux를 wasm으로) 위에 tabc(탭용 컨테이너 런타임)를 얹고
그 위에 kubelet 역할의 에이전트를 얹은 사슬이다.
HN의 jmorenoamor는 Linux 커널 wasm 포트를 읽고 1분 뒤 탭의 OCI 런타임을 읽고
5분 뒤 이 프로젝트를 보게 되었다고 썼고,[^jmorenoamor]
d_philla는 AI 이전에 이런 것이 어렵던 시절의 webnetes를 소개했다.[^d_philla]
atgreen은 같은 발상으로 Common Lisp로 구현한 demo.gr8s.io를,[^atgreen]
nickmcc는 KWOK 노드를 쓴 가상 클러스터 kubewasm을 소개했다.[^nickmcc]
이 사슬에서는 아래 계층의 완성이 위 계층의 시도를 빠르게 부른다.

### 장난감에서 기술로 가는 경계

저자는 HN에서 이 프로젝트의 가벼움을 즐기길 바란다고 썼다.[^setheron]
ma2kx는 브라우저 k8s가 프로덕션을 위한 것은 아니라고 보았고,[^ma2kx]
nurbolsakenov는 기여자에게 보상하는 결제 구조를 상상했으며,[^nurbolsakenov]
tehlike는 BOINC 같은 여유 컴퓨팅에 쓸 수 있다고 했다.[^tehlike]
이 용도를 가르는 것은 파드가 잃어도 되는 일인지와 방문자가 내주는 자원의 범위를
방문자가 아는지다.
둘이 갖춰지지 않는 한 이 구조는 시연으로 남는다.

---

[^bana-io]: <https://news.ycombinator.com/item?id=50673860>

[^throwaway894345]: <https://news.ycombinator.com/item?id=50674160>

[^chr-s]: <https://news.ycombinator.com/item?id=50674745>

[^whatever1]: <https://news.ycombinator.com/item?id=50675783>

[^xg15]: <https://news.ycombinator.com/item?id=50676232>

[^joshribakoff]: <https://news.ycombinator.com/item?id=50677303>

[^99harry]: <https://news.ycombinator.com/item?id=50674713>

[^jetbalsa]: <https://news.ycombinator.com/item?id=50673239>

[^pcthrowaway]: <https://news.ycombinator.com/item?id=50672871>

[^chaz6]: <https://news.ycombinator.com/item?id=50680946>

[^user-]: <https://news.ycombinator.com/item?id=50674253>

[^jmorenoamor]: <https://news.ycombinator.com/item?id=50674905>

[^d_philla]: <https://news.ycombinator.com/item?id=50674760>

[^atgreen]: <https://news.ycombinator.com/item?id=50683095>

[^nickmcc]: <https://news.ycombinator.com/item?id=50678079>

[^setheron]: <https://news.ycombinator.com/item?id=50682070>

[^ma2kx]: <https://news.ycombinator.com/item?id=50674360>

[^nurbolsakenov]: <https://news.ycombinator.com/item?id=50676453>

[^tehlike]: <https://news.ycombinator.com/item?id=50673244>
