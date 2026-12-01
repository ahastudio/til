# Polars: DataFrame 엔진과 Nanook 플랫폼

<https://pola.rs/>

HN 토론: <https://news.ycombinator.com/item?id=38920043> (981점, 386개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=49977177> (472점, 107개 댓글)

GN 토론: <https://news.hada.io/topic?id=12768>

## 소개

Polars는 Python과 Rust와 SQL에서 쓰는 오픈소스 DataFrame 엔진이고, 사이트는 이를
하나의 프레임워크로 노트북의 수백만 행에서 클러스터의 운영 작업까지 같은 쿼리로
다룬다고 소개한다.
메타 설명은 가장 빠른 오픈소스 DataFrame 라이브러리이자 같은 쿼리를 노트북에서
클라우드로 옮기는 프레임워크라고 적는다.
제품은 둘로 나뉜다.
하나는 MIT 라이선스로 영원히 무료라고 밝히는 Polars 오픈소스 엔진이고, 다른
하나는 같은 코드를 관리형 인프라에서 규모를 키워 돌리는 계산 플랫폼 Polars
Nanook이다.

저장소는 2020년 5월 13일에 만들어졌고 MIT 라이선스이며 별은 4만 개를
넘는다.[^pola-repo]
사이트는 다운로드 9억 5천만 건 이상, GitHub 별 4만 개 이상, 커뮤니티 구성원 5천
명 이상을 내세우고, Just Eat Takeaway와 NVIDIA와 Apple과 Zalando와 G-Research의
사용자 추천사를 싣는다.
추천사는 사이트가 고른 것이다.

## 구성

### 제품과 요금

| 구성              | 설명                                                                            |
| ----------------- | ------------------------------------------------------------------------------- |
| Polars 오픈소스   | 단일 머신에서 Python과 SQL로 쓰는 엔진, MIT, 사용 한도 없음                     |
| Polars Nanook     | 같은 코드를 관리형 인프라에서 온디맨드와 배치와 에이전트 작업으로 돌리는 플랫폼 |
| 온프레미스        | 엔진을 사용자 네트워크 안에서 실행, 에어갭 배포는 Enterprise 요금제             |
| 엔터프라이즈 지원 | 지정된 엔지니어와 응답 시간과 SLA                                               |

Nanook 요금은 사용자 수가 아니라 계산량 기준이고 초 단위로
청구한다.[^pola-pricing]
Developer는 무료이며 월 2,000 vCPU-시간이 포함되고 한도를 넘으면 쓰지 못하게
막아 뜻하지 않은 청구를 막으며, 원하면 vCPU-시간당 0.05달러로 종량제를
켠다.[^pola-pricing]
Team은 월 200달러에 5,000 vCPU-시간(250달러어치)이 포함되고 이후 vCPU-시간당
0.05달러이며, 워크스페이스 3개와 동시 클러스터 무제한이 들어
있다.[^pola-pricing]
Enterprise는 맞춤 가격에 에어갭 배포와 전용 Slack 또는 Teams 채널과 SLA를
포함한다.[^pola-pricing]
분산 엔진과 통합 API는 모든 요금제에 들어 있고 코어와 노드 수에 한도가 없다고
한다.[^pola-pricing]

### 같은 쿼리를 두 언어로

사이트의 예시는 Iceberg 테이블을 `pl.scan_iceberg`로 읽어 연도로 거르고 고객
테이블과 조인한 뒤 지역별로 매출을 합하고 정렬하는 쿼리를 Python 판과 SQL 판으로
나란히 보여 준다.
사이트는 SQL을 쓰든 DataFrame을 쓰든 같은 엔진이 돌아 성능이 같다고 하며,
pandas와 Spark와 SQL을 아는 사람에게는 처음부터 익숙하다고 한다.
통합 항목은 데이터베이스, 클라우드 저장소, 데이터 형식, 카탈로그, IPC를 든다.
AI 항목에서는 구조화된 코드가 AI가 읽고 쓰기 가장 좋은 형태라서 에이전트
작업에서 이점이 커진다고 주장한다.

