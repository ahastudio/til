# OpenSSH composite signature 지원

<https://www.openssh.com/>

<https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94>

HN 토론: <https://news.ycombinator.com/item?id=50781297> (412점, 159개 댓글)

## 소개

OpenSSH-portable 저장소의 커밋 하나로,
ML-DSA 87과 ECDSA P-384를 묶은 composite signature 키 유형을 추가한다.
2026년 12월 5일에 djm이 올렸고 ok는 markus가 했다.
커밋 메시지는 draft-ietf-sshm-composite-sigs-01에
기반한 `ssh-mldsa87-p384` 서명과 짝이 되는 `ssh-mldsa87-p384-cert` 인증서
유형을 추가한다고 적고, 아직 기본으로 켜지지 않는다고 밝힌다.
README는 이 저장소를 OpenBSD OpenSSH의 포트라고 소개하며 openssh.com을 가리킨다.

변경은 19개 파일에 110줄이 늘고 51줄이 줄었다.
`libcrux-mlkem-mldsa.c`에서는 `#if 0`으로 막혀 있던 ML-DSA 87의 키 생성,
서명, 검증 함수가 활성화된다.
`ssh-mldsa-eddsa.c`는 기존의 ML-DSA 44와 Ed25519 composite signature 구현을
공유하는 쪽으로 손질되고, `ssh-mldsa-ecdsa.o`가 빌드 목록에 새로 들어간다.
`sshkey.c`는 새 키 유형 구현을 등록하고 일반 키와 인증서 키를 서로 대응시킨다.

사용자 쪽 표면도 함께 늘었다.
`ssh-keygen`은 `-t` 값에 `mldsa87-p384`를 받고,
`ssh-keyscan`은 기본 조사 대상에 이 유형을 넣고, `ssh-add`와 `authfd.c`,
`ssh-keysign`, `sshd`, `ssh`가 새 유형을 알아본다.
호스트 키는 `ssh_host_mldsa87_p384_key`,
사용자 키는 `~/.ssh/id_mldsa87_p384` 경로를 쓴다.

## 비평

### 아직 꺼져 있다는 점

커밋은 지원을 넣을 뿐 기본값을 바꾸지 않는다.
사용자가 키를 만들고 서버 설정에 넣어야 쓰이므로 이 변경이 생태계에
미치는 영향은 서버와 클라이언트가 함께 지원하기 시작한 뒤에 나타난다.
같은 시기의 다른 커밋이 기본 키 유형을 ECDSA P-384로 바꾸는 것이어서
HN에서 ChrisArchitect가 연결해 둔 두 변경은 방향이 같다.[^ChrisArchitect]
이 둘이 한 흐름인지는 커밋 메시지에 적혀 있지 않다.

### 한꺼번에 바뀌는 것들의 위험

imrehg는 HN에서 이런 변화가 오래 기다린 환영할 일이지만 많은 프로젝트가
한꺼번에 많은 것을 바꾸면 실수가 생길 확률이 작지 않다고 적었다.[^imrehg]
cyphar는 구현 문제와 부채널은 이 단계에서 피할 수 없다고 보았다.
Java의 서명 검증 오류(2022)와 PuTTY의 키 노출 오류(2024)처럼 형식 검증된 구현이
있어도 ECDSA 구현 버그가 지금도 나오고 있다는 이유를 든다.[^cyphar]
composite signature는 한쪽이 깨져도 다른 쪽이 남도록 설계된 것이지만
구현의 오류는 두 알고리즘 어느 쪽에서도 새로 생길 수 있다.

## 인사이트

### composite signature가 값을 치르는 곳

dannyw는 HN에서 복합 MLDSA87-P384가 훌륭하다며
NSA와 NIST가 왜 오랫동안 하이브리드와 복합에
강하게 반대했는지가 언젠가 밝혀질지 모르겠다고 적었다.[^dannyw]
mpyne는 복합이 키와 서명 크기, 처리 시간을 대략 두 배로
만드는 것 아니냐고 물었고, kbolino는 시간만 그렇고
ML-DSA-87의 키와 서명은 아주 커서 NIST의 ECDSA 곡선 셋과
EdDSA 곡선 둘과 큰 RSA 키를 모두 붙여도 두 배가 안 된다고 답했다.[^kbolino]
그러므로 복합의 추가 비용은 크기보다 처리 시간 쪽에 있고,
SSH처럼 연결 때마다 한 번 서명하는 쓰임에서는 크기보다 이 점이 덜 문제가 된다.

### 하드웨어 키가 먼저 따라올 것인가

alexboehm은 두 원시 알고리즘이 Apple의 Secure Enclave에서
지원되어 하드웨어에서 키가 새어 나가지 않게 쓸 수 있다고 적었다.[^alexboehm]
bitanarch는 Yubikey의 PQC 베타 프로그램이 ML-DSA 지원을 더한다고
알렸고,[^bitanarch] cloudbonsai는 새 세대 YubiKey가 개발 중이며
기존 키에서는 쓸 수 없다고 정리했다.[^cloudbonsai]
ozim은 키를 여러 개 쓰는 사람과 직원 200명의 키를
바꿔야 하는 조직의 교체 비용을 걱정했다.[^ozim]
소프트웨어가 먼저 새 서명을 지원하면
하드웨어 키 교체 시기가 사용자에게 선택지로 남는다.
composite signature는 한동안 소프트웨어 키와
하드웨어 키가 다른 속도로 옮겨 가는 공백을 메운다.

---

[^ChrisArchitect]: <https://news.ycombinator.com/item?id=50781681>

[^imrehg]: <https://news.ycombinator.com/item?id=50781468>

[^cyphar]: <https://news.ycombinator.com/item?id=50784041>

[^dannyw]: <https://news.ycombinator.com/item?id=50781719>

[^kbolino]: <https://news.ycombinator.com/item?id=50784508>

[^alexboehm]: <https://news.ycombinator.com/item?id=50781509>

[^bitanarch]: <https://news.ycombinator.com/item?id=50781543>

[^cloudbonsai]: <https://news.ycombinator.com/item?id=50782098>

[^ozim]: <https://news.ycombinator.com/item?id=50782806>
