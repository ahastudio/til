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
   term, never a list and never alternatives; each term gets its own row. Run
   `python3 .claude/skills/analyze-article/scripts/align_tables.py _agent/rules/glossary.md`
   after editing so the columns stay aligned.

## Forms

- `English`: the term stays in English in Korean text. No Hangul coinage and
  no transliteration unless the Korean column allows it.
- `Korean`: the Korean form in the Korean column is used.
- `Forbidden`: the word must not be used in this sense. The Korean column gives
  the plain wording to write instead. A gloss in parentheses never excuses a
  forbidden word.

Where a Korean word could be read more than one way, the English goes next to
it in parentheses, in every heading, table label and section a reader may
enter on its own. A term with a footnote-worthy sense (the rendering would
mislead) also gets an explanatory footnote in Korean prose that carries no URL.

## Terms

| Term                | Form    | Korean equivalent                  | Note                                                                                                            |
| ------------------- | ------- | ---------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| action              | English | none                               | Keep `action`. Never 업무, and never 행동 as a replacement. Decided by the user.                                |
| active-active       | Korean  | 액티브-액티브                      | The Korean transliteration is allowed. Decided by the user.                                                     |
| backdrop            | English | none                               | Design and platform vocabulary. Never a coined Korean noun.                                                     |
| clean-room          | English | none                               | A reimplementation procedure that separates people who saw the original from people who implement. Provisional. |
| client              | Korean  | 클라이언트                         | Write 클라이언트. Keep it apart from `customer` (고객) when both appear. Decided by the user.                   |
| compaction          | English | none                               | Summarizing old context in an agent. Never 압축 alone, which collides with data compression. Provisional.       |
| design              | Korean  | 디자인                             | Write 디자인 by default. By context, 설계 or 기획 is also allowed. Decided by the user.                         |
| failover            | English | none                               | Never transliterate to `페일오버`. Decided by the user.                                                         |
| harness             | Korean  | 하네스                             | Write 하네스, with `(harness)` alongside in headings and at first use. Decided by the user.                     |
| heartbeat           | English | none                               | The periodic wake-up trigger of an agent. Provisional.                                                          |
| layer               | English | none                               | Design and platform vocabulary. Never a coined Korean noun.                                                     |
| material            | English | none                               | Design and platform vocabulary. Never a coined Korean noun.                                                     |
| parity              | Korean  | 동작 일치(parity)                  | Match of behavior with a reference implementation. Write the English alongside. Provisional.                    |
| reverse engineering | Korean  | 역공학(reverse engineering)        | Write the English alongside. Provisional.                                                                       |
| sample              | English | none                               | Design and platform vocabulary. Never a coined Korean noun.                                                     |
| saveable moment     | Korean  | 구할 수 있는 순간(saveable moment) | The author's own term. Write the English alongside at first use and in headings. Provisional.                   |
| shader              | Korean  | 셰이더                             | Write 셰이더, never 쉐이더. Decided by the user.                                                                |
| shim                | English | none                               | A thin compatibility piece of code, as in a C shim. Decided by the user.                                        |
| skill               | Korean  | 스킬                               | An agent skill. Write 스킬. Decided by the user.                                                                |
| steer               | Korean  | 조종하다                           | Noun steering is 조종. Write the English alongside in headings and at first use. Decided by the user.           |
| subagent            | Korean  | 서브에이전트                       | Write 서브에이전트, with `(subagent)` alongside in headings and at first use. Decided by the user.              |
| surface             | English | none                               | Design and platform vocabulary. Never a coined Korean noun.                                                     |
| tweet               | Korean  | 트윗                               | A long tweet is still a 트윗. Write 스레드 only when the user says so. Decided by the user.                     |
| warm standby        | English | none                               | Never transliterate to `웜 스탠바이`. Kept in English like failover.                                            |
