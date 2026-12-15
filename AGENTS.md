# Kicksight

Read [the project brief](PROJECT_BRIEF.md) before proposing changes. It records the team's reported problems, the product hypothesis, the intended delivery sequence, and the assumptions behind the estimates.

## Current work

Start with the Spec Kit discussion. Walk through a recent match week with the user, identify one decision the coach would keep up to date, and agree on what improvement the coach and players could observe. Squad publication and assignment changes are the example used for estimation. Confirm the first MVP and its acceptance criteria with the user before implementation.

## Delivery guidance

- Design the Android experience and shared behavior first. For the chosen workflow, describe who can publish a decision and what players see after a late change, including when opening an old notification or returning from offline use.
- Implement Android with mock data before designing and connecting the Kotlin backend. Follow the brief's sequence for the managers' website, iOS app, and players' web design.
- Keep additional technology choices and the optional AI experiment open until the workflow calls for them. The developer owns design decisions and release approval.
- Export design PNGs only when the project owner asks for them, never as a routine step after a change. Do not open exported PNGs to check them unless asked: images use a lot of context.
- Record actual test results, device measurements, and pilot observations when reporting outcomes. After the first Android workflow, use elapsed days and hands-on hours to revisit the estimates.

## Project journey

After each milestone (an assessment or Spec Kit step finished, a slice merged, a measurement or pilot result recorded, or a new tool adopted), append an entry to [JOURNEY.md](JOURNEY.md) using the template at the end of that file, and add any newly used tool to its tools table. The `journey-entry` skill does this. Keep entries factual and public-safe: no real names, places, or private links.

## Token usage

Token spend is measured per task in [`AIWorkflow/TokenUsage`](AIWorkflow/TokenUsage/README.md), to show which ways of working use fewer tokens without lowering the quality of the output.

- A task is one unit of work with a clear deliverable, of a type listed in that README. Prefer one task per thread or session.
- **Start:** before working on a task, record it with `task.py start`. A cloud thread passes its thread title plus the usage totals and reply count from its own session record; a Claude Code session on this machine passes `--source cli`, and the script reads the local log.
- **Finish:** when the project owner accepts the deliverable, run `task.py finish` with the number of correction rounds. A correction round is each time the owner asked to fix or redo the delivered output; new scope is a new task, not a correction.
- **Abandoned:** run `task.py abandon`. The row is kept.
- **Current action:** before starting a task, read the latest action in `AIWorkflow/TokenUsage/actions.md` and follow it. If its checks include `context_tokens`, check your own context after each deliverable (a cloud thread reads `context_usage.used_tokens` from its session record; in Claude Code a hook does this). When it is over the limit, tell the project owner and suggest finishing the task and continuing in a fresh thread with a handoff note.
- Do not read the CSV files in `AIWorkflow/TokenUsage/data/` into the conversation. Read the latest file in `AIWorkflow/TokenUsage/analysis/` instead.
