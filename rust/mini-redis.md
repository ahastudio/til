# mini-redis: Tokio 학습용 Redis 구현

<https://github.com/tokio-rs/mini-redis>

HN 토론: <https://news.ycombinator.com/item?id=22879980> (2점, 0개 댓글)

## 소개

mini-redis는 Tokio 위에서 Redis 클라이언트와 서버를 불완전하게 구현한 Rust
프로젝트다.
README는 이를 Tokio 애플리케이션을 쓰는 방법을 보여 주는 더 큰 예제라고
소개한다.
저장소 설명은 학습 목적으로만 쓰라고 못 박고, README는 프로덕션에 쓰지 말라는
경고를 첫머리에 둔다.
Redis 프로토콜의 일부를 일부러 빼서 새로운 개념을 보여 주지 않는 부분은 구현하지
않았으며, 내 프로젝트에 필요하다는 이유로는 기능을 추가하지 않는다고 한다.

저장소는 tokio-rs 조직에 있고 2019년 12월에 만들어졌으며 MIT 라이선스다.
Cargo.toml의 패키지 버전은 0.4.1이고 작성자는 Carl Lerche로 적혀 있다.
GitHub의 `homepage` 항목은 비어 있고 조직 프로필과 패키지 설정에도 별도 프로젝트
사이트가 없다.
대신 Tokio 공식 사이트의 튜토리얼이 같은 서버를 직접 만들어 보는 안내 역할을
한다.

## 구성

### 실행 방식

저장소는 서버와 클라이언트 라이브러리, 몇 개의 클라이언트 예제, CLI 클라이언트를
함께 제공한다.
서버는 `RUST_LOG=debug cargo run --bin mini-redis-server`로 띄우고, 다른
터미널에서 `cargo run --example hello_world`로 예제를 돌리거나
`mini-redis-cli`로 `set foo bar`와 `get foo` 같은 명령을 보낸다.
로그는 `tracing` 크레이트로 남긴다.
`otel` 기능을 켜면 `tracing-opentelemetry`로 바뀌어 OpenTelemetry로 추적 정보를
내보내며, README는 AWS X-Ray 예시를 든다.

### 지원 명령

README가 적는 지원 명령은 PING, GET, SET, PUBLISH, SUBSCRIBE 다섯 가지이고
영속성은 아직 없다.
소스의 명령 모듈도 `get`, `ping`, `publish`, `set`, `subscribe`, `unknown`으로
나뉘어 이 목록과 맞는다.

### 소스 구성

| 파일                | 역할                                                                            |
| ------------------- | ------------------------------------------------------------------------------- |
| `server.rs`         | TCP 리스너, 연결마다 태스크 생성, 연결 수 제한, 종료 처리                       |
| `db.rs`             | 모든 연결이 공유하는 키-값 저장소와 pub/sub 채널, 만료 정리 태스크              |
| `frame.rs`          | Redis 프로토콜의 중간 표현인 `Frame`(Simple, Error, Integer, Bulk, Null, Array) |
| `connection.rs`     | `TcpStream` 위에서 `Frame`을 읽고 쓰는 계층                                     |
| `shutdown.rs`       | 서버 종료 신호를 듣는 보조 구조체                                               |
| `clients/client.rs` | `async` 메서드로 기능을 노출하는 클라이언트                                     |

### 보여 주는 Tokio 패턴

README는 다음 패턴을 차례로 설명한다.
TCP 서버는 연결을 받고 연결마다 새 태스크를 만들며 `accept` 오류를 부드럽게
다룬다.
공유 상태는 모든 소켓이 접근하는 `Db` 인스턴스가 키-값 상태와 pub/sub를 함께
관리한다.
프레이밍은 프로토콜을 `Frame`이라는 중간 표현으로 모델링하고, `Connection`이
`Frame`을 주고받는다.
종료는 `tokio::signal`로 SIGINT를 듣고, 새 연결을 받지 않으며 진행 중인 작업을
마친 뒤 연결을 닫는다.
동시 연결 제한은 `Semaphore`로 최대 수를 막는다.
pub/sub는 채널마다 broadcast 채널을 두고 연결마다 `StreamMap`을 둔다.
테스트는 시간이 흐르는 만료 테스트를 Tokio의 테스트 유틸리티로 시간을 흉내 내
결정적으로 만든다.

Tokio 튜토리얼의 목차는 Spawning, Shared state, Channels, I/O, Framing, Select,
Streams, Graceful Shutdown 같은 항목으로 이어진다.[^tokio-tutorial]

## 분석

### 공유 상태는 표준 Mutex 하나로 지킨다

`db.rs`의 `Shared` 구조체는 키-값 맵, pub/sub 맵, 만료 시각 집합, 종료 플래그를
`State` 하나에 담고 이를 `std::sync::Mutex`로 지킨다.
소스 주석은 Tokio 뮤텍스가 락을 `.await` 지점을 넘겨 쥐어야 할 때를 위한 것이고,
비동기 작업이 없고 임계 구역이 작으면 표준 뮤텍스가 보통 낫다고 설명한다.
락 안에서 값을 꺼낼 때는 `Bytes`를 복제하는데, 이는 얕은 복제라서 데이터를
복사하지 않는다.
`Db` 자체도 `Arc` 핸들이라 복제는 참조 횟수 증가뿐이다.

### 만료는 정렬 집합과 배경 태스크로 다룬다

