# The learner's own texts (#leer-add), the full dictionary, French expressions and the word page (run by practice.py).
# dictionary.py = the words; engine_texts.js / engine_texts_x.js = the French functions. The engine's own versions stay in the page under the name …0, never called.
import dictionary
_dir = os.path.join(os.path.dirname(os.path.abspath(page)), "dictdata")
_lex, _new = dictionary.lex(TG)
with open(os.path.join(_dir, "fr-en.json"), "w", encoding="utf-8") as f: f.write(dumps(_lex))
_xp = dictionary.exprs()
with open(os.path.join(_dir, "fr-xp.json"), "w", encoding="utf-8") as f: f.write(dumps(_xp))

def block(name, at, src):
    """our functions, between two marks, before the line `at`; replaced as a whole on every run"""
    global s
    a, z = f"  /* =={name}==", f"  /* =={name}-END== */\n"
    if a in s: i = s.index(a); s = s[:i] + s[s.index(z, i) + len(z):]
    if s.count(at) != 1: stop(f"{at!r} found {s.count(at)} times")
    i = s.index(at); s = s[:i] + src.rstrip("\n") + "\n" + z + s[i:]
_js = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
for f in ("lexIdx(w)", "lexLine(word)", "lexOne(k)", "splitSents(t)", "makeGlossary(x)", "vocabQuiz(x)", "estimateLevel(sents)", "junkBlock(b)", "glueSplit(b)", "cleanBlocks(blocks)", "parseQs(t)", "xpRisky(e)", "xpFind(text)"):
    n, a = f.split("(")
    if f"function {n}0({a}" not in s: sub(f"  function {n}({a} {{", f"  function {n}0({a} {{")
block("FR-TEXTS", "  let LEX = null, LEXP = null;\n", _js("engine_texts.js"))
block("FR-XP", "  var XP = null, XPP = null;\n", _js("engine_texts_x.js"))

# the dictionary: a form that belongs to several words keeps them all (LEX.X)
sub("const F = new Map(), LEM = new Map(), n = d.L.length;", "const F = new Map(), LEM = new Map(), X = new Map(), put = (f, i) => { const k = F.get(f); if (k == null) F.set(f, i); else if (k !== i) (X.get(f) || X.set(f, []).get(f)).push(i); }, n = d.L.length;")
sub("ls.forEach((l) => { if (!F.has(l)) F.set(l, i); if (!LEM.has(l)) LEM.set(l, i); });", "ls.forEach((l) => { put(l, i); if (!LEM.has(l)) LEM.set(l, i); });")
sub("+ m[2]; } if (!F.has(f)) F.set(f, i); });", "+ m[2]; } put(f, i); });")
sub("LEX = { L: d.L, F, LEM, nf: d.nf }; res(LEX);", "LEX = { L: d.L, F, LEM, X, nf: d.nf }; res(LEX);")
sub("(tg[3] >= 0 ? ' <span class=\"pill ok\">#' + (tg[3] + 1) + \" most used</span>\" : \"\") + \"</p>\");", "(tg[3] >= 0 ? ' <span class=\"pill ok\">#' + (tg[3] + 1) + \" most used</span>\" : \"\") + \"</p>\", frMore(w, tg));")
sub("if (l) out.push(l); }\n    if (tg)", "if (l) out.push(...l.split(/(?=<p><b>)/)); }\n    if (tg)")
sub("    return out;\n  }\n  function openSheet(html)", "    return out.filter(Boolean);\n  }\n  function openSheet(html)")
sub("wordLines(word).forEach((l) => { const tg =", "wordLines(word).filter((l) => !/frmore/.test(l)).forEach((l) => { const tg =")
# the first line is the title: it is not repeated as the first paragraph
sub("const out = await buildDocs(title.trim() || (r.title", "if (!title.trim() && r.blocks.length > 1 && r.blocks[0] === r.title) r.blocks = r.blocks.slice(1);\n      const out = await buildDocs(title.trim() || (r.title")