### Polars Cloud에서 Nanook으로

2026년 11월 5일 발표 글은 Polars Cloud가 Nanook으로 이름이 바뀌었다고
알린다.[^pola-nanook]
이유는 고객이 자기 환경에서 돌릴 수 있느냐고 자주 물었고, 온프레미스를 지원하며
쿼리 최적화와 프로파일링이 더해져 계산 너머로 커진 제품에 클라우드라는 이름이
맞지 않게 되었다는 것이다.[^pola-nanook]
패키지는 `pip install polars-nanook`과 `import polars_nanook as pn`으로 바뀌고,
옛 `polars_cloud`는 6개월 동안 `FutureWarning`과 함께 동작한다.[^pola-nanook]
같은 날의 릴리스는 Polars 2.0부터 SQL을 DataFrame API와 같은 급으로 지원하며
Nanook에서는 `SQLContext`에 `remote`를 붙여 실행하는 것, `group_by_dynamic`과
`asof_joins`와 `rolling_agg`처럼 분산하기 어려운 연산까지 API 대부분을 분산
알고리즘으로 내린 것, 메모리 부족에 강한 out-of-core를 기본 탑재한 것을
든다.[^pola-nanook]
예고된 것은 Iceberg 카탈로그, 1초 만에 계산 인스턴스를 얻는 웜 컴퓨트(현재 EC2
부팅은 약 45초), 모든 기능을 하나의 MCP로 여는 에이전트 접근이다.[^pola-nanook]

## 성능

### 단일 머신

Polars 2.0과 DuckDB 2.0과 DataFusion 54를 같은 AWS 머신(16 vCPU, 32GB)에서 돌린
결과다.[^pola-bench]
PDS-H는 TPC-H에서, PDS-DS는 TPC-DS에서 파생한 Polars의 공개 벤치마크이고, 쿼리를
원본 SQL에 맞게 다시 쓰고 실행 스크립트를 바꿨기 때문에 TPC 이름을 쓸 수 없고
공식 감사 결과와 비교할 수 없다고 밝힌다.[^pola-bench]

| 작업                     | Polars 2.0 | DuckDB 2.0 | DataFusion 54 |
| ------------------------ | ---------- | ---------- | ------------- |
| PDS-H 10GB (22개 쿼리)   | 3.22초     | 4.27초     | 7.41초        |
| PDS-H 100GB (21개 쿼리)  | 34.63초    | 42.12초    | 78.04초       |
| PDS-DS 100GB (97개 쿼리) | 85.83초    | 98.59초    | 198.48초      |

100GB의 PDS-H는 DataFusion이 메모리 부족으로 못 푼 Q18을, PDS-DS는 시간 초과한
Q67과 Q72를 모든 엔진에서 뺐다.[^pola-bench]
다음으로 빠른 엔진 대비 배수는 PDS-H 10GB에서 1.33배, 100GB에서 1.22배이고
PDS-DS 100GB에서 DuckDB 대비 1.15배다.[^pola-bench]
192 vCPU 머신에서는 PDS-H 100GB에서 1.77배이고, 16에서 192 vCPU로 키우면
Polars가 PDS-H에서 3.8배, PDS-DS에서 2.2배 빨라진다고 한다.[^pola-bench]

### 분산

1TB의 PDS-H를 AWS m8i.xlarge 32대에서 Polars Nanook 0.13, PySpark 4.0.1, Trino
484, Databricks로 돌렸다.[^pola-bench]
네 엔진이 모두 끝낸 19개 쿼리에서 Nanook이 149.61초, Databricks가 203.84초,
Trino가 564.28초, PySpark가 820.36초였고, Nanook은 PySpark의 5.48배, Trino의
3.77배, Databricks의 1.36배라고 한다.[^pola-bench]
Trino가 메모리 부족을 낸 Q8과 Q9와 Q21은 모든 엔진에서 뺐다.[^pola-bench]

