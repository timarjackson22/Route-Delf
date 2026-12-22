# Route DELF: the «Survival kit», everyday sentence patterns in several tenses. Format: tools/fr/CONTENT_BRIEFS.md, section 4.
# CATS {key: [English, French]} · PATS [{c, l, es (the French pattern), en, tip, v: [[tense, French, English], …]}]
# Below, one call = one pattern: P(category, level, French, English, tip, "tense|French|English", …)
CATS = {
  "cortesia": ["Courtesy and greetings", "Politesse et salutations"],
  "identidad": ["Introducing yourself", "Se présenter"],
  "deseos": ["Wants, needs and wishes", "Envies, besoins et souhaits"],
  "gustos": ["Likes and preferences", "Goûts et préférences"],
  "capacidad": ["Ability and knowing", "Capacités et savoirs"],
  "obligacion": ["Obligation and advice", "Obligation et conseils"],
  "planes": ["Plans and suggestions", "Projets et propositions"],
  "pedir": ["Asking, offering, favours", "Demander, proposer, rendre service"],
  "preguntas": ["Everyday questions", "Questions de tous les jours"],
  "ubicacion": ["Where things are", "Situer dans l'espace"],
  "tiempo": ["Time and duration", "Le temps et la durée"],
  "rutina": ["Habits and routine", "Habitudes et routine"],
  "opinion": ["Opinions and agreeing", "Opinions et accord"],
  "sentimientos": ["Feelings and states", "Sentiments et états"],
  "pasado": ["Telling what happened", "Raconter ce qui s'est passé"],
  "futuro": ["Future and predictions", "L'avenir et les prévisions"],
  "comparar": ["Comparing", "Comparer"],
  "causa": ["Reasons and purpose", "Cause et but"],
  "condicion": ["Conditions", "Conditions"],
  "contraste": ["Contrast", "Opposition"],
  "compras": ["Shopping and money", "Achats et argent"],
  "comida": ["Eating out", "Au restaurant"],
  "direcciones": ["Directions and transport", "Itinéraires et transports"],
  "telefono": ["Phone and messages", "Téléphone et messages"],
  "problemas": ["Problems and apologies", "Problèmes et excuses"],
  "conversacion": ["Keeping a conversation going", "Entretenir la conversation"],
  "trabajo": ["Work and study", "Travail et études"],
  "clima": ["Weather", "La météo"],
  "permiso": ["Permission and rules", "Permission et règles"],
  "salud": ["Health", "La santé"],
  "otros": ["Talking about others", "Parler des autres"],
}
PATS = []
def P(c, l, es, en, tip, *v): PATS.append(dict(c=c, l=l, es=es, en=en, tip=tip, v=[s.split("|") for s in v]))

# ── Courtesy and greetings
P("cortesia", "a1", "Comment vas-tu ? / Comment allez-vous ?", "How are you?", "With friends, « Ça va ? » is both the question and the answer. Use vous with people you don't know.",
  "pres|Bonjour, madame Roy. Comment allez-vous ?|Hello, Mrs Roy. How are you?", "pres|Salut, Inès ! Comment vas-tu ?|Hi, Inès! How are you?", "impf|J'ai vu ton père hier : il allait très bien.|I saw your father yesterday: he was very well.")
P("cortesia", "a1", "Merci de / pour…", "Thank you for…", "pour + noun, de + infinitive (« de » also works before some nouns). The answer is « de rien » or « je vous en prie »; in Québec, « bienvenue » is common too.",
  "pres|Je vous remercie de votre patience.|Thank you for your patience.", "perf|Merci d'être venus si vite.|Thank you for coming so quickly.", "fut|Je te remercierai mieux de vive voix.|I'll thank you properly in person.", "impf|Je voulais te remercier pour les fleurs.|I wanted to thank you for the flowers.")
P("cortesia", "a1", "S'il te plaît / S'il vous plaît", "Please", "te goes with tu, vous with vous: don't mix them in one sentence.",
  "pres|Un aller simple pour Lille, s'il vous plaît.|A single to Lille, please.", "imp|Ferme la porte, s'il te plaît.|Close the door, please.", "cond|Vous pourriez parler plus fort, s'il vous plaît ?|Could you speak louder, please?")
P("cortesia", "a1", "Bon / Bonne + noun !", "Have a good…!", "Match the noun: bon week-end, bonne journée. Say « bonne journée » when you leave, never when you arrive.",
  "pres|Je vous souhaite un bon voyage.|I wish you a good journey.", "imp|Passe une bonne soirée !|Have a good evening!", "fut|Je leur souhaiterai bonne chance de ta part.|I'll wish them good luck from you.")
P("cortesia", "a1", "Je te / vous présente…", "This is… / Let me introduce…", "The person introduced can answer « Enchanté » or « Enchantée ».",
  "pres|Je vous présente ma collègue Awa.|This is my colleague Awa.", "fut|Je te présenterai mes cousins samedi.|I'll introduce you to my cousins on Saturday.", "perf|Léa m'a présenté à toute l'équipe.|Léa introduced me to the whole team.", "cond|J'aimerais vous présenter mon mari.|I'd like you to meet my husband.")
P("cortesia", "a2", "Félicitations pour… !", "Congratulations on…!", "Use pour + noun. For an exam or a job, « Bravo ! » is warmer and shorter.",
  "pres|Toutes mes félicitations pour votre mariage !|Congratulations on your wedding!", "perf|Félicitations, tu as eu ton permis !|Congratulations, you've got your licence!", "impf|Je tenais à vous féliciter pour ce beau travail.|I wanted to congratulate you on this fine work.")
P("cortesia", "a1", "À + moment !", "See you…!", "À demain, à lundi, à ce soir. « À tout à l'heure » means later the same day. In Québec, « Bonjour » can also mean goodbye.",
  "fut|À ce soir ! Je serai là vers huit heures.|See you tonight! I'll be there around eight.", "pres|Bon, j'y vais. À plus tard !|Right, I'm off. See you later!", "perf|On a fini pour aujourd'hui. À lundi !|We've finished for today. See you on Monday!")

# ── Introducing yourself
P("identidad", "a1", "Je m'appelle…", "My name is…", "Literally 'I call myself'. In formal situations add your surname: « Je m'appelle Nora Diallo ».",
  "pres|Je m'appelle Karim, et vous ?|My name is Karim, and yours?", "impf|Notre premier chien s'appelait Biscuit.|Our first dog was called Biscuit.", "fut|Leur fille s'appellera Jeanne.|Their daughter will be called Jeanne.", "cond|Dans un roman, je m'appellerais Victor.|In a novel I'd be called Victor.")
P("identidad", "a1", "Je viens de… / Je suis de…", "I come from… / I'm from…", "du before a masculine country, de before a feminine one, des before a plural: du Bénin, de Suisse, des Pays-Bas.",
  "pres|Je viens du Bénin, mais j'habite à Lyon.|I come from Benin, but I live in Lyon.", "impf|Ma grand-mère venait d'un petit village breton.|My grandmother came from a small village in Brittany.", "pres|Vous êtes de Montréal ou de Québec ?|Are you from Montreal or Quebec City?")
P("identidad", "a1", "J'ai … ans", "I'm … years old", "French 'has' its age: avoir, never être. Don't drop « ans ».",
  "pres|J'ai vingt-huit ans.|I'm twenty-eight.", "fut|Il aura dix-huit ans en juin.|He'll be eighteen in June.", "impf|Nous avions quinze ans à l'époque.|We were fifteen at the time.", "perf|Elle a eu quarante ans hier.|She turned forty yesterday.")
P("identidad", "a1", "Je suis + métier", "I'm a…", "No article before a job: « Je suis infirmier ». With c'est, the article comes back: « C'est un bon infirmier ».",
  "pres|Je suis infirmière dans un hôpital public.|I'm a nurse in a state hospital.", "impf|Avant, mon oncle était pêcheur.|My uncle used to be a fisherman.", "fut|Dans deux ans, tu seras architecte.|In two years you'll be an architect.", "cond|Sans ce stage, je ne serais pas journaliste.|Without that placement, I wouldn't be a journalist.")
P("identidad", "a1", "J'habite à / en / au…", "I live in…", "à + town, en + feminine country, au + masculine country. « J'habite en ville » = in town.",
  "pres|J'habite à Genève, près du lac.|I live in Geneva, near the lake.", "perf|Nous avons habité trois ans au Maroc.|We lived in Morocco for three years.", "fut|L'an prochain, j'habiterai en Belgique.|Next year I'll be living in Belgium.", "cond|Tu habiterais à la campagne, toi ?|Would YOU live in the country?")
P("identidad", "a1", "Je suis marié(e) / célibataire / en couple", "I'm married / single / in a relationship", "Add -e for a woman: mariée. Célibataire doesn't change.",
  "pres|Mon frère est célibataire et très content comme ça.|My brother is single and quite happy that way.", "perf|Ils se sont mariés à la mairie.|They got married at the town hall.", "impf|On était déjà en couple au lycée.|We were already a couple at secondary school.")
P("identidad", "a2", "Je parle + langue", "I speak…", "No article is needed after parler: « Je parle anglais ». Languages take a small letter.",
  "pres|Je parle anglais et un peu wolof.|I speak English and a little Wolof.", "impf|À la maison, on parlait créole.|At home we used to speak Creole.", "cond|Je parlerais mieux si j'avais plus de temps.|I'd speak better if I had more time.", "fut|Un jour, tu parleras sans réfléchir.|One day you'll speak without thinking.")

# ── Wants, needs and wishes
P("deseos", "a1", "Je voudrais + nom / infinitif", "I'd like…", "The polite form in shops and cafés. « Je veux » sounds like an order.",
  "cond|Je voudrais essayer cette veste.|I'd like to try on this jacket.", "pres|Elle veut un vélo pour son anniversaire.|She wants a bike for her birthday.", "impf|Je voulais juste un renseignement.|I just wanted some information.")
P("deseos", "a1", "J'ai envie de…", "I feel like… / I want to…", "de + infinitive or a noun without an article: envie de dormir, envie de chocolat.",
  "pres|J'ai envie de sortir un peu.|I feel like going out for a bit.", "impf|Il n'avait pas envie de parler.|He didn't feel like talking.", "perf|Tout à coup, on a eu envie de danser.|All of a sudden we felt like dancing.", "cond|Ça vous donnerait envie de revenir ?|Would that make you want to come back?")
P("deseos", "a1", "J'ai besoin de…", "I need…", "Always de. « Some » disappears: « besoin d'argent », not « besoin de l'argent ».",
  "pres|J'ai besoin d'un coup de main.|I need a hand.", "fut|Vous aurez besoin de votre passeport.|You'll need your passport.", "impf|Elle avait besoin de changer d'air.|She needed a change of scene.", "perf|On n'a pas eu besoin de réserver.|We didn't need to book.")
P("deseos", "a2", "Il me faut…", "I need…", "falloir turned to a person: il me faut, il te faut, il lui faut… Very common for things you must get.",
  "pres|Il me faut deux photos d'identité.|I need two passport photos.", "fut|Il nous faudra une plus grande table.|We'll need a bigger table.", "perf|Il lui a fallu une heure pour trouver.|It took him an hour to find it.", "cond|Il te faudrait un bon dictionnaire.|You could do with a good dictionary.")
P("deseos", "a2", "J'espère que… / J'espère + infinitif", "I hope…", "espérer que takes the indicative, often the future, not the subjunctive.",
  "fut|J'espère qu'il fera beau dimanche.|I hope the weather will be nice on Sunday.", "pres|J'espère que tout va bien chez vous.|I hope everything is fine with you.", "impf|Nous espérions vous voir plus longtemps.|We were hoping to see you for longer.")
