"""Profe's chat in French (run by practice.py): the replies the app gives without any AI, and what the learner can ask for in French
(«changeons de sujet», «plus lentement», «que veut dire… ?»). The English commands of the engine keep working. Profe says «tu»."""
_miss = []
def tx(old, new):
    """a text of the engine, wherever it is, in French (re-runnable)"""
    global s
    if new and old in new:
        if new not in s:
            if old not in s: _miss.append(old)
            s = s.replace(old, new)
    elif old in s: s = s.replace(old, new)
    elif new not in s: _miss.append(old)
def fn(start, body, end="\n  }\n"):
    """a whole function (or block) of the engine: from `start` to the first `end`"""
    global s
    if s.count(start) != 1: stop("engine_chat: " + start + " found " + str(s.count(start)) + " times")
    a = s.index(start); b = s.index(end, a) + len(end); s = s[:a] + body + s[b:]
def once(anchor, extra):
    """`extra` right after `anchor` (re-runnable, also when `extra` has changed since: it sits between two marks)"""
    global s
    if s.count(anchor) != 1: stop("engine_chat: " + anchor[:80] + " found " + str(s.count(anchor)) + " times")
    i = s.index(anchor) + len(anchor); k0, k1 = "/*fr>*/", "/*<fr*/"
    if s.startswith(k0, i): s = s[:i] + s[s.index(k1, i) + len(k1):]
    s = s[:i] + k0 + extra + k1 + s[i:]

LT = "a-záéíóúñàâçèêëîïôûùœæ"
# ---------- is it French? (which voice reads it, whether it is corrected) ----------
s = s.replace("[áéíóúñ¿¡]", "[àâçèêëîïôûùœáéíóúñ¿¡]").replace("[¿¡ñáéíóú]", "[àâçèêëîïôûùœ¿¡ñáéíóú]")
tx(r"\b(el|la|los|las|que|de|es|y|en|un|una|por|para|con|muy|bien|yo|tú|usted|qué|cómo|está|son|hola|gracias)\b/i.test(s)",
   r'''\b(le|la|les|l'|des|du|de|une|un|est|et|en|je|tu|il|elle|on|nous|vous|ils|elles|que|qui|quoi|ne|pas|j'|c'est|n'est|qu'|d'|pour|avec|dans|sur|chez|mon|ma|mes|ton|ta|tes|notre|votre|bien|oui|non|bonjour|bonsoir|salut|merci|moi|toi|comment|quand|combien|voici|encore|parle|dis|alors|bon|super|bravo|parfait|exactement)\b/i.test(String(s).replace(/’/g, "'"))''')

# ---------- app facts ----------
fn("  const APP_TERMS = {", '''  const APP_TERMS = {
    delf: ["**DELF** = the *Diplôme d'études en langue française*: the official French diploma of France's Ministry of Education, run by France Éducation international, from A1 to B2. The levels C1 and C2 are the **DALF**. This app, Route DELF, prepares you for both.", "Le DELF est le Diplôme d'études en langue française : le diplôme officiel de français, du A1 au B2. Pour le C1 et le C2, c'est le DALF. Cette application te prépare aux deux. Tu veux savoir comment se passe l'examen ?"],
    dalf: ["**DALF** = the *Diplôme approfondi de langue française*: the official French diploma for C1 and C2, run by France Éducation international.", "Le DALF est le Diplôme approfondi de langue française, pour les niveaux C1 et C2. Du A1 au B2, c'est le DELF."],
    tcf: ["**TCF** = the *Test de connaissance du français*: a test by France Éducation international that gives you a level from A1 to C2, valid for two years. The DELF is a diploma and never expires.", "Le TCF est le Test de connaissance du français : il donne ton niveau, du A1 au C2, et il est valable deux ans. Le DELF, lui, est un diplôme valable toute la vie."],
    "france éducation international": ["**France Éducation international** = the French public body that designs and runs the DELF, the DALF and the TCF for the Ministry of Education.", "France Éducation international est l'organisme public français qui prépare le DELF, le DALF et le TCF."],
    "route delf": ["**Route DELF** = this app: lessons, practice and Profe to prepare you for the DELF and the DALF.", "Route DELF, c'est cette application : des leçons, des exercices et moi, Profe, pour te préparer au DELF et au DALF."] };
''', end="\n    \"ruta dele\"" if "\n    \"ruta dele\"" in s else "\n    \"route delf\"")
# (the last entry of the old table is a line of its own: drop it)
_a = s.index("  const APP_TERMS = {"); _b = s.index("  const appTerm = ", _a); _c = s.index(" };\n", _a) + 4; s = s[:_c] + s[_b:]
tx('replace(/^(?:el|la|un|una|the) /, "").replace(/^(?:examen|exam(?:en)?) /, "")', r'''replace(/^(?:le |la |les |l['’]|un |une |the )/, "").replace(/^(?:examen|exam|diplôme) (?:du )?/, "")''')
tx('return "«" + ph + "» ya es español. En inglés es «" + g + "». ¿Quieres un ejemplo?"', 'return "«" + ph + "», c\'est déjà du français. En anglais, c\'est «" + g + "». Tu veux un exemple ?"')
tx('"» en español se dice «" + w[0] + "»" + (w[1] ? ". También: «" + w[1] + "»" : "") + (inRp ? ". Sigamos." : ". ¿Quieres un ejemplo?")', '"», en français, on dit «" + w[0] + "»" + (w[1] ? ". On dit aussi «" + w[1] + "»" : "") + (inRp ? ". On continue." : ". Tu veux un exemple ?")')
tx(r'nz(e[0]).replace(/^(el|la|los|las)\s+/, "") === nz(ph)', r'''nz(e[0]).replace(/^(?:(?:le|la|les|un|une)\s+|l['’])/, "") === nz(ph)''')

# ---------- the AI's brief ----------
tx("(«Estudio el CFI» → not «¿Estudias el CFI?»)", "(«J'étudie le marketing» → not «Tu étudies le marketing ?»)")
tx("«yo tengo veinte años y soy de Londres»: Perfect! **Tengo veinte años** is exactly right. *That's perfect.* ¿Y qué haces en Panamá?", "«j'ai vingt ans et je viens de Londres»: Perfect! **J'ai vingt ans** is exactly right. *That's perfect.* Et qu'est-ce que tu fais dans la vie ?")
tx('"¡Hola! ¿Qué tal? I am fine, gracias."', '"Bonjour ! Comment ça va ? I am fine, thank you."')
tx('"Ayer yo comí con mis amigo en un restaurante muy bonita"', '"Hier j\'ai mangé avec mes ami dans un restaurant"')
tx("(inténtalo|intentalo|try again|otra vez|casi|not quite|almost)", "(essaie encore|réessaie|encore une fois|presque|inténtalo|try again|not quite|almost)")
tx("(¡?correcto|¡?exacto|¡?perfecto|¡?muy bien|", "(c['’]est correct|exact|parfait|très bien|bravo|")
tx("¡?(felicidades|enhorabuena|congratulations|", "(félicitations|congratulations|")
s = s.replace('(S.region === "es" ? "Spain" : "Latin American") + " French, changing', '(S.region === "es" ? "France" : "Québec") + " French, changing').replace('Variety: " + (S.region === "es" ? "Spain" : "Latin America") + "', 'Variety: " + (S.region === "es" ? "France" : "Québec") + "')
tx("People's names (after «me llamo», «mi nombre es», «soy», «my name is»)", "People's names (after «je m'appelle», «mon nom est», «moi c'est», «my name is»)")

