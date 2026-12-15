# Colours

**Status:** Decided 9 Dec 2026, updated 15 Dec 2026 while building the [Android design system](../System/Android/README.md). The error colour is still open. The logo and app icon use only colours from this sheet.

One palette for every platform. Android maps it to a Material 3 colour scheme (dynamic colour off), iOS to named colours in the asset catalog, and the web to CSS custom properties. Token names below are the shared names; the Android column gives the Material 3 role that holds each value.

## Principles

- **White space first.** Most of the screen is background. Colour marks what matters: the player's status, their spot and real actions.
- **One brand colour.** `primary` #CDDC39 is the only accent. No extra greens next to it.
- **Never colour alone.** Every status also says what it means in words, so it reads with colour blindness.
- **Primary is a fill, not ink.** On white it has only 1.5:1 contrast, so it is never used for text, icons or thin lines on a light background. Text on primary is always `ink-on-primary`. One accepted exception: the 2 dp outline of the bench status card, where the title carries the meaning.

## Brand

| Token | Value | Android | Use |
|---|---|---|---|
| `primary` | #CDDC39 | `primary` | Real primary actions, starting status card, own player ring and label |
| `ink-on-primary` | #151515 | `onPrimary` | Text and icons on primary (12.1:1) |
| `logo` | #CDDC39 + #000000 | | Main logo pair (13.9:1). Alternative: #CDDC39 on `pitch` #2E4A3B (6.4:1) |

## Surfaces and text

| Token | Light | Dark | Android | Contrast |
|---|---|---|---|---|
| `background` | #FFFFFF | #000000 | `background`, `surface` | |
| `surface` (cards) | #F6F5F2 | #1A1A1A | `surfaceContainerHighest` | |
| `surface-container` (neutral fills) | #EFEEEA | #262626 | `surfaceContainer` | |
| `border` | #E6E4DF | #2A2A2A | `outlineVariant` | |
| `ink` (main text) | #151515 | #F5F5F5 | `onBackground`, `onSurface` | 18.3:1 / 19.3:1 on background |
| `ink-muted` (secondary text) | #5E5E5E | #A8A8A8 | `onSurfaceVariant` | 6.5:1 / 8.8:1 on background |

`surface-container` replaced Material 3's lavender default on 14 Dec (toggle group, not-selected status card).

## Buttons

| Token | Light | Dark | Use |
|---|---|---|---|
| `button-primary` | #CDDC39, text #151515 | same | An action that changes something |
| `button-neutral` | `ink` fill, `background` text (#151515 / #FFFFFF) | `ink` fill, `background` text (#F5F5F5 / #000000) | Confirm only, e.g. "Got it". Changed 15 Dec: the old dark grey #262626 was only 1.2:1 against cards |
| `button-outline` | 1 dp `border`, text `ink` | same | Secondary actions, e.g. Directions |

## Player status

| Status | Light | Dark | Says it in words |
|---|---|---|---|
| Starting | `primary` fill, `ink-on-primary` text | same | "You're in the starting eleven" |
| Bench | `background` with 2 dp `primary` outline, `ink` text | same | "You're on the bench" |
| Not selected | `surface-container`, `ink` text, `ink-muted` second line | same tokens | "Not in the squad this match" |
| Not announced yet | `surface`, `ink` text | same tokens | "Squad not announced yet" (assumption, not decided) |

The earlier status-only colours (#EFECE7 / #262422 for not selected) were dropped on 15 Dec: the status cards now use only the tokens above.

## Pitch (formation and tactics boards)

Fixed in light and dark mode, so a board looks the same everywhere.

| Token | Value | Use |
|---|---|---|
| `pitch` | #2E4A3B | Pitch background |
| `pitch-lines` | #F7F2EA at 70% opacity | Markings |
| `player-dot` | #F4F4C8 | Other players' spots (photo replaces it) |
| `player-dot-text` | #2E4A3B | Initials on a dot (8.6:1) |
| `player-self` | 4px `primary` ring, #151515 fill, #FFFFFF initials; label filled `primary` | The current user's spot, visible over a photo too |
| `player-label` | rgba(0,0,0,0.55), text #FFFFFF | Number and position under each spot |

## Open

- `error` colour (red family, must differ from status colours by lightness too).
- Token exports for iOS (asset catalog) and the web (CSS) once those clients start. Android's token file is [m3-tokens.css](../System/Android/source/theme/m3-tokens.css).
