# PackeTracing 시각화 학습 사이트

<https://packetracing.4d4cat.com/>

<https://github.com/4catHub/PacketTracing>

Show GN: [packetracing - 시각화 디자인을 통한 워크플로우 이해하기](https://news.hada.io/topic?id=39478)

## 소개

PackeTracing은 네트워크, 분산 시스템, 보안 공격, 장애, 알고리즘,
아키텍처를 움직이는 그림과 한국어 해설로 익히는 웹사이트다.
만든 사람은 신입에서 주니어, 주니어에서 시니어로 넘어갈 때 공부하게 되는
알고리즘과 system design을 글이 아니라 흐름으로 이해하도록 정리했다고 소개한다.
시스템 설계 면접을 준비하는 해외 사이트 ByteByteGo를 benchmark로 삼았다.

회원 가입 없이 볼 수 있고, Google AdSense와 Kakao AdFit 광고를 싣는다.
source는 TypeScript로 작성되어 GitHub에 공개되어 있으며,
저장소에 license 표시는 없다.
오류 제보는 GitHub Issues로 받는다.

## 수록 주제

| 분류     | 수  | 예                                                       |
| -------- | --- | -------------------------------------------------------- |
| 네트워크 | 36  | HTTPS handshake, 카드 결제, OAuth, CDN cache, 2PC와 Saga |
| 알고리즘 | 20  | 정렬, Dijkstra, B+ Tree, Trie, Bloom Filter, scheduling  |
| 공격기법 | 8   | Log4Shell, PHP2Shell, ransomware, 공급망 공격, Java CVE  |
| 아키텍처 | 4   | Rust 전환, Instagram, Shopify, 문자와 알림톡 발송        |
| 장애     | 1   | Use After Free                                           |

네트워크 분류에는 엄밀한 의미의 network가 아닌 주제도 함께 있다.
번역기의 동작, 문서의 PDF 변환, CAPTCHA,
의사결정 모델(decision model) 같은 것이다.

## 페이지 구성

한 주제는 대체로 다음 순서로 되어 있다.

1. 단계별 상태를 보여 주는 시각화
2. 개념과 trade-off를 설명하는 개요
3. 번호를 매긴 핵심 단계와 한 줄 핵심 정리
4. 실무 적용 분야
5. 참고 자료와 연관 글

아키텍처 주제는 전체 구성 요소를 한 장면에 놓고,
국내외 도입 사례를 출처와 함께 붙인다.
사이트는 시각화가 학습용으로 단순화한 모델이며,
실제 구현은 기술과 환경에 따라 다르다고 밝힌다.

## 눈여겨볼 글

### 카드 결제

49,000원짜리 상품을 사는 한 건을 주문 생성부터 정산까지 따라간다.
인증, 승인, 매입, 정산을 구분하고,
브라우저의 성공 URL을 결제 완료의 근거로 믿지 말라고 짚는다.
PG 승인과 상점 DB 저장이 하나의 transaction이 아니라는 점에서
출발해 멱등성(idempotency), webhook, Outbox를 이용한 복구로 이어 간다.
토스페이먼츠 형식을 예시로 삼되 어디까지가 설계 예시인지 표시해 둔다.

### 2PC와 Saga

두 방식을 구현 차이만이 아니라 사용자에게 약속하는 일관성의 차이로 설명한다.
timeout이 실패를 뜻하지 않는다는 점, 보상은 rollback이 아니라는 점,
2PC가 합의 알고리즘이 아니라는 점처럼 면접에서 자주 흐려지는 구분이 담겨 있다.

### Rust 전환

Python과 Java 서비스의 일부를 Rust로 옮기는 일반화된 설계를 다룬다.
application 10ms, DB 80ms, 외부 API 110ms인 200ms 응답에서
application만 10배 빨라져도 191ms라는 계산으로, 병목부터 재라고 말한다.

## 활용하기

- 면접이나 복습에는 시각화를 먼저 보고 흐름을 말로 설명해 본 뒤 개요를 읽는다.
- 카드 결제처럼 긴 글은 실패 scenario부터 골라 상태 전이를 따라간다.
- 보안 글은 영향 version을 공급자 공지에서 다시 확인하고 적용한다.
- 정렬과 protocol 글은 링크된 원 자료(RFC, 대학 강의)를 함께 읽는다.

## 비평

### 글마다 깊이와 근거의 차이가 크다

카드 결제나 Java 보안 글은 조건과 예외를 촘촘히 나누고 링크를 여러 개 단다.
반면 69개 주제 가운데 40개는 외부 참고 링크가 하나 이하다.
독자는 어느 글이 충분히 검토되었는지 겉으로 구분하기 어렵다.
글마다 작성일과 수정일, 확인한 version을 붙이면 도움이 된다.

### HTTPS 글은 서버가 key를 가졌다는 증명을 빠뜨린다

핵심 단계는 client가 CA 공개키로 인증서를 검증하면
session key를 유도하는 것으로 설명한다.
TLS 1.3에서 서버는 CertificateVerify message로 handshake 내용에
서명해 인증서의 개인키를 가졌음을 증명한다(RFC 8446).[^rfc]
인증서는 누구나 복사할 수 있으므로, 이 단계가 없으면
중간자 공격을 막는 이유를 설명할 수 없다.
시각화에는 CA가 신원 검증에 참여하는 것처럼 그려져 있지만,
본문이 말하듯 검증은 browser에 내장된 root 인증서로 local에서 이루어진다.
핵심 단계의 인증 서버라는 표현도 web server가 더 정확하다.

### 요약 목록이 본문보다 단정적이다

quick sort 본문은 병합 정렬보다 항상 빠른 것은 아니라고 설명한다.
그런데 적용 분야에는 평균 case 최고 성능이라고
적고, database index 구축까지 예로 든다.
CAP 글도 본문에서는 제품을 CP와 AP 둘로 고정할 수 없다고
하면서, 아래에서는 제품 이름을 두 범주에 배정한다.
짧은 요약만 외우는 독자에게는 본문의 조건이 전달되지 않는다.

## 기억할 원칙

### 그림은 흐름을, 조건은 본문과 원 자료로

단계가 움직이는 그림은 순서를 빨리 익히게 한다.
대신 어떤 조건에서 그 순서가 성립하는지는 그림에 다 담기지 않는다.
그림으로 뼈대를 잡고, 보안과 분산 시스템처럼 예외가
중요한 주제는 표준 문서까지 확인하는 편이 안전하다.

---

[^rfc]: IETF, [The Transport Layer Security (TLS) Protocol Version 1.3](https://datatracker.ietf.org/doc/html/rfc8446), 2018-08-10
