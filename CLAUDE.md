# Route DELF: rules for every update

Route DELF is the French (A1–C2, DELF / DALF) copy of Ruta DELE. It runs on the same engine: lessons, Mastery, Check yourself,
flashcards, Profe, read-aloud, page view. Only the language pack and the content are French. Two people work on it: Timar
(owner) and a colleague (GitHub: emoseley7). Read tools/FRENCH_PORT.md first: it says what is French already, what is
still closed, and the order of work.

## The build — after ANY change to index.html
- French course: `tools/fr/a1_part1.py`, `tools/fr/a1_part2.py` (one Python dict per unit; fields listed at the top of part 1).
  Never edit the course inside index.html: edit the .py, then run the rebuild.
- A1 practice: `tools/fr/a1_*.py` (texts, tasks, role-plays, sentences) and `engine_*.py`, embedded by `practice.py`; it stops when a word has
  no meaning in `lexicon.py`.
- `sh tools/fr/rebuild.sh` = `build.py` (writes the course between `/* ==FR-COURSE== */` markers) + `langpack.py`
  (French voices and mic, France / Québec, storage of its own, branding, Profe's brief, the «Coming in French» guard)
  + `practice.py`. All are re-runnable. Run the rebuild after every `tools/patch_*.py` or `tools/sync_profe.py` too: those re-embed
  engine sources that still contain Spanish wording, and the language pack puts the French back.
- `build.py` checks every unit: required fields, table rows as long as their header, a blank in every fill-in, a valid
  answer index in every multiple choice. It stops on the first problem.
- Versions: never edit `window.__BUILD` or `version.json` by hand; `tools/sync_profe.py` stamps them. Bump the cache name
  in `sw.js` (`route-delf-vN`) with each release.

## Content standard (every unit)
- Explanations in English up to B1, mostly French from B2 (tools/content/TEXTBOOK_STANDARD.md applies).
- Every rule says WHY (history, sound, logic), not only what. Every French example has its English.
- Teach before you test: no exercise may use a form the lessons haven't shown yet.
- France is the default variety; give the Québec word where it differs (fin de semaine, char, courriel, magasiner).
- DELF/DALF formats follow France Éducation international's current specifications. Say «DELF A1–B2», «DALF C1–C2».

## Language pack rules (tools/fr/langpack.py)
- The engine's internal key for the target language is still `"es"` (variables, `S.region` "es" = France, "latam" = Québec).
  What the learner sees, hears and is listened to is French: `regLang()` fr-FR / fr-CA, voices `^fr`, Whisper `fr`.
- Storage: every localStorage key is stored as `delf:` + key (shim `DELF-STORE`, first script in <head>), so Route DELF
  and Ruta DELE never share progress even on the same site. Caches are `route-delf-*`.
- French voices read numbers themselves: `numsEs` and the Spanish `ttsSay` rules are off.
- Modules whose content is still Spanish show «Coming in French» (`window.__frSoonRx`); Profe's Spanish-only practice
  icons are hidden (`#fr-hide`); the video call is on, its French is in `engine_vcall.py`. Open a module only when its French content
  exists: remove it from `__frSoonRx` in langpack.py in the same change.

## Before every commit
- `sh tools/fr/rebuild.sh`, then `node tools/profe_check.js` and `node tools/fr/check_fixes.js` (the French grammar checker);
  after a change to Profe's chat or call also `node tools/fr/check_call.js` and `node tools/fr/check_drill.js`, and after a change to voices or Profe's look or to read-aloud `node tools/fr/check_face.js` and `node tools/fr/check_aloud.js`.
- Smoke test: the page opens with no errors on #inicio, #curso, every #a1-uN, #a1-exam, a Check yourself card and Profe.
- Commit messages say what changed for the learner; end with «costs: no impact» unless an outside service changed.

## Working together
- Small commits, one topic each. Pull before you start; never force-push main.
- Content work (new units, A2–C2) goes in its own files under tools/fr/; engine changes need a note in tools/FRENCH_PORT.md.
- Copyright: write all content yourselves. Never paste textbook pages, song lyrics or exam papers.
- The engine's history (why it works as it does) is in tools/RUTA_DELE_HISTORY.md.
