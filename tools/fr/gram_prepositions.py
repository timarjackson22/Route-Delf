"""Grammar hub: prepositions. One line per item: word | English | level | use | example | its English [| Québec note]; «## » opens a type."""


def _items(text):
    out, typ = [], ""
    for ln in text.strip().splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if ln.startswith("## "):
            typ = ln[3:]
            continue
        p = [x.strip() for x in ln.split("|")]
        assert len(p) in (6, 7), ln
        d = dict(w=p[0], en=p[1], type=typ, lvl=p[2], use=p[3], ex=p[4], exEn=p[5])
        if len(p) == 7:
            d["latam"] = p[6]
        out.append(d)
    order = "A1 A2 B1 B2 C1 C2".split()
    return sorted(out, key=lambda d: order.index(d["lvl"]))


GUIDE = {
    "what": "A preposition is a small word, or a short group of words, that ties a noun, a pronoun or a verb to the rest of the sentence: where, when, with whom, what for. It never changes its form. The difficulty is not the meaning but the choice: French and English rarely draw the line in the same place, so learn each preposition with the words around it.",
    "rules": [
        dict(t="à and de melt into le and les", d="à + le = «au», à + les = «aux», de + le = «du», de + les = «des». These pairs were said so often and so fast that they fused centuries ago, and the short form became the only correct one. «à la», «à l'», «de la» and «de l'» stay as they are, because there was nothing awkward to shorten.", ex="Je vais au marché, puis à la banque.", exEn="I'm going to the market, then to the bank."),
        dict(t="Countries: en, au, aux", d="Use «en» with feminine countries and with those starting with a vowel, «au» with masculine ones, «aux» with plurals. Most countries ending in -e are feminine (le Mexique is an exception). The reason is that «en» comes from an old habit of dropping the article, while «au» and «aux» still contain it.", ex="Elle a vécu en Italie, au Japon et aux États-Unis.", exEn="She has lived in Italy, Japan and the United States."),
        dict(t="Cities take à", d="A city has no article in French, so nothing hides the plain preposition: «à Lyon», «à Montréal». The same «à» covers both being there and going there, because French lets the verb show movement. When the name itself contains an article, it contracts as usual: «au Havre», «à La Rochelle».", ex="Il travaille à Bruxelles, mais il habite à Namur.", exEn="He works in Brussels but lives in Namur."),
        dict(t="chez is for people", d="«Chez» comes from the Latin word for a house, casa, so it means 'at the home or workplace of'. That is why it needs a person, a pronoun or a business named after a person: «chez Paul», «chez moi», «chez le dentiste». With the place itself, use «à»: «à la boulangerie», but «chez le boulanger».", ex="Je passe chez le médecin, puis je rentre chez moi.", exEn="I'm stopping at the doctor's, then I'm going home."),
        dict(t="Three ways to say 'for' with time", d="«Depuis» is for something still going on, so French keeps the present: it is true now. «Pendant» measures a finished or limited stretch. «Pour» looks forward to a planned length. English says 'for' in all three cases, but French makes you choose, because it cares whether the action is over, open or only intended.", ex="J'habite ici depuis deux ans, mais je pars pour six mois.", exEn="I've lived here for two years, but I'm leaving for six months."),
        dict(t="dans or en with a length of time", d="«Dans dix minutes» is the moment when something will begin, ten minutes from now. «En dix minutes» is the time the job takes. Think of «dans» as pointing to a spot further along the line of time, and of «en» as a container the whole action fits inside. English 'in' does both, which is why the mistake is so common.", ex="Le train part dans dix minutes ; on fait le trajet en une heure.", exEn="The train leaves in ten minutes; the trip takes an hour."),
        dict(t="After a preposition, the infinitive", d="Where English uses -ing, French uses the plain infinitive: «sans parler», «pour comprendre», «avant de partir». The infinitive is the noun form of the verb, and a preposition wants something like a noun after it. There are two exceptions: «en» takes the form in -ant, and «après» takes the past infinitive, because that action is already complete.", ex="Il est parti sans dire au revoir.", exEn="He left without saying goodbye."),
        dict(t="Verbs choose their own preposition", d="«Penser à», «avoir besoin de», «téléphoner à», but «attendre» or «chercher» with nothing at all. There is rarely a logic you could guess from English, since each verb kept the habit it had in older French. The choice also decides the pronoun (y, en, lui), so learning the verb and its preposition as one word saves you two mistakes.", ex="Je pense à mes vacances et j'ai besoin de repos.", exEn="I'm thinking about my holiday and I need rest."),
        dict(t="Repeat à, de and en", d="In a list, repeat «à», «de» and «en» before each item: «à Paris et à Lille». They are so short and so light that, without them, the listener loses the link with the second noun. Longer prepositions such as «avec», «pour» or «sans» carry enough weight to cover the whole list and are usually said once.", ex="J'ai parlé à Nina et à son frère.", exEn="I spoke to Nina and her brother."),
        dict(t="Groups ending in de or à", d="Many prepositions are built from a noun or an adverb plus «de» or «à»: «à côté de», «grâce à». The last word still behaves like any «de» or «à», so it contracts: «à côté du parc», «grâce aux voisins». Without a noun after it, the group drops «de» and becomes an adverb: «il habite à côté».", ex="La pharmacie est en face du cinéma, à côté de la poste.", exEn="The chemist's is opposite the cinema, next to the post office."),
    ],
    "mistakes": [
        dict(wrong="J'habite en Paris.", right="J'habite à Paris.", why="Cities take «à»; «en» is for feminine countries and regions."),
        dict(wrong="Je vais à le bureau.", right="Je vais au bureau.", why="«à» + «le» always becomes «au»."),
        dict(wrong="J'attends pour le bus.", right="J'attends le bus.", why="«Attendre» already means 'to wait for', so nothing is added."),
        dict(wrong="J'apprends le français pour deux ans. (still learning)", right="J'apprends le français depuis deux ans.", why="Something still going on takes «depuis» and the present."),
        dict(wrong="Je vais au dentiste.", right="Je vais chez le dentiste.", why="With a person, use «chez»; «à» is for the place."),
        dict(wrong="Il est parti sans payant.", right="Il est parti sans payer.", why="After a preposition French uses the infinitive, not a form in -ant (except after «en»)."),
        dict(wrong="Je l'ai vu sur la télé.", right="Je l'ai vu à la télé.", why="French says «à la télé», «à la radio»: the medium, not the surface."),
        dict(wrong="La personne que je parle avec", right="La personne avec qui je parle", why="A French preposition can't be left at the end; it moves in front of «qui»."),
    ],
}

