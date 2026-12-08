# PG Proxy: Datadog의 PostgreSQL 연결 풀러

<https://datadoghq.dev/pg-proxy/>

<https://github.com/DataDog/pg-proxy>

HN 토론: <https://news.ycombinator.com/item?id=50736757> (2점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=38570>

## 소개

PG Proxy는 Go로 쓴 PostgreSQL 프록시이자
transaction pooling 방식의 connection pooler다.
라이선스는 Apache-2.0이고, 저장소는 2026년 10월 20일에 만들어졌다.
2026년 12월 8일 기준 별 325개와 포크 12개가 있다.

README는 풀러가 필요한 이유를 이렇게 설명한다.
PostgreSQL 연결 하나는 자체 메모리를 가진 백엔드 프로세스여서
서버가 감당할 수 있는 수가 제한된다.
애플리케이션은 실제로 쓰는 것보다 많은 연결을 열고
대부분은 쿼리 사이에 놀고 있다.
PG Proxy는 애플리케이션과 PostgreSQL 사이에 서서 클라이언트
세션들이 더 작은 백엔드 연결 풀을 나눠 쓰게 한다.
세션은 트랜잭션이 이어지는 동안만 연결을 쥐고, 끝나면 풀에 돌려준다.

프로젝트 사이트는 이 프로젝트가 Datadog의
PostgreSQL Platform 팀이 만든 것이라고 소개한다.
팀은 2023년에 PgBouncer 같은 기존 도구의 한계를 겪고 자신들이 PostgreSQL을
운영하는 방식에 맞출 수 있는 풀러와 프록시가 필요해 직접 만들기 시작했다고 한다.
그 뒤 프로덕션에서 운영하며 고쳐 왔고,
그 작업이 Datadog 밖에서도 쓸모가 있다고 본다.
다만 사이트의 소개 페이지에는 초기 개발 단계라는 안내가 있고,
설정과 Go API가 릴리스 사이에 바뀔 수 있다고 적혀 있다.

사용 방법은 두 가지다.
하나는 `cmd/pg-proxy` 바이너리를 실행하는 것으로,
YAML이나 JSON 설정 파일에서 데이터베이스와 클러스터와 리스너를 정한다.
다른 하나는 Go 라이브러리를 가져다 자신만의 프록시를 만드는 것이고, 이때 설정과
인증과 라우팅과 load shedding과 텔레메트리를 Go 인터페이스로 공급한다.
라이브러리로만 되는 기능이 따로 있다.

## 주요 기능

README와 사이트가 꼽는 기능은 다음과 같다.

| 기능                | 내용                                                                                  |
| ------------------- | ------------------------------------------------------------------------------------- |
| transaction pooling | 백엔드 연결보다 훨씬 많은 클라이언트 세션을 연 채로 둔다                              |
| prepared statement  | 서로 다른 백엔드에서 트랜잭션이 돌아도 이름 있는 prepared statement가 계속 동작한다   |
| 읽기 라우팅         | 클라이언트에 보이는 데이터베이스 이름을 클러스터에 대응시키고 읽기를 replica로 보낸다 |
| 세션 한도           | 클라이언트 세션 수를 백엔드 연결 수와 따로 제한한다                                   |
| traffic mirroring   | 실제 트래픽을 다른 데이터베이스에 재생한다. Go 라이브러리에서만 가능하다              |
| 안전한 종료         | 계획된 중지 때 트랜잭션 경계에서 세션을 비운다                                        |
| TLS와 SCRAM         | SCRAM-SHA-256으로 비밀번호를 확인하고 클라이언트 TLS를 지원한다                       |
| 관측                | 로그와 메트릭과 쿼리 트레이스를 OpenTelemetry나 Datadog 방식으로 내보낸다             |

세션 한도와 백엔드 풀은 별개의 설정이다.
설정 파일에서 `databases[].max_conns`는 백엔드 풀을 정하고,
`proxy.max_sessions`(기본값 100000)와
`proxy.default_max_user_sessions`(기본값 10000)는 클라이언트 세션을 정한다.
세션은 백엔드 연결 없이 열려 있을 수 있고, 반대로 끝나지 않은
트랜잭션 안에서 놀고 있는 클라이언트는 연결을 계속 쥔다.[^pooling]

