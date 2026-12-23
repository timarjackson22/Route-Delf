# Route DELF: Profe's video call in French (run by practice.py after engine_chat.py; re-runnable).
# Everything here works inside the call's block of index.html (/* ==VCALL== */): the lines he says, what he understands
# (commands, names, goodbyes, «I don't understand»), the mouth shapes of French sounds, and the examples in the AI's brief.
# «§» and «¤» stand for the French letters practice.py adds to every letter class.
_c0 = s.index("const VC_ES = {"); _c0 = s.rindex("<script", 0, _c0) if "const VC_FLAG" not in s[:_c0] else s.rindex("const VC_FLAG", 0, _c0)
_c1 = s.index("const cut = VC.cutSpeech;"); _c1 = s.index("</script>", _c1)
B = s[_c0:_c1]; _vm = []
_x = lambda t: t.replace("§", LOW).replace("¤", UP)
def vc(old, new):
    """a piece of text, everywhere in the call"""
    global B
    old, new = _x(old), _x(new)
    if old in new and new in B: return
    if old in B: B = B.replace(old, new)
    elif new not in B: _vm.append(old[:110])
def vl(prefix, line):
    """one whole line, found by how it starts"""
    global B
    prefix, line = _x(prefix), _x(line)
    if "\n" + line in B: return
    n = B.count("\n" + prefix)
    k = "\n" + prefix
    if n != 1: _vm.append(prefix[:80] + " ×" + str(n)); return
    i = B.index(k) + 1; j = B.index("\n", i); B = B[:i] + line + B[j:]
def vb(start, end, body):
    """from `start` up to (not including) `end`"""
    global B
    start, end, body = _x(start), _x(end), _x(body)
    if B.count(start) != 1: _vm.append(start[:80] + " ×" + str(B.count(start))); return
    i = B.index(start); j = B.index(end, i); B = B[:i] + body + B[j:]

L_ = "a-zà-ÿœ"                                            # a letter, for the edges of a word (JS \b fails next to «é»)
NOT = "(?![" + L_ + "])"; PRE = "(?:^|[^" + L_ + "])"
PLS = r"(?:[\s,]+(?:s'il (?:te|vous) pla[iî]t|svp|stp|please|profe|merci))*\W*$"

# ---------- 1. finding a question: French has no «¿» ----------
for a, b in ((r"/¿[^?]*\?/g", r"/[^\s.!?…][^.!?…]*\?/g"),
             (r"/[^.!?¿¡]*[¿¡][^?!]*[?!]|[^.!?]+[.!?]?\s*$/g", r"/[^\s.!?…][^.!?…]*[.!?…]*/g"),
             ("/(,| o | or )/", "/(,| ou | or )/"),
             ("q.split(/\\s+/).length >= 3) return q;", "q.replace(/\\s*\\?/, \"\").split(/\\s+/).length >= 3) return q;"),
             (r"const nW = (low.match(/\S+/g) || []).length;", r"const nW = (low.match(/[^\s?!.,;:«»]+/g) || []).length;"),
             ("const t = text.trim(), low = t.toLowerCase();", "const t = text.trim().replace(/’/g, \"'\"), low = t.toLowerCase();"),
             ("const leave0 = vcLeave(text);", "text = String(text || \"\").replace(/’/g, \"'\"); const leave0 = vcLeave(text);")): vc(a, b)

# ---------- 2. status words and buttons ----------
vl("  const VC_ES = {", '  const VC_ES = { calling: "Appel en cours…", aiswitch: "Reconnexion…", idle: "", connecting: "Connexion…", reconnecting: "Reconnexion du micro…", paused: "En pause", disconnected: "Appel terminé" };')
vl("  const VC_SAY = {", '  const VC_SAY = { calling: "Appel en cours…", aiswitch: "Reconnexion…", connecting: "Connexion…", listening: "Je t\'écoute · parle maintenant", thinking: "Profe réfléchit…", speaking: "Profe parle", muted: "Micro coupé", reconnecting: "Reconnexion du micro…", paused: "En pause · touche pour parler", disconnected: "Appel terminé" };')
for a, b in (("Subtítulos en vivo", "Sous-titres en direct"), ('"activados"', '"activés"'), ('"desactivados"', '"désactivés"'),
             ('"Un momento… el micrófono se reinicia"', '"Un instant… le micro redémarre"'), ('"Un momento…" : VC_SAY', '"Un instant…" : VC_SAY'), ('"Tu turno · habla ahora"', '"À toi · parle maintenant"'),
             ('(you ? "Tú" :', '(you ? "Toi" :'), ('"Conectado · "', '"Connecté · "'), ('"Español" + (ai', '"Français" + (ai'), ('"Toca para interrumpir"', '"Touche pour interrompre"'), ('"Toca para hablar"', '"Touche pour parler"')): vc(a, b)

vc("(«A ver…», «Buena pregunta…»)", "(«Voyons…», «Bonne question…»)")

# ---------- 3. the AI's brief: the examples ----------
for a, b in (("«Puedes decir: “Perdí el autobús”. Ahora inténtalo tú: ¿por qué llegaste tarde?»", "«Tu peux dire : “J'ai raté le bus”. À toi : pourquoi es-tu arrivé en retard ?»"),
             ("«Se dice: …»", "«On dit : …»"), ("«¿Prefieres la playa o la montaña?»", "«Tu préfères la plage ou la montagne ?»"), ("«Puedes decir: Me gusta… porque…»", "«Tu peux dire : J'aime… parce que…»"),
             ("«Ah, ¿fuiste al mercado ayer? ¡Qué bien!»", "«Ah, tu es allé au marché hier ? Super !»"), ("(¿qué?, ¿cómo?, ¿por qué?, cuéntame…)", "(qu'est-ce que… ?, comment ?, pourquoi ?, raconte-moi…)"),
             ("«¡No me digas!», «¡Qué interesante!», «¡Me encanta!»", "«Sans blague !», «Très intéressant !», «J'adore !»"), ("never say «Se dice» or «Es correcto»", "never say «On dit» or «C'est correct»"),
             ("«¿Dijiste: «…»?»", "«Tu as dit : «…» ?»"), ("«¿Cómo se dice X?»", "«Comment dit-on X ?»"), ("«Es muy difícil»", "«C'est trop difficile»"), ("«No estoy seguro de haberte entendido. ¿Dijiste: «…»?»", "«J'ai peut-être mal entendu. Tu as dit : «…» ?»"),
             ("(«tu frase es perfecta», «esa frase es correcta»)", "(«ta phrase est parfaite», «cette phrase est correcte»)"), ("(«X se dice …»)", "(«X, on dit …»)"),
             ("«Barcelona es la capital de España»", "«Lyon est la capitale de la France»"), ("give the fact in one line (Madrid)", "give the fact in one line (Paris)"),
             ("(«¡Muy bien!», «¡Eso es!», «¡Perfecto, «fui» es correcto!»)", "(«Très bien !», «C'est ça !», «Parfait, «je suis allé», c'est juste !»)"),
             ("told the learner: «Se dice: ", "told the learner: «On dit : "), ("don't say «Se dice».", "don't say «On dit»."), ("(no «Se dice»)", "(no «On dit»)"),
             ("like: «Madrugar» es «to get up early»", "like: «Se lever tôt», c'est «to get up early»"), ("Say «No pasa nada»", "Say «Ce n'est pas grave»"),
             ("missing articles («me gusta jugo»), «yo sabo», English words", "missing articles («j'aime jus»), «j'ai allé», English words"), ("articles («me gusta jugo»), build irregular verbs by rule («yo sabo», «hací»)", "articles («j'aime jus»), use «avoir» where French has «être» («j'ai allé»), leave verbs in the infinitive («hier je manger»)"),
             ('"\\n  · Energy: sound', '"\\n  · Say «tu» to the learner, never «vous» (except in a role-play that needs it)." +\n      "\\n  · Energy: sound'),
             (r'!/(?:me llamo|mi nombre|soy)\s/i.test(String(f.w))', r'''!/(?:m'appelle|mon (?:pré)?nom|je suis)\s/i.test(String(f.w))''')): vc(a, b)

