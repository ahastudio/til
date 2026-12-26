# 계정 정지와 이의 제기

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

자동 탐지가 있는 한 잘못된 정지는 생긴다.
사례를 비교하면 피해를 키운 것은 대개 정지 자체보다 이유를 알 수 없고
물어볼 곳이 없다는 점이었다.

## 두 사례의 경과

| 항목      | Google의 AI 구독 제한                   | 한 스타트업의 Claude 모델 정지            |
| --------- | --------------------------------------- | ----------------------------------------- |
| 대상      | 외부 도구로 Gemini를 쓴 유료 구독자 등  | 고객 지원 에이전트를 만드는 회사          |
| 사전 통지 | 없었다는 증언이 여럿                    | 한 주 전 문의 메일, 답변 뒤에는 연락 없음 |
| 받은 설명 | 약관 위반이라는 오류                    | 조직에 대해 정지되었다는 한 줄            |
| 문의 창구 | 두 지원 조직이 서로에게 넘김            | 담당자나 사건 번호가 없었다고 함          |
| 결말      | 무관용을 통보한 뒤 몇 주 지나 일괄 해제 | 회사 쪽 직원이 한 시간 제한이었다고 설명  |

첫 번째 사례에서는 외부 도구를 쓴 적이 없다는
이용자도 막혔다고 말했다([Gemini OAuth](../../openclaw/gemini-oauth-account-restriction.md)).
두 번째 사례에서는 양쪽의 말이 맞지 않는다.
글쓴이는 반복 실행한 회귀 테스트(regression test)가
distillation으로 오해받았다고 보았다.
Anthropic 직원은 약관을 어긴 요청이 빠르게 반복되어 그 모델만 잠시 막았다고
설명했다([모델 정지 보고](../../claude/anthropic-model-suspension-report.md)).
어느 쪽이 맞든, 한 시간 제한과 기한 없는 정지를 같은
문구로 알리면 받는 쪽은 할 일을 정할 수 없다.

## 약관이 말하는 범위와 실제 범위

Antigravity 약관을 둘러싼 논쟁은 “계정”이
AI 제품만 뜻하는지 Google 계정 전체를 뜻하는지에서
갈렸다([Antigravity 약관](../../openclaw/antigravity-tos-account-ban-risk.md)).
실제로 막힌 사람들은 AI 제품만 잃었다고 말했고, 회사도 문구를 그렇게 고쳤다.
약관은 회사가 할 수 있는 최대치를, 사례는 지금까지 한 일을 알려 준다.
예산을 정할 때는 사례를 보고,
잃으면 안 되는 것을 정할 때는 약관을 보는 편이 맞다.

## 한 계정에 묶인 것을 나눈다

AI 구독이 이메일, 인증 앱, 사진과 같은 계정에 있으면
가장 작은 사건도 가장 큰 손실로 이어질 수 있다.
개인이 스스로 끊을 수 있는 연결부터 순서를 정하면
다음과 같다([Banned from Google](../../google/banned-from-google.md)).

1. 자기 도메인으로 이메일 주소를 옮긴다.
2. 인증 앱과 복구 수단을 다른 서비스에 둔다.
3. 데이터를 정기적으로 내보낸다.
4. 외부 계정으로 로그인하는 서비스 목록을 만든다.

네 가지 모두 접근할 수 있을 때만 할 수 있는 일이다.

## 조직이 미리 정해 둘 것

Anthropic의 상업 약관은 위반이라고 합리적으로 믿으면
정지할 수 있게 하고, 통지는 합리적인 노력만 약속한다.
사전 통지와 이의 제기는 요구하지 않으면 계약에 없는 권리다.
협상할 규모가 되면 통지 기한과 담당자를 계약에 넣고,
아니라면 예고 없는 중단을 전제로 시스템을 만든다.
대량의 평가(eval)를 돌리는 팀은 그 트래픽이 의심스러워 보인다는 점도
고려해 키를 따로 두고 미리 문의하는 편이 좋다.
다만 이 사례의 글쓴이는 전용 키를 먼저 제안했는데도 답을 받지 못했다고 한다.

## 출처

- [openclaw/gemini-oauth-account-restriction.md](../../openclaw/gemini-oauth-account-restriction.md)
- [claude/anthropic-model-suspension-report.md](../../claude/anthropic-model-suspension-report.md)
- [openclaw/antigravity-tos-account-ban-risk.md](../../openclaw/antigravity-tos-account-ban-risk.md)
- [google/banned-from-google.md](../../google/banned-from-google.md)