# ---------- what a session was about ----------
rx(r'const SS_TOPIC = \[.*?\]\];', r'''const SS_TOPIC = [[/travail|bureau|boulot|emploi|métier|collègue|patron|\bwork/, "work"], [/famille|frère|sœur|soeur|mère|père|maman|papa|fils|fille|mari|femme|grand-|cousin|enfant/, "family"], [/mang|cuisin|repas|riz|poulet|viande|pain|déjeun|dîn|restaurant|plat|café|fromage|recette/, "food"], [/voyag|plage|vacances|visit|ville|pays|avion|train/, "travel"], [/sport|foot|gym|courir|vélo|nager|natation|hockey|tennis/, "sport"], [/musique|chanson|film|série|livre|lire|cinéma/, "music and films"], [/étudi|cours|examen|delf|dalf|leçon|université|école/, "study"]];''', '[/travail|bureau|boulot')
fn("  function ssRecap() {", r'''  function ssRecap() {
    const s = ssGet(); if (!s) return ""; const parts = [];
    const TES = { work: "le travail", family: "la famille", food: "la cuisine", travel: "les voyages", sport: "le sport", "music and films": "la musique et les films", study: "les études" };
    const tops = Object.entries(s.topics || (s.topic ? { [s.topic]: 1 } : {})).sort((a, b) => b[1] - a[1]).slice(0, 2).map((x) => String(TES[x[0]] || x[0]).split(" et ").map(frDe).join(" et "));
    if (tops.length && s.details.length) parts.push("Aujourd'hui, on a parlé " + tops.join(" et ") + ".");
    if (s.revisit.length) parts.push("À revoir : «" + s.revisit[s.revisit.length - 1] + "».");
    parts.push(Object.keys(s.errs).length ? "Prochaine étape : revoir tes erreurs." : "Prochaine étape : raconter ta journée au passé.");
    return parts.join(" ");
  }
  // «parler de» + the topic, with the article joined the way French joins it (de + le = du)
  const frDe = (x) => { x = String(x || "").trim(); return /^le /.test(x) ? "du " + x.slice(3) : /^les /.test(x) ? "des " + x.slice(4) : /^(?:de |du |des |d['’])/.test(x) ? x : /^[aeiouyhéèêàâîôûœ]/i.test(x) && !/^(?:un|une|on)\b/.test(x) ? (/^une? /.test(x) ? "d'" + x : "d'" + x) : /^une? /.test(x) ? "d'" + x : "de " + x; };
''')
if s.count("  const frDe = (x)") > 1:  # a re-run: keep one
    i = s.index("  // «parler de» + the topic"); j = s.index("  // «parler de» + the topic", i + 5); k = s.index("\n", s.index("  const frDe = (x)", j)) + 1; s = s[:j] + s[k:]
tx(r"/^(de |y |en )?(d[oó]nde|qu[eé]|c[oó]mo|cu[aá]ndo|por qu[eé]|qui[eé]n|cu[aá]l|cu[aá]nto)(?![", r"/^(et |alors |d'|de |à |avec )?(où|que|qu'|quoi|comment|quand|pourquoi|qui|quel|quelle|combien|est-ce)(?![")
tx('match(/^¡[^!]{2,30}!/)', 'match(/^[^!.?¡]{2,30}!/)')
tx(r'c.match(/¿[^¿?]*\?(?=[^¿]*$)/)', r'c.match(/[^.!?…\n]+\?(?=[^?]*$)/)')

# ---------- drills the engine builds from Spanish verbs and sentences: Route DELF has its own (engine_conj, engine_trans), outside a call ----------
once("  function trdAnswer(text) {\n", "    return null;\n")
once("  function ssOffer(text) {\n", "    return null;\n")
once("  function drReq(text) {\n", "    if (window.__vcOn) return null;\n")
once("  function drillAnswer(text) {\n", "    if (window.__vcOn) return null;\n")

# ---------- replies without AI ----------
fn("  const EX_POOL = [", '''  const EX_POOL = [
    ["je travaille dans une banque", "Dans une banque, tu vois sûrement beaucoup de monde ! Qu'est-ce qui te plaît le plus dans ton travail ?"],
    ["mon chien s'appelle Max", "Max, c'est un très bon nom pour un chien ! Il aime faire quoi, Max ?"],
    ["hier soir j'ai vu un film", "Bonne idée pour une soirée ! Regarder des films en français, ça aide beaucoup. Il parlait de quoi, ce film ?"],
    ["je veux acheter un vélo", "Le vélo, c'est pratique et bon pour la santé. C'est pour aller au travail ou pour te promener ?"],
    ["ma mère cuisine très bien", "Tu as de la chance ! La cuisine de la maison, c'est souvent la meilleure. C'est quoi, sa spécialité ?"],
    ["samedi j'ai joué au hockey", "Le hockey, ça bouge ! C'est le sport préféré de beaucoup de Québécois. Ton équipe a gagné ?"],
    ["je n'aime pas les embouteillages", "Je te comprends, c'est fatigant. Un mot utile : «le bouchon» (traffic jam). Tu passes combien de temps en voiture chaque jour ?"],
    ["je lis un livre en français", "Excellente habitude ! Lire, c'est le meilleur moyen d'apprendre des mots. Il raconte quoi, ton livre ?"],
  ];
''', end="\n  ];\n")
fn("  const FOLLOW = [", r'''  const FOLLOW = [
    [/travail|bureau|boulot|emploi|métier|patron|work/, "Et qu'est-ce qui te plaît le plus dans ton travail ?", "And what do you like most about your job?"],
    [/famille|frère|sœur|soeur|fils|fille|mère|père|maman|papa|mari|femme|cousin/, "C'est sympa ! Et comment s'appelle cette personne ?", "Nice! And what's their name?"],
    [/mang|cuisin|riz|poulet|déjeun|dîn|restaurant|repas|plat|café|fromage/, "Miam ! Et ton plat préféré, c'est quoi ?", "Yum! And what's your favourite dish?"],
    [/voyag|plage|vacances|visit|ville|pays|avion/, "Ça donne envie ! Tu y vas avec qui ?", "That sounds good! Who are you going with?"],
    [/chaud|pleut|pluie|neige|froid|soleil|météo/, "La météo change toute la journée ! Tu préfères la chaleur ou le froid ?", "The weather changes the whole day! Do you prefer heat or cold?"],
    [/étudi|école|examen|delf|dalf|cours|appren|université/, "Très bien ! Et qu'est-ce qui est le plus difficile en français, pour toi ?", "Great! And what's hardest in French, for you?"],
    [/hier|week-end|fin de semaine|je suis allée?|j['’]ai fait/, "Super ! Et qu'est-ce que tu as fait d'autre ?", "Nice! And what else did you do?"],
    [/mal à|malade|fièvre|médecin|mal au/, "Oh, je suis désolé pour toi. C'est depuis quand ?", "Oh, I'm sorry. Since when?"],
    [/aime|adore|danse|musique|foot|sport|chant/, "Bonne idée ! Tu fais ça souvent ?", "Good idea! Do you do it often?"],
  ];
''', end="\n  ];\n")
fn("  function followUp(lastU) {", r'''  function followUp(lastU) {
    const q = xnorm(lastU).replace(/’/g, "'"), f = FOLLOW.find(([re]) => re.test(q));
    if (/je m'? ?appelle|mon (?:pré)?nom est|moi,? c'est/.test(q)) return "Enchanté" + (TS.lname ? ", " + TS.lname : "") + " ! Moi, c'est Profe, ton prof de français. Tu viens d'où ?\n*Nice to meet you! I'm Profe, your French teacher. Where are you from?*";
    if (/^(oui|ouais|ok|okay|d'accord|bien sûr|bon)$/.test(q)) return "Super ! Alors, raconte-moi : qu'est-ce que tu as fait aujourd'hui ? En deux ou trois phrases.\n*Great! Then tell me: what did you do today? Two or three sentences.*";
    if (/^(je (ne )?sais pas|j'sais pas|aucune idée|rien)$/.test(q)) return "Ce n'est pas grave ! Je te propose autre chose : raconte-moi ta journée d'hier, en deux ou trois phrases.\n*No problem! Here's an idea: tell me about your day yesterday, in two or three sentences.*";
    let [es, en] = f ? [f[1], f[2]] : [["Intéressant ! Raconte-moi un peu plus.", "Interesting! Tell me a bit more."], ["Ah oui ! Et toi, qu'est-ce que tu en penses ?", "Oh yes! And what do you think about it?"]][Math.floor(Math.random() * 2)];
    const used = tCur ? (tCur.fbUsed = tCur.fbUsed || []) : [];
    if (used.includes(es)) {
      let tip = ""; try { tip = wordTip(lastU); } catch (e) {}
      const m = /\*\*([^*]+)\*\* — ([^🇵]+)/.exec(tip);
      if (m) return "Je te propose un défi ! 💪 Utilise **" + m[1] + "** *(" + m[2].trim() + ")* dans une phrase sur ce que tu m'as raconté.\n*A challenge: use this word in a sentence about what you told me.*";
      const alt = [["Raconte-moi la même chose, mais au passé : qu'est-ce que tu as fait hier ?", "Tell me the same thing, but in the past: what did you do yesterday?"], ["Bon sujet ! Dis-moi une chose que tu aimes et une chose que tu n'aimes pas.", "Good topic! Tell me one thing you like about it and one you don't."], ["On continue ! Décris-moi ta journée en trois phrases.", "Let's go on! Describe your day in three sentences."]].find(([x]) => !used.includes(x));
      if (alt) [es, en] = alt;
    }
    used.push(es);
    return es + "\n*" + en + "*";
  }
''')
tx('[["¡Muy bien dicho! 👏"], ["¡Bien dicho! ✨"], ["¡Excelente frase! 🌟"], ["¡Perfecto! 🙌"]]', '[["Très bien dit ! 👏"], ["Bien dit ! ✨"], ["Excellente phrase ! 🌟"], ["Parfait ! 🙌"]]')
tx("\\n**¡Sigamos!** *Let’s keep going.*", "\\n**On continue !** *Let’s keep going.*")
_p = s.index("  const PRAISE_T = "); _q = s.index('    else if (W.length >= 9) what = "A long, complete sentence";', _p); _r = s.rindex("    if (best && PRAISE_T[best.t])", _p, _q)
s = s[:_r] + r'''    if (best && PRAISE_T[best.t]) what = "Nice use of " + PRAISE_T[best.t][0] + ": «" + best.w + "»";
    else if (/(?:^| )(?:j'ai|tu as|il a|elle a) \S+ ans(?: |$)/.test(low.replace(/’/g, "'"))) what = "Right: age uses avoir";
    else if (/(?:^| )(?:j'ai|tu as|il a|elle a|on a) (?:très )?(?:faim|soif|froid|chaud|sommeil|peur|besoin|envie)(?: |$)/.test(low.replace(/’/g, "'"))) what = "Right: French says «avoir» here, not «être»";
    else if (/(?:^| )(?:je me|je m'|tu te|il se|elle se|on se) ?[a-zéè]{4,}/.test(low.replace(/’/g, "'"))) what = "Good reflexive verb: «" + (low.replace(/’/g, "'").match(/(?:je me |je m'|tu te |il se |elle se |on se )[a-zéèê]+/) || [""])[0] + "»";
    else if (/(?:^| )(?:je n'|je ne |tu ne |il ne |elle ne |on ne |ce n')\S* ?(?:\S+ )?(?:pas|jamais|plus|rien)(?: |$)/.test(low.replace(/’/g, "'"))) what = "Good: both halves of the negation, ne … pas";
''' + s[_q:]

