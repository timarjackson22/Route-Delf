# Route DELF

A complete French course from A1 to C2 for the DELF (A1–B2) and DALF (C1–C2) exams, built as an installable web app. It runs on the engine of Ruta DELE, its Spanish sister app.

- 6 levels, 53 units: vocabulary with audio, grammar with the reason for every rule, self-checking exercises, flashcards and practice papers in the DELF / DALF format
- Read & Listen: 53 texts with sentence-by-sentence playback and tap to translate, plus your own texts (paste, photo, PDF, link)
- 658 verbs in every tense, grammar guides, business French, videos and songs
- 56 role-plays, and Profe: a tutor in the chat and in video calls, with verb and translation drills. The app checks answers itself; an AI model (on the phone, or with your own key) adds free conversation
- France or Québec: voices, words and pronunciation

**Open the app:** https://timarjackson22.github.io/Route-Delf/

Install on Android: download [route-delf.apk](https://github.com/timarjackson22/Route-Delf/releases/download/apk/route-delf.apk), or open the link in Chrome → ⋮ → Install app. It installs next to Ruta DELE.
Install on iPhone: open the link in Safari → Share → Add to Home Screen.

French dictionary for tapped words and expressions (`dictdata/fr-en.json`, `dictdata/fr-xp.json`): Wiktionary's French entries (CC BY-SA 4.0), extracted by wiktextract (kaikki.org), via the npm packages @langle/fr and @langle/fr-en (CC BY-SA 4.0; some of their meanings were written by AI). Word order: FrequencyWords by Hermit Dave (CC BY-SA 4.0) and the Leipzig Corpora Collection (CC BY 4.0). Changed: selected, shortened, merged with Route DELF's own meanings. The two files are under CC BY-SA 4.0.

Working on the course: `CLAUDE.md` (rules) and `tools/FRENCH_PORT.md` (what is done and how it is built).

## Development: keeping Profe's abilities current

Profe can open any part of the app and drive lessons, playback and practice by voice or text ("Ok Profe, start my next lesson").
What it can do comes from one registry, `tools/profe_registry.py` (actions, routes) plus `tools/profe_acts.json` (every on-screen
button's voice status), built into the page and checked by `tools/profe_check.js` in the build and in CI (`.github/workflows/profe-check.yml`).

Whenever you add, change, rename or remove a screen, route or on-screen action (`data-act`):
1. Review its effect on Profe and hands-free use.
2. Declare its voice status in the registry, in the same change: an action (with English and Spanish example commands, patterns,
   the route or button it uses, how success is checked, and its test), or `pending` / `unsuitable` with the reason.
3. Add or update the handler in `PVH` (`/home/claude/app/pvoice.js` → built into `index.html`). Handlers use the app's own routes
   and buttons and must verify the result before Profe says it worked.
4. Update the corpus `tools/profe-tests/sV.js` and the integration test `tools/profe-tests/sH.js`.
5. Remove obsolete entries: the check fails on routes or buttons that no longer exist.
6. Run `node tools/profe_check.js`, `sV.js`, `sH.js` and the baseline Profe suites (`sA`–`sL`).

New actions are only exposed to Profe once they are in the registry and the checks pass. "What can you do?" and "What can I do here?"
are generated from the registry, so they stay accurate. Design: `tools/PROFE_HANDSFREE_BRIEF.md`.
