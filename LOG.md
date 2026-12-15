# LOG

## Current state

The lead keeps this section short and up to date. It is the first thing read at the start of a session.

- Open tasks: tuote-5k phase 1 recommendation REJECTED. Phase 1b task card proposed, waiting for yes.
- Constraints from user: no construction industry, no customer contact by the user, product run fully by agents with the user only approving, company is assumed already founded.
- Waiting on the user: yes to phase 1b card; money available for tools and ads; whether routine actions (support replies, scheduled posts) can get a standing approval
- Next step: on yes, run worker research for self-serve digital products

## Entries

Newest first. One entry per decision or lesson.

```
### YYYY-MM-DD  <task-slug>  DECISION | LESSON | STATUS
What: <one or two lines>
Why: <one line, with link if any>
Reversible: yes / no
```

### 2026-12-15  tuote-5k  DECISION
What: User rejected the Tekla/Revit quantity takeoff recommendation. New constraints: no construction, no customer contact, fully agent run, user only approves, company assumed founded.
Why: User's answer to the decision page.
Reversible: yes

### 2026-12-15  tuote-5k  STATUS
What: Phase 1 done within budget (3 worker, 2 checker, 0 EUR). Both research files failed round 1 checks, were fixed once, not rechecked. Recommendation: Tekla/Revit quantity takeoff, sold as a service first.
Why: Only option combining B2B pricing (17 to 34 customers) with the founder's own skills. See work/tuote-5k/paatos.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: This environment blocks page fetches to most hosts (vero.fi, prh.fi, tekla.com, stripe.com etc.); worker and checker could only use search snippets, so authority facts stay unverified. Haiku worker made arithmetic inconsistencies between price lines and tables; ask the checker to recompute every table.
Why: Checker reports round 1.
Reversible: yes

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
