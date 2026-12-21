# Project journey

A dated log of how Kicksight is planned and built: what each step covered, which tools were used, and what came out of it. It exists to show the process and tooling over time, not just the final code.

Entries are in chronological order, newest at the bottom. Each one is written at the end of a milestone, so it records what actually happened rather than what was planned.

## Tools at a glance

| Tool | Used for | First used |
|---|---|---|
| Claude (Claude Code and Claude projects) | Idea evaluation, planning, drafting docs, steering implementation | 2026-11-27 |
| `AGENTS.md` + `CLAUDE.md` | One shared instruction file for every coding agent; `CLAUDE.md` only imports it | 2026-11-27 |
| [GitHub Spec Kit](https://github.com/github/spec-kit) 1.4.5 | Spec-driven development (SDD): constitution, specify, clarify, plan, tasks, analyze, implement, converge | 2026-11-30 |
| Spec Kit `assess` extension 1.0.2 | Structured idea assessment before committing to an MVP (intake, research, define, shape, decide) | 2026-11-30 |
| Claude Code project skills (custom) | Repeatable conventions written for this project and run by the agent: `commit-message-format` keeps every commit in a title, Reasoning, Resolution format; `journey-entry` (added 2026-12-01) drafts each entry of this log from the git history and the step's files. `logo-branding` (added 2026-12-09) takes a logo from brief to a tested, exported mark, wordmark, app icon and favicon, following Satori Graphics' logo design guides. The `speckit-*` skills come with Spec Kit | 2026-11-30 |
| Git and GitHub | Version control, public portfolio repository | 2026-11-30 |
| Web search and page fetching (Claude Code) | Checking competing apps and platform rules during research, with every source cited | 2026-12-02 |
| Claude Design | Low-fidelity wireframes and screen flows on a design canvas; from 2026-12-14 also a clickable prototype tried on a phone | 2026-12-08 |
| Pinterest | Mood-board research for colour, logo, type and the dressing-room feel (kept out of the repository for copyright) | 2026-12-09 |
| [TMview](https://www.tmdn.org/tmview) and RDAP lookups | Trade mark search across EU, German and other registers, and domain availability checks, before choosing the app name | 2026-12-09 |
| Stitch | Designing the app logo, from reference logos to the interim mark | 2026-12-09 |
| potrace | Tracing the logo image to SVG in the exact palette colours | 2026-12-09 |
| Token usage monitoring ([`AIWorkflow/TokenUsage`](AIWorkflow/TokenUsage/README.md), Python) | Measuring AI token spend per day and per task from Claude session records and Claude Code logs, and comparing it before and after each optimization | 2026-12-15 |

Update this table when a tool is first used. Android, Kotlin, Ktor, testing and profiling tools will be added as those phases start.

## Timeline

### 2026-11-27 · Project brief and agent instructions

**Phase:** Ideation

- Wrote the project brief: problems a local amateur team reports (squad changes, roles, formations, training intent, equipment, laundry), a product hypothesis, ranked goals, an intended order of work, and a first AI-assisted time estimate.
- Wrote `AGENTS.md` as the single source of instructions for coding agents, pointing them at the brief and setting the first step: agree the MVP through a Spec Kit discussion before any implementation.

**Tools:** Claude, Markdown

**Outcome:** A written starting point that any agent or reviewer can read first.

### 2026-11-30 · Idea evaluation

**Phase:** Ideation

- Evaluated whether the idea is worth building, and for whom. Compared it with existing products (association team apps, tactics and drill tools) and looked at who carries the adoption cost (mainly the coach).
- Verdict: build it as a **learning-first portfolio project with one pilot team**. Learning depth (Android performance and testing, then a Kotlin backend) ranks first; wider adoption is not a goal.
- Decided the clients stay pure native, with no shared Kotlin Multiplatform module. Clients and backend will agree on a shared API contract instead. Ktor is the preferred backend.

**Tools:** Claude

**Outcome:** Ranked goals in the brief, and a clear reason for each later scope decision.

### 2026-11-30 · Agent setup and spec-driven workflow plan

**Phase:** Setup

- Added `CLAUDE.md`, which only imports `AGENTS.md`, so Claude, Codex, Gemini and other agents share one set of instructions.
- Installed Spec Kit 1.4.5 with the Claude integration and PowerShell scripts, plus the `assess` extension.
- Planned the SDD workflow: an `assess` pass to decide the MVP, then a project constitution, then one feature per user-visible slice, each going through specify, clarify, plan, tasks, analyze, implement and converge. Specs stay in the repository as part of the record.
- Planned how AI fits each step: which parts an agent does and which the developer owns (design decisions, reviewing output, interpreting test and profiling results, release approval).

**Tools:** Claude Code, Spec Kit, `assess` extension

**Outcome:** A repeatable process ready for the first slice. The MVP itself is still to be decided.

### 2026-11-30 · Repository and README

**Phase:** Setup

- Set up a public GitHub monorepo under the Apache-2.0 licence, with one folder per part: Android, backend, web, iOS, and design.
- Wrote the root `README.md` as the stable vision (problem, goals, approach). Each part folder has its own README holding its status, so the root does not go stale.
- Removed private details from the brief and committed to fictional data only.
- Added a project skill that keeps commit messages in a consistent format.
- First commit: "Set up the project and its spec-driven workflow".

**Tools:** Git, GitHub, Claude Code project skills

**Outcome:** A public repository that explains the project before any code exists.

### 2026-12-02 · Idea assessment with Spec Kit: verdict "go"

**Phase:** Ideation

- Ran the full `assess` pipeline on the brief: intake, research, define, shape, decide.
- Research checked competing apps (the regional FA's team app, SpielerPlus, Spond, easy2coach). A current player on the pilot team confirmed how the team works: SpielerPlus for events and attendance, WhatsApp for selection, the formation only on matchday. No checked app shows players what changed, their role and set pieces, or the coach's intent; that became the product's focus.
- Chose a staged build to a full release (Option D): match decisions first, then events, attendance and absences. The release is Android, Kotlin backend, coach website and players' website; iOS follows. The order is a learning sequence, not a release sequence.
- Decided to build first and announce to the team only at release, with two earlier feedback points: a friend on the team after each stage, and the coach once selection and formation work.
- Updated the brief with the team's current tools, the new order of work, and a timeline whose later milestones are left unestimated until the first Android workflow.

**Tools:** Claude Code, Spec Kit `assess` extension, web search and page fetching through Claude Code

**Evidence:** [intake](.specify/assessments/project-idea/intake.md) · [research](.specify/assessments/project-idea/research.md) · [problem](.specify/assessments/project-idea/problem.md) · [concept](.specify/assessments/project-idea/concept.md) · [decision](.specify/assessments/project-idea/decision.md)

**Outcome:** A recorded "go" with a chosen concept, a fixed release scope, and a handoff for the first spec.

### 2026-12-06 · Feature slices defined

**Phase:** Spec

- Split the product into nine slices, ordered by how important each problem is, what each slice depends on, and the learning sequence. A first draft followed dependencies alone; checking it against the problem definition moved "what changed for me" earlier, because it is the main gap found in existing apps.
- Placed the coach checkpoint after slice 2, once players can see selection and formation.
- Kept coach features out of the Android app: the coach will publish from the website. Until then, mock data will simulate changes such as a new formation.
- Separated what belongs to a player (name, usual position, usual shirt number) from what belongs to a match (selection, position played, captain, set pieces), since the second group can change every time.
- Corrected the problem definition: late shirt numbers came from the developer's own team, and the pilot team's numbers are fixed.
- Outlined what slices 1–4 include and leave out, enough to start on user flows and wireframes. Each outline is reviewed again before its slice is specified. Planned from here: flows, wireframes and a theme for slices 1–4 together, then the constitution, then Spec Kit and final screens one slice at a time, so feedback can still change later slices.

**Tools:** Claude Code

**Evidence:** [slices](SLICES.md) · [problem definition](.specify/assessments/project-idea/problem.md)

**Outcome:** An agreed build order and outlines for the first four slices. No slice is specified yet.

### 2026-12-08 · Slice 1 reviewed and wireframed

**Phase:** Design

- Reviewed the outline of slice 1 (next match and whether I'm selected) and settled its open points: who sees the squad list, the match type, when the next match moves on, the empty and offline states, and the app languages.
- Left the provisional or confirmed status out for now. Early "provisional" squads could keep unselected players away from Friday training, so this goes to the coach checkpoint instead.
- Moved the offline cache from slice 3 into slice 1. Building the data layer cache-first now avoids rewriting it later, and players often check the app where the signal is poor.
- Drew the wireframe as one screen flow with nine full-size screens and the arrows between them, kept low fidelity so branding can follow.
- Added engineering requirements to slice 1 for the learning goals: a fake data source that can be slow or fail, an injectable clock, CI with unit and screenshot tests, a cold-start baseline, and a debug menu that works only in debug builds.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slices](SLICES.md)

**Outcome:** A reviewed slice 1 outline and its wireframe, ready for branding, then the constitution and the first specification.

### 2026-12-08 · Brand strategy agreed

**Phase:** Design

- Gathered all design work in `Design/`: brand in `Brand/`, wireframes in `Wireframes/` (slice 1 exported from the canvas as PNG and HTML), final layouts and shared components in `Layout/`, and system design in `System/`.
- Wrote the brand strategy before any visuals, following a brand-identity process from a design tutorial, so colour, type, icon and copy can be checked against it instead of chosen by taste.
- Found the unspoken truth in the developer's own match-day experience rather than in the late squad message: players knew where they played but not what their job was. It became "When the whole team talks through the plan in one place, at the right time, nobody plays on gut feeling."
- Agreed the mission, a vision about the joy of amateur football, three values (Clear, Together, Growth), a personality (sporty, joyful, energetic), the dressing room as the brand world, the people the brand speaks to, and a tone of voice. Dropped "Honest" and "Simple" as values because they came from features, not from problems.
- Compared four competing apps against the three values from their public pages. None describes telling each player their job, talking the plan through, or linking training to match day.

**Tools:** Claude (Claude projects), web search and page fetching

**Evidence:** [brand strategy](Design/Brand/STRATEGY.md) · [brand draft](Design/Brand/README.md) · [slice 1 wireframe](Design/Wireframes/slice-01-next-match.png)

**Outcome:** An agreed brand strategy. The name, mood boards, icon and palette are planned next.

### 2026-12-09 · Colour palette decided

**Phase:** Design

- Audited the icons and screens of four competing apps on a private canvas. Green is the category colour, condensed capitals are everywhere, and none shows the warmth of football or the dressing room. The screenshots stay private for copyright reasons; only these conclusions are kept.
- Collected mood-board references on Pinterest, ignored by git for the same reason. Black with neon felt too aggressive for joyful amateur football, blue felt cold, and neon green is a trend in sport and banking apps.
- Tried palettes on the same match-day screen: tangerine read as a warning, sunflower was better, and a green-leaning yellow won in a playground where every colour could be changed live, in light and dark mode.
- Decided: primary #CDDC39, paired with black for the logo; pitch #2E4A3B, fixed for formation and tactics boards; white and black backgrounds with generous white space; player status shown by fill strength, icon and label, never by hue alone.
- Refined the match-day screen on the way: the opponent leads the header, the player's own spot is a primary ring that still shows over a profile photo, and a confirm-only button is neutral, keeping the primary for real actions.

**Tools:** Claude (Claude projects), Claude Design, Pinterest

**Evidence:** [colour tokens](Design/Brand/COLORS.md) · [colour exploration](Design/Brand/Colour-exploration/README.md)

**Outcome:** A decided colour palette with light and dark tokens. The name, typography and logo come next.

### 2026-12-09 · App name decided: Kicksight

**Phase:** Design

- Named the app **Kicksight**: *kick* plus *insight*, the moment a player understands their job before kickoff. It comes from the brand story: a decision made in your head before kickoff is one you can act on faster.
- Set the rules while dropping candidates: the name must feel like *before* the match (Matchbrief read like a report after it), carry the values, work in English and German, and be free to use. Common words (Strategy, Insight, Compact) were dropped as impossible to protect, and taken names (Hattrick, PlaySync, Playwise, HuddleUp, Matchplan) were dropped after checking the stores and trade mark records.
- Compared three finalists, Tunnel, Prekick and Kicksight, on the values, the before-kickoff feel, both languages, availability, store search and icon potential.
- Checked Kicksight before deciding: no live trade mark in TMview (four similar marks, all ended or expired, none in the EU or Germany); kicksight.app and kicksight.de unregistered, kicksight.com taken; the Facebook handle is taken by an unrelated studio.
- Kept a note for the logo: try a motif of three for the three values.

**Tools:** Claude (Claude projects), web search and page fetching, TMview and RDAP lookups

**Evidence:** [brand draft](Design/Brand/README.md)

**Outcome:** A decided app name. Typography and the logo come next.

### 2026-12-09 · Typography chosen and interim logo

**Phase:** Design

- Compared display typefaces on the wordmark and a match card: four directions first, then six condensed faces. Chose **Big Shoulders Display**, which is bold, inspired by stadium signage and free under the SIL Open Font License. Body text stays in each platform's system font.
- Brought a personal logo skill into the project as `logo-branding`, covering brief, concepts, tests and export, and wrote a logo brief from the brand strategy.
- Designed the logo with Stitch, following the pattern of the reference logos: one heavy letter, solid on a bright flat colour, with one football story cut into it.
- Ran the skill's tests on the favourite (blur, greyscale, inverted, one colour, small sizes, context, lookalike). It passed on form but lost its detail below 32 px, which led to a plan for a responsive logo with a simpler small version.
- Chose an interim logo, a heavy K with a footballer cut out of it, so the work can carry on. The final logo still needs a vector redraw, a small-size version and a recall test.

**Tools:** Claude (Claude projects), `logo-branding` skill, Google Fonts, Stitch for designing the logo, headless Chrome for rendering the type comparisons, potrace for tracing the logo to SVG

**Evidence:** [brand draft](Design/Brand/README.md) · [typography options](Design/Brand/Typography-exploration/) · [logo brief](Design/Brand/Logo/BRIEF.md)

**Outcome:** A decided display typeface and an interim logo. The final logo and the voice come next.

### 2026-12-14 · Slice 1 wireframe updated to the agreed layout

**Phase:** Design

- Looked at the next match screen as it grows over slices 1 to 4 and found it was collecting too many cards. Compared layouts and agreed on one: the match title is a plain header, "What changed", My status and My duties are cards, and the squad and team duties are plain sections.
- Considered a popup for changes and did not choose it.
- Updated the slice 1 wireframe to match: the match details are now a header instead of a boxed card.
- Grouped the debug menu into player, match, environment and preset changes. Each slice's wireframe shows the complete menu as of that slice and marks what is new, so the growth is visible.
- Added a legend that separates wireframe annotations from the app's own UI, so notes don't end up in the final design.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slice 1 wireframe](Design/Wireframes/slice-01-next-match.png) · [slices](SLICES.md)

**Outcome:** One agreed layout for the next match screen that later slices can build on.

### 2026-12-14 · Slice 2 reviewed and wireframed

**Phase:** Design

- Reviewed the outline of slice 2 (formation and my position) and drew its wireframe.
- Added a Formation | List switch to the squad section. Formation is the default, and the app remembers the player's last choice.
- Gave every player a profile picture, on the pitch, in the list and on the bench, with a placeholder when there is none.
- Tapping the pitch opens the formation full screen, which leaves room for more detail later.
- The pitch is drawn from the formation data instead of a fixed eleven. The wireframe includes 5-3-2 to check the widest row the layout must fit, five players.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slice 2 wireframe](Design/Wireframes/slice-02-formation.png) · [slices](SLICES.md)

**Outcome:** A reviewed slice 2 outline and its wireframe.

### 2026-12-14 · Slice 3 reviewed and wireframed

**Phase:** Design

- Reviewed the outline of slice 3 (what changed for me) and drew its wireframe.
- Put a "What changed" card under the match title, listing changes that affect the player first, then the match, then the squad and formation.
- Only "Got it" clears the changes while the match is still ahead. Opening the screen doesn't, so a quick look can't hide a change.
- Added "Changed" markers where each change is: the match detail, the status card, and the player on the pitch or bench.
- Settled old notifications: they always open the current decision, never the old one. If the match is over, the next match opens with a short note, until slice 6 adds past matches.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slice 3 wireframe](Design/Wireframes/slice-03-what-changed.png) · [slices](SLICES.md)

