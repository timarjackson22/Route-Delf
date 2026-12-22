"""Route DELF · Grammar hub: determiners (the articles have their own file). One line per word under its «# type»: word | English | level | use | example | its English | Québec note (optional).
All sentences are our own. Check: python3 -B tools/fr/check_gram.py determinants"""
R = lambda t, d, ex, en: {"t": t, "d": d, "ex": ex, "exEn": en}
M = lambda wrong, right, why: {"wrong": wrong, "right": right, "why": why}
def rows(text):
    typ, out = "", []
    for l in text.strip().splitlines():
        if l.startswith("# "): typ = l[2:]; continue
        p = [x.strip() for x in l.split("|")]; assert len(p) in (6, 7), l
        out.append(dict(zip(("w", "en", "lvl", "use", "ex", "exEn", "latam"), p), type=typ))
    return out

GUIDE = {
 "what": "A determiner is the little word in front of a noun: «my», «this», «some», «every». In French almost every noun needs one, and it carries the information you can hear: masculine or feminine, one or several. This page covers possessives, demonstratives, quantities, negatives and question words. Articles («le», «un», «du») have a page of their own.",
 "rules": [
  R("Almost no noun goes naked", "In speech the plural -s is silent, so «livre» and «livres» sound the same. The word in front tells the ear the number, and often the gender. That is why French puts a determiner where English has none: «I like music» is «j'aime la musique».", "Mes livres sont dans ce carton.", "My books are in this box."),
  R("One determiner is enough", "Possessives, demonstratives and articles all sit in the same place, so only one can be there: «mon ami», never «le mon ami». Words like «tout» and «autre» are the exception, because they stand beside that place: «tous mes amis», «un autre café».", "Tous mes amis habitent en ville.", "All my friends live in town."),
  R("The possessive agrees with the thing", "English «his» and «her» look at the owner. French looks at the noun that follows, as every adjective does. So «son frère» can be his brother or her brother. If it isn't clear, add «à lui» or «à elle» after the noun.", "Paul aime sa sœur et son frère.", "Paul loves his sister and his brother."),
  R("mon, ton, son before a feminine vowel", "«Ma amie» makes two vowels crash into each other, and the French ear dislikes that. So before a feminine noun that begins with a vowel or a silent h, French borrows the masculine form, whose n links: «mon amie». The noun stays feminine.", "Mon amie Léa est très patiente.", "My friend Léa is very patient."),
  R("ce, cet, cette, ces", "One set covers both «this» and «that», since the situation usually makes it plain. «Cet» is the older form with its t, kept before a masculine vowel for the sake of the link. When you must contrast, add «-ci» or «-là» to the noun.", "Cet hôtel est moins cher que cette auberge.", "This hotel is cheaper than that inn."),
  R("Quantity words end in de", "«Beaucoup» is a kind of measure, like «a kilo»: beaucoup of something. So it is followed by a bare «de», with no article, and by «d'» before a vowel. This goes for «trop», «assez», «peu», «combien» and all the measures.", "Il y a trop de voitures et peu d'arbres.", "There are too many cars and few trees."),
  R("tout and its four forms", "«Tout, toute, tous, toutes» agree with the noun and stand before the article: «toute la journée». With an article they mean «the whole» or «all the». Without one, in the singular, they mean «any»: «tout client». The plural shows a habit: «tous les jours».", "Il travaille toute la journée, tous les jours.", "He works all day, every day."),
  R("chaque is singular, plusieurs is plural", "«Chaque» takes things one by one, so its noun and verb are singular, and there is no article. «Plusieurs» and «quelques» are plural by their meaning. None of the three shows the gender, which makes them the easiest determiners in the language.", "Chaque enfant a plusieurs crayons.", "Each child has several pencils."),
  R("After pas, use de", "In a negative sentence, «un», «une», «du» and «des» become «de»: a zero quantity behaves like a quantity word. «Aucun» goes further and means «not a single one»; it needs «ne» but refuses «pas», since it is already negative.", "Je n'ai pas de monnaie, je n'ai aucun billet.", "I have no change, I haven't got a single note."),
  R("quel asks and exclaims", "«Quel» goes with a noun and agrees in all four forms, though they sound the same. It asks «which» or «what», and it exclaims with no article: «quelle chance !». English adds «a» there, «what a…», and French doesn't.", "Quelle heure est-il ? Quelle surprise !", "What time is it? What a surprise!")],
 "mistakes": [
  M("ma amie", "mon amie", "Before a vowel, the feminine takes mon, ton, son."),
  M("beaucoup des gens", "beaucoup de gens", "A quantity word is followed by plain de."),
  M("chaque jours", "chaque jour", "chaque is always singular."),
  M("ce homme", "cet homme", "Before a vowel or a silent h, masculine ce becomes cet."),
  M("Elle aime sa mari.", "Elle aime son mari.", "The possessive follows the noun's gender, not the owner's."),
  M("leurs maison", "leur maison", "One house, so no s, even if several people own it."),
  M("Je n'ai pas aucune idée.", "Je n'ai aucune idée.", "aucun is already negative: ne, but no pas."),
  M("Quelle une surprise !", "Quelle surprise !", "No article after quel in an exclamation.")]}

