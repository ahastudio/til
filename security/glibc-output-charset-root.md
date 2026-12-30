# glibc OUTPUT_CHARSET 권한 상승 취약점

원문: [glibc local root bug, CVE-2026-136270](https://wakefield.co/research/glibc-local-privilege-escalation)

HN 토론: <https://news.ycombinator.com/item?id=51109070> (403점, 112개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ldpnxo/glibc_local_privilege_escalation_bug> (6점, 0개 댓글)

## 요약

Wakefield는 대부분의 Linux에서 일반 사용자가 비밀번호 입력 전에
root를 얻을 수 있었던 glibc 취약점 CVE-2026-136270을 설명한다.
`su` 같은 setuid 프로그램의 오류 메시지 문자 집합을
사용자가 환경 변수로 정할 수 있었던 것이 출발점이다.

### 결합한 세 가지

| 시점   | 변화                                                                    |
| ------ | ----------------------------------------------------------------------- |
| 1999년 | gettext가 `OUTPUT_CHARSET`을 setuid 여부를 따지지 않고 읽음             |
| 2000년 | UTF-7 변환기가 추가됐고, 문자열 끝의 널(null) 문자를 그대로 넘기지 않음 |
| 2020년 | 문자 집합 이름 해석기가 임시 사본을 힙에 만들면서 공격자의 값이 남게 됨 |

UTF-7로 바꾼 번역문은 끝이 제대로 닫히지 않는다.
`getopt`는 번역문을 `fprintf`의 서식 문자열로 넘기므로,
뒤에 남은 공격자의 값이 서식 문자열(format string)로 해석된다.

### 영향 조건

- glibc를 쓰는 시스템
- 공격에 쓰이는 두 변화가 들어간 버전(RHEL 8과 Debian 11은 백포트로 포함)
- 적어도 한 언어의 번역 파일이 설치된 상태

글은 Debian, Ubuntu, RHEL, Fedora, Amazon Linux,
openSUSE, Arch에서 root를 얻었다고 밝힌다.
Alpine 같은 musl 기반 시스템과 번역을 뺀 대부분의
컨테이너 이미지는 해당하지 않는다.
다만 공식 `postgres`, `postgis` Docker 이미지는 번역을 설치하므로,
`COPY ... TO PROGRAM`을 실행할 수 있는 사용자가
컨테이너 안에서 root가 될 수 있다고 한다.

### 조치

배포판 패키지 관리자로 glibc를 갱신한다.
수정본은 2026년 12월 8일에 배포됐다.
패치는 `OUTPUT_CHARSET`을 setuid 프로그램 시작 전에 지우는 목록에 넣고,
보안 모드에서는 gettext가 이 값을 읽지 않게 한다.

## 분석

### 각각은 그럴듯했던 결정의 결합

1999년의 누락, 2000년의 변환기 동작,
2020년의 해석기 교체는 따로 보면 권한 상승으로 보이지 않는다.
`LANGUAGE`는 1998년에 setuid 검사를 받았지만
바로 옆의 `OUTPUT_CHARSET`은 빠졌다.
거부 목록(denylist) 방식은 새 변수가 생길 때마다 누군가 기억해 추가해야 한다.

### 에이전트가 찾은 결함

Wakefield는 에이전트가 오류 옵션 출력을 시험하다가 이상한 값을 발견했고,
Debian 12에서 약 두 시간 만에 root 셸을 얻었다고 적는다.
출력에 섞인 표식 하나를 끝까지 추적한 점이 핵심이다.

## 비평

### 읽기 어려운 설명

HN에서는 글이 AI가 쓴 것처럼 난해하다는 불만이 컸다.
layer8과 ulrikrasmussen은 문장만으로는 흐름을 따라가기 어렵다고 적고,
[^layer8][^ulrikrasmussen]
aftbit은 glibc 보안 권고문이 훨씬 읽기 쉽다고 비교한다.[^aftbit]
관리자가 필요한 대상 버전과 조치는 글의 뒤쪽에 있다.

### 성공률의 의미

글은 시스템마다 몇 번에 한 번 성공하는지를 제시한다.
낮은 성공률도 실패한 시도는 프로그램이 종료될 뿐이어서
반복할 수 있으므로, 방어 판단에서는 낮은 위험으로 볼 수 없다.

## 인사이트

### setuid 경계의 환경 변수는 허용 목록으로

권한이 바뀌는 경계에서는 지울 것을
나열하기보다 남길 것을 정하는 설계가 누락에 강하다.
실행 중인 시스템에서는 필요 없는 setuid 비트를 줄이는 것도 도움이 된다.

### 형식 문자열은 데이터가 될 수 없다

BoppreH는 문자열 연산이 곳곳에서 겹친 것이 문제라고 본다.[^boppreh]
번역 파일이 신뢰된 것이어도 변환을 거친 결과는 다를 수 있으므로,
서식 문자열은 상수로 두고 메시지는 `%s`의 인자로 넘겨야 한다.

---

[^layer8]: <https://news.ycombinator.com/item?id=51109631>

[^ulrikrasmussen]: <https://news.ycombinator.com/item?id=51109804>

[^aftbit]: <https://news.ycombinator.com/item?id=51109794>

[^boppreh]: <https://news.ycombinator.com/item?id=51109974>