**Outcome:** A reviewed slice 3 outline and its wireframe, covering late changes and old notifications.

### 2026-12-14 · Slice 4 reviewed and wireframed

**Phase:** Design

- Reviewed the outline of slice 4 (my responsibilities) and drew its wireframe. On screen these are called duties: captain, penalties, corners and free kicks for one match, plus any the coach adds.
- Added a "My duties" card that shows the player's duties as chips, only when there is a duty or a note from the coach.
- Added a "Team duties" list under the squad, visible to everyone, so each player knows who does what. The coach's note stays private to the player.
- Marked the captain with a "C" on the profile picture wherever the player appears. Set-piece takers are listed only in Team duties, to keep the pitch readable.
- Postponed the match shirt number override.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slice 4 wireframe](Design/Wireframes/slice-04-my-duties.png) · [slices](SLICES.md)

**Outcome:** Reviewed outlines and wireframes for all of slices 1 to 4.

### 2026-12-14 · Clickable prototype and first feedback round

**Phase:** Design

- Built a clickable, phone-sized prototype of slices 1 to 4 in Claude Design, in the same grey wireframe look, with a working debug menu to switch players and trigger the preset changes. Tried it on an Android phone.
- Venue: became a link that opens directions in a maps app.
- My status: the shirt number is now a shirt icon, and the position shows as a short tag with its full name ("AM Attacking midfielder"), the same tag as on the pitch and in the list. The "Starting eleven" heading was removed from the pitch.
- Duties: the "My duties" card was removed. Duties now show as chips inside My status.
- Substitutes: My status shows the planned position the same way a starter's is shown, then "Be ready from minute 60 · planned". It is set by the coach as a plan, not a promise.
- Coach and notes: a "Coach" section with picture and name now sits above the squad, so it is clear who picked the team. The coach's words go in one "Notes for the team" section below Team duties, as message bubbles. A private note comes first, marked with a lock and "Only you". One place for the coach's words fits the brand value Together.
- What changed: new or edited notes now appear in the card, a private note under "For you" and a team note under "Match".
- Chat with the coach and private tactics are left for a later slice.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [slice 1](Design/Wireframes/slice-01-next-match.png) · [slice 2](Design/Wireframes/slice-02-formation.png) · [slice 3](Design/Wireframes/slice-03-what-changed.png) · [slice 4](Design/Wireframes/slice-04-my-duties.png) · [slices](SLICES.md)

