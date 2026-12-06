---
paths:
  - "**/*.md"
---

# Glossary

This file is the single place for every decision about a term: whether it
stays in English, which Korean form it takes, which renderings are rejected.
Proper nouns (Twitter and the like) and rules about style, vocabulary and
figures of speech are not terms and stay in the rule files. Rules elsewhere describe the behavior and point here for the
words. A word decision that lives only in a chat message, a footnote, a
commit message, an agent's memory or another rule file does not exist.

## How to use it (ABSOLUTE PRIORITY)

1. Before writing, look up every technical term and product vocabulary you
   are about to use. A listed row is
   binding. A term that is not listed follows the form the field itself uses,
   and is then added as a row (rule 2).
2. Any doubt, however small, means a row. Doubt is any of these: the
   English-or-Korean choice is not settled, more than one Korean rendering
   exists, a Korean word could be read another way, the word is clipped,
   coined or newly combined, a Korean word already carries another meaning in
   the field, or the user corrected or rejected a term. When unsure whether it is doubtful, it is doubtful.
3. Add or change the row in the same task, before reporting, without asking.
   Never postpone it to a later task and never leave the decision only in
   the conversation. A word the user names, corrects or rejects goes in at
   once, with `Decided by the user` in the Note column, and stays final for
   every later document. A word the agent decided by itself is marked
   `Provisional` and is listed in the final report so the user can overrule it.
   English is the default form. An agent never switches a term to a Korean
   form by itself: it records the English term and, when a Korean rendering is
   plausible, names it in the Note as `Candidate: <Korean>`. A candidate becomes
   Form `Korean` only when the user says so.
4. Move term-level decisions here, not into other files. When a rule file
   records the form of a specific term, put it in this table and leave the rule
   file with the behavior and a pointer. Word lists that are not terms
   (proper nouns, banned vocabulary, figures of speech, connectives) stay in
   their rule files.
5. When a row is added or changed because of a correction, search the whole
   document and every other document written in the same session for the
   same family of word, and fix them all in the same edit.
6. The Term column is always the English term. Never put a Korean word in it
   and never translate Korean into it. A Korean rendering the user rejected is
   recorded under the English term it renders, with the Korean word named in
   the Note. Keep the table in ABC order by the Term column. A Term cell holds exactly one
   term, never a list and never alternatives; each term gets its own row. Write
   every row as `| a | b | c | d |` with exactly one space inside each cell edge
   and never align the columns, so that adding a term changes only its own line.

## Forms

- `English`: the term stays in English in Korean text. No Hangul coinage and
  no transliteration unless the Korean column allows it.
- `Korean`: the Korean form in the Korean column is used. Only the user decides
  this form.
- A `Candidate:` in the Note column is a Korean rendering under consideration.
  It is not used in documents until the user adopts it.
- `Forbidden`: the word must not be used in this sense. The Korean column gives
  the plain wording to write instead. A gloss in parentheses never excuses a
  forbidden word.

Where a Korean word could be read more than one way, the English goes next to
it in parentheses, in every heading, table label and section a reader may
enter on its own. A term with a footnote-worthy sense (the rendering would
mislead) also gets an explanatory footnote in Korean prose that carries no URL.

## Terms

