# Design system handoff

Read this instead of earlier threads. Keep it under 20 lines; update it at the end of each component thread.

**Done:** tokens (colours, type, shapes), app icon checks, Button, Icon, ToggleGroup, InfoRow, ShirtNumber, MyStatusCard, WhatChangedCard, SquadRow, Avatar, PitchSpot, CoachRow, CoachNote, PitchBoard, PositionTag (36 dp outlined, used by SquadRow and InfoRow; InfoRow leading slot now 36 dp), FormationScreen (full-screen formation: landscape, no toolbar, "Bench & duties" button bottom right opens an M3 modal side sheet, 360 dp). Boards and PNGs are listed in [README.md](README.md); all exported 15 Dec (final export). Error colour: M3 default kept (15 Dec; Colours board and COLORS.md updated).

**Next:** screens. Before them, a screen reviewer is planned (lint script + library summary + per-screen manifest + one visual review per changed screen; reminder 22 Dec). Board frames have fixed heights: after a board's content changes, re-measure with the generator's `measure_heights.js` (its README, "Board heights") or the board gets cut off.

**Generator:** lives outside the repo, in the project's shared files (`android-design-system/generator/`). One module per board (`boards/`) and per component (`components/`); open only the two you change, plus `tokens.py` for a token. `main.py <dir>` renders everything; see its README.

**Tablet round (later):** the formation side sheet may become a standard side sheet (corner none, no scrim, pitch shares the width) at Expanded width.