P("deseos", "b1", "Je veux que… / J'aimerais que + subjonctif", "I want / I'd like (someone) to…", "Two different people: que + subjunctive. The same person: infinitive (« J'aimerais partir »).",
  "subj|J'aimerais que tu viennes avec nous.|I'd like you to come with us.", "subj|Elle veut que je fasse la cuisine ce soir.|She wants me to cook tonight.", "subj|Mes parents voulaient que je sois médecin.|My parents wanted me to be a doctor.")
P("deseos", "b1", "Si seulement… !", "If only…!", "Imparfait for a wish about now, plus-que-parfait for a regret about the past.",
  "impf|Si seulement j'avais un jardin !|If only I had a garden!", "pqp|Si seulement tu m'avais prévenue !|If only you had warned me!", "impf|Si seulement il pouvait pleuvoir un peu !|If only it could rain a little!")

# ── Likes and preferences
P("gustos", "a1", "J'aime / J'adore / Je déteste + le, la, les", "I like / love / hate…", "Keep le, la, les, even in the negative: « Je n'aime pas le bruit ». With a person, « je t'aime bien » is weaker than « je t'aime ».",
  "pres|J'adore les films d'horreur.|I love horror films.", "impf|Petit, je détestais les épinards.|When I was little, I hated spinach.", "perf|On a adoré ton gâteau.|We loved your cake.", "fut|Tu vas aimer ce quartier.|You're going to like this area.")
P("gustos", "a1", "J'aime + infinitif", "I like …ing", "No preposition: « J'aime lire ». For 'I'd like to', use the conditional: « J'aimerais ».",
  "pres|J'aime marcher sous la pluie.|I like walking in the rain.", "impf|Mon grand-père aimait raconter des histoires.|My grandfather liked telling stories.", "cond|On aimerait visiter l'atelier.|We'd like to visit the workshop.")
P("gustos", "a2", "Je préfère… (à…)", "I prefer… (to…)", "'To' is à: « Je préfère le thé au café ».",
  "pres|Je préfère le train à l'avion.|I prefer the train to the plane.", "cond|Je préférerais rester ici ce soir.|I'd prefer to stay here tonight.", "perf|Finalement, elle a préféré la chambre bleue.|In the end she preferred the blue room.", "impf|Avant, vous préfériez la ville.|You used to prefer the city.")
P("gustos", "a2", "Ça me plaît", "I like it", "The thing liked is the subject: « Ce film me plaît ». In the past: « Ça m'a plu ».",
  "pres|Ton idée me plaît beaucoup.|I like your idea very much.", "perf|Le concert vous a plu ?|Did you like the concert?", "fut|Ce livre plaira à ta sœur.|Your sister will like this book.", "cond|Ça te plairait de venir ?|Would you like to come?")
P("gustos", "a2", "Ce que j'aime, c'est…", "What I like is…", "A natural way to insist. Before a plural noun you can say « ce sont ».",
  "pres|Ce que j'aime ici, c'est le calme.|What I like here is the quiet.", "perf|Ce que j'ai préféré, c'est la fin.|What I liked best was the ending.", "impf|Ce que je n'aimais pas, c'était la cantine.|What I didn't like was the canteen.")
P("gustos", "a2", "Je m'intéresse à…", "I'm interested in…", "à, not « en » or « dans ». You can also say « Ça m'intéresse ».",
  "pres|Je m'intéresse à l'histoire de l'Afrique.|I'm interested in African history.", "perf|Elle s'est toujours intéressée aux plantes.|She has always been interested in plants.", "cond|Ça vous intéresserait de participer ?|Would you be interested in taking part?")

# ── Ability and knowing
P("capacidad", "a1", "Je peux + infinitif", "I can…", "pouvoir = circumstances allow it or you have the strength. For a skill, use savoir.",
  "pres|Je peux porter ta valise.|I can carry your suitcase.", "impf|On ne pouvait pas entrer sans carte.|We couldn't get in without a card.", "fut|Vous pourrez payer sur place.|You'll be able to pay there.", "perf|Je n'ai pas pu dormir.|I couldn't sleep.")
P("capacidad", "a1", "Je sais + infinitif", "I can / I know how to…", "For something you have learnt. In Belgium you may hear savoir where France says pouvoir.",
  "pres|Ma fille sait déjà lire.|My daughter can already read.", "impf|À dix ans, je savais faire du pain.|At ten I knew how to make bread.", "fut|Bientôt, tu sauras conduire.|Soon you'll be able to drive.")
P("capacidad", "a2", "Je connais + nom", "I know (a person, a place)", "connaître + noun. Before que, où or an infinitive, use savoir.",
  "pres|Vous connaissez un bon dentiste ?|Do you know a good dentist?", "perf|J'ai connu ma femme à l'université.|I met my wife at university.", "impf|Il connaissait chaque rue du quartier.|He knew every street in the neighbourhood.")
P("capacidad", "a1", "Je sais que… / Je ne sais pas si…", "I know that… / I don't know if…", "Never leave out que as English does with 'that'. In fast speech, « je ne sais pas » becomes « j'sais pas ».",
  "pres|Je ne sais pas où j'ai mis mes lunettes.|I don't know where I put my glasses.", "impf|Je ne savais pas que tu jouais du piano.|I didn't know you played the piano.", "fut|On saura demain si c'est possible.|We'll know tomorrow whether it's possible.", "perf|Comment as-tu su que j'étais là ?|How did you find out I was here?")
P("capacidad", "b1", "J'arrive à + infinitif", "I manage to…", "Everyday French for managing something hard. In the negative: 'I can't, although I'm trying'.",
  "pres|Je n'arrive pas à ouvrir ce bocal.|I can't get this jar open.", "perf|Elle est arrivée à le convaincre.|She managed to persuade him.", "fut|Vous y arriverez, c'est sûr.|You'll manage, for sure.", "impf|Je n'arrivais plus à respirer.|I couldn't breathe any more.")
P("capacidad", "b1", "Je suis capable de…", "I'm able to / capable of…", "de + infinitive. It often sounds like praise, a challenge or a warning.",
  "pres|Tu es capable de faire beaucoup mieux.|You can do much better.", "impf|Elle était capable de lire toute la nuit.|She was capable of reading all night.", "cond|Seriez-vous capable de travailler en équipe ?|Would you be able to work in a team?")

# ── Obligation and advice
P("obligacion", "a1", "Je dois + infinitif", "I have to / must…", "devoir also expresses probability: « Il doit être tard » = it must be late.",
  "pres|Je dois rendre ce livre aujourd'hui.|I have to return this book today.", "perf|Nous avons dû prendre un taxi.|We had to take a taxi.", "fut|Tu devras signer ici et là.|You'll have to sign here and here.", "impf|Je devais partir à six heures, mais le train est en retard.|I was supposed to leave at six, but the train is late.")
P("obligacion", "a2", "Il faut + infinitif", "You have to / It is necessary to…", "Impersonal: the subject is always il. « Il ne faut pas » = you mustn't, not 'you needn't'.",
  "pres|Il faut composter le billet avant de monter.|You have to stamp the ticket before you get on.", "perf|Il a fallu tout recommencer.|We had to start all over again.", "fut|Il faudra arriver en avance.|We'll have to get there early.", "impf|Il fallait me le dire !|You should have told me!")
P("obligacion", "a2", "Tu devrais… / Vous devriez…", "You should…", "The conditional of devoir is the normal way to give advice.",
  "cond|Tu devrais goûter ce fromage.|You should taste this cheese.", "cond|Vous devriez en parler à un avocat.|You should talk to a lawyer about it.", "cond|On aurait dû partir plus tôt.|We should have left earlier.")
P("obligacion", "b1", "Il faut que + subjonctif", "(Someone) has to…", "The subjunctive says who must act. In speech the ne of the negative often falls.",
  "subj|Il faut que je finisse ce rapport.|I have to finish this report.", "subj|Il faudrait que vous soyez là à neuf heures.|You'd need to be here at nine.", "subj|Il fallait que nous prenions une décision.|We had to make a decision.")
P("obligacion", "a2", "Tu n'as pas besoin de…", "You don't have to…", "This is 'needn't'. « Tu ne dois pas » means 'you mustn't'.",
  "pres|Tu n'as pas besoin de t'excuser.|You don't have to apologise.", "fut|Vous n'aurez pas besoin de revenir.|You won't need to come back.", "perf|Je n'ai pas eu besoin d'insister.|I didn't have to insist.")
P("obligacion", "b1", "Il vaut mieux… / Tu ferais mieux de…", "It's better to… / You'd better…", "Il vaut mieux + infinitive without de, but tu ferais mieux de + infinitive. The second one can sound like a threat.",
  "pres|Il vaut mieux réserver à l'avance.|It's better to book ahead.", "cond|Tu ferais mieux de te taire.|You'd better keep quiet.", "cond|Il aurait mieux valu attendre.|It would have been better to wait.")

# ── Plans and suggestions
P("planes", "a1", "Je vais + infinitif", "I'm going to…", "The everyday future. Negation goes around aller: « Je ne vais pas sortir ».",
  "fut|Je vais repeindre la cuisine ce week-end.|I'm going to repaint the kitchen this weekend.", "impf|J'allais justement t'écrire.|I was just about to write to you.", "fut|On ne va pas attendre toute la journée !|We're not going to wait all day!")
P("planes", "a1", "On y va ? / Allons-y !", "Shall we go? / Let's go!", "on is the everyday 'we'. « Vas-y ! » means 'go ahead!'.",
  "pres|Tout le monde est prêt ? On y va !|Is everybody ready? Let's go!", "imp|Allons-y à pied, ce n'est pas loin.|Let's walk there, it isn't far.", "perf|Finalement, on y est allés sans toi.|In the end we went without you.")
P("planes", "a2", "Si on + imparfait ?", "How about …ing?", "An imparfait form, but it speaks about now or later.",
  "impf|Si on invitait les voisins ?|How about inviting the neighbours?", "impf|Et si on faisait une pause ?|What if we took a break?", "impf|Si nous partions plutôt vendredi ?|What about leaving on Friday instead?")
P("planes", "a2", "Ça te dit de… ?", "Do you fancy …ing?", "Informal, with te. With vous, say « Ça vous dirait de… ? ».",
  "pres|Ça te dit de manger une glace ?|Do you fancy an ice cream?", "cond|Ça vous dirait de visiter le port ?|Would you like to visit the harbour?", "impf|Ça ne me disait rien, alors je suis resté.|I didn't fancy it, so I stayed.")
P("planes", "b1", "J'ai l'intention de… / Je compte…", "I intend to…", "avoir l'intention de + infinitive, but compter + infinitive without de.",
  "pres|Je compte rester jusqu'à jeudi.|I intend to stay until Thursday.", "impf|Elle avait l'intention de vendre sa maison.|She intended to sell her house.", "perf|Je n'ai jamais eu l'intention de te blesser.|I never meant to hurt you.")
P("planes", "a1", "On se retrouve où ? / à quelle heure ?", "Where / When shall we meet?", "se retrouver = meet by arrangement; se rencontrer = meet by chance or for the first time.",
  "pres|On se retrouve devant le cinéma ?|Shall we meet outside the cinema?", "fut|Nous nous retrouverons à la sortie du métro.|We'll meet at the metro exit.", "perf|Ils se sont retrouvés à la terrasse d'un café.|They met up outside a café.")

# ── Asking, offering, favours
P("pedir", "a1", "Je peux avoir… ?", "Can I have…?", "Fine in a café or at home. More polite: « Est-ce que je pourrais avoir… ? »",
  "pres|Je peux avoir un verre d'eau ?|Can I have a glass of water?", "cond|Est-ce que je pourrais avoir une autre serviette ?|Could I have another towel?", "perf|Tu as pu avoir des places ?|Were you able to get seats?")
