# VersityGW: 파일시스템용 S3 게이트웨이

<https://www.versity.com/products/versitygw/>

<https://github.com/versity/versitygw>

HN 토론: <https://news.ycombinator.com/item?id=45673212> (2점, 0개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50042077> (1점, 1개 댓글)

## 소개

VersityGW(Versity S3 Gateway)는 S3 API 요청을
받아 뒤쪽 저장소의 동작으로 바꿔 주는 S3 서버다.
Versity Software가 Go로 만들었고 Apache 2.0 라이선스로 공개한다.
저장소 설명은 이 프로젝트를 파일시스템 위에 얹는, 배포는 간단하지만
기능이 풍부한 S3 object storage 서버라고 소개한다.
저장소의 2026년 12월 6일 기준 지표는 별 3,204개, 포크 347개, 열린 이슈 146개다.
최신 릴리스는 2026년 11월 6일의 v1.11.0이고, 프로젝트는 2023년 5월에 시작되었다.

프로젝트 사이트는 Versity 제품 페이지다.
사이트는 이 게이트웨이를 파일 기반 저장소와 S3 object 인터페이스에
의존하는 애플리케이션 사이의 다리라고 설명한다.
애플리케이션이 put과 get 같은 익숙한 S3 연산으로
파일 저장소를 쓰게 하는 것이 목적이라고 한다.
사이트는 Los Alamos National Laboratory와
Pawsey Supercomputing Research Centre를 협력 기관으로 든다.

### 동작 구조

README는 게이트웨이가 요청을 뒤쪽 backend의 동등한 연산으로 옮긴다고 설명한다.
지원하는 backend는 일반 POSIX 파일 저장소,
Versity의 오픈소스 파일시스템 ScoutFS, Azure Blob Storage, 다른 S3 서버다.
게이트웨이는 완전한 stateless 구조여서 여러 인스턴스를 클러스터로 띄울 수 있고,
어느 요청이든 어느 인스턴스가 처리해도 된다고 한다.
로드 밸런서로 요청을 나누어 처리량을 늘리는 배치를 제안한다.

HTTP 서버와 라우팅은 Fiber 웹 프레임워크로 만들었고,
S3 호환성은 가능한 곳에서 공식 aws-sdk-go-v2를 활용해 확보했다고 한다.
사이트는 Fiber가 gorilla/mux 같은 예전 프레임워크보다 빠르다고 주장한다.
사이트의 backend 목록은 POSIX와 ScoutFS까지만 적혀 있어서,
README가 말하는 Azure Blob Storage와 S3 backend보다 범위가 좁다.

### 실행 방법

README의 POSIX backend 예시는 디렉터리 두 개를 만든 뒤 한 줄로 서버를 띄운다.
루트 계정의 키는 환경 변수 `ROOT_ACCESS_KEY`와 `ROOT_SECRET_KEY`로 주고,
`--iam-dir` 옵션이 시험용 JSON 파일 기반 계정을 켠다.
`/tmp/vers`는 이전 버전의 객체를 보관하는 디렉터리다.

```bash
mkdir /tmp/vgw /tmp/vers
ROOT_ACCESS_KEY="testuser" ROOT_SECRET_KEY="secret" ./versitygw \
  --port :10000 --iam-dir /tmp/vgw posix --versioning-dir /tmp/vers /tmp/vgw
```

Quickstart 위키는 같은 구성에 `--webui :8080`을 붙여 웹 UI를 켜고,
AWS CLI에 `--endpoint-url`로 게이트웨이 주소를 주어 bucket을 만들고
파일을 올리는 예를 보여 준다.[^quickstart]
Quickstart는 정책, 역할, 액세스 키 관리, OIDC 연동이 필요하면
`--iam-dir` 대신 독립 IAM 서비스를 실행하라고 안내한다.[^quickstart]
배포 방식으로는 Linux, macOS, BSD, Windows용 amd64와 arm64 바이너리,
Docker 이미지 `versity/versitygw`, Helm 차트를 내놓는다.

### 주요 기능

README는 기능을 사용 사례 목록과 섹션으로 나누어 소개한다.