prepared statement는 프로토콜 수준에서만 다룬다.
프록시가 클라이언트의 이름과 백엔드의 이름을
대응시켜 두었다가 새로 고른 연결에 필요할 때 statement를 준비한다.
SQL의 `PREPARE`와 `EXECUTE`는 이 대응에 포함되지 않으며,
세션 수준 advisory lock과 임시 테이블과 `LISTEN`도
트랜잭션 풀링에서는 기대하면 안 된다고 문서가 밝힌다.[^compatibility]

이름 없는 statement는 트랜잭션마다 다시 파싱한다.
대신 클라이언트가 시작 옵션 `pg_proxy.auto_cached_prepared_statements=true`를
주면 백엔드 연결별 캐시를 켤 수 있다.
캐시는 백엔드 연결당 100개 문장을 보존 기준으로 삼는다.
쿼리마다 SQL 주석이 달리면 같은 문장을 재사용하기 어려워진다.[^prepared]

계획된 종료에서는 세션이 유휴 경계에서 비워진 뒤 `FATAL 57P01`과 함께 닫힌다.
메시지는 `Pg-proxy session has been terminated. Reconnect to continue.`이다.
바이너리는 `SIGINT`와 `SIGTERM`을 처리하고 `proxy.shutdown_grace_period`의
기본값은 30초이며, 세션을 다른 프로세스로 넘기지는 않는다.[^shutdown]

load shedding은 연결 수락과 백엔드 작업 시작 두 지점에서 검사한다.
거절은 연결 단계에서 SQLSTATE `08006`, 백엔드 작업 단계에서 `53000`으로 나간다.
클라이언트는 `pg_proxy.priority`로 0에서
5까지 우선순위를 줄 수 있고 기본값은 3이다.
정책은 임베드하는 쪽이 공급하며, 바이너리에는 정책이 없어서
우선순위가 효과를 내지 않는다.[^loadshedding]

## 로컬에서 실행하기

README의 빠른 시작은 Go 1.26 이상과 C 컴파일러(CGO 필수),
Docker, `psql`을 요구한다.
처음에 `postgres:18` 컨테이너를 띄우고
바이너리를 빌드한 뒤 아래 설정으로 실행한다.

```yaml
databases:
  - name: primary
    host: 127.0.0.1
    port: 5432
    dbname: postgres
    username: postgres
    password: postgres
    sslmode: disable
    max_conns: 10
clusters:
  local:
    primary: primary
logical_databases:
  local_db:
    cluster: local
proxy:
  listener_address: 127.0.0.1:15432
```

`-validate-config` 플래그는 데이터베이스 연결이나
리스너 사용 가능 여부는 보지 않고 시작 전 점검만 한다.
이 설정은 로컬 개발용이며, 리스너가 루프백에 있고 백엔드 사용자 이름을 신뢰한다.
배포 가이드에 따르면 루프백 밖에서는 바이너리가 비밀번호 인증을 요구하고
비밀번호 인증은 클라이언트 TLS를 요구한다.
또 아직 릴리스가 없어서 알려진 `main` 커밋을
빌드해 그 해시를 기록해 두라고 안내한다.[^production]
사이트의 요구 사항 페이지는 미리 빌드한 바이너리와
컨테이너 이미지도 없다고 적는다.[^requirements]

## 세션 상태와 reset 모드

트랜잭션 풀링에서 다음 트랜잭션은 다른 백엔드 연결에서 돌 수 있다.
그래서 한 클라이언트의 세션 설정이 다음 클라이언트에게 새지 않도록, 연결을 풀에
돌려줄 때 `RESET SESSION AUTHORIZATION; RESET ROLE; RESET ALL`을 보낸다.
이 reset은 매 해제마다 PostgreSQL에 쿼리 하나를 더 보내는 비용이다.
`databases[].reset_mode`가 이 비용과 안전을 맞바꾸는 다이얼이다.[^pooling]

