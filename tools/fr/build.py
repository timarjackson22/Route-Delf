#!/usr/bin/env python3
"""Route DELF: build the French course into index.html (re-runnable).

Writes everything between the markers /* ==FR-COURSE== */ … /* ==/FR-COURSE== */
(on the first run it replaces the six COURSE.push blocks of the Spanish course).
A1 = tools/fr/a1_part1.py + a1_part2.py; A2–C2 are shells until their units are written.
"""
import json, re, sys, runpy, os
HERE = os.path.dirname(os.path.abspath(__file__))
page = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(page, encoding="utf-8").read()

def units(*files):
    out = []
    for f in files:
        out += runpy.run_path(os.path.join(HERE, f))["U"]
    for i, u in enumerate(out):
        for k in ("t", "s", "v", "g", "x", "xi"):
            assert k in u, f"unit {i+1} misses {k}"
        for g in u["g"]:
            for r in g.get("rows", []):
                assert len(r) == len(g["h"]), f"unit {i+1} «{g['t']}»: row {r} vs header {g['h']}"
        for q in u["x"]:
            assert "___" in q[0] or q[0].endswith("___"), f"unit {i+1}: no blank in {q[0]}"
        for m in u.get("mc", []):
            assert 0 <= m[2] < len(m[1]), f"unit {i+1}: bad answer index {m}"
    return out

EXAM_A1 = {
  "total": "≈ 1 h 20 + speaking 5–7 min",
  "pass": "50 / 100, with at least 5 / 25 in each test",
  "groups": ["Each of the four tests is marked out of 25"],
  "tests": [
    {"n": "Compréhension de l'oral", "en": "Listening", "min": "20 min", "tasks": "3–4 exercises · 25 points",
     "what": ["Exercise 1|a phone message or announcement: who, when, where", "Exercise 2|short public announcements (station, shop)", "Exercise 3|a short conversation, pick the right information", "Exercise 4|short dialogues matched to pictures"],
     "tips": ["Each recording plays twice: read the questions first.", "Numbers, times and prices are almost always asked.", "Don't leave a blank."]},
    {"n": "Compréhension des écrits", "en": "Reading", "min": "30 min", "tasks": "4 exercises · 25 points",
     "what": ["Exercise 1|a short letter, email or note", "Exercise 2|directions or a plan", "Exercise 3|signs, notices and timetables", "Exercise 4|an advert or practical document"],
     "tips": ["Look for days, times, places and prices.", "The answer is in the text: don't add what you know.", "Copy words exactly when you must write them."]},
    {"n": "Production écrite", "en": "Writing", "min": "30 min", "tasks": "2 exercises · 25 points",
     "what": ["Exercise 1|fill in a form (name, address, nationality, dates)", "Exercise 2|a short message, postcard or email of about 40 words"],
     "tips": ["Answer every point the task asks for.", "Open and close properly: Salut Léa ! / Bisous, … ; Bonjour, / Cordialement, …", "Check agreements and accents before you hand in."]},
    {"n": "Production orale", "en": "Speaking", "min": "5–7 min + 10 min to prepare", "tasks": "3 parts · 25 points",
     "what": ["Part 1|entretien dirigé: the examiner asks about you", "Part 2|échange d'informations: ask questions from word cards", "Part 3|dialogue simulé: a shopping role-play with prices"],
     "tips": ["Prepare key words, not sentences.", "Lost? Vous pouvez répéter, s'il vous plaît ?", "Short correct sentences beat long broken ones."]}],
  "models": [
    {"k": "Writing · Exercise 2", "task": "You are on holiday. Write a postcard to a friend: where you are, the weather, what you do, when you come back. (about 40 words)",
     "text": "Salut Camille !\nJe suis à Nice avec ma sœur. Il fait beau et chaud. Le matin, nous allons à la plage et l'après-midi, nous visitons la ville. J'adore la cuisine ici ! Je rentre samedi.\nBisous,\nAnna",
     "notes": ["43 words, inside the limit", "Every point answered: place, weather, activities, return", "A1 verbs: être, faire, aller, visiter, adorer"]},
    {"k": "Speaking · Part 1", "task": "Entretien dirigé: answer the examiner's questions about yourself.",
     "text": "Bonjour. Je m'appelle Daniel Brown. J'ai vingt-huit ans. Je suis jamaïcain, de Kingston, mais maintenant j'habite à Montréal. Je parle anglais et un peu français. Je suis ingénieur. J'aime voyager, cuisiner et faire du vélo. J'apprends le français parce que je travaille avec des collègues français.",
     "notes": ["Name, age, nationality, home, languages, job, likes", "parce que gives a reason", "Practise it aloud: about one minute"]}]}

