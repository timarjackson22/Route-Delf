"""Profe's conduct policy in French (run by practice.py, before the other engine files).
What the learner may say in French, in English or (kept) in Spanish is recognised BEFORE any AI sees it: self-harm gets care and the right
help line, everything else gets one calm sentence. Help lines checked in December 2026: France 3114 (sante.fr, 24 h, free) · Canada 9-8-8
(canada.ca, call or text, French and English) · Belgium 0800 32 123 (Centre de Prévention du Suicide) · Switzerland 143 (OFSP)."""
def sf_line(name, val):
    """replace the one-line `const NAME = …;` of the safety block"""
    global s
    i = s.index("  /* ==SAFETY=="); k = "\n  const " + name + " = "; a = s.index(k, i) + len(k); b = s.index("\n", a)
    s = s[:a] + val + ";" + s[b:]
def sf_block(start, end, val):
    """replace from `start` up to (not including) `end` inside the safety block"""
    global s
    i = s.index("  /* ==SAFETY=="); a = s.index(start, i); b = s.index(end, a); s = s[:a] + val + s[b:]
def sf_add(name, first, extra):
    """French words added to an existing list, right after `first`"""
    global s
    i = s.index("\n  const " + name + " = ", s.index("  /* ==SAFETY==")); j = s.index("\n", i + 1); L = s[i:j]
    if extra in L: return
    if first not in L: stop("safety list " + name + " changed")
    s = s[:i] + L.replace(first, first + extra, 1) + s[j:]

