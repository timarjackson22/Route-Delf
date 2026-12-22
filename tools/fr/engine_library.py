# Library: survival kit, word builder, synonyms (run by practice.py). Data: kit.py, wordbuilder.py, synonyms.py
KIT = content.load("kit"); FP = KIT["PATS"]
data("FRASES", {"cats": KIT["CATS"], "pats": FP})
rx(r'  const FR_T = \{ pres: \["Present".*?\};', '  const FR_T = { pres: ["Présent", "a1"], imp: ["Impératif", "a1"], fut: ["Futur", "a1"], perf: ["Passé composé", "a1"], pret: ["Passé simple", "c1"], impf: ["Imparfait", "a2"], cond: ["Conditionnel", "a2"], subj: ["Subjonctif", "b1"], impsub: ["Subj. imparfait", "c1"], pqp: ["Plus-que-parfait", "b1"] };', 'pres: ["Présent", "a1"], imp:')
WBD = content.load("wordbuilder")["WB"]
i = s.index("  const WB_DATA = ["); j = s.index("\n  const WB_GROUPS", i); k = s.rindex("\n", i, j) if "\n" in s[i:j] else j
s = s[:i] + "  const WB_DATA = " + dumps(WBD) + ";" + s[j:]
sub('  const wbFem = (it) => (it.L.adj && /o$/.test(it.w) && !/\\s/.test(it.w) ? it.w.slice(0, -1) + "a" : "");',
    '  const wbFem = (it) => (it.L.adj && !/\\s/.test(it.w) ? frFem1(it.w) : "");')
sub('''    const b = wbN(it.w).replace(/^(el|la|los|las|un|una) /, ""), out = new Set([b]);
    if (/\\s/.test(b)) return out;
''', '''    const b = wbN(it.w).replace(/^(le|la|les|un|une|des) |^l'/, ""), out = new Set([b]); if (/\\s/.test(b)) return out; frForms1(b, !it.L.adj).forEach((x) => out.add(x)); return out;
''')
sub('/^(es|son|seria|creo que|pues|eh|mmm|um) /', "/^(c'est|ce sont|ce serait|je crois que|euh|eh|mmm|um) (un |une |le |la |les )?/")
s = s.replace('/[áéíóú]/.test(it.w) && !/[áéíóú]/i.test(s)) tilde = "Watch the tilde: «" + it.w + "»."', '/[àâçèéêëîïôûù]/.test(it.w) && s.normalize("NFC").toLowerCase().indexOf(it.w) < 0) tilde = "Watch the accents: «" + it.w + "»."')
SAD = content.load("synonyms")["SA"]
i = s.index("  const SA_DATA = ["); j = s.index("\n  ];", i) + 5 if "\n    //" in s[i:i + 200] else s.index("\n", i)
s = s[:i] + "  const SA_DATA = " + dumps(SAD) + ";" + s[j:]
sub('const b = syN(w), out = new Set([b.replace(/^(el|la|los|las|un|una|lo) /, "")]);', 'const b = syN(w), out = new Set([b.replace(/^(le|la|les|un|une|des) |^l\'/, "")]); if (pos !== "adv" && pos !== "prep") { [...out].forEach((x) => { if (!/\\s/.test(x)) frForms1(x, pos === "noun").forEach((y) => out.add(y)); }); if (/^(se |s\')/.test(b)) out.add(b.replace(/^(se |s\')/, "")); return out; }')
sub('/^(un|una|el|la|es|son|seria|sería|creo que|pues|mmm|eh) /', "/^(un|une|le|la|les|c'est|ce sont|ce serait|je crois que|euh|mmm|eh) /")
# picture dictionary: the drawings are the engine's, the words are ours (visual.py: one word per object, or [France, Québec])
VIS = content.load("visual")["V"]
mark = "  /* ==FR-VD== */"
if mark in s:
    i = s.index(mark); s = s[:i] + s[s.index("\n", i) + 1:]
sub_at = "  VDT.sort((a, b) => VD_GRP.findIndex("
assert s.count(sub_at) == 1
s = s.replace(sub_at, mark + " const FR_VD = " + dumps(VIS) + "; VDT.forEach((t) => { const F = FR_VD[t.id], q = t.kind === \"grid\" ? 3 : 6; t.es = F.t; t.items.forEach((it, i) => { const w = F.w[i], pair = Array.isArray(w); it[0] = pair ? w[0] : w; it[q] = pair ? w[1] : \"\"; }); });\n" + sub_at)
sub('(vdLat() ? "Words as they are said in Latin America." : "Words as they are said in Spain.")', '(vdLat() ? "Words as they are said in Québec." : "Words as they are said in France.")')
sub("all in Flashcards (deck «Diccionario visual»)", "all in Flashcards (deck «Dictionnaire visuel»)")
sub('"", "Diccionario visual") +', '"", "Dictionnaire visuel") +')
sub(' words, all in Flashcards (deck «Dictionnaire visuel») and in Quick drill › Pictures.', ' words, all in Flashcards (deck «Dictionnaire visuel»).')
s = s.replace('" (Nivel " + LV[id].name + ")"', '" (niveau " + LV[id].name + ")"').replace("<h1>Progreso</h1>", "<h1>Progrès</h1>")
# C1 and C2 are the DALF, A1 to B2 the DELF: the name follows the level wherever the engine writes it
s = re.sub(r'"DELF " \+ (EX\.lv\.toUpperCase\(\)|LV\[m\[1\]\]\.name|PV_LVN\(m\[1\]\)|T\.lvl\.toUpperCase\(\)|l\.toUpperCase\(\)|lv\.toUpperCase\(\)|m\[1\]\.toUpperCase\(\)|pvLvName\(lv\)|L)(?=\W)', r'frDx(\1) + \1', s)
s = s.replace("Formación de palabras", "Formation des mots").replace("Sinónimos y antónimos", "Synonymes et antonymes").replace("Negocios, finanzas y oficina", "Affaires, finances et bureau")