| 기능            | 저장소의 설명                                                             |
| --------------- | ------------------------------------------------------------------------- |
| POSIX 공통 접근 | `posix` backend에서는 같은 파일을 파일 경로와 S3 양쪽으로 읽고 쓸 수 있다 |
| S3 프록시       | 다른 S3 저장소로 요청을 전달한다                                          |
| WebGUI          | 선택 사항인 관리·탐색 웹 화면이다                                         |
| S3 RDMA         | RDMA로 커널 네트워크 스택을 건너뛰어 처리량을 높이고 지연을 줄인다        |
| 정적 웹사이트   | bucket을 인덱스 문서, 오류 페이지, 라우팅 규칙이 있는 사이트로 서비스한다 |

`vgwrdma`는 NVIDIA의 cuObject(GPUDirect Storage for Objects) 프로토콜로
가속하는 S3 API를 내놓는 VersityGW 기반 서비스라고 README는 설명한다.
정적 웹사이트 기능은 `--website :8090 --website-domain example.com`으로 별도
엔드포인트를 열고, 도메인을 생략하면 호스트 이름 전체를 bucket 이름으로 쓴다.

### 테스트 체계

README는 이 프로젝트를 검증이 끝나 운영에 쓸 수 있다고
소개하면서, 모든 풀 리퀘스트가 테스트 모음을 통과해야 하고 코드 리뷰에는
사람이 최소 한 명 참여하며 LLM은 리뷰를 보조할 뿐 단독 결정자가 아니라고 밝힌다.
Testing 위키는 테스트 층을 Go 단위 테스트, `versitygw test`로 실행하는
내장 통합 클라이언트, AWS CLI·s3cmd·mc와 REST 호출을 쓰는 BATS 시스템 테스트,
Compose 기반 특수 모음, 정적·보안 검사로 나눈다.[^testing]
CI는 race 검출을 켠 Go 테스트를 돌리고 Linux, macOS,
FreeBSD, Windows와 amd64, arm64를 포괄한다고 한다.

### 최근 릴리스

v1.11.0의 변경 내역에는 독립 IAM 백엔드용 게이트웨이 측 캐시,
WebUI 탐색기의 bucket 크기 계산과 아카이브 객체 복원,
ListBuckets 가시 범위 옵션, Azure bucket 설정을 담는 메타 컨테이너가 들어 있다.
ScoutFS의 Glacier 오프라인 상태 확인 순서와
If-Modified-Since 비교 단위를 고친 항목도 있다.[^release]

## 분석

### 파일을 그대로 두는 S3 계층

VersityGW의 위치는 object storage를 새로 만드는 쪽이
아니라 이미 있는 파일 위에 S3 입구를 다는 쪽이다.
`posix` backend에서는 같은 데이터를 파일로도,
S3 객체로도 읽을 수 있다는 점이 README가 내세우는 핵심 사용 사례다.
저장소를 갈아엎지 않고 S3에 의존하는 애플리케이션을 붙일 수 있으므로,
기존 NAS나 병렬 파일시스템에 쌓인 데이터를 가진 조직에 맞는 구조다.

HN에서 mikeocool은 Garage, SeaweedFS, RustFS 같은 다른 자체 호스팅 S3 대안은
파일을 독자 형식 안에 숨기려 하는데, 파일시스템 앞에 S3 서버를 두는
해법을 찾다가 이 프로젝트를 만났다고 적었다.[^mikeocool]
이 설명은 프로젝트의 차별점이 성능보다 저장 형식의
개방성에 있다는 읽기를 뒷받침한다.

### 상태를 가지지 않는 구조의 의미

게이트웨이가 stateless라는 주장은 확장 방식을 단순하게 만든다.
요청을 어느 인스턴스가 받아도 같은 결과가 나와야 하므로,
로드 밸런서 뒤에 인스턴스를 늘리면 처리량이 늘어난다.
대신 상태는 모두 backend와 IAM 저장소로 밀려난다.
README가 `--iam-dir`을 시험용 계정 저장소로 소개하고,
v1.11.0이 독립 IAM 서비스와 그 앞의 캐시를 추가한 것은 이 밀려난 상태를
어디에 둘지가 운영에서 실제 쟁점이라는 신호다.

### 고성능 환경으로의 확장

S3 RDMA와 NVIDIA cuObject 기반 `vgwrdma`, 그리고 Los Alamos와 Pawsey 같은 연구
기관 협력은 이 프로젝트가 HPC와 데이터 집약 작업을 겨냥한다는 점을 보여 준다.
이런 환경에서는 S3가 새로 만드는 데이터의 저장 방식이라기보다 이미 파일로
관리되는 대규모 데이터를 외부 도구와 연결하는 공통 인터페이스 역할을 한다.
Versity의 상용 제품 ScoutAM과 함께 쓰면 파일과
object 워크로드를 모두 지원한다는 사이트의 설명도 같은 맥락이다.

