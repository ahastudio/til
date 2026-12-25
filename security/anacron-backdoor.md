# Debian anacron 패키지의 백도어

원문: [backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/12)

HN 토론: <https://news.ycombinator.com/item?id=51041924> (464점, 127개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/4fbd1w/backdoor_upstream_anacron_since_dec_2025>

GN 토론: <https://news.hada.io/topic?id=39652>

## 요약

Google Security의 Charlie Schaezlein이
2026년 12월 24일 oss-security 메일링 리스트에 올린 보고다.
Debian 패키지를 감사하다가 anacron 2.3-46부터
2.3-53까지에 숨은 백도어를 찾았다고 알린다.
anacron은 꺼져 있던 컴퓨터가 다시 켜졌을 때 밀린 정기 작업을
실행하는 프로그램이며 root 권한으로 동작한다.

백도어는 `/tmp`에 놓인 4KB 파일 하나를 root로 실행한다.
아무 파일이나 실행하지는 않고,
코드에 숨겨 둔 SHA-256 해시와 일치하는 파일만 실행한다.
그 파일의 내용은 알려지지 않았고,
보고서는 추가 코드를 불러오는 첫 단계일 것으로 추정한다.

| 배포판                | 상태                                               |
| --------------------- | -------------------------------------------------- |
| Debian stable(trixie) | 2.3-43이므로 해당 없음[^dathery]                   |
| Debian testing, sid   | 영향 있음, 문제의 코드를 되돌린 버전 배포[^revert] |
| Ubuntu 26.04 LTS 이하 | 해당 없음[^ledkov]                                 |
| Ubuntu 26.10          | 데스크톱에 기본 설치되어 영향 있음[^cohen]         |
| Kali Linux            | 영향 있는 버전 포함[^dathery]                      |

## 분석

### 버그 보고에서 배포까지의 한 달

시작은 평범한 버그 보고였다.
2025년 11월 18일 한 사용자가 anacron의 오류 로그가 쏟아진다고
알리면서, 등록한 스크립트가 바뀌었는지 검사하는 기능을 요청했다.
maintainer는 로그 문제의 원인을 설명하고,
스크립트 검사는 더 어렵지만 생각해 둔 방법이 있다고 답했다.
그러자 보고자는 시간을 아껴 주겠다며 거의 완성된 패치를 보내겠다고 했다.[^bug]

패치는 12월 18일 2.3-46에 담겨 나왔다.[^bug]
파일 11개에 1,668줄을 더하고 183줄을 지우는 변경이었다.[^commit]
진짜 문제에 대한 진짜 답변이 먼저 오갔고,
백도어는 그 뒤에 붙은 부가 기능 속에 들어 있었다.

### 정상 기능으로 위장한 해시

공격자가 풀어야 할 문제는 설명하기 어려운 해시값을 소스 안에 두는 것이었다.
답은 해시를 다루는 기능을 제안하는 것이었다.
패치는 파일 해시를 검사하는 기능을 더하면서,
사용법을 알려 주는 오류 메시지 안에 예시 해시를 하나 적어 두었다.
그 예시가 실행할 파일을 가리키는 실제 값이었다.

나머지 조각도 저마다 이유가 있어 보인다.
메시지를 되읽는 해석 함수, 메일 헤더를 만드는 함수, 작업 목록을 도는 반복문의
조건이 나뉘어 있고, 합쳐져야만 숨은 작업이 실행되고 로그에서도 빠진다.
winter는 오류 메시지 속 해시가 사용 예시의 가짜 값으로 보이기 쉽다고
했고,[^winter] moltonel은 자신의 검토도
틀림없이 통과했을 것이라고 적었다.[^moltonel]

### 한 사람만 쓸 수 있는 열쇠

해시로 파일을 고정했기 때문에 다른 공격자가 이 백도어를 가져다 쓰기는 어렵다.
대신 쓰는 사람은 먼저 그 컴퓨터의 `/tmp`에 파일을 쓸 수 있어야 한다.
원격 침입 수단이 아니라, 이미 들어온 사람이
root가 되는 local privilege escalation이다.

그래서 목적에 대한 추측이 갈린다.
보안 연구자 Michal Zalewski는 긴 시간을 들인 누군가에게
매우 구체적인 목표가 있었을 것으로 본다.[^zalewski]
mzajc는 anacron이 주로 개인용 컴퓨터에 설치되는데, 그런 컴퓨터에는
권한을 얻는 더 쉬운 길이 있다는 점을 의문으로 남겼다.[^mzajc]
GitHub의 자동화 환경을 노렸다는 추측에는 oefrha가
서버용 Ubuntu에는 anacron이 없다고 반박했다.[^oefrha]

