# The Grammar hub in French (run by practice.py): gram_<name>.py → gramdata/<id>.json, and the pages that show them.
# The engine keeps its own ids (addresses, Profe's registry); what the learner reads is French.
import importlib, glob as _g
GRAM = [  # id, file, French name, English name, colour, what, new
 ("sustantivos", "noms", "Noms", "Nouns", "c-noun", "Name people, places, things and ideas. Every noun is masculine or feminine."),
 ("pronombres", "pronoms", "Pronoms", "Pronouns", "c-pron", "Replace a noun: je, le, lui, se, y, en, qui, celui-ci."),
 ("verbos", None, "Verbes", "Verbs", "c-verb", "Actions and states: 658 verbs with every tense, and the reflexive verbs on a page of their own."),
 ("adjetivos", "adjectifs", "Adjectifs", "Adjectives", "c-adj", "Describe a noun and agree with it in gender and number."),
 ("adverbios", "adverbes", "Adverbes", "Adverbs", "c-adv", "Say how, when, where or how much. They never change form (except « tout »)."),
 ("articulos", "articles", "Articles", "Articles", "c-art", "The words for “the”, “a” and “some”. Few words, many rules."),
 ("preposiciones", "prepositions", "Prépositions", "Prepositions", "c-prep", "Link a word to a place, a time, a cause or a purpose: à, de, en, chez, pour."),
 ("conjunciones", "conjonctions", "Conjonctions", "Conjunctions", "c-conj", "Join words and clauses. Some of them call for the subjunctive."),
 ("interjecciones", "interjections", "Interjections", "Interjections", "c-int", "Short exclamations of feeling, from « aïe » to Québec's « ayoye »."),
 ("determinantes", "determinants", "Déterminants", "Determiners", "c-det", "Point to a noun or say how much of it: ce, mon, chaque, quelques."),
 ("numerales", "nombres", "Nombres", "Numbers", "c-num", "Counting, order, fractions, dates, prices and time."),
 ("conectores", "connecteurs", "Connecteurs", "Connectors", "c-con", "The words that make your DELF or DALF writing and speaking flow."),
 ("reflexivos", "pronominaux", "Verbes pronominaux", "Reflexive verbs", "c-refl", "Verbs used with me, te, se, nous, vous: se lever, s'en aller, se souvenir de."),
]
GRAM_OK = all(f is None or os.path.exists(os.path.join(HERE, f"gram_{f}.py")) for _, f, *_ in GRAM)
if GRAM_OK:
    from check_gram import check as _chk
    cat = []
    for gid, f, fr, en, col, what in GRAM:
        if f is None: cat.append({"id": gid, "es": fr, "en": en, "c": col, "what": what, "n": 658, "ex": ["être", "avoir", "faire", "aller", "dire"]}); continue
        D = importlib.import_module("gram_" + f).D
        with open(os.path.join(HERE, "..", "..", "gramdata", gid + ".json"), "w", encoding="utf-8") as fh:
            json.dump({"id": gid, "guide": D["guide"], "items": D["items"]}, fh, ensure_ascii=False, separators=(",", ":"))
        ex = [("l'" if re.match(r"[aeiouéèêhœ]", x["w"]) and x["w"] != "héros" else "la " if x.get("g") == "f" else "le ") + x["w"] if gid == "sustantivos" else x["w"] for x in D["items"][:5]]
        cat.append({"id": gid, "es": fr, "en": en, "c": col, "what": what, "n": len(D["items"]), "ex": ex})
    data("GCAT", cat)
    sub('const GART = { m: "el", f: "la", mf: "el/la", "m-pl": "los", "f-pl": "las" };', '''const GART = { m: "le", f: "la", mf: "le/la", "m-pl": "les", "f-pl": "les" };
  // «l'eau», «la tête», «le héros»: the article as it is said in front of this noun
  const gArtOf = (it, w) => { const x = w || it.w; return /-pl$/.test(it.g || "") ? "les " : it.g && frVow(x.toLowerCase().split(/[ -]/)[0]) ? "l'" : w ? "la " : it.g === "mf" ? "le/la " : it.g ? GART[it.g] + " " : ""; };''')
    sub('const a = it.el || GART[it.g] || "";', 'const a = gArtOf(it);')
    sub('<span class="gart gf">la</span> \' + esc(it.fem)', '<span class="gart gf">\' + gArtOf(it, it.fem) + "</span>" + esc(it.fem)')
    sub('+ a + "</span> " + esc(it.w) + fem', '+ a + "</span>" + esc(it.w) + fem')
    sub('return (it.el || (GART[it.g] || "").split("/")[0]) + " " + it.w;', 'return gArtOf(it).replace("le/la ", "un ") + it.w;')
    sub('return it.w.replace(/\\([^)]*\\)/g, "").replace(/…/g, " ")', 'return (/^no | \\+ /.test(it.w) ? it.ex : it.w).replace(/ \\/ /g, ", ").replace(/\\([^)]*\\)/g, "").replace(/…/g, " ")')
    sub('(it.g && /pl$/.test(it.g) ? "" : (it.g === "f" ? "las " : it.g === "m" ? "los " : "")) + it.pl', '"les " + it.pl')
    sub('Gramática · partes de la oración', 'Grammaire · les parties du discours')
    rx(r'const SENT = \[\["¡Ay!".*?\]\];', 'const SENT = [["Aïe", "interjecciones"], [" !", ""], ["Ma", "determinantes"], ["sœur", "sustantivos"], ["lit", "verbos"], ["toujours", "adverbios"], ["deux", "numerales"], ["romans", "sustantivos"], ["policiers", "adjetivos"], ["à", "preposiciones"], ["la", "articulos"], ["plage", "sustantivos"], [",", ""], ["mais", "conjunciones"], ["aujourd\'hui", "adverbios"], ["elle", "pronombres"], ["les", "pronombres"], ["a oubliés", "verbos"], [".", ""], ["Pourtant", "conectores"], [",", ""], ["elle", "pronombres"], ["s\'amuse", "reflexivos"], [".", ""]];', '["Ma", "determinantes"]')
    sub('My sister always reads two new books at the beach, but today she didn’t find them. However, she is having fun.', 'Ouch! My sister always reads two detective novels at the beach, but today she forgot them. Even so, she is having fun.')
    sub('.join(" ").replace(/ ([,.])/g, "$1");\n    app.innerHTML = \'<div class="stack"><div><p class="eyebrow">Parts of speech', '.join(" ").replace(/ ([,.])/g, "$1").replace(/ {2,}!/, "\\u00a0!");\n    app.innerHTML = \'<div class="stack"><div><p class="eyebrow">Parts of speech')
    sub('label: "Gramática · " + C.es', 'label: "Grammaire · " + C.es')
    # the word page is closed: a grammar word goes into the learner's own deck instead
    rx(r'''<a class="btn small primary" href="#palabra-' \+ encodeURIComponent\(String\(it\.w\)\.split\(/\[ ,/\]/\)\[0\]\) \+ '">Word page ›</a>''', '''<button class="btn small primary" data-act="sr-add" data-es="' + esc(gSayText(it, id)) + '" data-en="' + esc(it.en || "") + '">+ Add to My words</button>''', 'data-es="\' + esc(gSayText(it, id))')
    sub('"✓ Added to Mis palabras"', '"✓ Added to My words"')
    sub('<b>Panama &amp; Latin America:</b> \' + esc(it.latam)', '<b>Québec:</b> \' + esc(it.latam)')
    # our lists go by level and usefulness: no claim to a frequency count
    sub('with its words ranked from most to least used. Each one has', 'with its words, the easiest and most useful first. Each one has')
    sub('(c.n > 30 ? "Top " + c.n.toLocaleString("en") + " ranked" : "All " + c.n)', 'c.n + " words"')
    sub('(d.items.length > 30 ? d.items.length.toLocaleString("en") + " ranked by use" : "all " + d.items.length)', 'd.items.length + " words"')
    sub('data-to="g-list">Ranked list<', 'data-to="g-list">Word list<')
    sub('(d.items.length > 30 ? "The " + d.items.length.toLocaleString("en") + " most used, ranked" : "All of them, most used first")', '"The words, most useful first"')
    # the reflexive verbs: our own tables, from the French verb list
    rx(r'  function gReflexTable\(\) \{.*?\n  \}\n', r'''  function gReflexTable() {
    const r = FRVB["se lever"]; if (!r) return "";
    const F = [["Présent", "pres"], ["Passé composé", "+pres"]], rows = ["je", "tu", "elle", "nous", "vous", "ils"].map((p, k) => "<tr><td>" + p + "</td>" + F.map(([, t], c) => "<td>" + (c ? "" : "<b>") + esc((fcjForms("se lever", t, k, p) || [""])[0]) + (c ? "" : "</b>") + "</td>").join("") + "</tr>").join("");
    return '<section><h2>The pattern: se lever (to get up)</h2><div class="tbl"><table class="words"><thead><tr><th></th>' + F.map(([n]) => "<th>" + n + "</th>").join("") + "</tr></thead><tbody>" + rows + "</tbody></table></div>" +
      '<p class="small"><b>Commands</b> put the pronoun after the verb, with a hyphen, and « te » becomes « toi »: <b>lève-toi</b>, <b>levons-nous</b>, <b>levez-vous</b>. In a negative command it goes back in front: <b>ne te lève pas</b>.</p>' +
      '<p class="small"><b>With two verbs</b> the pronoun stands in front of the infinitive, and it changes with the subject: <b>je vais me lever</b>, <b>nous allons nous lever</b>.</p>' +
      '<p class="small"><b>In the past</b> every one of these verbs takes <b>être</b>, and the participle agrees with the subject: <b>elle s\'est levée</b>. It doesn\'t agree when a direct object follows: <b>elle s\'est lavé les mains</b>.</p></section>';
  }
''', 'FRVB["se lever"]; if (!r) return "";')
    rx(r'  function gReflexConj\(it\) \{.*?\n  \}\n', r'''  function gReflexConj(it) {
    const v = [String(it.w).replace(/\s*\(.*$/, ""), String(it.w).replace(/\s*\(.*$/, "").split(" ").slice(0, 2).join(" "), String(it.w).split(" ")[0]].find((x) => FRVB[x]), r = v && FRVB[v]; if (!r) return "";
    const L = (t) => ["je", "tu", "elle", "nous", "vous", "ils"].map((p, k) => { const f = fcjForms(v, t, k, p); return f ? "<li>" + esc(f[0]) + "</li>" : ""; }).join("");
    return '<div class="gconj"><p class="small"><b>Présent</b></p><ul class="gcl">' + L("pres") + '</ul><p class="small"><b>Passé composé</b></p><ul class="gcl">' + L("+pres") + '</ul><p class="small"><a class="chipl" href="#verbo-' + (r.ix + 1) + '">All tenses of ' + esc(v) + "</a></p></div>";
  }
''', 'find((x) => FRVB[x]), r = v && FRVB[v]')
    sub('if (id === "reflexivos" && it.base) extra', 'if (id === "reflexivos") extra')
    # Profe's questions about the list
    sub('const art = x.g === "f" ? "la " : x.g === "m" ? "el " : ""', 'const art = /^(m|f)$/.test(x.g || "") ? gArtOf(x) : ""')
    sub('", with el or la"', '", with le, la or l\'"')
# the business deck was a Spanish word list; the spelling dictionary was Spanish (French spelling is checked by frSpell)
rx(r'\n  VPRO\.unshift\(\{"id":"bizfin".*?\}\);(?=\n)', '\n  /* the business deck comes back with French words */', '/* the business deck comes back with French words */')
rx(r'  window\.__gradeReady = \(\) => \{ if \(!SPL\).*?\n.*?\n.*?\};\n', '  window.__gradeReady = () => loadIndex().catch(() => 0).then(() => { try { window.__verbForms(); } catch (e) {} }); /* French spelling: frSpell, on the app\'s own dictionary */\n', '/* French spelling: frSpell')
s = s.replace("My words (Mis palabras)", "My words (Mes mots)")
