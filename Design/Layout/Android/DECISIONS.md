# Android App screens: decisions log

Made overnight 15→16 Dec 2026 and reviewed with the project owner on 16 Dec (M1–M38); reworked for joy and less scrolling 17–19 Dec (M39–M99). One line each: **what I chose** · alternative · why.
Drawn on the Claude Design canvas, page **Android App** (new) and one new board **Screen parts** on the Android Design System page.

## Shared groundwork (applies to every slice)

| # | Topic | Chose | Main alternative | Why |
|---|---|---|---|---|
| G1 | Window sizes | Phone **412 × 915 dp** (Compact), tablet **1280 × 800 dp landscape** (Expanded) | 390 × 844 phone; 800 × 1280 portrait tablet | 412 dp is the most common Android phone width; landscape is how tablets sit on a stand, and it's the harder layout |
| G2 | Long phone screens | Frame grows to the **whole scrolling screen** (measured), min 915 | Cut at 915 with a fold line | You review every row; Compose scrolls the same column |
| G3 | System bars | **Not drawn** (status bar, gesture bar) | Draw them | Edge-to-edge insets are code, not design; saves noise |
| G4 | Spacing tokens | **New `--ks-space-xs…xxxl` (4–48 dp)** and **`--ks-layout-*`** (margins 16/24, pane spacer 24, fixed pane 360, content max 640) in tokens.py | Raw px in screens | Your no-raw-values rule; Compose `KicksightTheme.spacing/layout`. M3 margins/spacer values |
| G5 | Library vs patterns | Small reusable UI → **library components** (+1 board "Screen parts"); screen sections → **patterns** on the App page (MatchHeader, SquadSection, LoadingSkeleton, DebugMenu) | Everything as library components | Library stays generic; patterns are Kicksight screen sections imported by every screen |
| G6 | New library components | **TopAppBar, LinkRow, OfflineBanner, SectionHeader, EmptyState, Placeholder, RadioRow** | One board per component | One "Screen parts" board keeps the DS page lean; each still has its own module |
| G7 | Token lint | `python -m app.lint <dir>`: fails on hex, rgb, px or font properties in screen/pattern styles | Manual review | Enforces rule 1 cheaply every render (0 problems now) |
| G8 | Link colour in screens | Screens use `a{color:inherit}` (tokens on the element) | Keep the docs pages' `#151515` | No raw hex anywhere in screen files |

## Slice 1 · Next match