# ---------- 4. mouth shapes: French letters to sounds ----------
G2FR = r'''  // Route DELF: a French word → mouth shapes. Final consonants and «e» are silent, «ou / eau / oi» are one sound, and a
  // vowel + n/m is one nasal vowel: spelling and sound are far apart in French, so the letters can't be read one by one.
  function g2fr(word) {
    const out = [], P = (...v) => v.forEach((x) => out.push(x));
    const parts = String(word || "").toLowerCase().replace(/’/g, "'").replace(/œu|œ/g, "eu").replace(/æ/g, "é").split("'").filter(Boolean);
    parts.forEach((w, k) => {
      if (k === parts.length - 1) { // the last piece: silent endings
        const X = { est: "é", es: "é", et: "é", femme: "fam_", monsieur: "meussieu", sept: "set_", huit: "uit_", six: "sis_", dix: "dis_", fils: "fis_", eu: "u", eut: "u", août: "ut_" };
        if (X[w]) w = X[w]; else if (/^[ldmtsc]es$/.test(w)) w = w[0] + "é";
        else if (w.length > 3 && /(?:er|ez)$/.test(w) && !/^(?:hier|mer|cher|fer|ver|hiver|enfer|fier|amer|super|cancer|concert)$/.test(w)) w = w.slice(0, -2) + "é";
        else if (/..ent$/.test(w) && !/(?:ment|vent|cent|dent|gent|tent|quent|ient)$/.test(w)) w = w.slice(0, -3) + "_";
        else if (/[aeiouyàâéèêëîïôùû].*es?$/.test(w)) w = w.replace(/es?$/, "_");
        else { const x = w.replace(/[dtspxzg]+$/, ""); if (/[aeiouyàâéèêëîïôùû]/.test(x)) w = x; }
      }
      const V = (c) => /[aeiouyàâäéèêëîïôöùûü]/.test(c || ""), NAS = "(?![aeiouyàâéèêëîïôùûhnm_])", T = [
        [/^tion/, "SS", "i", "o"], [/^(?:eau|au)/, "o"], [new RegExp("^oin" + NAS), "WW", "e"], [/^o[iy]/, "WW", "a"], [/^ou(?=[aeéèiy])/, "WW"], [/^o[uùû]/, "u"],
        [new RegExp("^ien" + NAS), "i", "e"], [new RegExp("^(?:ain|aim|ein|in|im|yn|ym|un|um)" + NAS), "e"], [new RegExp("^(?:an|am|en|em)" + NAS), "a"], [new RegExp("^(?:on|om)" + NAS), "o"],
        [/^(?:ai|ei|aî|ay|ey)(?!l)/, "e"], [/^e[uû]/, "o"], [/^ill/, "i"], [/^ch/, "CH"], [/^ph/, "FF"], [/^gn/, "NN", "i"], [/^th/, "DD"], [/^qu/, "KK"], [/^gu(?=[eiyéèê])/, "KK"], [/^ge(?=[aoâôu])/, "CH"],
        [/^sc(?=[eiyéèê])/, "SS"], [/^g(?=[eiyéèêî])/, "CH"], [/^j/, "CH"], [/^c(?=[eiyéèêî])/, "SS"], [/^[çsz]/, "SS"], [/^[ckgq]/, "KK"], [/^x/, "KK", "SS"], [/^[fv]/, "FF"], [/^w/, "WW"],
        [/^[pm]/, "PP"], [/^[dtl]/, "DD"], [/^n/, "NN"], [/^r/, "RR"], [/^[éèêëe]/, "e"], [/^[aàâä]/, "a"], [/^[iîïy]/, "i"], [/^[oôö]/, "o"]];
      let i = 0; while (i < w.length) { const c = w[i], r = w.slice(i);
        if (c === "h" || c === "_" || (c === w[i - 1] && !V(c))) { i++; continue; }
        if (c === "b") { P(V(w[i - 1]) && V(w[i + 1]) ? "BB" : "PP"); i++; continue; }
        const t = T.find((x) => x[0].test(r)); if (t) { P(...t.slice(1)); i += t[0].exec(r)[0].length; continue; }
        if (/[uùûü]/.test(c)) { P(V(w[i + 1]) ? "WW" : "u"); } i++; } });
    return out; }
'''
if "function g2fr(word)" in B: vb("  // Route DELF: a French word → mouth shapes.", "  function g2v(word, en, spain)", G2FR)
else: vc("  function g2v(word, en, spain) {", G2FR + "  function g2v(word, en, spain) {")
vc("function g2v(word, en, spain) { // one word → visemes\n", "function g2v(word, en, spain) { // one word → visemes\n    if (!en) return g2fr(word);\n")
vc('if (ch === "v") return en ? "f" : "mbp";', 'if (ch === "v") return "f";')
vc('while ((m = re.exec(String(text || ""))))', 'while ((m = re.exec(String(text || "").replace(/’/g, "\'"))))')
vc("const vcEW = (x) => (String(x || \"\").toLowerCase().normalize(\"NFD\")", "const vcEW = (x) => (String(x || \"\").replace(/’/g, \"'\").replace(/œ/g, \"oe\").toLowerCase().normalize(\"NFD\")")
vc("/^(si|no|bien|mal|claro|vale|ok|okay|gracias|bueno|nada|exacto|perfecto)$/", "/^(oui|non|si|bien|mal|ok|okay|merci|bon|rien|exact|parfait|voila|yes|no)$/")
vc("(¡?muy bien|¡?excelente|", "(tr[eè]s bien|bravo|super|parfait|excellent|g[eé]nial|c['’]est (?:ça|juste|exact|tr[eè]s bien)|bien jou[eé]|oui,|¡?muy bien|¡?excelente|")
vc("/[áéíóú]/i.test(tx) && w.len >= 4", "/[àâéèêîôûáíóú]/i.test(tx) && w.len >= 4")

# ---------- 5. the learner's level, from how they speak ----------
vl("  const LV_CON =", "  const LV_CON = /" + PRE + "(?:cependant|pourtant|toutefois|néanmoins|en fait|en effet|c'est-à-dire|c'est à dire|par conséquent|donc|alors que|tandis que|malgré|bien que|quoique|puisqu[e']|dès qu[e']|afin qu[e']|afin de|pour que|d'ailleurs|en revanche|par contre|en plus|de plus|ça dépend|grâce à|à cause d[eu']|tant qu[e']|au lieu d[eu'])/g;")
vl("  const LV_SUB =", "  const LV_SUB = /" + PRE + "(?:[a-zà-ÿœ]+(?:rais|rait|rions|riez|raient)|soit|sois|soient|soyons|soyez|puisse|puisses|puissent|fasse|fasses|fassent|aille|ailles|aillent|aie|aies|ait|aient|sache|saches|sachent|veuille|veuilles|vienne|viennes|prenne|prennes)" + NOT + "/g;")
vl("  const LV_NOTSUB =", "  const LV_NOTSUB = /^[^" + L_ + "]*(?:frais|vrais|(?:[a-z]*)(?:trait)|(?:ent|rent|rencont|cont|mont|ti|atti|reti|respi|admi|dési|désespé|préfé|espé|du|pleu|ado|ju|sépa|prépa|compa|répa|cou|mou|igno|ent|demeu|décla|oub|digé|gé|mesu|assu|rassu|déco|coû|diffé|consi|considé|opé|récupé|adhé|vi|ser|ouv|offr|souff|cou|parcou|fi|bar|dévo|expl|explo|impo|rep|inspi|transpi|soupi)r(?:ais|ait|aient|ions|iez))$/;")
vl("  const LV_PER =", "  const LV_PER = /" + PRE + "(?:en train d[e']|sur le point d[e']|(?:viens|vient|venons|venez|viennent|venais|venait) d[e']|(?:arrête|arrêter|arrêté) d[e']|(?:me suis|s'est|se) mis(?:e|es)? à|(?:me|se) mettre à|(?:continue|continué|commence|commencé) (?:à|d[e']))/g;")
vl("  const LV_COL =", "  const LV_COL = /" + PRE + "(?:du coup|genre|bref|ouais|chouette|trucs?|machin|bouffe|boulot|mecs?|grave|vachement|carrément|ben|bah|pantoute|chum|tiguidou|c'est clair|t'inquiète|en vrai|bon ben)" + NOT + "/g;\n" + '''  // an open question (who, what, why…) needs a real answer; «Tu aimes le café ?» is fine with «oui»
  const vcOpenQ = (p) => { const q = (/[^\\s.!?…][^.!?…]*\\?\\s*$/.exec(String(p || "").replace(/’/g, "'")) || [""])[0].replace(/(^|[\\s,])est-ce qu[e']/i, "$1"); if (!q) return false;
    return /''' + PRE + "(?:qu'est-ce|quoi|comment|pourquoi|où|quand|quel(?:le)?s?|combien|lequel|laquelle)" + NOT + r"/i.test(q) || /^(?:et |alors,? |mais |bon,? |dis,? )?(?:(?:avec|de|à|pour|chez) )?(?:que|qui|qu')" + NOT + "/i.test(q); };")
if B.count("  const vcOpenQ = ") > 1:   # a re-run writes the helper again: keep the first
    _i = B.index("\n  // an open question (who, what", B.index("  const vcOpenQ = ")); _j = B.index("\n", B.index('/i.test(q); };', _i)); B = B[:_i] + B[_j:]
B = re.sub(r'openQ = /¿\\s\*\(\?:y\\s\+\)\?\(\?:qu.*?\.test\(String\(VC\.lastPro \|\| ""\)\);', lambda m: 'openQ = vcOpenQ(VC.lastPro);', B)
B = re.sub(r'const openQ = /¿\[\^\?\]\*\\\?\\s\*\$/\.test.*?\[""\]\)\[0\]\);', lambda m: 'const openQ = vcOpenQ(VC.lastPro);', B)
vc(r"/^(s[ií]|no|vale|ok|claro|bueno|yes)\W*$/i", r"/^(oui|ouais|non|ok|d'accord|bien sûr|bon|yes|no)\W*$/i")
vc(r"/\b(más fácil|mas facil|más despacio|mas despacio|more simply|simpler|easier)\b/", r"/(plus simple|plus facile|plus lentement|moins vite|more simply|simpler|easier)/")
vc('"Hablas muy bien: voy a hablar más natural."', '"Tu parles très bien : je vais parler plus naturellement."')

# ---------- 6. is the learner still in the middle of a sentence? ----------
vl("  const VC_OPEN_END =", r"  const VC_OPEN_END = /(?:^|\s)(?:et|ou|ni|mais|parce que|parce|car|que|qui|si|quand|comme|où|dont|de|du|des|à|au|aux|en|avec|sans|pour|par|sur|sous|dans|chez|vers|entre|le|la|les|un|une|mon|ma|mes|ton|ta|tes|son|sa|ses|notre|votre|leur|leurs|ce|cette|ces|très|plus|moins|trop|assez|est|sont|suis|es|ai|j'ai|as|ont|c'est|il y a|je veux|je voudrais|euh+|heu+|hum+|ben|bah|alors|donc|enfin|genre|du coup|and|but|or|because|so|the|an|to|of|with|for|my|your|is|was|i|it|that|if|um+|uh+|mm+|like|well|i mean|you know)$/i;")
vl("  const VC_OPEN_END2 =", r"  const VC_OPEN_END2 = /\s(?:je|tu|il|elle|on|nous|vous|ils|elles|me|te|se|lui|ne|déjà|ensuite|après|puis|we|they|he|she)$/i;")

