---
paths:
  - "**/*.md"
  - "**/*.json"
  - "**/*.py"
  - "**/*.sh"
  - "**/*.yaml"
  - "**/*.yml"
  - "**/*.toml"
---

# Every Text File Ends With A Newline (ABSOLUTE PRIORITY — NO EXCEPTIONS)

**Every text file you create or edit MUST end with exactly one newline
character. Not zero, not two. This is checked on every file, every time,
with no exception for size, type, or how routine the edit was.**

A file that stops at its last character is broken: it shows up as a
changed last line in every later diff, it breaks tools that read line by
line, and it repeats unless it is checked each time. Writing the content
correctly is not enough; the ending is part of the content.

## What counts

- Every text file: Markdown, JSON, YAML, TOML, source code, shell and
  other scripts, configuration, data files, logs, and generated output you
  write to disk. If a person could open it in a text editor, it counts.
- Files you write directly, files a script or formatter rewrites for you,
  files produced by a data dump or a template, and files changed by a
  search-and-replace all count.
- Temporary and scratch files count when they are kept or read by anything
  else. Only throwaway files that nothing reads are exempt.

## Why it keeps failing

- Programs that serialize data (JSON dumps, string joins, templates)
  commonly leave the final newline off. Never assume the writer added it.
- Programs that rewrite a file (converters, fixers, aligners, formatters)
  may drop it. A file that ended correctly before the run can end wrongly
  after it.
- A file edited by replacing its last line can lose it.
- An unbroken final line looks identical on screen, so the defect cannot
  be seen. It has to be measured.

## What to do

1. After creating or editing any text file, and again after any script
   rewrites it, read its last byte and confirm it is a newline and that
   the byte before it is not also a newline.
2. If it is wrong, fix it at once, then check again.
3. At the end of the task, before reporting, check the last byte of every
   text file you created or changed during the task, not only the last
   one you touched. List none that fail.
4. When a post-processing pipeline runs, put the newline check after the
   last step of the pipeline, because any step may undo it.
5. When you write a script or a template that produces files, make it
   write the final newline itself instead of relying on a later check.

## Limits

- Exactly one. A blank line at the end is not a substitute for the
  newline, and an existing final newline is never stripped.
- A file that already lacked the newline and that you edited is yours to
  fix. Files you did not touch are left alone; do not edit them just to
  add the newline.
- Binary files are out of scope.
