# Route DELF — A2: level description, exam guide, original model answers, mock test. Check: python3 tools/fr/check_units.py a2
INFO = dict(desc="Tell what happened and how things used to be, make plans, shop, travel, see a doctor and talk about work. Hold short everyday exchanges and write simple messages about familiar topics.")

EXAM = {
  "total": "≈ 1 h 40 + speaking 6–8 min",
  "pass": "50 / 100, with at least 5 / 25 in each test",
  "groups": ["Each of the four tests is marked out of 25"],
  "tests": [
    {"n": "Compréhension de l'oral", "en": "Listening", "min": "25 min", "tasks": "4 exercises · 25 points",
     "what": ["Exercise 1|short public announcements and messages: what, where, when, what to do", "Exercise 2|short radio items: news, weather, an interview about everyday life", "Exercise 3|a message on an answering machine or a short instruction", "Exercise 4|short everyday conversations to match with a situation (inviting, refusing, thanking…)"],
     "tips": ["The recordings are short and most questions are multiple choice: read them before the sound starts.", "Listen for the verb tense: hier, demain and the r of the future decide many answers.", "A word you hear in the recording isn't always the right answer: check the meaning of the whole sentence.", "Never leave a blank: a wrong answer costs nothing."]},
    {"n": "Compréhension des écrits", "en": "Reading", "min": "30 min", "tasks": "4 exercises · 25 points",
     "what": ["Exercise 1|several short advertisements or notices to match with people and their needs", "Exercise 2|a personal or work message: who writes, why, what you must do", "Exercise 3|instructions or a practical leaflet", "Exercise 4|a short article on everyday life"],
     "tips": ["Read the questions first, then look for the lines that answer them.", "The questions usually follow the order of the text.", "In the matching exercise, look for the one detail that rules an advert out: a price, a day, an age.", "Keep about eight minutes for the article, the longest text."]},
    {"n": "Production écrite", "en": "Writing", "min": "45 min", "tasks": "2 tasks of 60 words or more · 25 points",
     "what": ["Exercise 1|tell an experience or describe an event, with your impressions", "Exercise 2|answer a message: invite, thank, apologise, ask, inform or congratulate"],
     "tips": ["Write at least 60 words for each task; 70 to 80 is comfortable.", "Exercise 1 needs both past tenses: the scene in the imparfait, the events in the passé composé.", "In exercise 2, underline each thing the task asks for and answer all of them.", "Choose tu or vous and keep it to the end.", "Keep five minutes to check agreements: participles with être, adjectives, plurals."]},
    {"n": "Production orale", "en": "Speaking", "min": "6–8 min + 10 min to prepare", "tasks": "3 parts · 25 points",
     "what": ["Part 1|entretien dirigé: introduce yourself and answer a few questions about your life", "Part 2|monologue suivi: speak for about two minutes on a familiar topic, then answer short questions", "Part 3|exercice en interaction: a role-play with the examiner, to organise something or get a service"],
     "tips": ["The ten minutes are for parts 2 and 3: note key words, not whole sentences.", "For the monologue, plan: now, before, one story, your opinion.", "In the role-play, greet, use vous if the situation is formal, make suggestions (Si on… ?, On pourrait…) and agree on something at the end.", "If you don't understand: Pardon, vous pouvez répéter, s'il vous plaît ?"]}],
  "models": [
    {"k": "Writing · Exercise 1", "task": "You spent a weekend in a place you didn't know. Tell a friend about it: where you went, what you did, and your impressions. (60 words or more)",
     "text": "Salut Karim !\nLe week-end dernier, je suis allée à Annecy avec ma sœur. Nous sommes parties en train vendredi soir. Samedi, il faisait beau, alors nous avons loué des vélos et nous avons fait le tour du lac. C'était magnifique, mais un peu fatigant ! Le soir, nous avons mangé une fondue dans un petit restaurant. Les gens étaient très sympas. J'ai adoré ce week-end et je voudrais y retourner avec toi.\nBises,\nJulie",
     "notes": ["@W0@ words: over the minimum, and every point is answered", "The scene in the imparfait (il faisait beau, c'était, les gens étaient), the events in the passé composé", "Agreement with être: je suis allée, nous sommes parties (two women)", "alors, mais and le soir hold the story together"]},
    {"k": "Writing · Exercise 2", "task": "A friend invites you to a birthday party on Saturday evening. Write back: thank your friend, say you can't come, explain why, and suggest something else. (60 words or more)",
     "text": "Salut Moussa !\nMerci beaucoup pour ton invitation, c'est très gentil. Malheureusement, je ne pourrai pas venir samedi soir, parce que je travaille au restaurant jusqu'à minuit. Je suis vraiment désolé ! Mais j'ai une idée : si tu es libre dimanche, on pourrait déjeuner ensemble chez moi. Je préparerai un gâteau et je te donnerai ton cadeau. Est-ce que ça te dit ?\nJoyeux anniversaire et à bientôt !\nDaniel",
     "notes": ["@W1@ words", "The four jobs of the task in order: thank, refuse, explain, suggest", "si + present, then a polite suggestion with on pourrait", "tu from beginning to end, with a friendly closing"]},
    {"k": "Speaking · Part 2", "task": "Monologue suivi: talk about a person who is important to you. Who is it? How did you meet? What do you do together?",
     "text": "Je vais vous parler de ma meilleure amie, Aminata. Elle a trente ans et elle est infirmière. Elle est généreuse, drôle et plus calme que moi ! Nous nous sommes rencontrées il y a dix ans, à l'université. Je ne connaissais personne, et elle m'a aidée à trouver une chambre. À l'époque, nous étudiions ensemble tous les soirs. Maintenant, elle habite à Dakar et elle me manque beaucoup. Je lui téléphone toutes les semaines. L'été dernier, je suis allée chez elle et nous avons visité le nord du Sénégal. C'était inoubliable. L'année prochaine, si elle a des vacances, elle viendra chez moi. Pour moi, une amie comme Aminata, c'est très important.",
     "notes": ["A clear plan: who she is, how they met, before, now, the future, an opinion", "Four tenses in under two minutes: present, passé composé, imparfait, future", "Pronouns avoid repeating the name: je lui téléphone, elle me manque, chez elle", "Practise with a clock: spoken calmly, this lasts about a minute and a half; add an example to reach two minutes"]},
    {"k": "Speaking · Part 3", "task": "Exercice en interaction: you and a friend (the examiner) are organising a picnic for the weekend. Agree on the day, the place, the food and what each of you brings.",
     "text": "— Salut ! Alors, on fait ce pique-nique ce week-end ? Tu préfères samedi ou dimanche ?\n— Dimanche, je travaille.\n— D'accord, samedi. Si on allait au parc de la Tête d'Or ? C'est plus grand que le jardin près de chez moi, et on peut y aller en bus.\n— Bonne idée. Et pour manger ?\n— Je pourrais faire une salade et une tarte aux tomates. Et toi, tu peux apporter les boissons et le pain ?\n— Oui, bien sûr. Et s'il pleut ?\n— S'il pleut, on mangera chez moi. On se retrouve à midi devant l'entrée ?\n— Parfait !\n— Super, alors à samedi !",
     "notes": ["Suggest, react and decide: the examiner is your partner, not your teacher", "Four A2 tools: si on allait, a comparative, y, si + present + future", "tu here, because the examiner plays a friend; in a shop or an office, use vous", "Finish by agreeing: day, time and place"]}]}
