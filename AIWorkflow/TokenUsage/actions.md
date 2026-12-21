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
| `reply_cost` | a task finished that day cost more per reply than the limit, in US dollars | daily |
| `component_cost` | a `ds-component` task finished that day under the current action cost more than the limit, in US dollars | daily |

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

## A2 · Lean design threads

**From:** 2026-12-15

Five working rules, applied together after the baseline showed the design-system thread at $0.70 per reply, the most of any thread. Each targets something that thread carried in its context or did itself.

1. **Smaller generator files.** The board generator was split from two files of 93 KB and 46 KB into one module per board and one per component (the largest is now 10 KB), so a component task reads only its own modules. The generated canvas files are byte-identical to before the split.
2. **Search, then read line ranges.** Agents find code with a search and read only the lines they need, never a whole large file.
3. **No image self-checks.** Option sheets and exports are rendered once for the project owner; the agent does not reopen the PNG to check its own work.
4. **Mechanical work goes to a cheaper subagent.** Export, commit, push and git fixes run in a subagent (Sonnet where the task allows), so their tool output stays out of the main conversation.
5. **One component per thread, starting from a short handoff file** (`Design/System/Android/HANDOFF.md`, a few lines) instead of the long design-system notes. Tool steps that don't depend on each other are batched.

- Why: the expensive part of a reply is re-reading what the conversation already carries. Rules 1–4 keep large files, images and tool logs out of it; rule 5 keeps it short from the start.
- First comparison: the next `ds-component` task against the design-system thread's baseline ($0.70 per reply). If correction rounds go up, the handoff lost something the old notes held.

- Check changed 2026-12-16: `reply_cost <= 0.35` was replaced by `component_cost <= 3.5` (the cost per component before A2). On 2026-12-15 five of six A2 tasks failed `reply_cost`, including the cheapest, while the most expensive component passed: short, tool-heavy threads have few replies and look expensive per reply. Cost per finished component tracks the goal directly.

**Checks:** `tasks_per_thread <= 1` · `context_tokens <= 200000` · `component_cost <= 3.5` · `untracked_share <= 0.3`

## A3 · Stop at 200k context

**From:** 2026-12-21

- A thread or session checks its own context after each deliverable. At about 200k tokens it stops, writes a short handoff note (what is done, what is left, which files matter) and asks the project owner to continue in a fresh thread. Until now the limit was only reported, a day late.
- Why: four of six Match screen threads (17 to 19 Dec) went past 200k, reaching 219k to 333k. Cache reads are about half of cloud cost, so a call at 300k costs about 1.5 times one at 200k (see `analysis/2026-12-19.md`).
- Affects long threads most, app-screen above all. If correction rounds go up after a restart, the handoff note lost something; the fresh thread costs about $0.60 to start.

**Checks:** `tasks_per_thread <= 1` · `context_tokens <= 200000` · `component_cost <= 3.5` · `untracked_share <= 0.3`

<!--
Template:

## A1 · Short name

**From:** YYYY-MM-DD

- What changes in how work is done.
- Why it should spend fewer tokens.
- Which task types it should affect, and what would show it hurt quality (for example more correction rounds).

**Checks:** `name <= limit` · …
-->
