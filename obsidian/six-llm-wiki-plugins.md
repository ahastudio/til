# Obsidian LLM Wiki 플러그인 여섯 개 비교

원문: [obsidian-llm-wiki(karpathywiki)를 파보니 — 임베딩 없이 그래프로 검색하는 이유](https://decipher99.com/posts/tool-review/obsidian-llm-wiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-%EC%9E%84%EB%B2%A0%EB%94%A9-%EC%97%86%EC%9D%B4-%EA%B7%B8%EB%9E%98%ED%94%84%EB%A1%9C-%EA%B2%80%EC%83%89%ED%95%98%EB%8A%94-%EC%9D%B4%EC%9C%A0/)

원문: [AI Wiki(ikeniborn)를 파보니 — API 키를 data.json에서 뺀 이유](https://decipher99.com/posts/tool-review/ai-wiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-api-%ED%82%A4%EB%A5%BC-data-json%EC%97%90%EC%84%9C-%EB%BA%80-%EC%9D%B4%EC%9C%A0/)

원문: [AI RAG + LLM Wiki를 파보니 — 서비스 파일 30개짜리 설계가 하루 만에 버려졌다](https://decipher99.com/posts/tool-review/ai-rag-llm-wiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-%EC%84%9C%EB%B9%84%EC%8A%A4-%ED%8C%8C%EC%9D%BC-30%EA%B0%9C%EC%A7%9C%EB%A6%AC-%EC%84%A4%EA%B3%84%EA%B0%80-%ED%95%98%EB%A3%A8-%EB%A7%8C%EC%97%90-%EB%B2%84%EB%A0%A4%EC%A1%8C%EB%8B%A4/)

원문: [Auto LLM Wiki를 파보니 — 바꾸기 전에 미리 보여주는 게 핵심이었다](https://decipher99.com/posts/tool-review/auto-llm-wiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-%EB%B0%94%EA%BE%B8%EA%B8%B0-%EC%A0%84%EC%97%90-%EB%AF%B8%EB%A6%AC-%EB%B3%B4%EC%97%AC%EC%A3%BC%EB%8A%94-%EA%B2%8C-%ED%95%B5%EC%8B%AC%EC%9D%B4%EC%97%88%EB%8B%A4/)

원문: [Ziran LLM Wiki를 파보니 — 말로 설명하면 평가해주는 파인만 학습법](https://decipher99.com/posts/tool-review/ziran-llm-wiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-%EB%A7%90%EB%A1%9C-%EC%84%A4%EB%AA%85%ED%95%98%EB%A9%B4-%ED%8F%89%EA%B0%80%ED%95%B4%EC%A3%BC%EB%8A%94-%ED%8C%8C%EC%9D%B8%EB%A7%8C-%ED%95%99%EC%8A%B5%EB%B2%95/)

원문: [GenWiki를 파보니 — 1099줄짜리 파일 하나가 전부였다](https://decipher99.com/posts/tool-review/genwiki%EB%A5%BC-%ED%8C%8C%EB%B3%B4%EB%8B%88-1099%EC%A4%84%EC%A7%9C%EB%A6%AC-%ED%8C%8C%EC%9D%BC-%ED%95%98%EB%82%98%EA%B0%80-%EC%A0%84%EB%B6%80%EC%98%80%EB%8B%A4/)

원문: [여섯 개를 다 보고 나서 — 지금 만드는 것과 비교해보니](https://decipher99.com/posts/tool-review/%EC%97%AC%EC%84%AF-%EA%B0%9C%EB%A5%BC-%EB%8B%A4-%EB%B3%B4%EA%B3%A0-%EB%82%98%EC%84%9C-%EC%A7%80%EA%B8%88-%EB%A7%8C%EB%93%9C%EB%8A%94-%EA%B2%83%EA%B3%BC-%EB%B9%84%EA%B5%90%ED%95%B4%EB%B3%B4%EB%8B%88/)

## 요약

글쓴이는 개인용 Obsidian 플러그인(공개 전)의 이름을 고민하다가,
Karpathy의 LLM Wiki 개념을 구현한 플러그인이 이미 여럿 있다는 것을 알았다.
검색 요약만 보고 넘어가지 않고 여섯 개를
GitHub에서 모두 클론해 소스를 읽고 비교한 시리즈다.
2026년 9월 16일부터 24일까지 개별 리뷰 여섯 편과 종합 비교 한 편이 나왔다.
지표는 9월 2일에 GitHub API로 확인한 값이라고 적는다.

### obsidian-llm-wiki (karpathywiki)

green-dalii의 플러그인으로 여섯 개 중 가장 크고 활발하다.
551스타, 68포크이고 전날에도 커밋이 있었으며
릴리스 30개, 최신 1.27.0이고 ko-fi 후원 링크가 있다.
가장 큰 차이는 검색이다.
임베딩과 벡터 DB 없이 노트에서 엔티티와 개념을 뽑아 `[[wiki-link]]` 그래프를
만들고, 그 위에서 Personalized PageRank(PPR)로 검색한다.
렉시컬 매칭, 키워드 생성, 로컬 스캔, 시맨틱 폴백, PPR 확장의
5단계 캐스케이드이며, 자체 벤치마크로 순수 kNN 대비 27.1% 대 24.1%라고 주장한다.

코드 구조는 453줄짜리 `main.ts` 밖에 로직을 `main-commands/` 폴더의
파일들(`ingest-commands.ts`, `schema-commands.ts`, `connection-commands.ts`
등)로 나누고, `Object.assign(LLMWikiPlugin.prototype, ...)`으로
플러그인 클래스에 붙이는 mixin 패턴이다.
TypeScript의 인터페이스 선언 병합을 함께 써서
`this.ingestSomething()`처럼 한 클래스의 메서드로 부른다.
API 키는 Obsidian의 `app.secretStorage`로 OS keychain에 저장한다.
예전 평문 `data.json` 사용자를 위한 마이그레이션은 평문 키를 임시 필드에
두었다가 keychain 쓰기가 성공한 뒤에만 원본을 지워,
중간에 실패해도 키를 잃지 않는다.

### AI Wiki (ikeniborn)

4스타, 0포크이지만 마지막 push가 9월 2일이었다.
저장소에 `docs/superpowers/`(plans, specs, notes, intents)가 있어서,
Claude Code의 superpowers 스킬로 개발한 산출물 구조이며
글쓴이의 플러그인과 같은 계보라고 본다.
가장 실질적인 발견은 API 키와 프록시 인증정보를 동기화되는
`data.json`이 아니라 기기 로컬의 `local.json`에 따로 저장한다는 점이다.
`migrateToLocalV1`과 `migrateToLocalV2` 마이그레이션도 있다.
글쓴이가 자기 플러그인의 `settings.ts`를 열어 보니 `apiKey`,
`openaiApiKey`, `claudeApiKey`가 모두 `data.json`에 저장되고 있었고,
볼트를 CouchDB(LiveSync)로 동기화하고 있어 키가 동기화 서버로 올라가는 상태였다.

`onload()` 안에는 순차 마이그레이션이 아홉 개 가까이 쌓여 있고
각각 개별 try/catch로 감싸 하나가 실패해도 나머지가 진행된다.
`main.ts`는 `WikiController` 클래스에 로직을 모으고
연결만 하는 얇은 오케스트레이터이며, 구독 가능한 `structuralErrorCounter`
스토어를 상태바에 연결해 “Schema: 0/0”처럼 구조화 출력의 통과,
재시도, 실패 수를 실시간으로 보여 준다.

### AI RAG + LLM Wiki (yep49)

`main.ts`는 1463줄짜리 단일 클래스로 보이지만
`src/services/`에 서비스 파일이 30개 가까이 있다.
`RerankService`, `FusionService`(하이브리드 검색),
`FeedbackTuningService`와 `FeedbackRecallService`, `SensitivityService`,
`ContextCompressionService`, `QueryAnalysisService`를 갖췄고,
`TuningProposalModal`과 `CorrectionModal`로 사용자가 검색 품질을
조정하는 화면도 있어 여섯 개 중 RAG 파이프라인이 가장 정교하다.
그런데 GitHub의 `created_at`이 4월 24일,
`pushed_at`이 4월 25일로 하루 차이이고 4스타, 0포크다.
글쓴이는 이 설계가 하루짜리 몰입의 결과물이고 이후 손대지 않았다고 읽는다.

### Auto LLM Wiki (youzhixiaomutou)

13스타, 4포크로 obsidian-llm-wiki 다음으로 스타가 많다.
의존성이 LLM SDK보다 `@e965/xlsx`, `jszip`, `mammoth`,
`word-extractor`, `ppt-to-text` 같은 문서 파서가 많고,
`src/rawParsers.ts`가 엑셀, 워드, 파워포인트를 텍스트로 뽑아 ingest한다.
`previewModal.ts`와 `changePlan.ts`는 AI가 위키 페이지를
만들거나 고치기 전에 변경 계획을 모달로 보여 주고
사용자가 승인해야 파일이 바뀌는 “계획, 승인, 실행” 구조를 만든다.
provider는 `LLMProvider` 인터페이스와 `OpenAIProvider` 구현체로 단순하게 풀었고,
플러그인 클래스가 `ChatController` 인터페이스를
구현해 채팅 뷰와 결합을 느슨하게 했다.

### Ziran LLM Wiki (iamxiaoming-gif)

1스타이지만 폴더 구조가 가장 야심차다.
`src/agent/`(`core.ts`, `tools.ts`,
`builtin-skill.ts`)에는 LLM이 도구를 호출하고 결과를 받아 다음 판단을
내리는 진짜 에이전트 루프가 있고, 이는 여섯 개 중 이곳뿐이다.
`src/feynman/`의 파일 여섯 개는 파인만 학습법을 기능으로 만든 것이다.
`AudioRecorderService`가 개념 설명을 녹음하고,
`TranscriptionService`가 전사하고, `KnowledgeEvidenceService`가 그 설명이
실제 노트에 근거하는지 보고, `FeynmanEvaluationService`가 평가한다.
`manifest.json`에 `isDesktopOnly: true`가
있어 모바일을 포기하고 기능 범위를 넓혔다.

### GenWiki (yvonshong)

1스타, 0포크이고 마지막 push가 6월 6일이다.
`main.ts` 1099줄 안에 `onload`, `loadSettings`, `initFolders`,
`loadDatabase`, `rebuildEmbeddings`, `runIngest`, `executeQuery`,
`runLint`와 `QueryModal`, `GenWikiSettingTab` 클래스까지 모두 들어 있다.
`rebuildEmbeddings`가 있어서 임베딩 기반 검색을 쓴다는 것도 알 수 있다.
`package.json`의 `dependencies`는 비어 있다.
다섯 개가 파일을 나눈 이유가 거꾸로 이해되었다고 글쓴이는 적는다.

### 종합 비교

| 플러그인          | 스타/포크 | 마지막 활동         | 검색 방식               | 시크릿 저장       | 아키텍처               |
| ----------------- | --------- | ------------------- | ----------------------- | ----------------- | ---------------------- |
| obsidian-llm-wiki | 551/68    | 9월 1일             | 그래프 PPR, 임베딩 없음 | OS keychain       | mixin(`Object.assign`) |
| AI Wiki           | 4/0       | 9월 2일             | RAG                     | `local.json` 분리 | 얇은 main과 Controller |
| AI RAG + LLM Wiki | 4/0       | 하루 만에 중단(4월) | RAG(리랭크, 퓨전)       | 불명              | 서비스 30개            |
| Auto LLM Wiki     | 13/4      | 8월 20일            | 불명                    | 불명              | Provider 인터페이스    |
| Ziran LLM Wiki    | 1/0       | 8월 27일            | 에이전트 도구 호출      | 불명              | 에이전트와 음성        |
| GenWiki           | 1/0       | 6월(멈춤)           | RAG(임베딩)             | 불명              | 단일 파일              |
| 글쓴이의 플러그인 | 비공개    | 진행 중             | RAG                     | 평문 `data.json`  | main과 ChatView        |

종합 글의 결론은 세 가지다.
시크릿 저장은 검증할 수 있었던 두 곳(obsidian-llm-wiki,
AI Wiki)이 모두 키를 동기화 대상에서 뺐으므로 바로 손봐야 할 하나다.
검색은 RAG가 다수이고 그래프는 소수지만 근거가 있으며,
링크가 안 걸린 진짜 관련 정보를 놓칠 수 있다는 대가가 있다.
아키텍처는 GenWiki의 파일 하나에서 AI RAG의
서비스 30개까지 규모에 따라 이동하는 스펙트럼으로 보인다.

글쓴이는 처음 남은 차별점이라 생각했던 두 가지를 다시 파 보고 철회한다.
여섯 개는 모두 개념과 엔티티 위키에 집중했고, 팀원의 성장 궤적과
1:1 면담록을 대화하듯 추적하는 관리자 시점의 사람 추적은 어디에도 없었다.
그런데 글쓴이의 아키텍처는 엔티티 페이지가 새 정보를 받을 때마다 하나의
서술로 병합되어 몇 번째 만남의 얘기인지 같은 회차 경계가 사라진다.
그래서 이 목표는 아키텍처를 새로 짜야 가능하고 그럴 계획은 없다.
RAG의 오탐 걱정은 근거로 든 사례가 `RagRetriever` 밖의
기능 설계 논의에서 난 것이었고, `RagRetriever`를 실제 볼트(329개
노트)로 모델 둘을 바꿔 두 번 재 봐도 오탐이 한 건도 없었다.
결국 행동으로 이어진 것은 API 키를 `local.json`으로 옮기는 일 하나였다.

## 분석

### 검색 방식은 오탐과 누락 중 어느 위험을 받을지의 선택이다

여섯 개 중 그래프 PPR을 택한 곳은 하나이고 나머지는 임베딩이나 에이전트 호출을
쓰는데, 글쓴이는 이를 우열이 아닌 트레이드오프로 읽는다.
임베딩 검색은 구현이 단순하지만 의미가 비슷해 보이는데
실제로는 무관한 노트가 올라오는 오탐 위험이 이론상 있다.
그래프 검색은 링크가 있어야만 관련 있다고 보기 때문에 그 위험이 구조적으로
줄어드는 대신, 링크가 걸리지 않은 진짜 관련 정보를 놓칠 수 있다.

흥미로운 것은 글쓴이가 이 이론적 위험을 자기 시스템에서 직접 잰 결과다.
종합 글에서 `RagRetriever`를 329개 노트로 두 번 쟀더니 오탐이 한 건도 없었다.
이론상의 위험과 실측의 위험이 다를 수 있다는 점이,
그래프가 낫다는 주장도 자체 벤치마크의 주장일 뿐임을 함께 일깨운다.

### 설계의 규모, 스타 수, 유지 상태는 세 가지 다른 신호다

AI RAG + LLM Wiki는 서비스 30개를 갖췄지만 생성과 마지막 push가 하루 차이였고,
AI Wiki는 스타가 4개뿐인데 조사 당일까지 커밋되었으며,
obsidian-llm-wiki는 지표가 가장 큰데 코드 구조는 더 단순했다.
글쓴이는 이 세 신호가 서로 다르다는 것을 연재의 가장 큰 배움으로 꼽는다.

파일 개수나 기능 목록은 진지함의 증거가 아니라는 판단은 간단하지만 실용적이다.
이후 다른 프로젝트를 참고할 때 먼저 볼 것으로 `pushed_at`과
`created_at`의 간격, 그리고 이슈 트래커의 실제 활동이 제시된다.
규모와 이력을 분리해서 본다는 규칙은 코드 리뷰만이
아니라 의존성 선택에도 적용된다.

### 아키텍처는 파일 하나에서 서비스 계층까지 이어지는 스펙트럼이다

글쓴이는 여섯 개와 자기 플러그인을 단일 파일, main과 ChatView 이원화,
Provider 인터페이스, Controller 분리, mixin, 서비스 30개 순으로 놓는다.
규모가 커질수록 이 스펙트럼을 따라 자연스럽게 이동한다는 것이다.
GenWiki의 1099줄은 인제스트 로직이 어디서 끝나고 쿼리 로직이 어디서
시작하는지 찾는 일 자체가 일이라는 점에서 분리의 이유를 거꾸로 보여 준다.

이 구도에서 지금 규모에 서비스 계층까지 갈 필요는 없고
기능이 늘면 Controller 분리 정도를 고려하라는 결론은 구체적이다.
다만 분리의 이유를 규모에서 찾는 이 설명은, AI RAG의 서비스 30개가 하루 만에
생긴 사례처럼 규모와 성숙이 같이 움직이지 않는다는 앞의 발견과 긴장한다.

### 시크릿은 동기화 대상 바깥에 두는 것이 가장 실질적인 차이였다

여섯 개 중 두 곳이 API 키를 `data.json` 바깥에
두었다는 사실이 연재의 유일한 실행 항목으로 남았다.
`data.json`은 Obsidian Sync나 CouchDB LiveSync 같은 볼트 동기화 대상에
그대로 들어가므로, 평문 키는 동기화 서버로 올라간다.
두 곳의 해법은 OS keychain과 기기 로컬 `local.json`으로 서로 다르다.

글쓴이가 이 발견을 이름 고민보다 훨씬 급하게 손볼 부분이라고
적은 것은, 남의 코드를 읽는 일의 가치가 기능 모방이
아니라 자기 코드의 빈틈을 찾는 데 있음을 보여 준다.
참고 대상이 고르게 좋을 필요도 없다.
스타가 4개뿐인 프로젝트가 가장 쓸모 있는 단서를 줄 수 있다.

## 비평

### 표본이 작고 비교표의 빈칸이 많다

종합 비교표의 검색 방식과 시크릿 저장, 아키텍처 칸 중 여럿이 불명으로 남는다.
시크릿 저장은 여섯 개 중 두 곳만 알아냈는데,
글의 “검증 가능했던 두 곳이 전부 빼 뒀다”는 결론은 표본 둘에서 나온 것이다.
글쓴이도 이 범위를 적고 있지만, 그 위에서 쓴 “가장 실질적이고
급한 발견”이라는 강조는 여섯 개 전체에 대한 말처럼 읽힌다.

검색 방식도 다수파가 RAG라는 서술은 확인된 곳만 센 것이고,
Auto LLM Wiki의 검색 방식은 끝내 정리되지 않는다.
조사가 소스 전부를 읽은 것이 아니라 구조를 읽은
것임은 각 글이 주요 폴더와 파일 이름 위주로 설명하는 데서도 드러난다.

### 지표로 프로젝트의 운명을 단정한다

AI RAG + LLM Wiki의 제목은 서비스 30개짜리 설계가 하루 만에 버려졌다고 단정한다.
근거는 `created_at`과 `pushed_at`의 하루 차이, 스타 4개, 포크 0개다.
그러나 이 값은 GitHub의 메타데이터이며, 하루 만에 올린 뒤 완성된 것으로
보았을 가능성, 다른 저장소에서 개발이 이어졌을 가능성,
기본 브랜치 밖의 작업을 반영하지 못했을 가능성을 가르지 못한다.
글은 이슈 트래커의 실제 활동을 먼저 보라고
권하지만 이 프로젝트의 이슈 활동은 소개하지 않는다.

같은 방식으로 GenWiki는 6월 이후 멈춘 프로젝트로 평가되는데,
마지막 push 이후의 간격이 지속성을 가리킨다는 가정이 검증 없이 쓰인다.
글쓴이 스스로 스타와 개발 강도가 비례하지 않는다고
말하면서도 판단의 근거는 같은 지표에서 나온다.

### 비교의 기준이 글쓴이의 플러그인에 맞춰져 있다

비교표의 행은 검색, 시크릿, 아키텍처이고
열은 글쓴이의 플러그인이 같은 칸을 가진 항목이다.
Ziran의 파인만 학습처럼 글쓴이의 플러그인에 없는 새 각도는
“가장 참고할 만한 새로운 각도”로 언급되지만 종합 표에는 들어가지 않는다.
Auto LLM Wiki의 Office 문서 파싱과 변경 미리보기도 마찬가지다.
평가의 틀이 자기 코드에 이미 있는 것과의
대조이므로 가장 큰 차이 두 가지는 비교표 바깥에 남는다.

또 obsidian-llm-wiki의 kNN 대비 우위 27.1% 대 24.1%는
개발자의 자체 벤치마크 수치를 옮긴 것이다.
글쓴이는 이를 주장이라고 부르지만 어떤 데이터와 질문으로 쟀는지는 적지 않는다.

### 시크릿 분리의 보안 수준을 구분하지 않는다

AI Wiki의 `local.json`은 동기화를 막을 뿐이고,
파일 자체가 디스크에 평문으로 남는지는 글에 없다.
obsidian-llm-wiki의 OS keychain은 운영체제가 보호하는 저장소다.
두 방식은 위협 모델이 다르다.
글은 둘을 같은 해법의 묶음으로 보고 “동기화 대상에서 뺐다”는 한 가지로
요약하지만, 글쓴이가 어느 쪽을 택할지는 정하지 않는다.

## 인사이트

### AI가 설계를 값싸게 만들면 신뢰 신호는 코드의 모양에서 이력으로 옮겨 간다

하루 만에 서비스 30개짜리 뼈대를 만들 수 있다는 관찰은 그 자체로 시대의 증거다.
AI 코딩 도구가 구조를 만드는 비용을 낮추면 폴더 구조, 서비스 개수,
문서화 수준 같은 정교함의 신호가 더는 노력의 증거가 되지 못한다.
AI Wiki의 `docs/superpowers` 폴더는 이미 개발 방법론이
코드에 남는 시대에 접어들었음을 보여 준다.

그러면 신뢰의 단서는 구조가 아니라 시간으로 옮겨 간다.
얼마나 오래, 얼마나 자주 다시 손댔고
이슈가 실제로 처리되었는지가 남는 신호가 된다.
이는 스타 수나 코드 규모에 의존하던 오래된 판단 습관이 약해지는 방향이고,
뒤집어 보면 하루짜리 몰입의 산출물이 좋은 참고 자료일 수도 있다는 뜻이다.
AI RAG의 30개 서비스가 보여 주는 RAG 파이프라인의
구성 요소 목록은 실제로 쓸모 있는 설계 도감이다.

### 설정과 비밀은 수명과 범위가 다르다

`data.json` 하나에 모든 설정을 넣는 단순함은 동기화가 개입하는 순간 무너진다.
설정은 기기 사이에 따라가야 하지만 API 키는 따라가면 안 된다.
같은 파일 안에서 값마다 이동해도 되는 범위가 다르다.

여기서 일반 원칙이 나온다.
플러그인이 저장하는 값은 동기화되는가, 기기에 머무는가,
운영체제 비밀 저장소에 있어야 하는가로 먼저 분류해야 한다.
이 분류가 없으면 사용자가 볼트 동기화를 켜는
순간 코드 한 줄 바뀌지 않은 플러그인이 키를 밖으로 내보내게 된다.
마이그레이션은 또 하나의 요구다.
기존 사용자의 평문 키를 옮길 때 쓰기에 성공한 뒤에만 원본을
지우는 2단계 순서는 이 원칙의 실행 세부다.

### 차별점은 파 보기 전에 세운 가설이다

글쓴이는 처음에 사람 추적과 RAG 검증 게이트를 차별점으로
정리했다가 두 가지 모두 근거가 없음을 확인했다.
하나는 코드를 뜯어 보니 현재 아키텍처가 뒷받침하지 못했고,
다른 하나는 직접 실측하니 오탐이 없었다.
경쟁 조사의 가장 위험한 결과는 모르는 것이
아니라 근거 없이 단정한 차별점을 믿는 일이다.

이 사례에서 철회는 비교 조사가 일을 줄이는 방식을 보여 준다.
만들지 않아도 되는 기능 두 개를 만들기 전에 걸러냈고,
그것이 처음 계획했던 차별화보다 이 시리즈의 가장 큰 산출이다.
다만 철회는 조사의 끝이 아니라, 남은 목표(관리자 시점의 사람 추적)가
아키텍처 재설계를 요구한다는 새로운 비용을 드러내는 시작이기도 하다.