### 사용 흔적의 확인

영향받는 버전을 쓴다면 업데이트가 먼저다.
그다음 이미 쓰였는지를 살펴야 하는데,
4,096바이트짜리 파일을 찾는 방법으로는 놓칠 수 있다.
Shmulik Cohen의 시험에서는 실행된 뒤 anacron이 같은
파일에 메일 헤더를 덧붙여 크기가 약 4,300바이트로 늘었다.
다음 명령은 실제 해시가 적힌 헤더를 찾는다.[^cohen]

```bash
sudo grep -laF \
  'Message-ID:1_LbOyJPOl_kNlU008ZLv4k_Uym-q9aY08ZfuTlk0B0=' \
  /tmp/anacron-*
```

결과가 없다고 안심할 수는 없다.
공격자는 자기 파일을 지울 수 있고, `/tmp`는 재시작할 때 비워지는 경우가 많다.

## 비평

### 비어 있는 발견 경위

보고서는 백도어의 동작을 재현할 수 있을 만큼 자세히 적었지만,
어떻게 찾았는지는 Debian 패키지를 감사했다는 말뿐이다.
1년 동안 아무도 보지 못한 것을
찾아낸 방법이야말로 다른 배포판이 따라 할 수 있는 정보다.
자동 분석이었는지, 사람이 의심한 단서가 있었는지에 따라 다음 대책이 달라진다.

같은 감사에서 몇 개의 패키지를 살폈는지도 나오지 않는다.
이 사건이 드문 예외인지, 처음 드러난 하나인지 판단할 분모가 없는 셈이다.

### maintainer 개인에게 쏠리는 시선

HN에서는 이렇게 큰 변경이 왜 받아들여졌느냐는 비판이 많았다.
FigIcThi는 여덟에서 열 개의 패치로 나누었어야 한다고 보았고,
스크립트가 바뀌었는지 감시하는 일은 anacron의 몫이 아니라고 지적했다.[^FigIcThi]
변경의 크기와 필요성을 물었다면 멈출 수 있었다는 점에서 옳은 지적이다.

그렇다고 원인을 한 사람의 부주의로 정리하면 다음 사건을 막지 못한다.
Matthew Garrett은 maintainer를 탓하는 것이 합리적이지 않다고 썼다.[^garrett]
모든 패키지의 변경마다 두 사람의 승인을 요구할 인력도 없다고 보았다.
Collin Funk는 원 프로젝트의 활동이 멈춰 Debian이
사실상 새 본거지가 된 것이 아니냐고 물었다.[^funk]
그렇다면 배포판의 포장 담당자가 개발자와
검토자의 역할까지 혼자 맡고 있었던 것이다.

### 작은 피해라는 평가의 한계

ek는 신뢰할 수 없는 사용자를 컴퓨터에 들이지 않고
코드도 격리해 돌리는 환경이라면 별일이 아니라고 보았다.[^ek]
kiyurica는 많은 사람이 함께 쓰는
연구용 서버라면 사정이 다르다고 답했다.[^kiyurica]

피해 규모와 별개로, 이번 일은 공개된 절차를 거쳐 악성 코드가
배포판에 들어갈 수 있음을 보여 주었다.
같은 방법으로 원격 침입 기능을 넣지 못했을 이유는 분명하지 않다.
이번에 쓰인 기능의 위험보다 이번에 열려 있던 통로의 위험이 더 크다.

## 인사이트

### 도움이라는 위장

유지 관리가 힘든 프로젝트에서 가장 반가운 말은 고쳐 주겠다는 제안이다.
이번 공격은 그 반가움을 이용했다.
협박도 재촉도 없었고, 먼저 진짜 불편을 알린 뒤 해결책까지 들고 왔다.

여기서 배울 점은 기여자를 의심하라는 것이 아니다.
문제와 해결책을 따로 받아들이라는 것이다.
버그 보고는 고맙게 받되 해결 방법은 프로젝트가 정하고,
요청하지 않은 기능이 함께 오면 그 부분만 떼어 다시 묻는다.
Gigachad가 말한 것처럼 외부에서는 문제 설명만 받고
패치는 maintainer가 만드는 방식도 같은 원리다.[^Gigachad]

### 설명되지 않는 값에 대한 질문

