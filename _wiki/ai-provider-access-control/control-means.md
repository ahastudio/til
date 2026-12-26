# 접근권을 통제하는 수단

[← AI 공급자에게 묶이는 위험과 접근권 통제](index.md)

접근이 막히는 사건은 겉으로는 모두 “갑자기 안 된다”로 보인다.
그러나 막은 쪽과 근거와 범위가 다르고, 이 차이가 어떤 대비가 듣는지를 정한다.

## 사례로 본 수단

| 수단               | 막은 쪽   | 내세운 근거                   | 막힌 범위               | 사례                                                                   |
| ------------------ | --------- | ----------------------------- | ----------------------- | ---------------------------------------------------------------------- |
| 클라이언트 차단    | Anthropic | 구독은 공식 도구용            | 외부 도구의 구독 로그인 | [Claude Max와 OpenCode](../../openclaw/opencode-claude-max-blocked.md) |
| 계정 제한          | Google    | 약관 위반                     | 해당 AI 제품            | [Gemini OAuth](../../openclaw/gemini-oauth-account-restriction.md)     |
| 모델 접근 정지     | Anthropic | 이용 정책 위반 의심           | 한 조직의 한 모델       | [모델 정지 보고](../../claude/anthropic-model-suspension-report.md)    |
| 공급 계약 종료     | OpenAI    | 약관 준수 우려, 경쟁사의 인수 | 한 회사의 모든 고객     | [Cursor 공급 중단](../../cursor/openai-cursor-cutoff.md)               |
| 수출 통제          | 미국 정부 | 국가 안보                     | 사실상 전 세계          | [Fable 5와 Mythos 5](../../claude/fable-mythos-access-ban.md)          |
| 분야별 차단        | Anthropic | 안전                          | 특정 주제의 요청        | [사이버 안전장치](../../security/claude-real-time-cyber-safeguards.md) |
| 정부 협의 뒤 출시  | OpenAI    | 정부의 요청                   | 승인된 파트너 밖의 모두 | [GPT-5.6 프리뷰](../../openai/gpt-5-6-sol-preview.md)                  |
| 에이전트 접근 차단 | Amazon    | 고객이 동의한 약관            | 다른 회사의 에이전트    | [Meta Muse 차단](../../ai-tool/amazon-blocks-meta-muse.md)             |

## 통보 시간이 위험의 크기를 정한다

같은 차단이라도 준비할 시간이 있었는지에 따라 피해가 다르다.
OpenAI는 Cursor에 종료 날짜를 미리 알렸고,
Cursor 창업자는 OpenAI 모델이 사용량의 약 5%였다고 밝혔다.
반대로 OpenCode 사용자는 예고 없이 새벽에 막혔고,
수출 통제는 지시와 동시에 전면 중단으로 이어졌다.
시간을 주지 않는 쪽은 자동 탐지와 정부 지시이므로,
이 둘은 사건이 난 뒤의 대응이 아니라 평소의 설계로 대비해야 한다.

## 약관은 중립적인 규칙이 아니다

약관은 공급자가 혼자 고치고, 언제 집행할지도 혼자 정한다.
Cursor 공급 중단은 계약 준수를 근거로 내세웠지만
경쟁 회사의 인수와 시기가 겹쳤다.
Amazon은 에이전트의 침입을 다툰 소송에서 유리한 명령이
항소심에서 파기되자, 고객이 동의한 약관을 근거로 옮겼다.
두 사례에서 약관은 사업상의 결정을 실행하는 도구로도 쓰였다고
볼 수 있지만, 준수 문제가 실제로 없었다는 뜻은 아니다.
OpenAI가 든 근거 가운데에는 xAI가 자사 모델을
distillation에 썼다고 인정한 사실도 있기 때문이다.

공급자가 도구 시장에도 직접 들어온 뒤로는 같은
회사가 원료 공급자이면서 경쟁자가 된다.
다른 회사의 모델을 되파는 제품일수록 이 위치에서 오는 위험이 크다.

관련: 플랫폼이 수익 배분으로 제작자를 움직이는 사례는
[규제와 플랫폼의 대응](../ai-industry-cost-and-labor/rules-and-platforms.md)에서 다룬다.
이 수단들에 대비하는 방법은 [공급자 이중화의 설계](provider-redundancy.md)에서,
코드 저장소에서 생기는 비슷한 종속은
[Git 호환 서버의 재설계](../agent-scale-dev-infra/git-compatible-servers.md)에서 다룬다.

## 출처

- [openclaw/opencode-claude-max-blocked.md](../../openclaw/opencode-claude-max-blocked.md)
- [openclaw/gemini-oauth-account-restriction.md](../../openclaw/gemini-oauth-account-restriction.md)
- [claude/anthropic-model-suspension-report.md](../../claude/anthropic-model-suspension-report.md)
- [cursor/openai-cursor-cutoff.md](../../cursor/openai-cursor-cutoff.md)
- [claude/fable-mythos-access-ban.md](../../claude/fable-mythos-access-ban.md)
- [security/claude-real-time-cyber-safeguards.md](../../security/claude-real-time-cyber-safeguards.md)
- [openai/gpt-5-6-sol-preview.md](../../openai/gpt-5-6-sol-preview.md)
- [ai-tool/amazon-blocks-meta-muse.md](../../ai-tool/amazon-blocks-meta-muse.md)
