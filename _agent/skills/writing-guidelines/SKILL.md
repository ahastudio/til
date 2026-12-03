---
name: writing-guidelines
description: Writing rules for this repository's Korean prose and markdown documents, covering natural Korean and translation, forbidden vocabulary and metaphors, English terms, headings, tables, footnotes, line breaks, source footnotes, Twitter naming and terminology. Use before writing or editing any .md file, before translating or summarizing an English source, and before sending a Korean chat message that explains technical content.
---

# Writing Guidelines

Every rule in the reference files is authoritative and has no exception.
Read each reference file whose topic the task touches before writing, and
run its mandatory check before finishing.

## Which file to read

- Every term decision (English or Korean form, rejected renderings, name spellings):
  `_agent/rules/glossary.md`. Look every term up there before writing and add
  a row for any doubt, in the same task.
- Any Korean prose, including a chat message: `_agent/guides/writing/korean-translation.md`
  and `_agent/guides/writing/korean-clarity.md`
- Any `.md` file written or edited: `_agent/guides/writing/markdown-format.md`
- A document that reports what outside pages say, or one built from a social
  post: `_agent/guides/writing/source-footnotes.md`
- A mention of Twitter or a tweet, or an analytical document:
  `_agent/guides/writing/twitter-and-argument.md`

## What each file covers

- `_agent/guides/writing/korean-translation.md`: no literal translation, collocation, never translating names, commands or code, never
  force an English term into Korean, translation is understanding first,
  explanatory footnotes for ambiguous terms
- `_agent/guides/writing/korean-clarity.md`: every sentence must make sense, the banned verb
  stem `박-`, forbidden figurative metaphors, English alongside any ambiguous
  Korean word, standard full terminology
- `_agent/guides/writing/markdown-format.md`: headings instead of bold, lists versus prose
  (judge each list; never bullets in 인사이트, 비평, 분석; never flatten a short
  parallel list), heading and footnote spacing, one table row is one record, table alignment, inline code,
  fenced code languages, note document structure, line breaks in body text
- `_agent/guides/writing/source-footnotes.md`: titled footnotes per sentence for outside
  pages, the analyzed source never takes a footnote, social posts as a
  starting point
- `_agent/guides/writing/twitter-and-argument.md`: the check for a stray X (the naming
  forms are glossary rows), separating fact, inference and judgment
