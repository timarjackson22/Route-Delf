# Route DELF — B1: course entry, the DELF B1 exam, and the end-of-level test. Edit here, then run: sh tools/fr/rebuild.sh
INFO = dict(desc="Tell a story, explain a problem and defend an opinion; follow the main points of clear speech about work, studies, travel and the news. This is the level of the DELF B1.")

EXAM = {
  "total": "≈ 1 h 55 + speaking 15 min",
  "pass": "50 / 100, with at least 5 / 25 in each test",
  "groups": ["Each of the four tests is marked out of 25"],
  "tests": [
    {"n": "Compréhension de l'oral", "en": "Listening", "min": "25 min", "tasks": "3 exercises · 25 points",
     "what": ["Exercise 1|an everyday conversation between two people: what the problem is, what they decide", "Exercise 2|a radio programme or an interview about a topic of general interest", "Exercise 3|a second recording from the media, such as a report or a talk with a guest"],
     "tips": ["Use the pause before each recording to read the questions and underline the key word in each.", "The questions follow the order of the recording, so if you miss one, move on.", "The wrong options often repeat words you hear. Choose by meaning, not by sound.", "On the first listening, find the topic and the speakers' attitudes; on the second, the details."]},
    {"n": "Compréhension des écrits", "en": "Reading", "min": "45 min", "tasks": "2 or more exercises · 25 points",
     "what": ["Finding what suits a need|several short documents (courses, trips, flats…) compared with a list of criteria", "Understanding an article|a text on a topic of general interest: its main idea, its details and the opinions in it"],
     "tips": ["For the comparison, check one criterion at a time through all the documents, and cross out those that fail.", "For the article, read the title, the introduction and the first line of each paragraph before the questions.", "Pourtant, cependant and en revanche announce a change of direction: the answer is often just after them.", "Don't leave a question blank: a wrong answer costs nothing more than an empty one."]},
    {"n": "Production écrite", "en": "Writing", "min": "45 min", "tasks": "1 text of 160 words or more · 25 points",
     "what": ["The task|give your opinion on a general topic, with reasons and examples from your own experience", "The form|a contribution to a forum, a letter, an article or an essay: the instructions tell you which"],
     "tips": ["Spend five minutes on a plan: position, two arguments, one objection, conclusion.", "Give each paragraph one idea and one example.", "Show B1 grammar: a subjunctive (il faut que…), a hypothesis (si + imparfait), a relative with dont.", "Keep ten minutes to check verb endings, agreements and accents, and to count your words."]},
    {"n": "Production orale", "en": "Speaking", "min": "15 min + 10 min to prepare", "tasks": "3 parts · 25 points",
     "what": ["Part 1|entretien dirigé (2–3 min, no preparation): talk about yourself, your past, your plans", "Part 2|exercice en interaction (3–4 min, no preparation): a role-play in which you solve a problem with the examiner", "Part 3|expression d'un point de vue (5–7 min): present the topic of a short text and give your opinion"],
     "tips": ["The ten minutes of preparation are for part 3. Write key words, not full sentences.", "In part 2, react to what the examiner says, propose something, and reach an agreement.", "In part 3, begin with what the text is about in two sentences, then give your own view with examples.", "If a word is missing, explain it: c'est une chose qui sert à…"]}],
  "models": [
    {"k": "Writing · Opinion text", "task": "A French-language website asks its readers: « Peut-on vivre sans voiture ? » Write a contribution to the forum. Give your opinion, with reasons and examples from your own experience. (160 words or more)",
     "text": "Bonjour à tous,\n\nOn dit souvent qu'il est impossible de vivre sans voiture. Pour ma part, j'ai vendu ma voiture il y a trois ans et je ne le regrette pas.\n\nTout d'abord, c'est une question d'argent. Entre l'assurance, l'essence et les réparations, je dépensais beaucoup trop. Grâce à cette décision, j'ai pu partir en vacances au Québec l'été dernier.\n\nDe plus, je me sens en meilleure forme. Avant, je restais des heures dans les embouteillages et j'arrivais au bureau de mauvaise humeur. Maintenant, je vais au travail à vélo, et quand il pleut, je prends le tramway, ce qui me permet de lire.\n\nCertes, ce n'est pas facile pour tout le monde. Ma sœur habite dans un petit village où il n'y a aucun bus. Bien qu'elle soit très écologiste, elle ne peut pas se passer de sa voiture. Si les transports étaient plus développés à la campagne, beaucoup de gens feraient comme moi.\n\nPour conclure, je pense qu'on peut vivre sans voiture en ville, mais il faut que les villages aient, eux aussi, une vraie solution.\n\nEt vous, seriez-vous prêts à essayer ?\n\nDaniel",
     "notes": ["About 180 words: safely above the minimum of 160.", "One idea per paragraph, each announced by its opening words: Tout d'abord, De plus, Certes, Pour conclure.", "It answers the whole task: an opinion, reasons, and examples from the writer's own life.", "B1 grammar on show: bien que + subjonctif, si + imparfait with the conditionnel, il faut que, ce qui, imparfait and passé composé."]},
    {"k": "Speaking · Part 3", "task": "Expression d'un point de vue: you have read a short text about people who work from home. Present the topic and give your opinion.",
     "text": "Le texte que j'ai lu parle du télétravail. L'auteur explique que beaucoup de salariés aiment travailler chez eux, mais que certains se sentent seuls. La question est donc de savoir si le télétravail est une bonne chose.\n\nÀ mon avis, il a surtout des avantages. D'abord, on gagne du temps. Moi, par exemple, je mettais une heure pour aller au bureau. Depuis que je travaille à la maison deux jours par semaine, je peux déjeuner avec mes enfants et je suis moins fatiguée.\n\nEnsuite, on se concentre mieux quand il n'y a pas de bruit. Au bureau, on me dérange tout le temps.\n\nCependant, je ne pense pas que ce soit une bonne idée de rester chez soi toute la semaine. Mes collègues me manqueraient, et c'est en discutant avec eux que je trouve mes meilleures idées. De plus, tout le monde n'a pas un appartement assez grand.\n\nEn conclusion, si j'étais directrice d'une entreprise, je proposerais deux ou trois jours de télétravail à ceux qui le souhaitent. Voilà, je vous remercie. Je suis prête à répondre à vos questions.",
     "notes": ["It starts with the text (two sentences), then moves to a personal opinion: that is the order the task expects.", "Each argument has an example from the speaker's life.", "Cependant introduces the other side, which makes the opinion more balanced.", "This takes about a minute and a half to say. In the exam, develop it with more examples and expect questions: part 3 lasts 5 to 7 minutes in all."]},
    {"k": "Speaking · Part 2", "task": "Exercice en interaction: you bought a jacket online and it arrived damaged. You take it back to the shop. The assistant (the examiner) refuses to refund you. Find a solution.",
     "text": "— Bonjour, madame. J'ai commandé cette veste sur votre site, mais elle est arrivée abîmée. Je voudrais être remboursé, s'il vous plaît.\n— Je suis désolée, nous ne remboursons pas les achats en ligne.\n— Je comprends, mais ce n'est pas ma faute. Regardez, il manque deux boutons. J'ai envoyé un message au service client et personne ne m'a répondu.\n— Vous auriez dû la renvoyer par la poste.\n— On ne me l'avait pas dit. Et si vous me l'échangiez contre une autre ?\n— Nous n'avons plus votre taille.\n— Dans ce cas, est-ce que vous pourriez me donner un bon d'achat ? Je reviendrais le mois prochain.\n— Un bon d'achat, oui, c'est possible.\n— Parfait. J'aimerais que ce soit écrit sur le ticket. Merci beaucoup, madame.",
     "notes": ["The candidate stays polite but firm: je comprends, mais…", "Three solutions are proposed one after another: a refund, an exchange, a voucher (un bon d'achat).", "The conditionnel does the work: je voudrais, vous pourriez, j'aimerais que + subjonctif.", "The conversation ends with a clear agreement, which is the aim of this part."]}]}

