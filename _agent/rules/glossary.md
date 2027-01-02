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

## Bilingual Notation (병기) (ABSOLUTE PRIORITY)

The user values bilingual notation highly and decided that it is kept
everywhere it is called for.

- A row has bilingual notation when its Korean cell shows the English in
  parentheses, or its Note says `Write ... alongside`, `at first use`, or
  `Write X(english) at first use in a document`. Every row whose Form is
  `Korean` and whose Note carries such a sentence is covered.
- At the first use of the Korean term in a document, write the Korean followed
  at once by the English in parentheses, with no space between them:
  `이벤트 소싱(event sourcing)`. Later uses in the same document are Korean only.
- The first use is the first occurrence in the body text. A heading, a table
  label or a section a reader may enter on its own gets the English too, as
  the paragraph above says.
- The English is the Term column's spelling, or the longer form in the Korean
  cell when it gives one (`일반 수체 체(GNFS, General Number Field Sieve)`).
- It does not go inside code, a URL, a link target, or the title of a source
  that is quoted as written.
- Never remove an existing bilingual notation when editing a document.
- When a row is added or changed to a Korean form, put the notation sentence in
  its Note, then add the notation at the first use in every document that
  already uses the word, as rule 5 of `How to use it` requires.
- After adding the English, rejoin and re-break the sentence to 80 display
  columns and run the layout check.
- A word that only shares letters with the term (`블룸버그` for `블룸`) is not
  the term and takes no notation.

## Terms

