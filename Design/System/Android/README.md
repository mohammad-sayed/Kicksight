# Android design system

**Status:** Started 14 Dec 2026. Foundations and all components for the match screen of Slices 1–4 are done (15 Dec 2026). Spacing, layout and motion tokens and the screen parts followed with the screens (16 Dec 2026), which live in [Design/Layout/Android](../../Layout/Android/). The Match screen rework (17–19 Dec 2026) added the Match parts and a brand icon set.

Material 3 Expressive, themed with the Kicksight brand. Every colour, type style and shape keeps its Material 3 token name, so each value maps one to one onto Jetpack Compose: `--md-sys-color-primary` is `MaterialTheme.colorScheme.primary`, `.md-typescale-title-large` is `MaterialTheme.typography.titleLarge`. Tokens start at the M3 default and change only when the design needs it; the Colours board shows the default next to every brand value.

Drawn in Claude Design. Each board has its source here (to diff) and a PNG (to view), like the [wireframes](../../Wireframes/). PNGs are exported only when the project owner asks, so one can be older than its source. The canvas stays the editing source.

## Rules

1. Components and screens use tokens only, never a raw colour or size. Raw values live only in the Colours, Typography and Shapes boards.
2. Spacing and layout use the `--ks-space-*` (4 dp grid, `KicksightTheme.spacing`) and `--ks-layout-*` (window margins, columns, `KicksightTheme.layout`) tokens.
3. Each token lives once, in [`source/theme/m3-tokens.css`](source/theme/m3-tokens.css). Change it there and every board follows, in light and dark.
4. Before changing a token, check the components listed under "Used by" on the Colours board.
5. Names must compile in Compose: Material 3 role names, plus a few `KicksightTheme.colors` extras for the pitch. No invented aliases.
6. Dynamic colour is off: the brand palette is fixed on every device.
7. Lime (`primary`) is a fill only. Where M3 draws primary as text or a thin line, Kicksight uses `onSurface`.

## Foundations

| Board | Shows | Files |
|---|---|---|
| Overview | What the system is, its rules, and how design names map to Compose | [PNG](overview.png) · [source](source/Main.dc.html) |
| App icon | Adaptive, themed and small sizes, splash screen | [PNG](app-icon.png) · [source](source/AppIcon.dc.html) |
| Typography | The 15 M3 type styles and their Expressive emphasized twins, brand font on Display, Headline and Title Large | [PNG](typography.png) · [source](source/Typography.dc.html) |
| Colours | Every M3 colour role in light and dark, the M3 default next to each brand value, plus the pitch colours | [PNG](colours.png) · [source](source/Colors.dc.html) |
| Shapes | The M3 Expressive corner scale | [PNG](shapes.png) · [source](source/Shapes.dc.html) |

## Components

Each board shows the component in light and dark, its spec (which token each part reads) and the matching Compose code.

