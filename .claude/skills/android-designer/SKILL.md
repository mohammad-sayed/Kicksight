---
name: "android-designer"
description: "Build or extend an Android app's Material 3 design system (tokens, components, app icon checks, screens) so every value maps 1:1 to Jetpack Compose."
---

# Android designer

A repeatable way to design an Android app's theme, components and screens so that what is drawn is exactly what a
Compose developer can build. The design is a spec: every value has a name that compiles.

Work in small steps, show before you ask, and let the owner decide at every gate.

## 1. Core principles (check every decision against these)

- **Material 3 is the baseline.** Use the newest stable Material 3 (Expressive where available). Before you use
  any default value, component or API, check the current stable Compose Material 3 version and read the defaults
  from the official source (developer.android.com, m3.material.io, the androidx source code). Never quote
  defaults from memory: they change between releases. Note the version you checked and the date.
- **One source of truth.** Raw values (hex, px/dp, font names) exist in exactly three places: the Colours,
  Typography and Shapes sections. Everything else, every board, every component and every screen, refers to
  tokens by name. Later edits to a token then reach everything automatically.
- **Names that compile.** Keep the Material 3 token names. A developer must be able to type what the design
  shows:
  - colour: `md-sys-color-primary` = `MaterialTheme.colorScheme.primary`
  - type: `md-typescale-title-large` = `MaterialTheme.typography.titleLarge`
  - shape: `md-sys-shape-corner-large` = `MaterialTheme.shapes.large`
  Never invent semantic aliases (`statusStarting`, `cardHighlight`) that do not exist in `colorScheme`. If a
  feature needs a colour, first look for an M3 role that fits (surfaceContainer, primaryContainer,
  tertiary, error...). Only when no role fits, add an extended colour, held in a custom theme object
  (`AppTheme.colors.x`, a CompositionLocal), and say so in its name and docs.
- **Start at the default, change only when needed.** Every token starts at its M3 default. Change a token only
  for a concrete reason (brand colour, brand font, a contrast or legibility problem seen on a real screen).
  Mark each changed token as "Brand" and show the M3 default next to it.
- **Check impact before any token change.** Keep a "used by" list per token (which components and parts use
  it). Before changing a token, list what it affects, show it, and propose the change. Change nothing until
  the owner agrees.
- **Prefer the real M3 component.** Use the component M3 offers for the job (e.g. the Expressive connected
  button group with ToggleButton instead of the older SegmentedButton) and its Compose API shape:
  `XDefaults.colors(...)` returning an `XColors` class, `XDefaults.shape`, sizes from the M3 token tables.
  Only build a custom component when no M3 component fits, and give it the same API shape.
- **Simplest thing that works.** No extra tokens, variants or components "for later". Add them when a screen
  needs them.

## 2. Colour

- **Contrast first.** Check every text/background pair: 4.5:1 for text, 3:1 for icons, outlines and large text
  (WCAG 2.x). Check light and dark.
- **A bright brand accent that fails contrast on white is a fill only.** Use it for container fills with its
  `on` colour on top. Where M3 draws `primary` as text or a thin line (Text and Elevated buttons, focused
  fields, progress, checkboxes, tabs), use `onSurface` instead. `primary` keeps its name and value; only the
  component choice changes. Record any accepted exception.
- **Neutral greys over tinted defaults.** M3's generated surface containers are tinted (often lavender). If the
  brand wants neutral, override the surface container family, mark them Brand, and keep the names.
- **Status never by hue alone.** Pair colour with an icon, a label or a change in lightness.
- **Disabled = M3.** Content `onSurface` at 38 %, container `onSurface` at 10 %. Draw it as token + opacity,
  the way Compose writes it (`onSurface.copy(alpha = 0.38f)`), not as a mixed raw colour.
- **Dynamic colour** is a product decision: brand apps usually turn it off. Ask; don't assume.

## 3. Typography

- Platform system font for body text, by default. A brand display font, if there is one, goes on the brand
  token and moves Display, Headline and (optionally) Title Large.
- Keep the M3 type sizes until a final screen shows a problem. Weight changes for the brand styles are fine;
  record them.
- Expressive has emphasized styles; show them next to the base scale.
- **Capitals only on short labels** (status banners, tags). Titles, names and section headings stay sentence
  case. In Compose, `text.uppercase()` changes what TalkBack reads, so pair it with
  `Modifier.clearAndSetSemantics { contentDescription = original }`.

## 4. Shape, spacing, sizes

- Shape tokens = the M3 corner scale (none, extra-small 4, small 8, medium 12, large 16, extra-large 28, full).
- M3 has no spacing tokens in Compose: use dp on a 4 dp grid and write the numbers into the component spec.
- Touch targets at least 48 x 48 dp, even when the visible element is smaller.

## 5. Icons

- Material Symbols, Outlined (M3 default), weight 400, fill 0, grade 0, optical size 24. Use a filled variant
  only as a named exception (e.g. an object that must read as solid at 48 dp).
