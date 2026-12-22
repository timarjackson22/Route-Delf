"""Route DELF · Grammar hub: numbers. One line per word under its «# type»: word | English | level | use | example | its English | Québec note (optional).
All sentences are our own. Check: python3 -B tools/fr/check_gram.py nombres"""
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
 "what": "Numbers count things, put them in order, divide them and give prices, dates and times. French numbers are regular up to sixty-nine; then France and Quebec start to add and multiply: seventy is «sixty-ten», eighty is «four twenties». Learn to hear them, because prices and phone numbers are said fast. In Belgium and Switzerland, part of the system is simpler.",
 "rules": [
  R("un becomes une", "«Un» is the only small number with a feminine, because it is also the article «a». The change stays when it ends a longer number: «vingt et une pages». All the others, «deux», «trois», «dix», never change with the gender.", "J'ai lu vingt et une pages.", "I read twenty-one pages."),
  R("The word et, and the hyphens", "Traditionally «et» links only the ones: vingt et un, trente et un… up to soixante et onze. Other numbers below a hundred take a hyphen: «vingt-deux». Since the 1990 spelling reform you may put hyphens everywhere, «vingt-et-un», so both spellings are right today.", "Il a trente et un ans et elle, trente-deux.", "He's thirty-one and she's thirty-two."),
  R("Seventy to ninety-nine", "People once counted by twenties as well as by tens, and France kept a piece of that system. So seventy is sixty plus ten, eighty is four twenties, and ninety is four twenties plus ten. The units run on: soixante et onze, soixante-douze, quatre-vingt-onze, quatre-vingt-douze.", "Ma grand-mère a quatre-vingt-douze ans.", "My grandmother is ninety-two."),
  R("septante, huitante, nonante", "These words simply continue the pattern of «soixante». Belgium and Switzerland use «septante» and «nonante» every day. «Huitante» belongs to some Swiss cantons, such as Vaud; Belgium and Geneva say «quatre-vingts». Nobody will be confused if you use the French forms there.", "À Bruxelles, le menu coûte nonante euros.", "In Brussels, the set menu costs ninety euros."),
  R("The s of quatre-vingts and cents", "«Vingt» and «cent» take an s when they are multiplied and nothing follows, because then they behave like nouns: four twenties, three hundreds. Another number after them removes it: «quatre-vingt-trois», «trois cent dix». «Mille» never takes an s.", "Il y a trois cents places, dont deux cent dix sont prises.", "There are three hundred seats, two hundred and ten of which are taken."),
  R("cent and mille have no «one»", "English says «a hundred» and «one thousand»; French says just «cent» and «mille», because the word is already the number. There is no «et» after them either. But «million» and «milliard» are nouns: they need «un», a plural s, and «de» before what you count.", "La ville a un million d'habitants.", "The city has a million inhabitants."),
  R("The comma and the space", "French writes decimals with a comma, «3,5», and separates thousands with a space, «12 000». It is the reverse of the English habit, so a point can mislead people. Read the comma aloud: «trois virgule cinq». A price reads «trois euros cinquante».", "Ce sac pèse 3,5 kilos.", "This bag weighs 3.5 kilos."),
  R("Dates use plain numbers", "English needs «the fourteenth»; French says «le quatorze», with a simple number. Only the first day of the month is an ordinal, «le premier», because it marks the beginning. The day comes before the month, so 03/04 is the third of April.", "Mon anniversaire est le premier mai et le tien, le deux.", "My birthday is on the first of May and yours is on the second."),
  R("Making ordinals", "Add «-ième» to the number, after dropping a final e: «quatre», «quatrième». «Cinq» gains a u and «neuf» changes its f to v, to keep the sound easy. «Premier» is a separate word, but «vingt et unième» is regular. In short form: 1er, 1re, 2e, 3e.", "Nous habitons au cinquième étage.", "We live on the fifth floor."),
  R("Final consonants that wake up", "«Six» and «dix» end in an s sound alone, lose it before a consonant, and link with a z before a vowel: «six», «six jours», «six ans». The consonant was once always pronounced, then faded where the next word began with another. «Huit» loses its t before a consonant too.", "Le magasin ouvre dans dix jours, à dix heures.", "The shop opens in ten days, at ten o'clock."),
  R("Fractions and approximate numbers", "Below a half, fractions look like ordinals: «un cinquième». Only «demi», «tiers» and «quart» are special, because people used them daily at the market. Add «-aine» to a round number and it becomes a noun meaning «about»: «une vingtaine de personnes», always with «de».", "Un tiers de la classe est absent.", "A third of the class is absent.")],
 "mistakes": [
  M("un cent euros", "cent euros", "cent and mille take no «one»."),
  M("deux milles euros", "deux mille euros", "mille never takes an s."),
  M("un million euros", "un million d'euros", "million is a noun, so de follows."),
  M("le quatorzième juillet", "le quatorze juillet", "Only the first of the month is an ordinal."),
  M("Je suis vingt ans.", "J'ai vingt ans.", "Age takes avoir."),
  M("quatre-vingts-trois", "quatre-vingt-trois", "The s goes when a number follows."),
  M("Ça coûte 4.50 euros.", "Ça coûte 4,50 euros.", "A decimal takes a comma."),
  M("les premiers deux jours", "les deux premiers jours", "The number goes before premier and dernier."),
  M("l'onze mai", "le onze mai", "No shortening before onze or huit.")]}

