# Claude Desktop 기기 검사 시험

트윗: [This was a test on some Claude Desktop accounts](https://twitter.com/addyosmani/status/2137276318526148657)

HN 토론: <https://news.ycombinator.com/item?id=51080837> (872점, 242개 댓글)

## 요약

Addy Osmani가 2026년 12월 28일에 올린 답글 트윗이다.
일부 Claude Desktop 계정에서 시험한 것으로, 정책에 어긋나는
계정 농장(account farm)과 접근 재판매를 잡기 위한 것이었다고 설명한다.
대화는 읽지 않았고 시험은 껐으며,
남용 방지에 넣기로 하면 동작 방식을 더 알리겠다고 한다.

앞선 트윗은 Claude Desktop에 Umber Finch라는 기기 검사 모듈이 있고,
Windows 판 오프라인 시험에서 시스템 조회 153번과
136개 항목의 보고서가 나왔다고 주장한다.[^WildVariable01]

| 주장된 수집 분야 | 예                                    |
| ---------------- | ------------------------------------- |
| 지역             | 언어, 지역 설정, 시간대               |
| 기기 식별자      | MachineGuid, 제품 ID, TPM 공개 키     |
| 하드웨어         | CPU, 메모리, 그래픽, 디스크, BIOS     |
| 네트워크         | 로컬 IP, 수신 중인 TCP 포트, DNS 설정 |

## 분석

회사 측 답은 검사의 존재를 부정하지 않고 목적과 범위를 설명한다.
HN의 tekacs는 255KB 암호화 바이너리가 함께 배포되었고,
서버가 켜면 복호화 키와 암호화된 보고가 오갔다고 설명한다.[^tekacs]
사용자는 무엇이 실행되고 전송되는지 확인하기 어렵다.

## 비평

트윗에는 수집 항목, 대상 선정 기준, 보관 기간,
사전 고지와 동의에 대한 설명이 없다.
대화를 읽지 않았다는 말은 기기 정보 수집의 문제에 답하지 않는다.

HN 제목의 「트로이 목마」는 다툼이 있다.
varenc는 임의 코드를 원격 실행할 수 있어야 트로이 목마이며,
이것은 정해진 신호만 모은 동의 없는 지문 수집이라고 본다.
stefan_은 자동 업데이트로 특정 사용자에게 암호화된 추가
코드를 넣는 구조라면 해당한다고 본다.[^varenc][^stefan_]

0xy는 전자상거래의 사기 방지와 크게 다르지 않다고 말한다.[^0xy]

## 인사이트

남용을 막는 목적이 정당해도 방법의 투명성은 따로 필요하다.
자동 업데이트되는 데스크톱 앱은 사용자의 권한으로 실행되므로,
수집 항목의 공개와 동의가 신뢰의 조건이다.
민감한 장비에서는 앱을 격리해 쓰는 것을 검토할 만하다.

---

[^WildVariable01]: 野生变量, [Claude Desktop의 Umber Finch에 관한 트윗](https://twitter.com/WildVariable01/status/2137028909870858703), 2026-12-27

[^tekacs]: <https://news.ycombinator.com/item?id=51081269>

[^varenc]: <https://news.ycombinator.com/item?id=51081634>

[^stefan_]: <https://news.ycombinator.com/item?id=51081156>

[^0xy]: <https://news.ycombinator.com/item?id=51081072>
