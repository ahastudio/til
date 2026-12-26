# NixOS 노트북의 nix-update 위장 백도어

원문: [Found a backdoor on my NixOS laptop disguised as a “nix-update” service?](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793)

HN 토론: <https://news.ycombinator.com/item?id=51050196> (378점, 246개 댓글)

## 요약

yueyinqiu가 2026년 10월 27일 NixOS Discourse에 올린 도움 요청이다.
자신의 NixOS 노트북에서 `nix-update`라는 이름의
백도어로 보이는 프로그램을 발견했다고 한다.
발견한 파일은 다음과 같고, 모두 home-manager가 관리하는 symlink가 아니었다.

- `~/.local/share/nix/nix-update`: 12MB 크기의 Go 바이너리
- `~/.config/systemd/user/nix-update.service`
- `~/.config/systemd/user/nix-update.timer`

yueyinqiu가 DeepSeek에 역공학을 맡긴 결과는 이 바이너리가
터널링 도구 ligolo-ng를 크게 고친 빌드라는 것이다.
garble로 난독화하고 TLS와 QUIC의 지문을 흉내 내며,
파일 업로드와 다운로드, 원격 실행, 포트 포워딩 기능을 갖췄다고 한다.
명령을 내려보내는 C2(command and control) 주소는
`pytorch-models-cdn.com`과 `139[.]180[.]189[.]72`이며,
이 IP는 2025년 1월부터 위협 정보에서 C2로 표시되었다고 한다.

설치 시각은 10월 22일 22시 04분부터 07분 사이로,
스크립트가 한꺼번에 실행한 형태였다.
bash 이력, SSH 로그인, cron,
프록시 로그에는 흔적이 없었고 auditd는 켜져 있지 않았다.
ClamAV는 이 파일을 감염으로 판정하지 않았다.
strace로 실행해 보니 서버에 접속해 등록 정보로 보이는 데이터를
주고받기를 약 300초 간격으로 세 번 반복한 뒤 종료했다고 한다.

yueyinqiu는 AI 중계 서비스를 쓰고 있었다고
밝혔지만, 이후 확인에서는 그 서비스의 문제를 찾지 못했다고 적었다.
키는 모두 교체했고, 10월 29일에는 `fwupd.service`가 정상 서비스가
아니라 악성 프로그램으로 보인다고 덧붙였다.
이 서비스의 첫 활동 기록이 10월 22일 0시 40분이어서
침투는 설치 시각보다 앞섰다는 판단이다.
11월 3일에는 시스템을 다시 설치했지만
어떻게 들어왔는지는 여전히 알지 못한다고 했다.

## 분석

### 도구 이름을 빌린 위장

파일 이름과 서비스 이름은 Nix 사용자가 그냥 지나치기 좋게 지어졌다.
jjmarr는 바이너리 경로가 `~/.local/share/nix/`라서 NixOS 전용은 아니어도
Nix 패키지 관리자 사용자를 겨냥한 것이 분명하다고 보았다.[^jjmarr]
jeremyjh는 이 위장이 대부분의 사람에게는 어설프다며,
감염 경로가 실행한 Nix flake일 것이라고 추측했다.[^jeremyjh]
VladVladikoff는 악성코드가 감염한 시스템에
맞춰 이름을 바꿀 수도 있다고 덧붙였다.[^VladVladikoff]

### 배포판의 문제와 사용자 권한의 문제

wint3rmute는 정적 링크된 Go 바이너리라면 어느 Linux에서도 감염될 수 있고,
공식 Nix 배포 경로가 공격받았다는 증거가 없다고 정리했다.[^wint3rmute]
NixOS에서 외부 바이너리가 실행되겠느냐는 의문에는 steinuil이 CGO 없이
컴파일한 Go 프로그램은 libc와 동적 링커 없이 동작한다고 답했다.[^steinuil]
NixOS의 선언적 설정은 관리 대상인 시스템 상태를 재현하지만,
사용자가 홈 디렉터리에 파일을 쓰고
user-level systemd 서비스를 등록하는 것까지 막지는 않는다.
이 사례의 파일들이 home-manager의 symlink가 아니라는 점이 발견의 단서가 되었다.

### 흔적이 없는 설치

yueyinqiu의 결론은 이미 시스템에서
실행 중이던 무언가가 조용히 설치했다는 것이다.
설치 흔적을 남기는 수단이
대부분 꺼져 있었거나 해당 경로를 지나지 않았기 때문이다.
AI 에이전트의 도구 호출을 통한 설치 가설은 Discourse와 HN 양쪽에서 거론되었다.
cannonpalms는 작성자가 중계 서비스의 혐의를 벗겼다고
적었지만,[^cannonpalms] gimlichgu는 사후에 로그를 살핀 것만으로는
혐의가 벗겨지지 않는다고 반박했다.[^gimlichgu]

