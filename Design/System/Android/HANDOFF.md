# Design system handoff

Read this instead of earlier threads. Keep it under 20 lines; update it at the end of each component thread.

**Done:** tokens (colours, type, shapes), app icon checks, Button, Icon, ToggleGroup, InfoRow, ShirtNumber, MyStatusCard, WhatChangedCard, SquadRow, Avatar, PitchSpot, CoachRow, CoachNote, PitchBoard. Boards and PNGs are listed in [README.md](README.md).

**Next, one per thread:**
1. Position tag component.
2. Full pitch / formation board.
3. Decide the Error colour token.
4. Fix the label padding for long surnames (the Wagner-Lindqvist spot) and re-export that PNG.

**Generator:** lives outside the repo, in the project's shared files (`android-design-system/generator/`). One module per board (`boards/`) and per component (`components/`); open only the two you change, plus `tokens.py` for a token. `main.py <dir>` renders everything; see its README.