사람은 긴 코드를 처음부터 끝까지 같은 집중력으로 읽지 못한다.
그러나 뜻을 알 수 없는 값의 목록은 짧다.
userbinator는 무작위에 가까운 문자열을 표시해 주는
간단한 스크립트만으로도 이 해시가 눈에 띄었을 것이라고 했다.[^userbinator]

검토 규칙으로 옮기면 간단하다.
변경에 들어온 모든 상수와 인코딩된 문자열은 어디서 왔고
어떻게 다시 만들 수 있는지 적게 한다.
예시로 쓴 해시라면 누구나 같은 값을 만들어 볼 수 있어야 한다.
이번 해시는 그 질문 하나에 답할 수 없었을 것이다.

### 검토자를 돕는 AI와 그 의존

Garrett은 이 패치를 중간급 LLM에 넣자 곧바로 의심스럽다는 답이 나왔고,
더 작은 모델은 소스 없이 실행 파일만으로 백도어를 찾았다고 적었다.
그러면서 자유 소프트웨어를 지키려고
폐쇄형 LLM에 기대는 것이 옳은지를 물었다.[^garrett]
formerly_proven은 노트북에서 도는 작은
모델도 약 5분 만에 이 패치를 의심했다고 전했다.[^formerly_proven]
그렇다면 폐쇄형 서비스에 기대지 않는 길도 있다.

다만 답을 아는 상태에서 문제의 패치만 골라 물은 결과라는 점을 기억해야 한다.
실제로 쓸모가 있으려면 수천 개의 정상 패치에서
잘못된 경보가 얼마나 나오는지도 알아야 한다.
배포판에 필요한 것은 모든 큰 변경을 같은
도구로 살피고 그 기록을 공개하는 절차다.

### 느린 배포의 방어 효과

Debian stable 사용자가 무사했던 이유는 누군가
막아서가 아니라 새 버전이 아직 도착하지 않아서였다.
시간은 다른 사람이 먼저 살펴볼 기회를 만든다.
하지만 이번에는 발견까지 1년이 걸렸고, 다음 stable에
포함되기 전에 찾은 것은 운이 따른 결과이기도 하다.

josephcsible은 느린 배포판이 뒤늦게 알려진 보안 수정을
오래 놓치는 대가를 치른다고 지적했다.[^josephcsible]
기다림은 누군가 그동안 살펴볼 때만 방어가 된다.
새 버전을 며칠 늦추는 정책을 쓴다면,
그 기간에 누가 무엇을 확인하는지도 함께 정해야 한다.

---

[^revert]: oss-security, [Re: backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/20), 2026-12-24

[^zalewski]: oss-security, [Re: backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/22), 2026-12-24

[^cohen]: oss-security, [Re: backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/24), 2026-12-24

[^funk]: oss-security, [Re: backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/25), 2026-12-24

[^ledkov]: oss-security, [Re: backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/25/1), 2026-12-25

[^bug]: Debian Bug Tracking System, [#1120956 - anacron: Add support for checking scripts](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1120956), 2025-11-18

[^commit]: Debian Salsa, [add support for checking scripts (2ae4c002)](https://salsa.debian.org/debian/anacron/-/commit/2ae4c0027845700e4ac8a9031c1804a0b318c8eb)

[^garrett]: Matthew Garrett's Blog, [Anacron was backdoored, what now](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/), 2026-12-24

[^winter]: <https://lobste.rs/s/4fbd1w/backdoor_upstream_anacron_since_dec_2025#c_xdzdb5>

[^moltonel]: <https://lobste.rs/s/4fbd1w/backdoor_upstream_anacron_since_dec_2025#c_s7djcf>

[^ek]: <https://lobste.rs/s/4fbd1w/backdoor_upstream_anacron_since_dec_2025#c_crhrdk>

[^kiyurica]: <https://lobste.rs/s/4fbd1w/backdoor_upstream_anacron_since_dec_2025#c_ecpuxv>

[^dathery]: <https://news.ycombinator.com/item?id=51043078>

[^mzajc]: <https://news.ycombinator.com/item?id=51044874>

[^oefrha]: <https://news.ycombinator.com/item?id=51045570>

[^FigIcThi]: <https://news.ycombinator.com/item?id=51043925>

[^Gigachad]: <https://news.ycombinator.com/item?id=51044546>

[^userbinator]: <https://news.ycombinator.com/item?id=51046776>

[^formerly_proven]: <https://news.ycombinator.com/item?id=51044020>

[^josephcsible]: <https://news.ycombinator.com/item?id=51044563>