# ---------- 7. lines when the phone heard nothing ----------
for a, b in (("Perdona, se me ha ido la respuesta. ¿Me lo dices otra vez?", "Pardon, j'ai perdu le fil. Tu peux répéter ?"), ('"Te escucho. Cuando quieras."', '"Je t\'écoute. Quand tu veux."'), ("mic trouble and silence: «Te escucho»", "mic trouble and silence: «Je t'écoute»"),
             ('taken as «sí»"', 'taken as «oui»"'), ('vcTurn("sí")', 'vcTurn("oui")'), ("No pasa nada, me lo dices luego. ¿De qué quieres hablar hoy?", "Ce n'est pas grave, tu me le diras plus tard. De quoi veux-tu parler aujourd'hui ?"),
             ("Perdona, no te he oído. Dime «me llamo» y tu nombre, despacio.", "Pardon, je n'ai rien entendu. Dis « je m'appelle » et ton prénom, lentement."),
             ("Sigo sin oírte bien. Dilo otra vez en una frase, despacio, por favor.", "Je n'entends toujours pas bien. Redis-le dans une phrase, lentement, s'il te plaît."),
             ("Tu teléfono no me deja oírte bien. A tu teléfono le cuestan las palabras sueltas: dilo en una frase corta.", "Je t'entends mal. Ton téléphone a du mal avec les mots isolés : dis-le dans une phrase courte."),
             ("Perdona, no te he oído. ¿Puedes repetirlo?", "Pardon, je n'ai rien entendu. Tu peux répéter ?"), ("Perdona, no te he oído bien. ¿Puedes repetirlo?", "Pardon, je n'ai pas bien entendu. Tu peux répéter ?")): vc(a, b)

# ---------- 8. spoken commands ----------
vb("  const VC_CMD = [", "  const VC_NU =", r'''  const VC_CMD = [ // [what they say, command, most words it may have (4, or 6 for ending the call)]
    [/^(?:please\s+)?(?:end|finish|stop)\s+(?:the\s+)?call\b|^hang\s*up\b/i, "end"],
    [/^(?:(?:on )?(?:termine|arrête|coupe|finis|finit)|terminons|arrêtons|terminer|arrêter|couper) (?:l'appel|cet appel)|^raccroche/i, "end", 9],
    [/^(?:stop|wait|hold on|one moment)\W*$/i, "stop"],
    [/^(?:attends?|attendez|(?:juste )?une? (?:petite )?(?:minute|instant|seconde|moment)|arrête|deux (?:minutes|secondes))''' + PLS + r'''/i, "stop", 8],
    [/^(?:repeat(?: that)?|say (?:that|it) again|again|once more|what\?)\W*$/i, "repeat"],
    [/^(?:(?:pardon|désolée?|excuse-moi)[\s,.]+)?(?:répète(?:-le)?|redis(?:-le)?|encore(?: une fois)?|comment|pardon|(?:est-ce que )?(?:tu peux|tu pourrais|vous pouvez) (?:le |me )?(?:répéter|redire)|(?:peux|pourrais)-tu (?:le |me )?(?:répéter|redire))(?: (?:ça|la question|la phrase|encore une fois))?(?:[\s,]+(?:lentement|encore))?''' + PLS + r'''/i, "repeat", 12],
    [/\b(?:speak|talk|go)\s+(?:more\s+)?slow(?:er|ly)\b|^slower\b/i, "slower"],
    [/^(?:(?:est-ce que )?(?:tu peux|tu pourrais|peux-tu|pourrais-tu) )?(?:parler?|aller|va|dis-le)?\s*(?:(?:un peu|beaucoup) )?(?:plus (?:lentement|doucement|lent)|moins (?:vite|rapidement)|lentement|ralentis|ralentir)''' + PLS + r'''/i, "slower", 12],
    [/\b(?:speak|talk|go)\s+faster\b|^faster\b/i, "faster"],
    [/^(?:(?:est-ce que )?(?:tu peux|tu pourrais|peux-tu|pourrais-tu) )?(?:parler?|aller|va)?\s*(?:un peu )?plus (?:vite|rapidement)''' + PLS + r'''/i, "faster", 12],
  ];
''')
vl("  const VC_NU =", r"  const VC_NU = /^(?:(?:désolée?|pardon|sorry|excuse-moi|ah|oh|euh|non|mais|profe)[,.]?\s+)*(?:(?:je n'ai|j'ai) (?:toujours |encore )?(?:pas|rien) (?:tout |bien )?compris|je (?:ne |n')?(?:te |le |l')?(?:comprends?|capte) (?:toujours |encore )?(?:pas|rien)|(?:je n'ai|j'ai) pas (?:tout |bien )?compris|je (?:ne )?sais pas ce que (?:tu (?:dis|veux dire|demandes)|ça veut dire|c'est)|je suis perdue?|qu'est-ce que tu (?:veux dire|dis|as dit)|i (?:still )?(?:don'?t|do not) (?:understand|get it)(?: (?:that|you|the question))?|i'?m (?:lost|confused)|quoi|hein|what|huh)(?: (?:bien|ça|la question|la phrase|ce mot|ce que tu (?:dis|as dit|me dis|veux dire|demandes)))?\s*\??" + PLS + "/i;")
vc(r'VC_CMD.find(([re, k]) => re.test(low) && (k === "end" ? nW <= 6 : nW <= 4))', r'VC_CMD.find(([re, k, mx]) => re.test(low) && nW <= (mx || (k === "end" ? 6 : 4)))')

# ---------- 9. «I don't understand»: the ladder of help ----------
for a, b in (('"Te lo digo más fácil: " + q', '"Je te le dis plus simplement : " + q'), ('"» es «" + gl[1] + "». " + q : "Más fácil: " + q', '"», c\'est «" + gl[1] + "». " + q : "Plus simplement : " + q'),
             ('"En inglés: " + L', '"En anglais : " + L'), ("No pasa nada. Hablemos de otra cosa. ¿Te gusta más el café o el té?", "Ce n'est pas grave. Parlons d'autre chose. Tu préfères le café ou le thé ?")): vc(a, b)

# ---------- 10. names ----------
vl("  function vcNameLast(t) {", r'''  function vcNameLast(t) { const s = String(t || ""), re = /(?:mon (?:pré|pre)?nom|je m'appell?e|moi,? c'est|my name)/gi; let m, at = -1, k = 0; while ((m = re.exec(s))) { at = m.index; k++; } return k >= 2 ? s.slice(at) : s; }''')
vb("  function vcNameFrom(t) {", '    if (!n || STOP.test(n)) return "";', r'''  function vcNameFrom(t) { t = vcNameLast(String(t || "").replace(/’/g, "'"));
    /* v353: a greeting and «profe» in front don't hide the name */
    const s = String(t || "").trim().replace(/[.!?¡¿,;:«»"]/g, " ").replace(/\s+/g, " ").trim().replace(/^(?:(?:bonjour|salut|bonsoir|coucou|enchantée?|hi|hello|hey|ah|euh|alors)\s+)*(?:prof(?:e|esseure?)?\s+)?/i, "");
    const STOP = /^(sorry|pardon|désolée?|excuse|what|quoi|comment|pourquoi|euh|heu|hum|um|uh|mm+|ah|oh|okey|profe?|professeur|bonjour|salut|bonsoir|coucou|hello|hi|bien|très|yes|no|non|oui|ouais|si|merci|thanks|okay|ok|accord|voilà|le|la|les|un|une|je|tu|il|elle|on|moi|toi|me|my|mon|ma|nom|prénom|name|is|est|suis|appelle|pas|i|am|im|bon|ben|alors|que|qui|rien|et|en|de|du)$/i;
    const ADJ = /^(fatiguée?|bien|mal|heureux|heureuse|contente?|nerveux|nerveuse|stressée?|de|du|des|d|en|au|à|chez|dans|pas|très|un|une|le|la|né|née|prête?|perdue?|désolée?|occupée?|malade|étudiante?|prof|professeure?|nouveau|nouvelle|débutante?|ici|là|sûre?|mariée?|célibataire|retraitée?|triste|tired|good|fine|ok|happy|sad|from|a|an|the|not|very|so|here|ready|confused|lost|sorry|sure|done|back|busy|stuck|bored|hungry|late|okay|thinking|(?:franç|angl|portug|écoss|irland|holland|japon|sénégal|liban|camerou?n)(?:ais|aise)|(?:améric|mexic|afric|cub|roum)aine?|(?:canad|ital|ind|brésil|austral|colomb|péruv|austr|norvég|algér|tunis|égypt|haït)ien(?:ne)?|(?:chin|québéc|suéd|dan)oise?|espagnole?|allemande?|belge|suisse|russe|turque?|grec|grecque|marocaine?|panaméenn?e?|coréenn?e?|européenn?e?)$/i;
    // a plain French word written small («fatigué», «prête») is not a name; the phone writes names with a capital
    const plain = (w) => { try { return /^[a-zà-ÿœ]/.test(w) && ((typeof TG !== "undefined" && !!TG[w]) || /(?:ée?s?|eux|euse|ifs?|ives?|ante?s?)$/.test(w)); } catch (e) { return false; } };
    const W1 = "([A-Za-zÀ-ÖØ-öø-ÿŒœ]{2,20}(?:-[A-Za-zÀ-ÖØ-öø-ÿŒœ]{2,20})?)";
    let m = new RegExp("(?:^|\\s)(?:je m'appell?e|je me appelle|je m'appel|je mappelle|(?:^|et |bonjour |salut |non |oui |, )moi c'est|mon (?:pr[ée])?nom (?:c'est|est|et)|appelle[- ]moi|on m'appelle|my name is|my name's|i'?m called|call me)\\s+(?:(?:to|a|the|is|est|c'est)\\s+)?" + W1, "i").exec(s);
    vcNameFrom.weak = 0;
    // «je suis Anne» / «I'm Anne» only in a short answer or at the end, and not «je suis fatigué» / «I'm tired»
    if (!m && s.split(/\s+/).length <= 3) { const m2 = new RegExp("(?:^|\\s)(?:je suis|i am|i'?m)\\s+" + W1 + "$", "i").exec(s); if (m2 && !ADJ.test(m2[1]) && !STOP.test(m2[1]) && !plain(m2[1])) { m = m2; if (/^[a-zà-ÿœ]/.test(m2[1])) vcNameFrom.weak = 1; } }
    if (!m) { const m3 = new RegExp("(?:^|\\s)je suis\\s+" + W1 + "$", "i").exec(s); if (m3 && /^[A-ZÀ-ÖØ-ÞŒ]/.test(m3[1]) && !ADJ.test(m3[1]) && !STOP.test(m3[1])) m = m3; }
    vcNameFrom.sure = !!m && !vcNameFrom.weak; vcNameFrom.ex = !!m; let n = m && m[1];
    if (!n) { const w = s.split(/\s+/).filter(Boolean), z = w[w.length - 1]; if (z && new RegExp("^" + W1 + "$").test(z) && !STOP.test(z) && !ADJ.test(z) && !plain(z) && (w.length === 1 || (w.length === 2 && /^(ah|oh|euh|bon|ben|ok|c'est|moi|oui)$/i.test(w[0])))) n = z; }
''')
vc('return n.charAt(0).toUpperCase() + n.slice(1).toLowerCase();\n  }\n  // two spellings of one name', 'return n.toLowerCase().replace(/(^|-)(\\S)/g, (z, a, b) => a + b.toUpperCase());\n  }\n  // two spellings of one name')
vc(r'"(?:soy|llamo|es|am|is)\\s+([A-Za-zÁÉÍÓÚÑáéíóúñü¤§]{2,20})"', r'''"(?:suis|appelle|c'est|est|am|is)\\s+([A-Za-zÀ-ÿŒœ-]{2,30})"''')
vc("/^(peter|walter|oscar|", "/^(peter|walter|olivier|xavier|didier|roger|gauthier|javier|judith|ruth|[eé]lisabeth|[eé]dith|oscar|")
vc('const nm = TS.lname ? ", " + TS.lname : "";', 'const nm = TS.lname ? " " + TS.lname : "";')