# ---------- keeping the phone's small AI in line ----------
tx("  const GENERIC = /(en qu[eé]|", r"  const GENERIC = /(?:en quoi|comment) (?:est-ce que )?(?:je peux|puis-je) (?:t['’]|vous )?aider|merci pour (?:ton|ta|votre) (?:message|question)|si tu as d['’]autres questions|n['’]hésitez? pas|je suis là pour (?:t['’]|vous )aider|(en qu[eé]|")
tx(r'x = x.replace(/^(¡?hola[^.!?¡¿]*[.!]?\s*)/i, "")', r'x = x.replace(/^((?:bonjour|bonsoir|salut|coucou|¡?hola)(?![a-zà-ÿ])[^.!?¡¿]*[.!]?\s*)/i, "")')
tx(r"/^¿?c[oó]mo est[aá]s( hoy| t[uú])?\??$/i", r"/^(?:et )?(?:comment (?:vas-tu|ça va|allez-vous)|(?:tu vas|ça va) bien|ça va)(?: aujourd['’]hui)?\s*\??$/i")
tx(r"/^\s*¡?\s*hola\b[^.!?\n]{0,30}[.!?]+\s*/i", r"/^\s*¡?\s*(?:bonjour|bonsoir|salut|coucou|hola)(?![a-zà-ÿ])[^.!?\n]{0,30}[.!?]+\s*/i")
tx(r"(soy (profe|tu profe)\b[^.!?]{0,90}[.!?]\s*)", r"((?:je suis|moi,? c['’]est|soy) (profe|ton prof|tu profe)(?![a-z]*-)[^.!?]{0,90}[.!?]\s*)")
tx(r"/[,y] (hoy )?(podemos|vamos|te voy)\b/i", r"/[,t] (aujourd['’]hui,? )?(on peut|on va|je vais)\b/i")
tx(r"const bad = /^\s*(se dice\b|", r"const bad = /^\s*(on dit\s*[:«]|c['’]est (?:tout à fait |très )?(?:correct|juste)(?![a-z])|(?:ta|votre) (?:phrase|réponse) est (?:correcte|parfaite|juste)|se dice\b|")
tx(r"(se\s*d?i?c?e?|", r"(on\s*d?i?t?|se\s*d?i?c?e?|")
tx('"¡Muy bien! Cuéntame un poco más."', '"Très bien ! Raconte-moi un peu plus."')
tx(r"const FIL = /^\W*(?:(?:que|muy) (?:bien|bueno)|", r"const FIL = /^\W*(?:c.?est (?:super|genial|formidable|tres bien|excellent)|(?:quelle |excellente? |tres )?(?:bonne )?idee|bravo|j.?adore|je suis (?:ravi|content)e?|(?:que|muy) (?:bien|bueno)|")
tx(r".{0,70}\b(?:practic|aprend|", r".{0,70}\b(?:pratiqu|appren|enthousias|avec moi|energie|envie de|motivation|bonne idee|practic|aprend|")
tx('"que es el la los las un una de del en y o a al por para con sin se te me le lo su sus tu tus mi mis es son esta esto eso hay como cual cuales quien donde cuando cuanto tienes tiene te gusta muy mas no si"', '"que qui quoi est le la les un une des de du en et ou a au aux par pour avec sans se te me lui ton ta tes mon ma mes son sa ses sont cette ce ces ca cela comment quel quelle quels quelles quand combien pourquoi tu as avez vous nous aimes aime tres plus ne pas non oui si aussi"')
tx(r"/\b(cansad[oa]|enferm[oa]|triste|me duele|mal|aburrid[oa]|estresad[oa]|preocupad[oa])\b/.test(q)", r"/(?:^|\W)(fatiguée?|malade|triste|j['’]ai mal|ça (?:ne )?va pas|je m['’]ennuie|stressée?|inquiet|inquiète|déprimée?|épuisée?)(?![a-zà-ÿ])/.test(q)")
tx("(The learner feels bad: be sympathetic first (¡Lo siento!)", "(The learner feels bad: be sympathetic first (Oh, je suis désolé !)")
tx(r"/^(bien|muy bien|todo bien|bastante bien)\b.*\b(y t[uú]|y usted)/", r"/^(?:oui,? )?(?:ça va|je vais|bien|très bien|pas mal|tout va bien).*(?:et toi|et vous)/")
tx(r"/\b(de d[oó]nde eres|de qu[eé] (parte|ciudad|pa[ií]s)|qu[eé] parte|d[oó]nde vives|eres de|\by t[uú]\??$|where", r"/(d['’]où (?:viens-tu|tu viens|es-tu|tu es|vous venez|venez-vous)|(?:tu viens|tu es|vous venez) d['’]où|(?:où (?:habites-tu|tu habites|vis-tu|est-ce que tu habites))|tu habites où|tu viens de quel|(?:^|\W)et (?:toi|vous)\??$|where")
tx('"«Soy de " + P.city + ", en " + P.country + ".»"', '"«Je viens de " + P.city + " (" + P.country + ").»"')
tx(r"if (/^(s[ií]|ok|okay|vale|dale|claro|bueno|listo|yes|sure)\b/.test(q) && q.split", r"if (/^(oui|ouais|ok|okay|d['’]accord|bien sûr|volontiers|vas-y|yes|sure)(?![a-zà-ÿ])/.test(q) && q.split")
tx(r"/(?:you are|you're|you play|t[uú] eres|eres)\s+(?:the\s+|el\s+|la\s+|un\s+|una\s+)?(", r"/(?:you are|you're|you play|tu es|tu joues|vous êtes)\s+(?:the\s+|le\s+|la\s+|un\s+|une\s+|l['’])?(")
tx(r"/role ?play|juego de rol|vamos a practicar|let'?s practi|you are|t[uú] eres|eres el|eres la/i", r"/role ?play|jeu de rôle|on fait comme si|let'?s practi|you are|tu es (?:le|la|un|une|l['’])|tu joues/i")
tx(r"/(restaurante?|caf[eé]|m[eé]dico|doctor|hotel|tienda|shop|store|taxi|banco|bank|aeropuerto|airport|farmacia|pharmacy|entrevista|interview)/i", r"/(restaurant|caf[eé]|m[eé]decin|docteur|doctor|h[oô]tel|magasin|boutique|shop|store|taxi|banque|bank|a[eé]roport|airport|pharmacie|pharmacy|entretien|interview)/i")
tx(r"/role ?play|juego de rol|vamos a practicar|let'?s practi|simula/i", r"/role ?play|jeu de rôle|on fait comme si|let'?s practi|simul/i")
tx('return { restaurante: "waiter", restaurant: "waiter",', 'return { "médecin": "doctor", medecin: "doctor", docteur: "doctor", "hôtel": "hotel receptionist", magasin: "shop assistant", boutique: "shop assistant", banque: "bank clerk", "aéroport": "airline agent", aeroport: "airline agent", pharmacie: "pharmacist", entretien: "job interviewer", restaurant: "waiter",')
tx(r"/^(adi[oó]s|chao|hasta luego|bye|gracias,? (adi[oó]s|chao))/i", r"/^(au revoir|salut|à bientôt|à demain|à plus|ciao|bonne (?:journée|soirée|nuit)|bye|merci,? (?:au revoir|salut|à bientôt))/i")

