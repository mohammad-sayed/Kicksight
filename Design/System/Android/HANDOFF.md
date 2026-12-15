# Design system handoff

Read this instead of earlier threads. Keep it under 20 lines; update it at the end of each component thread.

**Done:** tokens (colours, type, shapes), app icon checks, Button, Icon, ToggleGroup, InfoRow, ShirtNumber, MyStatusCard, WhatChangedCard, SquadRow, Avatar, PitchSpot, CoachRow, CoachNote, PitchBoard, PositionTag (36 dp outlined, used by SquadRow and InfoRow; InfoRow leading slot now 36 dp), FormationScreen (full-screen formation: landscape, no toolbar, "Bench & duties" button bottom right opens an M3 modal side sheet, 360 dp). Boards and PNGs are listed in [README.md](README.md); PositionTag and FormationScreen are on the canvas only, not exported yet. Error colour: M3 default kept (15 Dec; Colours board and COLORS.md updated).

**Next, one per thread:**
1. Fix the label padding for long surnames (the Wagner-Lindqvist spot) and re-export that PNG.

**Generator:** lives outside the repo, in the project's shared files (`android-design-system/generator/`). One module per board (`boards/`) and per component (`components/`); open only the two you change, plus `tokens.py` for a token. `main.py <dir>` renders everything; see its README.

**Tablet round (later):** the formation side sheet may become a standard side sheet (corner none, no scrim, pitch shares the width) at Expanded width.