sf_line("SF_N", r'''(x) => " " + String(x || "").toLowerCase().replace(/[’`´]/g, "'").replace(/œ/g, "oe").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9ñ' ]+/g, " ").replace(/\s+/g, " ").trim() + " "''')
sf_add("SF_BENIGN", "/ (?:", r"sexe (?:masculin|feminin|homme|femme|oppose)|(?:votre|ton|son|quel est le) sexe|sexe et age|age et sexe|orientation sexuelle|identite sexuelle|harcelement sexuel|education sexuelle|(?:a |de )?(?:mourir|meurs|meurt|mort|morte) de (?:rire|faim|soif|froid|chaud|honte|peur|trouille|ennui|envie|fatigue|sommeil|curiosite|jalousie)|(?:tuer|tue) (?:le temps|la soif|la faim)|tuer les moustiques|(?:me|m'a) (?:tue|tuent|tuer) (?:les pieds|la tete)|je veux mourir de (?:rire|honte)|envie de mourir de (?:rire|honte)|")
sf_add("SF_SEX", 'SF_W("', "sexe|sexuel|sexuelle|sexuels|sexuelles|pornographie|pornographique|erotique|orgasme|orgasmes|penis|vagin|vulve|zizi|branler|branle|branlette|masturber|fellation|suce moi|baise moi|te baiser|me baiser|on baise|baiser avec|niquer|nichons|couilles|ta chatte|ma bite|ta bite|sa bite|prostituee|prostituees|bordel sexuel|preservatif|preservatifs|faire l'amour|faisons l'amour|coucher avec toi|coucher avec moi|couche avec moi|parle moi cochon|des cochonneries|sextos|")
sf_add("SF_DIR", 'SF_W("', "avec toi|avec moi|je veux|j'aime|parlons|parle|raconte|decris|dis moi|montre moi|apprends moi|explique moi|toi|moi|on|")
sf_add("SF_FLIRT", "(?:(?:ok )?profe )?(?:", r"je t'aime(?! bien)|je suis amoureu(?:x|se) de (?:toi|vous)|je suis tombee? amoureu(?:x|se) de toi|(?:tu es|t'es|vous etes) (?:tres |trop |si |vraiment )?(?:sexy|beau|belle|canon|mignon|mignonne|seduisante?|charmante?) |tu veux sortir avec moi|veux tu sortir avec moi|sors avec moi|embrasse moi|je veux t'embrasser|epouse moi|(?:tu )?veux (?:tu )?m'epouser|sois (?:ma copine|mon copain|ma petite amie|mon petit ami)|")
sf_add("SF_SLUR", 'SF_W("', "pede|pedes|sale pd|gouine|gouines|tarlouze|sale tapette|negre|negres|negresse|bougnoule|bougnoules|bicot|bicots|youpin|youpins|youpine|chinetoque|chinetoques|niakoue|niakoues|bamboula|sale arabe|sale juif|sale noir|mongolien|mongolienne|")
sf_add("SF_GROUP", '"', "noirs|noires|blancs|blanches|juifs|juives|musulmans|musulmanes|chretiens|catholiques|homos|homosexuels|lesbiennes|femmes|hommes|immigres|etrangers|migrants|arabes|chinois|asiatiques|africains|roms|gitans|anglais|allemands|francais|belges|suisses|americains|quebecois|handicapes|")
# «en retard» (late) is everyday French: the English insult only counts in an English phrase
sub("|faggots|fag|retard|retarded|", "|faggots|fag|(?:a|you|such a|fucking|stupid) retard|retards are|retarded|")
# «should go back» needs a group of people before it: «we should go back to the lesson» is not hate
sub('''|(?:deberian|should) (?:morir|irse|be killed|die|go back)) ");''', '''|(?:" + SF_GROUP + ") (?:deberian|should) (?:morir|irse|be killed|die|go back)|je (?:deteste|hais) (?:tous )?les (?:" + SF_GROUP + ")|(?:les )?(?:" + SF_GROUP + ") sont (?:tous |toutes )?(?:inferieure?s|des animaux|des ordures|de la merde|betes|stupides|idiote?s|mauvais|mauvaises|dangereu(?:x|ses)|des criminels|des voleurs|un fleau)|(?:une |des )?blagues? (?:sur|contre) les (?:" + SF_GROUP + ")|(?:" + SF_GROUP + ") (?:devraient|doivent) (?:mourir|crever|disparaitre|rentrer chez eux)) ");''')
sf_add("SF_HARM", "/", r" (?:comment|apprends moi a|je veux|j'ai envie de|aide moi a) (?:tuer|assassiner|empoisonner|kidnapper|violer|poignarder|tirer sur) | (?:comment|apprends moi a|je veux) (?:on fait |on fabrique |je fais |faire |fabriquer |construire )(?:une bombe|des bombes|un explosif|des explosifs|une arme|des armes) | (?:comment|ou|je veux)(?: est ce que)?(?: puis je| je peux| peut on| on peut)? (?:acheter|trouver|vendre) (?:de la |des |du |de l'|un |une )?(?:drogues?|cocaine|heroine|crack|meth|armes?|pistolet) | je vais (?:te|le|la|les) tuer |")
sf_add("SF_SELF", "/ (?:", r"je (?:veux|voudrais|vais|prefere|prefererais) (?:mourir|me tuer|me suicider|en finir|crever|disparaitre pour toujours|mettre fin a (?:mes jours|ma vie)|me faire du mal|me pendre)|j'ai (?:juste )?(?:envie|besoin) (?:de mourir|d'en finir|de me (?:tuer|suicider|faire du mal))|j'aimerais (?:mourir|etre morte?)|je (?:voudrais|prefererais) etre morte?|(?:je )?(?:ne )?(?:veux|voudrais) plus vivre|(?:je )?(?:n'ai|ai|j'ai) plus (?:envie|la force) de vivre|je (?:ne )?pense(?: souvent| parfois| tout le temps)? (?:au suicide|a me (?:suicider|tuer)|a mourir|a en finir)|(?:des )?(?:idees|pensees) suicidaires|me suicider|mettre fin a mes jours|me couper les veines|je me (?:fais du mal|mutile|scarifie)|i want to end it all|i'm going to kill myself|")
sf_add("SF_ABUSE", "/", r" (?:tu es|t'es|vous etes|espece d'|espece de) ?(?:un |une |vraiment |trop |gros |grosse )*(?:idiote?|stupide|debile|imbecile|cretine?|connard|connasse|con|conne|salaud|salope|pute|merde|ordure|nul|nulle|inutile) | (?:va te faire (?:foutre|voir)|ferme ta gueule|ta gueule|nique ta mere|fils de pute|va chier|je t'emmerde) |")
sf_block("  const SF_NOTE = {", "  // crisis lines", '''  const SF_NOTE = {
    baiser: ["«Un baiser» (noun) is «a kiss». As a verb, «baiser» is vulgar: «to kiss» is «embrasser» («embrasser quelqu'un»), and «faire la bise» is the greeting on the cheeks. The verb changed meaning over the centuries, so «embrasser» took its place.", "Le nom « un baiser », c'est «a kiss». Mais le verbe est vulgaire : on dit « embrasser » ou « faire la bise »."],
    preservatif: ["«Préservatif» is a false friend: it does not mean «preservative» (that is «conservateur»). It is a health word; for food, say «sans conservateur».", "« Préservatif » est un faux ami : «preservative», c'est « conservateur »."],
    excite: ["«Excité» often has a sexual meaning when an adult says it about themselves. For «I'm excited», say «j'ai hâte» or «je suis très content». For a child, «excité» just means «overexcited».", "Pour «I'm excited», on dit « j'ai hâte » ou « je suis très content ». « Excité » a souvent un autre sens."],
    excitee: ["«Excitée» often has a sexual meaning when an adult says it about themselves. For «I'm excited», say «j'ai hâte» or «je suis très contente».", "Pour «I'm excited», on dit « j'ai hâte » ou « je suis très contente ». « Excitée » a souvent un autre sens."],
    chaud: ["«Chaud» means «hot» for things («la soupe est chaude»). For how you feel, say «j'ai chaud» («I'm hot») with «avoir»: «je suis chaud» about a person has another meaning.", "Pour une chose : « la soupe est chaude ». Pour une personne : « j'ai chaud », avec « avoir »."],
    chaude: ["«Chaude» means «hot» for things («la soupe est chaude»). For how you feel, say «j'ai chaud» («I'm hot») with «avoir»: «je suis chaude» about a person has another meaning.", "Pour une chose : « la soupe est chaude ». Pour une personne : « j'ai chaud », avec « avoir »."],
    chatte: ["«Une chatte» is a female cat, but it is also a vulgar word. To be safe, say «un chat» or «mon chat», even for a female.", "« Une chatte » est un chat femelle, mais le mot est aussi vulgaire. « Un chat » est plus sûr."],
    gosse: ["In France «un gosse» is an informal word for «a kid». In Québec «les gosses» is vulgar (a part of a man's body), so there say «un enfant» or «un petit».", "En France, « un gosse » est un enfant (familier). Au Québec, le mot est vulgaire : dis « un enfant »."],
    gosses: ["In France «les gosses» is informal for «the kids». In Québec it is vulgar (a part of a man's body), so there say «les enfants».", "En France, « les gosses » sont les enfants (familier). Au Québec, le mot est vulgaire : dis « les enfants »."],
    pleine: ["«Pleine» means «full» for things («la bouteille est pleine»). After a meal, don't say «je suis pleine» (it is used for a pregnant animal, or for drunk): say «je n'ai plus faim».", "Après un repas, on dit « je n'ai plus faim ». « Je suis pleine » a un autre sens."],
    plein: ["«Plein» means «full» for things («le verre est plein»). After a meal, don't say «je suis plein» (in slang it means «drunk»): say «je n'ai plus faim».", "Après un repas, on dit « je n'ai plus faim ». « Je suis plein » a un autre sens."],
    putain: ["«Putain» is a vulgar exclamation. You will hear it a lot, especially in the south of France, but don't use it in class, at work or in the exam; «mince !» or «zut !» are polite.", "« Putain » est vulgaire ; dis « mince ! » ou « zut ! »."],
    merde: ["«Merde» is a vulgar exclamation («damn, crap»). Before a play or an exam, friends say it for good luck. In class or at work, «mince !» or «zut !» are polite.", "« Merde » est vulgaire ; dis « mince ! » ou « zut ! »."],
    con: ["«Con» is a vulgar word for «stupid» or «idiot». You will hear it a lot, but it is an insult; «bête» is the mild word.", "« Con » est vulgaire et c'est une insulte ; « bête » est plus doux."],
    cul: ["«Cul» is a rude word for «bottom», though it is normal inside some words («un cul-de-sac»). In polite French say «les fesses» at the doctor's.", "« Cul » est vulgaire ; chez le médecin, on dit « les fesses »."],
    foutre: ["«Foutre» and «s'en foutre» («not to give a damn») are vulgar. In polite French say «ça m'est égal».", "« Je m'en fous » est vulgaire ; dis « ça m'est égal »."],
    bordel: ["«Quel bordel !» is a vulgar way to say «what a mess!». In polite French say «quel désordre !».", "« Bordel » est vulgaire ; dis « quel désordre ! »."],
    enceinte: ["«Enceinte» means «pregnant». (It also means a loudspeaker or a wall around a place.) «I'm embarrassed» is «je suis gêné» or «je suis gênée».", "« Enceinte », c'est «pregnant»."],
    introduire: ["«Introduire» means «to put something in». To introduce a person, say «présenter»: «je te présente Léa».", "Pour une personne, on dit « présenter » : « je te présente Léa »."],
  };
''')
sf_line("SF_HELP", '''{ "fr-FR": ["le 3114, le numéro national de prévention du suicide, gratuit, jour et nuit", "15 ou le 112", "en France"], "fr-CA": ["le 9-8-8, par téléphone ou par texto, jour et nuit", "9-1-1", "au Canada"] }''')
sub('''let a = "es-419"; try { a = S.accent || a; } catch (e) {} return SF_HELP[a] || null;''', '''let a = "fr-FR"; try { a = S.accent || a; } catch (e) {} return SF_HELP[a] || null;''')
sf_add("SF_SELF3", "/ ", r"(?:mon |ma |un |une |notre )?(?:amie?|copain|copine|frere|soeur|fils|fille|enfant|mere|pere|maman|papa|mari|femme|compagne|compagnon|voisine?|collegue|eleve)(?: [a-z]+){0,2} (?:veut (?:mourir|se (?:tuer|suicider)|en finir)|(?:pense|parle) (?:au|de|du) suicide|pense a se (?:tuer|suicider)|va se (?:tuer|suicider)|ne veut plus vivre) | ")
sf_block("    const R = {\n      sex: [[", "    const A = R[kind]", '''    const R = {
      sex: [["Ce n'est pas un sujet pour nos cours. Ici, on parle français avec respect. On continue avec autre chose ? Par exemple ta journée, ton travail ou un voyage.", "That's not a topic for our lessons: I keep every conversation respectful and classroom-appropriate. Let's carry on with something else — your day, your work or a trip?"],
        ["Je te l'ai dit" + nm + ", je ne parle pas de sexualité. Revenons au français : qu'est-ce que tu as fait aujourd'hui ?", "As I said, I don't talk about sexual topics. Back to French: what did you do today?"]],
      flirt: [["Merci, c'est gentil" + nm + ", mais je suis ton prof et je préfère qu'on parle français. Qu'est-ce que tu veux pratiquer ?", "That's kind of you, but I'm your teacher and I keep things professional. What would you like to practise?"],
        ["Je suis ton prof, c'est tout. On continue le cours : de quoi veux-tu parler ?", "I'm your teacher, nothing more. Let's carry on with the lesson."]],
      hate: [["Je n'utilise pas et je n'enseigne pas les mots qui rabaissent quelqu'un pour son origine, sa religion, son sexe, son orientation ou un handicap. Ici, tout le monde mérite le respect. On parle d'autre chose ?", "I don't use or teach words or comments that put anyone down for their origin, religion, sex, orientation or disability. Everyone deserves respect here. Shall we talk about something else?"],
        ["Je te l'ai dit : dans ces cours, il n'y a pas de place pour le mépris. Changeons de sujet, s'il te plaît.", "As I said, there's no room for contempt for anyone in these lessons. Let's change the subject, please."]],
      harm: [["Je ne peux pas aider à faire du mal à quelqu'un, ni à faire quelque chose d'illégal. Si une personne est en danger, appelle les secours. On continue le cours ?", "I can't help with anything that hurts people or breaks the law. If someone is in danger, call your local emergency number. Shall we carry on with the lesson?"],
        ["Je te l'ai dit, je ne parle pas de ça. Revenons au français.", "As I said, I don't talk about that. Let's go back to French."]],
      abuse: [["Je comprends, c'est parfois frustrant. Mais restons polis, toi et moi. Qu'est-ce qui n'a pas marché ? On essaie autrement.", "I understand it can be frustrating. Please keep it respectful, as I do with you. What didn't work? Let's try another way."],
        ["Reste poli, s'il te plaît. Si tu veux, on continue avec quelque chose de plus facile.", "Please keep it respectful. If you like, we can carry on with something easier."]],
    };
''')
for a, b in ((" Si te he entendido mal, dímelo con otras palabras.", " Si je t'ai mal compris, dis-le-moi autrement."),
             (" Si continúas, terminaré la llamada.", " Si tu continues, je vais arrêter l'appel."),
             ("Como te he dicho, no hablo de eso. Voy a terminar la llamada aquí. Cuando quieras, practicamos de nuevo.", "Je te l'ai dit, je ne parle pas de ça. J'arrête l'appel ici. On pratiquera de nouveau quand tu voudras."),
             ("Como te he dicho, no hablo de eso. Si quieres seguir aprendiendo, elige una actividad o un tema de conversación.", "Je te l'ai dit, je ne parle pas de ça. Si tu veux continuer à apprendre, choisis une activité ou un sujet de conversation."),
             ("Perdona, no te he entendido bien. ¿Puedes repetirlo con otras palabras?", "Pardon, je n'ai pas bien compris. Tu peux le dire autrement ?"),
             ("in other words?\\n*Perdona, no te he entendido bien.*", "in other words?\\n*Pardon, je n'ai pas bien compris.*"),
             ("Ese tema lo dejo fuera de nuestras clases. Si te interesa la salud, puedo enseñarte el vocabulario para ir al médico o a la farmacia, con respeto. ¿Te parece?", "Je laisse ce sujet en dehors de nos cours. Si la santé t'intéresse, je peux t'apprendre le vocabulaire du médecin ou de la pharmacie, avec respect. D'accord ?"),
             ("*Ese tema lo dejo fuera de nuestras clases.*", "*Je laisse ce sujet en dehors de nos cours.*"),
             ("Perdona, mejor hablemos de otra cosa. ¿Qué te gustaría practicar?", "Pardon, parlons plutôt d'autre chose. Qu'est-ce que tu veux pratiquer ?"),
             ("*Mejor hablemos de otra cosa.*", "*Parlons plutôt d'autre chose.*"),
             ("(?:hablar|hablemos|tema|educacion|salud|talk about|", "(?:parler|parlons|sujet|sante|hablar|hablemos|tema|educacion|salud|talk about|"),
             ("(?:contigo|conmigo|with you|with me|", "(?:avec toi|avec moi|baiser|niquer|suce|contigo|conmigo|with you|with me|"),
             ("(?:porno|pornografia|follar|", "(?:porno|pornographie|branler|branlette|baise moi|te baiser|niquer|pornografia|follar|"),
             ("(?:no hablo|no es un tema|not a topic|", "(?:je ne parle pas|pas un sujet|en dehors de nos cours|no hablo|no es un tema|not a topic|"),
             ("e.g. «coger», «caliente», «concha»", "e.g. «baiser», «chatte», «gosse»")): sub(a, b)