# ---------- the learner's name; «slower», «again» ----------
tx(r"/\b(?:me llamo|mi nombre es|my name is|i'?m called|ll[aá]mame|call me)\s+(", r"/(?:^|[^a-zà-ÿ])(?:je m['’ ]?appelle|mon (?:pré)?nom est|appelle-moi|my name is|i'?m called|call me)\s+(")
tx("/^(profe|un|una|el|la|yo|que|is)$/i", "/^(profe|un|une|le|la|moi|que|comment|pas|plus|is)$/i")
rx(r"const NOT_MY_NAME = .*?;\n", r"""const NOT_MY_NAME = /(?:that'?s not my name|that is not my name|my name is not|my name isn'?t|not my name|je (?:ne )?m['’ ]?appelle pas|ce n['’]est pas mon (?:pré)?nom|c['’]est pas mon (?:pré)?nom|mon (?:pré)?nom n['’]est pas)/i;
""", "c['’]est pas mon (?:pré)?nom")
tx(r"!/\b(me llamo|my name is|mi nombre es)\s+[", r"!/(?:je m['’ ]?appelle|my name is|mon (?:pré)?nom est|moi,? c['’]est)\s+[")
tx('''"¡Perdona" + "! " + (was ? "Ya he olvidado «" + was + "». " : "") + "¿Cómo te llamas? Dime «me llamo…».\\n*Sorry! What's your name? Say «me llamo…» and your name.*"''', '''"Pardon ! " + (was ? "J'oublie «" + was + "». " : "") + "Comment tu t'appelles ? Dis «je m'appelle…».\\n*Sorry! What's your name? Say «je m'appelle…» and your name.*"''')
tx(r"m[aá]s despacio( por favor)?|m[aá]s lento( por favor)?|habla (m[aá]s )?(despacio|lento)( por favor)?)$/", r"(?:(?:est-ce que )?tu peux |peux-tu |tu pourrais )?(?:parle[rz]? )?(?:un peu )?(?:plus lentement|moins vite|plus doucement)(?: s['’]il (?:te|vous) pla[iî]t)?|parle lentement)$/")
tx(r"again please|repite( por favor)?|rep[ií]telo( por favor)?|otra vez,? por favor|c[oó]mo|perd[oó]n)$/", r"again please|(?:(?:est-ce que )?tu peux |peux-tu |tu pourrais |vous pouvez |pouvez-vous )?(?:me |le )?(?:répète|répéter|répétez|redis|redire)(?:-le|-moi ça| ça| encore)?(?: s['’]il (?:te|vous) pla[iî]t)?|encore une fois(?: s['’]il (?:te|vous) pla[iî]t)?|comment|pardon)$/")
tx('"Vale, más despacio. *(Speed "', '"D\'accord, plus lentement. *(Speed "')
tx('"Claro, otra vez:"', '"Bien sûr, encore une fois :"')
tx('"Así de despacio." : TS.prate > 1 ? "Así de rápido." : "Velocidad normal."', '"Voilà, à cette vitesse, plus lentement." : TS.prate > 1 ? "Voilà, à cette vitesse, plus rapidement." : "Vitesse normale."')
tx(r's.match(/despacio|lento|slow/) ? "más despacio" : "repite"', r's.match(/lentement|moins vite|slow/) ? "plus lentement" : "répète"')

# ---------- unfinished sentences (the mic waits for the rest) ----------
B0 = "(?:^|[^" + LT + "])"
rx(r"const UNFINISHED = .*?;\n", "const UNFINISHED = /" + B0 + "(et|ou|où|ni|mais|parce que|parce|car|que|qu['’]|qui|dont|de|du|des|d['’]|à|au|aux|en|avec|sans|pour|par|sur|sous|dans|chez|vers|le|la|les|l['’]|un|une|mon|ma|mes|ton|ta|tes|son|sa|ses|notre|votre|leur|leurs|ce|cette|ces|très|comme|quand|si|est|sont|suis|c['’]est|j['’]ai|je veux|je voudrais|je vais|je|tu|il|elle|on|nous|vous|me|te|se|ne|the|and|to|a|of)$/i;\n", "je voudrais|je vais|je|tu")
rx(r"const FILLER = .*?;\n", "const FILLER = /" + B0 + "(euh+|heu+|eh+|em+|mm+|hum|ben|bah|bon|alors|enfin|um+|uh+|ah+)$/i;\n", "(euh+|heu+")

# ---------- misheard words ----------
rx(r"SHORT = /\^\(\?:s\[ií\].*?\$/i;", "SHORT = /^(?:oui|non|si|et|ou|où|à|a|de|du|des|d|en|le|la|les|l|un|une|mon|ma|mes|ton|ta|tes|son|sa|ses|je|j|tu|il|elle|on|c|ça|ce|est|es|qu|que|qui|me|m|te|t|se|s|n|ne|pas|y|lui|leur|par|pour|avec|au|aux|très|bien|bon|ben|bah|euh|heu|hein|ah|eh|oh|ok|okay)$/i;", "SHORT = /^(?:oui|non|si")
tx('const ws = tt.replace(/[¿?¡!.,;:«»"]/g, " ").split(/\\s+/).filter(Boolean); if (!ws.length || ws.length > 12) return null;', 'const ws = tt.replace(/[¿?¡!.,;:«»"]/g, " ").replace(/(^|\\s)(?:[jldmtsnc]|qu|jusqu|lorsqu|puisqu)[\'’](?=\\S)/gi, " ").replace(/-(?:t-)?(?=\\S)/g, " ").split(/\\s+/).filter(Boolean); if (!ws.length || ws.length > 14) return null;')
tx(r"/^(?:los|las|el|la|del|al|que|una|uno|unos|unas|pero|porque|muy|tambi[eé]n|yo|t[uú]|[eé]l|ella|nosotros|ellos|es|son|est[aá]|est[aá]n|con|para|por|sin|mi|mis|tu|tus|su|sus|este|esta|eso|y|o|de|lo|le|se|te)$/", "/^(?:les|la|le|du|des|au|aux|que|une|un|mais|parce|très|aussi|je|tu|il|elle|nous|vous|ils|elles|est|sont|avec|pour|sans|mon|ma|mes|ton|ta|tes|sa|ses|cette|ces|et|ou|de|se|te)$/")

