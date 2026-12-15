# LOG

## Current state

The lead keeps this section short and up to date. It is the first thing read at the start of a session.

- Open tasks: none
- Waiting on the user: top 2 or 3 goals with dates or numbers
- Next step: add goals to RULES.md, then run the first task

## Entries

Newest first. One entry per decision or lesson.

```
### YYYY-MM-DD  <task-slug>  DECISION | LESSON | STATUS
What: <one or two lines>
Why: <one line, with link if any>
Reversible: yes / no
```

### 2026-12-15  setup  DECISION
What: Team serves KYROBOT and content production. Finnish sources first, international only when no Finnish source exists, and marked as such.
Why: User's answer to the role question.
Reversible: yes

### 2026-12-15  setup  DECISION
What: Set up lead, worker (haiku) and checker (sonnet) subagents with RULES.md and LOG.md. Worker outputs go to work/<task-slug>/.
Why: User asked for a minimal multi-agent setup with a cheaper worker model and a separate fact checker.
Reversible: yes, delete CLAUDE.md, RULES.md, LOG.md, work/ and .claude/agents/.
