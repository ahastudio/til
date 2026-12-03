# Rule Writing Guidelines

When adding or editing rules or instruction files:

- Write behavioral principles, not scripts. NEVER hardcode specific phrases,
  sentences, or dialogue for the agent to say verbatim.
- Keep rules agent-agnostic. NEVER hardcode a specific product name, model
  name, or vendor. Write rules that apply regardless of which AI agent
  executes them.
- Write only what the agent cannot find by reading the repository.
  Every line in an always-loaded file takes attention on every task, so a line the agent
  could work out from the code, or would rediscover cheaply, is cost without
  benefit.
- Keep files short. When a section outgrows what a reader can hold, move the
  detail into a rule file or a skill that loads only when the task needs it,
  and leave a one-line pointer.
- Separate guidelines from rules with no exceptions. A guideline may be
  weighed against the situation.
  A rule that must hold every time is also enforced by the agent's own
  enforcement settings (hooks, deny rules, permission settings), because a
  written line is a request the agent may decide not to follow.
  Adding emphasis to a line that keeps being missed is the signal to move it
  into enforcement or to shorten the file, not to emphasize more.
- Keep enforcement small. Every enforced rule will occasionally fire when it
  should not, so enforce only rules with zero exceptions and leave
  preferences in prose.
- Prefer a check that comes back pass or fail over a description of quality,
  and name the command that runs it.
