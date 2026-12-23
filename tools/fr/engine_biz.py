# The business deck (#repaso-bizfin) and the flashcard screens (run by practice.py): the cards of biz_1.py … biz_6.py, a topic picker, an example on the back
_BT = check_biz.themes(); _BN = sum(len(t["w"]) for t in _BT)
_m, _a = "  /* the business deck comes back with French words */\n", "  /* ==BIZ== */"
if _a not in s: assert s.count(_m) == 1; s = s.replace(_m, _m + _a + "\n")
_i = s.index(_a); _j = s.index("\n", _i)
s = s[:_i] + _a + " VPRO.unshift(" + dumps({"id": "bizfin", "t": "Affaires, finances et bureau", "en": f"Business, finance & office · {_BN:,} cards", "cn": f"{len(_BT)} topics, the most useful words of each first. Every card has an example.",
    "themes": [dict(t, w=[c if c[4] else c[:4] for c in t["w"]]) for t in _BT]}) + ");" + s[_j:]
# cards: the example and the note travel with the card; «All topics» deals the topics side by side
sub('const push = (es, en, src) => { const k = ckey(es); if (!k || seen.has(k)) return; seen.add(k); out.push({ id: id + "|" + k, es, en, src }); };',
    'const push = (es, en, src, x) => { const k = ckey(es); if (!k || seen.has(k)) return; seen.add(k); out.push(Object.assign({ id: id + "|" + k, es, en, src }, x)); };')
sub('    else { const d = VPRO.find((x) => x.id === id); if (d) d.themes.forEach(',
    '    else if (id === "bizfin") { const T = VPRO.find((x) => x.id === id).themes; for (let k = 0; T.some((t) => t.w[k]); k++) T.forEach((t) => { const w = t.w[k]; if (w) push(w[0], w[1], t.t, { ex: w[2], exEn: w[3], note: w[4] || "" }); }); }\n    else { const d = VPRO.find((x) => x.id === id); if (d) d.themes.forEach(')
