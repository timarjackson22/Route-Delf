# Route DELF — the French port: status and plan

Build prompt and decisions: «Route DELF — French A1–C2 copy of Ruta DELE: build prompt» (Claude Doc).

## Done (phase 1)
- Engine copied from Ruta DELE v444; language pack (tools/fr/langpack.py): French voices and mic (fr-FR, fr-CA),
  France / Québec setting (France by default), storage of its own (`delf:` keys), Route DELF / DELF / DALF names,
  Profe's brief in French terms, French letters in word patterns, French-vs-English detection for read-aloud.
- A1 complete: 10 units (tools/fr/a1_part1.py, a1_part2.py) — sounds and alphabet; greetings and être / s'appeler / avoir;
  numbers, date and time; nouns, gender and articles; family, possessives and adjectives; home, town, au / du, aller;
  -er and reflexive verbs; food, partitive, vouloir / pouvoir / prendre; leisure, faire, jouer à / de, negation;
  aller + infinitive, a first passé composé, questions. Each unit: vocabulary, grammar with reasons, examples,
  a dialogue, Mastery (fill-in, multiple choice, translation, correct the mistake), common mistakes, spelling note.
- DELF A1 exam guide (four tests, timings, pass mark 50/100 with 5/25 per test) and a 10-question mock.

## Phase 2 (A1 practice)
`tools/fr/practice.py` (last step of rebuild.sh) checks and embeds the practice content, then patches the engine; `engine_*.py` hold
the patches (each one stops the build if the engine text it expects has changed).
- ✅ Read & Listen: ten texts (tools/fr/a1_read.py), one kind each: chat, announcement, small ad, email, directions, interview, menu,
  weather, story, festival. `u` = the unit a text follows: it uses no grammar from later units.
- ✅ French dictionary for tap-a-word, Verbatim and the read-aloud voice switch: tools/fr/lexicon.py builds `TG` and
  dictdata/fr-en.json from the lessons' vocabulary, the glossaries, about 120 verbs and the little words. The build stops on a word
  without a meaning (names go in names.py). It replaces the 6,300-form Spanish `TG`; the Spanish expression bank is off.
- ✅ Check yourself and Quick drill (engine_check.py + engine.js). Phase 1 left Spanish drills in Check yourself (papa / papá, stressed
  syllables, tildes, «yo / tú» conjugation, Spanish exam texts in the chapter challenge); they are now French: sound pairs (tu / tout,
  deux / douze, français / française), accents with the reason, misspellings, French persons. No syllable or stress drills: French always
  stresses the last sounded syllable. Quick drill uses units 1…`frReach()` = the highest unit opened, so nothing is asked before it is taught.
- ✅ Writing (a1_write.py, engine_write.py): nine DELF A1 tasks (one form, eight short messages, 40 words), each with a model answer, marked out
  of 25. A task opens its grammar from the units before it (`u`).
- ✅ Role-plays (a1_roleplay.py, engine_roleplay.py): 13 situations of 5 steps, units 2–10. `@num @place @nat @spell` in an accept list = any
  number, place, nationality, spelled word.
- ✅ Translation (a1_trans.py, engine_trans.py): 125 sentences of our own plus the lessons' examples, both directions, only from units already
  opened. Every sentence lists its other right answers (tu / vous, on / nous, question forms).
- ✅ French grammar checker (`frFixes` in engine.js, used by Writing, role-plays, translation and Profe's corrections): 15 groups of rules, each
  with its reason. `node tools/fr/check_fixes.js` proves it: no correction on any right sentence of the course, and every planted mistake caught.
  Run it after any change to engine.js or the content.
- `python3 tools/fr/teach_order.py` lists words used before a unit teaches them (to read through; it does not stop the build).
- New functions in engine.js share one scope with the whole engine: search index.html for the name first (the Survival Kit has a `frBank`).

## Open now
Quick drill, Read & Listen (A1), Writing (A1), lessons A1, Mastery, Check yourself (built from the lessons), lesson flashcards, the A1 exam guide,
Profe's chat and his Vocabulary, Role-play and Translate practice, progress, settings, My mistakes.

## Closed («Coming in French») until their content is French
| Module | Route | What it needs |
|---|---|---|
| A2, B1, B2, C1, C2 lessons | #a2-u1 … | units in tools/fr/<level>_part*.py |
| Your own texts (paste, link, PDF, photos) | #leer-add | a full French–English dictionary |
| Grammar, verbs, guides, cheat sheets | #gramatica, #verbos, #guias | French reference pages; French conjugation data |
| Word bank, synonyms, Word Builder, Survival Kit, picture dictionary, videos | #palabras … | French word lists |
| Full exams, mock skills, placement test | #a1-examen…, #nivel | DELF papers written from scratch |
| Today's session | #hoy | its plan rewritten for the French practice (all of it now exists for A1) |
| Profe's verbs, patterns, synonyms, DELF oral, video call | Profe | French scenarios and spoken lines |

## Known gaps in the engine (French)
- The grammar checker knows A1 rules and A1 words only; it stays silent on what it doesn't know. The usage knowledge (synonyms) is off: a right
  answer missing from a sentence's list is refused unless the learner has the AI second look.
- Some drills inside Profe's chat are still Spanish.
- Read-aloud: a sentence that mixes English and French («Age uses avoir: elle a vingt ans») is read by one voice.
- Android: the APK still carries Ruta DELE's package name; a separate French app comes in phase 6.

## Order of work
1. ✅ Engine in French + A1 lessons.
2. ✅ A1 practice: Quick drill, Read & Listen (10 short texts), writing tasks, role-plays, translation bank.
3. DELF A1 exam: two full papers with recordings.
4. A2 → C2 lessons, one level at a time.
5. Library: grammar, verbs (French conjugation data), word bank.
6. Android app.