### 측정 방법

10GB와 100GB에서는 모든 쿼리를 워밍업된 머신에서 쿼리마다 별도 프로세스와 60초
제한으로 다섯 번 돌려 가장 빠른 값을 쓴다.[^pola-bench]
1TB에서는 PySpark와 Trino와 Nanook이 세 번 중 가장 빠른 값이고 Databricks는 한
번의 실행값이다.[^pola-bench]
데이터 생성 설정과 쿼리와 실행 스크립트는 공개되어 있다.
pandas는 10GB 이상에서 대부분의 쿼리를 돌리지 못해 차트에서 뺐다고
한다.[^pola-bench]

## 분석

### 하나의 쿼리를 노트북에서 클러스터까지

중심 약속은 쿼리를 한 번 쓰면 내 머신에서 돌리든 클러스터나 GPU에서 그대로
돌리든 바뀌지 않는다는 것이다.
이 구조에서 오픈소스 엔진은 입구이고 Nanook은 데이터가 한 머신을 넘을 때 같은
코드를 맡는 상품이다.
요금표도 이 흐름을 따라 무료 한도를 두고 계산량에 따라 종량제로 넘어가게 짜여
있다.
Nanook 발표 글이 밝힌 동기가 고객이 대규모 쿼리에서 PySpark나 직접 만든 분할
구조로 돌아갔다는 것이어서, 목표 시장은 단일 머신의 한계를 넘는
작업이다.[^pola-nanook]

### 쿼리 플래너가 있는 DataFrame

Polars를 쓰는 사람들이 드는 이점은 속도만이 아니라 데이터베이스 같은 쿼리
플래너를 스크립트에서 얻는다는 점이다.
HN의 sureglymop은 노트북과 스크립트에서 DB가 주는 좋은 쿼리 플래너를 얻는 것
같다고 썼다.[^sureglymop]
hnd9q09qk4는 즉시 실행과 지연 실행 사이의 오래된 함정, 곧 루프 안의 `collect()`
하나가 쿼리 계획을 망치는 문제가 2.0에서 정리되었는지가 가장 궁금하다고
했다.[^hnd9q09qk4]
2024년 스레드에서 recursive4는 17억 행 DataFrame의 `groupby().size()`가 16GB
M1에서 pandas로는 메모리를 넘었지만 Polars의 지연 DataFrame과 스트리밍으로는
문제없이 처리되었다고 적었다.[^recursive4]

### 벤치마크의 설계

벤치마크는 Polars 자신이 파생한 PDS-H와 PDS-DS로 정했고 비교 대상의 선택, 제외
규칙, 최고 기록 채택이 모두 Polars 쪽의 설계다.
메모리 부족이나 시간 초과가 난 쿼리를 모든 엔진에서 빼는 규칙은 엔진들이 같은
일을 하게 하려는 선택이라고 사이트는 설명한다.
공개된 쿼리와 스크립트로 직접 재현할 수 있다는 점이 이 설계의 신뢰 근거다.

## 비평

### 자체 벤치마크가 말해 주는 범위

