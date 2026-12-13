---
paths:
  - "**/*.md"
---

# Glossary Is The Single Place For Term Decisions (ABSOLUTE PRIORITY — NO EXCEPTIONS)

**Every decision about a term is a row in `_agent/rules/glossary.md`: whether it
stays in English, which Korean form it takes, and which renderings are rejected.
Look every term up there before writing, and put every doubt there.**

Root cause of a repeated failure: word decisions were scattered across this
file, several rule files and chat messages, so each new task rediscovered
them, and the same corrections had to be made again.

- Before writing any document, heading, table cell, footnote or Korean chat
  message, look up every technical term and product vocabulary in the glossary. A listed row is binding.
- A Korean form that carries bilingual notation (`한국어(English)` at first use)
  keeps it in every document; the rule is `Bilingual Notation (병기)` in the
  glossary. Never drop it and always add it where it is missing.
- Any doubt, however small, becomes a row, in the same task and without asking:
  an unsettled English-or-Korean choice, a Korean word that could be read
  another way, a clipped or coined word, a
  term the user corrected or rejected. When unsure whether it is doubtful, it
  is doubtful.
- A term the user names, corrects or rejects is recorded at once as decided by
  the user and stays final for every later document. A word the agent decided
  by itself is marked provisional and is named in the final report.
- Term decisions never live in other rule files. When a rule needs the form of
  a specific term, put it in the glossary and leave the rule with the behavior
  and a pointer. Proper nouns, banned vocabulary, figures of speech and
  connectives are not terms and stay in their rule files.
- Applying a term decision is not finished at the word. After replacing a term
  in a document, rejoin and re-break every sentence whose line widths changed
  (80 display columns, Hangul = 2, never bytes), then run the layout check.
  See `Line Breaks in Body Text` in `_agent/guides/writing/markdown-format.md`.
- The memory system stays forbidden. The glossary, not memory, is where term
  decisions persist.

## Shared File: Edit One Row At A Time

Several sessions and people edit the glossary at the same time. A session
that writes the whole file from a copy it read earlier erases every row
others added since, and once put four rows above the table header.

- Never rewrite or regenerate the whole glossary, and never write it from a
  copy read earlier in the task. Change only the rows the task needs.
- Add or replace a row with
  `python3 _agent/scripts/glossary.py set "| term | Form | Korean | Note |"`.
  It re-reads the file under a lock, puts the row in ABC order and runs the
  check.
- After any change, `python3 _agent/scripts/glossary.py check` must print
  `glossary OK`. It fails a row outside the table, a malformed row, a
  duplicate, a row out of order, and a row of the last commit that is now
  missing. A project hook runs it after every file edit of the glossary.
- A row that disappeared without a user decision is restored, never
  accepted. Removing a row on purpose takes the user's word, and is checked
  with `check --allow-removed "<term>"`.
- Rows another session added are kept, even when the agent did not expect
  them.

The Term column holds English terms only; a rejected Korean rendering is
recorded under the English term it renders. Rules about style, vocabulary and
figures of speech are not terms and stay in the rule files.
The usage rules, the form values and the table are in the glossary itself.