# expressions
rx(r'XPP = Promise\.(?:resolve\(\[\{ P: \[\], W: \{\} \}, \{\}\]\)[^\n]*?|all\(\[fetch\("dictdata/es-xp\.json"\).*?\]\))\.then\(\(\[b, f\]\)', 'XPP = Promise.all([fetch("dictdata/fr-xp.json").then((r) => { if (!r.ok) throw new Error("expressions " + r.status); return r.json(); }), {}]).then(([b, f])', "dictdata/fr-xp.json")
sub('P.set(k, e); e.risky = xpRisky(e); const h = k.split(" ")[0]; (H.get(h)', 'P.set(k, e); const h = xpPrep(e); e.risky = xpRisky(e); (H.get(h)')
sub("""const words = (String(sentence).toLowerCase().replace(/’/g, "'").match(/[\\p{L}\\p{M}]+(?:'[\\p{L}\\p{M}]+)*/gu) || []).slice(m.a, m.a + m.n);""", """const words = frXT(sentence).slice(m.a, m.a + m.n).map((y) => y.replace(/'$/, ""));""")
sub("if (f && f.n === q.split(/\\s+/).length) e = f.e; }", "if (f && f.n === frXT(q).length) e = f.e; }")
sub("(lines.length ? lines.join(\"\") : '<p class=\"muted\">No dictionary entry for this form.</p>')", "(lines.length ? lines.join(\"\") : xpLines(word, it && it.text) ? \"\" : '<p class=\"muted\">No dictionary entry for this form.</p>')")

# reading what the learner brings
sub("/^(de|la|que|el|en|y|los|del|se|las|por|un|una|para|con|no|es|su|al|lo|como|más|pero|sus|le|ya|o|este|sí|porque|esta|entre|cuando|muy|sin|sobre|también)$/i.test(w)).length;", "false).length; /* Route DELF: frLooks */")
sub("words.length > 30 && esHits / words.length < 0.12", "words.length > 12 && frLooks(words) < 0.12")
sub('t: (title || "Mi lectura")', 't: (title || "Mon texte")'); sub('splitSents(r.blocks[0] || "")[0] || "Mi lectura"', 'splitSents(r.blocks[0] || "")[0] || "Mon texte"')
sub('CATS.mine = ["Mis lecturas", "Mi lectura"];', 'CATS.mine = ["Mes textes", "My text"];')
sub('indexedDB.open("ruta-dele-docs", 1)', 'indexedDB.open("route-delf-docs", 1)'); sub('LSD = "ruta-dele-docs-v1"', 'LSD = "route-delf-docs-v1"')
sub('@tesseract.js-data/spa@1.0.0/4.0.0_best_int', '@tesseract.js-data/fra@1.0.0/4.0.0_best_int'); sub('createWorker("spa", 1,', 'createWorker("fra", 1,')
sub("!/^[aeoyuAEOYU]$/.test(c)", "!/^[aàyôAÀYÔ]$/.test(c)")
sub("langpair=es%7Cen", "langpair=fr%7Cen")
# the Android app's offline translator reads Spanish: used only when a build says it reads French (AndroidTR.lang() = "fr")
sub('if (window.AndroidTR && !IN_CLAUDE) return "mlkit";', 'if (window.AndroidTR && !IN_CLAUDE && typeof window.AndroidTR.lang === "function" && window.AndroidTR.lang() === "fr") return "mlkit";')
sub("\\n\\n¿Pregunta?\\nA) opción\\nB) opción\\nC) opción\\nCorrecta: B\"", "\\n\\nQuestion ?\\nA) réponse possible\\nB) réponse possible\\nC) réponse possible\\nRéponse : B\"")