| Term | Form | Korean equivalent | Note |
| --- | --- | --- | --- |
| accountability gate | English | none | An agent step that waits for the human's approval before an action that is hard to undo. Provisional. Candidate: 책임 관문. |
| action | English | none | Keep `action`. Never 업무, and never 행동 as a replacement. Decided by the user. |
| active-active | Korean | 액티브-액티브 | The Korean transliteration is allowed. Decided by the user. |
| agent teams | Korean | 에이전트 팀 | Anthropic's coordination pattern of persistent workers claiming tasks from a shared queue. Write the English alongside in headings and at first use. Provisional. |
| agentic engineering | English | none | Engineering in which a person directs coding agents and stays responsible for design and review. Candidate: 에이전트 기반 엔지니어링. Provisional. |
| AI factory | English | none | The source's own term for an automated workflow that chains agents to build software. Never 에이전트 공장. Provisional. |
| alignment | English | none | Making an AI model act according to intended goals and norms. Never use 정렬 alone, which also means sorting. Candidate: 정렬. Provisional. |
| anti-cheat | English | none | Software that detects or blocks cheating in online games. Never 안티치트. Candidate: 부정행위 방지. Provisional. |
| anti-circumvention | English | none | The DMCA ban on bypassing access controls. Candidate: 접근 통제 우회 금지. Provisional. |
| attribution | English | none | Assigning credit for a conversion to an ad or channel. Never 어트리뷰션. Decided by the user. |
| automated reasoning | English | none | Formal-logic checking of rules and policies, as in AWS Greenlight. Candidate: 자동 추론. Provisional. |
| automation bias | English | none | Deferring to an automated output without checking it. Never 자동화 편향 alone. Provisional. |
| Baby Step Giant Step | English | none | Algorithm for small-range discrete logarithms. Never transliterate. Provisional. |
| backdrop | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| backend | English | none | The storage system behind a gateway (POSIX filesystem, ScoutFS, Azure Blob Storage, another S3 server). Candidate: 백엔드. Provisional. |
| bead | English | none | The source's own term for one unit of work in an agent backlog. Never 비드. Provisional. |
| benchmaxxing | English | none | Tuning a model to score high on benchmarks beyond its real ability. Never 벤치맥싱. Candidate: 벤치마크 최적화. Provisional. |
| bitter lesson | English | none | Sutton's observation that general methods with more compute beat built-in human knowledge. Never 쓰라린 교훈 in documents. Provisional. |
| blend shape | English | none | A stored mesh deformation target blended by weight. Never 블렌드 셰이프. Provisional. |
| blocklist | English | none | A hashed list of known-bad keys, as in badkeys. Candidate: 차단 목록. Provisional. |
| bootstrap | English | none | Seeding a client SDK with values computed elsewhere, usually by a server SDK. Never 부트스트랩. Provisional. |
| bounding box | English | none | A rectangle that marks where an object sits in an image. Never 바운딩 박스 alone in headings. Provisional. |
| bucket | English | none | The top-level container of objects in S3. Candidate: 버킷. Provisional. |
| catchiness | English | none | The pull that makes someone want to try a game, beyond mere shock. Candidate: 눈길을 끄는 힘. Provisional. |
| CCADB | English | none | Common CA Database. Keep the abbreviation. Provisional. |
| cell sentence | English | none | CellGemma's term for a cell written as an ordered sequence of its active genes. Never 세포 문장. Provisional. |
| certificate authority | English | none | The organization that issues TLS certificates; abbreviated CA. Candidate: 인증 기관. Provisional. |
| checkpoint | English | none | A point where an agent stops and waits for the human to judge. Never 체크포인트. Provisional. |
| circuit breaker | English | none | A budget or limit that stops a runaway loop. Provisional. |
| citizen science | English | none | Public participation in research. Candidate: 시민과학. Provisional. |
| clean-room | English | none | A reimplementation procedure that separates people who saw the original from people who implement. Provisional. |
| CLI | English | none | Command-line interface. Keep the abbreviation. Provisional. |
| client | Korean | 클라이언트 | Write 클라이언트. Keep it apart from `customer` (고객) when both appear. Decided by the user. |
| code point | English | none | A registered numeric identifier for a protocol option such as a TLS key exchange. Never 코드 포인트. Provisional. |
| coding agent | English | none | An agent that writes and edits code. Candidate: 코딩 에이전트. Provisional. |
| cognitive debt | English | none | The MIT Media Lab term for reduced mental engagement from AI assistance. Candidate: 인지 부채. Provisional. |
| cold switch | English | none | Switching to a longer cache lifetime after the first miss. Never 콜드 전환. Provisional. |
| collaborative intelligence | English | none | The source's own term for several AI agents working together. Never 협업 지능. Provisional. |
| compaction | English | none | Summarizing old context in an agent. Never 압축 alone, which collides with data compression. Provisional. |
| compaction thrashing | English | none | Compaction that keeps refilling the context right away until the harness stops the session. Never 압축 스래싱. Provisional. |
| compression artifact | English | none | Visible or measurable distortion that lossy compression leaves in an image. Never 아티팩트 alone. Candidate: 압축 잡음. Provisional. |
| constraint | English | none | A relationship the runtime keeps true, as in Declare's `{ }` expressions. Candidate: 제약. Provisional. |
| context anxiety | English | none | An agent rushing to finish because it sees its context running out. Never 컨텍스트 불안. Provisional. |
| context graph | English | none | AWS Context's graph of what business terms, rules and data mean, queried by agents. Never 컨텍스트 그래프 alone in headings. Provisional. |
| context layer | English | none | Atlan's term for a governed layer that holds shared business definitions for agents. Provisional. |
| coordination layer | English | none | A layer that tells each agent what the others are doing. Never 조율 계층 alone. Provisional. |
| coordination tax | Korean | 조율 비용(coordination tax) | The overhead each interaction between agents adds. Write the English alongside at first use. Provisional. |
| counter-notification | English | none | A reply that disputes a DMCA takedown notice. Candidate: 이의 제기 통지. Provisional. |
| CRLSet | English | none | Chrome's distribution of revoked certificates. Provisional. |
| crowd augmentation | English | none | The paper's own term for AI agents trained on player contributions that extend a citizen science platform. Never 군중 증강. Provisional. |
| cryptographic agility | English | none | The ability to replace cryptographic algorithms without redesigning a system. Never 암호 민첩성 alone. Provisional. |
| CSP | English | none | Content Security Policy, a browser header that limits what a page may load. Keep the abbreviation. Provisional. |
| cytokine | English | none | An immune signaling protein. Candidate: 사이토카인. Provisional. |
| data catalog | English | none | A searchable inventory of tables, owners and definitions. Candidate: 데이터 카탈로그. Provisional. |
| data test | English | none | A dbt check that a table meets a stated condition. Candidate: 데이터 테스트. Provisional. |
| database branching | English | none | An isolated copy of a production database for developers and agents, as in Aurora PostgreSQL. Never 데이터베이스 브랜칭 alone in headings. Candidate: 데이터베이스 분기. Provisional. |
| datapath | English | none | Declare's `:`-prefixed path that reads from bound data. Never 데이터패스. Provisional. |
| decision support system | English | none | Software that helps decide and coordinate; abbreviated DSS. Never 의사결정 지원 시스템 alone. Provisional. |
| design | Korean | 디자인 | Write 디자인 by default. By context, 설계 or 기획 is also allowed. Decided by the user. |
| distillation | English | none | Training a model on another model's outputs. Never 증류 alone in headings. Candidate: 증류. Provisional. |
| DSL | English | none | Domain-specific language. Keep the abbreviation. Candidate: 도메인 특화 언어. Provisional. |
| early access | English | none | A feature status that is not generally available. Never 얼리 액세스. Provisional. |
| eBPF | English | none | Linux kernel mechanism for running sandboxed programs. Keep the source casing. Provisional. |
| ECDSA | English | none | Elliptic curve digital signature algorithm. Keep the abbreviation. Provisional. |
| embedded analytics | English | none | Analytics placed inside a customer-facing product. Never 임베디드 애널리틱스. Decided by the user. |
| embedding | English | none | A vector that represents the meaning of text so that search can match meaning instead of exact words. Candidate: 임베딩. Provisional. |
| emergence | English | none | Behavior that arises from many simple interacting parts. Candidate: 창발. Provisional. |
| end-to-end encryption | English | none | Encryption on the sender's device that only the recipient's device can undo. Candidate: 종단 간 암호화. Provisional. |
| entourage | English | none | The source's own term for a person's personal group of AI agents. Candidate: 수행단. Provisional. |
| epistemic dependence | English | none | Hardwig's term for relying on others' knowledge. Candidate: 인식론적 의존. Provisional. |
| evil maid | English | none | Attack by someone with brief physical access to an unattended device. Never 이블 메이드. Provisional. |
| exokernel | English | none | An OS design that exposes hardware resources so each application manages its own. Never 엑소커널. Provisional. |
| failover | English | none | Never transliterate to `페일오버`. Decided by the user. |
| federation | English | none | Servers that interoperate so users on one can work with users on another. Candidate: 연합. Provisional. |
| fork-join | English | none | Parallel pattern: split a task, run the parts in parallel, join the results. Keep the hyphenated English form. Provisional. |
| forward secrecy | English | none | Past sessions stay safe even if long-term keys later leak. Never 포워드 시크리시. Candidate: 순방향 비밀성. Provisional. |
| foundation model | English | none | A large model trained on broad data and adapted to many tasks. Candidate: 파운데이션 모델. Provisional. |
| frontier class vulnerability | English | none | The source's own term for a vulnerability found by the newest AI models. Never 프런티어급 취약점 alone. Provisional. |
| gateway | English | none | A server that translates requests of one protocol into operations of another system. Candidate: 게이트웨이. Provisional. |
| generator-verifier | English | none | Anthropic's coordination pattern in which one agent generates and another verifies against explicit criteria. Provisional. |
| Git | English | none | Proper noun: write Git with a capital G in prose; keep lowercase git in commands, paths, branch and tool names. Decided by the user. |
| goodput | English | none | Share of compute that does useful work. Never 굿풋. Provisional. |
| grain | English | none | The unit one table row represents. Never 그레인. Decided by the user. |
| guardrail | English | none | Runtime control that filters or blocks an agent's actions. Provisional. |
| handoff | English | none | Transfer of task ownership from one agent to another. Provisional. |
| hardware root of trust | English | none | The hardware-anchored base of trust for firmware signatures. Never a coined Korean noun. Provisional. |
| harness | Korean | 하네스 | Write 하네스, with `(harness)` alongside in headings and at first use. Decided by the user. |
| harvest now, decrypt later | English | none | Collecting encrypted data now to decrypt it once the capability exists. Write the Korean gloss alongside at first use. Provisional. |
| heartbeat | English | none | The periodic wake-up trigger of an agent. Provisional. |
| holdout evaluation | English | none | An evaluation on data kept out of training. Candidate: 홀드백 평가. Provisional. |
| hook | English | none | A defined point where a harness calls outside code. Never 훅. Provisional. |
| hybrid | Korean | 하이브리드 | A key exchange that combines a classical algorithm with a post-quantum one. Write 하이브리드(hybrid) at first use in a document. Decided by the user. |
| hydration | Korean | 하이드레이션 | Attaching client code to server-rendered HTML. Write 하이드레이션(hydration) at first use in a document. Decided by the user. |
| IAM | English | none | Identity and access management: accounts, access keys, policies, roles. Provisional. |
| illusion of explanatory depth | English | none | Overestimating one's understanding until asked to explain. Candidate: 설명 깊이 착각. Provisional. |
| inflammatory bowel disease | English | none | Crohn's disease and ulcerative colitis; abbreviated IBD. Keep it apart from irritable bowel syndrome (IBS). Candidate: 염증성 장질환. Provisional. |
| intellectual debt | Korean | 지적 부채 | Zittrain's term for effective but unexplained knowledge; the source's term for accepting AI output without understanding. Write 지적 부채(intellectual debt) at first use in a document. Decided by the user. |
| intentionality | English | none | A self-reported measure of how deliberate someone's AI use is, as opposed to habitual. Candidate: 의도성. Provisional. |
| interstitial | English | none | A full-page warning a browser shows before a site loads. Never 인터스티셜. Candidate: 전체 화면 경고. Provisional. |
| IOMMU | English | none | Hardware unit that controls device access to memory. Never 아이오엠엠유. Provisional. |
| kernel lockdown | English | none | Linux feature that stops root from tampering with the kernel. Candidate: 커널 락다운. Provisional. |
| kill chain | English | none | The staged sequence from finding a target to striking it. Never 킬체인 alone. Provisional. |
| kill switch | English | none | A rule that turns a feature off at once. Never 킬 스위치. Provisional. |
| KV cache | English | none | The stored attention keys and values of earlier tokens that a model reuses while decoding. Never KV 캐시 alone in headings. Provisional. |
| launch economics | English | none | The cost of lifting a system into orbit, driven by mass and volume. Candidate: 발사 경제성. Provisional. |
| layer | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| ligature | English | none | Joined glyph for a character sequence such as `=>`. Candidate: 합자. Provisional. |
| lineage | English | none | The trace of where data came from and where it is used. Candidate: 계보. Provisional. |
| LLM | English | none | Large language model. Keep the abbreviation. Never 대규모 언어 모델 alone. Provisional. |
| localStorage | English | none | The browser's local key-value storage. Keep the source casing. Provisional. |
| lossless | English | none | Compression that restores the original exactly. Never 로스리스. Candidate: 무손실. Provisional. |
| lossy | English | none | Compression that discards information. Never 로시. Candidate: 손실 압축. Provisional. |
| maintenance mode | English | none | A product kept running with little new development. Never 유지보수 모드. Provisional. |
| masking policy | English | none | A Snowflake rule that hides column values from some viewers. Candidate: 마스킹 정책. Provisional. |
| material | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| MCP | English | none | Model Context Protocol. Keep the abbreviation. Provisional. |
| measured boot | English | none | Recording each boot stage into TPM registers. Candidate: 측정 부팅. Provisional. |
| merchant of record | English | none | A reseller that handles payment and tax for a seller. Candidate: 판매 대행사. Provisional. |
| merge | Korean | 병합 | Joining Git branches. The whole stage of gathering piece results is 합치기(combine), never 합치기(merge). Provisional. |
| merge queue | English | none | A queue that merges proposed code changes one by one after checks. Never 머지 큐. Candidate: 병합 큐. Provisional. |
| Merkle Tree Certificates | English | none | A post-quantum certificate design built on Merkle trees; abbreviated MTC. Never 머클 트리 인증서. Provisional. |
| message bus | English | none | Coordination pattern in which agents publish and subscribe to events through a router. Provisional. |
| microbiome | English | none | The microbes of a body site and their genes. Candidate: 마이크로바이옴. Provisional. |
| micromanagement | English | none | Reading and checking every output instead of delegating. Candidate: 세세한 통제. Provisional. |
| Mind | English | none | HelloMinds' own name for one of its persistent AI agents. Never 마인드. Provisional. |
| Mission Control | English | none | The macOS feature that shows windows and Spaces. Keep the product name. Provisional. |
| mixture-of-experts | English | none | Model architecture that routes each token to a few experts. Never 혼합 전문가. Provisional. |
| mockup | English | none | A rough playable prototype used to test a game design. Candidate: 시제품. Provisional. |
| multi-agent | Korean | 멀티 에이전트 | Write 멀티 에이전트. Provisional. |
| multiplexer | English | none | Software that keeps terminal sessions alive on a server so clients can disconnect and reattach, as tmux and Rex do. Never 멀티플렉서 alone in headings. Provisional. |
| mutator | English | none | A function that makes a slightly changed copy of a test input. Never 뮤테이터. Provisional. |
| notarization | English | none | Apple's signing check for apps distributed outside the App Store. Candidate: 공증. Provisional. |
| object storage | English | none | Storage that holds data as objects addressed by key, as in S3. Candidate: 오브젝트 스토리지. Provisional. |
| observability | English | none | Watching a running system for lateness, slowness and drift. Candidate: 관측. Provisional. |
| OCR | English | none | Reading text from an image. Keep the abbreviation. Provisional. |
| ontology | English | none | A model of business concepts and their relations that experts add to a context graph. Candidate: 온톨로지. Provisional. |
| open-weight | English | none | A model whose trained weights are published. Candidate: 오픈 웨이트. Provisional. |
| oracle | English | none | The rule that decides whether a test result is correct. Never 오라클 alone in prose where it could be read as the company. Provisional. |
| orbital datacenter | English | none | A datacenter placed on satellites in orbit. Candidate: 궤도 데이터센터. Provisional. |
| orchestrator | Korean | 오케스트레이터 | The agent that plans, delegates and synthesizes. Provisional. |
| orchestrator-subagent | Korean | 오케스트레이터-서브에이전트 | Anthropic's coordination pattern in which a lead agent delegates bounded subtasks to subagents and synthesizes the results. Write 오케스트레이터-서브에이전트, with the English alongside in headings and at first use. Decided by the user. |
| orchestrator-workers | English | none | Anthropic's workflow in which a central model splits a task at runtime and delegates to workers. Provisional. |
| originality | English | none | Distinctiveness of a game that makes its experience irreplaceable. Candidate: 독창성. Provisional. |
| pane | English | none | One split area of a terminal window. Never 창 alone, which also means window. Provisional. |
| parity | Korean | 동작 일치(parity) | Match of behavior with a reference implementation. Write the English alongside. Provisional. |
| passphrase | English | none | An extra secret typed by people that is mixed into the key. Candidate: 암호 문구. Provisional. |
| peer-to-peer | English | none | Coordination pattern in which agents talk to each other directly without a central dispatcher. Provisional. |
| perturbation | English | none | A deliberate change to a cell such as a drug or a gene edit. Candidate: 교란. Provisional. |
| placeholder | English | none | A stand-in value in a template or configuration. Candidate: 자리 표시자. Provisional. |
| Platonic space | English | none | Michael Levin's term for a nonphysical realm of patterns. Candidate: 플라톤적 공간. Provisional. |
| Pollard's Kangaroo | English | none | Algorithm for small-range discrete logarithms. Never transliterate. Provisional. |
| POSIX | English | none | The file interface standard of Unix-like systems; a backend type that serves a directory tree. Provisional. |
| post-quantum cryptography | English | none | Cryptography meant to resist quantum computers; abbreviated PQC. Candidate: 양자 내성 암호. Provisional. |
| precomputation | English | none | Work done ahead of an online attack. Candidate: 사전 계산. Provisional. |
| private exponent | English | none | The RSA secret exponent d. Candidate: 개인 지수. Provisional. |
| property-based testing | English | none | Testing that checks a stated property on many generated inputs. Never 속성 기반 테스트 alone. Provisional. |
| public exponent | English | none | The RSA public exponent e. Candidate: 공개 지수. Provisional. |
| pull request | English | none | A proposed code change submitted to a repository for review. Never 풀 리퀘스트. Candidate: 변경 제안. Provisional. |
| quality gate | English | none | An automated first check that a contribution must pass before human review. Candidate: 품질 관문. Provisional. |
| RDMA | English | none | Remote Direct Memory Access: network transfer that bypasses the kernel network stack. Provisional. |
| recompilation | English | none | Rebuilding a program's source form from its binary to run it elsewhere. Candidate: 재컴파일. Provisional. |
| redaction | English | none | Covering sensitive parts of a document or image before sharing. Never 리댁션. Candidate: 가림 처리. Provisional. |
| reference architecture | English | none | A published design that other makers can follow. Candidate: 기준 설계. Provisional. |
| retopology | English | none | Rebuilding a mesh with clean quad topology. Never 리토폴로지. Provisional. |
| reverse engineering | Korean | 역공학(reverse engineering) | Write the English alongside. Provisional. |
| reverse proxy | English | none | A server in front of an application that forwards requests to it, such as nginx or Caddy. Candidate: 리버스 프록시. Provisional. |
| rigging | English | none | Adding a skeleton and skin weights to a 3D model. Never 리깅 alone. Provisional. |
| row access policy | English | none | A Snowflake rule that limits which rows a viewer sees. Candidate: 행 접근 정책. Provisional. |
| Rubber Ducky | English | none | USB device attack that impersonates a keyboard. Never 러버 덕키. Provisional. |
| sample | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| saveable moment | Korean | 구할 수 있는 순간(saveable moment) | The author's own term. Write the English alongside at first use and in headings. Provisional. |
| scatter-gather | English | none | Pattern that sends work to several units in parallel and gathers the replies. Never transliterate. Provisional. |
| scrollback | English | none | The history of lines that scrolled off a terminal screen. Candidate: 스크롤백 기록. Provisional. |
| sculpting | English | none | Shaping a 3D model with brushes. Never 스컬프팅. Provisional. |
| SDK | English | none | Software development kit. Keep the abbreviation. Provisional. |
| Secure Boot | English | none | UEFI boot-chain signature verification. Never 시큐어 부트. Provisional. |
| security level | Korean | 보안 수준 | The attack cost in bits that a scheme is meant to resist. Write 보안 수준(security level) at first use in a document. Decided by the user. |
| semantic layer | English | none | A layer that defines tables and columns as shared business meaning. Never 시맨틱 레이어. Decided by the user. |
| semantic model | English | none | Power BI term for the modeled tables and measures. Never 시맨틱 모델. Provisional. |
| shader | Korean | 셰이더 | Write 셰이더, never 쉐이더. Decided by the user. |
| shadow mode | English | none | Running a new component on live traffic without acting on its output. Candidate: 섀도 모드. Provisional. |
| shared state | English | none | Coordination pattern in which agents coordinate through a persistent store they all read and write. Provisional. |
| shim | English | none | A thin compatibility piece of code, as in a C shim. Decided by the user. |
| shrinker | English | none | Code that reduces a failing test input to a smaller one that still fails. Never 축소기. Provisional. |
| skill | Korean | 스킬 | An agent skill. Write 스킬. Decided by the user. |
| skill atrophy | English | none | The author's term for losing a skill through disuse. Candidate: 기술 퇴화. Provisional. |
| smart routing | English | none | Amazon Bedrock's feature that picks a model per request by complexity. Candidate: 스마트 라우팅. Provisional. |
| software factory | English | none | The source's own term for an automated setup in which agents build software. Candidate: 소프트웨어 공장. Provisional. |
| source-available | English | none | A license that publishes the source with restrictions, not OSI open source. Never 소스 공개 라이선스. Provisional. |
| space-qualified | English | none | Tested and built to survive launch and the space environment. Candidate: 우주 인증. Provisional. |
| sparse attention | English | none | Attention computed only over a selected subset of context blocks. Candidate: 희소 어텐션. Provisional. |
| stateless | English | none | A server that keeps no request state, so any instance can serve any request. Candidate: 무상태. Provisional. |
| steer | Korean | 조종하다 | Noun steering is 조종. Write the English alongside in headings and at first use. Decided by the user. |
| Strangler Fig | English | none | Martin Fowler's pattern of replacing a system piece by piece behind a stable interface. Never 교살자 무화과. Provisional. |
| subagent | Korean | 서브에이전트 | Write 서브에이전트, with `(subagent)` alongside in headings and at first use. Decided by the user. |
| super intelligence | English | none | The U.S. government texts' term for frontier AI, abbreviated SI. Never 초지능 alone. Provisional. |
| supervisor | English | none | The component that applies a coordination pattern and decides when the combined work is complete. Never translate to 감독자 or 슈퍼바이저. Decided by the user. |
| surface | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| swarm | English | none | Many agents running together. Candidate: 에이전트 무리. Provisional. |
| synthesis | Korean | 종합 | An orchestrator turning subagent results into one answer. Write the English alongside at first use. Provisional. |
| tag manager | English | none | A script container that lets marketing add tracking scripts to a site without code review. Never 태그 매니저. Candidate: 태그 관리자. Provisional. |
| taste gate | English | none | A point where the human must judge a design or taste question. Candidate: 취향 판단 관문. Provisional. |
| technical debt | Korean | 기술 부채 | Cunningham's metaphor for rushed code. Write 기술 부채(technical debt) at first use in a document. Decided by the user. |
| tokenmaxxing | English | none | Pushing AI token consumption as the goal itself. Never 토큰맥싱. Provisional. |
| TPM | English | none | Trusted Platform Module, a hardware security chip. Provisional. |
| tweet | Korean | 트윗 | A long tweet is still a 트윗. Write 스레드 only when the user says so. Decided by the user. |
| URL fragment | English | none | The part of a link after `#`, which browsers never send to the server. Candidate: URL 조각. Provisional. |
| vibe coding | English | none | Coding by prompting an AI model and accepting its output without reading the code, Karpathy's term. Never 분위기 코딩. Candidate: 바이브 코딩. Provisional. |
| vibe game development | English | none | Making games mostly by prompting an AI model. Candidate: 바이브 게임 개발. Provisional. |
| virtual screen | English | none | Ranking many candidate drugs or genes by computer prediction before lab tests. Never 가상 스크린. Provisional. |
| vulnerability marketing | English | none | The source's own term for publicizing a found vulnerability through media. Candidate: 취약점 마케팅. Provisional. |
| warm standby | English | none | Never transliterate to `웜 스탠바이`. Kept in English like failover. |
| web push | English | none | Browser notifications delivered through a push service. Candidate: 웹 푸시. Provisional. |
| WebPKI | English | none | The certificate system browsers use to check a site's identity. Never 웹 PKI. Provisional. |
| Wiener's attack | English | none | An attack on RSA keys with a small private exponent. Provisional. |
| worker | Korean | 워커 | An agent that a supervisor or orchestrator assigns subtasks to. Provisional. |
| worktree | Korean | 워크트리 | git worktree. Write 워크트리 as a common noun in prose. Decided by the user. |
| zero-knowledge | English | none | A service design in which the server cannot read the data it stores. Candidate: 영지식. Provisional. |
