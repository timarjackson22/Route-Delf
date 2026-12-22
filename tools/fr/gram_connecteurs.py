"""Grammar hub: connectors. One line per item: word | English | level | use (place, register, exam value) | example | its English [| Québec note]; «## » opens a type."""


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
    "what": "Connectors are the signposts of a text: they tell the reader that a reason, an objection, an example or a conclusion is coming. They don't change the grammar of the sentence much, but they show how your ideas hold together, which is exactly what DELF and DALF examiners look for in an essay. Learn a few well, with their place and their register.",
    "rules": [
        dict(t="A connector is not a conjunction", d="«Mais» and «parce que» join two clauses inside one sentence. «Cependant», «donc» or «en effet» are mostly adverbs: they comment on the link but don't build it. That is why two full clauses with «cependant» need a full stop or a semicolon between them, whereas a comma is enough before «mais».", ex="Il est tard ; cependant, je reste.", exEn="It's late; however, I'm staying."),
        dict(t="Where to put it: first place", d="At the head of the sentence, a connector warns the reader before the idea arrives, so it is the clearest place and the safest in an exam. A comma usually follows, because the word stands outside the sentence and the voice pauses there: «En revanche, le prix est élevé.» After «donc», «or» or «puis», the comma is often left out.", ex="Par conséquent, la réunion est annulée.", exEn="Consequently, the meeting is cancelled."),
        dict(t="Or after the verb", d="Many connectors can slip in after the conjugated verb: «il faut toutefois attendre», «elle a donc refusé». French likes this place in careful writing, because the sentence then opens on its real subject and the link comes across more quietly. With a compound tense, short words go between the auxiliary and the participle.", ex="Elle a donc refusé l'offre.", exEn="She therefore turned down the offer."),
        dict(t="Match the register", d="«Du coup», «en fait» and «bref» belong to conversation; «néanmoins» and «par conséquent» belong to writing. Mixing them sounds odd, because a connector sets the tone of the whole sentence. In a letter or an essay, swap «du coup» for «par conséquent», and «en plus» for «de plus». In a chat with friends, do the opposite.", ex="Du coup, on y va ? Par conséquent, nous partirons.", exEn="So, are we going? Consequently, we shall leave."),
        dict(t="What B1 and B2 expect", d="At B1, link your ideas with everyday words: «d'abord», «ensuite», «par contre», «donc», «par exemple». At B2, the essay defends a point of view, so you need words that argue: «en effet», «cependant», «par conséquent», «en revanche», «d'une part … d'autre part». The examiner checks that the link is accurate, not that the word is rare.", ex="D'une part, c'est utile ; d'autre part, c'est gratuit.", exEn="On the one hand, it's useful; on the other, it's free."),
        dict(t="What C1 and C2 expect", d="At C1 the links should be varied and often discreet: «certes … mais», «or», «dès lors», «en outre», «quant à». A strong text doesn't open every sentence with a signpost, because the order of ideas already guides the reader. At C2, a well-placed «encore faut-il que» or «tant s'en faut» shows control of nuance.", ex="Certes, l'idée est séduisante, mais elle coûte cher.", exEn="Admittedly, the idea is attractive, but it's expensive."),
        dict(t="en effet doesn't mean 'in fact'", d="«En effet» confirms or explains what you have just said: 'indeed', 'the reason being that'. «En fait» corrects it: 'actually'. They look alike because both speak of facts, but one supports and the other overturns. If you can replace the word with «car», you need «en effet»; if you can replace it with «mais en réalité», you need «en fait».", ex="Elle est absente ; en effet, elle est malade.", exEn="She's away; she is ill, in fact."),
        dict(t="Lists work in families", d="«D'une part» calls for «d'autre part», and «d'abord» prepares «ensuite» and «enfin». The reader hears the first word and waits for the others, so a list left open feels like a missing step. «Premièrement, deuxièmement» is clear but heavy, so keep it for speeches or for a real sequence of points.", ex="D'abord on lave les pommes, ensuite on les coupe, enfin on les cuit.", exEn="First you wash the apples, then you cut them, and finally you cook them."),
        dict(t="Concede first, then answer", d="A French essay likes to grant a point before arguing against it: «certes … mais», «il est vrai que … cependant». This habit comes from school, where pupils learn to weigh both sides before concluding. It makes you look fair, and it takes the objection out of your opponent's hands before they can use it.", ex="Il est vrai que le train est lent ; cependant, il pollue moins.", exEn="It's true that the train is slow; however, it pollutes less."),
        dict(t="Some connectors invert the subject", d="In careful writing, «ainsi», «aussi» (meaning 'therefore'), «peut-être» and «sans doute» can swap the verb and the pronoun when they open the sentence: «Aussi a-t-il refusé». Old French liked to keep the verb in second place, and these words have kept that habit. In speech, people avoid it by moving the word or adding «que».", ex="Sans doute a-t-elle oublié. Elle a sans doute oublié.", exEn="She has probably forgotten. (formal, then everyday)"),
    ],
    "mistakes": [
        dict(wrong="Il est fatigué, cependant il travaille.", right="Il est fatigué ; cependant, il travaille.", why="In careful writing, «cependant» needs a semicolon or a full stop before it; a comma is enough only with «mais»."),
        dict(wrong="Actuellement, je ne suis pas d'accord. (meaning 'actually')", right="En fait, je ne suis pas d'accord.", why="«Actuellement» means 'at the moment'."),
        dict(wrong="J'aime la ville. En effet, je préfère la campagne.", right="J'aime la ville. En fait, je préfère la campagne.", why="«En effet» confirms; to correct yourself, use «en fait»."),
        dict(wrong="Aussi, j'aime le sport. (meaning 'also')", right="J'aime aussi le sport.", why="At the start of a sentence, «aussi» means 'therefore'; for 'also' it follows the verb."),
        dict(wrong="Finalement, je voudrais vous remercier. (last point of a list)", right="Enfin, je voudrais vous remercier.", why="«Finalement» means 'in the end, after all that'; a list closes with «enfin»."),
        dict(wrong="À mon avis, je pense que c'est trop cher.", right="À mon avis, c'est trop cher.", why="«À mon avis» already says 'I think', so one of the two is enough."),
        dict(wrong="D'un côté, c'est cher ; sur l'autre main, c'est solide.", right="D'un côté, c'est cher ; de l'autre, c'est solide.", why="'On the other hand' can't be translated word for word."),
        dict(wrong="Du coup, je vous prie d'agréer… (formal letter)", right="Par conséquent, je vous prie…", why="«Du coup» is conversational and clashes with a formal letter."),
    ],
}

