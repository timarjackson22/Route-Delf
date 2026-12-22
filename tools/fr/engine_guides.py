# Grammar guides, cheat sheets and the topic words that lead to them (run by practice.py: sub, rx, data, content, s are there)
GD = content.guides()
data("GUIDES", GD)
if GD:
    import re as _re
    # id: words in a question or an explanation that point to the guide; what Profe hears for it; hint; icon.  First match wins: the most precise first.
    GK = [
        ("temps-passes", r"imparfait|imperfect|plus-que-parfait|pluperfect|used to", "past tenses?|tenses of the past|temps du passe|(the )?(passe compose )?(vs|versus|or|ou|and|et) imparfait|imparfait|imperfect|plus que parfait|pluperfect", "Racontez-vous un événement ou le décor ?", "⏳"),
        ("passe-compose", r"pass[eé] compos[eé]|auxiliary|avoir or être|être verbs|DR ?MRS|VANDERTRAMP", "passe compose|perfect( tense)?|avoir or etre|auxiliaries", "Au passé composé : avoir ou être ?", "📸"),
        ("discours-rapporte", r"reported speech|indirect speech|discours (rapport|indirect)", "reported speech|indirect speech|discours (rapporte|indirect)", "Au discours rapporté, le temps change-t-il ?", "💬"),
        ("futur-conditionnel", r"\bfutur\b|future|conditional|conditionnel|si[- ]clause", "(the )?future( tense)?|(the )?conditional|(le )?futur( simple| proche)?|(le )?conditionnel|si clauses?", "Futur ou conditionnel ?", "🔮"),
        ("subjonctif", r"subjonctif|subjunctive", "(the )?subjunctive|(le )?subjonctif", "Après cette expression, faut-il le subjonctif ?", "🌠"),
        ("passif-participes", r"passive|passif|participe pr[eé]sent|g[eé]rondif|gerund|participle", "passive( voice)?|(voix )?passive?|participles?|participes?|gerund|gerondif", "Est-ce que le sujet fait l'action ou la subit ?", "🏗️"),
        ("relatifs", r"relative pronoun|\bdont\b|lequel|qui (or|vs|ou) que", "relative (pronouns?|clauses?)|(pronoms )?relatifs?|dont|qui (or|vs|ou) que", "Qui, que, où ou dont ?", "🔗"),
        ("verbes-prepositions", r"verb \+ preposition|(à|de) \+ infinitive|takes (à|de)\b", "verbs? (with|and|plus) prepositions?|verbes? et prepositions?", "Ce verbe demande-t-il à, de ou rien ?", "🧲"),
        ("prepositions", r"preposition|\bchez\b|countries", "prepositions?|chez|countries and cities", "Quelle préposition va avec ce lieu ?", "🧭"),
        ("comparer", r"compar|superlat|meilleur|mieux", "comparisons?|comparatives?|superlatives?|comparer|comparaisons?", "Plus, moins ou aussi ?", "⚖️"),
        ("connecteurs", r"connector|connecteur|linking word|conjunction", "connectors|linking words|connecteurs|mots de liaison", "Quel mot relie ces deux idées ?", "🧩"),
        ("questions-negation", r"question|est-ce que|negati|ne … pas|n[eé]gation", "questions?|negation|negatives?|est ce que|asking questions", "Où se place « ne … pas » ?", "❓"),
        ("pronoms", r"pronoun|pronom|reflexive|\blui\b|\bleur\b", "pronouns?|pronoms?|y and en|reflexive verbs|verbes pronominaux", "Quel pronom remplace ce mot ?", "👥"),
        ("adjectifs", r"adjecti|agree", "adjectives?|adjectifs?|agreement", "Avec quel nom cet adjectif s'accorde-t-il ?", "🎨"),
        ("articles", r"article|partitive|\bdu\b.*\bdes\b", "articles?|partitives?|partitifs?", "Le, un, du ou de ?", "👉"),
        ("genre-nombre", r"gender|genre|masculine|feminine|plural|singular", "gender|genre|plurals?|pluriel|nouns?|noms|masculine (and|or) feminine", "Masculin ou féminin ? Singulier ou pluriel ?", "🏷️"),
        ("prononciation", r"pronunc|pronon|liaison|silent|accent|sound", "pronunciation|prononciation|liaison|accents|sounds", "Quelle lettre ne se prononce pas ?", "🗣️"),
        ("present", r"conjug|present tense|\bpr[eé]sent\b|ending|with «(je|tu|il|nous|vous|ils)»", "(the )?present( tense)?|(le )?present|conjugations?|conjugaisons?", "Quelle terminaison va avec ce sujet ?", "⚙️"),
    ]
    have = {g["id"] for g in GD}; assert have == {k[0] for k in GK}, have ^ {k[0] for k in GK}
    J = lambda x: json.dumps(x, ensure_ascii=False)
    R = lambda p: "/" + p.replace("/", "\\/") + "/i"
    rx(r"  const GUIDE_KEYS = \{.*?\};", "  const GUIDE_KEYS = { " + ", ".join(J(i) + ": " + R(p) for i, p, *_ in GK) + " };", 'GUIDE_KEYS = { "temps-passes"')
    rx(r"    const PXG = \[\[.*?\]\];", "    const PXG = [" + ", ".join("[" + J(i) + ", " + R(p) + "]" for i, p, *_ in GK) + "];", 'PXG = [["temps-passes"')
    rx(r"  const PV_TOPIC = \[\[.*?\]\];", "  const PV_TOPIC = [" + ", ".join(J([v, i]) for i, _, v, *_ in GK) + "];", 'PV_TOPIC = [["past tenses?|tenses')
    rx(r"  const CX_TOP = \[\[.*?\]\];", "  const CX_TOP = [" + ", ".join("[" + R(p) + ", " + J(["guia-" + i]) + ", " + J(h) + "]" for i, p, _, h, _ in GK) + "];", 'CX_TOP = [[/imparfait')
    CHD = content.load("cheats")["CH"] if os.path.exists(os.path.join(HERE, "cheats.py")) else {}
    rx(r"  const CH_EXTRA = \{\n.*?\n  \};", "  const CH_EXTRA = {\n    /* Route DELF: tools/fr/cheats.py */\n" + ",\n".join("    " + J(i) + ": " + J(CHD[i]) for i, *_ in GK if i in CHD) + "\n  };", "Route DELF: tools/fr/cheats.py")
    rx(r"  const CH_TOPIC_IC = \{.*?\};", "  const CH_TOPIC_IC = { " + ", ".join(J(i) + ": " + J(ic) for i, _, _, _, ic in GK) + " };", 'CH_TOPIC_IC = { "temps-passes"')
    sub("The big topics that trip learners up, explained in depth, each with 38 practice items and explanations.", "The big topics that trip learners up, explained in depth across the levels, each with 38 practice items and explanations.")
    s = s.replace("Guías de gramática</p>", "Guides de grammaire</p>").replace('"", "Chuletas") +', '"", "Fiches de révision") +')