sub('const wbHas = (said, forms) => { const s = " " + wbN(said).', 'const wbHas = (said, forms) => { const s = " " + wbN(said).replace(/\\b(l|d|j|n|s|c|m|t|qu)\'/g, "$1\' ").')
sub('const b = wbN(it.w).replace(/se$/, ""); if (/\\s/.test(b) || !/(ar|er|ir)$/.test(b)) return false;', 'const b = wbN(it.w); if (/\\s/.test(b) || !/(er|ir|re)$/.test(b)) return false;')
sub('const toks = wbN(said).split(" "), stem = b.slice(0, Math.max(4, b.length - 4));', 'const toks = wbN(said).split(/[ \']/), stem = b.slice(0, Math.max(4, b.length - 5));')
# what Profe says in the word builder and the synonyms, and the answers that mean «show me», «next», «stop», «skip»
for a, b in [("¡Casi! ", "Presque ! "), ('"¡Casi!"', '"Presque !"'), ("Te doy otra pista.", "Voici un autre indice."), ("Inténtalo otra vez.", "Essaie encore une fois."), ('"¡Bien usado!"', '"Bien utilisé !"'), ("<b>¡Bien usado!</b>", "<b>Bien utilisé !</b>"),
             ('"Dijiste:"', '"Tu as dit :"'), ("Dijiste · you said:", "Tu as dit · you said:"), ("¡Perfecto! No hay errores.", "Parfait ! Aucune faute."), ("No mistakes. ¡Perfecto!", "No mistakes. Parfait !"), ("¡Buen trabajo!", "Beau travail !"), ('["el/la", "Gender"]', '["le/la", "Gender"]'),
             ("Familias de palabras", "Familles de mots"), ("¡Terminado por hoy!", "Terminé pour aujourd'hui !"), ("Dime un sinónimo de «", "Donne-moi un synonyme de «"), ("Dime un antónimo de «", "Donne-moi un antonyme de «"), ("≈ Sinónimo", "≈ Synonyme"), ("≠ Antónimo", "≠ Antonyme"), ("Sinónimos: ", "Synonymes : "), ("Antónimos: ", "Antonymes : "),
             ("/^(no s[eé]|no lo s[eé]|ni idea|", "/^(je (ne )?sais pas|aucune id[ée]e|la r[ée]ponse|montre(-moi)?|donne(-moi)? la r[ée]ponse|"), ("|dime( la respuesta)?|me rindo|give up|la respuesta|reveal)", "|give up|reveal)"), ("|dime( la respuesta)?|me rindo|give up|reveal)", "|give up|reveal)"),
             ("/^(siguiente|next|otra|vale|ok|s[ií]|sigue|continue)", "/^(suivant|next|encore|d'accord|ok|oui|on continue|continue)"), ("/^(siguiente|next|otra|vale|ok|sigue|continue)", "/^(suivant|next|encore|d'accord|ok|on continue|continue)"),
             ("/^(termina(r)?|terminamos|basta|stop|", "/^(termin[ée]|on arr[êe]te|c'est fini|stop|"), ("/^(skip|salta|pasa|paso)$/i", "/^(skip|passe|on passe)$/i"), ("/^(skip|salta|pasa)$/i", "/^(skip|passe|on passe)$/i")]:
    s = s.replace(a, b)
rx(r'card\(\{ ic: "video", c: "#d93a62", wide: true, t: "Videos", href: "#videos", sub: .*?\}\) \+', 'card({ ic: "video", c: "#d93a62", wide: true, t: "Videos", href: "#videos", sub: "Coming in French", go: "" }) +', 'href: "#videos", sub: "Coming in French"')

sub('.replace(/\\s+([,.?!])/g, "$1").replace(/\\s+/g, " ").trim();', '.replace(/\\s+([,.])/g, "$1").replace(/\\s+/g, " ").trim();')
s = s.replace('sub: "15 complete A1 exams, marked with the DELF criteria"', 'sub: "2 complete exams at every level, A1 to C2, marked with the official criteria"').replace('t: "Full DELF exams"', 't: "Full exams"')

s = s.replace("Prueba de nivel", "Test de niveau")