ITEMS = _items("""
## place
à|at, in, to|A1|Before a city or a place, for being there or going there. It contracts: au, aux. It also gives the time: à midi.|On se retrouve à la gare ?|Shall we meet at the station?
dans|in, inside|A1|Inside something with limits: a box, a room, a street. With transport, dans le bus means physically on board.|Mes clés sont dans mon sac.|My keys are in my bag.
sur|on|A1|On a surface. It also means 'about' (un livre sur Rome) and gives scores (douze sur vingt).|Laisse le pain sur la table.|Leave the bread on the table.
sous|under|A1|Directly beneath. French says sous la pluie, 'under the rain', where English says 'in the rain'.|Le chat dort sous le lit.|The cat is sleeping under the bed.
devant|in front of|A1|For position in space. For time, use avant. Don't confuse it with en face de, which means 'across from'.|Je t'attends devant le cinéma.|I'll wait for you in front of the cinema.
derrière|behind|A1|The opposite of devant, for space only. With no noun after it, it is an adverb: il est derrière.|Il y a un jardin derrière la maison.|There's a garden behind the house.
entre|between|A1|Between two things or two moments. For a group of more than two, use parmi.|La boulangerie est entre la banque et le café.|The bakery is between the bank and the café.
chez|at the home or workplace of|A1|Only before a person or a pronoun: chez moi, chez le coiffeur. No à before it.|On dîne chez Karim ce soir.|We're having dinner at Karim's tonight.
à côté de|next to|A1|De contracts: à côté du parc. Without a noun, say juste à côté.|Assieds-toi à côté de moi.|Sit down next to me.
près de|near|A1|Followed by a place or a person. Before a number it means 'nearly': près de cent personnes.|J'habite près de la mer.|I live near the sea.
loin de|far from|A1|The opposite of près de. Also figurative: loin de là means 'far from it'.|C'est loin d'ici ?|Is it far from here?
en face de|opposite, across from|A1|Two things that look at each other, often across a street. Not the same as devant.|L'arrêt de bus est en face de l'école.|The bus stop is across from the school.
à gauche de|to the left of|A1|Its twin is à droite de. For directions, tournez à gauche stands alone.|Les toilettes sont à gauche de l'escalier.|The toilets are to the left of the stairs.
au bout de|at the end of|A2|For a street or a corridor, and also for time: au bout d'une heure, 'after an hour'.|La salle est au bout du couloir.|The room is at the end of the corridor.
au milieu de|in the middle of|A2|For space and for time. For the exact centre of a town, au centre de is more usual.|Il y a une fontaine au milieu de la place.|There's a fountain in the middle of the square.
autour de|around|A2|For space, and informally for an approximate figure: autour de vingt euros.|On s'est assis autour du feu.|We sat around the fire.
au-dessus de|above|A2|Higher than something, with no contact. With contact, use sur.|Ils habitent au-dessus du restaurant.|They live above the restaurant.
au-dessous de|below|B1|Lower than something, in space or on a scale. In everyday speech, en dessous de is just as common.|Il fait cinq degrés au-dessous de zéro.|It's five degrees below zero.
au bord de|by, on the edge of|A2|For water and roads: au bord de la mer. Also figurative: au bord des larmes.|Nous avons pique-niqué au bord du lac.|We had a picnic by the lake.
contre|against|A2|Physical contact or opposition. Je suis contre works alone, to say you disagree.|Pose l'échelle contre le mur.|Put the ladder against the wall.
le long de|along|B1|Follows the length of something. De contracts: le long du canal.|Elle court le long de la rivière.|She runs along the river.
au pied de|at the foot of|B1|For mountains, trees, stairs and buildings.|Le village est au pied de la montagne.|The village is at the foot of the mountain.
à l'intérieur de|inside|A2|More precise than dans: it insists on being indoors or within the limits.|Il fait frais à l'intérieur de l'église.|It's cool inside the church.
à l'extérieur de|outside|A2|The usual partner of à l'intérieur de. En dehors de is close, and more figurative.|Les vélos restent à l'extérieur du bâtiment.|Bikes stay outside the building.
parmi|among|B1|Within a group of three or more, always with a plural or a collective noun.|Parmi mes collègues, deux parlent portugais.|Among my colleagues, two speak Portuguese.
au sein de|within|B2|For an organisation, a team, a family. Formal: useful in essays and at work.|Elle a trouvé sa place au sein de l'équipe.|She has found her place within the team.
à proximité de|close to|B2|A neutral, slightly formal près de, common in adverts and official notices.|L'appartement est à proximité des transports.|The flat is close to public transport.
par-dessus|over|B2|Over the top, with movement. No de after it: par-dessus le mur.|Il a sauté par-dessus la barrière.|He jumped over the fence.
## direction
vers|towards; around (time)|A2|A direction, or an approximate time: vers huit heures. For feelings towards people, use envers.|Le bus roule vers le centre.|The bus is going towards the centre.
jusqu'à|as far as, until|A2|The end point, in space or time. It contracts: jusqu'au bout.|Continuez jusqu'au feu rouge.|Carry on as far as the traffic light.
par|through, by|A2|The way you pass through, or who does the action in the passive.|On passe par Dijon pour aller à Genève.|We go through Dijon to get to Geneva.
à travers|through, across|B1|Through something that surrounds you or resists: a forest, a window. No de after it.|Ils ont marché à travers champs.|They walked across the fields.
en direction de|towards, bound for|B1|What you hear in stations and traffic news. It names the destination without promising arrival.|Le train en direction de Lille partira voie 4.|The train to Lille will leave from platform 4.
à destination de|bound for|B2|Official language for trains, planes and parcels.|Les passagers à destination d'Oran sont attendus porte 12.|Passengers for Oran are requested at gate 12.
au-delà de|beyond|B2|Past a limit, real or figurative: au-delà de nos espérances.|Au-delà de la frontière, la route est plus étroite.|Beyond the border, the road is narrower.
à la rencontre de|to meet, towards|B2|With a verb of movement, for going out to meet someone.|Les enfants ont couru à la rencontre de leur grand-père.|The children ran to meet their grandfather.
## origin & belonging
de|of, from|A1|Owner, origin, content: le vélo de Léa, il vient de Dakar. It contracts (du, des) and becomes d' before a vowel.|C'est la sœur de mon ami.|She's my friend's sister.|Informal Québec speech often uses à for the owner (la voiture à Luc). It is heard in France too, but avoid it in writing.
en provenance de|coming from, arriving from|B1|For trains, planes and goods. Ordinary people simply venir de.|Le vol en provenance de Tunis a du retard.|The flight from Tunis is delayed.
à partir de|from, starting from|A2|A starting point, for time, price or material.|Les billets sont en vente à partir de lundi.|Tickets are on sale from Monday.
issu de|coming from, born of|B2|Originally a participle, so it agrees: une idée issue d'un débat.|C'est un projet issu d'une longue discussion.|It's a project born of a long discussion.
## time
avant|before|A1|For time. Before a verb, say avant de + infinitive.|Appelle-moi avant midi.|Call me before noon.
après|after|A1|For time or order. Before a verb it takes the past infinitive: après avoir mangé.|On prend un café après le cours ?|Shall we get a coffee after class?
pendant|during, for|A1|A period with an end, often with the passé composé. Don't use it for something still going on.|J'ai dormi pendant tout le film.|I slept through the whole film.
depuis|since, for|A2|The action is still going on, so use the present. It takes a date or a length of time.|Je le connais depuis dix ans.|I've known him for ten years.
il y a|ago|A2|Goes before the length of time, not after it as in English. It takes a past tense.|Elle a téléphoné il y a cinq minutes.|She phoned five minutes ago.
dès|from, as early as|B1|Insists that it starts at once or early: dès demain.|Je m'en occupe dès demain.|I'll see to it first thing tomorrow.
d'ici|by, within|B1|A deadline between now and a moment: d'ici lundi, d'ici deux jours.|Il me faut une réponse d'ici vendredi.|I need an answer by Friday.
au cours de|during, in the course of|B1|At one or several moments within a period. A little more formal than pendant.|Elle a changé d'avis au cours de la réunion.|She changed her mind during the meeting.
lors de|at the time of, during|B2|For an event, not a length of time: lors d'un voyage. Written and news style.|Ils se sont rencontrés lors d'un mariage.|They met at a wedding.
durant|during, for|B2|The careful twin of pendant. After a length of time it can follow the noun: des heures durant.|Le musée reste ouvert durant les travaux.|The museum stays open during the building work.
à l'approche de|as ... draws near|B2|For a date or an event that is coming.|À l'approche des examens, la bibliothèque est pleine.|As the exams draw near, the library is full.
en l'espace de|within the space of|B2|Stresses how fast something happened.|En l'espace d'un an, la ville a changé.|Within a year, the town changed.
à l'issue de|at the end of|C1|For a meeting, a match or a trial. Formal and journalistic.|Un verre sera offert à l'issue de la visite.|A drink will be served at the end of the tour.
## means & manner
avec|with|A1|Company or tool: avec mes amis, avec un couteau. In relaxed speech it can end a sentence: je fais avec.|Tu viens au marché avec moi ?|Are you coming to the market with me?
sans|without|A1|No article when you mean 'any': sans sucre. A verb after it stays in the infinitive.|Un café sans sucre, s'il vous plaît.|A coffee without sugar, please.
en|by; in; made of|A1|Transport you get into (en train), months (en mai), material (en bois), feminine countries (en Suisse). No article after it.|Je vais au travail en métro.|I go to work by metro.
à l'aide de|with the help of|B1|For a tool or a method. For a person, avec l'aide de is better.|Ouvrez le couvercle à l'aide d'une cuillère.|Open the lid with the help of a spoon.
au moyen de|by means of|B2|Formal, for instructions and technical texts.|On fixe la planche au moyen de deux vis.|The board is fixed with two screws.
à force de|by dint of, through constant|B1|Repetition leads to a result, good or bad: à force d'essayer.|À force de crier, il a perdu la voix.|He shouted so much that he lost his voice.
par l'intermédiaire de|through, via|B2|For a person or an organisation in the middle.|J'ai trouvé ce poste par l'intermédiaire d'une amie.|I found this job through a friend.
à la manière de|in the style of|B2|For copying a style. Without a noun, use de cette manière.|Elle peint à la manière des anciens.|She paints in the style of the old masters.
## cause & purpose
pour|for, in order to|A1|Purpose, recipient or planned length. Before a verb: pour + infinitive.|J'ai un cadeau pour toi.|I have a present for you.
à cause de|because of|A2|For a neutral or bad cause. For a good one, use grâce à.|Le match est annulé à cause de la pluie.|The match is cancelled because of the rain.
grâce à|thanks to|A2|A cause with a good result. It contracts: grâce au vent.|J'ai réussi grâce à ton aide.|I passed thanks to your help.
en raison de|owing to, due to|B1|The formal, neutral à cause de of notices and news.|La ligne 2 est fermée en raison de travaux.|Line 2 is closed due to works.
faute de|for lack of|B2|Something is missing, so something doesn't happen. No article: faute de temps.|Faute de place, nous avons vendu le piano.|For lack of space, we sold the piano.
afin de|in order to|B1|Always before an infinitive. More formal than pour, handy in letters.|Je vous écris afin de réserver une chambre.|I'm writing in order to book a room.
en vue de|with a view to|B2|A goal prepared in advance. Formal, before a noun or an infinitive.|Il s'entraîne en vue du marathon.|He's training for the marathon.
du fait de|because of|C1|States a cause as an established fact. Formal and neutral.|Du fait de son âge, il paie demi-tarif.|Because of his age, he pays half price.
à la suite de|following|B2|What came before and led to this. In official letters you also meet suite à.|À la suite d'une panne, le magasin a fermé.|Following a power cut, the shop closed.
sous prétexte de|on the pretext of|B2|Tells the listener you don't believe the reason given.|Il est parti sous prétexte d'un rendez-vous.|He left on the pretext of an appointment.
compte tenu de|given, considering|B2|Introduces a fact to be weighed up. Compte never changes.|Compte tenu du prix, c'est une bonne affaire.|Given the price, it's a bargain.
## contrast & exception
malgré|despite|B1|Before a noun only: malgré le froid. Before a clause, use bien que + subjunctive.|Ils sont sortis malgré la tempête.|They went out despite the storm.
sauf|except|A2|The everyday word for an exception. No preposition is lost: sauf à Noël.|Le musée est ouvert tous les jours, sauf le mardi.|The museum is open every day except Tuesday.
à part|apart from|A2|Neutral and very common in speech. À part ça ? means 'other than that?'.|À part le fromage, je mange de tout.|Apart from cheese, I eat everything.
au lieu de|instead of|A2|Before a noun or an infinitive: au lieu de travailler.|Prends le train au lieu de la voiture.|Take the train instead of the car.
contrairement à|unlike|B1|Opens a comparison and is often set off by a comma.|Contrairement à sa sœur, il déteste nager.|Unlike his sister, he hates swimming.
en dépit de|in spite of|B2|The formal malgré. Same meaning, written register.|En dépit de ses efforts, il a échoué.|In spite of his efforts, he failed.
excepté|except|B2|More formal than sauf. It doesn't agree when it stands before the noun.|Tout le monde a signé, excepté deux voisins.|Everyone signed, except two neighbours.
en dehors de|outside, apart from|B1|Outside a limit, a time or a list.|Le cabinet est fermé en dehors des heures de visite.|The surgery is closed outside visiting hours.
hormis|save, except|C1|Literary or administrative cousin of sauf.|Hormis quelques détails, le rapport est prêt.|Save for a few details, the report is ready.
à l'encontre de|against, counter to|C1|Mostly with aller: aller à l'encontre d'une décision. Formal.|Ce choix va à l'encontre de nos valeurs.|This choice goes against our values.
à défaut de|for want of, failing|C1|Presents a second best: this, since the other thing isn't possible.|À défaut de soleil, nous aurons du bon pain.|If we can't have sunshine, we'll have good bread.
## topic & viewpoint
à propos de|about|B1|The subject of a talk or a question. À propos alone means 'by the way'.|Ils se disputent toujours à propos d'argent.|They always argue about money.
au sujet de|about, concerning|B1|Close to à propos de, a little more careful. Good for emails.|Je vous appelle au sujet de l'annonce.|I'm calling about the advert.
selon|according to|B1|Gives the source of an idea. For your own view, selon moi and à mon avis both work.|Selon la météo, il va neiger.|According to the forecast, it's going to snow.
d'après|according to, based on|B1|Like selon, and also for a work based on another: d'après un roman.|D'après Julie, le film est excellent.|According to Julie, the film is excellent.
quant à|as for|B2|Turns to a new person or topic. Written quant with a t, and it contracts: quant au prix.|Quant à moi, je reste ici.|As for me, I'm staying here.
en matière de|when it comes to, as regards|B2|Names a field; no article after it. Useful in essays.|En matière de cuisine, elle est exigeante.|When it comes to cooking, she's demanding.
vis-à-vis de|towards, in relation to|B2|For an attitude to someone or something. Literally 'face to face'.|Il est très juste vis-à-vis de ses élèves.|He is very fair towards his pupils.
envers|towards (a person)|B2|For feelings and behaviour, never for movement.|Soyez patients envers les débutants.|Be patient with beginners.
au nom de|in the name of, on behalf of|B2|Speaking for someone, or for a principle.|Je vous remercie au nom de toute l'équipe.|I thank you on behalf of the whole team.
à l'égard de|with regard to, towards|C1|Formal envers, for people and institutions.|Elle est restée prudente à l'égard de cette offre.|She remained cautious about this offer.
eu égard à|in view of|C2|Legal and administrative. Eu never changes.|Eu égard à sa situation, un délai lui a été accordé.|In view of his situation, he was granted more time.
## quantity & measure
par|per, a (rate)|A1|For a rate, with no article: deux fois par semaine. Prices also use l' or la: dix euros le kilo.|Je nage deux fois par semaine.|I swim twice a week.
à raison de|at the rate of|C1|Gives a rate: so much per day, per person.|Il s'entraîne à raison de deux heures par jour.|He trains at the rate of two hours a day.
""")

D = {"guide": GUIDE, "items": ITEMS}