키 만료는 `BTreeSet<(Instant, String)>`에 만료 시각순으로 쌓고, `Db`가 만들어질
때 띄운 배경 태스크가 가장 가까운 만료를 기다린다.
같은 순간에 만료되는 키가 둘일 수 있어 `Instant`만으로는 키가 되지 않으므로 키
문자열을 함께 둬 동률을 가른다.
`set`은 새로 넣은 만료가 가장 먼저 만료되는 항목일 때만 배경 태스크를 깨우고,
깨우기 전에 락을 풀어 태스크가 락 때문에 다시 막히지 않게 한다.
이전 값이 만료를 가졌다면 집합에서 지워 누수를 막는다.

### pub/sub는 채널마다 broadcast를 쓴다

Redis는 키-값과 pub/sub가 서로 다른 키 공간을 쓰고, mini-redis는 별도의
`HashMap`으로 이를 따른다.
구독이 처음 생기면 용량 1024의 broadcast 채널을 만들고, 모든 구독자가 읽을
때까지 메시지를 보관한다.
용량이 차면 오래된 메시지가 버려져 느린 구독자가 시스템 전체를 막지 않는다고
주석은 설명한다.
`publish`는 구독자 수를 돌려주며, 수신자가 없으면 0이다.

### 서버는 연결 수를 제한하고 오류 시 물러선다

`server.rs`는 `MAX_CONNECTIONS`를 250으로 두고 `Semaphore`로 이를 지킨다.
`accept`가 실패하면 대기 시간을 두 배씩 늘려 가며 재시도하고, 대기가 64초를
넘어서면 오류를 돌려준다.
연결마다 종료 신호를 받는 `Shutdown`을 쥐어, 한 번 신호가 오면 서버가 닫힌다.
읽기 버퍼는 4KB로 시작한다고 주석에 적혀 있고, 더 큰 값이 잘 맞을 수 있다고도
덧붙인다.

## 비평

### 학습용이라는 한계

README가 스스로 밝히듯 이 프로젝트는 기능 동등성을 겨냥하지 않는다.
영속성이 없고 명령이 다섯 개뿐이라 Redis의 대체재로서의 비교는 의미가 없다.
락이 하나인 구조도 이름 그대로 학습용 단순화이며, 키가 많고 접속이 많을 때 락
경합이 어떻게 나타나는지는 저장소에 측정이 없다.
처리량이나 지연 시간 같은 수치는 README에 없다.

### 비동기 규약의 어려움

baby steps 블로그의 글쓴이는 mini-redis를 현실적이고 잘 문서화된 비동기 Rust
코드로 평가하면서, 코드가 깔끔하고 효율적이지만 미묘한 비동기 관례에 기대고
있다고 썼다.[^babysteps]
관례를 잘못 지켜도 컴파일 오류가 나지 않고 대부분 동작하다가 단위 테스트에서
드러나지 않는 타이밍 조건에서 깨진다는 것이 그의 지적이다.
그는 이것이 mini-redis의 잘못이 아니며 지금 비동기 Rust에는 더 나은 대안 패턴이
없다고 쓴다.[^babysteps]
이 프로젝트를 읽는 사람은 예제의 패턴을 그대로 옮기기 전에 이 지점을 알아 둘
만하다.

### 유지 관리의 성격

기여 안내는 새 패턴을 보여 줄 때만 명령이나 기능을 더하고, 기여에는 새 Tokio
사용자를 겨냥한 충분한 주석을 붙이라고 한다.
주석을 다듬고 개선하는 기여는 매우 환영한다고 한다.
그래서 이 저장소에서 코드 변화보다 주석이 학습 자료의 본체다.

## 인사이트

### 읽는 순서

이 저장소는 기능이 아니라 패턴을 따라 읽을 때 쓸모가 크다.
Tokio 튜토리얼의 장 순서(Spawning, Shared state, Framing, Graceful Shutdown)에
맞춰 `server.rs`, `db.rs`, `frame.rs`와 `connection.rs`, `shutdown.rs`를 차례로
읽으면 각 장의 개념이 실제 코드의 어디에 놓이는지 보인다.
이는 튜토리얼의 목차와 README의 패턴 목록을 겹쳐 도출한 읽기 순서이며 저장소가
제안한 것은 아니다.

### 직접 시험해 볼 것

새 명령을 하나 추가해 보는 것이 가장 빠른 학습이다.
지원 명령이 다섯 개이므로 `cmd` 모듈에 파일을 하나 더하고 `Db`에 필요한 메서드를
붙이는 식으로 접근할 수 있다.
다만 README는 새 패턴을 보여 줄 때만 기능을 더한다고 하므로, 개인 포크에서
연습하고 상류에는 주석 개선 같은 기여를 보내는 편이 이 프로젝트의 방침에 맞다.

### 프로덕션 코드로 옮길 때의 질문

예제에서 가져갈 것은 구조이고 값이 아니다.
락 하나로 지키는 상태가 내 서비스에서 임계 구역이 작다는 가정을 충족하는지,
250이라는 연결 상한과 1024라는 채널 용량이 내 부하에 맞는지는 각자 정해야 한다.
이는 이 문서가 도출한 점검 질문이다.

---

[^tokio-tutorial]: Tokio, [Tutorial](https://tokio.rs/tokio/tutorial)

[^babysteps]: baby steps, [Async cancellation: a case study of pub-sub in mini-redis](https://smallcultfollowing.com/babysteps/blog/2022/06/13/async-cancellation-a-case-study-of-pub-sub-in-mini-redis/), 2022-06-13
