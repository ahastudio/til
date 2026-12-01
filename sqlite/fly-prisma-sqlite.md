# Fly.io의 Prisma SQLite 배포

원문: [Sqlite](https://docs.fly.io/js/prisma/sqlite)

## 요약

Fly.io 문서의 Prisma 안내 중 SQLite 편이다.
`fly launch`가 Prisma와 SQLite를 쓰는 앱에 어떤 출발점을 만들어 주는지를
설명한다.
자동으로 늘어나는 볼륨, 서버 시작 때 실행하는 마이그레이션, Tigris로 가는
Litestream 백업, 이를 묶는 시작 스크립트가 그 내용이다.

글머리는 SQLite 선택의 이유와 주의점이다.
Prisma 데모 대부분이 SQLite를 쓰고, 내장 데이터베이스라 운영에서도 빠르며
PostgreSQL보다 10배에서 600배 빠르다는 보고도 있다고 적는다.
주의점은 세 가지다.
한 번에 작성자가 하나뿐이라는 것, 사실상 한 대의 머신으로 제한되어 전 세계의
요청이 그 머신까지 오가야 한다는 것(읽기 복제본은 LiteFS가 제공할 수 있다고
한다), 새 버전을 배포할 때 사이트가 잠깐 멈춘다는 것이다.
배포 중단은 대부분의 애플리케이션에서 수백 밀리초라고 한다.

## fly launch가 만드는 것

### Dockerfile

Dockerfile이 없으면 `fly launch`가 만든다.
데이터베이스 종류와 위치는 `prisma/schema.prisma`의 `datasource` 블록(`provider
= “sqlite”`, `url = “file:./dev.db”`)을 해석해 정한다.
Dockerfile이 이미 있으면 시작 명령을 `fly.toml`의 `[processes]`에서
`node dbsetup.js npm run start`로 덮어써 시작 스크립트를 실행하게 한다.
나중에 Dockerfile을 새로 만들려면 `npx @flydotio/dockerfile`을 쓴다.

### 볼륨

재시작과 배포 뒤에도 데이터가 남도록 데이터베이스를 볼륨에 둔다.
`fly.toml`의 `[mounts]`에 `source = "data"`, `destination = "/data"`와 함께
`auto_extend_size_threshold = 80`, `auto_extend_size_increment = "1GB"`,
`auto_extend_size_limit = "10GB"`가 들어간다.
볼륨은 1GB로 시작해 용량의 80%에 이를 때마다 커지고 10GB까지 늘어난다.
값을 바꾸려면 고친 뒤 `fly deploy`를 다시 돌린다.

### 마이그레이션과 시드

`prisma migrate`는 서버가 시작할 때마다 실행되어 `prisma/migrations`의
마이그레이션을
운영 데이터베이스에 적용한다.
`package.json`에 시드 명령이 있으면 `fly launch` 때 첫 마이그레이션 직후에 한
번만
돈다.

### 백업

SQLite는 한 머신에서 돌므로 호스트나 볼륨 장애에 약하다.
그래서 Tigris 설정에 동의하면 `fly launch`가 Litestream을 자동으로 구성한다.
비공개 버킷이 만들어지고 비밀 값 다섯 개(`AWS_ACCESS_KEY_ID`,
`AWS_ENDPOINT_URL_S3`, `AWS_REGION`, `AWS_SECRET_ACCESS_KEY`, `BUCKET_NAME`)가
설정되며 `litestream.yml`이 생긴다.
설정 파일은 `/data/dev.db`를 S3 호환 복제본(`litestream/dev.db` 경로)으로
복제하도록 쓰여 있다.
생성된 Dockerfile에는 Litestream 설치가 들어가고, 그렇지 않으면
`@flydotio/litestream`이 `package.json`의 의존성으로 추가된다.

치명적인 장애가 나면 머신과 볼륨을 지우고 `fly deploy`를 다시 돌리라고 한다.
그러면 백업에서 데이터베이스가 자동으로 복원된다.
백업이 필요 없어지면 `fly storage destroy`로 저장소를 지우고
`fly secrets unset`으로 비밀 값 다섯 개를 지운다.

### 시작 스크립트

`docker-entrypoint.js` 또는 `dbsetup.js`가 만들어져 아래 일을 순서대로 한다.

1. 데이터베이스 위치에서 볼륨으로 심볼릭 링크를 만든다. 로컬 개발과 테스트는
그대로
   하고 운영에서만 영속성을 얻는다.
2. 데이터베이스가 없으면 Litestream에서 복원한다.
3. 데이터베이스 마이그레이션을 실행한다.
4. 데이터베이스가 없었다면 시드 명령을 실행한다.
5. `litestream replicate`를 띄워 데이터베이스를 연속 복제한다.
6. 애플리케이션을 시작한다.

프레임워크에 따라 다른 일을 더 할 수 있고 필요하면 스크립트를 고쳐 쓰라고
한다.

## 비평

### 근거 없는 성능 수치

글머리의 10배에서 600배라는 수치는 어떤 부하와 구성에서 누가 잰 것인지 적혀 있지
않고 출처 링크도 없다.
폭이 60배에 이르는 것은 조건에 따라 결과가 크게 달라진다는 뜻이다.
이 수치는 SQLite가 네트워크 왕복이 없는 내장 데이터베이스라는 이유로 읽기 지연이
짧아지는 사정을 설명하는 데에는 쓸 수 있어도, 자신의 앱에서 얼마나 빨라질지의
근거로 삼기는 어렵다.

### 복구에서 잃는 구간이 적혀 있지 않다

복구 절차는 머신과 볼륨을 지우고 다시 배포하는 것으로 짧게 적혀 있다.
Litestream이 연속 복제를 한다고 하지만 장애 시점과 복원된 시점 사이에 잃을 수
있는 쓰기가 얼마인지는 이 글에 없다.
볼륨이 10GB 한도(`auto_extend_size_limit`)에 닿은 뒤 무슨 일이 생기는지도 적혀
있지 않다.
두 값은 운영 계획에 필요한 숫자인데 글이 다루지 않는 부분이다.

### 한 머신이라는 제약과 해법의 거리

글은 단일 머신 제약의 해법으로 LiteFS의 읽기 복제본을 짧게 언급한다.
Fly.io의 LiteFS 문서는 LiteFS가 지원 범위 밖이라고 경고하고, 자동 중지와 함께
쓰면
데이터 손실이 날 수 있다고 적는다.
이 글의 `fly launch` 출발점이 LiteFS가 아니라 단일 머신과 Litestream이라는 점이
그 경고와 맞물린다.
LiteFS 쪽 내용은 별도 문서(LiteFS - Distributed SQLite)에 정리되어 있다.

## 기억할 원칙

### 배포 중단은 구조에서 나온다

한 머신에 하나의 SQLite 파일이 있으면 새 버전으로 바꾸는 사이에 요청을 받을 곳이
없다.
글은 이를 수백 밀리초로 보지만 마이그레이션이 길어지면 시작이 그만큼 늦어진다.
시작 스크립트가 마이그레이션을 서버 시작 때마다 돌리므로 긴 마이그레이션은
배포 중단 시간을 직접 늘린다.
이는 글의 구성에서 이끌어 낸 해석이다.

### 복구를 한 번 시험한다

글의 복구 절차는 간단하지만, 백업이 실제로 복원되는지는 직접 돌려 봐야 안다.
시작 스크립트는 데이터베이스가 없으면 Litestream에서 복원하도록 되어 있으므로
볼륨을 지운 시험용 머신에서 그 경로를 한 번 지나가 보면 복원 시간과 잃는 구간을
알 수 있다.