# ---------- 11. words heard wrong ----------
vl("  const VC_KW =", '  const VC_KW = ["traduire", "traduisant", "traduction", "traductions", "phrases", "conjuguer", "conjugaison", "conjugaisons", "vocabulaire", "pratiquer", "répéter", "suivante", "subjonctif", "imparfait", "conditionnel", "grammaire"];')
B = re.sub(r'\n    if \(/\^\\s\*\(\?:pero\|pued.*?\n', lambda m: "\n" + r'''    if (/^\s*(?:est-ce que )?(?:tu peu[xt]?|peu[xt]?[ -]tu|vous pouvez|pouvez[ -]vous)\s+(?:le\s+)?r[ée]p[ée]t\S*[\s.!?]*$/i.test(String(t || ""))) return "tu peux répéter";''' + "\n", B, count=1)
vc(r"/\b(practicar|practicando|repasar|aprender)\s+((?:las?|los|el)\s+)?(", r"/\b(pratiquer|réviser|apprendre|travailler)\s+((?:les?|la)\s+)?(")
vl("  const VCK = (w) =>", '''  const VCK = (w) => { let x = String(w || "").toLowerCase().replace(/ç/g, "s").replace(/œ/g, "e").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z]/g, "");''')
vl('    x = x.replace(/ch/g, "C")', '''    x = x.replace(/ph/g, "f").replace(/ch/g, "C").replace(/gn/g, "n").replace(/qu/g, "k").replace(/gu(?=[ei])/g, "k").replace(/sc(?=[eiy])/g, "s").replace(/c(?=[eiy])/g, "s").replace(/g(?=[eiy])/g, "C").replace(/j/g, "C").replace(/h/g, "").replace(/([a-z])es?$/i, "$1_").replace(/(.)[dtspxz]+$/, "$1").replace(/(.)\\1+/g, "$1"); // final consonants are silent, unless an «e» follows''')
vl('    let o = ""; for (const c of x)', '''    let o = ""; for (const c of x) { const k = /[gkcqx]/.test(c) ? "K" : /[bp]/.test(c) ? "B" : /[fvw]/.test(c) ? "F" : /[dt]/.test(c) ? "D" : /[sz]/.test(c) ? "S" : /[mn]/.test(c) ? "N" : c === "r" ? "R" : c === "l" ? "L" : c === "C" ? "C" : ""; if (k) o += k; } return o; };''')
B = re.sub(r'!/\^\(este\|esta\|estos\|estas\|como\|.*?\)\$/\.test\(l\)', lambda m: "!/^(cette|avec|pour|mais|dans|parce|quel|quelle|quels|quelles|quand|comment|pourquoi|vous|nous|elle|elles|très|bien|aussi|maintenant|bonjour|tout|tous|toute|rien|plus|moins|être|avoir|fait|faire|peux|veux|sont|tes|chez|alors|aujourd|donc|aimes)$/.test(l)", B, count=1)
ASK = r"comment (?:est-ce qu['e] ?)?(?:on |tu |je |se )?di[ts]|comment dire|comment dit-on"
vc(r"/c[oó]mo se dice|c[oó]mo digo|how do (?:you|i) say|how to say|qu[eé] significa|what does/i.test(s0)", "/" + ASK + r"|how do (?:you|i) say|how to say|que (?:veut dire|signifie)|ça veut dire|what does/i.test(s0)")
vc("!/[áéíóúñ]/.test(w) && !vcTopW()", "!/[§áéíóúñ]/.test(w) && !vcTopW()")
vc("/^(me|te|se|le|lo|la|de|en|el|mi|tu|su|que|no|y|a|es|son)$/i", "/^(me|te|se|le|la|les|de|des|en|mon|ton|tu|son|que|ne|on|et|a|un|une|est|pas|pour|il)$/i")
B = re.sub(r's\.replace\(/\(\?:me llamo\|me amo\|mi nombre es\|.*?/gi, \(m, n\)', lambda m: r"s.replace(/(?:m'appell?e|moi,? c'est|mon (?:pré)?nom (?:c'est|est)|my name is|(?:^|\s)je suis|(?:^|\s)i'?m)\s+(?:(?:to|a|the|is|est)\s+)?([A-Za-zÀ-ÿŒœ-]{2,30})/gi, (m, n)", B, count=1)
vc("!/^(?:est|son|soy|era|fue|hay|ten|teng|qui|pued|hag|dig|voy|vas|van)/.test(l)", "!/^(?:suis|est|son|all|ven|vien|pren|fai|fer|voi|voy|vou|veu|pou|peu|sav|sai|dev|doi|ser|aur|ir)/.test(l)")
# a word of the lessons is never «rare», and one consonant is no evidence (moi, une, aime, on all sound «m/n» to this rule)
vc("rare = es && !vcTopW().has(l) &&", "rare = es && !(typeof TG !== \"undefined\" && TG[l]) && !vcTopW().has(l) &&")
B = re.sub(r"sus = !es \|\| \(/\^\[A-Z\]/\.test\(w\) && isEn\(w\)\) \|\| rare;", lambda m: "sus = !es || rare, cap = /^[A-ZÀ-ÖØ-ÞŒ]/.test(w); if (cap && !isEn(w)) return w;", B)
vc("(d === 1 && Math.max(k.length, pkk.length) >= 3))", "(d === 1 && !cap && Math.max(k.length, pkk.length) >= 3))")   # a name stays a name
vc("const k = VCK(w); if (!k) return w; let hit = null;", "const k = VCK(w); if (k.length < (cap ? 3 : 2)) return w; let hit = null;")
vc('l.replace(/(os|as|es|o|a|s)$/, "") === rep.replace(/(os|as|es|o|a|s)$/, "")', 'l.replace(/(es|e|s|x)$/, "") === rep.replace(/(es|e|s|x)$/, "")')

# ---------- 12. leaving ----------
vc("|(?:terminar|terminamos|termina|termine|terminemos|acabar|acaba|acabemos|colgar|cuelga|cortar|corta|finalizar|finaliza|salir de|dejar) (?:la |esta |nuestra )?llamada|", "|(?:terminer|termine|terminons|arrêter|arrête|arrêtons|finir|finis|finissons|couper|coupe|quitter|quitte) (?:l'|cet |notre )appel|")
vc("|quiero (?:colgar|salir|terminar)(?:$|\\\\s))", ")")
_bye = r"au revoir|adieu|à (?:plus(?: tard)?|bientôt|demain|la prochaine|tout à l'heure|toute)|bonne (?:journée|soirée|nuit|fin de semaine)|bon week-end|ciao|tchao|(?:je dois|il faut que je|je veux|je voudrais|j'aimerais) (?:y aller|partir|parte|te laisser|te laisse|raccrocher|raccroche|arrêter|arrête|quitter)|il faut que j'y aille|je m'en vais|j'y vais|je te laisse|on arrête là|on s'arrête là|c'est (?:tout|fini)(?: pour aujourd'hui)?"
vl("  const VC_BYE =", r"  const VC_BYE = /^(?:(?:ok(?:ay)?|d'accord|bon|ben|bien|alors|donc|well|so|merci(?: beaucoup| bien)?|désolée?|thank you|thanks|non|profe),?\s+)*(?:(?:good ?)?bye(?: bye)?|goodbye|" + _bye + r"|i (?:have|need|got|gotta|must|want) to go(?: now)?|i(?:'m| am) (?:going|leaving)(?: now)?|i have to leave(?: now)?|that'?s (?:all|it) for today)(?:,?\s+(?:now|maintenant|profe|merci(?: beaucoup)?|salut|et|thank you|thanks|for today|pour aujourd'hui|see you|" + _bye + r"))*\s*[.!]*$/i;")
B = re.sub(r'if \(/c\[oó\]mo se dice\|how \(do\|would\|can\) .*?\|se dice/\.test\(s\)\) return false;', lambda m: "if (/" + ASK + r"|how (do|would|can) (you|i) say|que (?:veut dire|signifie)|ça veut dire|what does .* mean|tradui|translate|en français|in french|en anglais|in english/.test(s)) return false;", B, count=1)
vc("const s = String(t || \"\").trim().toLowerCase().replace(/[¿?¡!.,]/g, \" \")", "const s = String(t || \"\").trim().toLowerCase().replace(/’/g, \"'\").replace(/[¿?¡!.,]/g, \" \")")