P("pedir", "a2", "Tu peux… ? / Pourriez-vous… ?", "Can you…? / Could you…?", "Pourriez-vous is formal and very polite; tu peux is for friends and family.",
  "pres|Tu peux me passer le sel ?|Can you pass me the salt?", "cond|Pourriez-vous m'indiquer la sortie ?|Could you show me the way out?", "fut|Tu pourras arroser mes plantes en août ?|Will you be able to water my plants in August?")
P("pedir", "a1", "Tu veux… ? / Vous voulez… ?", "Would you like…?", "The answer is « Oui, je veux bien » (yes, please) or « Non, merci ». « Merci » alone often means no.",
  "pres|Vous voulez encore un peu de soupe ?|Would you like a little more soup?", "cond|Voudriez-vous vous asseoir ?|Would you like to sit down?", "perf|Il n'a pas voulu d'aide.|He didn't want any help.")
P("pedir", "a2", "Tu peux me prêter… ?", "Can you lend me…?", "prêter = lend, emprunter = borrow. « Je t'emprunte ton stylo » means I'm borrowing it.",
  "pres|Tu me prêtes ton chargeur cinq minutes ?|Will you lend me your charger for five minutes?", "fut|Je te prêterai ma tente pour les vacances.|I'll lend you my tent for the holidays.", "perf|On m'a prêté un appartement à Nice.|Someone lent me a flat in Nice.", "cond|Vous me prêteriez votre échelle ?|Would you lend me your ladder?")
P("pedir", "a2", "Je peux t'aider ? / Je peux vous aider ?", "Can I help you?", "aider takes a direct object: « Je l'aide ». Then à + infinitive: aider à porter.",
  "pres|Je peux vous aider à porter ça ?|Can I help you carry that?", "perf|Mon voisin m'a aidé à déménager.|My neighbour helped me move house.", "fut|Je t'aiderai après le dîner.|I'll help you after dinner.", "imp|Aidez-moi, je suis coincé !|Help me, I'm stuck!")
P("pedir", "b1", "Ça te / vous dérangerait de… ?", "Would you mind …ing?", "To agree to help, answer « Non, pas du tout » (no, not at all), as in English.",
  "cond|Ça vous dérangerait de changer de place ?|Would you mind changing seats?", "pres|Ça te dérange si j'ouvre la fenêtre ?|Do you mind if I open the window?", "perf|J'espère que le bruit ne vous a pas dérangés.|I hope the noise didn't bother you.")

# ── Everyday questions
P("preguntas", "a1", "Qu'est-ce que… ?", "What…?", "que becomes qu' before a vowel. At the end of a question, 'what' is quoi: « Tu fais quoi ? »",
  "pres|Qu'est-ce que tu fais ce soir ?|What are you doing tonight?", "perf|Qu'est-ce que vous avez mangé ?|What did you eat?", "fut|Qu'est-ce qu'on va dire à Paul ?|What are we going to tell Paul?", "cond|Qu'est-ce que tu ferais à ma place ?|What would you do in my place?")
P("preguntas", "a1", "Où est… ? / C'est où ?", "Where is…?", "où with an accent. In conversation the question word often goes to the end.",
  "pres|Où sont les toilettes, s'il vous plaît ?|Where are the toilets, please?", "impf|Tu étais où hier après-midi ?|Where were you yesterday afternoon?", "perf|Où as-tu acheté ces bottes ?|Where did you buy those boots?")
P("preguntas", "a1", "Quand est-ce que… ?", "When…?", "In liaison the d of quand sounds like t: quand‿est-ce que.",
  "pres|Quand est-ce que vous ouvrez ?|When do you open?", "fut|Quand est-ce que tu reviendras nous voir ?|When will you come back to see us?", "perf|Quand est-ce qu'ils sont partis ?|When did they leave?")
P("preguntas", "a1", "Pourquoi… ? — Parce que…", "Why…? — Because…", "« Pourquoi pas ? » = why not? Two words in the answer: parce que.",
  "pres|Pourquoi est-ce que tu ris ?|Why are you laughing?", "perf|Pourquoi ne m'as-tu rien dit ?|Why didn't you tell me anything?", "impf|Pourquoi la porte était-elle ouverte ?|Why was the door open?")
P("preguntas", "a1", "Combien de… ?", "How many / How much…?", "de without an article, for both 'many' and 'much'.",
  "pres|Combien de sucres prenez-vous ?|How many sugars do you take?", "perf|Combien de temps as-tu attendu ?|How long did you wait?", "fut|Combien de personnes viendront ?|How many people will come?")
P("preguntas", "a1", "Quel / Quelle… ?", "What / Which…?", "Agrees with the noun: quel jour, quelle heure, quels films, quelles langues.",
  "pres|Quelle est votre adresse ?|What is your address?", "perf|Quel bus as-tu pris ?|Which bus did you take?", "cond|Quelle couleur choisiriez-vous ?|Which colour would you choose?")
P("preguntas", "a2", "C'est à qui ?", "Whose is it?", "Answer with a stressed pronoun: « C'est à moi ». « C'est à qui ? » in a queue also means 'whose turn is it?'",
  "pres|Ce parapluie, il est à qui ?|Whose umbrella is this?", "impf|La maison jaune était à mes grands-parents.|The yellow house belonged to my grandparents.", "fut|Un jour, tout ça sera à toi.|One day all this will be yours.")

# ── Where things are
P("ubicacion", "a1", "Il y a… (dans, sur, près de)", "There is / There are…", "One form for singular and plural. In the negative: « Il n'y a pas de… ».",
  "pres|Il y a une boulangerie au coin de la rue.|There's a bakery on the corner.", "impf|Il y avait un vieux moulin ici.|There used to be an old mill here.", "fut|Il y aura une piscine à l'hôtel.|There will be a pool at the hotel.", "perf|Il y a eu un problème dans l'ascenseur.|There was a problem in the lift.")
P("ubicacion", "a1", "… se trouve…", "… is (located)…", "A little more formal than être, good for places and buildings.",
  "pres|La mairie se trouve en face de l'église.|The town hall is opposite the church.", "impf|L'entrée se trouvait derrière le garage.|The entrance was behind the garage.", "fut|Votre bureau se trouvera au troisième étage.|Your office will be on the third floor.")
P("ubicacion", "a1", "C'est à côté de / près de / loin de…", "It's next to / near / far from…", "de + le = du, de + les = des: « à côté du parc ».",
  "pres|C'est à côté du parc, tu ne peux pas te tromper.|It's next to the park, you can't miss it.", "impf|On était assis loin de la scène.|We were sitting far from the stage.", "cond|J'aimerais vivre près de la mer.|I'd like to live near the sea.")
P("ubicacion", "a2", "C'est à dix minutes / à deux kilomètres", "It's ten minutes / two kilometres away", "Distance needs à. Add « à pied » or « en voiture » after it.",
  "pres|La plage est à dix minutes à pied.|The beach is a ten-minute walk away.", "impf|L'école était à deux kilomètres de chez nous.|The school was two kilometres from our house.", "fut|Avec le tram, tu seras à un quart d'heure du centre.|With the tram, you'll be a quarter of an hour from the centre.")
P("ubicacion", "a2", "Je l'ai mis / laissé…", "I put it / left it…", "mettre = put, laisser = leave, oublier = leave by mistake.",
  "perf|J'ai mis les verres dans le placard du haut.|I put the glasses in the top cupboard.", "imp|Laisse tes chaussures dans l'entrée.|Leave your shoes in the hall.", "pqp|Il avait oublié son sac sur un banc.|He had left his bag on a bench.")
P("ubicacion", "a2", "au nord / au sud / à l'est / à l'ouest de…", "north / south / east / west of…", "« au nord de » = outside it; « dans le nord de » = inside it.",
  "pres|Lille se situe dans le nord de la France.|Lille is in the north of France.", "impf|Leur ferme était au sud du fleuve.|Their farm was south of the river.", "perf|Nous avons roulé vers l'ouest toute la journée.|We drove west all day.")

# ── Time and duration
P("tiempo", "a1", "Il est … heure(s)", "It's … o'clock", "Always say heure(s): « il est trois heures ». Timetables use the 24-hour clock.",
  "pres|Il est déjà onze heures et quart.|It's already a quarter past eleven.", "impf|Il était minuit quand on s'est couchés.|It was midnight when we went to bed.", "fut|Il sera trop tard pour dîner.|It will be too late for dinner.")
P("tiempo", "a2", "depuis + durée / date", "for / since", "If it's still true, use the present: « J'attends depuis une heure ».",
  "pres|J'apprends le français depuis un an.|I've been learning French for a year.", "impf|Il neigeait depuis deux jours.|It had been snowing for two days.", "perf|Je ne l'ai pas revue depuis Noël.|I haven't seen her since Christmas.")
P("tiempo", "a2", "il y a + durée", "… ago", "il y a comes before the time: « il y a deux ans ». Don't mix it up with « il y a » = there is.",
  "perf|J'ai arrêté de fumer il y a deux ans.|I stopped smoking two years ago.", "impf|Il y a dix ans, ce quartier était très calme.|Ten years ago this area was very quiet.", "perf|Ta mère a appelé il y a cinq minutes.|Your mother rang five minutes ago.")
P("tiempo", "a2", "dans + durée", "in (from now)", "dans deux jours = two days from now; en deux jours = it takes two days.",
  "fut|Le magasin fermera dans dix minutes.|The shop will close in ten minutes.", "pres|On part dans une semaine.|We're leaving in a week.", "perf|Elle a fait ses valises en cinq minutes.|She packed her bags in five minutes.")
P("tiempo", "a2", "pendant + durée", "for / during", "A finished period. Don't use pour for time spent: « J'ai dormi pendant dix heures ».",
  "perf|Il a parlé pendant deux heures sans notes.|He spoke for two hours without notes.", "fut|Je serai absente pendant tout le mois de mai.|I'll be away for the whole of May.", "impf|Pendant l'orage, les enfants comptaient les éclairs.|During the storm the children were counting the flashes of lightning.")
P("tiempo", "a2", "Je viens de + infinitif", "I've just…", "Present of venir + de. In the past: « Je venais de… » = I had just…",
  "pres|Je viens de recevoir votre message.|I've just received your message.", "impf|Nous venions d'arriver quand tu as sonné.|We had just arrived when you rang the bell.", "pres|Le facteur vient de passer.|The postman has just been.")
P("tiempo", "b1", "avant de + infinitif / après avoir + participe", "before …ing / after …ing", "après needs a past infinitive: après avoir mangé, après être sorti.",
  "imp|Éteins la lumière avant de partir.|Turn off the light before you leave.", "perf|Après avoir lu la lettre, elle a souri.|After reading the letter, she smiled.", "fut|Je déciderai après avoir visité les deux maisons.|I'll decide after visiting both houses.")

# ── Habits and routine
P("rutina", "a1", "D'habitude, je…", "Usually, I…", "The habit is in the present, or the imparfait for the past.",
  "pres|D'habitude, je déjeune à la cantine.|I usually have lunch in the canteen.", "impf|D'habitude, il nous attendait devant la grille.|He usually waited for us at the gate.", "perf|Pour une fois, elle est arrivée à l'heure.|For once, she arrived on time.")
