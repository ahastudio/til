# Inference Cooperative: 회원 운영형 AI inference 서비스

<https://inference.coop/>

<https://docs.inference.coop/>

HN 토론: <https://news.ycombinator.com/item?id=51050669> (203점, 81개 댓글)

GN 토론: <https://news.hada.io/topic?id=39697>

## 소개

Inference Cooperative는 회원이 함께 운영(govern)하는 AI inference 서비스이다.
회원은 회비를 내고 공동으로 관리하는 인프라를 통해 AI 채팅과 API를 사용한다.
비영리 단체 Metagov의 fiscal sponsorship(법인격과
회계를 대신 맡아 주는 후원)을 받고, 회비는 Open Collective로 관리한다.
문서는 2026년 9월에 Nathan Schneider가 설립했다고 밝힌다.[^background]

## 요금

회비는 월 5달러부터 시작하는 sliding scale(회원이
금액을 고르는 방식)이다.[^pricing]
얼마를 내든 모든 회원이 매달 15달러의 사용 크레딧을 똑같이 받고,
채팅과 API가 이를 함께 쓴다.[^pricing]
크레딧 가격은 조합이 모델 제공 업체에 내는 금액과 같고,
사용량을 넘는 회비가 운영비를 맡는다.[^pricing]
부족하면 추가 크레딧을 살 수 있다.[^pricing]
회비가 끊기면 7일의 유예 뒤 접근이 정지되지만 계정,
데이터, API 키, 남은 크레딧은 보관된다.[^pricing]
회원은 친구에게 2달러 크레딧과 60일 이용권을 줄 수 있다.[^pricing]

## 모델과 제공 업체

요청은 제공 업체 세 곳 중 하나로 간다.
모델 이름이 `제공업체/모델` 형식이어서
회원은 모델과 함께 실행 장소를 고른다.[^models]

| 제공 업체 | 실행 위치     | 개인정보 보호 방식                         | 에너지          |
| --------- | ------------- | ------------------------------------------ | --------------- |
| Tinfoil   | 미국          | 하드웨어 enclave(TEE), 원격 증명으로 확인  | 구성 비공개     |
| GreenPT   | 프랑스·핀란드 | 정책과 계약(GDPR, DPA)                     | 100% 재생에너지 |
| Regolo    | 이탈리아      | 정책, 외부 감사를 받은 zero data retention | 100% 재생에너지 |

표의 값은 데이터 처리 문서와 모델 문서에 근거한다.[^data][^models]
기본 모델은 `greenpt/deepseek-v4.1-flash`이다.[^models]
가장 사적인 선택지와 가장 친환경인 선택지가 서로 달라서,
조합은 작업마다 회원이 무엇을 우선할지 고르게 한다.[^models]

## 데이터 처리

요청은 조합의 gateway, 모델 제공 업체, 채팅 서버의 세 층을 지날 수 있다.[^data]
gateway는 조합이 스위스에서 운영하는 LiteLLM이며, 프롬프트와 응답을
로그나 데이터베이스에 쓰지 않고 모델, 토큰 수, 비용, 사용한 키만 남긴다.[^data]
조합은 표시 문자열을 담은 요청을 보낸 뒤 로그에서
검색해 이를 시험한다고 설명한다.[^data]

채팅 대화는 다시 볼 수 있도록 서버에 저장된다.[^data]
임시 채팅은 약 1시간 뒤 삭제되지만
백업에는 만료까지 남을 수 있고, 백업 보관 기간은 7일이다.[^data]
조합은 데이터를 학습에 쓰거나 팔지 않는다고 밝힌다.[^data]

## 운영 방식

2026년 10월에 회원이 승인한 헌장(charter)은 역할과 의사결정을 정한다.[^charter]
총괄 관리자(general manager)가 일상 운영을 맡고
회원에게 책임을 지며, 실무 그룹이 각자의 영역을 결정한다.[^charter]
정책 제안은 7일 동안 열리고 투표 회원의 60% 지지로 통과되며,
이의(block)가 있으면 75%가 필요하다.[^charter]
헌장 변경은 14일 공개와 75% 승인이 필요하다.[^charter]
회원이 250명에 이르면 더 큰 공동체에 맞게 헌장을 고치기로 했다.[^charter]
Metagov는 자체 정책에 어긋난다고 보는 결정을 취소할 수 있다.[^charter]

