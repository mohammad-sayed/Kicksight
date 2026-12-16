# Android app layout

**Status:** Match screen designed for phone and tablet with all Slice 1–4 data, reviewed 16 Dec 2026. The tablet layout is interim and gets a detailed review later.

The screens are built only from the [Android design system](../../System/Android/) components and tokens, plus a few screen sections (patterns) that every screen imports. They are the Android developer's reference for the Match screen. Every decision behind them, with the alternative and the reason, is in [DECISIONS.md](DECISIONS.md).

## How to read it

1. **Match screen (canonical):** one screen with everything agreed in Slices 1–4, on phone and tablet, light and dark.
2. **States 2.1–2.7:** full copies of screen 1; each title says what differs (List view, Bench, Not selected, Squad not announced, Nothing new, Formation 5-3-2, Offline).
3. **Other screens 3.1–3.6:** formation full screen (and its Bench & duties sheet), debug menu, loading, couldn't load, no upcoming match.

## Layout rules

- **Window sizes:** phone 412 × 892 dp (the M3 Design Kit frame; long screens grow and show a fold line at 892 dp), tablet 1280 × 800 dp landscape. System bars are not drawn: the app is edge to edge (Android 15, SDK 35) and insets are handled in code.
- **One or two columns:** below 840 dp the screen is one column (centred, at most 640 dp wide); from 840 dp it shows two columns, never three. Left: header, What changed, My status, Coach. Right: Squad, Bench, Team duties, Notes. Each column scrolls on its own.
- **Team duties:** a grid of DutyTile cards; the column count follows the width (two per row on a phone).
- **Loading:** the Kicksight mark breathes in the centre while one soft lime glow drifts slowly to random spots (no loops or circles, to avoid dizziness). Everything stands still when the system's Remove animations setting is on.

## Files

| Kind | Files |
|---|---|
| Patterns | [MatchHeader](source/MatchHeader.dc.html) · [CoachSection](source/CoachSection.dc.html) · [SquadSection](source/SquadSection.dc.html) · [TeamDutiesSection](source/TeamDutiesSection.dc.html) · [NotesSection](source/NotesSection.dc.html) · [LoadingMotion](source/LoadingMotion.dc.html) · [DebugMenu](source/DebugMenu.dc.html) |
| Phone screens | `source/Phone*.dc.html` |
| Tablet screens | `source/Tablet*.dc.html` |

The `.dc.html` files are Claude Design canvas files, like the design system's sources: they import its components with `dc-import` and render only on the canvas. No PNGs are exported yet; they are exported when the project owner asks.

All names, clubs and venues in the designs are fictional.