| 모드      | 해제할 때 동작                                                                                            |
| --------- | --------------------------------------------------------------------------------------------------------- |
| `always`  | 매번 reset한다. 기본값이다                                                                                |
| `dynamic` | 체크아웃이 세션 상태를 바꿨을 수 있을 때만 reset한다                                                      |
| `audit`   | 매번 reset하면서, `dynamic`이 건너뛸 해제 중 일부를 표본으로 검사해 `dynamic`이 새게 했을 설정을 보고한다 |
| `off`     | reset하지 않는다                                                                                          |

`dynamic`은 클라이언트의 SQL 텍스트를 훑어 `SET`(단 `SET LOCAL` 제외),
`DO`, `CALL`, `DECLARE`, `EXECUTE`와 `set_config` 같은 이름이 있는지 보고,
PostgreSQL이 `ParameterStatus`를 보내는지도 본다.
훑는 방식이 놓칠 수 있는 것은 함수나 트리거가
클라이언트 SQL에 이름이 나오지 않은 채 바꾸는 설정이다.
문서는 그런 설정이 건너뛴 reset을 지나 다음 클라이언트에게 도달한다고
경고하며, 먼저 `audit`으로 자신의 트래픽에서
무엇이 샐지 측정해 보라고 권한다.[^limitations]

## 지원 범위

요구 사항 페이지에 따르면 빌드에는 Go 1.26 이상과 cgo(`libpg_query`)가 필요하다.
CI는 Linux Ubuntu 24.04 x86-64에서 돈다.
PostgreSQL 14와 18은 통합 테스트와 회귀 테스트를 모두 거치고,
15에서 17은 회귀 테스트만 거치며, 13 이하는 시험하지 않았다.
MD5와 GSSAPI와 SSPI와 클라이언트 인증서는 지원하지 않는다.
쿼리 취소는 취소 요청이 세션을 쥔 인스턴스에 닿을 때만 동작한다.[^requirements]

세션 한도를 넘기면 SQLSTATE `53300`으로 거절되며
기본 한도는 100000과 10000이다.[^setlimits]

## 제약과 비교

사이트의 제약 페이지는 구현의 한계를 비교적 자세히 적는다.
바이너리는 설정 파일과 비밀번호 파일과 인증서를 시작할 때 한 번만 읽으므로,
변경하려면 `SIGTERM`으로 멈추고 다시 시작해야 한다.
`SIGHUP`은 설정 재적재가 아니라 세션을 비우지 않고 프로세스를 즉시 죽인다.
인증이 끝난 뒤에는 클라이언트 메시지 본문의 크기에 설정된 한도가 없어서,
충분히 큰 메시지가 프록시 메모리를 소진해 다른 클라이언트를 끊을 수 있다.
트레이싱을 켜면 스팬에 원본 SQL과 오류 메시지가 담길 수 있고
일반적인 가림 처리는 없다.
SCRAM은 `SCRAM-SHA-256`만 지원하고
채널 바인딩 변형인 `SCRAM-SHA-256-PLUS`는 구현되어 있지 않다.
replica로 읽기를 보내면 비동기 복제 지연 때문에 쓰기 직후 읽기에서 그 쓰기가
안 보일 수 있고, 프록시는 쓰기 뒤에 다음 트랜잭션을 primary에 고정하지 않는다.
traffic mirroring은 큐가 차거나 재생이 실패하면 복사본을 버릴 수 있고,
섀도 데이터베이스의 응답은 버려지며 원본과 비교하는 기능이 없다.[^limitations]

사이트는 PgBouncer, Pgpool-II, Odyssey, PgDog와 비교하는 페이지도 둔다.
2026년 10월 14일에 검토한 상태를 기준으로 통합 방식과
prepared statement와 라우팅과 관측을 표로 견준다.
PG Proxy의 주된 차별점으로 꼽는 것은 라이브러리로 임베드할 수 있다는 점이다.
이 표는 문서화된 기능을 비교한 것이고
측정한 성능이 아니라고 페이지가 먼저 밝힌다.[^comparison]

