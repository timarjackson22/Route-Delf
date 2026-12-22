"""Route DELF · A1 role-plays (all our own). The learner speaks or types; Profe plays the other person.
u = the unit after which every word and form has been taught. Each step: say = Profe's line; hint = what to do (English);
accept = groups, the answer needs one key of every group (stems, no accents needed; @num = any number, @place = a preposition +
a place name, @nat = a nationality, @spell = a word spelled out); reject = [[keys], reason]; model; ok = Profe's answer."""
def st(say, sen, hint, accept, model, ok, oen, reject=None):
    d = {"say": [say, sen], "hint": hint, "accept": accept, "model": model, "ok": [ok, oen]}
    if reject: d["reject"] = reject
    return d
TU = [[["tu ", "toi", "te plait", "salut"], "You don't know this person: use «vous», «bonjour» and «s'il vous plaît», not «tu»."]]
VOUS = [[["vous"], "A person of your age in your class, and they said «tu»: answer with «tu»."]]
PLS = ["s'il vous plait", "sil vous plait", "s'il te plait"]
RP = [
 {"id": "rp-a1-01", "u": 2, "cat": "meeting people", "t": "Le premier jour de cours", "en": "Meeting a classmate on the first day",
  "steps": [
   st("Salut ! Moi, c'est Emma. Et toi, tu t'appelles comment ?", "Hi! I'm Emma. And you, what's your name?", "Say hi and give your name.", [["je m'appelle", "je suis", "moi c'est", "mon nom", "moi, c'est"]], "Salut ! Je m'appelle Alex.", "Enchantée !", "Nice to meet you!"),
   st("Tu es d'où ?", "Where are you from?", "Say what nationality you are, or which town you are from.", [["@nat", "je suis de", "je suis d'", "je viens"]], "Je suis jamaïcain, de Kingston.", "Ah, super !", "Oh, great!"),
   st("Moi, je suis belge. J'ai vingt-deux ans. Et toi, tu as quel âge ?", "I'm Belgian. I'm twenty-two. And you, how old are you?", "Say how old you are.", [["j'ai", "jai", "ai "], ["@num"]], "J'ai vingt-cinq ans.", "D'accord !", "OK!", [[["je suis"], "Age takes avoir in French: «j'ai … ans». You have your years."]]),
   st("Je suis étudiante. Et toi ?", "I'm a student. And you?", "Say what your job is, or that you are a student too.", [["je suis", "etudiant", "travaille", "professeur"]], "Moi, je suis infirmier.", "C'est intéressant !", "That's interesting!", [[["un etudiant", "une etudiante", "un professeur", "un infirmier"], "After «je suis», a job has no article: «je suis étudiant»."]]),
   st("Le professeur arrive. À bientôt !", "The teacher is coming. See you soon!", "Say goodbye.", [["a bientot", "au revoir", "salut", "a demain", "bonne journee", "a plus"]], "À bientôt, Emma !", "Salut !", "Bye!")],
  "end": ["Bravo ! Vous avez une nouvelle amie.", "Well done! You have a new friend."]},
 {"id": "rp-a1-02", "u": 2, "cat": "meeting people", "t": "À l'accueil de l'école", "en": "Signing in at a language school",
  "steps": [
   st("Bonjour ! Bienvenue. Vous vous appelez comment ?", "Hello! Welcome. What's your name?", "Greet the receptionist politely and give your name.", [["bonjour"], ["je m'appelle", "je suis", "mon nom"]], "Bonjour. Je m'appelle Rosa Martin.", "Merci.", "Thank you.", TU),
   st("Ça s'écrit comment, votre nom ?", "How do you spell your surname?", "Spell a surname, letter by letter.", [["@spell"]], "M, A, R, T, I, N.", "Très bien.", "Very good."),
   st("Vous êtes de quelle nationalité ?", "What nationality are you?", "Say your nationality.", [["@nat", "je suis"]], "Je suis canadienne.", "Parfait.", "Perfect."),
   st("Et vous êtes étudiante ? Professeur ?", "And are you a student? A teacher?", "Say what you do.", [["je suis", "travaille"]], "Je suis avocate.", "Merci beaucoup.", "Thank you very much."),
   st("Voilà, c'est fini. Bonne journée !", "There, that's all. Have a good day!", "Thank the receptionist and say goodbye.", [["merci"], ["au revoir", "bonne journee", "a bientot", "a demain", "vous aussi"]], "Merci. Au revoir, bonne journée !", "Au revoir !", "Goodbye!", TU)],
  "end": ["Très bien ! Vous êtes dans le groupe A1.", "Very good! You're in group A1."]},
 {"id": "rp-a1-03", "u": 3, "cat": "getting around", "t": "Un billet de train", "en": "Buying a ticket at the station",
  "steps": [
   st("Bonjour ! Je vous écoute.", "Hello! How can I help?", "Greet and ask for a ticket to Lyon. (un billet = a ticket)", [["bonjour"], ["billet", "ticket"], ["lyon"]], "Bonjour. Un billet pour Lyon, s'il vous plaît.", "Oui, bien sûr.", "Yes, of course.", TU),
   st("C'est pour quel jour ?", "For which day?", "Say you want it for Saturday.", [["samedi"]], "Pour samedi, s'il vous plaît.", "Samedi, d'accord.", "Saturday, OK.", [[["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi"], "The task says Saturday: samedi."]]),
   st("Il y a un train à neuf heures et un train à quatorze heures trente.", "There's a train at nine and a train at half past two.", "Choose the train at nine.", [["neuf", "9"]], "À neuf heures, s'il vous plaît.", "Très bien.", "Very good.", [[["quatorze", "14"], "The task asks for the train at nine: neuf heures."]]),
   st("Voilà votre billet.", "Here's your ticket.", "Ask how much it is.", [["combien", "quel est le prix", "quel prix", "ca coute", "c'est combien"]], "C'est combien ?", "Trente-deux euros.", "Thirty-two euros."),
   st("Le train part de la voie quatre.", "The train leaves from platform four.", "Say thank you and goodbye.", [["merci"], ["au revoir", "bonne journee"]], "Merci beaucoup. Au revoir !", "Bon voyage !", "Have a good trip!")],
  "end": ["Bravo ! Vous avez un billet pour Lyon.", "Well done! You have a ticket to Lyon."]},
 {"id": "rp-a1-04", "u": 4, "cat": "getting around", "t": "Le sac bleu", "en": "Looking for a lost bag",
  "steps": [
   st("Bonjour ! Il y a un problème ?", "Hello! Is there a problem?", "Greet and say you are looking for your bag. (je cherche = I'm looking for)", [["bonjour", "oui"], ["sac"]], "Bonjour. Oui, je cherche mon sac.", "D'accord. Un sac…", "OK. A bag…", TU),
   st("Il est de quelle couleur ?", "What colour is it?", "Say that it is blue.", [["bleu"]], "Il est bleu.", "Bleu, très bien.", "Blue, very good.", [[["noir", "rouge", "vert", "blanc", "gris", "jaune"], "The task says blue: bleu."]]),
   st("Qu'est-ce qu'il y a dans le sac ?", "What is there in the bag?", "Name two things in the bag.", [["livre", "cle", "telephone", "stylo", "cahier", "ordinateur", "crayon", "photo", "un ", "une ", "des "], ["et", "un ", "une ", "des ", "deux"]], "Il y a un livre et des clés.", "Un moment, s'il vous plaît.", "One moment, please."),
   st("C'est votre sac ?", "Is this your bag?", "Say no, it isn't: it is black.", [["non"], ["pas", "noir"]], "Non, ce n'est pas mon sac. Il est noir.", "Ah, pardon.", "Oh, sorry."),
   st("Et ce sac bleu, sur la chaise ?", "And this blue bag, on the chair?", "Say yes, it's yours, and thank them.", [["oui"], ["merci"]], "Oui, c'est mon sac ! Merci beaucoup.", "De rien.", "You're welcome.")],
  "end": ["Super ! Vous avez votre sac.", "Great! You have your bag."]},
 {"id": "rp-a1-05", "u": 5, "cat": "home & family", "t": "Une photo de famille", "en": "Talking about a family photo",
  "steps": [
   st("Oh, une photo ! C'est ta famille ?", "Oh, a photo! Is this your family?", "Say yes, and name two people in your family.", [["oui"], ["mere", "pere", "frere", "sœur", "mari", "femme", "fils", "fille", "parents", "cousin", "tante", "oncle", "enfant"]], "Oui, c'est ma mère et mon frère.", "Ah, d'accord !", "Oh, OK!", VOUS),
   st("Il s'appelle comment, ton frère ?", "What's your brother's name?", "Give a name: his name is…", [["il s'appelle", "il sappelle", "c'est", "son nom"]], "Il s'appelle Daniel.", "Il est grand !", "He's tall!"),
   st("Il est comment ?", "What's he like?", "Describe him with two adjectives.", [["il est", "il a"], ["et", "tres", "mais"]], "Il est grand et très drôle.", "Comme toi !", "Like you!", [[["petite", "grande", "brune", "blonde", "gentille", "serieuse"], "Your brother is «il»: use the masculine form (petit, grand, brun…)."]]),
   st("Ta mère a quel âge ?", "How old is your mother?", "Say how old she is.", [["elle a", "a "], ["@num"]], "Elle a cinquante ans.", "Ah oui ?", "Really?", [[["elle est"], "Age takes avoir: «elle a … ans»."]]),
   st("Moi, j'ai deux sœurs. Et toi, tu as des enfants ?", "I have two sisters. And you, do you have children?", "Answer: say you have one or more, or that you don't have any.", [["j'ai", "jai", "je n'ai", "n'ai"]], "Non, je n'ai pas d'enfants.", "D'accord !", "OK!")],
  "end": ["Bravo ! Votre famille est très sympathique.", "Well done! Your family is very nice."]},
 {"id": "rp-a1-06", "u": 6, "cat": "getting around", "t": "Pardon, la gare ?", "en": "Asking the way in the street",
  "steps": [
   st("Oui, bonjour ?", "Yes, hello?", "Say excuse me and ask where the station is.", [["pardon", "excusez", "bonjour"], ["gare"], ["ou "]], "Pardon, où est la gare, s'il vous plaît ?", "La gare ? C'est facile.", "The station? It's easy.", TU + [[["quelle heure"], "Ask where it is: «où est… ?»."]]),
   st("Allez tout droit et tournez à gauche à la banque.", "Go straight on and turn left at the bank.", "Check: repeat «left, at the bank?»", [["gauche"], ["banque"]], "À gauche, à la banque ?", "Oui, c'est ça.", "Yes, that's right.", [[["droite"], "Listen again: it is left, à gauche."]]),
   st("La gare est en face du parc.", "The station is opposite the park.", "Ask if it is far.", [["loin", "a cote", "pres"]], "C'est loin ?", "Non, c'est à dix minutes à pied.", "No, it's ten minutes on foot."),
   st("Il y a aussi un bus.", "There's a bus too.", "Ask where the bus stop is.", [["ou "], ["arret", "bus"]], "Où est l'arrêt de bus ?", "Il est là, devant la pharmacie.", "It's there, in front of the chemist's."),
   st("C'est le bus numéro douze.", "It's bus number twelve.", "Say thank you and goodbye.", [["merci"], ["au revoir", "bonne journee"]], "Merci beaucoup, Madame. Au revoir !", "Je vous en prie.", "You're welcome.")],
  "end": ["Très bien ! Vous êtes à la gare.", "Very good! You're at the station."]},
 {"id": "rp-a1-07", "u": 6, "cat": "home & family", "t": "L'appartement à louer", "en": "Phoning about a flat to rent",
  "steps": [
   st("Allô, bonjour ?", "Hello?", "Greet and say you are phoning about the flat.", [["bonjour"], ["appartement"]], "Bonjour, Madame. C'est pour l'appartement.", "Ah oui, très bien.", "Oh yes, very good.", TU),
   st("C'est un bel appartement, au centre.", "It's a lovely flat, in the centre.", "Ask how many bedrooms there are.", [["combien", "il y a", "nombre"], ["chambre"]], "Il y a combien de chambres ?", "Il y a deux chambres.", "There are two bedrooms."),
   st("Il est au troisième étage.", "It's on the third floor.", "Ask if there is a balcony.", [["balcon"]], "Est-ce qu'il y a un balcon ?", "Oui, un petit balcon.", "Yes, a small balcony."),
   st("Le métro est à côté.", "The metro is next door.", "Ask how much the rent is. (le loyer = the rent)", [["loyer", "combien", "prix"]], "Le loyer, c'est combien ?", "Neuf cents euros par mois.", "Nine hundred euros a month."),
   st("Vous venez samedi à dix heures ?", "Are you coming on Saturday at ten?", "Say yes, and ask for the address.", [["oui", "d'accord", "tres bien"], ["adresse"]], "Oui, d'accord. Quelle est l'adresse ?", "C'est 8, rue de la Poste. À samedi !", "It's 8, rue de la Poste. See you on Saturday!")],
  "end": ["Bravo ! Vous allez à l'appartement samedi.", "Well done! You're going to the flat on Saturday."]},
 {"id": "rp-a1-08", "u": 7, "cat": "meeting people", "t": "Ta journée", "en": "Talking about your day with a friend",
  "steps": [
   st("Tu te lèves à quelle heure, le matin ?", "What time do you get up in the morning?", "Say what time you get up.", [["je me leve"], ["@num", "midi"]], "Je me lève à sept heures.", "Oh, c'est tôt !", "Oh, that's early!", [[["je leve", "je se leve", "je te leve"], "With je, the reflexive verb takes «me»: je me lève."]]),
   st("Et ensuite ?", "And then?", "Say one thing you do next.", [["je ", "j'"]], "Ensuite, je me douche et je déjeune.", "Moi aussi.", "Me too."),
   st("Tu travailles où ?", "Where do you work?", "Say where you work or study.", [["je travaille", "etudi", "je suis", "je ne travaille"], ["dans", "a ", "en ", "au ", "pas", "chez"]], "Je travaille dans un hôpital.", "D'accord. C'est bien ?", "OK. Is it good?"),
   st("Le soir, tu regardes la télé ?", "Do you watch TV in the evening?", "Answer with a word for how often: always, often, sometimes or never.", [["toujours", "souvent", "parfois", "jamais", "tous les", "rarement", "de temps en temps"]], "Non, je ne regarde jamais la télé.", "Ah bon !", "Oh, really!"),
   st("Moi, je me couche à minuit. Et toi ?", "I go to bed at midnight. And you?", "Say what time you go to bed.", [["je me couche"], ["@num", "minuit", "tard", "tot"]], "Je me couche à onze heures.", "Bonne nuit !", "Good night!")],
  "end": ["Super ! On connaît votre journée.", "Great! We know your day."]},
 {"id": "rp-a1-09", "u": 8, "cat": "shopping & eating", "t": "Au café", "en": "Ordering at a café",
  "steps": [
   st("Bonjour ! Vous désirez ?", "Hello! What would you like?", "Greet and order a coffee politely: I would like…", [["bonjour"], ["je voudrais", "je prends", "un cafe"], ["cafe"]], "Bonjour. Je voudrais un café, s'il vous plaît.", "Oui, tout de suite.", "Yes, right away.", TU + [[["je veux"], "«Je veux» sounds like an order to a waiter. Say «je voudrais»: I would like."]]),
   st("Et avec le café ?", "And with the coffee?", "Order something to eat.", [["croissant", "sandwich", "gateau", "pain", "baguette", "salade", "omelette", "dessert", "tarte", "fromage", "soupe", "glace", "chocolat"]], "Un croissant, s'il vous plaît.", "Très bien.", "Very good."),
   st("Voilà un café et un croissant.", "Here's a coffee and a croissant.", "Say thank you and ask for some water.", [["merci"], ["eau"]], "Merci. Et de l'eau, s'il vous plaît.", "Bien sûr.", "Of course."),
   st("Vous voulez un dessert ?", "Would you like a dessert?", "Say no thank you, and ask for the bill.", [["non"], ["addition"]], "Non, merci. L'addition, s'il vous plaît.", "Ça fait huit euros cinquante.", "That's eight euros fifty."),
   st("Vous payez comment ?", "How are you paying?", "Say you are paying by card.", [["carte"]], "Je paie par carte.", "Parfait, merci.", "Perfect, thank you.", [[["especes", "liquide"], "The task says by card: par carte."]])],
  "end": ["Bravo ! Merci et à bientôt.", "Well done! Thank you and see you soon."]},
 {"id": "rp-a1-10", "u": 8, "cat": "shopping & eating", "t": "Au marché", "en": "Buying fruit and vegetables",
  "steps": [
   st("Bonjour ! Qu'est-ce que vous voulez ?", "Hello! What would you like?", "Greet and ask for a kilo of tomatoes.", [["bonjour"], ["kilo", "1 kg"], ["tomate"]], "Bonjour. Je voudrais un kilo de tomates.", "Un kilo, voilà.", "One kilo, here you are.", TU + [[["des tomates"], "After a quantity it is «de»: un kilo de tomates."]]),
   st("Et avec ça ?", "Anything else?", "Ask for four bananas or four apples.", [["quatre", "4"], ["banane", "pomme"]], "Quatre bananes, s'il vous plaît.", "Oui.", "Yes."),
   st("Je n'ai pas de poisson aujourd'hui, mais j'ai du fromage.", "I don't have any fish today, but I have cheese.", "Say you would like some cheese.", [["fromage"], ["je voudrais", "du ", "un peu", "oui", "je prends"]], "Oui, je voudrais du fromage.", "Très bon fromage !", "Very good cheese!"),
   st("C'est tout ?", "Is that all?", "Say yes, and ask how much it comes to.", [["oui", "c'est tout"], ["combien"]], "Oui, c'est tout. Ça fait combien ?", "Ça fait douze euros.", "That comes to twelve euros."),
   st("Vous payez par carte ?", "Are you paying by card?", "Say no, in cash. (en espèces)", [["especes", "liquide"]], "Non, en espèces.", "Merci, bonne journée !", "Thank you, have a good day!", [[["par carte"], "The task says in cash: en espèces."]])],
  "end": ["Très bien ! Vous avez un bon dîner.", "Very good! You have a good dinner."]},
 {"id": "rp-a1-11", "u": 9, "cat": "free time", "t": "Qu'est-ce que tu aimes faire ?", "en": "Talking about free time and the weather",
  "steps": [
   st("Qu'est-ce que tu aimes faire le week-end ?", "What do you like doing at the weekend?", "Say one thing you like doing.", [["j'aime", "jaime", "j'adore", "jadore", "je prefere"]], "J'aime faire du vélo.", "Moi aussi !", "Me too!"),
   st("Tu fais du sport ?", "Do you do any sport?", "Say which sport you do or play, or that you never do any.", [["je fais", "je joue", "je nage", "je ne fais", "je ne joue", "fais jamais"]], "Oui, je joue au tennis.", "C'est bien !", "That's good!", [[["joue le", "joue du tennis", "joue du foot"], "Sports take jouer à: je joue au tennis."]]),
   st("Qu'est-ce que tu n'aimes pas ?", "What don't you like?", "Say one thing you don't like.", [["n'aime pas", "naime pas", "aime pas", "deteste", "n'aime"]], "Je n'aime pas le froid.", "Je comprends.", "I understand."),
   st("Il fait quel temps, chez toi ?", "What's the weather like where you are?", "Say what the weather is like.", [["il fait", "il pleut", "il neige", "il y a"]], "Il fait beau et chaud.", "Super !", "Great!", [[["il est chaud", "il est froid", "c'est chaud"], "The weather takes faire: il fait chaud, il fait froid."]]),
   st("Ici, il pleut. Tu préfères l'été ou l'hiver ?", "It's raining here. Do you prefer summer or winter?", "Say which season you prefer.", [["ete", "hiver", "printemps", "automne"]], "Je préfère l'été.", "Moi aussi !", "Me too!")],
  "end": ["Bravo ! Vous parlez bien de vos loisirs.", "Well done! You talk about your free time well."]},
 {"id": "rp-a1-12", "u": 10, "cat": "free time", "t": "On va au cinéma ?", "en": "Making plans with a friend",
  "steps": [
   st("Allô ? Salut ! Qu'est-ce que tu vas faire samedi ?", "Hello? Hi! What are you going to do on Saturday?", "Say one thing you are going to do.", [["je vais", "rien"]], "Je vais faire du sport le matin.", "D'accord. Et le soir ?", "OK. And in the evening?"),
   st("Tu veux aller au cinéma ?", "Do you want to go to the cinema?", "Say yes, and ask what time.", [["oui", "d'accord", "super", "avec plaisir", "bonne idee"], ["quelle heure", "a quelle"]], "Oui, d'accord ! À quelle heure ?", "À huit heures.", "At eight o'clock."),
   st("On regarde un film français ?", "Shall we watch a French film?", "Say yes, and that you love French films.", [["oui", "d'accord", "super"], ["j'adore", "jadore", "j'aime", "jaime"]], "Oui, j'adore les films français !", "Très bien.", "Very good."),
   st("Tu vas venir comment ?", "How are you going to get there?", "Say you are going to come by bus.", [["bus"], ["en bus", "le bus", "prendre"]], "Je vais venir en bus.", "Parfait.", "Perfect."),
   st("On va manger avant le film ?", "Are we going to eat before the film?", "Say no: you are going to eat at home. Then say «see you on Saturday».", [["non", "a la maison", "chez moi"], ["a samedi"]], "Non, je vais manger à la maison. À samedi !", "À samedi !", "See you on Saturday!")],
  "end": ["Super ! Vous allez au cinéma samedi soir.", "Great! You're going to the cinema on Saturday evening."]},
 {"id": "rp-a1-13", "u": 10, "cat": "free time", "t": "Ton week-end", "en": "Saying what you did last weekend",
  "steps": [
   st("Salut ! Tu as passé un bon week-end ?", "Hi! Did you have a good weekend?", "Say yes, very good, and ask «and you?»", [["oui", "tres", "bon"], ["et toi"]], "Oui, très bon ! Et toi ?", "Oui, merci.", "Yes, thanks.", VOUS),
   st("Qu'est-ce que tu as fait samedi ?", "What did you do on Saturday?", "Say one thing you did, with «j'ai…» or «je suis…».", [["j'ai", "jai", "je suis alle", "je suis reste", "je suis part"]], "J'ai regardé un film.", "Ah, bien !", "Oh, nice!", [[["je regarde", "je mange", "je vais", "je visite"], "This is about last Saturday: use the past, «j'ai regardé», «j'ai mangé»."]]),
   st("Et dimanche, tu es allé où ?", "And where did you go on Sunday?", "Say where you went: I went to…", [["je suis alle", "suis alle", "je suis reste"]], "Je suis allé au marché.", "Avec des amis ?", "With friends?", [[["j'ai alle", "jai alle"], "Aller makes its past with être: je suis allé(e)."]]),
   st("Tu as mangé au restaurant ?", "Did you eat at a restaurant?", "Say no, you ate at home.", [["non"], ["mange", "maison", "chez moi"]], "Non, j'ai mangé à la maison.", "D'accord.", "OK."),
   st("Et le week-end prochain ?", "And next weekend?", "Say what you are going to do.", [["je vais", "nous allons", "on va"]], "Je vais rendre visite à ma sœur.", "Bonne idée !", "Good idea!")],
  "end": ["Bravo ! Vous parlez au passé et au futur.", "Well done! You're talking about the past and the future."]},
]
for r in RP: r["lvl"] = "a1"
