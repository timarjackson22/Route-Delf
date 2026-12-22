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

## Open now
Lessons A1, Mastery, Check yourself (built from the lessons), lesson flashcards, the A1 exam guide, Profe's chat
and his Vocabulary practice, progress, settings, My mistakes.

## Closed («Coming in French») until their content is French
| Module | Route | What it needs |
|---|---|---|
| A2, B1, B2, C1, C2 lessons | #a2-u1 … | units in tools/fr/<level>_part*.py |
| Quick drill | #drill | its own exercises use Spanish words; switch them to the lessons' vocabulary |
| Read & Listen | #leer | French texts (tools/content/add_*.py pattern) |
| Writing tasks | #escritura | French DELF writing tasks + the grader's French checks |
| Grammar, verbs, guides, cheat sheets | #gramatica, #verbos, #guias | French reference pages; French conjugation data |
| Word bank, synonyms, Word Builder, Survival Kit, picture dictionary, videos | #palabras … | French word lists |
| Full exams, mock skills, placement test | #a1-examen…, #nivel | DELF papers written from scratch |
| Today's session | #hoy | needs the practice above |
| Profe's role-plays, translation, verbs, DELF oral, video call | Profe | French scenarios and spoken lines |

## Known gaps in the engine (French)
- The grammar checker (`quickFixes`), the answer judge and the usage knowledge are Spanish rules: in French they find
  nothing (no false corrections, but no help either). French rules come with phase 2.
- Read-aloud: a sentence that mixes English and French («Age uses avoir: elle a vingt ans») is read by one voice.
- Android: the APK still carries Ruta DELE's package name; a separate French app comes in phase 6.

## Order of work
1. ✅ Engine in French + A1 lessons.
2. A1 practice: Quick drill, Read & Listen (10 short texts), writing tasks, role-plays, translation bank.
3. DELF A1 exam: two full papers with recordings.
4. A2 → C2 lessons, one level at a time.
5. Library: grammar, verbs (French conjugation data), word bank.
6. Android app.
