# The word bank (#palabras) and the flashcard decks (run by practice.py): every word of the course with its meaning, in the order the lessons teach it,
# then the rest of the dictionary and the verbs. Themes = the units.
import re as _re
_LV = {lv: k for k, lv in enumerate(content.ORDER)}
WB_, _seen, _themes = [], {}, []
_ICON = {"a1": "🌱", "a2": "🌿", "b1": "🌳", "b2": "⛰️", "c1": "🏔️", "c2": "⭐"}
def _key(fr): return _re.sub(r"^(le|la|les|un|une|des|du|se)\s+|^[ls]['’]", "", fr.lower().split(" / ")[0]).strip(" .!?…")
def _pos(fr, en):
    k = _key(fr)
    if en.startswith("to ") : return "verb"
    if _re.match(r"^((le|la|les|un|une|des|du)\s|l['’])", fr): return "noun"
    if " " in k or "'" in k: return "expr"
    return (TG.get(k) or ["", "expr"])[1]
for lv in content.LESSONS:
    for n, u in enumerate(content.units(lv), 1):
        idx = []
        for g in u["v"]:
            if g["t"] == "L'alphabet": continue
            for fr, en, *_ in g["w"]:
                fr = fr.strip(); k = _key(fr)
                if len(k) < 2 or "→" in fr or "___" in fr or len(fr) > 60: continue
                if k not in _seen: _seen[k] = len(WB_); WB_.append([fr, _pos(fr, en), en, ""])
                if _seen[k] not in idx: idx.append(_seen[k])
        if len(idx) > 5: _themes.append([f"{lv}-u{n}", _ICON[lv], f"{lv.upper()} · {n} · {u['s'].split(':')[0][:40]}", u["t"], idx])
_course = len(WB_)
_verbs = {r[0]: r for r in json.load(open(os.path.join(HERE, "..", "..", "verbdata", "fr-verbs.json"), encoding="utf-8"))}
_rest = [[k, v[1], v[2], ""] for k, v in TG.items() if not v[0] and len(k) > 1 and v[1] not in ("name", "phrase") and k not in _seen and not (v[1] == "verb" and k not in _verbs)]
_rest += [[k, "verb", r[1], ""] for k, r in _verbs.items() if _key(k) not in _seen and k not in TG]
_rest.sort(key=lambda r: (_verbs[r[0]][4] if r[0] in _verbs else 400, r[0]))
WB_ += _rest
# the business deck (biz_*.py): its words join the bank after the everyday ones; «business» shows all of them, known or new
import check_biz
_bizp = check_biz.check()
if _bizp and not os.environ.get("BIZ_DRAFT"): stop(f"business deck: {len(_bizp)} problems, first: {_bizp[0]}")
_all, _bz = {_key(r[0]): k for k, r in reversed(list(enumerate(WB_)))}, []
for _th in check_biz.themes():
    for fr, en, *_ in _th["w"]:
        w = _re.sub(r"\s*\((m|f)\.( pl\.)?\)", "", fr); k = _key(w)
        if k not in _all: _all[k] = len(WB_); WB_.append([w, _pos(w, en), en, ""])
        if _all[k] not in _bz: _bz.append(_all[k])
