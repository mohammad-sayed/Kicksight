# Android App screens: decisions log

Made overnight 15→16 Dec 2026 and reviewed with the project owner on 16 Dec (M1–M38). One line each: **what I chose** · alternative · why.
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
