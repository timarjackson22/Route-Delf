"""Route DELF: the full dictionary of the app = the open dictionary (dict_fr.json.gz, make_dict.py) with the lessons' own words and meanings on top.
lex(TG)  → dictdata/fr-en.json: {"nf", "L": [[word, pos, meaning, "other forms", [[pos, meaning], …], gender]]}, most used words first (the index is the rank)
exprs()  → dictdata/fr-xp.json: {"P": [[expression, pos, meaning, [], [], null]], "W": {}} (the shape of the engine's expression bank)"""
import gzip, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = json.loads(gzip.open(os.path.join(HERE, "dict_fr.json.gz")).read())
COMMON = 20000                                                  # words after this rank are shown as «less common»
OWN_X = {"il y a": "there is, there are; (before a length of time) ago", "est-ce que": "(makes a question)", "ce que": "what", "ce qui": "what", "s'il vous plaît": "please", "s'il te plaît": "please",
         "n'est-ce pas": "isn't it?, right?", "tout à l'heure": "later on; a moment ago", "en train de": "in the middle of (doing something)", "quelqu'un": "someone, anyone", "quelque chose": "something, anything"}   # meanings of our own, clearer for a learner
bare = lambda g: re.sub(r"\s*\([^)]*\)", "", g).strip().lower()

def pack(w, forms):
    """each form as «n letters cut + ending», or ~form"""
    out = []
    for f in forms:
        k = 0
        while k < min(len(w), len(f)) and w[k] == f[k]: k += 1
        end = f[k:]; out.append(f"{len(w) - k}{end}" if k >= 2 and not re.match(r"\d", end) else "~" + f)
    return "|".join(out)

def join(first, more):
    """our meaning first, then what the dictionary's senses add to it («to forbid» + «to forbid, ban, prohibit» = to forbid; to ban, prohibit)"""
    key = lambda x: re.sub(r"^(to|the|an?) ", "", bare(x)); have = {key(x) for x in re.split(r"[;,]", first)}; add = []
    for g in more.split("; "):
        if re.search(r"\([^)]*,|…", g): parts = [g] if key(g.split(" (")[0]) not in have else []      # a comma inside brackets: all or nothing
        else: parts = [x.strip() for x in g.split(",") if x.strip() and key(x) not in have]
        if not parts: continue
        have |= {key(x) for x in parts}; x = ", ".join(parts)
        add.append("to " + x if g.startswith("to ") and not x.startswith("to ") else x)
    return "; ".join([first] + add[:3])

def lex(TG):
    own = {k: v for k, v in TG.items() if not v[0]}
    L, seen = [], set()
    for w, pos, en, forms, extra, g in SRC["L"]:
        o = own.get(w)
        if o:
            seen.add(w); same = [e for e in [[pos, en]] + extra if e[0] == o[1]]; rest = [e for e in [[pos, en]] + extra if e[0] != o[1]]
            pos, en, extra = o[1], join(o[2], same[0][1] if same else ""), [e for e in rest if bare(e[1]) != bare(o[2])]
        L.append([w, pos, en, pack(w, forms), extra, g])
    new = [[k, v[1], v[2], "", [], ""] for k, v in own.items() if k not in seen]
    L[1500:1500] = new                                          # words only the lessons have: everyday words, ranked as such
    out = []
    for e in L:
        while len(e) > 2 and not e[-1]: e.pop()
        out.append(e)
    return {"nf": COMMON, "L": out}, len(new)

def exprs():
    have = {p[0] for p in SRC["P"]}
    P = [[w, "phrase" if w in OWN_X else p, OWN_X.get(w, en), [], [], None] for w, p, en in SRC["P"]] + [[w, "phrase", en, [], [], None] for w, en in OWN_X.items() if w not in have]
    return {"v": 1, "src": "Wiktionary (CC BY-SA 4.0) via kaikki.org / wiktextract and @langle/fr-en", "P": P, "W": {}}
