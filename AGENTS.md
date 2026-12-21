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

## Lean context

Every reply re-reads the whole conversation, so keep large content out of it. This file holds only rules that apply to every task; rules for one area live in that area's README, with a one-line pointer here (action A2 in `AIWorkflow/TokenUsage/actions.md`).

- Search first (`grep`, symbol names), then read only the line ranges you need. Don't read a whole file over about 300 lines.
- Render option sheets and exports once, for the project owner. Don't open rendered images to check your own work.
- Hand mechanical work (PNG export, commit, push, git fixes) to a subagent on a cheaper model where possible, and keep only its summary.
- One component or task per thread. Start from the area's handoff file (for the design system, `Design/System/Android/HANDOFF.md`) and update it in a few lines before you finish.
- Batch independent tool calls in one step instead of one call per step.

## Project journey

After each milestone (an assessment or Spec Kit step finished, a slice merged, a measurement or pilot result recorded, or a new tool adopted), append an entry to [JOURNEY.md](JOURNEY.md) using the template at the end of that file, and add any newly used tool to its tools table. The `journey-entry` skill does this. Keep entries factual and public-safe: no real names, places, or private links.

## Token usage

Token spend is measured per task. Before starting a task, read the **Rules for agents** in [`AIWorkflow/TokenUsage/README.md`](AIWorkflow/TokenUsage/README.md) (task start and finish, and the current optimization action) and follow them.

- Check your context after each deliverable. At about 200k tokens, stop: write a short handoff note and ask the project owner to continue in a fresh thread (action A3).