MOCK = [
  ["Quand je suis arrivé à la gare, le train ___.", ["avait déjà parti", "était déjà parti", "est déjà partie"], 1],
  ["Il faut que tu ___ à la mairie avant midi.", ["ailles", "vas", "iras", "aller"], 0],
  ["Je ne pense pas qu'il ___ raison.", ["a", "aura", "ait"], 2],
  ["Si j'avais plus de temps, j'___ le piano.", ["apprenais", "apprendrais", "apprendrai"], 1],
  ["C'est un film ___ tout le monde parle.", ["que", "qui", "dont"], 2],
  ["Elle m'a demandé ___ je faisais.", ["ce que", "qu'est-ce que", "que"], 0],
  ["Il a dit qu'il ___ le lendemain.", ["reviendra", "revienne", "reviendrait"], 2],
  ["J'ai trouvé cet appartement ___ à une amie.", ["grâce", "à cause", "malgré"], 0],
  ["Je t'explique pour que tu ___.", ["comprends", "comprennes", "comprendras"], 1],
  ["___ il pleuve, nous sortons.", ["Même s'", "Malgré", "Pourtant", "Bien qu'"], 3],
  ["Ces maisons ___ en 1920.", ["ont été construites", "ont construit", "ont été construit"], 0],
  ["Il s'est blessé ___ du sport.", ["faisant", "en faisant", "par faire"], 1],
  ["Ta clé ? Je ___ ai rendue hier.", ["la te", "te l'", "t'en"], 1],
  ["Je n'ai ___ dans le couloir.", ["personne vu", "pas vu personne", "vu personne"], 2],
  ["Dès que j'___ mon travail, je t'appellerai.", ["aurai fini", "ai fini", "avais fini"], 0],
  ["Après ___ ses études, elle est partie au Sénégal.", ["finissant", "finir", "avoir fini"], 2],
  ["J'espère que vous ___ votre examen.", ["réussirez", "réussissiez", "réussir"], 0],
  ["L'amie avec ___ je voyage est belge.", ["que", "qui", "dont"], 1],
  ["Il y a ___ bruit que je ne dors pas.", ["si", "très de", "tellement de"], 2],
  ["Elle habite à Genève ___ cinq ans et elle y est très heureuse.", ["pendant", "depuis", "il y a"], 1],
  ["Tu ___ me prévenir ! Je t'ai attendu une heure.", ["aurais pu", "pourras", "aurais dû de"], 0],
  ["___ les villes grandissent, plus les loyers augmentent.", ["Le plus", "Autant", "Plus"], 2]]