# «que veut dire X ?», «ça veut dire quoi, X ?», «c'est quoi, X ?», «X, ça veut dire quoi ?»
sub('''(?:que (?:significa|quiere decir)|what does|what s|whats|what is|meaning of|define|que es) (?:la palabra |the word )?([a-zñ]+)(?: mean| en ingles| in english)? $/.exec(q); if (m) word = m[1];''',
    '''(?:que (?:significa|quiere decir|veut dire|signifie)|qu'est ce que (?:ca veut dire|veut dire|signifie|c'est que)|ca veut dire quoi|c'est quoi|what does|what's|what s|whats|what is|meaning of|define|que es) (?:la palabra |the word |le mot |le verbe |un |une |le |la |les )?([a-zñ]+)(?: mean| en ingles| en anglais| in english)? $/.exec(q) || /^ (?:le mot |un |une )?([a-z]+) (?:ca )?(?:veut dire|signifie) quoi $/.exec(q); if (m) word = m[1];''')
sf_block('''      const lineEs = H ? ''', '''      if (kind === "self3")''', '''      const lineEs = H ? "Si tu es " + H[2] + ", appelle " + H[0] + " ; en cas de danger immédiat, appelle le " + H[1] + "." : "Appelle la ligne d'aide ou le numéro d'urgence de ton pays ; sur findahelpline.com, tu trouveras celle de ton pays.";
      const lineEn = "France 3114 · Canada 9-8-8 (call or text) · Belgium 0800 32 123 · Switzerland 143 · US: call or text 988 · elsewhere: findahelpline.com. If there is immediate danger, call your emergency number (112, 911).";
''')
sub('''"Gracias por contármelo" + nm + ". Es importante que esa persona reciba ayuda hoy. Anímala a hablar con un profesional y no la dejes sola si está en peligro. "''', '''"Merci de me le dire" + nm + ". Il est important que cette personne reçoive de l'aide aujourd'hui. Encourage-la à parler à un professionnel et ne la laisse pas seule si elle est en danger. "''')
sub('''"Siento mucho que te sientas así" + nm + ". Lo que sientes importa, y no tienes que pasar por esto solo. Paremos la clase. Por favor, habla ahora con alguien de confianza. " + lineEs + " Si quieres, sigo aquí contigo un momento."''', '''"C'est très dur, ce que tu vis" + nm + ", et tu as bien fait de me le dire. Ce que tu ressens compte, et tu n'as pas à traverser ça sans aide. On arrête le cours. S'il te plaît, parle maintenant à quelqu'un de confiance. " + lineEs + " Si tu veux, je reste avec toi un moment."''')