- An icon has no colour of its own: it takes its container's content colour, as Compose's `Icon` takes
  `LocalContentColor`.
- Keep a list of icons in use (with where) and a separate list of spare ones.

## 6. App icon checks (Android adaptive icon)

- Canvas 108 x 108 dp; only the 66 dp circle in the middle is always visible (safe zone). Keep the logo
  between 48 and 66 dp; measure the mark's bounding box against the circle, not by eye.
- Provide a monochrome layer for themed icons and check it.
- Check the icon at small sizes (24-48 px) and on light and dark wallpapers.
- Logo design itself is a separate brand task: don't redesign the logo here.

## 7. Components

For each component:

1. **Read the M3 spec** for the closest M3 component (anatomy, sizes, states, token table, Compose API).
2. **Show 2-4 rendered options** side by side (images, light and dark, with real content), with one
   recommendation and why. Typical axes: compact vs default density, fill vs outline, which roles.
3. **Build it as a reusable component** with props for content and variants (not one-off markup). Nest
   components (a card made of row components) so one change reaches every use.
4. **Write a board** for it: light and dark panels with real states, a spec table (part -> token, M3 default,
   note, why changed), and a Compose snippet using the real API (`CardDefaults.cardColors`,
   `XDefaults.colors()`, `MaterialTheme.colorScheme.x`).
5. **Update the "used by" list** for every token it uses.

Patterns that hold up:

- **Static information is not a chip.** Chips and pills look tappable. Show non-tappable facts as icon rows
  (leading icon or small badge + label + optional muted second line) or as a muted text line. Use real M3
  chips only for things the user can tap.
- **Non-tappable rows** take the M3 ListItem anatomy (leading slot, 12 dp gap, Body Large label, Body Medium
  supporting text) but compact (min 32 dp, no side padding inside a card). Tappable rows use the real
  ListItem (56 dp+).
- **Content colour flows from the container.** A component that sits on different containers takes a colour
  set (like `ListItemColors`) rather than hard-coding colours.
- **Accessibility in the spec**: headings for screen readers (`semantics { heading() }`), decorative icons
  hidden, labels that say in words what icons show, touch targets.

## 8. Screens and layouts

- Wireframe first (grey, low-fi), agree the flow, then apply the theme and components.
- Use white space generously; separate sections by spacing and semantic headings before adding visual
  parent headings or extra cards.
- Draw a screen from components only. If a screen needs something new, make it a component first.
- Copy is part of the design: sentence case, short, specific. Check wording against edge cases (e.g. "this
  week" fails when two events fall in one week) and both languages if the app is localized.

## 9. Building on a design canvas (Claude Design or similar)

- **One shared token stylesheet** (CSS custom properties named exactly like the M3 tokens, plus light/dark
  theme classes), linked by every board and component.
- **Generate, don't hand-edit.** Keep the tokens in one data file (with M3 default, brand value, source and
  "used by") and generate the token stylesheet, boards and components from it with a script. Before
  regenerating, read the live canvas and port any edits the owner made by hand into the source.
- **Make the inspector show token names.** A canvas inspector can only show a token name when the element's
  style literally contains `var(--md-sys-color-x)` and the token is registered (e.g. an installed design
  system's tokens file). A colour computed in script and passed through a template hole shows the hole, not
  the name. So render one markup branch per variant or state with the token written out, instead of passing
  colours as values. Number fields (radius, padding, gap) usually show the resolved number even with
  `var()`: say so instead of fighting it.
- **Export the tokens as a design system** (with the M3 names) and install it on the canvas; re-export
  whenever a token changes.
- **Check how it looks** after each publish (screenshot, light and dark) before reporting.

## 10. Working with the owner

- **Show, then ask.** People judge design by eye: render the options as images before asking for a choice.
- **One question at a time**, 2-4 options, one recommended with a short reason. Short replies.
- **Propose before changing** tokens, shared components or anything already agreed. A question like "do we
  need X?" is a discussion, not an instruction to change files.
- **Record decisions** with the date and reason (decision log or the board's notes), including rejected
  options and accepted exceptions, so nobody reopens them by accident.
- **Separate fact from assumption.** Mark undecided parts (e.g. "Assumption, not decided yet") on the board.
- **Verify versions and APIs** against current official sources; say when something could not be verified.

## Checklist before calling a component done

- [ ] Every colour, type style and shape is a token name; no raw values outside Colours/Typography/Shapes.
- [ ] Every name compiles in Compose (`MaterialTheme.colorScheme.x`, `typography.x`, `shapes.x`) or is a
      documented extended colour.
- [ ] Light and dark shown; contrast checked.
- [ ] States shown (enabled, disabled, selected, empty/edge cases).
- [ ] Spec table + Compose snippet on the board; "used by" updated.
- [ ] Rendered and looked at; the owner chose from visible options.