# the words on the screens
sub('placeholder="https://elpais.com/…"', 'placeholder="https://www.radiofrance.fr/…"'); sub('placeholder="Pega aquí tu texto…"', 'placeholder="Collez votre texte ici…"')
_L, _F = len(_lex["L"]), sum(len(e[3].split("|")) for e in _lex["L"] if len(e) > 3 and e[3])
rx(r"<li>Tap any word for its meaning \([^<]*</li>", f"<li>Tap any word for its meaning: an offline dictionary of about {round(_L, -3):,} words, {round(_F, -3):,} other forms (plurals, conjugated verbs) and {round(len(_xp['P']), -2):,} expressions. Highlight to see the English.</li>", "<li>Tap any word for its meaning: an offline")
sub("a vocabulary-in-context quiz, all offline.</li>", "a vocabulary-in-context quiz, all offline.</li><li>An English translation, sentence by sentence. It uses the free online service MyMemory, so the sentences of your text are sent there; with Profe’s AI set up, that AI translates instead.</li>")
sub("<li>With Profe’s AI (on your phone or a Claude key): a full English translation and DELF-style comprehension questions.</li>", "<li>With Profe’s AI (on your phone or a Claude key): DELF-style comprehension questions.</li>")
sub("Long documents are split into parts of about 2,500 words.</li></ul>'", "Long documents are split into parts of about 2,500 words.</li></ul><p class=\"tiny muted\">Dictionary: your lessons’ words, then Wiktionary (CC BY-SA 4.0), via kaikki.org and the @langle/fr-en package; a few of its meanings were written by AI. Word order by use: FrequencyWords and the Leipzig Corpora Collection.</p>'")
sub("The file stays on your phone.</p>'", "The file itself is read on your phone.</p>'")
sub("<div class=\"shead\"><h2>Glosario</h2></div>", "<div class=\"shead\"><h2>Vocabulaire</h2></div>")
sub("<span>Mis lecturas</span><small>Your own texts</small>", "<span>Mes textes</span><small>Your own texts</small>")

# the word page (#palabra-…)
sub("const tg = TG[lw], lem = tg && tg[0] ? tg[0].toLowerCase() : \"\";\n    Promise.all([loadLex()", "const tg = TG[lw]; let lem = tg && tg[0] ? tg[0].toLowerCase() : \"\";\n    Promise.all([loadLex()")
sub("for (const c of [lw, lem, lw.replace(/se$/, \"\")]) {", "if (!lem && LEX) { const k = lexIdx(lw); if (k >= 0) lem = LEX.L[k][0]; }\n      for (const c of [lw, lem, \"se \" + lw, \"s'\" + lw]) {")
sub("if (j >= 0 && (c === lw || (tg && tg[1] === \"verb\"))) {", "if (j >= 0 && (c !== lem || c === lw || (tg ? tg[1] === \"verb\" : !(LEX && LEX.LEM.has(lw))))) {")
sub("const head = LEX && LEX.LEM.has(lw) ? lw : lem && LEX && LEX.LEM.has(lem) && !(LEX.LEM.has(lw)) ? lem : lw;\n      const ents = LEX ? LEX.L.map((e, i) => [e, i]).filter(([e]) => e[0].split(\", \").includes(head)) : [];",
    "const head = LEX && LEX.LEM.has(lw) ? lw : lem && LEX && LEX.LEM.has(lem) && !(LEX.LEM.has(lw)) ? lem : lw;\n      const ents = LEX && LEX.LEM.has(head) ? ((k) => [[LEX.L[k], k]].concat((LEX.L[k][4] || []).map((x) => [[head, x[0], x[1]], k])))(LEX.LEM.get(head)) : [];")