# ---------- replies to requests ----------
C = [
 ('"Esa palabra es vulgar en algunos países, así que no la enseño en clase. Pregúntame por otra."', '"Ce mot est vulgaire, alors je ne l\'enseigne pas en cours. Demande-moi un autre mot."'),
 ('"(una forma de $1)"', '"(une forme de $1)"'), ('"«$1» en inglés es: "', '"«$1», en anglais, c\'est : "'), ('" ¿Quieres un ejemplo?";', '" Tu veux un exemple ?";'),
 ('" Volvemos al ejercicio: "', '" On revient à l\'exercice : "'), ('" Volvemos a la frase. "', '" On revient à la phrase. "'), ('" Volvemos al ejercicio. "', '" On revient à l\'exercice. "'), ("Then say «Volvemos al ejercicio»", "Then say «On revient à l'exercice»"),
 ('"esta tarea de escritura en modo examen" : kind === "mock" ? "esta pregunta del examen de práctica" : "un examen"', '"cet exercice d\'écriture en mode examen" : kind === "mock" ? "cette question de l\'examen blanc" : "un examen"'),
 ('"Estás haciendo " + what + ", así que ahora no puedo darte respuestas ni significados. Cuando termines, lo repasamos juntos, pregunta por pregunta."', '"Tu es en train de faire " + what + ", alors je ne peux pas te donner de réponses ni de traductions maintenant. Quand tu auras fini, on regarde tout ensemble, question par question."'),
 ("*Ahora no puedo darte respuestas. Cuando termines, lo repasamos.*", "*Je ne peux pas te donner de réponses maintenant. Quand tu auras fini, on regarde ça ensemble.*"),
 (r"const LOCK_ASK = /(respuesta|correct[ao]|cu[aá]l es|qu[eé] (pongo|elijo|marco|significa|quiere decir)|", r"const LOCK_ASK = /(réponse|correcte?|c['’]est quoi|quelle? est|que veut dire|qu['’]est-ce que|traduis|ça veut dire|"),
 (r"significa|meaning|la (a|b|c)\b|opci[oó]n)/i", r"meaning|la (a|b|c)\b|le (a|b|c)\b|option)/i"),
 (r"const CN_ASK = /(expl[ií]ca|explain|", r"const CN_ASK = /(explique|c['’]est quoi|qu['’]est-ce que|comment (?:on )?utilise|quand (?:on )?utilise|différence|pourquoi|règle|leçon|unité|apprends-moi|réviser|explain|"),
 ('"No tengo «" + I.w + "» en mi diccionario, así que no voy a inventar. ¿Me lo deletreas?"', '"Je n\'ai pas «" + I.w + "» dans mon dictionnaire, et je ne veux pas inventer. Tu peux l\'épeler ?"'),
 ('"¿Qué palabra o frase quieres entender? Dímela y te la explico."', '"Quel mot ou quelle phrase veux-tu comprendre ? Dis-le-moi et je te l\'explique."'), ("*¿Qué palabra o frase quieres entender?*", "*Quel mot ou quelle phrase veux-tu comprendre ?*"),
 ('"En inglés: " + L.en : "**In', '"En anglais : " + L.en : "**In'), ("«¿Qué significa …?»*", "«Que veut dire … ?»*"),
 ('"¿Qué parte quieres que te explique? Dímela y te la explico en inglés."', '"Quelle partie veux-tu que j\'explique ? Dis-la-moi et je te l\'explique en anglais."'),
 ('"Todavía no tengo un resumen. Hablemos un poco y luego te lo doy."', '"Je n\'ai pas encore de bilan. Parlons un peu, et je te le donne après."'),
 ('"Claro. ¿Qué parte quieres que repita?"', '"Bien sûr. Qu\'est-ce que tu veux que je répète ?"'), ('call ? "Claro. " + L.es : "Claro: «"', 'call ? "Bien sûr. " + L.es : "Bien sûr : «"'),
 ('"Yo soy profesor de español, así que no enseño inglés. Pero si quieres, te explico las cosas en inglés y practicamos tu español. ¿Te parece?"', '"Moi, j\'enseigne le français, pas l\'anglais. Mais si tu veux, je t\'explique les choses en anglais et on pratique ton français. Ça te va ?"'),
 ('"Yo soy profesor de español, así que no enseño inglés. Pero si quieres, te explico las cosas en inglés y practicamos tu español.\\n', '"Moi, j\'enseigne le français, pas l\'anglais. Mais si tu veux, je t\'explique les choses en anglais et on pratique ton français.\\n'),
 ('"¡De acuerdo" + nm + "! Hablamos más tarde. ¡Que te vaya muy bien!" : "¡De acuerdo" + nm + "! Hablamos más tarde. 👋', '"D\'accord" + nm + " ! On se parle plus tard. Bonne journée !" : "D\'accord" + nm + " ! On se parle plus tard. 👋'),
 ('"De acuerdo, lo dejamos aquí. ¿De qué te gustaría hablar ahora?', '"D\'accord, on arrête là. De quoi veux-tu parler maintenant ?'),
 ('"¡Claro! ¿De qué te gustaría hablar? Por ejemplo: viajes, comida, tu trabajo, música, deportes… o lo que tú quieras."', '"Bien sûr ! De quoi veux-tu parler ? Par exemple : les voyages, la cuisine, ton travail, la musique, le sport… ou autre chose, comme tu veux."'),
 ('"¡Claro! ¿De qué te gustaría hablar? Por ejemplo: viajes, comida, tu trabajo, música, deportes, películas… o lo que tú quieras.\\n', '"Bien sûr ! De quoi veux-tu parler ? Par exemple : les voyages, la cuisine, ton travail, la musique, le sport, les films… ou autre chose, comme tu veux.\\n'),
 ('"¡Buena idea! Hablemos de " + I.to + ". ¿Qué es lo que más te gusta de " + I.to + "?"', '"Bonne idée ! Parlons " + frDe(I.to) + ". Qu\'est-ce qui te plaît le plus ?"'),
 ('"¡Buena idea! Hablemos de " + I.to + ". ¿Qué es lo que más te gusta de " + I.to + "?\\n', '"Bonne idée ! Parlons " + frDe(I.to) + ". Qu\'est-ce qui te plaît le plus ?\\n'),
 ("Say a very short «¡Claro!» / «Of course»", "Say a very short «Bien sûr !» / «Of course»"),
 ('"¡Claro! Primera pregunta: ¿qué hiciste ayer por la tarde?\\n', '"Bien sûr ! Première question : qu\'est-ce que tu as fait hier après-midi ?\\n'), ('"¡Claro! Lo haré así a partir de ahora.\\n', '"Bien sûr ! Je fais comme ça à partir de maintenant.\\n'),
 ('"¡Claro! Lo hago así desde ahora.\\n', '"Bien sûr ! Je fais comme ça à partir de maintenant.\\n'),
 ('"Buena pregunta. No estoy seguro de haberla entendido bien. ¿Me la preguntas de otra forma?\\n', '"Bonne question. Mais je ne l\'ai peut-être pas bien comprise. Tu peux la poser autrement ?\\n'),
 ("offer your best guess («¿Quieres decir…?»)", "offer your best guess («Tu veux dire… ?»)"), ("no «¿en qué puedo ayudarte?»", "no «comment puis-je t'aider ?»"),
 ('contentNotes("explica " + tp)', 'contentNotes("explique " + tp)'),
 # the page around the chat
 ('«Me llamo Ana» means «My name is Ana». ¡Muy bien" + nm + "!") : [["Me llamo Ana", true]]', '«Je m\'appelle Anna» means «My name is Anna». Très bien" + nm + " !") : [["Je m\'appelle Anna", true]]'),
 ('"Hola, ¿qué tal? Vamos a practicar español juntos."', '"Bonjour, ça va ? On va pratiquer le français ensemble."'),
 ('"¡Sesión extra completada!"', '"Séance bonus terminée !"'), ('"¡Misión cumplida!"', '"Mission accomplie !"'), ("¡Meta cumplida! Goal reached", "Objectif atteint ! Goal reached"),
 ('"¡Hola! Soy " + pName() + ". ¿Practicamos un poco de español hoy? Let\'s practise together."', '"Bonjour ! Je suis " + pName() + ". On pratique un peu le français aujourd\'hui ? Let\'s practise together."'),
 ("¡Hola! Soy Profe.", "Bonjour ! Je suis Profe."),
 ('"¡Excelente trabajo!"', '"Excellent travail !"'), ('"¡Muy bien hecho!"', '"Très bien joué !"'), ('"¡Vas por buen camino!"', '"Tu es sur la bonne voie !"'), ('"¡Ánimo! Así se aprende."', '"Courage ! C\'est comme ça qu\'on apprend."'),
 ('"¡Muy bien" + (nm ? ", " + nm : "") + "! Hoy llevas " + ns + " sesiones. ¡Qué constancia!" : "¡Enhorabuena" + (nm ? ", " + nm : "") + "! Has completado tu sesión de hoy. ¡Excelente trabajo! Nos vemos mañana."', '"Très bien" + (nm ? ", " + nm : "") + " ! Déjà " + ns + " séances aujourd\'hui. Quelle régularité !" : "Félicitations" + (nm ? ", " + nm : "") + " ! Tu as terminé ta séance du jour. Excellent travail ! À demain."'),
 ("🎉 ¡Hecho! Every stop is done.", "🎉 C'est fait ! Every stop is done."), ("Streak safe for today. ¡Hasta mañana!", "Streak safe for today. À demain !"),
 ('es ? "¡Listo! Aquí tienes " + le + "."', 'es ? "Voilà ! C\'est ouvert : " + le + "."'), ('es ? "No he podido abrir " + le + ". ¿Seguimos hablando mientras tanto?"', 'es ? "Je n\'ai pas pu ouvrir la page. On continue à parler en attendant ?"'),
 ('["Correct!", "¡Muy bien!", "That\'s right.", "¡Perfecto!"]', '["Correct!", "Très bien !", "That\'s right.", "Parfait !"]'),
 ('"¡Listo! Aquí tienes el nivel " + lv.toUpperCase() + "."', '"Voilà ! C\'est le niveau " + lv.toUpperCase() + "."'), ('"la formación de palabras"', '"la formation des mots"'),
 ("New chat. ¿De qué quieres hablar?", "New chat. De quoi veux-tu parler ?"), ('"open por and para"', '"open c\'est and il est"'), ('"open ser and estar"', '"open the subjunctive"'),
 ("Ok Profe, abre la lección", "Ok Profe, open the lesson"), ("Ok Profe, siguiente", "Ok Profe, next"), ("Ok Profe, ¿qué significa “madrugar”?", "Ok Profe, que veut dire “lendemain” ?"), ("Ok Profe, para<", "Ok Profe, stop<"),
 ('["¡Bien!", "¡Muy bien!", "¡Eso!", "Good."]', '["Bien !", "Très bien !", "C\'est ça !", "Good."]'), (". ¡Hasta la próxima!", ". À la prochaine !"),
 ('"abre", "siguiente", "repite", "más despacio"]', '"répète", "plus lentement"]'),
 ('» en la app. Si quieres, hablamos de eso en español, o te abro tus lecciones.', "» dans l'application. Si tu veux, on en parle en français, ou j'ouvre tes leçons."),
 ('"Ahora dilo tú otra vez."', '"À toi, redis-le."'), ('["¿Y tú? Cuéntame un poco más.", "¿Seguimos con otra pregunta o prefieres cambiar de tema?"]', '["Et toi ? Raconte-moi un peu plus.", "On continue avec une autre question ou tu préfères changer de sujet ?"]'),
 ("**¡Inténtalo otra vez!** Di la frase completa.", "**Essaie encore une fois !** Dis la phrase entière."),
 (" Ahora la siguiente corrección: «", " Maintenant, la correction suivante : «"),
]
for a, b in C: tx(a, b)
# in French only the learner's language decides what a reply is read as

