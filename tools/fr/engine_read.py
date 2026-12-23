# Route DELF · engine patches for Read & Listen, tap-a-word and Verbatim (run by practice.py: uses sub() and rx())
# ---- the little words and the phrases of French
rx(r'const CFN = \{ y: "and".*?\n[^\n]*?\n[^\n]*?\};', '''const CFN = { /* fr */ et: "and", ou: "or", mais: "but", que: "that", qu: "that", qui: "who", de: "of, from", d: "of", du: "of the", des: "some, of the", "à": "to, at", au: "to the, at the", aux: "to the, at the", en: "in, on", avec: "with", sans: "without", pour: "for, to", par: "by", dans: "in", sur: "on", sous: "under", chez: "at", le: "the", la: "the", l: "the", les: "the", un: "a, an", une: "a, an",
    me: "me, myself", m: "me, myself", te: "you, yourself", t: "you, yourself", se: "himself, herself, themselves", s: "himself, herself, themselves", mon: "my", ma: "my", mes: "my", ton: "your", ta: "your", tes: "your", son: "his, her", sa: "his, her", ses: "his, her", notre: "our", nos: "our", votre: "your", vos: "your", leur: "their", leurs: "their",
    je: "I", j: "I", tu: "you", il: "he, it", elle: "she, it", on: "we", nous: "we, us", vous: "you", ils: "they", elles: "they", ne: "not", n: "not", pas: "not", non: "no", oui: "yes", si: "if", "très": "very", plus: "more", aussi: "also, too", c: "it", ce: "it, this", est: "is", sont: "are", comme: "like, as", quand: "when", "où": "where", cet: "this", cette: "this", ces: "these", jamais: "never", toujours: "always", rien: "nothing", tout: "everything, all", beaucoup: "a lot", peu: "little" };''', "const CFN = { /* fr */")
rx(r'const CPH_RAW = "me llamo=.*?";\n', '''const CPH_RAW = /* fr */ "je m appelle=my name is|tu t appelles=your name is|s appelle=is called|avoir * ans=* years old|il y a=there is|il n y a pas=there is no|est ce que=question marker|qu est ce que=what|s il vous plaît=please|s il te plaît=please|" +
    "le matin=in the morning|l après midi=in the afternoon|le soir=in the evening|ce matin=this morning|cet après midi=this afternoon|ce soir=this evening|aujourd hui=today|à demain=see you tomorrow|à bientôt=see you soon|au revoir=goodbye|bonne journée=have a good day|bonne soirée=have a good evening|" +
    "tous les jours=every day|le week end dernier=last weekend|le week end prochain=next weekend|le week end=at the weekend|week end=weekend|la fin de semaine=the weekend|fin de semaine=weekend|la semaine prochaine=next week|la semaine dernière=last week|l année prochaine=next year|l année dernière=last year|d abord=first|tout droit=straight on|à gauche=on the left|à droite=on the right|" +
    "à côté de=next to|à côté du=next to|à côté d=next to|en face de=opposite|en face du=opposite|près de=near|près du=near|loin de=far from|loin du=far from|au coin de=on the corner of|chez moi=at my place|à pied=on foot|un peu de=a little|beaucoup de=a lot of|pas de=no|pas du tout=not at all|" +
    "je voudrais=I'd like|c est combien=how much is it|ça fait combien=how much does that come to|par carte=by card|en espèces=in cash|plat du jour=today's special|petit déjeuner=breakfast|prendre le petit déjeuner=have breakfast|salle de bains=bathroom|rez de chaussée=ground floor|arrêt de bus=bus stop|jus d orange=orange juice|" +
    "il fait très froid=it's very cold|il fait très chaud=it's very hot|il fait moins=it's minus|tourner à droite=turn right|tourner à gauche=turn left|il fait beau=the weather is nice|il fait mauvais=the weather is bad|il fait chaud=it's hot|il fait froid=it's cold|il pleut=it's raining|il neige=it's snowing|faire du sport=do sport|faire du vélo=cycle|faire de la randonnée=go hiking|faire les courses=do the shopping|faire la cuisine=cook|jouer de la=play the|jouer du=play the|jouer au=play|" +
    "rendre visite à=visit|partir en vacances=go on holiday|et demie=half past|et quart=quarter past|moins le quart=quarter to|combien de=how many|à quelle heure=at what time|ça va=how are you|moi c est=I'm|parce que=because|grands parents=grandparents|grand père=grandfather|grand mère=grandmother|se lever=get up|se coucher=go to bed|se réveiller=wake up|se doucher=have a shower|s habiller=get dressed|s appeler=be called|états unis=United States|quatre vingts=eighty|à vendre=for sale";
''', "const CPH_RAW = /* fr */")
sub('''es = String(es).toLowerCase().replace(/\\s*\\(.*?\\)\\s*/g, " ").replace(/\\s+/g, " ").trim(); en = String(en).split(/;/)[0]''',
    '''es = String(es).toLowerCase().replace(/\\s*\\(.*?\\)\\s*/g, " ").replace(/['’-]/g, " ").replace(/\\s+/g, " ").trim(); en = String(en).split(/;/)[0]''')