i = s.index("\nconst W = [[") + 11; _, n = json.JSONDecoder().raw_decode(s[i:]); s = s[:i] + dumps(WB_) + s[i + n:]
i = s.index("const WBIZ0 = W.length"); j = s.index("const WN = ", i); k = s.index("\n", j)
s = s[:i] + "const WBIZ0 = W.length, WBIZR = " + dumps(_bz) + ", WBIZS = new Set(WBIZR), WTH0 = W.length; const WCT = " + dumps(_themes) + "; const WTHT = [], WTHS = new Set(); /* ==/WTHEME== */ const WRK = [];\n  const WN = W.length;" + s[k:]
data("WFX", {}); data("PANAMA", {})
sub('<p class="es-sub">Banco de palabras</p><p class="lead2">The 7,000 most-used words, core and business words, and your textbook topics.', '<p class="es-sub">Banque de mots</p><p class="lead2">Every word of the course, in the order the lessons teach it, then more everyday words and verbs.')
sub('" / 7,000 most used</b>', '" / " + WN.toLocaleString("en") + "</b>'); sub(" (the 7,000 most common first, then core words) · 200 per page", " · 200 per page")
sub('<p class="muted small">Ranking: FrequencyWords by Hermit Dave (film and TV subtitles, CC BY-SA), combined into base words by the spanish_data project. Meanings adapted from Wiktionary (CC BY-SA). Proper names and vulgar terms are left out.</p>', '<p class="muted small">Words and meanings: written for Route DELF. The first ' + f"{_course:,}" + ' come from the lessons, A1 to C2; the number shows their order in the course.</p>') if "Ranking: FrequencyWords" in s else None
s = _re.sub(r"The first [\d,]+ come from the lessons", f"The first {_course:,} come from the lessons", s)
sub(' + " most used" : ""', ' + " in the word bank" : ""'); sub('(i < WN ? " *(word #" + (i + 1) + " by frequency)*" : "")', '""')
sub('label: "Banco de palabras"', 'label: "Word bank"')
sub("  POSN.expr = \"expressions\";", "  POSN.biz = \"💼 business\"; POSN.expr = \"expressions\";")
sub('"</span> " + (i < WN ? "" : i >= WTH0', '"</span> " + (WBIZS.has(i) ? \'<span class="core biz" title="Business, finance &amp; office word">biz</span>\' : i < WN ? "" : i >= WTH0')
print(f"word bank: {len(WB_)} words ({_course} from the lessons), {len(_themes)} themes")

# flashcard decks: only French ones. The professional and textbook decks of the engine are Spanish.
i = s.index("  const VPRO = ["); j = s.index("\n", i)
s = s[:i] + "  const VPRO = []; /* Route DELF: the decks below are added by their own pages */" + s[j:]
s = _re.sub(r"\n  /\* ==WTDECK== \*/ VPRO\.push\(\{\"id\":\"temas\".*?(?=\n)", "\n  /* ==WTDECK== */", s); s = _re.sub(r"\n  VPRO\.push\(\{\"id\":\"business\".*?(?=\n)", "\n", s)
sub('t: "Diccionario visual", en: "Picture dictionary', 't: "Dictionnaire visuel", en: "Picture dictionary')

# ---------- small wording ----------
for a, b in (('"Grammar", "Gramática"', '"Grammar", "Grammaire"'), ('"Verbs", "Verbos"', '"Verbs", "Les verbes"'), ('"Picture dictionary", "Diccionario visual"', '"Picture dictionary", "343 things, drawn and labelled"'), ('"Synonyms & antonyms", "Sinónimos y antónimos"', '"Synonyms & antonyms", "Synonymes et contraires"'),
             ('"Word Builder", "Formación de palabras"', '"Word Builder", "La formation des mots"'), ('"260 everyday phrases"', 'FRASES.pats.length + " everyday patterns"'), ('t: "¡Apto!"', 't: "Reçu !"'), ("Dominio por temas", "Maîtrise par thème"),
             ("<h1>Recursos</h1>", "<h1>Websites</h1>"), ("<span>Recursos</span>", "<span>Websites</span>"), ("https://examenes.cervantes.es/es/dele", "https://www.france-education-international.fr/en/diplome/delf-tout-public"), ("https://examenes.cervantes.es", "https://www.france-education-international.fr"), (">examenes.cervantes.es<", ">france-education-international.fr<"),
             ('t: "Formación de palabras"', 't: "La formation des mots"'), ('t: "Kit de supervivencia"', 't: "Kit de survie"'), (">Kit de supervivencia<", ">Kit de survie<"), ("(Banco de palabras)", "(Banque de mots)"), ('"Banco de palabras"', '"Banque de mots"')): s = s.replace(a, b)
s = s.replace('cond: "polite form (je voudrais)", subj: "subjonctif" }', 'cond: "conditionnel", subj: "subjonctif" }')
