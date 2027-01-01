# AmberBeak 데이터베이스 클라이언트

<https://github.com/chainofdive/AmberBeak>

Show GN: [AmberBeak - Rust GPUI로 만든 가벼운 DB 클라이언트](https://news.hada.io/topic?id=39980)

## 소개

AmberBeak는 PostgreSQL, MySQL,
SQLite, 단독 Redis를 다루는 무료 desktop 클라이언트다.
Rust와 GPUI로 만든 [dbui](https://github.com/JosueRhea/dbui)를
fork했고, license는 MIT다.
별도의 프로젝트 사이트는 없고 GitHub 저장소가 안내와 배포를 맡는다.

개발자는 DataGrip이 너무 무겁고
TablePlus를 다시 결제하기 부담스러워 만들었다고 소개한다.
배포판은 Apple Silicon의 macOS 12 이상용이며 개발 preview 단계다.

## 주요 기능

| 항목        | dbui 0.6.0에서 달라진 점                                 |
| ----------- | -------------------------------------------------------- |
| 지원 대상   | 단독 Redis browser 추가                                  |
| 이전        | DataGrip, DBeaver, Sequel Ace 설정 가져오기 추가         |
| AWS         | RDS와 Aurora IAM, SSO login, TLS hostname 검증 추가      |
| 편집        | 갱신이나 삭제 전에 충돌하는 변경 확인                    |
| 운영 환경   | Production 연결은 SQL 기록 자동 저장과 외부 보조 기능 끔 |
| 설정 자동화 | CLI와 선택적인 metadata 전용 MCP server                  |

가져온 연결은 읽기 전용으로 시작한다.

## 성능 수치

저장소의 0.5.5 측정 문서는 M1 Pro 16GB에서 얻은 값을 싣는다.

- 서명된 앱에서 SQLite 주문 table을 열었을 때 메모리 중앙값 68.3MiB
- tab 10개에 10만 cell을 유지할 때 약 100MiB
- 열린 tab 전환 중앙값 약 10ms
- CPU 여유가 거의 없던 회차에는 500번 중 25번이 50ms 초과

문서는 한 대의 개발용 Mac에서 다른 작업과 함께 잰 값이라고
밝히며, 원자료와 재현 방법을 함께 둔다.[^perf]

## 분석

### fork가 채운 빈틈

핵심 화면은 원본을 살리고 연결 이전, 인증, 운영 환경 보호를 더했다.
새 도구를 써 보는 데 드는 비용은 대개 연결을 다시 만드는 일인데,
기존 도구의 설정을 가져오는 기능이 그 부분을 겨냥한다.

### agent를 고려한 설정

CLI로 설정할 수 있어 코딩 에이전트에게 설치와 이전을 맡길 수 있다.
연결을 읽기 전용으로 가져오는 기본값은 이때의 사고 범위를 줄인다.

## 비평

### 수치의 범위

측정은 로컬 DB와 한 기기에 한정되고, 다른 클라이언트와 비교하지 않는다.
가볍다는 주장은 DataGrip 같은 도구를 같은 조건에서 잰 값이 있어야 선다.

### 초기 단계의 위험

preview 단계의 데이터베이스 클라이언트를 운영 DB에 바로 연결하는 것은 위험하다.
README도 먼저 버려도 되는 database로 시험하라고 권한다.
지원 platform이 좁고 Redis cluster와 Sentinel은 지원하지 않는다.

## 인사이트

### 도입 전 점검 순서

읽기 전용 계정으로 연결하고, Production 표시를 켠 뒤,
평소 쓰는 type과 큰 값이 있는 table을 열어 보는 편이 좋다.
측정 문서도 큰 JSON이나 BLOB에서는 결과가 다를 수 있다고 적는다.
[^perf]

---

[^perf]: chainofdive, [AmberBeak 0.5.5 성능 측정](https://github.com/chainofdive/AmberBeak/blob/main/docs/PERFORMANCE.ko.md), 2026-12-30
