# Route DELF · engine patches for Translate (run by practice.py)
TR = content.trans()
for lv, B in TR.items():
    for u, L in B.items():
        assert 1 <= int(u) <= len(content.units(lv)), (lv, u)
        for x in L: need_words(f"translation {lv}, unit {u}", x[1].split("|"))
data("FR_TR", TR)
sub("  function adReadings(w) {\n", "  function adReadings(w) { return frReadings(w);\n")
sub("  function adTags(es) {\n", "  function adTags(es) { return frTags(es);\n")
sub("    if (AD_BANK[lv]) return AD_BANK[lv];\n", "    if (AD_BANK[lv]) return AD_BANK[lv]; return (AD_BANK[lv] = frTrBank(lv));\n")
sub("  function adPickTr(lv) {\n", "  function adPickTr(lv) { return frPickTr(lv);\n")
sub("const lr = ajLearned(said, it); if (lr) return lr;\n", "const lr = ajLearned(said, it); if (lr) return lr; return frCheck(said, it);\n")
sub('''    const q = (w) => "«" + w + "»";
    if (x.type === "verb") {''', '''    if (x.type === "fr") return x.why + (level >= 2 && x.clue ? " 💡 Clue: " + x.clue + "." : ""); const q = (w) => "«" + w + "»";
    if (x.type === "verb") {''')