**Outcome:** Slices 1 to 4 have been revised after hands-on use on a phone, not only review on a canvas.

### 2026-12-14 · Android design system started; duties without chips

**Phase:** Design

- Started the Android design system on a new Claude Design canvas: Material 3 Expressive tokens under their Compose names (colours in light and dark, type scale, shapes), with Kicksight values only where the brand needs them. Every board and component reads one shared token file, and each token lists the components that use it.
- Decided: lime (primary) is a fill only; brand type styles are Bold and Black; capitals only on short labels; the Outlined button label is ink; the app icon mark is 48 dp wide, to meet Android's minimum inside the safe zone.
- Formation | List became an M3 Expressive connected button group. The selected option is ink rather than lime, because lime is kept for real actions. surfaceContainer became a neutral grey instead of M3's lavender.
- Static labels no longer look like chips. Pills that cannot be tapped were easy to confuse with M3's tappable chips. Duties are now icon rows in My status, "League · Home" is a muted line, "Added by coach" is a second line and "Only you" is a lock with text. Wireframes for Slices 1 to 4 and SLICES.md were updated to match.

**Tools:** Claude (Claude projects), Claude Design, Compose Material 3 source (androidx), Android developer docs

**Evidence:** [slice 4](Design/Wireframes/slice-04-my-duties.png) · [slices](SLICES.md)

