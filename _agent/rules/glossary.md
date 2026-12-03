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
| action | English | none | Keep `action`. Never 업무, and never 행동 as a replacement. Decided by the user. |
| active-active | Korean | 액티브-액티브 | The Korean transliteration is allowed. Decided by the user. |
| agent teams | Korean | 에이전트 팀 | Anthropic's coordination pattern of persistent workers claiming tasks from a shared queue. Write the English alongside in headings and at first use. Provisional. |
| AI factory | English | none | The source's own term for an automated workflow that chains agents to build software. Never 에이전트 공장. Provisional. |
| alignment | English | none | Making an AI model act according to intended goals and norms. Never use 정렬 alone, which also means sorting. Candidate: 정렬. Provisional. |
| attribution | English | none | Assigning credit for a conversion to an ad or channel. Never 어트리뷰션. Decided by the user. |
| backdrop | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| bitter lesson | English | none | Sutton's observation that general methods with more compute beat built-in human knowledge. Never 쓰라린 교훈 in documents. Provisional. |
| blend shape | English | none | A stored mesh deformation target blended by weight. Never 블렌드 셰이프. Provisional. |
| bootstrap | English | none | Seeding a client SDK with values computed elsewhere, usually by a server SDK. Never 부트스트랩. Provisional. |
| circuit breaker | English | none | A budget or limit that stops a runaway loop. Provisional. |
| citizen science | English | none | Public participation in research. Candidate: 시민과학. Provisional. |
| clean-room | English | none | A reimplementation procedure that separates people who saw the original from people who implement. Provisional. |
| client | Korean | 클라이언트 | Write 클라이언트. Keep it apart from `customer` (고객) when both appear. Decided by the user. |
| coding agent | English | none | An agent that writes and edits code. Candidate: 코딩 에이전트. Provisional. |
| cold switch | English | none | Switching to a longer cache lifetime after the first miss. Never 콜드 전환. Provisional. |
| compaction | English | none | Summarizing old context in an agent. Never 압축 alone, which collides with data compression. Provisional. |
| context layer | English | none | Atlan's term for a governed layer that holds shared business definitions for agents. Provisional. |
| coordination tax | Korean | 조율 비용(coordination tax) | The overhead each interaction between agents adds. Write the English alongside at first use. Provisional. |
| crowd augmentation | English | none | The paper's own term for AI agents trained on player contributions that extend a citizen science platform. Never 군중 증강. Provisional. |
| cryptographic agility | English | none | The ability to replace cryptographic algorithms without redesigning a system. Never 암호 민첩성 alone. Provisional. |
| design | Korean | 디자인 | Write 디자인 by default. By context, 설계 or 기획 is also allowed. Decided by the user. |
| early access | English | none | A feature status that is not generally available. Never 얼리 액세스. Provisional. |
| embedded analytics | English | none | Analytics placed inside a customer-facing product. Never 임베디드 애널리틱스. Decided by the user. |
| emergence | English | none | Behavior that arises from many simple interacting parts. Candidate: 창발. Provisional. |
| evil maid | English | none | Attack by someone with brief physical access to an unattended device. Never 이블 메이드. Provisional. |
| failover | English | none | Never transliterate to `페일오버`. Decided by the user. |
| fork-join | English | none | Parallel pattern: split a task, run the parts in parallel, join the results. Keep the hyphenated English form. Provisional. |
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
| inflammatory bowel disease | English | none | Crohn's disease and ulcerative colitis; abbreviated IBD. Keep it apart from irritable bowel syndrome (IBS). Candidate: 염증성 장질환. Provisional. |
| kill switch | English | none | A rule that turns a feature off at once. Never 킬 스위치. Provisional. |
| layer | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| maintenance mode | English | none | A product kept running with little new development. Never 유지보수 모드. Provisional. |
| material | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| merge | Korean | 병합 | Joining Git branches. The whole stage of gathering piece results is 합치기(combine), never 합치기(merge). Provisional. |
| message bus | English | none | Coordination pattern in which agents publish and subscribe to events through a router. Provisional. |
| microbiome | English | none | The microbes of a body site and their genes. Candidate: 마이크로바이옴. Provisional. |
| micromanagement | English | none | Reading and checking every output instead of delegating. Candidate: 세세한 통제. Provisional. |
| mixture-of-experts | English | none | Model architecture that routes each token to a few experts. Never 혼합 전문가. Provisional. |
| multi-agent | Korean | 멀티 에이전트 | Write 멀티 에이전트. Provisional. |
| orchestrator | Korean | 오케스트레이터 | The agent that plans, delegates and synthesizes. Provisional. |
| orchestrator-subagent | Korean | 오케스트레이터-서브에이전트 | Anthropic's coordination pattern in which a lead agent delegates bounded subtasks to subagents and synthesizes the results. Write 오케스트레이터-서브에이전트, with the English alongside in headings and at first use. Decided by the user. |
| orchestrator-workers | English | none | Anthropic's workflow in which a central model splits a task at runtime and delegates to workers. Provisional. |
| parity | Korean | 동작 일치(parity) | Match of behavior with a reference implementation. Write the English alongside. Provisional. |
| peer-to-peer | English | none | Coordination pattern in which agents talk to each other directly without a central dispatcher. Provisional. |
| Platonic space | English | none | Michael Levin's term for a nonphysical realm of patterns. Candidate: 플라톤적 공간. Provisional. |
| retopology | English | none | Rebuilding a mesh with clean quad topology. Never 리토폴로지. Provisional. |
| reverse engineering | Korean | 역공학(reverse engineering) | Write the English alongside. Provisional. |
| Rubber Ducky | English | none | USB device attack that impersonates a keyboard. Never 러버 덕키. Provisional. |
| sample | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| saveable moment | Korean | 구할 수 있는 순간(saveable moment) | The author's own term. Write the English alongside at first use and in headings. Provisional. |
| scatter-gather | English | none | Pattern that sends work to several units in parallel and gathers the replies. Never transliterate. Provisional. |
| sculpting | English | none | Shaping a 3D model with brushes. Never 스컬프팅. Provisional. |
| semantic layer | English | none | A layer that defines tables and columns as shared business meaning. Never 시맨틱 레이어. Decided by the user. |
| semantic model | English | none | Power BI term for the modeled tables and measures. Never 시맨틱 모델. Provisional. |
| shader | Korean | 셰이더 | Write 셰이더, never 쉐이더. Decided by the user. |
| shared state | English | none | Coordination pattern in which agents coordinate through a persistent store they all read and write. Provisional. |
| shim | English | none | A thin compatibility piece of code, as in a C shim. Decided by the user. |
| skill | Korean | 스킬 | An agent skill. Write 스킬. Decided by the user. |
| steer | Korean | 조종하다 | Noun steering is 조종. Write the English alongside in headings and at first use. Decided by the user. |
| subagent | Korean | 서브에이전트 | Write 서브에이전트, with `(subagent)` alongside in headings and at first use. Decided by the user. |
| supervisor | English | none | The component that applies a coordination pattern and decides when the combined work is complete. Never translate to 감독자 or 슈퍼바이저. Decided by the user. |
| surface | English | none | Design and platform vocabulary. Never a coined Korean noun. |
| swarm | English | none | Many agents running together. Candidate: 에이전트 무리. Provisional. |
| synthesis | Korean | 종합 | An orchestrator turning subagent results into one answer. Write the English alongside at first use. Provisional. |
| tweet | Korean | 트윗 | A long tweet is still a 트윗. Write 스레드 only when the user says so. Decided by the user. |
| warm standby | English | none | Never transliterate to `웜 스탠바이`. Kept in English like failover. |
| worker | Korean | 워커 | An agent that a supervisor or orchestrator assigns subtasks to. Provisional. |
| worktree | Korean | 워크트리 | git worktree. Write 워크트리 as a common noun in prose. Decided by the user. |
