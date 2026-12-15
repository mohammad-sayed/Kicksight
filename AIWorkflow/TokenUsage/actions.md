# Optimization actions

A dated log of the changes made to how AI is used on this project, to spend fewer tokens without lowering the quality of the output. Every task in `data/tasks.csv` records the action in effect when it started, so `analyzer.py` can compare the same kind of task before and after each one.

Add an action only when it is actually applied. Each one gets the next id, a heading in the form `## A<n> · Short name`, a few lines on what changes, why, and how it will be judged, and a **Checks** line. The daily run tests the checks of the current action and sends a message when one fails, so a forgotten improvement does not go unnoticed.

Checks are written as `name <= limit`:

| Check | Fails when | Tested |
|---|---|---|
| `tasks_per_thread` | a thread or CLI session has more tasks than the limit since the action started | daily |
| `context_tokens` | a thread active that day carries more context than the limit | daily, and by the agent itself after each deliverable |
| `task_days` | a task finished that day spanned more calendar days than the limit | daily |
| `untracked_share` | more than this share of the day's spend was outside any task | daily |

## A0 · Baseline

**From:** 2026-11-30 · **Until:** the first action below

No deliberate token optimization. Work ran in Claude project threads at medium effort by default (one logo exploration at xhigh), and a thread often stayed open across several tasks. Its whole conversation was re-read on every reply.

What the baseline shows (see `analysis/2026-12-15.md`):

- 22 cloud sessions (13 threads, 8 project-chat sessions and this one) cost about $224 at API list prices from 2026-11-30 to 2026-12-15.
- Half of that is re-reading cached conversation and a third is writing to the cache; output is only 15%.
- Cost per reply ranged from $0.12 to $0.70. The design-system thread was the most expensive per reply ($0.70 over 88 replies), while the app-name thread had 62 replies at $0.12 each. Length alone does not explain the cost; the likely difference is what each conversation carries (design boards and generated files versus text). Per-task data should confirm or reject that.
- The project chat accounts for 17% of cloud cost, which a thread-by-thread view did not show.

## A1 · One task per thread, with a handoff note

**From:** 2026-12-15

- Each task gets its own thread (or Claude Code session). When it is done, the thread ends with a short handoff note in project memory or a file, and the next task starts fresh from that note instead of the whole conversation.
- Why: half the baseline cost is re-reading the conversation, and the threads carrying the most context were among the most expensive per reply. A fresh thread costs about $0.60 to start, so this pays off for tasks longer than a few replies.
- First comparison: `ds-component` tasks against the design system thread's baseline. If correction rounds go up because context was lost in the handoff, the action hurts quality.

**Checks:** `tasks_per_thread <= 1` · `context_tokens <= 200000` · `untracked_share <= 0.3`

<!--
Template:

## A1 · Short name

**From:** YYYY-MM-DD

- What changes in how work is done.
- Why it should spend fewer tokens.
- Which task types it should affect, and what would show it hurt quality (for example more correction rounds).

**Checks:** `name <= limit` · …
-->