| # | Screen | Chose | Main alternative | Why |
|---|---|---|---|---|
| S1-1 | Scope | **Slice 1 content only**: no positions, no photos, no What changed/coach/duties | Show the full S1–S4 screen | Each slice row shows what that slice ships; later rows add features |
| S1-2 | Squad rows | **SquadRow with `tag=""`** (PositionTag hidden; new optional behaviour) and **initials avatars** | Plain number + name rows like the wireframe | Reuses the component; rows don't change shape when positions/photos arrive |
| S1-3 | App bar | Small top app bar "Next match", **bug_report** button on the right (debug builds only) | `settings` icon (Icons board said settings) | It opens the debug menu, not settings; settings moved to "not used yet" |
| S1-4 | Match header | Layout D: "League · Home" muted line, opponent **headlineMedium**, kickoff **titleMedium**, venue **LinkRow** (underlined, opens maps) | Header in a card | Your layout D decision; underline says "link" without lime text |
| S1-5 | Status card | **MyStatusCard as is** (no rows in S1) | Add captain/duties placeholders | Slice 1 has none |
| S1-6 | Squad headings | "Squad" + "Updated …" right-aligned; groups "Starting eleven", "Bench" as small muted labels, **no counts** | Show "11" / "5" counts | Counts were noise next to the labels |
| S1-7 | Not selected | Full squad shown, no highlight | Hide squad | Slice rule: everyone sees the squad |
| S1-8 | Not announced (phone) | Header + grey status card, nothing below | Empty squad placeholder | The card already explains it |
| S1-9 | Loading | **Skeleton** (static Placeholders in the screen's shape), app bar stays | Linear progress bar / spinner | Matches the wireframe; nothing jumps when data arrives; no shimmer (less motion) |
| S1-10 | Couldn't load / No match | **EmptyState**: 40 dp icon (cloud_off / event_upcoming), headlineSmall, body, Filled S "Try again" | Error red, illustration | Errors pair with icon + words (COLORS.md); no new colour |
| S1-11 | Offline | **OfflineBanner** under the app bar: ink fill, white text, cloud_off, "You're offline · last checked …" | Snackbar; tonal banner | Persistent while offline; Neutral-button colours (no new colour). "Updated" stays on the squad (two timestamps) |
| S1-12 | Debug menu | Full screen: back arrow, title + subtitle "Debug builds only"; sections Player / Match / Environment (Clock, Network) / Preset changes; **RadioRow** choices; preset row with Text button "Apply"; Outlined "Clear cached data" | Bottom sheet; collapsible sections like the wireframe | Simple; collapse when later slices make it long. Wireframe NEW/S1 tags are annotations, so dropped |
| S1-13 | Radio colour | Selected ring + dot **onSurface**, not primary | M3 default primary | Lime is a fill only; a thin lime ring is 1.5:1 on white |
| S1-14 | Tablet layout | **Two panes**: left fixed 360 dp (match header + My status), right = Squad with **Starting eleven and Bench side by side**; no pane containers | One wide centred column | Whole squad fits without scrolling; white space instead of cards |
| S1-15 | Tablet, not announced | Right pane keeps "Squad" with "Not announced yet" | Single centred column | Keeps the layout stable between states. Weakest call tonight, happy to change |
| S1-16 | Tablet debug menu | Full screen, content in a centred 640 dp column | Side sheet over the screen | Debug-only; cheapest clear layout |
| S1-17 | Tablet empty/error | EmptyState centred in the window | Two panes with placeholders | Nothing to split |
| S1-18 | Navigation | **No nav bar / rail** | Rail on tablet | Slice 1 has one destination |
| S1-19 | Dark mode | Starting eleven, phone + tablet | Bench in dark | The lime card is the hardest dark-mode case |
| S1-20 | Prototype links | Bug button → Debug menu, back → Starting eleven, Try again → Loading (work in Play) | No links | Cheap, lets you click through |

## Restructure (16 Dec, ~01:30): one canonical screen + states instead of per-slice rows

Your note at 01:24: no screen set per slice; one Match screen with all agreed data, duplicated per status, never a list
shown without its tabs and squad. Done on the canvas (version 1797381267-2ee7). The Slice 1 rows (S1Phone*/S1Tablet*, 20
screens) are removed; their decisions above still hold where the canonical screen kept them (layout D, two-pane tablet,
skeleton, empty states, offline banner, radio colour, no nav rail). Slice 2 was in progress and was folded in, never published.

| # | Topic | Chose | Main alternative | Why |
|---|---|---|---|---|
| R1 | Page structure | **1 · Match screen (canonical)**: phone + tablet, light + dark. **2 · States**: 8 full copies, title = what differs from 1. **3 · Other screens**: full-screen formation, debug menu, loading, couldn’t load, no match | Per-slice rows | Your rule; a developer reads 1 for the common layout, then only the differing title |
| R2 | Canonical data | You are **D. Weber: starter, captain, free kicks**, private + team note, What changed with one item per group, 4-2-3-1, Formation tab | A plainer “typical” week | Shows every section and row type at once |
| R3 | Section order | Header · What changed · My status · Coach · Squad · Team duties · Notes for the team | Notes under My status | Your prototype round (14 Dec) |
| R4 | States | 2.1 List tab · 2.2 Bench (E. Roth: RW planned, ready from 60, own note) · 2.3 Not selected (H. Berger, team note only) · 2.4 Not announced · 2.5 Just announced · 2.6 Nothing new, no notes · 2.7 5-3-2 · 2.8 Offline | One per slice feature | Each is a status the app really shows; secondary content follows the rules (e.g. no What changed card offline) |
| R5 | What changed in states | Shown only in 1, 2.1, 2.5, 2.7; hidden in bench / not selected / offline | Same card everywhere | Keeps each state realistic; the title says when the card is missing |
| R6 | Tablet layout | Left pane 360: header, What changed, My status, Coach. Right: Squad (pitch 392 + bench beside it), then Team duties and Notes side by side | Notes in the left pane | Team things stay with the team; the screen scrolls (1190 dp) |
| R7 | Tablet full screen | **Standard side sheet**, always shown, bench + team duties, no button, no close, no scrim | Modal sheet like phone | M3 for Expanded width; the pitch keeps 920 dp |
| R8 | Phone full screen | Landscape 915 × 412 (phone turned); “Bench & duties” button opens the modal sheet (3.2) | 800 × 360 | Same phone as the portrait frames |
| R9 | Team duties row | **New library component DutyRow** (Screen parts board): duty 128 dp column (+ “Added by coach”), Avatar with C, name; yours = ring + bold “· You” | Blue fill like the wireframe | Same “you” sign as the squad rows; no new colour |
| R10 | Debug menu | One complete menu: Player, Match (+ Formation), **Duties and notes** (captain, set pieces, coach-added duty, notes), Environment, 7 presets, **Mark all as seen**, Clear cached data; all sections open | Collapsible sections (wireframe) | Developer reference shows every option; collapse is an implementation detail. Your call |
| R11 | Loading skeleton | Now ends with the Formation/List switch and the pitch (tablet: pitch + bench rows) | Keep Slice 1 rows | Matches the default view, nothing jumps |
| R12 | One squad source | pitch.py holds the 16 players, formations, usual positions and team duties for boards and screens | Separate mock lists | Pitch, list, sheet and duties can’t disagree |
| R13 | Squad changes | Bench = Krause 12, Wolf 14, Roth 15, Vogel 16, Kraus 18; **B. Wolf replaces C. Vogel at CB** in 3-5-2 and 5-3-2 (Vogel’s usual position is RW); B. Yilmaz removed; J. Wagner is **J. Wagner-Lindqvist** everywhere (long-name test) | Keep the board’s old bench | The DS boards and the screens now show the same team |
| R14 | Starting order in List | GK first, then back to front, each line right to left (RB before LB) | Shirt-number order | How line-ups are read; matches the wireframe |
| R15 | Formation in the header | SectionHeader **figure** prop: “4-2-3-1” in headlineMedium Emphasized on the right, Updated under “Squad” | Separate component | One header component for all sections |
| R16 | Pitch at any size | PitchBoard and FormationScreen compute spots from the data in their scripts (width/height props) | Fixed 328 / 800 dp boards | Phone 380 dp, tablet 392 dp, landscape 915 and 1280 all from one rule |
| R17 | Photos | Profile pictures everywhere (squad rows got a photo prop); no-photo players show initials | Silhouette placeholder | Wireframe decision; initials already decided for Avatar |
| R18 | Coach on tablet | Coach rows pulled out by one spacing token so “Coach” lines up with the header | Leave the 16 dp inset | Alignment, still no raw value |

### Noticed, not changed
- The ToggleGroup switches its highlight on tap but doesn’t swap the content in Play; the List tab is screen 2.1.
- Line of five on the phone pitch cuts surnames (“Bran…”), as accepted on 15 Dec; full names are in the List and full screen.
- Tablet Match screens are taller than the window (1190 dp): the left pane is long because What changed sits there.

## Morning review with the project owner (16 Dec

Agreed changes (applied in one go after the review):

| # | Topic | Decided | Replaces |
|---|---|---|---|
| M1 | Wording | **Columns**, not panes: the tablet Match screen is the phone screen reflowed into columns. "Pane" is kept for real panes (future match list + detail) | "panes" in R6/S1-14 |
| M2 | Breakpoints | Window size class values (600 / 840 / 1200) applied to the **Match screen's own width** (not the window), so it works inside the future list-detail: < 840 one column (Medium: centred, max 640), ≥ 840 two columns | Window-based layout |
| M3 | Two columns only | Left: header, What changed, My status, **Coach** (same order as the phone). Right: Squad (Formation/List + pitch), Bench (beside the pitch when there is room, else below), Team duties, Notes. 3-column idea dropped until the match list exists | R6 (Coach in left pane, duties+notes side by side) |
| M4 | Scrolling | Each column scrolls on its own | R6 whole-screen scroll |
| M5 | Bench | Own block outside the Formation/List switch; the switch changes only the starting eleven; List tab no longer repeats the bench (phone too) | Bench inside both tabs |
| M6 | Containers | None around columns (white space + section titles); only real panes get containers later | — |
| M7 | Pitch | Keeps its ratio; width capped (~440 dp) at every width | Pitch grows with column |
| M8 | Section order | What changed stays **above** My status (reviewers suggested status first; the project owner: no) | — (R3 kept) |
| M9 | Not-selected / bench users | No special default tab; squad shows only the match squad (starting eleven + bench), never the non-selected players | — |
| M10 | "Since you looked" + New dots | Deferred to a later slice | — |
| M11 | Point 2 (portrait) | Covered by M2: an 800 dp portrait tablet is Medium, one centred column | G1 landscape-only |
| M12 | Squad data (R13) | Kept: one squad source for boards and screens | — |
| M13 | Debug menu (R10) | Kept: every section open | — |
| M14 | Tablet full screen (R7) | Kept: always-shown side sheet with bench + team duties; no Coach in it | — |
| M15 | What changed in states (R5) | Rule: shown whenever there are unseen changes, whatever the status. Add it to 2.2 Bench ("You: AM → Bench") and 2.3 Not selected (one calm line). **Not when offline** (2.8): changes may have been reverted meanwhile, so only show them once online. 2.6 stays the no-card example | R5 |
Sketches + review: android-app/review/ (match-columns-by-width.png, sketch-review-2026-12-16.md).

## Remaining decisions review (16 Dec

| # | Topic | Decided | Replaces |
|---|---|---|---|
| M16 | Phone frame (G1) | Follow the size Android designers use by default: **412 × 892 dp**, the Material 3 Design Kit phone (Android Studio's reference phone is 411 × 891). Small-phone (360 dp) check noted for the later sizes/tablet round. Tablet frame unchanged until the tablet review | 412 × 915 |
| M17 | Long phone screens (G2) | Kept: frame shows the whole scroll; **add a thin fold line at the phone height** (892) | — |
| M18 | System bars (G3) | Kept: not drawn; README line: apps targeting Android 15 (SDK 35) are forced edge-to-edge, insets are a code task | — |
| M19 | Page structure (R1) | Kept: 1 canonical, 2 states, 3 other screens | — |
| M20 | Tokens (G4) | Kept spacing xs…xxxl. Layout tokens follow M1/M2/M7: `columnGap` 24, `columnLeft` 360 (rename from pane*), new `twoColumnMin` 840 and `pitchMax` 440; margins 16/24 and contentMax 640 kept | paneSpacer / paneFixed names |
| M21 | Library vs patterns (G5) | Kept: library = generic UI (future `designsystem` module), patterns = Kicksight screen sections (feature-module composables) | — |
| M22 | New library parts (G6) | Kept: one "Screen parts" board, a module each | — |
| M23 | Token lint + links (G7, G8) | Kept: lint on every render, links inherit colour | — |
| M24 | Canonical data (R2) | Kept: D. Weber, starter + captain + free kicks, every row type shown | — |
| M25 | States (R4) | Kept with M5/M9/M15 changes; **2.5 Just announced dropped** (near-identical to 1), so seven states | R4 eight states |
| M26 | List order (R14) | Kept: GK, then back to front, each line right to left | — |
| M27 | Photos (R17) | Kept: photos everywhere, initials fallback | — |
| M28 | Formation in Squad header (R15) | Kept: SectionHeader `figure` prop; no counts on Starting eleven / Bench | — |
| M29 | Pitch at any size (R16) | Kept, capped at `pitchMax` 440 (M7) | — |
| M30 | Phone full-screen formation (R8) | Kept (landscape + "Bench & duties" modal sheet); frame becomes **892 × 412** (M16 turned) | 915 × 412 |
| — | Team duties row (R9) | **Open**: the project owner rejected the duty-first DutyRow. Options sheet review/duty-row-options.png (1a player first + duty right, 1b player first + duties under name, 2 grid with icons) | R9 |
| M31 | Team duties layout (R9) | **Grid of duty tiles** replaces DutyRow: big duty icon (40 dp), duty word, then small picture (24 dp) + name side by side; "You" = ring + bold "· You". **No captain "C" on the pictures here.** Columns adapt to the section width: 2 on phone by default, more when wider (min tile width as a layout token, ~160 dp; Compose: non-lazy adaptive grid, since it sits inside a scrolling column) | R9 DutyRow |
| M32 | "Mark their no. 10" | It's a **team note, not a duty**: moves to "Notes for the team" in mock data | Coach-added duty example |
| — | Duty icons vs illustrations | **Parked (design task, his call later)**: custom football icons or small illustrations to bring joy. Canvas uses Material stand-ins until then | — |
| M33 | Coach-added duties | **Kept as a feature**; example duty is now **"Wash jerseys"** ("Added by coach") | "Mark their no. 10" |
| M34 | Loading (R11) | **Loading motion replaces the skeleton** (first launch / nothing cached only): Kicksight K mark (no disc) breathing in the centre (2 s each way), "Loading the next match" under it, and one **soft, blurry lime ball of light drifting slowly to random spots** (new spot every ~3–5 s, spring easing, no loop, no circles: avoids dizziness) whose faint glow spreads over the whole screen. Still when Remove animations is on. Club crest takes the K's place once the parked club-crest feature exists. Canvas approximates the random drift with CSS; Compose: Animatable offset to random targets with a spring | S1-9 / R11 skeleton |
| M35 | Offline (2.8) | Kept: persistent banner, not a snackbar; colours switch to M3 `inverseSurface` / `inverseOnSurface` | onSurface/surface swap |
| M36 | Section alignment (R18) | One rule for phone and tablet: section content lines up with the screen margin; applied lightly (tablet review later) | tablet-only pull-out |

**Review complete (16 Dec ~13:00). Parked for his MVP call: club crest upload; duty icons vs illustrations.**

## Follow-ups after the review (16 Dec ~13:10)
- **M37 Tablet 2.4 Squad not announced:** the right column drops the Squad title and shows a centred EmptyState instead (groups icon, "Squad not announced yet", "The squad, team duties and notes appear here as soon as the coach publishes them."). His request. Tablet only (it avoids a huge empty right column); phone 2.4 stays as is (his call, 16 Dec 13:22). The groups icon is a stand-in: he plans an illustrative image there later.
- **M38 Team duties in cards:** each DutyTile is an M3 filled card (surfaceContainerHighest, cornerMedium 12 dp, no elevation, padding m/s); the grid gets an 8 dp gap both ways. Applies to the Match screen, the full-screen side sheet and the Screen parts board. His request ("for better visualization").

## Joy and scrolling rework (17 Dec)
Designer feedback: "no joy" and too much scrolling (phone Match screen measured 2840 dp = 3.2 screens; Team duties at 2.3, Notes at 2.8). Sketches: review/joy-scroll/. Phone first; tablet stays interim.

| # | Topic | Decision | Replaces |
|---|---|---|---|
| M39 | Matchday hero | Top of the Match screen is a **pitch-green (#2E4A3B) hero**: top app bar on green, lime "Matchday in N days" chip, date + kickoff large in Big Shoulders Display, opponent · home/away · venue under it. Brings joy through colour block + bold type; the rest of the screen keeps its white space | MatchHeader on white |
| M40 | "You" card | **Lime card overlapping the hero's bottom edge**: big shirt number (Big Shoulders), "You're starting.", position · Captain, "Your duty: …". Replaces MyStatusCard in this spot; other statuses (bench, not selected, not announced) still need their wording/colour (tone: Encouraging) | MyStatusCard |
| M41 | What changed | **Folded to one line** ("3 changes since Fri · 1 for you", red dot, chevron) that opens the detail | WhatChangedCard (360 dp) |
| M42 | Notes | **Notes row** under What changed: "NOTES" title, **"N new" badge** (clears once opened), latest line as preview, chevron → **new Notes screen** with "Team" (coach notes, dated, new dots) and "Just for you" (private). Future home for team discussion | NotesSection at the bottom |
| M43 | Lineup / Duties | **M3 segmented button, two segments: Lineup | Duties**, swapping the content below. Not tabs, not jump chips (a selected chip that only scrolls is false UX). Max two segments; anything that grows gets a row that opens a screen (as Notes) | Squad, Team duties stacked |
| M44 | Squad header | Kept as it was: "Squad", "Updated …", **big formation figure (4-2-3-1)** | — |
| M45 | Formation/List switch | **No second segmented group.** A chip in the **top-right corner** of the lineup, naming the view you switch to: on the pitch "☰ List" + full-screen button; in List view "Pitch" with a **new custom portrait-pitch line icon** (24 dp, outlined like Material Symbols; add to icon library). Full screen only in Formation view | ToggleGroup Formation, List |
| M46 | List view rows | Label **"STARTING XI"** (not "Starting eleven"). Row: **shirt number, photo, name, position tag**. Number column right-aligned and exactly 2 digits wide; number→photo gap = photo→name gap = 12 dp, measured from the ring's outer edge; **left padding = right padding** | SquadRow order (photo first) |
| M47 | "You" in rows | **Keep the agreed ring**: Avatar lime+ink ring, captain C on the photo, bold name + muted "· You"; no lime row fill | — |
| M48 | Bench | Below both views, outside the switch (M5 kept), **same row style as Starting XI**, "Usual positions" meta. Label placement must match Starting XI in List view | SquadRow bench |
| M49 | Coach | **Coach section with its title, as today (CoachSection, ~90 dp), placed above the Lineup \| Duties segmented button** (his pick "4b", sketch review/joy-scroll/coach-above-segments.png). Visible on both segments. **Place replaced by M51** (under Starting XI, above Bench) | CoachSection above Squad |

Open for the build: which states (2.x) change; Notes screen as a new "3 · other screens" entry.

Follow-ups, 17 Dec ~12:40:
- **M49 Coach:** the Coach section with its title, as today (~90 dp), sits **right above the Lineup | Duties buttons** (his pick 4b; sketch review/joy-scroll/coach-above-segments.png).
- **M50 Squad naming:** the squad = Starting XI + Bench. **Drop the "SQUAD" title** (the Lineup button names the area). The pitch/list heading is **"STARTING XI"**, with the big formation (4-2-3-1) and "Updated …" on the same line. **"BENCH"** is an equal heading below it. Both headings sit outside their cards in both views, and the Pitch/List chip stays in the top-right corner of the pitch or list. Replaces M44 / M28's "Squad" header.
- **M51 Coach moved (replaces M49's place, 12:46):** the titled Coach section now sits **directly under the Starting XI (pitch or list), above the Bench**, so it appears only when Lineup is selected. The first screen now reaches the pitch's top half. Preview: review/joy-scroll/preview-phone-m39-m51.png.
- **M52 Coach row style (12:46):** the Coach row uses **the same row style as Starting XI / Bench**: grey card, same height and padding, the photo in the same column as the players' photos (the number column stays empty), then the name, with no position tag. Preview: review/joy-scroll/preview-phone-m39-m52.png.
- **M54 What changed detail (12:50, build thread):** tapping the What changed line opens an **M3 modal bottom sheet** (drag handle, "What changed" title, the change list; yours first with the red dot). It expands to full height if the list is long. Not its own screen; Notes stays a screen because it grows into team discussion.
- **M53 Coach icon (12:50):** the coach's empty number slot shows a **new custom "tactics clipboard" line icon** (a clipboard with a small X, an arrow and an O; 24 dp; same style as the new pitch icon; ink colour, right-aligned like the numbers). Not a whistle, because on match day a whistle means the referee. Add it to the icon library. Material "assignment" can stand in until it's drawn. TalkBack still reads "Coach, M. Keller". Sketch: review/joy-scroll/coach-icon-clipboard.png (rough; refine the drawing in the build).
- **M55 Coach icon sizing (refines M53, 12:54):** the tactics clipboard matches the shirt-number typography. Box = a two-digit Big Shoulders number at the row's size (24 sp: **16 × 20 dp**). Outline **2.6 dp** (the digits' stroke), nearly square corners like the font, clip tab inside the box, sitting on the numbers' baseline and right-aligned in the number column. Play inside = **X and O only** (version A; at this size an arrow turns into a smudge). Sketch: review/joy-scroll/coach-icon-number-matched.png.
- **M56 Dark mode (13:03, build thread):** the hero and the You card **look the same in dark mode as in light**: pitch #2E4A3B hero (fixed token) and lime primary card with onPrimary ink, on the black screen. No new tokens. Sketch: review/joy-scroll/hero-you-dark-mode.png (Dark A).
- **M57 You card per status (13:06, build thread):** same layout for every status (big number when you have one, bold line, two short lines, Encouraging tone); **colour follows status**: lime fill = starting, surface + lime outline = bench, grey surfaceContainer = not selected, surfaceContainerHighest = not announced (same mapping as MyStatusCard). Not announced shows a **custom brand-style hourglass** in the number slot (sketch review/joy-scroll/hourglass-brand-style.png B, 13:08: box of a two-digit number, digit stroke, ink outline with **lime sand**; his pick over ink sand; the one two-colour custom icon). Sketch: review/joy-scroll/you-card-states.png (A).
- **M58 Tablet (13:13, build thread):** **no Lineup | Duties segmented buttons on tablet** (T2); they stay on phone. Left column: hero, You card, What changed line, Notes row. Right: STARTING XI · 4-2-3-1 heading + pitch; beside it Coach, Bench, Team duties (2-column tile grid); the right column scrolls. Sketch: review/joy-scroll/tablet-options-m57.png (T2). **Refined 13:17 (his rule): adaptive.** If the right column has room for a strip beside the pitch (pitchMax 440 + columnGap + two duty tiles 2 × dutyTileMin 160 + 8 dp gap, about 792 dp; true on the 1280 dp tablet), show Coach, Bench and Team duties in that strip and **no segmented buttons**. Otherwise **bring the Lineup | Duties buttons back** (as on phone), with Bench under the pitch.
- **M59 Duty grid columns (13:18, his note):** the Team duties grid must fill its width with **2 or 3 columns** (adaptive, tiles at least dutyTileMin 160 dp), never a single column span, on the tablet Match screen **and in the full-screen pitch's side sheet**. **Refined 13:24 (his rule):** columns = how many 160 dp tiles fit in the grid width including the 8 dp gaps, n = floor((width + gap) / (160 + gap)); then every tile gets the same width (width − (n − 1) × gap) / n, so gaps stay equal and no space is left over. Tile content is centred (big icon, duty name, profile picture + name as today). "Centred" = the content inside each tile (13:25); a half-full last row starts at the left. This is what Compose LazyVerticalGrid(GridCells.Adaptive(160.dp)) does.

## Build of the joy rework (19 Dec): my calls, to review with the project owner
He asked me to decide alone and discuss afterwards. Everything below is reversible.

| # | Topic | My call | Why |
|---|---|---|---|
| M60 | Hero colours | Hero content is drawn in the **dark colour scheme** on ks pitch in both modes (white text, lime chip); TopAppBar gets `container="none"` on it | M56 said no new tokens; Compose: `MaterialTheme(colorScheme = darkScheme)` around the hero |
| M61 | Venue | Stays a **LinkRow** (tap = directions) under the match line, inside the hero | Keeps the Slice 1 directions link; costs 48 dp |
| M62 | Tablet hero | A card (corner extraLarge) at the top of the left column under the plain app bar; date in **displaySmall** (36) | displayMedium overflowed the 360 dp column |
| M63 | List cards | Starting XI list, Coach and Bench sit in cards of **surfaceContainerHighest** (the Kicksight card grey), corner large; also the What changed sheet | surfaceContainerLow is still M3 lavender; on surfaceContainer the initials circles vanish |
| M64 | Lineup \| Duties | Reuses **ToggleGroup** as is (ink selected, grey unselected), not the lime of the sketch | One component for every view switch; lime stays for actions and "you" |
| M65 | Headings | New SectionHeader `look="brand"`: titleLarge Emphasized in capitals: STARTING XI, COACH, BENCH, TEAM DUTIES, Notes screen headings | Matches the sketches; TalkBack reads normal case |
| M66 | Row numbers | Shirt number brand 900 at 24 in a **2ch** column, right-aligned; Avatar in a 50 dp slot (5 dp ring room each side) + 12 dp gaps, so M46's gaps hold from the ring's edge and pictures line up | M46/M55 |
| M67 | What changed line | "4 changes since Fri · 2 for you" (labelLarge Emphasized), 8 dp **error** dot, outlined card (outlineVariant), 48 dp | Dot + words, never colour alone |
| M68 | What changed sheet | **No "Got it" button**: opening the sheet marks the changes as seen; the line leaves when the sheet closes. Groups For you (red dot), Match, Squad; InfoRows | Same rule as the Notes badge; one less button |
| M69 | Notes | NotesRow: NOTES in brand capitals, "N new" badge (M3 large badge, error/onError), latest line as preview. Notes screen: **TEAM** (newest first, dated, new dot) then **JUST FOR YOU** ("Only you and the coach see these"). CoachNote gained `when` and `isNew` | M42 |
| M70 | You card words | From the you-card-states sketch: "You're starting." / position · Captain / "Your duty: free kicks"; bench "Usually RW · be ready from minute 60" / "Stay warm, your chance can come."; not selected "Not in the squad this time." / "Your support still counts on matchday." / "The lineup is below."; not announced "Squad not announced yet." + one line. Number 52 sp | M57, Encouraging tone |
| M71 | Not announced | Phone: Notes row shows (team notes exist). Tablet empty state now says "The squad and team duties appear here…" (notes live in the left column) | Brief: Notes row stays if notes exist |
| M72 | Numbering | 2.1 List, **2.2 Duties selected (phone only)**, 2.3 Bench … 2.8 Offline; 3.1/3.2 full screen, **3.3 What changed sheet**, **3.4 Notes screen**, 3.5 Debug … 3.8 No match | Screen list he approved |
| M73 | Offline banner | Inside the hero it takes the dark scheme's inverse colours (light banner on green) | Follows from M60 and M35 |
| M74 | Old parts | MyStatusCard and WhatChangedCard stay in the library (boards unchanged) but the Match screen no longer uses them. Patterns MatchHeader, SquadSection, NotesSection keep their names with new content; new pattern WhatChangedSheet | Remove them later if he agrees |
| M75 | ViewChip | M3 assist chip: 32 dp, corner small (8 dp), surface fill + outlineVariant, 20 dp icon. On the pitch it sits left of the full-screen button | M3 chip shape (the sketch drew a pill) |
| M76 | Custom icons | Drawn in the Material Symbols grid: `pitch`, `tactics_clipboard` (16 × 20 dp box, 2.6 dp stroke, X and O, right-aligned), `hourglass_frame` + `hourglass_sand` (lime layer), plus Material's `list` | M45, M53/M55, M57 |

## Review of M60–M76 with the project owner (19 Dec)
- **M60 kept** (13:02): hero drawn in the dark colour scheme on pitch green in both modes. Build note: light status bar icons over the hero.
- **M77 Tablet top app bar (his rule, 13:02):** on tablet the top app bar spans **only the first (left) column**, not the full width. Later, in a list-detail layout (list of matches/events), the app bar spans the list pane only, not list + detail. To apply on the canvas with the other review changes.
- **M61 changed** (13:29): venue = plain row (pin icon, venue name, no underline, no open-in-new) with a trailing **tonal "Directions" button** (option E, review/match-review/venue-row-options.png). "For now": D (trailing Directions icon button) is the fallback if long venue names wrap too often.
- **M62 kept** (13:36): tablet hero stays a rounded card under the app bar (option A, review/match-review/tablet-hero-options.png), because it also works in a future list-detail pane.
- **M78 Hero headline (his call, 15:10; replaces M39 time-first):** the **opponent is the headline**, with the "vs" prefix as before ("vs FC Linden", Big Shoulders 45 sp, max 2 lines, auto-size down to ~34 sp via TextAutoSize.StepBased). Date + kickoff on their own bold line under it (Big Shoulders ~26 sp); "Home/Away" in the muted line. Sketch: review/match-review/hero-headline-options.png.
- **M63 kept** (15:12): list cards in surfaceContainerHighest, corner large.
- **M64 kept** (15:13): Lineup | Duties uses the ink ToggleGroup, not lime.
- **M65 kept** (15:15): brand headings (Big Shoulders capitals, stored normal case).
- **M66 kept** (15:16): number column 2 digits, avatar in 50 dp slot, 12 dp gaps.
- **M67 kept** (15:17): What changed line as built (red dot + words, outlined card, 48 dp).
- **M68 changed** (15:36): the What changed sheet **gets a "Got it" button** at the bottom. Tapping it or dismissing the sheet both mark the changes as seen, and the line **disappears** (no quiet state; the screen itself already shows the current match data).
- **M69 changed** (15:52, his layout notes for the Notes screen): note **date + time in the bottom-right corner** of each note; **new dot in the top-right corner**; **drop the "Only you" tag** on private notes (the JUST FOR YOU heading says it); the hint "Only you and the coach see these" becomes a **subtitle under JUST FOR YOU**.
- **M79 Relative time format (his rule, 15:55):** "Today · 21:42", "Yesterday · 21:42", earlier "Fri 18 Dec · 21:42". Used on notes (M69). Proposed: one shared formatter for every timestamp (also "Updated …" on Starting XI, What changed); add the year only if not the current year.
- **M80 New dots (15:57):** opening Notes clears the row badge at once; the per-note dots stay for that visit and are gone on the next one. Idea for later (team discussion): a "New" divider instead of dots. Avoid timed fades (accessibility).
- **M70 changed** (16:05): You card = big number (or hourglass) + bold title + **InfoRows (icon + text) as in the old MyStatusCard**. Starting: AM Attacking mid / C Captain / ball Free kicks. Bench: RW Usually right wing / timer "Be ready from minute 60" (Could be earlier or later) / muted "Stay warm, your chance can come." Not selected: heart "Your support still counts on matchday." / eye "Come along and get a feel for the real match."; "Plans can change on matchday, so stay ready." held back until a coach setting for late squad changes exists (his scope call). Not announced: as built. Sketch: review/match-review/you-card-rows.png.
- **M81 Icon style (his note, 16:06):** all icons should look consistent with the brand typography, like the brand-style hourglass (digit stroke, near-square corners). Scope to settle (system icons vs content icons).
- **M81 scope (16:19):** brand drawings for content icons (clipboard, pitch, hourglass, ball, timer, heart, eye, duty icons); **Material Symbols Sharp, heavier weight** for system icons (back, menu, chevrons, close, full screen, directions).
- **M71 kept** (16:19).
- **Parked idea (his, 16:19):** a short celebration animation on the You card when the player is selected (starting or bench). My notes: play once, the first time the player sees the announcement (not on every open); smaller for bench; none for not selected; brand style (lime confetti or a ball bounce, not an emoji); off when the system "Remove animations" setting is on. Design later.
- **M72 kept** (16:20): screen numbering as built.
- **M73 kept** (16:22): offline banner in the hero uses the dark scheme inverse colours.
- **M75 kept for now** (16:27): ViewChip as built, incl. its place in the list card (he saw the ~40 dp band above the first player; heading-row placement declined for now, sketch review/match-review/view-chip-placement.png).
- **M76 kept** (16:27); with M81 the custom icons become a brand icon set: also draw ball, timer, heart, eye and the duty icons when applying; "list" and other system icons move to Material Symbols Sharp.
- **M74 decided** (16:28): **remove MyStatusCard and WhatChangedCard** (components + boards); they stay in git history (a8339a2). InfoRow, ShirtNumber etc. stay.

## Applying the review (19 Dec)
My calls while applying, to check with him:
- **M82 Headline case:** "vs TSV Beispielhausen" is written as the club writes it (no capitals), as in the later sketch you-card-rows.png; the date + kickoff line stays in capitals. A long name (over 20 characters) steps down to displaySmall; Compose does this with TextAutoSize.
- **M83 Sharp weight:** system icons use Material Symbols Sharp at **weight 600**; its stroke (106/960) is the closest to the digit stroke of the brand icons (104/960). 700 is 126.
- **M84 Brand icons drawn:** ball (pentagon + seams), stopwatch, heart (filled), eye, penalty (goal + spot), corner flag (flag + corner arc), free kick (a wall of three players), jersey wash (shirt + drop); pitch redrawn at the brand stroke. First versions: easy to redraw.
- **M85 Got it button:** the neutral (ink) Button, full width, the same as the old card's Got it.
- **M86 Mock times (M79):** the mock "today" is Fri 5 Mar: "Updated today · 21:42", "4 changes since yesterday", sheet "Since you last looked: Yesterday · 18:10", notes "Today · 21:42", "Tue 2 Mar · 19:05".
His notes during the apply (16:37 and 16:48):
- **M87 Side sheet duties (his bug):** in the tablet full-screen formation the Team duties grid showed one tile per row (360 dp sheet minus padding left less than two 160 dp tiles). The side sheet is now **400 dp** (the M3 maximum) on tablet and on the phone's landscape sheet, so two tiles fit (M59).
- **M88 You card number:** the shirt number is taller, as in the sketch: **brand 900 at 64 sp** (was 52). He will say if it should be bigger.
- **M89 Number slot on top (his rule):** the number, and any icon that takes its place (the hourglass, now 56 dp to match the number's height), always sits at the **top** of the You card, however long the card gets.
Noticed, not changed: the tonal Directions button uses secondaryContainer, still the M3 default (lavender) on the green hero; a brand value for it may be worth a look.

## Match screen follow-ups (19 Dec)
His three notes (17:00), each agreed one at a time and applied at 17:07:
- **M90 Directions = outlined (his call, 17:01; replaces the tonal button of M61):** the hero's Directions is the library OutlinedButton, size s (40 dp), directions icon, onSurface label, outlineVariant border, drawn in the dark scheme on the pitch green. Removes the M3-default lavender (secondaryContainer) and matches the Buttons board, which already used Directions as its outlined example.
- **M91 Ball redrawn (his note "looks like a driving wheel", pick 17:03):** five straight spokes from centre to rim read as a wheel. New ball: solid centre pentagon + five rim patches merged into the 104-unit ring, no thin seams (seams would be ~1 dp at 24 dp and break the 104/960 stroke rule). Options sketch: review/match-followups/ball-icon-options.png.
- **M92 Corners left vs right (his note, OK 17:05):** `corner_flag` = left corner (pole left, arc into the pitch on its right); new `corner_flag_right` = the same drawing mirrored. Team duties: "Corners, left" / "Corners, right". Build note: both drawables `autoMirrored = false`, or right-to-left languages swap them. Sketch: review/match-followups/corner-left-right.png.
- **M93 You card padding (his 4 dp rule, 17:16):** padding is one token on all sides: **16 dp on phone and tablet** (space-l). 17:23: tablet first got 24 dp, then back to 16 at his call, because the M3 card spec keeps card padding at 16 on every size (only the window margin grows to 24). Content hugs its edges so the padding is the visible space: the number is trimmed to its digit height (Compose `LineHeightStyle(trim = Both)`, includeFontPadding false) and starts at the left of its two-digit slot; InfoRow min height 32 → **24 dp**, rows **8 dp** apart (space-s; What changed sheet 4 dp). Was 16/20 with ~36 dp visible on the left and ~27 at the bottom. Sketch: review/match-followups/you-card-padding.png.
- **M94 Tablet left column (his OK 17:24/17:25, M3 pane defaults):** 360 dp in Expanded windows (840–1199 dp, token columnLeft) and **412 dp from 1200 dp** (new token columnLeftLarge); the 1280 dp tablet frames use 412, so the hero card is as wide as the phone's You card (380 dp). Source: Compose PaneScaffoldDirective (DefaultPreferredWidth 360, DefaultPreferredWidthXL 412). To keep two duty tiles per row in the strip beside the pitch (316 dp inside), **dutyTileMin 160 → 152 dp** (his pick of three; alternatives were pitch max 400 or duties below the pitch).
- **M94 follow-up (his bug, 17:26):** duties still showed one tile per row: the right column's desktop scrollbar (about 15 px) ate the margin. Tablet columns now scroll with no scrollbar gutter (scrollbar-width: none), which matches Android, where scrollbars overlay and take no width.
- **M95 Tablet You card below the hero (his ask, OK 17:29):** on tablet the You card no longer overlaps the green hero card; it sits 12 dp (space-m) below it at full column width, followed by What changed and Notes, 12 dp apart. Hero card padding 24 dp all round (the 48 dp overlap allowance is gone). Phone keeps the overlap.
- **M96 Duty tile "You" (his note 17:31, his layout 17:33):** your tile = Row(24 dp picture with your ring, Column(bold name, "You" in bodySmall onSurfaceVariant)), so a long name keeps the width and is cut with "…". The first try (You on a centred line of its own) looked bad. On a coach-added duty, "Added by coach" stays under the row. TalkBack unchanged.
- **M97 Tablet section containers (his ask 17:38, refs: M3 list-detail / Reply, OK 17:40):** the tablet window is surfaceContainer; Starting XI, Coach, Bench and Team duties each sit in their own surface container (corner large, 16 dp padding; patterns keep their 16 dp side inset), 24 dp apart (also between Starting XI and the strip). Their list cards drop their fill inside a container (SquadSection/CoachSection `contained`). Left column: hero, You card, What changed and Notes on the background; NotesRow gets `container = surface` there; the app bar has no fill. dutyTileMin 152 → **144 dp** so duties stay two per row (inside width ~300 dp). Sketch: review/match-followups/tablet-section-containers.png. Checked in the viewer: two tiles per row.
- **M98 Tablet match column + pill app bar (his ask 17:45, ref: M3 search bar):** the whole match column (hero card, You card, What changed, Notes) sits in ONE surface container (corner large, 16 dp padding); NotesRow inside it is back to surfaceContainer. The top app bar is a 56 dp surface pill (corner full; TopAppBar container = pill) above it, 24 dp gap, 16 dp from the window edge. Pill colour surface, not surfaceContainerHigh (still the M3 lavender default). Side effect: the hero headline now wraps to two lines for long names (max 2, as designed). Checked in the viewer.
- **M99 Tablet gaps (his ask 17:50):** 8 dp (space-s) between all containers (pill, match column, Starting XI, Coach, Bench, Team duties) and to the window edges, instead of 24, so gaps don't eat the space. Side effects: match container 412 dp wide, hero headline fits one line again, duties strip wider. Checked in the viewer.
- **M100 Tablet notes inline (his pick 18:51) — REVERTED 19:00 at his call: tablet keeps the one-line Notes row like the phone.** Was: on tablet the Notes row becomes a NOTES block inside the match container: heading with "N new", the latest two notes as CoachNotes (your private note first, then the newest team note; else the two newest team notes), then a text button "All notes" to the Notes screen. No notes: nothing shows (as before). Phone keeps the Notes row. Not taken: containers stretched to the bottom (he felt it reads as empty content). **Parked for later (his call):** temperature at kickoff and the pitch's grass type (natural/artificial) on the match column.
