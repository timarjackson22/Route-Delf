"""Route DELF · Grammar hub: adverbs (CONTENT_BRIEFS.md, section 8). All sentences are our own.
One line per item: word | English | type | level | use | example | English of the example [| Québec note]."""
T = dict(M="manner", T="time", F="frequency", P="place", D="quantity & degree", N="negation", A="affirmation", U="doubt & probability", Q="interrogative", O="focus", E="expression")
R = lambda t, d, ex, exEn: dict(t=t, d=d, ex=ex, exEn=exEn)
M = lambda wrong, right, why: dict(wrong=wrong, right=right, why=why)
GUIDE = {
 "what": "An adverb tells you how, when, where, how often or how much: slowly, yesterday, here, often, a lot. It adds to a verb, an adjective, another adverb or a whole sentence. Adverbs never agree, which makes them restful after adjectives. The two things to learn are how to build the ones in -ment and where to put them, because French word order differs from English.",
 "rules": [
  R("An adverb never changes", "An adverb has one form, whatever the subject. Agreement links a describing word to a noun, and an adverb describes an action or a quality, so it has no noun to copy. That is why you write elle est lente with an -e, but elle marche lentement for anyone who walks.", "Elles parlent doucement parce que le bébé dort.", "They are speaking softly because the baby is asleep."),
  R("Building -ment on the feminine", "Take the feminine adjective and add -ment: lente, lentement. The ending comes from the Latin noun mente, «with a mind», which was feminine, so the adjective before it had to be feminine too. «Lentement» was once «with a slow mind». English did something similar with -ly, an old word for «like».", "Il a répondu franchement à toutes les questions.", "He answered all the questions frankly."),
  R("When the adjective ends in a vowel", "If the masculine ends in -é, -i or -u, add -ment straight to it: vrai, vraiment; absolu, absolument. The feminine -e used to be written there too, but it had become silent after a vowel, so the spelling let it go. Gaiement still keeps it, as a trace.", "Je suis vraiment désolé, j'avais complètement oublié.", "I'm really sorry, I had completely forgotten."),
  R("-ant and -ent give -amment and -emment", "Constant gives constamment, récent gives récemment. In Old French these adjectives had the same form for both genders, so there was no feminine -e to build on, and the n and t melted into the m. Both endings sound the same, like «amant»: the e of -emment is said a.", "Elle a récemment changé de travail.", "She has recently changed jobs."),
  R("After the verb, not before it", "With a simple tense, the adverb comes straight after the verb: je bois souvent du thé. English puts often before the verb, but French keeps the subject and verb together, since the verb ending has to match the subject. So nothing except pronouns and ne may slip between them.", "Nous mangeons souvent dehors en été.", "We often eat outside in summer."),
  R("Inside the passé composé", "Short, common adverbs go between the auxiliary and the participle: j'ai bien dormi, il a trop mangé. They are light words that lean on the verb. Adverbs of place and exact time, and most long ones in -ment, stay after the participle because they carry new information, which French likes to keep for the end.", "J'ai bien dormi, mais je me suis levé tard.", "I slept well, but I got up late."),
  R("Bon or bien, mauvais or mal", "Bon and mauvais are adjectives and describe a noun; bien and mal are adverbs and describe a verb. Latin kept bonus and bene apart, and French inherited both words. English blurs the line in speech («you did good»), so ask what you are describing: the cake is bon, but she bakes bien.", "Elle chante bien et sa voix est belle.", "She sings well and her voice is beautiful."),
  R("Très, beaucoup, trop", "Très goes with adjectives and adverbs, beaucoup with verbs and, with de, before nouns. Beaucoup comes from «beau coup», a fine blow, so it already contains the idea of a large amount: that is why «très beaucoup» doesn't exist. Trop means too much, and works in all three places.", "Il travaille beaucoup et il est très fatigué.", "He works a lot and he is very tired."),
  R("Two-part negation", "French negation wraps the verb: ne before it, pas, plus, jamais or rien after it. At first ne was enough. People added pas, «a step», for emphasis, as in «I won't walk a step», and the second word slowly took over. That is why speech drops the ne, never the pas.", "Je ne fume plus et je ne bois jamais de café.", "I no longer smoke and I never drink coffee."),
  R("Mieux, moins, plus: comparing", "Most adverbs compare with plus, moins or aussi before them and que after. Bien has its own word, mieux, never «plus bien», in the same way that English has better for well. The superlative takes le, always le, because an adverb has no gender to agree with.", "C'est Lina qui court le plus vite.", "Lina is the one who runs fastest."),
 ],
 "mistakes": [
  M("Je souvent mange ici.", "Je mange souvent ici.", "The adverb follows the verb; it can't stand between the subject and the verb."),
  M("J'aime très la musique.", "J'aime beaucoup la musique.", "Très never goes with a verb: use beaucoup."),
  M("Elle parle bon français.", "Elle parle bien français.", "A verb is described by bien; bon goes with a noun."),
  M("Merci très beaucoup.", "Merci beaucoup.", "Beaucoup can't be reinforced with très; say merci infiniment or mille mercis."),
  M("Il conduit rapide.", "Il conduit vite.", "Rapide is an adjective; the adverb is vite, or rapidement."),
  M("Je vais actuellement refuser.", "En fait, je vais refuser.", "Actuellement means at present; «actually» is en fait."),
  M("J'ai dormi bien.", "J'ai bien dormi.", "Bien goes between the auxiliary and the participle."),
  M("Tu ne viens pas ? Oui, je viens !", "Tu ne viens pas ? Si, je viens !", "To say yes to a negative question, French uses si."),
 ],
}
L = """
ne… pas|not|N|A1|Wraps the verb: je ne sais pas. N' before a vowel. In speech the ne often disappears; in writing, keep it.|Je ne travaille pas le lundi.|I don't work on Mondays.
oui|yes|A|A1|No elision before it: je crois que oui. Informally: ouais.|Oui, avec plaisir.|Yes, with pleasure.
non|no|N|A1|The answer word, never the «not» of a verb. Moi non = not me.|Non merci, j'ai déjà mangé.|No thanks, I've already eaten.
très|very|D|A1|Only before adjectives and adverbs. With a verb use beaucoup.|Il fait très chaud aujourd'hui.|It's very hot today.
bien|well; very; indeed|M|A1|The adverb of bon. Before an adjective it can mean «really»: bien content. The comparative is mieux.|Tu as bien dormi ?|Did you sleep well?
beaucoup|a lot, much, many|D|A1|After a verb, or beaucoup de + noun, with no other article: beaucoup de gens.|Elle lit beaucoup.|She reads a lot.
aussi|also, too; as|O|A1|Goes after the verb or at the end. At the head of a formal sentence it means «therefore».|Moi aussi, j'habite ici.|I live here too.
ici|here|P|A1|The place where the speaker is. In speech, là often replaces it.|On est bien ici.|It's nice here.
là|there; here|P|A1|The accent separates it from the article la. Je suis là usually means «I'm here».|Ta sœur est là ?|Is your sister in?
où|where|Q|A1|With an accent it means where; ou without one means or.|Où est la sortie ?|Where is the exit?
quand|when|Q|A1|In questions about time. The d sounds like t before a vowel.|Quand est-ce que tu pars ?|When are you leaving?
comment|how; what|Q|A1|Comment ? also asks someone to repeat, more politely than quoi.|Comment vas-tu au travail ?|How do you go to work?
pourquoi|why|Q|A1|One word. The answer starts with parce que.|Pourquoi tu ris ?|Why are you laughing?
combien|how much, how many|Q|A1|Combien de before a noun: combien de temps.|Ça coûte combien ?|How much does it cost?
aujourd'hui|today|T|A1|The apostrophe is part of the word. At the start or the end of the sentence.|Aujourd'hui, je reste à la maison.|Today I'm staying at home.
hier|yesterday|T|A1|With a past tense. Hier soir = last night (the evening).|Hier, on a marché toute la journée.|Yesterday we walked all day.
demain|tomorrow|T|A1|With the future, or the present in speech. À demain ! = see you tomorrow!|Demain, je me lève tôt.|Tomorrow I'm getting up early.
maintenant|now|T|A1|Neutral. For «right now», say tout de suite or en ce moment.|On peut partir maintenant ?|Can we leave now?
toujours|always; still|F|A1|Both senses depend on context: il habite toujours ici = he still lives here.|Elle est toujours à l'heure.|She's always on time.
souvent|often|F|A1|After the verb. In the comparative: plus souvent.|Je vais souvent à la piscine.|I often go to the swimming pool.
jamais|never; ever|F|A1|With ne it means never. Without ne, in formal style, ever: si jamais.|Il ne prend jamais l'ascenseur.|He never takes the lift.
parfois|sometimes|F|A2|Same meaning as quelquefois, and just as common.|Parfois, je travaille le samedi.|Sometimes I work on Saturdays.
trop|too, too much|D|A1|Before an adjective, after a verb, or trop de + noun. Young people use it for «so»: trop bien !|Tu parles trop vite.|You speak too fast.
assez|enough; quite|D|A2|Before the adjective, unlike English: assez grand. Assez de + noun.|Je n'ai pas assez dormi.|I didn't sleep enough.
un peu|a little, a bit|D|A1|Un peu de + noun you can't count. It also softens a request: attendez un peu.|Je parle un peu italien.|I speak a little Italian.
peu|little, not much|D|A2|Negative in tone: il mange peu. Un peu is positive.|Il parle peu, mais il écoute.|He doesn't say much, but he listens.
plus|more; no longer|D|A1|The final s is usually heard in «more» at the end of a phrase, and silent in ne… plus.|Il faudrait dormir plus.|You should sleep more.
moins|less|D|A2|Moins… que = less than; moins de + noun. The s is silent.|Je mange moins le soir.|I eat less in the evening.
ne… plus|no longer, not any more|N|A2|The s is silent. With a noun: plus de. Speech drops ne, so listen to the s: j'en veux plus.|Je n'ai plus faim.|I'm not hungry any more.
déjà|already; ever|T|A2|Between auxiliary and participle. In a question, ever: tu es déjà allé à Rome ?|Tu as déjà fini ?|Have you finished already?
encore|still; again; more|T|A2|Encore un café = another coffee. Pas encore = not yet.|Il pleut encore.|It's still raining.
pas encore|not yet|N|A2|Ne… pas encore around the verb; pas encore alone as an answer.|Le magasin n'est pas encore ouvert.|The shop isn't open yet.
vite|fast, quickly|M|A1|The usual adverb for speed. There is no «vitement» in standard French.|Viens vite !|Come quickly!
mieux|better|M|A2|The comparative of bien. Le mieux = the best. With nouns, use meilleur.|Je me sens mieux.|I feel better.
mal|badly|M|A2|The adverb of mauvais. Pas mal = not bad, and informally, quite a lot.|J'ai mal compris.|I misunderstood.
seulement|only|O|A2|More neutral than ne… que, which means the same.|Il y a seulement deux trains par jour.|There are only two trains a day.
ne… que|only|O|B1|Not a negation: que stands before the thing you limit. So nouns keep un, du, des.|Je n'ai que dix euros.|I only have ten euros.
vraiment|really|D|A2|Built on the masculine vrai. As a question: vraiment ?|C'est vraiment loin ?|Is it really far?
peut-être|perhaps, maybe|U|A2|After the verb. At the head of the sentence: peut-être que in speech, inversion in writing.|Elle est peut-être malade.|Perhaps she is ill.
bientôt|soon|T|A1|À bientôt ! = see you soon! One word, unlike aussi tôt and plus tôt.|Les vacances arrivent bientôt.|The holidays are coming soon.
tard|late|T|A1|Late in the day. Late for an appointment is en retard.|On dîne tard en été.|We have dinner late in summer.
tôt|early|T|A1|Early in the day. Ahead of time is en avance.|Je me couche tôt.|I go to bed early.
après|afterwards, after|T|A1|Alone it is an adverb; before a noun, a preposition.|On mange, et après on sort.|We'll eat, and then we'll go out.
avant|before, beforehand|T|A2|As an adverb, it often means «in the old days».|Avant, j'habitais à Lille.|Before, I used to live in Lille.
ensuite|then, next|T|A2|Orders actions. Never «et puis ensuite» in writing: one is enough.|Tournez à gauche, ensuite continuez tout droit.|Turn left, then go straight on.
puis|then|T|A2|Always at the head of its clause, without a comma.|Elle a pris son sac, puis elle est sortie.|She took her bag, then she went out.
d'abord|first|T|A2|Starts a series: d'abord, ensuite, enfin.|D'abord, lave-toi les mains.|First, wash your hands.
enfin|finally; at last; well|T|A2|Closes a list or shows relief. In speech, it corrects: enfin, presque.|Vous voilà enfin !|Here you are at last!
alors|then, so|T|A1|Moves a conversation on: alors, on y va ? In a story, «at that moment».|Alors, ça s'est bien passé ?|So, did it go well?
loin|far|P|A1|Loin de = far from. Never needs an extra word for «away».|La plage n'est pas loin.|The beach isn't far.
près|near, close|P|A1|Près de before a noun. Don't confuse it with prêt, «ready».|Il habite tout près.|He lives very near.
dehors|outside|P|A2|Alone, not before a noun: en dehors de = outside of.|Les enfants jouent dehors.|The children are playing outside.
dedans|inside|P|A2|Replaces dans + noun: la boîte est vide, il n'y a rien dedans.|Ouvre le sac, tes clés sont dedans.|Open the bag, your keys are in it.
dessus|on top, on it|P|B1|Replaces sur + noun. The u is tight, unlike the ou of dessous: they are opposites.|La chaise est cassée, ne t'assieds pas dessus.|The chair is broken, don't sit on it.
dessous|underneath|P|B1|Replaces sous + noun.|Soulève le livre, la lettre est dessous.|Lift the book, the letter is underneath.
devant|in front|P|A2|Adverb or preposition, with no de.|Passe devant, je te suis.|Go ahead, I'll follow you.
derrière|behind|P|A2|Works alone or before a noun.|Monte derrière avec ton frère.|Get in the back with your brother.
partout|everywhere|P|A2|Un peu partout = all over the place.|J'ai cherché partout.|I've looked everywhere.
ailleurs|elsewhere|P|B1|D'ailleurs is different: it means «besides».|Si c'est complet, on ira ailleurs.|If it's full, we'll go somewhere else.
quelque part|somewhere|P|A2|The negative is nulle part, with ne.|Je l'ai déjà vu quelque part.|I've seen him somewhere before.
nulle part|nowhere|N|B1|Needs ne in front of the verb.|Je ne trouve mes lunettes nulle part.|I can't find my glasses anywhere.
là-bas|over there|P|A1|Further than là. The pair is ici and là-bas.|L'arrêt est là-bas, près du pont.|The stop is over there, near the bridge.
tout droit|straight ahead|P|A1|Never changes. À droite, without tout, is on the right.|Allez tout droit jusqu'au feu.|Go straight ahead to the traffic lights.
en haut|upstairs, at the top|P|A2|The h is aspirate, so no liaison.|Les chambres sont en haut.|The bedrooms are upstairs.
en bas|downstairs, at the bottom|P|A2|The opposite of en haut.|Je t'attends en bas.|I'll wait for you downstairs.
ensemble|together|M|A1|Never takes an -s as an adverb.|On travaille ensemble depuis un an.|We've been working together for a year.
presque|almost, nearly|D|A2|Keeps its e before a vowel, except in presqu'île.|J'ai presque fini.|I've almost finished.
environ|about, roughly|D|A2|With figures, before or after: environ dix kilomètres.|Il y a environ trente personnes.|There are about thirty people.
tellement|so, so much|D|A2|Before an adjective or after a verb; tellement… que gives a result.|Tu m'as tellement manqué !|I missed you so much!
si|so; yes (after a negative)|D|A2|Before an adjective: si beau. As an answer, it contradicts a negative question.|Ce n'était pas si difficile.|It wasn't so difficult.
plutôt|rather, quite; instead|D|B1|Before an adjective = quite. Plutôt que = rather than.|Prends plutôt le bus.|Take the bus instead.
même|even|O|B1|Before the word it stresses: même les enfants. Quand même = all the same.|Même mon chat a eu peur.|Even my cat was frightened.
surtout|above all, especially|O|A2|In a warning: surtout, n'ouvre pas !|J'aime surtout les films italiens.|I especially like Italian films.
exactement|exactly|A|A2|Alone, it agrees with someone.|Il est exactement midi.|It's exactly noon.
lentement|slowly|M|A2|Built on the feminine lente. In speech, doucement often replaces it.|Vous pouvez parler plus lentement ?|Could you speak more slowly?
doucement|gently; quietly; slowly|M|A2|Doucement ! = easy does it!|Ferme la porte doucement.|Close the door gently.
facilement|easily|M|A2|Facile already ends in -e: just add -ment.|On trouve facilement une place ici.|It's easy to find a parking space here.
rapidement|quickly|M|A2|A little more formal than vite.|Il faut répondre rapidement.|You have to answer quickly.
simplement|simply, just|M|B1|Tout simplement = quite simply.|Je voulais simplement te dire merci.|I just wanted to say thank you.
heureusement|fortunately|O|A2|Judges the whole sentence. Heureusement que in speech.|Heureusement, il y avait un autre train.|Fortunately, there was another train.
malheureusement|unfortunately|O|A2|Usually opens the sentence, followed by a comma.|Malheureusement, c'est complet.|Unfortunately, it's full.
d'habitude|usually|F|A2|Opens the sentence or closes it. Comme d'habitude = as usual.|D'habitude, je déjeune à la cantine.|I usually have lunch in the canteen.
quelquefois|sometimes|F|A2|One word. Quelques fois in two words = a few times.|Je le croise quelquefois au marché.|I sometimes run into him at the market.
rarement|rarely|F|A2|No ne: it isn't a grammatical negative.|On va rarement au restaurant.|We rarely go to restaurants.
de temps en temps|from time to time|F|A2|Both final s letters are silent.|Je cours de temps en temps.|I go running from time to time.
tout le temps|all the time|F|A2|Informal emphasis for toujours.|Elle est tout le temps au téléphone.|She's on the phone all the time.
tout de suite|right away|T|A2|In speech the e of de disappears: «toute suite».|J'arrive tout de suite.|I'll be right there.
tout à l'heure|just now; later today|T|A2|Points a few hours back or forward: the tense tells you which. À tout à l'heure ! = see you later!|Il a téléphoné tout à l'heure.|He phoned a little while ago.
en ce moment|at the moment|T|A2|For what is going on these days. À ce moment-là is for the past.|Je lis beaucoup en ce moment.|I'm reading a lot at the moment.
actuellement|currently, at present|T|B1|A false friend: it doesn't mean «actually», which is en fait.|Elle habite actuellement à Lyon.|She currently lives in Lyon.
récemment|recently|T|B1|The -emment is said like -amment.|Avez-vous voyagé récemment ?|Have you travelled recently?
longtemps|a long time|T|A2|One word. Il y a longtemps = a long time ago; depuis longtemps = for a long time.|Tu attends depuis longtemps ?|Have you been waiting long?
soudain|suddenly|T|B1|Common in stories. In speech, tout à coup or d'un coup.|Soudain, la lumière s'est éteinte.|Suddenly, the light went out.
tout à coup|all of a sudden|T|B1|Tells of a surprise in a story, with the passé composé.|Tout à coup, il s'est mis à pleuvoir.|All of a sudden, it started raining.
autrefois|in the past, formerly|T|B1|With the imparfait, for a world that has gone.|Autrefois, on se chauffait au bois.|In the past, people heated their homes with wood.
avant-hier|the day before yesterday|T|A2|The t is heard in the liaison.|Je l'ai vue avant-hier.|I saw her the day before yesterday.
après-demain|the day after tomorrow|T|A2|With a hyphen.|Le colis arrive après-demain.|The parcel arrives the day after tomorrow.
la veille|the day before|T|B1|For stories: hier seen from the past.|Il avait tout préparé la veille.|He had prepared everything the day before.
le lendemain|the next day|T|B1|For stories: demain seen from the past.|Le lendemain, nous sommes repartis.|The next day, we set off again.
sans doute|probably, no doubt|U|B1|Weaker than it looks: probably. For «without a doubt», sans aucun doute.|Il a sans doute oublié.|He has probably forgotten.
probablement|probably|U|B1|After the verb or the auxiliary. In the future it often replaces a whole clause.|Je rentrerai probablement vers six heures.|I'll probably be home around six.
certainement|certainly, most likely|U|B1|Less sure than it sounds; in a shop, a polite yes.|Ils sont certainement bloqués sur la route.|They must be stuck on the road.
sûrement|surely, most likely|U|A2|An expectation, not a proof.|Tu as sûrement raison.|You're probably right.
bien sûr|of course|A|A1|Bien sûr que oui, bien sûr que non.|Bien sûr, entrez !|Of course, come in!
d'accord|OK, agreed|A|A1|Être d'accord avec = to agree with. Never «je suis accord».|D'accord, on se retrouve à midi.|OK, we'll meet at noon.
évidemment|of course, obviously|A|B1|The -emment is said like -amment. It can sound impatient.|Évidemment, il a oublié son parapluie.|Of course, he forgot his umbrella.
absolument|absolutely|D|B1|Alone = yes, definitely. Pas absolument is weaker than absolument pas.|Il faut absolument voir ce film.|You absolutely must see this film.
tout à fait|quite, completely|D|B1|Alone, a warm way to agree. Pas tout à fait = not quite.|Vous avez tout à fait raison.|You are quite right.
complètement|completely|D|A2|The feminine complète gives the accent.|J'ai complètement oublié ton message.|I completely forgot your message.
moi non plus|me neither, nor do I|N|A2|The negative of moi aussi. It works with every person: lui non plus, nous non plus.|Je n'aime pas le froid. — Moi non plus.|I don't like the cold. — Nor do I.
pas du tout|not at all|N|A2|Alone, or around the verb: je ne suis pas du tout fatigué.|Ça ne me dérange pas du tout.|It doesn't bother me at all.
ne… rien|nothing, not anything|N|A1|Between auxiliary and participle. Rien de + adjective: rien de grave. Strictly a pronoun.|Je n'ai rien entendu.|I didn't hear anything.
ne… guère|hardly|N|C1|Literary or careful French, like pas in position.|Il n'a guère changé.|He has hardly changed.
autant|as much, so much|D|B1|With verbs and with de + noun; aussi goes with adjectives.|Je n'ai jamais autant ri.|I've never laughed so much.
de plus en plus|more and more|D|B1|Before an adjective or after a verb. The opposite is de moins en moins.|Il fait de plus en plus froid.|It's getting colder and colder.
davantage|more|D|B2|A more formal plus, used after verbs. Davantage de + noun.|Il faudrait en parler davantage.|We ought to talk about it more.
à peine|hardly, barely|D|B2|À peine… que = no sooner… than, with inversion in writing.|On entend à peine la radio.|You can barely hear the radio.
entièrement|entirely|D|B1|The feminine entière explains the accent.|La maison est entièrement rénovée.|The house has been entirely renovated.
particulièrement|particularly|O|B1|Before an adjective or after a verb.|L'hiver a été particulièrement doux.|Winter was particularly mild.
notamment|in particular, notably|O|B2|Introduces examples; it never opens a list on its own.|Il a vécu à l'étranger, notamment au Maroc.|He has lived abroad, notably in Morocco.
justement|precisely; as it happens|O|B1|In conversation, it picks up what was just said.|Justement, je voulais t'en parler.|As it happens, I wanted to talk to you about it.
quand même|all the same; still|O|B1|In speech, also mild protest: tu exagères, quand même !|Il pleuvait, mais on est sortis quand même.|It was raining, but we went out all the same.
en fait|in fact, actually|O|B1|Corrects or explains. The t is often heard.|En fait, je ne suis jamais venu ici.|Actually, I've never been here.
franchement|frankly, honestly|M|B1|Opens an opinion in speech.|Franchement, je préfère l'ancien logo.|Honestly, I prefer the old logo.
sérieusement|seriously|M|B1|Alone with a question mark, it shows disbelief.|Il pense sérieusement à déménager.|He's seriously thinking of moving.
gentiment|kindly, nicely|M|B1|Irregular: gentil loses its l.|Elle m'a gentiment prêté son vélo.|She kindly lent me her bike.
prudemment|carefully, cautiously|M|B1|From prudent; -emment said like -amment.|Roulez prudemment, il y a du verglas.|Drive carefully, there's black ice.
soigneusement|carefully, with care|M|B2|Care for detail; prudemment is care about danger.|Elle a soigneusement plié la lettre.|She carefully folded the letter.
fort|loudly; hard|M|A2|An adjective used as an adverb, so no agreement: elles parlent fort.|Ne crie pas si fort !|Don't shout so loud!
cher|a lot (of money)|M|A2|With coûter, payer, valoir: no agreement.|Ces billets coûtent cher.|These tickets are expensive.
exprès|on purpose|M|B1|The s is silent. Faire exprès de + infinitive.|Pardon, je ne l'ai pas fait exprès.|Sorry, I didn't do it on purpose.
par cœur|by heart|M|A2|With apprendre, savoir, connaître.|Je connais ton numéro par cœur.|I know your number by heart.
à pied|on foot|M|A1|With à, like à vélo; vehicles you get into take en.|Je rentre à pied.|I'm walking home.
par hasard|by chance|M|B1|In a question, it softens: tu n'aurais pas un stylo, par hasard ?|Je l'ai rencontré par hasard.|I met him by chance.
d'ailleurs|besides, by the way|O|B1|Adds a remark that supports what you've said.|Je ne le connais pas. D'ailleurs, personne ne le connaît.|I don't know him. Besides, nobody does.
au moins|at least|D|A2|A minimum. Du moins corrects what you've just said.|Il faut au moins une heure.|It takes at least an hour.
finalement|in the end|T|B1|After a change of plan. For the last point in a list, enfin.|Finalement, on est restés à la maison.|In the end, we stayed at home.
de nouveau|again|F|B1|The same thing once more. À nouveau is close, sometimes with a fresh approach.|Il est de nouveau malade.|He's ill again.
petit à petit|little by little|M|B1|Never changes. Peu à peu means the same.|Petit à petit, elle a repris confiance.|Little by little, she regained her confidence.
tant mieux|so much the better|E|B1|A reaction on its own. Tant mieux pour toi = good for you.|Il va mieux ? Tant mieux !|He's better? I'm glad!
tant pis|too bad, never mind|E|A2|Gentle if you say it of yourself, harsh with pour toi.|Il n'y a plus de pain ? Tant pis.|There's no bread left? Never mind.
bon marché|cheap, inexpensive|E|A2|Never changes; the comparative is meilleur marché. In speech, pas cher is more common.|Ce tissu est de bonne qualité et bon marché.|This fabric is good quality and cheap.
à la fois|at the same time, both|M|B1|Joins two qualities: à la fois drôle et triste.|Une seule personne à la fois, s'il vous plaît.|One person at a time, please.
sans cesse|constantly|F|B2|A little literary; in speech, tout le temps.|Le téléphone sonne sans cesse.|The phone never stops ringing.
désormais|from now on|T|B2|Marks a new situation that will last. More written than maintenant.|Désormais, la réservation est obligatoire.|From now on, booking is compulsory.
aussitôt|immediately|T|B2|One word. Aussitôt que = as soon as.|Elle a compris aussitôt.|She understood immediately.
auparavant|beforehand, previously|T|B2|A formal avant. It never takes a noun after it.|Deux ans auparavant, il vivait à Tours.|Two years earlier, he was living in Tours.
éventuellement|possibly, if need be|U|B2|A false friend: «eventually» is finalement or tôt ou tard.|Je peux éventuellement te prêter ma voiture.|I could possibly lend you my car.
apparemment|apparently|U|B1|Opens the sentence or follows the verb.|Apparemment, le concert est annulé.|Apparently, the concert is cancelled.
effectivement|indeed, that's right|A|B1|Confirms what someone said. It doesn't mean «effectively».|Effectivement, la porte était ouverte.|Indeed, the door was open.
en effet|indeed; as a matter of fact|A|B1|Confirms or gives a reason. En fait corrects; en effet confirms.|Vous êtes le nouveau ? — En effet.|You're the new one? — I am indeed.
quasiment|practically, almost|D|B2|A little more spoken than presque.|La salle était quasiment vide.|The room was practically empty.
volontiers|gladly, with pleasure|A|B1|A warm yes to an offer.|Un café ? — Volontiers !|A coffee? — I'd love one!
à l'envers|upside down, inside out, backwards|M|B1|The opposite is à l'endroit.|Tu as mis ton pull à l'envers.|You've put your jumper on inside out.
dorénavant|from now on, henceforth|T|C1|Formal, for rules and decisions.|Dorénavant, les demandes se feront en ligne.|Henceforth, applications will be made online.
"""
D = {"guide": GUIDE, "items": []}
for l in L.strip().splitlines():
    p = l.split("|"); assert len(p) in (7, 8), l
    it = dict(w=p[0], en=p[1], type=T[p[2]], lvl=p[3], use=p[4], ex=p[5], exEn=p[6])
    if len(p) == 8: it["latam"] = p[7]
    D["items"].append(it)
