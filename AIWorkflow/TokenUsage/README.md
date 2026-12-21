# Token usage

How many tokens the AI work on Kicksight uses, what they are spent on, and whether the changes I make to how I work actually reduce them without lowering the quality of the output.

The latest findings are in [`analysis/`](analysis/), and the changes I have tried are in [`actions.md`](actions.md).

## What is measured

| Source | What is recorded | How |
|---|---|---|
| Claude project threads (cloud) | Running totals per thread: input, output, cache-read and cache-write tokens, cost, replies | A scheduled run reads each session's record once a day and applies it with `snapshot.py` |
| Project chat (coordinator) | Same as threads | Same run |
| Claude Code on my PC | Tokens per model call from the local session logs; cost computed from list prices | `collect_cli.py`, run by a Claude Code hook when a session ends |

Costs are **API-equivalent estimates at list prices**. On a Claude subscription they count against usage limits rather than a bill, but they are the most comparable single number: a cache read costs a tenth of an uncached input token, so raw token counts mislead.

## Files

| File | Contents |
|---|---|
| `data/daily.csv` | One row per day and source (`cloud`, `cli`): cost, the part spent inside a task, the part not, active threads |
| `data/tasks.csv` | One row per finished task: type, action in effect, tokens, cost, replies, correction rounds |
| `data/threads.csv` | Latest running totals per cloud thread, used to work out each day's spend |
| `actions.md` | Dated log of the optimizations tried (`A0` is the baseline) |
| `analysis/<date>.md` | Report written by `analyzer.py` |
| `task.py` | Marks a task's start and finish |
| `snapshot.py`, `collect_cli.py` | Turn daily snapshots and local logs into `daily.csv` rows |
| `analyzer.py` | Totals, action checks, daily spend and spikes, before/after per task type, rule-based candidate actions |
| `check_cli.py` | Claude Code hook that warns in the session when its context is over the current action's limit |
| `tokenlib.py` | Shared helpers and the price table |

`data/open-tasks.csv` holds tasks in progress. It is local working state and is not committed.

Agents never read the CSVs into a conversation: the scripts read them, and agents read the analysis.

## Tasks

A task is one unit of work with a clear deliverable. Its cost is the thread's total at the finish minus its total at the start, so it does not matter how many days it spans. The rule agents follow is in [`AGENTS.md`](../../AGENTS.md).

Task types (add new ones here before using them, so comparisons stay like for like):

| Type | Example |
|---|---|
| `ds-component` | One design system component with its board |
| `wireframe-screen` | One screen or flow in a wireframe slice |
| `spec` | One Spec Kit step for a slice (specify, clarify, plan, tasks) |
| `docs` | A README, journey entry or similar document |
| `research` | A comparison or audit that ends in a recommendation |
| `brand` | Naming, strategy, logo or typography work |
| `tooling` | Project setup, scripts or agent configuration |

A correction round is each time the delivered output has to be fixed or redone. New scope is a new task, not a correction.

The baseline rows in `tasks.csv` (`scope = thread`, ids `B-…`) were recorded once from whole threads before task logging began. A thread often covered several tasks, so they show the starting point, not per-task costs.

## Rules for agents

Token spend is measured per task in this folder, to show which ways of working use fewer tokens without lowering the quality of the output.

- A task is one unit of work with a clear deliverable, of a type listed above. Prefer one task per thread or session.
- **Cloud threads are booked automatically.** When a thread is done or resolved, the daily run writes its task row from the thread's totals (role `auto`, type guessed from the title; fix a wrong type by hand). A cloud thread runs `task.py` only to split a thread into several tasks or to record correction rounds.
- **Start (Claude Code sessions):** before working on a task, record it with `task.py start --source cli`; the script reads the local log.
- **Finish:** when the project owner accepts the deliverable, run `task.py finish` with the number of correction rounds. A correction round is each time the owner asked to fix or redo the delivered output; new scope is a new task, not a correction. Auto-booked rows leave correction rounds empty.
- **Abandoned:** run `task.py abandon`. The row is kept.
- **Current action:** before starting a task, read the latest action in `actions.md` and follow it. If its checks include `context_tokens`, check your own context after each deliverable (a cloud thread reads `context_usage.used_tokens` from its session record; in Claude Code a hook does this).
- **Stop at about 200k context (A3).** When your context reaches about 200k tokens, stop working: finish or pause the current step, write a short handoff note (in project memory or the area's handoff file) with what is done, what is left and which files matter, and ask the project owner to continue in a fresh thread. Do not carry on past the limit, even to finish the task.
- Do not read the CSV files in `data/` into the conversation. Read the latest file in `analysis/` instead.

## Reminders when an improvement is skipped

Each action in `actions.md` lists measurable **Checks**, such as `context_tokens <= 200000`. They catch a forgotten improvement in two ways:

- **The same night:** the daily run tests the current action's checks and sends a message in the project thread when one fails.
- **At once, for context size:** agents check their own context after each deliverable and stop at about 200k (a rule in `AGENTS.md`), and in Claude Code the `check_cli.py` hook does it before every prompt.

Habits that leave no trace in the numbers, such as agreeing a brief before starting, cannot be checked. They show up later as more correction rounds.

## Running it

Python 3.10 or later, standard library only.

```text
python AIWorkflow/TokenUsage/task.py list
python AIWorkflow/TokenUsage/collect_cli.py
python AIWorkflow/TokenUsage/analyzer.py
python AIWorkflow/TokenUsage/analyzer.py --check-spike
python AIWorkflow/TokenUsage/analyzer.py --check-actions
```

The hooks in `.claude/settings.json` run `check_cli.py` before each prompt and `collect_cli.py` when a Claude Code session ends.

Days run from midnight to midnight, Berlin time.

## What the data cannot show

- **Quality.** Correction rounds are the only quality signal, and a rough one.
- **Spend before task logging, per task.** Only whole-thread totals exist for that period.
- **The exact day for cloud spend when a daily run is missed.** The spend is not lost; it is booked on the day of the next run.
- **Project-chat sessions that started no thread.** They are found through the threads they start, so a chat-only day can be missing.
- **Claude usage outside this project**, on claude.ai or in other repositories.
- **Exact CLI cost.** It is computed from token counts and list prices, because the local logs do not record cost.
