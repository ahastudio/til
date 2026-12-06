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

The Term column holds English terms only; a rejected Korean rendering is
recorded under the English term it renders. Rules about style, vocabulary and
figures of speech are not terms and stay in the rule files.
The usage rules, the form values and the table are in the glossary itself.