HN의 popularonion은 TPC 벤치마크를 다뤄 본 경험에서, 이런 글을 데이터베이스 A가
B보다 몇 퍼센트 빠르다는 뜻으로 읽지 말고 개발팀이 성능 개선에 집중해 작업했고
특정 부하가 이전 릴리스보다 나아졌을 것이라는 뜻으로 읽으라고
조언했다.[^popularonion]
jdefting은 벤치마크에 메모리 사용량이 있었으면 좋겠다며 DuckDB에 비해 Polars의
메모리 사용이 많았던 경험을 적었고,[^jdefting] 작성자 측 orlp는 질의별 최대
메모리가 `polars-2.0-benchmark` 저장소의 원시 데이터에 있다고 답했다.[^orlp]
niltecedu는 자신들의 작업에서는 DataFusion이 Polars와 번갈아 앞서고 DuckDB가
훨씬 느려 사이트의 DataFusion 결과가 의외라고 썼다.[^niltecedu]
SukadarBukadar는 아주 큰 데이터셋에서는 DuckDB의 성능이 Polars와 비슷하다고
보았다.[^SukadarBukadar]
사이트의 수치는 16 vCPU에서 PDS 쿼리를 돌린 것이고, 실제 작업의 형태와 메모리
한도에 따라 순위가 달라질 수 있다는 의견들이다.

### 분산 비교의 조건

1TB 비교에서 Databricks는 한 번의 실행값이고 Polars Nanook과 PySpark와 Trino는
세 번 중 최고값이다.
Nanook 0.13의 1.36배 우위는 이 비대칭 위에 있고, 네 엔진이 모두 끝낸 19개 쿼리에
한정된다.
사이트가 직접 적었듯 Trino는 22개 중 3개를 메모리 부족으로 끝내지 못했다.

### pandas를 대체하는 범위

2.0 스레드에서 esco2292는 Polars가 사례의 99.9%에서 pandas의 완전한 대체이고
예외는 geopandas에 해당하는 geopolars가 아직 개발 중인 지리 공간 데이터라고
했다.[^esco2292]
bmitc는 나노초 해상도 타임스탬프를 읽어도 같은 해상도로 다시 내보낼 방법이
없다고 지적했고,[^bmitc] gremlinunderway는 여러 열과 고정 문자열을 엮어 새 열을
만드는 문자열 이어 붙이기가 pandas보다 번거롭다고 했다.[^gremlinunderway]
kaathewise는 큰 배치의 Arrow IPC 파일을 점진적으로 읽다 메모리 부족을 만났고
`POLARS_MAX_THREADS=1`로 고쳤는데 그 작업에서는 성능도 오히려 좋아졌다고
적었다.[^kaathewise]
2024년 스레드에서는 ImageXav가 Polars를 쓰면 scikit-learn 같은 과학 계산
생태계의 다른 패키지가 깨지는 일이 잦다고 했고,[^ImageXav] kelseyfrog는 팀이
평가해 보니 수십 개 프로젝트에서 pandas를 바꾸는 부담에 비해 이득이 크지 않아
성능이 중요한 구간에만 쓰겠다고 했으며,[^kelseyfrog] frogamel은 표준 연산의
버그와 pandas와의 불안정한 상호 운용 때문에 이전을 접었다고 했다.[^frogamel]
이 세 보고는 2024년의 것이고 그 사이 2.0이 나왔으므로, 같은 문제가 지금도 남아
있는지는 사용자가 자기 코드로 판단해야 한다.

### 상업화에 대한 오랜 걱정

2024년 스레드에서 rvz는 Polars가 투자를 받은 회사의 오픈소스이므로 언젠가 소스
공개 라이선스로 바꿀 것이라고 우려했다.[^rvz]
현재 사이트는 오픈소스 엔진이 영원히 무료이고 MIT라고 밝히며 상업 상품은 별도의
Nanook이다.
우려의 근거는 사이트가 아니라 회사 구조에 있으므로, 이 약속의 강도는 문구가
아니라 앞으로의 이력으로 가늠된다.

### 추천사의 선택

사이트의 추천사는 짧은 호평이고 실제 도입의 근거인 작업 크기나 이전 비용은
말하지 않는다.
이는 마케팅 페이지의 성격이며 판단 근거로는 벤치마크와 사용자 보고를 따로 봐야
한다.

## 인사이트

### 어떤 도구를 먼저 고를까