# ---------- 13. what kind of turn is it? ----------
vl("  const AW_SMALL =", '  const AW_SMALL = new Set("a à au aux le la les l un une des de du d en dans sur avec par pour et ou ne n pas me te se nous vous mon ma mes ton ta tes son sa ses ce cet cette ces est es ai as ont tres plus y il elle on je tu que qui cest jai nai nest dun dune jy lai ca".split(" "));')
vl("  const AW_REQ =", r"  const AW_REQ = /(?:^|\s)(?:je veux|je voudrais|j'aimerais|je préfère|je préférerais|on peut|on pourrait|est-ce qu'on peut|on va|tu peux|tu pourrais|peux-tu|pourrais-tu|j'ai besoin (?:de|d')|let'?s|i want(?: to)?|i'?d like to|can you|can we)\s+(?:\S+\s+){0,3}?(?:pratiqu|appren|révis|enseign|m'expliqu|expliqu|compren|tradui|conjugu|travailler (?:sur|mon|ma|mes)|parler (?:de|du|des|d')|changer de sujet|learn|teach|explain|practi[cs]e|review|translat|understand)|(?:^|\s)(?:apprends-moi|explique(?:-moi|-le)?|teach me|explain)" + NOT + r"|^\W*(?:donne-moi|give me|je veux|encore|another)\s+(?:une? autre|encore une?|une?|another)?\s*(?:nouvelle |nouvel )?(?:phrase|question|exercice|série|sentence|one)" + NOT + "/i;")
vl("  const AW_MOVE =", r"  const AW_MOVE = /^\W*(?:(?:non|d'accord|ok|okay|bon|bien sûr|parfait)[,.]?\s+)?(?:(?:je veux|je voudrais|on peut|on va|je préfère)\s+(?:continuer|avancer|passer à la suite)|on continue|continuons|continue|on passe à (?:la suite|autre chose)|la suite|(?:question |phrase )?suivante?|on avance|next|let'?s (?:move on|continue|go on)|move on)(?:[\s,]+(?:profe|s'il te pla[iî]t|please|maintenant|alors))*\W*$/i;")
vl("  const AW_PROT =", r"  const AW_PROT = /^\W*(?:non[,.!]?\s+non(?:[,.!]?\s+non)*|arrête(?:[,.!]?\s+profe)?|attends(?:[,.!]?\s+profe)?|(?:mais\s+|non[,.]?\s+)?(?:ce n'est|ce n'était|c'est|c'était)\s+pas\s+(?:ce que\s+(?:j'ai dit|je voulais dire|je veux)|ça)|(?:je n'ai|j'ai)\s+pas\s+dit\s+ça|that'?s\s+not\s+what\s+i\s+(?:said|meant)|non\s+profe|stop)" + NOT + "/i;")
vc(r'!/no\W+no/.test(low)', r'!/non?\W+non?/.test(low)')
_fr = [l for l in B.split("\n") if l.startswith("  const AW_FRUS =")]
if not _fr: _vm.append("AW_FRUS")
else: vl("  const AW_FRUS =", r"  const AW_FRUS = /tu (?:ne )?me comprends pas|tu (?:ne )?m'écoutes pas|tu (?:ne )?comprends (?:rien|pas)|c'est (?:trop |très |vraiment )?(?:frustrant|énervant|agaçant|pénible)|(?:ça|tu) m'énerves?|you(?:'re| are) not listening|you don'?t understand me|(?:this|that|it) is (?:so )?(?:frustrating|annoying)/i;")
vc(r"/(?:^|\s)(?:podemos|vamos a|quiero|prefiero)\s+(?:seguir|continuar|avanzar|empezar|practicar(?:\s+(?:ya|ahora))?)\W*$/", r"/(?:^|\s)(?:on peut|on va|je veux|je voudrais|je préfère)\s+(?:continuer|avancer|commencer|pratiquer(?:\s+maintenant)?)\W*$/")
vc(r"/^\W*(?:hablemos|cambiemos de tema|otro tema|let'?s talk about|change the (?:topic|subject)|quiero hablar de|podemos hablar de)(?![a-záéíóúñ§])/i", r"/^\W*(?:parlons|changeons de sujet|on change de sujet|un autre sujet|let'?s talk about|change the (?:topic|subject)|je (?:veux|voudrais) parler (?:de|du|des|d')|on (?:peut|pourrait) parler (?:de|du|des|d'))/i")
vc(r"/(?:^|\s)(?:repite|rep[ií]telo|puedes repetir|otra vez|m[aá]s despacio|again|repeat)(?![a-záéíóúñ§])/i", r"/(?:^|\s)(?:répète|répéter|redis|encore une fois|plus lentement|moins vite|again|repeat)" + NOT + "/i")
vc(r"/^\W*(?:ah\s+)?no\s+(?:lo\s+|te\s+)?(?:comprendo|entiendo|entend[ií]|comprend[ií])(?![a-záéíóúñ§])/i", r"/^\W*(?:ah\s+|mais\s+)?(?:je (?:ne )?(?:te )?comprends pas|(?:je n'ai|j'ai) pas compris)/i")
vc(r"/^(?:qu[eé]|c[oó]mo|por qu[eé]|d[oó]nde|cu[aá]ndo|qui[eé]n|cu[aá]l|cu[aá]nto|what|why|how|where|when|who)\s/i", r"/^(?:(?:que|quoi|comment|pourquoi|où|qui|quel(?:le)?s?|combien|est-ce|what|why|how|where|when|who)\s|qu'est-ce|est-ce qu|quand est-ce)/i")
vl("  const VC_FILL =", "  const VC_FILL = /^(oui|ben|bah|euh|heu|hum|mm+|ah|oh|bon|alors|donc|voila|enfin|genre|ok|okay|uh|um|quoi|hein)$/;")
vc('if (W === R) return "only accents, capitals or punctuation (they can\'t be heard)";', '''if (W === R) return "only accents, capitals or punctuation (they can't be heard)";
    try { const sd = (x) => String(window.__frSounds(String(x || ""))).replace(/\\s+/g, ""), a = sd(it.wrong || it.from), b = sd(it.right || it.to); if (a && a === b) return "it sounds the same («" + (it.right || it.to) + "»): the spelling is the phone's"; } catch (e) {}''')
vc(r"/practic|traduc|conjug|repas|translat|practi[cs]e/i.test(s)", r"/pratiqu|tradui|traduc|conjug|révis|translat|practi[cs]e/i.test(s)")
vc(r"/practic|aprend|ense[ñn]|repas|conjug|traduc|learn|teach|practi[cs]e|translat|comprend|entend|explic/i.test(s)", r"/pratiqu|appren|enseign|révis|conjug|tradui|traduc|travaill|learn|teach|practi[cs]e|translat|compren|expliqu/i.test(s)")
vl("  const VC_PNAME_Q =", r"  const VC_PNAME_Q = /(comment (?:est-ce que )?(?:tu t'appelles|vous vous appelez)|comment t'appelles-tu|tu t'appelles comment|quel est (?:ton|votre) (?:pré)?nom|c'est quoi ton (?:pré)?nom|et ton (?:pré)?nom|what'?s your name|your name\??$|^et (?:toi|vous)\W*$|^and you\W*$)/i;")
_yes = r"oui|ouais|yes|yeah|yep|c'est (?:bien )?(?:ça|exact|correct|juste)|exact(?:ement)?|correct|voilà|tout à fait|bien sûr|that'?s right|right"
vc(r"/^\W*(s[ií]|yes|yeah|yep|correcto|eso es|exacto|claro|as[ií] es|that'?s right|right)(?![a-záéíóúñ§])[\s,.!¡]*/i", r"/^\W*(?:(?:" + _yes + r")(?![a-záéíóúñ§])[\s,.!¡]*)+/i")
vc(r"/^(?:s[ií],?\s*)?(?:me llamo|mi nombre es|soy|my name is)\s+\S+[\s,.!]*/i", r"/^(?:oui,?\s*)?(?:(?:moi,?\s*)?je m'appelle|moi,?\s*c'est|mon (?:pré)?nom (?:c'est|est)|je suis|my name is)\s+\S+[\s,.!]*/i")
vc(r"/^(s[ií]|yes|yeah|yep|correcto|eso es|exacto|claro|as[ií] es|that'?s right|right)(?![a-záéíóúñ§])/i.test(low)", r"/^(" + _yes + r")(?![a-záéíóúñ§])/i.test(low)")
vc(r"/(^|\s)no(?![a-záéíóúñ§])/.test(low) && /(^|\s)(s[ií]|claro|exacto|correcto|yes)(?![a-záéíóúñ§])/.test(low)", r"/(^|\s)(?:non?|pas)(?![a-záéíóúñ§])/.test(low) && /(^|\s)(oui|exact|correct|yes)(?![a-záéíóúñ§])/.test(low)")
vc(r"/\b(repite|rep[ií]telo|repeat|say it|dilo|ahora t[uú]|tu turno|your turn|di:)/i", r"/(répète|redis|repeat|say it|dis-le|à toi|ton tour|your turn|dis ?:)/i")
B = re.sub(r"!/\^\\s\*\(s\[ií\]\|no\|ya\|yo\|ok\|bien\|.*?\)\\s\*\$/i\.test\(text\)", lambda m: r"!/^\s*(oui|non|no|si|ok|yes|bon|un|une|six|dix|vin|thé|riz|mer|rue|bus|ici|là|moi|toi|lui|ça|qui|où|et|ou|va|vas|vu|bu|lu|su|dû|eu|été|né|nez|pas|peu|bof|ah|non|sûr|roi|mai|jus|sel|eau|pan|sud|est)\s*$/i.test(text)", B, count=1)
vl("  const VC_YES =", r"  const VC_YES = /^(?:" + _yes + r"|ok(?:ay)?|d'accord|parfait|absolument|évidemment|c'est ce que j'ai dit|j'ai dit ça)" + NOT + "/i;")
vl("  const VC_NOPE =", r"  const VC_NOPE = /^(?:non+|no|nope|pas du tout|(?:ce n'est|c'est) pas (?:ça|ce que j'ai dit)|(?:je n'ai|j'ai) pas dit ça|incorrect|wrong|that'?s not (?:it|right))" + NOT + "/i;")
vc(r"/(c[oó]mo se dice|c[oó]mo digo|how do (you|i) sa|how to say)/i.test(t)", "/" + ASK + r"|how do (you|i) sa|how to say/i.test(t)")
vc(r"/(?:quiero|prefiero|queremos|vamos a|podemos|me gustar[ií]a|let'?s|i want to)\s+(?:\S+\s+){0,2}(?:practicar|traducir|traduciendo|repasar|conjugar|practice|translate)/i", r"/(?:je veux|je voudrais|je préfère|j'aimerais|on peut|on va|let'?s|i want to)\s+(?:\S+\s+){0,2}(?:pratiquer|traduire|réviser|conjuguer|practice|translate)/i")
vc("String(t).toLowerCase().match(/[a-záéíóúüñ§']{2,}/g) || [];", "(String(t).toLowerCase().match(/[a-záéíóúüñ§]{2,}/g) || []).filter((w) => !/^(?:qu|jusqu|lorsqu|puisqu|quelqu|aujourd|hui)$/.test(w));")
_frw = r"/(?:^|[\s'])(?:le|la|les|des|du|de|un|une|et|est|je|tu|il|elle|nous|vous|pas|ne|mon|ma|mes|pour|avec|dans|oui|non|que|qui|sur)(?=$|[\s,.!?'])/i"
vc(r"!/\b(el|la|los|las|de|que|en|es|y|un|una|mi|yo|no|se|me|te|lo|por|para|con|qu[eé])\b/i.test(t)", "!" + _frw + ".test(t)")
vc(r"!/\b(el|la|los|las|de|que|en|es|y|un|una|mi|yo)\b/i.test(shown)", "!" + _frw + ".test(shown)")
vc(r"!/c[oó]mo se dice|qu[eé] (?:significa|quiere decir)|what does|how do you say|en ingl[eé]s|in english|in french|en espa[ñn]ol/i.test(t)", "!/" + ASK + r"|que (?:veut dire|signifie)|ça veut dire|what does|how do you say|en anglais|in english|in french|en français/i.test(t)")