# ---------- corrections, one at a time (chat and call) ----------
tx('return n === 1 ? "Una corrección." : n === 2 ? "Tengo dos correcciones. Primera." : "Tengo tres correcciones. Primera."; return i === n - 1 && n > 2 ? "La última." : "Otra cosa.";', 'return n === 1 ? "Une correction." : n === 2 ? "J\'ai deux corrections. La première." : "J\'ai trois corrections. La première."; return i === n - 1 && n > 2 ? "La dernière." : "Autre chose.";')
tx('"Dijiste: " + cxQ(it.wrong)', '"Tu as dit : " + cxQ(it.wrong)'); tx('"Se dice: " + cxQ(it.right)', '"On dit : " + cxQ(it.right)'); tx('" Dijiste: " + cxQ(it.wrong)', '" Tu as dit : " + cxQ(it.wrong)')
tx('[["Repítelo.", true]]', '[["Répète.", true]]'); tx('"Repite: " + cxQ(it.right)', '"Répète : " + cxQ(it.right)'); tx('"Casi. " + it.top.hint + " Dilo otra vez."', '"Presque. " + it.top.hint + " Redis-le."')
tx('"Ahora, sigamos." : "Sigamos."', '"Maintenant, on continue." : "On continue."')
tx("Tienes razón, perdona. Está bien dicho. Sigamos.", "Tu as raison, pardon. C'est bien dit. On continue."); tx('"Repítelo: " + cxQ(it.right)', '"Répète : " + cxQ(it.right)')
tx("De acuerdo, sin correcciones por ahora. Sigamos.", "D'accord, pas de corrections pour l'instant. On continue."); tx('["Vale, escucha.", true]', '["D\'accord, écoute.", true]')
tx('return next("Vale.")', 'return next("D\'accord.")'); tx("Vale, no pasa nada. Lo repasamos más tarde.", "Ce n'est pas grave. On verra ça plus tard.")
tx('"Casi." + (bw ? " Todavía dices " + cxQ(bw) + "." : "") + " Escucha: " + cxQ(it.right) + ". Otra vez."', '"Presque." + (bw ? " Tu dis encore " + cxQ(bw) + "." : "") + " Écoute : " + cxQ(it.right) + ". Encore une fois."')
SVP = r"(?:[\s,]+(?:s['’]il (?:te|vous) pla[iî]t|please|profe|merci|maintenant))*\W*$"
CU = r"je (?:ne |n['’])?(?:te |l['’]|vous )?(?:comprends|ai) (?:pas|rien)(?: (?:bien )?compris)?|pas compris|(?:ce n['’]est|c['’]est) pas clair|que veux-tu dire|tu veux dire quoi|qu['’]est-ce que (?:ça|tu) veux? dire|ça veut dire quoi|explique|en anglais"
rx(r"const CX_UNCLEAR = .*?;\n", "const CX_UNCLEAR = /" + CU + r"|i (?:don'?t|do not) (?:understand|get it)|not clear|what do you mean|explain(?: it| that)?(?: in english)?|i'?m (?:confused|lost)|confused|^\W*(?:quoi|hein|what|huh)\W*$/i;" + "\n", "tu veux dire quoi")
rx(r"const CX_REPEAT = .*?;\n", r"const CX_REPEAT = /^\W*(?:(?:(?:est-ce que )?tu peux |peux-tu |tu pourrais |vous pouvez )?(?:me |le )?(?:répète|répéter|répétez|redis|redire)(?:-le| ça| encore)?|encore(?: une fois)?|again|repeat(?: that| it)?|say (?:it|that) again|one more time|comment|pardon|sorry|can you repeat(?: that| it)?|plus lentement|moins vite|slower)" + SVP + "/i;\n", "redis|redire)(?:-le| ça| encore)?|encore(?: une fois)?|again")
rx(r"const CX_NEXT = .*?;\n", r"const CX_NEXT = /^\W*(?:suivante?|la suite|on continue|continue|continuons|next|ok(?:ay)?|d['’]accord|entendu|(?:ah )?(?:oui,? )?(?:je |j['’]ai )?compris|je comprends|got it|bien sûr|parfait|merci|oui|yes|c['’]est (?:bon|clair)|bon|understood|i understand|i see)(?:[\s,]+(?:profe|merci|ok|oui|d['’]accord|compris))*\W*$/i;" + "\n", "la suite|on continue|continue")
NOCOR = r"(?:ne )?me corriges? (?:pas|plus)|arrête de (?:me )?corriger|sans corrections?|(?:pas|plus) de corrections?|je (?:ne )?veux pas (?:de corrections?|que tu me corriges)|stop correcting|don'?t correct(?: me)?|no corrections"
rx(r"const CX_STOP = .*?;\n", "const CX_STOP = /" + NOCOR + "/i;\n", "arrête de (?:me )?corriger")
tx("/(?:^|\\s)(?:es|está|esta) (?:correcto|bien(?: dicho)?)(?![" + LT + "])|es mi nombre|mi nombre (?:real )?es|", "/(?:^|\\s)c['’]est (?:correct|juste|bien(?: dit)?|bon)(?![" + LT + "])|mon (?:pré)?nom|je m['’]appelle|ce n['’]est pas (?:une )?(?:erreur|faute)|")
tx("it'?s correct|no es (?:un )?error/i", "it'?s correct/i")
tx("/(?:^|\\s)(?:por qu[eé]|why)(?![" + LT + "])/i.test(t) && nW <= 6", "/(?:^|\\s)(?:pourquoi|why)(?![" + LT + "])/i.test(t) && nW <= 6")
tx("const re = /(?:me llamo|mi nombre (?:real )?es|my (?:real )?name is|ll[aá]mame|call me|(?:^|\\s)(?:yo )?soy)\\s+(", "const re = /(?:je m['’ ]?appelle|mon (?:vrai )?(?:pré)?nom (?:est|c['’]est)|my (?:real )?name is|appelle-moi|call me|moi,? c['’]est|(?:^|\\s)je suis)\\s+(")
tx(r"/\b(?:tu nombre|your name|nombre real|real name)\b/i", r"/(?:ton (?:pré)?nom|votre (?:pré)?nom|your name|real name)/i"); tx(r"/\b(?:llamo|nombre|name)\b/i", r"/(?:appelle|nom|name)/i")

