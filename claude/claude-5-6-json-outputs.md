# Claude 5.6의 구조화된 JSON 출력 변경

원문: [Anthropic announces Claude 5.6 kills guaranteed JSON outputs and bills you when it fails - Notebookcheck News](https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html)

HN 토론: <https://news.ycombinator.com/item?id=51022703> (333점, 110개 댓글)

## 요약

Notebookcheck의 Yuval Goel이 2026년 12월 22일에 쓴 기사다.
Anthropic이 구조화된 출력(Structured Outputs) 문서를 고쳐, Claude 5.5보다 뒤에
나온 모델에서는 응답이 schema와 맞지 않을 수 있다고 알렸다는 내용이다.
기준은 출시일이 아니라 버전 번호라서 Claude 5.5,
Fable 5.2, Mythos Preview는 영향을 받지 않는다.

schema를 맞추지 못해도 API는 요청을 성공으로 처리하고,
응답 안에 `schema_enforcement_failed`라는 표시를 넣는다.
이때 내용이 비어 있거나, JSON이 중간에서 끊기거나, 도구 호출이 빠질 수 있다.
공식 SDK는 자동으로 다시 시도하지 않는다.
Amazon Bedrock은 오류를 돌려주고,
OpenAI 호환 방식에서는 길이 제한에 걸린 것처럼 표시된다.

실패한 응답도 요금을 낸다.
batch 작업에서는 실패한 결과가 성공으로 표시된다.
JSON 앞에서 만들어졌지만 응답에 나오지 않는 텍스트도 요금과 `max_tokens`에
잡힐 수 있어, Anthropic은 한도를 예상 출력의 두 배쯤으로 잡으라고 권한다.

나아진 점도 있다.
요청마다 쓸 수 있는 strict 도구가 20개에서 256개로 늘었고,
복잡도 제한 몇 가지가 사라졌으며, 정해진 값을 더 충실히 따른다.
schema가 있는 요청은 개발자가 직접 고르지 않는 한 새 모델로 넘어가지 않는다.

## 분석

### 문법으로 막는 방식과 그 한계

JSON을 보장하는 표준 방법은 constrained decoding이다.
모델이 다음 token을 고를 때 문법에 맞는 후보만 남기므로,
끝까지 생성되기만 하면 형식은 언제나 맞는다.[^sobellian]
그래서 HN에서는 이미 풀린 문제를 왜 되돌리느냐는 반응이 많았다.
다만 이 방식에도 구멍은 있다.
모델이 문자열을 열어 둔 채 끝없이 이어 쓰면 길이
제한에 걸려 JSON이 끊긴다.[^trexd]
wesammikhail은 OpenAI API에 약 1,000만 건을 보내면서도
schema 오류를 수백 가지 보았다고 했다.[^wesammikhail]

### 형식을 강제할 때 생기는 다른 문제

dnautics는 형식이 어긋나려는 순간은 모델이 헷갈리고
있다는 신호일 수 있다고 했다.
억지로 맞춘 JSON은 검사를 통과하는 틀린 값이 되므로,
차라리 잘못된 형식으로 나와 걸러지는 편이 낫다는 것이다.[^dnautics]
falcor84는 schema를 지키라고 했으면 지켜야 하고,
그 판단을 모델이 대신하는 것은 지나친 간섭이라고 맞섰다.[^falcor84]
이 논쟁은 형식 오류와 내용 오류 가운데 무엇을 먼저 드러낼지에 관한 것이다.

### 이유를 둘러싼 추측

Anthropic은 바꾼 이유를 밝히지 않았고, 댓글의 추측은 갈린다.
tokenizer가 근본적으로 달라져 구현이 어려워졌다는
의견,[^kouteiheika] 안전 조치라는 의견,[^orbital-decay]
distillation 자동화를 어렵게 하려는 것이라는 의견이[^neuroelectron] 있다.
hedgehog은 모델이 좋아져 형식을 거의 언제나 맞추므로 모두의
속도를 늦추는 장치를 유지할 가치가 줄었다고 보았다.[^hedgehog]

## 비평

### 문서보다 강한 제목