| Component | In Compose | Files |
|---|---|---|
| Icon | `Icon(…)`: content icons are Kicksight drawings with the brand digit stroke (ball, pitch, tactics clipboard, hourglass, left and right corner flags and the other duty icons); system icons are Material Symbols Sharp, weight 600. Colour comes from `LocalContentColor`. The PNG predates the brand icons | [PNG](icons.png) · [board](source/Icons.dc.html) · [Icon](source/Icon.dc.html) |
| Button | `KicksightButton(…)` wrapping the M3 buttons, plus the neutral "Got it" button | [PNG](buttons.png) · [board](source/Buttons.dc.html) · [Button](source/Button.dc.html) |
| Toggle group | `KicksightToggleGroup(…)` of M3 Expressive `ToggleButton`s | [PNG](toggle-group.png) · [board](source/Toggles.dc.html) · [ToggleGroup](source/ToggleGroup.dc.html) |
| Info row | `InfoRow(label, leading, supporting, colors)` | [PNG](info-row.png) · [board](source/InfoRows.dc.html) · [InfoRow](source/InfoRow.dc.html) |
| My status card | `MyStatusCard(status, shirtNumber) { InfoRow(…) }` and `ShirtNumber(number, numberColor)` | [PNG](my-status-card.png) · [board](source/MyStatus.dc.html) · [ShirtNumber](source/ShirtNumber.dc.html) · [MyStatusCard](source/MyStatusCard.dc.html) |
| What changed card | `WhatChangedCard(since, forYou, match, squad, onGotIt)` | [PNG](what-changed-card.png) · [board](source/WhatChanged.dc.html) · [WhatChangedCard](source/WhatChangedCard.dc.html) |
| Squad list row | `SquadRow(player, isYou)`, an M3 `ListItem`, with `Avatar(player, captain, isYou)` | [PNG](squad-list-row.png) · [board](source/SquadList.dc.html) · [SquadRow](source/SquadRow.dc.html) · [Avatar](source/Avatar.dc.html) |
| Pitch spot | One player on the Formation pitch: picture, split plate with shirt number and surname, cut by width inside equal slots | [PNG](pitch-spot.png) · [source](source/PitchSpots.dc.html) |
| Pitch board | `PitchBoard(formation, you, onExpand)`: the Formation view. A formation is its lines from the attack down; lines of one or two players stay central | [PNG](pitch-board.png) · [board](source/Pitch.dc.html) · [PitchBoard](source/PitchBoard.dc.html) |
| Position tag | `PositionTag(short)`: outlined, fixed 36 × 20 dp, used by the squad row and the My status position row | [PNG](position-tag.png) · [board](source/PositionTags.dc.html) · [PositionTag](source/PositionTag.dc.html) |
| Formation full screen | `FormationScreen(formation, bench, duties, you, onClose)`: landscape pitch with no toolbar; bench and team duties (DutyTile grid) in an M3 modal side sheet on a phone, a standard side sheet that is always shown on a tablet. Pitch board and full screen take any width and height | [PNG](formation-full-screen.png) · [board](source/FormationFull.dc.html) · [FormationScreen](source/FormationScreen.dc.html) |
| Coach row and coach note | The coach row, and coach notes as grey bubbles with a lime Only you badge on a private note | [PNG](coach-row-and-coach-note.png) · [source](source/Coach.dc.html) |
| Match parts | The Match screen's own parts: `MatchHero` (pitch-green hero, drawn in the dark scheme, outlined Directions button), `YouCard` (big shirt number or hourglass on top, status colour, info rows; 16 dp padding), `WhatChangedLine` (one line that opens the What changed sheet), `NotesRow` (latest note with an N new badge) and `ViewChip` (Pitch / List switch on the lineup). No PNG yet | [board](source/MatchParts.dc.html) · [MatchHero](source/MatchHero.dc.html) · [YouCard](source/YouCard.dc.html) · [WhatChangedLine](source/WhatChangedLine.dc.html) · [NotesRow](source/NotesRow.dc.html) · [ViewChip](source/ViewChip.dc.html) |
| Screen parts | Small pieces the screens share: `TopAppBar`, `LinkRow` (venue), `OfflineBanner` (inverse surface), `SectionHeader` (with an optional figure such as the formation), `EmptyState`, `Placeholder`, `RadioRow`, and `DutyTile` (one team duty in an M3 filled card: big icon, duty, then your picture beside your name with "You" under it). `TopAppBar` also comes as a 56 dp pill for the tablet. No PNG yet | [board](source/ScreenParts.dc.html) · [TopAppBar](source/TopAppBar.dc.html) · [LinkRow](source/LinkRow.dc.html) · [OfflineBanner](source/OfflineBanner.dc.html) · [SectionHeader](source/SectionHeader.dc.html) · [EmptyState](source/EmptyState.dc.html) · [Placeholder](source/Placeholder.dc.html) · [RadioRow](source/RadioRow.dc.html) · [DutyTile](source/DutyTile.dc.html) |

## About the source files

The `.dc.html` files are Claude Design canvas files: components are imported with `dc-import`, and every file links the shared token file. They render only on the canvas (the canvas runtime and uploaded images, such as the logo, are not in the repository), so use the PNGs to look and the source to see exactly what changed.

All names, clubs and venues in the designs are fictional.

## Credits

Stand-in player pictures on the Pitch spot and Coach boards: [football player icon from Flaticon](https://www.flaticon.com/free-icon/football-player_607445), recoloured. They are under Flaticon's licence, not this repository's Apache-2.0 licence.