sub('''      if (pt.length === 1) { if (/se$/.test(pt[0]) && CVL.has(pt[0].slice(0, -2))) pt = ["R", "V:" + pt[0].slice(0, -2)]; else if (/(ar|er|ir|ír)$/.test(pt[0]) && /\\s/.test(en.replace(/^to /, ""))) pt = ["V:" + pt[0]]; else return; }
      else if (/se$/.test(pt[0]) && CVL.has(pt[0].slice(0, -2))) pt = ["R", "V:" + pt[0].slice(0, -2)].concat(pt.slice(1));
      else if (/(ar|er|ir|ír)$/.test(pt[0]) && CVL.has(pt[0])) pt[0] = "V:" + pt[0];
      if (!sure && /^(el|la|los|las|un|una|unos|unas)$/.test(pt[0])) return;''',
    '''      if (pt.length === 1) { if (/(er|ir|re|oir)$/.test(pt[0]) && /\\s/.test(en.replace(/^to /, ""))) pt = ["V:" + pt[0]]; else return; }
      else if (/^(se|s)$/.test(pt[0]) && CVL.has(pt[1])) pt = ["R", "V:" + pt[1]].concat(pt.slice(2)); // se lever → me lève, se lève…
      else if (/(er|ir|re|oir)$/.test(pt[0]) && CVL.has(pt[0])) pt[0] = "V:" + pt[0];
      if (!sure && /^(le|la|les|l|un|une|des)$/.test(pt[0])) return;''')
sub('''if (p === "R") return /^(me|te|se|nos|os)$/.test(t);''', '''if (p === "R") return /^(me|te|se|nous|vous|m|t|s)$/.test(t);''')
sub('''if (p === "D") return /^(me|te|le|nos|os|les)$/.test(t);''', '''if (p === "D") return false; /* Route DELF: gustar-type verbs don't exist */''')
sub('''if (/^(me|te|se|nos|os)$/.test(toks[i])) keys.push("R"); if (/^(me|te|le|nos|os|les)$/.test(toks[i])) keys.push("D");
      if (/^(me|te|se|nos|os)$/.test(toks[i]) && i + 1 < toks.length)''', '''if (/^(me|te|se|nous|vous|m|t|s)$/.test(toks[i])) keys.push("R");
      if (/^(me|te|se|nous|vous|m|t|s)$/.test(toks[i]) && i + 1 < toks.length)''')
sub('''/^(el|la|los|las|un|una|unos|unas|de|del|a|al|y|e|o|u|en|que|con|se|me|te|le|lo|les|nos|os|mi|mis|tu|tus|su|sus|es|por|para|no|ni|si)$/.test(cNorm(''',
    '''/^(le|la|les|l|un|une|des|de|d|du|à|au|aux|et|ou|en|que|qu|avec|se|s|me|m|te|t|mon|ma|mes|ton|ta|tes|son|sa|ses|est|par|pour|ne|n|pas|si|c|ce|y)$/.test(cNorm(''')
sub('''/^(el|la|los|las|un|una|unos|unas|de|del|al|mi|mis|tu|tus|su|sus|este|esta|estos|estas|ese|esa|esos|esas|nuestro|nuestra|cada|otro|otra|mucho|mucha|muchos|muchas|poco|poca|varios|varias|sin|con|en|por|para)$/.test(cx.prev)''',
    '''/^(le|la|les|l|un|une|des|de|d|du|au|aux|mon|ma|mes|ton|ta|tes|son|sa|ses|ce|cet|cette|ces|notre|nos|votre|vos|leur|leurs|chaque|autre|sans|avec|en|par|pour)$/.test(cx.prev)''')