ITEMS = rows("""
# possessive
mon | my (masculine; or before a vowel) | A1 | Before a masculine noun, and before a feminine one that starts with a vowel or a silent h: «mon école». | Mon frère habite à Lille. | My brother lives in Lille.
ma | my (feminine) | A1 | Before a feminine noun that starts with a consonant. Before a vowel use «mon». | Ma mère travaille à l'hôpital. | My mother works at the hospital.
mes | my (plural) | A1 | For any plural noun, both genders. You hear a z before a vowel: «mes amis». | Mes parents arrivent demain. | My parents arrive tomorrow.
ton | your (friendly, masculine; or before a vowel) | A1 | For someone you call «tu». Also before a feminine vowel: «ton adresse». | Ton café est froid. | Your coffee is cold.
ta | your (friendly, feminine) | A1 | For someone you call «tu», before a feminine noun with a consonant. | Où est ta voiture ? | Where's your car?
tes | your (friendly, plural) | A1 | For someone you call «tu», before any plural noun. | N'oublie pas tes clés ! | Don't forget your keys!
son | his, her, its (masculine; or before a vowel) | A1 | Looks at the noun, not the owner: «son père» is his father or her father. | Elle promène son chien le matin. | She walks her dog in the morning.
sa | his, her, its (feminine) | A1 | «Sa chambre» can be his room or hers. Before a vowel use «son». | Il range sa chambre. | He's tidying his room.
ses | his, her, its (plural) | A1 | Said like «ces» (these): only the meaning helps you spell it. | Elle téléphone à ses enfants. | She's phoning her children.
notre | our (singular) | A1 | One form for both genders. No circumflex, unlike «le nôtre». | Notre rue est très calme. | Our street is very quiet.
nos | our (plural) | A1 | Plural of «notre». The z is heard before a vowel: «nos amis». | Nos voisins font une fête. | Our neighbours are having a party.
votre | your (polite or several people, singular) | A1 | For someone you call «vous», one thing owned. | Votre table est prête, monsieur. | Your table is ready, sir.
vos | your (polite or several people, plural) | A1 | For someone you call «vous», several things owned. | Je peux voir vos papiers ? | May I see your papers?
leur | their (singular) | A2 | Several owners, one thing. No feminine form. Don't mix it up with the pronoun «leur», «to them». | Ils vendent leur maison. | They're selling their house.
leurs | their (plural) | A2 | Several owners, several things. The s is only heard before a vowel. | Les élèves ouvrent leurs livres. | The pupils open their books.
mon propre | my own | B1 | «Propre» before the noun means «own»; after it, «clean»: «ma chemise propre». It agrees. | Elle a créé sa propre entreprise. | She set up her own company.
# demonstrative
ce | this, that (masculine) | A1 | Before a masculine noun with a consonant. It covers both «this» and «that». | Ce pull est trop petit. | This jumper is too small.
cet | this, that (masculine before a vowel) | A1 | Same meaning as «ce», before a vowel or a silent h. Said like «cette». | Cet été, nous restons ici. | This summer we're staying here.
cette | this, that (feminine) | A1 | «Cette nuit» can be last night or tonight: the tense tells you. | J'aime beaucoup cette couleur. | I like this colour a lot.
ces | these, those | A1 | One plural for both genders. Said like «ses» (his, her). | Ces fleurs sentent bon. | These flowers smell good.
ce …-ci | this … here | A2 | Added to the noun with a hyphen, to contrast or to say «these days»: «ces jours-ci». | Ce train-ci va à Dijon. | This train goes to Dijon.
ce …-là | that … there | A2 | The other one, or a past moment: «ce jour-là» = that day. Common in stories. | Ce soir-là, il neigeait. | That evening, it was snowing.
# quantity
beaucoup de | a lot of, many, much | A1 | With things you count and things you don't. No article after «de», and never «très beaucoup». | Elle a beaucoup de travail. | She has a lot of work.
un peu de | a little | A1 | For things you don't count: «un peu de sel». With things you count, use «quelques». | Je voudrais un peu de lait. | I'd like a little milk.
peu de | few, little | A2 | Means «not much», with a negative feeling; «un peu de» is positive. | Il y a peu de monde ce matin. | There aren't many people this morning.
trop de | too much, too many | A1 | «Trop» already means «too much»: don't add «beaucoup» after it. | Tu mets trop de sucre ! | You're putting in too much sugar!
assez de | enough | A2 | Goes before the noun, as in English: «assez de temps». After an adjective English turns round; French doesn't. | Nous avons assez de chaises. | We have enough chairs.
plus de | more | A2 | «More», with the s often heard. With «ne» it means «no more» and the s is silent: «je n'ai plus de pain». | Il faut plus de lumière ici. | We need more light here.
moins de | less, fewer | A2 | One word for both «less» and «fewer». «Than» is «que», but «de» before a number: «moins de dix euros». | Je mange moins de viande qu'avant. | I eat less meat than before.
autant de | as much, as many | B1 | Followed by «que» to compare. For adjectives use «aussi». | Il a autant de patience que toi. | He has as much patience as you.
tant de | so much, so many | B1 | Stronger and a little more literary than «tellement de». «Que» introduces the result. | Il y avait tant de bruit que je suis parti. | There was so much noise that I left.
tellement de | so much, so many | B1 | The everyday «so many», in speech and writing. «Que» introduces the result: «tellement de bruit que…». | J'ai tellement de choses à te dire ! | I have so many things to tell you!
la plupart de | most of | B1 | With «les» → «la plupart des», and a plural verb. One exception: «la plupart du temps». | La plupart des magasins ferment à dix-neuf heures. | Most shops close at seven p.m.
la moitié de | half (of) | A2 | The article stays after «de»: «la moitié du gâteau», «la moitié des gens». | J'ai déjà lu la moitié du livre. | I've already read half the book.
une dizaine de | about ten | A2 | -aine makes a number approximate: «une vingtaine», «une centaine». «De» follows. | Il reste une dizaine de places. | There are about ten seats left.
quelques | a few, some | A2 | A small number of things you can count. It never takes «de». | Je pars quelques jours à la mer. | I'm going to the seaside for a few days.
plusieurs | several | A2 | More than two; always plural and the same for both genders. No «de» after it. | Elle parle plusieurs langues. | She speaks several languages.
différents | various, several | B1 | Before a plural noun it means «various»; after it, «not the same». Feminine: «différentes». | Nous avons visité différents quartiers. | We visited various neighbourhoods.
divers | various | B2 | A more formal «différents». Feminine: «diverses». Before the noun, with no article. | Diverses raisons expliquent ce choix. | Various reasons explain this choice.
bien des | a good many | B2 | Slightly formal «many». Unlike «beaucoup de», it keeps the article: «bien des gens». | Bien des gens partagent cet avis. | A good many people share this view.
un tas de | loads of | B1 | Familiar: fine with friends, not in a letter. The original meaning is «a heap of». | J'ai un tas de choses à faire. | I've got loads of things to do. | In Quebec you will also hear «plein de» and «une gang de» for a group of people.
nombre de | a great many | C1 | Written style, with no article and a plural verb. | Nombre de lecteurs ont écrit au journal. | A great many readers wrote to the newspaper.
maint | many a | C2 | Literary, except in the set phrase «à maintes reprises» (time and again). | Je l'ai prévenu à maintes reprises. | I warned him time and again.
# totality
tout | all, the whole, any (masculine) | A1 | Before the article: «tout le temps». Without an article: «any», in general statements. | Il a mangé tout le gâteau. | He ate the whole cake.
toute | all, the whole, any (feminine) | A1 | «Toute la famille», «toute la journée». The t at the end is heard. | Il a plu toute la nuit. | It rained all night.
tous les | all the, every (masculine) | A1 | With a time word it means «every»: «tous les matins». The s of «tous» is silent here. | Je cours tous les matins. | I run every morning.
toutes les | all the, every (feminine) | A1 | «Toutes les deux heures» = every two hours, where English also says «every». | Le bus passe toutes les dix minutes. | The bus comes every ten minutes.
chaque | each, every | A1 | Always singular, no article. It stresses each one alone; «tous les» stresses the habit. | Chaque chambre a une salle de bains. | Each room has a bathroom.
l'ensemble de | all of, the whole | B2 | Neutral and formal, common in reports. The article stays after «de». The verb is usually singular. | L'ensemble du personnel a reçu une prime. | All the staff received a bonus.
# negative
pas de | no, not any | A1 | «Un», «du» and «des» become «de» after «pas», except with «être»: «ce n'est pas un problème». | Il n'y a pas de bus le dimanche. | There are no buses on Sundays.
aucun | no, not a single (masculine) | A2 | With «ne», without «pas». Always singular in everyday use. | Il n'a aucun ami dans cette ville. | He has no friends in this town.
aucune | no, not a single (feminine) | A2 | «Aucune idée !» alone is the everyday «no idea!». | Je n'ai aucune envie de sortir. | I have no desire to go out.
nul | no, not any | C1 | Formal, with «ne»; feminine «nulle». After a noun it means «useless» or «hopeless». | Nul besoin de réserver : il y a de la place. | No need to book: there's room.
# question & exclamation
quel | which, what (masculine) | A1 | Agrees with its noun. In exclamations there is no article: «quel temps !». | Quel jour sommes-nous ? | What day is it?
quelle | which, what (feminine) | A1 | Said exactly like «quel». «Quelle heure», «quelle taille». | Quelle est votre adresse ? | What's your address?
quels | which, what (masculine plural) | A2 | A z is heard before a vowel: «quels amis». | Quels sports est-ce que tu pratiques ? | Which sports do you do?
quelles | which, what (feminine plural) | A2 | Feminine plural; the same sound again. | Quelles langues parlez-vous ? | Which languages do you speak?
combien de | how many, how much | A1 | For both «many» and «much». No article after «de». | Combien de frères as-tu ? | How many brothers do you have?
que de | what a lot of, so many | B2 | An exclamation about quantity. Written or slightly literary. | Que de monde sur la place ! | What a lot of people on the square!
# indefinite
un autre | another, a different | A1 | «One more» or «a different one». Plural: «d'autres», not «des autres». | Vous voulez un autre café ? | Would you like another coffee?
l'autre | the other | A1 | «L'autre jour» = the other day. Plural: «les autres». | La gare est de l'autre côté. | The station is on the other side.
d'autres | other, more | A2 | Plural of «un autre»: «des» shortens to «d'» before «autres». | Avez-vous d'autres questions ? | Do you have any other questions?
le même | the same | A2 | Agrees: «la même», «les mêmes». Compare with «que»: «le même que toi». | Nous avons le même âge. | We're the same age.
certains | some, certain (masculine) | B1 | Some but not all; no article. In the singular, «un certain» stays vague. | Certains jours, je travaille chez moi. | Some days I work from home.
certaines | some, certain (feminine) | B1 | Feminine of «certains». After the noun, «certain» means «sure». | Certaines plantes n'aiment pas le soleil. | Some plants don't like the sun.
n'importe quel | any (at all) | B1 | It doesn't matter which. Only «quel» agrees: «n'importe quelle heure». | Tu peux m'appeler à n'importe quelle heure. | You can call me at any time.
un tel | such a | B1 | The article comes first, unlike English: «une telle chance». Plural: «de tels», «de telles». | Je n'ai jamais vu une telle foule. | I've never seen such a crowd.
quelque | some | C1 | In the singular it is formal: «quelque temps» (some time), «quelque part» (somewhere). | Il a vécu quelque temps au Maroc. | He lived in Morocco for some time.
quelconque | some … or other, any | C1 | Goes after the noun, with «un». With «très» it is an adjective meaning «ordinary». | Il cherche un prétexte quelconque pour partir. | He's looking for some excuse or other to leave.
""")
D = {"guide": GUIDE, "items": ITEMS}
