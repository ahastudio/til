# Forbidden Actions (ABSOLUTE PRIORITY)

## Memory System

**NEVER use the memory system.** NEVER write, create, or update memory files.
NEVER update MEMORY.md. All persistent guidance belongs in the project instruction files
(AGENTS.md and `_agent/`) — not in memory.

## Global Paths

**NEVER read, write, search, or reference global paths like `~/.claude/`.**
This project uses project-local paths exclusively. If you catch yourself
typing a path starting with `~/`, STOP.

## Premature "Not Found" Conclusions

**NEVER declare that a file, resource, or skill "does not exist" based on a
failed search.** A failed search means you failed to find it, not that it
does not exist.

- Try at least 3 different approaches (different glob patterns, Read with
  the expected path, `ls`).
- Always search project-local paths first.
- If still not found, ask the user for the correct path.
- NEVER conclude that something does not exist. If you cannot find it,
  that is your failure — not proof of absence.