ITEMS = _items("""
## order & structure
d'abord|first|A1|Opens the sentence or follows the verb. Any register. It prepares ensuite and enfin.|D'abord, je prends une douche.|First, I have a shower.
ensuite|then, next|A1|First place or after the verb. Neutral, fine in an essay.|Ensuite, on ira chez ma tante.|Then we'll go to my aunt's.
puis|then|A1|Always between two actions or at the start, never after the verb. No comma needed. Neutral.|Il a bu son café, puis il est sorti.|He drank his coffee, then he went out.
après (connector)|afterwards, then|A1|The spoken way to go on with a story. In writing, prefer ensuite.|On mange, et après, on joue aux cartes.|We'll eat, and afterwards we'll play cards.
enfin|finally, lastly|A2|Opens the last point of a list. In speech it also corrects: 'well, I mean'.|Enfin, ajoutez un peu de sel.|Lastly, add a little salt.
premièrement|firstly|B1|At the start, with a comma. Clear but a bit heavy; it needs a deuxièmement.|Premièrement, le loyer est trop cher.|Firstly, the rent is too high.
tout d'abord|first of all|B1|Opens the first argument. Expected in a B1 or B2 essay or talk.|Tout d'abord, je voudrais présenter le sujet.|First of all, I'd like to introduce the subject.
en premier lieu|in the first place|B2|First place in the sentence. Formal, followed by en second lieu or en dernier lieu.|En premier lieu, parlons des transports.|In the first place, let's talk about transport.
d'une part ... d'autre part|on the one hand ... on the other hand|B2|Each half opens a clause. Two points that go in the same direction or complete each other. Expected at B2.|D'une part, il est honnête ; d'autre part, il travaille bien.|For one thing he's honest; for another, he works well.
d'un côté ... de l'autre|on one side ... on the other|B1|Weighs two opposing sides. Neutral, very useful in the B1 oral exam.|D'un côté, j'aime ce métier ; de l'autre, il me fatigue.|On the one hand I love this job; on the other, it tires me out.
par ailleurs|besides, moreover|B2|Opens a sentence with a different aspect of the question. Formal, valued at B2.|Par ailleurs, le quartier manque de médecins.|Besides, the area is short of doctors.
pour commencer|to begin with|A2|At the start. Neutral and natural in a talk.|Pour commencer, voici une photo de ma ville.|To begin with, here's a photo of my town.
dans un premier temps|initially, first|B2|Announces a stage; dans un second temps follows. The classic way to give the plan of a B2 or C1 talk.|Dans un premier temps, nous verrons les causes.|First, we'll look at the causes.
en dernier lieu|lastly|C1|Formal end of a list, at the start of the sentence.|En dernier lieu, il faut parler du budget.|Lastly, we must talk about the budget.
## adding
aussi|also, too|A1|After the verb in the middle of a sentence, or at the end. At the start it means 'therefore', so avoid it there.|Je parle aussi un peu russe.|I also speak a little Russian.
en plus|besides, on top of that|A2|First place or end of the clause. Conversational; in an essay, use de plus.|C'est bon, et en plus, c'est facile à faire.|It's good, and on top of that it's easy to make.
de plus|moreover|B1|Opens the sentence, with a comma. Neutral to formal, a safe choice in an essay.|De plus, l'entrée est gratuite.|Moreover, admission is free.
également|also, equally|B1|After the verb. The more formal aussi, good for avoiding repetition.|Nous vendons également des plantes.|We also sell plants.
en outre|furthermore|B2|First place or after the verb. Formal, expected at B2 and C1.|En outre, le projet créera des emplois.|Furthermore, the project will create jobs.
de surcroît|what is more|C1|First place or after an adjective. Formal, written.|Il est compétent et, de surcroît, modeste.|He is competent and, what is more, modest.
qui plus est|what is more|C1|A fixed phrase, slipped in between commas. Formal, stresses the second point.|Elle est arrivée tard et, qui plus est, sans prévenir.|She arrived late and, what is more, without warning.
d'ailleurs|besides, by the way|B1|Adds a remark that supports the idea. First place or after the verb; any register.|Ce café est fermé ; d'ailleurs, il est à vendre.|That café is closed; in fact, it's for sale.
voire|or even|B2|Between two words, the second one stronger. Written style; don't say voire même in an exam.|Il faudra des semaines, voire des mois.|It will take weeks, or even months.
sans compter que|not to mention that|B2|Opens a clause in the indicative that adds one more argument. Neutral.|C'est loin, sans compter que je n'ai pas de voiture.|It's far, not to mention that I don't have a car.
de même|likewise|B2|First place, with a comma. Adds a similar case. Neutral to formal.|Les bus sont gratuits ; de même, les musées n'ont plus de billets.|The buses are free; likewise, the museums no longer have tickets.
non plus|neither, not either|A2|Replaces aussi in a negative sentence, after the verb or the pronoun.|Moi non plus, je n'aime pas attendre.|I don't like waiting either.
## contrast
mais (connector)|but|A1|Between two clauses, after a comma. Any register. In an essay, vary it with cependant.|J'aime ce manteau, mais il est trop grand.|I like this coat, but it's too big.
par contre|on the other hand|A2|First place. Everyday and accepted; purists prefer en revanche in formal writing.|Je n'aime pas le thé ; par contre, j'adore le café.|I don't like tea; I love coffee, on the other hand.
en revanche|on the other hand, by contrast|B2|First place or after the verb. The formal par contre, expected in a B2 essay.|L'hôtel est simple ; en revanche, la vue est superbe.|The hotel is basic; the view, by contrast, is superb.
pourtant|yet, and yet|B1|First place or after the verb. Stresses a surprise: the opposite was expected.|Il a perdu, et pourtant, il a bien joué.|He lost, and yet he played well.
cependant|however|B1|First place, after a full stop or semicolon, or after the verb. Formal enough for any essay.|Le film est long ; cependant, on ne s'ennuie pas.|The film is long; however, it's never boring.
toutefois|however, nevertheless|B2|First place or after the verb. Brings in a limit more than an objection. Expected at B2.|Vous pouvez entrer ; toutefois, les photos sont interdites.|You may go in; however, photos are not allowed.
néanmoins|nevertheless|B2|First place or after the verb. Formal and written.|Le risque est faible ; il existe néanmoins.|The risk is small; it exists nevertheless.
au contraire|on the contrary|B1|Rejects an idea and replaces it with the opposite. Often stands alone, between commas.|Tu me déranges ? Au contraire, entre !|You, bothering me? On the contrary, come in!
quand même|all the same, still|A2|After the verb. Very common in speech; in an essay, use malgré tout.|Il pleut, mais j'y vais quand même.|It's raining, but I'm going all the same.
malgré tout|in spite of everything|B1|First place or after the verb. Neutral, fine in writing.|Le chemin est dur ; malgré tout, elle avance.|The path is hard; in spite of everything, she keeps going.
tout de même|all the same|B1|After the verb. A slightly gentler quand même, also used to protest mildly.|C'est tout de même étonnant.|It's surprising all the same.
en même temps|at the same time|B1|First place. In speech it softens a contrast; keep the literal meaning in writing.|J'ai envie de partir ; en même temps, j'ai peur.|I want to leave; at the same time, I'm scared.
à l'inverse|conversely|B2|First place, with a comma. Presents the mirror image of a case. Formal.|Certains dorment peu ; à l'inverse, d'autres ont besoin de dix heures.|Some people sleep little; conversely, others need ten hours.
or (connector)|yet, now|B2|Always at the start. Adds the fact that upsets the reasoning, before the conclusion. A sign of a good B2 or C1 text.|On nous promettait le silence. Or la route est tout près.|We were promised quiet. Yet the road is very close.
pour autant|for all that|C1|After a negative verb, or at the start with a negative. Prevents a hasty conclusion. Valued at C1.|Il est riche ; il n'est pas heureux pour autant.|He is rich; that doesn't make him happy, for all that.
## concession
certes|admittedly, certainly|B2|First place or after the verb. Grants a point, then mais or cependant must follow. A star of the B2 and C1 essay.|Certes, c'est pratique, mais c'est fragile.|Admittedly it's handy, but it's fragile.
il est vrai que|it's true that|B1|Opens a clause in the indicative. A simpler certes, good from B1.|Il est vrai que la vie est chère ici, mais on y est bien.|It's true that life is expensive here, but it's a good place to be.
bien sûr|of course|A2|First place or after the verb. Can grant a point before mais, in any register.|Bien sûr, c'est difficile, mais on apprend vite.|Of course it's hard, but you learn fast.
sans doute|probably; admittedly|B2|After the verb, or first with inversion or que in careful style. It means 'probably', not 'without a doubt'.|Vous avez sans doute raison, mais j'hésite encore.|You're probably right, but I'm still hesitating.
j'admets que|I admit that|B2|Opens a clause, here in the indicative. Good in a B2 debate to give ground politely.|J'admets que le prix est élevé, mais la qualité est là.|I admit that the price is high, but the quality is there.
il n'en reste pas moins que|the fact remains that|C1|Opens the clause that wins the argument, in the indicative. Formal, valued at C1.|Il a présenté ses excuses ; il n'en reste pas moins que le mal est fait.|He has apologised; the fact remains that the harm is done.
encore faut-il que|but first, ... must|C2|Opens a condition that is often forgotten. Followed by the subjunctive. Formal.|Le vaccin existe ; encore faut-il qu'il soit distribué.|The vaccine exists; it still has to be distributed.
## cause & explanation
en effet|indeed, the reason being|B1|First place or after the verb. Explains or confirms what was just said. Expected from B1, essential at B2.|Le magasin est fermé ; en effet, c'est un jour férié.|The shop is closed: it's a public holiday.
c'est pour ça que|that's why|A2|Opens the result. Spoken; in writing, c'est pourquoi.|J'étais malade, c'est pour ça que je ne suis pas venu.|I was ill, that's why I didn't come.
c'est-à-dire|that is to say|B1|In the middle, before the explanation. In conversation it also buys time. Any register.|On part dans une semaine, c'est-à-dire le 12.|We're leaving in a week, that is, on the 12th.
en fait|in fact, actually|A2|First place or after the verb. Corrects or reveals. Mostly spoken; the final t is usually pronounced.|En fait, je n'ai pas encore commencé.|Actually, I haven't started yet.
en réalité|in reality|B1|First place or after the verb. Contrasts appearance with truth. Works in an essay.|Il semble calme ; en réalité, il est inquiet.|He seems calm; in reality, he's worried.
de fait|in point of fact|C1|First place. Confirms a claim with evidence. Formal.|On annonçait un hiver doux ; de fait, il n'a pas neigé.|A mild winter was forecast; and in fact it didn't snow.
c'est que|the thing is|B2|Opens an explanation, often after si: s'il se tait, c'est que ... Any register.|S'il ne répond pas, c'est qu'il dort.|If he isn't answering, it's because he's asleep.
## consequence
alors|so, then|A1|First place. The everyday result word, and a filler in speech. In an essay, prefer donc.|Il n'y a plus de bus, alors on marche.|There are no more buses, so we're walking.
donc (connector)|so, therefore|A2|Between two clauses or after the verb. Works everywhere, from chat to essay.|Le lundi, c'est fermé ; il faut donc revenir mardi.|It's closed on Mondays, so we have to come back on Tuesday.
du coup|so, as a result|B1|First place. Very common in conversation, too casual for a letter or an essay.|Mon vélo est cassé ; du coup, je viens à pied.|My bike's broken, so I'm coming on foot.|Québec speakers are more likely to say «ça fait que» or «fait que» in relaxed speech.
c'est pourquoi|that is why|B1|Opens the sentence or the clause that gives the result. Neutral to formal; expected from B1.|La route est étroite ; c'est pourquoi il faut ralentir.|The road is narrow; that is why you must slow down.
par conséquent|consequently|B2|First place or after the verb. Formal, a pillar of the B2 essay.|Les loyers montent ; par conséquent, les jeunes s'en vont.|Rents are rising; consequently, young people are leaving.
en conséquence|accordingly|B2|First place. Administrative tone, for letters and decisions.|Le compte est vide ; en conséquence, le paiement est refusé.|The account is empty; accordingly, the payment is refused.
ainsi|thus, in this way|B1|First place or after the verb. In formal style it can invert the subject. Good in an essay.|On partage la voiture ; on fait ainsi des économies.|We share the car; that way we save money.
aussi (consequence)|therefore|C1|Always at the start, usually with inversion. Literary and formal; a C1 trap for those who read 'also'.|Il craignait le froid ; aussi portait-il deux manteaux.|He feared the cold; he therefore wore two coats.
dès lors|from then on, therefore|C1|First place or after the verb. A result that follows at once. Formal, valued at C1.|La preuve est fausse ; dès lors, l'accusation ne tient plus.|The evidence is false; the charge therefore no longer stands.
d'où|hence|B2|Before a noun, with no verb. Compact and elegant in writing.|Il a neigé toute la nuit, d'où le retard des trains.|It snowed all night, hence the train delays.
résultat|the upshot is|B1|At the start, followed by a comma or colon. Lively, for speech and the press.|Il n'a pas dormi. Résultat, il est de mauvaise humeur.|He didn't sleep. The upshot: he's in a bad mood.
de ce fait|because of this, as a result|B2|First place or after the verb. Formal and neutral. Don't confuse it with de fait.|Le pont est fermé ; de ce fait, le trajet est plus long.|The bridge is closed; as a result, the journey is longer.
## example & detail
par exemple|for example|A1|After the element or at the start, between commas. Any register.|J'aime les fruits rouges, par exemple les cerises.|I like red fruit, cherries for example.
comme (example)|such as, like|A2|Right before the examples, no comma after it. Neutral.|Il cultive des légumes comme les carottes et les poireaux.|He grows vegetables such as carrots and leeks.
notamment|notably, in particular|B1|Before the example or after the verb. Neutral to formal; it lifts any essay.|Elle a beaucoup voyagé, notamment en Asie.|She has travelled a lot, notably in Asia.
surtout|especially, above all|A2|After the verb or before the element. Any register.|J'aime la musique, surtout le jazz.|I like music, especially jazz.
en particulier|in particular|B1|After or before the element. Neutral, a good partner for notamment.|Les enfants, en particulier, ont adoré.|The children, in particular, loved it.
tel que|such as|B2|Before examples; tel agrees with the noun: des villes telles que Lyon. Written.|Des plantes telles que la menthe poussent partout.|Plants such as mint grow everywhere.
à titre d'exemple|by way of example|C1|First place. Introduces one case in detail. Formal, handy in a DALF talk.|À titre d'exemple, citons le cas d'un petit village alpin.|By way of example, let us mention the case of a small Alpine village.
à savoir|namely|B2|Before the full list, after a comma. Formal.|Il reste deux jours, à savoir jeudi et vendredi.|Two days are left, namely Thursday and Friday.
en l'occurrence|in this case|C1|Between commas, after the element. Applies a general remark to the case at hand. Formal.|Le responsable, en l'occurrence le maire, a répondu.|The person in charge, in this case the mayor, replied.
## reformulation
autrement dit|in other words|B2|First place. Restates more clearly. Neutral, expected at B2.|Il réfléchit ; autrement dit, il refuse.|He's thinking about it; in other words, he's refusing.
en d'autres termes|in other words|B2|First place. The same as autrement dit, a little more formal.|En d'autres termes, il faut tout recommencer.|In other words, we have to start all over again.
bref|in short|B1|First place, with a comma. Cuts a long explanation. Conversational, so rare in an essay.|Bref, on a passé une bonne soirée.|In short, we had a good evening.
plus précisément|more precisely|B1|First place or before the detail. Neutral, useful for correcting yourself in the oral exam.|Il vient d'Afrique, plus précisément du Bénin.|He comes from Africa, more precisely from Benin.
ou plutôt|or rather|B1|Before the better word. Corrects yourself in any register.|C'est ma cousine, ou plutôt la cousine de ma mère.|She's my cousin, or rather my mother's cousin.
pour ainsi dire|so to speak|C1|After the word it softens, between commas or not. Careful speech and writing.|Il est pour ainsi dire de la famille.|He's one of the family, so to speak.
au fond|basically, deep down|B2|First place or after the verb. Goes to the heart of the matter. Neutral.|Au fond, vous dites la même chose.|Basically, you're saying the same thing.
## opinion
à mon avis|in my opinion|A2|First place or end. The safest opinion phrase. Don't add je pense que after it.|À mon avis, c'est trop tôt.|In my opinion, it's too early.
selon moi|in my view|B1|First place or after the idea, between commas. Neutral, fine in an essay.|Selon moi, la solution est ailleurs.|In my view, the solution lies elsewhere.
pour ma part|for my part|B2|First place. Sets your view beside other people's. A good B2 choice.|Pour ma part, je préfère attendre.|For my part, I prefer to wait.
d'après moi|if you ask me|A2|First place or end. A little more conversational than selon moi.|D'après moi, elle va gagner.|If you ask me, she's going to win.
personnellement|personally|B1|First place, with a comma. Good in the oral exam, less so in a formal essay.|Personnellement, je n'y crois pas.|Personally, I don't believe it.
à vrai dire|to tell the truth|B1|First place or between commas. Prepares an honest answer. Any register.|À vrai dire, je n'ai pas aimé le livre.|To tell the truth, I didn't like the book.
heureusement|fortunately|A2|First place, with a comma, or followed by que. A comment on the whole sentence.|Heureusement, personne n'est blessé.|Fortunately, nobody is hurt.
force est de constater que|one has to admit that|C1|Opens a clause in the indicative. Formal; an effective sentence opener at C1, once per text.|Force est de constater que rien n'a changé.|One has to admit that nothing has changed.
## emphasis
en tout cas|in any case|A2|First place or end. Leaves the doubt aside and keeps the essential. Neutral, mostly spoken.|En tout cas, merci pour ton aide.|In any case, thanks for your help.
de toute façon|anyway|B1|First place or end. Says that the rest makes no difference. Conversational.|De toute façon, il est trop tard.|Anyway, it's too late.
justement|precisely, as it happens|B1|First place or after the verb. Picks up what someone has just said. Very useful in a debate.|Tu cherches un studio ? Justement, le mien se libère.|You're looking for a studio? As it happens, mine is becoming free.
avant tout|above all|B1|First place or after the verb. Neutral, good in an essay.|Un bon guide est avant tout patient.|A good guide is above all patient.
d'autant plus|all the more|B2|After the verb, often with que. Adds weight to an argument. Expected at B2.|Le résultat est d'autant plus beau qu'il était inattendu.|The result is all the finer for being unexpected.
non sans raison|not without reason|C1|After the verb, between commas. Understatement, written style.|Elle se méfie, non sans raison, des promesses.|She is wary of promises, and not without reason.
à plus forte raison|all the more so|C1|Before the stronger case, often followed by si or quand. Formal.|Ce sentier est dangereux, à plus forte raison la nuit.|This path is dangerous, all the more so at night.
## topic
au fait|by the way|A2|First place. Brings in something you have just remembered. Spoken; the t is pronounced.|Au fait, tu as reçu mon message ?|By the way, did you get my message?
à propos (connector)|by the way, speaking of which|B1|First place. Links a new topic to the last one. Conversational.|À propos, comment va ta sœur ?|Speaking of which, how's your sister?
quant à (connector)|as for|B2|Opens the sentence with the new topic, before a comma. Neutral to formal, expected at B2.|Quant aux enfants, ils dorment déjà.|As for the children, they're already asleep.
en ce qui concerne|as far as ... is concerned|B1|First place, followed by a noun, then a comma. Neutral, a good essay tool.|En ce qui concerne le prix, rien n'est décidé.|As far as the price is concerned, nothing has been decided.
à ce sujet|on this subject|B1|First place or after the verb. Points back to what was just said. Good in emails.|Je vous écrirai à ce sujet la semaine prochaine.|I'll write to you about this next week.
du point de vue de|from the point of view of|B2|First place, followed by a noun. Limits the argument to one angle. Formal.|Du point de vue du climat, le train est préférable.|From the point of view of the climate, the train is preferable.
sur le plan (+ adjective)|in terms of, on a ... level|B2|First place, with an adjective: sur le plan social. Handy for organising an essay.|Sur le plan financier, la ville va mieux.|Financially, the town is doing better.
## summary & conclusion
finalement|in the end|A2|First place or after the verb. What happened after all; it doesn't close a list.|Finalement, on est restés à la maison.|In the end, we stayed at home.
pour finir|to finish|A2|First place. Simple and natural for ending a talk.|Pour finir, je vous montre une dernière photo.|To finish, I'll show you one last photo.
en conclusion|in conclusion|B1|First place, with a comma. Clear, perhaps a little school-like. Fine at B1.|En conclusion, ce voyage m'a changé.|In conclusion, this trip changed me.
pour conclure|to conclude|B1|First place. Natural in a talk or an essay from B1.|Pour conclure, je dirais que tout reste à faire.|To conclude, I would say that everything remains to be done.
en résumé|to sum up|B1|First place. Repeats the main points briefly, without adding a new one.|En résumé, il faut moins de voitures et plus d'arbres.|To sum up, we need fewer cars and more trees.
en somme|all in all|B2|First place or between commas. Draws the meaning out of what was said. Careful style.|En somme, chacun a raison à sa façon.|All in all, everyone is right in their own way.
en définitive|ultimately|C1|First place or after the verb. A final judgement after weighing both sides. Expected at C1.|En définitive, c'est au lecteur de juger.|Ultimately, it's for the reader to judge.
tout compte fait|all things considered|B2|First place or between commas. Announces a verdict, sometimes a change of mind.|Tout compte fait, je garde l'ancien modèle.|All things considered, I'm keeping the old model.
somme toute|all told, when all is said and done|C1|First place or between commas. A mild, measured verdict. Written.|C'est un défaut somme toute mineur.|It is, when all is said and done, a minor flaw.
""")

D = {"guide": GUIDE, "items": ITEMS}
