# LOG

## Current state

The lead keeps this section short and up to date. It is the first thing read at the start of a session.

- Open tasks: tuote-5k (product that reaches 5 000 EUR/month revenue, VAT 0, by 2027-06-15). Phase 1: research 3 options, decision page.
- Waiting on the user: goals for RULES.md; how much money and own time per week he can put in
- Next step: worker research, checker, then decision page to user

## Entries

Newest first. One entry per decision or lesson.

```
### YYYY-MM-DD  <task-slug>  DECISION | LESSON | STATUS
What: <one or two lines>
Why: <one line, with link if any>
Reversible: yes / no
```

### 2026-12-15  tuote-5k  DECISION
What: Task card approved. Goal: one product that can reach 5 000 EUR/month revenue (VAT 0) by 2027-06-15. Done when: one page decision with 3 options compared and one recommended, numbers checked by checker. Budget: 3 worker, 2 checker, 0 EUR. Product does not have to be the voice companion.
Why: User approved the card and answered: revenue VAT 0, half a year, other products allowed.
Reversible: yes

### 2026-12-15  setup  DECISION
What: Team serves KYROBOT and content production. Finnish sources first, international only when no Finnish source exists, and marked as such.
Why: User's answer to the role question.
Reversible: yes

### 2026-12-15  setup  DECISION
What: Set up lead, worker (haiku) and checker (sonnet) subagents with RULES.md and LOG.md. Worker outputs go to work/<task-slug>/.
Why: User asked for a minimal multi-agent setup with a cheaper worker model and a separate fact checker.
Reversible: yes, delete CLAUDE.md, RULES.md, LOG.md, work/ and .claude/agents/.