sub("  function adMainKey(it, chk) {\n", "  function adMainKey(it, chk) { const f0 = (chk && chk.issues || [])[0], fk = f0 && { \"pas-de\": \"g:neg\", ne: \"g:neg\", geo: \"g:place\", contraction: \"g:place\", participle: \"v:perf\", \"etre-past\": \"v:perf\", infinitive: \"v:near\" }[f0.rule]; return fk || it.tags.find((t) => FR_TAG[t]) || it.topic || \"d:\" + it.dir;\n")
sub('''    if (!k) return ""; const [a, b, c] = k.split(":");''', '''    if (!k) return ""; if (FR_TAG[k]) return FR_TAG[k]; { const m = /^t:([abc][12])-(\\d+)$/.exec(k), u = m && LV[m[1]] && LV[m[1]].units[+m[2]]; if (u) return (m[1] === "a1" ? "" : m[1].toUpperCase() + " ") + "Unit " + (+m[2] + 1) + ": " + u.t; } const [a, b, c] = k.split(":");''')
sub("else { const B = adBank(PR.lv), set = new Set(); B.forEach((it) => it.tags.forEach((k) => /^(v|g|r|t):/.test(k) && set.add(k))); (AD_GT[PR.lv] || []).forEach(", "else { const B = adBank(PR.lv).filter((it) => it.ui < frReach(PR.lv)), set = new Set(); B.forEach((it) => it.tags.forEach((k) => /^(v|g|r|t):/.test(k) && set.add(k))); [].forEach(")
sub('const lv = PRL || curLvl(), st = adSt(kind, lv);\n', 'const lv0 = PRL || curLvl(), lv = kind === "tr" && !adBank(lv0).length ? "a1" : lv0, st = adSt(kind, lv);\n')
sub("const curLvl = () => learnerLevel(pageCtx());", 'const curLvl = () => { const l = learnerLevel(pageCtx()); try { if (LV[l] && !(LV[l].units || []).length) return "a1"; } catch (e) {} return l; };')
# the gaps shown as a clue: «?» stays with its word
s = s.replace('const W = String(b.ans).split(/\\s+/).filter(Boolean); let bad', 'const W = String(b.ans).split(/ +/).filter(Boolean); let bad').replace('const full = adToks(b.ans); if (W.length !== full.length', 'const full = b.M; if (W.length !== full.length')
sub('const W = String(best.ans || "").split(/\\s+/).filter(Boolean), full = adToks(best.ans);\n    if (W.length !== full.length || full.join(" ") !== best.M.join(" "))', 'const W = String(best.ans || "").split(/ +/).filter(Boolean), full = best.M;\n    if (W.length !== full.length)')
# English answers: French meanings, French numbers, and the passé composé = «I ate» or «I have eaten»
sub('const adGloss = (w) => { try { const g = TG[adAcc(w).toLowerCase()] || TG[String(w).toLowerCase()];', 'const adGloss = (w) => { try { const g = TG[String(w).toLowerCase()] || TG[String(w).toLowerCase().replace(/^([jtmsnlcd]|qu)[\'’]/, "")];')
sub('const tenseOk = best.tM === best.tL ||', 'const tenseOk = best.tM === best.tL || (/^(past|present perfect)$/.test(best.tM) && /^(past|present perfect)$/.test(best.tL)) ||')
sub('past: ["pret", "impf"], future: ["fut"]', 'past: ["part", "impf"], future: ["inf"]')
rx(r'const n = \(it\.src\.match\(/\\b\(cero.*?\|\| \[\]\);', '''const n = it.src.replace(/[.,!?]/g, "").split(/\\s+/).filter((w) => FR_NUM.test(w.toLowerCase()) || /^(deux|trois|quatre|cinq|six|sept|huit|neuf|demie|quart)$/i.test(w));''', 'FR_NUM.test(w.toLowerCase())')
s = s.replace('"The French sentence is negative (no…)."', '"The French sentence is negative (ne … pas, jamais, plus, rien)."')
# Profe's list of synonyms is still the other language's: silent here (the AI second look stays)
sub("judge: usJudge, word: usWord, ask: usAsk", "judge: () => null, word: () => null, ask: usAsk")
# for tools/fr/check_fixes.js and tests
sub("  /* ---------- choosing the next item ---------- */\n  function adWeak", "  window.__adEn = { check: (s2, it) => adCheckEn(s2, it), why: (x, it, l) => adWhyEn(x, it, l), bank: (l) => adBank(l || \"a1\"), pick: (l) => frPickTr(l || \"a1\") };\n  /* ---------- choosing the next item ---------- */\n  function adWeak")
# «half past eight» = «eight thirty»
sub("  const adEnNum = (x) => String(x).replace(", "  const adEnNum = (x) => String(x).replace(/\\b(half|a quarter|quarter) past ([a-z]+|\\d{1,2})\\b/gi, (m, f, h) => h + (/half/i.test(f) ? \" thirty\" : \" fifteen\")).replace(")
# words the learner can say
sub('const AD_YES = /^(s[ií]|', 'const AD_YES = /^(oui|ouais|d\'accord|volontiers|s[ií]|'); sub('AD_NO = /^(no|', 'AD_NO = /^(non|pas encore|no|'); sub('const AD_NEW = /^(something new|', 'const AD_NEW = /^(autre chose|quelque chose de nouveau|something new|')
sub("AD_SHOW = /^(show( me)?( the)? answer|i don'?t know|", "AD_SHOW = /^(je (ne )?sais pas|la r[ée]ponse|show( me)?( the)? answer|i don'?t know|"); sub('AD_SKIP = /^(skip|next|', 'AD_SKIP = /^(suivante?|passe|skip|next|')
s = s.replace("¡Terminamos la serie!", "C’est fini, bravo !").replace('"**¡Casi!** " + line', '"**Presque !** " + line').replace("¡Casi! Revisa los acentos.", "Presque ! Regardez les accents.").replace('(lvl >= 2 ? "Te doy una pista." : "Inténtalo otra vez.")', '(lvl >= 2 ? "Voici un indice." : "Essayez encore.")')
s = s.replace("¿Probamos algo nuevo?", "On essaie autre chose ?").replace("¡Dominado! You've mastered", "Bravo ! You've mastered").replace("¡Correcto! ✅ Right", "C’est juste ! ✅ Right")
# praise after a pronunciation exercise
rx(r'const PC_OK = \[\[.*?\]\];', 'const PC_OK = [["Parfait !", "Perfect!"], ["Très bien !", "Very good!"], ["Excellente prononciation !", "Excellent pronunciation!"], ["C’est ça !", "That\'s it!"], ["Super, c’est naturel !", "Great, it sounds natural!"], ["Bravo !", "Bravo!"], ["Voilà, c’est comme ça qu’on dit !", "That\'s how you say it!"]];', 'Excellente prononciation')
rx(r'const PC_NO = \[\[.*?\]\];', 'const PC_NO = [["Presque… essayez encore.", "Almost… try again."], ["Pas tout à fait. Encore une fois !", "Not quite. Once more!"], ["Écoutez et répétez.", "Listen and repeat."]];', 'Pas tout à fait. Encore')
