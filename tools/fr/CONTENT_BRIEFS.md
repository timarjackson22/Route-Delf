# Route DELF: briefs for exam papers, grammar guides and practice

Read first: SYLLABUS.md (the exam table, what each level covers, and the rules for lessons: they all apply here: our own words only, French typography,
straight apostrophes ', France as the default with a Québec touch where natural, the whole French-speaking world, true facts, no invented statistics
presented as real (say "selon une enquête" only about clearly fictional towns or firms), no real people quoted, no other course or app named, nothing about Spanish).

## 1. Exam papers: `<level>_papers.py` → `EXAMS = [paper, paper]` (two complete papers per level)
`dict(theme="Voyage et logement", auditiva=[task…], lectura=[task…], escritura=[task…], oral=[task…])` (the keys are the engine's internal names: listening, reading, writing, speaking).
Every task: `t="Exercice 1"`, `ins` = instruction in French (vous), `en` = the same, short, in English.
- Listening: `audio=[["Femme", "…"], ["Homme", "…"], "Message 1."]`: a pair = a speaker (a name or role; at most 2 speakers alternate well) and what is said; a plain string = the announcer. Spoken French, natural for the level. `q=[dict(q="…", o=["…","…","…"], a=0)]`, 3 options (a = right index; the build shuffles the options). Matching: put `opts=[…]` (more options than questions) on the task and `q=[dict(q="Message 1", a=2)]`.
- Reading: `texts=[dict(h="Titre", b="texte\n\nparagraphe")]` + `q` as above, or `opts` + `q` for matching (person → advert).
- Writing: `task` (French, complete situation), `type` ("lettre formelle", "e-mail amical", "essai"…), `reg` "formal" / "informal" / "neutral", `words=[min, max]`, `points=[dict(es="French point", en="English point", kw=["stems", "without accents"])]` (4–6), `model` (our own full answer, within `words`), `source` when there is something to read. A1 Exercise 1: `form=[ten labels]` in place of words / points / model.
- Speaking: `task`, `prep` (minutes), `speak` (minutes), `words=[min,max]`, `points`, `model`; `card` = the document or role card shown; `ask=[questions]` = the examiner's questions, asked one by one, for interviews, role-plays and the debate.
Text in `card`, `source`, `texts` may use **bold**. Questions test meaning, inference and attitude, never outside knowledge; wrong options are plausible and clearly wrong; the right option is not regularly the longest; questions follow the order of the text. Each listening and reading paper has these many questions and sizes:
| | Listening | Reading | Writing | Speaking |
|---|---|---|---|---|
| A1 | 4 tasks, 5+5+5+5 q: message (50–70 words), announcement, instructions or phone message, five mini-dialogues matched to situations | 4 tasks, 5 q each: message/e-mail, directions or invitation, adverts or timetable, short article (60–120 words each) | form of 10 lines; message 40–60 words | interview (prep 0, speak 1); exchange of information: `card` with six word prompts, the learner asks questions (prep 10, 2); role-play in a shop or service (prep 0, 2) |
| A2 | 4 tasks: six short announcements/messages (6 q), radio extracts (6), a phone message (6), four conversations matched to situations (4 + 2 distractors) | 4 tasks: six people → adverts (6 of 8), an e-mail (6), instructions or rules (6), an article (6) | an experience told 60–90; reply to an invitation etc. 60–90 | guided interview (0, 1.5); monologue (10, 2); role-play (0, 3.5) |
| B1 | 3 tasks: conversation (6 q, 200–250 words), radio interview (8, 300–350), report or talk (8, 300–350) | 3 tasks: four offers against five criteria, "which one suits?" as mc (8 q), article (8, ~350 words), article with an opinion (8, ~400) | one essay, letter or article with an opinion 160–200 | interview (0, 2.5); interaction, solving a problem (0, 3.5); point of view on a short `card` text of 90–120 words (10, 6) |
| B2 | 3 tasks: interview (8 q, 450–550 words), report or lecture (8, 450–550), three short extracts (6, ~120 words each) | 3 tasks: informative text (8, 500–600 words), argumentative text (8, 500–600), four short opinions on one question → who says what (6 q with `opts`) | one argued text 250–320 (formal letter in one paper, contribution to a debate or article in the other) | argued monologue from a `card` of 120–160 words (30, 7) with `ask` of 4 challenging questions for the debate as a second task (0, 12) |
| C1 | 2 tasks: a long interview or lecture (12 q, 900–1,100 words), two short items (6 q, ~180 words each) | 1 long text of 1,300–1,600 words (15 q: structure, attitude, inference, meaning in context) | synthesis 200–240 words of two documents (`source`, ~450 words each); argued essay 250–320 | presentation from a `card` with two documents of ~300 words each (60, 9); discussion `ask` 5 (0, 15) |
| C2 | none (`auditiva=[]`) | none (`lectura=[]`) | one task: `source` = a file of 3–4 documents, ~1,800 words; a structured text 700–850 words with full `model` | three tasks: report the content of a recording (`audio`, 1,100–1,400 words, a radio debate or lecture; prep 60, speak 6), a developed point of view on its question (0, 9), debate `ask` 6 (0, 12) |
C1 and C2 writing instructions name the reader, the medium and the aim. Check: `python3 tools/fr/check_papers.py <level>` prints OK.

## 2. Grammar guides: `guides_1.py`, `guides_2.py` → `G = [guide, …]`
A guide is the deep, cross-level treatment of one topic, for a learner who looks something up. `dict(id="passe-compose", t="Le passé composé", en="The passé composé", lvl="a2", intro=…, sec=[…], decide=[…], pit=[…], x=[…], mc=[…], fix=[…], ai=…)`.
- `intro` 90+ words, English: the idea behind the topic, how English does it, the one question to ask yourself.
- `sec`: 8–12 blocks like the lessons' `g`: `t`, `r` (the rule WITH its reason, 30+ words), `h` + `rows` (tables, wherever forms are compared), `n` ["label|text"], `e` [[French, English]] 3–5 per block. From A1 basics up to B2–C1 refinements; say in the label which level a refinement belongs to ("B2").
- `decide` 6–9 steps "Question? → answer"; `pit` 8+ "Mistake|«wrong» → «right»: why"; `x` 20, `mc` 10, `fix` 8 in the lessons' format; `ai` 600–900 characters: the whole topic in compact notes for the tutor.
Check: `python3 tools/fr/check_guides.py 1` prints OK.

## 3. Practice per level: `<level>_read.py` (R), `<level>_write.py` (W), `<level>_roleplay.py` (RP), `<level>_trans.py` (TR)
The A1 files are the model: read their header and two items of each, and keep every field. `u` = the unit of that level after which the learner can do it; ids like `reading-b1-01`, `b1-1`, `rp-b1-01`.
- R: one text per unit (A2 120–170 words, B1 220–300, B2 380–480, C1 550–700, C2 650–850), a different kind each time (layouts as in A1's file; "article" from B1 up), sentence by sentence with English; `gl` 8–15 harder words; 5–8 questions, 3–4 options.
- W: 6–8 tasks in the level's DELF / DALF formats (see the exam table), `tarea` "Exercice 1" / "Exercice 2" ("Exercice unique" at B1, B2; "Synthèse" / "Essai argumenté" at C1; "Production écrite" at C2, words [350, 500]: a training length), with model answers inside `words`. No `form` after A1.
- RP: 8 role-plays, 5–7 steps: the DELF speaking situations of the level (from B1: solve a problem, persuade, defend a view), `accept` keys generous (stems).
- TR: 10–12 sentences per unit, unit → [[English, "answer|other answer", rule]]; every natural variant.
Check: `python3 tools/fr/check_practice.py <level>` prints OK.
