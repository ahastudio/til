# KiviDB: Rust로 쓴 Redis 호환 인메모리 데이터베이스

<https://kividb.io/>

<https://github.com/kividbio/kividb>

Show HN: [KiviDB, a faster Redis-compatible memory database and vector cache](https://news.ycombinator.com/item?id=50152541)

## 소개

KiviDB는 Rust로 쓴 멀티스레드 인메모리 데이터베이스로, Redis와 Valkey의 대안을
자처한다.
Redis 프로토콜(RESP2와 RESP3)을 말하므로 기존 Redis 클라이언트와 `redis-cli`가
그대로 접속하고, 전문 검색과 벡터 검색을 내장한다고 소개한다.
키 공간을 샤드로 나눠 모든 코어에서 명령을 실행하는 구조이며, 스냅숏과 선택형
append-only 파일(AOF)로 영속성을 둔다.

저장소는 2026년 10월 16일에 만들어졌고 AGPL-3.0 라이선스다.
저작권은 KIVIDB PRIVATE LIMITED에 있으며, 같은 회사가 AGPL을 쓸 수 없는 조직을
위한 상용 라이선스도 판다.
이를 위해 기여자는 첫 풀 리퀘스트에서 기여자 라이선스 계약(CLA)에 서명한다.
사이트는 AWS와 Google Cloud와 Azure 또는 사용자 계정에서 돌리는 관리형 서비스
KiviDB Cloud도 안내한다.
기본 포트는 Redis의 6379가 아니라 6380이라 두 서버를 나란히 띄울 수 있다.

## 구성

### 기능 범위

README와 호환성 문서가 드는 기능은 다음과 같다.

| 영역                | 내용                                                                                                                                      |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 기본 자료형         | 문자열, 리스트, 해시(필드별 TTL), 집합, 정렬 집합, 스트림과 소비자 그룹, 비트맵, 지리 좌표, 샤드 pub/sub, HyperLogLog                     |
| Redis 8 자료형      | JSON, 검색(`FT.*`: 전문, 태그, 숫자, 벡터 FLAT과 HNSW), 시계열(`TS.*`), 벡터 집합, Bloom과 Cuckoo 필터, Count-min sketch, Top-K, t-digest |
| 트랜잭션과 스크립트 | `MULTI`/`EXEC`/`WATCH`, Lua(`EVAL`, `FUNCTION`, `FCALL`)는 `lua` 또는 `full` 빌드에서만                                                   |
| 보안                | `AUTH`, ACL, 보호 모드, TLS는 `tls`와 `full` 빌드                                                                                         |
| 복제와 클러스터     | `REPLICAOF`, 부분 재동기화, Redis 기본 서버에서의 복제, 해시 슬롯과 가십과 장애 조치, 원자적 슬롯 이전                                    |
| Sentinel            | 자체 Sentinel은 없고 Redis Sentinel이 KiviDB 노드를 관리                                                                                  |
| 배포                | apt와 dnf 저장소, Homebrew, `cargo install`, Docker(distroless), 쿠버네티스 연산자                                                        |

호환성 문서는 KiviDB가 구현한 모든 명령에서 Redis 8.10처럼 동작하는 것이
목표라고 밝히고, 모듈 로딩(`MODULE LOAD`)은 지원하지 않고 Redis 8 모듈의 명령을
내장으로 제공한다고 적는다.

### 호환을 어떻게 시험하는가

호환성 문서가 시험으로 드는 것은 다섯 가지다.
Redis 자체의 시험 묶음을 KiviDB에 돌려 단위별로 결과를 싣는다.
redis-py, valkey-glide, ioredis, node-redis, Jedis, Lettuce, go-redis,
StackExchange.Redis, redis-rs 아홉 클라이언트가 같은 99개 명령을 Redis 8.10과
KiviDB에 보내 같은 종류의 응답을 받는지 비교한다.
BullMQ와 Sidekiq 자체 시험 묶음과 두 큐의 강제 종료 후 재시작 시험이 있다.
LiteLLM, LangChain, LangGraph, LlamaIndex, RedisVL, Mem0 같은 AI 도구의 Redis
연동을 시험한 보고서를 문서로 둔다.
이 시험은 모두 프로젝트가 직접 돌리는 것이고 클라이언트 버전은 고정되어 있다.

### 시작하기

apt 패키지는 서명 키(지문이 README에 적혀 있다)를 먼저 내려받아 등록한 뒤
설치하며, 패키지는 `127.0.0.1:6380`에서 systemd 서비스로 시작한다.
직접 실행하면 `0.0.0.0:6380`에서 듣고, 보호 모드가 켜져 있어 비밀번호나 bind
주소를 정하기 전에는 같은 기기의 클라이언트만 접속할 수 있다.
Docker 이미지는 distroless라 셸이 없고 데이터는 `/home/kividb`에 있으며, 볼륨이
없으면 컨테이너를 지울 때 데이터도 사라진다.

### 영속성

스냅숏 파일 `dump.kdb`와 AOF `appendonly.aof`가 짝을 이루며, 스냅숏이 기반이고
AOF는 그 뒤에 쌓인 변경이다.
Redis의 `dump.rdb`는 `dump.kdb`가 없을 때 시작할 때 읽는다.
`appendfsync`는 기본이 `everysec`이고 `always`는 쓰기마다 동기화하며 `no`는
`everysec`로 처리한다.
`save <points>` 지시자는 효과가 없어 일정에 따른 스냅숏은 만들지 않으므로, AOF를
켜거나 `BGSAVE`를 쓰라고 한다.
체크포인트는 전체 데이터셋을 `dump.kdb`에 쓰고 AOF를 빈 델타로 다시 시작하며,
쓰기를 잠깐 멈추는 시간은 약 900만 키에서 100ms 미만이라고 한다.

### Redis와 다른 점

호환성 문서는 기본 빌드에 Lua가 없고 스크립트 명령은 오류를 낸다고 적는다.
Lua는 Redis의 5.1이 아니라 5.4이며, 나눗셈이 `.0`이 붙은 실수가 되는 점 등에서
키 문자열이 달라질 수 있다.
설정 파일은 엄격하게 읽어 모르는 지시자가 있으면 서버가 멈추고, 파일을 지정하지
않아도 `/etc/kividb/kividb.conf`를 읽는 동작은 앞으로 줄일 예정이라고 한다.
작은 집합과 해시와 정렬 집합은 Redis처럼 listpack과 intset 인코딩을 쓰고 `OBJECT
ENCODING`이 그렇게 답하지만, 필드 TTL이 있는 작은 해시의 순서처럼 일부 열거
순서는 다르다.

## 성능

### 베어메탈(bare metal) 측정

AWS Graviton3의 `c7gn.metal`을 32코어로 제한하고 같은 배치 그룹의 두 번째
기기에서 memtier_benchmark로 부하를 건 측정이다.
1,000만 키(100바이트), 한 번에 30초, 두 라운드 평균이고 영속성은 껐다.

| 항목                           | KiviDB 1.2.0       | Garnet 2.2.5   | Dragonfly 2.0.2 | Redis 8.10.3   |
| ------------------------------ | ------------------ | -------------- | --------------- | -------------- |
| `GET`, 파이프라인 16           | **21.24M**         | 20.82M         | 9.31M           | 2.36M          |
| `SET`, 파이프라인 16           | 17.79M             | **20.27M**     | 8.70M           | 1.94M          |
| `GET`, 파이프라인 없음         | 2.99M              | 2.88M          | **3.30M**       | 1.47M          |
| `SET`, 파이프라인 없음         | 3.22M              | 3.07M          | **3.37M**       | 1.26M          |
| p99, `GET`/`SET` 파이프라인 16 | **0.36 / 0.45 ms** | 0.67 / 0.80 ms | 0.88 / 1.02 ms  | 2.29 / 2.72 ms |
| 키당 바이트, 1,000만 키(100B)  | 143                |                | **134**         | 178            |

README의 첫머리 주장은 이 표의 `GET` 21.2M이 Redis의 9배이고 Dragonfly의
2.3배이며 Garnet에 앞선다는 것이다.
성능 문서는 파이프라인 없이는 Dragonfly가 5에서 10% 앞서고, `SET` 파이프라인
16에서는 Garnet이 앞섰다고 직접 적는다.

### Azure VM 전체 묶음

같은 시간대에 같은 기기에서 Redis 8.10, Redis Cluster, Valkey 9.1, Dragonfly
2.0, Garnet 2.2, kvrocks 2.17을 함께 돌린 결과다.
KiviDB의 `GET` 100B 파이프라인 16은 1,045만 ops/s로 Garnet 1,069만에 못 미치고
Redis 141만의 7배 수준이다.
`SET`은 794만 대 Garnet 983만이고, `MSET` 10키는 56.9만 대 Garnet 80만이다.
필터가 붙은 벡터 검색은 클라이언트 100개에서 4,478 q/s로 Dragonfly 811과 Redis
1,802보다 높다.
캐시 적중률은 60.96%로 Redis 60.78%와 비슷하다.
문서는 KiviDB가 지는 곳으로 Garnet의 파이프라인 `SET`과 `MSET`, Redis Cluster의
`HSET`과 `INCR`, Dragonfly의 벡터와 스냅숏 중 메모리, Redis의 벡터 적재와 캐시
읽기 3에서 9%를 든다.

## 분석

### 락을 쪼개는 공유 구조

HN에서 Dragonfly의 romange는 멀티스레드 설계로 KeyDB 방식의 락 경합을 겪느냐,
공유 없는 방식에서 스레드 간 통신 비용을 내느냐의 갈림길이 있었다고 회고하며
KiviDB를 락을 쪼갠 쪽이라고 요약했다.[^romange]
작성자는 이를 인정하고, 코어당 샤드 8개에 샤드마다 읽기-쓰기 락 아래 해시 맵을
두며 컬렉션 값에는 별도 락이 있고, 여러 샤드를 잠글 때는 정해진 순서로 잠근다고
설명했다.[^murtazayusuf-arch]
`MULTI`/`EXEC`와 임의 키 스크립트는 서버 전체의 배타 관문 뒤에서 돌아 트랜잭션이
많은 작업은 직렬화되고, 해시 태그를 공유하는 Lua 스크립트는 병렬로 돌 수 있어
BullMQ에 잘 맞는다고 했다.[^murtazayusuf-arch]
스냅숏은 포크와 쓰기 시 복사로 인한 메모리 급증을 피하도록 값을 스냅숏 시점에
따로 펼쳐 쓴다.

### Redis와 비교하는 기준

왜 Redis보다 그렇게 빠른가라는 질문에 작성자는 KiviDB가 허용된 모든 코어를 쓰는
반면 Redis는 단일 스레드이며, 더 공정한 비교는 코어당 하나씩 샤드 32개를 띄운
Redis Cluster 행이고 그 결과는 파이프라인 `GET` 470만이라고
답했다.[^murtazayusuf-cluster]
KiviDB의 2,120만이 이보다 높은 이유는 클러스터 라우팅과 샤드별 부담이 없고
io_uring 배치를 쓰기 때문이라고 했다.
성능 문서의 워커 스레드 절은 4 vCPU 이하의 작은 기기에서 워커 수에 따른 처리량과
p99를 따로 측정하며, 기본 워커 수는 CPU의 절반으로 정했다고 한다.

### 메모리 쪽의 작업

1.3.0 이후 작은 집합을 listpack이나 intset으로 한 블록에 담아, 1.2가 멤버마다
할당하던 해시 테이블 방식을 대체했다고 성능 문서가 적는다.
성능 문서의 측정에서 멤버 10개짜리 집합의 멤버당 `used_memory`는 문자열 멤버에서
1.2.2의 76.0바이트가 1.3.0에서 34.6바이트로 줄었고 Redis 8.10.2는
25.8바이트이므로 격차는 남는다.
이는 성능을 앞세운 프로젝트가 메모리 쪽의 열세를 같은 문서에 싣는다는 점에서
눈에 띈다.

## 비평

### 부하 발생기와 Redis 구성의 문제

HN의 falconBrisk47은 500만 ops/s를 넘는 파이프라인 처리량은 부하 발생기가
병목이기 쉽고, 자신들은 memtier 호스트 세 대를 써야 했다고
지적했다.[^falconBrisk47]
작성자는 README의 p99를 답으로 제시했고, 파이프라인 16에서 `GET`과 `SET`의 p99가
KiviDB 0.36과 0.42ms, Dragonfly 0.88과 1.07ms, Redis 2.2와 2.7ms라고
적었다.[^murtazayusuf-p99]
Shamanoid는 초기의 31배 주장이 Redis 인스턴스를 NUMA 고정으로 46개 띄우는 비교에
기댔고, Redis도 입출력에는 멀티스레드를 쓰므로 구성이 치우쳤다고
보았다.[^Shamanoid]
현재 문서는 배수를 Redis 8.10 단일 인스턴스 기준 9배와 Redis Cluster 비교로 나눠
싣는다.
다만 측정과 보고서를 모두 프로젝트 자신이 만들었고, 성능 문서가 독립 검토로 드는
두 건도 개인 블로그의 글이다.

### 벤치마크의 조건

가장 큰 수치(21.2M)는 파이프라인 16에서 코어 32개로 얻은 것이고, 클라우드
VM에서는 `GET`이 1,045만으로 낮아지며 Garnet보다 아래다.
파이프라인 없는 단일 요청에서는 Dragonfly가 5에서 10% 앞선다.
edoceo가 Valkey를 비교에 넣으라고 요청하자 작성자는 이전 실행에서 100B `GET`
파이프라인 16이 Valkey 161만 대 KiviDB 1,971만이었다고 밝히면서, 그때 KiviDB는
메모리 관리 문제가 있어 키당 약 250B로 Redis 178B보다 컸다고
덧붙였다.[^murtazayusuf-valkey]
성능 문서는 이후 Valkey 9.1을 Azure 묶음에 넣었다고 적는다.

### 캐시 용도와 안정화 속도

imchuncai는 캐시로 쓸 때 Redis가 7배 낫다는 이슈(#202)를 올렸고,[^imchuncai]
작성자는 1.2에서 고친다고 답했으며 imchuncai가 수정을
확인했다.[^murtazayusuf-fix]
현재 성능 문서의 적중률 행은 60.96% 대 60.78%이고 Redis가 캐시 읽기를 초당 3에서
9% 더 처리한다고 적는다.
공개 직후 몇 주 사이에 1.1에서 1.2까지 올랐고 1.1.0에는 호환 시험을 통과하지
못하는 오류가 있어 1.1.2 패치가 나왔다는 점에서 안정화가 빠르게 진행 중이다.
반면 변경 기록의 미출시 항목은 기본 `bind`가 IPv6까지 포함하는 `* -::*`로 바뀌고
`GEO`와 `GEOSHAPE` 필드는 모든 노드가 새 버전이 된 뒤에 만들어야 한다는
업그레이드 주의를 싣는다.
이런 항목은 도입 시점의 버전을 고정하고 변경 기록을 읽어야 한다는 신호다.

### 내구성 질문

ignoramous는 데이터베이스에서는 속도보다 내구성 보장이 앞선다며 이 부분에도
관심을 두기를 바랐다.[^ignoramous]
영속성 문서는 `everysec`가 기본이고 `always`로 쓰기마다 동기화할 수 있다고 쓰며,
일정 스냅숏은 만들지 않는다.
복제 구성에서 비동기 복제로 잃을 수 있는 쓰기의 범위나 장애 조치 중 일관성에
대한 약속은 영속성 문서의 설정 설명에 나오지 않는다.

### 개발 과정과 문서 작성

saurilabs가 AI 사용 여부를 묻자 작성자는 테스트 케이스와 리팩터링과 주석에 썼고
설계 결정은 자신이 했다고 답했다.[^murtazayusuf-ai]
벤치마크 스크립트도 AI로 썼으며 Redis 호환은 Redis의 자체 단위 시험과 종단
시험을 변경마다 돌려 지킨다고 했다.
6622331623은 블로그가 AI로 쓴 글처럼 읽혔다고 했고 작성자는 웹사이트 대부분이
AI로 만들어졌으며 각 글을 사람이 검토했다고 답했다.
shepardrtc는 AI 사용 여부는 개의치 않고 왜 Redis보다 빠른지가 궁금하다고
했다.[^shepardrtc]
판단 기준은 AI를 썼는가보다 수치와 호환 주장이 저장소의 시험 자료와 재현
스크립트로 검증되는가이다.

### 라이선스와 상용 판매

AGPL-3.0에 상용 라이선스를 병행하는 구조이며 CLA가 이를 가능하게 한다고 README가
밝힌다.
FAQ는 KiviDB를 내 애플리케이션의 데이터베이스로 쓰는 것은 상업적이든 비공개든
의무가 없고, 수정한 KiviDB를 네트워크로 제공할 때만 그 소스를 공개해야 한다고
정리한다.
README는 AGPL로 출시한 모든 버전은 계속 AGPL로 남는다고 약속한다.
이 약속의 강도는 문구가 아니라 CLA를 가진 단일 회사의 이력으로 가늠할 수밖에
없다.

## 인사이트

### 맞는 쓰임과 맞지 않는 쓰임

KiviDB는 코어가 많은 기기에서 파이프라인으로 Redis를 때리는 작업에 맞고, 이때
얻는 이점은 클러스터를 따로 구성하지 않고 한 노드로 처리량을 늘리는 것이다.
캐시와 큐와 벡터 검색을 한 서버에서 쓰되 Redis 클라이언트를 바꾸고 싶지 않은
팀에 가장 가깝다.
반면 `MULTI`/`EXEC` 비중이 큰 작업은 서버 전체의 배타 관문 때문에 직렬화되므로
멀티스레드의 이점이 줄어든다.

### 이전을 시험하는 순서

이전하려는 팀이 먼저 해 볼 일은 기존 Redis 데이터를 `dump.rdb`로 읽어 들이고
클라이언트의 호환 지점을 점검하는 것이다.
다음 순서를 권한다.
먼저 쓰는 명령과 자료형이 호환성 문서의 지원 목록과 차이 목록에 있는지 찾고,
Lua에 의존하면 `lua` 빌드를 쓰며 5.4에서 문자열 변환이 달라지는지 본다.
다음으로 포트가 6380이라는 점과 bind 기본값을 고려해 네트워크 구성을 바꾼다.
성능은 프로젝트의 `kivi-benchmark` 스크립트를 내 기기와 내 파이프라인 깊이로
돌려 보고, 파이프라인 없는 요청과 캐시 적중 시나리오를 함께 잰다.
마지막으로 `appendfsync`와 복제 구성에서 허용할 수 있는 손실을 정하고 강제 종료
시험을 한다.
이는 이 문서가 도출한 점검 순서이며 프로젝트가 제안한 것은 아니다.

### 도입을 접을 조건

필요한 명령이 호환 문서에 차이나 미구현으로 적혀 있거나, 복제 중 일관성에 대한
약속이 서면으로 필요하거나, AGPL과 CLA 구조를 조직이 받아들이지 못하고 상용
계약도 원하지 않는 경우에는 접는 편이 맞다.
반대로 단일 노드 처리량과 메모리 효율이 병목이고 Redis 8 수준의 명령 호환이
충분하다면, 비필수 캐시 한 곳에서 시험 도입해 변경 기록을 따라가며 판단할
만하다.

---

[^romange]: <https://news.ycombinator.com/item?id=50155630>

[^murtazayusuf-arch]: <https://news.ycombinator.com/item?id=50157727>

[^murtazayusuf-cluster]: <https://news.ycombinator.com/item?id=50156726>

[^falconBrisk47]: <https://news.ycombinator.com/item?id=50153410>

[^murtazayusuf-p99]: <https://news.ycombinator.com/item?id=50155507>

[^Shamanoid]: <https://news.ycombinator.com/item?id=50156303>

[^murtazayusuf-valkey]: <https://news.ycombinator.com/item?id=50154736>

[^imchuncai]: <https://news.ycombinator.com/item?id=50300421>

[^murtazayusuf-fix]: <https://news.ycombinator.com/item?id=50324319>

[^ignoramous]: <https://news.ycombinator.com/item?id=50155776>

[^murtazayusuf-ai]: <https://news.ycombinator.com/item?id=50153804>

[^shepardrtc]: <https://news.ycombinator.com/item?id=50154950>