## 비평

### 운영 준비 주장의 근거가 자기 서술이다

README는 이 프로젝트가 검증을 마쳐 운영에 바로 쓸 수 있다고
말하지만, 근거로 드는 것은 테스트 모음의 구성과 리뷰 절차다.
테스트 층이 다양하다는 사실은 안정성을 뒷받침하지만, 실제 운영 규모,
장애 사례, S3 호환성의 범위를 측정한 결과는 제시되지 않는다.
호환성 범위는 `full-flow` 테스트 그룹의 항목 목록으로만 드러나서,
어떤 S3 기능이 지원되고 어떤 기능이 지원되지 않는지는 표로 정리되어 있지 않다.

### 성능 주장에 수치가 없다

사이트는 Fiber가 gorilla/mux보다 빨라 처리와 응답이 빨라진다고
주장하지만, 처리량이나 지연 시간의 측정값은 싣지 않는다.
S3 RDMA도 높은 처리량과 낮은 지연을 내세울 뿐 비교 대상과 조건이 없다.
고성능을 핵심 가치로 삼는 프로젝트이므로,
이 부분은 도입을 검토하는 쪽이 직접 재야 한다.

### 사이트와 저장소의 정보가 어긋난다

사이트는 지원 backend를 POSIX와 ScoutFS로 적고,
README는 Azure Blob Storage와 다른 S3 서버까지 포함한다.
사이트는 상용 ScoutAM과의 결합을 앞세우고,
README는 기업 지원은 Versity Sales에 문의하라고 안내한다.
두 곳의 서술이 다르므로, 독자는 어느 쪽을 기준으로 삼을지 스스로 정해야 한다.

## 인사이트

### S3는 저장소가 아니라 접속 규격이 되었다

AWS가 정의한 S3 API는 이제 구현체와 분리된 접속 규격처럼 쓰인다.
VersityGW는 이 규격을 파일시스템과 Azure Blob 위에 올리고,
다른 프로젝트들은 독자 형식의 object 저장소 위에 올린다.
애플리케이션은 S3만 알면 되므로, 저장소를 고르는 기준은
API 호환성이 아니라 데이터가 어떤 형태로 남는가로 옮겨 간다.
파일로 남는 방식은 S3 계층을 걷어 내도 데이터가
그대로 남는다는 점에서 이탈 비용이 낮다.

### 이중 접근은 일관성 문제를 불러온다

같은 데이터를 파일 경로와 S3로 동시에 접근하게 하면
편리하지만, 두 인터페이스의 의미가 다른 곳에서 충돌한다.
S3는 객체 단위의 원자적 교체를 가정하고,
POSIX는 파일 일부 수정과 디렉터리 구조를 허용한다.
`posix` 테스트 그룹이 객체 이름, 디렉터리 객체, 동시성,
버전 관리 비활성 동작을 따로 다루는 것은 이 경계가 구현의 큰 부분이라는 뜻이다.
이중 접근을 도입하는 조직은 파일 쪽 도구가 객체 이름 규칙이나
versioning 디렉터리를 건드리지 않도록 운영 규칙을 정해야 한다.

### 운영의 무게는 인증 계층으로 이동한다

데이터 경로가 단순해질수록 운영의
어려움은 누가 어떤 bucket에 접근하는가로 이동한다.
README가 단순한 JSON 파일 계정, 독립 IAM 서비스,
정책과 OIDC 연동을 함께 소개하는 것은 작은 시험 환경에서 조직 단위 배포로
넘어갈 때 이 계층을 바꿔야 한다는 것을 보여 준다.
도입을 검토하는 팀은 처음부터 어떤 IAM 방식으로 갈지 정해 두는 편이
나중에 계정 저장소를 옮기는 비용을 줄인다.

---

[^quickstart]: GitHub Wiki, [Quickstart](https://github.com/versity/versitygw/wiki/Quickstart)

[^testing]: GitHub Wiki, [Testing](https://github.com/versity/versitygw/wiki/Testing)

[^release]: GitHub, [Release v1.11.0](https://github.com/versity/versitygw/releases/tag/v1.11.0), 2026-11-06

[^mikeocool]: <https://news.ycombinator.com/item?id=50042182>