vc("gb = (gb || []).filter((w) => String(w).length > 3);", "gb = (gb || []).filter((w) => String(w).length > 3 && !/^(?:aujourd'hui|quelqu'une?|quelques-uns|d'accord|presqu'île)$/i.test(w));")
# ---------- 14. what Profe says about what he heard ----------
_ench = '(fem ? "Enchantée" : "Enchanté") + " de faire ta connaissance.'
for a, b in (("No te he entendido bien. ¿Puedes repetirlo despacio?", "Je n'ai pas bien compris. Tu peux répéter lentement ?"), ("No te he entendido bien. Dilo otra vez, despacio.", "Je n'ai toujours pas compris. Redis-le lentement, s'il te plaît."),
             ('"No estoy seguro de haberte entendido. ¿Dijiste: «" + shown + "»?"', '"J\'ai peut-être mal entendu. Tu as dit : «" + shown + "» ?"'), ('"No estoy seguro de haberte entendido. ¿Dijiste:"', '"J\'ai peut-être mal entendu. Tu as dit :"'), ('"«" + shown + "»?", !en', '"«" + shown + "» ?", !en'),
             ('"¿Sigo?"', '"Je continue ?"'), ("«¿Sigo?»", "«Je continue ?»"),
             (r"/^\W*(?:s[ií]+|sigue|sigamos|contin[uú]a|dale|vale|claro|ok(?:ay)?|yes|go on|m[aá]s|por favor)(?![a-záéíóúñ§])/i", r"/^\W*(?:oui|ouais|continue|continuons|vas-y|d'accord|bien sûr|ok(?:ay)?|yes|go on|encore|la suite|s'il te pla[iî]t)(?![a-záéíóúñ§])/i"), (r"!/(?:^|\s)no(?![a-záéíóúñ§])/.test(low)", r"!/(?:^|\s)(?:non?|pas)(?![a-záéíóúñ§])/.test(low)"),
             ('"Vale. Sigamos."', '"D\'accord. On continue."'), ("no me corrijas|deja de corregir|sin correcciones|stop correcting|don'?t correct|no (?:quiero|necesito) correcciones", "ne me corrige (?:pas|plus)|arrête de (?:me )?corriger|sans corrections?|stop correcting|don'?t correct|je (?:ne )?veux pas de corrections?"),
             ("Vale. Dilo otra vez, despacio, por favor.", "D'accord. Redis-le lentement, s'il te plaît."), (r"/^(?:no[,.]?\s+)?(?:dije|quise decir|quer[ií]a decir|i said|i meant)\s+(.{3,})/i", r"/^(?:non?[,.]?\s+)?(?:j'ai dit|je voulais dire|je veux dire|i said|i meant)\s+(.{3,})/i"),
             (r"/(repet|repit|otra vez|no (te )?(entend|o[ií]))/i", r"/(répé|répè|redi[st]|encore une fois|pas (?:bien )?(?:compris|entendu)|comprends pas|repeat|again)/i"),
             ('"¿Te llamas " + VC.nameGuess + "? Di «sí» o «no»."', '"Tu t\'appelles " + VC.nameGuess + " ? Dis « oui » ou « non »."'),
             ('"Yo me llamo " + pn + ". ¿De qué quieres hablar hoy?"', '"Moi, c\'est " + pn + ". De quoi veux-tu parler aujourd\'hui ?"'), ('"! Yo me llamo " + pn + "."', '" ! Moi, c\'est " + pn + "."'),
             ('+ "! " + (fem6 ? "Encantada" : "Encantado") + " de conocerte."', '+ " ! " + (fem6 ? "Enchantée" : "Enchanté") + " de faire ta connaissance."'), ('+ "! " + (fem4 ? "Encantada" : "Encantado") + " de conocerte."', '+ " ! " + (fem4 ? "Enchantée" : "Enchanté") + " de faire ta connaissance."'),
             ('+ "! ¡Mucho gusto! " + (fem ? "Encantada" : "Encantado") + " de conocerte.', '+ " ! " + ' + _ench), ('+ "! " + (fem ? "Encantada" : "Encantado") + " de conocerte.', '+ " ! " + ' + _ench),
             ('"¡Mucho gusto, " + TS.lname + "! ¿De qué quieres hablar hoy?"', '"Merci, " + TS.lname + " ! De quoi veux-tu parler aujourd\'hui ?"'), ('[["¡Mucho gusto, " + nm3 + "!", true]]', '[["Merci, " + nm3 + " !", true]]'), ('"¡Mucho gusto, "', '"Merci, "'), ('"¡Ah, "', '"Ah, "'),
             ('"Perdona. ¿Te llamas " + better + "?"', '"Pardon. Tu t\'appelles " + better + " ?"'), ('"Perdona. ¿Te llamas " + nm5 + "?"', '"Pardon. Tu t\'appelles " + nm5 + " ?"'), ("«¿Te llamas \" + better + \"?»", "«Tu t'appelles \" + better + \" ?»"),
             ("Perdona. ¿Cómo te llamas? Dime «me llamo…» y tu nombre.", "Pardon. Comment t'appelles-tu ? Dis « je m'appelle… » et ton prénom."), ("Say «me llamo» and your name.", "Say « je m'appelle » and your name."),
             ("¡Perdona! ¿Cómo te llamas? Dime «me llamo…» y tu nombre.", "Oh, pardon ! Comment t'appelles-tu ? Dis « je m'appelle… » et ton prénom."), ("!/no me llamo/i.test(low)", "!/m'appelle pas/i.test(low)"),
             (r"/(?:me llamo|mi nombre|my (?:real )?name|(?:^|\s)soy\s)/i.test(low)", r"/(?:m'appelle|mon (?:vrai )?(?:pré)?nom|moi,? c'est|my (?:real )?name|(?:^|\s)je suis\s)/i.test(low)"), ("/llamas/i", "/appelles/i"),
             ('"Sí, " + TS.lname + ", ya lo tengo. Sigamos."', '"Oui, " + TS.lname + ", c\'est noté. On continue."'), ('"¡Perdona, " + nm5 + "! Ya lo tengo."', '"Pardon, " + nm5 + " ! C\'est noté."'),
             (r"/(^|\s)(soy|me llamo|mi nombre|my name|i'?m|i am)(\s|$)/i.test(low)", r"/(^|\s)(je suis|je m'appelle|moi c'est|mon (?:pré)?nom|my name|i'?m|i am)(\s|$)/i.test(low)"),
             ('"¿Te llamas " + nm4 + "?"', '"Tu t\'appelles " + nm4 + " ?"'), ('"¿Te llamas " + nm2 + "?"', '"Tu t\'appelles " + nm2 + " ?"'), ('"Soy " + pName() + ", tu profesor de español. ¿Cómo te llamas?"', '"Je suis " + pName() + ". On va parler français ensemble. Comment t\'appelles-tu ?"'),
             ("Si no lo he oído bien, dime «me llamo…» y lo cambio.", "Si j'ai mal entendu, dis « je m'appelle… » et je corrige."), ("¿De qué quieres hablar hoy? Puede ser de tu día, de tus planes o de lo que estás estudiando.", "De quoi veux-tu parler aujourd'hui ? De ta journée, de tes projets ou de ce que tu étudies ?"),
             (r"/^(hola|hello|hi|hey|buenas|buenos|qu[eé] tal|ol[aá])\b/i", r"/^(bonjour|salut|bonsoir|coucou|hello|hi|hey|ça va)(?![a-zà-ÿœ])/i"), ("¡Hola! ¿Y cómo te llamas?", "Bonjour ! Et toi, comment t'appelles-tu ?"),
             (r"/^(me llamo|mi nombre es|my name is|soy|i'?m)[\s.!?]*$/i", r"/^((?:moi,? )?je m'appelle|moi,? c'est|mon (?:pré)?nom (?:c'est|est)|my name is|je suis|i'?m)[\s.!?]*$/i"), ("¿Cómo? Dime solo tu nombre.", "Pardon ? Dis seulement ton prénom."),
             ("Perdona, no te he oído bien. ¿Cómo te llamas?", "Pardon, je n'ai pas bien entendu. Comment t'appelles-tu ?"), ("You can say: «Me llamo…»", "You can say: « Je m'appelle… »"), ('"¡Hasta luego!"', '"À bientôt !"'),
             ('"Vale, perdona. " + (VC.goal ? "¿Seguimos con lo que me pediste, o prefieres otra cosa?" : "¿Qué prefieres hacer ahora?")', '"D\'accord, pardon. " + (VC.goal ? "On continue ce que tu m\'as demandé, ou tu préfères autre chose ?" : "Qu\'est-ce que tu préfères faire maintenant ?")'),
             ('"Vale, más despacio."', '"D\'accord, plus lentement."'), ('"Vale, más rápido."', '"D\'accord, un peu plus vite."'),
             # drill lines: exercises don't run inside a French call yet, but no Spanish line may stay behind
             ('"Vale, seguimos. " + qd', '"D\'accord, on continue. " + qd'), ('"¡Bien! Entonces: " + qd', '"Bien ! Alors : " + qd'), ('"Mira, la respuesta es «" + an + "». Ahora dilo tú."', '"Regarde, la réponse est «" + an + "». À toi, dis-le."'), ('"quiero practicar traduciendo oraciones"', '"je veux pratiquer en traduisant des phrases"'),
             (r"/sigue|seguimos|contin/i.test(low)", "/on continue|contin/i.test(low)"),
             (r"/^\W*(?:s[ií]|vale|ok(?:ay)?|claro|bueno|perfecto|ya|entiendo|comprendo|entendido|de acuerdo)(?![a-záéíóúñ§])/i", r"/^\W*(?:oui|ok(?:ay)?|d'accord|bon|parfait|je comprends|compris)(?![a-záéíóúñ§])/i"),
             (r"/repet|rep[ií]t|otra vez|again|repeat/i", "/répé|répè|redis|encore|again|repeat/i"), (r"/traduc|translat|ingl[eé]s\s+(?:a|al)\s+espa|english\s+(?:a|to)\s+(?:espa|french)/i", r"/tradui|traduc|translat|english\s+to\s+french/i")): vc(a, b)

