# Route DELF · engine patches for Check yourself, Quick drill and the feedback on typed answers (run by practice.py)
import grammar
js = "".join(open(os.path.join(HERE, x), encoding="utf-8").read() for x in ("engine.js", "engine_verbs.js"))
block = "/* ==FR-ENGINE== */\n  const FRX = " + dumps(grammar.tables(UNITS, READ, content)) + ";\n  const FR_TR = {};\n" + js + "  /* ==/FR-ENGINE== */\n"
if "/* ==FR-ENGINE== */" in s:
    a = s.index("/* ==FR-ENGINE== */"); b = s.index("/* ==/FR-ENGINE== */\n", a) + len("/* ==/FR-ENGINE== */\n"); s = s[:a] + block + s[b:]
else:
    sub("  function explainAns(val, alts, why) {\n", "  " + block + "  function explainAns(val, alts, why) {\n")
s = s.replace("DELE-style", "DELF-style")
# ---- feedback on a typed answer
sub('esc(accentWhy(c, u))', 'esc(frAccentWhy(c, u))'); sub('esc(accentWhy(b, a))', 'esc(frAccentWhy(b, a))')
rx(r'const accV = \(w\) => w\.replace\(.*?\|\| agreeWhy\(a, b\)\)\) \|\| "";', 'const r = (one && frWhy(a.toLowerCase(), b.toLowerCase())) || "";', 'const r = (one && frWhy(')
sub('/tilde|accent/i.test(why || "")', '/accent/i.test(why || "")')
# ---- drills: French pairs, misspellings and accents; no syllable or stress drills (French always stresses the last sounded syllable)
sub('  function skMisspell(w, r) { //', '  function skMisspell(w, r) { return frMisspell(w, r); //')
sub('''  function skAccents(words, r) { const AC''', '''  function skAccents(words, r) { return frAccents(words, r); const AC''')
rx(r'''    \{ const txt = skN\(\(s\.text \|\| ""\) \+ " " \+ vocab\.join\(" "\)\), lvOk = SK_PAIRS.*?mine\.length > 0\); \} \}\n''',
   '''    { const fp = frPairFor(T, s, r); if (fp) { const pr = [0, fp.pair], k = Math.floor(r() * fp.pair.length); add("R", { type: "whichsound", pair: fp.pair, k, pw: fp.why, q: "🔊 Which one do you hear? (" + pr[1].map((x) => x[0]).join(" / ") + ")" }, fp.own); } }\n''', "const fp = frPairFor(")