P("rutina", "a1", "Je me lève / Je me couche à…", "I get up / go to bed at…", "Reflexive: the pronoun changes with the person, and the past takes être.",
  "pres|En semaine, je me lève à six heures et demie.|On weekdays I get up at half past six.", "perf|Vous vous êtes couchés tard hier ?|Did you go to bed late yesterday?", "fut|Demain, on se lèvera avec le soleil.|Tomorrow we'll get up with the sun.", "imp|Couche-toi, tu as école demain.|Go to bed, you've got school tomorrow.")
P("rutina", "a1", "une fois / deux fois par semaine", "once / twice a week", "par = per. fois never changes: une fois, dix fois.",
  "pres|Je nage deux fois par semaine.|I swim twice a week.", "impf|On mangeait du poisson une fois par semaine.|We ate fish once a week.", "fut|Vous prendrez ce sirop trois fois par jour.|You will take this syrup three times a day.")
P("rutina", "a1", "toujours, souvent, parfois, jamais", "always, often, sometimes, never", "They follow the verb. jamais needs ne: « Je ne bois jamais de café ».",
  "pres|Je ne prends jamais l'ascenseur.|I never take the lift.", "impf|Mon père chantait souvent sous la douche.|My father often sang in the shower.", "perf|Tu as toujours été gentil avec moi.|You've always been kind to me.")
P("rutina", "b1", "J'ai l'habitude de…", "I'm used to …ing / I usually…", "de + infinitive or noun. « Prendre l'habitude de » = get into the habit.",
  "pres|J'ai l'habitude de travailler la nuit.|I'm used to working at night.", "impf|Elle avait l'habitude de noter ses rêves.|She used to write down her dreams.", "perf|J'ai pris l'habitude de marcher le soir.|I've got into the habit of walking in the evening.")
P("rutina", "a2", "Avant, je + imparfait", "I used to…", "'Used to' has no word of its own in French: the imparfait says it.",
  "impf|Avant, je fumais un paquet par jour.|I used to smoke a packet a day.", "impf|Avant, vous aviez les cheveux longs, non ?|You used to have long hair, didn't you?", "pres|Avant, je prenais la voiture ; maintenant, je circule à vélo.|I used to take the car; now I get around by bike.")

# ── Opinions and agreeing
P("opinion", "a1", "Je pense que… / Je crois que…", "I think (that)… / I believe…", "Never drop que. After the negative, careful French uses the subjunctive.",
  "pres|Je pense que c'est une bonne affaire.|I think it's a good deal.", "impf|Je croyais que le musée était gratuit.|I thought the museum was free.", "subj|Je ne pense pas qu'il ait raison.|I don't think he's right.", "fut|Je crois qu'elle dira oui.|I think she'll say yes.")
P("opinion", "a2", "À mon avis, …", "In my opinion, …", "Don't add « je pense que » after it: one of the two is enough.",
  "pres|À mon avis, ce prix est exagéré.|In my opinion, that price is too high.", "fut|À notre avis, le projet prendra deux ans.|In our opinion, the project will take two years.", "perf|À mon avis, l'arbitre s'est trompé.|In my opinion, the referee got it wrong.")
P("opinion", "a2", "Je trouve que… / Je trouve ça…", "I find that… / I find it…", "The adjective after ça is masculine: « Je trouve ça intéressant ».",
  "pres|Je trouve ça un peu bizarre.|I find that a bit odd.", "perf|J'ai trouvé la pièce trop longue.|I found the play too long.", "impf|Elle trouvait que je travaillais trop.|She thought I worked too much.")
P("opinion", "a2", "Je suis d'accord (avec…)", "I agree (with…)", "It is être, not faire or avoir: « Je suis d'accord ». Alone, « D'accord ! » means OK.",
  "pres|Je suis tout à fait d'accord avec vous.|I completely agree with you.", "impf|Au début, personne n'était d'accord.|At first nobody agreed.", "cond|Tu serais d'accord pour partager les frais ?|Would you agree to share the costs?")
P("opinion", "a1", "Tu as raison / Tu as tort", "You're right / You're wrong", "avoir, not être. « Vous avez tort » is blunt: soften it with « je crois que ».",
  "pres|Tu as raison, il vaut mieux attendre.|You're right, it's better to wait.", "impf|Il avait tort, mais il ne l'a jamais dit.|He was wrong, but he never said so.", "perf|Vous avez eu raison d'insister.|You were right to insist.")
P("opinion", "a2", "Ça dépend (de…)", "It depends (on…)", "'On' is de here: « Ça dépend du temps ». « Ça dépend si… » is common in speech.",
  "pres|Ça dépend du prix des billets.|It depends on the price of the tickets.", "fut|Ça dépendra de la météo.|It'll depend on the weather.", "impf|Tout dépendait de sa réponse.|Everything depended on his answer.")
P("opinion", "b2", "J'ai l'impression que… / On dirait que…", "I have the feeling that… / It looks as if…", "Both take the indicative. « On dirait » is a conditional, but simply means 'it looks like'.",
  "pres|J'ai l'impression que tu ne m'écoutes pas.|I have the feeling you're not listening to me.", "cond|On dirait qu'il va neiger.|It looks as if it's going to snow.", "impf|Nous avions l'impression d'être suivis.|We had the feeling we were being followed.")

# ── Feelings and states
P("sentimientos", "a1", "Je suis content(e) / triste / en colère", "I'm happy / sad / angry", "Agree the adjective: contente for a woman. « En colère » never changes.",
  "pres|Je suis très contente de te revoir.|I'm very happy to see you again.", "impf|Les enfants étaient tristes de partir.|The children were sad to leave.", "fut|Papa sera en colère s'il voit ça.|Dad will be angry if he sees that.", "cond|On serait ravis de vous accueillir.|We'd be delighted to have you.")
P("sentimientos", "a1", "J'ai faim / soif / froid / chaud / sommeil", "I'm hungry / thirsty / cold / hot / sleepy", "avoir + noun. « Je suis chaud » doesn't mean 'I'm hot': avoid it.",
  "pres|J'ai froid, tu peux fermer la fenêtre ?|I'm cold, can you close the window?", "impf|Nous avions tellement soif !|We were so thirsty!", "fut|Prends un gâteau, tu auras faim plus tard.|Take a cake, you'll be hungry later.")
P("sentimientos", "a1", "J'ai peur de…", "I'm afraid of…", "de + noun or infinitive: peur du noir, peur de tomber.",
  "pres|Il a peur des araignées.|He's afraid of spiders.", "impf|J'avais peur de te réveiller.|I was afraid of waking you.", "perf|Oh ! Tu m'as fait peur !|Oh! You scared me!", "subj|J'ai peur qu'il soit malade.|I'm afraid he may be ill.")
P("sentimientos", "a2", "Tu me manques", "I miss you", "Turn English round: the person you miss is the subject.",
  "pres|Mes amis de Dakar me manquent.|I miss my friends in Dakar.", "fut|Tu vas nous manquer !|We're going to miss you!", "perf|Est-ce que je t'ai manqué ?|Did you miss me?")
P("sentimientos", "a2", "J'en ai marre de…", "I'm fed up with…", "Informal. At work, say « J'en ai assez ». In Québec you'll hear « J'suis tanné ».",
  "pres|J'en ai marre de ces travaux.|I'm fed up with this building work.", "impf|Elle en avait marre d'attendre.|She was fed up with waiting.", "perf|Un jour, j'en ai eu marre et j'ai démissionné.|One day I got fed up and resigned.")
P("sentimientos", "b1", "Je suis content(e) que + subjonctif", "I'm glad that…", "Feelings about someone else take the subjunctive. The same person: de + infinitive.",
  "subj|Je suis contente que tu sois là.|I'm glad you're here.", "subj|Elle était triste que nous partions si tôt.|She was sad that we were leaving so early.", "subj|Je suis désolé que vous ayez attendu.|I'm sorry that you had to wait.")

# ── Telling what happened
P("pasado", "a1", "Hier, j'ai…", "Yesterday, I…", "One completed event after another: passé composé.",
  "perf|Hier, j'ai mangé chez ma tante.|Yesterday I ate at my aunt's.", "perf|Samedi, on a fait du vélo dans la forêt.|On Saturday we went cycling in the forest.", "perf|Ce matin, elle a raté son train.|She missed her train this morning.")
P("pasado", "a2", "Je suis allé(e) / sorti(e) / resté(e)…", "I went / went out / stayed…", "Verbs of coming, going and staying take être, and the participle agrees with the subject.",
  "perf|Je suis allée au marché avec Rosa.|I went to the market with Rosa. (a woman)", "perf|Nous sommes restés à la maison à cause de la neige.|We stayed at home because of the snow.", "pqp|Ils étaient déjà sortis quand j'ai appelé.|They had already gone out when I rang.")
P("pasado", "a2", "J'étais en train de… quand…", "I was …ing when…", "The scene in the imparfait, the event in the passé composé.",
  "impf|J'étais en train de cuisiner quand la lumière s'est éteinte.|I was cooking when the light went out.", "impf|Elle dormait quand le téléphone a sonné.|She was asleep when the phone rang.", "impf|On regardait un film quand quelqu'un a frappé.|We were watching a film when someone knocked.")
P("pasado", "a2", "D'abord…, ensuite…, enfin…", "First…, then…, finally…", "puis and ensuite both mean 'then'; « et puis » is very common in speech.",
  "perf|D'abord, on a visité le fort, ensuite, on a déjeuné au port.|First we visited the fort, then we had lunch at the harbour.", "imp|D'abord, épluchez les légumes, puis coupez-les.|First peel the vegetables, then cut them.", "fut|D'abord, je finirai ce chapitre ; ensuite, je te rejoindrai.|First I'll finish this chapter; then I'll join you.")
P("pasado", "a2", "Tout à coup, … / Soudain, …", "Suddenly, …", "They announce an event, so the passé composé normally follows.",
  "perf|Tout à coup, le chien a aboyé.|Suddenly the dog barked.", "perf|Soudain, tout le monde s'est tu.|Suddenly everybody went quiet.", "pres|Hier soir, je lis tranquillement et tout à coup, plus d'électricité !|Last night I'm reading quietly and suddenly the power's gone!")
P("pasado", "b1", "J'avais déjà… / Je n'avais jamais…", "I had already… / I had never…", "Plus-que-parfait: earlier than another moment in the past.",
  "pqp|Le film avait déjà commencé.|The film had already started.", "pqp|Je n'avais jamais vu autant d'étoiles.|I had never seen so many stars.", "pqp|Elle avait déjà payé quand nous sommes arrivés à la caisse.|She had already paid when we got to the till.")
P("pasado", "b1", "Il m'est arrivé quelque chose de…", "Something … happened to me", "quelque chose de + masculine adjective. The empty il is the subject, so arrivé doesn't change.",
  "perf|Il m'est arrivé quelque chose d'incroyable.|Something incredible happened to me.", "pres|Il arrive que le bus soit en retard.|The bus is sometimes late.", "perf|Qu'est-ce qui vous est arrivé ?|What happened to you?")

# ── Future and predictions
P("futuro", "a2", "Demain, il y aura / il fera…", "Tomorrow there will be / it will be…", "The futur simple is the tense of forecasts and announcements.",
  "fut|Demain, il y aura du brouillard dans la vallée.|Tomorrow there will be fog in the valley.", "fut|La semaine prochaine, il fera plus doux.|Next week it will be milder.", "fut|En 2050, nos villes seront différentes.|In 2050 our cities will be different.")
P("futuro", "a2", "Quand + futur, …", "When…, I'll…", "French uses the future after quand; English uses the present.",
  "fut|Quand je serai à la retraite, je voyagerai.|When I'm retired, I'll travel.", "fut|Quand tu arriveras, envoie-moi un message.|When you arrive, send me a message.", "fut|Dès que nous aurons les résultats, nous vous écrirons.|As soon as we have the results, we'll write to you.")
