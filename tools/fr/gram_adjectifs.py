"""Route DELF · Grammar hub: adjectives (CONTENT_BRIEFS.md, section 8). All sentences are our own.
One line per item: masculine[/feminine] | English | type | level | use | example | English of the example [| Québec note]."""
T = dict(E="evaluation", S="size & shape", C="colour", H="character", F="feelings & states", N="nationality & origin", P="physical description", Q="quality", K="quantity & comparison", O="time & order")
R = lambda t, d, ex, exEn: dict(t=t, d=d, ex=ex, exEn=exEn)
M = lambda wrong, right, why: dict(wrong=wrong, right=right, why=why)
GUIDE = {
 "what": "An adjective describes a noun: a big house, a tired child. In French it does more work than in English. It copies the gender and number of its noun, so one adjective can have up to four written forms, and it usually stands after the noun. A small group of very common ones goes before it, and a few change their meaning when they move.",
 "rules": [
  R("The adjective copies its noun", "A French adjective takes the gender and number of the noun it describes, even when a verb such as être stands between them. Latin marked every describing word this way, and French kept the habit because the matching endings show which words belong together. English lost those endings centuries ago.", "Les rues sont étroites et la place est petite.", "The streets are narrow and the square is small."),
  R("Add -e for the feminine, and listen", "The basic feminine is the masculine plus -e. The -e itself is silent, but it wakes up the consonant before it: petit ends in a vowel sound, petite ends in a clear t. That is why the feminine is the form to learn first: it lets you hear the whole word.", "Un petit jardin, une petite cour.", "A small garden, a small courtyard."),
  R("Endings that change more", "Some endings shift in regular pairs: -eux becomes -euse, -f becomes -ve, -er becomes -ère, and -on, -en, -el double their consonant. The spelling follows the sound: a doubled consonant or a grave accent shows that the e before it is open, and f turns into v between two vowels.", "Elle est sportive, sérieuse et très gentille.", "She is sporty, serious and very kind."),
  R("Already -e? One form for both", "Adjectives that end in -e in the masculine, such as rouge, jeune or facile, don't change in the feminine, because the ending is there already. They only take -s in the plural. Beware of -é: it is a different letter for French ears, so fatigué does become fatiguée.", "Un exercice facile, une question facile.", "An easy exercise, an easy question."),
  R("The plural: -s, -x, -aux", "Add -s, unless the word already ends in -s or -x: un gros sac, des gros sacs. Most words in -al change to -aux: in Old French the l before s turned into a u sound, and the x was a scribe's short way of writing -us. The feminine stays regular: -ales.", "Des prix normaux et des règles normales.", "Normal prices and normal rules."),
  R("After the noun by default", "Colour, shape, nationality and most longer adjectives follow the noun. French tends to name the thing first and then narrow it down: une table, which one? a round one. The word that sorts one thing from the others comes last, where a French phrase puts its natural stress.", "Je cherche une table ronde et des chaises noires.", "I'm looking for a round table and black chairs."),
  R("A short list goes before", "Beauty, age, goodness and size often go before: beau, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit, gros. These short everyday words give a first impression more than they sort things into kinds, and very frequent words keep the older order, which French used more freely in the Middle Ages.", "Nous avons passé une bonne soirée dans un joli village.", "We had a good evening in a pretty village."),
  R("Bel, nouvel, vieil before a vowel", "Beau, nouveau, vieux, fou and mou have a second masculine form for nouns that begin with a vowel or a silent h: un bel arbre, un nouvel ami. It is really the older form of the word. It survived there because it avoids two vowels bumping into each other, and it sounds like the feminine.", "Mon vieil ami habite un bel immeuble.", "My old friend lives in a beautiful building."),
  R("When the place changes the meaning", "Ancien, cher, propre, grand, pauvre, seul and dernier mean one thing before the noun and another after it. After the noun, the adjective keeps its concrete, checkable sense; before it, the sense is looser or more personal. So ma propre chambre is my own room, and ma chambre propre is my clean room.", "Mon ancien voisin collectionne les meubles anciens.", "My former neighbour collects antique furniture."),
  R("Colours that never change", "Colour words borrowed from things, such as orange and marron, stay the same: they are still nouns, short for «the colour of a chestnut». Compound colours are frozen too: des yeux bleu clair. Rose, mauve and violet have been adjectives for so long that they now agree.", "Elle a acheté des gants marron et une écharpe bleu foncé.", "She bought brown gloves and a dark blue scarf."),
  R("Comparing: plus, moins, aussi, meilleur", "Put plus, moins or aussi before the adjective and que after it. Bon is the exception: the comparative is meilleur, from Latin melior, a separate word just as English has «better» beside «good». For the superlative add le, la or les, and use de, not dans, for «in».", "C'est la meilleure boulangerie du quartier.", "It's the best bakery in the neighbourhood."),
 ],
 "mistakes": [
  M("une blanche voiture", "une voiture blanche", "Colours go after the noun."),
  M("Ma sœur est grand.", "Ma sœur est grande.", "The adjective agrees with the noun, even after être."),
  M("un beau homme", "un bel homme", "Before a vowel or silent h, beau becomes bel."),
  M("Ce café est plus bon.", "Ce café est meilleur.", "«Better» is meilleur, never plus bon."),
  M("Elle est Française.", "Elle est française.", "Nationality adjectives take a small letter; only the noun takes a capital: une Française."),
  M("Je suis chaud.", "J'ai chaud.", "Feeling warm, cold, hungry or thirsty takes avoir; chaud after être means something else."),
  M("des yeux marrons", "des yeux marron", "Marron is the name of a chestnut used as a colour, so it doesn't change."),
  M("quelque chose intéressant", "quelque chose d'intéressant", "After quelque chose and rien, put de before a masculine adjective."),
 ],
}
L = """
bon/bonne|good; tasty; right|E|A1|Goes before the noun. The comparative is meilleur, never «plus bon». For «good» about behaviour, say sage or gentil.|Ta soupe est vraiment bonne.|Your soup is really good.
petit/petite|small, little; short (person)|S|A1|Goes before the noun. For a person it means short, or young: quand j'étais petit.|Ils ont un petit appartement près du port.|They have a small flat near the harbour.
grand/grande|big; tall; great|S|A1|Before the noun: un grand magasin. After it with a person, it means tall: un homme grand; un grand homme is a great man.|Mon frère est plus grand que moi.|My brother is taller than me.
beau/belle|beautiful, handsome; fine|E|A1|Before the noun. Bel before a vowel: un bel enfant. Plural beaux, belles. For the weather: il fait beau.|Quelle belle journée !|What a beautiful day!
nouveau/nouvelle|new (to you)|O|A1|Before the noun; nouvel before a vowel. It means «another one»; for brand new, say neuf.|Nous avons un nouveau voisin.|We have a new neighbour.
autre|other, another|K|A1|Before the noun, with an article: un autre café, d'autres cafés (d', not des).|Vous avez une autre taille ?|Do you have another size?
tout/toute|all, the whole|K|A1|Stands before the article: toute la journée, tous les jours. Masculine plural tous, feminine toutes.|J'ai dormi toute la matinée.|I slept the whole morning.
même|same|K|A2|Before the noun = same: la même chose. After a noun or pronoun = itself, very: moi-même.|On a le même téléphone !|We've got the same phone!
vieux/vieille|old|O|A1|Before the noun; vieil before a vowel. Blunt for a person: âgé is kinder.|Il répare de vieux vélos.|He repairs old bikes.
jeune|young|O|A1|Before the noun. As a noun, les jeunes = young people.|Elle est trop jeune pour voter.|She is too young to vote.
content/contente|pleased, happy|F|A1|Milder than heureux: a reaction to something. Content de + noun or infinitive.|Je suis contente de te voir.|I'm happy to see you.
gentil/gentille|kind, nice|H|A1|The l is silent in gentil and sounds like y in gentille. C'est gentil also means «that's kind of you».|Merci, c'est très gentil.|Thank you, that's very kind.
fatigué/fatiguée|tired|F|A1|Always after the noun or after être. Very tired: épuisé, or crevé among friends.|Les enfants sont fatigués ce soir.|The children are tired tonight.
chaud/chaude|hot, warm|Q|A1|For things: un café chaud. A person says j'ai chaud, and the weather il fait chaud.|Attention, l'assiette est chaude.|Careful, the plate is hot.
froid/froide|cold|Q|A1|Same pattern as chaud: j'ai froid, il fait froid. For a person, être froid = unfriendly.|La mer est encore froide en mai.|The sea is still cold in May.
cher/chère|expensive; dear|E|A1|After the noun = expensive; before it = dear: chère Léa. In coûter cher it never changes.|Les fraises sont chères en ce moment.|Strawberries are expensive at the moment.|Québec often says dispendieux for «expensive».
facile|easy|E|A1|Facile à + infinitive: facile à faire. With il est, use de: il est facile de comprendre.|La recette est facile à suivre.|The recipe is easy to follow.
difficile|difficult, hard; fussy|E|A1|Same pattern as facile. For a person, difficile = fussy: elle est difficile à table.|Le début est toujours difficile.|The beginning is always difficult.
important/importante|important; sizeable|E|A1|With figures, it means large: une somme importante. Il est important que takes the subjunctive.|J'ai un rendez-vous important demain.|I have an important appointment tomorrow.
français/française|French|N|A1|After the noun, small letter. Capital only for the people: une Française.|J'adore le cinéma français.|I love French cinema.
premier/première|first|O|A1|Before the noun. Written 1er, 1re. Dates use it for the first only: le premier mai.|C'est la première porte à droite.|It's the first door on the right.
dernier/dernière|last; latest|O|A1|Before = last in a series: le dernier bus. After = the one just past: la semaine dernière.|Tu as vu son dernier film ?|Have you seen her latest film?
prochain/prochaine|next|O|A1|After time words: lundi prochain. Before in a series: la prochaine station.|On descend au prochain arrêt.|We get off at the next stop.
long/longue|long|S|A1|Usually before the noun. The feminine adds a u to keep the g hard.|Le voyage est long, mais agréable.|The journey is long but pleasant.
court/courte|short|S|A1|For length and time, not for people: a short person is petit.|Elle a les cheveux courts maintenant.|She has short hair now.
blanc/blanche|white|C|A1|After the noun. Une nuit blanche is a sleepless night.|Mets une chemise blanche.|Put on a white shirt.
noir/noire|black; dark|C|A1|After the noun. Il fait noir = it is dark.|Le chat noir dort sur le lit.|The black cat is sleeping on the bed.
rouge|red|C|A1|Same form in the feminine. People turn red too: devenir tout rouge.|Le feu est rouge, attends !|The light is red, wait!
bleu/bleue|blue|C|A1|Plural in -s: bleus, bleues. Bleu clair and bleu marine never change.|Je préfère la robe bleue.|I prefer the blue dress.
vert/verte|green|C|A1|The t is heard only in verte. It also means ecological: une énergie verte.|Les volets sont verts.|The shutters are green.
jaune|yellow|C|A1|Same form in the feminine.|Il y a un taxi jaune devant l'hôtel.|There is a yellow taxi outside the hotel.
gris/grise|grey|C|A1|The final s is silent in gris, a z sound in grise.|Le ciel est gris depuis lundi.|The sky has been grey since Monday.
marron|brown|C|A2|Never changes. For hair, say brun or châtain.|Il porte des chaussures marron.|He is wearing brown shoes.|Québec says brun for things too: des souliers bruns.
seul/seule|alone; only; lonely|K|A2|Before the noun = only: ma seule question. After être = alone. For lonely: se sentir seul.|Elle voyage souvent seule.|She often travels alone.
possible|possible|E|A2|Il est possible que takes the subjunctive. Shortcuts: si possible, le plus vite possible.|C'est possible de payer par carte ?|Is it possible to pay by card?
impossible|impossible|E|A2|For a person: unbearable. Il est impossible que + subjunctive.|Impossible de trouver mes clés !|I can't find my keys anywhere!
vrai/vraie|true; real|Q|A2|After the noun or être = true; before the noun = real: un vrai problème.|C'est une histoire vraie.|It's a true story.
faux/fausse|false, wrong; fake|Q|A2|Before the noun it often means fake: un faux billet. Chanter faux = to sing out of tune.|Le numéro est faux.|The number is wrong.
heureux/heureuse|happy|F|A2|Stronger and deeper than content. The h is silent: un heureux événement, with a liaison.|Ils ont l'air heureux ensemble.|They look happy together.
triste|sad|F|A2|After the noun = sad; before it, regrettable: une triste affaire.|Pourquoi es-tu triste ?|Why are you sad?
malade|ill, sick|F|A1|Same form in both genders. Tomber malade = to fall ill.|Le professeur est malade aujourd'hui.|The teacher is ill today.
désolé/désolée|sorry|F|A1|The everyday apology. Désolé de + infinitive: désolé d'être en retard.|Je suis désolée, je n'ai pas de monnaie.|I'm sorry, I have no change.
libre|free, available|F|A1|Free in the sense of not busy or not in prison. «Free of charge» is gratuit.|Vous êtes libre samedi soir ?|Are you free on Saturday evening?
gratuit/gratuite|free (of charge)|K|A2|For things that cost nothing. The final t is heard only in the feminine.|L'entrée est gratuite le dimanche.|Admission is free on Sundays.
prêt/prête|ready|F|A2|Prêt à + infinitive. Don't confuse it with près de, «near».|Tu es prête à partir ?|Are you ready to leave?
mauvais/mauvaise|bad; wrong|E|A1|Before the noun. It also means the wrong one: le mauvais bus. The comparative is plus mauvais, or pire.|On a pris la mauvaise route.|We took the wrong road.
meilleur/meilleure|better, best|K|A2|The comparative of bon. With an article before it, it means best. For verbs use mieux.|Tes crêpes sont meilleures que les miennes.|Your pancakes are better than mine.
pire|worse, worst|K|B1|The comparative of mauvais for serious things. Never «plus pire».|C'est le pire film de l'année.|It's the worst film of the year.
gros/grosse|big, fat, thick|S|A2|Before the noun. It suggests volume or weight; for a person it means fat and can hurt.|Elle portait un gros sac.|She was carrying a big bag.
joli/jolie|pretty|E|A1|Before the noun. For men, people say beau.|Il y a de jolies maisons dans cette rue.|There are pretty houses in this street.
sympa|nice, friendly|H|A1|Short for sympathique, informal. No feminine form, but it can take -s: des gens sympas.|Tes amis sont très sympas.|Your friends are very nice.
intéressant/intéressante|interesting|E|A1|Also «good value» for a price: un prix intéressant.|C'est un métier intéressant.|It's an interesting job.
anglais/anglaise|English|N|A1|Small letter for the adjective and the language: un livre anglais, parler anglais.|Je regarde des séries anglaises.|I watch English series.
américain/américaine|American|N|A1|Feminine sound change: -ain is nasal, -aine is not.|Elle travaille pour une entreprise américaine.|She works for an American company.
canadien/canadienne|Canadian|N|A1|The feminine doubles the n, as in all words in -ien.|Mon mari est canadien.|My husband is Canadian.
québécois/québécoise|from Québec|N|A2|For the province and its culture. Someone from Québec City is «de Québec».|Il écoute de la musique québécoise.|He listens to music from Québec.
espagnol/espagnole|Spanish|N|A1|Masculine and feminine sound the same.|On mange dans un restaurant espagnol ?|Shall we eat in a Spanish restaurant?
allemand/allemande|German|N|A1|The d is silent in the masculine and heard in the feminine.|Leur voiture est allemande.|Their car is German.
italien/italienne|Italian|N|A1|Small letter; the feminine doubles the n.|J'apprends une chanson italienne.|I'm learning an Italian song.
belge|Belgian|N|A1|One form for both genders.|Elle adore les gaufres belges.|She loves Belgian waffles.
suisse|Swiss|N|A1|The adjective has one form. As a noun, a woman can be une Suisse or une Suissesse.|C'est une montre suisse.|It's a Swiss watch.
africain/africaine|African|N|A2|After the noun. Prefer the country when you know it: sénégalais, ivoirien.|Le musée possède des masques africains.|The museum owns African masks.
européen/européenne|European|N|A2|The feminine doubles the n.|Il faut une prise européenne.|You need a European plug.
étranger/étrangère|foreign|N|A2|As a noun, it covers foreigner and stranger. À l'étranger = abroad. «Strange» is étrange.|Elle parle trois langues étrangères.|She speaks three foreign languages.
propre|clean; own|Q|A2|After the noun = clean; before it = own: ma propre voiture.|Les verres propres sont dans le placard.|The clean glasses are in the cupboard.
sale|dirty; nasty|Q|A2|After the noun = dirty; before it, informal, = nasty: un sale temps.|Tes mains sont sales.|Your hands are dirty.
plein/pleine|full|K|A2|Plein de = full of. Informally plein de also means «lots of» and then never changes.|Le frigo est plein.|The fridge is full.
vide|empty|K|A2|Same form in both genders. For a flat to let, vide = unfurnished.|La bouteille est déjà vide !|The bottle is empty already!
ouvert/ouverte|open|F|A1|Past participle of ouvrir used as an adjective; also open-minded.|La pharmacie est ouverte jusqu'à huit heures.|The chemist's is open until eight.
fermé/fermée|closed, shut|F|A1|From fermer. On signs: fermé le lundi.|Le musée est fermé le mardi.|The museum is closed on Tuesdays.
occupé/occupée|busy; taken|F|A2|For people, seats, toilets and phone lines.|Désolé, je suis occupé.|Sorry, I'm busy.
différent/différente|different|K|A2|Different from = différent de. Before a plural noun, it means «various».|Ma vie est différente de la tienne.|My life is different from yours.
simple|simple; single (ticket)|E|A2|Before the noun = mere: une simple question. Un aller simple is a one-way ticket.|L'explication est simple.|The explanation is simple.
rapide|fast, quick|Q|A2|It is an adjective only: une voiture rapide, but rouler vite.|Le train est plus rapide que la voiture.|The train is faster than the car.
lent/lente|slow|Q|A2|After the noun. The adverb is lentement.|La connexion est lente ce matin.|The connection is slow this morning.
léger/légère|light; slight|Q|A2|Light in weight, or slight: une légère douleur. A light colour is clair.|Prends une valise légère.|Take a light suitcase.
lourd/lourde|heavy|Q|A2|Informally, a person who is lourd makes tiresome jokes. Il fait lourd = it's muggy.|Ce carton est trop lourd pour toi.|This box is too heavy for you.
haut/haute|high, tall|S|A2|For buildings and mountains; people are grands. The h is aspirate: no liaison in la haute saison.|Cet arbre est plus haut que la maison.|That tree is taller than the house.
bas/basse|low|S|A2|The feminine doubles the s. À voix basse = in a low voice.|La table est trop basse.|The table is too low.
large|wide|S|A2|A false friend: it means wide, not large. Large = grand.|Le fleuve est très large ici.|The river is very wide here.
étroit/étroite|narrow; tight|S|B1|The t is heard only in the feminine.|L'escalier est étroit.|The staircase is narrow.
rond/ronde|round|S|A2|After the noun. Informally, être rond = to be drunk.|Un miroir rond irait bien ici.|A round mirror would look good here.
carré/carrée|square|S|A2|Also in areas: vingt mètres carrés.|La chambre fait douze mètres carrés.|The bedroom is twelve square metres.
fort/forte|strong; loud; good at|P|A2|Fort en + subject = good at. Un café fort is strong coffee. As an adverb it means loudly.|Il est fort en maths.|He's good at maths.
faible|weak|P|B1|Same form in both genders. Avoir un faible pour = to have a soft spot for.|Le signal est trop faible.|The signal is too weak.
blond/blonde|blond, fair-haired|P|A1|For hair and people, never for objects. Une bière blonde is a lager.|Sa fille est blonde.|Her daughter is blonde.
brun/brune|dark-haired; brown|P|A1|For hair, skin, bears and beer. For shoes and eyes, France says marron.|Le garçon brun, c'est mon cousin.|The dark-haired boy is my cousin.
roux/rousse|red-haired|P|A2|For hair and animals. Never say «cheveux rouges» unless they are dyed.|Le renard roux traverse le jardin.|The red fox is crossing the garden.
mince|slim, thin|P|A2|Positive, for people; also thin for objects. Too thin: maigre. Mince ! is also a mild «darn!»|Il est grand et mince.|He is tall and slim.
âgé/âgée|elderly; aged|P|A2|The polite word: les personnes âgées. Also âgé de dix ans in writing; in speech, il a dix ans.|Il aide une dame âgée à traverser.|He is helping an elderly lady to cross.
drôle|funny; odd|H|A2|Un film drôle is funny; un drôle de film is a strange one.|Ton oncle est vraiment drôle.|Your uncle is really funny.
sérieux/sérieuse|serious, reliable|H|A2|For a student or a firm, it is praise: hard-working, reliable.|C'est une élève sérieuse.|She's a hard-working pupil.
timide|shy|H|A2|Same form in both genders.|Au début, j'étais très timide.|At first, I was very shy.
intelligent/intelligente|intelligent, clever|H|A2|The -ent is a nasal vowel, not silent as in verbs.|Ce chien est très intelligent.|This dog is very clever.
bête|stupid, silly|H|A2|Informal and mild. C'est bête ! often means «what a pity!»|C'est bête, on vient de rater le bus.|How silly, we've just missed the bus.
sage|well-behaved; wise|H|A2|Of a child: good, quiet. Of an adult: wise.|Les enfants ont été sages.|The children were good.
calme|calm, quiet|H|A2|For people and places.|On cherche un quartier calme.|We're looking for a quiet area.
nerveux/nerveuse|nervous, tense|F|A2|It suggests tension or restlessness; before an exam, stressé is more usual.|Il est nerveux avant chaque match.|He is nervous before every match.
stressé/stressée|stressed|F|A2|Everyday word. The thing that causes it is stressant.|Je suis moins stressée en vacances.|I'm less stressed on holiday.
inquiet/inquiète|worried|F|B1|Inquiet pour quelqu'un, inquiet de quelque chose. The verb: s'inquiéter.|Elle est inquiète pour son fils.|She's worried about her son.
surpris/surprise|surprised|F|A2|Surpris de + infinitive; surpris que + subjunctive.|J'ai été surpris par le prix.|I was surprised by the price.
fâché/fâchée|angry, cross|F|A2|Fâché contre = angry with; fâché avec = no longer on speaking terms with.|Tu es fâché contre moi ?|Are you angry with me?
amoureux/amoureuse|in love|F|A2|Takes de, not avec: amoureux de quelqu'un.|Il est amoureux de sa voisine.|He's in love with his neighbour.
fier/fière|proud|F|A2|Fier de. The r is heard in both genders.|Je suis fière de toi.|I'm proud of you.
déçu/déçue|disappointed|F|B1|Déçu de or par. A false friend: it has nothing to do with «deceived».|Les supporters sont déçus.|The fans are disappointed.
jaloux/jalouse|jealous|F|B1|Jaloux de. The masculine never changes in the plural.|Le petit est jaloux de sa sœur.|The little one is jealous of his sister.
curieux/curieuse|curious; odd|H|A2|After the noun = curious, nosy; before it, odd: une curieuse idée.|Les chats sont curieux.|Cats are curious.
poli/polie|polite|H|A2|The opposite is impoli, or malpoli in speech.|Sois poli avec la dame.|Be polite to the lady.
paresseux/paresseuse|lazy|H|A2|In speech, many people say flemmard. As a noun, un paresseux is also a sloth.|Je suis trop paresseux pour courir.|I'm too lazy to run.
courageux/courageuse|brave; hard-working|H|B1|People say it of anyone who takes on a hard task.|Tu es courageuse de partir à six heures !|You're brave to leave at six!
généreux/généreuse|generous|H|B1|Also of portions: une portion généreuse.|Mes grands-parents sont très généreux.|My grandparents are very generous.
sportif/sportive|sporty, athletic|H|A2|Also relating to sport: un club sportif.|Elle est plus sportive que moi.|She's sportier than me.
célèbre|famous|E|A2|Stronger than connu. «Infamous» is tristement célèbre.|Ce peintre est devenu célèbre après sa mort.|This painter became famous after his death.
connu/connue|well-known|E|A2|Past participle of connaître. Connu pour = known for.|C'est un restaurant connu pour son poisson.|It's a restaurant known for its fish.
délicieux/délicieuse|delicious|E|A1|Already strong: avoid «très délicieux»; say vraiment délicieux.|Ce gâteau est délicieux.|This cake is delicious.
sucré/sucrée|sweet; with sugar|Q|A2|For taste only. A sweet person is gentil or adorable.|Ce jus est trop sucré.|This juice is too sweet.
salé/salée|salty; savoury|Q|A2|The opposite of sucré on menus. Informally, a bill that is salée is steep.|Vous préférez une crêpe salée ou sucrée ?|Would you like a savoury or a sweet pancake?
frais/fraîche|fresh; cool|Q|A2|Irregular feminine. Il fait frais = it's cool out. Since 1990, fraiche is accepted too.|Achète du pain frais.|Buy some fresh bread.
sec/sèche|dry|Q|A2|Irregular feminine. Also of wine and of a curt answer.|Le linge est sec.|The washing is dry.
mouillé/mouillée|wet|Q|A2|Wet from water or rain. A climate is humide.|Tes chaussures sont toutes mouillées.|Your shoes are all wet.
doux/douce|soft; gentle; mild|Q|A2|For touch, voice, weather and character. The feminine has an s sound.|Cette couverture est très douce.|This blanket is very soft.
dur/dure|hard; tough|Q|A2|Common in speech for difficult: c'est dur. As an adverb it never changes: travailler dur.|Le lit est un peu dur.|The bed is a bit hard.
neuf/neuve|brand new|O|A2|After the noun. New from the factory; nouveau is just new to you. Quoi de neuf ? = what's new?|Il s'est acheté un vélo neuf.|He bought himself a brand new bike.
moderne|modern|O|A2|Same form in both genders.|J'aime mieux les meubles modernes.|I prefer modern furniture.
ancien/ancienne|former; old, antique|O|A2|Before = former: mon ancien travail. After = old: un livre ancien.|C'est l'ancienne gare.|It's the former station.
actuel/actuelle|current, present|O|B1|A false friend: not «actual», which is réel or véritable.|La situation actuelle est compliquée.|The present situation is complicated.
tranquille|quiet, peaceful|H|A2|The -ille is said «eel», as in ville. Laisse-moi tranquille = leave me alone.|C'est un coin tranquille au bord de l'eau.|It's a quiet spot by the water.
bruyant/bruyante|noisy|Q|B1|For people, places and machines.|La rue est trop bruyante la nuit.|The street is too noisy at night.
clair/claire|clear; light|Q|A2|After a colour it freezes: une veste gris clair. C'est clair = that's obvious.|La cuisine est claire et grande.|The kitchen is light and large.
foncé/foncée|dark (colour)|C|A2|Only for colours. After another colour, neither word changes: vert foncé.|Je voudrais un bleu plus foncé.|I'd like a darker blue.
sombre|dark, gloomy|Q|B1|For places, light and mood. For colours, foncé.|Le couloir est un peu sombre.|The corridor is rather dark.
rose|pink|C|A1|An old noun that now agrees: des fleurs roses.|Le ciel devient rose.|The sky is turning pink.
orange|orange|C|A1|Never changes: des gants orange.|Il a choisi deux fauteuils orange.|He chose two orange armchairs.
violet/violette|purple|C|A2|Agrees and doubles the t in the feminine.|Elle a des chaussettes violettes.|She has purple socks.
utile|useful|E|A2|Utile à quelqu'un, utile pour faire quelque chose.|Ton conseil m'a été très utile.|Your advice was very useful to me.
inutile|useless; pointless|E|B1|Inutile de + infinitive = no need to.|Inutile de réserver, il y a de la place.|No need to book, there's room.
nécessaire|necessary|E|A2|Il est nécessaire que + subjunctive. In speech, il faut que is far more common.|Votre passeport n'est pas nécessaire.|Your passport isn't necessary.
dangereux/dangereuse|dangerous|Q|A2|Dangereux de + infinitive with il est or c'est.|C'est dangereux de nager ici.|It's dangerous to swim here.
grave|serious (problem, illness)|E|A2|For situations; a serious person is sérieux. Ce n'est pas grave = never mind.|Heureusement, ce n'est pas grave.|Fortunately, it's nothing serious.
normal/normale|normal, usual|E|A2|Plural normaux, normales. C'est normal also means «don't mention it».|C'est normal d'avoir peur.|It's normal to be afraid.
bizarre|strange, odd|E|A2|The everyday word for strange. More written: étrange.|Il y a une odeur bizarre dans la voiture.|There's a strange smell in the car.
génial/géniale|great, brilliant|E|A2|Informal praise. Masculine plural géniaux.|Le concert était génial.|The concert was brilliant.
super|great|E|A1|Informal, never changes. Also an adverb: super bon.|On a passé des vacances super.|We had a great holiday.
magnifique|magnificent, gorgeous|E|A2|Already strong: no très before it.|La vue est magnifique d'ici.|The view is magnificent from here.
ennuyeux/ennuyeuse|boring; annoying|E|A2|The thing is ennuyeux; the bored person s'ennuie.|La réunion était longue et ennuyeuse.|The meeting was long and boring.
pratique|practical, handy|E|A2|For objects, places and hours.|Le métro, c'est pratique.|The underground is handy.
confortable|comfortable|Q|A2|For things, not people: a person is bien installé or à l'aise.|Ce canapé est vraiment confortable.|This sofa is really comfortable.
pauvre|poor|F|A2|Before the noun = to be pitied; after it = without money.|Le pauvre chat attendait sous la pluie.|The poor cat was waiting in the rain.
riche|rich|F|A2|Riche en = rich in: riche en fibres.|Cette région est riche en histoire.|This region is rich in history.
marié/mariée|married|F|A1|Marié avec or à. As nouns, le marié and la mariée are the groom and the bride.|Ils sont mariés depuis dix ans.|They have been married for ten years.
célibataire|single, unmarried|F|A1|Same form in both genders.|Ma sœur est célibataire.|My sister is single.
mort/morte|dead|F|A2|Il est mort can mean he is dead or he died. Informally, mort de fatigue.|La batterie est morte.|The battery is dead.
vivant/vivante|alive; lively|F|B1|Of a town or a lesson, it means lively.|Le quartier est très vivant le soir.|The area is very lively in the evening.
sûr/sûre|sure; safe|F|A2|Sûr de = sure of. Bien sûr = of course. The accent separates it from sur, «on».|Tu es sûr de l'adresse ?|Are you sure of the address?
certain/certaine|certain; some|K|B1|After the noun = definite; before it = some, a certain: certaines personnes.|Certains clients paient encore en espèces.|Some customers still pay in cash.
nombreux/nombreuse|numerous, many|K|B1|Before a plural noun, more formal than beaucoup de. Une famille nombreuse is a large family.|De nombreux visiteurs viennent en août.|Many visitors come in August.
plusieurs|several|K|A2|Always plural, one form, no article and no de.|J'ai essayé plusieurs fois.|I tried several times.
chaque|each, every|K|A2|Always singular: chaque jour. Alone, say chacun.|Chaque élève reçoit un badge.|Each pupil gets a badge.
suivant/suivante|next, following|O|A2|After the noun: la page suivante. At a counter: au suivant !|Lisez la question suivante.|Read the next question.
capable|able, capable|H|B1|Capable de + infinitive.|Elle est capable de tout réparer.|She can repair anything.
têtu/têtue|stubborn|H|B1|Everyday word; obstiné is more formal.|Mon père est têtu comme une mule.|My father is as stubborn as a mule.
bavard/bavarde|talkative|H|B1|Teachers use it for pupils who chat in class.|Nos voisins sont très bavards.|Our neighbours are very talkative.
sensible|sensitive|H|B1|A false friend: «sensible» in English is raisonnable.|Il a la peau sensible.|He has sensitive skin.
raisonnable|sensible, reasonable|H|B1|Of people, prices and decisions.|Soyons raisonnables, rentrons.|Let's be sensible and go home.
honnête|honest|H|B1|The h is silent: un homme honnête.|Merci d'être honnête avec moi.|Thank you for being honest with me.
fou/folle|mad, crazy|H|A2|Fol before a vowel is literary. Fou de = crazy about.|Tu es fou de sortir sans manteau !|You're mad to go out without a coat!
efficace|effective, efficient|Q|B1|Covers both English words.|Ce médicament est très efficace.|This medicine is very effective.
disponible|available|F|B1|For people, rooms and products.|La chambre est disponible dès lundi.|The room is available from Monday.
évident/évidente|obvious|E|B1|Ce n'est pas évident is a common way to say «it's not easy».|Trouver un logement, ce n'est pas évident.|Finding somewhere to live isn't easy.
étonnant/étonnante|surprising, amazing|E|B1|The thing is étonnant; the person is étonné. Étonnant que + subjunctive.|C'est étonnant qu'il soit à l'heure.|It's surprising that he's on time.
agréable|pleasant|E|A2|Of people, places and weather.|La terrasse est agréable en soirée.|The terrace is pleasant in the evening.
principal/principale|main|K|B1|Masculine plural principaux. Never compared: no «plus principal».|L'entrée principale est au bout de l'allée.|The main entrance is at the end of the path.
reconnaissant/reconnaissante|grateful|F|B2|Reconnaissant à quelqu'un de quelque chose. Useful in formal letters.|Je vous suis très reconnaissante de votre aide.|I'm very grateful to you for your help.
pertinent/pertinente|relevant, apt|E|B2|A good word for essays: une remarque pertinente.|Vous posez une question pertinente.|You're asking a relevant question.
exigeant/exigeante|demanding|H|B2|Of people and jobs. Note the e after the g, which keeps it soft.|Notre chef est exigeante, mais juste.|Our boss is demanding but fair.
épanoui/épanouie|fulfilled, blooming|F|C1|First said of flowers, then of people who flourish.|Depuis son changement de métier, il est épanoui.|Since changing jobs, he has been fulfilled.
mitigé/mitigée|mixed, lukewarm|E|C1|Of reviews, results and feelings.|Les critiques sont mitigées.|The reviews are mixed.
"""
D = {"guide": GUIDE, "items": []}
for l in L.strip().splitlines():
    p = l.split("|"); assert len(p) in (7, 8), l
    w, _, f = p[0].partition("/"); it = {"w": w}
    if f: it["fem"] = f
    it.update(en=p[1], type=T[p[2]], lvl=p[3], use=p[4], ex=p[5], exEn=p[6])
    if len(p) == 8: it["latam"] = p[7]
    D["items"].append(it)