**Outcome:** The design system has its token base, the first components (button, icon, toggle group) and a clear rule for labels before the final layouts start.

### 2026-12-15 · Design system components and a calmer match screen

**Phase:** Design

- Added the components for the match screen of Slices 1–4: info row, shirt number, My status card and What changed card, next to the button, icon and toggle group from the day before. Exported every board as PNG and source to `Design/System/Android`.
- Every colour in a component is now a Material 3 token name (for example `primary`, `surfaceContainer`), so the design inspector shows the same name a developer uses in Compose. The status-only colour tokens were removed; the status cards use Material 3 roles only.
- The neutral "Got it" button changed to ink with a white label in light mode and the reverse in dark mode. The earlier dark grey was only 1.2:1 against cards, below the 3:1 a button shape needs.
- Removed the "Changed" badges and struck-through old values from the screen. They repeated what the What changed card already shows right above them; the card is now the only place for changes, with old values as a "Was …" line. Same reasoning as replacing chips with rows the day before.
- Clearer wording: a substitute reads "Be ready from minute 60" with "Could be earlier or later" below it, and "Not in the squad this match" replaced "this week", because a team can play twice in a week.
- Wrote the design system rules into a reusable, project-independent skill for designing Android apps.

**Tools:** Claude (Claude projects), Claude Design