P("futuro", "a2", "Un jour, je…", "One day, I'll…", "For dreams and distant plans, the futur simple is better than « je vais ».",
  "fut|Un jour, je traverserai l'Atlantique à la voile.|One day I'll sail across the Atlantic.", "fut|Un jour, vous rirez de cette histoire.|One day you'll laugh about this.", "cond|Un jour, j'aimerais ouvrir une librairie.|One day I'd like to open a bookshop.")
P("futuro", "b1", "Je suis sûr(e) que… / Ça m'étonnerait que…", "I'm sure that… / I'd be surprised if…", "Certainty takes the indicative, surprise or doubt the subjunctive.",
  "fut|Je suis sûre que tu vas réussir.|I'm sure you're going to succeed.", "subj|Ça m'étonnerait qu'il vienne.|I'd be surprised if he came.", "impf|On était sûrs que l'équipe allait gagner.|We were sure the team was going to win.")
P("futuro", "b1", "Il y a des chances que… / Il risque de…", "There's a good chance that… / … is likely to…", "« risquer de » is for something unwelcome. « Il y a des chances que » takes the subjunctive.",
  "pres|Prends un pull, il risque de faire froid.|Take a jumper, it's likely to be cold.", "subj|Il y a des chances que la route soit fermée.|There's a good chance the road is closed.", "impf|Le toit risquait de s'effondrer.|The roof was in danger of collapsing.")
P("futuro", "b1", "D'ici + moment, j'aurai…", "By…, I will have…", "Futur antérieur: finished before a future moment.",
  "fut|D'ici vendredi, j'aurai terminé la traduction.|By Friday I'll have finished the translation.", "fut|D'ici là, tu auras oublié cette dispute.|By then you'll have forgotten this argument.", "fut|Dans un mois, ils auront déménagé.|In a month they will have moved.")

# ── Comparing
P("comparar", "a2", "plus / moins / aussi … que", "more / less / as … than, as", "After que, use moi, toi, lui, eux: « plus grand que moi ».",
  "pres|Ma valise est plus lourde que la tienne.|My suitcase is heavier than yours.", "impf|Les loyers étaient moins chers qu'aujourd'hui.|Rents were lower than they are today.", "fut|Le prochain voyage sera aussi beau que celui-ci.|The next trip will be as beautiful as this one.")
P("comparar", "a2", "meilleur(e) / mieux que", "better than", "meilleur describes a noun, mieux a verb. « Plus bon » is wrong.",
  "pres|Ta recette est meilleure que la mienne.|Your recipe is better than mine.", "perf|J'ai mieux dormi que la nuit dernière.|I slept better than last night.", "cond|Avec des lunettes, tu verrais mieux.|You'd see better with glasses.")
P("comparar", "a2", "le plus / le moins … de", "the most / the least … in", "'In' after a superlative is de: « le plus vieux pont de la ville ».",
  "pres|C'est le plus vieux pont de la ville.|It's the oldest bridge in the city.", "perf|Elle a choisi le plat le moins cher.|She chose the cheapest dish.", "impf|J'étais le plus timide de la classe.|I was the shyest in the class.")
P("comparar", "a2", "plus de / moins de / autant de + nom", "more / less, fewer / as much, as many + noun", "Quantities of things need de; for adjectives use plus, moins, aussi alone.",
  "pres|Il y a moins de touristes en novembre.|There are fewer tourists in November.", "perf|Tu as fait autant de fautes que moi.|You made as many mistakes as me.", "cond|Je voudrais avoir plus de temps libre.|I'd like to have more free time.")
P("comparar", "a2", "le même / la même … que", "the same … as", "'As' is que. In the plural: les mêmes.",
  "pres|Nous avons le même âge que vos fils.|We're the same age as your sons.", "perf|Elle a acheté les mêmes chaussures que moi !|She bought the same shoes as me!", "impf|On prenait le même bus que le professeur.|We used to take the same bus as the teacher.")
P("comparar", "b1", "de plus en plus / de moins en moins", "more and more / less and less", "Before a noun, add de: « de plus en plus de vélos ».",
  "pres|Les jours sont de plus en plus courts.|The days are getting shorter and shorter.", "perf|J'ai mangé de moins en moins de viande cette année.|I've eaten less and less meat this year.", "fut|Il y aura de plus en plus de voitures électriques.|There will be more and more electric cars.")
P("comparar", "b1", "Plus…, plus… / Plus…, moins…", "The more…, the more… / the less…", "No article before plus, and the order stays subject + verb.",
  "pres|Plus je lis, plus j'apprends.|The more I read, the more I learn.", "impf|Plus on montait, moins il y avait d'arbres.|The higher we climbed, the fewer trees there were.", "fut|Plus tu attendras, plus ce sera difficile.|The longer you wait, the harder it will be.")

# ── Reasons and purpose
P("causa", "a1", "parce que… / car…", "because…", "parce que answers « Pourquoi ? »; car is mostly written, and doesn't start a sentence.",
  "pres|Je rentre parce que j'ai mal à la tête.|I'm going home because I've got a headache.", "perf|Il a souri parce qu'il t'a reconnu.|He smiled because he recognised you.", "impf|Le parc a fermé, car il manquait des gardiens.|The park closed because there weren't enough wardens.")
P("causa", "a1", "pour + infinitif", "(in order) to…", "'To' for a purpose is pour. After aller or venir you can leave it out.",
  "pres|J'économise pour acheter une moto.|I'm saving up to buy a motorbike.", "perf|Nous nous sommes arrêtés pour prendre des photos.|We stopped to take photos.", "fut|Il ira à Tunis pour voir sa famille.|He'll go to Tunis to see his family.")
P("causa", "a2", "à cause de… / grâce à…", "because of… / thanks to…", "à cause de for a bad or neutral result, grâce à for a good one. Both are followed by a noun.",
  "perf|Le match a été annulé à cause de la pluie.|The match was cancelled because of the rain.", "perf|J'ai trouvé ce travail grâce à une amie.|I found this job thanks to a friend.", "pres|Grâce à ce traitement, elle va mieux.|Thanks to this treatment, she's better.")
P("causa", "a2", "alors / donc / c'est pourquoi", "so / therefore / that's why", "alors is spoken, donc works everywhere, « c'est pourquoi » is more formal than « c'est pour ça que ».",
  "perf|Il pleuvait, alors j'ai pris un taxi.|It was raining, so I took a taxi.", "pres|Je travaille demain, donc je ne reste pas tard.|I'm working tomorrow, so I'm not staying late.", "impf|Elle était malade, c'est pour ça qu'elle ne répondait pas.|She was ill, that's why she wasn't answering.")
P("causa", "b1", "comme… / puisque…", "as… / since…", "comme goes at the start of the sentence; puisque gives a reason the other person already knows.",
  "impf|Comme il faisait beau, on a mangé dehors.|As the weather was nice, we ate outside.", "pres|Puisque tu es là, aide-moi !|Since you're here, help me!", "fut|Puisque personne ne veut conduire, je conduirai.|Since nobody wants to drive, I'll drive.")
P("causa", "b1", "pour que + subjonctif", "so that…", "Use pour que when the two subjects are different; otherwise pour + infinitive.",
  "subj|Je parle lentement pour que tout le monde comprenne.|I speak slowly so that everyone understands.", "subj|Elle a laissé la clé pour que nous puissions entrer.|She left the key so that we could get in.", "subj|J'écrirai l'adresse pour que tu ne te perdes pas.|I'll write down the address so that you don't get lost.")

# ── Conditions
P("condicion", "a2", "Si + présent, … futur / impératif", "If…, …will / do…", "Never put the future after si: « si tu viens », not « si tu viendras ».",
  "pres|Si tu as froid, prends mon écharpe.|If you're cold, take my scarf.", "fut|S'il pleut, nous annulerons le pique-nique.|If it rains, we'll cancel the picnic.", "fut|Vous raterez le début si vous ne partez pas maintenant.|You'll miss the beginning if you don't leave now.")
P("condicion", "b1", "Si + imparfait, … conditionnel", "If…, …would…", "Something imagined, now or later. The conditional is never next to si.",
  "cond|Si j'avais un bateau, je partirais demain.|If I had a boat, I'd leave tomorrow.", "cond|Que ferais-tu si tu gagnais au loto ?|What would you do if you won the lottery?", "cond|S'ils habitaient plus près, on se verrait davantage.|If they lived closer, we'd see each other more.")
P("condicion", "b2", "Si + plus-que-parfait, … conditionnel passé", "If … had…, …would have…", "Too late to change it: regret or reproach.",
  "pqp|Si j'avais su, je serais resté chez moi.|If I had known, I would have stayed at home.", "pqp|Si vous aviez réservé, vous auriez eu une table.|If you had booked, you would have got a table.", "pqp|Tu ne serais pas tombé si tu avais regardé devant toi.|You wouldn't have fallen if you had looked where you were going.")
P("condicion", "b1", "à condition que + subjonctif", "provided that…", "Same subject on both sides: à condition de + infinitive.",
  "subj|Tu peux sortir à condition que tu rentres avant minuit.|You can go out provided you're back before midnight.", "subj|J'accepterai à condition que ce soit écrit.|I'll accept provided it's in writing.", "pres|On peut entrer, à condition de se taire.|We can go in, provided we keep quiet.")
P("condicion", "b2", "au cas où + conditionnel", "in case…", "The conditional, not the subjunctive. Alone, « au cas où » means 'just in case'.",
  "cond|Je laisse la lampe allumée au cas où tu rentrerais tard.|I'm leaving the lamp on in case you get home late.", "cond|Prenez un plan, au cas où le téléphone ne marcherait pas.|Take a map, in case the phone doesn't work.", "cond|J'avais emporté un livre, au cas où il faudrait attendre.|I had taken a book in case we had to wait.")
P("condicion", "b1", "sinon", "otherwise / or else", "It saves a whole si clause. At the start of a sentence it also changes the subject: 'apart from that'.",
  "imp|Dépêche-toi, sinon on va rater le bac.|Hurry up, or we'll miss the ferry.", "cond|Je suis pressé, sinon je resterais avec plaisir.|I'm in a hurry, otherwise I'd gladly stay.", "fut|Notez-le, sinon vous l'oublierez.|Write it down, otherwise you'll forget it.")

# ── Contrast
P("contraste", "a1", "mais", "but", "Put mais directly before what surprises. « Mais oui ! » = of course!",
  "pres|C'est petit, mais très lumineux.|It's small but very bright.", "perf|J'ai sonné, mais personne n'a ouvert.|I rang, but nobody answered the door.", "impf|Elle voulait partir, mais il neigeait trop.|She wanted to leave, but it was snowing too hard.")
P("contraste", "a2", "par contre / en revanche", "on the other hand", "par contre in conversation, en revanche in careful writing.",
  "pres|Je n'aime pas la viande ; par contre, j'adore le poisson.|I don't like meat; on the other hand, I love fish.", "perf|Les ventes ont baissé ; en revanche, les visites ont doublé.|Sales have gone down; visits, on the other hand, have doubled.", "fut|Je ne viendrai pas lundi ; par contre, mardi, je serai libre.|I won't come on Monday, but I'll be free on Tuesday.")
P("contraste", "b1", "malgré + nom", "despite / in spite of…", "Followed by a noun, never by de or a verb: « malgré la pluie ».",
  "perf|Malgré la pluie, ils ont joué jusqu'au bout.|Despite the rain, they played to the end.", "impf|Il souriait malgré la douleur.|He was smiling in spite of the pain.", "pres|Malgré son âge, elle court tous les matins.|In spite of her age, she runs every morning.")
