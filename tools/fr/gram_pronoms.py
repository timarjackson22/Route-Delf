"""Route DELF · Grammar hub: pronouns. One line per word under its «# type»: word | English | level | use | example | its English | Québec note (optional).
All sentences are our own. Check: python3 -B tools/fr/check_gram.py pronoms"""
R = lambda t, d, ex, en: {"t": t, "d": d, "ex": ex, "exEn": en}
M = lambda wrong, right, why: {"wrong": wrong, "right": right, "why": why}
def rows(text):
    typ, out = "", []
    for l in text.strip().splitlines():
        if l.startswith("# "): typ = l[2:]; continue
        p = [x.strip() for x in l.split("|")]; assert len(p) in (6, 7), l
        out.append(dict(zip(("w", "en", "lvl", "use", "ex", "exEn", "latam"), p), type=typ))
    return out

GUIDE = {
 "what": "A pronoun stands in for a person, a thing or a whole idea, so that you don't repeat it: «Paul» becomes «il», «le», «lui». French has more of them than English because the form shows the job: subject, direct object, indirect object, or after a preposition. Learn where each one stands in the sentence, and half the work is done.",
 "rules": [
  R("A verb never goes without its subject", "«Je parle», «tu parles» and «ils parlent» sound alike at the end, because the old endings went silent. The pronoun now does the work the ending used to do, so French can't drop it. Even the weather needs one: an empty «il».", "Il pleut, alors je reste ici.", "It's raining, so I'm staying here."),
  R("tu or vous", "«Tu» speaks to one person you are close to; «vous» speaks to several people, or politely to one. Centuries ago the plural was used to honour a powerful person, and the habit stayed as a mark of distance. With a stranger, begin with «vous» and wait to be offered «tu».", "Vous prenez un café, madame ?", "Will you have a coffee, madam?"),
  R("on is the everyday «we»", "«On» comes from the Latin word for «man», as in «one says». It still means «people in general», but in speech it has mostly replaced «nous», because its verb is the short «il» form. The verb stays singular even when several people are meant.", "On mange à quelle heure ?", "What time are we eating?"),
  R("Object pronouns go before the verb", "In English the object follows the verb: «I see her». French pronouns are weak little words that lean on the verb, so they stand just in front of it: «je la vois». With two verbs, they go before the one they belong to, usually the infinitive.", "Tes clés ? Je ne les vois pas.", "Your keys? I can't see them."),
  R("le / la / les or lui / leur", "Ask whether the verb needs «à». «Voir quelqu'un» has no preposition: «je le vois». «Parler à quelqu'un» has one: «je lui parle». «Lui» and «leur» hold that «à» inside them, which is why you never add it again, and why they don't show the gender.", "Je lui téléphone et je l'invite.", "I'm phoning him and inviting him."),
  R("y replaces à + thing, en replaces de + thing", "«Y» once meant «there» and «en» meant «from there». They kept those senses and grew: «y» covers a place or «à» + a thing, and «en» covers «de» + a thing, including a quantity. English often drops these words; French doesn't.", "Du pain ? Oui, j'en achète tous les jours.", "Bread? Yes, I buy some every day."),
  R("The order of two pronouns", "Before the verb: me, te, nous, vous come first, then le, la, les, then lui, leur, then y, then en. The order is fixed because these words are pronounced as one block with the verb. So you say «il me le donne», but «il le lui donne».", "Elle me l'a dit hier.", "She told me (it) yesterday."),
  R("Commands turn the order round", "In a positive command the verb comes first and the pronouns follow, joined by hyphens. They now end the phrase, where the voice is strong, so weak «me» and «te» become «moi» and «toi». In a negative command everything goes back to its usual place.", "Attends-moi, ne me laisse pas ici !", "Wait for me, don't leave me here!"),
  R("Stressed pronouns stand alone", "«Je», «me» and «il» cannot be stressed or stand by themselves: they need a verb. After a preposition, after «c'est», in a comparison or for contrast, French uses the strong set: moi, toi, lui, elle, soi, nous, vous, eux, elles.", "Moi, je travaille avec eux.", "Me, I work with them."),
  R("qui, que, dont, où", "Relative pronouns change with their job, not with person or thing. «Qui» is the subject, so a verb follows; «que» is the object, so a subject follows; «dont» holds a «de»; «où» is for place and time. Unlike English, French never leaves the word out.", "Le film que je regarde est très long.", "The film I'm watching is very long."),
  R("ça, cela and ce", "«Ce» lives almost only with «être»: «c'est». With any other verb use «ça» in speech and «cela» in careful writing. They stand for an idea that has no gender, or a thing you haven't named, which is why the adjective after «c'est» stays masculine.", "Ça marche, c'est parfait !", "That works, it's perfect!")],
 "mistakes": [
  M("Je vois la. (meaning «I see her»)", "Je la vois.", "The object pronoun goes before the verb, not after it."),
  M("Je téléphone le.", "Je lui téléphone.", "téléphoner à quelqu'un: the person is indirect, so lui."),
  M("On sommes prêts.", "On est prêts.", "on takes the verb of il, even when it means «we»."),
  M("C'est pour je.", "C'est pour moi.", "After a preposition use the stressed form."),
  M("Le livre j'ai lu est bien.", "Le livre que j'ai lu est bien.", "English can drop «that»; French never drops que."),
  M("J'ai deux.", "J'en ai deux.", "A number without its noun needs en."),
  M("Je pense de lui souvent.", "Je pense souvent à lui.", "To have someone in mind is penser à; penser de asks for an opinion."),
  M("Le mien ami", "Mon ami", "le mien stands alone; before a noun use mon, ton, son…")]}