for _i in (0, 1):  # the word counts in the notes are counted, not typed
    _m = EXAM["models"][_i]
    _n = sum(1 for w in _m["text"].split() if any(c.isalnum() for c in w))
    _m["notes"][0] = _m["notes"][0].replace(f"@W{_i}@", str(_n))

MOCK = [
  ["Hier, Sophie ___ à la gare à midi.", ["a arrivé", "est arrivée", "est arrivé"], 1],
  ["Quand j'étais petit, nous ___ à la campagne.", ["habitions", "avons habité", "habitons"], 0],
  ["Je lisais quand tu ___.", ["entrais", "entres", "es entré"], 2],
  ["J'apprends le français ___ six mois.", ["il y a", "depuis", "pendant"], 1],
  ["Tu téléphones à ta mère ? — Oui, je ___ téléphone souvent.", ["la", "le", "lui"], 2],
  ["Les photos ? Je vais ___ demain.", ["les prendre", "prendre les", "leur prendre"], 0],
  ["Ils se ___ l'année dernière.", ["ont mariés", "sont mariés", "sont marié"], 1],
  ["Ce pull est ___ que l'autre.", ["meilleur", "mieux", "plus bon"], 0],
  ["Il y a deux vestes. ___ préfères-tu ?", ["Quelle", "Lequel", "Laquelle"], 2],
  ["Des œufs ? Il n'y ___ a plus.", ["en", "les", "y"], 0],
  ["___ tes légumes, s'il te plaît !", ["Manges", "Mange", "Manger"], 1],
  ["Quand tu ___ demain, je t'attendrai à la gare.", ["arrivais", "es arrivé", "arriveras"], 2],
  ["Mon frère travaille ___ Sénégal.", ["en", "au", "à"], 1],
  ["J'ai mal ___ dos.", ["au", "à mon", "le"], 0],
  ["Tu as l'air fatigué. Tu ___ te reposer.", ["devais de", "devrais de", "devrais"], 2],
  ["Si on ___ au cinéma ce soir ?", ["irait", "allait", "ira"], 1],
  ["C'est une collègue ___ parle italien.", ["qui", "que", "où"], 0],
  ["Elle demande ___ nous voulons manger.", ["qu'est-ce que", "que", "ce que"], 2],
  ["___ n'a répondu à mon message.", ["Quelqu'un", "Personne", "Chacun"], 1],
  ["S'il ___ beau, nous irons à la plage.", ["fait", "fera", "faisait"], 0],
  ["Il est tard, je dois partir. Je ___ de finir mon travail.", ["suis", "vais", "viens"], 2],
  ["Le concert est annulé ___ la pluie.", ["grâce à", "parce que", "à cause de"], 2],
  ["« I miss you. » (tu)", ["Tu me manques.", "Je te manque.", "Je manque de toi."], 0],
  ["Ma mère parle ___ avec les enfants.", ["douce", "doucement", "doux"], 1]]