기사는 보장이 “죽었다”고 쓰지만 Anthropic 문서의 표현은 더 좁다.
문서는 드문 경우에 응답이 schema와 맞지 않을 수 있고,
5.5보다 뒤의 모델에서는 stop reason으로 그 사실을 알 수 있다고 적는다.[^so-docs]
5.5 이하 모델에도 완전한 보장은 없다.
이전 모델 안내에는 `enum` 값의 대소문자가 schema와 다를 수 있고,
그때 오류도 특별한 stop reason도 없다고 나온다.[^so-earlier]
실패를 알리는 표시가 새로 생긴 것은 후퇴이면서
동시에 숨어 있던 실패를 드러내는 변화이기도 하다.

### 빠져 있는 실패 빈도

개발자에게 가장 중요한 숫자는 얼마나 자주 실패하느냐다.
기사에도 문서에도 비율은 없고, 문서는 드물다고만 한다.
천 건에 한 번인지 백만 건에 한 번인지에 따라 재시도로 충분한지,
모델을 바꿔야 하는지가 달라진다.
기사는 이 빈칸을 지적하지 않은 채 앱이 깨지는 모습을 길게 묘사한다.

### 과금 비판의 범위

실패한 응답에 요금을 받는 것은 불만을 살 만하다.
samosa_fan은 제공하지 못한 서비스에 요금을
매기는 셈이라고 비판했다.[^samosa_fan]
vintermann은 실패를 환불하는 AI 서비스를 알지 못한다며,
이것이 예외가 아니라 관행이라고 짚었다.[^vintermann]
이번 일이 특별한 까닭은 요금보다,
형식을 맡아 주던 책임이 고객 쪽으로 옮겨진 데 있다.

## 인사이트

### 성공 코드만 믿는 프로그램의 위험

가장 조심할 곳은 HTTP 200을 성공으로 보는 코드다.
문서는 `stop_reason`이 `end_turn`일 때만 JSON을 읽고,
strict 도구의 입력은 `tool_use`일 때만 쓰라고 권한다.[^so-trouble]
batch 결과는 `succeeded`로 표시되므로 기존 감시 지표에는 실패가 보이지 않는다.
모델을 올리기 전에 stop reason별 건수를 먼저 기록해 두어야 비교할 기준이 생긴다.

### 실패를 일부러 만들어 보는 시험

드문 실패는 시험에서 만나기 어렵다.
문서에는 어떤 JSON도 맞을 수 없는 재귀 schema를 보내 이 상태를
일부러 일으키는 방법이 있다.[^so-trouble]
버릴 응답을 대화 기록에서 빼는지, 다시 보내는지, 두 번째도 실패하면
사람에게 넘기는지를 한 번에 확인할 수 있다.

### 재시도 비용의 계산

보장이 없으면 요금은 요청 수가 아니라 성공한 결과 수로 계산해야 한다.
실패율이 p이고 매번 독립이라면 성공 하나에 드는 호출은 평균 1/(1-p)번이다.
1%라면 약 1.01번이라 요금의 차이는 작다.
부담은 요금보다 지연에 있다.
사용자가 기다리는 화면에서는 한 번의 재시도가 두 배의 대기 시간이 되므로,
실시간 경로와 batch 경로에 다른 모델을 쓰는 선택도 합리적이다.

---

[^sobellian]: <https://news.ycombinator.com/item?id=51023266>

[^trexd]: <https://news.ycombinator.com/item?id=51023950>

[^wesammikhail]: <https://news.ycombinator.com/item?id=51025762>

[^dnautics]: <https://news.ycombinator.com/item?id=51023686>

[^falcor84]: <https://news.ycombinator.com/item?id=51024017>

[^kouteiheika]: <https://news.ycombinator.com/item?id=51023697>

[^orbital-decay]: <https://news.ycombinator.com/item?id=51023759>

[^neuroelectron]: <https://news.ycombinator.com/item?id=51025823>

[^hedgehog]: <https://news.ycombinator.com/item?id=51025561>

[^so-docs]: Claude Platform Docs, [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

[^so-earlier]: Claude Platform Docs, [Structured outputs on Claude 5.5 and earlier](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models)

[^samosa_fan]: <https://news.ycombinator.com/item?id=51025852>

[^vintermann]: <https://news.ycombinator.com/item?id=51025243>

[^so-trouble]: Claude Platform Docs, [Troubleshooting structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting)
