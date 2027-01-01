# post-quantum cryptography 우선 전환 대상 성명

원문: [USG Follow-Up Joint Statement on Post Quantum Cryptography](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)

HN 토론: <https://news.ycombinator.com/item?id=51125560> (4점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=40034>

## 요약

2026년 12월 30일 미국 ODNI, ONCD, NSA, CISA,
NIST 등은 12월 2일 공동 성명의 후속 지침을 냈다.
미국의 frontier 초지능 연구소들이 일부 전통 public key cryptography에
위험이 되는 수학적 발견을 했다는 판단은 바뀌지 않았고,
전환의 긴급도와 우선순위를 높여야 한다고 말한다.
이번에는 먼저 옮겨야 할 algorithm을 구체적으로 적었다.

| 대상                                  | 요구하는 조치 |
| ------------------------------------- | ------------- |
| DSA                                   | 즉시 완화     |
| 폐기 대상 DH group(IKE 22, 23, 24 등) | 즉시 완화     |
| pairing 기반 elliptic curve 암호      | 즉시 완화     |
| P-384, P-521 외의 prime field curve   | 신속한 전환   |

마지막 항목에는 ECDH P-256, ECDSA P-256, Ed25519가 예로 나온다.
즉시 완화는 승인된 암호로 설정을 바꾸거나,
노출을 없애는 보완 통제를 두거나, 보호 계층을 더하는 것이다.
PQC로 바로 옮기기 어려우면 NIST의 개정 지침에서
아직 승인된 algorithm으로 옮기라고 한다.
국가 안보 system은 CNSA 2.0, 그것이 불가능하면 CNSA 1.0을 쓴다.

우선순위는 자산의 가치와 algorithm의 취약성에 더해 장기 기밀 data, 신뢰 기반과
인증에 쓰는 key, internet 노출 여부, 전환에 걸리는 시간을 보고 정한다.

## 분석

### 원칙에서 목록으로

12월 2일의 [공동 성명을 지지한 기업 성명](pqc-joint-statement.md)은
어떤 algorithm이 위협받는지 적지 않았다.
후속 지침은 이름과 순서를 붙여 담당자가 목록을 뽑을 수 있는 형태로 바꿨다.

### 양자 computer 일정과 다른 근거

지금까지의 PQC 전환은 장래의 양자 computer를 이유로 들었다.
이 성명은 이미 나온 수학적 발견을 이유로 든다.
그래서 “지금 수집해 나중에 해독”하는 위험뿐 아니라 서명과
인증의 현재 안전도 우선순위 기준에 들어간다.

### 일상 설정이 대상에 포함된다

dongho42는 얼마 전까지 GitHub의 SSH key 생성 안내가 기본으로 권하던 것이
ed25519였다며, 등록해 쓰는 사람은 교체를 고려하라고 알렸다.[^dongho42]
대상이 특수한 system이 아니라 개발자의 일상 key라는 뜻이다.

## 비평

### 발견의 내용이 없다

성명은 무엇이 발견됐는지, 실제 공격 비용이 얼마인지 밝히지 않는다.
받는 쪽은 위험의 크기를 스스로 판단할 수 없고 정부의 평가를 믿는 수밖에 없다.
공개 검증이 불가능한 근거로 큰 비용의 전환을 요구하는 만큼,
어느 수준까지 언제 공개할지가 함께 있어야 한다.

### 기한이 없다

“즉시”와 “신속히” 외에 날짜가 없다.
조직마다 해석이 달라지고 예산을 잡을 기준이 약하다.

### 대체 algorithm 안내의 빈틈

P-256과 Ed25519를 어디로 옮길지는 문맥마다 다르다.
protocol과 library가 PQC 서명을 아직 지원하지 않는 곳에서는 P-384 같은
중간 단계가 현실적인 선택인데, 성명은 상황별 경로를 참조 문서에 맡긴다.

## 인사이트

### 먼저 할 일은 교체가 아니라 재고 조사다

어디서 어떤 curve를 쓰는지 모르면 우선순위를 적용할 수 없다.
TLS 인증서, SSH key, code signing, token 서명,
VPN 설정을 algorithm 이름으로 검색할 수 있게 목록화하는 것이 첫 단계다.

### 교체 가능성이 자산이 된다

권장 algorithm이 다시 바뀔 수 있으므로, 특정 값을 code에 고정하지 않는
cryptographic agility가 이번 전환의 비용을 다음에 줄인다.

### 중간 단계에도 만료일을 둔다

승인된 전통 algorithm으로의 이동은 임시 조치다.
임시 설정에는 담당자와 다시 검토할 날짜를 적어 두지 않으면 그대로 남는다.

---

[^dongho42]: <https://news.hada.io/topic?id=40034#cid72652>