HN 스레드의 의견을 겹쳐 보면 선택은 데이터 크기와 생태계로 갈린다.
데이터가 한 머신에 들어가고 파이프라인형 변환이 많으면 Polars, 질의가 SQL로
자연스럽게 풀리면 DuckDB, 지리 공간과 scikit-learn 같은 기존 도구 연동이
중심이면 pandas가 남는다는 의견들이다.
wenc는 DuckDB 결과를 `.pl()`로 Polars에 제로 카피로 넘기는 조합이 `.df()`보다
훨씬 빠르다고 적어, 두 도구를 함께 쓰는 방식도 보여 준다.[^wenc]
0cf8612b2e1e는 pandas와 Polars와 modin 등 여러 DataFrame을 같은 코드로 다루게 해
주는 narwhals 라이브러리를 소개했다.[^0cf8612b2e1e]
이는 이 문서가 스레드 의견을 겹쳐 도출한 선택 기준이며 사이트가 제안한 것은
아니다.

### 도입 전 시험

사이트의 수치를 그대로 믿기보다 내 쿼리 하나로 같은 시험을 해 보는 순서가
안전하다.
공개된 PDS 스크립트를 내 기기 크기로 돌려 보고, 메모리 사용량과 실패하는 쿼리를
함께 기록한다.
기존 pandas 코드는 지리 공간, 나노초 타임스탬프, 문자열 조합, scikit-learn 연동
같은 지점을 먼저 옮겨 본다.
분산이 필요하다면 Nanook을 써 보기 전에 Spark나 Databricks의 같은 쿼리와 비용을
내 데이터 크기에서 비교한다.

### 도입을 접을 조건

핵심 의존 패키지가 pandas의 DataFrame만 받는 경우, 지리 공간 처리가 중심인 경우,
한 번의 변환 시간이 문제가 아니라 코드 이전 비용이 지배적인 경우에는 이득이
작다.
반대로 한 머신의 메모리를 넘는 groupby나 조인으로 pandas가 실패하는 작업이라면
Polars의 지연 실행과 스트리밍이 곧바로 이득이 되는 사례가 스레드에 반복해서
나온다.

---

[^pola-repo]: GitHub, [pola-rs/polars](https://github.com/pola-rs/polars)

[^pola-pricing]: Polars, [Polars Nanook pricing](https://pola.rs/pricing/)

[^pola-bench]: Polars, [Benchmarks](https://pola.rs/benchmarks/)

[^pola-nanook]: Polars, [Polars Cloud becomes Polars Nanook](https://pola.rs/posts/polars-cloud-becomes-polars-nanook/), 2026-11-05

[^sureglymop]: <https://news.ycombinator.com/item?id=49981870>

[^hnd9q09qk4]: <https://news.ycombinator.com/item?id=49977773>

[^recursive4]: <https://news.ycombinator.com/item?id=38921102>

[^popularonion]: <https://news.ycombinator.com/item?id=49981555>

[^jdefting]: <https://news.ycombinator.com/item?id=49981657>

[^orlp]: <https://news.ycombinator.com/item?id=49981747>

[^niltecedu]: <https://news.ycombinator.com/item?id=49979432>

[^SukadarBukadar]: <https://news.ycombinator.com/item?id=49984239>

[^esco2292]: <https://news.ycombinator.com/item?id=49978330>

[^bmitc]: <https://news.ycombinator.com/item?id=49979508>

[^gremlinunderway]: <https://news.ycombinator.com/item?id=49983174>

[^kaathewise]: <https://news.ycombinator.com/item?id=49981783>

[^ImageXav]: <https://news.ycombinator.com/item?id=38923385>

[^kelseyfrog]: <https://news.ycombinator.com/item?id=38920264>

[^frogamel]: <https://news.ycombinator.com/item?id=38921826>

[^rvz]: <https://news.ycombinator.com/item?id=38920498>

[^wenc]: <https://news.ycombinator.com/item?id=38920360>

[^0cf8612b2e1e]: <https://news.ycombinator.com/item?id=49981606>