벤치마크 페이지는 PG Proxy만의 pgbench 결과를 싣는다.
AWS EC2 `c8a.4xlarge`(AMD EPYC 9R45, 16코어, 32 GiB) 한 대에서
pgbench와 PG Proxy와 PostgreSQL 17.12를 함께 돌렸고, 텔레메트리와 TLS와
클라이언트 인증은 끄고 백엔드 `max_conns`는 10, 프록시 CPU는 4개로 제한했다.
기본키 `SELECT` 한 건짜리 `pgbench -S`는 클라이언트 100개에서
simple 프로토콜 기준 초당 약 196,234 트랜잭션과 평균 지연 0.508 ms가 나왔다.
INSERT와 UPDATE가 섞인 TPC-B 유사 워크로드는 같은
조건에서 약 29,606 TPS와 평균 3.377 ms다.
문서는 이 결과에 네트워크 지연이 없고 클라이언트 100개가
백엔드 10개를 놓고 기다리는 구조라고 밝힌다.[^benchmarks]

## 분석

### 풀러를 라이브러리로 내놓는 것이 핵심 설계다

README가 두 번째 사용 방법으로 라이브러리 임베드를 내세우는 것은 우연이 아니다.
사이트의 비교 페이지도 PG Proxy가 유용한 경우를 애플리케이션이 풀링을 자체
인증과 라우팅 설정과 접속 허용 정책과 텔레메트리와 결합해야 할 때로 꼽고, 나머지
풀러는 정해진 설정과 관리 인터페이스를 가진 독립 풀러라고 구분한다.[^comparison]
바이너리와 라이브러리의 기능 차이도 이를 보여 준다.
traffic mirroring과 load shedding과 런타임 설정 갱신은 라이브러리에서만 되고,
바이너리는 설정 변경에 재시작이 필요하다.[^limitations]
다시 말해 바이너리는 라이브러리 위에 올린 하나의 기본 구성이고,
팀이 원래 풀려던 문제는 자신들의 운영 방식에 맞게 풀러를 조립하는 일이다.

### 세션과 연결을 갈라 한도를 둔다

트랜잭션 풀링의 이점은 클라이언트 수와 백엔드 연결 수를 분리하는 데서 나온다.
프록시는 이를 설정에서도 따로 노출한다.
백엔드 풀은 `max_conns`로, 세션은 전체와 사용자별 한도로 제한한다.
세션 쪽 기본값이 수만 단위인 반면 백엔드 풀 크기는 예제에서 10에서 20 정도다.
이 구조는 연결 폭주를 PostgreSQL이 아니라 프록시가 먼저 흡수하게 하되,
끝나지 않은 트랜잭션이 연결을 붙잡는 비용은
그대로 남긴다는 문서의 설명과 맞는다.[^pooling]

### reset 모드는 안전과 비용을 맞바꾸는 장치다

매 해제마다 reset을 보내는 것은 안전하지만 쿼리를 하나 더 쓴다.
`dynamic`은 그 쿼리를 건너뛸 수 있는지를 SQL 텍스트와 서버가
보고하는 설정 변경으로 추정하고, 추정이 틀리면 설정이 다음 클라이언트에게 샌다.
`audit` 모드는 이 추정이 얼마나 위험한지를
자기 트래픽에서 재도록 만든 중간 단계다.
기능을 켜기 전에 켰을 때의 피해를 측정하는 모드가
설정에 이미 들어 있다는 점은 이 프로젝트의 설계 태도를 보여 준다.

## 비평

### 벤치마크의 핵심 수치는 기본값이 아닌 설정에서 나왔다

