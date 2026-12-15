# Colours

**Status:** Decided 9 Dec 2026, updated 15 Dec 2026 while building the [Android design system](../System/Android/README.md). The error colour keeps the Material 3 default (decided 15 Dec). The logo and app icon use only colours from this sheet.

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
| `player-number` | #FFFFFF | Number segment of a player's pitch label (yours: fill #151515, number white) |
| `player-number-text` | #151515 | Number on that segment (18:1) |
| `player-label` | rgba(0,0,0,0.55), text #FFFFFF | Number and position under each spot |

## Error

Material 3 default, unchanged (decided 15 Dec 2026). No component uses it yet; first uses will be form errors, failed-sync banners and destructive buttons.

| Token | Light | Dark |
|---|---|---|
| `error` | #B3261E (6.5:1 on white) | #F2B8B5 (12.3:1 on black) |
| `on-error` | #FFFFFF (6.5:1) | #601410 (7.7:1) |
| `error-container` | #F9DEDC | #8C1D18 |
| `on-error-container` | #8C1D18 (7.2:1) | #F9DEDC (7.2:1) |

Accepted trade-off: in dark mode `error` (tone 80) is close in lightness to `primary` (tone 84), so error states must not rely on colour alone (pair them with an icon or text).

## Open

- Token exports for iOS (asset catalog) and the web (CSS) once those clients start. Android's token file is [m3-tokens.css](../System/Android/source/theme/m3-tokens.css).
