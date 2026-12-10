#!/usr/bin/env python3
"""Safe edits and checks for _agent/rules/glossary.md.

Several sessions and people edit the glossary at the same time. A session
that rewrites the whole file from a copy it read earlier erases every row
added since. This tool changes one row at a time against the file as it is
on disk at that moment, under a lock, and checks the table afterwards.

Usage:
  glossary.py set "| term | Form | Korean | Note |"   add or replace one row
  glossary.py check                                    verify the table
  glossary.py check --allow-removed "term" ...         accept a deliberate removal
  glossary.py hook                                     PostToolUse hook entry

`check` fails (exit 1) when:
  - a table row sits outside the Terms table (for example above its header),
  - a row does not have exactly four cells in the `| a | b | c | d |` form,
  - a term appears twice, or rows are out of ABC order,
  - a row present in the last commit is missing from the working file and
    was not named with --allow-removed.
"""

import fcntl
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REL = "_agent/rules/glossary.md"
PATH = os.path.join(ROOT, REL)
LOCK = PATH + ".lock"  # beside the file, so every session shares it; ignored by Git
HEADER = "| Term | Form | Korean equivalent | Note |"
RULE = "| --- | --- | --- | --- |"


def term(line):
    return line.split("|")[1].strip()


def is_row(line):
    return line.startswith("|") and line not in (HEADER, RULE)


def row_ok(line):
    cells = line.split(" | ")
    return (
        line.startswith("| ")
        and line.endswith(" |")
        and line.count("|") == 5
        and all(c.strip() for c in line[1:-1].split("|"))
        and len(cells) == 4
    )


def read():
    with open(PATH, encoding="utf-8") as f:
        return f.read().split("\n")


def write(lines):
    text = "\n".join(lines).rstrip("\n") + "\n"
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(PATH))
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, PATH)


def problems(lines, allow_removed=()):
    out = []
    if lines.count(HEADER) != 1:
        return [f"expected exactly one table header, found {lines.count(HEADER)}"]
    h = lines.index(HEADER)
    if h + 1 >= len(lines) or lines[h + 1] != RULE:
        out.append("the header is not followed by the separator row")
    for i, l in enumerate(lines[:h]):
        if l.startswith("| "):
            out.append(f"line {i + 1}: row outside the table: {l[:60]}")
    end = h + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    for i, l in enumerate(lines[end:], end):
        if l.startswith("| "):
            out.append(f"line {i + 1}: row after the table ends: {l[:60]}")
    rows = lines[h + 2 : end]
    for i, l in enumerate(rows, h + 3):
        if not row_ok(l):
            out.append(f"line {i}: malformed row: {l[:60]}")
    keys = [term(l) for l in rows]
    seen = set()
    for k in keys:
        if k in seen:
            out.append(f"duplicate term: {k}")
        seen.add(k)
    for a, b in zip(keys, keys[1:]):
        if a.lower() > b.lower():
            out.append(f"out of ABC order: {a!r} before {b!r}")
    try:
        head = subprocess.run(
            ["git", "-C", ROOT, "show", f"HEAD:{REL}"],
            capture_output=True, text=True, check=True,
        ).stdout.split("\n")
        now = {term(l) for l in lines if is_row(l) and l.startswith("| ")}
        for k in sorted({term(l) for l in head if is_row(l) and l.startswith("| ")} - now):
            if k not in allow_removed:
                out.append(f"row in the last commit is missing: {k}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    return out


def set_row(row):
    if not row_ok(row) or row == HEADER:
        sys.exit(f"not a valid row: {row}")
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        lines = read()  # the file as it is now, never an earlier copy
        h = lines.index(HEADER)
        end = h + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        k = term(row)
        for i in range(h + 2, end):
            if term(lines[i]) == k:
                lines[i] = row
                break
        else:
            pos = next((i for i in range(h + 2, end) if term(lines[i]).lower() > k.lower()), end)
            lines.insert(pos, row)
        write(lines)
    print(f"set: {k}")


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    cmd = args[0]
    if cmd == "set" and len(args) == 2:
        set_row(args[1])
        cmd, args = "check", ["check"]
    if cmd == "hook":
        data = json.load(sys.stdin)
        path = (data.get("tool_input") or {}).get("file_path", "")
        if not path.endswith(REL):
            return
        found = problems(read())
        if found:
            print("glossary.md check failed; fix it before continuing "
                  "(edit single rows with _agent/scripts/glossary.py set):\n"
                  + "\n".join(found), file=sys.stderr)
            sys.exit(2)
        return
    if cmd == "check":
        allow = ()
        if "--allow-removed" in args:
            allow = tuple(args[args.index("--allow-removed") + 1 :])
        found = problems(read(), allow)
        print("\n".join(found) if found else "glossary OK")
        sys.exit(1 if found else 0)
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