**Evidence:** [Android design system](Design/System/Android/README.md) · [slice 3](Design/Wireframes/slice-03-what-changed.png) · [slice 4](Design/Wireframes/slice-04-my-duties.png) · [slices](SLICES.md)

**Outcome:** The match screen has all its main components as Compose-ready, token-only designs, and shows each change in one place only.

### 2026-12-15 · Token usage monitoring and a baseline

**Phase:** Setup

- Added `AIWorkflow/TokenUsage`: a daily record of AI token spend, a per-task record, a log of optimization actions, and an analyzer that compares the same kind of task before and after an action. Costs are API-equivalent estimates, because raw token counts mix kinds that differ in price by 10x or more.
- Recorded a baseline from every project session so far: about $224 across 13 threads and 8 project-chat sessions. Half of it is re-reading cached conversation and a third is writing to the cache, so the size of what a conversation carries matters more than what the model writes.
- Decided to measure per task rather than per day for comparisons: a task's cost is the difference in its thread's totals between start and finish, so it does not depend on how many days it spans. Correction rounds per task are recorded as a rough quality check.
- Added a rule to `AGENTS.md` so every agent records task start and finish, and Claude Code hooks that collect local CLI usage when a session ends.
- Started the first optimization, one task per thread with a handoff note. Each optimization has measurable checks (such as a context limit of 200k tokens), so a skipped improvement is reported by the daily run, or flagged at once when a conversation grows past the limit.