ITEMS = rows("""
# subject
je | I | A1 | No capital in the middle of a sentence. It becomes «j'» before a vowel or a silent h: «j'aime», «j'habite». | Je travaille à la maison le lundi. | I work at home on Mondays.
tu | you (one person, friendly) | A1 | For a friend, a child, a relative or a pet. The verb nearly always ends in -s. In fast speech «tu as» is heard as «t'as». | Tu viens avec nous ce soir ? | Are you coming with us tonight? | People switch to «tu» sooner in Quebec than in France, and you may hear «tu veux-tu ?» as a spoken question.
il | he; it | A1 | Replaces a masculine person or thing: «le train» → «il». The -l is often silent before a consonant in casual speech. | Il arrive toujours en retard. | He always arrives late.
elle | she; it | A1 | Replaces a feminine person or thing: «la clé» → «elle». A table is «elle», not a neutral «it». | Ma voiture ? Elle est au garage. | My car? It's at the garage.
on | we; people, one | A1 | The everyday «we» in speech, with the verb of «il». It also means «people»: «on dit que…». An adjective can take the plural: «on est contents». | On va au marché samedi matin. | We're going to the market on Saturday morning.
nous | we | A1 | Goes with the -ons form. Normal in writing and formal speech; in conversation «on» is much more common. | Nous cherchons un appartement plus grand. | We're looking for a bigger flat.
vous | you (polite, or several people) | A1 | One person you don't know well, or any group, friends included. The verb ends in -ez, except «êtes», «faites», «dites». | Vous habitez dans le quartier ? | Do you live in the area?
ils | they (masculine or mixed) | A1 | One man in a group is enough for «ils». Said like «il» before a consonant; before a vowel you hear a z: «ils ont». | Ils ont deux enfants et un chien. | They have two children and a dog.
elles | they (all feminine) | A1 | Only when every person or thing is feminine. Said like «elle», with a z sound before a vowel. | Tes sœurs ? Elles sont dans le jardin. | Your sisters? They're in the garden.
# impersonal
il (impersonal) | it (weather, time, «there is») | A1 | Stands for nobody: «il pleut», «il est midi», «il faut», «il y a». The verb never changes to the plural. | Il est tard et il fait froid. | It's late and it's cold.
ce | it, this, that (with être) | A1 | Almost only with «être»: «c'est», «ce sont», «c'était». An adjective after it is masculine: «c'est beau». | C'est une bonne nouvelle ! | That's good news!
ça | that, this, it | A1 | The spoken all-purpose «that», with any verb: «ça marche», «ça dépend». In writing prefer «cela». | Ça va mieux depuis hier. | I've been better since yesterday.
cela | that | B1 | The careful form of «ça», for letters, essays and formal talks. No accent on the a, unlike «là». | Cela me semble tout à fait possible. | That seems quite possible to me.
ceci | this | B2 | Points to what is coming next: «retenez ceci : …». Rare in conversation, where «ça» does everything. | Écoutez bien ceci : le train part à six heures. | Listen carefully to this: the train leaves at six.
# direct object
me | me; to me | A1 | Goes before the verb, for both direct and indirect objects. «M'» before a vowel; «moi» after a positive command. | Tu me comprends ? | Do you understand me?
te | you; to you | A1 | Goes with «tu», before the verb. «T'» before a vowel; after a positive command it becomes «toi». | Je te rappelle dans cinq minutes. | I'll call you back in five minutes.
le | him; it | A2 | Replaces a masculine noun with «le», «mon», «ce»… It can also replace a whole idea: «je le sais». «L'» before a vowel. | Ce film, je le regarde chaque hiver. | That film, I watch it every winter.
la | her; it | A2 | Replaces a feminine noun. «L'» before a vowel. In the past the participle agrees with it: «je l'ai vue». | Ta valise ? Je la mets dans la voiture. | Your suitcase? I'm putting it in the car.
l' | him, her, it (before a vowel) | A2 | «Le» and «la» both shorten to «l'» before a vowel or a silent h. Only the context, or an agreement, shows which. | Cette chanson, je l'adore. | That song, I love it.
les | them | A2 | For people and things, both genders. Before a vowel you hear a z: «je les aime». | Tes lunettes ? Je les ai trouvées ! | Your glasses? I've found them!
nous (object) | us; to us | A2 | The same form as the subject. In «il nous parle», the verb agrees with «il», not with «nous». | Le guide nous attend devant le musée. | The guide is waiting for us in front of the museum.
vous (object) | you; to you | A2 | Same form as the subject, for direct and indirect objects: «je vous vois», «je vous écris». | Je vous remercie de votre aide. | Thank you for your help.
# indirect object
lui | to him, to her | A2 | One person after a verb with «à»: parler, téléphoner, écrire, donner. It does not show the gender. | Je lui écris pour son anniversaire. | I'm writing to her for her birthday.
leur | to them | A2 | Plural of «lui». It never takes an s here; «leurs» with an s is the possessive before a plural noun. | Tu leur as dit la vérité ? | Did you tell them the truth?
y | there; to it, about it | A2 | Replaces a place, or «à» + a thing: «j'y pense». Not used for a person: «je pense à elle». | La Bretagne ? Nous y allons en juin. | Brittany? We're going there in June.
en | some, of it, of them, from there | A2 | Replaces «de» + a thing, or a noun after a number: «j'en ai trois». The number stays after the verb. | Des pommes ? Il en reste deux. | Apples? There are two left.
# reflexive
se | himself, herself, themselves; each other | A1 | For il, elle, on, ils, elles with a reflexive verb. «S'» before a vowel. The past takes «être»: «elle s'est levée». | Elle se lève à six heures. | She gets up at six.
me (reflexive) | myself | A1 | With «je»: «je me lave». Often there is no «myself» in English: «je m'appelle». | Je me couche tôt en semaine. | I go to bed early on weekdays.
te (reflexive) | yourself | A1 | With «tu». In a command it becomes «toi»: «dépêche-toi». | Tu te souviens de lui ? | Do you remember him?
nous (reflexive) | ourselves; each other | A2 | «Nous nous voyons»: the first is the subject, the second the object. Both are needed. | Nous nous connaissons depuis l'école. | We've known each other since school.
vous (reflexive) | yourself, yourselves; each other | A2 | «Vous vous…» with a normal verb form; after a command it follows: «asseyez-vous». | Vous vous levez à quelle heure ? | What time do you get up?
l'un l'autre | each other (two people) | B1 | Makes clear that «se» means «each other», not «themselves». Plural for groups: «les uns les autres». | Ils se regardent l'un l'autre sans parler. | They look at each other without speaking.
# stressed
moi | me | A1 | Alone, after a preposition, after «c'est», or to stress «je»: «moi, je…». «Me too» is «moi aussi». | Tu viens avec moi ? | Are you coming with me?
toi | you | A1 | The strong form of «tu»: «pour toi», «et toi ?». Used after a positive command too: «lève-toi». | Et toi, tu fais quoi demain ? | And you, what are you doing tomorrow?
lui (stressed) | him | A1 | After a preposition or «c'est», «lui» is only masculine. For a woman, use «elle». | C'est lui, le nouveau voisin. | He's the new neighbour.
elle (stressed) | her | A1 | After a preposition, «her» is «elle», the same form as the subject. | Ce cadeau est pour elle. | This present is for her.
nous (stressed) | us | A1 | «Chez nous» = at our place. With «on», the strong form is also «nous»: «nous, on part». | Venez dîner chez nous dimanche ! | Come and have dinner at our place on Sunday!
vous (stressed) | you | A1 | «Et vous ?» sends a question back politely. After a preposition the form does not change. | Il y a une lettre pour vous. | There's a letter for you.
eux | them (masculine or mixed) | A2 | The strong form of «ils»: «avec eux», «chez eux». Never use «ils» or «les» after a preposition. | Je pars en vacances avec eux. | I'm going on holiday with them.
elles (stressed) | them (all feminine) | A2 | The strong form is the same as the subject: «sans elles», «c'est pour elles». | Je ne peux pas décider sans elles. | I can't decide without them.
soi | oneself | B1 | Goes with «on», «chacun», «personne» in general statements: «chez soi», «confiance en soi». | On est toujours bien chez soi. | There's no place like home.
moi-même | myself | A2 | Stresses who does it: «toi-même», «lui-même», «nous-mêmes»… «Vous-même» for one person, «vous-mêmes» for several. | J'ai peint la cuisine moi-même. | I painted the kitchen myself.
# relative
qui | who, which, that (subject) | A2 | For people and things, when it is the subject: a verb comes next. It never becomes «qu'». | J'ai une amie qui parle six langues. | I have a friend who speaks six languages.
que | whom, which, that (object) | A2 | For people and things, when it is the object: a subject comes next. «Qu'» before a vowel; never left out. | Le gâteau que tu as fait est délicieux. | The cake you made is delicious.
où | where; when | A2 | For a place and also for time: «le jour où». English says «the day when»; French doesn't use «quand» there. | Voici le café où je travaille. | This is the café where I work.
dont | whose, of which, about which | B1 | Replaces «de» + noun: «parler de», «avoir besoin de», or possession. Never followed by «de» again. | C'est le livre dont je t'ai parlé. | It's the book I told you about.
ce qui | what, which (subject) | B1 | «The thing that», as a subject. It can also comment on a whole sentence: «il pleut, ce qui m'arrange». | Dis-moi ce qui ne va pas. | Tell me what's wrong.
ce que | what (object) | B1 | «The thing that», as an object. Reported questions with «qu'est-ce que» use it. | Je ne comprends pas ce que tu veux. | I don't understand what you want.
ce dont | what (with a verb + de) | B2 | Used with «avoir besoin de», «parler de», «se souvenir de»: the «de» is inside «dont». | Un peu de calme, c'est ce dont j'ai besoin. | A bit of quiet is what I need.
lequel (relative) | which (after a preposition) | B1 | Agrees with its noun: «laquelle», «lesquels», «lesquelles». Used after prepositions, mostly for things. | Voici le bureau sur lequel j'écris. | This is the desk I write on.
auquel | to which | B2 | «À» + «lequel». The others: «à laquelle», «auxquels», «auxquelles». Needed with «penser à», «participer à». | Le concours auquel elle participe est difficile. | The competition she's taking part in is difficult.
duquel | of which, from which | B2 | «De» + «lequel», after long prepositions such as «à côté de» or «au bout de», where «dont» is impossible. | Le lac au bord duquel nous campons est froid. | The lake beside which we're camping is cold.
quoi (relative) | which, what (after a preposition) | B2 | After «ce» or a whole idea: «ce à quoi je pense», «après quoi». Not used for a noun you have named. | Il a payé, après quoi il est parti. | He paid, after which he left.
# interrogative
qui (question) | who, whom | A1 | Subject or object, for people only. As a subject it takes a singular verb: «qui vient ?». | Qui veut encore du thé ? | Who wants more tea?
que (question) | what | A1 | Goes at the start with inversion: «que faites-vous ?». «Qu'» before a vowel. More elegant than «qu'est-ce que». | Que faites-vous dans la vie ? | What do you do for a living?
quoi | what | A1 | The strong form of «que»: after a preposition, or at the end in speech. «Quoi ?» alone is abrupt; say «pardon ?». | Tu penses à quoi ? | What are you thinking about?
qu'est-ce que | what (object) | A1 | The everyday way to ask «what», with normal word order afterwards. Said in two syllables: «kess-kuh». | Qu'est-ce que tu prends au petit-déjeuner ? | What do you have for breakfast?
qu'est-ce qui | what (subject) | A2 | When «what» does the action, a verb follows directly: «qu'est-ce qui se passe ?». | Qu'est-ce qui fait ce bruit ? | What's making that noise?
qui est-ce qui | who (subject, stressed) | A2 | A longer, more lively «qui». The first «qui» means a person, the second shows it is the subject. | Qui est-ce qui a fermé la fenêtre ? | Who closed the window?
lequel | which one | A2 | Asks for a choice, and agrees: «laquelle», «lesquels», «lesquelles». Before a noun use «quel». | J'hésite entre deux manteaux. Lequel préfères-tu ? | I'm torn between two coats. Which one do you prefer?
# demonstrative
celui | the one (masculine) | A2 | Never alone: it needs «-ci», «-là», «de», or «qui / que». Plural: «ceux». | Ce vélo ? C'est celui de mon frère. | This bike? It's my brother's.
celle | the one (feminine) | A2 | Feminine of «celui»; plural «celles». «Celle de Marie» is how French says «Marie's». | Ma chambre est petite, mais celle de Zoé est grande. | My room is small, but Zoé's is big.
ceux | the ones, those (masculine) | B1 | «Ceux qui…» also means «those who», «people who». A mixed group takes «ceux». | Ceux qui ont fini peuvent sortir. | Those who have finished may leave.
celles | the ones, those (feminine) | B1 | Same behaviour as «ceux», when everything meant is feminine. | Ces photos sont belles, surtout celles du port. | These photos are beautiful, especially the ones of the harbour.
celui-ci | this one | A2 | «-ci» is near, «-là» is further away. In writing, «celui-ci» can mean «the latter». Feminine: «celle-ci». | Quel pain ? Celui-ci, s'il vous plaît. | Which loaf? This one, please.
celui-là | that one | A2 | Used for the other choice, and in speech for either one. About a person it can sound rude. Feminine: «celle-là». | Pas ce pull, celui-là ! | Not this jumper, that one!
# possessive
le mien | mine | A2 | Agrees with the thing owned, not the owner: «la mienne», «les miens», «les miennes». The article is always there. | Ton téléphone est récent, le mien est très vieux. | Your phone is recent, mine is very old.
le tien | yours (friendly) | A2 | «La tienne», «les tiens», «les tiennes». «À la tienne !» is what you answer to «cheers» with a friend. | Voilà mon numéro. Tu me donnes le tien ? | Here's my number. Will you give me yours?
le sien | his, hers | B1 | «Le sien» is his or hers: the gender is the thing's. «Les siens» can mean one's family. | J'ai pris mon parapluie, elle a oublié le sien. | I took my umbrella; she forgot hers.
le nôtre | ours | B1 | With a circumflex and a closed o, unlike «notre» before a noun. Plural «les nôtres», for both genders. | Leur jardin est plus grand que le nôtre. | Their garden is bigger than ours.
le vôtre | yours (polite or plural) | B1 | With a circumflex. «À la vôtre !» is a toast to several people, or to someone you call «vous». | Mon avis est clair. Quel est le vôtre ? | My opinion is clear. What's yours?
le leur | theirs | B1 | «La leur», «les leurs». Here «leurs» takes an s in the plural, because it stands for a noun. | Nos enfants jouent avec les leurs. | Our children play with theirs.
# indefinite
quelqu'un | someone, anyone | A1 | Masculine singular, even for a woman. With an adjective add «de»: «quelqu'un de gentil». | Il y a quelqu'un à la porte. | There's someone at the door.
quelque chose | something, anything | A1 | Two words, masculine. With an adjective add «de»: «quelque chose de bon». | Vous voulez boire quelque chose ? | Would you like something to drink?
personne | nobody | A2 | Needs «ne» but never «pas». It stands after the participle: «je n'ai vu personne». | Personne ne répond au téléphone. | Nobody's answering the phone.
rien | nothing | A1 | Needs «ne», without «pas». It goes before the participle: «je n'ai rien vu». «De rien» = you're welcome. | Je n'entends rien, il y a trop de bruit. | I can't hear anything, there's too much noise.
tout | everything | A1 | Goes between the auxiliary and the participle: «j'ai tout mangé». Masculine singular. | Tout est prêt pour la fête. | Everything is ready for the party.
tous | all of them, everyone | A2 | As a pronoun, the final s is pronounced; before a noun it is silent. Feminine: «toutes». | Mes amis sont tous venus. | My friends all came.
tout le monde | everybody | A1 | Takes a singular verb. It does not mean «the whole world», which is «le monde entier». | Tout le monde aime les vacances. | Everybody likes holidays.
chacun | each one, everyone | B1 | Singular; feminine «chacune». «Chacun de nous» = each of us. Its strong pronoun is «soi». | Chacun paie sa part. | Each person pays their share.
certains | some (people) | B1 | Often answered by «d'autres»: some…, others… The verb is plural. Feminine: «certaines». | Certains marchent, d'autres courent. | Some walk, others run.
plusieurs | several | A2 | One form for both genders. When it is the object, «en» is needed: «j'en ai plusieurs». | Des idées ? J'en ai plusieurs. | Ideas? I have several.
quelques-uns | a few | B1 | Stands alone, with «en» when it is the object. Feminine: «quelques-unes». Note the hyphen. | Il reste des biscuits ? Oui, quelques-uns. | Are there any biscuits left? Yes, a few.
un autre | another one | A2 | «En» goes with it as an object: «j'en veux un autre». Plural: «d'autres», never «des autres» for «others». | Ce verre est sale, j'en prends un autre. | This glass is dirty, I'll take another one.
aucun | none, not any | B1 | With «ne», without «pas». Feminine «aucune». «Aucun des deux» = neither of them. | Aucun de mes collègues ne le savait. | None of my colleagues knew.
n'importe qui | anyone at all | B1 | Any person, it doesn't matter who. Family: «n'importe quoi», «n'importe lequel». «Pas n'importe qui» = not just anybody. | N'importe qui peut apprendre à nager. | Anyone can learn to swim.
n'importe quoi | anything at all; nonsense | B1 | Said alone, it means «rubbish!» and is familiar. Otherwise: anything, without choosing. | Arrête, tu dis n'importe quoi ! | Stop it, you're talking nonsense!
quiconque | anyone who, anybody | C1 | Formal: laws, rules, essays. As «whoever» it does the work of two verbs, with no «il» added. | Quiconque a visité cette île veut y revenir. | Anyone who has visited this island wants to go back.
autrui | others, other people | C1 | Formal and moral; always singular, mostly after a preposition: «le respect d'autrui». | Il faut respecter le sommeil d'autrui. | One must respect other people's sleep.
""")
D = {"guide": GUIDE, "items": ITEMS}