sub("(gi && gi.g === \"f\" ? \"la \" : gi && gi.g === \"m\" ? \"el \" : \"\") + head)", "((q) => (q === \"f\" ? \"une \" : q === \"m\" ? \"un \" : \"\"))(gi && gi.g || (ents[0] && ents[0][0][1] === \"noun\" && ents[0][0][5]) || \"\") + head)")
sub("<div class=\"shead\"><h2>Significados</h2></div>", "<div class=\"shead\"><h2>Sens <small class=\"lh-en\">Meanings</small></h2></div>", True)
sub("<div class=\"shead\"><h2>Ejemplos</h2></div><div class=\"exs\">", "<div class=\"shead\"><h2>Exemples <small class=\"lh-en\">Examples</small></h2></div><div class=\"exs\">")
sub("<div class=\"shead\"><h2>Expresiones</h2></div><ul class=\"wphr\">", "<div class=\"shead\"><h2>Expressions</h2></div><ul class=\"wphr\">")
sub("Sinónimos · similar meaning", "Synonymes · similar meaning"); sub("Antónimos · opposites", "Antonymes · opposites")
sub("<p class=\"pron\"><span class=\"ipa\">' + esc(ipa(head)) + '</span> · <span class=\"resp\">' + esc(respell(head)) + \"</span></p>\"", "' + \"\"")
sub("any difference between Spain and Latin America, then ask me", "any difference between France and Québec, then ask me")
print(f"own texts: dictionary {_L:,} words ({_new} from the lessons only), {_F:,} forms, {len(_xp['P']):,} expressions")
# the word page's «Spain · Everywhere · Latin America» scale was Spanish data
sub("  function regScale(w) {", "  function regScale(w) { return \"\"; /* Route DELF: Québec words are marked in the lessons */")
# in the learner's own text a verb expression is one meaning, even with words in between: «s'est mise à» = to start
sub("    for (let i = 0; i < ws.length; i++) {\n      const keys = [toks[i],", "    let xm = []; try { const xt = sent.textContent; if (CUR && CUR.cat === \"mine\" && XP && frXT(xt).length === ws.length) xm = xpFind(xt).filter((m) => m.e.v); } catch (e) {}\n    for (let i = 0; i < ws.length; i++) {\n      const xq = xm.find((m) => m.a === i); if (xq) { const g = { a: i, b: i + xq.n - 1, en: xpFirst(xq.e[2]) }; for (let z = g.a; z <= g.b; z++) G[z] = g; i = g.b; continue; }\n      const keys = [toks[i],")
# a letter's «Salut !», «Bises,» and its signature stay
sub("parts = glueSplit(t).filter((b) => toks(b).length >= 2 && !junkBlock(b));", "parts = glueSplit(t).filter((b) => toks(b).length && !junkBlock(b));")
# photos: French writes « », :, ;, ! and ? with a space, so they are read as words of their own; they are kept, with their space
sub('w.text.trim() && /[\\p{L}\\d]/u.test(w.text))', 'w.text.trim() && (/[\\p{L}\\d]/u.test(w.text) || /^[«»:;!?–—]{1,2}[,.]?$/.test(w.text.trim())))')
sub('const text = ws.map((w) => w.text).join(" ").replace(/\\s+([,.;:!?»”)])/g, "$1").replace(/([«“(¿¡])\\s+/g, "$1").trim();', 'const text = ws.map((w) => w.text).join(" ").replace(/\\s+([,.…”)])/g, "$1").replace(/([“(])\\s+/g, "$1").replace(/«\\s*/g, "« ").replace(/\\s*»/g, " »").replace(/\\s+/g, " ").trim();')
# the expressions load with the first text of one's own, so the first tap already knows them
sub("let xm = []; try { const xt", "if (CUR && CUR.cat === \"mine\" && !XP) loadXP().then(() => { const all = [...document.querySelectorAll(\"#ltext .sent\")]; all.forEach((x) => { if (x._cue) x._stale = true; }); cueWarm(all.map((x) => x.dataset.pi)); }).catch(() => {});\n    let xm = []; try { const xt")
# «this doesn't look like French» was inside the closed Options panel: it is said under the title too
sub("(sub ? '<p class=\"lh-sub\">' + esc(sub) + \"</p>\" : \"\") +", "(sub ? '<p class=\"lh-sub\">' + esc(sub) + \"</p>\" : \"\") + (x.cat === \"mine\" && note ? '<p class=\"lh-sub\"><b>' + esc(note) + \"</b></p>\" : \"\") +")