**Tools:** Claude (Claude projects), Python

**Evidence:** [token usage](AIWorkflow/TokenUsage/README.md) · [first analysis](AIWorkflow/TokenUsage/analysis/2026-12-15.md) · [actions](AIWorkflow/TokenUsage/actions.md)

**Outcome:** Token spend is measured per day and per task, with a baseline to compare the first optimization against.

### 2026-12-15 · Coach and pitch components

**Phase:** Design

- Added the coach row, the pitch spot and the coach note to the Android design system.
- The pitch spot has a split plate below the picture: shirt number on its own segment, so it is easy to notice, and surname beside it. Only surnames are used, and a long one is cut by width with an ellipsis. Every player gets an equal slot with padding, so a label never touches the pitch edge.
- Coach notes are grey bubbles. A private note carries a lime "Only you" badge, so it stands out from notes to the whole team.
- Added 2 colour tokens for the number segment and removed 5 unused ones.

**Tools:** Claude Design canvas, Claude Code (cloud thread + Remote Control)

**Evidence:** [Android design system](Design/System/Android/README.md) · [pitch spot](Design/System/Android/pitch-spot.png) · [coach row and coach note](Design/System/Android/coach-row-and-coach-note.png)

**Outcome:** The coach row, pitch spot and coach note, the last components listed as coming next, now have boards and source.

### 2026-12-15 · Leaner design threads (optimization A2)

**Phase:** Setup

