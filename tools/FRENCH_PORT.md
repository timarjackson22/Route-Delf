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
  dictdata/fr-en.json (full dictionary since engine_texts) from the lessons' vocabulary, the glossaries, about 120 verbs and the little words. The build stops on a word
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

## Phase 3 (A2 to C2, exams, library)
What is taught follows the DELF / DALF programme and the usual order of the great French courses; every text, example and exercise is our own.
- ✅ Lessons A2 (10 units), B1 (10), B2 (9), C1 (8), C2 (6): `<level>_part1.py`, `<level>_part2.py`; exam guide, mock and vocabulary per level: `<level>_exam.py`. SYLLABUS.md has the
  plan, CONTENT_BRIEFS.md the format of every content file. `content.py` says which levels are finished (`PRACTICE`, `PAPERS`, `GUIDES`) and which addresses stay closed (`soon()`).
- ✅ Practice for every level: `<level>_read / _write / _roleplay / _trans.py` (53 texts, 49 writing tasks, 56 role-plays, a translation bank). Checked by `check_practice.py <level>`.
- ✅ Exams: two complete papers per level, `<level>_papers.py` → examdata/ (`make_papers.py`), in the official format (CONTENT_BRIEFS section 1), `check_papers.py`.
- ✅ Dictionary: `<level>_words.py` holds the words the texts use beyond the lessons' vocabulary; `missing_words.py <level>` lists what is still unexplained; the build stops on any.
- ✅ Library: 18 grammar guides (`guides_1/2.py`), one-page sheets (`cheats.py`), word bank (engine_words.py: the lessons' words by unit + dictionary + verbs), survival kit (`kit.py`),
  word builder (`wordbuilder.py`), synonyms (`synonyms.py`), picture dictionary (`visual.py`: French words for the engine's drawings, France / Québec pairs), 658 verbs (`make_verbs.py`).
- ✅ Grammar hub: `gram_<name>.py` (12 lists, about 1,550 words, each with rules and mistakes; `check_gram.py`) → gramdata/<id>.json (`engine_grammar.py`). The ids stay the engine's.
- ✅ Profe: conjugation (engine_conj.js: French tenses per level, agreement with être, elision; typed answers letter by letter, spoken ones by sound), survival kit, synonyms, word builder.
- ✅ Business flashcards (#repaso-bizfin): 36 topics, about 2,100 cards with an example each (`biz_1.py` … `biz_6.py`, CONTENT_BRIEFS section 10, `check_biz.py`; no card twice). engine_biz.py: topic picker, example and note on the back,
  «business» filter in the word bank. The pronunciation line (`ipa`) and the region label of the engine's flashcards were Spanish and are off. While a file is half written: `BIZ_DRAFT=1 sh tools/fr/rebuild.sh`.
- ✅ Profe: DELF / DALF oral. 117 tasks (`<level>_oral.py`, CONTENT_BRIEFS section 9), in the parts of the real exam; `check_oral.py` checks their shape, `grade_oral.js` that the app marks every sample answer 23/25 or more.
  Engine (engine_oral_a.js, engine_oral_b.js, embedded by engine_oral.py): new modes `cards` (A1: the learner asks, Profe replies) and `rec` (C2: a recording heard twice), «Full oral» (one task of each part, marks at the end),
  sample answers to the examiner's questions, keywords matched from the start of a word, and three limits on the mark: not in French, off the subject, points left out. While a level is half written: `ORAL_DRAFT=1 sh tools/fr/rebuild.sh`.
- ✅ Your own texts (#leer-add: paste, photos of pages, PDF, Word, web link) and the word page (#palabra-…). `dict_fr.json.gz` = Wiktionary's French entries (CC BY-SA 4.0) from the npm packages @langle/fr and
  @langle/fr-en, versions and checksums fixed in `make_dict.py` (run by hand, only to refresh). `dictionary.py` puts the lessons' meanings on top and writes dictdata/fr-en.json (32,700 words, most used first: the index is the rank)
  and fr-xp.json (13,900 expressions). engine_texts.js / engine_texts_x.js, embedded by engine_texts.py: look-up, sentences, French page furniture, glossary, quiz, AI questions, expressions with the verb conjugated or words
  in between. The engine's own functions stay under the name …0. Level estimate: fitted on 221 graded texts of the app; 189 land within one level, sentence length does most of the work, so dialogues score low.
  Android: the app's offline translator (TranslateBridge.java) reads French since Route DELF has its own app (`AndroidTR.lang()` = "fr"); on the web sentences go to MyMemory (fr → en).
- ✅ Videos (#videos): a short list of 43, A1 to C1, all readable along (the owner, December 2026: «too many, and a lot don't have captions»; there were 145). `videos.py` says the rule and how it was checked:
  32 videos have French subtitles in the picture (seen on still frames), 11 songs have timed lyrics as long as the video (`LYRICS`: the LRCLIB number; the page takes that version, not the first one found).
  Before you add a video, check it the same way; `python3 tools/fr/check_videos.py` asks YouTube and LRCLIB again. YouTube's own subtitles are switched on only for videos the learner adds. The word being sung moves at
  about 0.3 s a syllable from the start of its line (it used to crawl through the music between two lines). Lyrics of another length than the video (a learner's own song) say so and offer «Tap when the singing starts».
  Nobody has played them for this list: levels are estimates, the tasks are open. Informal words for lyrics and Words › Informal: `slang.py`. Nothing yet for the exam, the news, sport, Switzerland or C2: none found with French subtitles.
- ✅ Video call with Profe (`engine_vcall.py`, `VC_FLAG = true`) and the French of his chat (`engine_chat.py`): what he says, the commands he hears (répète, plus lentement, raccroche…), names, goodbyes, «je ne comprends pas»
  (simpler French → the key word in English → English → an easier question), when to correct, thinking aloud (France / Québec), mouth shapes from French sounds (`g2fr`), subtitles with the French space before «! ?».
  A mistake that can't be heard (mangé / manger, ses / ces) is not corrected in a call: the spelling is the phone's.
  `node tools/fr/check_call.js` proves what he understands: 72 cases, and every short sentence of Read & Listen must reach him unchanged. JS `\b` fails next to «é, à, ê»: use the letter classes at the top of the file.
  Not tested: a real microphone, real voices and a real AI's replies (the tests imitate the phone).
- ✅ Profe's face goes with the voice (`engine_face.py`): the voice is chosen first, then the face (`pvFaceKey`): Luis–Ana, Diego–Carmen, Mateo–Sofía. Checked at start, when the phone's voice list changes, before a call opens
  and at each French sentence of a call. The learner's own choice (`TS.pav`, `pvMine()`) is kept and comes back when a voice suits it; a French voice picked by hand wins over the picture. French and English voices are of the same gender when the phone has both.
  Who is who: `FR_VOICES` / `FR_CODES` (Readium speech lists). Chrome on Android names only the language («français France»): taken for a woman's voice (the default of Google and Samsung) until the learner taps «It's a man's voice» (`TS.vxg`).
  Always the photo of a real person, never the drawn face (the owner, December 2026): the «Drawn» option is gone; while the moving photo loads, or without WebGL, the same photo is shown still. The drawn scene stays hidden: the photo's movements come from it.
  Never fall back to «p:luis» in new code: use `pvFaceKey()`. `node tools/fr/check_face.js` opens a call on 22 simulated phones and computers and compares face and voice.
- ✅ Study plan, Today's quest, placement test: open, built from the French lessons.
- ✅ Profe's drills (`engine_drill.js` / `.py`): «je veux pratiquer les verbes / le verbe aller au futur / la traduction» starts six questions in the chat or in a call. The app
  marks them (no AI); commands: un indice, je ne sais pas, passe, répète, stop. A question of the learner's own goes to Profe, who then comes back to the exercise (`__frd.back`). The Spanish
  drills (`tCur.drill`, `tCur.trd`) stay off. Test: `node tools/fr/check_drill.js`.
- ✅ Two voices in one sentence (`engine_aloud.js` / `.py`): every word gets a weight, French or English, and the split of the text that costs least wins (`faSplit`); read-aloud, page view and
  Profe's voice all use it. A word read by the wrong voice: give it a weight in `FA_F`, `FA_E` or `FA_0`. Test: `node tools/fr/check_aloud.js`.
- ✅ The Android app (`android/`, package `app.routedelf`): its own app, installed next to Ruta DELE, with its own data, name and icon («Ç»; web icons too). French for speech, voices, captions and the offline
  translator; «Ok prof» listens with Vosk's small French model (release tag `vosk`, put there by the `vosk-model` workflow, which first runs `tools/fr/vosk_wake_test.py`). A push to main that touches `android/`
  builds `route-delf.apk` into the release `apk`; run the workflow on a branch for a test build (`apk-test`). The user agent keeps `RutaDELEApp`: the shared engine looks for it. `engine_android.py` points the page to this app.
- Engine changes: engine_guides, engine_words, engine_library, engine_conj, engine_grammar, engine_verbs, engine_exam, engine_oral, engine_biz, engine_texts, engine_videos, engine_chat, engine_vcall, engine_face, engine_drill, engine_aloud, engine_android (.py patches run by practice.py). A patch of a patch must also work on a page where the first one is
  already applied: if a text you replace was changed since the last commit, `git checkout index.html`, then rebuild twice and compare.

## Closed («Coming in French»)
Nothing: every module has French content.

## Conduct policy and help lines (tools/fr/engine_safety.py)
- What the learner says is recognised in French as well as English before any AI sees it. Help lines: France 3114, Canada 9-8-8, Belgium 0800 32 123,
  Switzerland 143, US 988 (checked December 2026: check them again each year).
- After adding words to a list, run every French sentence of the app through `__safeIn(t, {peek: 1})`: «en retard» was once read as an English insult.

## Known gaps in the engine (French)
- The grammar checker (`tools/fr/engine.js`: A1–A2 rules in `frFixes`, B1–C1 rules in `frFixesUp`: subjunctive, si, que / qui / dont, participles, verbs with à / de, comparison, pronoun order,
  calques of English) works by rules only: it stays silent on what it doesn't know. The usage knowledge (synonyms) is off: a right
  answer missing from a sentence's list is refused unless the learner has the AI second look.
- Written spelling is checked against the app's own dictionary. The full French Hunspell dictionary (npm `dictionary-fr`, MPL 2.0) was tried: 4 s and 460 MB in nspell, too heavy for a phone.
  gramdata/es.* and nspell are no longer loaded.
- Android: built by GitHub, not yet tried on a real phone (microphone, voices, AI, captions).

## Order of work
1. ✅ Engine in French + A1 lessons. 2. ✅ A1 practice. 3. ✅ DELF / DALF papers. 4. ✅ A2 → C2 lessons and practice. 5. ✅ Library.
6. A native-level read-through of all content by a person. 7. ✅ Android app.