rx(r'''    if \(vw\[2\]\) \{ const w = vw\[2\]\.toLowerCase\(\), syl = skSyl\(w\).*?\n    if \(vw\[3\]\) add\("S", \{ type: "stress".*?\n''', "    /* Route DELF: no syllable or stress drills */\n", "no syllable or stress drills")
sub('const vw = skShuf(vocab.filter((w) => skSyl(w).length >= 2), r);', 'const vw = skShuf([...new Set(vocab)].filter((w) => w.length >= 4), r);')
rx(r'''return "You heard <b>«" \+ esc\(x\[0\]\) \+ "»</b> \(" \+ esc\(x\[1\]\) \+ "\): stress on.*?"\)\. " \+''', '''return "You heard <b>«" + esc(x[0]) + "»</b> (" + esc(x[1]) + ")" + (d.pw ? ": " + esc(d.pw) : "") + ". " +''', '(d.pw ? ": " + esc(d.pw)')
# ---- «Conjugate»: the French persons and infinitives
rx(r'const PR = /\^\(yo\|tú.*?INF = /.*?/i;', '''const PR = /^(je|tu|il|nous|vous|ils)( |$)/i, INF = /^(s['’]|se )?[a-zà-ÿœ]+(er|ir|re|oir)(\\s*\\(.*\\))?$/i;''', "const PR = /^(je|tu|il")
sub("""/^[a-záéíóúñàâçèêëîïôûùœæ ]+$/i.test(form) && !/^(he|has|ha|hemos|habéis|han)$/i.test(form)""", """/^[a-zà-ÿœ'’ ]+$/i.test(form)""")
sub('const tense = tn ? tn.en + " · " + tn.es : b.t;', 'const tense = "present"; person = who;')
sub('''const tn = window.__cjTenseName ? window.__cjTenseName(b.t, head, T.id) : null, m =''', '''const tn = { en: "present", es: "présent" }, m =''')
sub('''<p class="muted small">Pattern: \'''', '''<p class="muted small">Meaning: \'''')
# ---- material: French articles, and only word → English tables
sub('toks.add(x.replace(/^(el|la|los|las)\\s+/, ""));', 'toks.add(x.replace(/^(le|la|les|un|une|des)\\s+|^[ls][\'’]/, ""));')
sub('.replace(/^(el|la|los|las|un|una) /, ""); if (k.length < 3', '.replace(/^(le|la|les|un|une|des) |^[ls]\'/, ""); if (k.length < 3')
sub('''  function skEsLike(t) { t = String(t || "").toLowerCase();''', '''  function skEsLike(t) { t = String(t || "").toLowerCase().replace(/\\([^)]*\\)/g, ""); return /[àâçèéêëîïôûùœ]/.test(t) || /(^| )(le|les|des|une|du|et|est|je|vous|avec|pour)( |$)/.test(t);''')
sub('''  function skGlossRow(w) { return Array.isArray(w) &&''', '''  function skGlossRow(w) { return Array.isArray(w) && String(w[0]).length > 1 &&''')
# ---- the chapter challenge: texts of this unit or earlier; no exam questions until the French papers exist (phase 3)
sub('''  async function skExam(lv) { if''', '''  async function skExam(lv) { return null; /* Route DELF: examdata/ is not French yet (phase 3) */ if''')
sub('''.filter((x) => x.lvl === T.lvl && x.q && x.q.length);''', '''.filter((x) => x.lvl === T.lvl && x.q && x.q.length && (x.u || 1) <= frUnitOf(T.id)), frQ = (x) => x.q[Math.floor(r() * x.q.length)];''')
sub('''if (rd) bites.push({ type: "readq", title: rd.t, text: para(rd), q: rd.q[0][0], opts: rd.q[0][1], c: rd.q[0][2] });''', '''if (rd) { const q = frQ(rd); bites.push({ type: "readq", title: rd.t, text: para(rd), q: q[0], opts: q[1], c: q[2] }); }''')
sub('''if (ls) bites.push({ type: "lisq", title: ls.t, say: para(ls), q: ls.q[0][0], opts: ls.q[0][1], c: ls.q[0][2] });''', '''if (ls) { const q = frQ(ls); bites.push({ type: "lisq", title: ls.t, say: para(ls), q: q[0], opts: q[1], c: q[2] }); }''')
sub('const skClean = (s) => String(s || "").replace(/\\s*\\([^)]*\\)/g, "")', 'const skClean = (s) => String(s || "").replace(/\\s*\\([^)]*\\)/g, "").replace(/\\s+([?!;:»])/g, "\\u00a0$1").replace(/«\\s+/g, "«\\u00a0")')
sub('.replace(/\\s+/g, " ").trim();\n  const skOkSent', '.replace(/[^\\S\\u00a0]+/g, " ").trim();\n  const skOkSent')
s = s.replace('split(/\\s+/).filter(Boolean);\n  const skClean', 'split(/[^\\S\\u00a0]+/).filter(Boolean);\n  const skClean')
sub('''const toks = d.s[0].replace(/[¿¡]/g, "").split(/\\s+/); st.pool''', '''const toks = d.s[0].replace(/[\\s\\u00a0]+([?!;:»])|(«)[\\s\\u00a0]+/g, "$2").split(/\\s+/); st.pool''')
# ---- what the learner reads
rx(r'const skAccBar = \(st\) => st\.res \? "" : \'<div class="sk-acc">\' \+ \[.*?\]\.map', '''const skAccBar = (st) => st.res ? "" : '<div class="sk-acc">' + ["é", "è", "ê", "à", "ç", "ù", "ô", "î", "œ", "'"].map''', '["é", "è", "ê", "à"')
sub('" an accent or ñ."', '" an accent or a cedilla."'); sub('right except for a tilde or ñ, and', 'right except for an accent or a cedilla, and')
s = s.replace('["¡Muy bien!", "¡Correcto!", "¡Perfecto!", "¡Eso es!"]', '["Très bien !", "Exact !", "Parfait !", "C’est ça !"]').replace(': "Casi…") + "</b>"', ': "Presque…") + "</b>"')
s = s.replace('? "¡Perfecto!" : "¡Bien hecho!") +', '? "Parfait !" : "Bien joué !") +').replace('placeholder="Escribe en español…"', 'placeholder="Écrivez en français…"')
for a, b in [('"¡Qué bien" + name + "! "', '"Bravo" + name + " ! "'), ('"¡Buen trabajo" + name + "! "', '"Bon travail" + name + " ! "'), ('"¡Bien hecho por terminar" + name + "! "', '"Bravo, c’est fini" + name + " ! "'), ('"¡Sigue así! "', '"Continuez comme ça ! "'), ('"¡Vas muy bien! "', '"C’est bien ! "'), ('"¡Ánimo! "', '"Courage ! "')]: sub(a, b)
# ---- Quick drill: only what the learner has met, French labels, no picture focus (the picture dictionary comes in phase 5)
sub(', ["rea", "Reading"], ["pic", "Pictures"]]; window.__qd', ', ["rea", "Reading"]]; window.__qd')
sub('const lv = qdLv(), f = S.qdF || "mix"; let skp', 'if (S.qdF === "pic") S.qdF = "mix"; const lv = qdLv(), f = S.qdF || "mix"; let skp')
sub('try { L.units.forEach((u) => (u.v || []).forEach((g) => (g.w || []).forEach((w) => { if (w[0] && w[1] && w[0].length < 26', 'try { L.units.slice(0, frReach(cl)).forEach((u) => (u.v || []).forEach((g) => (g.w || []).forEach((w) => { if (w[0] && w[1] && skGlossRow(w) && w[0].length < 26')
sub('if (!lv.includes(x.lvl) || x.cat === "mine") return; x.paras', 'if (!lv.includes(x.lvl) || x.cat === "mine" || (x.u || 1) > frReach(x.lvl)) return; x.paras')
sub('''sents.push([s[0], s[1]]); })); }); } catch (e) {}
    return { words''', '''sents.push([s[0], s[1]]); })); }); } catch (e) {}
    try { L.units.slice(0, frReach(cl)).forEach((u) => (u.e || []).forEach((s) => { const n = s[0].split(/\\s+/).length; if (n >= 3 && n <= 9 && !/[«»"“”:;()\\d—–\\/]/.test(s[0] + s[1])) sents.push([s[0], s[1]]); })); } catch (e) {} /* and the lessons' examples */
    return { words''')
