"""Route DELF · Grammar hub: interjections (CONTENT_BRIEFS.md, section 8). All sentences are our own.
One line per item: interjection | English | type | level | use | example | English of the example [| Québec note]."""
T = dict(G="greeting & goodbye", P="politeness", A="agreement", D="disagreement & doubt", S="surprise", J="joy & praise", F="frustration", X="pain, fear & disgust", E="encouragement", L="calling & warning", H="hesitation & filler", B="sound")
R = lambda t, d, ex, exEn: dict(t=t, d=d, ex=ex, exEn=exEn)
M = lambda wrong, right, why: dict(wrong=wrong, right=right, why=why)
GUIDE = {
 "what": "An interjection is a word or a short sound that stands on its own and shows what you feel or want: surprise, pain, joy, doubt, a call for attention. It never agrees and has no fixed place in the grammar of the sentence. A few well-chosen ones make your French sound alive at once, as long as they suit the person you are talking to.",
 "rules": [
  R("A sentence all by itself", "An interjection does the work of a whole sentence: Aïe ! says «that hurts». Because it is complete, it stands outside the sentence that follows and is cut off by punctuation. You can take it away and the grammar still holds, which makes it the easiest kind of word to add.", "Aïe ! Je me suis cogné le genou.", "Ouch! I've banged my knee."),
  R("The space before the exclamation mark", "French typography puts a space before the marks made of two parts: ! ? : ; and none before the full stop or comma. Printers used it to let the tall marks breathe, and the habit became the rule in France. After an interjection with !, the next word usually takes a capital, unless the same sentence simply goes on.", "Zut ! Il n'y a plus de lait.", "Darn! There's no milk left."),
  R("Quel + noun for exclamations", "To exclaim about a noun, put quel before it, with no article: quelle chance ! It agrees, because quel is an adjective here. English slips in «a» (what a surprise!) but French has already filled the article's place with quel, and only one word can stand there.", "Quelle surprise ! Je te croyais à Nice.", "What a surprise! I thought you were in Nice."),
  R("Que, comme, qu'est-ce que", "To exclaim about a whole sentence, start with que or comme, or in speech with qu'est-ce que: que c'est beau ! The word order stays normal, with subject before verb, because nothing is being asked. In English too, «how» needs no inversion: «how beautiful it is».", "Qu'est-ce qu'il fait chaud ici !", "It's so hot in here!"),
  R("Commands that became interjections", "Tiens, allez, voyons and dis donc began life as imperatives of tenir, aller, voir and dire. Said so often to catch attention, they lost their first meaning: nobody holds anything after Tiens ! Some froze completely: you can say allez ! to one friend you call tu, just to cheer them on.", "Allez, courage, tu y es presque !", "Come on, keep going, you're nearly there!"),
  R("Tu or vous still counts", "Some of these old commands keep two forms: tiens and tenez, dis donc and dites donc, excuse-moi and excusez-moi. The verb inside is still alive enough to carry the person, so the choice shows how close you are. With a stranger, use the vous form even when you are surprised.", "Tenez, vous avez fait tomber votre gant.", "Here, you've dropped your glove."),
  R("Register: who is listening?", "Interjections come out before we think, so they carry a lot of register. Bof or beurk is fine with friends, odd in an interview. Many mild ones were made on purpose: mince and zut let people let off steam without swearing, as «sugar» and «darn» do in English.", "Mince, j'ai oublié mon badge.", "Darn, I've forgotten my badge."),
  R("The tone does half the work", "The same word can say opposite things. Ah bon ? with a rising voice shows interest; said flatly, it shows doubt. Since an interjection has almost no dictionary meaning, listeners rely on melody and length. So learn each one with its tune: listen, then copy the voice as well as the sound.", "Ah bon ? Je ne savais pas.", "Really? I didn't know."),
  R("Sounds are spelt the French way", "Animals and objects don't speak French, but the words for their noises do. Each language squeezes a noise into the sounds it already has, so a cock says cocorico and a door goes toc toc. These words are written with French spelling rules, which makes them good practice for reading aloud.", "Toc toc ! Il y a quelqu'un ?", "Knock knock! Is anybody there?"),
 ],
 "mistakes": [
  M("Quelle une surprise !", "Quelle surprise !", "Quel already fills the place of the article: add no un or une."),
  M("Comment beau !", "Que c'est beau !", "Comment asks a question; to exclaim, use que or comme with a full sentence."),
  M("Ouch !", "Aïe !", "Even pain has its own French word: aïe, said like «eye»."),
  M("Je suis excité de te voir !", "J'ai hâte de te voir !", "Excité can sound physical or over-agitated; joy at what's coming is avoir hâte."),
  M("Bon soir !", "Bonsoir !", "Bonsoir and bonjour are one word; bonne soirée and bonne nuit are two."),
  M("Bonne nuit ! (when arriving)", "Bonsoir !", "Bonne nuit is only for someone who is going to bed."),
  M("Salut, madame !", "Bonjour, madame !", "Salut is for people you call tu; with a stranger it sounds too familiar."),
  M("Merci ! (to mean «yes please»)", "Oui, merci ! / Volontiers !", "Merci alone in answer to an offer is often taken as «no thanks»."),
 ],
}
L = """
Bonjour !|Hello! / Good morning!|G|A1|The key to every contact: say it first in a shop, a lift or an office. Good all day, until early evening.|Bonjour, je voudrais deux croissants.|Hello, I'd like two croissants.|In Québec, bonjour can also close a conversation, like «have a good day».
Merci !|Thank you!|P|A1|Merci beaucoup to insist. Merci de + infinitive, merci pour + noun.|Merci pour les fleurs !|Thank you for the flowers!|The usual reply in Québec is bienvenue.
Salut !|Hi! / Bye!|G|A1|Informal, both on arriving and leaving. For people you call tu.|Salut, ça va ?|Hi, how's it going?
Au revoir !|Goodbye!|G|A1|Neutral, with anyone. Often followed by bonne journée.|Au revoir, et à lundi !|Goodbye, see you on Monday!
S'il te plaît ! / S'il vous plaît !|Please!|P|A1|Tu or vous form. At the start, it calls a waiter; at the end, it softens a request.|L'addition, s'il vous plaît !|The bill, please!
Pardon !|Sorry! / Excuse me!|P|A1|For a small bump, or to get past. As a question, it asks someone to repeat.|Pardon, je descends ici.|Excuse me, I'm getting off here.
Bonsoir !|Good evening!|G|A1|From about six o'clock, on arriving or leaving.|Bonsoir, nous avons réservé pour quatre.|Good evening, we have a booking for four.
Excusez-moi ! / Excuse-moi !|Excuse me! / Sorry!|P|A1|To apologise or to speak to a stranger. The vous form is the safe one.|Excusez-moi, où est la gare ?|Excuse me, where is the station?
Ça va ?|How are you? / All right?|G|A1|Informal question and answer: Ça va ? — Ça va. Often no more than a greeting.|Salut Karim, ça va ?|Hi Karim, how are you?
Bon !|Right! / Well!|H|A1|Closes one subject and opens another. With a sigh, it shows resignation.|Bon, on commence ?|Right, shall we start?
Ah bon ?|Really?|S|A2|Shows interest, not disbelief. The sense has nothing to do with «good».|Ah bon ? Tu pars demain ?|Really? You're leaving tomorrow?
Allez !|Come on!|E|A1|To encourage or hurry, even with a single friend. Fans shout it: allez les Bleus !|Allez, encore un effort !|Come on, one more push!|Québec fans also shout envoye !, from envoyer.
Euh…|Er… / Um…|H|A1|The French thinking sound: say it with rounded lips, not «um».|Euh… je ne sais pas trop.|Er… I'm not really sure.
Ben…|Well…|H|A2|From bien, said like «bain». Informal hesitation or something obvious: ben oui !|Ben, je pensais que tu savais.|Well, I thought you knew.
Eh bien !|Well!|S|A2|Surprise, or a way into an answer. The spoken form is eh ben.|Eh bien, quelle histoire !|Well, what a story!
Voilà !|There you are! / That's it!|A|A1|Handing something over, or confirming that all is said.|Et voilà, c'est prêt !|There you are, it's ready!
Tiens !|Oh look! / Here!|S|A2|Mild surprise, or handing something to a person you call tu. Tenez with vous.|Tiens, il neige !|Oh look, it's snowing!
Super !|Great!|J|A1|Informal, very common.|Tu viens aussi ? Super !|You're coming too? Great!
Bravo !|Well done!|J|A1|For anyone and any number of people. Bravo à toute l'équipe.|Bravo, tu as réussi !|Well done, you did it!
Zut !|Darn!|F|A2|Mild and harmless, fine in front of children.|Zut, j'ai raté mon bus !|Darn, I've missed my bus!
Mince !|Darn! / Blast!|F|A2|As mild as zut. It can also show surprise.|Mince, il n'y a plus de réseau.|Darn, there's no signal any more.
Oh là là !|Oh dear! / Wow!|S|A2|Surprise, worry or admiration, not romance. The more là you add, the stronger it gets.|Oh là là, quelle chaleur !|Goodness, it's hot!
Aïe !|Ouch!|X|A2|Two syllables run together, like «eye». Also when hearing bad news.|Aïe, ça brûle !|Ouch, that burns!|Ayoye ! is a common informal form in Québec.
Attention !|Watch out! / Careful!|L|A1|With à + noun: attention à la marche.|Attention, la route est glissante !|Careful, the road is slippery!
Stop !|Stop!|L|A1|Understood by everyone. To ask a person to stop doing something, arrête ! is more natural.|Stop, il y a une voiture !|Stop, there's a car coming!
Arrête ! / Arrêtez !|Stop it!|F|A2|To stop someone annoying you. Between friends, it can also mean «you're kidding».|Arrête, tu me chatouilles !|Stop it, you're tickling me!
D'accord !|OK! / Agreed!|A|A1|Neutral. In text messages it becomes d'acc or dac.|D'accord, je t'appelle ce soir !|OK, I'll call you tonight!
OK !|OK!|A|A1|Informal and very common, said as two letters.|OK, on fait comme ça.|OK, let's do that.
Bien sûr !|Of course!|A|A1|Warm and polite with anyone.|Je peux m'asseoir ? — Bien sûr !|May I sit down? — Of course!
Pas de problème !|No problem!|A|A1|Informal to neutral. Often cut to pas de souci, which some people dislike.|Tu peux venir plus tard, pas de problème !|You can come later, no problem!
De rien !|You're welcome!|P|A1|The everyday reply to merci. More formal: je vous en prie.|De rien, c'était facile.|You're welcome, it was easy.|Québec more often says bienvenue or il n'y a pas de quoi.
Je vous en prie ! / Je t'en prie !|You're welcome! / Please do!|P|A2|A polite reply to thanks, or an invitation to go first or sit down.|Après vous, je vous en prie.|After you, please.
Enchanté ! / Enchantée !|Pleased to meet you!|G|A1|When you are introduced. The -e is written by a woman but not heard.|Enchantée, moi c'est Inès.|Pleased to meet you, I'm Inès.
Bienvenue !|Welcome!|G|A1|To someone arriving. Bienvenue à Lyon, bienvenue chez nous.|Bienvenue, entrez donc !|Welcome, do come in!|In Québec it is also the usual reply to merci: «you're welcome».
À bientôt !|See you soon!|G|A1|No date is fixed. À demain, à samedi work the same way.|Merci pour tout, à bientôt !|Thanks for everything, see you soon!
Bonne journée !|Have a good day!|G|A1|Said when leaving, by nearly every shopkeeper. The reply: merci, vous aussi.|Voilà votre monnaie, bonne journée !|Here's your change, have a good day!
Bonne nuit !|Good night!|G|A1|Only at bedtime. When leaving a party, say bonne soirée or bonsoir.|Il est tard, bonne nuit !|It's late, good night!
Coucou !|Hi there! / Yoo-hoo!|G|A2|Affectionate, for family and close friends. It is also the cuckoo's name.|Coucou, c'est moi !|Hi there, it's me!
Allô ?|Hello? (on the phone)|G|A1|Only on the phone in France, or to check that someone is listening.|Allô, tu m'entends ?|Hello, can you hear me?|In Québec, allô ! is also a friendly «hi» face to face.
Tchao !|Bye!|G|A2|From Italian; also written ciao. Informal, and only for leaving.|Tchao, à demain !|Bye, see you tomorrow!
Félicitations !|Congratulations!|J|A2|For weddings, births, exams and new jobs. Bravo is for the effort itself.|Félicitations pour votre bébé !|Congratulations on your baby!
Bon anniversaire !|Happy birthday!|J|A1|Joyeux anniversaire is just as common.|Bon anniversaire, papi !|Happy birthday, Grandpa!|Québec says bonne fête !
Bon appétit !|Enjoy your meal!|P|A1|Said before eating, to others at the table or in passing.|C'est servi, bon appétit !|It's served, enjoy your meal!
Santé !|Cheers!|P|A2|When raising a glass; à la tienne or à la vôtre also work. Look the person in the eye.|Santé, et bonne année !|Cheers, and happy New Year!
Tchin tchin !|Cheers!|P|A2|Informal, as the glasses touch. It imitates polite words heard in Chinese.|Tchin tchin, à vos vacances !|Cheers, here's to your holidays!
À tes souhaits ! / À vos souhaits !|Bless you!|P|A2|After someone sneezes. Choose tu or vous.|Atchoum ! — À tes souhaits !|Atishoo! — Bless you!
Bon courage !|Good luck! / Hang in there!|E|A2|For something hard that takes effort; bonne chance is for luck.|Tu travailles dimanche ? Bon courage !|You're working on Sunday? Hang in there!
Bonne chance !|Good luck!|E|A2|Before an exam or a game. Actors are superstitious about it.|Bonne chance pour ton entretien !|Good luck with your interview!
Vas-y ! / Allez-y !|Go on! / Go ahead!|E|A2|To invite or encourage. The s of vas is there only for the liaison with y.|Vas-y, goûte !|Go on, taste it!
On y va !|Let's go!|E|A1|With a rising voice, it asks: shall we go?|Tout le monde est prêt ? On y va !|Is everyone ready? Let's go!
C'est parti !|Off we go! / Here we go!|E|A2|At the start of a trip, a game or a job.|Les valises sont dans le coffre, c'est parti !|The cases are in the boot, off we go!
Hourra !|Hooray!|J|A2|More often read than said; in speech, youpi or ouais.|Hourra, on a gagné !|Hooray, we won!
Youpi !|Yippee!|J|A2|A child's joy; from an adult, playful or ironic.|Youpi, pas d'école demain !|Yippee, no school tomorrow!
Génial !|Brilliant!|J|A2|Informal enthusiasm.|Un pique-nique ? Génial !|A picnic? Brilliant!
Chouette !|Great! / Nice!|J|A2|Informal and friendly, a little old-fashioned. The noun is an owl.|Chouette, il reste du gâteau !|Great, there's some cake left!|Informal Québec has le fun: c'est le fun !
Miam !|Yum!|J|A2|Often doubled: miam miam. Informal and childlike.|Miam, ça sent bon !|Yum, that smells good!
Waouh !|Wow!|S|A2|Also written ouah or wow. Informal admiration.|Waouh, quelle vue !|Wow, what a view!
Oups !|Oops!|S|A2|After a small mistake, spoken or in a message.|Oups, je me suis trompé de porte.|Oops, I've got the wrong door.
Bof.|Meh. / Not really.|D|A2|Lack of enthusiasm, usually with a shrug. Informal; blunt if someone has cooked for you.|Le film ? Bof, un peu long.|The film? Meh, a bit long.
Beurk !|Yuck!|X|A2|Informal disgust. Children say it at table, guests don't.|Beurk, ce lait a tourné !|Yuck, this milk has gone off!|In Québec you also hear ouache !
Pouah !|Pooh! / Ugh!|X|B1|For a bad smell. A little bookish.|Pouah, ça sent le poisson !|Pooh, it smells of fish!
Ouf !|Phew!|J|A2|Relief after a scare or an effort.|Ouf, le train est encore là !|Phew, the train is still there!|In Québec, ouf ! can also mean «wow, that's a lot».
Chut !|Shh!|L|A2|The final t is heard. Firm but not rude with children; abrupt with strangers.|Chut, le bébé dort !|Shh, the baby is asleep!
Silence !|Silence!|L|A2|An order, from a teacher or on a film set.|Silence, on tourne !|Quiet, we're filming!
Hé !|Hey!|L|A2|To call out. Rude to strangers: say excusez-moi instead.|Hé, attends-moi !|Hey, wait for me!
Hein ?|Eh? / Huh?|H|A2|Informal: asks someone to repeat, or to agree. Politer: pardon ?|C'est joli, hein ?|It's pretty, isn't it?
Quoi ?|What?|S|A1|Informal request to repeat, or shock. Comment ? or pardon ? is politer.|Quoi ? Tu as vendu la voiture ?|What? You've sold the car?
Comment ?|Pardon? / What did you say?|P|A1|A polite way to ask someone to repeat.|Comment ? Je n'ai pas bien entendu.|Pardon? I didn't quite hear.
Au secours !|Help!|L|A2|In real danger. For ordinary help, tu peux m'aider ?|Au secours, je ne sais pas nager !|Help, I can't swim!
À l'aide !|Help!|L|A2|Same use as au secours.|À l'aide, il est tombé !|Help, he's fallen!
Au feu !|Fire!|L|B1|To warn that something is burning. For «thief!», au voleur !|Au feu, sortez tous !|Fire, everybody out!
Au voleur !|Stop, thief!|L|B1|Same pattern as au feu !: au + the danger you are pointing out.|Au voleur, arrêtez-le !|Stop, thief, catch him!
Hélas !|Alas! / Sadly|F|B1|Written or careful French. The final s is heard.|Hélas, le château est fermé en hiver.|Sadly, the castle is closed in winter.
Dommage !|What a pity!|F|A2|Short for c'est dommage. Dommage que + subjunctive.|Tu ne peux pas venir ? Dommage !|You can't come? What a pity!
Tant pis !|Too bad! / Never mind!|F|A2|Accepts a small loss. Tant pis pour toi is harsh.|Il pleut ? Tant pis, on y va quand même !|It's raining? Never mind, we'll go anyway!
Tant mieux !|I'm glad! / Good!|J|B1|The opposite of tant pis.|Tu te sens mieux ? Tant mieux !|You're feeling better? I'm glad!
Ça alors !|Well I never!|S|B1|Real surprise, good or bad.|Ça alors, tu parles japonais ?|Well I never, you speak Japanese?
Ça suffit !|That's enough!|F|A2|Firm, from parents and teachers.|Ça suffit, au lit maintenant !|That's enough, off to bed now!
Du calme !|Calm down!|L|B1|To a group or an excited person.|Du calme, il y en aura pour tout le monde !|Calm down, there'll be enough for everyone!
Quelle chance !|How lucky!|J|A2|Quel + noun, no article. Neutral.|Tu habites à la mer ? Quelle chance !|You live by the sea? How lucky!
Quel dommage !|What a shame!|F|A2|Stronger than dommage alone.|Quel dommage, il ne reste plus de places !|What a shame, there are no seats left!
Mon Dieu !|My goodness!|S|A2|Shock or worry; used by people with no religious meaning in mind.|Mon Dieu, tu m'as fait peur !|My goodness, you scared me!|Québec has softened forms such as mon doux !
Ma foi…|Well… / To be honest…|H|B2|A little old-fashioned: a calm admission. Literally «my faith».|Ma foi, ce n'est pas mauvais.|Well, it's not bad at all.
Dis donc ! / Dites donc !|I say! / Hey!|S|B1|Admiration or reproach: the tone decides.|Dis donc, tu as fait vite !|I say, you were quick!
Voyons !|Come now!|D|B1|Gentle reproach or reason. It works with tu and vous.|Voyons, ce n'est pas si grave !|Come now, it's not that serious!
Quand même !|Honestly! / At last!|F|B1|Mild protest; after a long wait, «about time».|Dix euros le café, quand même !|Ten euros for a coffee, honestly!
N'importe quoi !|Nonsense!|D|B1|Informal and dismissive: not to a boss.|Moi, jaloux ? N'importe quoi !|Me, jealous? Nonsense!
Tu parles ! / Vous parlez !|Yeah, right! / You bet!|D|B2|Informal irony: usually means «not at all».|Lui, ranger sa chambre ? Tu parles !|Him, tidy his room? Yeah, right!
Mon œil !|My foot!|D|B2|Informal disbelief, with a finger pulling down the lower eyelid.|Malade, lui ? Mon œil !|Him, ill? My foot!
Jamais de la vie !|Not on your life!|D|B1|A strong refusal, fine in any company.|Sauter en parachute ? Jamais de la vie !|Do a parachute jump? Not on your life!
Pas question !|No way!|D|B1|A firm no. The full form is il n'en est pas question.|Pas question, c'est moi qui paie !|No way, I'm paying!
Et alors ?|So what?|D|B1|Can sound aggressive. With interest in the voice: «and then what?»|Il est plus jeune qu'elle, et alors ?|He's younger than her, so what?
Ouais.|Yeah.|A|A2|Informal oui. Avoid it in an exam or at work with strangers.|Ouais, pourquoi pas.|Yeah, why not.|Informal Québec also says ouin, often hesitant.
Mouais…|Hmm, maybe…|D|B1|Mm + ouais: a yes that isn't convinced. Informal.|Mouais, je ne suis pas convaincu.|Hmm, I'm not convinced.
Tout à fait !|Absolutely!|A|B1|Polite and warm agreement, good in a discussion.|C'est une question de confiance. — Tout à fait !|It's a matter of trust. — Absolutely!
Volontiers !|With pleasure!|A|A2|The nicest way to accept an offer.|Encore un peu de tarte ? — Volontiers !|A little more tart? — With pleasure!
Pourquoi pas ?|Why not?|A|A1|A yes without much passion, or an open mind.|Un film ce soir ? Pourquoi pas ?|A film tonight? Why not?
Courage !|Chin up!|E|A2|To support someone in difficulty.|Courage, c'est bientôt fini !|Chin up, it's nearly over!
Hop !|Hup! / Off we go!|E|B1|Goes with a quick movement. Often doubled, or allez hop.|Allez hop, tout le monde en voiture !|Right, everybody into the car!
Hop là !|Upsy-daisy! / Whoops!|E|B1|When catching, lifting or jumping.|Hop là, je te tiens !|Upsy-daisy, I've got you!
Ho hisse !|Heave-ho!|E|B2|When several people pull or lift together. From hisser, «to hoist».|Tous ensemble : ho hisse !|All together now: heave-ho!
Chiche !|You're on! / I dare you!|E|B2|Informal: takes up or throws down a challenge.|Tu plonges ? — Chiche !|Are you diving in? — You're on!
Brr !|Brrr!|X|A2|Cold, or a shiver of fear.|Brr, ferme la fenêtre !|Brrr, shut the window!
Pitié !|Have mercy!|X|B1|Serious in stories; in conversation, joking.|Pitié, pas encore des épinards !|Have mercy, not spinach again!
Atchoum !|Atishoo!|B|A2|The sneeze. The reply is à tes souhaits.|Atchoum ! Pardon, c'est le pollen.|Atishoo! Sorry, it's the pollen.
Toc toc !|Knock knock!|B|A2|Said aloud, it asks to come in.|Toc toc, je peux entrer ?|Knock knock, may I come in?
Boum !|Boom!|B|A2|A fall or an explosion. In the 1980s, une boum was a teenagers' party.|Et boum, le vase est tombé !|And crash, down went the vase!
Plouf !|Splash!|B|A2|Something falling into water.|Plouf ! Le chien a sauté dans le lac.|Splash! The dog jumped into the lake.
Vroum !|Vroom!|B|A2|A car or motorbike, mostly in children's games.|Vroum, la petite voiture démarre !|Vroom, the little car sets off!
Cocorico !|Cock-a-doodle-doo!|B|B1|The cock's cry, and a joking cheer when France wins.|Cocorico, la France est en finale !|Hurray, France is in the final!
Miaou !|Miaow!|B|A1|What a French cat says. The dog says ouaf.|Miaou ! Le chat veut sortir.|Miaow! The cat wants to go out.
Patatras !|Crash!|B|B2|A noisy fall, in stories or as a comment on a failed plan.|Il a touché une assiette, et patatras !|He touched one plate, and crash!
"""
D = {"guide": GUIDE, "items": []}
for l in L.strip().splitlines():
    p = l.split("|"); assert len(p) in (7, 8), l
    it = dict(w=p[0], en=p[1], type=T[p[2]], lvl=p[3], use=p[4], ex=p[5], exEn=p[6])
    if len(p) == 8: it["latam"] = p[7]
    D["items"].append(it)
