# ConfusedTCP 리눅스 커널 취약점

원문: [CVE-2026-157840 “ConfusedTCP”: Linux remote kernel memory corruption on default configuration from v3.6 (2012-09-30) to v7.4](https://www.openwall.com/lists/oss-security/2026/12/29/9)

HN 토론: <https://news.ycombinator.com/item?id=51109304> (102점, 15개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/0jq2xi/oss_security_cve_2026_157840_confusedtcp> (3점, 0개 댓글)

## 요약

Juan Agustin Niccolini는 oss-security 목록에
Linux TCP/IP 스택의 타입 혼동(type confusion) 결함을 알렸다.
IPv4 ICMP 오류를 처리하는 코드가 찾은 소켓이 IPv6 통신 중인지 확인하지 않는다.
원격의 인증되지 않은 공격자가 커널 메모리를 손상시킬 수 있다.

| 항목   | 내용                                |
| ------ | ----------------------------------- |
| 대상   | IPv4와 IPv6를 함께 지원하는 서버    |
| 영향   | 최소 커널 패닉, 최대 코드 실행      |
| 수정   | 7.4, 7.3.11, 6.18.71                |
| 미수정 | 2026-12-29 기준 6.12, 6.6, 6.1      |
| 발견   | Hyunwoo Kim, Juan Agustin Niccolini |

기본 설정의 공격은 해시 충돌이나 SYN 쿠키를 먼저 맞혀야 한다.
Ubuntu 24.04의 가상 머신에서 쿠키 경로는 48분 만에 패닉을 냈다.
코드 실행은 KASLR을 끈 실험 환경에서 보였고,
증명 코드와 실행 기법은 아직 공개되지 않았다.

### 임시 완화

출발지와 목적지가 `127.0.0.6`인 패킷을 인용한 ICMPv4 도달 불가 오류를 차단한다.
메일 보관소 화면에서는 명령 일부가 가려지므로
jwilk가 적은 다음 형태를 확인해 쓴다.[^jwilk]

```bash
sudo iptables -I INPUT ! -i lo -p icmp --icmp-type destination-unreachable \
  -m u32 --u32 "0>>22&0x3C@20=0x7f000006" -j DROP
```

포트 없이 만든 UDP/IPv6 기반 L2TP 터널은 위 규칙으로 막히지 않는다.
`sudo sysctl -w net.ipv4.ip_no_pmtu_disc=2`는 세 경로를 모두 막지만
경로 MTU 탐색을 꺼서 성능 저하나 연결 멈춤이 생길 수 있다.
두 조치는 재부팅하면 사라진다.

## 분석

### 두 주소 체계를 겸하는 소켓

IPv6 연결의 IPv4 주소 칸에는 자리표시 값이 들어간다.
위조한 오류가 그 값을 인용하면 IPv6 소켓에 IPv4 경로가 저장되고,
다음 전송에서 더 큰 구조체로 읽혀 범위를 벗어난다.
wahern은 OpenBSD가 IPv6 소켓의 IPv4 사용을 아예 없앤 일을 든다.
[^wahern]

## 비평

### 패치보다 앞선 공개

안정 분기 일부에 수정이 없는 상태에서 공개돼,
cotillion은 방화벽 규칙을 일괄 배포할 수 있으면 괜찮다고 보지만
__bjoernd는 장기 지원 커널의 패치를 기다리지 않은 점을 비판한다.
[^cotillion][^bjoernd]

### 위험의 크기

원격 코드 실행은 KASLR을 끄고 해시 충돌을 미리 준 조건이었다.
실제 서버에서 충돌을 알아내는 데에는 평균 16.1시간이 걸렸다고 한다.
패닉 위험과 코드 실행 위험은 구분해 평가해야 한다.

## 인사이트

### 컨테이너마다 규칙을 확인한다

p_okafor는 호스트의 `INPUT` 규칙이 현재 네트워크
네임스페이스에만 적용된다고 주의를 준다.[^okafor]
자기 IPv4 주소로 닿는 컨테이너에도 조치가 필요하다.

### 배포판의 상태 페이지를 기준으로 삼는다

커널 버전 번호만으로는 백포트 여부를 알 수 없다.
Joel_Mckay가 안내한 것처럼 배포판의 CVE 추적 페이지를 확인한다.[^joel]

---

[^jwilk]: <https://news.ycombinator.com/item?id=51109588>

[^wahern]: <https://news.ycombinator.com/item?id=51109623>

[^cotillion]: <https://news.ycombinator.com/item?id=51110776>

[^bjoernd]: <https://news.ycombinator.com/item?id=51111205>

[^okafor]: <https://news.ycombinator.com/item?id=51111126>

[^joel]: <https://news.ycombinator.com/item?id=51110829>