ITEMS = rows("""
# cardinal
zéro | zero, nought | A1 | Also «nil» in sport: «deux à zéro». It is a noun with a plural: «trois zéros». | Il fait zéro degré ce matin. | It's zero degrees this morning.
un / une | one | A1 | The only small number with a feminine. In a phone number, always «un». | Je prends une baguette et un croissant. | I'll have one baguette and one croissant.
deux | two | A1 | The x is silent, but links as a z before a vowel: «deux heures». | Nous avons deux chats. | We have two cats.
trois | three | A1 | The s is silent, but links as a z: «trois ans». The oi sounds like «wa». | Le bus arrive dans trois minutes. | The bus is coming in three minutes.
quatre | four | A1 | Never takes an s, whatever follows. In quick speech the end nearly disappears: «quat' jours». | La table a quatre chaises. | The table has four chairs.
cinq | five | A1 | The q is said as a k; before a consonant many people drop it: «cinq minutes». | Il me faut cinq œufs. | I need five eggs.
six | six | A1 | Three sounds: «siss» alone, «si» before a consonant, «siz» before a vowel. | Ma fille a six ans. | My daughter is six.
sept | seven | A1 | The p is silent, the t is heard: say «set». | La semaine a sept jours. | The week has seven days.
huit | eight | A1 | The t is silent before a consonant. No shortening before it: «le huit». | Rendez-vous à huit heures ! | Meet at eight o'clock!
neuf | nine | A1 | The f becomes a v in «neuf heures» and «neuf ans». «Neuf» also means «brand new». | Il est neuf heures et quart. | It's a quarter past nine.
dix | ten | A1 | Behaves like «six»: «diss», «di», «diz». | Ça fait dix euros. | That's ten euros.
onze | eleven | A1 | No shortening and no link before it: «le onze», «les onze joueurs». | Une équipe de foot a onze joueurs. | A football team has eleven players.
douze | twelve | A1 | For the time, «midi» and «minuit» are more usual than «douze heures». | L'année a douze mois. | The year has twelve months.
treize | thirteen | A1 | From 11 to 16 the ending is -ze. Listen for the r, to tell it from «seize». | Mon neveu a treize ans. | My nephew is thirteen.
quatorze | fourteen | A1 | Built on «quatre», but the r has moved: quatorze. | Le musée ferme dans quatorze minutes. | The museum closes in fourteen minutes.
quinze | fifteen | A1 | «Quinze jours» is the usual way to say «two weeks». | Je pars en vacances dans quinze jours. | I'm going on holiday in two weeks.
seize | sixteen | A1 | The last of the -ze numbers. From 17 you add: dix-sept. | Il y a seize élèves dans la classe. | There are sixteen pupils in the class.
dix-sept | seventeen | A1 | Ten-seven. The x is said as an s: «diss-set». | Le train part à dix-sept heures. | The train leaves at five p.m.
dix-huit | eighteen | A1 | Ten-eight. The x links as a z: «diz-huit». | En France, on est majeur à dix-huit ans. | In France, you come of age at eighteen.
dix-neuf | nineteen | A1 | Ten-nine. The x is said as a z: «diz-neuf». | Le magasin ferme à dix-neuf heures. | The shop closes at seven p.m.
vingt | twenty | A1 | The g and t are silent alone, but the t is heard in 21 to 29 and before a vowel. | J'ai vingt minutes de pause. | I have a twenty-minute break.
vingt et un | twenty-one | A1 | «Et» for the ones. Feminine: «vingt et une». The spelling «vingt-et-un» is also correct. | Mon cousin fête ses vingt et un ans samedi. | My cousin is celebrating his twenty-first birthday on Saturday.
trente | thirty | A1 | Both t's are heard. «Trente et un», then «trente-deux» and so on. | Il fait trente degrés à l'ombre. | It's thirty degrees in the shade.
quarante | forty | A1 | The qu is a plain k: «ka-rant». | Le trajet dure quarante minutes. | The journey takes forty minutes.
cinquante | fifty | A1 | Useful for prices: «deux euros cinquante». | Il y a cinquante invités au mariage. | There are fifty guests at the wedding.
soixante | sixty | A1 | The x is said as an s: «swa-sant». It is the base for 60 to 79 in France. | Une heure a soixante minutes. | An hour has sixty minutes.
soixante-dix | seventy (France, Quebec) | A1 | Sixty-ten. The units go on from eleven: 72 is «soixante-douze». | Mon père a soixante-dix ans. | My father is seventy.
soixante et onze | seventy-one | A2 | The last number with «et». 81 and 91 have none. | Elle habite au numéro soixante et onze. | She lives at number seventy-one.
quatre-vingts | eighty | A1 | Four twenties. The s goes when a number follows: «quatre-vingt-deux». | Ce manteau coûte quatre-vingts euros. | This coat costs eighty euros.
quatre-vingt-un | eighty-one | A2 | No «et», and the t of «vingt» stays silent. | Mon grand-père a quatre-vingt-un ans. | My grandfather is eighty-one.
quatre-vingt-dix | ninety (France, Quebec) | A1 | Four-twenty-ten. 91 is «quatre-vingt-onze», 99 is «quatre-vingt-dix-neuf». | La route est limitée à quatre-vingt-dix. | The road has a ninety kilometre limit.
cent | a hundred | A1 | No «un» before it. An s when multiplied with nothing after: «deux cents». | Il y a cent mètres jusqu'à la plage. | It's a hundred metres to the beach.
cent un | a hundred and one | A2 | No «et» after «cent», and the t is not linked before «un». | Ce livre a cent une pages. | This book has a hundred and one pages.
deux cents | two hundred | A2 | With an s here, but «deux cent dix» without it. | L'hôtel a deux cents chambres. | The hotel has two hundred rooms.
mille | a thousand | A1 | No «un» before it and never an s. In figures, a space: 2 000. | Mon loyer est de mille euros. | My rent is a thousand euros.
dix mille | ten thousand | A2 | Built as in English. Put a space, not a comma: 10 000. | Le stade a dix mille places. | The stadium has ten thousand seats.
un million | a million | A2 | A noun: «un», an s in the plural, and «de» before what you count. | Deux millions de personnes habitent ici. | Two million people live here.
un milliard | a billion | B1 | A thousand millions. A trap: the French word «billion» means a trillion. | Le projet coûte un milliard d'euros. | The project costs a billion euros.
# Belgium & Switzerland
septante | seventy | A2 | The normal word in Belgium and in Switzerland. The units are regular: «septante et un», «septante-deux». | À Liège, mon oncle vient de fêter ses septante ans. | In Liège, my uncle has just celebrated his seventieth birthday.
huitante | eighty | B1 | Only in some Swiss cantons, such as Vaud. Belgium and Geneva say «quatre-vingts». | À Lausanne, le billet coûte huitante francs. | In Lausanne, the ticket costs eighty francs.
nonante | ninety | A2 | Used in both Belgium and Switzerland: «nonante et un», «nonante-neuf». | Le bus nonante-deux passe devant la gare de Namur. | The number ninety-two bus goes past Namur station.
# ordinal
premier | first | A1 | Feminine «première». In dates only for the first of the month. Short: 1er, 1re. | C'est mon premier jour de travail. | It's my first day at work.
deuxième | second | A1 | The everyday «second». The x is said as a z. Short: 2e. | Prenez la deuxième rue à droite. | Take the second street on the right.
second | second | B1 | Feminine «seconde». Often preferred when there are only two. The c is said as a g. | Elle voyage en seconde classe. | She travels second class.
troisième | third | A1 | «Trois» + «-ième». «Le troisième âge» = senior citizens. | Notre bureau est au troisième étage. | Our office is on the third floor.
quatrième | fourth | A2 | The e of «quatre» drops. | C'est la quatrième fois que je t'appelle ! | It's the fourth time I've called you!
cinquième | fifth | A2 | A u is added after the q. | Il a fini cinquième de la course. | He finished fifth in the race.
neuvième | ninth | A2 | The f of «neuf» becomes a v, in writing as well as in sound. | Elle est au neuvième mois de grossesse. | She's in the ninth month of pregnancy.
dixième | tenth | A2 | The x is said as a z. It also means «a tenth». | Nous fêtons notre dixième anniversaire de mariage. | We're celebrating our tenth wedding anniversary.
vingtième | twentieth | B1 | Centuries use ordinals: «le vingtième siècle», written XXe in Roman figures. | Cette maison date du vingtième siècle. | This house dates from the twentieth century.
vingt et unième | twenty-first | B1 | «Premier» is never used inside a longer number. | Nous vivons au vingt et unième siècle. | We live in the twenty-first century.
centième | hundredth | B1 | From «cent». It also means «a hundredth», in sport for instance. | C'est la centième représentation de la pièce. | It's the hundredth performance of the play.
énième | umpteenth | B2 | From the letter n. Shows you've had enough. | Il a raconté son histoire pour la énième fois. | He told his story for the umpteenth time.
dernier | last | A1 | Feminine «dernière». Before the noun: the last of a series; after: just past, «lundi dernier». | C'est le dernier bus. | It's the last bus.
avant-dernier | last but one | B1 | Feminine «avant-dernière». Only «dernier» changes. | Je descends à l'avant-dernier arrêt. | I get off at the last stop but one.
# fraction
un demi | a half | A2 | Before a noun, «demi-» never changes: «une demi-heure». After «et» it agrees: «une heure et demie». | Un demi et un quart font trois quarts. | A half and a quarter make three quarters.
une demi-heure | half an hour | A1 | Joined with a hyphen, with no e on «demi». | Le film commence dans une demi-heure. | The film starts in half an hour.
la moitié | half | A2 | The noun for half of something: «la moitié de…». It ends in -é, but it is feminine. | Elle a mangé la moitié de la pizza. | She ate half the pizza.
un tiers | a third | B1 | Always with an s; not related in form to «troisième». «Les deux tiers» = two thirds. | Un tiers des places est encore libre. | A third of the seats are still free.
un quart | a quarter | A2 | «Trois quarts» takes an s. In time: «et quart», «moins le quart», «un quart d'heure». | Je t'attends depuis un quart d'heure. | I've been waiting for you for a quarter of an hour.
un cinquième | a fifth | B1 | From here on, the fraction looks like the ordinal: «deux cinquièmes». | Un cinquième des clients paie en espèces. | A fifth of the customers pay in cash.
un dixième | a tenth | B1 | Useful for exact times and measures. | Elle a gagné d'un dixième de seconde. | She won by a tenth of a second.
# decimal & percentage
virgule | point (in a decimal) | A2 | Read «2,5» as «deux virgule cinq». French has no decimal point. | Le bébé pèse trois virgule deux kilos. | The baby weighs three point two kilos.
pour cent | per cent | A2 | Two words. In figures, a space goes before the sign: 20 %. | Il y a vingt pour cent de réduction. | There's twenty per cent off.
un pourcentage | a percentage | B1 | The noun, in one word; the figure is said with «pour cent». | Quel pourcentage de votre salaire va au loyer ? | What percentage of your salary goes on rent?
un sur deux | one in two | B1 | «Sur» gives a proportion, and a mark: «quinze sur vingt» = 15 out of 20. | Un Français sur deux part en été. | One French person in two goes away in summer.
en moyenne | on average | B1 | Goes with figures, at the start or just after the verb. | Je dors sept heures en moyenne. | I sleep seven hours on average.
# approximate
une dizaine | about ten | A2 | The x of «dix» becomes z. «De» follows. | Une dizaine de personnes attendent dehors. | About ten people are waiting outside.
une douzaine | a dozen | A2 | Exactly twelve for eggs and oysters, otherwise about twelve. | Je voudrais une douzaine d'œufs. | I'd like a dozen eggs.
une quinzaine | about fifteen; a fortnight | B1 | «Une quinzaine de jours» = about two weeks. | Je serai absent une quinzaine de jours. | I'll be away for about two weeks.
une vingtaine | about twenty | B1 | You can only do this with round numbers and a few others, never with 17 or 23. | Il a une vingtaine d'années. | He's about twenty.
une trentaine | about thirty | B1 | «La trentaine» with «la» is an age: one's thirties. | Le village est à une trentaine de kilomètres. | The village is about thirty kilometres away.
une centaine | about a hundred | B1 | Plural for large crowds: «des centaines de». | Une centaine de lettres sont arrivées. | About a hundred letters have arrived.
un millier | about a thousand | B1 | The noun of «mille», which can't be plural itself: «des milliers de». | Des milliers d'oiseaux passent l'hiver ici. | Thousands of birds spend the winter here.
environ | about, approximately | A2 | Before or after the figure: «environ dix», «dix environ». | Le trajet dure environ deux heures. | The journey takes about two hours.
à peu près | roughly, more or less | B1 | More conversational than «environ». | Il gagne à peu près la même chose que moi. | He earns roughly the same as me.
# multiple
une fois | once | A1 | «Fois» counts occasions: «deux fois», «trois fois par semaine». «Le temps» is never used for this. | Je nage une fois par semaine. | I swim once a week.
deux fois | twice; two times | A1 | For multiplying too: «deux fois trois font six». For comparing: «deux fois plus cher». | Cette ville est deux fois plus grande. | This city is twice as big.
double | double | A2 | «Le double de» = twice as much as. The verb is «doubler». | J'ai payé le double du prix normal. | I paid double the normal price.
triple | triple | B1 | «Le triple de» = three times as much as. | Son nouveau loyer est le triple de l'ancien. | Her new rent is three times the old one.
une paire | a pair | A2 | For things that go in twos: shoes, socks, gloves. Trousers are just «un pantalon», with no pair. | J'ai besoin d'une paire de gants. | I need a pair of gloves.
les deux | both | A2 | «Tous les deux» for people: «ils viennent tous les deux». No separate word for «both». | Thé ou café ? J'aime les deux. | Tea or coffee? I like both.
par deux | in twos, in pairs | B1 | «Par» + a number shows how a group is divided: «par trois», «par dizaines». | Les enfants marchent par deux. | The children are walking in twos.
# price & measure
un euro | a euro | A1 | Takes an s in the plural. Said with a link: «deux-z-euros». In writing the sign follows: 5 €. | Un café à un euro, c'est rare ! | A coffee for one euro is rare! | The money is the dollar, and the sign also comes after: «5 $». People familiarly say «une piastre».
trois euros cinquante | three euros fifty | A1 | Say the word «euros» where the comma is written: 3,50 €. Leave out «centimes». | Le sandwich coûte trois euros cinquante. | The sandwich costs three euros fifty.
un centime | a cent | A2 | A hundredth of a euro or of a Swiss franc. «Je n'ai pas un centime» = I'm broke. | Il manque dix centimes. | It's ten cents short. | A cent is «un cent», or «une cenne» in everyday speech.
un kilo | a kilo | A1 | «Un kilo de», with no article after «de». Half a kilo: «une livre», or «un demi-kilo». | Un kilo de tomates, s'il vous plaît. | A kilo of tomatoes, please. | Food is often priced by the pound: «une livre» is then 454 grams, not 500.
un mètre soixante | one metre sixty | A2 | Height: «je mesure 1,60 m». The word «mètre» goes where the comma is. | Ma sœur mesure un mètre soixante. | My sister is one metre sixty tall. | Many people still give their height in feet and inches: «cinq pieds trois».
au carré | squared | B2 | «Mètre carré» for areas: «quarante mètres carrés». «Trois au carré» = three squared. | Cinq au carré égale vingt-cinq. | Five squared equals twenty-five.
un chiffre | a figure, a digit | A2 | One of the signs from 0 to 9. The whole quantity is «un nombre». «Un numéro» is for a phone or a house. | Le code a quatre chiffres. | The code has four digits.
# date & time
le premier mai | the first of May | A1 | The only ordinal in dates. Written «le 1er mai», and months take no capital. | Le premier mai, tout est fermé. | On the first of May everything is closed.
le quinze août | the fifteenth of August | A1 | «Le» + a plain number + the month. No «on» and no «of». | Nous partons le quinze août. | We're leaving on the fifteenth of August.
deux mille vingt-six | 2026 | A2 | Years are read as whole numbers, not in two halves. «In» is «en»: «en 2026». | Elle finira ses études en deux mille vingt-six. | She'll finish her studies in 2026.
dix-neuf cent | nineteen hundred (in years) | B1 | Years of the last century can be read two ways: «mille neuf cent…» or «dix-neuf cent…». | Il est né en dix-neuf cent soixante. | He was born in nineteen sixty.
les années quatre-vingt | the eighties | B1 | No s on «quatre-vingt» here, because it means «the years numbered eighty». | J'adore la musique des années quatre-vingt. | I love the music of the eighties.
quatorze heures trente | 2.30 p.m. | A1 | The 24-hour clock is normal for trains, work and shops. Written 14 h 30. | La réunion est à quatorze heures trente. | The meeting is at two thirty p.m.
huit jours | a week | A2 | People count both ends, so a week is «eight days» and a fortnight «quinze jours». | Je reviens dans huit jours. | I'll be back in a week.
""")
D = {"guide": GUIDE, "items": ITEMS}
