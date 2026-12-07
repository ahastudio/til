# Laravel Rust 공개

<https://laravel.com/rust>

HN 토론: <https://news.ycombinator.com/item?id=50718151> (125점, 24개 댓글)

GN 토론: <https://news.hada.io/topic?id=38289>

## 목차

- [소개](#소개)
- [출시 배경과 상태](#출시-배경과-상태)
  - [두 달 만에 만든 프레임워크](#두-달-만에-만든-프레임워크)
  - [PHP는 유지된다](#php는-유지된다)
  - [베타와 안정화 계획](#베타와-안정화-계획)
- [설치와 시작](#설치와-시작)
  - [요구 사항과 CLI 설치](#요구-사항과-cli-설치)
  - [앱 만들기와 실행](#앱-만들기와-실행)
  - [데이터베이스 선택](#데이터베이스-선택)
  - [프로덕션 실행](#프로덕션-실행)
  - [생성되는 디렉터리 구조](#생성되는-디렉터리-구조)
- [주요 기능](#주요-기능)
  - [라우팅과 핸들러](#라우팅과-핸들러)
  - [타입이 있는 검증](#타입이-있는-검증)
  - [모델과 쿼리](#모델과-쿼리)
  - [마이그레이션과 원시 SQL](#마이그레이션과-원시-sql)
  - [비동기 동시성](#비동기-동시성)
  - [큐와 내구성 있는 워크플로](#큐와-내구성-있는-워크플로)
  - [메일과 브로드캐스팅](#메일과-브로드캐스팅)
  - [Inertia와 서버 렌더링 뷰](#inertia와-서버-렌더링-뷰)
  - [관측과 테스트](#관측과-테스트)
- [코드 예시](#코드-예시)
- [에이전트 지원](#에이전트-지원)
- [성능 수치](#성능-수치)
  - [일곱 개 프레임워크의 최대 처리량](#일곱-개-프레임워크의-최대-처리량)
  - [일정한 부하에서의 지연과 CPU](#일정한-부하에서의-지연과-cpu)
  - [빌드 시간](#빌드-시간)
  - [절전 복귀](#절전-복귀)
- [같은 날 발표된 것들](#같은-날-발표된-것들)
  - [Laravel Cloud의 확장](#laravel-cloud의-확장)
  - [에이전트 도구들](#에이전트-도구들)
  - [Laravel Go](#laravel-go)
- [저장소와 생태계](#저장소와-생태계)
- [비평](#비평)
  - [수치는 제조사가 정한 조건의 값이다](#수치는-제조사가-정한-조건의-값이다)
  - [에이전트가 코드를 쓴다는 전제와 사람이 읽는 경험](#에이전트가-코드를-쓴다는-전제와-사람이-읽는-경험)
  - [컴파일러가 보장하는 것과 보장하지 못하는 것](#컴파일러가-보장하는-것과-보장하지-못하는-것)
  - [호스팅 제품과의 결합](#호스팅-제품과의-결합)
  - [베타의 성숙도와 생태계의 공백](#베타의-성숙도와-생태계의-공백)
  - [기본 프런트엔드와 한 바이너리라는 표현](#기본-프런트엔드와-한-바이너리라는-표현)
- [인사이트](#인사이트)
  - [프레임워크의 가치를 언어에서 철학으로 옮긴다](#프레임워크의-가치를-언어에서-철학으로-옮긴다)
  - [에이전트 문서는 이제 프레임워크의 일부다](#에이전트-문서는-이제-프레임워크의-일부다)
  - [이식은 다른 생태계의 의사결정 구조도 비추어 본다](#이식은-다른-생태계의-의사결정-구조도-비추어-본다)
  - [다시 쓰는 비용이 무너질 때 달라지는 것](#다시-쓰는-비용이-무너질-때-달라지는-것)
  - [점진적 이전이 현실적인 길이 될 수 있다](#점진적-이전이-현실적인-길이-될-수-있다)

## 소개

Laravel Rust는 Laravel이 Rust로 다시 만든 풀스택 웹 프레임워크다.
Laravel은 소개 문구에서 이를 타입이 지정된 모델, 큐(queue),
내구성 있는 워크플로(durable workflow), 컴파일 타임 안전성을 갖춘,
세계에서 가장 빠른 배터리 포함(batteries-included) 웹 프레임워크라고 설명한다.
새 앱은 `laravel new example-app --rust` 명령으로 만들고,
배포는 Laravel Cloud에서 하라고 안내한다.
라이선스는 MIT이며, Laravel PHP와 같다고 Laravel은 밝힌다.

Laravel은 라우팅, 타입 모델, 큐, 내구성 있는 워크플로, 인증,
Inertia를 하나의 프레임워크로 함께 동작하게 설계했다고 말한다.
이름이 같은 Laravel PHP를 아는 사람이 첫 파일부터 익숙하게 느끼도록,
라우트가 비동기 핸들러에 연결되고
핸들러가 필요한 모델과 서비스를 선언하는 구조라는 것이다.
기반은 Tokio와 Axum이며, 모든 핸들러가
논블로킹 런타임에서 비동기로 실행된다고 한다.

제품 페이지는 FAQ에서 서버 사이드 템플릿도 지원한다고 답한다.
Jinja 문법의 뷰와 레이아웃, 컴포넌트, 자동 HTML 이스케이프, 조각 렌더링이
들어 있어 전통적인 서버 렌더링 앱이나 HTMX와 함께 쓸 수 있다는 설명이다.
새 프로젝트는 TypeScript, Tailwind CSS,
Vite가 미리 설정된 상태로 시작한다고 한다.
지원 데이터베이스는 PostgreSQL, MySQL, SQLite이고,
리눅스 서버가 돌아가는 곳이면 어디든 배포할 수 있다고 Laravel은 밝힌다.

## 출시 배경과 상태

### 두 달 만에 만든 프레임워크

Laravel Rust의 첫 베타는 2026년 12월 1일에 공개되었다.
발표 글은 Taylor Otwell이 썼고
같은 날 커뮤니티에 보내는 편지도 올라왔다.[^intro]
편지에서 Otwell은 지난 두 달 동안 클라우드 에이전트를 적극 활용해 Laravel을
15년이 아니라 두 달 만에 다시 상상했다고 적었다.[^letter]
이것이 `slop fork`나 기존 Laravel의 복사본이 아니며,
모든 API 표면과 관례와 문서의 모든 쪽을 직접 다듬었다고 강조한다.[^letter]
Laravel 쪽 설명은 Laravel Rust를 PHP 코드를 한 줄씩 옮긴 것이
아니라 처음부터 설계한 것으로 소개한다.[^silicon]

편지는 질문으로 시작한다.
사람이 코드를 직접 읽고 쓰지 않는 시대에 야심 찬 팀은 어떤 스택을 고를 것인지,
2027년 이후의 새 프로젝트 가운데 PHP를 고르는 것이
얼마나 될지를 Otwell은 스스로 묻는다.[^letter]
그 답으로 내놓은 것이 언어는 구현 세부이고
Laravel은 웹 개발의 철학이라는 정의다.
지금은 그 구현이 PHP와 Rust이고,
AI 시대가 어디로 가든 함께하겠다고 적었다.[^letter]

### PHP는 유지된다

편지는 Laravel PHP가 유지보수 모드로 들어가지 않는다고 분명히 적는다.
주간 릴리스는 계속되고, 두 프레임워크는 병행해서 개발된다는 약속이다.[^letter]
같은 주에 Laravel PHP에는 Agent Kit과 Converse가 새로 공개되었다.[^cloud]
Laravel Rust 발표 글은 현재 Laravel PHP와 거의 기능 동등에 가깝고 남은 작은
차이는 몇 주 안에 메우겠다고 말하지만 그 차이의 목록은 싣지 않는다.[^intro]

### 베타와 안정화 계획

설치 문서는 1.0 이전 릴리스에서 API와 설정이 깨질 수 있다고 경고한다.[^install]
Laravel은 약 6~8주의 피드백을 받은 뒤 stable이라고 부를 계획을 밝혔다.[^cloud]
crates.io의 `laravel-rust` 크레이트는
2026년 12월 7일 기준 최신 버전이 0.2.0이다.[^crate]
12월 2일에 쓰인 사용 후기는 당시 버전을 0.1.x로 적고
있어, 며칠 사이에 한 단계 올라간 셈이다.[^azuki]

## 설치와 시작

### 요구 사항과 CLI 설치

설치 문서가 요구하는 것은 Rust 1.99 이상, Node.js, Git이다.[^install]
Rust가 없으면 `rustup`으로 설치하고,
프런트엔드는 Node.js LTS로 빌드한다.[^install]
새 Laravel CLI는 macOS와 Linux에서는 설치 스크립트 한 줄로,
Windows에서는 PowerShell 한 줄로 설치한다.[^install]

```bash
curl -fsSL https://laravel.com/install.sh | sh
```

설치 프로그램은 `laravel` 명령을 `~/.laravel/bin`에 두고
그 디렉터리를 PATH에 추가한다.[^install]
Laravel Herd와 예전 Composer 기반 설치 프로그램도 `laravel` 명령을
제공하므로, 기존 사용자는 `laravel --version`이 `Laravel CLI`로
시작하는지 확인해야 한다고 문서가 안내한다.[^install]

### 앱 만들기와 실행

`laravel new`는 어떤 언어를 쓸지 묻고,
스크립트에서는 `--rust`로 질문을 건너뛴다.[^install]
CLI는 앱을 내려받아 `.env`를 만들고, `APP_KEY`를 생성하고,
프런트엔드 의존성을 설치하고, 첫 컴파일까지 한다.[^install]
새 앱에는 Inertia, React, TypeScript,
Tailwind, Vite Plus가 설정되어 있다.[^install]

```bash
laravel new example-app --rust
cd example-app
laravel migrate
laravel dev
```

`laravel dev`는 애플리케이션, 큐 워커, Vite Plus를 한꺼번에 띄운다.[^install]
Rust 코드나 `.env`를 고치면 애플리케이션이 다시 빌드되어 재시작하고,
서버가 돌아온 뒤 브라우저 페이지도 새로 고쳐진다.[^install]
`laravel route:list` 같은 앱 자체의 콘솔 명령도 `laravel`을 통해 실행하며,
빌드가 실패할 때만 컴파일러 출력을 보여 준다.[^install]

### 데이터베이스 선택

새 앱의 기본 데이터베이스는 PostgreSQL이고,
개발도 운영과 같은 데이터베이스로 하라고 문서가 권한다.[^install]
SQLite나 MySQL을 쓰려면 `Cargo.toml`에서 `laravel-rust`의
`database-postgres` 기능을 `database-sqlite` 또는 `database-mysql`로 바꾸고
`.env`의 연결 문자열을 고친다.[^install]
각 드라이버가 Cargo 기능이어서 최종 바이너리에는
실제로 쓰는 드라이버만 컴파일된다.[^copes]

마이그레이션은 한 방향으로만 간다.
`down` 함수나 롤백 명령이 없고, 되돌리려면 새 마이그레이션을 추가하며
로컬 개발에서는 `laravel migrate:fresh`로 데이터베이스를 다시 만든다.[^azuki]
공식 문서는 운영에서 스키마를 되돌리면 테이블과 컬럼을
지우다 데이터를 잃을 위험이 크다는 이유를 든다고 한다.[^azuki]

### 프로덕션 실행

운영 모드는 프런트엔드 에셋을 빌드한 뒤 릴리스 모드로 실행하는 것이다.[^install]
Inertia 서버 사이드 렌더링을 쓰면 `INERTIA_SSR=true`로 두고 SSR 번들을 따로
빌드해 Node 서버를 Rust 바이너리 옆에서 함께 돌려야 한다.[^install]
배포 전에는 `APP_ENV`가 `production`이고
`APP_DEBUG`가 `false`인지 확인하라고 문서가 안내한다.[^install]
헬스 체크는 `/up` 경로가 응답하며
`src/app.rs`에서 경로를 바꿀 수 있다.[^install]

### 생성되는 디렉터리 구조

Laravel PHP를 아는 사람은 디렉터리를 곧바로 알아본다.
`src/routes/`에 `web.rs`, `api.rs`, `channels.rs`가 있고,
`src/http/handlers/`가 PHP의 컨트롤러에 해당하며,
`src/models/`에는 모델과 팩토리와 정책이 함께 있다.[^azuki]
`database/migrations/`는 Rust로 쓴 마이그레이션이고
`build.rs`가 마이그레이션 변경을 감지한다.[^azuki]
프런트엔드는 `resources/js/pages/`의 Inertia 페이지 컴포넌트와
`resources/views/app.html`의 MiniJinja 루트 템플릿으로 이루어진다.[^azuki]
패키지 이름을 바꾸어도 `[lib]`의 이름은 `app`으로 두는 것이 관례여서
테스트는 `use app::models::...`처럼 가져온다.[^azuki]

## 주요 기능

Laravel이 나눈 기능 범주는 다음과 같다.

| 범주          | 포함된 기능                                                                                                                                       |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| 요청과 페이지 | 비동기 핸들러와 미들웨어, 구조체 기반 선언형 검증, React/Vue/Svelte 페이지를 서버 렌더링하는 Inertia, 병렬 실행되는 HTTP 테스트                   |
| 데이터        | 컴파일 타임에 타입이 검사되는 컬럼과 관계, PostgreSQL/MySQL/SQLite용 마이그레이션 API, 인메모리/데이터베이스/Redis 캐시, 로컬과 S3 호환 파일 저장 |
| 사용자        | 로그인과 가입과 이메일 인증, 접근 정책, Google/GitHub/Microsoft 소셜 로그인, 이메일/SMS/Slack 알림                                                |
| 큐와 워크플로 | 데이터베이스/Redis/Amazon SQS 기반 백그라운드 작업, 배포와 재시작을 견디는 며칠짜리 워크플로, 반복 작업 스케줄링, WebSocket 실시간 브로드캐스트   |

Laravel은 모델이 Rust 구조체에 대응하며, 컬럼을 잘못된 타입과 비교하면
쿼리가 실행되기 전에 빌드가 실패한다고 설명한다.
Inertia는 REST 엔드포인트나 GraphQL 스키마 없이 Rust 핸들러가
페이지 컴포넌트와 속성(props)을 돌려주는 방식이다.
작업(job)은 일반 Rust 구조체에 `Queueable`을 파생시켜 만들고,
재시도와 백오프는 속성(attribute)으로 설정한다.
워크플로는 각 단계가 한 번만 실행되어 결과를 체크포인트로 남기고,
며칠을 잠들었다가 이어서 재개하는 하나의 비동기 함수로 쓴다.

발표 글은 이 기능들을 더 구체적으로 풀어 설명한다.
아래는 그 가운데 제품 페이지에 없는 세부를 모은 것이다.

### 라우팅과 핸들러

라우트는 `src/routes/web.rs`와 `src/routes/api.rs`에 등록하고,
인라인 클로저로 시작해 핸들러 모듈로 옮겨 갈 수 있다.[^intro]
라우트 모델 바인딩은 `/users/42` 요청에서 사용자 42를
불러와 핸들러에 넘기고, 없으면 404를 돌려준다.[^intro]
`route!(posts::show, &post)`와 `redirect!(posts::show, &post)`
매크로가 핸들러 함수에서 URL을 만들기 때문에
경로를 바꿔도 문자열 URL이 깨지지 않고 컴파일 타임에 검사된다.[^intro]

### 타입이 있는 검증

요청 본문은 `#[laravel::input]`과
필드별 `#[validate(...)]` 규칙을 붙인 구조체로 기술한다.[^intro]
`fills = Post`를 더하면 그 구조체가 `Post` 모델의 채움용 구조체가 된다.[^intro]
발표 글이 내세우는 보장은 네 가지다.
모든 입력 구조체는 누가 제출할 수 있는지(누구나, 인증된 사용자,
직접 쓴 함수)를 선언해야 하며 선언하지 않으면 컴파일이 되지 않는다.[^intro]
핸들러는 요청이 구조체와 모든 규칙을 통과한 뒤에만 실행되고, 실패하면 브라우저는
오류와 함께 폼으로 돌려보내고 API 클라이언트는 422 JSON을 받는다.[^intro]
구조체에 선언한 컬럼만 채워지므로 클라이언트가 보낸 여분의
필드는 무시되어 허용하지 않은 필드가 모델에 채워지는
문제(mass assignment)가 생기지 않는다.[^intro]
PATCH 요청에서는 `Sometimes<T>`로 생략된 필드와 명시적 null을 구별하고,
`Password`와 `PasswordHash` 타입이 평문 비밀번호를 로그에서 가리고
해시가 JSON으로 새는 것을 막는다.[^intro]

### 모델과 쿼리

모델은 `#[model]`을 붙인 구조체이고,
관계는 `#[belongs_to]`와 `#[has_many]` 같은 속성으로 선언한다.[^intro]
열거형 컬럼(`db::Enum`), JSON 컬럼(`db::Json`),
여러 컬럼의 값 객체(`db::Embed`)를 지원한다.[^intro]
조건은 중첩 클로저 없이 `&`, `|`, `!`로 이어 쓰며,
괄호가 정확한 매개변수화된 SQL로 컴파일된다.[^intro]
관계는 몰래 지연 로딩되지 않고 필요한 것을
`with`로 미리 불러오므로 N+1 쿼리가 설계상 막힌다.[^intro]

### 마이그레이션과 원시 SQL

마이그레이션은 `database/migrations/`의 Rust 파일이고
애플리케이션 바이너리에 컴파일되어 들어간다.[^intro]
그래서 배포된 서버가 소스 파일 없이 `migrate`를 실행할 수 있다.[^intro]
스키마 빌더는 PostgreSQL, MySQL, MariaDB, SQLite에 맞는 SQL을 만들고,
PostgreSQL과 SQLite에서는 마이그레이션이 트랜잭션 안에서 돈다.[^intro]
복잡한 보고서처럼 원시 SQL이 필요하면 `db::query!` 매크로를 쓴다.
`{active}`나 `{...roles}` 같은 캡처는 문자열 보간처럼 보이지만
컴파일 타임에 실제 바인딩 매개변수로 바뀌어 SQL 주입이
구조적으로 불가능하다고 발표 글은 설명한다.[^intro]

### 비동기 동시성

모든 계층이 비동기이고, bcrypt 해시나 로컬 디스크 I/O 같은
블로킹 작업은 Tokio의 블로킹 스레드 풀로 넘긴다.[^intro]
`laravel::task`는 독립된 작업을 병렬로 돌리는 `try_join!`,
경쟁시키는 `select!`, CPU 작업용 `spawn_blocking`,
응답 뒤에 돌릴 가벼운 작업용 `background`를 제공한다.[^intro]
프로세스 안에 사는 상태(버퍼된 지표, 조회수)는 일정 간격으로 도는
틱(tick)으로 처리하며, 틱은 정상 종료 때 한 번 더 실행된다.[^intro]

### 큐와 내구성 있는 워크플로

작업은 `Queueable`을 파생시킨 구조체이고 `#[job]` 블록의 `handle`로 구현하며,
등록할 필요 없이 자동으로 발견된다.[^intro]
모델을 필드로 가진 작업은 디스패치될 때 기본 키만 직렬화되고
실행 직전에 새 레코드를 다시 불러온다.[^intro]
큐는 데이터베이스, Redis, Amazon SQS,
Laravel Cloud 관리형 드라이버가 같은 API를 쓰며 `Inject<T>` 서비스 주입,
재시도, 작업 미들웨어, 체인, 배치가 포함된다.[^intro]

내구성 있는 워크플로는 Laravel 전체에서도 새 기능이다.[^intro]
가입 사용자에게 환영 메일을 보내고 사흘을 기다렸다가 프로젝트가 없으면
안내를 보내는 흐름을 작업 체인과 상태 컬럼과 정리 명령으로
만드는 대신 하나의 비동기 함수로 쓴다.[^intro]
워크플로는 기존 큐 워커 위에서 돌고 별도 오케스트레이션 서비스가 필요 없으며,
외부 웹훅이나 승인 링크를 기다리는 동안에도 워커 자원을 쓰지 않고
배포와 재시작을 넘겨 재개한다.[^intro]

### 메일과 브로드캐스팅

메일은 `Mailable`을 파생시킨 타입 있는 구조체로 쓰고
HTML과 텍스트 버전이 함께 만들어진다.[^intro]
Resend와 Amazon SES 전송, 장애 시 전환(failover),
첨부, 개발용 로그 메일러가 들어 있다.[^intro]
어떤 이벤트든 `#[event(broadcast(..))]`를 붙이면 WebSocket으로 방송되고,
`pub` 필드만 전송되며 비공개 필드는 선로에 오르지 않는다.[^intro]
Rust로 쓴 Reverb WebSocket 서버가 프레임워크에 포함되어 있고,
`reverb` 기능을 켜서 `laravel reverb:start`로 로컬에서
개발한 뒤 운영에서는 Laravel Cloud의 관리형 Reverb로 바꿔 쓴다.[^intro]

### Inertia와 서버 렌더링 뷰

Inertia 지원은 지연 속성(deferred props), 라이브 속성(live props), 프리패치,
폴링, 플래시 데이터, 히스토리 암호화, 서버 사이드 렌더링을 포함한다.[^intro]
라이브 속성은 브로드캐스트 이벤트와
연결되어 해당 이벤트가 오면 페이지가 스스로 갱신된다.[^intro]
서버 렌더링 HTML을 선호하면 레이아웃과 컴포넌트와
Vite 에셋 통합이 있는 내장 뷰와 템플릿을 쓴다.[^intro]
Livewire는 PHP로 구현되어 그대로 쓸 수 없고
Rust로 다시 써야 한다는 HN 반응이 있었다.[^flakeoil]

### 관측과 테스트

들어오는 요청, 데이터베이스 쿼리, 캐시 조회, 나가는 HTTP 호출,
큐 작업, 콘솔 명령이 OpenTelemetry 스팬을 자동으로 내보내며, `.env`를
OTLP 엔드포인트로 향하게 하면 Sentry, Grafana, Jaeger로 추적이 흐른다.[^intro]
`#[laravel::test]`마다 격리된 인메모리 애플리케이션, 캐시, 조절 가능한 시계가
만들어져 서버를 띄우지 않고 HTTP 전체 스택과 시간 의존 로직을 시험한다.[^intro]
OAuth 소셜 로그인과 점진 배포용 기능 플래그,
서버 렌더링 `<head>` 태그도 프레임워크에 들어 있다.[^intro]

## 코드 예시

아래 코드는 사용 후기 글이 보여 준 것을 옮겼다.[^marcos]
Laravel PHP를 써 본 사람이 구조를 알아볼 수 있는 정도로만 골랐다.

라우트는 `src/routes/web.rs`에 있고 핸들러 함수나 비동기 클로저를 연결한다.

```rust
use laravel::prelude::*;
use crate::http::handlers::posts;
use crate::models::User;

pub fn routes(route: &mut Router) {
    route.get("/greeting", async || "Hello World");
    route.get("/users/{user}", async |user: User| user.name);
    route.get("/posts", posts::index);
    route.get("/posts/{post}", posts::show);
    route.post("/posts", posts::store);
}
```

쿼리는 컬럼과 연산자와 값의 타입을 컴파일러가 검사하고,
관계는 `with`로 명시해 불러온다.

```rust
let posts = Post::query()
    .filter(
        Post::published_at.is_not_null()
            & (Post::votes.ge(10) | Post::user_id.eq(user.id)),
    )
    .order_by(Post::published_at.desc())
    .with((Post::user, Post::comments))
    .limit(10)
    .get()
    .await?;
```

워크플로는 며칠짜리 흐름을 하나의 함수에 쓴다.
각 단계는 한 번 실행되고 결과가 저장되며, 잠자는 동안에는 워커를 잡지 않는다.

```rust
#[workflow]
impl OnboardUser {
    async fn handle(self, run: &Run) -> laravel::Result<()> {
        run.step("send welcome email", self.send_welcome_email()).await?;
        run.sleep(3.days()).await?;
        if run.step("count projects", self.count_projects()).await? == 0 {
            run.step("send tips", self.send_tips()).await?;
        }
        Ok(())
    }
}
```

## 에이전트 지원

Laravel은 이 프레임워크를 coding agent가 대부분의 코드를 쓰고
컴파일러가 검증하는 미래를 염두에 두고 만들었다고 밝힌다.
FAQ에서 Rust를 몰라도 되느냐는 질문에,
알면 도움이 되지만 이런 미래를 위해 만들어졌다고 답한다.

새 앱에는 `AGENTS.md`, `CLAUDE.md`, 그리고 `.agents/skills/` 아래 모델,
인가, 검증, 큐와 워크플로, 테스트, Inertia를 다루는 스킬이 들어간다.
`laravel-rust` 크레이트는 `Cargo.lock`의 버전에 맞는 Markdown 문서도 묶어 두어,
에이전트가 추측하지 않고 디스크의 실제 안내서를 읽게 한다고 한다.

제품 페이지의 구조도는 스킬 디렉터리 일곱 개를 보여 준다.
애플리케이션 작성, 데이터베이스와 모델, 인증과 인가,
검증과 입력, 큐와 워크플로, 테스트, Inertia 프런트엔드이고,
첫 번째 스킬에는 `Cargo.lock` 버전의 문서 경로를 알려 주는 스크립트가 있다.
`CLAUDE.md`는 `AGENTS.md`를 가져오는 한 줄이다.

개발 가이드는 클라우드 에이전트를 여러 개 병렬로 쓰라고 권한다.
Rust 컴파일은 디스크와 CPU와 시간을 쓰므로 독립된 작업 서너 개를 서로
다른 에이전트에 맡기고 도착하는 변경 제안을 검토하라는 취지다.[^marcos]
같은 가이드는 여러 앱이 공유하는 Cargo 빌드 캐시와
의존성의 디버그 정보를 줄이는 설정도 다룬다.[^news]
후기 필자 한 명은 AI가 기억 속 Laravel 문법에 의존하지 말고
문서를 읽으라는 명시적 안내가 있다는 점을 지적했다.[^aizk]

Otwell은 AI가 프레임워크를 없애지 않았다고 말한다.
인증과 인가와 암호화는 매번 정확해야 하는데 에이전트에게
매 프로젝트에서 새로 만들게 하는 것은 토큰의 낭비라는 논리다.[^cloud]
그는 지난 1년 동안 코드를 한 줄도 직접 쓰지 않았다고도 말한다.[^cloud]

## 성능 수치

Laravel은 같은 애플리케이션을
Laravel Cloud에서 같은 부하로 비교한 값을 제시한다.

| 지표                  | Laravel Rust | Laravel PHP | 배율     |
| --------------------- | ------------ | ----------- | -------- |
| 최대 처리량(req/s)    | 1,774        | 97          | 18배     |
| 중앙값 지연 시간      | 62ms         | 78ms        | 20% 낮음 |
| 메모리 사용량         | 16MB         | 134MB       | 8분의 1  |
| 중앙값 절전 복귀 시간 | 154ms        | 712ms       | 4배 빠름 |

측정 방법으로 Laravel은 최대 처리량을 20분 램프 동안 실패 요청이 없는
가장 바쁜 10초 구간으로 정했고, 지연 시간과 메모리는 초당 50요청의 안정 상태에서
기록했으며, 절전 복귀는 9개 리전의 중앙값이라고 설명한다.
제품 페이지는 어떤 애플리케이션인지 밝히지 않지만,
별도 벤치마크 글이 시험 앱을 설명한다.[^bench]
그 앱은 짧은 글 목록을 페이지로 나눠 돌려주는 엔드포인트와 글 하나를
가져오는 엔드포인트, 둘로 이루어진 읽기 전용 API이고,
요청의 80%는 목록, 20%는 단건 조회다.[^bench]
데이터베이스는 작성자 10명과 글 200개뿐인 작은 MySQL이다.[^bench]

### 일곱 개 프레임워크의 최대 처리량

벤치마크 글은 일곱 개 프레임워크를 1초당 요청 1개에서
2,000개까지 20분 동안 올려 가며 k6로 측정했다.[^bench]
각 앱은 Pro 4 GiB 인스턴스에, 데이터베이스는 MySQL Pro 4 GiB에 올렸고
부하는 같은 리전의 다른 인스턴스에서 보냈다.[^bench]
표의 값은 실패 요청이 없는 가장 좋은 10초 구간이다.

| 프레임워크   | 초당 요청 수 | p50(ms) | p95(ms) | p99(ms) | 메모리 |
| ------------ | ------------ | ------- | ------- | ------- | ------ |
| Laravel Rust | 1,774        | 65      | 112     | 137     | 179M   |
| Rocket       | 1,623        | 110     | 173     | 213     | 146M   |
| Beego        | 1,596        | 275     | 685     | 940     | 159M   |
| Laravel Go   | 1,294        | 120     | 220     | 299     | 380M   |
| Rails        | 253          | 121     | 264     | 283     | 252M   |
| Django       | 183          | 689     | 946     | 987     | 147M   |
| Laravel PHP  | 97           | 1,995   | 2,634   | 2,707   | 481M   |

일곱 개 모두 2,000을 넘기지 못했다.[^bench]
Laravel Go는 처음 발표 뒤 12월 3일에 글에 추가된 비교 대상이다.[^bench]
같은 글에서 PHP 쪽 시험은 Laravel 13을 PHP 8.5에서 Octane과
FrankenPHP 워커 네 개로 돌린 것이라는 보고도 있다.[^dsgn]

### 일정한 부하에서의 지연과 CPU

초당 50요청의 일정한 부하에서는 일곱 프레임워크의 지연이 비슷하다.[^bench]
중앙값은 Beego와 Laravel Go가 58ms, Rocket이 60ms, Django가 60ms,
Laravel Rust가 62ms, Rails가 69ms, Laravel PHP가 78ms이다.[^bench]
차이는 CPU에서 크게 난다.
Laravel PHP는 약 52%, Django는 약 28%, Rails는 19~21%인 반면 Beego,
Rocket, Laravel Rust는 4~5% 수준이다.[^bench]
Laravel Rust의 메모리는 이 구간에서 16MB로
Laravel PHP의 134MB보다 훨씬 적다.[^bench]
글은 인터프리터 언어도 서버를 충분히 두면 컴파일 언어를
따라갈 수 있고, 결국 비용의 문제라고 정리한다.[^bench]

### 빌드 시간

비용도 있다.
Laravel Cloud에서의 콜드 빌드(cold build)는 프레임워크당 100회씩 측정해 Laravel
PHP 중앙값 27초, Django 37초, Rails 53초, Laravel Go 1분 4초, Beego 1분 6초,
Rocket 2분 10초, Laravel Rust 3분 1초로 Laravel Rust가 가장 길다.[^bench]
Laravel Rust의 가장 느린 빌드는 6분 4초였다.[^bench]
로컬 M4 Pro에서는 처음부터 하는 개발 빌드가 중앙값 19.4초이고,
작은 라우트 하나를 더한 증분 빌드(incremental build)는
중앙값 1.1초로 비교 대상 가운데 가장 빨랐다.[^bench]
증분 빌드 시험은 `/foo` 엔드포인트 하나를 더하는 작은 변경이어서
큰 앱에서는 더 길어진다고 글이 밝힌다.[^bench]
Laravel의 Cloud 발표 글도 이 빌드 시간을 핵심의 한계로 직접 적는다.[^cloud]

### 절전 복귀

scale to zero를 켜면 Laravel Cloud의 Flex 컴퓨트는 요청이 없을 때 앱을
재우고, 자는 동안에는 앱 컴퓨트 요금을 받지 않는다.[^bench]
9개 리전에서 프레임워크마다 100번씩, 모두 6,300번 잰 중앙값은
Laravel Rust 154ms, Beego 154ms, Rocket 156ms, Laravel Go 184ms,
Rails 259ms, Django 350ms, Laravel PHP 712ms다.[^bench]
95번째 백분위수는 Laravel Rust 257ms, Laravel PHP 886ms이며 이는 플랫폼이 앱을
복원한 시간이고 의존 서비스가 깨어나는 시간은 포함하지 않는다.[^bench]

## 같은 날 발표된 것들

### Laravel Cloud의 확장

발표 당일 Laravel Cloud는 Laravel Rust 외에 Rails, Django, Go,
Node 앱도 프레임워크가 기대하는 방식으로 실행한다고 발표했다.[^cloud]
지원 목록은 Laravel, Symfony, Rails, Django, FastAPI, Flask,
Express, NestJS, Hono, Next.js, Nuxt, TanStack Start, Go, Rust이고
저장소를 올리면 프레임워크를 감지해 빌드와 시작 명령을 채우며
모든 언어를 모든 요금제에서 추가 비용 없이 쓴다.[^cloud]
Axum, Actix Web, Rocket, Warp 앱도 Cloud에서 돌지만
관리형 큐는 Laravel Rust만 쓸 수 있다.[^cloud]
관리형 큐는 백로그에 따라 워커를 늘리고 줄이며 Laravel,
Symfony, Rails, Laravel Rust 앱에 제공된다.[^cloud]
Laravel PHP 앱과 Laravel Rust 앱은 같은 조직에서 같은 리전,
같은 데이터베이스에 붙여 나란히 돌릴 수 있어 앱 대부분을 PHP로 두고
가장 바쁜 부분만 Rust로 옮기는 방식도 가능하다고 벤치마크 글이 설명한다.[^bench]

### 에이전트 도구들

Cloud MCP는 Claude Code, Cursor, Codex, Amp 같은 코딩 에이전트가 Cloud 앱을 보고
바꿀 수 있게 하며 조직마다 읽기와 쓰기, 읽기 전용, 접근 없음을 고른다.[^cloud]
Issues(베타)는 SDK 없이 Laravel 앱이 보고하는 오류를 모아 같은 오류끼리 묶고,
이슈를 Markdown으로 복사해 에이전트에 넘길 수 있다.[^cloud]
Model Gateway는 Anthropic, OpenAI 등의 모델을 키 하나로 쓰고
키마다 예산 한도를 두게 하며 곧 제공될 예정이라고 했다.[^cloud]
Laravel PHP 쪽에는 Slack, Telegram, GitHub에서 도는 에이전트를 만드는
Agent Kit과 기존 앱에 에이전트를 붙이는 Converse가 공개되었다.[^cloud]
SiliconANGLE는 Laravel이 2024년에 Accel로부터 시리즈 A 5,700만 달러를
투자받은 벤처 투자 기업이라고 덧붙인다.[^silicon]

### Laravel Go

Laravel Go도 비슷한 시기에 공개되었다.
사용 후기 필자는 Laravel Rust 하루 뒤에
Laravel Go가 퍼블릭 베타로 나왔다고 쓴다.[^copes]
Laravel이 Go 프레임워크를 벤치마크에 더한 날짜는 12월 3일이다.[^bench]
Laravel Go 저장소는 2026년 11월 10일에
만들어져 12월 7일 기준 별 599개다.[^gogithub]
제품 페이지 바닥글도 프레임워크 목록에 Laravel Rust,
Laravel Go, Laravel PHP를 나란히 둔다.

## 저장소와 생태계

프레임워크 구현은 `laravel/rust-framework`,
새 앱의 골격은 `laravel/rust`로 나뉘어 있다.[^dsgn]
2026년 12월 7일 기준 `laravel/rust-framework`는 별 1,071개,
fork 236개, 열린 이슈 302개이고 MIT 라이선스다.[^rustframework]
`laravel/rust`는 별 2,705개, fork 140개,
열린 이슈 49개이며 역시 MIT다.[^rustskeleton]
둘 다 2026년 10월 5일에 만들어졌다.

패키지는 Cargo로 관리하는 Rust 크레이트이고,
Composer 패키지가 그대로 Rust 의존성이 될 수는 없다.[^dsgn]
Spatie가 익숙한 도구의 이식을 진행 중이고, Freek Van der Herten은 자신의
블로그가 Laravel Rust로 돌아간다고 알렸으며 공개된 블로그 저장소의
Rust 버전은 콘텐츠와 URL은 보존하되 Filament 대신 직접 만든 관리 화면을 쓰고
PHP 세션과 큐에 쌓인 PHP 페이로드는 가져오지 않는다는 보고가 있다.[^dsgn]
Rust 웹 프레임워크로는 Loco가 비교 대상으로 언급되었다.[^norman784]

## 비평

### 수치는 제조사가 정한 조건의 값이다

모든 비교는 Laravel이 운영하는 Laravel Cloud에서,
Laravel이 고른 앱과 구간으로 잰 결과다.
18배라는 값은 가장 바쁜 10초 구간의 최대 처리량이고,
같은 표의 지연 시간 개선은 20%에 그친다.
HN의 AbuAssar는 소개 문구가 말하는 18배 빠름과 인프라 비용,
꼬리 지연 시간 감소를 인용하며 웃을 수 없을 정도라고 반응했다.[^AbuAssar]
처리량과 지연은 서로 다른 지표인데, 두 값의 차이가 큰 점은 앱 대부분의
시간이 데이터베이스 같은 외부 대기에 쓰이는 작업이라는 가능성과도 부합한다.
벤치마크 글은 시험 앱이 일부러 단순해서
더 복잡한 앱의 결과는 다를 것이라고 스스로 밝힌다.[^bench]
데이터베이스가 글 200개뿐이고 읽기 전용이라는 조건은
결제처럼 쓰기와 외부 호출이 섞인 작업과 다르다.[^dsgn]

제품 페이지는 PHP 쪽 기준선의 설정도 밝히지 않는다.
PHP 시험은 Octane과 FrankenPHP 워커 네 개를 쓴 설정이었다는 보고가 있어,
다른 배포 방식이나 인스턴스 크기에서의 배율은 제시되지 않았다.[^dsgn]
또 제품 페이지의 표는 Rust 쪽이 가장 유리한 네 지표만 싣고, 콜드 빌드가
3분 1초로 PHP의 27초보다 훨씬 길다는 점은 발표 글에서야 나온다.[^cloud]

### 에이전트가 코드를 쓴다는 전제와 사람이 읽는 경험

Laravel은 에이전트가 코드를 쓰고 컴파일러가 검증하는 시대를 전제한다.
HN의 kristophph는 Laravel Rust의 예제 코드를 보고 직접 손으로 쓰고
싶어졌다고 했고, 다른 Rust 코드가 훨씬 위압적이었다고 말했다.[^kristophph]
이는 Laravel이 제시한 전제와 반대 방향의 반응이다.
사람이 읽고 쓰기 좋은 표면이 목표라면 에이전트용 스킬과 번들 문서는 부수적인
요소가 되고, 에이전트가 쓰는 것이 목표라면 문법의 친숙함은 덜 중요해진다.

사용 후기 한 편은 이 전제의 절반에만 동의한다.
언어를 바꾸는 비용이 낮아졌다는 부분은 받아들이지만,
아무도 코드를 읽지 않는다는 부분에서는 책임, 검토, 생태계,
운영, 기존 시스템이 모두 따로 남는다고 짚는다.[^marcos]
무언가 운영에서 깨지면 사람이 코드를 열어 원인을 이해하고
책임져야 하며, 그러려면 팀이 Rust를 알아야 한다는 지적이다.[^marcos]

### 컴파일러가 보장하는 것과 보장하지 못하는 것

제품 소개는 컬럼 이름, 관계, 인가 검사를 컴파일 타임에 확인한다고 강조한다.
한 분석 글은 이 보장의 경계를 구분한다.
입력 구조체에 인가 선택지를 반드시 선언하게 만드는 것은
컴파일러가 강제할 수 있지만, 특정 사용자가 특정 행동을 해도
되는지 판단하는 정책 자체의 정확성은 여전히 실행 시점에 정해진다.[^dsgn]
정책이 틀리면 코드는 컴파일되어도 엉뚱한 사람이 레코드를 고칠 수 있다.[^dsgn]
모델 문서에는 컬럼 이름과 값 타입을 컴파일 타임에
검사하지 않는 저수준 연산도 있다.[^dsgn]

내구성 있는 워크플로에도 같은 정밀함이 필요하다.
진행 상황을 저장하고 이어서 재개하지만, 외부 동작과 결과 기록 사이에
크래시가 나면 단계가 다시 실행될 수 있다.[^dsgn]
결제 같은 외부 부작용에는
멱등성(idempotency) 전략이 따로 필요하다는 것이다.[^dsgn]

### 호스팅 제품과의 결합

unculture는 Laravel이 벤처 투자를 받은 PaaS인 Laravel Cloud를 통제하고
있으며, 다른 백엔드 언어에서도 퍼스트파티 Laravel 생태계를 두는 것은
Laravel Cloud를 위한 성장 마케팅으로 좋은 수라고 보았다.[^unculture]
이 프레임워크는 MIT 라이선스이고
어디서든 Linux 서버에서 돌릴 수 있다고 Laravel이 밝히지만,
소개 문구에서 가장 크게 내세운 수치들은 Laravel Cloud에서 잰 값이다.
자체 호스팅 때 같은 배율이 나오는지는 제시되지 않았다.
발표 글도 Cloud에서만 가능한 것을 숨기지 않는다.
Rust 프레임워크 가운데 관리형 큐가 되는 것은 Laravel Rust뿐이고,
절전 복귀와 관리형 WebSocket도 Cloud의 기능이다.[^cloud]

### 베타의 성숙도와 생태계의 공백

Laravel Rust는 새 프레임워크이고 설치 문서가
1.0 이전의 호환성 파괴를 경고한다.[^install]
기능 동등에 가깝다는 평가는 프로젝트 자신의 판단이어서
모든 PHP 기능과 패키지에 대응물이 있다는 보증이 아니다.[^dsgn]
자동 이전 도구도 발표되지 않았고, 개념은 같지만 코드는 다르다.[^marcos]
Livewire와 Blade와 Eloquent는 같은 이름으로 존재하지 않으며,
뷰는 Jinja 문법이고 모델은 `#[model]` 구조체다.[^marcos]
한 후기는 새 프로젝트에는 좋은 경험일 수 있지만
중요한 시스템은 기다리겠다고 적었다.[^marcos]

### 기본 프런트엔드와 한 바이너리라는 표현

기본으로 생성되는 프런트엔드는 React이고
Vue와 Svelte는 Inertia 어댑터로 지원되며 기본은 아니다.[^dsgn]
서버 사이드 렌더링은 기본으로 꺼져 있고
켜면 Node 서버를 Rust 바이너리 옆에 따로 돌려야 한다.[^install]
그러므로 한 바이너리라는 표현은 Rust 백엔드를 가리키며
프런트엔드와 인프라 전체를 말하지 않는다.[^dsgn]

## 인사이트

### 프레임워크의 가치를 언어에서 철학으로 옮긴다

crabmusket가 인용한 Laravel 커뮤니티에 보내는 글에는 사람이 더 이상 코드를 읽고
쓰지 않는다면 야심 찬 팀이 어떤 스택을 고르겠는가라는 질문과, 2027년 이후의
새 프로젝트 중 PHP를 고르는 비율이 얼마일지 궁금했다는 대목이 있다.
같은 글은 Laravel을 웹 개발의 철학이자 관례와
강한 가드레일의 집합이라고 규정한다.[^crabmusket]
이 정의를 따르면 언어는 교체 가능한 부품이다.
에이전트가 구현 언어를 고르는 시대에는 프레임워크가
팔 수 있는 것이 문법이 아니라 관례와 제약이라는 논리다.

같은 시기에 Laravel Go가 병행해서 나왔다는 점이 이 정의를 뒷받침한다.
한 철학을 세 언어(PHP, Rust, Go)로 구현하는 모양이 되었고,
벤치마크 글도 이 셋을 같은 표에 놓는다.[^bench]
HN의 chrisrickard는 Taylor가 최근 Laravel PHP라고 부르는 것을 보고 다른 판이
나올 수 있다고 짐작했다고 썼는데,[^chrisrickard] 이후 상황은 그 짐작과 맞았다.

### 에이전트 문서는 이제 프레임워크의 일부다

aizk는 문서에 AI 에이전트가 기억 속의 Laravel 문법에 의존하지 말고 새 Rust
문법과 문서를 꼼꼼히 읽으라는 명시적 안내가 있다는 점을 높게 평가했다.[^aizk]
같은 이름의 이전 제품이 학습 데이터에 널리 있는 상황에서,
모델이 옛 문법을 섞는 것은 현실적인 위험이다.
버전에 맞는 문서를 크레이트에 묶어 배포하는
방식은 이 위험을 프레임워크 쪽에서 줄이는 접근이다.

이 접근은 프레임워크 설계의 기준도 바꾼다.
몰래 지연 로딩하지 않고, 롤백이 없고, 인가 선택지를 선언하지 않으면
컴파일이 안 되는 선택들은 사람이 아니라 에이전트가
실수하기 어려운 표면을 만드는 방향으로 읽힌다.
에이전트에게 컴파일 오류는 즉각적이고 객관적이며 줄을 지목하는 가장 좋은
피드백이고, 운영에서 조용히 새는 mass assignment 버그는
아무에게도 경고하지 않는다고 한 후기는 설명한다.[^marcos]

### 이식은 다른 생태계의 의사결정 구조도 비추어 본다

nprateem은 Django를 5년 넘게 써 온 입장에서 속도와
컴파일 타임 안전성을 위해 최적화하면 많은 프레임워크가 무의미해질 것이라며,
위원회 방식인 Django가 이만큼 빨리 대응하지 못할 것이고
이것이 자애로운 독재자 체제의 힘이라고 썼다.[^nprateem]
한 회사가 소유한 프레임워크는 방향 전환이 빠르지만 그 결정이
회사의 제품 전략과 겹친다는 점이 위의 호스팅 결합과 함께 읽어야 할 이면이다.

반응은 갈렸다.
nathan_f77은 오랫동안 바라던 것이라며 생태계에 기여하고 싶다고
했고, Rails 개발자라 부르기가 이상해졌다고도 썼다.[^nathan_f77]
blakedzc는 Laravel은 인체공학적이지만
PHP가 단단한 기반은 아니라고 보았고,[^blakedzc]
lgrassini는 PHP와 그 생태계의 끝의 시작으로 보았다.[^lgrassini]
GeekNews의 tsboard는 PHP가 AI 시대에 저물어 가는
언어임을 상징하는 사건이라고 적었다.[^tsboard]
Taylor의 편지가 말한 것은 반대, 곧 PHP가 어디로도 가지 않는다는 것이어서,
이 해석 차이가 앞으로 몇 해 동안 이 프레임워크가 받는 시선을 정할 것이다.

### 다시 쓰는 비용이 무너질 때 달라지는 것

Otwell은 Laravel을 15년이 아니라 두 달 만에 다시 상상했다고 말한다.[^letter]
프레임워크 전체를 다른 언어로 다시 쓰는 것은 몇 해를 들여 제자리로
돌아오는 일이어서 아무도 시작하지 않던 프로젝트였다.
기간이 몇 달로 줄면 이 결정은 터무니없는 일에서
하나의 내기로 바뀐다고 한 후기는 쓴다.[^marcos]
이는 나머지 프레임워크에도 질문을 던진다.
언어와 프레임워크에 묶여 있던 이유 가운데 다시 쓰고
다시 배우는 비용이 큰 몫이었다면, 그 비용이 낮아지는 만큼 선택은
성능과 관례와 호스팅 같은 다른 기준으로 옮겨 간다.

### 점진적 이전이 현실적인 길이 될 수 있다

벤치마크 글이 제안하는 길은 전부 바꾸는 것이 아니다.
같은 조직의 PHP 앱과 Rust 앱이 같은 데이터베이스를 쓰게 하고, 가장 바쁘거나
동시성이 높은 부분(WebSocket, AI API 장시간 호출)만 Rust로 옮긴다.[^bench]
이 방식은 Strangler Fig 패턴을 한 회사 안에서 같은
이름의 두 프레임워크로 구현한 모양이다.
다만 PHP 세션이나 큐에 쌓인 PHP 페이로드가 Rust 쪽으로
넘어가지 않는다는 블로그 이전 사례처럼 두 앱이 같은 데이터를
공유할 때 인증 상태와 백그라운드 작업은 의도적으로 다뤄야 한다.[^dsgn]
같은 데이터베이스를 공유하는 두 프레임워크 사이의
스키마 소유권이 누구에게 있는지가 이 길의 첫 번째 결정이 된다.

---

[^intro]: Laravel Blog, [Introducing Laravel Rust](https://laravel.com/blog/introducing-laravel-for-rust), 2026-12-01

[^letter]: Laravel Blog, [A letter to the Laravel community](https://laravel.com/blog/a-letter-to-the-laravel-community), 2026-12-01

[^cloud]: Laravel Blog, [Laravel Rust is here, and Laravel Cloud now runs your framework](https://laravel.com/blog/laravel-rust-and-laravel-cloud-for-every-framework), 2026-12-01

[^bench]: Laravel Blog, [Laravel Rust: 18× the throughput of Laravel PHP](https://laravel.com/blog/laravel-rust-benchmark), 2026-12-01

[^install]: Laravel Rust 문서, [Installation](https://laravel.com/rust/docs/0.x), 2026-12-07

[^news]: Laravel News, [Laravel Rust: A New Rust Web Framework From Laravel](https://laravel-news.com/laravel-rust), 2026-12-01

[^silicon]: SiliconANGLE, [Laravel launches Rust framework in beta and opens Laravel Cloud to Rails, Django and Go](https://siliconangle.com/2026/12/01/laravel-launches-rust-framework-in-beta-and-opens-laravel-cloud-to-rails-django-and-go/), 2026-12-01

[^marcos]: Marcolin's Blog, [Laravel Rust: what it is, how to install it and what it means for PHP](https://www.marcosmarcolin.com.br/en/blog/what-is-laravel-rust-en), 2026-12-01

[^azuki]: azukiazusa.dev, [Trying Out Laravel Rust](https://azukiazusa.dev/en/blog/try-laravel-rust.md), 2026-12-02

[^copes]: Flavio Copes, [The complete guide to Laravel Rust](https://flaviocopes.com/laravel-rust/), 2026-12-01

[^dsgn]: dsgnbyhl, [Laravel Rust benchmark: Rust vs Go vs PHP at the same load](https://dsgnbyhl.com/en/blog/laravel-rust/), 2026-12-02

[^crate]: crates.io, [laravel-rust](https://crates.io/crates/laravel-rust), 2026-12-07

[^rustframework]: GitHub, [laravel/rust-framework](https://github.com/laravel/rust-framework), 2026-12-07

[^rustskeleton]: GitHub, [laravel/rust](https://github.com/laravel/rust), 2026-12-07

[^gogithub]: GitHub, [laravel/go-framework](https://github.com/laravel/go-framework), 2026-12-07

[^AbuAssar]: <https://news.ycombinator.com/item?id=50720156>

[^kristophph]: <https://news.ycombinator.com/item?id=50726649>

[^unculture]: <https://news.ycombinator.com/item?id=50722265>

[^crabmusket]: <https://news.ycombinator.com/item?id=50725795>

[^aizk]: <https://news.ycombinator.com/item?id=50720754>

[^nprateem]: <https://news.ycombinator.com/item?id=50730235>

[^chrisrickard]: <https://news.ycombinator.com/item?id=50719338>

[^lgrassini]: <https://news.ycombinator.com/item?id=50721176>

[^nathan_f77]: <https://news.ycombinator.com/item?id=50726102>

[^norman784]: <https://news.ycombinator.com/item?id=50726582>

[^blakedzc]: <https://news.ycombinator.com/item?id=50756061>

[^flakeoil]: <https://news.ycombinator.com/item?id=50726698>

[^tsboard]: <https://news.hada.io/topic?id=38289#cid71047>
