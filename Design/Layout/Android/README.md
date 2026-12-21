# Android app layout

**Status:** Match screen designed for phone and tablet with all Slice 1–4 data, reviewed 16 Dec 2026, then reworked 17–19 Dec 2026 for more joy and less scrolling (decisions M39–M99). The tablet layout is still interim and gets a detailed review later.

The screens are built only from the [Android design system](../../System/Android/) components and tokens, plus a few screen sections (patterns) that every screen imports. They are the Android developer's reference for the Match screen. Every decision behind them, with the alternative and the reason, is in [DECISIONS.md](DECISIONS.md).

## How to read it

1. **Match screen (canonical):** one screen with everything agreed in Slices 1–4, on phone and tablet, light and dark. On the phone, a pitch-green hero with the lime You card overlapping it, one What changed line, a Notes row, then Lineup | Duties.
2. **States 2.1–2.8:** full copies of screen 1; each title says what differs (List view, Duties selected on the phone, Bench, Not selected, Squad not announced, Nothing new, Formation 5-3-2, Offline).
3. **Other screens 3.1–3.8:** formation full screen (and its Bench & duties sheet), the What changed sheet, the Notes screen, debug menu, loading, couldn't load, no upcoming match.

## Layout rules

- **Window sizes:** phone 412 × 892 dp (the M3 Design Kit frame; long screens grow and show a fold line at 892 dp), tablet 1280 × 800 dp landscape. System bars are not drawn: the app is edge to edge (Android 15, SDK 35) and insets are handled in code.
- **One or two columns:** below 840 dp the screen is one column (centred, at most 640 dp wide); from 840 dp it shows two columns, never three, and each scrolls on its own. The left column is 360 dp in 840–1199 dp windows and 412 dp from 1200 dp (the M3 pane widths); it holds the app bar as a pill and one container with the hero card, You card, What changed and Notes. The right column holds Starting XI with the pitch, and beside it Coach, Bench and Team duties, each in its own container on a surfaceContainer window, 8 dp apart. If the strip beside the pitch does not fit, the phone's Lineup | Duties buttons come back.
- **Team duties:** a grid of DutyTile cards, tiles at least 144 dp wide; the column count follows the width (`GridCells.Adaptive`), never one per row.
- **Loading:** the Kicksight mark breathes in the centre while one soft lime glow drifts slowly to random spots (no loops or circles, to avoid dizziness). Everything stands still when the system's Remove animations setting is on.

## Files

| Kind | Files |
|---|---|
| Patterns | [MatchHeader](source/MatchHeader.dc.html) · [WhatChangedSheet](source/WhatChangedSheet.dc.html) · [CoachSection](source/CoachSection.dc.html) · [SquadSection](source/SquadSection.dc.html) · [TeamDutiesSection](source/TeamDutiesSection.dc.html) · [NotesSection](source/NotesSection.dc.html) · [LoadingMotion](source/LoadingMotion.dc.html) · [DebugMenu](source/DebugMenu.dc.html) |
| Phone screens | `source/Phone*.dc.html` · PNGs in [screens/](screens/) (`phone-*.png`) |
| Tablet screens | `source/Tablet*.dc.html` · PNGs in [screens/](screens/) (`tablet-*.png`) |

The `.dc.html` files are Claude Design canvas files, like the design system's sources: they import its components with `dc-import` and render only on the canvas. Use the PNGs in [screens/](screens/) to look (exported 19 Dec 2026, at 1 px per dp; long phone screens show the whole scroll with a fold line at 892 dp). PNGs are exported only when the project owner asks, so one can be older than its source.

All names, clubs and venues in the designs are fictional.