P("contraste", "b1", "bien que + subjonctif", "although…", "Subjunctive. In speech people prefer « même si » + indicative.",
  "subj|Bien qu'il soit riche, il vit simplement.|Although he's rich, he lives simply.", "subj|Nous avons continué, bien qu'il fasse nuit.|We went on, although it was dark.", "subj|Bien que tu sois en retard, on t'attendra.|Although you're late, we'll wait for you.")
P("contraste", "b1", "même si + indicatif", "even if / even though", "Follows the rules of si: no future or conditional right after it.",
  "pres|J'irai même si je suis fatigué.|I'll go even if I'm tired.", "impf|Même si tu insistais, il refuserait.|Even if you insisted, he'd refuse.", "perf|On s'est amusés, même si on a perdu.|We had fun, even though we lost.")
P("contraste", "b1", "au lieu de + infinitif", "instead of …ing", "de + infinitive or noun: « au lieu du bus ». The two halves have the same subject.",
  "imp|Au lieu de râler, propose quelque chose !|Instead of moaning, suggest something!", "perf|Elle a pris la mauvaise route au lieu de demander.|She took the wrong road instead of asking.", "cond|Au lieu d'acheter, vous pourriez louer.|Instead of buying, you could rent.")
P("contraste", "a2", "alors que / tandis que", "while / whereas", "They compare two facts and take the indicative.",
  "pres|Lui, il adore l'été, alors que moi, je préfère l'hiver.|He loves summer, whereas I prefer winter.", "impf|Tu dormais tandis que nous faisions le ménage.|You were sleeping while we were doing the housework.", "perf|Il est sorti alors qu'il avait de la fièvre.|He went out even though he had a temperature.")

# ── Shopping and money
P("compras", "a1", "Combien ça coûte ? / C'est combien ?", "How much is it?", "For several things: « Combien coûtent ces gants ? » At the till: « Ça fait combien ? »",
  "pres|C'est combien, les tomates ?|How much are the tomatoes?", "perf|Ça t'a coûté combien ?|How much did it cost you?", "fut|La réparation coûtera environ cent euros.|The repair will cost about a hundred euros.", "cond|Combien coûterait une nuit de plus ?|How much would an extra night cost?")
P("compras", "a1", "Je cherche…", "I'm looking for…", "No preposition: chercher already means 'look for'. If you're only looking: « Je regarde, merci ».",
  "pres|Je cherche un cadeau pour un enfant de six ans.|I'm looking for a present for a six-year-old.", "impf|Je cherchais la même en noir.|I was looking for the same one in black.", "perf|J'ai cherché partout, il n'y en a plus.|I've looked everywhere, there are none left.")
P("compras", "a1", "Vous avez… ? / Est-ce que vous auriez… ?", "Do you have…?", "« Vous auriez… ? » is softer. « Vous l'avez en 40 ? » asks for a size.",
  "pres|Vous avez cette robe en taille 40 ?|Do you have this dress in a size 40?", "cond|Vous n'auriez pas quelque chose de moins cher ?|You wouldn't have anything cheaper, would you?", "fut|Nous aurons d'autres modèles jeudi.|We'll have other models on Thursday.")
P("compras", "a1", "Je peux payer par carte / en espèces ?", "Can I pay by card / in cash?", "par carte, en espèces (or « en liquide »). In Québec, cash is often « comptant ».",
  "pres|On peut payer par carte à partir de cinq euros.|You can pay by card from five euros.", "perf|J'ai payé en espèces, donc je n'ai pas de ticket.|I paid in cash, so I have no receipt.", "fut|Je paierai la moitié maintenant.|I'll pay half now.")
P("compras", "a2", "Je le / la / les prends", "I'll take it / them", "Present, not future, when you decide in a shop. Match the noun: la jupe → je la prends.",
  "pres|Elles sont parfaites, je les prends !|They're perfect, I'll take them!", "perf|Finalement, j'ai pris la bleue.|In the end I took the blue one.", "cond|Je la prendrais bien, mais elle est trop chère.|I'd happily take it, but it's too expensive.")
P("compras", "a2", "Je voudrais échanger / me faire rembourser…", "I'd like to exchange / get a refund for…", "Keep « le ticket de caisse » (the receipt); in Québec, « la facture ».",
  "cond|Je voudrais échanger ce pull contre un plus grand.|I'd like to exchange this jumper for a bigger one.", "perf|Ils ont refusé de me rembourser.|They refused to give me a refund.", "fut|On vous remboursera sous dix jours.|You'll be refunded within ten days.")

# ── Eating out
P("comida", "a1", "Une table pour deux, s'il vous plaît", "A table for two, please", "By phone: « Je voudrais réserver une table ». With a booking: « J'ai réservé au nom de… »",
  "cond|Bonsoir, on voudrait une table pour quatre en terrasse.|Good evening, we'd like a table for four outside.", "perf|J'ai réservé au nom de Lambert.|I've booked under the name of Lambert.", "fut|Nous serons six au lieu de cinq.|There will be six of us instead of five.")
P("comida", "a1", "Je vais prendre… / Pour moi, …", "I'll have…", "prendre, not avoir: « Je vais prendre le poulet ».",
  "fut|Je vais prendre la soupe du jour.|I'll have the soup of the day.", "pres|Pour moi, ce sera… non, je prends plutôt la truite.|For me… no, I'll have the trout instead.", "perf|Tu as pris quoi comme dessert ?|What did you have for dessert?")
P("comida", "a1", "L'addition, s'il vous plaît", "The bill, please", "In a restaurant it's l'addition; la facture is an invoice, but also the word used in Québec.",
  "cond|On pourrait avoir l'addition ?|Could we have the bill?", "pres|Je crois qu'il y a une erreur dans l'addition.|I think there's a mistake in the bill.", "perf|Elle a déjà réglé l'addition, quelle générosité !|She has already paid the bill, how generous!")
P("comida", "a2", "Qu'est-ce que vous me conseillez ?", "What do you recommend?", "conseiller quelque chose à quelqu'un: vous me conseillez, je vous conseille.",
  "pres|Je vous conseille le plat du jour, il est très frais.|I recommend the dish of the day, it's very fresh.", "perf|Le serveur nous a conseillé un vin de la région.|The waiter recommended a local wine.", "cond|Quel fromage me conseilleriez-vous ?|Which cheese would you recommend?")
P("comida", "a2", "Je suis allergique à… / Je ne mange pas de…", "I'm allergic to… / I don't eat…", "à + article: allergique aux noix, au lait. « Je ne mange pas de porc » takes de.",
  "pres|Je suis allergique aux fruits de mer.|I'm allergic to seafood.", "pres|Mon fils ne mange pas de porc.|My son doesn't eat pork.", "impf|Avant, je n'étais allergique à rien.|I used not to be allergic to anything.", "perf|J'ai fait une allergie aux noix l'an dernier.|I had an allergic reaction to nuts last year.")
P("comida", "a2", "C'est bon / délicieux / trop salé", "It's good / delicious / too salty", "After c'est the adjective is masculine, whatever you're eating.",
  "pres|Goûte cette tarte, c'est délicieux !|Taste this tart, it's delicious!", "impf|C'était bon, mais un peu trop salé.|It was good, but a little too salty.", "cond|Ce serait meilleur avec du citron.|It would be better with lemon.")
P("comida", "a2", "sans… / avec…", "without… / with…", "After sans, no article: sans sucre, sans oignons.",
  "pres|Je prends mon café sans sucre.|I take my coffee without sugar.", "cond|Je voudrais une salade avec la sauce à part.|I'd like a salad with the dressing on the side.", "perf|J'ai demandé sans oignons !|I asked for no onions!")

# ── Directions and transport
P("direcciones", "a1", "Pour aller à… ?", "How do I get to…?", "The whole question: « Pour aller à la gare, s'il vous plaît ? » à + le = au.",
  "pres|Pardon, pour aller au stade, c'est par ici ?|Excuse me, is this the way to the stadium?", "perf|Comment avez-vous fait pour aller là-haut ?|How did you get up there?", "fut|Pour aller à l'aéroport, tu prendras la ligne B.|To get to the airport, you'll take line B.")
P("direcciones", "a1", "Prenez… / Tournez… / Continuez…", "Take… / Turn… / Go on…", "à droite = to the right, tout droit = straight on: the t of droit is silent, but you hear it in droite.",
  "imp|Tournez à gauche après la pharmacie.|Turn left after the chemist's.", "imp|Continue tout droit jusqu'au feu.|Go straight on as far as the traffic lights.", "pres|Vous prenez la deuxième rue à droite.|You take the second street on the right.", "perf|On a tourné trop tôt.|We turned too early.")
P("direcciones", "a1", "en bus / en train / à pied / à vélo", "by bus / by train / on foot / by bike", "en for vehicles you sit inside, à for on foot, by bike, on horseback.",
  "pres|Je vais au travail à vélo.|I cycle to work.", "perf|Nous sommes venus en train de nuit.|We came by night train.", "impf|Ma mère rentrait à pied pour économiser.|My mother used to walk home to save money.")
P("direcciones", "a1", "Un aller-retour pour…", "A return ticket to…", "un aller simple = a single. In Québec, « un billet aller-retour » is the usual form.",
  "cond|Je voudrais deux allers-retours pour Bruxelles.|I'd like two return tickets to Brussels.", "perf|J'ai pris un aller simple, je ne sais pas quand je rentre.|I got a single, I don't know when I'm coming back.", "pres|Un aller-retour coûte moins cher le mardi.|A return ticket is cheaper on Tuesdays.")
P("direcciones", "a2", "Il faut descendre à… / changer à…", "You have to get off at… / change at…", "descendre du bus, monter dans le bus.",
  "pres|Il faut changer à la prochaine station.|You have to change at the next station.", "imp|Descendez au terminus.|Get off at the last stop.", "perf|Je suis descendue un arrêt trop tôt.|I got off one stop too early.", "fut|Vous descendrez juste devant le musée.|You'll get off right in front of the museum.")
P("direcciones", "a2", "Je suis perdu(e) / Je me suis trompé(e) de…", "I'm lost / I went the wrong…", "se tromper de + noun without an article: se tromper de rue, de numéro.",
  "pres|Excusez-moi, je suis perdue.|Excuse me, I'm lost. (a woman)", "perf|Nous nous sommes trompés de sortie.|We took the wrong exit.", "fut|Avec ce plan, tu ne te perdras pas.|With this map you won't get lost.")
P("direcciones", "a2", "Le train est en retard / à l'heure", "The train is late / on time", "en retard is after the planned time; tard is late in the day.",
  "pres|Le train de 9 h 05 est en retard.|The 9.05 train is late.", "impf|Pour une fois, le car était à l'heure.|For once the coach was on time.", "fut|L'avion aura une heure de retard.|The plane will be an hour late.")

# ── Phone and messages
P("telefono", "a1", "Allô ? / C'est… à l'appareil", "Hello? / This is…", "Allô is only for the phone. Face to face, say « Bonjour ».",
  "pres|Allô, bonjour, c'est Fatou à l'appareil.|Hello, this is Fatou speaking.", "pres|Allô ? Oui, c'est bien moi.|Hello? Yes, speaking.", "impf|C'était qui au téléphone ?|Who was that on the phone?")
P("telefono", "a2", "Je voudrais parler à…", "I'd like to speak to…", "« C'est de la part de qui ? » = who's calling? « Ne quittez pas » = hold the line.",
  "cond|Bonjour, je voudrais parler à madame Benali.|Hello, I'd like to speak to Mrs Benali.", "pres|Est-ce que je peux parler au responsable ?|Can I speak to the manager?", "perf|J'ai parlé à votre collègue ce matin.|I spoke to your colleague this morning.", "imp|Ne quittez pas, je vous la passe.|Hold the line, I'll put you through to her.")
