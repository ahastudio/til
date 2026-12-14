# Cosmopolitan Libc

<https://justine.lol/cosmopolitan/index.html>

<https://github.com/jart/cosmopolitan>

HN 토론: <https://news.ycombinator.com/item?id=50860580> (408점, 126개 댓글)

GN 토론: <https://news.hada.io/topic?id=38844>

## 소개

Cosmopolitan Libc는 C와 C++를 한 번 빌드해
어디서나 실행하는 언어로 만드는 프로젝트다.
Java와 비슷하지만 인터프리터나 가상 머신이 필요 없다.
표준 GCC와 Clang이 POSIX가 인정하는 폴리글랏(polyglot) 형식을 출력하도록
설정을 바꾸고, 그 결과물이 Linux, Mac, Windows, FreeBSD,
OpenBSD 7.3, NetBSD, BIOS에서 네이티브로 실행된다고 설명한다.
이 실행 파일 형식을 APE(Actually Portable Executable)라고 부른다.
저장소는 ISC 라이선스이고 C로 쓰였으며, 2020년 6월 15일에 만들어졌다.
2026년 12월 14일 기준 별 21,776개, 포크 805개,
열린 이슈와 pull request 합계 225건이다.
저장소의 `homepage` 필드는 비어 있다.

## 시작하기

README의 순서는 `cosmocc` 컴파일러 릴리스를 내려받아 압축을 풀고,
평범한 C 파일을 `cosmocc -o hello hello.c`로 빌드해 `./hello`로 실행하는 것이다.
런타임에는 개발자와 관리자에게 유용한 문제 해결 기능이 기본으로 링크되어 있다.
`./hello --strace`는 시스템 호출을 기록하고,
더 자세한 함수 호출 기록을 얻는 옵션도 있다.

## 릴리스 소식

### 5.0.0 (2026년 12월 10일)

릴리스 노트는 이번 버전이 cosmo의 품질을 크게 끌어올린다고 요약한다.[^r500]
가장 먼저 오래된 이상한 점을 고쳤다.
errno 값을 상수가 아닌 기호로 쓰던 방식을 상수로 바꿨고,
그 덕에 `case symbol:`에 대한 C/C++ 언어 변경은
필요 없어져 다음 릴리스에서 제거된다고 한다.
open 플래그(`O_CREAT` 등), 오류 번호(`EINVAL` 등),
시그널 번호(`SIGINT` 등)가 모두 상수가 되었다.

메모리 할당이 빨라졌다.
재시작 가능한 시퀀스를 쓰는 dlmalloc 래퍼와 `cosmo_mremap()` 요령 덕에
스레드 확장성이 있는 `malloc()`과 `realloc()`이 생겼고, Linux에서는
tcmalloc처럼 빠르며 큰 `realloc()`은 모든 플랫폼에서 비용이 없다고 한다.
TLS는 시작할 때 바이너리를 변형하지 않아도 되도록, 컴파일러가 낸 어셈블리를
고쳐 TLS 연산을 libc 함수 호출로 바꾸는 방식으로 ABI가 바뀌었다.

Windows 쪽 개선이 많다.
경로 처리가 나아졌고, 진짜 `vfork()` 구현과 더 빨라진 `fork()`,
SQLite에 필요한 신뢰할 수 있는 `fcntl` 파일 잠금, 관리자 권한 없는
심볼릭 링크 지원, 64개 이상 파일 디스크립터의 `poll()`과 `select()` 수정,
Windows 11 개발 드라이브를 위한 `$COSMOSDRIVE`가 들어갔다.

표준 API도 늘었다.
`open_memstream()`, C11 threads API, `arc4random()`,
`pthread_mutex_clocklock()`, `llround` 계열이 추가되었고,
`fscanf()`는 POSIX를 충족하게 되었다.
BSD 계열에서는 APE의 노트 정의가 더 분명해졌고
`clock_gettime()`이 boottime 차이를 보정한다.
HACL* 암호 라이브러리와 `cosmopolitan make`, `fasterzip`, `dedupe` 프로그램,
f2fs 지원, `cosmocc`의 `-msysv`와 `-mtinylinux` 플래그가 새로 들어왔다.
GCC 16.2와 LLVM 23으로 업그레이드되었고, 모든 시스템 호출 래퍼가
메모리 안전하게(잘못된 주소에는 EFAULT) 바뀌었다고 한다.

