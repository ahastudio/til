# Tiger Data의 Just Use Postgres 글

원문: [It's 2026, Just Use Postgres](https://www.tigerdata.com/blog/its-2026-just-use-postgres)

HN 토론: <https://news.ycombinator.com/item?id=46905555> (532점, 333개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/zqbq7k/it_s_2026_just_use_postgres> (11점, 4개 댓글)

GN 토론: <https://news.hada.io/topic?id=26388>

## 요약

Tiger Data 블로그에 Raja Rao DV가 2026년 2월 2일에 올린 5분 분량의 글이다.
페이지 하단의 저작권 표기가 Timescale,
Inc.의 d/b/a Tiger Data로 되어 있어, 글을 쓴 회사는 TimescaleDB를
제품으로 내놓는 Timescale이 Tiger Data라는 이름을 쓰는 곳이다.
글은 검색, 벡터, 시계열, 큐, 문서를 모두 한 지붕 아래 방으로 두는 집에
데이터베이스를 비유하며, 전문 데이터베이스 업체가 수년간 용도마다 맞는
도구를 쓰라고 말해 왔고 그 조언이 데이터베이스를 많이 팔았다고 주장한다.

### 올바른 도구라는 함정

글은 Elasticsearch, Pinecone, Redis, MongoDB, Kafka,
InfluxDB를 각각 채택하고 Postgres가 나머지를 맡는 구성을 그린다.
그러면 관리할 데이터베이스, 배울 질의 언어, 유지할 백업 전략, 점검할 보안 모델,
볼 모니터링 화면, 새벽 3시에 고장 날 곳이 모두 일곱 개가 된다고 쓴다.
장애를 재현할 테스트 환경을 만들려면 일곱 시스템의
스냅숏을 같은 시점에 맞춰야 한다는 점도 든다.

### AI 시대가 바꾼 계산

에이전트는 운영 데이터가 든 테스트용 데이터베이스를 띄우고,
수정을 시도하고, 확인하고, 없애야 한다고 글은 말한다.
데이터베이스가 하나면 복제(fork) 명령 한 번이면 되지만
일곱 개면 스냅숏 조율, 서비스 일곱 개 기동,
연결 문자열 일곱 개 설정이 필요해 연구 과제가 된다는 것이다.
그래서 대부분의 AI 코딩 에이전트가
단일 데이터베이스 구조를 암묵적으로 전제한다고 한다.
이는 새벽에 테스트 환경이 필요한 당직 엔지니어,
현실적인 데이터가 필요한 CI 파이프라인에도 해당하며,
한 데이터베이스면 신입이 하루 만에 데이터 모델 전체를 이해할 수 있다고 쓴다.
글은 데이터베이스 통합이 예전에는 아키텍처 취향이었지만
AI 시대에는 기능적 요구가 되고 있다고 결론짓는다.

### 알고리즘의 현실과 확장

글의 가장 구체적인 부분은 전문 도구와 Postgres 확장의 대응표다.

| 필요      | 전문 도구     | Postgres 확장   | 알고리즘             | 그래도 전문 도구가 필요한 경우                                               |
| --------- | ------------- | --------------- | -------------------- | ---------------------------------------------------------------------------- |
| 전문 검색 | Elasticsearch | pg_textsearch   | 둘 다 BM25           | Kibana 대시보드, 복잡한 중첩 집계, 페타바이트 규모 클러스터 검색             |
| 벡터 검색 | Pinecone      | pgvectorscale   | 둘 다 HNSW/DiskANN   | 수십억 벡터에서 관리형 멀티테넌트 샤딩                                       |
| 시계열    | InfluxDB      | TimescaleDB     | 둘 다 시간 파티셔닝  | 관계형 데이터가 없는 순수 지표 환경, InfluxDB의 특화된 수집 경로             |
| 문서      | MongoDB       | JSONB           | 둘 다 문서 인덱싱    | 데이터 모델 전체가 스키마 없는 구조이고 MongoDB의 변경 스트림 생태계가 필요  |
| 캐시      | Redis         | UNLOGGED 테이블 | 둘 다 메모리 저장    | pub/sub, 정렬 집합, Lua 스크립트, 복잡한 자료구조의 1밀리초 미만 지연이 필요 |
| 큐        | Kafka         | pgmq            | 둘 다 메시지 큐잉    | 수십 개 서비스에 걸친 이벤트 스트리밍, 컨슈머 그룹, 다중 데이터센터 복제     |
| 지리 공간 | 전문 GIS      | PostGIS         | 2001년부터 업계 표준 | 해당 없음, PostGIS가 기준 구현                                               |

글은 마지막 열이 중요하다고 하며, 벤더의 마케팅이
아니라 실제로 벽에 부딪혀서 알게 될 구체적인 요건이라고 한다.
확장의 성능 근거로는 세 가지를 든다.
pgvectorscale은 5천만 벡터 벤치마크에서 재현율 99% 기준으로
Pinecone보다 p95 지연이 28배 낮고 처리량이 16배 높았고, TimescaleDB는
시계열 부하에서 InfluxDB와 같거나 낫고 완전한 SQL, JOIN, ACID를 준다고 쓴다.
pg_textsearch는 Elasticsearch를 움직이는 것과 같은
BM25 순위 알고리즘을 Postgres 안에서 돌린다고 한다.
확장은 새롭지 않아서 PostGIS는 2001년부터, TimescaleDB는 2017년부터,
pgvector는 2021년부터 운영되었고 4만 8천 개가 넘는 회사가
PostgreSQL을 쓴다고 하며 Netflix, Spotify, Uber, Discord를 든다.
전문 데이터베이스에 돈을 내는 이유는 대부분 관리형 서비스, 전용 UI,
그리고 Postgres를 곧 넘어서리라는 가정이라고 쓴다.

### 누적되는 비용

글은 전문 도구가 어떤 벤치마크에서 우위를
가져도 다른 모든 차원에서 비용을 치른다고 하며 네 가지를 든다.

| 비용          | 내용                                                                                                                                   |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 인지 부하     | SQL, Redis 명령, Elasticsearch Query DSL, MongoDB 집계 파이프라인, Kafka 컨슈머 패턴, InfluxDB 질의 언어를 모두 알아야 함              |
| 데이터 일관성 | Elasticsearch와 Postgres를 맞추는 동기화 작업이 조용히 실패하고 데이터가 어긋남. 한 팀은 동기화 파이프라인에 6개월을 씀                |
| SLA 계산      | 가동률 99.9%인 시스템 셋은 합쳐 99.7%이고 연간 다운타임이 8.7시간이 아니라 26시간이 됨                                                 |
| 실제 비용     | Plexigrid는 데이터베이스 넷을 하나로 줄여 질의가 350배 빨라졌고, Flogistix는 비용 66% 절감, Latitude는 압축만으로 월 1만 2천 달러 절감 |

결론은 데이터베이스 하나로 시작하고
필요를 증명한 뒤에만 복잡성을 더하라는 것이다.
대부분의 팀이 Postgres가 감당하는지 시험하기도 전에 전문 데이터베이스를
도입하고, 그 근거는 그것이 검색에 쓰는 것이라는 관습이라고 쓴다.
글은 먼저 가정을 시험한 뒤 결정하라고 권하고,
확장 설정법은 동반 글 Postgres Extensions Cheat Sheet를 보라고
하며, 이 확장들이 Tiger Cloud에 미리 설정되어 있다고 안내한다.

## 구성 방법

원문이 링크한 동반 글과 확장의 공식 문서를
따라가면 표의 각 칸을 실제로 어떻게 구성하는지가 나온다.
이 절은 그 내용을 확장별로 정리한 것이다.

### 확장을 켜는 순서

Cheat Sheet는 pg_textsearch, vector, vectorscale, ai, timescaledb,
pgmq, pg_cron, postgis 여덟 확장을 한꺼번에 켜는 목록을 보여 주면서,
전부 필요하지는 않으니 작업량에 맞는 것만 고르라고 쓴다.[^td-cheat]
확장은 `CREATE EXTENSION` 한 줄로 켠다.[^td-cheat]

### 전문 검색: pg_textsearch

Postgres의 기본 전문 검색은 네 가지 방식으로 가장 관련 있는
결과를 잘 내지 못한다고 BM25 글은 설명한다.
같은 단어를 열두 번 반복한 스팸 문서가 1등이 되고,
여러 문서에 나오는 흔한 단어가 드물게 나오는 핵심 단어를 압도하고, 짧고
정확한 문서보다 단어를 여러 번 언급한 긴 문서가 앞서고, 모든 단어가
있어야만 일치하는 불리언 AND 때문에 15건 중 2건만 나온다는 것이다.[^td-bm25]
BM25는 단어 빈도의 포화, 역문서 빈도, 문서 길이 정규화,
점수 기반 순위 검색이라는 네 장치로 이를 해결한다고 한다.[^td-bm25]
pg_textsearch는 셀프 호스팅 PostgreSQL 17과 18을 지원하고 Tiger Cloud에는
기본으로 들어 있으며, Block-Max WAND 최적화로 단순한 BM25 구현보다 상위 k개
질의가 최대 4배 빠르고 압축으로 색인 크기가 최대 41% 줄어든다고 한다.[^td-bm25]
사용법은 색인 하나와 연산자 하나다.[^td-cheat]

```sql
CREATE EXTENSION pg_textsearch;
CREATE INDEX idx_articles_bm25 ON articles USING bm25(content)
  WITH (text_config = 'english');
SELECT title, -(content <@> 'database optimization') AS score
FROM articles
ORDER BY content <@> 'database optimization'
LIMIT 10;
```

오타를 허용하는 검색은 Postgres에 내장된 pg_trgm을 쓰며,
트라이그램 GIN 색인을 만들어 `%` 연산자로 비슷한 이름을 찾는다.[^td-cheat]
한국어처럼 두 글자 검색어가 흔한 언어의 `LIKE` 검색에는
bigram으로 색인하는 [pg_bigm](pg-bigm.md)이라는 선택지도 있다.

### 벡터 검색: pgvector와 pgvectorscale

pgvectorscale은 pgvector 위에서 동작하는 확장으로,
Microsoft 연구에서 영감을 받은 StreamingDiskANN 색인,
Timescale 연구진이 만든 통계적 이진 양자화(Statistical Binary Quantization),
Filtered DiskANN에 기반한 라벨 필터 벡터 검색을 더한다.[^pgvs]
pgvector가 C로 쓰였다면 pgvectorscale은 Rust와 PGRX 프레임워크로 쓰였다.[^pgvs]
README는 그래프 기반 색인 대신 파티셔닝과 압축을 쓰는
차세대 색인 pg_vectorsearch를 초기 알파로 만들고
있으며 아직 운영용이 아니라고 안내한다.[^pgvs]
쓰는 법은 확장을 켜고 `diskann` 색인을 만드는 것이다.[^td-cheat]
Cheat Sheet는 pgai 벡터화 기능이 행이 삽입되거나 수정될 때마다 임베딩을
다시 만들어 주므로 수동 임베딩 파이프라인이 필요 없다고 소개한다.[^td-cheat]

### 하이브리드 검색

BM25만으로는 질문에 키워드가 없을 때 아무것도 찾지 못하고, 벡터만으로는
PG-1234 같은 정확한 오류 코드를 찾지 못한다는 것이 BM25 글의 설명이다.[^td-bm25]
둘을 함께 돌려 서로의 맹점을 메우는 방식이며, 순위 위치로 결과를
합치는 상호 순위 융합(Reciprocal Rank Fusion, RRF)은 각 문서의 순위를 1을
60에 순위를 더한 값으로 나눈 점수로 바꿔 두 목록에서 더한다.[^td-bm25]
Postgres에서는 이를 한 질의로 쓸 수 있다.[^td-cheat]

```sql
WITH bm25 AS (
  SELECT id, ROW_NUMBER() OVER (ORDER BY content <@> $1) AS rank
  FROM documents LIMIT 20
),
vectors AS (
  SELECT id, ROW_NUMBER() OVER (ORDER BY embedding <=> $2) AS rank
  FROM documents LIMIT 20
)
SELECT d.*,
  1.0 / (60 + COALESCE(b.rank, 1000)) +
  1.0 / (60 + COALESCE(v.rank, 1000)) AS score
FROM documents d
LEFT JOIN bm25 b ON d.id = b.id
LEFT JOIN vectors v ON d.id = v.id
WHERE b.id IS NOT NULL OR v.id IS NOT NULL
ORDER BY score DESC LIMIT 10;
```

### 시계열: TimescaleDB

시계열 데이터는 일반 테이블을 하이퍼테이블(hypertable)로 바꾸면 시간 기준으로
자동 파티셔닝되고, `time_bucket`으로 시간 단위 집계를 한다.[^td-cheat]
보존과 압축은 정책으로 건다.
30일이 지난 데이터를 지우는 보존 정책과
7일이 지난 데이터를 압축하는 정책이 예시이며,
Cheat Sheet는 압축으로 저장 공간이 최대 95% 줄어든다고 쓴다.[^td-cheat]

```sql
SELECT create_hypertable('metrics', 'time');
SELECT add_retention_policy('metrics', INTERVAL '30 days');
ALTER TABLE metrics SET (timescaledb.compress);
SELECT add_compression_policy('metrics', INTERVAL '7 days');
```

고객 사례인 Flogistix는 하이퍼테이블에 수집한 뒤 1분, 5분,
1시간 단위의 연속 집계(continuous aggregate)로 대시보드와 경보를 돌리고,
BI와 보고용 읽기 복제본을 따로 두어 운영 수집과 분석을 분리했다.[^td-flogistix]
S3 계층형 저장으로 뜨거운 데이터는 빠르게,
차가운 데이터는 싸게 두었다.[^td-flogistix]

### 캐시: UNLOGGED 테이블

PostgreSQL 문서는 UNLOGGED 테이블에 쓴 데이터가 쓰기 전 로그(WAL)에
기록되지 않아 일반 테이블보다 훨씬 빠르지만
충돌에 안전하지 않다고 설명한다.[^pg-createtable]
충돌이나 비정상 종료 뒤에는 테이블이 자동으로 비워지고, 내용은 대기 서버로
복제되지 않으며, 그 테이블의 색인도 자동으로 UNLOGGED가 된다.[^pg-createtable]
Cheat Sheet의 캐시 패턴은 키, JSONB 값,
만료 시각 열을 가진 UNLOGGED 테이블에 `ON CONFLICT`로 값을 넣고,
pg_cron으로 매시간 만료된 행을 지우는 것이다.[^td-cheat]
같은 글은 pub/sub, 정렬 집합, Lua 스크립트,
복잡한 자료구조가 필요하면 Redis가 여전히 낫다고 덧붙인다.[^td-cheat]

```sql
CREATE UNLOGGED TABLE cache (
  key TEXT PRIMARY KEY,
  value JSONB,
  expires_at TIMESTAMPTZ
);
SELECT cron.schedule('cache_cleanup', '0 * * * *',
  $$DELETE FROM cache WHERE expires_at < NOW()$$);
```

### 큐: pgmq와 SKIP LOCKED

pgmq는 AWS SQS와 RSMQ에 해당하는 가벼운 메시지 큐를 Postgres 위에 만든 것으로,
백그라운드 워커나 외부 의존성이 없고 가시성 제한 시간 안에서 한 소비자에게
정확히 한 번 전달하며 SQS와 같은 API를 제공한다.[^pgmq]
메시지 그룹 키를 쓰는 FIFO 큐, 와일드카드 패턴의 토픽 라우팅, 지우는
대신 보관(archive)하는 재생 기능도 있고 Postgres 15에서 18을 지원한다.[^pgmq]
확장이 없어도 기본 기능만으로 쓰는 패턴이 `FOR UPDATE SKIP LOCKED`다.[^td-cheat]
다만 PostgreSQL 문서는 잠긴 행을 건너뛰면 데이터의 일관되지 않은 뷰를
얻으므로 범용 작업에는 맞지 않고, 여러 소비자가 큐 같은 테이블에
접근할 때 락 경합을 피하는 용도로 쓸 수 있다고 설명한다.[^pg-select]

```sql
UPDATE jobs SET status = 'processing'
WHERE id = (
  SELECT id FROM jobs WHERE status = 'pending'
  FOR UPDATE SKIP LOCKED LIMIT 1
) RETURNING *;
```

Kafka가 여전히 필요한 경우로 Cheat Sheet는 수십 개 서비스에
걸친 고처리량 이벤트 스트리밍, 컨슈머 그룹,
정확히 한 번 의미론, 다중 데이터센터 복제를 든다.[^td-cheat]

### 문서, 지리 공간, 예약 작업

문서 저장은 JSONB와 GIN 색인으로 하고,
특정 필드는 표현식 색인으로 빠르게 찾는다.[^td-cheat]
지리 공간은 PostGIS의 `GEOGRAPHY` 타입과 `ST_DWithin`으로 반경 5킬로미터 안의
점포를 찾는 식이며, 글은 PostGIS가 OpenStreetMap을 움직이고
24년 동안 운영되었다고 쓴다.[^td-cheat]
예약 작업은 pg_cron으로 캐시 정리, 구체화 뷰 갱신(밤 2시의
`REFRESH MATERIALIZED VIEW CONCURRENTLY` 같은),
보존, 주기적 집계를 한다.[^td-cheat]

## 분석

### 중복의 비용을 운영의 단순성으로 환산하는 논법

글의 논법은 성능이 아니라 합계 비용을 기준으로 삼는다.
각 전문 도구가 자기 영역에서 낫더라도 일곱 개를 함께 운영하는
비용이 더 크다는 구조이며, 인지 부하, 동기화,
가용성, 비용 네 항목이 모두 시스템 수에 비례해 늘어난다는 가정 위에 있다.
이 가정이 성립하는 조건은 작업량이 한 Postgres로 감당되는 범위라는 것이다.
글도 이 조건을 표의 마지막 열에서 스스로 밝힌다.

### 복제 가능성이라는 새 논거

AI 에이전트가 데이터베이스를 복제해 시험하고
폐기한다는 논거는 이 글에서 새로 들어간 부분이다.
통합의 이유를 사람의 편의에서 자동화된 작업 흐름의 요구로 옮겨,
같은 구성이 더 필요하게 되었다는 주장이다.
다만 글은 복제 명령이 어떤 제품이나 기능을 가리키는지는 설명하지 않는다.

### SLA 계산이 가정하는 구조

세 시스템의 가용률을 곱하면 99.7%가 된다는 계산은 세 시스템이
모두 정상이어야 서비스가 정상이라는 직렬 의존을 전제로 한다.
검색 시스템이 죽어도 주문은 받을 수 있다면 이 곱셈은 과대 추정이다.
반대로 Postgres 하나에 모든 기능을 몰면 그 하나의
장애가 전체 기능의 장애가 된다는 점은 글에 나오지 않는다.
0.999를 세 번 곱하면 0.997이고 이를 연간 시간으로
바꾸면 약 26시간이라는 산식 자체는 맞다.

### 벡터 벤치마크의 조건

글이 근거로 든 pgvectorscale 대 Pinecone 비교의
원본은 2024년 6월 11일에 게시된 글이다.[^td-pinecone]
조건은 Cohere 임베딩 5천만 개(768차원)이고,
Postgres는 AWS EC2 r6id.4xlarge(16 CPU, 128GB RAM, NVMe 950GB,
월 835달러)에 PostgreSQL 16.3과 pgvector 0.7.0을 셀프 호스팅했다.[^td-pinecone]
28배 낮은 p95 지연과 16배 높은 처리량은 Pinecone의 저장 최적화 인덱스 s1과
재현율 99%에서 비교한 값이고, 월 비용은 Pinecone 3,241달러 대 835달러여서
75% 저렴하다고 한다.[^td-pinecone]
같은 글에서 성능 최적화 인덱스 p2(최대 재현율 90%)와의 비교는 p95 지연이
1.4배 낮고 처리량이 1.5배 높으며 비용이 79% 저렴하다는 것이다.[^td-pinecone]
저자들은 s1이 원본 벡터를 디스크에 두는 유일한 파드
유형이라 가장 비슷한 비교 대상이라고 설명한다.[^td-pinecone]
원문은 28배와 16배만 적고 이 수치가 s1 기준이며
p2와의 차이는 1.4배와 1.5배라는 점은 적지 않는다.
또 비교에서 Pinecone 서버리스 인덱스는 질의가
제한되어 제외했다고 원본이 밝힌다.[^td-pinecone]
원문이 2026년에 쓰였는데 인용한 측정은 2024년의 파드 기반 제품과
PostgreSQL 16.3 기준이라는 점도 함께 보아야 한다.

### InfluxDB 비교의 근거

원문이 TimescaleDB가 InfluxDB와 같거나 낫다는 주장에 건 링크는
InfluxDB의 회사 궤적을 비평하는 글이다.[^td-influx]
이 글은 InfluxDB가 1.x에서 2.x, 3.x로 가며 백엔드를 두 번 새로 쓰고
질의 언어를 두 번 바꾼 것을 지적하고, 성능 수치를 담지 않는다.[^td-influx]
오히려 InfluxDB가 시계열을 초당 수백만 개 수집하는
와이드 테이블 구조의 IoT 부하에 강하다고 인정한다.[^td-influx]
저자들은 자신이 이 시장의 경쟁자여서 편향되어 있다고 글에서 밝힌다.[^td-influx]
따라서 성능 우위의 근거는 이 링크가 아니라 고객 사례에 있다.

### 고객 사례가 가리키는 것

세 고객 사례의 개선은 모두 TimescaleDB 전용 기능에서 나왔다.
Plexigrid는 초기 개념 증명에서 InfluxDB(시계열),
TigerGraph(그래프), MySQL과 PostgreSQL(관계형과 분석) 네 개를 썼다가
2년에 걸쳐 PostgreSQL과 TimescaleDB 하나로 합쳤다.[^td-plexigrid]
InfluxDB는 같은 데이터에 약 8GB RAM이 필요했지만
TimescaleDB는 약 300MB로 안정적이었고, 하이브리드 행과 열 저장으로 저장 용량이
약 350GB에서 약 3GB로 줄었으며, 수집이 44% 빨라졌다고 한다.[^td-plexigrid]
글이 헤드라인으로 쓴 350배는 질의 시간이 5분에서 0.5초로 줄었다는
수치인데, 이 산술은 600배이고 350배가 아니다.[^td-plexigrid]
핵심 분석 부하의 질의 시간 감소는 90~95%로 따로 적혀 있다.[^td-plexigrid]
Flogistix는 이전의 NoSQL 기반 분리된 구성에서 TimescaleDB로 옮겨 3~4주 만에
효과를 보았고, 압축과 연속 집계와 규모 재조정 뒤 인프라와
저장 비용이 66% 줄었고 압축률은 튜닝 후 84%였으며
수집 신뢰도가 약 95%에서 99% 넘게 올랐다고 한다.[^td-flogistix]
Latitude의 약 1만 2천 달러 월 저장 절감은 하이퍼테이블, 질의 성능,
압축이 가능하게 한 것이라고 CTO가 말한 것이다.[^td-latitude]
이 사례들이 보여 주는 것은 평범한 Postgres 하나로 합친 효과가
아니라 시계열 전용 확장의 압축과 집계가 만든 효과다.
이 점은 글의 주장(그냥 Postgres)과 근거(Tiger Data의 제품) 사이의 간극이다.

## 비평

### 저자가 파는 제품과 근거

글은 TimescaleDB와 pgvectorscale을 근거로 들며
마지막에 이 확장들이 Tiger Cloud에 미리 설정되어 있다고 안내한다.
저자의 회사가 TimescaleDB를 제품으로 내놓고 Tiger Cloud를 판매하므로,
5천만 벡터 벤치마크와 InfluxDB 비교, 고객 사례(Plexigrid,
Flogistix, Latitude)는 모두 자사 보고이며 측정 조건은 글에 없다.
알고리즘이 같다는 표의 열도 성능이 같다는 뜻은 아니다.
BM25를 쓰는 것과 Elasticsearch의 순위 품질과 튜닝 기능을
갖추는 것은 다른 문제이고, throwaway81523은 BM25만 반복해서
말하는 것이 순위 품질의 척도로는 가치가 거의 없다고 쓰고
더 조정되거나 강력한 접근이 필요하다고 했다.[^throwaway81523]
sailfast는 Elasticsearch가 쿼리 문자열만으로 설정되는
다양한 집계를 기본 제공하지만 Tiger Data의 연속 집계는
아주 세밀하게 설정해야 하고 유연하지 않다고 짚었다.[^sailfast]

### 원문이 개정된 흔적

원문은 2026년 2월 2일에 게시되었지만
글이 동반 글로 링크한 Cheat Sheet는 2026년 5월 2일에,
Plexigrid 사례는 2026년 3월 10일에 게시되었다.[^td-cheat][^td-plexigrid]
링크한 글의 게시일이 원문보다 늦다는 것은 원문이 게시된 뒤에 고쳐졌다는 뜻이다.
Lobste.rs의 wink는 대부분의 회사에는 전문 시스템이 필요 없다는 취지의
문장(상위 1%만 수천만 사용자와 큰 엔지니어링 팀이 있다는 내용)에서 의구심이
들었다고 썼고, 이 문장은 현재 원문 본문에서는 보이지 않는다.[^wink]
BM25 글에는 비슷한 문장으로 Elasticsearch가 정말 필요한 팀은 아마 1%이고
나머지 99%는 이미 가진 데이터베이스에서 더 나은
검색이 필요할 뿐이라고 쓰여 있다.[^td-bm25]
글은 클러스터 규모의 Elasticsearch나 Kafka급 스트리밍이
필요한 팀이 소수라고 주장한다.
wink는 자신이 본 Kafka나 시계열 구성만큼 큰 Postgres 인스턴스는 본 적이 없다며,
대부분의 회사가 Kafka를 쓰는 만큼 Postgres를
쓰는 믿을 만한 사례를 듣고 싶다고 했다.[^wink]
tallytarik는 이 글이 LLM 출력 그대로로 보이며
도발적인 제목 덕에 읽지 않고도 댓글을 다는 사람이 많아 스팸으로
신고되기 전에 더 오래 남는다고 했다.[^tallytarik]
johnfn은 AI가 표를 좋아한다는 점을 단서로 들며 둘째 열에 1,
셋째 열에 7만 반복하는 표를 예로 들었다.[^johnfn]
이는 글의 주장과는 별개의 문제지만, 벤더의 글이 주는
신뢰를 따질 때 근거가 어떻게 제시되었는지를 함께 보게 한다.

### 캐시 항목과 UNLOGGED 테이블

표에서 가장 많은 반론을 받은 곳은 Redis를 UNLOGGED 테이블로 대체한다는 칸이다.
표는 두 방식이 모두 메모리 저장이라고 적고,
Cheat Sheet는 UNLOGGED가 인메모리 속도의 저장을 준다고 쓴다.[^td-cheat]
그러나 PostgreSQL 문서는 UNLOGGED를 쓰기 전 로그에 기록하지 않는
테이블로 정의하고 메모리 전용이라는 말은 하지 않는다.[^pg-createtable]
mekoka는 글이 UNLOGGED를 메모리 저장으로 오해했으며
실제로는 WAL이 없다는 뜻이라 더 빠른 대신 휘발성이 커진다고 했다.[^mekoka]
samuelknight는 Redis의 핵심이 메모리에 있다는 점이며
정리를 위한 cron이 필요하고 키가 비워지기 전에 디스크가 찰 수 있다고
의문을 표했고,[^samuelknight] zzzeek도 PG의 질의와 프로토콜 오버헤드가
memcached와 경쟁이 될지 회의적이라며 벤치마크가 있는지 물었다.[^zzzeek]
antirez는 Redis의 요점이 자료구조와 연산의 알고리즘 복잡도이므로
Redis를 잘 쓴다면 PostgreSQL로 대체할 수 없다고 했다.[^antirez]
이에 abtinf는 여러 회사에서 Redis가 제대로 쓰이는 것을 본 적이 없다고
했고,[^abtinf] hmcfletch는 Redis를 잘 쓰면 대체할 수 없다는 말에 동의하지만
대부분의 사람은 잘 쓰지 않는다는 점이 이 글의
요지가 통하는 이유라고 보았다.[^hmcfletch]

### 한 인스턴스에 여러 모델을 얹을 때

derefr는 글이 말하지 않은 가장 중요한 구분으로, 글을
순진하게 따라 서로 다른 데이터 모델 둘 이상을 한 Postgres 인스턴스에 구현하면
처음에는 되지만 규모가 커지면 워크로드끼리 메모리와
디스크 캐시를 빼앗고 락을 못 잡는 문제가 생긴다고 했다.[^derefr]
인스턴스 단위 튜닝으로는 이를 고치기 어렵다는 지적이다.
quotemstr는 PostgreSQL 확장으로는 SQL 문법을 확장하거나 질의
계획기에 새 실행 전략을 가르치거나 타입 시스템을 확장할 수 없어서
DuckDB를 확장으로 구현할 수 있을 때까지는 만능이 아니라고 썼다.[^quotemstr]
글의 표는 이런 구체적 한계를 마지막 열에서 다루지만,
한 인스턴스 안에서 서로 간섭하는 문제는 다루지 않는다.

### 하이브리드 검색의 한계

storus는 Pinecone이 밀집과 희소 임베딩을 합치는 하이브리드 검색을 지원하지만
Postgres는 안 되는 것으로 안다며 검색 점수가 약 10% 나빠진다고 했다.[^storus]
RevEng는 원문 글이 RRF를 쓴 하이브리드 검색 예를 보여 준다고
답했지만,[^RevEng] storus는 그 예가 쓰는 BM25는
Pinecone의 희소 임베딩보다 일반화 성능이 훨씬 낮고, RRF가 더하는 지연이
실시간 멀티모달 채팅 에이전트에는 부담이 된다고 재반박했다.[^storus-reply]
BM25 글이 든 하이브리드 구성은 BM25와 밀집 벡터의
조합이라 희소 임베딩을 쓰는 구성과는 다르다.[^td-bm25]

### 고가용성과 일관성

lima는 Postgres가 CP 데이터베이스가 아니어서 동기 복제를 써도
네트워크 분단 중 쓰기를 잃을 수 있고 Jepsen 시험을 통과하지 못하며
고치려면 큰 아키텍처 변경이 필요하다고 썼다.[^lima]
riku_iki는 분단이 네트워크가 안정적으로 우회해 주어 거의 일어나지 않는다고
반박했지만,[^riku_iki] lima는 신뢰할 수 있는 네트워크는 존재하지 않으며
금융 같은 용도에서는 작은 위험도 받아들일 수 없다고 다시 답했다.[^lima-reply]
공개된 Jepsen의 PostgreSQL 12.3 분석(2020년)은 단일 인스턴스의 격리 수준을
시험한 것으로, serializable 격리에서 G2-item 이상 현상을 발견했고
repeatable read는 사실상 스냅숏 격리라고 설명한다.[^jepsen]
이 분석이 lima의 분단 중 쓰기 유실 주장을 확인해 주는 것은 아니지만,
ACID와 격리 수준을 글이 한 문장으로 쓸 수 있는 문제가 아니라는 것을 보여 준다.
eikenberry는 Postgres에 기본 HA가 없다는 점이 여전히 놀랍다고
했고,[^eikenberry] bluepuma77은 자체 호스팅 HA 클러스터링에 Patroni와
이미지 문제가 있어 추가 도구가 필요하다고 했다.[^bluepuma77]
글의 SLA 계산은 시스템을 늘리면 가용성이 떨어진다는 쪽만 보며,
하나로 합친 Postgres의 HA를 어떻게 얻는지는 다루지 않는다.

## 인사이트

### Postgres에서 시작하고 이유가 생기면 옮긴다

반론이 많은 글이지만 결론의 방향에는 동의가 모인다.
cheriot는 이 말을 이유가 생길 때까지 Postgres를 쓰라는 뜻으로 읽으며,
상상 속 1억 사용자가 아니라 지금의 규모와 성장 속도에 맞추라고 풀었다.[^cheriot]
CharlieDigital은 교훈이 Pinecone을 쓰지 말라는 것이
아니라 Postgres를 이미 한계까지 썼느냐는 질문이라고 했다.[^CharlieDigital]
mauritsd는 이런 글이 몇 달마다 올라오며 Pinecone과 Redis는 특수 용도에서
대개 더 비용 효율적이므로 사례별로 판단해야 한다고 했다.[^mauritsd]
simonw는 캐시에 대해 추가 속도가 필요함을 벤치마크로 증명하고,
의미 있는 개선이 없으면 PostgreSQL을 쓰라고 답했다.[^simonw]
PunchyHamster는 앱과 데이터와 실제 문제가 생긴 뒤에야
올바른 대안을 고르기 쉽다고 했다.[^PunchyHamster]
글이 권한 시험하고 결정하라는 말이 이런 형태로 구체화되었다.

### 작업별로 보는 출발점과 옮길 신호

지금까지의 자료를 작업별로 정리하면 다음과 같다.
이 표는 글의 표 마지막 열, 구성 방법의 공식 문서 내용,
댓글의 지적을 합친 이 문서의 정리이며 글이 제안한 것은 아니다.

| 작업      | Postgres에서 먼저 쓸 것                     | 옮기거나 보완할 신호                                                         |
| --------- | ------------------------------------------- | ---------------------------------------------------------------------------- |
| 전문 검색 | pg_textsearch(BM25), 오타에는 pg_trgm       | 복잡한 집계, Kibana, 페타바이트 규모 검색, BM25 이상의 순위 품질이 필요할 때 |
| 벡터 검색 | pgvector와 pgvectorscale의 DiskANN 색인     | 수십억 벡터의 샤딩, 희소와 밀집 임베딩 결합, 실시간 지연 한도가 빠듯할 때    |
| 시계열    | TimescaleDB의 하이퍼테이블, 압축, 연속 집계 | 관계형 데이터가 없는 순수 지표, 초당 수백만 시리즈의 와이드 테이블 수집      |
| 캐시      | UNLOGGED 테이블과 pg_cron 정리              | 자료구조와 pub/sub가 필요하거나 캐시가 휘발되면 곤란하거나 복제가 필요할 때  |
| 큐        | pgmq 또는 SKIP LOCKED                       | 수십 개 서비스 스트리밍, 컨슈머 그룹, 다중 데이터센터 복제                   |
| 문서      | JSONB와 GIN 색인                            | 데이터 모델 전체가 스키마 없는 구조이고 변경 스트림이 필요할 때              |
| 지리 공간 | PostGIS                                     | 해당 없음                                                                    |

### 한 인스턴스 안에서 부하를 가르는 설계

derefr의 지적은 확장을 켜는 것과 한 인스턴스에
모두 얹는 것을 구분하라는 뜻으로 읽힌다.[^derefr]
Flogistix의 구성이 한 예다.
수집은 하이퍼테이블이 받고, 대시보드는 연속 집계가,
BI와 보고는 읽기 복제본이 맡아 운영 수집과 분석을 갈랐다.[^td-flogistix]
같은 Postgres라도 큐와 캐시와 시계열 수집처럼 성격이 다른 부하는
인스턴스나 복제본을 나눌 수 있고, 이렇게 해도 하나의
데이터 모델과 하나의 질의 언어라는 이점은 대체로 유지된다.

### 확장 하나하나가 새 의존성이다

확장은 편리하지만 각각이 유지보수와 버전의 제약을 가진다.
pg_textsearch는 셀프 호스팅 PostgreSQL 17과 18을 지원한다고
안내하고,[^td-bm25] pgmq는 Postgres 15에서 18을 지원하며,[^pgmq]
pgvectorscale의 README는 차세대 색인으로 옮겨 가는 움직임을 알린다.[^pgvs]
candiddevmike는 확장이 유지하기 번거롭고 특히 마이그레이션이 그렇다며
벡터 지원이 네이티브이길 바랐다.[^candiddevmike]
direwolf20은 Postgres의 거의 모든 것이 확장이어서 데이터 타입, 색인 종류,
연산자, 일반 테이블의 구현까지 그렇다고 짚었다.[^direwolf20]
글의 통합 논거가 설 자리는 이 확장들이 같은
서버와 같은 배포 파이프라인에 들어올 때다.

### 운영 부담의 논쟁

saisrirampur는 Citus Data 시절 전문가로 이루어진 큰 팀이
Postgres를 계속 튜닝하고 돌보는 것이 주업이던 고객을 많이 보았고, 설계되지 않은
부하를 감당하게 하는 데는 CAPEX와 OPEX가 든다고 했다.[^saisrirampur]
dalyons는 Postgres는 vacuum, reindex 같은 일로 계속 돌봐야 하는데
거대한 MySQL 클러스터는 거의 손이 안 들어서 인상적이었다고 했고,[^dalyons]
groundzeros2015는 전용 시스템의 기능이 Postgres에도 있지만 매뉴얼을 읽어야 하며
그 편이 상대적으로 위험이 낮다고 반박했다.[^groundzeros2015]
글의 운영 단순성 주장은 이 논쟁에서 어느 쪽 인력이 더 싸고
믿을 만한가의 문제로 바뀐다.

### SQLite라는 더 작은 선택

Lobste.rs의 diktomat는 한 걸음 더 나아가 필요한 기능이 없지 않은 한 SQLite로
시작하고 벽에 부딪히면 Postgres로 옮기라고 했다.[^diktomat]
k749gtnc9l3w는 SQLite의 컬럼 타입 때문에
이주 비용 함정이 있다고 덧붙였다.[^k749gtnc9l3w]
HN에서 nikisweeting은 SQLite로 운영 앱을 만들어 보았지만
여러 작성자가 쓰는 순간 복잡성이 폭발하고
쓰기가 대기해 database is locked 오류가 난다고 했고,[^nikisweeting]
crazygringo는 SQLite는 애플리케이션 데이터베이스용이고 Postgres는
클라이언트-서버용이라 힘이 아니라 구조의 문제라고 보았다.[^crazygringo]
글의 비교 대상이 다른 서버 데이터베이스에
한정되어 있어서 이 선택지는 논의에서 빠져 있다.

### GeekNews에서의 반응

GeekNews의 paruaa는 올바른 도구라는 말에 회사 규모, 유지보수,
비용이 모두 포함되는데 언제부터 특정 작업에 특화된 도구를
쓰라는 뜻으로 해석되었는지 모르겠다고 했다.[^paruaa]
hanje3765는 유지보수만 보면 이득이 되겠지만 채용된 인력과 도구, 앞으로
채용할 인력, 이 의견이 조직에 일으킬 갈등을 포함하면 좋은 의견인지 의문이 들며
조직 상황에 맞는 해법을 고르는 것이 좋다고 했다.[^hanje3765]
eriol72는 반대로 2026년에는 MySQL 사용을
중단하라는 글도 있다며 링크를 달았다.[^eriol72]
글의 주장이 기술 선택의 정답이 아니라 조직 조건을
포함한 판단 기준이라는 점이 한국어 반응에서도 반복되었다.

### 시험을 설계하는 방법

글이 권한 먼저 시험하고 결정하라는 말은 무엇을 어떻게 시험하느냐가 비어 있다.
위의 자료를 합치면 작업별 시험 기준을 세울 수 있다.

| 작업   | 시험할 것                                                                            |
| ------ | ------------------------------------------------------------------------------------ |
| 검색   | 실제 질의 묶음으로 BM25 순위 품질을 Elasticsearch와 눈으로 대조, 집계 요구 목록 확인 |
| 벡터   | 자기 데이터와 자기 차원으로 재현율과 p95 지연을 목표 재현율에서 측정                 |
| 캐시   | 캐시가 비워져도 되는지, 부하에서 Redis 대비 개선이 의미 있는지 벤치마크              |
| 큐     | 소비자 수를 늘렸을 때 락 경합과 가시성 시간 초과 동작                                |
| 시계열 | 압축률과 질의 시간을 실제 데이터로, 보존 정책 동작                                   |
| 가용성 | 장애 전환과 복구 절차를 실제로 한 번 실행                                            |

이 표는 이 문서가 도출한 시험 목록이며 글과 댓글이 제안한 것은 아니다.
simonw의 말처럼 개선이 의미 있는지를 숫자로 보는 것이 기준이다.[^simonw]

### 가져갈 것

이 글은 Postgres로 모든 것을 하라는 지침이 아니라 시험하기 전에
도구를 늘리지 말라는 경고로 읽을 때 가장 쓸모가 있다.
다만 글이 든 근거의 상당 부분은 TimescaleDB와
pgvectorscale이라는 특정 확장과 2024년의 비교, 자사 고객 사례에 있다.
따라서 이 글을 도입 근거로 쓸 때는 평범한 Postgres로 되는 것(JSONB,
SKIP LOCKED, PostGIS, UNLOGGED 캐시)과 특정 확장이 필요한 것(시계열 압축,
DiskANN, BM25)을 나누어 각각 자기 환경에서 시험해야 한다.
시험의 기준은 글의 표 마지막 열과 댓글이 짚은 한계(휘발성,
HA, 워크로드 간섭, 하이브리드 검색)를 합친 목록이다.

---

[^td-cheat]: Tiger Data, [Postgres Extensions Cheat Sheet: Replace 7 Databases With SQL](https://www.tigerdata.com/blog/postgres-extensions-cheat-sheet), 2026-05-02

[^td-bm25]: Tiger Data, [You Don't Need Elasticsearch: BM25 is Now in Postgres](https://www.tigerdata.com/blog/you-dont-need-elasticsearch-bm25-is-now-in-postgres), 2025-12-23

[^td-pinecone]: Tiger Data, [Pgvector vs. Pinecone: Vector Database Performance and Cost Comparison](https://www.tigerdata.com/blog/pgvector-vs-pinecone), 2024-06-11

[^td-influx]: Tiger Data, [What InfluxDB Got Wrong](https://www.tigerdata.com/blog/what-influxdb-got-wrong), 2023-10-05

[^td-plexigrid]: Tiger Data, [From 4 Databases to 1: How Plexigrid Replaced InfluxDB and Got 350x Faster Queries with Tiger Data](https://www.tigerdata.com/blog/from-4-databases-to-1-how-plexigrid-replaced-influxdb-got-350x-faster-queries-tiger-data), 2026-03-10

[^td-flogistix]: Tiger Data, [How Flogistix by Flowco Reduced Infrastructure Management Costs by 66% with Tiger Data](https://www.tigerdata.com/blog/how-flogistix-by-flowco-reduced-infrastructure-management-costs-by-66-with-tiger-data), 2025-12-04

[^td-latitude]: Tiger Data, [How Latitude Is Scaling Game-World Simulations](https://www.tigerdata.com/case-studies/latitude)

[^pgvs]: GitHub, [timescale/pgvectorscale](https://github.com/timescale/pgvectorscale)

[^pgmq]: GitHub, [pgmq/pgmq](https://github.com/pgmq/pgmq)

[^pg-createtable]: PostgreSQL Documentation, [CREATE TABLE](https://www.postgresql.org/docs/current/sql-createtable.html)

[^pg-select]: PostgreSQL Documentation, [SELECT](https://www.postgresql.org/docs/current/sql-select.html)

[^jepsen]: Jepsen, [PostgreSQL 12.3](https://jepsen.io/analyses/postgresql-12.3), 2020-06-12

[^throwaway81523]: <https://news.ycombinator.com/item?id=46906568>

[^sailfast]: <https://news.ycombinator.com/item?id=46906224>

[^mekoka]: <https://news.ycombinator.com/item?id=46907449>

[^samuelknight]: <https://news.ycombinator.com/item?id=46906172>

[^zzzeek]: <https://news.ycombinator.com/item?id=46906256>

[^antirez]: <https://news.ycombinator.com/item?id=46906005>

[^abtinf]: <https://news.ycombinator.com/item?id=46906391>

[^hmcfletch]: <https://news.ycombinator.com/item?id=46906575>

[^derefr]: <https://news.ycombinator.com/item?id=46906401>

[^quotemstr]: <https://news.ycombinator.com/item?id=46907155>

[^storus]: <https://news.ycombinator.com/item?id=46907163>

[^RevEng]: <https://news.ycombinator.com/item?id=46909084>

[^storus-reply]: <https://news.ycombinator.com/item?id=46909220>

[^lima]: <https://news.ycombinator.com/item?id=46907269>

[^riku_iki]: <https://news.ycombinator.com/item?id=46916937>

[^lima-reply]: <https://news.ycombinator.com/item?id=46923331>

[^eikenberry]: <https://news.ycombinator.com/item?id=46906698>

[^bluepuma77]: <https://news.ycombinator.com/item?id=46906717>

[^wink]: <https://lobste.rs/s/zqbq7k/it_s_2026_just_use_postgres#c_aphiqm>

[^tallytarik]: <https://news.ycombinator.com/item?id=46906264>

[^johnfn]: <https://news.ycombinator.com/item?id=46907670>

[^cheriot]: <https://news.ycombinator.com/item?id=46906727>

[^CharlieDigital]: <https://news.ycombinator.com/item?id=46907226>

[^mauritsd]: <https://news.ycombinator.com/item?id=46906177>

[^simonw]: <https://news.ycombinator.com/item?id=46906344>

[^PunchyHamster]: <https://news.ycombinator.com/item?id=46906669>

[^candiddevmike]: <https://news.ycombinator.com/item?id=46907266>

[^direwolf20]: <https://news.ycombinator.com/item?id=46908284>

[^saisrirampur]: <https://news.ycombinator.com/item?id=46906503>

[^dalyons]: <https://news.ycombinator.com/item?id=46907818>

[^groundzeros2015]: <https://news.ycombinator.com/item?id=46906800>

[^diktomat]: <https://lobste.rs/s/zqbq7k/it_s_2026_just_use_postgres#c_xpmswj>

[^k749gtnc9l3w]: <https://lobste.rs/s/zqbq7k/it_s_2026_just_use_postgres#c_dvkh1t>

[^nikisweeting]: <https://news.ycombinator.com/item?id=46907877>

[^crazygringo]: <https://news.ycombinator.com/item?id=46907683>

[^paruaa]: <https://news.hada.io/topic?id=26388#cid50676>

[^hanje3765]: <https://news.hada.io/topic?id=26388#cid50605>

[^eriol72]: <https://news.hada.io/topic?id=26388#cid50666>
