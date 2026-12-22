"""Grammar hub: conjunctions. One line per item: word | English | level | use (with the mood and why) | example | its English [| Québec note]; «## » opens a type."""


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
    "what": "A conjunction joins two words or two clauses. Coordinating ones (et, mais, ou) link equals; subordinating ones (que, quand, bien que) hang one clause on another. In French, the subordinating kind also decides the mood of the verb that follows: indicative for what is presented as a fact, subjunctive for what is wished, feared, doubted or merely imagined.",
    "rules": [
        dict(t="The small linking words", d="«Mais, ou, et, donc, or, ni, car» join two elements of the same rank: two nouns, two verbs, two full clauses. Because neither side depends on the other, they never change the mood of the verb. French children learn them with the question «Mais où est donc Ornicar ?», which strings the sounds together. («Où» is there for the sound only.)", ex="Il pleut, mais nous sortons.", exEn="It's raining, but we're going out."),
        dict(t="que can never be dropped", d="English can say 'I think he's right'. French must keep the link: «je pense qu'il a raison». The reason is practical: French verbs depend on their conjunction for the mood, so the word that announces the second clause has to be heard. The same goes for every longer conjunction ending in «que».", ex="Je crois que tu as raison.", exEn="I think you're right."),
        dict(t="Fact or idea: choosing the mood", d="Ask what the conjunction does with the event. If it places it in reality (because, since, while), use the indicative. If it only holds it in the mind as a goal, a fear, a condition or something not yet reached, use the subjunctive. The mood is not decoration: it tells the listener how real the event is.", ex="Je parle fort parce qu'il est sourd ; je parle fort pour qu'il entende.", exEn="I speak loudly because he's deaf; I speak loudly so that he can hear."),
        dict(t="avant que and après que", d="«Avant que» takes the subjunctive, because at that moment the event hasn't happened yet. «Après que» takes the indicative, because it is already done. Many French speakers use the subjunctive after «après que» in conversation, by imitation of «avant que», but the indicative is still what careful writing and exam markers expect.", ex="Rentrons avant qu'il pleuve. Il est parti après que tu as appelé.", exEn="Let's go home before it rains. He left after you called."),
        dict(t="bien que states a fact, yet takes the subjunctive", d="«Bien que» and «quoique» introduce something true, so the indicative would seem logical. French uses the subjunctive because the fact is pushed into the background: it is granted, then declared to make no difference. «Même si» does the same job with the indicative, which is why speakers find it easier in conversation.", ex="Bien qu'il soit tard, elle travaille encore.", exEn="Although it's late, she's still working."),
        dict(t="No future or conditional after si", d="After «si» meaning 'if', use the present, the imperfect or the pluperfect, never the future or the conditional. The word itself already says that the event is imagined, so the verb doesn't repeat it; the other clause carries the future or the conditional. This doesn't apply to «si» meaning 'whether'.", ex="Si j'avais le temps, je viendrais.", exEn="If I had time, I would come."),
        dict(t="After quand, the future stays future", d="English says 'when you arrive' for a future event. French is more literal: if the event is still to come, the verb is in the future, «quand tu arriveras». The same is true of «dès que», «aussitôt que», «lorsque» and «tant que». Each verb simply shows its own real time.", ex="Appelle-moi quand tu arriveras.", exEn="Call me when you arrive."),
        dict(t="Same subject: use the infinitive", d="When both verbs have the same subject, French usually drops «que» and its subjunctive and uses a preposition with the infinitive: «avant de partir», «pour comprendre», «sans parler». Repeating a subject the listener already knows would be heavy. «Bien que», «quoique», «pourvu que» and «jusqu'à ce que» have no such short form and keep their clause.", ex="Je mange avant de partir. Je mange avant que tu partes.", exEn="I eat before I leave. I eat before you leave."),
        dict(t="The ne that denies nothing", d="After «avant que», «à moins que» and «de peur que», careful French may add a «ne» with no negative meaning: «avant qu'il ne parte» means 'before he leaves'. It is a trace of the negative idea hidden in the conjunction (he hasn't left yet). It is optional, and a mark of a formal style.", ex="Partons avant qu'il ne soit trop tard.", exEn="Let's leave before it's too late."),
        dict(t="Don't repeat the conjunction: use que", d="When two clauses depend on the same conjunction, French replaces the second one with a simple «que»: «quand il pleut et que je suis fatigué». The mood stays the one the first conjunction asked for. After «si», though, careful French puts the subjunctive after this «que», because the condition is only imagined.", ex="Comme il est tard et que tu es fatigué, rentrons.", exEn="As it's late and you're tired, let's go home."),
    ],
    "mistakes": [
        dict(wrong="Je pense il est malade.", right="Je pense qu'il est malade.", why="«Que» can't be left out in French."),
        dict(wrong="Si j'aurais le temps, je viendrais.", right="Si j'avais le temps, je viendrais.", why="No conditional straight after «si» meaning 'if'."),
        dict(wrong="Quand j'arrive demain, je t'appellerai.", right="Quand j'arriverai demain, je t'appellerai.", why="For a future event, the verb after «quand» is in the future too."),
        dict(wrong="Bien qu'il est riche, il est triste.", right="Bien qu'il soit riche, il est triste.", why="«Bien que» takes the subjunctive."),
        dict(wrong="Je t'explique pour que tu comprends.", right="Je t'explique pour que tu comprennes.", why="A goal isn't a fact yet, so «pour que» takes the subjunctive."),
        dict(wrong="Malgré il pleut, on sort.", right="Même s'il pleut, on sort.", why="«Malgré» goes before a noun; before a clause use «même si» or «bien que»."),
        dict(wrong="Elle lit pendant son frère dort.", right="Elle lit pendant que son frère dort.", why="Before a clause, «pendant» needs «que»."),
        dict(wrong="Il est plus grand de moi.", right="Il est plus grand que moi.", why="A comparison is completed by «que», not «de»."),
    ],
}