P("telefono", "a2", "Je te / vous rappelle…", "I'll call you back…", "rappeler takes a direct object: « Je la rappelle ». téléphoner takes à: « Je lui téléphone ».",
  "pres|Je suis dans le métro, je te rappelle !|I'm on the underground, I'll call you back!", "fut|Le médecin vous rappellera en fin de journée.|The doctor will call you back at the end of the day.", "perf|Elle ne m'a jamais rappelé.|She never called me back.")
P("telefono", "a2", "laisser un message", "to leave a message", "On an answering machine: « après le bip » or « après le signal sonore ».",
  "imp|Laissez un message après le bip.|Leave a message after the beep.", "perf|Je t'ai laissé deux messages hier.|I left you two messages yesterday.", "cond|Vous voudriez lui laisser un message ?|Would you like to leave him a message?")
P("telefono", "a1", "Envoie-moi un message / un mail", "Send me a text / an email", "France says « un mail » or « un e-mail », Québec « un courriel ». A text is « un SMS » or « un texto ».",
  "imp|Envoie-moi un message quand tu arrives.|Text me when you arrive.", "fut|Je vous enverrai les documents par mail.|I'll send you the documents by email.", "perf|Tu m'as envoyé la mauvaise photo.|You sent me the wrong photo.")
P("telefono", "a2", "Ça capte mal / Je n'ai plus de batterie", "The signal is bad / My battery is dead", "capter = to get a signal: « Je ne capte pas ici ». In speech people say « j'ai plus de batterie ».",
  "pres|Je n'ai presque plus de batterie.|My battery is almost dead.", "impf|On ne captait rien dans la montagne.|We had no signal at all in the mountains.", "perf|Désolé, ça a coupé !|Sorry, we got cut off!")

# ── Problems and apologies
P("problemas", "a1", "Excuse-moi / Excusez-moi / Désolé(e)", "Excuse me / Sorry", "Excusez-moi also gets someone's attention. A woman writes désolée.",
  "pres|Désolée, je suis en retard.|Sorry I'm late.", "imp|Excusez-moi, vous avez fait tomber votre gant.|Excuse me, you've dropped your glove.", "perf|Il s'est excusé tout de suite.|He apologised at once.")
P("problemas", "a1", "J'ai un problème avec…", "I have a problem with…", "problème is masculine: un gros problème. The kind answer is « Pas de problème ! »",
  "pres|J'ai un problème avec mon ordinateur.|I've got a problem with my computer.", "perf|On a eu un petit problème de voiture.|We had a little car trouble.", "fut|Si tu ne dis rien, tu auras des problèmes.|If you don't say anything, you'll have problems.")
P("problemas", "a2", "… ne marche pas / est en panne", "… doesn't work / has broken down", "marcher = work, for machines and plans. tomber en panne = break down.",
  "pres|La douche ne marche pas.|The shower doesn't work.", "perf|Notre voiture est tombée en panne sur l'autoroute.|Our car broke down on the motorway.", "impf|Le chauffage était en panne depuis lundi.|The heating had been broken since Monday.")
P("problemas", "a2", "J'ai perdu… / On m'a volé…", "I've lost… / … has been stolen", "on = someone unknown: French avoids the passive here. « J'ai perdu mes clés ».",
  "perf|On m'a volé mon portefeuille dans le bus.|My wallet was stolen on the bus.", "perf|J'ai perdu ma carte de transport.|I've lost my travel card.", "pqp|J'avais perdu tout espoir de le retrouver.|I had lost all hope of finding it.")
P("problemas", "a2", "Ce n'est pas (de) ma faute", "It's not my fault", "With or without de. « Je l'ai fait exprès » = on purpose; « sans faire exprès » = by accident.",
  "pres|Ce n'est pas de ma faute, le bus était bloqué.|It's not my fault, the bus was stuck.", "impf|C'était ma faute, je le reconnais.|It was my fault, I admit it.", "perf|Pardon, je ne l'ai pas fait exprès.|Sorry, I didn't do it on purpose.")
P("problemas", "a1", "Ce n'est pas grave / Ça ne fait rien", "It doesn't matter / Never mind", "The usual answer to « Désolé ». In fast speech: « C'est pas grave ».",
  "pres|Tu as oublié le pain ? Ce n'est pas grave.|You forgot the bread? It doesn't matter.", "impf|J'ai eu mal, mais ce n'était pas grave.|It hurt, but it wasn't serious.", "fut|Si on arrive un peu tard, ça ne fera rien.|If we get there a little late, it won't matter.")
P("problemas", "a1", "Au secours ! / Appelez…", "Help! / Call…", "« Au secours ! » is only for danger. For everyday help: « Tu peux m'aider ? » In Europe, 112 is the emergency number.",
  "imp|Appelez une ambulance, vite !|Call an ambulance, quick!", "pres|Au secours ! Il se noie !|Help! He's drowning!", "perf|Quelqu'un a appelé les pompiers ?|Has someone called the fire brigade?")

# ── Keeping a conversation going
P("conversacion", "a1", "Je ne comprends pas / Vous pouvez répéter ?", "I don't understand / Can you repeat that?", "Informal 'sorry?': « Pardon ? » or « Comment ? ». « Quoi ? » is only for friends.",
  "pres|Pardon, vous pouvez répéter plus lentement ?|Sorry, can you repeat that more slowly?", "perf|Je n'ai pas compris la dernière phrase.|I didn't understand the last sentence.", "cond|Tu pourrais m'expliquer ce mot ?|Could you explain this word to me?")
P("conversacion", "a1", "Comment dit-on… en français ?", "How do you say… in French?", "In conversation: « Comment on dit… ? » And for meaning: « Ça veut dire quoi ? »",
  "pres|Comment dit-on « umbrella » en français ?|How do you say 'umbrella' in French?", "pres|Ça veut dire quoi, « chouette » ?|What does 'chouette' mean?", "cond|Je dirais plutôt « voiture » dans une lettre.|In a letter I'd rather say 'voiture'.")
P("conversacion", "a2", "Ah bon ? / C'est vrai ? / Sans blague !", "Really? / Is that so? / No kidding!", "« Ah bon ? » shows interest: it isn't 'oh good'.",
  "pres|Ah bon ? Tu ne manges pas de chocolat ?|Really? You don't eat chocolate?", "perf|Sans blague ! Ils se sont mariés en secret ?|No kidding! They got married in secret?", "fut|C'est vrai ? Tu vas vivre au Japon ?|Is that so? You're going to live in Japan?")
P("conversacion", "a2", "Et toi ? / Et vous ?", "And you? / What about you?", "The simplest way to give the turn back. After an exchange about others: « Et ta sœur ? »",
  "pres|Moi, je suis en vacances. Et toi ?|I'm on holiday. What about you?", "perf|Nous, on a adoré. Et vous ?|We loved it. And you?", "cond|Moi, je dirais oui. Et vous, madame ?|I'd say yes. And you, madam?")
P("conversacion", "b1", "Au fait, … / À propos, …", "By the way, …", "The t of fait is heard here by many speakers. Don't confuse it with « en fait » = actually.",
  "perf|Au fait, tu as retrouvé tes clés ?|By the way, did you find your keys?", "pres|À propos, vous êtes libre jeudi ?|By the way, are you free on Thursday?", "impf|Au fait, je voulais te poser une question.|By the way, I wanted to ask you something.")
P("conversacion", "b1", "Si j'ai bien compris, …", "If I've understood correctly, …", "A useful way to check, and to gain time, in the DELF speaking test.",
  "perf|Si j'ai bien compris, le bureau ferme à midi.|If I've understood correctly, the office closes at noon.", "pres|Si je comprends bien, vous refusez ?|If I understand correctly, you're refusing?", "cond|Donc, si j'ai bien suivi, il faudrait tout recommencer ?|So, if I've followed, we'd have to start all over again?")
P("conversacion", "a2", "Raconte ! / Dis-moi…", "Tell me about it! / Tell me…", "raconter = tell a story; dire = say. With vous: « Racontez-moi ».",
  "imp|Alors, ce voyage ? Raconte !|So, how was the trip? Tell me about it!", "imp|Dites-moi, vous venez souvent ici ?|Tell me, do you come here often?", "fut|Je te raconterai tout demain.|I'll tell you everything tomorrow.")

# ── Work and study
P("trabajo", "a1", "Je travaille dans / chez / comme…", "I work in / for / as…", "dans + sector or place, chez + a firm or a person, comme + job without an article.",
  "pres|Je travaille chez un fleuriste.|I work for a florist.", "perf|J'ai travaillé comme serveur pendant mes études.|I worked as a waiter while I was studying.", "impf|Ma mère travaillait dans les assurances.|My mother worked in insurance.", "cond|Est-ce que tu travaillerais le dimanche ?|Would you work on Sundays?")
P("trabajo", "a1", "J'étudie… / Je fais des études de…", "I study…", "étudier = study a subject. 'To study for a test' is réviser. A term at a Québec college: « le cégep ».",
  "pres|Mon cousin fait des études de droit à Rabat.|My cousin is studying law in Rabat.", "perf|J'ai étudié la chimie avant de changer de voie.|I studied chemistry before changing direction.", "fut|Elle étudiera la musique à Bruxelles.|She'll study music in Brussels.")
P("trabajo", "a2", "Je suis chargé(e) de… / Je m'occupe de…", "I'm in charge of… / I deal with…", "s'occuper de also means 'look after': s'occuper des enfants.",
  "pres|Je m'occupe des commandes en ligne.|I deal with the online orders.", "perf|Qui s'est occupé de ce dossier ?|Who dealt with this file?", "fut|Vous serez chargée de former les stagiaires.|You'll be in charge of training the interns.")
P("trabajo", "a2", "J'ai une réunion / un entretien / un examen", "I have a meeting / an interview / an exam", "passer un examen = sit it; réussir = pass; rater = fail.",
  "pres|J'ai un entretien d'embauche lundi matin.|I've got a job interview on Monday morning.", "perf|Elle a réussi son examen du premier coup.|She passed her exam first time.", "impf|Nous avions une réunion tous les vendredis.|We had a meeting every Friday.")
P("trabajo", "b1", "Je suis à la recherche de… / Je postule pour…", "I'm looking for… / I'm applying for…", "In a letter: « Je me permets de poser ma candidature au poste de… ».",
  "pres|Je suis à la recherche d'un stage de six mois.|I'm looking for a six-month internship.", "perf|Il a postulé pour un poste à la bibliothèque.|He applied for a post at the library.", "cond|Je souhaiterais poser ma candidature.|I would like to apply.")
P("trabajo", "b1", "Il faut rendre… avant / pour…", "… has to be handed in before / by…", "rendre = hand in or give back. Deadline: la date limite.",
  "pres|Il faut rendre le devoir pour jeudi.|The homework has to be handed in by Thursday.", "perf|J'ai rendu mon mémoire avec un jour de retard.|I handed in my dissertation a day late.", "fut|Vous rendrez votre copie à la fin de l'épreuve.|You will hand in your paper at the end of the test.")
P("trabajo", "a2", "Je suis en congé / en vacances / en arrêt maladie", "I'm on leave / on holiday / on sick leave", "les vacances is always plural. un congé is time off work.",
  "pres|Notre collègue est en congé jusqu'à mardi.|Our colleague is on leave until Tuesday.", "impf|J'étais en arrêt maladie la semaine dernière.|I was on sick leave last week.", "fut|On sera en vacances dans trois jours !|We'll be on holiday in three days!")