sub('''/^(yo|tú|él|ella|usted|nosotros|ellos|ellas|ustedes|no|se|me|te|lo|le|les|nos|que|ya|también|nunca|siempre)$/.test(cx.prev)''',
    '''/^(je|j|tu|il|elle|on|nous|vous|ils|elles|ne|n|se|s|me|m|te|t|qui)$/.test(cx.prev)''')
sub('''  function vcCtxRule(lw, near) { for''', '''  function vcCtxRule(lw, near) { return ""; /* Route DELF: context rules of the first engine: none for this language yet */ for''')
sub('''  function vMorph0(w) {
''', '''  function vMorph0(w) { return null; /* Route DELF: no small/big endings (-ito, -ón) */
''')
rx(r'const CUE_NAMES = new Set\(".*?"\.split\(" "\)\);', 'const CUE_NAMES = new Set("' + " ".join(sorted({n.lower() for n in NAMES} - {"petit", "marc", "nice", "tours", "saint", "roy", "brown"})) + ' fr-names".split(" "));', "fr-names")
# ---- the hub and the layouts
s = re.sub(r'" short A1 texts from " \+ countries \+ "[^"]*"', lambda m: '" short texts, A1 to C2, from " + countries + " places where people speak French: chats, announcements, emails, interviews, articles, opinions, stories. They come in the order of the lessons: each says which unit it follows. Every one can be read and heard; tap any word for its meaning. You can add texts of your own too.</p></header>"', s)   # pages built when only A1 had texts
for a, b in [
    ('<p class="eyebrow">Leer y escuchar</p>', '<p class="eyebrow">Lire et écouter</p>'),
    ('" texts from " + countries + " countries: chats, menus, announcements, weather alerts, lists, news, stories, podcasts and songs. Every one can be read and heard; tap any word for its meaning.</p></header>"',
     '" short texts, A1 to C2, from " + countries + " places where people speak French: chats, announcements, emails, interviews, articles, opinions, stories. They come in the order of the lessons: each says which unit it follows. Every one can be read and heard; tap any word for its meaning. You can add texts of your own too.</p></header>"'),
    ('x.country || "", "≈ " + minutes(x) + " min"].filter(Boolean).join(" · ")) + "</span></span>" + lhStatus(x)', 'x.country || "", x.u ? "after Unit " + x.u : "", "≈ " + minutes(x) + " min"].filter(Boolean).join(" · ")) + "</span></span>" + lhStatus(x)'),
    ('<p class="lh-empty">Nothing here yet at this level.</p>', '<p class="lh-empty">Nothing here yet at this level: the A1 texts are ready, the next levels are being written.</p>'),
    ('.filter((x) => RK === "all" || hubKind(x) === RK).sort(byLvl);\n', '.filter((x) => RK === "all" || hubKind(x) === RK).sort((a, b) => byLvl(a, b) || (a.u || 0) - (b.u || 0));\n'),
    ('new Date().toLocaleDateString("es-ES", { weekday: "long"', 'new Date().toLocaleDateString("fr-FR", { weekday: "long"'),
    ('p.toLocaleString(c === "€" ? "es-ES" : "en-US"', 'p.toLocaleString(c === "€" ? "fr-FR" : "en-US"'),
    ('who.join(", ") : "en línea"', 'who.join(", ") : "en ligne"'), ('pi === 0 ? x.day || "Hoy" : null', 'pi === 0 ? x.day || "Aujourd’hui" : null'),
    ('(i ? "respondió" : "publicó")', '(i ? "a répondu" : "a écrit")'), ('/^Asunto:/i', '/^Objet ?:/i'), ('</b> · para mí</span>', '</b> · à moi</span>'),
    ('esc(x.alertName || "Aviso")', 'esc(x.alertName || "Alerte")'), ('<span>Total aproximado</span>', '<span>Total</span>'),
    ('p.warn === true ? "Cuidado"', 'p.warn === true ? "Attention"'), ('p.tip === true ? "Consejo"', 'p.tip === true ? "Conseil"'),
    ('<small>Desde</small>', '<small>De</small>'), ('<small>Hasta</small>', '<small>À</small>'),
    ('<b>Noticias\' + (cty ? " de " + esc(cty) : "")', '<b>Actualités\' + (cty ? " · " + esc(cty) : "")'), ('<p class="rl-by">Redacción\'', '<p class="rl-by">La rédaction\''),
    ('<b>Noticiero\'', '<b>Le journal\''), ('</i>EN DIRECTO</span>', '</i>EN DIRECT</span>'), ('<b>Historia\' + (cty', '<b>Histoire\' + (cty'),
    ('<small>Cultura\' + (cty', '<small>Culture\' + (cty'), ('<small>Opinión</small>', '<small>Opinion</small>'), ('>— Fin —</p>', '>— Fin —</p>'), ('<span class="clabel">Coro</span>', '<span class="clabel">Refrain</span>'),
    ('<h2>Glosario <small', '<h2>Vocabulaire <small'), ('<h2>Comprensión <small class="lh-en">Questions', '<h2>Compréhension <small class="lh-en">Questions'), ('<h2>Dictado <small', '<h2>Dictée <small'),
    ('["weather", "Weather alerts"]', '["weather", "Weather"]'),
]: sub(a, b)
rx(r'const CATS = \{ story: \["Historias".*?\};', 'const CATS = { story: ["Histoires", "Histoire"], podcast: ["Podcasts", "Podcast"], news: ["Actualités", "Actualité"], history: ["Histoire", "Histoire"], culture: ["Culture", "Culture"], song: ["Chansons", "Chanson"], poem: ["Poèmes", "Poème"], reading: ["Lecture", "Lecture"] };', '["Histoires", "Histoire"]')
rx(r'const SUBS = \{ deportes: .*?\};', 'const SUBS = { deportes: "Sport", sociedad: "Société", negocios: "Économie", tiempo: "Météo", cultura: "Culture", tecnologia: "Technologie", salud: "Santé" };', 'deportes: "Sport"')
rx(r'const RL_FLAG = \{ "España".*?\};', 'const RL_FLAG = { "France": "🇫🇷", "Belgique": "🇧🇪", "Suisse": "🇨🇭", "Québec": "🇨🇦", "Canada": "🇨🇦", "Sénégal": "🇸🇳", "Côte d’Ivoire": "🇨🇮", "Maroc": "🇲🇦", "Haïti": "🇭🇹", "Luxembourg": "🇱🇺" };', 'const RL_FLAG = { "France"')
rx(r'return /f\[uú\]tbol\|partido.*?: "Sociedad"; \};', 'return /football|match|sport|équipe/.test(t) ? "Sport" : /météo|pluie|neige|soleil/.test(t) ? "Météo" : /prix|économ|marché|entreprise|banque/.test(t) ? "Économie" : /musique|cinéma|concert|musée|livre/.test(t) ? "Culture" : /santé|hôpital|médecin/.test(t) ? "Santé" : "Société"; };', '/football|match|sport|équipe/')
rx(r'\(buen\[oa\]s \(d\[ií\]as\|tardes\|noches\)\|hola\[,\.!\]\?\\s\|estas son las noticias\|bienvenid\)/i\.test\(f\) \|\| /noticias de \(la\|las\|esta\|hoy\)/i', '(bonjour|bonsoir|bienvenue|voici les titres)/i.test(f) || /(les titres|le journal) (de|du)/i', "voici les titres")
sub('if (pt[0] === "d" && pt.length === 2) {', 'if (false) { /* gustar-type verbs */')
sub('&& !(toks[i] in CFN) && i + 1 < ws.length && single(i + 1)', '&& !(toks[i] in CFN) && !TG[toks[i]] && i + 1 < ws.length && single(i + 1)')
# French texts keep their own quotation marks « … »
sub('{ t.nodeValue = t.nodeValue.replace(/«\\s?/g, "“").replace(/\\s?»/g, "”"); return false; }', 'return false; /* Route DELF: « … » are the quotation marks of the language */')

sub("/^\\s*(Publicado por|Respuesta de|Posted by|Reply from)", "/^\\s*(Publi[ée]e? par|Réponse de|Posted by|Reply from)")