## 비평

### 검증되지 않은 역공학 결론

기능 목록과 ligolo-ng 판정은 LLM이 낸 분석 결과이며,
바이너리의 해시나 샘플 분석 보고서는 제시되지 않았다.
이 판정이 틀려도 C2로 접속하는 정체불명의 상주 프로그램이라는
사실은 남지만, 무엇을 할 수 있었는지의 범위는 달라진다.
ClamAV의 미탐지는 새 위협이라는 증거가 되기 어렵다.
rcxdude는 ClamAV가 원래 Samba 공유의 Windows 바이러스를 검사하려고
만든 도구라 뻔한 바이러스 말고는 잘 잡지 못한다고 설명했다.[^rcxdude]

### 열린 채 남은 침투 경로

침투 경로는 끝까지 밝혀지지 않았다.
NotAShelf가 물은 서드파티 flake input과 NUR 사용 여부는 답이 분명하지 않고,
중계 서비스는 혐의를 벗었다는 쪽과 아니라는 쪽이 갈린다.
2026년 7월 17일에 생긴 `~/.sys1og.conf`는 내용이 UUID라는 것만 알려져 있다.
따라서 이 사례를 NixOS의 취약점이나 AI 에이전트의
사고로 분류하기에는 근거가 모자란다.

### 사후 대응의 순서

tguzik은 백도어를 발견했다면 그 설치 환경은 살릴 수 없으니 지우고
모든 키와 비밀번호를 교체하라고 조언했다.
yueyinqiu는 키를 교체했지만 재설치는 한동안 미뤘다.
게다가 `fwupd.service`처럼 더 이른 흔적이 나온 만큼,
교체한 키가 다시 같은 환경에서 사용되었다면 안전을 보장할 수 없다.

## 인사이트

### 선언적 설정과 비교할 수 있는 상태

tgulacsi는 Nix에서는 모든 것을 설정으로 관리하므로 store를 가리키는
symlink가 아닌 서비스와 실행 파일을 표시하면 된다고 제안했다.
이 검사는 악성코드의 서명을 몰라도 되고,
설정에 없는 상주 항목이라는 조건만 본다.
NixOS 사용자가 얻을 수 있는 실제 이점은 침투를 막는
것보다 벗어난 상태를 싸게 찾는 것에 있다.
`systemctl --user list-units`의 결과를 설정에서
생성한 목록과 주기적으로 비교하면 된다.

### 실행을 허용하는 위치의 제한

aendruk는 systemd 서비스에 `NoExecPaths`와 `ExecPaths`를
지정해 Nix store에서만 실행되게 한다고 소개했고,[^aendruk] winterqt는 `/nix`를
뺀 모든 곳을 `noexec`로 마운트하는 편이 실수가 적겠다고 답했다.[^winterqt]
서비스 단위 설정은 이번처럼 사용자가 새로 만든 unit에는 적용되지 않는다.
홈 디렉터리의 실행 자체를 막아야 같은 형태의 공격이 멈추며,
그 대가는 프로젝트 빌드 결과물을 바로 실행하지 못하는 것이다.

### 탐지 로그의 선행 조건

이 사례에서 가장 큰 공백은 침투 도구가 아니라 기록이다.
auditd가 켜져 있었다면 `nix-update`를 쓴 프로세스가 남았을 것이고,
중계 서비스 논쟁도 그 한 줄로 정리될 수 있었다.
에이전트를 쓰는 개발 환경이라면 에이전트의 도구 호출 기록과 운영체제의
프로세스 기록을 함께 남겨야 어느 쪽이 실행했는지를 가를 수 있다.

---

[^jjmarr]: <https://news.ycombinator.com/item?id=51051268>

[^jeremyjh]: <https://news.ycombinator.com/item?id=51051793>

[^VladVladikoff]: <https://news.ycombinator.com/item?id=51052015>

[^wint3rmute]: <https://news.ycombinator.com/item?id=51050895>

[^steinuil]: <https://news.ycombinator.com/item?id=51050786>

[^cannonpalms]: <https://news.ycombinator.com/item?id=51050772>

[^gimlichgu]: <https://news.ycombinator.com/item?id=51052253>

[^rcxdude]: <https://news.ycombinator.com/item?id=51052276>

[^aendruk]: <https://news.ycombinator.com/item?id=51051573>

[^winterqt]: <https://news.ycombinator.com/item?id=51052530>