# ── Weather
P("clima", "a1", "Il fait beau / chaud / froid", "The weather is nice / It's hot / It's cold", "faire for the weather, avoir for how you feel: il fait froid, j'ai froid.",
  "pres|Il fait très chaud à Marseille en juillet.|It's very hot in Marseille in July.", "impf|Il faisait froid, mais le ciel était bleu.|It was cold, but the sky was blue.", "fut|Il fera beau pour ton anniversaire.|The weather will be nice for your birthday.", "perf|Il a fait mauvais toute la semaine.|The weather was bad all week.")
P("clima", "a1", "Il pleut / Il neige", "It's raining / It's snowing", "The same il as in « il faut »: nobody does it. pleuvoir → il a plu.",
  "pres|Il pleut des cordes, prends ton parapluie.|It's pouring, take your umbrella.", "perf|Il a neigé pendant la nuit.|It snowed during the night.", "impf|Il pleuvait quand nous avons quitté Brest.|It was raining when we left Brest.", "fut|Selon la radio, il neigera au-dessus de mille mètres.|According to the radio, it will snow above a thousand metres.")
P("clima", "a1", "Il y a du soleil / du vent / des nuages", "It's sunny / windy / cloudy", "The partitive du, or des for the plural. Also « Il y a de l'orage dans l'air ».",
  "pres|Il y a trop de vent pour le parapluie.|It's too windy for an umbrella.", "fut|Il y aura des nuages en fin de matinée.|It will be cloudy at the end of the morning.", "impf|Il y avait du soleil et personne sur la plage.|It was sunny and there was nobody on the beach.")
P("clima", "a2", "Quel temps fait-il ?", "What's the weather like?", "temps = weather here, not time. In conversation: « Il fait quel temps ? »",
  "pres|Quel temps fait-il chez vous ?|What's the weather like where you are?", "perf|Quel temps avez-vous eu en Bretagne ?|What weather did you have in Brittany?", "fut|Quel temps fera-t-il demain ?|What will the weather be like tomorrow?")
P("clima", "a2", "Il fait 5 degrés / moins 10", "It's 5 degrees / minus 10", "Celsius in all French-speaking countries. Québec winters go well below zero: « Il fait moins vingt ».",
  "pres|À Québec, il fait moins vingt ce matin.|It's minus twenty in Quebec City this morning.", "impf|Il faisait trente-cinq degrés à l'ombre.|It was thirty-five degrees in the shade.", "fut|Il fera entre dix et douze degrés.|It will be between ten and twelve degrees.")
P("clima", "b1", "Le temps se couvre / s'améliore", "It's clouding over / getting better", "Reflexive verbs for a change in the weather. « Ça se lève » = it's brightening up.",
  "pres|Rentrons, le temps se couvre.|Let's go in, it's clouding over.", "perf|Le temps s'est amélioré dans l'après-midi.|The weather improved in the afternoon.", "fut|Le brouillard se dissipera avant midi.|The fog will clear before noon.")

# ── Permission and rules
P("permiso", "a1", "Je peux… ? / Est-ce que je peux… ?", "Can I / May I…?", "« Puis-je… ? » is very formal. To say yes: « Bien sûr », « Allez-y ».",
  "pres|Est-ce que je peux m'asseoir ici ?|May I sit here?", "cond|Je pourrais emprunter ce livre ?|Could I borrow this book?", "impf|Enfants, on pouvait jouer dans la rue.|As children we were allowed to play in the street.")
P("permiso", "a1", "Il est interdit de… / Défense de…", "It is forbidden to…", "« Défense de fumer » is only for signs. In conversation: « On n'a pas le droit de fumer ».",
  "pres|Il est interdit de nourrir les oiseaux.|It is forbidden to feed the birds.", "impf|Il était interdit de parler à table.|Talking at the table was forbidden.", "fut|Il sera interdit de se garer ici samedi.|Parking here will be forbidden on Saturday.")
P("permiso", "a2", "J'ai le droit de… / On n'a pas le droit de…", "I'm allowed to… / We're not allowed to…", "le droit = the right (and also law). Always de + infinitive.",
  "pres|On n'a pas le droit de se baigner ici.|We're not allowed to swim here.", "impf|Je n'avais pas le droit de sortir le soir.|I wasn't allowed to go out in the evening.", "fut|Vous aurez droit à une boisson gratuite.|You'll be entitled to a free drink.")
P("permiso", "b1", "permettre à quelqu'un de…", "to allow someone to…", "à + person, de + infinitive: « Je lui permets de sortir ».",
  "pres|Ma chef me permet de travailler chez moi.|My boss allows me to work at home.", "perf|Ses parents lui ont permis d'inviter dix amis.|His parents allowed him to invite ten friends.", "cond|Me permettriez-vous de prendre une photo ?|Would you allow me to take a photo?")
P("permiso", "a2", "Vas-y ! / Allez-y !", "Go ahead!", "It gives permission or encouragement. « Vas-y » keeps an s for the sound before y.",
  "imp|Tu as une question ? Vas-y !|You've got a question? Go ahead!", "imp|Allez-y, servez-vous.|Go ahead, help yourselves.", "pres|C'est à vous, vous pouvez y aller.|It's your turn, you can go ahead.")
P("permiso", "b1", "Il est obligatoire de… / … est obligatoire", "It is compulsory to… / … is compulsory", "For laws and rules. For your own duties, use devoir or il faut.",
  "pres|La ceinture est obligatoire à l'arrière aussi.|Seat belts are compulsory in the back too.", "impf|L'uniforme était obligatoire dans mon école.|The uniform was compulsory at my school.", "fut|Il sera obligatoire de s'inscrire en ligne.|It will be compulsory to register online.")

# ── Health
P("salud", "a1", "J'ai mal à…", "My … hurts", "à + article + part of the body: mal au dos, à la gorge, aux pieds.",
  "pres|J'ai mal à la gorge depuis deux jours.|I've had a sore throat for two days.", "impf|Elle avait mal aux pieds après la visite.|Her feet hurt after the tour.", "fut|Ne porte pas ça, tu auras mal au dos.|Don't carry that, you'll hurt your back.", "perf|J'ai eu mal aux dents toute la nuit.|I had toothache all night.")
P("salud", "a1", "Je suis malade / Je ne me sens pas bien", "I'm ill / I don't feel well", "se sentir takes an adjective or bien / mal: « Je me sens mieux ».",
  "pres|Je ne me sens pas bien, je vais m'allonger.|I don't feel well, I'm going to lie down.", "perf|Tous les élèves ont été malades après la sortie.|All the pupils were ill after the outing.", "fut|Bois ça, tu te sentiras mieux.|Drink this, you'll feel better.")
P("salud", "a2", "J'ai de la fièvre / la grippe / un rhume", "I have a temperature / the flu / a cold", "Watch the articles: de la fièvre, la grippe, un rhume. « Je suis enrhumé » = I've got a cold.",
  "pres|Le petit a 39 de fièvre.|The little one has a temperature of 39.", "perf|J'ai attrapé un rhume dans l'avion.|I caught a cold on the plane.", "impf|Elle avait la grippe et toussait beaucoup.|She had the flu and was coughing a lot.")
P("salud", "a2", "prendre rendez-vous chez…", "to make an appointment with…", "chez + person: chez le médecin, chez la dentiste. You go « à la pharmacie » but « chez le pharmacien ».",
  "cond|Je voudrais prendre rendez-vous avec le docteur Morel.|I'd like to make an appointment with Dr Morel.", "perf|J'ai pris rendez-vous chez la dentiste.|I've made an appointment with the dentist.", "pres|Vous avez rendez-vous à quelle heure ?|What time is your appointment?")
P("salud", "a2", "Prenez… / Évitez de…", "Take… / Avoid …ing", "The language of doctors. éviter de + infinitive, éviter + noun.",
  "imp|Prenez un comprimé avant chaque repas.|Take one tablet before each meal.", "imp|Évite de boire du café le soir.|Avoid drinking coffee in the evening.", "fut|Vous éviterez le sport pendant un mois.|You will avoid sport for a month.")
P("salud", "a2", "Je me suis cassé / coupé / fait mal…", "I've broken / cut / hurt…", "The part of the body takes le, la, les, and the participle doesn't agree before it: « Elle s'est cassé le bras ».",
  "perf|Il s'est cassé la jambe au ski.|He broke his leg skiing.", "perf|Aïe ! Je me suis coupé le doigt !|Ouch! I've cut my finger!", "fut|Attention, tu vas te faire mal !|Careful, you're going to hurt yourself!", "pqp|Elle s'était tordu la cheville la veille du match.|She had twisted her ankle the day before the match.")

# ── Talking about others
P("otros", "a1", "C'est… / Il est…, Elle est…", "He's / She's…", "c'est + article + noun, il est + adjective: « C'est un ami, il est très drôle ».",
  "pres|C'est ma voisine, elle est très drôle.|That's my neighbour, she's very funny.", "impf|C'était un homme discret.|He was a quiet man.", "fut|Ce sera une grande musicienne.|She'll be a great musician.")
P("otros", "a1", "Il / Elle a les cheveux… / les yeux…", "He / She has … hair / eyes", "les cheveux is plural in French; marron doesn't change: les yeux marron.",
  "pres|Ma nièce a les cheveux roux et les yeux verts.|My niece has red hair and green eyes.", "impf|Mon arrière-grand-père avait une longue barbe.|My great-grandfather had a long beard.", "perf|Il s'est fait couper les cheveux très court.|He's had his hair cut very short.")
P("otros", "a2", "Il / Elle a l'air…", "He / She looks…", "For an impression. The adjective can agree with the person: « Elle a l'air fatiguée ».",
  "pres|Tu as l'air fatiguée, ça va ?|You look tired, are you OK?", "impf|Le gardien avait l'air surpris.|The caretaker looked surprised.", "pres|Ces gens ont l'air de se connaître.|Those people seem to know each other.")
P("otros", "a2", "Je m'entends bien avec…", "I get on well with…", "s'entendre = get on; entendre = hear. « On s'entend bien » = we get on well.",
  "pres|Je m'entends bien avec ma belle-mère.|I get on well with my mother-in-law.", "perf|Ces deux-là ne se sont jamais entendus.|Those two never got on.", "impf|Nous nous entendions bien au lycée.|We got on well at secondary school.", "fut|Vous allez bien vous entendre avec Hugo.|You're going to get on well with Hugo.")
P("otros", "a2", "quelqu'un de + adjectif", "a … person", "The adjective stays masculine, for a woman too: « C'est quelqu'un de généreux ».",
  "pres|Votre fille est quelqu'un de très patient.|Your daughter is a very patient person.", "impf|Ma professeure de piano était quelqu'un de strict.|My piano teacher was a strict person.", "perf|J'ai rencontré quelqu'un d'extraordinaire.|I've met an extraordinary person.")
P("otros", "a2", "Il / Elle dit que… / Il a dit que…", "He / She says that… / said that…", "After a past verb, the tense steps back: « Il a dit qu'il viendrait ».",
  "pres|Lucie dit que tu chantes très bien.|Lucie says you sing very well.", "perf|Il m'a dit qu'il était d'accord.|He told me he agreed.", "cond|Elles ont dit qu'elles passeraient ce soir.|They said they would come by tonight.")
P("otros", "b1", "celui / celle qui…", "the one who…", "celui, celle, ceux, celles: match the person. « Celui qui parle » = the one who's speaking.",
  "pres|Ma sœur, c'est celle qui porte un chapeau.|My sister is the one wearing a hat.", "impf|Celui qui conduisait n'avait pas de permis.|The one who was driving had no licence.", "fut|Ceux qui arriveront les premiers choisiront leur lit.|Those who get there first will choose their beds.")