# Library › Websites: official and well-known French resources
rx(r"  const RESOURCES = \[\n.*?\n  \];", """  const RESOURCES = [
    ["https://www.france-education-international.fr/en/diplome/delf-tout-public", "DELF · France Éducation international", "The exam board: dates, centres, official sample papers for every level."],
    ["https://www.france-education-international.fr/en/diplome/dalf", "DALF · France Éducation international", "The C1 and C2 diplomas: format and sample papers."],
    ["https://apprendre.tv5monde.com", "TV5MONDE · Apprendre le français", "Free video exercises from A1 to B2, from the French-language channel."],
    ["https://francaisfacile.rfi.fr", "RFI · Français facile", "The day's news in clear French, with the text, and listening exercises."],
    ["https://www.larousse.fr/dictionnaires/francais", "Larousse", "A classic French dictionary, also French–English."],
    ["https://www.cnrtl.fr/definition/", "CNRTL", "The great scholarly dictionary of French, with word histories. For B2 and up."],
    ["https://vitrinelinguistique.oqlf.gouv.qc.ca", "Vitrine linguistique · OQLF", "Québec's official language guide: usage, spelling, Québec words."],
    ["https://www.wordreference.com/fren/", "WordReference", "French–English dictionary with forums about usage."],
  ];""", "Free video exercises from A1 to B2")
# answers in the verb practice count for the French guides
rx(r'  const TM_TENSE = \{.*?\};', '  const TM_TENSE = { pres: "guia-present", fut: "guia-futur-conditionnel", cond: "guia-futur-conditionnel", impf: "guia-temps-passes", pret: "guia-temps-passes", ps: "guia-temps-passes", perf: "guia-passe-compose", plusc: "guia-temps-passes", subj: "guia-subjonctif", imp: "guia-present", pp: "guia-passe-compose" };', 'pres: "guia-present"')
sub("|guia-subjuntivo)$/.test(r)) return \"psubj\"", "|guia-subjonctif)$/.test(r)) return \"psubj\"")