def exam_shell(name, total, pas):
    return {"total": total, "pass": pas, "groups": ["Each of the four tests is marked out of 25"], "tests": [
        {"n": "Compréhension de l'oral", "en": "Listening", "min": "", "tasks": "", "what": [], "tips": []},
        {"n": "Compréhension des écrits", "en": "Reading", "min": "", "tasks": "", "what": [], "tips": []},
        {"n": "Production écrite", "en": "Writing", "min": "", "tasks": "", "what": [], "tips": []},
        {"n": "Production orale", "en": "Speaking", "min": "", "tasks": "", "what": [], "tips": []}], "models": []}

MOCK_A1 = [
  ["Comment tu ___ ?", ["t'appelles", "s'appelle", "m'appelle"], 0],
  ["Ma sœur ___ 25 ans.", ["est", "a", "fait"], 1],
  ["Je vais ___ cinéma.", ["à le", "au", "du"], 1],
  ["Il ___ beau aujourd'hui.", ["est", "a", "fait"], 2],
  ["Je ne bois pas ___ café.", ["du", "de", "le"], 1],
  ["Elle est ___.", ["français", "française", "Française"], 1],
  ["Nous ___ à sept heures.", ["nous levons", "se lèvent", "me lève"], 0],
  ["C'est ___ mère.", ["mon", "ma", "mes"], 1],
  ["Hier, j'___ un film.", ["ai vu", "vais voir", "vois"], 0],
  ["70 =", ["septante", "soixante-dix", "soixante et dix"], 1]]

L = [
  dict(id="a1", name="A1", label="Découverte", hours="≈ 60–100", desc="Introduce yourself, ask and answer simple personal questions, and handle everyday situations when people speak slowly and clearly.", lang="Explanations in English",
       units=units("a1_part1.py", "a1_part2.py"), exam=EXAM_A1, mock=MOCK_A1),
  dict(id="a2", name="A2", label="Survie", hours="≈ 150–200", desc="Coming soon: everyday exchanges, the past and the future, short texts about familiar topics.", lang="Explanations in English", units=[], exam=exam_shell("A2", "≈ 1 h 40 + speaking 6–8 min", "50 / 100, at least 5 / 25 in each test"), mock=[]),
  dict(id="b1", name="B1", label="Seuil", hours="≈ 350–400", desc="Coming soon: travel, work and opinions; follow the main points of clear speech.", lang="Explanations in English", units=[], exam=exam_shell("B1", "≈ 1 h 45 + speaking 15 min", "50 / 100, at least 5 / 25 in each test"), mock=[]),
  dict(id="b2", name="B2", label="Avancé", hours="≈ 550–650", desc="Coming soon: argue a point of view, understand longer texts and debates.", lang="Explications surtout en français", units=[], exam=exam_shell("B2", "≈ 2 h 30 + speaking 20 min", "50 / 100, at least 5 / 25 in each test"), mock=[]),
  dict(id="c1", name="C1", label="Autonome (DALF)", hours="≈ 800–1 000", desc="Coming soon: complex texts, synthesis and structured argument (DALF C1).", lang="Explications en français", units=[], exam=exam_shell("C1", "≈ 4 h + speaking 30 min", "50 / 100, at least 5 / 25 in each test"), mock=[]),
  dict(id="c2", name="C2", label="Maîtrise (DALF)", hours="≈ 1 000+", desc="Coming soon: near-native precision (DALF C2).", lang="Explications en français", units=[], exam=exam_shell("C2", "≈ 3 h 30 + speaking 30 min", "50 / 100, at least 10 / 50 in each test"), mock=[]),
]

js = "/* ==FR-COURSE== */\n" + "".join("COURSE.push(" + json.dumps(l, ensure_ascii=False) + ");\n" for l in L) + "/* ==/FR-COURSE== */"
a, b = s.find("/* ==FR-COURSE== */"), s.find("/* ==/FR-COURSE== */")
if a >= 0:
    s = s[:a] + js + s[b + len("/* ==/FR-COURSE== */"):]
else:
    i = s.find("COURSE.push({")
    j = s.find("\n});\n\nconst VOCAB")
    assert 0 < i < j, "COURSE blocks not found"
    s = s[:i] + js + s[j + 4:]
# The Spanish lesson extras must not merge into French units.
m = re.search(r"const LXS = \{", s)
if m and not s[m.start():m.start() + 40].startswith("const LXS = {};"):
    d, end = json.JSONDecoder().raw_decode(s[m.end() - 1:])
    s = s[:m.start()] + "const LXS = {};" + s[m.end() - 1 + end:].lstrip(";")
    s = s.replace("const LXS = {};", "const LXS = {};", 1)
open(page, "w", encoding="utf-8").write(s)
n = sum(len(l["units"]) for l in L)
print(f"French course embedded: {n} units (A1 {len(L[0]['units'])})")