벤치마크 페이지는 이 실행들이 텔레메트리를 끄고 `reset_mode: dynamic`,
`reply_buffer_pool: true`, `client_disconnect_timer: true`로 돌렸다고 적는다.
프록시 내부의 순수 비용을 재기 위해서라고 설명하고, 각 설정에는 성능상 득실이
있으니 기본값을 바꾸기 전에 자신의 워크로드에서 시험하라고 권한다.[^benchmarks]
그런데 제약 페이지는 `dynamic`이 세션 상태를 샐 수 있다고
경고하고 기본값 `always`는 그런 틈이 없다고 적는다.[^limitations]
그러면 가장 크게 보이는 수치는 문서가 스스로 안전하다고
권하지 않는 설정에서 나온 것이다.
기본값 `always`로 돌린 결과가 표에
함께 있어야 풀러 선택에 쓸 수 있는 숫자가 된다.

### 다른 풀러와의 성능 비교가 없다

비교 페이지는 기능 표만 있고 측정은 없으며, 벤치마크 페이지는 PG Proxy만 잰다.
비교 페이지는 스스로 스레딩 모델이나 기능 수만으로는 어느 풀러가
빠른지 정할 수 없다고 말한다.[^comparison]
정직한 서술이지만, 그래서 PgBouncer 같은 기존 도구보다 낫다고
판단할 근거는 이 문서들이 주지 않는다.
같은 호스트와 같은 설정에서 다른 풀러를 함께 돌린 결과가 없으므로,
4 CPU에서 20만 TPS라는 수치가 높은 것인지 평범한 것인지도 가늠하기 어렵다.
벤치마크는 풀러와 pgbench와 PostgreSQL이 한 호스트를 나눠 쓰는 구성이어서
서로의 CPU를 잠식한다는 점도 결과 해석에 변수로 남는다.

### 프로덕션에서 쓴다는 말에 규모와 기간의 정보가 없다

README는 Datadog 팀이 이를 만들어 프로덕션에서 운영한다고 하지만,
트래픽 규모나 인스턴스 수나 장애 경험은 숫자로 밝히지 않는다.
한편 같은 사이트는 초기 개발 단계이고 릴리스가 없으며
알려진 커밋을 직접 빌드해 기록하라고 안내한다.[^production]
사내 프로덕션 운영과 외부 사용자를 위한 안정성 약속은 다른 이야기다.
설정과 API가 릴리스 사이에 바뀔 수 있다는 경고는 외부 도입자가
버전 고정과 업그레이드 비용을 스스로 감당해야 함을 뜻한다.

### 검증 범위가 버전과 플랫폼마다 다르다

통합 테스트까지 거치는 PostgreSQL 버전은 14와 18뿐이다.
운영 환경이 15에서 17이라면 회귀 테스트 수준의 검증만 있다.
플랫폼도 Linux x86-64가 CI 대상이다.
cgo가 필요하고 미리 빌드한 산출물이 없으므로,
도입자는 C 툴체인을 갖춘 빌드 파이프라인을 직접 마련해야 한다.[^requirements]

### 운영상 빈틈이 많이 공개되어 있다

제약 페이지가 인정하는 항목은 도입 전 체크리스트로 읽힌다.
메시지 크기 한도가 없다는 것은 신뢰할 수 없는
클라이언트가 붙는 환경에서는 메모리 고갈 경로가 된다.
설정 변경이 재시작이어서 TLS 인증서 갱신에도 재시작 절차를 설계해야 한다.
읽기 라우팅은 쓰기 후 읽기 일관성을 보장하지 않는다.
이 항목들을 공개한 점은 장점이지만, 바이너리만 쓰는 팀에게는 라이브러리에서
해소되는 기능과 해소되지 않는 기능을 가려내는 부담이 남는다.[^limitations]

## 인사이트

### 문서의 정직함이 제품의 신뢰를 대신 만든다