sub('  function deckItems(id) { const c = deckCards(id); return', '  let BZT = ""; // the business topic being studied; "" = all of them (the list of decks always counts them all)\n  function deckItems(id) { let c = deckCards(id); if (id === "bizfin" && BZT) c = c.filter((x) => x.src === BZT); return')
sub('  function srHome() {\n    const st', '  function srHome() {\n    BZT = ""; const st')
sub("  // flip: turn the card edge-on, swap to the answer, turn it back\n", """  const bzPick = () => { const T = VPRO.find((x) => x.id === "bizfin").themes, C = deckCards("bizfin"), n = {}; C.forEach((x) => { const q = n[x.src] = n[x.src] || [0, 0]; q[1]++; if (SRD.c[x.id]) q[0]++; }); return '<p class="bzpick"><label for="bz-t">Topic</label> <select id="bz-t"><option value="">All topics</option>' + T.map((t) => '<option value="' + esc(t.t) + '"' + (BZT === t.t ? " selected" : "") + ">" + esc(t.en) + " · " + esc(t.t) + " (" + (n[t.t] || [0, 0]).join(" / ") + ")</option>").join("") + "</select></p>"; };
  document.addEventListener("change", (e) => { if (!e.target || e.target.id !== "bz-t") return; S.bzT = e.target.value; try { save(); } catch (x) {} const il = SV && SV.inLevel; SV = null; studyView("bizfin", il); });
  // flip: turn the card edge-on, swap to the answer, turn it back
""")
sub('    const L = LV[id];\n    if (hoyCards()', '    if (id === "bizfin") { const T = S.bzT || ""; BZT = VPRO.find((x) => x.id === id).themes.some((t) => t.t === T) ? T : ""; }\n    const L = LV[id];\n    if (hoyCards()')
sub("""head + '<div class="fc-wrap">' + cnt +""", """head + (id === "bizfin" ? bzPick() : "") + '<div class="fc-wrap">' + cnt +""")
sub('(card.rev && !SV.shown ? "" : sayBtn(card.es))', '(card.rev && !SV.shown ? "" : sayBtn(card.es.replace(/\\s*\\([^)]*\\)/g, "")))')
sub("""'<p class="muted small">' + esc(card.src || "") + "</p>" : "") + typed""", """(card.ex ? '<div class="fcex"><p lang="fr">' + sayBtn(card.ex) + " " + esc(card.ex) + '</p><p class="muted">' + esc(card.exEn) + "</p>" + (card.note ? '<p class="fcnote">' + esc(card.note) + "</p>" : "") + "</div>" : "") + '<p class="muted small">' + esc(card.src || "") + "</p>" : "") + typed""")
# off: the pronunciation line and the «where it is used» label were Spanish (its sounds, its regions); the voice says the word instead
sub('  function ipa(word) {', '  function ipa(word) { return ""; /* Route DELF: the voice says it */')
sub('''(card.rev || true ? '<p class="ipa">\'''', '''(false ? '<p class="ipa">\'''')
sub('const pl = regPill(SV.card.es);', 'const pl = "";')
# after a rating the learner says the word: French words of encouragement, and the French article left out counts as said
sub('["Casi… ¡inténtalo otra vez!", "Almost! Try again."]', '["Presque… essayez encore !", "Almost! Try again."]')
sub('const Tn = T.replace(/^(el|la|los|las|un|una) /, ""), Hn = H.replace(/^(el|la|los|las|un|una) /, "");', 'const Tn = T.replace(/^(le|la|les|l|un|une|des|du) /, ""), Hn = H.replace(/^(le|la|les|l|un|une|des|du) /, "");')
# French on the flashcard screens
sub("""<p class="face">¡' + (S.hoy.cn) + ' tarjetas!</p>""", """<p class="face">' + (S.hoy.cn) + ' cartes !</p>""")
sub('"¡Set completo!" : "¡Listo por hoy!"', '"Série terminée !" : "C’est tout pour aujourd’hui !"')
sub('<p class="face">¡Set completo!</p>', '<p class="face">Série terminée !</p>'); sub("right first time. ¡Fantástico!", "right first time. Formidable !")
sub('<h1>Flashcards</h1><p class="es-sub">Repaso</p>', '<h1>Flashcards</h1><p class="es-sub">Révision</p>')
_c = ".fcex { margin: 12px auto 8px; padding: 10px 12px; max-width: 34em; border-radius: 12px; background: var(--surface-2); text-align: left; font-size: 1rem } .fcex p { margin: 3px 0 } .fcex .say { position: static; vertical-align: middle; margin-right: 4px } .fcnote { font-size: .88rem; border-top: 1px solid var(--line); padding-top: 5px } .bzpick { display: flex; gap: 8px; align-items: center; margin: 0 } .bzpick select { flex: 1; min-width: 0; font: inherit; padding: 9px 10px; border-radius: 10px; border: 1px solid var(--line); background: var(--surface); color: inherit }\n"
_h = "/* v349: DELF oral tasks in Profe */\n"
if ".fcex {" in s: _i = s.index(".fcex {"); s = s[:_i] + _c + s[s.index("\n", _i) + 1:]
else: s = s.replace(_h, _c + _h, 1)
print(f"business deck: {_BN} cards, {len(_BT)} topics")
# the voice: abbreviations and signs said in French, not in Spanish («un vendeur / une vendeuse» = ou, «etc.» = et cetera), and «fatigué(e)» read as one word
rx(r'    else x = x\.replace\(/\\bUds\\\.\/g.*?"\$1os"\);\n', r'''    else x = x.replace(/\bMme\b\.?/g, "madame").replace(/\bMlle\b\.?/g, "mademoiselle").replace(/\bMM\. /g, "messieurs ").replace(/\bM\. (?=[A-ZÀ-Ý])/g, "monsieur ").replace(/\bDr\b\.?/g, "docteur").replace(/\bp\. ?ex\.\s*/gi, "par exemple, ").replace(/\betc\./gi, "et cetera").replace(/\s\/\s/g, " ou ").replace(/≈\s*/g, "environ ").replace(/\s\+\s/g, " plus ");
''', '" ou ").replace(/≈')
sub('''    x = x.replace(/\\s*(→|⇒|->|↳|·|•|\\||—|–)\\s*/g, ", ")''', '''    if (lang !== "en") x = x.replace(/(\\p{L})\\((e|s|es|ne|le)\\)/gu, "$1");\n    x = x.replace(/\\s*(→|⇒|->|↳|·|•|\\||—|–)\\s*/g, ", ")''')