# ---------- what the learner asks for, in French ----------
INTENT = r'''
  /* French requests: the same answers as the English ones (this file: tools/fr/engine_chat.py) */
  const FR_SVP = /[\s,]*\b(?:s'il (?:te|vous) pla[iî]t|svp|stp|merci|please)\b[\s,]*/g;
  function frIntent(raw) {
    let q = String(raw || "").toLowerCase().replace(/[’`´]/g, "'").replace(/[.…!«»"“”;:()]/g, " ").replace(/\s+/g, " ").trim(); const ask = /\?\s*$/.test(q);
    q = q.replace(/\?/g, " ").replace(FR_SVP, " ").replace(/\s+/g, " ").trim().replace(/^(?:(?:ok|oui|alors|bon|euh|excuse-moi|excusez-moi|pardon|dis|hé|hey|bonjour|salut|et|mais|non|profe)[\s,]+)+(?=\S)/, "").replace(/[\s,]+profe$/, "").replace(/^(?:(?:est-ce que )?tu peux me dire|peux-tu me dire|dis-moi|je voudrais savoir|je veux savoir|tu sais|une question)[\s,]+/, "").trim();
    if (!q || q.length > 220) return null; const n = q.split(" ").length; let m;
    const CAN = "(?:(?:est-ce que )?(?:tu peux|tu pourrais|vous pouvez|vous pourriez|on peut|on pourrait)|peux-tu|pourrais-tu|pouvez-vous|est-ce qu'on peut|je veux que tu|je voudrais que tu)";
    const st = (key, note) => ({ k: "style", key, note: note != null ? note : (AI_STYLE.find((x) => x[1] === key) || [])[2] || "", text: raw });
    const tidy = (x) => String(x || "").trim().replace(/^(?:le mot|le verbe|l'expression|la phrase|l'adjectif)\s+/, "").replace(/\s+en (?:anglais|français)$/, "").trim();
    const mean = (x) => { x = tidy(x); return !x || /^(?:ça|cela|ceci|c'|tu)$/.test(x) ? { k: "that", how: "en" } : { k: "mean", w: x }; };
    if (/^(?:arrête|arrêtons|on arrête|stop|laisse tomber|laissons tomber|annule|oublie|ça suffit|j'ai fini|on a fini|c'est fini)(?: (?:tout|ça|là|maintenant|l'exercice|l'activité|cet exercice))*$/.test(q)) return { k: "stop", bye: false };
    if (/^(?:pas maintenant|plus tard|une autre fois|un autre jour|on (?:se )?(?:re)?parle (?:plus tard|demain)|à plus tard)$/.test(q)) return { k: "stop", bye: true };
    if (/^(?:(?:donne-moi|je veux|montre-moi|fais-moi) )?(?:mon|le|un) (?:résumé|bilan)(?: de (?:l'appel|mon appel|la séance|la conversation|la leçon))?$|^mes corrections(?: de l'appel)?$|^comment (?:je m'en suis sortie?|j'ai fait)$/.test(q)) return { k: "review" };
    if (n <= 16 && /^(?:je (?:ne )?suis pas d'accord|(?:ce n'est|c'est) pas (?:vrai|ça|correct|juste|exact)|c'est faux|tu (?:te trompes|as tort)|vous (?:vous trompez|avez tort)|pourquoi (?:est-ce que )?tu (?:me )?(?:dis|insistes|répètes))/.test(q)) return { k: "disagree" };
    if (n <= 11 && (new RegExp("^" + CAN + " (?:me |le |la )?(?:répéter|redire)(?: .*)?$").test(q) || /^(?:répète|répétez|redis|redites)(?:-le|-la|-moi)?(?: (?:ça|cela|la question|la phrase|encore|une fois|encore une fois|plus lentement|lentement))*$|^(?:encore(?: une fois)?|une fois de plus)$/.test(q))) return { k: "rep" };
    if (n <= 16 && /(?:pratiquer|apprendre|étudier|améliorer|enseigner|travailler)(?: (?:mon|l'|un peu d'|un peu|plus))? ?(?:mon |l'|d')?anglais/.test(q)) return { k: "learnEn" };
    if (n <= 16 && /(?:^|\s)(?:explique|expliquer|expliques|expliquez|explication)(?:-moi)?(?:\s+\S+){0,6}\s+en anglais/.test(q)) return { k: "expEn" };
    if (n <= 14 && /(?:^|\s)(?:parle|parler|parles|parlons|parlez|continuer|continue|continuons|passons|passer)(?:-moi)?(?: (?:un peu|plus|avec moi|avec toi|maintenant|à l'|tout))* ?(?:en |l')?anglais(?: maintenant)?$/.test(q)) return st("en");
    if (n <= 10 && (/(?:seulement|uniquement|juste|que) (?:en )?français|^(?:plus|pas|sans) (?:d')?anglais/.test(q) || /^(?:parle|parlons|parlez|on parle)(?:-moi)? (?:seulement )?(?:en )?français/.test(q))) return st("es");
    if (new RegExp("^(?:" + CAN + " )?(?:me )?(?:traduis|traduire|traduisez)(?:-moi)?(?: (?:ça|cela|la phrase|cette phrase|la question))?(?: en anglais)?$").test(q) || /^(?:qu'est-ce que (?:ça|cela) (?:veut dire|signifie)|qu'est-ce que tu (?:as dit|dis|viens de dire|veux dire)|ça veut dire quoi(?: ça)?|que veut dire ça|c'est quoi ça|tu as dit quoi|tu veux dire quoi|en anglais|(?:dis|redis|dis-le|dis-moi ça|répète) en anglais|et en anglais)$/.test(q)) return { k: "that", how: "en" };
    if (/^(?:explique|expliquez)(?:-moi)?(?: (?:ça|cela|encore|encore une fois|mieux|autrement|plus simplement))*$/.test(q) || new RegExp("^" + CAN + " (?:m'|me )?(?:l')?expliquer(?: (?:ça|cela|encore|mieux|autrement))*$").test(q)) return { k: "that", how: "explain" };
    if (/^(?:je (?:ne )?(?:te )?comprends (?:pas|rien)|je n'ai (?:pas|rien) (?:bien )?compris|j'ai (?:pas|rien) (?:bien )?compris|pas compris|je (?:ne )?sais pas ce que ça veut dire|je suis perdue?|quoi|hein|comment ça)(?: (?:du tout|bien|ça|la question|la phrase|ce que tu (?:dis|as dit)))*$/.test(q)) return { k: "that", how: "lost" };
    if ((m = /^(?:que|qu'est-ce que) (?:veut dire|veulent dire|signifie|signifient)\s+(.+)$/.exec(q)) || (m = /^(?:que veut dire|qu'est-ce que|ça veut dire quoi|c'est quoi) (.+?) (?:veut dire|veulent dire|signifie|en anglais)$/.exec(q)) || (m = /^(.+?),? (?:ça )?(?:veut dire quoi|signifie quoi|qu'est-ce que ça veut dire)$/.exec(q)) || (m = /^(?:ça veut dire quoi|qu'est-ce que ça veut dire),? (.+)$/.exec(q)) || (m = /^(?:quel(?:le)? est|c'est quoi) (?:le sens|la signification|la définition|la traduction) (?:de |du |d')(.+)$/.exec(q)) || (m = /^comment (?:dit-on|on dit|est-ce qu'on dit|tu dis|se dit|dire) (.+) en anglais$/.exec(q)) || (m = /^(?:traduis|traduire)(?:-moi)? (.+)$/.exec(q)) || (n <= 9 && (m = /^(.+?) en anglais$/.exec(q)) && !/^(?:parle|dis|répète|explique|on|je|tu)\b/.test(m[1]))) return mean(m[1]);
    if ((m = /^comment (?:dit-on|on dit|est-ce qu'on dit|je dis|tu dis|se dit|dire|on peut dire) (.+)$/.exec(q)) || (m = /^on dit comment (.+)$/.exec(q)) || (m = /^(.+),? (?:on dit comment|comment on dit|ça se dit comment)(?: en français)?$/.exec(q))) { const w = tidy(m[1]); if (w && !/^ça$/.test(w)) return aiIsEs(w) && !looksEnglish(w) && !/^to /.test(w) ? { k: "mean", w } : { k: "say", w }; }
    if (!/conjugu|pratiqu|tradui|exercice/.test(q)) {
      if ((m = /^(?:(?:je veux|je voudrais|j'aimerais|on peut|on pourrait|est-ce qu'on peut|tu peux) )?(?:changer|changeons|change|on change) (?:de |le )?(?:sujet|thème|conversation)(?: ?,? ?(?:et )?(?:parlons|parler|on parle) (?:de |du |des |d')(.+))?$/.exec(q)) || /^(?:un )?autre (?:sujet|thème|chose)$|^(?:parlons|on parle|je veux parler|parler) d'autre chose$/.test(q)) return { k: "topic", to: (m && m[1] || "").trim() };
      if ((m = /^(?:parlons|parle-moi|discutons|on parle|on peut parler|on pourrait parler|je veux parler|je voudrais parler|j'aimerais parler|j'ai envie de parler|est-ce qu'on peut parler)(?: un peu)?(?: maintenant)? (de la |de l'|du |des |de |d'|sur )(.+)$/.exec(q))) { const p = m[1], x = m[2].replace(/\s+(?:maintenant|un peu|aujourd'hui)$/, "").trim(); if (x && !/^(?:moi|toi|ça|cela)$/.test(x)) return { k: "topic", to: (p === "de la " ? "la " : p === "de l'" ? "l'" : p === "du " ? "le " : p === "des " ? "les " : "") + x }; } }
    if (n <= 14) {
      if (/^(?:pose-moi|posez-moi|interroge-moi|teste-moi)(?: |$)/.test(q) || new RegExp("^" + CAN + " me poser .*question").test(q)) return st("ask");
      if (/raconte(?:r|z)?(?:-moi)?.*(?:histoire|conte|anecdote)/.test(q)) return st("story");
      if (/(?:plus lentement|moins vite|plus doucement)$/.test(q) && n <= 9) return st("slow");
      if (/(?:ne )?me corrige[sz]? (?:pas|plus)|arrête de (?:me )?corriger|(?:pas|plus|sans|moins|trop) (?:de |d')?corrections?|corrige[- ]moi moins|tu me corriges (?:trop|tout le temps)/.test(q)) return st("cl");
      if (/corrige(?:z)?-moi|corrige (?:mes|toutes mes|ma)|(?:peux|pourrais|peux-tu|voudrais|veux) (?:que tu )?me corrige[rs]/.test(q)) return st("cm");
      if (/laisse-moi parler|je veux parler plus/.test(q)) return st("lm");
      if (/réponses? plus courtes?|sois brefs?|sois brève|moins de texte/.test(q)) return st("sh");
      if (/plus (?:simple|simplement|facile)(?: |$)/.test(q) && n <= 9) return st("ez");
      if (/plus (?:difficile|avancé|compliqué)(?: |$)/.test(q) && n <= 9) return st("hd");
      if (/(?:juste|seulement|simplement) (?:parler|discuter|bavarder)|(?:je veux|je voudrais) (?:juste|seulement|simplement) (?:parler|discuter)|on (?:peut )?(?:juste )?bavarder?/.test(q)) return st("ch"); }
    if (ask || /^(?:que|qu'|quoi|quel|quelle|quels|quelles|qui|comment|pourquoi|où|quand|combien|est-ce)(?=[\s'-])/.test(q) || /^(?:as-tu|es-tu|aimes-tu|connais-tu|peux-tu|sais-tu|penses-tu)\b/.test(q)) return { k: "q", fr: 1 };
    return null;
  }
  window.__frIntent = (t) => frIntent(t);
'''
_i = s.find("\n  /* French requests: the same answers as the English ones")
if _i >= 0: s = s[:_i] + s[s.index("  window.__frIntent = (t) => frIntent(t);\n", _i) + len("  window.__frIntent = (t) => frIntent(t);\n") - 1:]
_at = "\n  function aiIntent(text) {\n"
if s.count(_at) != 1: stop("engine_chat: aiIntent moved")
s = s.replace(_at, INTENT.rstrip("\n") + _at)
once("  function aiIntent(text) {\n", "    let frQ = null; try { const I0 = frIntent(text); if (I0 && I0.k !== \"q\") return I0; frQ = I0; } catch (e) {}\n")
tx("|me recomiendas|recomi[eé]ndame)\\b/.test(q)) return { k: \"q\" };", "|me recomiendas|recomi[eé]ndame)\\b/.test(q) || frQ) return { k: \"q\" };")
# a topic the learner is asked for, said in French («de la musique»)
tx(r'to: aiTopic(q.replace(/^(?:de|del|sobre|about|of)\s+/, "")) || q };', r'''to: aiTopic(q.replace(/^(?:parlons |je veux parler |on peut parler )?(?:de la |du |des |de l['’]|about |of |de |d['’])/, (p) => (/ ?de la $/.test(p) ? "la " : / ?du $/.test(p) ? "le " : / ?des $/.test(p) ? "les " : /l['’]$/.test(p) ? "l'" : ""))) || q };''')
tx("!/^(?:no|s[ií]|yes|ok|vale)$/.test(q)", "!/^(?:non|no|oui|yes|ok|d['’]accord|je (?:ne )?sais pas)$/.test(q)")
tx('return { reply: call ? "Bien sûr. " + L.es', 'L.es = L.es.replace(/^(?:Bien sûr(?: :|\\.) *«?)+/, ""); return { reply: call ? "Bien sûr. " + L.es')
tx('es.replace("!", ", " + TS.lname + "!")', 'es.replace(/\\s*!/, ", " + TS.lname + " !")')
# a word of the lessons is French even when English has it too («long», «plat»); a name inside a sentence is a name («Paris»)
tx("      if (LX && LX.common.has(nn) && !(nn.length >= 5", '      if (typeof TG !== "undefined" && TG[lw]) { esw.push(w); return; } if (/^[A-ZÀ-ÖØ-ÞŒ]/.test(w) && (ws.indexOf(w) > 0 || /^(?:paris|lyon|nice|lille|nantes|tours|cannes|nancy|metz|bordeaux|marseille)$/.test(nn))) { caps.push(w); return; } if (/^taxis?$/.test(nn)) { esw.push(w); return; }\n      if (LX && LX.common.has(nn) && !(nn.length >= 5')
# an apostrophe holds two French words together: «j'ai» must not come back as «j ai» in a correction
s = re.sub(r"const cxTok = \(s\) => [^\n]*", lambda m: """const cxTok = (s) => String(s || "").replace(/’/g, "'").match(/[A-Za-zÀ-ÖØ-öø-ÿŒœ]+['-]?|\\d+/g) || [];
  const cxW = (w) => String(w).replace(/['-]$/, "").toLowerCase(), cxJoin = (a) => a.join(" ").replace(/([A-Za-zÀ-ÿ]['-]) /g, "$1");""", s, count=1)