sub('L.units.forEach((u, i) => { const id = lv + "-u" + (i + 1), T = skTopic(id); if (!T) return; T.allWords.forEach((w) => words.push([w[0], w[1], id])); T.secs.forEach((_, si) => { const C = skGen(T, si, r); C.R.concat(C.S, C.P).forEach((d) => all.push(Object.assign(d, { src: id, si, lvl: lv }))); }); });\n    skAccents(words, r).forEach((d) => all.push(Object.assign(d, { lvl: lv })));\n    let list = skShuf(all.filter((d) => SK_T[d.type] && !',
    'L.units.forEach((u, i) => { if (i >= frReach(lv)) return; const id = lv + "-u" + (i + 1), T = skTopic(id); if (!T) return; T.allWords.forEach((w) => words.push([w[0], w[1], id])); T.secs.forEach((_, si) => { const C = skGen(T, si, r); C.R.concat(C.S, C.P).forEach((d) => all.push(Object.assign(d, { src: id, si, lvl: lv }))); }); });\n    skAccents(words, r).forEach((d) => all.push(Object.assign(d, { lvl: lv })));\n    let list = skShuf(all.filter((d) => SK_T[d.type] && !')
sub('const toks = e.s[0].replace(/[¿¡]/g, "").split(/\\s+/); st.pool', 'const toks = e.s[0].replace(/\\s+([?!;:])/g, "").split(/\\s+/); st.pool')
s = s.replace('.replace(/[.!?¿¡,]/g, "").toLowerCase().split(/\\s+/)).slice(0, 2)', '.replace(/[.!?¿¡,]/g, "").trim().toLowerCase().split(/\\s+/)).slice(0, 2)')
sub('<a class="btn primary" href="#hoy">Today’s session</a><button class="btn" data-act="dr-again">Another drill</button>', '<button class="btn primary" data-act="dr-again">Another drill</button><a class="btn" href="#practicar">All practice</a>')
s = s.replace('"</div>" + (L && L.units.length ? ', '"</div>" + (LV[lv] && LV[lv].units.length ? ')  # an earlier version of the next patch
sub('"</button>").join("") + "</div></div>" +\n      \'<div class="drtop">', '"</button>").join("") + "</div>" + (LV[lv] && LV[lv].units.length ? \'<p class="small muted" style="text-align:center;margin:6px 0 0">Words and sentences from Units 1–\' + frReach(lv) + ", as far as you have got in the " + lv.toUpperCase() + " lessons.</p>" : "") + "</div>" +\n      \'<div class="drtop">')
sub('Listen for the stressed syllable — it changes the meaning.', 'Listen to the vowel and to the end of the word: that is where the difference is.')
sub('Listen to where the stress falls, then pick how it is written.', 'Listen to the vowels, then pick how it is written.')
sub('filter((x) => skOkWord(x) && x === x.toLowerCase()', 'filter((x) => skOkWord(x) && TG[x] && x === x.toLowerCase()')
sub('''+ '<p class="muted small">' + esc(d.src || d.tense) + "</p>" + skInput(st);''', '''+ skInput(st);''')
sub('!/___|[\\/\\d=+→|…\\[\\]]/.test(s)', '!/___|[\\/\\d=+→|…\\[\\]—]/.test(s)')
sub('words.push([w[0], String(w[1]).split(/[;,]/)[0].trim()]);', 'words.push([w[0], skClean(w[1]).split(/[;,]/)[0].trim()]);')
# ---- the grammar checker behind Profe's corrections, role-plays, translation and writing: French rules
sub("  function quickFixes(text) {\n", "  function quickFixes(text) { return frFixes(text);\n")
sub("  function applyFixes(text, fixes) {\n", "  function applyFixes(text, fixes) { if (fixes.every((f) => typeof f.e === \"number\")) return frApply(text, fixes);\n")
sub("  function teachChecks(text) {\n", "  function teachChecks(text) { return frFixes(text);\n")
sub("if (q.length) { let k = -1; m.fx.better =", "if (q.length) { let k = -1; m.fx.better = q.every((f) => typeof f.e === \"number\") ? frApply(m.c, q) :")
sub("    if (f.es) return f.es;\n", "    if (f.es) return f.es; if (window.__frFixes) { const a = String(f.from || \"\").trim(), b = String(f.to || \"\").trim(); return b && !/leave it out|remove/i.test(b) ? \"On dit « \" + b + \" », pas « \" + a + \" ».\" : \"Ici, on ne dit pas « \" + a + \" ».\"; }\n")