회원이 쓰는 서비스는 조합이 소유하고 비용을 내는 Infomaniak의
제네바 서버에서 돌아가고, 코드는 공개 저장소에 있다.[^infra]

## 비평

### 소유하지 않은 연산 자원

HN의 gonzalohm은 협동조합의 힘은 생산 수단의 소유에서 나오는데
이 서비스는 중개자에 가깝다고 지적했다.[^gonzalohm]
ekidd은 불투명한 제공 업체 망으로 토큰을 보내고 싶지 않으며,
조합 소유 하드웨어를 가장 선호한다고 적었다.[^ekidd]
설립자라고 밝힌 ntnsndr는 직접 연산 자원을 갖추는 것을
Compute Working Group에서 준비 중이며, 지금 규모에서는
외부 업체를 쓰는 편이 현실적이라고 설명했다.[^ntnsndr-compute]

### 회원 통제가 닿는 범위

조합이 스스로 통제하는 것은 gateway와 채팅 서버,
그리고 어떤 제공 업체를 계약할지이다.
inference는 외부 업체가 하므로 가격 인상, 모델 중단,
보관 정책 변경은 회원 투표로 막을 수 없고 업체를 바꾸는 것만 가능하다.
문서도 정책 기반 보호는 업체가 약속을 지키는 만큼만 유효하다고 인정한다.[^data]

### 요금 구조의 지속 가능성

5달러를 낸 회원도 15달러의 크레딧을 받고, 크레딧 가격에는 이윤이 없다.
HN의 Kwpolska는 같은 크레딧을 받는데
5달러보다 더 낼 이유가 무엇이냐고 물었다.[^Kwpolska]
ntnsndr는 많은 회원이 크레딧을 다 쓰지 않으며
그 차이가 토큰 비용 밖의 운영비를 댄다고 답했다.[^ntnsndr-fee]
이 모형은 사용량이 적은 회원과 후원하려는 회원에 기대고
있어, 크레딧을 다 쓰는 5달러 회원이 늘면 성립하기 어렵다.
조합의 홈페이지도 사용이 늘면 현재 요금 척도는 바뀌어야 한다고 적는다.

### 개인정보 보호 수준의 차이

하나의 서비스 안에서도 모델을 고르는 것에 따라 보호 수준이 다르다.
TEE 기반의 Tinfoil만 제공 업체도 평문을 읽을 수 없는 구조이고,
기본 모델은 정책 기반인 GreenPT에 있다.[^models]
조합의 문서는 이 차이를 분명히 밝히지만, 기본값을 그대로 쓰는
회원은 가장 강한 보호를 받지 않는다는 점을 알고 가입해야 한다.
웹 검색을 켜면 검색어가 Yahoo에도 전달된다.[^data]

---

[^background]: Inference Cooperative, [Background](https://docs.inference.coop/background/)

[^pricing]: Inference Cooperative, [Pricing and economics](https://docs.inference.coop/guides/pricing/)

[^models]: Inference Cooperative, [Models](https://docs.inference.coop/guides/models/)

[^data]: Inference Cooperative, [What happens with your data?](https://docs.inference.coop/guides/what-happens-with-your-data/)

[^charter]: Inference Cooperative, [Inference Cooperative Charter](https://docs.inference.coop/governance/charter/)

[^infra]: Inference Cooperative, [Infrastructure](https://docs.inference.coop/operations/infrastructure/)

[^ntnsndr-compute]: <https://news.ycombinator.com/item?id=51053509>

[^gonzalohm]: <https://news.ycombinator.com/item?id=51052952>

[^ekidd]: <https://news.ycombinator.com/item?id=51052858>

[^Kwpolska]: <https://news.ycombinator.com/item?id=51052575>

[^ntnsndr-fee]: <https://news.ycombinator.com/item?id=51053538>