_i = s.index("  const cxW = (w)"); _j = s.index("\n", _i); s = s[:_j] + s[_j:].replace(s[_i-1:_j], "", 1)   # a re-run writes the second line again: keep one
s = re.sub(r"const re = /\[[^\]]*\]\+(?:\['-\]\?)?\|\\d\+/g; let mm;", lambda m: "const re = /[A-Za-zÀ-ÖØ-öø-ÿŒœ]+['-]?|\\d+/g; let mm;", s, count=1)
tx("const F = cxTok(f.from).map((x) => x.toLowerCase());", "const F = cxTok(f.from).map(cxW);")
tx("F.every((x, j) => T[i + j].toLowerCase() === x)", "F.every((x, j) => cxW(T[i + j]) === x)")
tx("const a = s1 - s0 <= 7 ? s0 : Math.max(s0, at - 2), b = s1 - s0 <= 7 ? s1 : Math.min(s1, at + n + 2);",
   "const a = s1 - s0 <= 7 ? s0 : Math.max(s0, at - 2); let b = s1 - s0 <= 7 ? s1 : Math.min(s1, at + n + 2); while (b < s1 && /^(?:au|aux|à|a|de|du|des|d'|l'|le|la|les|un|une|mon|ma|mes|ton|ta|tes|son|sa|ses|en|dans|sur|chez|avec|pour|et|que|qu')$/i.test(T[b - 1])) b++; /* never stop on «au», «la»… */")
tx('return { wrong: cap(T.slice(a, b).join(" "), 0), right: cap(R.join(" "), 0) };', "return { wrong: cap(cxJoin(T.slice(a, b)), 0), right: cap(cxJoin(R), 0) };")
tx("return cxTok(s).map((w) => sounds(w)).filter(Boolean);", "return cxTok(s).map((w) => sounds(cxW(w))).filter(Boolean);")
if _miss: stop("engine_chat: not found any more:\n  " + "\n  ".join(x[:200] for x in _miss))
