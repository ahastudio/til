# OpenFace

<https://openface.co/>

<https://github.com/openface-ai/openface>

HN 토론: <https://news.ycombinator.com/item?id=50850418> (927점, 177개 댓글)

## 목차

- [소개](#소개)
  - [카탈로그 탐색](#카탈로그-탐색)
  - [참여하는 방법](#참여하는-방법)
- [동작 방식](#동작-방식)
  - [결정적인 하이브리드 토렌트](#결정적인-하이브리드-토렌트)
  - [증인 워커와 검증](#증인-워커와-검증)
  - [대용량 데이터셋과 캐시 시딩](#대용량-데이터셋과-캐시-시딩)
  - [저장소 구성](#저장소-구성)
  - [미러와 이중화](#미러와-이중화)
- [시작하기](#시작하기)
  - [다른 BitTorrent 클라이언트로 참여하기](#다른-bittorrent-클라이언트로-참여하기)
  - [업데이트](#업데이트)
  - [네트워크 프라이버시](#네트워크-프라이버시)
  - [개발과 후원](#개발과-후원)
- [비평](#비평)
  - [운영 주체가 보이지 않는다](#운영-주체가-보이지-않는다)
  - [해시 공개의 요구가 있다](#해시-공개의-요구가-있다)
  - [용어와 경쟁 구도의 문제](#용어와-경쟁-구도의-문제)
  - [도메인이 단일 실패점이다](#도메인이-단일-실패점이다)
  - [호환성과 중복](#호환성과-중복)
- [인사이트](#인사이트)
  - [결정적 패키징이 보관소를 조정자 없는 시스템으로 만든다](#결정적-패키징이-보관소를-조정자-없는-시스템으로-만든다)
  - [필요한 것은 저장소가 아니라 시딩 인센티브다](#필요한-것은-저장소가-아니라-시딩-인센티브다)
  - [모델을 토렌트에서 바로 읽는 실행 엔진이 다음 단계다](#모델을-토렌트에서-바로-읽는-실행-엔진이-다음-단계다)
  - [폐쇄형 트래커 공동체라는 수요도 있다](#폐쇄형-트래커-공동체라는-수요도-있다)

## 소개

OpenFace는 오픈 가중치 모델과 데이터셋을 BitTorrent로 보존하는 보관소다.
사이트는 스스로를 오픈소스 AI의 영구 보관소라고 소개하며,
모델과 데이터셋을 BitTorrent v2 swarm과 HTTP WebSeed,
`HF_ENDPOINT`를 대체하는 미러로 보존한다고 한다.
라이선스는 MIT이고 비상업적이며,
중앙 저장소가 없어 누구나 미러를 운영할 수 있다고 적는다.
GitHub 저장소 설명은 검열에 강한 아카이브 계층이며, 중앙 허브가
내려가거나 저장소를 삭제하거나 갑자기 내려도 오픈 가중치가 검증 가능하고
내려받을 수 있게 하는 것이 목표라고 밝힌다.
저장소에는 별도의 프로젝트 사이트 주소가 등록되어 있지 않고,
README가 openface.co를 라이브 카탈로그와 게이트웨이로 가리킨다.

사이트 첫 화면은 검색창과 모델, 데이터셋, 멀티모달,
GGUF 양자화 모델 필터, 시작하기 안내, 모델 목록으로 이뤄진다.
카탈로그에는 우선순위 계층(Tier 0 Noah's Ark,
Tier 1 Ecosystem, Tier 2 Community)과 swarm 건강 표시가 있다.
복제본이 3개 미만이면 Endangered,
3~9개면 Vulnerable, 10개 이상이면 Immortal이다.

### 카탈로그 탐색

필터는 상태(Verified Ready, Needs Index), 형식(Safetensors, GGUF,
Parquet, 멀티모달), 아카이브 크기(10GB 미만, 10~50GB, 50~250GB,
250GB 이상), 우선순위 계층, swarm 건강, 라이선스, 인기 태그로 나뉜다.
정렬은 우선순위와 검증 여부, 관련도, 큰 순서,
작은 순서, 시딩 많은 순서, 최근 갱신, 이름순이다.
첫 화면에는 검증된 가중치와 데이터셋이 도는 추천 아카이브와, 복제본이
가장 적어 디스크를 맡아 달라고 요청하는 Endangered Tier 0 목록이 나온다.

### 참여하는 방법

사이트는 사용자를 검증된 내려받기 클라이언트,
자원봉사 시더, 독립 미러 운영자의 세 역할로 나눈다.
노드 안내 탭은 여유 디스크 시딩, Hugging Face 캐시 시딩,
CLI 설치, 미러 운영, 증인 워커, AI 에이전트 설정의 여섯 가지다.
AI 에이전트 설정은 에이전트에게 사이트의 안내 파일을 읽히면 운영체제와
여유 디스크, Docker 여부, Hugging Face 캐시를 살펴 안전한 저장 한도를
권하고 한 번 확인한 뒤 설치까지 하게 하는 방식이다.
Storage Pledge Simulator는 50GB부터 20TB까지 디스크 크기와 지역(global, us-east,
us-west, eu-central, eu-north, ap-east), 실행 방식(Docker, 네이티브 바이너리,
watch 디렉터리)을 고르면 그 노드가 즉시 맡게 될 위기 아카이브를 보여 준다.

## 동작 방식

openface.co는 가벼운 JSON 매니페스트와 검색 색인,
작은 `.torrent` 메타데이터만 저장한다.
수 테라바이트의 가중치는 커뮤니티 시더(seeder)와 원 저장소의 WebSeed에 있다.
사이트는 월 약 $40~50의 VPS 기준선이고
가중치 저장 비용은 P2P와 WebSeed로 $0라고 설명한다.

### 결정적인 하이브리드 토렌트

저장소의 각 커밋은 BitTorrent v1과
v2 하이브리드(BEP-52)로 정해진 방식에 따라 묶인다.
파일은 조각 경계에 맞춰 정렬되고(BEP-47) 파일마다 SHA-256 머클 트리를 갖는다.
HTTP WebSeed(BEP-19) 덕분에 첫날 시더가 0명이어도 전속력으로 내려받고,
swarm이 커지면 Mainline DHT와 커뮤니티 피어로 옮겨 간다.
같은 저장소 커밋에서 누가 `openface pack`을 돌려도
똑같은 `infohash_v2`가 나와 같은 DHT swarm에 합류하므로,
조정자 없이도 결정적이며 openface.co가 사라져도 유지된다.

### 증인 워커와 검증

웹에서 공개 Hugging Face 저장소의 URL을 붙여 넣으면
증인 워커(witness worker)가 파일을 RAM에서 스트리밍으로 해시한다.
디스크에는 쓰지 않고, 원 저장소의 SHA-256을 확인하고,
Ed25519로 서명한 뒤 표준 `.torrent`를 발행한다.
`openface verify`로 내려받은 아카이브와 `.torrent`,
매니페스트, 증인 증명을 오프라인에서 검증한다.

### 대용량 데이터셋과 캐시 시딩

수십 TB 데이터셋은 `--include-prefix`, `--subset`, `--max-archive-size`로
나눠 색인하고, 시더는 남은 `STORAGE_BUDGET`에 맞춰 조각 단위 조각을 맡는다.
`~/.cache/huggingface/hub`에 이미 받은
모델은 복사 없이 심볼릭 링크 트리로 시딩한다.
카탈로그 전체는 `catalog.jsonl` 스냅샷으로 받아 임의의 도메인이나 Tor `.onion`,
IPFS 게이트웨이에 독립 미러로 띄울 수 있다.

### 저장소 구성

README의 디렉터리 구조는 기능이 패키지별로 나뉘어 있음을 보여 준다.

| 경로              | 역할                                                                                                  |
| ----------------- | ----------------------------------------------------------------------------------------------------- |
| `spec/`           | 표준 패킹 규격 v1, 매니페스트 JSON 스키마, Tier 0 Noah's Ark 대상                                     |
| `pkg/bencode`     | 깊이와 메모리 한도를 둔 결정적 Bencode 인코더와 디코더                                                |
| `pkg/torrentpack` | 스트리밍 BEP-52 SHA-256 머클 트리와 하이브리드 v1+v2, BEP-47 패딩                                     |
| `pkg/manifest`    | 불변 매니페스트 v1, pickle 안전 감사기, Ed25519 다중 증인 서명                                        |
| `pkg/hfclient`    | 디스크를 쓰지 않는 Hugging Face 스트리밍 색인기와 로컬 캐시 스캐너                                    |
| `pkg/fastfetch`   | SHA-256 검증이 필수인 병렬 다중 범위 HTTP와 WebSeed 내려받기                                          |
| `pkg/p2p`         | 순수 Go BitTorrent, DHT, WebSeed 엔진(조각 시딩, 업로드 한도, 지연 패딩)                              |
| `pkg/catalog`     | 영속 카탈로그, 전체와 조각 단위 swarm 건강, 작업 큐, JSONL 스냅샷                                     |
| `pkg/hfproxy`     | `HF_ENDPOINT`를 대체하는 로컬 HTTP 프록시                                                             |
| `pkg/tracker`     | BEP-15 UDP 트래커 스크레이퍼                                                                          |
| `pkg/worker`      | 분산 증인 색인 워커                                                                                   |
| `pkg/seeder`      | 위기 아카이브를 먼저 맡는 자가 치유 커뮤니티 시더                                                     |
| `cmd/`            | 통합 CLI `openface`, 카탈로그 API와 WebSeed 리디렉터 `openface-api`, 독립 시더 데몬 `openface-seeder` |
| `web/`            | 빌드 의존성 없는 프런트엔드(정적 미러, IPFS, Tor에 친화적)                                            |
| `deploy/`         | 비루트 멀티아키텍처 Dockerfile과 Caddy 역방향 프록시 설정                                             |

`pkg/manifest`에 pickle 안전 감사기가 들어 있다는 점은, 보관하는
가중치 파일에 실행 가능한 직렬화가 섞여 있는지를 검사하려는 의도를 시사한다.
이는 README의 이름에서 읽은 것이고 검사 범위는 README가 설명하지 않는다.

### 미러와 이중화

미러는 `catalog.jsonl`과 암호학적으로 검증된 `.torrent`를 5분마다 동기화한다.
Docker 한 줄로 띄우는 방법 외에 Docker 없이
`openface mirror-sync`와 `openface-api`로 돌리는 네이티브 방법,
자기 도메인에 `.env`와 Docker Compose로 올리는 방법이 있다.
사이트의 장애 대비 목록에는 헬싱키 기본 서버와 시카고,
암스테르담, 스톡홀름 미러, Tor v3 미러, BEP-15 UDP 트래커가 있고
CLI와 시더는 클리어넷 미러 사이를 자동으로 전환한다.

## 시작하기

CLI는 설치 스크립트나 GitHub Releases의 정적 바이너리(linux,
darwin, windows)로 받는다.

```bash
# 검증된 모델 받기 (SHA-256 필수 검증)
openface pull Qwen/Qwen3-0.6B-FP8

# 받으면서 추가 디스크 없이 시딩
openface pull Qwen/Qwen3-0.6B-FP8 --seed

# 이미 받은 Hugging Face 캐시를 시딩
openface seed-hf-cache --seed
```

기존 파이썬 도구에는 프록시를 띄우고
`HF_ENDPOINT`만 바꾸면 코드 변경 없이 쓸 수 있다고 한다.

```bash
openface serve --addr 127.0.0.1:8081 --catalog https://openface.co
export HF_ENDPOINT=http://127.0.0.1:8081
```

디스크를 기부하려면 Docker 시더를 `STORAGE_BUDGET`과
`STRATEGY=endangered-first`로 띄운다.
복제본이 가장 적은 Tier 0 아카이브를 먼저 맡고,
복제본이 25개를 넘는 저장소는 위기 아카이브와 자동으로 맞바꾼다.
첫 대화형 `pull`에서는 계속 시딩할지 한 번 묻고,
비대화형 스크립트에서는 묻지 않는다.

미러는 `openface-api --upstream-mirror https://openface.co`로 띄운다.
사이트에는 헬싱키 기본 서버와 시카고, 암스테르담,
스톡홀름 미러, Tor v3 미러, UDP 트래커가 나와 있다.

### 다른 BitTorrent 클라이언트로 참여하기

시더는 Docker 이미지 외에 qBittorrent,
Transmission, `aria2c`로도 참여할 수 있다.
이 경우 클라이언트의 watch 디렉터리를 `/data/watch`에 마운트하고
`ENABLE_P2P=false`로 둔다.

### 업데이트

OpenFace는 GitHub Releases를 24시간에 한 번만 확인하고
결과를 로컬에 캐시하며, `OPENFACE_NO_UPDATE_CHECK=1`로 끌 수 있다.
`openface update --check`는 아무것도 바꾸지 않고 새 릴리스만 확인한다.
`openface update`는 `SHA256SUMS.txt`와 SHA-256을 대조하고
원자적으로 바꾸며, 같이 설치된 `openface-seeder`와 `openface-api`도 올리고
`openface seed`를 깔끔하게 재시작한다.
서명되지 않은 업데이트나 조용한 업데이트는 하지 않는다고
하며, 자동 갱신을 원하면 매일 `openface update --quiet`를
cron에 넣거나 Docker 시더를 주기적으로 받는 방법을 안내한다.

### 네트워크 프라이버시

VPN이나 프록시 뒤에서 시딩할 때 왕복 시간(RTT) 삼변측량과
타이밍 기반 거리 추정에 맞서도록 `--latency-pad`라는 선택 기능이 있다.
피어마다 BitTorrent TCP, uTP,
Mainline DHT 패킷에 FIFO 지연을 덧붙이며 기본값은 꺼짐이다.
`openface seed on --max-upload 10MB --latency-pad 50ms-200ms`처럼 50~200ms의
무작위 지연을 줄 수 있고, 독립 시더는 `LATENCY_PAD_MS=50-200` 환경 변수를 쓴다.
README는 솔직한 보안 주의로, 이 기능이 처리량을
유지한 채 BitTorrent, uTP, DHT의 RTT 타이밍만 흐리고
IP 주소나 클리어넷의 커널 수준 TCP 타이밍은 숨기지 않는다고 적는다.
그래서 VPN이나 WireGuard 터널과 함께 쓰라고
하고, 커널 수준 패딩이 필요하면 Linux `tc netem`을 더하라고 한다.

### 개발과 후원

개발에는 Go 1.24 이상이 필요하고 CGO 의존성이 없다.
`go vet ./...`, `go test -race -count=1 ./...`,
`make build`로 검사하고 빌드한다.
기여는 시더 노드 운영, 카탈로그 스냅샷 미러링, 모델 해시 증인,
GitHub 풀 리퀘스트로 받으며 라이선스는 MIT다.
사이트의 후원 안내는 유료 장벽과 토큰이 없고 메타데이터만 저장하는
VPS 운영비가 월 약 $40~50라고 하며, 암호화폐 기부 주소를 둔다.

## 비평

### 운영 주체가 보이지 않는다

HN에서 akie는 OpenFace라는 이름의 조직에 소개 페이지도,
커미터도, GitHub 조직 구성원도 없다고 지적했다.[^akie]
영구 보관이라는 약속은 누가 이 카탈로그의 우선순위와 서명을
관리하는지에 기대는데, 증인 워커의 Ed25519 서명 키를 누가
쥐는지 같은 신뢰의 기반이 사이트에서는 드러나지 않는다.

### 해시 공개의 요구가 있다

0cf8612b2e1e는 이런 사이트들이 해시를 공개해 달라고 요청했다.
혼합 모델, 파생 모델, 양자화, 안전장치 제거판이 너무 많아 무엇을
받는지 알 수 없다는 이유다.[^0cf8612b2e1e]
OpenFace의 검증은 원 저장소의 SHA-256과 일치하는지를 확인하는 방식이어서,
원본이 이미 변형된 파생물이면 그것이 진짜 원본이라는 보증은 되지 않는다.

### 용어와 경쟁 구도의 문제

erelong은 이 모델들이 오픈 소스가 아니라 오픈 가중치이며,
훈련 코드와 데이터 설명까지 있어야 오픈 소스라고 구분했다.[^erelong]
tomrod는 OpenFace가 Hugging Face의 경쟁자가 아니라고
하지만 오픈 모델의 저장소는 경쟁자라고 보았다.[^tomrod]

### 도메인이 단일 실패점이다

rvz는 영구 보관소라는 문구를 두고
도메인이 클리어넷에서 차단되면 어떻게 되느냐고 비꼬았다.[^rvz]
미러와 `.onion`, 결정적 infohash는 이 위험에 대한 대비이지만,
사용자가 발견하는 경로는 여전히 카탈로그 도메인이다.

### 호환성과 중복

egorfine는 참여하려고 했지만 Transmission이 이 형식의
토렌트 파일을 받지 못했다고 적었다.[^egorfine]
하이브리드 v1+v2 토렌트를 아직 지원하지 않는 클라이언트가 있다는 뜻이다.
gslepak는 pirateface.co라는 비슷한 사이트가 있다고 알렸고,[^gslepak] snvzz는
IPFS와 maidsafe 같은 다른 저장 방식도 백엔드에 더하자고 제안했다.[^snvzz]
카탈로그 탐색 쪽에서는 Pfhortune가 필터와 검색마다 브라우저 기록에
항목을 남기고, 메모리 용량 슬라이더로 내 기기에 들어가는
양자화 모델만 보여 달라고 요청했다.[^Pfhortune]

## 인사이트

### 결정적 패키징이 보관소를 조정자 없는 시스템으로 만든다

같은 커밋에서 같은 infohash가 나오는 구조 덕분에
카탈로그가 사라져도 같은 swarm이 재구성된다.
이는 중앙 허브의 삭제 위험에 대한 설계상의 답이며,
보관의 단위를 파일이 아니라 커밋으로 둔 선택이다.
이는 글에 없는 해석이다.

### 필요한 것은 저장소가 아니라 시딩 인센티브다

가중치가 커뮤니티 시더에 있으므로 보존은 사람들이 디스크를 내놓는지에 달려 있다.
Endangered 계층의 자동 인수와 25개 초과 복제본의
맞교환은 이 인센티브를 알고리즘으로 보완하는 장치다.
이는 글에 없는 해석이다.

### 모델을 토렌트에서 바로 읽는 실행 엔진이 다음 단계다

HN의 goshhhy는 가중치를 SSD가 아니라 BitTorrent에서
스트리밍하는 추론 엔진이 필요하다고 적었다.[^goshhhy]
OpenFace는 보관과 전달을 맡고, 실행 시점의 읽기는 다른 계층의 일이다.
이는 글에 없는 해석이다.

### 폐쇄형 트래커 공동체라는 수요도 있다

washadjeffmad는 모델 보관을 위한 비공개 트래커 공동체에 관심이 있고,
기록할 역사가 많으며 직접 내려받기와 P2P 출처를
당연하게 여기면 많은 것을 잃을 수 있다고 보았다.[^washadjeffmad]
공개 카탈로그와 폐쇄형 공동체는 보관 대상과 접근 방식에서 서로 다른 선택이다.
이는 글에 없는 해석이다.

---

[^akie]: <https://news.ycombinator.com/item?id=50853066>

[^0cf8612b2e1e]: <https://news.ycombinator.com/item?id=50856015>

[^erelong]: <https://news.ycombinator.com/item?id=50854986>

[^tomrod]: <https://news.ycombinator.com/item?id=50851943>

[^rvz]: <https://news.ycombinator.com/item?id=50854455>

[^egorfine]: <https://news.ycombinator.com/item?id=50852321>

[^gslepak]: <https://news.ycombinator.com/item?id=50854533>

[^snvzz]: <https://news.ycombinator.com/item?id=50852090>

[^Pfhortune]: <https://news.ycombinator.com/item?id=50861275>

[^goshhhy]: <https://news.ycombinator.com/item?id=50851924>

[^washadjeffmad]: <https://news.ycombinator.com/item?id=50852301>