## 분석

### 하나의 바이너리라는 약속은 빈틈을 하나씩 메우는 일이다

여러 운영체제에서 같은 바이너리를 돌린다는
목표는 각 OS의 차이를 libc가 흡수해야 이뤄진다.
5.0.0의 변경 목록이 대부분 Windows, BSD, XNU의 세부 동작(파일 잠금,
시그널, 경로, 시계)을 맞추는 일이라는 점이 이를 보여 준다.
errno를 상수로 바꾼 일처럼 이식성을 위한 임시방편을
걷어내는 변화도 같은 방향이다.

### 성능은 이식성과 함께 따라와야 쓸 수 있다

`malloc()`이 느리다는 평가는 Cosmopolitan이 오래 받아 온 지적이었다.
5.0.0은 스레드 확장성과 `realloc()` 비용을 직접 다뤄,
실용 용도에서 걸림돌이던 부분을 손봤다.

## 비평

### 변경의 효과를 보여 주는 수치가 릴리스 노트에 없다

`malloc()`이 tcmalloc처럼 빠르다거나 프로세스 초기화가 빨라졌다는 문장은 있지만,
벤치마크 수치와 비교 조건은 노트에 나오지 않는다.[^r500]
커밋 목록과 변경 요약이 나열되어 있어서
어떤 변경이 호환성을 깨는지 읽기도 어렵다.
TLS ABI의 변경 같은 항목은 기존 빌드에
영향을 줄 수 있는데, 업그레이드 지침은 없다.

### 다른 libc를 대신하기에는 아직 거리가 있다는 사용 경험이 있다

HN에서 ClickHouse 쪽의 zX41ZdbW는 Cosmopolitan을 검토했지만,
완전 정적 빌드에는 패치한 Musl을 쓴다고 한다.
Musl은 문자열 함수, 할당자, DNS 리졸버, 일부 어셈블리를 손봐야 하는데,
Cosmopolitan의 문자열 함수를 가져오는 방안도 있었으나
아직 거리가 있다는 평이다.[^zX41ZdbW]
이는 대규모 프로젝트에 도입하는 문턱이 성능과 하드닝 요구에 있음을 보여 준다.

## 인사이트

### 임베디드 파일 시스템이 단일 바이너리 배포의 범위를 넓힌다

HN의 G4Vi는 v5에 바이너리 안의 zip 기반 파일 시스템에
들어 있는 실행 파일을 실행하는 기능이 들어갔다고 밝힌다.
다른 도구에 의존하는 프로그램도 호스트 환경에
그 도구가 없는 채로 단일 바이너리로 배포할 수 있고,
Linux에서는 memfd를 써서 디스크에 풀지 않는다는 설명이다.[^G4Vi]
단일 파일 배포의 약점이던 외부 의존성이 이 기능으로 줄어든다.

### 이식 가능한 바이너리는 에이전트가 만드는 작은 도구에도 맞는다

superkuh는 직접 쓰지 않을 코드라면 어디서나 도는 것을 쓰는 편이 낫다는
이유로 Cosmopolitan으로 AI와 함께 만드는 작업이 많아졌다고 한다.
nginx 설정 파일을 읽어 HTTP/1.0만 처리하는
임시 웹 서버 바이너리를 예로 든다.[^superkuh]
한편 amelius는 이것으로 Python을 컴파일해 어디서나 돌릴 수 있느냐고
묻고,[^amelius] mamcx는 Rust에서도 쓸 수 있게 되길 기다린다고 한다.[^mamcx]
geokon은 Graal 네이티브의 Cosmopolitan 지원이 JVM 언어를
다시 크로스 플랫폼으로 만들 수 있다는 점을 눈여겨본다.[^geokon]

---

[^r500]: GitHub, [Cosmopolitan 5.0.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0), 2026-12-10

[^zX41ZdbW]: <https://news.ycombinator.com/item?id=50861276>

[^G4Vi]: <https://news.ycombinator.com/item?id=50863320>

[^superkuh]: <https://news.ycombinator.com/item?id=50860921>

[^amelius]: <https://news.ycombinator.com/item?id=50861619>

[^mamcx]: <https://news.ycombinator.com/item?id=50861094>

[^geokon]: <https://news.ycombinator.com/item?id=50863321>
