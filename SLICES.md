# Feature slices

The order in which features are built, agreed in December 2026. Each slice gives its user something they can see working, and goes through its own Spec Kit specification. This file only says what each slice is for; the rules, acceptance criteria and screens are settled in its spec. The order can change after the coach checkpoint.

## Order

Importance is a judgement based on the [problem definition](.specify/assessments/project-idea/problem.md). The order also follows what each slice depends on and the learning sequence in the [project brief](PROJECT_BRIEF.md).

| # | Slice | Problem it solves | Importance |
|---|---|---|---|
| 1 | Next match and whether I'm selected | Selection is announced only in WhatsApp | Medium; the other match slices build on it |
| 2 | Formation and my position | Players learn the formation only on matchday | High |
| – | **Coach checkpoint** | | |
| 3 | What changed for me | Players piece late changes together from chat | High; the main gap found in existing apps |
| 4 | My responsibilities: captain, set pieces, personal note | Players don't know their duties, and substitutes don't know when to be ready | Medium to high |
| – | **Kotlin backend, connected to Android** | | |
| 5 | Sign-in and my profile | The app needs to know who each player is | Required for real use |
| 6 | Match and training events | Needed to replace SpielerPlus | Lower; SpielerPlus already does this |
| 7 | Attendance and absences | Needed to replace SpielerPlus | Lower; SpielerPlus already does this |
| 8 | Coach website: publish decisions and manage the player list | The coach repeats the same answers | High; placed late because of the learning sequence |
| 9 | Players' website | Players without Android have no access | Medium |
| – | **Release to the pilot team, then iOS** | | |

Slices 1–4 are built on Android with fictional mock data.

## Outlines for slices 1–4

These are starting points for the user flows and wireframes. **When a slice is picked up, the developer and the agent review its outline together before it is specified**, so nothing important is missed.

### 1. Next match and whether I'm selected

One screen showing only the next match, not a calendar or a list of matches. Outline reviewed and wireframed on 2026-12-08.

- **Included:**
  - opponent, date, kickoff, venue, home or away, and the match type (league, cup or friendly); friendlies count as matches
  - tapping the venue opens directions in a maps app (Google Maps on Android and the web; Apple Maps or Google Maps on iOS), so each venue needs an address or map pin (added 2026-12-14)
  - the shirt number shown as a shirt icon with the number in the status card (added 2026-12-14)
  - the player's own status: starting eleven, bench, not selected, or squad not announced yet
  - the squad list, shown to every player, selected or not, so nobody feels cut off from the team: names and usual shirt numbers, grouped into starting eleven and bench, with the player's own row highlighted; no positions (slice 2)
  - when the coach last published the squad ("Updated …")
  - "Squad not announced yet" as a full state that still shows the match details, since players see it for most of the week
  - "No upcoming match" when nothing is scheduled; there is no time window, so a match weeks away is still shown
  - the match stays on the screen until 120 minutes after kickoff, then the next one takes its place
  - the last known squad when offline (moved here from slice 3), with a banner saying when the app last checked; "Couldn't load" appears only when nothing is saved yet
  - English and German, following the device language
- **Not included:**
  - other matches, training and past matches (slice 6)
  - provisional or confirmed status: early "provisional" squads could keep unselected players away from training, so it is revisited at the coach checkpoint
  - highlighting what changed (slice 3)
- **Engineering, from the start:** a fake remote data source that can be slow or fail, an injectable clock, CI running unit and screenshot tests, and a cold-start baseline. A debug menu, reachable from a button that works only in the debug build, switches the signed-in player, the squad state, the clock, the network and the cache, and applies preset changes.

### 2. Formation and my position

Outline reviewed and wireframed on 2026-12-14.

- **Included:**
  - a Formation | List switch in the squad section; Formation is the default and the app remembers the player's last choice
  - the pitch with the starting players, attacking upwards, and the formation name shown large above it (for example 4-2-3-1); the layout comes from the formation data, not a fixed eleven
  - a profile picture for every player, with a placeholder when there is none; on the pitch each player shows the picture, then a position tag and match number ("AM" tag, 10), then initial and last name; the pitch has no "Starting eleven" heading (screen readers still get one), the List view keeps it
  - a Coach section (title, picture and name) right above the Squad section, saying who picked the line-up (added 2026-12-14)
  - List view: the starting players in the same rows as the bench (picture, number, name, position), goalkeeper first
  - the bench under the pitch, with each player's usual position, since bench players have no match position
  - the player's own position in the status card as the same position tag plus its full name ("AM" Attacking midfielder), next to the shirt icon, and the player highlighted on the pitch, in the list and on the bench
  - tapping the pitch opens the formation full screen, which leaves room for more detail in later slices
  - the squad and the formation are published together, so there is no "positions not announced yet" state
  - the widest row the layout must fit is five players (for example the back five of 5-3-2)
  - debug menu: choose the formation (4-2-3-1, 4-4-2, 3-5-2, 5-3-2) and apply a preset "new formation" change
- **Not included:** editing the formation, tactics drawings

### 3. What changed for me

Outline reviewed and wireframed on 2026-12-14.

