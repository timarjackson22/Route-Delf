# Route DELF · engine patches for the role-plays and the voice drills (run by practice.py)
RP = content.roleplay()
for r in RP:
    assert 4 <= len(r["steps"]) <= 8 and r["end"][0] and r["end"][1], r["id"]
    need_words("role-play " + r["id"], [t for z in r["steps"] for t in (z["say"][0], z["model"], z["ok"][0])] + [r["end"][0], r["t"]])
data("VOICE", {"roleplays": RP, "speaking": []})
sub("  function sounds(w) {\n", "  function sounds(w) { return frSounds(w);\n")
sub("  function spokenAs(said, model) {\n", "  function spokenAs(said, model) { return frSpokenAs(said, model);\n")
sub('''  function rpOpen(g, said) { const raw''', '''  function rpOpen(g, said) { return frOpen(g, said); const raw''')
rx(r'const CONTRAST = \[\n.*?\n  \];', '''const CONTRAST = [
    { cold: ["froid"], hot: ["chaud"] }, { left: ["gauche"], right: ["droite"], straight: ["tout droit"] }, { cash: ["especes", "liquide"], card: ["carte"] },
    { black: ["noir"], white: ["blanc"], red: ["rouge"], blue: ["bleu"], green: ["vert"], yellow: ["jaune"], brown: ["marron"], grey: ["gris"] },
    { morning: ["matin"], afternoon: ["apres-midi", "apres midi"], evening: ["soir"] }, { yesterday: ["hier"], today: ["aujourd"], tomorrow: ["demain"] },
    { monday: ["lundi"], tuesday: ["mardi"], wednesday: ["mercredi"], thursday: ["jeudi"], friday: ["vendredi"], saturday: ["samedi"], sunday: ["dimanche"] },
  ];''', '{ cash: ["especes"')
sub("/\\b(no|ni|sin|tampoco)\\s+(\\S+\\s+)?$/.test(t.slice(0, at))", "/\\b(pas|non|sans|ni)\\s+(\\S+\\s+)?$/.test(t.slice(0, at))")
# what Profe says after an answer
rx(r'const TEACH = \{\n.*?\n  \};', '''const TEACH = {
    first: [["Excellent ! 🎉", "Great answer!"], ["Parfait ! 🌟", "Spot on!"], ["Très bien ! 👏", "Very good!"], ["Super ! 💪", "Brilliant!"], ["C’est ça ! 🙌", "That’s it!"], ["Bravo ! 🎯", "Nailed it!"]],
    again: [["Cette fois, c’est bon ! 🎉", "You got it this time!"], ["Voilà ! 💪", "There you go!"], ["Très bien, vous avez réussi ! 👏", "Well done, you got it!"]],
    retry: [["Presque ! 😊", "Almost! Let’s try that again."], ["Vous y êtes presque ! 🤏", "So close! Have another go."]],
    reveal: [["Ce n’est pas grave ! 👍", "No worries, this one is tricky."], ["Pas de problème ! 😊", "Don’t worry, you’ll get it next time."], ["Bien essayé ! 💪", "Good try! Here’s the answer."]],
    next: ["On continue !", "La suite !", "Une autre !"],
  };''', '"Cette fois, c’est bon ! 🎉"')
s = s.replace('(wc ? "¡Ojo! " : "¡Casi! ") + (PR.tries >= 2 ? "Por ejemplo: " + st.model : "Inténtalo otra vez.")', '(wc ? "Attention ! " : "Presque ! ") + (PR.tries >= 2 ? "Par exemple : " + st.model : "Essayez encore.")')
s = s.replace('"Buen intento 💪" : "¡Casi! 😊"', '"Bien essayé 💪" : "Presque ! 😊"').replace('[["¡Casi! Inténtalo otra vez.", true]]', '[["Presque ! Essayez encore.", true]]').replace('<b>¡Casi!</b>', '<b>Presque !</b>').replace('logMsg("a", "¡Casi! " + (PR.fb.why', 'logMsg("a", "Presque ! " + (PR.fb.why').replace('/^(next|siguiente|otra|vale|ok|skip|pasa)\\b/i', '/^(next|suivant|suivante|ok|skip|passe)\\b/i')
sub('const CX_OK = ["¡Muy bien!", "¡Perfecto!", "¡Eso es!", "¡Exacto!", "¡Muy bien dicho!"];', 'const CX_OK = ["Très bien !", "Parfait !", "C’est ça !", "Exactement !", "Bien dit !"];')
sub('.map((x) => x.replace(/^(el|la|los|las)\\s+/i, "").trim()).filter(Boolean) : [it.ans]', '.map((x) => x.replace(/^(le|la|les|un|une|des)\\s+|^[ls][\'’]/i, "").trim()).filter(Boolean) : [it.ans]')
# lists: only situations the learner is ready for are suggested; the others stay open, with the unit they follow
sub('R0 = VOICE.roleplays.filter((r) => r.lvl === cl), R =', 'R0 = VOICE.roleplays.filter((r) => r.lvl === cl && r.u <= frReach(cl)), R =')
sub('''"</b><span>" + esc(r.en) + "</span></button>"''', '''"</b><span>" + esc(r.en) + (r.u ? " · after Unit " + r.u : "") + "</span></button>"''')
sub('units = L.units.flatMap((u) => (u.v || [])', 'units = L.units.slice(0, frReach(lv)).flatMap((u) => (u.v || [])')
sub('''const KEY = { "ordering food|order food|food''', '''const KEY = { "ordering food|order food|food|market|cafe''')
sub('"café|restaurant|fast-food|fonda|bill|pizza"', '"café|market"'); sub('"taxi|directions|Metro|bus"', '"the way|station"'); sub('"shop|clothes|supermarket|market"', '"market"')
sub('    const t = " " + nrm(said) + " ", n = nrm(k);\n', '    const t = " " + nrm(said) + " " + nrm(said).replace(/\'/g, "\' ") + " ", n = nrm(k); /* l\'eau counts for «eau» */\n')
sub("const missing = (groups, said) => groups.filter(", "const missing = (groups, said) => frDunno(said) ? groups : groups.filter(")

# a rejected form is matched as written, up to the end of its last word: «j'offrirai» is not found inside «j'offrirais» (they only sound alike)
sub("if (!hasKey(said, k, true)) continue;", "if (!frRejKey(said, k)) continue;")
