---
paths:
  - "**/*.md"
---

# Document Titles (ABSOLUTE PRIORITY — NO EXCEPTIONS)

**The H1 of a TIL document is a name, never a sentence: a noun phrase or proper
name, one clause, at most 50 display columns (a Hangul syllable counts as 2).
It says what the document is about and carries no claim, verdict or insight.**

Root cause of a repeated failure: titles were written as one-line theses to
show understanding, in an analyst's clever voice. The user finds that pose
repellent. The title names the subject; the thinking belongs in the body.

- Forbidden: a title that ends in a verb or an ending such as `~다`, `~이다`,
  `~한다`, a question, a title that ends in a particle (`~를`, `~에게`), a
  connective or second clause (`~고`, `~지만`, `~며`, `~면서`, a comma list), a
  critique or caveat (`근거는 …`, `자사 보고`), stacked numbers, wit, metaphor,
  slogans, and anything a reader could agree or disagree with.
- Before saving, read the H1 aloud. If it works as a sentence, rewrite it as a
  name (`Solid 2.0 정식 출시`, `Apple 서비스 장애`, `SaaS 바이럴 루프 사례`).
- Tone is respectful and plain, in titles and in the whole document: no
  contempt, dismissal, sarcasm, scolding, commands to the reader or the author,
  and no know-it-all voice. Criticize the claim and its evidence, never the
  person. Write as if the author would read it.
- The H1 does not have to be Korean. Never force a stiff translation.
- Critique goes in `## 비평`, numbers in the body, never in the H1.
- A bare `<URL>` line that has only a domain ends with `/` (`<https://www.google.com/>`); an address with a path takes no added slash. The gate fails the missing slash.
- The format gate (`check_format.py`) fails the mechanical forms. A passing
  gate does not prove the title is a name, so the read-aloud check is still
  required. A document is not finished until it passes both.
- The format gate applies only to documents written through the
  `analyze-article` skill. A document written any other way (a comparison
  note, a rewrite of an existing note, a document the user asked for directly)
  is not run through the gate, and a failing gate on such a document is not a
  defect. The read-aloud title check still applies to every document.
- When a title is corrected, retitle every document written in the same
  session in the same pass.