# ---------- 15. the learner's wishes: language, corrections, a hard moment ----------
vc("eres (?:el|la|un|una|mi)|haz de|", "tu es (?:le|la|un|une|mon|ma)|joue le rôle|")
vc("no me corrijas|corr[ií]geme|only (?:in )?french|solo (?:en )?espa[nñ]ol|", "ne me corrige pas|corrige-moi|only (?:in )?french|(?:seulement|uniquement|que) en français|parle-moi en (?:français|anglais)|")
vc("/speak slow|habla despacio|more slowly/i", "/speak slow|parle lentement|plus lentement|more slowly/i")
vc("/only (?:in )?french|solo (?:en )?espa/i", "/only (?:in )?french|(?:seulement|uniquement|que) en français/i")
vc(r"/\b(in english|en ingl[eé]s|explain (it|that|this)?\s*(to me )?in english|what does .{1,40} mean|qu[eé] significa)\b/i", r"/(in english|en anglais|what does .{1,40} mean|que (?:veut dire|signifie)|qu'est-ce que .{1,40}veut dire|ça veut dire quoi)/i")
vc(r"/\b(no entiendo|i don'?t understand)\b/i", r"/(je (?:ne )?comprends pas|pas compris|i don'?t understand)/i")
vc(r"/^(s[ií]|yes|yeah|ok(?:ay)?|vale|claro|dale|sure|por qu[eé] no|bueno)(?![a-záéíóúñ§])/i", r"/^(oui|ouais|yes|yeah|ok(?:ay)?|d'accord|bien sûr|sure|pourquoi pas|si tu veux)(?![a-záéíóúñ§])/i")
vc('"¡Perfecto! Seguimos en español."', '"Parfait ! On continue en français."')
vc(r"/^(?:e+h*|e+m+|m+|mmm+|este+|pues+|bueno+)\W+(?:e+h*\W+|e+m+\W+|pues\W+)*/i", r"/^(?:e+u+h*|h+[eu]+u*m*|m+|ben+|bah+|bon|alors)\W+(?:e+u+h*\W+|h+[eu]+u*m*\W+|ben\W+|alors\W+)*/i")
vc(r"!/^(s[ií]|no)\W*$/i.test(low)", r"!/^(oui|non)\W*$/i.test(low)")
vc("/no me corrijas|deja de corregirme|sin correcciones|stop correcting|don'?t correct me|no corrections/", "/ne me corrige (?:pas|plus)|arrête de (?:me )?corriger|sans corrections?|stop correcting|don'?t correct me|no corrections/")
B = re.sub(r"const less = !off && /.*?/\.test\(lw\);", lambda m: r"const less = !off && /you (keep|always)\s*correct|tu (?:me )?corriges? (?:tout le temps|toujours|trop)|too many corrections|trop de corrections|(it'?s|that'?s) (so )?annoying|c'est (?:trop |très |vraiment )?(?:énervant|agaçant|pénible|frustrant)|i (just|only) want to (talk|chat|speak)|je veux (?:juste|seulement) (?:parler|discuter|bavarder)|corrige-moi moins|correct me less|less correct/.test(lw);", B, count=1)
B = re.sub(r"const on = !off && !less && /.*?/\.test\(lw\);", lambda m: r"const on = !off && !less && /(?:tu peux|tu pourrais|peux-tu|pourrais-tu) (?:me )?corriger|corrige-moi|corrige (?:mes|toutes mes) (?:fautes|erreurs)|je veux que tu me corriges|correct (me|my)|fix my (grammar|mistakes|french)/.test(lw);", B, count=1)
for a, b in (("De acuerdo, sin correcciones. Lo que vea lo repasamos al final.", "D'accord, sans corrections. On regardera tout ça à la fin."), ("Entiendo. Vamos a conversar con más libertad: solo te corregiré lo importante, y lo demás lo vemos al final.", "Je comprends. On va parler plus librement : je corrige seulement l'important, et on verra le reste à la fin."),
             ("¡Claro! A partir de ahora te corrijo cada error, uno por uno.", "Bien sûr ! À partir de maintenant, je corrige chaque erreur, une par une."),
             ('VC.lastPro = "To chat freely I need Profe\'s AI. Turn it on in Profe\'s settings. Meanwhile I can open your lesson, play audio or start a practice.";', 'VC.lastPro = "Pour parler librement, il me faut l\'intelligence artificielle de Profe. Elle est dans les réglages de Profe.";'), ("Para conversar necesito la inteligencia artificial de Profe.", "Pour parler librement, il me faut l'intelligence artificielle de Profe."), ("¿Volvemos al español?", "On revient au français ?"), ("Just say «sí».", "Just say « oui »."),
             ("¿Seguimos? Toca el micrófono cuando quieras.", "On continue ? Touche le micro quand tu veux."), ('"Tus correcciones: "', '"Tes corrections : "'), ('"dijiste «" + f.w + "», se dice «" + f.r + "»"', '"tu as dit «" + f.w + "», on dit «" + f.r + "»"')): vc(a, b)
B = re.sub(r"if \(/\(se \|ha \|han \)\?\(muri\[oó\].*?/\.test\(lw\)\) \{", lambda m: r"if (/(?:est|sont) mort(?:e|s|es)?(?! de (?:rire|faim|soif|fatigue|froid|peur|honte))|vien(?:t|nent) de mourir|(?:est|sont) décédé|décès|enterrement|funérailles|obsèques|(?:je suis|je me sens) (?:très |si |tellement |un peu |vraiment )?(?:triste|seule?(?:$|[\s.,!]*$)|déprimée?|dépressi)|dépression|le moral à zéro|cancer|je divorce|on divorce|divorcé|on s'est séparés|nous nous sommes séparés|m'a quittée?|j'ai perdu (?:mon travail|mon emploi|mon boulot|le bébé|mon père|ma mère|mon mari|ma femme|mon frère|ma sœur|mon chien|mon chat)|licencié|(?:un|d'un|l') ?accident|est (?:très |gravement )?malade|anxiété|passed away|\bdied\b|i'?m (so |very )?(sad|depressed)/.test(lw)) {", B, count=1)