ITEMS = _items("""
## coordinating
et|and|A1|Links equals, so it has no effect on the mood. The t is never pronounced, and there is never a liaison after it.|J'ai acheté du pain et des fraises.|I bought bread and strawberries.
mais|but|A1|Corrects or limits what comes before. No effect on the mood: the verb is usually in the indicative. A comma usually goes before it.|C'est petit, mais c'est calme.|It's small, but it's quiet.
ou|or|A1|A choice. No effect on the mood. No accent: où with an accent means 'where'.|Tu veux du thé ou du café ?|Do you want tea or coffee?
donc|so, therefore|A2|A logical result, so a fact: indicative. It can also sit after the verb: il est donc parti.|Je suis en retard, donc je prends un taxi.|I'm late, so I'm taking a taxi.
car|because, for|B1|Explains what has just been said. Indicative, because it gives a fact. It never opens a sentence or answers pourquoi.|Prends un pull, car il fait froid le soir.|Take a jumper, for it's cold in the evening.
ni|nor, neither|B1|Joins two negatives, with ne before the verb. No effect on the mood.|Il ne boit pas de vin ni de bière.|He doesn't drink wine or beer.
or|now, and yet|B2|Brings in a new fact that changes the argument: indicative. Written style. It has nothing to do with English 'or'.|Il dit qu'il était chez lui ; or la maison était vide.|He says he was at home; yet the house was empty.
ou bien|or else|A2|A stronger ou, often to offer a second idea. No effect on the mood.|On regarde un film, ou bien tu préfères sortir ?|Shall we watch a film, or would you rather go out?
## paired
et ... et|both ... and|B1|Repeating et insists on both parts. No effect on the mood.|Elle parle et l'arabe et le français.|She speaks both Arabic and French.
ou ... ou|either ... or|B1|One or the other, not both. No effect on the mood.|Ou tu viens, ou tu restes, mais décide-toi !|Either you come or you stay, but make up your mind!
ni ... ni|neither ... nor|B1|Needs ne before the verb but no pas. Articles du, de la, des disappear: ni sucre ni lait.|Je n'aime ni le froid ni la pluie.|I like neither the cold nor the rain.
soit ... soit|either ... or|B1|A tidy way to give two options. Between nouns or clauses in the indicative.|On part soit samedi, soit dimanche.|We're leaving either Saturday or Sunday.
non seulement ... mais aussi|not only ... but also|B2|Both facts are real, so the indicative follows. Valued in essays; the two halves should have the same structure.|Ce vélo est non seulement léger, mais aussi solide.|This bike is not only light but also sturdy.
plus ... plus|the more ... the more|B1|Each half has its own verb in the indicative, since it describes a regular fact. No article, unlike English 'the more'.|Plus je lis, plus je comprends.|The more I read, the more I understand.
soit que ... soit que|whether ... or|C1|Two possible explanations, neither confirmed, so the subjunctive.|Il n'a pas répondu, soit qu'il dorme, soit qu'il soit fâché.|He hasn't answered: either he's asleep or he's angry.
que ... ou non|whether ... or not|B2|Takes the subjunctive, because the question is left open.|Que tu viennes ou non, je réserve une table.|Whether you come or not, I'm booking a table.
tantôt ... tantôt|now ... now, sometimes ... sometimes|B2|Two real states take turns: indicative.|Tantôt il rit, tantôt il pleure.|One moment he's laughing, the next he's crying.|On its own in Québec, tantôt means 'a little while ago' or 'later today': à tantôt !
## introducing a clause
que|that|A1|The mood depends on the verb before it: indicative after penser, savoir and dire (a fact or opinion), subjunctive after vouloir and craindre (a wish, a fear).|Je sais que tu es occupé.|I know that you're busy.
si (indirect question)|if, whether|B1|Reports a yes/no question. Indicative or conditional, and here the future is allowed, because it isn't a condition.|Je me demande s'il viendra.|I wonder whether he'll come.
ce que|what|B1|Turns qu'est-ce que into an indirect question. Indicative, because it points to something definite.|Dis-moi ce que tu veux manger.|Tell me what you want to eat.
le fait que|the fact that|B2|Both moods are found: the subjunctive when you comment on the fact, the indicative when you simply state it.|Le fait qu'il soit jeune ne change rien.|The fact that he's young changes nothing.
de ce que|at the fact that|C1|After verbs built with de, such as se plaindre. Indicative, because the cause is real.|Elle se plaint de ce que personne ne l'écoute.|She complains that nobody listens to her.
## time
quand|when|A1|Indicative, because the moment is real or expected. For a coming event use the future: quand tu arriveras.|Quand il fait beau, on mange dehors.|When the weather's nice, we eat outside.
lorsque|when|B1|The same as quand, but more written, and never used in questions. Indicative.|Lorsque le train est parti, elle a pleuré.|When the train left, she cried.
pendant que|while|A2|Two real actions at once: indicative.|Mets la table pendant que je cuisine.|Set the table while I cook.
dès que|as soon as|B1|Indicative, and the future for a coming event, because you count on it happening.|Je t'écris dès que je saurai.|I'll write to you as soon as I know.
aussitôt que|as soon as|B1|Like dès que, slightly more formal. Indicative.|Aussitôt qu'il est rentré, il s'est couché.|As soon as he got home, he went to bed.
depuis que|since (time)|B1|Indicative, because the situation is a fact. Use the present if it still goes on.|Depuis qu'elle court, elle dort mieux.|Since she took up running, she's been sleeping better.
après que|after|B1|Indicative, because the event is done. You will hear the subjunctive in speech, but avoid it in an exam.|Il est arrivé après que nous avons mangé.|He arrived after we had eaten.
avant que|before|B1|Subjunctive, because the event hasn't happened yet. A formal ne may appear: avant qu'il ne parte.|Range ta chambre avant qu'ils arrivent.|Tidy your room before they arrive.
jusqu'à ce que|until|B1|Subjunctive, because the end point is still awaited. Don't say jusqu'à que.|Reste ici jusqu'à ce que je revienne.|Stay here until I come back.
en attendant que|while waiting for, until|B2|Subjunctive: the event is awaited, not yet real.|Lis un peu en attendant que le repas soit prêt.|Read for a bit until the meal is ready.
tant que|as long as|B1|Indicative, because it measures a real length of time. With a negative it means 'until'.|Tant qu'il pleut, on reste à l'intérieur.|As long as it's raining, we're staying inside.
chaque fois que|every time|A2|A repeated fact, so the indicative.|Chaque fois que je la vois, elle me fait rire.|Every time I see her, she makes me laugh.
au moment où|just when|B1|Built with où, never quand. Indicative, because the moment is real.|Le téléphone a sonné au moment où je sortais.|The phone rang just as I was going out.
à mesure que|as (gradually)|B2|Two changes go hand in hand: indicative. Au fur et à mesure que is a longer form.|À mesure que la nuit tombe, le froid augmente.|As night falls, it gets colder.
une fois que|once|B1|Indicative. For a coming event, the future perfect shows it will be finished first.|Une fois que tu auras fini, appelle-moi.|Once you've finished, call me.
maintenant que|now that|A2|A present fact, so the indicative.|Maintenant que tu es là, on peut commencer.|Now that you're here, we can start.
à peine ... que|hardly ... when|B2|Indicative, because both events happened. When à peine opens the sentence, formal French inverts the subject.|J'étais à peine assis que le film commençait.|I had hardly sat down when the film started.
## cause
parce que|because|A1|Gives a real cause, so the indicative. It is the normal answer to pourquoi.|Je reste au lit parce que je suis malade.|I'm staying in bed because I'm ill.
comme|as, since|A2|For a cause, it goes at the start of the sentence. Indicative, because the cause is real.|Comme il pleut, je prends le bus.|As it's raining, I'm taking the bus.
puisque|since|B1|The listener already knows the reason. Indicative, as it is taken for granted.|Puisque tu insistes, je viens.|Since you insist, I'll come.
étant donné que|given that|B2|An established fact opens the argument: indicative. Good in essays and formal letters.|Étant donné que le prix a doublé, nous avons renoncé.|Given that the price has doubled, we gave up the idea.
vu que|seeing that|B1|Like étant donné que, but conversational. Indicative.|Vu qu'il est tard, on commande une pizza ?|Seeing that it's late, shall we order a pizza?
du fait que|because of the fact that|B2|A real cause: indicative. Formal.|Il est avantagé du fait qu'il parle trois langues.|He has an advantage because he speaks three languages.
d'autant plus que|all the more so because|B2|Adds a stronger reason. Indicative, because that reason is a fact.|Je suis content, d'autant plus que c'était difficile.|I'm pleased, all the more so because it was hard.
sous prétexte que|on the pretext that|B2|You report a reason you don't believe. Still the indicative, since that is what the person claimed.|Il est parti sous prétexte qu'il avait mal à la tête.|He left on the pretext that he had a headache.
non que|not that|C1|Rejects a cause, so the subjunctive: it isn't the real reason. Ce n'est pas que is the spoken form.|Je refuse, non que l'idée soit mauvaise, mais elle vient trop tard.|I refuse, not that the idea is bad, but it comes too late.
## purpose
pour que|so that|B1|Subjunctive, because a goal isn't a fact yet. With the same subject, use pour + infinitive.|Je parle lentement pour que tu me comprennes.|I speak slowly so that you understand me.
afin que|so that|B2|The formal pour que, with the subjunctive for the same reason.|Fermez la porte afin que le chien ne sorte pas.|Close the door so that the dog doesn't get out.
de peur que|for fear that|B2|Subjunctive, because the event is feared, not real. An optional ne may follow.|Elle parle bas de peur que le bébé ne se réveille.|She's speaking quietly for fear the baby might wake up.
de crainte que|for fear that|C1|Like de peur que, in a more literary tone. Subjunctive, often with ne.|Il se tut, de crainte qu'on ne le reconnût à sa voix.|He fell silent, for fear of being recognised by his voice.
## consequence
si bien que|so much so that, with the result that|B2|The result really happened: indicative.|Il a neigé toute la nuit, si bien que l'école est fermée.|It snowed all night, with the result that the school is closed.
de sorte que|so that|B2|Indicative for a real result, subjunctive for an aim. The mood alone tells them apart.|Elle a crié, de sorte que tout le monde s'est retourné.|She shouted, so that everyone turned round.
de façon que|in such a way that|B2|Like de sorte que: subjunctive when it is an aim, its most frequent use.|Place la lampe de façon qu'elle éclaire la page.|Put the lamp so that it lights the page.
tellement ... que|so ... that|B1|Tellement goes before an adjective or, with de, before a noun. Real result: indicative.|Il était tellement fatigué qu'il s'est endormi à table.|He was so tired that he fell asleep at the table.
si ... que|so ... that|B1|Si goes with an adjective or an adverb. Indicative for a real result.|La soupe est si chaude que je ne peux pas la manger.|The soup is so hot that I can't eat it.
tant ... que|so much ... that|B2|Goes with a verb, or with de and a noun. Indicative, because the result is a fact.|Elle a tant marché qu'elle a mal aux pieds.|She walked so much that her feet hurt.
trop ... pour que|too ... for|B2|Subjunctive, because the event is presented as not possible.|Il est trop tard pour que nous l'appelions.|It's too late for us to call him.
assez ... pour que|enough ... for|B2|Subjunctive: the event is only possible. With the same subject, assez ... pour + infinitive.|Il fait assez chaud pour que les enfants se baignent.|It's warm enough for the children to swim.
au point que|to the point that|B2|An extreme but real result: indicative.|Il ronfle au point que les voisins se plaignent.|He snores so much that the neighbours complain.
## condition
si|if|A2|Never a future or conditional straight after it: present, imperfect or pluperfect. It becomes s' before il and ils only.|Si tu as faim, il y a de la soupe.|If you're hungry, there's some soup.
sauf si|unless|B1|Works like si, so the indicative. The easy way round à moins que.|On mange dehors, sauf s'il pleut.|We're eating outside, unless it rains.
même si|even if, even though|A2|Contains si, so the indicative, even when the thing is only possible.|Je viendrai, même si je suis fatigué.|I'll come, even if I'm tired.
à condition que|on condition that|B1|Subjunctive, because the condition isn't met yet.|Tu peux sortir à condition que tu rentres tôt.|You can go out on condition that you come home early.
pourvu que|provided that|B2|Subjunctive, because it is only hoped for. Alone, it makes a wish: Pourvu qu'il fasse beau !|Tout me va, pourvu que ce soit simple.|Anything suits me, provided it's simple.
à moins que|unless|B2|Subjunctive, because the event is a mere possibility. A formal ne often follows.|On part à huit heures, à moins qu'il n'y ait un problème.|We leave at eight unless there's a problem.
au cas où|in case|B1|Takes the conditional, because it imagines a possibility. Note où, not que.|Prends un parapluie au cas où il pleuvrait.|Take an umbrella in case it rains.
en admettant que|assuming that|C1|Subjunctive, because you accept the idea only for the sake of argument.|En admettant qu'il dise vrai, que faire ?|Assuming he's telling the truth, what should we do?
à supposer que|supposing that|C1|Subjunctive, for a pure supposition. Useful in a debate.|À supposer que le train soit à l'heure, nous arriverons à midi.|Supposing the train is on time, we'll arrive at noon.
pour peu que|if only, as long as|C1|Subjunctive. It means that very little is needed for the result.|Pour peu qu'on l'écoute, il devient charmant.|You only have to listen to him and he becomes charming.
selon que|depending on whether|B2|Two real cases, usually with ou: indicative.|Le prix change selon que vous partez en mai ou en août.|The price changes depending on whether you leave in May or August.
## concession & contrast
bien que|although|B1|Subjunctive: the fact is granted but pushed into the background. Même si is easier in speech.|Bien qu'il ait neigé, la route est ouverte.|Although it has snowed, the road is open.
quoique|although|B2|Same meaning and same subjunctive as bien que, a little more literary. Quoi que in two words means 'whatever'.|Quoiqu'elle soit timide, elle a pris la parole.|Although she's shy, she spoke up.
alors que|whereas, while|B1|Sets two facts against each other: indicative.|Il est déjà parti, alors que je l'attendais !|He's already left, when I was waiting for him!
tandis que|whereas, while|B2|A neat contrast between two facts: indicative. The s is usually silent.|Paul adore la ville, tandis que son frère préfère la campagne.|Paul loves the city, whereas his brother prefers the country.
sans que|without|B2|Subjunctive, because the event doesn't happen or goes unnoticed. With the same subject, sans + infinitive.|Elle est sortie sans que je l'entende.|She went out without my hearing her.
quoi que|whatever|B2|Subjunctive, because the thing is left undefined. Two words, unlike quoique.|Quoi que tu fasses, sois prudent.|Whatever you do, be careful.
où que|wherever|B2|Subjunctive, because no place is specified.|Où que tu ailles, écris-moi.|Wherever you go, write to me.
quel que|whatever|C1|Before être in the subjunctive, because the thing is undefined. Quel agrees: quelle que soit la raison.|Quel que soit le résultat, je suis fière de toi.|Whatever the result, I'm proud of you.
encore que|although, even so|C1|Adds a doubt to what you have just said. Subjunctive, as after bien que.|C'est une bonne idée, encore qu'elle coûte cher.|It's a good idea, although it's expensive.
quand bien même|even if|C1|Followed by the conditional, because it imagines the extreme case.|Quand bien même il s'excuserait, je ne reviendrais pas.|Even if he apologised, I wouldn't come back.
si ... que (concession)|however|C2|Subjunctive, because the degree is left open: 'however much'. Literary. Not the same as si ... que with a result.|Si riche qu'il soit, il compte chaque centime.|However rich he may be, he counts every cent.
## comparison & manner
que (comparison)|than, as|A1|Completes plus, moins, aussi: plus grand que moi. A clause after it is in the indicative, as it is a fact.|Lina est plus rapide que moi.|Lina is faster than me.
comme (comparison)|like, as|A1|Before a noun or a clause in the indicative. For a job or role, there is no article: comme serveur.|Fais comme tu veux.|Do as you like.
comme si|as if|B1|Imperfect or pluperfect, because the comparison is unreal. Never the conditional.|Il me parle comme si j'avais dix ans.|He talks to me as if I were ten.
ainsi que|as well as; as|B2|Adds an element, or means 'just as' with the indicative.|Il a invité ses parents ainsi que ses voisins.|He invited his parents as well as his neighbours.
de même que|just as|B2|Compares two facts: indicative. Written style.|De même que le corps, l'esprit a besoin de repos.|Just like the body, the mind needs rest.
autant que|as much as|B1|A comparison of quantity, with the indicative.|Je travaille autant que toi.|I work as much as you do.
plutôt que|rather than|B1|Before a noun, or before de + infinitive: plutôt que de crier.|Prenons le train plutôt que la voiture.|Let's take the train rather than the car.
d'après ce que|from what|B1|Gives your source. Indicative, because you report what is known.|D'après ce que je vois, tout va bien.|From what I can see, everything's fine.
""")

D = {"guide": GUIDE, "items": ITEMS}