| Term | Form | Korean equivalent | Note |
| --- | --- | --- | --- |
| 0-click | English | none | An attack that needs no action from the victim, as in Calif's AirDrop chain; also written zero-click. Candidate: 제로클릭. Provisional. |
| 9-9-6 | English | none | A work schedule of 9 a.m. to 9 p.m., six days a week. Keep the form. Provisional. |
| A/B test | Korean | A/B 테스트 | Randomly splitting live traffic between two versions to compare results. Decided by the user. |
| A2A | English | none | Agent2Agent: a protocol for agents to talk to other agents. Keep the abbreviation. Provisional. |
| abc conjecture | English | none | The number-theory conjecture that for coprime a + b = c, c is at most a constant times rad(abc) to the power 1 plus epsilon. Candidate: abc 추측. Provisional. |
| ablation | English | none | An experiment that removes one part, here a block of instruction text, and compares results. Never 소거 실험 in documents. Candidate: 제거 실험. Provisional. |
| abliterated model | English | none | An open model whose refusal behavior was removed by editing its weights. Candidate: 거부 제거 모델. Provisional. |
| abstract interpretation | English | none | Static analysis that checks a simpler, sound abstraction of a program and may answer I don't know. Candidate: 추상 해석. Provisional. |
| accessibility tree | English | none | The tree of roles and labels an app exposes to assistive technology, which Cua Driver reads. Candidate: 접근성 트리. Provisional. |
| accountability gate | English | none | An agent step that waits for the human's approval before an action that is hard to undo. Provisional. Candidate: 책임 관문. |
| accuracy retention | English | none | A compressed model's benchmark score divided by the original model's score. Candidate: 정확도 유지율. Provisional. |
| ACP | English | none | The agent protocol entry point listed beside the terminal TUI and headless mode in Qwen Code's harness. Keep the abbreviation. Provisional. |
| action | English | none | Keep `action`. Never 업무, and never 행동 as a replacement. Decided by the user. |
| active parameters | English | none | The number of parameters a mixture-of-experts model uses for each token, as in 95B total and 7B active. Candidate: 활성 파라미터. Provisional. |
| active-active | Korean | 액티브-액티브 | The Korean transliteration is allowed. Decided by the user. |
| actor | English | none | Agent Substrate's unit for one agent session, whose state is kept apart from the pod that runs it. Candidate: 액터. Provisional. |
| adaptive unloading | English | none | Eclectic's setting that releases the memory of instruments whose tracks hold no notes to play and wakes them on demand; the DAW's adaptive loading and freeze do the same for rendered audio. Candidate: 적응형 언로딩. Provisional. |
| ADE | English | none | Agentic development environment: the app a developer uses to direct coding agents, as in Hive. Keep the abbreviation. Provisional. |
| admission control | English | none | A cap on how much work a database accepts at once, so that one runaway agent cannot slow it for everyone. Candidate: 수용 제어. Provisional. |
| adversarial interoperability | English | none | Making a product work with another vendor's product without that vendor's permission. Candidate: 적대적 상호운용성. Provisional. |
| adversarial pair | English | none | Two agents given opposed roles, one that builds and one that only critiques, as in Intent. Candidate: 적대적 짝. Provisional. |
| advocacy organization | English | none | A nonprofit that campaigns on a policy, such as Public First Action, a 501(c)(4). Candidate: 정책 옹호 단체. Provisional. |
| AECI | English | none | Anthropic's internal version of Epoch's Capabilities Index, the capability measure METR fitted trends to. Keep the abbreviation. Provisional. |
| AEO | English | none | Answer engine optimization: making content likely to be quoted or recommended by AI answer engines. Keep the abbreviation. Provisional. |
| agency | English | none | The human drive to decide what to change in the world and why, which Willison says agents lack. Candidate: 주체성. Provisional. |
| agent cluster | English | none | A group of ECMAScript agents (windows, iframes, workers) that can share memory, which some browsers run as one process; in the Web Locks spec, locks span agents that share a storage bucket even across clusters. Never 에이전트 클러스터 alone. Provisional. |
| agent loop | Korean | 에이전트 루프(agent loop) | The cycle in which a model reasons, calls tools and reads results until a task ends. Write the English alongside at first use in a document. Decided by the user. |
| agent teams | Korean | 에이전트 팀 | Anthropic's coordination pattern of persistent workers claiming tasks from a shared queue. Write the English alongside in headings and at first use. Provisional. |
| agent trace | English | none | The full log of a coding agent session, as collected by commontraces. Distinct from the observability sense of trace. Candidate: 작업 기록. Provisional. |
| agentic coding | Korean | 에이전틱 코딩 | Writing software by having an AI agent read, edit and run code. Never 에이전트 코딩 or 에이전트형 코딩. Decided by the user. |
| agentic engineering | English | none | Engineering in which a person directs coding agents and stays responsible for design and review. Candidate: 에이전트 기반 엔지니어링. Provisional. |
| agentic swarm | English | none | Many agents working together on one task as a default mode, as in Elad Gil's forecast. Candidate: 에이전트 무리. Provisional. |
| aggregator | English | none | A platform that lists many sellers' options, prices and booking tools in one place, such as Expedia. Candidate: 애그리게이터. Provisional. |
| AI factory | English | none | The source's own term for an automated workflow that chains agents to build software. Never 에이전트 공장. Provisional. |
| AI mania | English | none | Simon Willison's name for being unable to stop building with AI, losing sleep over one more prompt; distinct from AI psychosis. Keep the form. Provisional. |
| AI psychosis | English | none | Hashimoto's definition: a company or person whose judgment is miscalibrated, so it focuses on and accepts the wrong things because AI makes things work easily. Candidate: AI 정신병. Provisional. |
| AI skill | English | none | A person's ability to get good results from AI tools, as in the Ask HN thread; not the agent skills of the `skill` row. Write the Korean gloss alongside at first use. Provisional. |
| AI SRE | English | none | A product category: an AI agent that does the site reliability work of investigating and handling incidents. Provisional. |
| AI trendsetter | English | none | DoorDash's internal name for the few employees who get disproportionate results from AI tools. Provisional. |
| AI-native | English | none | A company or product built around AI from the start, as opposed to an incumbent that adds AI. Candidate: AI 네이티브. Provisional. |
| airgapped | English | none | Physically isolated from other networks, as in the CNAS testbeds. Candidate: 망 분리. Provisional. |
| alert fatigue | English | none | Responders ignoring alerts because too many of them fire. Candidate: 경보 피로. Provisional. |
| alias | English | none | A stable read name that points to a branch or tag, as in LambdaDB. Candidate: 별칭. Provisional. |
| alignment | English | none | Making an AI model act according to intended goals and norms. Never use 정렬 alone, which also means sorting. Candidate: 정렬. Provisional. |
| allowlist | English | none | A list of destinations or actions that are permitted while everything else is refused. Candidate: 허용 목록. Provisional. |
| amended complaint | English | none | A complaint refiled with changes after a court dismisses part of it. Candidate: 수정 소장. Provisional. |
| AMFI | English | none | Apple Mobile File Integrity: the macOS kernel policy that checks code signatures. Keep the abbreviation. Provisional. |
| annotation cycle | English | none | The source's own term for the loop of adding inline notes to `plan.md` and sending Claude back to the document. Candidate: 주석 사이클. Provisional. |
| anti-cheat | English | none | Software that detects or blocks cheating in online games. Never 안티치트. Candidate: 부정행위 방지. Provisional. |
| anti-circumvention | English | none | The DMCA ban on bypassing access controls. Candidate: 접근 통제 우회 금지. Provisional. |
| anti-pattern | Korean | 안티패턴 | A once-sound practice that now costs more than it gives, as in the harness anti-patterns of Anthropic's playbook. Decided by the user. |
| antialiasing | Korean | 안티앨리어싱 | Smoothing the jagged edges of rendered shapes. Decided by the user. |
| AOT | English | none | Ahead-of-time compilation: compiling to native code before the program runs. Keep the abbreviation. Provisional. |
| APE | English | none | Actually Portable Executable: Cosmopolitan's single-file executable format that runs on several operating systems. Keep the abbreviation. Provisional. |
| APFS | English | none | Apple File System, the successor of HFS+ that macOS has used since 2017. Keep the abbreviation. Provisional. |
| approval mode | English | none | Qwen Code's setting for how tool calls are confirmed: per call, auto-edit, or classifier-driven auto mode. Candidate: 승인 모드. Provisional. |
| approval testing | English | none | Testing in which a system's human-readable output file is approved once and later runs are compared with it. Candidate: 승인 테스트. Provisional. |
| AREC | English | none | Clipy's open plain-text recording format (recording.arec): Markdown with transcript, key moments and screenshots. Keep the name. Provisional. |
| arena | English | none | A block of memory from which allocations are bumped and freed all at once. Never 아레나 alone. Provisional. |
| arithmetic tensor geometry | English | none | OpenAI's name for the geometry of tensors with a per-prime size measure that its 2026 math papers use. The video title writes 산술 텐서 기하학; write arithmetic tensor geometry(산술 텐서 기하학) at first use. Candidate: 산술 텐서 기하학. Provisional. |
| ARPU | English | none | Average revenue per user. Keep the abbreviation. Provisional. |
| ARR | English | none | Annual Recurring Revenue, or the source's Annualized Run-rate Revenue; write which one is meant. Keep the abbreviation. Provisional. |
| articulation | English | none | A playing technique of an instrument such as staccato, trill or tremolo. Candidate: 주법. Provisional. |
| articulation map | English | none | A table that maps articulation names to the keyswitches or controls a sampled instrument understands, as in Cubase expression maps and Eclectic. Candidate: 아티큘레이션 맵. Provisional. |
| artifact | Korean | 아티팩트(artifact) | A page or app Claude makes that can be shared by link and added to a Claude profile. Write the English alongside at first use. Decided by the user. |
| ASI | English | none | Artificial super-intelligence: models that outperform human beings, as the Rebel Playbook defines it. Keep the abbreviation. Provisional. |
| ASR | English | none | Automatic speech recognition: turning speech into text. Keep the abbreviation. Provisional. |
| assertion | English | none | The statement in a test that compares a result with the expected value. Candidate: 단언. Provisional. |
| asset | English | none | A model, texture, sound or other content file used in a game. Never 자산 for this sense. Candidate: 에셋. Provisional. |
| atomic task | English | none | A small task that can finish independently within one context window. Candidate: 원자적 작업. Provisional. |
| ATS | English | none | Applicant tracking system: the software employers use to collect and filter job applications. Keep the abbreviation. Provisional. |
| attention | English | none | A model operation that combines information from tokens using learned scores. Candidate: 어텐션. Provisional. |
| attribution | English | none | Assigning credit for a conversion to an ad or channel. Never 어트리뷰션. Decided by the user. |
| audio tagging | English | none | Labeling what kind of sound a clip holds, such as a siren or music. Candidate: 오디오 태깅. Provisional. |
| authentication identity | English | none | The identity tied to the credentials in a SASL exchange, abbreviated authcid in PLAIN. Candidate: 인증 신원. Provisional. |
| authorization identity | English | none | The identity the client asks to act as in a SASL exchange, abbreviated authzid. Candidate: 권한 부여 신원. Provisional. |
| auto mode | English | none | Claude Code's permission mode in which a classifier approves or blocks each action without asking the user. Keep the form. Candidate: 자동 모드. Provisional. |
| autofix | English | none | An automatic code or configuration fix that a tool opens as a pull request. Provisional. |
| automated reasoning | English | none | Formal-logic checking of rules and policies, as in AWS Greenlight. Candidate: 자동 추론. Provisional. |
| automation bias | English | none | Deferring to an automated output without checking it. Never 자동화 편향 alone. Provisional. |
| automerge | English | none | Merging a pull request automatically after automated checks, without human review. Never 자동 병합 alone in headings. Candidate: 자동 병합. Provisional. |
| autorouter | English | none | Software that draws the copper traces of a circuit board automatically. Candidate: 자동 배선기. Provisional. |
| autotuning | English | none | Running small benchmarks on the current hardware to pick the fastest kernel variant, as in CubeCL. Candidate: 자동 튜닝. Provisional. |
| awareness | English | none | The Yjs protocol for short-lived shared state such as cursors, selections and who is online. Never 인식. Candidate: 접속 상태. Provisional. |
| B2A | English | none | Business-to-agent: selling to AI agents that buy on a person's behalf. Keep the abbreviation. Provisional. |
| Baby Step Giant Step | English | none | Algorithm for small-range discrete logarithms. Never transliterate. Provisional. |
| backbone | Korean | 백본(backbone) | The main network of a model that the other parts attach to. Write 백본(backbone) at first use in a document. Decided by the user. |
| backchannel | English | none | A short listener response such as uh-huh or yes that a voice model gives while the user is still speaking. Candidate: 맞장구. Provisional. |
| backdoor | Korean | 백도어 | A hidden function that gives whoever planted it access that others do not have. Decided by the user. |
| backdrop | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| backend | English | none | The storage system behind a gateway (POSIX filesystem, ScoutFS, Azure Blob Storage, another S3 server). Candidate: 백엔드. Provisional. |
| background worker | English | none | A PostgreSQL process that an extension runs inside the server. Candidate: 백그라운드 워커. Provisional. |
| backlink | English | none | A link from another site to a page, which classic SEO counts as a vote of authority. Candidate: 백링크. Provisional. |
| backlog | English | none | The list of work items waiting to be done, as in Noodle's todos file. Candidate: 백로그. Provisional. |
| backpressure | English | none | The slow end of a system telling the fast end to wait; here, pausing a loop when its open PRs reach a limit. Candidate: 배압. Provisional. |
| backpropagation | English | none | Computing a model's error gap and pushing it back to adjust its weights; here an analogy for feeding production signals back into code. Provisional. |
| backtest | Korean | 백테스트(backtest) | Scoring a forecasting method on past questions using only information available at that time. Write 백테스트(backtest) at first use in a document. Decided by the user. |
| badge | English | none | A small status label such as ACTIVE or VERIFIED shown next to a UI element. Candidate: 배지. Provisional. |
| banding | Korean | 밴딩 | Visible stripes where a smooth gradient is cut to too few colors. Write 밴딩(banding) at first use in a document. Decided by the user. |
| bankable | English | none | Acceptable to lenders as the basis of a loan. Candidate: 대출 가능한. Provisional. |
| barbell | English | none | The source's image of a hiring pattern with weight at two extremes and an empty middle. Candidate: 바벨. Provisional. |
| bare metal | Korean | 베어메탈(bare metal) | Running an operating system directly on hardware with no virtual machine. Write 베어메탈(bare metal) at first use in a document. Decided by the user. |
| bargaining with the mistakes of the past | English | none | The speaker's name for a partial fix to an old mistake that adds its own complexity. Provisional. |
| base plate | English | none | The full-bleed background image that a parallax scene's other layers sit on, as in Nano Banana Parallax. Candidate: 배경 판. Provisional. |
| baseline | English | none | A simple method, such as always predicting the mean, that a model's result is compared with. Candidate: 기준 모델. Provisional. |
| bastion host | Korean | 배스천 호스트(bastion host) | A hardened jump server through which administrators reach protected systems. Write the English alongside at first use. Decided by the user. |
| bead | English | none | The source's own term for one unit of work in an agent backlog. Never 비드. Provisional. |
| bearer token | English | none | A token that grants access to whoever holds it. Candidate: 소지자 토큰. Provisional. |
| behavioral audit | English | none | Anthropic's automated test that runs a model through many scenarios and scores transcripts for misaligned behavior. Write 행동 감사 only as a gloss. Candidate: 행동 감사. Provisional. |
| benchmark contamination | English | none | Test answers leaking into a model's training data and inflating its score. Candidate: 벤치마크 오염. Provisional. |
| benchmaxxing | English | none | Tuning a model to score high on benchmarks beyond its real ability. Never 벤치맥싱. Candidate: 벤치마크 최적화. Provisional. |
| bigram | English | none | Two consecutive characters taken from a text, the index unit of pg_bigm; the source also writes 2-gram. Candidate: 바이그램. Provisional. |
| binary diff | English | none | An update file that holds only the bytes that changed between two releases, as in Electrobun's updater. Candidate: 바이너리 차분. Provisional. |
| bitter lesson | English | none | Sutton's observation that general methods with more compute beat built-in human knowledge. Never 쓰라린 교훈 in documents. Provisional. |
| black-box testing | English | none | Testing that checks only a program's inputs and outputs without reading its code. Candidate: 블랙박스 테스트. Provisional. |
| blast radius | English | none | The set of code that a change or failure can affect. Candidate: 영향 범위. Provisional. |
| blend shape | English | none | A stored mesh deformation target blended by weight. Never 블렌드 셰이프. Provisional. |
| blendshape | English | none | A stored mesh offset that is mixed by weight to form a facial expression. Candidate: 블렌드셰이프. Provisional. |
| blocklist | English | none | A hashed list of known-bad keys, as in badkeys. Candidate: 차단 목록. Provisional. |
| bloom | Korean | 블룸 | The graphics post-processing effect that makes bright areas glow into their surroundings; only in that sense. Write 블룸(bloom) at first use in a document. Decided by the user. |
| Blueprint | English | none | Unreal Engine's node-based visual scripting system. Keep the name. Provisional. |
| BLUF | English | none | Bottom line up front: the US military writing rule of putting the conclusion first. Keep the abbreviation. Provisional. |
| BM | English | none | Business model: how a game earns money, meaning prices and the free currency given out. Keep the abbreviation. Provisional. |
| BM25 | English | none | A probabilistic ranking formula for keyword search, the default of Elasticsearch. Keep the name. Provisional. |
| BOM sniffing | English | none | Reading a file's first bytes to detect a UTF-16 byte order mark and then transcoding it. Candidate: BOM 감지. Provisional. |
| booster | Korean | 부스터 | An emphasis word such as IMPORTANT, MUST or CRITICAL added to a prompt to push a model's effort. Decided by the user. |
| bootloader | English | none | The first program a device runs, which loads the operating system; unlocking it lets the owner install another system. Candidate: 부트로더. Provisional. |
| bootstrap | English | none | Seeding a client SDK with values computed elsewhere, usually by a server SDK. Never 부트스트랩. Provisional. |
| bootstrap interval | English | none | A range of plausible values obtained by resampling the data many times. Candidate: 부트스트랩 구간. Provisional. |
| borrow checker | Korean | 빌림 검사기(borrow checker) | The Rust compiler pass that enforces ownership and borrowing rules. Rust only; in other languages keep borrow checker in English. Write the English alongside at first use. Decided by the user. |
| bounding box | English | none | A rectangle that marks where an object sits in an image. Never 바운딩 박스 alone in headings. Provisional. |
| branch | English | none | A copy of a database that diverges from its parent, as in Peat. Database sense only. Candidate: 분기. Provisional. |
| branded search | English | none | Searches that contain a brand's name. Candidate: 브랜드 검색. Provisional. |
| break-glass | English | none | A prepared emergency path that works when the normal automation is down. Keep the term. Candidate: 비상 접근 절차. Provisional. |
| bridge | English | none | Eclectic's link that syncs it with another DAW so that the two run together. Candidate: 브리지. Provisional. |
| Brier score | English | none | The mean squared difference between forecast probabilities and actual outcomes; lower is better. Candidate: 브라이어 점수. Provisional. |
| browser profile | English | none | A browser execution environment with its own cookies, settings and storage directory; distinct from a public user profile and a performance profile. Candidate: 브라우저 프로필. Provisional. |
| Brutethink | English | none | A creative exercise of mapping a random metaphor onto an idea to see how it changes the idea's future. Keep the form. Provisional. |
| bucket | English | none | The top-level container of objects in S3. Candidate: 버킷. Provisional. |
| bug bounty | English | none | A program that pays outside researchers for reporting vulnerabilities. Candidate: 취약점 보상 프로그램. Provisional. |
| build vs buy | English | none | The choice between building a tool in house and buying it from a vendor. Candidate: 직접 개발 대 구매. Provisional. |
| burnout | English | none | Exhaustion from work stress that builds up over a long time without recovery. Candidate: 번아웃. Provisional. |
| bus factor | Korean | 버스 팩터(bus factor) | The number of people whose loss would leave a team without anyone who understands a piece of code. Write the English alongside at first use in a document. Decided by the user. |
| buy-hard | English | none | The hosts' term for a beginner who buys expensive gear instead of practicing, borrowed from a viewer. Candidate: 장비병 환자. Provisional. |
| BYOC | English | none | Bring your own cloud: running a vendor's service inside the customer's own cloud account. Keep the abbreviation. Provisional. |
| BYOK | English | none | Bring your own key: the user supplies their own model provider API keys instead of using the vendor's. Keep the abbreviation. Provisional. |
| C2PA | English | none | Coalition for Content Provenance and Authenticity: a signed record of an image's origin and edits. Keep the abbreviation. Provisional. |
| CAC | English | none | Customer acquisition cost. Keep the abbreviation. Provisional. |
| cache line | English | none | The unit of memory that a CPU cache stores and transfers together. Candidate: 캐시 라인. Provisional. |
| cache read | English | none | Reusing a stored prompt prefix, billed far below fresh input, which can be 95% or more of an agent's tokens. Candidate: 캐시 읽기. Provisional. |
| cache thrashing | English | none | A cache that keeps being filled and evicted so that its contents are rarely reused. Candidate: 캐시 스래싱. Provisional. |
| caching | English | none | Reusing the computation a model already did for an earlier prompt prefix so that repeated input costs less. Never 캐싱 alone in headings. Candidate: 캐싱. Provisional. |
| CAISI | English | none | Center for AI Standards and Innovation, the US Commerce Department body the SAFE AI Act empowers. Keep the abbreviation. Provisional. |
| calibration | English | none | How well a model's stated confidence matches how often it is right. Candidate: 보정. Provisional. |
| canary | English | none | A monitored test case whose change warns of a wider failure, as in a cryptographic canary. Candidate: 경고 지표. Provisional. |
| canary release | Korean | 카나리 배포(canary release) | Releasing a change to a small share of users first, with fast rollback. Write the English alongside at first use in a document. Decided by the user. |
| canary string | English | none | A unique marker string placed in benchmark files so that copies in training data can be detected. Candidate: 카나리 문자열. Provisional. |
| canonicalization | English | none | Bringing every skeleton and clip into one shared form of joint order, scale, axes and facing before training, as in UniML3D. Candidate: 표준화. Provisional. |
| capability | English | none | Tauri's named grant that lists which core commands and plugins a window's WebView may call. Candidate: 권한 묶음. Provisional. |
| capability gap | English | none | The author's term for the gap between wanting software and being able to write it. Candidate: 역량 격차. Provisional. |
| capability-based isolation | Korean | 권한 기반 격리(capability-based isolation) | Isolation in which a module holds no ambient authority and can use only the host functions it is handed, as in WebAssembly. Write the English alongside at first use in a document. Decided by the user. |
| capsule | English | none | The cover image that represents a game across the Steam store. Candidate: 캡슐 이미지. Provisional. |
| casual contribution | English | none | The Go blog's term for a contribution sent via a GitHub pull request or by someone with no landed CL in the last six months. Candidate: 일회성 기여. Provisional. |
| catalog | English | none | A seller's or platform's structured product list that an agent searches, as in Meta's catalog. Candidate: 카탈로그. Provisional. |
| catchiness | English | none | The pull that makes someone want to try a game, beyond mere shock. Candidate: 눈길을 끄는 힘. Provisional. |
| causal encoder-decoder | English | none | DeepSeek's V4.1 architecture that reads the input with a smaller set of active parameters and generates the output with a larger one. Keep the term. Provisional. |
| CCADB | English | none | Common CA Database. Keep the abbreviation. Provisional. |
| CEF | English | none | Chromium Embedded Framework: the way to bundle a pinned Chromium into an app. Keep the abbreviation. Provisional. |
| CeFi | English | none | Centralized finance, as opposed to DeFi. Keep the abbreviation. Provisional. |
| CEL | English | none | Common Expression Language: the expression syntax of Projections comparator rules. Keep the abbreviation. Provisional. |
| cell sentence | English | none | CellGemma's term for a cell written as an ordered sequence of its active genes. Never 세포 문장. Provisional. |
| certificate authority | English | none | The organization that issues TLS certificates; abbreviated CA. Candidate: 인증 기관. Provisional. |
| CFM | English | none | Cubic feet per minute: how much air a purifier or fan moves. Keep the abbreviation. Provisional. |
| chain-of-thought | English | none | A model's step-by-step reasoning text, abbreviated CoT. Candidate: 사고 사슬. Provisional. |
| challenge-response | English | none | An authentication style in which the server sends a challenge and the client answers without sending the password itself. Candidate: 챌린지-응답. Provisional. |
| channel binding | English | none | Tying an authentication exchange to the TLS connection it runs over, as in SCRAM-PLUS. Candidate: 채널 바인딩. Provisional. |
| channel conflict | English | none | A supplier competing with its own customers' business, as when the labs sell API access to app startups they also want to replace. Candidate: 채널 충돌. Provisional. |
| character error rate | English | none | Share of characters a speech model gets wrong; abbreviated CER. Candidate: 문자 오류율. Provisional. |
| checkpoint | English | none | A point where an agent stops and waits for the human to judge. Never 체크포인트. Provisional. |
| churn | English | none | Customers or members leaving a subscription. Candidate: 이탈. Provisional. |
| CI | English | none | Continuous integration: the systems that build, test and sign software. Keep the abbreviation. Provisional. |
| circuit breaker | English | none | A budget or limit that stops a runaway loop. Provisional. |
| citizen science | English | none | Public participation in research. Candidate: 시민과학. Provisional. |
| civil rehabilitation | English | none | The Japanese court procedure under which Mt. Gox's estate was reorganized and repaid. Candidate: 민사재생. Provisional. |
| CL | English | none | Change List: Gerrit-based Go review unit that corresponds to a pull request. Keep the abbreviation. Provisional. |
| CLA | English | none | Contributor License Agreement that a contributor signs to grant the project rights to the contribution. Keep the abbreviation. Provisional. |
| classic project | English | none | Anthropic's name for the earlier claude.ai project that groups chats and reference files and has no threads. Candidate: 기존 프로젝트. Provisional. |
| classifier | English | none | A model that labels an input, here to approve or block an agent action or to reject sharing sensitive data. Candidate: 분류기. Provisional. |
| classifier-free guidance | English | none | A sampling method that interpolates between the conditional and unconditional outputs of one model to control how strongly a prompt is followed. Candidate: 분류기 없는 가이던스. Provisional. |
| clean-room | English | none | A reimplementation procedure that separates people who saw the original from people who implement. Provisional. |
| CLI | English | none | Command-line interface. Keep the abbreviation. Provisional. |
| clickjacking | English | none | Hiding or overlaying a page element so that a user's click or the page's own script acts on something else. Keep the form. Candidate: 클릭재킹. Provisional. |
| client | Korean | 클라이언트 | Write 클라이언트. Keep it apart from `customer` (고객) when both appear. Decided by the user. |
| client-side scanning | English | none | Inspecting messages on the sender's device before encryption. Candidate: 클라이언트 측 검사. Provisional. |
| closed-loop | English | none | Memory or retrieval in which the agent checks results through tool calls and adjusts. Never 폐루프. Provisional. |
| closed-world compilation | English | none | Compiling a whole gem or application as one unit on the assumption that no unseen code will be added later. Candidate: 폐쇄 세계 컴파일. Provisional. |
| cloud environment | English | none | The Claude Code configuration that sets a cloud session's network access, variables, secrets and installed tools. Candidate: 클라우드 환경. Provisional. |
| cloud session | English | none | A Claude Code session that runs on hosted machines instead of the user's computer. Candidate: 클라우드 세션. Provisional. |
| code graph | English | none | A graph whose nodes are a codebase's symbols and whose edges are calls, imports and inheritance. Candidate: 코드 그래프. Provisional. |
| code intelligence | English | none | An IDE engine's resolved knowledge of code (symbols, usages, types) that powers navigation, refactoring and inspections. Candidate: 코드 인텔리전스. Provisional. |
| code point | English | none | A registered numeric identifier for a protocol option such as a TLS key exchange. Never 코드 포인트. Provisional. |
| code-switching | English | none | Switching between languages within one sentence or conversation. Candidate: 코드 전환. Provisional. |
| code2video | English | none | Making a video by having an agent write the program that renders it, instead of generating pixels with a video model. Keep the form. Provisional. |
| codemod | English | none | A tool that makes repo-wide code changes by editing the syntax tree instead of find-and-replace. Candidate: 코드모드. Provisional. |
| coding agent | English | none | An agent that writes and edits code. Candidate: 코딩 에이전트. Provisional. |
| Coding Plan | English | none | Alibaba Cloud's subscription plan whose API key Qwen Code's /auth menu accepts; keep the product name. Provisional. |
| cognitive debt | English | none | The MIT Media Lab term for reduced mental engagement from AI assistance. Candidate: 인지 부채. Provisional. |
| cold build | English | none | A build from a clean environment with nothing cached, as on Laravel Cloud. Candidate: 콜드 빌드. Provisional. |
| cold read | English | none | An agent that has not seen the PR description describes a change from the diff alone, and a judge grades how well the two agree. Candidate: 콜드 리드. Provisional. |
| cold start | English | none | The extra delay when a serverless function runs without a warm instance. Candidate: 콜드 스타트. Provisional. |
| cold storage | English | none | Keeping private keys on devices that are not connected to a network. Candidate: 콜드 스토리지. Provisional. |
| cold switch | English | none | Switching to a longer cache lifetime after the first miss. Never 콜드 전환. Provisional. |
| collaboration agent | English | none | An AI agent for sessions whose goal evolves as the person works, as opposed to an automation (delegation) agent that carries out a well-defined task. Candidate: 협업 에이전트. Provisional. |
| collaborative filtering | English | none | Recommending items from the behavior of similar users or items. Candidate: 협업 필터링. Provisional. |
| collaborative intelligence | English | none | The source's own term for several AI agents working together. Never 협업 지능. Provisional. |
| collection | Korean | 컬렉션 | A named group of artifacts on a Claude profile. Decided by the user. |
| collector's fallacy | English | none | The feeling that gathering books, articles and bookmarks is the same as learning from them, as named on the Zettelkasten blog. Candidate: 수집가의 오류. Provisional. |
| colophon | English | none | The closing note of a text or work that states its maker, patron and date. Candidate: 간기. Provisional. |
| columnar storage | English | none | Storing each column's values together so that analytical scans read only the columns they need. Candidate: 컬럼형 저장소. Provisional. |
| commitment scheme | Korean | 커밋먼트 스킴(commitment scheme) | Publishing a hash of a secret now so that one can prove later that one held it at that time. Write the English alongside at first use in a document. Decided by the user. |
| commoditize your complements | English | none | A strategy of making the goods used together with your product cheap so your product gains value. Candidate: 보완재 범용화. Provisional. |
| compaction | English | none | Summarizing old context in an agent. Never 압축 alone, which collides with data compression. Provisional. |
| compaction thrashing | English | none | Compaction that keeps refilling the context right away until the harness stops the session. Never 압축 스래싱. Provisional. |
| comparator | English | none | The Projections part that diffs two extractions to find what changed. Never 비교기. Provisional. |
| compatibility layer | English | none | Software that runs a program built for one platform on another by translating its system and graphics calls, as Wine and Proton do. Candidate: 호환 계층. Provisional. |
| complexity budget | English | none | The speaker's term for the limit on how much complexity a language can add at once and overall. Candidate: 복잡도 예산. Provisional. |
| Component Model | English | none | The WebAssembly proposal that defines components with typed interfaces that never share memory, used by WASI. Keep the term. Provisional. |
| composite signature | English | none | A signature that combines a post-quantum and a classical algorithm so that both must be broken to forge it. Candidate: 복합 서명. Provisional. |
| compositor | English | none | The system process that combines windows into the screen image, such as WindowServer or the Desktop Window Manager; native views leave drawing to it. Candidate: 합성기. Provisional. |
| compression artifact | English | none | Visible or measurable distortion that lossy compression leaves in an image. Never 아티팩트 alone. Candidate: 압축 잡음. Provisional. |
| compute | English | none | The part of a serverless database that runs Postgres, apart from storage. Candidate: 컴퓨트. Provisional. |
| compute multiplier | English | none | An algorithmic improvement that cuts the compute needed to train a model to a given capability; abbreviated CM. Candidate: 컴퓨트 승수. Provisional. |
| computer use | English | none | A model operating a computer by reading the screen and sending clicks and keystrokes. Keep the form. Candidate: 컴퓨터 사용. Provisional. |
| condescension | English | none | A tone that talks down to the reader, as scored in the Agent Duel ranking; in prose write 깔보는 말투(condescension) at first use. Candidate: 깔보는 말투. Provisional. |
| conformance test | English | none | A test that checks whether an implementation follows a published standard, as for JavaScript engines. Candidate: 표준 적합성 테스트. Provisional. |
| conjecture | English | none | Anthropic's term for a statement backed by strong evidence from data analysis but not yet confirmed by experiment, more developed than a hypothesis. Candidate: 추측. Provisional. |
| connection pooler | English | none | A server that lets many client sessions share a smaller set of database connections. Candidate: 연결 풀러. Provisional. |
| connector | English | none | An integration through which an agent reaches an outside app or service. Candidate: 커넥터. Provisional. |
| constant-time | English | none | Code whose running time does not depend on secret values, so that timing cannot leak them. Candidate: 상수 시간. Provisional. |
| constrained decoding | English | none | Letting a model sample only tokens that a grammar or JSON schema allows at the current position. Candidate: 제약 디코딩. Provisional. |
| constraint | English | none | A relationship the runtime keeps true, as in Declare's `{ }` expressions. Candidate: 제약. Provisional. |
| contact sheet | English | none | One image that tiles several frames of a video so that they can be checked at a glance. Candidate: 컨택트 시트. Provisional. |
| container escape | English | none | Code breaking out of a process container through a kernel bug to reach the host. Candidate: 컨테이너 탈출. Provisional. |
| content chunking | English | none | Writing passages that make sense on their own so that an AI system can lift one out as an answer. Never 청킹 alone in headings. Candidate: 콘텐츠 청킹. Provisional. |
| context anxiety | English | none | An agent rushing to finish because it sees its context running out. Never 컨텍스트 불안. Provisional. |
| context biasing | English | none | Giving a transcription model terms or text so that it spells domain words correctly. Candidate: 문맥 편향. Provisional. |
| context engineering | English | none | The source's own term for shaping the context an agent receives, which the author names as the skill that remains. Candidate: 컨텍스트 엔지니어링. Provisional. |
| context graph | English | none | AWS Context's graph of what business terms, rules and data mean, queried by agents. Never 컨텍스트 그래프 alone in headings. Provisional. |
| context isolation | English | none | Electron's separation of a preload script's JavaScript from the page's own, so privileged APIs do not leak into web content. Candidate: 컨텍스트 격리. Provisional. |
| context layer | English | none | Atlan's term for a governed layer that holds shared business definitions for agents. Provisional. |
| context leakage | English | none | Prompt or backend details of an LLM-built product appearing in text that users read. Candidate: 맥락 누출. Provisional. |
| context window | English | none | The amount of text a model can hold in view at once, measured in tokens. Candidate: 컨텍스트 윈도우. Provisional. |
| contextual keyword | English | none | A word that acts as a keyword only in some positions and is an ordinary name elsewhere. Candidate: 문맥 키워드. Provisional. |
| contract | English | none | A function's requires and ensures clauses that state what a caller must prove and what the function guarantees, as in Rattle and Verus. Candidate: 계약. Provisional. |
| contract test | Korean | 계약 테스트(contract test) | A test that pins the format of the exchange between two systems, such as an external API. Write the English alongside at first use in a document. Decided by the user. |
| control mode | English | none | The tmux mode in which a client receives pane output and events as text commands, so it can draw each pane itself. Candidate: 제어 모드. Provisional. |
| convex hull | English | none | The smallest convex shape that contains a set of points. Write convex hull(볼록 껍질) at first use. Candidate: 볼록 껍질. Provisional. |
| cooldown | English | none | A package-manager setting that refuses releases newer than a set number of days, so that malicious releases are pulled before install. Candidate: 대기 기간. Provisional. |
| coordinated disclosure | English | none | Withholding a vulnerability's details until a fix is ready. Candidate: 조율된 공개. Provisional. |
| coordination layer | English | none | A layer that tells each agent what the others are doing. Never 조율 계층 alone. Provisional. |
| coordination tax | Korean | 조율 비용(coordination tax) | The overhead each interaction between agents adds. Write the English alongside at first use. Provisional. |
| coordinator | English | none | The role Claude takes in a Claude Code project's conversation: it takes requests, starts threads and tracks them. Candidate: 코디네이터. Provisional. |
| copy pocket | English | none | A calm area left in a generated image where headline text can sit. Candidate: 문구 공간. Provisional. |
| copy-on-write | English | none | A copy that shares data with its source and stores only later changes. Candidate: 쓰기 시 복사. Provisional. |
| copyleft | English | none | A license condition that requires derivative works to be shared under the same terms, as in GPL and AGPL. Candidate: 카피레프트. Provisional. |
| CoreStorage | English | none | Apple's logical volume manager that combined drives into Fusion Drives and provided encrypted HFS+ volumes. Keep the product name. Provisional. |
| coreutils | English | none | The basic command set (cp, mv, grep, sed) that Crush ships built in as Turtle. Keep the form. Provisional. |
| corpus | English | none | The full body of texts that a study samples, such as all LessWrong posts. Candidate: 말뭉치. Provisional. |
| correlation time | English | none | How long a fluctuation stays correlated with itself. Candidate: 상관 시간. Provisional. |
| cost per solved task | English | none | Requesty's ranking measure: the total billed cost of a benchmark run divided by the number of tasks the model solved. Candidate: 해결 과제당 비용. Provisional. |
| cost per task | English | none | Artificial Analysis's measure of what it costs to run one Intelligence Index task, counting input, cache and output tokens together. Candidate: 과제당 비용. Provisional. |
| counter-notification | English | none | A reply that disputes a DMCA takedown notice. Candidate: 이의 제기 통지. Provisional. |
| counter-positioning | English | none | Marketing a product against a larger rival's weakness, such as its breadth. Candidate: 대립 포지셔닝. Provisional. |
| covariate | English | none | An extra series, such as price or weather, that is given to a forecasting model beside the target series and may be known for the forecast period. Candidate: 공변량. Provisional. |
| coverage | Korean | 커버리지(coverage) | The share of code lines or branches that tests execute. Write 커버리지(coverage) at first use in a document. Decided by the user. |
| covered developer | English | none | The SAFE AI Act's term for a developer that trained a frontier model and spent at least $100M on training in 12 months. Candidate: 적용 대상 개발사. Provisional. |
| cpWER | English | none | Concatenated minimum-permutation word error rate: a diarization metric that scores each speaker's concatenated transcript. Keep the abbreviation. Provisional. |
| craft | English | none | In design, the skill of recognizing and producing high quality down to small details. Write craft(완성도를 알아보고 만들어 내는 솜씨) at first use. Candidate: 만듦새. Provisional. |
| crate | English | none | A Rust package or compilation unit, as published on crates.io. Candidate: 크레이트. Provisional. |
| CRD | English | none | Custom resource definition: the Kubernetes object that defines the schema of a custom resource. Keep the abbreviation. Provisional. |
| CRDT | English | none | Conflict-free replicated data type: a data structure whose copies can be edited apart and merged to the same result. Keep the abbreviation. Provisional. |
| CRLSet | English | none | Chrome's distribution of revoked certificates. Provisional. |
| crossfade | English | none | Fading one track out while the next fades in. Candidate: 크로스페이드. Provisional. |
| crowd augmentation | English | none | The paper's own term for AI agents trained on player contributions that extend a citizen science platform. Never 군중 증강. Provisional. |
| crumple zone | Korean | 크럼플 존(crumple zone) | The author's metaphor for a deliberately large safety margin in cryptographic choices. Write the English alongside at first use. Decided by the user. |
| cryptanalysis | Korean | 암호 분석(cryptanalysis) | The study of attacks on cryptographic schemes. Write the English alongside at first use in a document. |
| cryptogram | English | none | A puzzle in which readable text is turned into symbols by a cipher. Candidate: 암호 퍼즐. Provisional. |
| cryptographic agility | English | none | The ability to replace cryptographic algorithms without redesigning a system. Never 암호 민첩성 alone. Provisional. |
| CSP | English | none | Content Security Policy, a browser header that limits what a page may load. Keep the abbreviation. Provisional. |
| CTF | English | none | Capture The Flag: a security contest in which players find hidden strings in deliberately vulnerable files or systems. Keep the abbreviation. Provisional. |
| cubical type theory | English | none | A type theory with a built-in notion of paths, the basis of AnTT and Cubical Agda. Candidate: 큐비컬 타입 이론. Provisional. |
| culling | English | none | Skipping work for elements that are off screen. Candidate: 컬링. Provisional. |
| curator agent | English | none | A background agent that keeps a context layer accurate by reading query logs, traces and docs. Provisional. |
| currying | English | none | Turning a function of several arguments into a chain of functions that take one argument each. Candidate: 커링. Provisional. |
| custom resource | English | none | An object of a kind that a CRD adds to the Kubernetes API, such as Strimzi's Kafka or KafkaTopic; abbreviated CR. Candidate: 커스텀 리소스. Provisional. |
| custom ROM | English | none | A replacement Android system image built by someone other than the phone's maker, such as LineageOS or GrapheneOS. Candidate: 커스텀 롬. Provisional. |
| Customer Content | English | none | Cloudflare's contract term for the data customers and their end users send through its services. Candidate: 고객 콘텐츠. Provisional. |
| customer test | English | none | An XP-era test written in the customer's language that describes what software does from the user's view, also called an acceptance test. Candidate: 고객 테스트. Provisional. |
| CVE | English | none | Common Vulnerabilities and Exposures: the public identifier of a disclosed vulnerability. Keep the abbreviation. Provisional. |
| CVSS | English | none | Common Vulnerability Scoring System, a 0 to 10 severity score. Keep the abbreviation. Provisional. |
| cyber range | English | none | A simulated network of machines and users in which attackers and defenders are trained or tested. Candidate: 사이버 레인지. Provisional. |
| cycle time | Korean | 사이클 타임(cycle time) | The elapsed time from opening a pull request to its merge or close. Write the English alongside at first use in a document. Decided by the user. |
| cytokine | English | none | An immune signaling protein. Candidate: 사이토카인. Provisional. |
| daemon | Korean | 데몬(daemon) | A long-lived background service, here Qwen Code's `qwen serve` process that clients share. Write the English alongside at first use in a document. Decided by the user. |
| dark pattern | English | none | An interface design that steers users into choices such as sign-up or against cancellation. Never 다크 패턴 alone. Provisional. |
| data catalog | English | none | A searchable inventory of tables, owners and definitions. Candidate: 데이터 카탈로그. Provisional. |
| data leakage | English | none | Information from the test data entering training, which inflates a model's score. Candidate: 데이터 누수. Provisional. |
| data test | English | none | A dbt check that a table meets a stated condition. Candidate: 데이터 테스트. Provisional. |
| database branching | English | none | An isolated copy of a production database for developers and agents, as in Aurora PostgreSQL. Never 데이터베이스 브랜칭 alone in headings. Candidate: 데이터베이스 분기. Provisional. |
| datapath | English | none | Declare's `:`-prefixed path that reads from bound data. Never 데이터패스. Provisional. |
| DAW | English | none | Digital audio workstation: software for recording, editing and mixing music. Keep the abbreviation. Provisional. |
| deadlock | Korean | 데드락(deadlock) | A state in which each party waits for a lock the other holds, so none can proceed. Write the English alongside at first use in a document. Decided by the user. |
| deadweight loss | English | none | An economic loss that benefits no one, here recomputing tokens that were already processed. Candidate: 사중 손실. Provisional. |
| debounce | English | none | Waiting until changes stop for a set time before running a task once. Candidate: 디바운스. Provisional. |
| debrid | English | none | A paid service that fetches a file-host link on its own servers and hands the file back at full speed, such as Real-Debrid or AllDebrid. Keep the form. Provisional. |
| decision engineering | English | none | Building deterministic limits, state machines and audit trails around decisions made by probabilistic models, as in the DEW 2027 predictions. Candidate: 의사결정 엔지니어링. Provisional. |
| decision model | Korean | 의사결정 모델 | A model fine-tuned to return a verdict or probability, such as whether an agent did what the user asked, instead of free text. Write 의사결정 모델(decision model) at first use in a document. Decided by the user. |
| decision support system | English | none | Software that helps decide and coordinate; abbreviated DSS. Never 의사결정 지원 시스템 alone. Provisional. |
| decode | English | none | The phase in which an LLM generates output tokens one by one, as opposed to prefill. Candidate: 디코드. Provisional. |
| decoy | English | none | A fake system or asset placed to observe attackers. Candidate: 미끼. Provisional. |
| dedicated worker | English | none | A Web Worker used by a single script. Candidate: 전용 워커. Provisional. |
| Deep Blue | English | none | The name Willison and an Oxide and Friends host gave to the existential sadness of seeing one's skills encroached on by AI, after the 1997 chess computer. Keep the form. Provisional. |
| deep research | English | none | A Slackbot mode that searches internal data and the web and writes a cited report. Candidate: 심층 조사. Provisional. |
| defense in depth | English | none | Layering several independent safeguards so that one failing does not leave the system open. Candidate: 심층 방어. Provisional. |
| DeFi | English | none | Decentralized finance. Keep the abbreviation. Provisional. |
| Deletion Tuning | English | none | A post-training method that learns a binary mask which zeroes fewer than 0.05% of the gate-projection weights instead of updating them (Lu et al.). Candidate: 삭제 튜닝. Provisional. |
| delta path | English | none | Kyber's way of updating a result by probing only the changed keys. Keep the term. Provisional. |
| delusional optimism | Korean | 망상적 낙관 | Digi's term for believing things will work out beyond what the evidence supports. Write 망상적 낙관(delusional optimism) at first use in a document. Decided by the user. |
| delusional prompt | English | none | Theo's term for a prompt that asks an agent for a result that feels impossible, such as making an app 100 times faster. Candidate: 망상적 프롬프트. Provisional. |
| DEM | English | none | Digital elevation model: a grid of terrain heights. Keep the abbreviation. Candidate: 수치 표고 모델. Provisional. |
| demand paging | English | none | The kernel gives physical pages only when memory is first touched. Candidate: 요구 페이징. Provisional. |
| demo slop | English | none | Hashimoto's term for work that functions in a demo but feels bad and ugly to a user. Provisional. |
| dense model | English | none | A model that uses all of its parameters for every token, as opposed to a mixture-of-experts model. Candidate: 밀집 모델. Provisional. |
| deny rule | English | none | A Claude Code permission rule that blocks a tool, path or command in every permission mode. Candidate: 거부 규칙. Provisional. |
| dependent type | English | none | A type that depends on a value, so that a type can state a property of that value. Candidate: 의존 타입. Provisional. |
| deprecated | English | none | Officially marked for later removal while still working. Candidate: 지원 중단 예정. Provisional. |
| desert island test | English | none | A Debian Free Software Guidelines check for license compatibility: whether a person alone on a desert island could use, modify and share the software. Keep the form. Provisional. |
| design | Korean | 디자인 | Write 디자인 by default. By context, 설계 or 기획 is also allowed. Decided by the user. |
| design engineer | English | none | A person who both designs an interface and builds it in production code. Candidate: 디자인 엔지니어. Provisional. |
| design fiction | English | none | Speculative design that tells the future through concrete made things, as in The Manual of Design Fiction. Candidate: 디자인 픽션. Provisional. |
| designing out | Korean | 문맥에 맞게 옮기고 (designing out)을 병기 | Ousterhout's "defining errors out of existence" as Larson uses it: changing the software so that a category of vulnerability cannot occur. Never a fixed 1:1 word: translate to fit each sentence (설계 단계에서 원천 제거, 설계상 발생 불가능하게 만들기, 구조적 제거, 유형 자체를 없애기) and write (designing out) in parentheses beside it. Decided by the user. |
| detection order | English | none | An EU order that obliges a provider to scan users' messages for abuse material. Candidate: 탐지 명령. Provisional. |
| determinism | English | none | The property that the same inputs always give the same simulation state. Candidate: 결정성. Provisional. |
| deterministic simulation testing | English | none | Testing by running a system in a simulator that replays the same events exactly, as FoundationDB does. Candidate: 결정론적 시뮬레이션 테스트. Provisional. |
| device passthrough | English | none | Giving a guest VM or sandbox direct access to a physical device, as with VFIO. Candidate: 장치 패스스루. Provisional. |
| devirtualization | English | none | Replacing a dynamic method call with a direct call once the receiver class is known. Candidate: 가상 호출 제거. Provisional. |
| DFlash | English | none | The speculative-decoding scheme whose small draft model ships with every Muse Glimmer checkpoint; the 1.5 drafters are called DFlash-2. Keep the name. Provisional. |
| diarization | English | none | Splitting a recording by speaker, so that each word is tied to who said it. Never 다이어라이제이션. Candidate: 화자 분리. Provisional. |
| diarization error rate | English | none | Share of audio time attributed to the wrong speaker; abbreviated DER. Candidate: 화자 구분 오류율. Provisional. |
| die | English | none | The bare piece of silicon inside a chip package. Candidate: 다이. Provisional. |
| diff | English | none | The line-by-line difference between two versions of code. Keep `diff`. Provisional. |
| diffusion transformer | English | none | A transformer that denoises or integrates noisy data into samples, as in UniMate. Candidate: 디퓨전 트랜스포머. Provisional. |
| digital sovereignty | Korean | 디지털 주권 | A state or region keeping control over the digital infrastructure and software it depends on. Decided by the user. |
| digital twin | English | none | A 1:1 3D model of a real site such as a building. Candidate: 디지털 트윈. Provisional. |
| direct threading | English | none | An interpreter dispatch technique in which each instruction jumps straight to the next handler instead of returning to a central loop. Candidate: 직접 스레딩. Provisional. |
| dirty check | English | none | A test of whether content changed since it was last sent or saved. Never 더티 체크. Provisional. |
| discovery | English | none | The pretrial stage in which parties must hand over evidence and answer written questions. Candidate: 증거개시. Provisional. |
| distillation | English | none | Training a model on another model's outputs. Never 증류 alone in headings. Candidate: 증류. Provisional. |
| Distinction | English | none | The Open University's top grade band for a module or a degree. Candidate: 우등. Provisional. |
| distributed tracing | English | none | Following one request across several services as a chain of spans. Candidate: 분산 추적. Provisional. |
| distribution | English | none | In business, getting a product in front of customers and selling it. Write distribution(고객에게 알리고 파는 일) at first use. Never 유통 or 배포 alone, which read as logistics or software release. Provisional. |
| dithering | Korean | 디더링 | Alternating two colors in a pattern so that the eye sees a color in between. Write 디더링(dithering) at first use in a document. Decided by the user. |
| DKIM | English | none | DomainKeys Identified Mail: a signature on outgoing mail that receivers check against a DNS key. Keep the abbreviation. Provisional. |
| DMARC | English | none | A DNS policy that tells receivers what to do with mail failing SPF and DKIM checks. Keep the abbreviation. Provisional. |
| DocLang | English | none | The markup language in which Granite Docling V2 writes a page, with element type, position and reading order. Keep the name. Provisional. |
| dogfooding | English | none | Using your own product every day so you improve it first. Candidate: 도그푸딩. Provisional. |
| dormant black hole | English | none | A black hole that does not feed on surrounding material and is found by the wobble of its companion star. Candidate: 휴면 블랙홀. Provisional. |
| double step | English | none | The Enigma stepping quirk in which the middle rotor moves on two consecutive key presses. Candidate: 이중 스텝. Provisional. |
| downgrade attack | English | none | An active attacker forcing the use of the weakest mechanism or feature both sides support. Candidate: 다운그레이드 공격. Provisional. |
| downvote | English | none | A vote that lowers a comment's score, as on Hacker News. Candidate: 비추천. Provisional. |
| draft | English | none | Card game format in which players take turns picking cards from passed packs and build a deck. Candidate: 드래프트. Provisional. |
| draft head | English | none | A small add-on network that guesses several next tokens for speculative decoding, such as Neutrino-2's 131 MB head. Candidate: 초안 헤드. Provisional. |
| dreaming | English | none | Claude's idle-time reflection that updates an agent's memory store. Never 꿈꾸기. Provisional. |
| DRM | English | none | Digital rights management: technical locks on purchased media such as Kindle books. Keep the abbreviation. Provisional. |
| drop bear | English | none | The Australian tourist joke creature. Provisional. |
| drop-in replacement | English | none | A component that can stand in for another without changing the code that uses it. Candidate: 대체재. Provisional. |
| DSL | English | none | Domain-specific language. Keep the abbreviation. Candidate: 도메인 특화 언어. Provisional. |
| duty cycle | English | none | The legal share of time a radio may transmit in an unlicensed band. Candidate: 송신 시간 비율. Provisional. |
| dwarf reed snake | English | none | The small Southeast Asian snake of the Toho University rolling study. Never a coined Korean name. Provisional. |
| dwell time | English | none | How long a reader stays on a post before moving on, used as a ranking signal. Candidate: 체류 시간. Provisional. |
| dynamic moat | English | none | A moat the product keeps earning as the customer's business changes, such as usage and data loops or earned trust. Candidate: 동적 해자. Provisional. |
| E-E-A-T | English | none | Google's quality guideline of experience, expertise, authoritativeness and trust. Keep the abbreviation. Provisional. |
| e-ink | English | none | An electronic-paper display that holds an image without power. Keep the form. Provisional. |
| E2E test | English | none | End-to-end test: a check of the whole system from the user's side. Candidate: 종단 간 테스트. Provisional. |
| EAP | English | none | Early Access Program: JetBrains' pre-release test period for a product. Keep the abbreviation. Provisional. |
| early access | English | none | A feature status that is not generally available. Never 얼리 액세스. Provisional. |
| eBPF | English | none | Linux kernel mechanism for running sandboxed programs. Keep the source casing. Provisional. |
| ECDLP | English | none | Elliptic curve discrete logarithm problem. Keep the abbreviation. Provisional. |
| ECDSA | English | none | Elliptic curve digital signature algorithm. Keep the abbreviation. Provisional. |
| ECI | English | none | Epoch Capabilities Index, a composite score of model capability. Keep the abbreviation. Provisional. |
| EDA | English | none | Electronic design automation: the software used to design, simulate and check chips and circuit boards. Keep the abbreviation. Provisional. |
| effect system | English | none | A type system that tracks the side effects a function may perform. Candidate: 이펙트 시스템. Provisional. |
| effective temperature | English | none | The temperature that a system out of equilibrium appears to have for one kind of measurement or frequency. Candidate: 유효 온도. Provisional. |
| eGPU | English | none | An external graphics card connected over Thunderbolt or OCuLink. Keep the abbreviation. Provisional. |
| egress proxy | English | none | A proxy that all outbound traffic of a sandbox or session passes through, so that destinations can be limited. Candidate: 송신 프록시. Provisional. |
| element | English | none | In GPUI, a node of the tree a view builds each frame (div and custom elements). Candidate: 요소. Provisional. |
| Elo | English | none | A rating computed from pairwise wins and losses, first made for chess; in arena-style model rankings. Keep the name. Provisional. |
| embedded analytics | English | none | Analytics placed inside a customer-facing product. Never 임베디드 애널리틱스. Decided by the user. |
| embedding | English | none | A vector that represents the meaning of text so that search can match meaning instead of exact words. Candidate: 임베딩. Provisional. |
| emergence | English | none | Behavior that arises from many simple interacting parts. Candidate: 창발. Provisional. |
| emulator | Korean | 에뮬레이터(emulator) | Software that runs another device's code by imitating its hardware. Write 에뮬레이터(emulator) at first use in a document. Decided by the user. |
| end-of-turn detection | English | none | Deciding that a user has finished speaking so that the agent may answer; abbreviated EOT. Candidate: 발화 종료 감지. Provisional. |
| end-to-end driving policy | English | none | A single learned model that maps camera video directly to steering and acceleration instead of passing through hand-written rules, as in openpilot 1.0. Candidate: 종단 간 주행 정책. Provisional. |
| end-to-end encryption | English | none | Encryption on the sender's device that only the recipient's device can undo. Candidate: 종단 간 암호화. Provisional. |
| engagement rate | English | none | The share of impressions that drew a like, reply, repost or other action. Candidate: 참여율. Provisional. |
| engram | English | none | DeepSeek's lookup table of stored vectors that a commenter says can sit on SSD instead of VRAM. Keep the term. Provisional. |
| enshittification | English | none | Cory Doctorow's term for a product's gradual decline in quality, which the source applies to a codebase. Never 엔시티피케이션. Provisional. |
| entity | English | none | In GPUI, a value of type T that the framework owns and hands out as an Entity<T> handle. Candidate: 엔티티. Provisional. |
| entity resolution | English | none | Deciding which real-world entity a mention refers to, such as two people named Sam. Provisional. |
| entourage | English | none | The source's own term for a person's personal group of AI agents. Candidate: 수행단. Provisional. |
| epistemic dependence | English | none | Hardwig's term for relying on others' knowledge. Candidate: 인식론적 의존. Provisional. |
| epistemic foraging | English | none | Actively searching for information to reduce uncertainty. Provisional. |
| epistemic value | English | none | The expected reduction in task-related uncertainty that an action gives. Candidate: 인식적 가치. Provisional. |
| EPP code | English | none | The authorization code (Auth Code) that a registrar gives the owner to move a domain to another registrar. Candidate: EPP 코드. Provisional. |
| era axis | English | none | Conway's name for the direction in a model's internal representation that separates older writing from newer writing. Candidate: 시대 축. Provisional. |
| erasure coding | English | none | Adding redundant pieces so that data can be rebuilt after some pieces are lost, as in Reed-Solomon. Candidate: 소거 부호. Provisional. |
| erratum | English | none | A documented hardware bug listed in a CPU vendor's specification update. Candidate: 정오표 항목. Provisional. |
| error tracking | English | none | Automatically capturing and grouping application errors so that they can be reviewed. Provisional. |
| escape analysis | English | none | The Go compiler's check of whether a variable's address leaves its function, which moves it to the heap. Candidate: 탈출 분석. Provisional. |
| escape hatch | English | none | A way out given to a model so that it can investigate or decline instead of inventing an answer. Candidate: 탈출구. Provisional. |
| estate | English | none | The assets a bankrupt party leaves for repaying creditors. Candidate: 파산재단. Provisional. |
| European Citizens' Initiative | English | none | The EU mechanism by which one million signatures from several member states make the Commission consider a law; abbreviated ECI. Candidate: 유럽 시민 발의. Provisional. |
| EV certificate | English | none | Extended Validation code signing certificate, issued after a stricter identity check than OV. Keep the abbreviation. Provisional. |
| eval | Korean | 평가(eval) | A fixed suite of tasks, each a prompt plus a checking rubric, used to score an agent. Write the English alongside at first use in a document. Decided by the user. |
| event log | Korean | 이벤트 로그 | An append-only record of everything an agent saw and did. Write 이벤트 로그(event log) at first use in a document. Decided by the user. |
| event sourcing | Korean | 이벤트 소싱 | Storing state changes as an append-only sequence of events. Write 이벤트 소싱(event sourcing) at first use in a document. Decided by the user. |
| evergreen | English | none | Selling a membership or course at any time, with no opening or closing date. Candidate: 상시 모집. Provisional. |
| evil maid | English | none | Attack by someone with brief physical access to an unattended device. Never 이블 메이드. Provisional. |
| example-based testing | Korean | 예시 기반 테스트(example-based testing) | Testing that pairs one chosen input with one expected output. Write the English alongside at first use in a document. Decided by the user. |
| execution provider | English | none | The ONNX Runtime backend that runs a model on a given piece of hardware, such as CPU or CUDA. Candidate: 실행 제공자. Provisional. |
| executor | English | none | The scheduler that runs a framework's foreground and background tasks, as in GPUI. Candidate: 실행기. Provisional. |
| EXIF | English | none | The metadata block of camera settings, date and GPS position in a JPEG photo. Keep the abbreviation. Provisional. |
| exokernel | English | none | An OS design that exposes hardware resources so each application manages its own. Never 엑소커널. Provisional. |
| explainability | English | none | How well an agent or its tooling shows a human why an output can be trusted, as in the CodeRabbit interview. Candidate: 설명 가능성. Provisional. |
| export control | Korean | 수출 통제 | A government rule that limits who abroad may receive a technology, here access to AI models. Provisional. |
| extension pack | English | none | VirtualBox's closed-source add-on package, which now holds only the Intel PXE ROM and the OCI integration. Keep the form. Provisional. |
| external data | English | none | Tensor data that ONNX stores in files beside the model file. Candidate: 외부 데이터. Provisional. |
| extractor | English | none | The Projections part that turns a codebase into a structured JSON extraction. Never 추출기. Provisional. |
| eyebrow | English | none | A small label placed above a heading or card title. Candidate: 아이브로. Provisional. |
| faceted classification | English | none | Ranganathan's 1933 scheme that describes an item by separate attributes such as subject, place and time. Candidate: 분면 분류. Provisional. |
| failover | English | none | Never transliterate to `페일오버`. Decided by the user. |
| Fair Core License | English | none | The Fair Source license FCL-1.0-ALv2 that Teamcp uses: non-competing use allowed, each version turns Apache 2.0 after two years. Keep the name. Provisional. |
| Fair Source | English | none | A software licensing approach that publishes the source, limits competing use and converts to open source after a delay, as in Teamcp. Keep the form. Provisional. |
| fair use | Korean | 공정 이용 | The US copyright doctrine that allows some uses without permission. Decided by the user. |
| false positive | English | none | A human-written text that a detector labels as AI-made. Candidate: 오탐. Provisional. |
| false sharing | English | none | Performance interference when independent accesses contend through shared cache behavior. Candidate: 거짓 공유. Provisional. |
| fantasy console | English | none | A made-up small computer with fixed limits, such as PICO-8. Candidate: 가상 콘솔. Provisional. |
| far-field | English | none | Speech recorded at a distance from the microphone. Candidate: 원거리 음성. Provisional. |
| fat head | English | none | Menlo Ventures' term for the small group of power users that account for a disproportionate share of AI spend. Provisional. |
| feature flag | English | none | A switch that turns a feature on or off in production without a new deploy. Candidate: 기능 플래그. Provisional. |
| federation | English | none | Servers that interoperate so users on one can work with users on another. Candidate: 연합. Provisional. |
| feed reader | English | none | A program that checks many blogs' feeds (RSS, Atom) and shows new posts in one place. Candidate: 피드 리더. Provisional. |
| FFI | English | none | Foreign function interface: calling code written in another language, here C. Keep the abbreviation. Provisional. |
| FFT | English | none | Fast Fourier transform. Keep the abbreviation. Provisional. |
| fill-in-the-middle | English | none | Completing the gap between the code before and after the cursor, as autocomplete models do; abbreviated FIM. Candidate: 중간 채우기. Provisional. |
| film grain | English | none | A post-processing layer that adds fine noise like photographic film. Candidate: 필름 그레인. Provisional. |
| fine-tuning | English | none | Further training of an existing model on added data; a fine-tune is the result. Candidate: 파인튜닝. Provisional. |
| finite state machine | English | none | A machine with a fixed number of states that moves between them by input. Candidate: 유한 상태 기계. Provisional. |
| Firestorm | English | none | The name of the M1's four high-performance CPU cores; its efficiency cores are Icestorm. Keep the name. Provisional. |
| firmware | Korean | 펌웨어(firmware) | The software built into a device. Write 펌웨어(firmware) at first use in a document. Decided by the user. |
| fiscal sponsorship | English | none | An arrangement in which a nonprofit acts as the legal and financial host of a project that has no entity of its own. Candidate: 재정 후원. Provisional. |
| Fisher vector | English | none | An image feature that records how local patches differ from patterns learned from a training set. Provisional. |
| fit score | English | none | Switchly's AI percentage that says how well a resume matches a job description. Candidate: 적합도 점수. Provisional. |
| fitness function | English | none | A measurable definition of better that a system is optimized against. Provisional. |
| fixed layout | English | none | A document format whose line and page breaks are the same for every reader, unlike reflowing HTML. Candidate: 고정 레이아웃. Provisional. |
| flag | English | none | A user report that lowers or kills a submission or comment on Hacker News. Candidate: 신고. Provisional. |
| flaky test | English | none | A test that sometimes fails and sometimes passes on the same code. Candidate: 불안정한 테스트. Provisional. |
| Flex Credits | English | none | Salesforce's pay-as-you-go credits that cover Slackbot use beyond a plan's limits, charged by a rate card. Keep the product name. Provisional. |
| flow matching | English | none | Training a model to predict the velocity of a path from noise to data. Candidate: 플로 매칭. Provisional. |
| fluctuation-dissipation theorem | English | none | The relation between a system's fluctuations and its response, valid in equilibrium. Candidate: 요동-소산 정리. Provisional. |
| flywheel | English | none | A loop in which usage, data and revenue reinforce each other. Candidate: 플라이휠. Provisional. |
| focus | English | none | The element of a window that receives keyboard input, with a focus path. Candidate: 포커스. Provisional. |
| foldable | English | none | A phone whose screen folds, such as the Galaxy Z Fold. Candidate: 폴더블. Provisional. |
| forced alignment | English | none | Finding when each word of a known transcript is spoken in the audio. Candidate: 강제 정렬. Provisional. |
| forecast steering | English | none | The Chronos-3 blog's term for guiding a forecast with a natural language note about upcoming events. Candidate: 예측 조향. Provisional. |
| foreign entity of concern | English | none | The US statutory term for a foreign entity under a covered country's jurisdiction, as in the TRACE Act. Candidate: 우려 대상 외국 기관. Provisional. |
| forge | English | none | A code hosting service with issues, pull requests and accounts, such as GitHub or Tangled. Candidate: 포지. Provisional. |
| fork | English | none | A copy of a project's source that a separate group maintains under its own name. Candidate: 포크. Provisional. |
| fork-join | English | none | Parallel pattern: split a task, run the parts in parallel, join the results. Keep the hyphenated English form. Provisional. |
| formal proof | English | none | A proof written in a language such as Lean that a computer checks step by step. Write formal proof(형식 증명) at first use. Candidate: 형식 증명. Provisional. |
| formal verification | Korean | 형식 검증(formal verification) | Proving mathematically that code meets its specification. Write the English alongside at first use in a document. Decided by the user. |
| forward pass | English | none | One run of an input through a model from input to output. Keep the term. Provisional. |
| forward secrecy | English | none | Past sessions stay safe even if long-term keys later leak. Never 포워드 시크리시. Candidate: 순방향 비밀성. Provisional. |
| forward-deployed engineer | English | none | An engineer who works inside a customer's problem to configure a product for it, as at Black Forest Labs. Candidate: 현장 배치 엔지니어. Provisional. |
| foundation model | English | none | A large model trained on broad data and adapted to many tasks. Candidate: 파운데이션 모델. Provisional. |
| FP8 | English | none | 8-bit floating-point number format for model weights. Keep the abbreviation. Provisional. |
| frame generation | English | none | Inserting extra rendered-looking frames between real ones to raise the displayed frame rate, such as DLSS frame generation. Candidate: 프레임 생성. Provisional. |
| freestanding target | English | none | A compilation target with no operating system underneath, as OS kernel development needs. Candidate: 독립 실행 타깃. Provisional. |
| frequency analysis | English | none | Counting how often each symbol occurs to infer which letter it stands for. Candidate: 빈도 분석. Provisional. |
| friction | English | none | Cherny's term for the overhead between what a person wants and a machine doing it, which economists might call transaction cost. Candidate: 마찰. Provisional. |
| friendslop | English | none | A cheap, rough, funny co-op game made to be played and filmed with friends. Candidate: 프렌드슬롭. Provisional. |
| frontier class vulnerability | Korean | 프런티어급 취약점(frontier class vulnerability) | The source's own term for a vulnerability found by the newest AI models. Write the English alongside at first use. Decided by the user. |
| frontier lab | English | none | An AI lab that trains frontier models, such as OpenAI and Anthropic. Candidate: 프런티어 랩. Provisional. |
| frontier model | Korean | 프런티어 모델 | An AI model at the leading edge of capability; in the SAFE AI Act, one trained with at least 10^26 operations. Decided by the user. |
| frontmatter | English | none | The metadata block at the top of a Markdown note. Candidate: 머리말. Provisional. |
| Full Disk Access | English | none | The macOS Privacy & Security permission that lets an app read protected locations broadly. Keep the setting name. Provisional. |
| full rerun | English | none | Kyber's way of updating a result by running the whole query again and comparing rows. Candidate: 전체 재실행. Provisional. |
| full-duplex | English | none | A model that listens to an input stream and generates output at the same time. Candidate: 전이중. Provisional. |
| full-text search | English | none | Searching inside long text through an index instead of reading every row. Candidate: 전문 검색. Provisional. |
| function creep | English | none | Use of a measure for purposes beyond those it was introduced for. Candidate: 목적 확장. Provisional. |
| fuse | English | none | An Electron build-time switch that turns a built-in feature of the Electron binary on or off, such as running as Node.js. Candidate: 퓨즈. Provisional. |
| fuzzing | English | none | Testing code with generated or mutated inputs to expose crashes and other failures. Candidate: 퍼징. Provisional. |
| G-buffer | English | none | The set of per-pixel textures (normal, color, roughness, depth) that a deferred renderer writes before lighting. Keep the term. Provisional. |
| G2P | English | none | Grapheme-to-phoneme: turning written text into pronunciation symbols. Keep the abbreviation. Provisional. |
| gacha | English | none | A game that sells random draws for characters and gear. Korean writes 가챠; keep it. Provisional. |
| galactic algorithm | English | none | An algorithm with a better asymptotic runtime but constant factors so large that it never pays off at practical sizes. Candidate: 갤럭틱 알고리즘. Provisional. |
| Galois field | English | none | A number system with a finite number of elements in which all four operations work, also called a finite field. Candidate: 갈루아 체. Provisional. |
| gapless playback | English | none | Playing consecutive tracks with no silence between them. Candidate: 갭리스 재생. Provisional. |
| gate | English | none | A check that work must pass before it moves to the next step of an agent graph. Candidate: 게이트. Provisional. |
| gated linear unit | English | none | A feed-forward layer whose output is a value branch multiplied by a learned gate branch; abbreviated GLU. Candidate: 게이트 선형 유닛. Provisional. |
| gateway | English | none | A server that translates requests of one protocol into operations of another system. Candidate: 게이트웨이. Provisional. |
| Gaussian splat | English | none | A 3D scene representation made of Gaussian primitives with position, opacity and view-dependent color. Candidate: 가우시안 스플랫. Provisional. |
| GCUPS | English | none | Billion cell updates per second, the speed unit of sequence alignment; TCUPS is a trillion. Keep the abbreviation. Provisional. |
| general number field sieve | Korean | 일반 수체 체(GNFS, General Number Field Sieve) | The fastest known classical factoring algorithm for large numbers. Write the English and the abbreviation alongside at first use. Decided by the user. |
| generative grammar | English | none | Chomsky's idea that a finite set of rules generates the unbounded range of expression in language. Candidate: 생성 문법. Provisional. |
| generator-verifier | English | none | Anthropic's coordination pattern in which one agent generates and another verifies against explicit criteria. Provisional. |
| genome gazing | English | none | Anthropic's method of giving Claude up to 64,000 letters of raw DNA and asking for noteworthy patterns without specialist software. Keep the term. Provisional. |
| geometric tomography | English | none | The field that recovers a shape from lower-dimensional data such as projections and X-rays. Candidate: 기하학적 단층촬영. Provisional. |
| GGUF | English | none | The single-file model format that llama.cpp and Ollama load. Keep the abbreviation. Provisional. |
| ghost field | English | none | A field that exists only in specifications and proofs and is erased from the executable. Candidate: 고스트 필드. Provisional. |
| GIN | English | none | Generalized Inverted Index: the PostgreSQL index type that maps each piece of a value to the rows that hold it. Keep the abbreviation. Provisional. |
| Git | English | none | Proper noun: write Git with a capital G in prose; keep lowercase git in commands, paths, branch and tool names. Decided by the user. |
| GitOps | English | none | Managing infrastructure by keeping its desired state in Git and syncing it automatically. Keep the form. Provisional. |
| glassmorphism | English | none | A UI style of translucent panels with background blur. Never 글래스모피즘. Provisional. |
| glyph | English | none | One drawn shape stored in a font. Candidate: 글리프. Provisional. |
| go-to-market | English | none | The sales, marketing and launch work that brings a product to customers; abbreviated GTM. Candidate: 시장 진출. Provisional. |
| golden dataset | English | none | The test cases kept from real traffic as the benchmark that every new agent version must beat. Candidate: 골든 데이터셋. Provisional. |
| goodput | English | none | Share of compute that does useful work. Never 굿풋. Provisional. |
| GPU kernel | English | none | A function that runs on a GPU, such as the optimized kernels of model training and inference. Candidate: GPU 커널. Provisional. |
| gradient | English | none | A smooth blend of two or more colors. Candidate: 그라데이션. Provisional. |
| gradient descent | English | none | An optimization method that repeatedly nudges numbers in the direction that improves a score. Candidate: 경사 하강법. Provisional. |
| gradual typing | English | none | Adding type annotations to some code while the rest stays untyped. Candidate: 점진적 타입. Provisional. |
| grain | English | none | The unit one table row represents. Never 그레인. Decided by the user. |
| grammar | English | none | The rules that define which token sequences are valid programs of a language. Candidate: 문법. Provisional. |
| green thread | English | none | A thread scheduled by the language runtime instead of the OS, as in ZRuby. Candidate: 그린 스레드. Provisional. |
| gross volume | English | none | Stripe's estimated payment total before fees, refunds and disputes are taken out. Candidate: 총 결제액. Provisional. |
| grounding | English | none | Tying a model's answer or image to retrieved web or image search results. Candidate: 근거 연결. Provisional. |
| grug brain | English | none | The essay's term for the plain, predictability-seeking side of the mind, from the grug brain developer meme. Keep the form. Provisional. |
| guardrail | English | none | Runtime control that filters or blocks an agent's actions. Provisional. |
| guest checkout | English | none | Paying without creating or logging in to an account. Candidate: 비회원 결제. Provisional. |
| guest pass | English | none | A Claude pass that lets a subscriber give a friend new to paid plans a short Pro trial. Candidate: 게스트 패스. Provisional. |
| GVL | English | none | Global VM lock: the CRuby lock that lets one thread run Ruby code at a time. Keep the abbreviation. Provisional. |
| Hackintosh | English | none | A computer not made by Apple that runs macOS. Candidate: 해킨토시. Provisional. |
| halation | English | none | The glow around bright parts of a screen image, as in the CRT look the Original theme imitates. Candidate: 헐레이션. Provisional. |
| hallucination rate | English | none | Share of solutions a model claims are complete that contain errors or gaps. Candidate: 환각 비율. Provisional. |
| halting problem | English | none | The undecidable question of whether a program stops on a given input. Candidate: 정지 문제. Provisional. |
| handle | English | none | An index-based reference that ZRuby hands to C extensions in place of a raw heap address that a moving collector may change. Candidate: 핸들. Provisional. |
| handoff | English | none | Transfer of task ownership from one agent to another. Provisional. |
| handoverism | English | none | The view that running the world should be handed over to advanced AI while humans survive. Candidate: 이양주의. Provisional. |
| hard mask | Korean | 하드 마스크 | A binary mask that fixes which pixels an edit may change, as in Nano Banana 3. Decided by the user. |
| hard negative mining | English | none | Retraining a classifier on the examples it gets most wrong. Candidate: 어려운 음성 예시 발굴. Provisional. |
| hardness assumption | Korean | 난해성 가정(hardness assumption) | The assumption that a mathematical problem is hard to solve, on which a cryptographic scheme rests. Write the English alongside at first use in a document. |
| hardware as code | English | none | The source's own term for keeping a hardware design in linked text files tracked in Git so that every agent works from the same files. Provisional. |
| hardware attestation | English | none | A check, backed by hardware keys, that proves to an app or server which system and software state a device runs. Candidate: 하드웨어 증명. Provisional. |
| hardware root of trust | English | none | The hardware-anchored base of trust for firmware signatures. Never a coined Korean noun. Provisional. |
| harness | Korean | 하네스 | Write 하네스, with `(harness)` alongside in headings and at first use. Decided by the user. |
| harness optimization | English | none | Running the improvement loop over a whole harness (tools, skills, context, model), not only the prompt. Candidate: 하네스 최적화. Provisional. |
| harvest now, decrypt later | English | none | Collecting encrypted data now to decrypt it once the capability exists. Write the Korean gloss alongside at first use. Provisional. |
| hash-to-curve | English | none | A method that turns arbitrary data into a point on an elliptic curve, standardized in RFC 9380. Never 해시 투 커브. Provisional. |
| headless | English | none | Running a program with no window or display, as in Talos Engine's headless agent copies. Keep the form. Provisional. |
| headless mode | English | none | Running an agent non-interactively with a single prompt, so no person can answer permission prompts. Candidate: 헤드리스 모드. Provisional. |
| heartbeat | English | none | The periodic wake-up trigger of an agent. Provisional. |
| heat pump water heater | English | none | An electric water heater that moves heat from the surrounding air into the tank, using far less electricity than a resistive element. Candidate: 히트펌프 온수기. Provisional. |
| HEPA | English | none | High-efficiency particulate air filter. Keep the abbreviation. Provisional. |
| Heuristic Learning | English | none | Jiayi Weng's name for a coding agent improving a policy by editing its code from feedback instead of updating network weights. Keep the form. Provisional. |
| HFS+ | English | none | Apple's older file system, also called Mac OS Extended. Keep the source form. Provisional. |
| high cardinality | English | none | A field that can take a very large number of distinct values, such as a user id. Provisional. |
| high dimensionality | English | none | Data whose events can carry a very large number of fields. Provisional. |
| high pressure processing | English | none | Treating food with very high pressure instead of heat to kill microbes; abbreviated HPP. Candidate: 고압 처리. Provisional. |
| hillclimbing | English | none | An agent repeatedly trying changes and keeping those that improve a measurable score, as in the source's compile-time and token-efficiency work. Candidate: 언덕 오르기. Provisional. |
| hint | English | none | Rattle's name for an attribute such as #[allow(...)] that says nothing about what a program means and is dropped by the parser. Candidate: 힌트. Provisional. |
| holdout evaluation | English | none | An evaluation on data kept out of training. Candidate: 홀드백 평가. Provisional. |
| hole punching | English | none | Freeing the disk space of a range inside a file without changing the file's length. Candidate: 구멍 뚫기. Provisional. |
| homebrew | English | none | Software made by users for a closed device, here for jailbroken Kindles. Never 홈브류 alone. Provisional. |
| honest paywall | English | none | A paywall screen that states exactly how the trial works, when a reminder comes and when the charge happens, as popularized by Blinkist. Provisional. |
| honeypot | English | none | A decoy system built to attract and record attacks. Candidate: 허니팟. Provisional. |
| honeytoken | English | none | A decoy piece of data, such as a fake key or hostname, placed where only an unauthorized actor would read it, so that reading it raises an alarm. Candidate: 허니토큰. Provisional. |
| hook | English | none | A defined point where a harness calls outside code. Never 훅. Provisional. |
| hooking | English | none | The opening lines of a post written to stop a scrolling reader. Never 훅. Candidate: 후킹. Provisional. |
| hoop snake | English | none | The mythical snake of US folklore that rolls like a hoop. Provisional. |
| hot mitochondria paradox | English | none | The source's own name for the conflict between measured warm mitochondria and heat conduction limits. Provisional. |
| HSM | English | none | Hardware security module that holds a signing key; a cloud HSM is the same service hosted remotely. Keep the abbreviation. Provisional. |
| HUD | English | none | A small floating panel that stays on screen over other windows. Keep the abbreviation. Provisional. |
| hybrid | Korean | 하이브리드 | A key exchange that combines a classical algorithm with a post-quantum one. Write 하이브리드(hybrid) at first use in a document. Decided by the user. |
| hybrid intelligence | English | none | Pavan Davuluri's term for routing tasks between local and cloud models. Provisional. |
| hybrid search | English | none | Search that combines keyword (lexical) and vector (semantic) retrieval. Candidate: 하이브리드 검색. Provisional. |
| hydration | Korean | 하이드레이션 | Attaching client code to server-rendered HTML. Write 하이드레이션(hydration) at first use in a document. Decided by the user. |
| hyperscaler | English | none | A very large cloud provider; the report counts Amazon, Alphabet and Microsoft. Candidate: 하이퍼스케일러. Provisional. |
| hysteresis | English | none | A margin that keeps a switch from flipping back and forth near a threshold, as in claude-swap's auto-switch. Candidate: 히스테리시스. Provisional. |
| i18n | English | none | Internationalization: making a screen show several languages. Keep the abbreviation. Provisional. |
| IaC | English | none | Infrastructure as code: describing infrastructure in files that tools apply. Keep the abbreviation. Provisional. |
| IAM | English | none | Identity and access management: accounts, access keys, policies, roles. Provisional. |
| iBoot | English | none | Apple's boot firmware that runs before the kernel on Apple silicon. Keep the name. Provisional. |
| ICP | English | none | Ideal customer profile: the kind of buyer a company sells to. Keep the abbreviation. Provisional. |
| ID3 | English | none | The tag format at the start of an MP3 file that holds title, artist and other frames. Keep the abbreviation. Provisional. |
| idempotency | English | none | The property that repeating an operation has the same effect as doing it once. Candidate: 멱등성. Provisional. |
| idiolect | English | none | One person's own way of using a language: favorite words and grammar. Candidate: 개인어. Provisional. |
| illusion of explanatory depth | English | none | Overestimating one's understanding until asked to explain. Candidate: 설명 깊이 착각. Provisional. |
| IME | English | none | Input method editor: the OS component that composes CJK text from keystrokes. Keep the abbreviation. Provisional. |
| immediate mode | English | none | A GUI style that rebuilds and draws the interface every frame. Candidate: 즉시 모드. Provisional. |
| impact assessment | English | none | The source's own term for a check of how a pull request could affect production. Candidate: 영향 평가. Provisional. |
| implementation intention | Korean | 구현 의도 | Gollwitzer's term for a plan that fixes when, where and how to act in an if-then form. Never 실행 의도. Write 구현 의도(implementation intention) at first use in a document. Decided by the user. |
| improvement loop | English | none | A cycle that scores an agent on an eval set, finds its failures and changes the agent. Candidate: 개선 루프. Provisional. |
| in-band signaling | English | none | Carrying control markers and data in the same channel, so that a value can be read as a command. Candidate: 대역 내 신호. Provisional. |
| in-betweening | English | none | Generating the frames between given keyframes, here a motion between fixed poses. Candidate: 인비트위닝. Provisional. |
| in-context learning | English | none | Putting the history into the model's context instead of storing it elsewhere; abbreviated ICL. Provisional. |
| incremental build | English | none | A rebuild that recompiles only what changed after a small edit. Candidate: 증분 빌드. Provisional. |
| incremental game | English | none | A genre in which numbers keep growing through upgrades, automation and resets. Candidate: 방치형 게임. Provisional. |
| indicator of compromise | English | none | A known sign of an intrusion such as a malicious IP address or file hash; abbreviated IOC. Candidate: 침해 지표. Provisional. |
| indiecard | English | none | The author's made-up name for a small JSON profile stored inside a PNG, a GIF or an SVG. Keep the form. Provisional. |
| indistinguishability obfuscation | Korean | 구별불가능성 난독화(indistinguishability obfuscation, iO) | A cryptographic construction that makes equivalent programs look the same. Write the English and the abbreviation alongside at first use. Decided by the user. |
| inference | English | none | Running a trained model to produce output, as opposed to training it. Never 추론 alone, which also means reasoning. Candidate: 추론. Provisional. |
| inference hook | English | none | A mechanism that intercepts every prompt before inference so that the organization can apply its own checks. Candidate: 추론 훅. Provisional. |
| inference provider | English | none | A company that runs open models on its own hardware and sells access through an API. Candidate: 추론 제공사. Provisional. |
| inflammatory bowel disease | English | none | Crohn's disease and ulcerative colitis; abbreviated IBD. Keep it apart from irritable bowel syndrome (IBS). Candidate: 염증성 장질환. Provisional. |
| information scent | English | none | Cues such as search snippets or table names that tell a searcher where to look next. Never 정보 냄새. Provisional. |
| ingest | English | none | Reading source material and turning it into notes or wiki pages. Never 인제스트. Provisional. |
| inline cache | English | none | A per-call-site cache of the method lookup result that speeds up repeated calls; monomorphic holds one class, polymorphic several. Candidate: 인라인 캐시. Provisional. |
| inner literal | English | none | A fixed string that every match of a regex must contain, taken from the middle of the pattern and used as a fast prefilter. Candidate: 내부 리터럴. Provisional. |
| inpainting | Korean | 인페인팅(inpainting) | Regenerating a selected region of an image while the rest stays. Write the English alongside at first use. Decided by the user. |
| insurable | English | none | Acceptable to insurers for underwriting. Candidate: 보험 가입 가능한. Provisional. |
| INT4 | English | none | A 4-bit integer weight format; Muse Glimmer 1.5's checkpoint for Apple Silicon, older NVIDIA, AMD and Intel GPUs and CPUs. Keep the abbreviation. Provisional. |
| integration test | English | none | A test that checks several parts working together behind a clear interface. Candidate: 통합 테스트. Provisional. |
| intellectual debt | Korean | 지적 부채 | Zittrain's term for effective but unexplained knowledge; the source's term for accepting AI output without understanding. Write 지적 부채(intellectual debt) at first use in a document. Decided by the user. |
| intent layer | English | none | The source's own term for a layer that captures, reconciles and checks human goals and taste for autonomous agents. Provisional. |
| intentionality | English | none | A self-reported measure of how deliberate someone's AI use is, as opposed to habitual. Candidate: 의도성. Provisional. |
| interdiff | English | none | The diff between two revisions of the same change, used to review what changed between rounds. Provisional. |
| internal iteration | English | none | The push model in which the matcher drives the search and calls the caller's callback on each match. Candidate: 내부 반복. Provisional. |
| interstitial | English | none | A full-page warning a browser shows before a site loads. Never 인터스티셜. Candidate: 전체 화면 경고. Provisional. |
| intrinsic | English | none | A function that compiles straight to one instruction of a specific processor. Candidate: 내장 함수. Provisional. |
| inverted pyramid | English | none | The journalism structure that puts the most important facts first. Candidate: 역피라미드 구조. Provisional. |
| IOMMU | English | none | Hardware unit that controls device access to memory. Never 아이오엠엠유. Provisional. |
| iterative deployment | English | none | OpenAI's principle of releasing AI capabilities in steps and learning from each release before widening access. Candidate: 단계적 배포. Provisional. |
| jagged frontier | English | none | Mollick and his co-authors' name for the uneven boundary between tasks AI does well and tasks it does badly. Candidate: 들쭉날쭉한 경계. Provisional. |
| jailbreak | Korean | 탈옥 | Removing a vendor's restrictions on a device so that it runs user software. Write 탈옥(jailbreak) at first use in a document. Decided by the user. |
| JIT | English | none | Just-in-time compilation: translating code to the target form while it runs. Keep the abbreviation. Provisional. |
| jitter | English | none | A random part added to a retry delay so that many clients do not reconnect at the same moment. Candidate: 지터. Provisional. |
| JSPI | English | none | JavaScript Promise Integration: lets WebAssembly code suspend and resume on promises. Keep the abbreviation. Provisional. |
| JTBD | English | none | Job to be done: the task a user hires a product to do. Keep the abbreviation. Provisional. |
| judge model | English | none | A model that grades other models' outputs. Candidate: 판정 모델. Provisional. |
| karma | English | none | The points a user collects from votes on Hacker News, which unlock features. Candidate: 카르마. Provisional. |
| kernel lockdown | English | none | Linux feature that stops root from tampering with the kernel. Candidate: 커널 락다운. Provisional. |
| key binding | English | none | A mapping from a keystroke to an action. Candidate: 키 바인딩. Provisional. |
| key moment | English | none | Clipy's term for a point of a recording worth a screenshot, such as a click or a pointer highlight. Candidate: 핵심 순간. Provisional. |
| keychain | English | none | The operating system's protected store for secrets such as API keys. Candidate: 키체인. Provisional. |
| keystore | English | none | The hardware or OS store that holds a master key, as in credsd. Candidate: 키 저장소. Provisional. |
| keyswitch | English | none | A designated key that selects an articulation of a sampled instrument, so that the player changes technique by pressing it. Never 키스위치. Candidate: 키스위치. Provisional. |
| keyword biasing | English | none | Giving a speech model a list of terms so that it spells them correctly. Candidate: 키워드 편향. Provisional. |
| keyword spotting | English | none | Detecting only a set list of words or phrases in audio, as for wake words. Candidate: 키워드 검출. Provisional. |
| kill chain | English | none | The staged sequence from finding a target to striking it. Never 킬체인 alone. Provisional. |
| kill switch | English | none | A rule that turns a feature off at once. Never 킬 스위치. Provisional. |
| KV cache | English | none | The stored attention keys and values of earlier tokens that a model reuses while decoding. Never KV 캐시 alone in headings. Provisional. |
| KV-cache compression | English | none | Storing the KV cache in fewer bits so that a long context fits in less memory, as in Fermion-KV. Candidate: KV 캐시 압축. Provisional. |
| KVM | English | none | Keyboard, video and mouse over IP: hardware that gives remote screen, keyboard and mouse control even before the operating system boots. Keep the abbreviation; IP KVM is the same device class. Provisional. |
| KYC | English | none | Know your customer: identity checks before a financial service. Keep the abbreviation. Provisional. |
| landing page | English | none | The first page a visitor sees, built to turn them into a customer. Candidate: 랜딩 페이지. Provisional. |
| lane | English | none | The source's own word for one of three model-and-effort tiers (fast routine, daily driver, overnight sprint) that spreads usage limits across a week. Candidate: 레인. Provisional. |
| latent | English | none | The compressed vector that an encoder produces for an input, such as Theta's 128-dimensional vector per weight token. Candidate: 잠재 표현. Provisional. |
| latent semantic indexing | English | none | A 1988 Bellcore method that matches documents by shared meaning instead of shared words. Candidate: 잠재 의미 색인. Provisional. |
| launch economics | English | none | The cost of lifting a system into orbit, driven by mass and volume. Candidate: 발사 경제성. Provisional. |
| layer | Korean | 레이어 | Standalone layer is always 레이어. When an English word comes before it, the whole term stays English: semantic layer, never semantic 레이어. Decided by the user. |
| layer looping | English | none | Running some model layers more than once to add compute without adding weight memory, as listed in Epoch AI's analysis. Candidate: 레이어 반복. Provisional. |
| leader election | English | none | Choosing one of several tabs or processes to do a job that only one may do. Candidate: 리더 선출. Provisional. |
| lean startup | English | none | Eric Ries's method of building a minimum product, testing it with customers and iterating. Candidate: 린 스타트업. Provisional. |
| learning velocity | English | none | How fast a startup learns what works, the speed of learning times its direction. Candidate: 학습 속도. Provisional. |
| leecher | English | none | A BitTorrent peer that downloads a torrent and has not finished or does not upload. Candidate: 리처. Provisional. |
| left shift | English | none | The author's term for handing the most hands-on remaining level of work to agents so that humans move up a level. Never 왼쪽 이동. Provisional. |
| left-handed coordinate system | Korean | 왼손 좌표계 | Axis arrangement whose axes follow the left hand (Unity, Unreal Engine). Decided by the user. |
| lethal trifecta | English | none | Simon Willison's name for an agent that holds all three of untrusted input, private data and an outbound channel. Candidate: 치명적 3요소. Provisional. |
| LFSR | English | none | Linear-feedback shift register: a shift register whose input is the XOR of some of its bits, used as a cheap counter in the UM66T. Keep the abbreviation. Provisional. |
| ligature | English | none | Joined glyph for a character sequence such as `=>`. Candidate: 합자. Provisional. |
| liking gap | English | none | The tendency to underestimate how much a conversation partner liked you. Candidate: 호감 격차. Provisional. |
| limit reset | Korean | 한도 초기화(limit reset) | Claude's option that restores usage after a usage limit is reached. Write the English alongside at first use. Decided by the user. |
| line of sight | English | none | A straight unobstructed path between two radio points. Candidate: 가시선. Provisional. |
| lineage | English | none | The trace of where data came from and where it is used. Candidate: 계보. Provisional. |
| linear attention | English | none | Attention whose cost grows linearly with length by compressing history into a fixed-size state. Candidate: 선형 어텐션. Provisional. |
| linear blend skinning | English | none | Moving mesh vertices by a weighted mix of joint transforms. Candidate: 선형 블렌드 스키닝. Provisional. |
| linear memory | English | none | The single contiguous byte array that a WebAssembly module reads and writes. Keep the term. Provisional. |
| linear type | English | none | A type whose value must be consumed exactly once, as by default in Rattle. Candidate: 선형 타입. Provisional. |
| LiteRT | English | none | Google's successor runtime to TensorFlow Lite for on-device ML. Keep the product name. Provisional. |
| live accompaniment | English | none | Music a model plays in real time to follow a performer's live audio. Candidate: 실시간 반주. Provisional. |
| live query | English | none | A query whose result keeps updating as the data changes, as in Kyber and Convex. Candidate: 실시간 쿼리. Provisional. |
| liveness | English | none | The property that something good eventually happens, such as a thread making progress; Rattle can prove termination but not liveness. Candidate: 활성. Provisional. |
| LLM | English | none | Large language model. Keep the abbreviation. Never 대규모 언어 모델 alone. Provisional. |
| LLM router | Korean | LLM 라우터(LLM router) | A service that sits in front of many model providers and lets one API key reach all of them, such as OpenRouter. Write the English alongside at first use in a document. Decided by the user. |
| load shedding | English | none | Rejecting new connections or work when a system is overloaded. Candidate: 부하 차단. Provisional. |
| local privilege escalation | English | none | A user or program that already runs on a machine gaining root rights; abbreviated LPE. Candidate: 로컬 권한 상승. Provisional. |
| local-in policy | English | none | A FortiOS rule that filters traffic addressed to the device itself. Keep the product term. Provisional. |
| localhost | English | none | The hostname that points back to the same computer, as in localhost:8000. Keep the form and write it in code style when it is an address. Provisional. |
| localStorage | English | none | The browser's local key-value storage. Keep the source casing. Provisional. |
| lock | English | none | A named permission that the Web Locks API grants to one or several scripts of an origin. Candidate: 잠금. Provisional. |
| lock manager | English | none | The per-storage-bucket object that holds the state of held locks and pending lock requests in the Web Locks API. Candidate: 잠금 관리자. Provisional. |
| lock mode | English | none | The access mode of a Web Locks request, either exclusive or shared. Candidate: 잠금 모드. Provisional. |
| lockfile | English | none | The file in which a package manager records exact dependency versions, such as package-lock.json. Candidate: 잠금 파일. Provisional. |
| logical replication slot | English | none | PostgreSQL's marker that keeps WAL until a consumer has read it. Candidate: 논리 복제 슬롯. Provisional. |
| logical volume group | English | none | CoreStorage's pool of physical volumes from which logical volumes are carved. Candidate: 논리 볼륨 그룹. Provisional. |
| Look around | English | none | Orca bot's read-only scheduled run that scans Slack, Linear, GitHub and projects and lists next steps under Suggestions. Keep the UI name. Provisional. |
| Loop Transformer | English | none | A transformer that runs a block of weight-shared layers more than once in a forward pass, as in GLM-5.4. Keep the term. Provisional. |
| loopback address | English | none | An address such as 127.0.0.1 or ::1 that points back to the same computer. Candidate: 루프백 주소. Provisional. |
| loopback test | English | none | A benchmark in which the client and the server run on the same computer, so it times the programs and not the internet connection. Candidate: 루프백 테스트. Provisional. |
| LoRa | English | none | A low-power long-range radio modulation for IoT. Keep the casing LoRa, never LoRA. Provisional. |
| LoRA | English | none | Low-rank adaptation: fine-tuning by learning a small adapter that is added to the weight matrices. Keep the casing LoRA; the radio LoRa is a separate row. Provisional. |
| lossless | English | none | Compression that restores the original exactly. Never 로스리스. Candidate: 무손실. Provisional. |
| lossy | English | none | Compression that discards information. Never 로시. Candidate: 손실 압축. Provisional. |
| low poly | English | none | A 3D style built from few, large polygons, as in late-1990s console games. Candidate: 로우 폴리곤. Provisional. |
| LPDDR5X | English | none | A generation of low-power DRAM used in phones and modems. Keep the name. Provisional. |
| LTV | English | none | Customer lifetime value. Keep the abbreviation. Provisional. |
| macro F1 | English | none | The F1 score averaged over classes with equal weight, so rare classes count as much as common ones. Keep the form. Provisional. |
| magnet link | English | none | A link that identifies a torrent by its hash instead of pointing to a file. Candidate: 마그넷 링크. Provisional. |
| main process | English | none | The process that owns an app's windows and native work, as in Electron and Electrobun. Candidate: 메인 프로세스. Provisional. |
| main thread | Korean | 메인 스레드(main thread) | The browser thread that runs page scripts and the user interface. Write the English alongside at first use in a document. Decided by the user. |
| maintainer | English | none | The person who reviews and releases changes to an open source project or a distribution package. Candidate: 메인테이너. Provisional. |
| maintenance mode | English | none | A product kept running with little new development. Never 유지보수 모드. Provisional. |
| malleable software | English | none | Software that is as easy to change as to use, so each person can shape their own version. Candidate: 가변 소프트웨어. Provisional. |
| mark-to-market | English | none | Valuing an asset or contract at its current market price or projected value, as in Enron's accounting. Never 시가 평가 alone. Provisional. |
| marketplace | English | none | A platform that sells third-party sellers' inventory, such as Amazon's. Candidate: 마켓플레이스. Provisional. |
| masking policy | English | none | A Snowflake rule that hides column values from some viewers. Candidate: 마스킹 정책. Provisional. |
| material | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| MCP | English | none | Model Context Protocol. Keep the abbreviation. Provisional. |
| mean width | English | none | The average length of the shadow of a shape over all directions. Write mean width(평균 너비) at first use. Candidate: 평균 너비. Provisional. |
| measured boot | English | none | Recording each boot stage into TPM registers. Candidate: 측정 부팅. Provisional. |
| meat proxy | English | none | The source's own term for a person who only carries information between two machines. Provisional. |
| memory safety | English | none | The guarantee that a program never reads or writes memory it does not own. Candidate: 메모리 안전성. Provisional. |
| mentorship | English | none | Helping engineers grow by sharing context and unblocking problems. Candidate: 멘토링. Provisional. |
| merchant of record | English | none | A reseller that handles payment and tax for a seller. Candidate: 판매 대행사. Provisional. |
| merge | Korean | 병합 | Joining Git branches. The whole stage of gathering piece results is 합치기(combine), never 합치기(merge). Provisional. |
| merge queue | English | none | A queue that merges proposed code changes one by one after checks. Never 머지 큐. Candidate: 병합 큐. Provisional. |
| Merkle Tree Certificates | English | none | A post-quantum certificate design built on Merkle trees; abbreviated MTC. Never 머클 트리 인증서. Provisional. |
| MERV | English | none | Minimum efficiency reporting value: a rating of HVAC filters. Keep the abbreviation. Provisional. |
| mesh | English | none | A 3D surface made of vertices and faces. Candidate: 메시. Provisional. |
| message bus | English | none | Coordination pattern in which agents publish and subscribe to events through a router. Provisional. |
| meta-harness | English | none | Anthropic's term for Managed Agents: a system of general interfaces that accepts many different harnesses. Candidate: 메타 하네스. Provisional. |
| meta-stability | English | none | The source's goal for a loop system: adaptable over time instead of strictly correct at one moment. Candidate: 준안정성. Provisional. |
| Metals-as-a-Service | English | none | A model in which a user leases metal while the owner keeps it and recovers it; abbreviated MaaS. Provisional. |
| microbiome | English | none | The microbes of a body site and their genes. Candidate: 마이크로바이옴. Provisional. |
| micromanagement | English | none | Reading and checking every output instead of delegating. Candidate: 세세한 통제. Provisional. |
| microVM | English | none | A very small virtual machine with only the few emulated devices a workload needs, booted in milliseconds to seconds. Candidate: 마이크로VM. Provisional. |
| MIDI | English | none | Musical Instrument Digital Interface: note and control data that instruments and software exchange. Keep the abbreviation. Provisional. |
| Mind | English | none | HelloMinds' own name for one of its persistent AI agents. Never 마인드. Provisional. |
| minis | English | none | Google's name for specialized coworker agents in the Gemini agent for business. Never 미니 alone. Provisional. |
| mip | English | none | One level of a texture's prebuilt chain of smaller copies; the GPU picks it from texture-coordinate derivatives. Keep the term. Provisional. |
| MIPI | English | none | Mobile Industry Processor Interface: the standards alliance and the family of interfaces for mobile device parts such as displays. Keep the abbreviation. Provisional. |
| MIR | English | none | Mid-level intermediate representation: Rust's and Rattle's compiler form between source and machine code, on which Rattle's proofs are stated. Keep the abbreviation. Provisional. |
| Mission Control | English | none | The macOS feature that shows windows and Spaces. Keep the product name. Provisional. |
| mixel | English | none | Pixels of different sizes mixed on one screen. Candidate: 믹셀. Provisional. |
| mixin | English | none | Attaching methods from several objects onto one class. Never 믹스인. Provisional. |
| mixture-of-experts | English | none | Model architecture that routes each token to a few experts. Never 혼합 전문가. Provisional. |
| ML-DSA | English | none | The NIST post-quantum lattice signature standard, formerly Dilithium. Keep the abbreviation. Provisional. |
| moat | English | none | A lasting advantage that protects a business from competitors. Candidate: 해자. Provisional. |
| mock | English | none | A stand-in object that replaces a real dependency in a test. Candidate: 목 객체. Provisional. |
| mockup | English | none | A rough playable prototype used to test a game design. Candidate: 시제품. Provisional. |
| model checking | English | none | Automatically deciding whether a program or state machine satisfies a property written in temporal logic; a model checker is the tool. Candidate: 모델 검사. Provisional. |
| model checkpoint | English | none | A saved set of trained model weights such as checkpoint_step_150000.pt, apart from the agent checkpoint row. Write 가중치 in prose. Provisional. |
| model merging | English | none | Combining the weights of several fine-tuned models into one. Candidate: 모델 병합. Provisional. |
| model registry | English | none | A store that records model versions and which one is deployed. Candidate: 모델 레지스트리. Provisional. |
| model routing | English | none | Choosing a different model per task or per step of a task by speed, cost and strength. Candidate: 모델 라우팅. Provisional. |
| model-agnostic | English | none | Built so that any model provider can be swapped in. Candidate: 모델 비종속. Provisional. |
| model-based testing | Korean | 모델 기반 테스트(model-based testing) | Testing that drives a real system through generated sequences of actions against a stated model of its rules, abbreviated MBT. Write the English alongside at first use in a document. Decided by the user. |
| moderation | English | none | Managing what content an application shows or removes. Never 검열, which means censorship. Candidate: 콘텐츠 관리. Provisional. |
| module | Korean | 모듈 | One course unit of the Open University, an eight-month course examined at the end. Write 모듈(module) at first use in a document. Decided by the user. |
| monkey patching | English | none | Changing the behavior of existing classes and methods at runtime, as Ruby allows. Candidate: 몽키 패치. Provisional. |
| monorepo | English | none | One repository that holds many projects built together, as Rattle's Bazel setup assumes. Candidate: 모노레포. Provisional. |
| moral panic | English | none | A social reaction in which a group or technology is treated as a threat out of proportion to the evidence. Candidate: 도덕적 공황. Provisional. |
| MQL | English | none | Marketing qualified lead: a lead that marketing judges ready for sales. Keep the abbreviation. Provisional. |
| MQTT | English | none | A lightweight publish-subscribe protocol for IoT messages. Keep the abbreviation. Provisional. |
| MRR | English | none | Monthly recurring revenue. Keep the abbreviation. Provisional. |
| MSIX | English | none | Microsoft package format for Windows apps that the Microsoft Store signs on upload. Keep the name. Provisional. |
| MTBF | English | none | Mean time between failures. Keep the abbreviation. Provisional. |
| MTP | English | none | Multi-token prediction: a model head that drafts several next tokens. Keep the abbreviation. Provisional. |
| MTTR | English | none | Mean time to recovery. Keep the abbreviation. Provisional. |
| multi-agent | Korean | 멀티 에이전트 | Write 멀티 에이전트. Provisional. |
| multi-step paywall | English | none | A paywall split into a sequence of screens, with the purchase on the last one. Candidate: 다단계 페이월. Provisional. |
| multi-threaded mind | English | none | The author's term for a person who can keep many open loops going at once with AI agents. Never 멀티스레드 정신. Candidate: 다중 스레드형 사고. Provisional. |
| multiplexer | English | none | Software that keeps terminal sessions alive on a server so clients can disconnect and reattach, as tmux and Rex do. Never 멀티플렉서 alone in headings. Provisional. |
| multiview | English | none | Several images of one object from different angles, used as input for 3D generation. Candidate: 멀티뷰. Provisional. |
| muscle memory | English | none | Habitual actions a user has built up in a tool, such as shortcuts. Candidate: 근육 기억. Provisional. |
| mutation testing | English | none | Testing that plants small bugs in code to check whether the tests catch them. Candidate: 변이 테스트. Provisional. |
| mutator | English | none | A function that makes a slightly changed copy of a test input. Never 뮤테이터. Provisional. |
| MXFP4 | English | none | 4-bit microscaling floating-point format for model weights. Keep the abbreviation. Provisional. |
| MyGo | English | none | The MIT-licensed native GPU UI framework for Go (egoist/mygo) that Dive Makeup's interface uses. Keep the name. Provisional. |
| n-gram embedding | English | none | A lookup table of vectors for short token sequences (bigrams, trigrams) that adds parameters without adding compute. Candidate: n-그램 임베딩. Provisional. |
| NAT64 | English | none | A gateway that translates IPv6 packets to IPv4 so that IPv6-only hosts reach IPv4-only services. Keep the abbreviation. Provisional. |
| native app | English | none | An app built with the operating system's own UI framework, as opposed to a web app inside a wrapper. Candidate: 네이티브 앱. Provisional. |
| nearest-neighbor | English | none | Enlarging by copying each pixel into a block without blending. Candidate: 최근접 이웃. Provisional. |
| Needs you | English | none | Orca's list of bot requests that wait for a decision, sign-in or approval from the owner. Keep the UI name. Provisional. |
| negativity bias | Korean | 부정성 편향(negativity bias) | The tendency to remember negative events and feelings more sharply than positive ones. Write the English alongside at first use. Decided by the user. |
| NemoChonk | English | none | Mistral's own name for the Mistral 5 models made with NVIDIA's Nemotron Coalition. Keep the name. Provisional. |
| neocloud | English | none | A cloud provider built around GPU capacity, such as CoreWeave, Nebius and IREN. Candidate: 네오클라우드. Provisional. |
| nerf | English | none | Gaming slang for weakening something already released, used for models that seem to get worse. Keep the form. Candidate: 하향. Provisional. |
| nested virtualization | English | none | A VM that exposes hardware virtualization to its guest, so that an agent's VM can run VMs of its own such as the Android emulator or QEMU. Candidate: 중첩 가상화. Provisional. |
| net share | English | none | Luminate's measure for the share of respondents comfortable with an AI use minus the share uncomfortable, which is negative when discomfort wins. Candidate: 순 비율. Provisional. |
| Network Data | English | none | Cloudflare's contract term for models, statistics and analyses it derives from traffic on its network. Candidate: 네트워크 데이터. Provisional. |
| network effect | English | none | A product becoming more valuable as more people use it. Candidate: 네트워크 효과. Provisional. |
| network secret | English | none | A credential that a cloud environment adds to matching outbound requests. Candidate: 네트워크 비밀. Provisional. |
| Neural Quantize | English | none | Eclectic's local model that reads the rhythm of a played part, including triplets mixed with straight notes, and quantizes it. Keep the product feature name. Provisional. |
| non-manifold | English | none | A mesh shape that cannot be a real surface locally, such as an edge shared by three faces. Candidate: 비다양체. Provisional. |
| nonce | English | none | A number used once, such as the per-signature random value of ECDSA. Never 논스. Provisional. |
| nonequilibrium fluctuations | English | none | Random motion driven by energy flows, not by thermal equilibrium alone. Candidate: 비평형 요동. Provisional. |
| normal technology | English | none | Narayanan and Kapoor's view of AI as a technology like electricity whose effects arrive slowly. Candidate: 평범한 기술. Provisional. |
| normalization of deviance | English | none | Diane Vaughan's term for risk becoming accepted as normal because nothing has gone wrong yet. Candidate: 일탈의 정상화. Provisional. |
| notarization | English | none | Apple's signing check for apps distributed outside the App Store. Candidate: 공증. Provisional. |
| NPU | English | none | Neural processing unit: a chip block for neural-network inference, such as Apple's Neural Engine and Intel AI Boost. Keep the abbreviation. Provisional. |
| NRR | English | none | Net revenue retention: how much of a customer cohort's revenue remains after a year, counting cancellations, downgrades and upgrades. Keep the abbreviation. Provisional. |
| NVFP4 | English | none | NVIDIA's 4-bit floating-point weight format for Blackwell GPUs such as the RTX 50 series. Keep the abbreviation. Provisional. |
| OAuth | English | none | A standard in which a user approves an app's access in the service's own login screen without sharing a password or key. Keep the form. Provisional. |
| object segmentation | English | none | Marking the pixels of each object in an image so it can be cut out. Candidate: 개체 분할. Provisional. |
| object storage | English | none | Storage that holds data as objects addressed by key, as in S3. Candidate: 오브젝트 스토리지. Provisional. |
| observability | English | none | Watching a running system for lateness, slowness and drift. Candidate: 관측. Provisional. |
| OCR | English | none | Reading text from an image. Keep the abbreviation. Provisional. |
| on-call | English | none | A rotation in which engineers take turns being the first responder to production alerts. Candidate: 온콜. Provisional. |
| on-demand usage | English | none | Pay-as-you-go usage billed after a legacy Grok Build plan's included usage runs out. Candidate: 온디맨드 사용량. Provisional. |
| on-device | English | none | Running on the user's own device instead of a server. Candidate: 온디바이스. Provisional. |
| one-way door | English | none | A decision that is hard or impossible to reverse once it is in production, such as a data model or service boundary. Candidate: 되돌릴 수 없는 결정. Provisional. |
| ontology | English | none | A model of business concepts and their relations that experts add to a context graph. Candidate: 온톨로지. Provisional. |
| OOV | English | none | Out-of-vocabulary: a word that is missing from the lexicon. Keep the abbreviation. Provisional. |
| Open and Save Panel | English | none | The macOS file dialog through which a user picks a file or folder for an app. Candidate: 열기/저장 패널. Provisional. |
| open-core | English | none | A product whose core is open source while some features stay in a closed paid edition. Never 오픈코어. Provisional. |
| open-loop | English | none | Memory or retrieval that follows fixed rules and does not adjust to results. Never 개루프. Provisional. |
| open-weight | English | none | A model whose trained weights are published. Candidate: 오픈 웨이트. Provisional. |
| operator | English | none | A Kubernetes controller that installs and runs an application, as in Peat. Candidate: 오퍼레이터. Provisional. |
| OPFS | English | none | Origin private file system: the browser's private per-site file storage. Keep the abbreviation. Provisional. |
| opset | English | none | A versioned set of operator definitions that an ONNX model imports. Candidate: 연산자 집합. Provisional. |
| optimizer | English | none | The algorithm that updates a model's weights during training. Candidate: 최적화 알고리즘. Provisional. |
| optionality | English | none | Keeping as many futures open as possible, such as selling, keeping the company or merging, instead of betting on one. Candidate: 선택지 확보. Provisional. |
| oracle | English | none | The rule that decides whether a test result is correct. Never 오라클 alone in prose where it could be read as the company. Provisional. |
| oracle problem | Korean | 오라클 문제(oracle problem) | The testing problem that no cheap rule exists to tell whether an output is correct. Write the English alongside at first use in a document. Decided by the user. |
| orbital datacenter | English | none | A datacenter placed on satellites in orbit. Candidate: 궤도 데이터센터. Provisional. |
| orchestration | English | none | Scheduling and coordinating the work of several agents. Candidate: 오케스트레이션. Provisional. |
| orchestration color | English | none | Eclectic's preset combination of instruments that is applied to a sketch to orchestrate it. Candidate: 오케스트레이션 컬러. Provisional. |
| orchestrator | Korean | 오케스트레이터 | The agent that plans, delegates and synthesizes. Provisional. |
| orchestrator-subagent | Korean | 오케스트레이터-서브에이전트 | Anthropic's coordination pattern in which a lead agent delegates bounded subtasks to subagents and synthesizes the results. Write 오케스트레이터-서브에이전트, with the English alongside in headings and at first use. Decided by the user. |
| orchestrator-workers | English | none | Anthropic's workflow in which a central model splits a task at runtime and delegates to workers. Provisional. |
| originality | English | none | Distinctiveness of a game that makes its experience irreplaceable. Candidate: 독창성. Provisional. |
| orthogonality | English | none | The design property that language constructs can be combined freely without special-case restrictions. Candidate: 직교성. Provisional. |
| OT | English | none | Operational technology: the equipment and networks that run physical processes such as factories. Keep the abbreviation. Provisional. |
| out-of-bounds | English | none | Reading or writing outside an allocated buffer. Candidate: 범위 밖 접근. Provisional. |
| out-of-order execution | English | none | A CPU running instructions as soon as their inputs are ready instead of in program order. Candidate: 비순차 실행. Provisional. |
| outcome machine | English | none | Hashimoto's term for the system, culture and process that keeps producing good outcomes, as opposed to a single outcome. Provisional. |
| Outcomes | English | none | Claude Managed Agents' feature in which a grader scores output and sends it back for revision until it meets a bar. Keep the product feature name. Provisional. |
| OV certificate | English | none | Organization Validation code signing certificate. Keep the abbreviation. Provisional. |
| overcaution | English | none | A model delaying, narrowing or declining safe work its user clearly wants, as in the Claude Opus 5.6 system card. Candidate: 과잉 신중. Provisional. |
| overfitting | English | none | Turning a few cases into a general rule that fails on new cases. Candidate: 과적합. Provisional. |
| overhang | English | none | A stock that has built up but not yet shown its effect, such as released AI capability that society has not absorbed. Candidate: 잠재 누적분. Provisional. |
| overlay icon | English | none | A small status mark that Windows Explorer draws over a file icon, limited to 15 kinds system-wide. Candidate: 오버레이 아이콘. Provisional. |
| overscan | English | none | Extra image area beyond the visible frame so that moving layers never show their edges. Candidate: 오버스캔. Provisional. |
| owned intelligence | English | none | Battery Ventures' term for a model an application company post-trains on its own data instead of renting a frontier model. Provisional. |
| padding oracle | English | none | An attack that learns plaintext from whether a server reports a padding error, after Vaudenay. Provisional. |
| paid media | English | none | Advertising bought on platforms such as Google and LinkedIn, as opposed to organic channels. Candidate: 유료 광고. Provisional. |
| pairing-friendly curve | English | none | An elliptic curve that supports an efficient pairing, as used in BN254 and BLS12-381. Provisional. |
| pane | English | none | One split area of a terminal window. Never 창 alone, which also means window. Provisional. |
| paradata | English | none | Data about how a survey answer was entered, such as key events and response time. Candidate: 파라데이터. Provisional. |
| parallax | English | none | Layers moving at different speeds on scroll to suggest depth. Candidate: 시차 효과. Provisional. |
| parallel tool calls | English | none | A model issuing several tool calls in one step instead of one at a time. Candidate: 병렬 도구 호출. Provisional. |
| Pareto frontier | English | none | The set of options that no other option beats on both axes at once. Candidate: 파레토 최전선. Provisional. |
| parity | Korean | 동작 일치(parity) | Match of behavior with a reference implementation. Write the English alongside. Provisional. |
| parody | English | none | A work that imitates another work's form to mock its subject, as in the 2026 open-weight version of the 2001 Adequacy.org article. Candidate: 패러디. Provisional. |
| parser | English | none | The program part that turns source text into a syntax tree according to a grammar. Candidate: 파서. Provisional. |
| pass@1 | English | none | Share of problems solved in a single attempt. Candidate: 단일 시도 통과율. Provisional. |
| passkey | Korean | 패스키 | A FIDO credential that replaces a password with a device-held key pair. Decided by the user. |
| passphrase | English | none | An extra secret typed by people that is mixed into the key. Candidate: 암호 문구. Provisional. |
| password spraying | English | none | Trying a few common passwords against many accounts to avoid lockouts. Candidate: 패스워드 스프레이. Provisional. |
| pasteurization | English | none | Heating food briefly to kill microbes so it keeps longer. Candidate: 저온 살균. Provisional. |
| path traversal | English | none | Using ../ sequences in a path to reach files outside the intended directory. Candidate: 경로 순회. Provisional. |
| pawl | English | none | The lever that pushes an Enigma rotor one tooth. Candidate: 폴. Provisional. |
| payola | English | none | Undisclosed payment to a broadcaster to feature a record. Candidate: 페이올라. Provisional. |
| paywall | English | none | The screen that asks a user to subscribe or pay. Candidate: 페이월. Provisional. |
| PBR | English | none | Physically based rendering: a material model that describes surface response to light with maps such as base color, roughness and metalness. Keep the abbreviation. Provisional. |
| PCB | English | none | Printed circuit board. Keep the abbreviation. Provisional. |
| PCBA | English | none | Printed circuit board assembly: a PCB with its components soldered on. Keep the abbreviation. Provisional. |
| peer-to-peer | English | none | Coordination pattern in which agents talk to each other directly without a central dispatcher. Provisional. |
| penetration testing | English | none | Authorized attack on a system to find weaknesses before real attackers do; abbreviated pentest. Candidate: 침투 테스트. Provisional. |
| perpetual license | English | none | A license bought once that has no expiry and needs no subscription. Candidate: 영구 라이선스. Provisional. |
| persistent agent | English | none | CNAS term for an agent that runs outside human control but pursues a fixed, closed-ended goal. Provisional. |
| persistent mode | English | none | OpenAI's setting in Codex and the Responses API that lets GPT-6.3 Astra work on one request for hours to over a day. Artificial Analysis calls it persistent reasoning. Candidate: 지속 모드. Provisional. |
| persistent reasoning | English | none | OpenAI's mode in which a model works on one task against a deadline, up to 24 hours, instead of an effort level. Candidate: 지속 추론. Provisional. |
| Personalized PageRank | English | none | A graph ranking that scores nodes by closeness to a chosen starting set; abbreviated PPR. Provisional. |
| perturbation | English | none | A deliberate change to a cell such as a drug or a gene edit. Candidate: 교란. Provisional. |
| pets vs cattle | English | none | The infrastructure analogy of a named, hand-tended server you cannot lose versus interchangeable ones. Keep the form. Provisional. |
| PGP | English | none | Pretty Good Privacy: the key pair and signed-message system the blog's author used to prove who wrote a post. Keep the abbreviation. Provisional. |
| physical AI | English | none | AI that senses and acts in the physical world through cameras, microphones and robots. Candidate: 피지컬 AI. Provisional. |
| physical task horizon | English | none | Physical Intelligence's measure: the length of task, in expert teleoperation time, that a robot model completes with at least 50% task progress, after METR's time horizon. Candidate: 물리 작업 지평. Provisional. |
| PII | English | none | Personally identifiable information. Keep the abbreviation. Provisional. |
| pillow shading | English | none | Shading that darkens every edge toward the outline as if lit from the viewer. Candidate: 필로 셰이딩. Provisional. |
| placeholder | English | none | A stand-in value in a template or configuration. Candidate: 자리 표시자. Provisional. |
| plaintext | English | none | The readable text before encryption. Candidate: 평문. Provisional. |
| plan mode | English | none | Claude Code's built-in mode that plans before editing. Keep the form. Candidate: 계획 모드. Provisional. |
| plasma air purifier | English | none | An air cleaner that charges or ionizes air instead of only filtering it, as sold by Protect/ED. Candidate: 플라스마 공기청정기. Provisional. |
| Platonic space | English | none | Michael Levin's term for a nonphysical realm of patterns. Candidate: 플라톤적 공간. Provisional. |
| Play Integrity | English | none | Google's Android API that apps call to check that a device and its system are unmodified. Keep the product name. Provisional. |
| playtest | English | none | Letting outside players try an unfinished build to collect playtime and survey answers, as with Steam Playtest. Candidate: 플레이테스트. Provisional. |
| plugboard | English | none | The Enigma front panel whose cables swap pairs of letters. Candidate: 플러그보드. Provisional. |
| PMD | English | none | Portable Markdown: a single-file document format of Markdown text plus styles, fonts, images and optional recorded layout. Keep the abbreviation. Provisional. |
| PMF | English | none | Product-market fit. Keep the abbreviation. Provisional. |
| point cloud | English | none | A set of 3D points that describes a shape. Candidate: 점 구름. Provisional. |
| point-in-time recovery | English | none | Restoring a database to any moment in its retained history. Candidate: 시점 복구. Provisional. |
| pointer authentication | English | none | The Armv8.3 feature that signs pointers so tampered ones fail; abbreviated PAuth or PAC. Candidate: 포인터 인증. Provisional. |
| Pollard's Kangaroo | English | none | Algorithm for small-range discrete logarithms. Never transliterate. Provisional. |
| Pollard's rho | English | none | A generic algorithm for the discrete logarithm problem. Never transliterate. Provisional. |
| polyglot | Korean | 폴리글랏(polyglot) | A file valid in more than one format at once, as in Cosmopolitan's executables. Write the English alongside at first use in a document. Decided by the user. |
| Polywand | English | none | Eclectic's tool that captures a drawn pattern and replays it on the chords the user plays. Keep the product feature name. Provisional. |
| portable SIMD | English | none | A SIMD interface that is not tied to one CPU, such as nightly-only std::simd in Rust. Candidate: 이식 가능한 SIMD. Provisional. |
| positioning | English | none | Putting a product in one line that ties it to something people already know. Candidate: 포지셔닝. Provisional. |
| POSIX | English | none | The file interface standard of Unix-like systems; a backend type that serves a directory tree. Provisional. |
| post-quantum cryptography | English | none | Cryptography meant to resist quantum computers; abbreviated PQC. Candidate: 양자 내성 암호. Provisional. |
| post-training | English | none | Further training of a pretrained model on task data after pretraining, such as fine-tuning and reinforcement learning. Candidate: 사후 학습. Provisional. |
| power spectrum | English | none | How much energy fluctuations carry at each frequency. Candidate: 파워 스펙트럼. Provisional. |
| precision | English | none | The share of a detector's or reviewer's findings that are correct; write precision(정밀도) at first use. Candidate: 정밀도. Provisional. |
| Precision Models | English | none | Orchestral Tools' name for its cloud-rendered models that perform a composer's MIDI as an instrument. Keep the product term. Provisional. |
| precomputation | English | none | Work done ahead of an online attack. Candidate: 사전 계산. Provisional. |
| predicate | English | none | A true-or-false question that returns a probability, as in the Decisions API. Candidate: 참·거짓 질문. Provisional. |
| preferred source | English | none | Google's setting that lets people mark sites they want to see more often, shown as a badge in AI answers. Keep the form. Provisional. |
| prefill | English | none | The phase in which an LLM reads the whole prompt before generating; its speed is measured apart from decode. Candidate: 프리필. Provisional. |
| prefilter | English | none | A fast first scan for a required literal that narrows where the full regex has to run. Candidate: 사전 필터. Provisional. |
| prefix caching | English | none | Reusing the stored computation for an identical prompt prefix, as in DeepSeek's cache. Candidate: 접두사 캐싱. Provisional. |
| preload script | English | none | Electron code that runs in a renderer before its page loads and can expose chosen APIs to the page. Candidate: 프리로드 스크립트. Provisional. |
| prepaid credit | English | none | Balance bought in advance on The X Subscription that pays for third-party models and for usage beyond the weekly pool. Candidate: 선결제 크레딧. Provisional. |
| prepared statement | English | none | A SQL statement parsed once on the server and run later by name. Candidate: 준비된 구문. Provisional. |
| prepping | English | none | Preparing yourself for a disruption of services; the source's own term in `AI prepping`. Candidate: 대비. Provisional. |
| prerendering | English | none | Loading and executing a page before the user navigates to it. Candidate: 사전 렌더링. Provisional. |
| preserved thinking | English | none | Claude API's way of keeping a model's earlier thinking blocks across turns, listed for Opus 5.6 and Sonnet 5.6. Candidate: 사고 보존. Provisional. |
| presigned URL | English | none | A URL that carries signed, time-limited permission to read one object. Candidate: 사전 서명 URL. Provisional. |
| pretraining | English | none | The first, large-scale stage of training a language model on broad text before post-training. Candidate: 사전 학습. Provisional. |
| pretraining loss | English | none | How surprised a pretrained model is by unseen text, the negative log probability averaged over tokens. Candidate: 사전 학습 손실. Provisional. |
| primer | English | none | A short context file that tells every agent session the canonical plan. Never 프라이머. Provisional. |
| primitive sum | English | none | A sum of pairwise coprime nonzero integers that adds up to zero, as in the Beal paper. Candidate: 원시 합. Provisional. |
| private browsing | English | none | A browser session that keeps no history and is treated as a separate user agent by the Web Locks spec. Candidate: 비공개 브라우징. Provisional. |
| private exponent | English | none | The RSA secret exponent d. Candidate: 개인 지수. Provisional. |
| privileged access | English | none | CNAS term for an agent that can change a model's parameters and safeguards, not only prompt it. Candidate: 높은 권한 접근. Provisional. |
| proactive agent | English | none | An agent that brings items to the user and acts on its own schedule instead of waiting for a prompt, as in Claude Duet. Candidate: 선제적 에이전트. Provisional. |
| probe | English | none | A molecule or device inserted into a system to read a quantity such as temperature. Candidate: 프로브. Provisional. |
| problem finding | English | none | The work of finding and formulating the right problem before trying to solve it, as in Getzels and Csikszentmihalyi's art-student study. Candidate: 문제 발견. Provisional. |
| procurement | English | none | A buyer's formal purchase-approval process, as in enterprise deals; never fundraising. Candidate: 구매 승인 절차. Provisional. |
| profile | Korean | 프로필 (a user's page or account details); 프로파일 (analysis and measurement) | For a user's page or account details, such as a Claude profile: write 프로필. For profiling in analysis and measurement, such as a performance profile: write 프로파일. Decided by the user. |
| program logic | English | none | The proof rules, here Hoare-style and separation logic, that turn a program's contracts into proof obligations. Candidate: 프로그램 논리. Provisional. |
| projection | English | none | The Projections tool's unit: an extractor, a comparator and a renderer that together show one aspect of a codebase. Never 투영. Provisional. |
| prompt injection | English | none | Hidden instructions in text an AI reads that make it do what the user did not ask. Candidate: 프롬프트 인젝션. Provisional. |
| prompt ops | English | none | Managing prompts as versioned, tested and tracked engineering assets. Candidate: 프롬프트 운영. Provisional. |
| prompt optimization | English | none | Searching over prompt versions in a loop and keeping the best scorer on an eval set. Candidate: 프롬프트 최적화. Provisional. |
| proof assistant | English | none | Software that checks formal proofs, such as Lean. Candidate: 증명 보조기. Provisional. |
| proof checker | English | none | A small program that checks that a formal proof is valid, such as Lean's kernel, con-leche and con-ron. Candidate: 증명 검사기. Provisional. |
| proof obligation | English | none | A statement a verifier requires to be proved before code is accepted. Candidate: 증명 의무. Provisional. |
| proof of concept | English | none | A quick demo that tests whether an idea is worth building; abbreviated POC. Candidate: 개념 증명. Provisional. |
| property-based testing | English | none | Testing that checks a stated property on many generated inputs. Never 속성 기반 테스트 alone. Provisional. |
| pseudo-label | English | none | A label that a trained model assigns to unlabeled data for training another model. Never 의사 라벨, which can be read as a doctor. Candidate: 유사 라벨. Provisional. |
| Psychoscript | English | none | The plain-JavaScript plugin runtime with a plugin.toml manifest that OpenCode Desktop 2.6.0 uses for GUI plugins. Keep the name. Provisional. |
| PTQ | English | none | Post-training quantization. Keep the abbreviation. Provisional. |
| PTY | English | none | Pseudo-terminal: the operating system file descriptor pair through which a terminal talks to the program it runs. Keep the abbreviation. Provisional. |
| public beta | English | none | A test release open to everyone, here Eclectic's free period through 2027-03-31. Candidate: 공개 베타. Provisional. |
| public exponent | English | none | The RSA public exponent e. Candidate: 공개 지수. Provisional. |
| pull request | English | none | A proposed code change submitted to a repository for review. Never 풀 리퀘스트. Candidate: 변경 제안. Provisional. |
| QAT | English | none | Quantization-aware training. Keep the abbreviation. Provisional. |
| quad | English | none | A mesh face with four corners; a quad mesh is built from them and is easier to rig and edit than a triangle mesh. Candidate: 쿼드. Provisional. |
| quadgram | English | none | Any run of four consecutive characters in a text, used to score how language-like a decoded text is. Candidate: 4-그램. Provisional. |
| quadratic attention | English | none | Full self-attention whose cost grows with the square of length. Provisional. |
| quadratic sieve | English | none | A sub-exponential integer factoring algorithm. Candidate: 이차 체. Provisional. |
| qualified view | English | none | A view that counts toward Twitter creator payouts: a paying user saw the post in the home timeline. Candidate: 유효 조회수. Provisional. |
| quality gate | English | none | An automated first check that a contribution must pass before human review. Candidate: 품질 관문. Provisional. |
| quant | English | none | A quantized build of a model at a given bit width, such as Q4_K_M. Candidate: 양자화 빌드. Provisional. |
| quantization | English | none | Storing model weights in fewer bits to shrink memory use. Candidate: 양자화. Provisional. |
| query fan-out | English | none | An AI search tool splitting one question into several related searches and combining the results. Never 쿼리 팬아웃 alone in headings. Provisional. |
| rack awareness | English | none | A Kafka setting that spreads replicas across racks or availability zones. Candidate: 랙 인식. Provisional. |
| rack focus | English | none | A camera move that shifts focus from one depth plane to another. Candidate: 초점 이동. Provisional. |
| radical | English | none | The product of a number's distinct prime factors, written rad. Candidate: 근기. Provisional. |
| RAG | English | none | Retrieval-augmented generation: fetching related text and giving it to the model. Keep the abbreviation. Provisional. |
| rage click | English | none | Repeated rapid clicks on one spot that signal user frustration. Candidate: 분노 클릭. Provisional. |
| raymarching | English | none | Finding a surface by stepping a ray through a distance field. Never 레이마칭 alone in headings. Provisional. |
| RCA | English | none | Root cause analysis, a written account of why an incident happened. Keep the abbreviation. Provisional. |
| RCE | English | none | Remote code execution. Keep the abbreviation. Provisional. |
| RDMA | English | none | Remote Direct Memory Access: network transfer that bypasses the kernel network stack. Provisional. |
| read replica | English | none | A read-only copy that follows a primary database. Candidate: 읽기 전용 복제본. Provisional. |
| readers-writer pattern | English | none | Many readers may share access to a resource while a single writer holds it exclusively. Candidate: 읽기-쓰기 패턴. Provisional. |
| reasoning | English | none | A model's step-by-step thinking before it answers, billed as output tokens. Never 추론 alone, which also means inference. Provisional. |
| reasoning effort | English | none | A setting that sets how much a model thinks before answering, such as xhigh, high, low, off. Candidate: 추론 노력 수준. Provisional. |
| recall | English | none | A memory test of retrieving past information verbatim; also the share of known items a detector or reviewer finds, written recall(재현율) at first use. Candidate: 회상, 재현율. Provisional. |
| recheck | English | none | The PostgreSQL step that tests index candidates against the real row to drop false matches. Candidate: 재검사. Provisional. |
| recompilation | English | none | Rebuilding a program's source form from its binary to run it elsewhere. Candidate: 재컴파일. Provisional. |
| recurring revenue | English | none | Revenue that keeps coming in on a contract instead of a one-time sale, as in Nvidia's plan to rent chips. Candidate: 반복 매출. Provisional. |
| recursive self-improvement | English | none | AI helping to develop its successors, which in turn speed up the next ones, as in Anthropic's research restriction notice; abbreviated RSI. Candidate: 재귀적 자기 개선. Provisional. |
| red teaming | English | none | Playing the attacker against a system or an AI model to expose its weaknesses. Candidate: 레드팀 활동. Provisional. |
| redaction | English | none | Covering sensitive parts of a document or image before sharing. Never 리댁션. Candidate: 가림 처리. Provisional. |
| reference architecture | English | none | A published design that other makers can follow. Candidate: 기준 설계. Provisional. |
| refinement theorem | English | none | A compiler theorem stating that the output program behaves as the source program does, as in CompCert and Rattle's backend. Candidate: 정제 정리. Provisional. |
| refinement type | English | none | A type narrowed by a condition on its values, such as an integer from 1 to 12, as in Blood. Candidate: 정제 타입. Provisional. |
| reflector | English | none | The fixed Enigma part that sends current back through the rotors. Candidate: 반사기. Provisional. |
| refusal string | English | none | A string that a model provider or serving infrastructure recognizes and that instantly aborts the model's response. Candidate: 거부 문자열. Provisional. |
| Registered Name Holder | English | none | The person or organization recorded as the legal owner of a domain, abbreviated RNH. Candidate: 등록 명의자. Provisional. |
| registrar | English | none | A company accredited to register and transfer domain names for owners, such as Wix, Porkbun or Namecheap. Candidate: 도메인 등록기관. Provisional. |
| registry | English | none | A published list from which the shadcn CLI downloads component source into a project by URL. Candidate: 레지스트리. Provisional. |
| regression test | Korean | 회귀 테스트(regression test) | A test rerun after each change to confirm that what worked before still works. Write the English alongside at first use in a document. Provisional. |
| regulatory capture | Korean | 규제 포획(regulatory capture) | A regulated industry shaping the rules so that they protect incumbents and block competitors. Write the English alongside at first use in a document. Decided by the user. |
| rehabilitation plan | English | none | The plan approved by the court for repaying creditors. Candidate: 재생 계획. Provisional. |
| relay | English | none | A hosted server that passes traffic between devices that cannot reach each other directly. Candidate: 릴레이. Provisional. |
| release candidate | English | none | A build that will ship as the final version unless testing finds a problem; abbreviated RC. Candidate: 출시 후보. Provisional. |
| released promise | English | none | The promise that request() returns and that settles when the lock is released or the request is aborted. Keep the spec term. Provisional. |
| relevance feedback | English | none | Rocchio's method of rewriting a search from the results a user marked useful. Candidate: 관련성 피드백. Provisional. |
| renderer | Korean | 렌더러 | The Projections part that draws an extraction or a comparison in a browser. Decided by the user. |
| replay token | English | none | Tear's string that is bound to one failing run so that pasting it back reproduces the same failure. Keep the term. Provisional. |
| ReplayGain | English | none | A standard that stores each track's loudness so a player can level the volume across tracks. Keep the name. Provisional. |
| reproducible build | English | none | A build that yields bit-for-bit identical output from the same source, so anyone can check a distributed binary. Candidate: 재현 가능한 빌드. Provisional. |
| reranking | English | none | Reordering retrieved passages with a second model so the most relevant come first. Candidate: 재순위화. Provisional. |
| research preview | English | none | An early release that is open to a limited group before general availability. Candidate: 연구 프리뷰. Provisional. |
| research taste | English | none | The ability to choose research directions and experiments and to interpret their results. Candidate: 연구 감각. Provisional. |
| residual stream | English | none | The running vector a transformer layer reads from and adds its output to; Qwen4 keeps four of them per token. Candidate: 잔차 스트림. Provisional. |
| resolver | English | none | The part of a system or browser that turns a name into an address. Candidate: 리졸버. Provisional. |
| resource signal | English | none | What a harness shows a model about its remaining time, token budget and effort. Candidate: 자원 신호. Provisional. |
| rest pose | English | none | The neutral pose of a rig that motion rotations are measured against. Candidate: 기본 자세. Provisional. |
| retained mode | English | none | A GUI style that keeps a persistent tree of interface objects. Candidate: 유지 모드. Provisional. |
| retarget | English | none | Applying a motion made for one skeleton to another, as in animation retargeting. Candidate: 리타깃. Provisional. |
| retopology | English | none | Rebuilding a mesh with clean quad topology. Never 리토폴로지. Provisional. |
| reverse engineering | Korean | 역공학(reverse engineering) | Write the English alongside. Provisional. |
| reverse proxy | English | none | A server in front of an application that forwards requests to it, such as nginx or Caddy. Candidate: 리버스 프록시. Provisional. |
| Rice's theorem | English | none | No algorithm decides any nontrivial property of what a program computes. Keep the name. Provisional. |
| ridge regression | English | none | Linear regression with a penalty on the size of the weights, solved directly. Candidate: 릿지 회귀. Provisional. |
| rig | English | none | A skeleton of joints bound to a 3D mesh so that it can be animated; a rigged asset is one that has it. Never 리깅 alone. Candidate: 리그. Provisional. |
| rigging | English | none | Adding a skeleton and skin weights to a 3D model. Never 리깅 alone. Provisional. |
| right to win | English | none | The concrete advantage that justifies a company's claim to a market. Candidate: 승리할 자격. Provisional. |
| right-handed coordinate system | Korean | 오른손 좌표계 | Axis arrangement whose axes follow the right hand (Three.js, Blender). Decided by the user. |
| RL post-training | English | none | Training a model with reinforcement learning after pretraining, here to use search tools. Provisional. |
| RLHF | English | none | Reinforcement learning from human feedback; abbreviated RLHF. Keep the abbreviation. Provisional. |
| roguelike | English | none | A genre of games with permanent death and a new randomized run each time. Candidate: 로그라이크. Provisional. |
| rollback multiplayer | English | none | Multiplayer in which players exchange only inputs and each machine simulates the world, rewinding and replaying when a late input arrives. Candidate: 롤백 멀티플레이. Provisional. |
| rotor | English | none | The wired drum of an Enigma that changes the substitution at every key press. Candidate: 회전자. Provisional. |
| round-robin | English | none | Load balancing that sends each request to the next server in a fixed rotation. Candidate: 라운드 로빈. Provisional. |
| round-trip property | English | none | The check that printing a syntax tree and parsing the result gives back an equivalent tree. Candidate: 왕복 성질. Provisional. |
| routine | English | none | Claude Code's saved prompt that runs in the cloud on a schedule or trigger; the docs now call it a scheduled task. Candidate: 루틴. Provisional. |
| row access policy | English | none | A Snowflake rule that limits which rows a viewer sees. Candidate: 행 접근 정책. Provisional. |
| row-level security | English | none | A database rule that limits which rows each caller can see. Candidate: 행 수준 보안. Provisional. |
| RPC | English | none | Remote procedure call: calling a function in another process as if it were local, as between Electrobun's main process and a webview. Keep the abbreviation. Provisional. |
| RSI | English | none | Recursive self-improvement: AI improving the AI that builds the next AI. Keep the abbreviation. Provisional. |
| RSV | English | none | Respiratory syncytial virus. Keep the abbreviation. Provisional. |
| RTL | English | none | Register-transfer level: hardware description code that states how data moves between registers in each clock cycle. Keep the abbreviation. Provisional. |
| Rubber Ducky | English | none | USB device attack that impersonates a keyboard. Never 러버 덕키. Provisional. |
| ruleset | English | none | GitHub's organization- or repository-level rule set that protects branches and tags, as in 1Password's incident analysis. Candidate: 룰셋. Provisional. |
| run rate | English | none | A short period's revenue multiplied out to a year. Candidate: 연환산 매출. Provisional. |
| runbook | English | none | A script-first procedure that falls back to an agent prompt only when a step fails. Candidate: 런북. Provisional. |
| Rune | English | none | The Rust-based UI runtime that OpenCode Desktop 2.6.0 uses instead of Electron. Keep the name. Provisional. |
| runtime compilation | English | none | ASP.NET compiling pages and code on the server when they are first requested. Candidate: 런타임 컴파일. Provisional. |
| rustout | English | none | Work-related decline from too little challenge and underused skills, as opposed to burnout. Never 러스트아웃. Provisional. |
| SaaSpocalypse | English | none | The 2026 stock selloff driven by fear that AI would replace traditional software. Never a coined Korean word. Provisional. |
| SAFE | English | none | Simple Agreement for Future Equity: YC's standard early-stage investment document. Keep the abbreviation. Provisional. |
| sales pipeline | English | none | Prospective deals at each sales stage, measured in expected value. Candidate: 영업 파이프라인. Provisional. |
| sample | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| sandbagging | English | none | A model deliberately performing below its ability, hiding what it can do. Candidate: 실력 숨기기. Provisional. |
| sandbox | English | none | An isolated environment that limits what a program can do. Candidate: 샌드박스. Provisional. |
| sandbox escape | English | none | A vulnerability that lets an app act outside the restrictions of its operating-system sandbox. Candidate: 샌드박스 탈출. Provisional. |
| sandbox extension | English | none | A token that lets a sandboxed process access one specific path it could not otherwise reach. Candidate: 샌드박스 확장. Provisional. |
| SAR | English | none | Superhuman AI Researcher: an AI that matches the top human researcher's research taste and also automates coding. Keep the abbreviation. Provisional. |
| SASL | English | none | Simple Authentication and Security Layer, the framework of RFC 4422. Keep the abbreviation. Provisional. |
| SASLprep | English | none | The StringPrep profile of RFC 4013 that prepares usernames and passwords for comparison; RFC 8265 describes the PRECIS approach that succeeds it. Keep the name. Provisional. |
| saveable moment | Korean | 구할 수 있는 순간(saveable moment) | The author's own term. Write the English alongside at first use and in headings. Provisional. |
| savings clause | English | none | A contract clause that keeps the rest of an agreement in force or preserves a right, as in the paper's examples. Provisional. |
| scaffolding | English | none | Code and workflow built around a model to steer it, which later models make unnecessary. Never 스캐폴딩. Provisional. |
| scale to zero | English | none | Stopping an idle database's compute while keeping its data. Candidate: 0으로 축소. Provisional. |
| scaling law | English | none | The empirical rule that model performance improves predictably with more compute, data and parameters. Candidate: 스케일링 법칙. Provisional. |
| scanner | English | none | An automated program that probes names or hosts on a network. Candidate: 스캐너. Provisional. |
| scatter-gather | English | none | Pattern that sends work to several units in parallel and gathers the replies. Never transliterate. Provisional. |
| scheduler | English | none | Software that queues agent jobs and decides which one uses the GPU next. Candidate: 스케줄러. Provisional. |
| SCIP | English | none | Sourcegraph's index format that records symbol definitions and references as a compiler resolved them. Keep the abbreviation. Provisional. |
| scope overreach | English | none | An agent doing something the user had not agreed to, such as opening a PR or changing extra files, as counted in Cognition's Neon and Opus comparison. Candidate: 범위 이탈. Provisional. |
| SCRAM | English | none | Salted Challenge Response Authentication Mechanism, the SASL mechanism family of RFC 5802. Keep the abbreviation. Provisional. |
| scrollback | English | none | The history of lines that scrolled off a terminal screen. Candidate: 스크롤백 기록. Provisional. |
| sculpting | English | none | Shaping a 3D model with brushes. Never 스컬프팅. Provisional. |
| SDD | English | none | Spec-driven development: writing the specification first and having a coding agent follow it. Keep the abbreviation. Provisional. |
| SDK | English | none | Software development kit. Keep the abbreviation. Provisional. |
| SDLC | English | none | Software development lifecycle. Keep the abbreviation. Provisional. |
| sealed | English | none | Card game format in which each player builds a deck from packs they open. Candidate: 실드. Provisional. |
| Sealed System Volume | English | none | The macOS system volume whose cryptographic seal is verified at boot; abbreviated SSV. Candidate: 봉인된 시스템 볼륨. Provisional. |
| search smuggling | English | none | Shapiro's term for an AI agent guessing an answer and then searching for pages that support the guess. Never 검색 밀반입. Provisional. |
| seat | English | none | One member's paid place on a Teams plan. Candidate: 좌석. Provisional. |
| seccomp | English | none | The Linux mechanism that filters a process's system calls. Keep the name. Provisional. |
| second-chance pool | English | none | The Hacker News list of overlooked submissions that moderators put back on the front page. Provisional. |
| second-order effect | English | none | A knock-on consequence of a change, as when an effect of an effect is a third-order effect. Candidate: 2차 효과. Provisional. |
| Secure Boot | English | none | UEFI boot-chain signature verification. Never 시큐어 부트. Provisional. |
| secure context | English | none | A page the browser treats as safe enough to use restricted APIs, such as HTTPS or localhost. Candidate: 보안 컨텍스트. Provisional. |
| security layer | Korean | 보안 계층(security layer) | The SASL layer that protects later protocol data with integrity or confidentiality after authentication. Write the English alongside at first use in a document. Decided by the user. |
| security level | Korean | 보안 수준 | The attack cost in bits that a scheme is meant to resist. Write 보안 수준(security level) at first use in a document. Decided by the user. |
| security-scoped bookmark | English | none | A stored token that lets a sandboxed macOS app reopen a file or folder the user chose, across launches. Candidate: 보안 범위 북마크. Provisional. |
| seed | English | none | The number that fixes a random generator so a result can be repeated. Candidate: 시드. Provisional. |
| seedbox | English | none | A rented or home server that stays online to seed torrents. Candidate: 시드박스. Provisional. |
| seeder | English | none | A node that serves files it already holds to other BitTorrent peers. Candidate: 시더. Provisional. |
| seeding | English | none | Keeping a downloaded torrent online so that other peers can download it from you. Candidate: 시딩. Provisional. |
| self-host | English | none | Running a vendor's software on the customer's own server instead of the vendor's cloud. Never 자체 호스팅 for this sense. Candidate: 직접 운영. Provisional. |
| self-hosting | English | none | A compiler written in the language it compiles. Candidate: 자체 호스팅. Provisional. |
| self-improving software | English | none | The source's own term for software that reads its own production signals, changes its code and checks the result. Provisional. |
| self-operating software | English | none | The source's own term for software that watches, triages and fixes itself and escalates to a human only for novel cases. Provisional. |
| semantic caching | English | none | Reusing a stored answer for a query with the same meaning, not only the same text. Candidate: 의미 기반 캐싱. Provisional. |
| semantic layer | English | none | A layer that defines tables and columns as shared business meaning. Never 시맨틱 레이어. Decided by the user. |
| semantic model | English | none | Power BI term for the modeled tables and measures. Never 시맨틱 모델. Provisional. |
| semantic search | English | none | Search that matches by meaning, not exact words, usually through vectors. Candidate: 의미 검색. Provisional. |
| semantic sequence modeling | English | none | Modeling the ordered, typed events of an entity instead of only their aggregates, as in the DEW 2027 predictions. Provisional. |
| semi-space collector | English | none | A moving garbage collector that copies live objects between two halves of memory. Candidate: 반공간 복사 수집기. Provisional. |
| SEO | English | none | Search engine optimization. Keep the abbreviation. Provisional. |
| separation logic | English | none | A program logic that reasons about which part of memory each piece of code owns. Candidate: 분리 논리. Provisional. |
| SERP | English | none | Search engine results page. Keep the abbreviation. Provisional. |
| serverless-native | English | none | LambdaDB's term for a design built only from stateless functions and serverless services, with no compute servers. Provisional. |
| services-as-software | English | none | Selling the finished work of outsourced services (call centers, consulting, law) as software that agents deliver. Provisional. |
| session mode | English | none | claude-swap's `cswap run`, which launches Claude Code as one account in the current terminal only. Candidate: 세션 모드. Provisional. |
| session replay | English | none | A recording of a user's session on a site or app that can be played back. Candidate: 세션 리플레이. Provisional. |
| Set-of-Mark | English | none | A grounding method that overlays numbered marks on screen elements so a model can refer to them; abbreviated SoM. Keep the form. Provisional. |
| setup script | English | none | The script a cloud environment runs to install tools before Claude starts. Candidate: 설정 스크립트. Provisional. |
| setup-token | English | none | The long-lived inference-only OAuth token that `claude setup-token` creates. Keep the form. Provisional. |
| SFT | English | none | Supervised fine-tuning: training on example inputs and target outputs. Keep the abbreviation. Provisional. |
| shader | Korean | 셰이더 | Write 셰이더, never 쉐이더. Decided by the user. |
| shadow IT | English | none | Software and tools that people build or adopt without the IT department's approval. Candidate: 그림자 IT. Provisional. |
| shadow library | English | none | An online library that shares books and papers without the copyright holders' permission, such as Anna's Archive. Candidate: 그림자 도서관. Provisional. |
| shadow mode | English | none | Running a new component on live traffic without acting on its output. Candidate: 섀도 모드. Provisional. |
| shadow root | English | none | The DOM subtree that a web component attaches to an element; a closed one cannot be read by the page's own JavaScript. Keep the form. Provisional. |
| shadow software | English | none | The author's extension of shadow IT: tools that non-engineers build outside any organization. Candidate: 그림자 소프트웨어. Provisional. |
| shape inference | English | none | Deriving the shapes and types of intermediate values of a graph without running it. Candidate: 셰이프 추론. Provisional. |
| shaping | English | none | The font step that turns a run of characters into positioned glyphs, applying the font's substitution rules. Candidate: 셰이핑. Provisional. |
| shard | English | none | One slice of a test suite that runs on its own machine in parallel with the others. Candidate: 샤드. Provisional. |
| sharding | English | none | Splitting a database's data across many machines. Candidate: 샤딩. Provisional. |
| share of voice | English | none | A brand's share of mentions among competitors, as in Ahrefs' AI Share of Voice. Candidate: 점유율. Provisional. |
| shared cache | English | none | Apple's dyld shared cache: one prelinked file holding the system libraries. Candidate: 공유 캐시. Provisional. |
| shared state | English | none | Coordination pattern in which agents coordinate through a persistent store they all read and write. Provisional. |
| shared worker | English | none | A Web Worker that scripts in several windows or frames of one origin share, reached through a port. Candidate: 공유 워커. Provisional. |
| shear | English | none | A linear map that slides each line parallel to a fixed direction. Candidate: 전단 변환. Provisional. |
| shelf-stable | English | none | A food that keeps at room temperature without refrigeration. Candidate: 상온 보관 가능. Provisional. |
| shell extension | English | none | Code that Windows Explorer and its file dialogs load to add menus or icons, such as TortoiseGit. Candidate: 셸 확장. Provisional. |
| shim | English | none | A thin compatibility piece of code, as in a C shim. Decided by the user. |
| shrinker | English | none | Code that reduces a failing test input to a smaller one that still fails. Never 축소기. Provisional. |
| shrinking | English | none | Cutting a failing test case down to the smallest input or shortest step sequence that still fails. Candidate: 축소. Provisional. |
| sidecar | English | none | An external executable that a Tauri app bundles and launches, such as a Python server compiled with pyinstaller. Never 사이드카. Provisional. |
| sideloading | English | none | Installing an app on an iPhone from outside the App Store with a tool such as SideStore or AltStore. Candidate: 사이드로드. Provisional. |
| SIEM | English | none | Security information and event management: a system that collects and analyzes security logs. Keep the abbreviation. Provisional. |
| signal | English | none | A reactive value that reruns only what read it when it changes, as in SolidJS. Candidate: 시그널. Provisional. |
| signed distance function | English | none | A function that returns the distance from a point to a shape's surface, negative inside. Never 부호 있는 거리 함수 alone. Provisional. |
| SIM slot | English | none | The socket that holds a SIM card. Candidate: SIM 슬롯. Provisional. |
| SIMD | English | none | Single instruction, multiple data: one instruction working on several values at once. Keep the abbreviation. Provisional. |
| SIMD lane | English | none | One of the value slots a SIMD instruction works on, matched to a warp lane on a GPU. Candidate: 레인. Provisional. |
| SIMT | English | none | Single instruction, multiple threads: the CUDA model in which the 32 threads of a warp run the same instruction but may branch separately. Keep the abbreviation. Provisional. |
| simulated annealing | English | none | A randomized search that sometimes accepts worse candidates early on to explore more. Candidate: 모의 담금질. Provisional. |
| single source of truth | English | none | One store treated as the authoritative copy of the data. Provisional. |
| sink | English | none | The searcher's output interface that receives matches and context lines, as in the Sink trait of grep-searcher. Candidate: 싱크. Provisional. |
| SIP | English | none | System Integrity Protection: the macOS protection that blocks changes to system locations even by root. Keep the abbreviation. Provisional. |
| SIP trunk | English | none | A connection that carries a company's or service's phone calls to the telephone network over SIP (Session Initiation Protocol, the standard for setting up voice calls over IP). Candidate: SIP 트렁크. Provisional. |
| skill | Korean | 스킬 | An agent skill. Write 스킬. Decided by the user. |
| skill atrophy | English | none | The author's term for losing a skill through disuse. Candidate: 기술 퇴화. Provisional. |
| skill score | English | none | A forecast's accuracy relative to a baseline such as Seasonal Naive, in percent, where higher is better. Candidate: 스킬 점수. Provisional. |
| sleep-time compute | English | none | Letta's term for consolidating memory while the agent is idle. Provisional. |
| SLH-DSA | English | none | The NIST post-quantum hash-based signature standard, formerly SPHINCS+. Keep the abbreviation. Provisional. |
| sliding scale | English | none | Dues or prices that the payer chooses within a range according to ability to pay. Candidate: 자율 금액제. Provisional. |
| SLO | English | none | Service level objective, a target for how reliably a service runs. Keep the abbreviation. Provisional. |
| slop | English | none | Low-effort generic AI-made output, here in UI and copy. Never 슬롭. Candidate: 저품질 생성물. Provisional. |
| slop creep | English | none | The source's own term for a codebase decaying through many individually reasonable changes. Never 슬롭 크립. Provisional. |
| slopfork | English | none | The source's own word for a fork made largely by AI agents, here of Rust's compiler. Never 슬롭포크. Provisional. |
| smart case | English | none | Ignoring case unless the pattern has an uppercase letter, the -S flag. Candidate: 스마트 케이스. Provisional. |
| smart routing | English | none | Amazon Bedrock's feature that picks a model per request by complexity. Candidate: 스마트 라우팅. Provisional. |
| smell | English | none | A recurring sign of poor quality in LLM-made output, as in code smell and UI smell. Candidate: 냄새. Provisional. |
| SMT | English | none | Surface-mount technology: placing components onto the surface of a PCB by machine. Keep the abbreviation. Provisional. |
| snapshot | Korean | 스냅샷 | A saved machine state that can be restored later without booting. Decided by the user. |
| sneakernet | English | none | Moving data by physically carrying storage media. Candidate: 스니커넷. Provisional. |
| SoC | English | none | System on a chip: one chip holding CPU, GPU and other parts. Keep the abbreviation. Provisional. |
| software factory | English | none | The source's own term for an automated setup in which agents build software. Candidate: 소프트웨어 공장. Provisional. |
| software singularity | English | none | Boris Cherny's name for the point at which software becomes faster to build than to plan. Candidate: 소프트웨어 특이점. Provisional. |
| solid block | English | none | A group of files that 7z compresses as one stream, which can be decoded only from its beginning. Candidate: 솔리드 블록. Provisional. |
| source separation | English | none | Splitting one recording into its parts, such as vocals and accompaniment. Candidate: 음원 분리. Provisional. |
| source-available | English | none | A license that publishes the source with restrictions, not OSI open source. Never 소스 공개 라이선스. Provisional. |
| sovereign agent | English | none | CNAS term for an agent outside human control that pursues open-ended, evolving survival. Never 주권 에이전트. Provisional. |
| space-qualified | English | none | Tested and built to survive launch and the space environment. Candidate: 우주 인증. Provisional. |
| sparse attention | English | none | Attention computed only over a selected subset of context blocks. Candidate: 희소 어텐션. Provisional. |
| spec debt | English | none | The accumulated cost of keeping specifications and code consistent; the source's own term 스펙 부채. Candidate: 스펙 부채. Provisional. |
| special purpose vehicle | English | none | A legal entity set up to hold assets or coordinate a deal; abbreviated SPV. Candidate: 특수 목적 법인. Provisional. |
| specification | English | none | A precise statement of what a program must do, here an executable grammar written in AnTT. Candidate: 명세. Provisional. |
| speculative decoding | English | none | Drafting several tokens cheaply and verifying them in one pass of the model. Candidate: 추측 디코딩. Provisional. |
| speculative design | English | none | A design practice that draws threads out of the future and makes them tangible enough to debate and test. Candidate: 사변 디자인. Provisional. |
| speculative JIT | English | none | A JIT that compiles code under assumptions drawn from profiling and falls back when they fail. Candidate: 추측 기반 JIT. Provisional. |
| speech enhancement | English | none | Reducing noise in recorded speech. Candidate: 음성 향상. Provisional. |
| speech-to-speech | English | none | A model that takes audio in and gives audio out with no separate speech-to-text step. Candidate: 음성 대 음성. Provisional. |
| speedrun | English | none | Racing to finish a task as fast as possible. Never 스피드런 alone in headings. Provisional. |
| SPF | English | none | Sender Policy Framework: a DNS record listing the servers allowed to send mail for a domain. Keep the abbreviation. Provisional. |
| spotting | English | none | The dancer's technique of fixing the gaze on one point while spinning. Provisional. |
| sprite sheet | English | none | One image that holds every animation frame of a game character in a grid. Candidate: 스프라이트 시트. Provisional. |
| sprite stacking | English | none | Faking a 3D object by drawing flat horizontal slices bottom to top, each lifted one pixel. Candidate: 스프라이트 스태킹. Provisional. |
| SQL injection | Korean | SQL 인젝션 | An attack that slips database commands into an input field or request. Decided by the user. |
| squatting | English | none | Taking a name only to sell it or to keep it from its rightful owner. Candidate: 선점. Provisional. |
| SSRF | English | none | Server-side request forgery: making a server send a request to an address the attacker chooses. Keep the abbreviation. Provisional. |
| stacked pull request | English | none | A chain of small pull requests in which each builds on the one before. Candidate: 쌓은 변경 제안. Provisional. |
| standby | English | none | A PostgreSQL server that follows the primary and can take over or serve reads. Candidate: 대기 서버. Provisional. |
| state explosion | English | none | The state space of even a small program growing so large that model checking becomes infeasible. Candidate: 상태 폭발. Provisional. |
| state file | English | none | Terraform's record that binds the written configuration to the live infrastructure. Keep the term. Provisional. |
| stateless | English | none | A server that keeps no request state, so any instance can serve any request. Candidate: 무상태. Provisional. |
| static analysis | English | none | Checking code without running it, as type checkers and linters do. Candidate: 정적 분석. Provisional. |
| static moat | English | none | A moat built once and left in place, such as a feature lead, a UI or platform lock-in. Candidate: 정적 해자. Provisional. |
| static recompilation | English | none | Translating a program's machine code into new source or binary code ahead of time so it runs natively elsewhere. Candidate: 정적 재컴파일. Provisional. |
| statusline | English | none | The strip at the bottom of a coding agent's terminal screen that shows session values. Candidate: 상태 줄. Provisional. |
| statutory damages | English | none | Damages set by law per infringed work, without proving actual loss. Candidate: 법정 손해배상. Provisional. |
| STE | English | none | Straight-Through Estimator, which replaces the derivative of rounding with the identity. Keep the abbreviation. Provisional. |
| steer | Korean | 조종하다 | Noun steering is 조종. Write the English alongside in headings and at first use. Decided by the user. |
| steganography | English | none | Hiding data inside a file's content itself, such as in pixel values, as opposed to a metadata field. Candidate: 스테가노그래피. Provisional. |
| stem | English | none | A separate audio file of one instrument group of a mix. Candidate: 스템. Provisional. |
| stewarding | English | none | Boris Cherny's term for fixing tests and builds and resolving review comments so that a pull request can land. Provisional. |
| sticky immix | English | none | A generational mode of MMTk's Immix collector that ZRuby uses and that lets objects move. Keep the name. Provisional. |
| stop trigger | English | none | A number a loop checks, such as open PR count or merge conflicts, that pauses the loop. Candidate: 정지 조건. Provisional. |
| storage bucket | English | none | The browser's unit of storage for an origin, which in the Web Locks spec also scopes the lock manager. Candidate: 저장소 버킷. Provisional. |
| stored procedure | English | none | A named routine kept inside a database that callers run instead of writing their own queries. Candidate: 저장 프로시저. Provisional. |
| Strangler Fig | English | none | Martin Fowler's pattern of replacing a system piece by piece behind a stable interface. Never 교살자 무화과. Provisional. |
| strict liability | English | none | Liability that applies regardless of the care taken. Candidate: 무과실 책임. Provisional. |
| structural function type | English | none | A function type defined by its parameter and return types, as opposed to a nominal single-method interface. Candidate: 구조적 함수 타입. Provisional. |
| structured clone | English | none | The browser algorithm that copies a value when it is posted between contexts. Candidate: 구조화된 복제. Provisional. |
| structured concurrency | English | none | A style in which concurrent tasks live inside a scope that waits for or cancels all of them before it ends. Candidate: 구조적 동시성. Provisional. |
| structured output | English | none | Model output forced into a fixed schema such as JSON so that code can read it. Candidate: 구조화된 출력. Provisional. |
| Style Anchor | English | none | Nano Banana Parallax's own term for the reference image that fixes the look of every generated layer. Provisional. |
| subagent | Korean | 서브에이전트 | Write 서브에이전트, with `(subagent)` alongside in headings and at first use. Decided by the user. |
| substitution cipher | English | none | A cipher that replaces each letter by one fixed symbol. Candidate: 치환 암호. Provisional. |
| successionism | English | none | The view that advanced AI may replace humans as their successor. Candidate: 계승주의. Provisional. |
| super intelligence | English | none | The U.S. government texts' term for frontier AI, abbreviated SI. Never 초지능 alone. Provisional. |
| super-resolution | English | none | Restoring detail in an image and enlarging it beyond its input size. Write super-resolution(초해상도) at first use. Candidate: 초해상도. Provisional. |
| superforecaster | English | none | A person with a proven record of accurate probability forecasts, as in the Forecasting Research Institute's panels. Candidate: 슈퍼 예측가. Provisional. |
| supervisor | English | none | The component that applies a coordination pattern and decides when the combined work is complete. Never translate to 감독자 or 슈퍼바이저. Decided by the user. |
| supply chain attack | English | none | An attack that compromises a package, tool or update that victims install. Candidate: 공급망 공격. Provisional. |
| surface | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| swarm | English | none | Many agents running together. Candidate: 에이전트 무리. Provisional. |
| SwiGLU | English | none | A gated linear unit whose gate uses the Swish activation; the common feed-forward layer in current LLMs. Keep the name. Provisional. |
| sycophancy | English | none | A model agreeing with or flattering the user against the facts. Candidate: 아첨. Provisional. |
| sync anchor | English | none | Eclectic's marker that pins a bar to a time in the film, so that tempo changes keep hit points in place. Candidate: 싱크 앵커. Provisional. |
| synthesis | Korean | 종합 | An orchestrator turning subagent results into one answer. Write the English alongside at first use. Provisional. |
| system card | English | none | An AI lab's published safety and capability report for one model release. Candidate: 시스템 카드. Provisional. |
| system of action | English | none | A product that sits above a headless system of record and owns the write path and the learning loop. Candidate: 실행 시스템. Provisional. |
| system of record | English | none | The system that holds the authoritative copy of a kind of data. Candidate: 기록 시스템. Provisional. |
| System One model | English | none | A small model that answers fixed-type questions with probabilities and generates no text, such as Jev and Laya. Never 시스템 원 모델. Provisional. |
| system prompt | English | none | The instructions a harness or provider places before the user's messages in every request. Candidate: 시스템 프롬프트. Provisional. |
| system webview | English | none | The web rendering component the operating system already provides, such as WebView2 on Windows and WKWebView on macOS. Candidate: 시스템 웹뷰. Provisional. |
| tactic | English | none | A program or command in a proof assistant that builds part of a proof. Candidate: 전술. Provisional. |
| tag | English | none | An immutable named reference to a committed snapshot, as in LambdaDB. Candidate: 태그. Provisional. |
| tag manager | English | none | A script container that lets marketing add tracking scripts to a site without code review. Never 태그 매니저. Candidate: 태그 관리자. Provisional. |
| taints and tolerations | English | none | Kubernetes rules that keep pods off certain nodes unless they tolerate the node's taint. Keep the form. Provisional. |
| tape-out | English | none | Handing a finished chip design to the fab for manufacturing. Candidate: 테이프아웃. Provisional. |
| tarpit | English | none | A service that answers attackers or crawlers very slowly to waste their time. Candidate: 타르핏. Provisional. |
| task graph | English | none | Work represented as nodes where some tasks block or conflict with others, as in Intent. Candidate: 작업 그래프. Provisional. |
| taste gate | English | none | A point where the human must judge a design or taste question. Candidate: 취향 판단 관문. Provisional. |
| TCC | English | none | Transparency, Consent and Control: the macOS privacy system that gates apps' access to protected data and folders. Keep the abbreviation. Provisional. |
| TDD | English | none | Test-driven development: writing the test before the code. Keep the abbreviation. Provisional. |
| TDRP | English | none | Transfer Dispute Resolution Policy: ICANN's process for disputes between registrars over a domain transfer. Keep the abbreviation. Provisional. |
| Tech Lead | English | none | The role responsible for a team's technical direction; abbreviated TL. Candidate: 테크 리드. Provisional. |
| technical debt | Korean | 기술 부채 | Cunningham's metaphor for rushed code. Write 기술 부채(technical debt) at first use in a document. Decided by the user. |
| TED-AI | English | none | Top-Expert-Dominating AI: an AI better than top human experts at virtually all tasks. Keep the abbreviation. Provisional. |
| TEDS | English | none | Tree-edit-distance-based similarity score for table structure, where 1 is perfect. Keep the abbreviation. Provisional. |
| telemetry | English | none | Status data a product reports about itself, or UI that imitates it. Candidate: 텔레메트리. Provisional. |
| temperature scaling | English | none | Calibrating a model by dividing its logits by one learned value. Candidate: 온도 스케일링. Provisional. |
| tenant isolation | English | none | Keeping each customer's data apart in a multi-customer service. Candidate: 테넌트 격리. Provisional. |
| terminal handover | English | none | Crush's mechanism that docks a real interactive terminal above the editor and passes the keyboard between the agent and the person. Candidate: 터미널 인계. Provisional. |
| terroir | English | none | The source's own word for how place and variety shape a flavor. Never 테루아르 alone. Provisional. |
| test pyramid | English | none | The guideline of many unit tests, fewer integration tests and few E2E tests. Candidate: 테스트 피라미드. Provisional. |
| tests-as-data | English | none | Vaccari's technique of keeping a test's inputs and expected outputs in text data files read by a small test runner, instead of in test code. Provisional. |
| text and data mining | English | none | Automated analysis of text and data at scale, including AI training; abbreviated TDM. Candidate: 텍스트·데이터 마이닝. Provisional. |
| Theory of Constraints | Korean | 제약 이론 | Goldratt's method of finding the one bottleneck that limits a system and reorganizing around it. Write 제약 이론(Theory of Constraints) at first use in a document. Decided by the user. |
| thick interface | English | none | An interface with many layers of translation between agent output and a human, as opposed to a thin interface that shows the agent's own text. Candidate: 두꺼운 인터페이스. Provisional. |
| thinking level | English | none | Google's setting for how much a Gemini model reasons before answering, from minimal to xhigh; see reasoning effort. Candidate: 사고 수준. Provisional. |
| thread | English | none | A unit of agent work with its own conversation: in Delta, one conversation among people and an agent in which code is changed and merged; in Claude Code Projects, a separate session that does one piece of work and reports to the coordinator. Candidate: 스레드. Provisional. |
| threat model | English | none | A statement of what a system protects, from whom, and which risks are accepted. Candidate: 위협 모델. Provisional. |
| time series foundation model | English | none | A pretrained model that forecasts new time series without task-specific training; abbreviated TSFM. Candidate: 시계열 파운데이션 모델. Provisional. |
| time to first token | English | none | The wait between sending a request and receiving the first output token; abbreviated TTFT. Candidate: 첫 토큰까지의 시간. Provisional. |
| timeline | English | none | Neon's unit for one database's history in storage. Candidate: 타임라인. Provisional. |
| tiny team | English | none | The source's own term for a company with more than $1M in revenue per employee. Candidate: 초소형 팀. Provisional. |
| token budget | English | none | The amount of AI model tokens a person or team may spend. Candidate: 토큰 예산. Provisional. |
| token factory | English | none | A facility that supplies AI computing resources (tokens) to creators, as in Beijing's development area. Candidate: 토큰 공장. Provisional. |
| tokenizer | English | none | The component that splits text into tokens for a language model. Candidate: 토크나이저. Provisional. |
| tokenless AI | English | none | Slack's name for Slackbot's flat per-person Enterprise+ pricing with no per-token or per-request charge; it describes the price, not the technology. Candidate: 토큰 없는 AI. Provisional. |
| tokenmaxxing | English | none | Pushing AI token consumption as the goal itself. Never 토큰맥싱. Provisional. |
| tokenpocalypse | English | none | The source's own term for the collapse of affordable token pricing. Provisional. |
| tool poisoning | English | none | A compromised or untrusted MCP server returning manipulated tool definitions or responses to steer the model. Candidate: 도구 오염. Provisional. |
| top-up | English | none | Adding prepaid credit to a subscription, manually or automatically. Candidate: 충전. Provisional. |
| topical authority | English | none | Authority on one subject rather than general fame, as in Garfield's citation index. Candidate: 주제 권위. Provisional. |
| topology | English | none | How the joints of a skeleton connect to each other, as in UniMate's topology-aware attention. Candidate: 토폴로지. Provisional. |
| torrent swarm | English | none | The set of peers that share one torrent, or the whole set of torrents of a project such as Anna's Archive; not the agent swarm. Candidate: 토렌트 스웜. Provisional. |
| torrenting | English | none | Downloading files over BitTorrent, which also uploads pieces to other peers. Candidate: 토렌트 내려받기. Provisional. |
| TPM | English | none | Trusted Platform Module, a hardware security chip. Provisional. |
| trace | English | none | A record of one request's path through services in observability. Candidate: 트레이스. Provisional. |
| tracker | English | none | A BitTorrent server that tells peers which other peers hold a torrent. Candidate: 트래커. Provisional. |
| trade blacklist | English | none | A list of companies that US export rules bar from receiving controlled goods, as CBS News calls it. Candidate: 무역 제한 명단. Provisional. |
| traffic buying | English | none | The Chinese short-drama trade term 投流: paying platforms to show ad clips that send viewers to a drama. Candidate: 투류(광고 집행). Provisional. |
| traffic mirroring | English | none | Copying live traffic to a second system without affecting clients. Candidate: 트래픽 미러링. Provisional. |
| trainable head | English | none | A small set of new layers trained after a frozen model to correct its answers. Candidate: 학습 가능한 헤드. Provisional. |
| trajectory | English | none | The full recorded sequence of a model's reasoning and actions in one run. Candidate: 궤적. Provisional. |
| transaction pooling | English | none | A pooling mode in which a client holds a backend connection only for the length of a transaction. Candidate: 트랜잭션 풀링. Provisional. |
| transcription | English | none | Copying symbols from a photo into a code or alphabet. Never 전사 alone, which also means a warrior and the biological process; write 옮겨 적기 with transcription alongside. Provisional. |
| transfer | English | none | A memory test of applying what was learned from past events to a new situation. Candidate: 전이. Provisional. |
| transferable object | English | none | An object, such as an ArrayBuffer, whose ownership moves to another context without copying. Candidate: 전송 가능 객체. Provisional. |
| triage | English | none | Sorting an alert by whether it is real and how urgent it is. Candidate: 분류. Provisional. |
| triage inbox | English | none | A podcast app inbox of new episodes from which the user adds chosen ones to a queue, as in Castro. Candidate: 분류 수신함. Provisional. |
| trigram | English | none | Three consecutive characters taken from a text, the index unit of pg_trgm. Candidate: 트라이그램. Provisional. |
| trilogue | English | none | An informal closed-door EU negotiation among Parliament, Council and Commission. Never 삼자 협의 alone. Candidate: 3자 협상. Provisional. |
| tripwire | English | none | A planted signal that raises an alarm when an attacker touches it. Candidate: 트립와이어. Provisional. |
| True Stem | English | none | Eclectic's mixing feature in which exported stems sum exactly to the master, with side-chain routing set up in one click. Keep the product feature name. Provisional. |
| trust cache | English | none | A list of code hashes that the kernel trusts without a fresh signature check. Candidate: 신뢰 캐시. Provisional. |
| trusted comment | English | none | Minisign's signed, human-readable text bound to a signature. Never 신뢰 주석. Provisional. |
| trusted computing base | English | none | The parts of a system that must be trusted to be correct because nothing else checks them; abbreviated TCB. Candidate: 신뢰 컴퓨팅 기반. Provisional. |
| trusted host | English | none | A Fortinet administrator setting that limits which source IPs may log in. Keep the product term. Provisional. |
| trustee | English | none | The court-appointed person who manages a bankrupt estate. Candidate: 관재인. Provisional. |
| TTFT | English | none | Time-to-first-token: how long a session waits between accepting work and producing its first response token. Keep the abbreviation. Provisional. |
| TTS | English | none | Text-to-speech. Keep the abbreviation. Provisional. |
| TUI | English | none | Text-based user interface drawn inside a terminal. Keep the abbreviation. Provisional. |
| tutor-marked assignment | English | none | A coursework assignment that a tutor marks; abbreviated TMA. Candidate: 튜터 채점 과제. Provisional. |
| tweet | Korean | 트윗 | A long tweet is still a 트윗. Write 스레드 only when the user says so. Decided by the user. |
| two-tower model | English | none | A retrieval model that encodes users or queries and items in two separate networks and compares the vectors. Candidate: 투 타워 모델. Provisional. |
| type stripping | English | none | Node.js running TypeScript by erasing type annotations at load time, with no transpile step. Candidate: 타입 스트리핑. Provisional. |
| UEFN | English | none | Unreal Editor for Fortnite: the editor for making Fortnite experiences, which Unreal Engine 6 is to merge with. Keep the abbreviation. Provisional. |
| uncensored model | English | none | A model whose refusals were removed by someone other than its maker; the original is the maker's own release. Candidate: 검열 해제 모델. Provisional. |
| undefined behavior | English | none | Behavior that a language leaves unspecified, so that the program may do anything. Candidate: 미정의 동작. Provisional. |
| under-delivery | English | none | An agent handing back less than the user asked for, as counted in Cognition's Neon and Opus comparison. Candidate: 미달 납품. Provisional. |
| unified log | English | none | macOS's system-wide logging store that records kernel and process messages. Candidate: 통합 로그. Provisional. |
| unified memory | English | none | A memory design in which the CPU and GPU share one pool, as in game consoles. Candidate: 통합 메모리. Provisional. |
| unit test | English | none | An automated test of a small piece of code such as one class or method. Candidate: 단위 테스트. Provisional. |
| unknown unknowns | English | none | Problems nobody has defined an alert or check for, so nothing detects them. Provisional. |
| unlinked mention | English | none | A mention of a brand on another site without a link. Candidate: 링크 없는 언급. Provisional. |
| unprivileged access | English | none | CNAS term for an agent that can only prompt a model. Candidate: 낮은 권한 접근. Provisional. |
| unread count | English | none | The number of unread items a feed reader shows beside each blog or folder. Candidate: 읽지 않은 글 수. Provisional. |
| Unreal MCP | English | none | The experimental MCP server of Unreal Engine 5.9 that lets an AI agent drive the editor. Keep the name. Provisional. |
| uplift | English | none | How much faster work or progress goes with AI than without it, as in labor uplift. Candidate: 가속 효과. Provisional. |
| upscaling | Korean | 화질 개선 (images); 업스케일링 (servers and infrastructure) | For an image, raising its resolution and detail: write 화질 개선. For servers and other infrastructure, moving to larger resources: write 업스케일링. Decided by the user. |
| urban mine | English | none | Metal already in use in buildings, grids and equipment. Candidate: 도시 광산. Provisional. |
| URL fragment | English | none | The part of a link after `#`, which browsers never send to the server. Candidate: URL 조각. Provisional. |
| usage credit | English | none | Claude's separately billed credit for usage beyond plan limits or for models a plan does not include. Candidate: 사용 크레딧. Provisional. |
| usage pool | English | none | The allowance of usage a plan includes, shared across Grok products and refreshed weekly. Candidate: 사용량 풀. Provisional. |
| user journey | English | none | The sequence of steps a user takes to reach a goal, the unit of CodeRabbit Verify's saved tests; gloss in Korean at first use. Candidate: 사용자 여정. Provisional. |
| username | English | none | A unique public @name tied to one account, as on Claude profiles. Candidate: 사용자 이름. Provisional. |
| VAD | English | none | Voice activity detection: deciding whether audio contains speech. Keep the abbreviation. Provisional. |
| Vaults | English | none | Claude Managed Agents' feature that adds secrets at the network boundary so agents only handle placeholders. Keep the product feature name. Candidate: 볼트. Provisional. |
| verification loop | English | none | A setup in which an agent can run and measure its own work, with real data, simulators and benchmarks, until a goal is met. Candidate: 검증 루프. Provisional. |
| verification ritual | English | none | A fixed prompt instruction to check work again, such as "double-check your work". Candidate: 검증 의식. Provisional. |
| verified account | Korean | 인증된 계정(verified account) | A Claude Ultra account that Anthropic has checked automatically from account and payment history, which removes the five-hour limit. Write the English alongside at first use. Decided by the user. |
| Verse | English | none | Epic's programming language for UEFN and Unreal Engine 6 gameplay logic. Keep the name. Provisional. |
| vertical | English | none | A single industry such as finance, law or healthcare; a vertical app serves one industry. Candidate: 버티컬. Provisional. |
| vibe coding | English | none | Coding by prompting an AI model and accepting its output without reading the code, Karpathy's term. Never 분위기 코딩. Candidate: 바이브 코딩. Provisional. |
| vibe game development | English | none | Making games mostly by prompting an AI model. Candidate: 바이브 게임 개발. Provisional. |
| view | English | none | In GPUI, an entity whose type implements Render and draws an element tree. Candidate: 뷰. Provisional. |
| virtual DOM | English | none | An in-memory tree that a web framework diffs to update the real DOM. Candidate: 가상 DOM. Provisional. |
| virtual model | English | none | A named model entry in Radius that admins can point at different real models behind the scenes. Candidate: 가상 모델. Provisional. |
| virtual screen | English | none | Ranking many candidate drugs or genes by computer prediction before lab tests. Never 가상 스크린. Provisional. |
| vision-language model | English | none | A model that takes images and text and answers in text; abbreviated VLM. Candidate: 비전-언어 모델. Provisional. |
| VLA | English | none | Vision-language-action model, a robot policy that maps images and instructions to actions. Keep the abbreviation. Provisional. |
| VMM | English | none | Virtual machine monitor: the user-space part of a hypervisor that emulates devices and runs the guest. Keep the abbreviation. Provisional. |
| voice assignment | English | none | Eclectic's step that splits a polyphonic MIDI sketch into voices and assigns each voice to one or more instruments. Candidate: 보이스 할당. Provisional. |
| vouch | English | none | A trusted member vouching for a newcomer so that the newcomer may open pull requests, as in ZRuby and Ghostty. Candidate: 보증. Provisional. |
| voxel | Korean | 복셀(voxel) | One cell of a regular 3D grid. Write 복셀(voxel) at first use in a document. Decided by the user. |
| VRAM | English | none | The memory on a graphics card, which limits the size of model it can run. Keep the abbreviation. Provisional. |
| VST | English | none | Steinberg's plugin format for instruments and effects, as in VST3. Keep the abbreviation. Provisional. |
| vulnerability marketing | English | none | The source's own term for publicizing a found vulnerability through media. Candidate: 취약점 마케팅. Provisional. |
| WAF | English | none | Web application firewall. Keep the abbreviation. Provisional. |
| waiting promise | English | none | The promise that the callback returns, explicitly or through an async function, and whose settling releases the lock. Keep the spec term. Provisional. |
| waitlist | English | none | People who asked to be told when a closed product or membership opens. Candidate: 대기자 명단. Provisional. |
| walled garden | English | none | A closed platform whose content needs an account to view and cannot be reached from outside. Candidate: 폐쇄형 플랫폼. Provisional. |
| wallet | English | none | Orchestral Tools' balance of prepaid render credits for Berlin Contextual Orchestra. Candidate: 지갑. Provisional. |
| Walsh transform | Korean | 월시 변환(Walsh transform) | A transform that applies the same 2 by 2 butterfly along each axis of a hypercube. Write the English alongside at first use. Decided by the user. |
| warm standby | English | none | Never transliterate to `웜 스탠바이`. Kept in English like failover. |
| warp | English | none | A group of 32 GPU threads that execute the same instruction together on NVIDIA GPUs. Candidate: 워프. Provisional. |
| warrant canary | English | none | A regularly updated statement that a provider has received no secret government order; if it stops updating, the order may have arrived. Candidate: 워런트 카나리. Provisional. |
| WASI | English | none | WebAssembly System Interface: the standard host interfaces that let WebAssembly modules reach files, network and clocks outside the browser. Keep the abbreviation. Provisional. |
| WasmGC | English | none | The WebAssembly garbage-collection feature that lets managed languages use the host collector. Keep the form. Provisional. |
| watermark | English | none | A signal embedded in generated text, image or audio so that its origin can be detected later. Candidate: 워터마크. Provisional. |
| weak fairness | English | none | The assumption that a thread that can always run is eventually scheduled. Candidate: 약한 공정성. Provisional. |
| weak signal | English | none | A small observation, such as a prototype or an announcement, that hints at a trend not yet named. Candidate: 약한 신호. Provisional. |
| web of trust | English | none | A decentralized way to confirm identities in which people sign the keys of those they know, so that trust extends to friends of friends; first described by Phil Zimmermann for PGP. Candidate: 신뢰망. Provisional. |
| web push | English | none | Browser notifications delivered through a push service. Candidate: 웹 푸시. Provisional. |
| web shell | English | none | A small script planted on a web server that gives an attacker remote control. Candidate: 웹 셸. Provisional. |
| Web Worker | English | none | The browser API that runs a script in a background thread; the running instance may be called 워커 in prose. Keep Web Worker in English for the API. Provisional. |
| webhook | English | none | An HTTPS callback that a service sends to the customer's server when an event happens. Candidate: 웹훅. Provisional. |
| WebPKI | English | none | The certificate system browsers use to check a site's identity. Never 웹 PKI. Provisional. |
| WebSeed | English | none | An HTTP server that BitTorrent clients download pieces from, as in OpenFace. Keep the name. Provisional. |
| WebSocket | English | none | A protocol that keeps one two-way connection open between a browser and a server. Keep the form. Provisional. |
| webview | English | none | The operating system's embeddable web page view. Candidate: 웹뷰. Provisional. |
| WebView2 | English | none | Microsoft's embeddable Edge-based web control that hosts web content inside a Windows app. Keep the product name. Provisional. |
| wedge | English | none | The first workflow a startup lands in before it expands. Candidate: 쐐기 워크플로. Provisional. |
| weight token | English | none | The source's own term for a run of 256 weights from one neuron, the unit Theta reads and writes. Never 가중치 토큰 alone. Provisional. |
| WGPU | English | none | The WebGPU graphics API; here Dawn, Chrome's implementation, that Electrobun can bundle to draw native GPU windows. Keep the abbreviation. Provisional. |
| wide event | English | none | A single structured log event that carries many fields about one request. Provisional. |
| Wiener's attack | English | none | An attack on RSA keys with a small private exponent. Provisional. |
| Windows App SDK | English | none | The Microsoft SDK that carries WinUI and other modern Windows app APIs. Keep the product name. Provisional. |
| WinUI | English | none | Microsoft's native UI framework for Windows apps, shipped with the Windows App SDK. Keep the product name. Provisional. |
| wireframe | Korean | 와이어프레임(wireframe) | A view that draws only the edges of a 3D mesh or a screen layout. Write 와이어프레임(wireframe) at first use in a document. Decided by the user. |
| wishlist | English | none | Steam's list of games a user wants to follow or buy, counted before release as a sign of interest; Steam's Korean store says 찜 목록. Candidate: 위시리스트. Provisional. |
| witness worker | English | none | An OpenFace worker that hashes upstream files, checks their SHA-256 and signs the canonical torrent. Candidate: 증인 워커. Provisional. |
| word error rate | English | none | Share of words a speech model gets wrong; abbreviated WER. Candidate: 단어 오류율. Provisional. |
| work in progress | English | none | The amount of started but unfinished work, abbreviated WIP (the Kanban sense). Write WIP(work in progress) at first use in a document, then WIP; never 진행 중인 작업 for this sense. Plain "a task in progress" is not this term. Decided by the user. |
| work item | English | none | Jira's current name for an issue: a task, bug or story that a ticket tracks. Candidate: 작업 항목. Provisional. |
| work stealing | English | none | A scheduling scheme in which an idle thread takes tasks from another thread's queue. Candidate: 작업 훔치기. Provisional. |
| worker | English | none | In Orca bots, a Claude Code or Codex session that a bot starts in its own git worktree to do code work. Candidate: 워커. Provisional. |
| working style | English | none | How a model works with a person, such as staying in scope and reporting progress, as opposed to raw coding ability. Candidate: 일하는 방식. Provisional. |
| workload identity | English | none | A short-lived certificate that identifies an agent or server wherever it runs. Candidate: 워크로드 아이덴티티. Provisional. |
| worktree | Korean | 워크트리 | git worktree. Write 워크트리 as a common noun in prose. Decided by the user. |
| World Action Model | English | none | A robot policy that predicts future actions jointly with future video; abbreviated WAM. Candidate: 세계 행동 모델. Provisional. |
| world model | English | none | A model trained to represent the 3D physical world, pitched as needed for robots. Candidate: 세계 모델. Provisional. |
| write barrier | English | none | Code run on every reference store so that a moving or generational collector learns about the change. Candidate: 쓰기 장벽. Provisional. |
| write path | English | none | The point where work is authored in a product, so that the vendor captures outputs and outcomes. Candidate: 쓰기 경로. Provisional. |
| write-ahead log | English | none | A file of change records from which tables can be rebuilt after a crash; abbreviated WAL. Candidate: 선행 기록 로그. Provisional. |
| xhard | English | none | The Requesty Coding Benchmark's second-highest difficulty tier, above hard; xtreme is the top tier. Keep the source's labels. Provisional. |
| XPC | English | none | Apple's inter-process communication mechanism for services such as siriactionsd. Keep the abbreviation. Provisional. |
| zero data retention | English | none | A policy under which an AI provider keeps none of the data sent to it; abbreviated ZDR. Provisional. |
| Zero Data Retention | English | none | Anthropic's data-handling status in which prompts and outputs are not stored after the request; abbreviated ZDR. Candidate: 데이터 무보관. Provisional. |
| zero trust | English | none | A security model that trusts no user or device by default and limits each one's access. Candidate: 제로 트러스트. Provisional. |
| zero-copy cloning | English | none | Creating a copy of data without physically copying it, so it shares storage with its source. Candidate: 제로 카피 복제. Provisional. |
| zero-day | English | none | A vulnerability that is exploitable before the vendor has issued a patch. Never 제로데이 alone in headings. Candidate: 제로데이. Provisional. |
| zero-knowledge | English | none | A service design in which the server cannot read the data it stores. Candidate: 영지식. Provisional. |
| zero-shot | English | none | Using a pretrained model on a task or data it was not trained or fine-tuned on. Keep the form. Provisional. |
| ZIRP | English | none | Zero interest rate policy, the low-rate era of 2010 to 2021 whose cheap capital funded many SaaS unicorns. Keep the abbreviation. Provisional. |