# ---------- 16. greetings ----------
_q = "De quoi veux-tu parler aujourd'hui ?"
vl("    const back = [", '''    const back = ["Quel plaisir de te revoir !", "Ça me fait plaisir de te revoir !", "Je suis content" + (fem ? "e" : "") + " de te retrouver !"][Math.floor(Math.random() * 3)];''')
vc('const prof = (fem ? "profesora" : "profesor");', 'const prof = (fem ? "ta prof" : "ton prof") + " de français";')
vb("    const G_NEW = [", "    try { tsave(); } catch (e) {}\n    if (!TS.vc_intro)", '''    const G_NEW = [
      { k: 1, g: [["Bonjour ! Je suis " + P + ", " + prof + ". Je suis ravi" + (fem ? "e" : "") + " de te rencontrer !", true], ["Comment t'appelles-tu ?", true]] },
      { k: 2, g: [[sal + " ! Je suis " + P + ", " + prof + ". Enchanté" + (fem ? "e" : "") + ".", true], ["Et toi, comment t'appelles-tu ?", true]] },
      { k: 3, lv: 2, g: [["Bonjour, bonjour ! Ici " + P + ", " + prof + "… et de café, si besoin.", true], ["Comment t'appelles-tu ?", true]] },
      { k: 4, lv: 2, g: [["Bonjour ! Je suis " + P + ", " + prof + ". Je promets de ne pas faire d'interrogation surprise… enfin, presque jamais.", true], ["Comment t'appelles-tu ?", true]] },
      { k: 5, lv: 3, g: [[sal + " ! Je suis " + P + ", " + prof + ". Le café est prêt, et j'ai très envie de discuter.", true], ["Pour commencer, comment t'appelles-tu ?", true]] }];
    const G_BACK = [
      { k: 1, g: [["Bonjour" + nm + " ! " + back, true], ["DEQUOI", true]] },
      { k: 2, g: [[sal + nm + " ! Comment vas-tu ?", true]] },
      { k: 3, lv: 2, g: [["Tiens, regardez qui est là ! Bonjour" + nm + ".", true], ["Quoi de neuf ?", true]] },
      { k: 4, lv: 2, g: [["Bonjour" + nm + " ! Tu arrives juste à temps : le café est encore chaud.", true], ["De quoi parle-t-on aujourd'hui ?", true]] },
      { k: 5, lv: 2, g: [["Te revoilà" + (nm ? "," + nm : "") + " ! Je pensais déjà que tu pratiquais avec un autre prof.", true], ["Comment s'est passée ta journée ?", true]] },
      { k: 6, lv: 3, g: [["Bonjour" + nm + " ! Tu m'as manqué. Enfin… un tout petit peu.", true], ["Qu'est-ce que tu as fait depuis la dernière fois ?", true]] },
      { k: 7, lv: 3, g: [["Bonjour" + nm + " ! Je suis de très bonne humeur aujourd'hui, alors on va en profiter.", true], ["De quoi veux-tu parler ?", true]] }];
    if (hr >= 21 || hr < 5) G_BACK.push({ k: 8, lv: 2, g: [[sal + nm + " ! Tu as encore de l'énergie pour un peu de français à cette heure-ci ?", true]] });
    let greet = VC.askName ? (en ? [["Hi! I'm " + P + ", your French tutor. I'm so happy to meet you!", false], ["Comment t'appelles-tu ?", true], ["What's your name?", false]] : pick(G_NEW, "vc_grN"))
      : TS.vc_intro ? (en ? [["Hi" + nm + "! Great to see you again.", false], ["DEQUOI", true]] : pick(G_BACK, "vc_grB"))
      : (en ? [["Hi" + nm + "! I'm " + P + ", your French tutor.", false], ["DEQUOI", true]] : [["Bonjour" + nm + " ! Je suis " + P + ", " + prof + ". Je suis ravi" + (fem ? "e" : "") + " de te rencontrer !", true], ["DEQUOI", true]]);
'''.replace("DEQUOI", _q))
vc('"¡Hola" + nm + "! Seguimos donde lo dejamos."', '"Bonjour" + nm + " ! On reprend là où on s\'était arrêtés."')
vc("¿De qué quieres hablar hoy?", _q)

# ---------- 17. thinking out loud ----------
FILLS = {"q": (["Bonne question…", "Hmm, bonne question.", "Voyons…", "Laisse-moi réfléchir…", "Alors…", "Euh, voyons…", "Ah, bonne question !"],
               ["Oh, bonne question. Voyons…", "Question intéressante… laisse-moi réfléchir.", "Hmm, comment te dire ça…", "Alors, par où commencer…", "Ça, c'est une bonne question !", "Hmm, laisse-moi réfléchir un instant…", "Quelle question… voyons…"]),
         "ex": (["Alors…", "D'accord, voyons…", "Hmm, comment t'expliquer ça…", "Bon, regarde…", "Alors, doucement…"],
                ["Voyons comment t'expliquer ça simplement…", "D'accord, étape par étape…", "Bon, je vais t'expliquer…", "Hmm, cherchons un exemple…", "Alors, je t'explique tranquillement…"]),
         "op": (["Hmm, eh bien…", "Bonne question… eh bien…", "Voyons, laisse-moi réfléchir…", "Hmm, intéressant…"],
                ["Oh, c'est difficile, ça… voyons…", "Hmm, il faut que j'y réfléchisse un peu…", "Bonne question… qu'est-ce que j'en pense…", "Eh bien, on peut voir ça de plusieurs façons…"]),
         "dis": (["Hmm, peut-être…", "D'accord, voyons…", "Ah, voyons…", "Hmm, laisse-moi réfléchir…"],
                 ["Hmm, laisse-moi y réfléchir…", "D'accord, tu as peut-être raison… voyons…", "Hmm, laisse-moi vérifier…", "Intéressant, voyons si je comprends bien…"]),
         "long": (["Intéressant ! Voyons…", "Hmm…", "Ah oui…", "Ah bon…", "Ah, je vois…"],
                  ["Hmm, c'est intéressant, ce que tu dis…", "C'est curieux, ça… laisse-moi réfléchir.", "Ah oui, je vois…", "Hmm, ça fait beaucoup de choses… voyons…", "Eh bien, il y a de quoi parler…"]),
         "slow": (["Hmm…", "Voyons…", "Laisse-moi réfléchir…", "Un instant…", "Euh…", "Alors…", "Attends…"],
                  ["Hmm, laisse-moi réfléchir une seconde…", "Attends, je réfléchis…", "Donne-moi une seconde…", "Voyons voir…", "Alors, alors…", "Un petit instant…"])}
VAR = {"es": ["Voyons voir…", "Alors, voyons…", "Bah, écoute…"], "esr": ["Ça mérite réflexion…", "Laisse-moi y penser deux secondes…"], "lat": ["Bon, ben…", "Attends un peu…", "OK, voyons…"], "latr": ["Laisse-moi penser à ça…", "Attends minute…"]}
vb("  const FILL = {", "  window.__FILL = FILL;", "  const FILL = {\n" + "".join("    " + k + ": { b: " + dumps(b) + ",\n      r: " + dumps(r) + " },\n" for k, (b, r) in FILLS.items()) + "    // by variety (France, Québec): added to every situation's pool\n    " + ", ".join(k + ": " + dumps(v) for k, v in VAR.items()) + " };\n")
vc('const v = reg === "es" || acc === "es-ES" ? "es" : acc === "es-MX" ? "mx" : acc === "es-CO" ? "co" : "lat"', 'const v = reg === "es" ? "es" : "lat"')
vb('    if (/no estoy de acuerdo', '    if (n >= 14) return "long";', '') if "    if (/no estoy de acuerdo" in B else vb('    if (/je (?:ne )?suis pas d\'accord', '    if (n >= 14) return "long";', '')
vc('    if (n >= 14) return "long";', r'''    if (/je (?:ne )?suis pas d'accord|(?:ce n'est|c'est) pas (?:vrai|exact|correct)|c'est faux|tu te trompes|you'?re wrong|i don'?t agree/.test(lw)) return "dis";
    if (/expliqu|comprends pas|pourquoi (?:on dit|dit-on)|quelle est la différence|différence entre|comment (?:on utilise|utiliser)|explain|difference between|how do (you|i) use/.test(lw)) return "ex";
    if (/qu'est-ce que tu (?:en )?penses|tu (?:en )?penses quoi|que penses-tu|tu crois que|ton (?:avis|opinion)|à ton avis|what do you think|your opinion/.test(lw)) return "op";
    if (/\?|^(?:et |mais )?(?:qu'est-ce|est-ce|(?:que|quoi|comment|pourquoi|quel(?:le)?s?|où|qui|combien|peux-tu|sais-tu|connais-tu|what|how|why|which|when|where|who|do you|can you|is there)(?![a-zà-ÿœ]))/.test(lw)) return "q";
    if (n >= 14) return "long";''')

vc("{1,3}\\s*$/i.test(text) && !realW &&", "{1,3}\\s*$/i.test(text) && !leave0 && !realW &&")   # «bye» is a goodbye, not a scrap
vc('if (x && !/…/.test(x)) return [w,', 'if (x && !/…/.test(x) && String(x).split(/[;,(]/)[0].trim().toLowerCase() !== w.toLowerCase()) return [w,')   # «intelligence» is «intelligence»: no help
# ---------- 18. subtitles: French puts a space before «! ? : ;», the voice's text doesn't: one form for both, so a line
# he has already shown is recognised when he says it (it was written twice) ----------
vc('  const CAP = { gen: -1, text: "", n: 0 };\n', r'''  const CAP = { gen: -1, text: "", n: 0 };
  const capFr = (t) => vcPlain(t).replace(/[^.!?…]+[.!?…]*/g, (x) => /\b(?:the|is|are|you|your|and|with|for|we|i'm|hi|okay|what's|great|say|to)\b/i.test(x) ? x.replace(/\s+([!?;:])/g, "$1") : x.replace(/\s*([!?;]|:(?=\s|$))/g, "\u00a0$1"));
''')
vc("    t = vcPlain(t); if (!t) return CAP.n;", "    t = capFr(t); if (!t) return CAP.n;")
vc("CAP.text = vcPlain(pro); CAP.n", "CAP.text = capFr(pro); CAP.n")

if _vm: stop("engine_vcall: not found\n  " + "\n  ".join(_vm))
s = s[:_c0] + B + s[_c1:]
# the pause in a long reply is outside the block
for a, b in (('out.push("¿Sigo?")', 'out.push("Je continue ?")'), ("«¿Sigo?»", "«Je continue ?»")): s = s.replace(a, b)