- **Included:**
  - what is different since the player last looked, compared with the version saved on the device (the offline cache itself arrives in slice 1)
  - a "What changed" card on the next match screen, under the match title and above My status, in this order: for you, then the match (date, kickoff, venue), then the squad and formation; "Nothing changed for you" when only others are affected
  - the card is the only place that lists changes: no "Changed" badges on the pitch, the lists, the status card or the match details, because they repeated what the card says right above them and added clutter (decided 2026-12-15, replacing the earlier markers); old values appear only in the card, as a "Was …" line, not struck through on the screen
  - what counts as a change: the player's own status and position, the formation, players added to or removed from the squad, other players' positions, kickoff time, date and venue, and the squad being announced ("Squad announced" card)
  - opening the screen doesn't clear the changes; "Got it" does, and the saved version becomes the new baseline; changes also clear when the match ends
  - no card on first launch or after the cache is cleared (nothing to compare with), and none offline (the app can't know what's new)
  - an old notification opens the current decision, never the old one; if its match is over, the next match opens with a short note
  - debug menu: preset changes (kickoff moved, my position changed, player added, squad announced) and "Mark all as seen"
- **Not included:** a full change history

### 4. My responsibilities

Outline reviewed and wireframed on 2026-12-14. On screen these are called duties: jobs the coach gives a player for one match, on top of the position.

- **Included:**
  - the player's duties as icon rows inside the My status card (no separate card), below the position row: the captain badge for captain, a ball for set pieces; shown only when the player has a duty (changed 2026-12-14 after trying the prototype; rows instead of chips decided the same day, because label pills looked like tappable chips)
  - a "Team duties" list under the squad, visible to every player, with the player's own rows highlighted, so everyone knows who does what
  - default duties: captain, penalties, corners (left and right) and free kicks; the coach can add other duties when needed (for example marking a player), shown with "Added by coach" as a second, muted line under the duty
  - the captain's "C" on the profile picture wherever the player appears: pitch, list, full screen and Team duties; set-piece takers appear only in Team duties, to keep the pitch readable
  - for a substitute, My status shows the planned position the same way a starter's position is shown ("RW Right winger"), then "Be ready from minute 60" below it with a muted second line "Could be earlier or later"; set by the coach as a plan, not a promise (added 2026-12-14; wording changed 2026-12-15 because "planned" alone was unclear)
  - the coach's note to the player: private, plain text; shown as a one-way message bubble with the coach's picture in "Notes for the team", first, marked private with a lock icon and the muted text "Only you"; it grows into coach–player chat later
  - "Notes for the team": the coach's notes for everyone (for example meeting time), under Team duties, in the same bubble style; the section is hidden when there are no notes (added 2026-12-14; one place for the coach's words fits the brand value Together)
  - changes to the player's own duties and new or edited notes appear in slice 3's "What changed" card, one line each: my duties and my private note under "For you", a team note under "Match"; changes to other players' duties are not listed, to keep it clear
  - debug menu: switches for captain, set pieces, the note and a coach-added duty, plus preset changes
- **Not included:** replying to the coach, chat, vice-captain, the match shirt number override (postponed)

## Decisions that affect several slices

- **No coach features in the Android app.** The coach publishes from the website in slice 8. Until then, mock data includes preset changes, such as a new formation or a starter moving to the bench. A debug-only menu can trigger them for demos and tests.
- **Basic players come first; the profile comes later.** Slice 1 uses mock players with a name, usual position and optional usual shirt number, and treats one of them as signed in. The debug menu can switch between a starter, a substitute and a player who isn't selected.
- **The profile holds what stays the same; the match holds what can change.** Selection, position played, captain and set pieces belong to a match.
- **A match can override the usual shirt number.** The pilot team's numbers are fixed, but other teams assign them for each match. Slice 2 shows the usual number; the override, planned for slice 4, is postponed.
- **Players are added to the backend by the developer** until slice 8 lets the coach manage the list.
- **Two different times.** "Updated" is when the coach last published a decision and is always shown. "Last checked" is when the app last reached the server and is shown only when offline. The app never claims to be "up to date", because without live updates it can't know.
- **Publishing early has a cost.** Training is usually on Wednesdays and Fridays. Players who learn before training that they're not selected may skip it, so when to publish stays the coach's decision. Ask about it at the coach checkpoint.

## Notes for later slices

From the slice 1 review, 2026-12-08:

- **Slice 6:** indoor five-a-side sessions in the winter break are team events, not matches, since the coach doesn't pick a squad for them. They're worth showing because they help physical preparation before the season restarts. Slice 6 also adds past matches and events, where details stay visible but actions are disabled. A notification about a match that is already over then opens that past match, with a link to the next match or event; until then (slices 3 to 5) it opens the next match with a short note.
- **Slice 7:** availability ("Can you play?") is the first action on the next match screen. It fits the time before the squad is announced, and it is disabled once the match is over.
- **Next match screen layout (agreed 2026-12-14, updated after the prototype):** the match type and home or away sit as one muted line above the title (for example "League · Home"), not as tags. The match title is a plain header, not a card, with the venue as a directions link; then "What changed" (when there is something); then the My status card (status, position tag, shirt icon, duty rows); then Coach, Squad, Team duties and Notes for the team (my private note first, with a lock) as plain sections with the same spacing before each title. The shirt icon sits level with the status title. A popup for changes was considered and not chosen.
- **Coach contact and chat (later slice, not yet placed):** the coach's note grows into chat and private tactics between coach and player; contacting the coach belongs there.
- **The next match screen grows with each slice:** formation (2), what changed (3), responsibilities (4), availability (7).