이 저장소의 문서는 기능 소개와 같은 비중으로 한계를 적는다.
비교 페이지는 자신이 우월하다고 말하지 않고
평가의 출발점일 뿐 순위가 아니라고 쓴다.
벤치마크 페이지는 한 대의 호스트만 쟀다고 밝힌다.
이런 서술은 사용자가 도입 전에 스스로 확인할 항목을 문서에서 곧바로 얻게 한다.
저장소의 `AGENTS.md`는 에이전트에게 변경이 사용자에게 보이는 설정이나 기본값이나
메트릭 이름에 닿으면 이 저장소 문서를 먼저 고치고 Datadog 공개 문서의 어느 절이
영향을 받는지를 pull request 설명에 적으라고 지시한다.
또 내부 인프라 이름이나 내부 URL을 쓰지 말라고 한다.
문서를 진실의 원천으로 두고 한계까지 문서에 싣는
이 습관이 도구 자체만큼 도입을 판단하는 데 쓸모가 있다.

### 풀러의 진짜 비용은 연결 수가 아니라 상태의 경계다

트랜잭션 풀링을 소개하는 글은 보통 연결 수 감소를 강조한다.
이 프로젝트의 문서는 오히려 세션 상태가 어디까지 따라오고
어디서 끊기는지를 가장 길게 다룬다.
임시 테이블과 세션 advisory lock과 `LISTEN`과 `SQL PREPARE`가 안 되는
이유가 모두 클라이언트 세션이 전용 연결이 아니라는 한 사실에서 나온다.
풀러를 도입한다는 결정은 애플리케이션이 그런 세션 상태 기능에
의존하는지 점검하는 일이 먼저이고, 성능 수치는 그다음이다.

### 측정 모드를 먼저 내놓는 습관을 다른 최적화에도 적용할 수 있다

`audit`은 매번 reset해서 동작은 `always`와 같게 두면서,
건너뛰었다면 무엇이 샜을지만 보고한다.
위험한 최적화를 켜기 전에 켜도 되는지를 자기 트래픽으로 재는 중간 단계다.
이 패턴은 풀러에만 쓰이지 않는다.
캐시 정책이나 재시도 정책이나 압축 같은 최적화도
안전을 해칠 수 있다면 같은 구조로 섀도 측정을 먼저 제공할 수 있다.
그러면 도입자가 문서의 경고를 믿는 대신 자기 트래픽의 증거로 결정한다.

### 종료 신호를 PostgreSQL의 관례에 맞췄다

종료 때 `57P01`을 쓰면 드라이버와 연결 풀이
이를 서버 종료와 같은 재접속 신호로 다루기 쉽다.
세션이 유휴가 될 때까지 기다린 뒤 닫는 방식은 트랜잭션 도중 끊김을 줄인다.
다만 세션이 인계되지 않으므로 프록시를 여러 대 두고 하나씩 재시작하는
운영과 클라이언트의 재접속 정책이 함께 설계되어야 한다.[^shutdown]

---

[^production]: PG Proxy 문서, [Run in production](https://datadoghq.dev/pg-proxy/how-to/run-in-production/)

[^pooling]: PG Proxy 문서, [Transaction pooling](https://datadoghq.dev/pg-proxy/explanation/pooling/)

[^compatibility]: PG Proxy 문서, [Transaction-pooling compatibility](https://datadoghq.dev/pg-proxy/reference/compatibility/)

[^limitations]: PG Proxy 문서, [Limitations](https://datadoghq.dev/pg-proxy/reference/limitations/)

[^comparison]: PG Proxy 문서, [Compare poolers](https://datadoghq.dev/pg-proxy/explanation/pooler-comparison/)

[^benchmarks]: PG Proxy 문서, [Benchmarks](https://datadoghq.dev/pg-proxy/explanation/benchmarks/)

[^requirements]: PG Proxy 문서, [Requirements](https://datadoghq.dev/pg-proxy/reference/requirements/)

[^prepared]: PG Proxy 문서, [Prepared statements](https://datadoghq.dev/pg-proxy/explanation/prepared-statements/)

[^shutdown]: PG Proxy 문서, [Graceful shutdown](https://datadoghq.dev/pg-proxy/explanation/graceful-shutdown/)

[^loadshedding]: <https://github.com/DataDog/pg-proxy/blob/main/docs/site/src/content/docs/explanation/load-shedding.md>

[^setlimits]: PG Proxy 문서, [Set pool limits](https://datadoghq.dev/pg-proxy/how-to/set-pool-limits/)
