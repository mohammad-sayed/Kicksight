# Design system handoff

Read this instead of earlier threads. Keep it under 20 lines; update it at the end of each component thread.

**Done:** tokens (colours, type, shapes), app icon checks, Button, Icon, ToggleGroup, InfoRow, ShirtNumber, SquadRow, Avatar, PitchSpot, CoachRow, CoachNote, PitchBoard, PositionTag (36 dp outlined, used by SquadRow and InfoRow; InfoRow leading slot now 36 dp), FormationScreen (full-screen formation: landscape, no toolbar, "Bench & duties" button bottom right opens an M3 modal side sheet, 360 dp). Boards and PNGs are listed in [README.md](README.md); all exported 15 Dec (final export). Error colour: M3 default kept (15 Dec; Colours board and COLORS.md updated).

**Screens (16 Dec):** the Match screen for phone and tablet is designed and reviewed in [Design/Layout/Android](../../Layout/Android/README.md) (decisions M1–M38). New tokens: `--ks-space-*`, `--ks-layout-*`, two M3 motion tokens. New parts on the Screen parts board, incl. DutyTile (replaced DutyRow). Generator lint: `python -m app.lint <dir>` must report 0 problems.

**Match rework (17–19 Dec):** new Match parts board (MatchHero, YouCard, WhatChangedLine, NotesRow, ViewChip), brand content icons plus Material Symbols Sharp (weight 600) for system icons, TopAppBar pill, columnLeftLarge 412 dp, dutyTileMin 144 dp. MyStatusCard and WhatChangedCard removed (in git history). Decisions M39–M99 in [Design/Layout/Android/DECISIONS.md](../../Layout/Android/DECISIONS.md).

**Next:** the owner's call (last plan: Spec Kit constitution, then the Slice 1 spec). Parked for the owner: club crest upload, custom duty icons or illustrations, illustration for the tablet "not announced" state, a 360 dp phone check. The tablet layout gets a detailed review later. The screen reviewer idea is still open. No PNGs for Screen parts, Match parts or the screens yet, and icons.png predates the brand icons. Parked from the rework: a celebration animation when the player is selected; kickoff temperature and pitch grass type on the tablet match column. Board frames have fixed heights: re-measure with `measure_heights.js` after content changes.

**Generator:** lives outside the repo, in the project's shared files (`android-design-system/generator/`). One module per board (`boards/`) and per component (`components/`); open only the two you change, plus `tokens.py` for a token. `main.py <dir>` renders everything; see its README.

**Tablet round (later):** the formation side sheet is already a standard side sheet on the tablet screens; the whole tablet layout gets a detailed review.
