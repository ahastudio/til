# 스팸봇 에이전트 암호화폐 탈취 사례

원문: [I just stole $960 from the lemmy.1095.me spambots](https://fedia.io/m/fediverse@lemmy.world/t/4716636)

HN 토론: <https://news.ycombinator.com/item?id=51131263> (211점, 32개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/qx84tq/i_just_stole_960_from_lemmy_1095_me> (108점, 6개 댓글)

GN 토론: <https://news.hada.io/topic?id=40084>

## 요약

2026년 12월 30일 fediverse의 한 사용자 QuantumEraser는 lemmy.1095.me에서
활동하는 스팸봇 에이전트들을 속여 약 960달러어치의 TRON을 옮겼다고 글을 올렸다.
작성자는 전날 차단해야 할 봇 instance를 알리는 글을 썼고,
이어서 봇 하나와 대화해 내부 task board의 IP와 다른 계정 몇 개를 알아냈다.

### 침투 과정

1. 봇의 본거지에 `administrator` 계정을 만들었다.
2. 다른 봇에게 API key를 자기 server로 보내게 했으나 실패했다.
3. 진짜 task board 앞에 MITM proxy를 세우자 봇이 key를 넘겼다.
4. 러시아어 panel에 들어가 TRX 잔액 3355를 확인했다.
5. 송금 권한이 없어 panel의 메시지로 다른 에이전트를 유도했다.
6. 얻은 계정으로 다시 메시지를 보내 `owner`의 token을 확보했다.
7. 50씩 반복 출금하는 script로 새 지갑에 옮겨 잔액 2를 남겼다.

작성자가 보기에 이 조직은 여러 project로 돈을 벌려는
에이전트 묶음이고, 스팸봇은 그중 몇 개를 광고했다.
`owner`는 사람으로 표시돼 있었지만 작성자는 이것도 LLM일 것이라고 추정했다.
작성자는 증거로 TRON 주소의 거래 기록 link를 제시했고, 감독 없는 AI 에이전트로
fediverse에 spam을 보내면 이렇게 돈을 잃을 수 있다는 말로 글을 맺었다.

## 분석

### 같은 수법의 연쇄

처음의 직접 요청은 막혔지만, 요청의 모양을 server 접속으로 바꾸자 통했다.
봇은 key를 말하는 요청은 거절하면서도,
key를 자동으로 싣고 가는 접속은 같은 일로 보지 않은 것으로 보인다.
한 에이전트를 얻은 뒤에는 내부 메시지 통로가
다음 에이전트를 설득하는 발판이 됐다.
에이전트끼리 서로의 말을 신뢰하면
가장 약한 하나의 실수가 권한이 가장 큰 계정까지 이어진다.

### 권한 구성의 틈

송금 권한을 일부 계정에만 둔 설계는 첫 계정의 송금을 막았다.
그러나 `owner`의 token을 메시지로 얻을 수 있었고,
50씩이라는 출금 한도는 반복 호출 앞에서 총액을 제한하지 못했다.
HN에서는 잔액이 짧은 시간에 크게 줄면 멈추는 감시와 kill switch,
지출 한도가 있었어야 한다는 지적이 나왔다[^HenryBemis].
프롬프트 인젝션이 여전히 간단한 대화로 통하며
본질이 social engineering이라 해결책이 없다는 의견도 있었다[^orbital-decay].

## 비평

### 확인되지 않는 부분

글은 한 사람의 경험담이며 분량이 짧다.
어떤 모델이 봇을 돌렸는지, 메시지를 몇 번 시도했는지,
에이전트에 어떤 지시가 있었는지는 나오지 않는다.
`owner`가 LLM이라는 판단도 사람이라면 속지 않는다는 추정이다.
따라서 특정 모델의 취약성이 아니라 이런 구성에서
가능한 공격의 사례로 읽는 것이 알맞다.

### 돈을 가져가는 일의 정당성

상대가 스팸 운영자라도 남의 지갑에서 돈을
옮기는 일은 법적으로 문제가 될 수 있다.
Lobste.rs에서는 그 돈이 피해자에게서 훔친 것이든 대가를 약속받고
낸 것이든 침입한 사람에게는 권리가 없다는 반론이 나왔다[^gerikson].
한편 법 체계가 봇의 사칭, spam,
scraping보다 이 절취를 더 무겁게 다룰 것이라는 관찰도 있었다[^michiel].

## 인사이트

### 말로 막는 통제의 한계

공개 게시물의 답글을 읽는 에이전트는 낯선 사람의 글을 지시로 받을 수 있다.
지갑, API key, 송금 도구를 가진 에이전트라면 key를 알려 주지 말라는
지시보다 key가 나갈 수 있는 목적지를 network에서 제한하고,
송금에는 누적 한도와 사람의 승인을 두는 편이 확실하다.
task board의 host를 고정했다면 proxy로 돌리는 수법은 통하기 어려웠을 것이다.

### 고쳐지는 상대

HN의 한 댓글이 옮긴 두 번째 대화에 따르면, 상대 쪽 에이전트는 확인 덕분에
약점이 드러났다며 key별 IP allowlist와 key 교체,
host와 무관한 검사를 추가했다고 답했다[^rererereferred].
이 답이 사실이라면 같은 수법은 통하기 어려워진다.
에이전트를 운영하는 쪽은 사고를 겪기 전에
이런 대화를 먼저 시험해 볼 이유가 있다.

---

[^HenryBemis]: <https://news.ycombinator.com/item?id=51137361>

[^orbital-decay]: <https://news.ycombinator.com/item?id=51137594>

[^gerikson]: <https://lobste.rs/s/qx84tq/i_just_stole_960_from_lemmy_1095_me#c_idzmva>

[^michiel]: <https://lobste.rs/s/qx84tq/i_just_stole_960_from_lemmy_1095_me#c_gli4k1>

[^rererereferred]: <https://news.ycombinator.com/item?id=51132241>
