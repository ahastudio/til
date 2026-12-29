# AirDrop 0-click 공격 체인

원문: [AirDrop Me If You Can](https://calif.io/research/airdrop)

HN 토론: <https://news.ycombinator.com/item?id=51043148> (456점, 135개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/vzghrd> (17점, 1개 댓글)

GN 토론: <https://news.hada.io/topic?id=39665>

## 요약

Calif의 Stefan Esser가 2026년 12월 24일에 공개한 연구다.
Apple이 며칠 전 고친 TLS 결함 CVE-2026-114015를 이용하면,
AirDrop이 `Contacts Only`인 iPhone에도
사용자의 조작 없이 파일을 열게 할 수 있다는 내용이다.
시연은 iOS 27.3의 iPhone 18 Pro에서 다섯 단계로 이어진다.

1. TLS 결함으로 공격자의 laptop이 전화 주인으로 인정받는다.
2. AirDrop이 PDF를 받아 바로 연다.
3. PDF가 viewer의 취약점을 공격한다.
4. 다음 단계가 viewer의 sandbox를 벗어난다.
5. kernel 공격이 전화를 장악한다.

뒤의 세 단계는 Calif가 직접 만든 exploit이고 상세는 공개하지 않았다.

### TLS 결함

Apple의 BoringSSL 연결 code는 상대가
보낸 certificate 가운데 해석에 실패한 것을 건너뛰었다.
BoringSSL은 첫 certificate에서 public key만 느슨하게 읽어 handshake 서명을
검증하지만, Apple의 parser는 전체를 엄격하게 읽는다.
그래서 자신의 key를 넣고 serial number를 40 byte로
망가뜨린 certificate 뒤에 다른 사람의 진짜 certificate를 붙이면,
서명은 공격자의 key로 통과하고 신원은 다른 사람의 것으로 읽힌다.
수정은 첫 certificate의 해석 실패를 치명적 오류로 바꾼 것이다.

### 필요한 재료

공격자에게는 피해자의 전화가 신뢰하는 계정의
certificate와 validation record가 필요하다.
둘 다 비밀이 아니며, 연락처에 있는 사람은 요청 한 번으로 상대의 것을 받는다.
같은 계정의 기기로 인정되면 파일이 묻지 않고 열린다.
연락처의 계정으로 가장하면 평소처럼 수락 창이 뜬다.

### 패치 뒤에도 남는 문제

AirDrop의 private key는 Secure Enclave에 있지 않아,
`sharingd` 안에서 code를 실행하면 꺼낼 수 있다.
Calif는 훔친 key와 record로 iOS 27.3.1 기기에도 PDF를 자동으로 열게 했다.
record는 30일 동안 유효하고, 침해한 기기에서는 새로 발급받을 수 있다.
연락처도 아닌 낯선 사람이 쓸 수 있는 별도의 bug도
27.3.1에 남아 있어 Apple에 신고하는 중이라고 한다.

### 권장 조치

- 같은 계정의 모든 기기를 iOS 27.3.1로 올린다.
- 올릴 수 없는 기기는 AirDrop을 `Receiving Off`로 둔다.
- Lockdown Mode를 켜면 자동 수락이 막힌다.
- 예상하지 않은 AirDrop 요청은 수락하지 않는다.

침해 흔적으로는 unified log의 `Failed to extract certificate #0`을 든다.
27.3 이하에서는 뒤에 계정 일치와 수락 log가 이어지는지 확인하고,
27.3.1에서는 fatal alert로 끝나면 시도가 실패한 것이다.

## 분석

### 두 parser의 해석 차이

이 결함은 암호 algorithm이 아니라 같은 입력을 두 code가 다르게 읽는 데서 생겼다.
key를 검증한 certificate와 이름을 읽는
certificate가 같은지 확인하는 곳이 없었다.
원문에 따르면 이전 coreTLS는 하나라도 해석에 실패하면 목록 전체를 버렸다.
library를 바꾸며 생긴 관대한 처리가 인증의 전제를 깬 셈이다.

### 신뢰 범위의 크기

피해가 커지는 지점은 같은 계정의 기기를 다시 묻지 않고 믿는 설계에 있다.
TLS 결함을 고쳐도 key를 훔친 공격자는 같은 신뢰를 그대로 쓴다.
기기 하나의 침해가 계정의 모든 기기로 번질 수 있으므로,
패치와 별개로 자동으로 열기라는 동작이 검토 대상이다.
musicale도 문서를 자동으로 여는 것은 온당한 정책이 아니며
private key는 Secure Enclave에 두는 편이 맞지 않느냐고 물었다.[^musicale]

## 비평

### 공개하지 않은 세 단계

viewer 공격, sandbox 탈출, kernel 공격은 영상으로만 제시된다.
bethekidyouwant는 나머지 단계가 믿어 달라는 수준이고
광고라고 보았다.[^bethekidyouwant]
dannyw는 Calif의 실력으로 보아 체인이
있다는 것은 의심하기 어렵다고 반박했다.[^dannyw]
TLS 결함과 신원 위조는 code와 log로 설명되어 있어 따져 볼 수 있지만,
장악까지의 전 과정은 외부에서 확인할 근거가 없다.

### 0-click 범위의 조건

제목의 0-click은 같은 계정의 certificate를 가진 경우에 성립한다.
연락처로 가장하는 경로에서는 사용자가 수락해야 한다.
낯선 사람의 공격은 별도 bug를 전제로 하며 내용이 없다.
`Contacts Only`인 모든 iPhone이 지나가는 누구에게나 장악된다고
읽으면 원문의 근거보다 넓다.
milkshakes는 여러 exploit을 남겨 둔 채 공개한 방식이
매우 무책임하다고 비판했다.[^milkshakes]

## 인사이트

### 갱신 대상은 계정 전체

이 사례에서는 주로 쓰는 전화만 올려서는 충분하지 않다.
조직이라면 같은 Apple Account에 묶인 오래된 iPad와
시험용 기기까지 목록으로 만들고, 올릴 수 없는 기기는 AirDrop을 꺼야 한다.
침해가 의심되는 기기는 key가 새어 나갔을 수 있으므로
update만으로 끝났다고 보지 않는다.

### 인증 code의 관대한 처리

해석할 수 없는 항목을 건너뛰는 처리는 목록의
순서에 의미가 있으면 신원을 바꿀 수 있다.
certificate chain처럼 위치가 역할을 정하는 입력은 실패하면
전체를 거절하고, 망가진 첫 항목을 넣는 test를 두는 것이 안전하다.
cmcaine은 AirDrop보다 PDF에서 kernel까지 이어진다는 주장이 더 걱정스럽다고
했으므로,[^cmcaine] 전달 경로를 막은 뒤에도 viewer의 update는 따로 챙겨야 한다.

---

[^musicale]: <https://news.ycombinator.com/item?id=51045555>

[^bethekidyouwant]: <https://news.ycombinator.com/item?id=51044302>

[^dannyw]: <https://news.ycombinator.com/item?id=51045768>

[^milkshakes]: <https://news.ycombinator.com/item?id=51051529>

[^cmcaine]: <https://lobste.rs/s/vzghrd/airdrop_me_if_you_can#c_tqgyup>