- The baseline showed the design-system thread was the most expensive per reply, because it carried large generator files, rendered images and git logs in its conversation.
- Split the board generator into one module per board and per component (largest file 10 KB instead of 93 KB). The generated canvas files are byte-identical to before.
- Added "Lean context" rules to `AGENTS.md`: search then read line ranges, no image self-checks, mechanical git and export work in a cheaper subagent, one component per thread from a short handoff file, batched tool calls.
- Logged it as action A2, with a new `reply_cost` check (at most $0.35 per reply, half the baseline) so the daily run reports when a task misses it.

**Tools:** Claude (Claude projects), Python

**Evidence:** [actions](AIWorkflow/TokenUsage/actions.md) · [design system handoff](Design/System/Android/HANDOFF.md)

**Outcome:** The next design-system component can be compared with the baseline under A2.

### 2026-12-16 · Android Match screen for phone and tablet

**Phase:** Design

- Designed one canonical Match screen with every piece of data agreed in Slices 1–4, plus seven state copies and the other screens (formation full screen, debug menu, loading, couldn't load, no upcoming match), for phone and tablet, light and dark.
- Claude drafted the screens overnight and logged each choice with its alternative; the project owner reviewed them the next morning in small groups (38 decisions, M1–M38).
- Key decisions: one column below 840 dp and two columns from 840 dp, never three; team duties as a grid of cards; a calm loading motion (a glow drifting to random spots instead of a skeleton or a fixed loop, to avoid dizziness).
- Screens use only design-system components and tokens; a small lint script fails the render on any raw colour or size.

**Tools:** Claude Design canvas, Claude Code (cloud thread), Python

**Evidence:** [layouts](Design/Layout/Android/README.md) · [decisions](Design/Layout/Android/DECISIONS.md)

**Outcome:** The Android developer has one reviewed reference for the Match screen and its states before the Slice 1 spec.

### 2026-12-19 · Match screen rework: joy and less scrolling

**Phase:** Design

- A designer's review said the Match screen had no joy and took about 3.2 phone screens of scrolling; the rework set out to fix both, phone first.
- Phone: a pitch-green hero with the opponent as headline and a lime You card for the player's status; What changed and Notes became one-line rows that open a sheet and a screen; Lineup | Duties buttons replaced stacked sections.
- Content icons were redrawn in the brand's digit stroke, system icons moved to Material Symbols Sharp, and the old MyStatusCard and WhatChangedCard were removed.
- Tablet: M3 pane widths (360 / 412 dp), each section in its own container on a surfaceContainer window, and a pill app bar like the M3 search bar.
- Claude built and logged its own calls; the project owner reviewed them one at a time, checking each value against Material 3 defaults and the 4 dp grid (decisions M39–M99).

**Tools:** Claude Design canvas, Claude Code (cloud threads), Python

**Evidence:** [layouts](Design/Layout/Android/README.md) · [decisions](Design/Layout/Android/DECISIONS.md) · [design system](Design/System/Android/README.md)

**Outcome:** The Match screen reference shows the match, the player's status and what is new on the first phone screen.

### 2026-12-21 · One repository per part

**Phase:** Setup

- Split the work into one repository per part, so each one has a clean history of its own: this repository keeps the product story (idea, plan, branding, design), and each client and the backend get their own repository with a `Kicksight-` prefix.
- Created [Kicksight-players-android](https://github.com/mohammad-sayed/kicksight-players-android) with its own `AGENTS.md`, `CLAUDE.md` and journey. Removed the placeholder client folders here; the README now links to each part's repository, or says it is to be added later. The coaches get a web app.
- Removed the Apache-2.0 licence: the repositories are public to read, but all rights are reserved.

**Tools:** Claude, Git and GitHub

**Outcome:** A product repository plus a separate, clean repository for the players' Android app.

<!--
Template for new entries. Copy it below the last entry.

### YYYY-MM-DD · Short title

**Phase:** Ideation | Setup | Spec | Design | Android | Backend | Web | iOS | Pilot

- What was done, in one or two lines each.
- Decisions made, and why.

**Tools:** the tools used in this step

**Evidence:** links to specs, PRs, test reports or measurements (optional)

**Time:** elapsed days and hands-on hours (optional)

**Outcome:** what exists now that did not before.
-->
