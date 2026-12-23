"""Route DELF: Grammar hub, nouns. D = {"guide", "items"} (CONTENT_BRIEFS.md, section 8). Check: python3 -B tools/fr/check_gram.py noms
_N: theme -> one noun per line, commonest first in its level:
word | gender | plural (empty = regular, - = not used in the plural) | level | English | use | example | its English | Québec note (optional)
The list is ordered by level, then one noun from each theme in turn, so that everyday words of every theme come first."""
_N = {}
_N["people & family"] = """
homme | m | | A1 | man | The h is silent, so elide and link: l'homme, un‿homme. | Cet homme est mon voisin. | That man is my neighbour.
femme | f | | A1 | woman; wife | Said «fam». «Ma femme» is my wife, «une femme» a woman. | Sa femme travaille à l'hôpital. | His wife works at the hospital.
enfant | mf | | A1 | child | One form for both: un enfant, une enfant. | Ils ont trois enfants. | They have three children.
ami | m | | A1 | friend | Feminine «amie», same sound. Before a vowel use «mon» even for a woman: mon amie. | Mon ami Karim habite à Tunis. | My friend Karim lives in Tunis.
mère | f | | A1 | mother | Children say «maman». | Ma mère parle quatre langues. | My mother speaks four languages.
père | m | | A1 | father | Children say «papa». | Son père est boulanger. | Her father is a baker.
frère | m | | A1 | brother | «Un demi-frère» is a half-brother or a stepbrother. | J'ai un frère et deux sœurs. | I have one brother and two sisters.
sœur | f | | A1 | sister | The œu is one sound, as in «leur». | Ma sœur est plus jeune que moi. | My sister is younger than me.
fils | m | fils | A1 | son | Said «fiss»: the l is silent and the s is heard. | Leur fils apprend à lire. | Their son is learning to read.
fille | f | | A1 | girl; daughter | With a possessive it is a daughter (ma fille), with un / des usually a girl. | Cette petite fille s'appelle Inès. | This little girl is called Inès.
garçon | m | | A1 | boy | The ç keeps the s sound before o. To call a waiter say «s'il vous plaît», not «garçon». | Le garçon joue dehors. | The boy is playing outside.
personne | f | | A1 | person | Always feminine, even for a man: une personne importante. «Ne … personne» means nobody. | Il y a dix personnes dans la salle. | There are ten people in the room.
gens | m-pl | | A1 | people | Always plural: les gens sont, never «est». You can't count with it: say trois personnes. | Les gens sont gentils ici. | People are kind here.
famille | f | | A1 | family | Takes a singular verb: ma famille est grande. | Toute la famille mange ensemble. | The whole family eats together.
parent | m | | A1 | parent; relative | «Mes parents» = mother and father; «des parents» can also be relatives. | Mes parents habitent à la campagne. | My parents live in the country.
voisin | m | | A2 | neighbour | Feminine «voisine»: the n is heard there. | Le voisin arrose nos plantes. | The neighbour waters our plants.
mari | m | | A1 | husband | «Un marié» is a bridegroom: don't mix them up. | Son mari adore cuisiner. | Her husband loves cooking.
bébé | m | | A1 | baby | Masculine for boys and girls alike: «Le bébé est content», even for a girl. | Le bébé dort enfin. | The baby is asleep at last.
grand-mère | f | grands-mères | A1 | grandmother | No e on grand. Children say «mamie». | Ma grand-mère fait du vélo. | My grandmother cycles.
grand-père | m | grands-pères | A1 | grandfather | Children say «papi». | Mon grand-père raconte des histoires. | My grandfather tells stories.
cousin | m | | A2 | cousin | Feminine «cousine». | Mes cousins viennent du Mali. | My cousins come from Mali.
adulte | mf | | A2 | adult | Also an adjective: l'âge adulte. | L'entrée coûte dix euros pour un adulte. | It costs ten euros for an adult to get in.
oncle | m | | A2 | uncle | Children say «tonton». | Mon oncle répare des bateaux. | My uncle repairs boats.
tante | f | | A2 | aunt | Children say «tata» or «tatie». | Ma tante m'a appris à nager. | My aunt taught me to swim. | In Québec «ma matante» is the affectionate word.
neveu | m | neveux | A2 | nephew | Plural in -x; the feminine is «nièce». | Mon neveu a cinq ans. | My nephew is five.
copain | m | | A2 | friend; boyfriend | «Un copain» is a friend, «mon copain» often a boyfriend; feminine «copine». | Il sort avec ses copains. | He's going out with his friends. | In Québec a boyfriend is «un chum» and a girlfriend «une blonde».
invité | m | | A2 | guest | Feminine «invitée», same sound. | Les invités arrivent à huit heures. | The guests are arriving at eight.
couple | m | | B1 | couple (two people) | Only for people living or going out together; 'a couple of days' is «deux ou trois jours». | Ce couple habite au dernier étage. | That couple lives on the top floor.
jumeau | m | jumeaux | B1 | twin (boy) | Feminine «jumelle». «Des jumelles» are also binoculars. | Les jumeaux ne se ressemblent pas. | The twins don't look alike.
adolescent | m | | B1 | teenager | Shortened to «ado» in speech. | Les adolescents dorment beaucoup. | Teenagers sleep a lot.
étranger | m | | B1 | foreigner; stranger | «À l'étranger» means abroad. | Elle a vécu longtemps à l'étranger. | She lived abroad for a long time.
veuf | m | | B2 | widower | Feminine «veuve», widow. | Il est veuf depuis dix ans. | He has been a widower for ten years.
aîné | m | | B2 | eldest child | Feminine «aînée». The youngest is «le cadet» or «le benjamin». | L'aîné s'occupe des petits. | The eldest looks after the little ones. | In Québec «les aînés» is the respectful word for older people.
"""
_N["body & health"] = """
tête | f | | A1 | head | «Avoir mal à la tête» = to have a headache. | J'ai mal à la tête. | I have a headache.
main | f | | A1 | hand | Feminine although it ends in a consonant. | Lave-toi les mains. | Wash your hands.
œil | m | yeux | A1 | eye | The plural is a different word: un œil, des yeux. | Elle a les yeux verts. | She has green eyes.
bouche | f | | A1 | mouth | «Une bouche de métro» is an entrance to the underground. | Ne parle pas la bouche pleine. | Don't talk with your mouth full.
dent | f | | A1 | tooth | Feminine: les dents sont blanches. | Je me brosse les dents. | I'm brushing my teeth.
cheveu | m | cheveux | A1 | hair (one) | Nearly always plural: les cheveux longs. «Un cheveu» is a single hair. | Il a les cheveux courts. | He has short hair.
pied | m | | A1 | foot | «À pied» = on foot. | Nous rentrons à pied. | We're walking home.
bras | m | bras | A1 | arm | The s is silent in both numbers. | Il porte son fils dans ses bras. | He's carrying his son in his arms.
dos | m | dos | A2 | back | «Un sac à dos» is a backpack. | J'ai mal au dos ce matin. | My back hurts this morning.
jambe | f | | A2 | leg | With body parts say la, not ma, when the person is clear: se casser la jambe. | Elle s'est cassé la jambe. | She broke her leg.
ventre | m | | A2 | stomach, belly | «Avoir mal au ventre» covers most stomach aches. | Le bébé a mal au ventre. | The baby has a stomach ache.
médecin | m | | A1 | doctor | You call the person «docteur». Also une médecin for a woman. | Le médecin arrive dans dix minutes. | The doctor will be here in ten minutes.
hôpital | m | hôpitaux | A1 | hospital | The circumflex stands for an old s: compare 'hospital'. | L'hôpital est derrière la gare. | The hospital is behind the station.
santé | f | - | A2 | health | «Santé !» is also what you say when you raise a glass. | Marcher est bon pour la santé. | Walking is good for your health.
maladie | f | | A2 | illness | The adjective is «malade», for both genders. | Cette maladie n'est pas grave. | This illness isn't serious.
médicament | m | | A2 | medicine, drug | «La médecine» is the science; what you take is «un médicament». | Prenez ce médicament le soir. | Take this medicine in the evening.
pharmacie | f | | A1 | chemist's, pharmacy | Look for the green cross. | La pharmacie ferme à 19 h. | The chemist's closes at 7 p.m.
rhume | m | | A2 | cold | «Avoir un rhume» or «être enrhumé». | J'ai attrapé un rhume. | I've caught a cold.
fièvre | f | | A2 | fever, temperature | «Avoir de la fièvre»: with the partitive. | L'enfant a de la fièvre. | The child has a temperature. | In Québec «faire de la fièvre» is common.
genou | m | genoux | A2 | knee | One of seven nouns in -ou with an x in the plural. | Je suis tombé sur le genou. | I fell on my knee.
cœur | m | | A2 | heart | «Savoir par cœur» = to know by heart. | Son cœur bat très vite. | His heart is beating very fast.
visage | m | | A2 | face | «La figure» is a synonym, not English 'figure'. | Elle a un visage souriant. | She has a smiling face.
oreille | f | | A2 | ear | «Des boucles d'oreilles» = earrings. | Le chat a une oreille noire. | The cat has one black ear.
nez | m | nez | A2 | nose | The z is silent. | Il a le nez rouge à cause du froid. | His nose is red from the cold.
infirmier | m | | A2 | nurse | Feminine «infirmière», with a grave accent. | L'infirmier change le pansement. | The nurse is changing the dressing.
régime | m | | B1 | diet | «Être au régime» = to be on a diet; politically, a regime. | Il suit un régime sans sel. | He's on a salt-free diet.
douleur | f | | B1 | pain | Feminine, like most abstract nouns in -eur. | La douleur a disparu. | The pain has gone.
peau | f | peaux | B1 | skin | Feminine: with eau, an exception to masculine -eau. | Elle a la peau très claire. | She has very fair skin.
sang | m | - | B1 | blood | The g is silent. | Donner son sang sauve des vies. | Giving blood saves lives.
blessure | f | | B1 | injury, wound | From «blesser», to injure: not to bless! | Sa blessure guérit lentement. | His injury is healing slowly.
ordonnance | f | | B1 | prescription | You take it to the chemist's. | Ce sirop est vendu sans ordonnance. | This syrup is sold without a prescription. | In Québec people also say «une prescription».
os | m | os | B1 | bone | The s is heard in the singular (oss) and silent in the plural (o). | Le chien enterre son os. | The dog is burying its bone.
"""
_N["home"] = """
maison | f | | A1 | house, home | «À la maison» = at home; no need for ma. | Je reste à la maison ce soir. | I'm staying at home tonight.
porte | f | | A1 | door | At an airport it is also the gate. | Ferme la porte, s'il te plaît. | Close the door, please.
chambre | f | | A1 | bedroom | Only a room you sleep in; any other room is «une pièce». | Leur appartement a deux chambres. | Their flat has two bedrooms.
clé | f | | A1 | key | Also written «clef»; same sound. | Où sont mes clés ? | Where are my keys?
table | f | | A1 | table | «À table !» calls everyone to the meal. | Le pain est sur la table. | The bread is on the table.
lit | m | | A1 | bed | «Faire son lit», «aller au lit». | Le chat dort sur mon lit. | The cat sleeps on my bed.
cuisine | f | | A1 | kitchen; cooking | «Faire la cuisine» = to cook. | Elle fait la cuisine pour dix personnes. | She's cooking for ten people.
appartement | m | | A1 | flat | Two p's and an e in the middle. | Je cherche un appartement calme. | I'm looking for a quiet flat. | In Québec rooms are counted differently: «un quatre et demie» has four rooms and a bathroom.
fenêtre | f | | A1 | window | The circumflex marks a lost s. In a car or train you can say «la vitre». | Ouvre la fenêtre, il fait chaud. | Open the window, it's hot.
chaise | f | | A1 | chair | With arms it is «un fauteuil», which is masculine. | Il manque une chaise. | There's a chair missing.
pièce | f | | A2 | room; coin; play | Three meanings; the context decides. | C'est la pièce la plus claire. | It's the brightest room.
jardin | m | | A1 | garden | «Un jardin public» is a park. | Les enfants jouent dans le jardin. | The children are playing in the garden.
étage | m | | A2 | floor, storey | «Le premier étage» is one flight up; the ground floor is «le rez-de-chaussée». | J'habite au troisième étage. | I live on the third floor. | In Québec «le premier étage» is often the ground floor, as in North American English.
escalier | m | | A2 | stairs | Singular for one flight, where English has a plural. | L'escalier est très étroit. | The stairs are very narrow.
meuble | m | | A2 | piece of furniture | «Les meubles» = the furniture: French counts the pieces. | Ces meubles sont trop lourds. | This furniture is too heavy.
salon | m | | A2 | living room | «La salle de séjour» or «le séjour» means the same. | On regarde un film au salon. | We're watching a film in the living room.
salle de bains | f | salles de bains | A2 | bathroom | The toilet may be somewhere else: ask for «les toilettes». | La salle de bains est libre. | The bathroom is free.
toilettes | f-pl | | A1 | toilet | Always plural in France, even for one. | Où sont les toilettes, s'il vous plaît ? | Where is the toilet, please? | In Québec the singular is usual: «la toilette».
frigo | m | | A2 | fridge | Short for «réfrigérateur», and far more common in speech. | Le lait est au frigo. | The milk is in the fridge.
canapé | m | | A2 | sofa | Also a small party snack on bread. | Le chien n'a pas le droit au canapé. | The dog isn't allowed on the sofa. | In Québec people say «un divan» or «un sofa».
mur | m | | A2 | wall | Inside and outside. | Elle a peint le mur en jaune. | She painted the wall yellow.
toit | m | | A2 | roof | The final t is silent. | Il pleut par le toit ! | The rain's coming in through the roof!
douche | f | | A2 | shower | «Prendre une douche». | Je prends une douche et j'arrive. | I'll have a shower and be right there.
lumière | f | | A2 | light | To switch on, «allumer»; to switch off, «éteindre». | Éteins la lumière en sortant. | Switch off the light when you go out.
ménage | m | | A2 | housework | «Faire le ménage» = to clean the house. | Nous faisons le ménage le samedi. | We do the housework on Saturdays.
immeuble | m | | A2 | block of flats | For any large building you can also say «un bâtiment». | Il y a vingt familles dans l'immeuble. | There are twenty families in the building.
loyer | m | | B1 | rent | The verb is «louer», which means both to rent and to let. | Le loyer a encore augmenté. | The rent has gone up again.
propriétaire | mf | | B1 | owner; landlord | One form for a man or a woman. | La propriétaire habite au rez-de-chaussée. | The landlady lives on the ground floor.
locataire | mf | | B1 | tenant | The opposite is «propriétaire». | Les nouveaux locataires sont discrets. | The new tenants are quiet people.
déménagement | m | | B1 | house move | The verb is «déménager». | Le déménagement a pris deux jours. | The move took two days.
ascenseur | m | | A2 | lift | Watch the sc in the spelling. | L'ascenseur est en panne. | The lift is out of order.
tiroir | m | | B1 | drawer | Things in -oir are masculine. | Les couteaux sont dans le premier tiroir. | The knives are in the first drawer.
chauffage | m | | B1 | heating | «Mettre le chauffage» = to put the heating on. | On met le chauffage en novembre. | We turn the heating on in November.
logement | m | | B1 | housing, place to live | A general word for flat, room or house. | Trouver un logement prend du temps. | Finding a place to live takes time.
"""
_N["food & drink"] = """
eau | f | eaux | A1 | water | Feminine: l'eau est froide. «Une carafe d'eau» is free tap water in a restaurant. | Je voudrais de l'eau, s'il vous plaît. | I'd like some water, please.
pain | m | | A1 | bread | «Un pain» is a loaf, «du pain» some bread. | Il achète du pain tous les matins. | He buys bread every morning.
café | m | | A1 | coffee; café | «Un café» alone is an espresso in France. | Deux cafés et l'addition, s'il vous plaît. | Two coffees and the bill, please.
repas | m | repas | A1 | meal | Same form in the plural. | Le repas est prêt ! | The meal is ready!
fromage | m | | A1 | cheese | Served before the dessert in France. | Ce fromage sent très fort. | This cheese smells very strong.
viande | f | | A1 | meat | «Je ne mange pas de viande» is all you need to say in a restaurant. | Je ne mange pas de viande. | I don't eat meat.
fruit | m | | A1 | fruit | Countable: un fruit, des fruits. | Mange un fruit si tu as faim. | Have some fruit if you're hungry.
légume | m | | A1 | vegetable | Masculine in spite of its -e. | Ces légumes viennent du jardin. | These vegetables are from the garden.
thé | m | | A1 | tea | «Thé» is real tea; herbal tea is «une tisane». | Tu veux un thé à la menthe ? | Do you want a mint tea?
petit-déjeuner | m | petits-déjeuners | A1 | breakfast | «Déjeuner» is lunch, so breakfast is the 'little' one. | Le petit-déjeuner est servi à sept heures. | Breakfast is served at seven. | In Québec, Belgium and Switzerland breakfast is «le déjeuner».
déjeuner | m | | A1 | lunch | Also a verb: déjeuner = to have lunch. | On se retrouve pour le déjeuner ? | Shall we meet for lunch? | In Québec lunch is «le dîner».
dîner | m | | A1 | dinner | The evening meal in France. | Le dîner est à vingt heures. | Dinner is at eight. | In Québec the evening meal is «le souper».
verre | m | | A1 | glass | Sounds like vert and vers. «Prendre un verre» = to have a drink. | On prend un verre après le travail ? | Shall we have a drink after work?
lait | m | - | A1 | milk | «Un café au lait» = coffee with milk. | Il n'y a plus de lait. | There's no milk left.
gâteau | m | gâteaux | A1 | cake | «Un petit gâteau» is a biscuit. | Elle a fait un gâteau au citron. | She made a lemon cake.
œuf | m | | A1 | egg | The f is heard in un œuf, silent in des œufs. | Il faut trois œufs. | You need three eggs.
poisson | m | | A1 | fish | One s makes it «poison»: write two! | Le poisson est très frais. | The fish is very fresh.
vin | m | | A1 | wine | Colours: rouge, blanc, rosé. | Ce vin vient de Suisse. | This wine comes from Switzerland.
beurre | m | | A1 | butter | Not said like 'burr': the eu is round, as in «peur». | Du pain et du beurre, c'est parfait. | Bread and butter, perfect.
pomme | f | | A1 | apple | «Une pomme de terre», an earth apple, is a potato. | Je mange une pomme par jour. | I eat an apple a day.
pomme de terre | f | pommes de terre | A1 | potato | Only pomme takes the plural -s. | Épluche les pommes de terre. | Peel the potatoes. | In Québec «une patate» is the everyday word; in France it is informal.
riz | m | riz | A1 | rice | The z is silent. | On mange du riz presque tous les jours. | We eat rice almost every day.
sucre | m | | A1 | sugar | «Un sucre» is a lump of sugar. | Je prends mon café sans sucre. | I take my coffee without sugar.
sel | m | | A2 | salt | The l is heard. | Il manque un peu de sel. | It needs a little salt.
assiette | f | | A2 | plate | The dish served on it is «le plat». | Finis ton assiette ! | Finish what's on your plate!
plat | m | | A2 | dish, course | «Le plat du jour» = today's special. | Quel est le plat du jour ? | What is today's special?
boisson | f | | A2 | drink | From «boire». «Une boisson chaude, fraîche». | Les boissons sont comprises. | Drinks are included. | In Québec «la boisson» often means alcohol; a soft drink is «une liqueur» or «un breuvage».
addition | f | | A2 | bill (restaurant) | For a hotel say «la note», for gas or repairs «la facture». | L'addition, s'il vous plaît ! | The bill, please!
recette | f | | A2 | recipe | -ette is feminine. A receipt is «un reçu». | C'est une recette de ma tante. | It's a recipe of my aunt's.
goût | m | | A2 | taste | The circumflex stands for an old s: compare 'gusto'. | Cette soupe n'a aucun goût. | This soup has no taste at all.
couteau | m | couteaux | A2 | knife | Plural in -x, like all nouns in -eau. | Ce couteau ne coupe rien. | This knife doesn't cut anything.
dessert | m | | A1 | dessert | Two s's give the s sound; «désert», with one s, is a desert. | Comme dessert, je prends une glace. | For dessert I'll have an ice cream.
épicerie | f | | A2 | grocer's | A small food shop. | L'épicerie du coin vend de tout. | The corner grocer's sells everything. | In Québec «l'épicerie» is the supermarket and the food shopping; a corner shop is «un dépanneur».
nourriture | f | | B1 | food | A general word; for buying food say «faire les courses». | La nourriture est bon marché ici. | Food is cheap here.
goûter | m | | B1 | afternoon snack | Around four o'clock, above all for children. | Au goûter, il mange du pain et du chocolat. | For his afternoon snack he has bread and chocolate. | In Québec a snack is «une collation».
"""
_N["clothes & shopping"] = """
magasin | m | | A1 | shop | Not a magazine, which is «un magazine». | Le magasin ouvre à dix heures. | The shop opens at ten.
prix | m | prix | A1 | price; prize | The x is silent. | Quel est le prix de ce sac ? | What is the price of this bag?
marché | m | | A1 | market | «Bon marché» = cheap, and it never changes. | Il y a un marché le jeudi. | There's a market on Thursdays.
vêtement | m | | A1 | item of clothing | «Des vêtements» = clothes. | Elle vend ses vieux vêtements. | She sells her old clothes. | In Québec «du linge» is common for clothes.
chaussure | f | | A1 | shoe | «Quelle pointure ?» asks for the shoe size. | Ces chaussures me font mal. | These shoes hurt.
sac | m | | A1 | bag | «Un sac à main» is a handbag. | J'ai oublié mon sac dans le bus. | I left my bag on the bus.
pantalon | m | | A1 | trousers | Singular for one pair: un pantalon. | Ce pantalon est trop court. | These trousers are too short.
robe | f | | A1 | dress | «Une robe de chambre» is a dressing gown. | Sa robe est magnifique. | Her dress is magnificent.
chemise | f | | A1 | shirt | A woman's blouse is «un chemisier». | Il repasse sa chemise. | He's ironing his shirt.
manteau | m | manteaux | A1 | coat | Plural in -x. | Mets ton manteau, il gèle. | Put your coat on, it's freezing.
pull | m | | A1 | jumper | Short for «pull-over»; the u is as in «tu». | J'ai acheté un pull en laine. | I bought a wool jumper. | In Québec «un chandail».
taille | f | | A2 | size; waist; height | For clothes; for shoes say «la pointure». | Vous faites quelle taille ? | What size are you?
client | m | | A2 | customer | Feminine «cliente»: the t is heard. | Le client a toujours raison. | The customer is always right.
vendeur | m | | A2 | shop assistant | Feminine «vendeuse». | Le vendeur m'a conseillé celui-ci. | The shop assistant recommended this one.
argent | m | - | A1 | money; silver | No plural in the sense of money. | Je n'ai pas d'argent sur moi. | I have no money on me.
caisse | f | | A2 | till, checkout; crate | Follow the sign «Caisse» to pay. | Payez à la caisse, s'il vous plaît. | Please pay at the checkout.
carte | f | | A1 | card; map; menu | One word for many flat things: carte bancaire, carte de France, carte du restaurant. | Vous payez par carte ? | Are you paying by card?
monnaie | f | | A2 | change (coins); currency | Not 'money', which is «l'argent». | Vous avez la monnaie de vingt euros ? | Do you have change for twenty euros? | In Québec «du change» is also said.
achat | m | | A2 | purchase | «Faire des achats» = to go shopping, but not for food. | Elle fait ses achats en ligne. | She does her shopping online.
courses | f-pl | | A2 | (food) shopping | «Faire les courses» = to do the shopping. The singular «une course» is a race or an errand. | Je fais les courses le vendredi. | I do the shopping on Fridays.
cadeau | m | cadeaux | A1 | present | «Offrir un cadeau» = to give a present. | J'ai un cadeau pour toi. | I have a present for you.
soldes | m-pl | | A2 | sales | Masculine plural in this sense. «La solde» is a soldier's pay. | Les soldes commencent mercredi. | The sales start on Wednesday.
poche | f | | A2 | pocket | «Un livre de poche» is a paperback. | Il a un trou dans la poche. | He has a hole in his pocket.
jupe | f | | A2 | skirt | «Une jupe courte, longue». | Elle porte une jupe rouge. | She's wearing a red skirt.
chapeau | m | chapeaux | A2 | hat | «Chapeau !» = well done! | Ton chapeau s'envole ! | Your hat's blowing away!
lunettes | f-pl | | A2 | glasses | Always plural; «une paire de lunettes» to count. | Je ne vois rien sans mes lunettes. | I can't see anything without my glasses.
montre | f | | A2 | watch | From «montrer»: it shows the time. | Ma montre retarde de cinq minutes. | My watch is five minutes slow.
bijou | m | bijoux | A2 | jewel | One of the seven nouns in -oux. | Elle porte peu de bijoux. | She wears little jewellery.
reçu | m | | B1 | receipt | For a till receipt, «le ticket de caisse». | Gardez bien votre reçu. | Keep your receipt safe. | In Québec a receipt is often «une facture».
réduction | f | | B1 | discount | «Une remise» is close, a bit more formal. | Il y a une réduction pour les étudiants. | There's a discount for students. | In Québec something reduced is «en spécial».
marque | f | | B1 | brand; mark | A mark at school is «une note». | C'est une marque belge. | It's a Belgian brand.
cabine | f | | B1 | fitting room; cabin | In a shop, «une cabine d'essayage». | Les cabines sont au fond du magasin. | The fitting rooms are at the back of the shop.
qualité | f | | B1 | quality | Opposite for a person: «un défaut». | Je préfère la qualité à la quantité. | I prefer quality to quantity.
consommateur | m | | B2 | consumer | Feminine «consommatrice». | Les consommateurs comparent les prix. | Consumers compare prices.
"""
_N["city & transport"] = """
ville | f | | A1 | town, city | «En ville» = in town. The double l is a real l here. | C'est une ville agréable. | It's a pleasant town.
rue | f | | A1 | street | «Dans la rue», not sur. | Ils habitent dans une petite rue. | They live in a little street.
voiture | f | | A1 | car | On a train, a carriage: voiture 12. | La voiture est au garage. | The car is at the garage. | In Québec «un char» is the informal word, «une auto» the neutral one.
gare | f | | A1 | railway station | For coaches, «la gare routière»; for the underground, «une station». | La gare est à cinq minutes. | The station is five minutes away.
train | m | | A1 | train | «En train» = by train. | Le train a vingt minutes de retard. | The train is twenty minutes late.
bus | m | bus | A1 | bus | The s is heard. Between towns, «un car». | Le bus passe toutes les dix minutes. | The bus comes every ten minutes. | In Québec «l'autobus», often shortened to «la bus» in speech.
vélo | m | | A1 | bike | «À vélo» = by bike. | Elle va à l'école à vélo. | She cycles to school.
avion | m | | A1 | plane | «En avion» = by plane. | L'avion décolle à midi. | The plane takes off at noon.
billet | m | | A1 | ticket; banknote | A big ticket (train, plane, show); for bus or underground, «un ticket». | J'ai réservé deux billets pour Dakar. | I've booked two tickets to Dakar.
place | f | | A1 | seat; square; room, space | Not 'place', which is «un endroit» or «un lieu». | Il reste une place près de la fenêtre. | There's one seat left by the window.
banque | f | | A1 | bank | A river bank is «une rive». | La banque ferme à 17 h. | The bank closes at 5 p.m.
poste | f | | A1 | post office | «Le poste», masculine, is a job or an extension. | Je vais à la poste. | I'm going to the post office.
quartier | m | | A2 | neighbourhood | «Un quartier d'orange» is a segment. | Mon quartier est très vivant. | My neighbourhood is very lively.
aéroport | m | | A2 | airport | Said a-é-ro-port, four syllables. | Un taxi jusqu'à l'aéroport, s'il vous plaît. | A taxi to the airport, please.
arrêt | m | | A2 | stop | From «arrêter», with the circumflex. | Je descends au prochain arrêt. | I'm getting off at the next stop.
route | f | | A2 | road; way | Between towns; in town it is «une rue». «Bonne route !» = drive safely! | La route est glissante. | The road is slippery.
pont | m | | A2 | bridge | «Faire le pont» = to take an extra day off between a holiday and the weekend. | Traversez le pont, puis tournez à gauche. | Cross the bridge, then turn left.
endroit | m | | A2 | place, spot | The word for 'place' in general. | Je connais un endroit tranquille. | I know a quiet place.
voyage | m | | A1 | trip, journey | Masculine, like most nouns in -age. | Bon voyage ! | Have a good trip!
valise | f | | A1 | suitcase | «Faire sa valise» = to pack. | Ma valise est trop lourde. | My suitcase is too heavy. | In Québec it is also the boot of a car.
hôtel | m | | A1 | hotel | «L'hôtel de ville» is the town hall, not a hotel. | L'hôtel est face à la mer. | The hotel faces the sea.
métro | m | | A1 | underground | «Prendre le métro», «en métro». | Le métro est plus rapide que le bus. | The underground is faster than the bus.
plan | m | | A2 | street map; plan | «Un plan» for a town, «une carte» for a country. | Vous avez un plan de la ville ? | Do you have a map of the town?
bâtiment | m | | A2 | building | A general word, also for offices and schools. | Le bâtiment B est à droite. | Building B is on the right.
mairie | f | | A2 | town hall | In big cities also «l'hôtel de ville». | Ils se marient à la mairie. | They're getting married at the town hall.
feu | m | feux | A2 | fire; traffic light | «Le feu est rouge» on the road. | Tournez à droite au feu. | Turn right at the traffic light. | In Québec the traffic light is usually «la lumière».
carrefour | m | | B1 | crossroads | Singular in French. | L'accident a eu lieu au carrefour. | The accident happened at the crossroads.
trottoir | m | | B1 | pavement | Things in -oir are masculine. | Les vélos roulent sur le trottoir. | Bikes are riding on the pavement.
embouteillage | m | | B1 | traffic jam | From «bouteille»: a bottleneck. «Des bouchons» says the same. | On est coincés dans un embouteillage. | We're stuck in a traffic jam.
banlieue | f | | B1 | suburb | One word for the whole area round a city. | Ils ont acheté une maison en banlieue. | They've bought a house in the suburbs.
essence | f | | B1 | petrol; essence | Diesel is «le gazole» or «le diesel». | On n'a presque plus d'essence. | We're almost out of petrol. | In Québec people also say «le gaz» in informal speech.
permis | m | permis | B1 | licence, permit | «Le permis» alone is the driving licence. | Elle a eu son permis hier ! | She got her driving licence yesterday!
frontière | f | | B1 | border | «Passer la frontière». | On passe la frontière à pied. | You cross the border on foot.
piéton | m | | B1 | pedestrian | Feminine «piétonne»; also «une rue piétonne». | Attention aux piétons ! | Watch out for pedestrians!
"""
_N["nature & weather"] = """
soleil | m | | A1 | sun | «Il y a du soleil» = it's sunny. | Il y a du soleil aujourd'hui. | It's sunny today.
pluie | f | | A1 | rain | The verb is «pleuvoir»: il pleut. | J'aime le bruit de la pluie. | I like the sound of the rain.
mer | f | | A1 | sea | Feminine, and the r is heard. Sounds like mère and maire. | On voit la mer d'ici. | You can see the sea from here.
arbre | m | | A1 | tree | Names of trees are masculine too: un chêne. | Cet arbre a deux cents ans. | This tree is two hundred years old.
fleur | f | | A1 | flower | Feminine although it ends in -eur. | Elle m'a offert des fleurs. | She gave me flowers.
chien | m | | A1 | dog | Feminine «chienne». | Mon chien a peur des chats. | My dog is afraid of cats.
chat | m | | A1 | cat | Feminine «chatte»; «un chat» also covers cats in general. | Le chat est sous la table. | The cat is under the table.
neige | f | | A1 | snow | «Un bonhomme de neige» is a snowman. | La neige tombe depuis ce matin. | It has been snowing since this morning.
montagne | f | | A1 | mountain | «À la montagne» = in the mountains. | Nous passons Noël à la montagne. | We spend Christmas in the mountains.
plage | f | | A1 | beach | Feminine: one of the exceptions in -age. | La plage est presque vide en mai. | The beach is almost empty in May.
campagne | f | | A2 | countryside; campaign | «À la campagne» = in the country. | Elle rêve de vivre à la campagne. | She dreams of living in the country.
ciel | m | | A2 | sky | The plural «cieux» is religious or literary. | Le ciel est gris. | The sky is grey.
vent | m | | A2 | wind | «Il y a du vent» = it's windy. | Il y a trop de vent pour sortir le bateau. | It's too windy to take the boat out.
animal | m | animaux | A1 | animal | -al becomes -aux. | Quel est ton animal préféré ? | What's your favourite animal?
oiseau | m | oiseaux | A2 | bird | It contains all five vowels, and only the s is pronounced as a consonant. | Les oiseaux chantent dès cinq heures. | The birds sing from five o'clock.
cheval | m | chevaux | A2 | horse | «Faire du cheval» = to go riding. | Le cheval mange dans ma main. | The horse is eating out of my hand.
rivière | f | | A2 | river | A river that reaches the sea is «un fleuve». | On se baigne dans la rivière. | We swim in the river.
forêt | f | | A2 | forest | The circumflex replaces an s: compare 'forest'. | Il court dans la forêt. | He runs in the forest.
île | f | | A2 | island | The circumflex replaces an s: compare 'isle'. | L'île est à une heure de bateau. | The island is an hour away by boat.
météo | f | - | A2 | weather forecast | Short for «météorologie». The weather itself is «le temps». | La météo annonce de la neige. | The forecast says snow.
nuage | m | | A2 | cloud | Masculine, like most nouns in -age. | Il n'y a pas un nuage. | There isn't a cloud in the sky.
lac | m | | A2 | lake | The c is heard. | Le lac est gelé en hiver. | The lake is frozen in winter.
terre | f | | A2 | earth, ground, land | «Par terre» = on the ground. The planet: la Terre. | Il a laissé tomber ses clés par terre. | He dropped his keys on the ground.
étoile | f | | A2 | star | A film star is «une star» or «une vedette». | On voit bien les étoiles ici. | You can see the stars well here.
lune | f | | A2 | moon | «La lune de miel» is the honeymoon. | La lune est pleine ce soir. | The moon is full tonight.
herbe | f | | A2 | grass; herb | The h is silent: l'herbe. | Ne marchez pas sur l'herbe. | Don't walk on the grass.
orage | m | | A2 | thunderstorm | Masculine. A violent wind storm is «une tempête». | L'orage a coupé l'électricité. | The storm cut off the electricity.
environnement | m | | B1 | environment | Two n's in the middle: environ-ne-ment. | Ce produit respecte l'environnement. | This product is environmentally friendly.
climat | m | | B1 | climate | The t is silent. | Le climat est doux toute l'année. | The climate is mild all year round.
bruit | m | | A2 | noise | «Faire du bruit» = to make a noise. | Ne fais pas de bruit, elle dort. | Don't make any noise, she's asleep.
paysage | m | | B1 | landscape, scenery | Masculine, like «voyage». | Le paysage change à chaque virage. | The scenery changes at every bend.
déchet | m | | B1 | waste, piece of rubbish | Usually plural: trier ses déchets. | Nous trions nos déchets. | We sort our rubbish.
inondation | f | | B1 | flood | From Latin «unda», wave, like the word 'undulate'. | L'inondation a bloqué la route. | The flood blocked the road.
espèce | f | | B2 | species; kind | «Une espèce de» stays feminine: une espèce de sac. | Cette espèce est protégée. | This species is protected.
"""
_N["time"] = """
jour | m | | A1 | day | «Un jour» as a unit; «une journée» as a stretch of time you live through. | Quel jour sommes-nous ? | What day is it today?
heure | f | | A1 | hour; time | The h is silent: une‿heure, l'heure. | Il est quelle heure ? | What time is it?
année | f | | A1 | year | «Un an» with numbers (deux ans), «une année» for its duration or content. | C'était une bonne année. | It was a good year.
an | m | | A1 | year | With numbers and age: avoir vingt ans. | Ma fille a deux ans. | My daughter is two.
semaine | f | | A1 | week | «En semaine» = on weekdays. | Je travaille quatre jours par semaine. | I work four days a week.
mois | m | mois | A1 | month | Months have no capital: en mai, au mois de mai. | Le mois de juillet est très chaud. | July is very hot.
matin | m | | A1 | morning | «Le matin» = in the morning, with no preposition. | Je cours le matin. | I run in the morning.
soir | m | | A1 | evening | «Ce soir» = tonight; «hier soir» = last night. | Tu fais quoi ce soir ? | What are you doing tonight?
nuit | f | | A1 | night | «Bonne nuit» only when somebody goes to bed. | Il travaille la nuit. | He works at night.
minute | f | | A1 | minute | «Une minute !» asks someone to wait. | J'arrive dans cinq minutes. | I'll be there in five minutes.
temps | m | temps | A1 | time; weather | Never for the time on the clock (l'heure) nor for 'three times' (trois fois). | Je n'ai pas le temps. | I haven't got time.
fois | f | fois | A1 | time, occasion | Counts occasions: une fois, deux fois. | Je suis allée trois fois au Québec. | I've been to Quebec three times.
après-midi | mf | après-midi | A1 | afternoon | Both genders are accepted; the plural often stays unchanged. | Cet après-midi, il fera beau. | It will be fine this afternoon.
week-end | m | | A1 | weekend | «Le week-end» = at weekends, with no preposition. | Bon week-end ! | Have a good weekend! | In Québec «la fin de semaine».
date | f | | A1 | date | Only on the calendar; a romantic date is «un rendez-vous». | Quelle est la date du concert ? | What's the date of the concert?
anniversaire | m | | A1 | birthday; anniversary | For a wedding, say «anniversaire de mariage». | Joyeux anniversaire ! | Happy birthday! | In Québec «ta fête» is your birthday: «Bonne fête !».
midi | m | - | A1 | noon | «À midi» also means at lunchtime. | On mange à midi. | We eat at noon.
vacances | f-pl | | A1 | holidays | Always plural: les vacances sont finies. | Nous partons en vacances samedi. | We're going on holiday on Saturday.
journée | f | | A2 | day (as it goes by) | «Bonne journée !», «toute la journée». | J'ai travaillé toute la journée. | I worked all day long.
fin | f | | A2 | end | Feminine: la fin du film. | On est partis avant la fin. | We left before the end.
début | m | | A2 | beginning | «Au début» = at first. | Au début, je ne comprenais rien. | At first I didn't understand anything.
moment | m | | A2 | moment | «En ce moment» = at present. | En ce moment, je lis un roman. | At the moment I'm reading a novel.
saison | f | | A2 | season | Printemps, été, automne, hiver are all masculine. | L'automne est ma saison préférée. | Autumn is my favourite season.
été | m | | A1 | summer | «En été» = in summer. Also the participle of être. | L'été dernier, il a fait très chaud. | Last summer was very hot.
hiver | m | | A1 | winter | «En hiver»; the r is heard. | L'hiver est long ici. | Winter is long here.
siècle | m | | A2 | century | Written in Roman numerals: le XXe siècle. | Cette église date du XIIe siècle. | This church dates from the 12th century.
avenir | m | - | B1 | future | From «à venir», to come. «Le futur» is above all the tense. | Que feras-tu à l'avenir ? | What will you do in the future?
passé | m | | B1 | past | Also in grammar: le passé composé. | Il ne parle jamais de son passé. | He never talks about his past.
retard | m | | A2 | delay, lateness | «Être en retard» = to be late. | Excusez-moi pour le retard. | I'm sorry I'm late.
délai | m | | B1 | time allowed; deadline | A delay is «un retard»: this is the time you are given. | Le délai est de quinze jours. | You have two weeks to do it.
époque | f | | B1 | era, time | «À l'époque» = in those days. | À l'époque, il n'y avait pas de téléphone. | In those days there was no telephone.
durée | f | | B1 | length (of time) | From «durer», to last. | La durée du trajet est de deux heures. | The journey takes two hours.
lendemain | m | | B1 | next day | «Demain» seen from another day. | Le lendemain, tout était blanc. | The next day everything was white.
veille | f | | B1 | day before | «La veille de Noël» = Christmas Eve. | Je prépare tout la veille. | I get everything ready the day before.
"""
_N["work & study"] = """
travail | m | travaux | A1 | work, job | The plural «travaux» usually means building work. | Elle adore son travail. | She loves her job.
école | f | | A1 | school | The é replaces an old s: compare 'school'. | L'école finit à seize heures. | School finishes at four.
livre | m | | A1 | book | «La livre», feminine, is the pound (weight and money). | Ce livre est passionnant. | This book is fascinating.
question | f | | A1 | question | You «poser» a question: never «demander une question». | J'ai une question. | I have a question.
professeur | m | | A1 | teacher | «Prof» in speech; «une professeure» for a woman. | Le professeur parle lentement. | The teacher speaks slowly.
bureau | m | bureaux | A1 | office; desk | Same word for the room and the furniture. | Je suis au bureau jusqu'à six heures. | I'm at the office until six.
étudiant | m | | A1 | student (at university) | Feminine «étudiante». At school, «un élève». | Les étudiants mangent à la cafétéria. | The students eat in the cafeteria.
élève | mf | | A1 | pupil | One form for boys and girls. | Il y a vingt élèves par classe. | There are twenty pupils per class.
langue | f | | A1 | language; tongue | «La langue maternelle» = mother tongue. | Le français est une belle langue. | French is a beautiful language.
mot | m | | A1 | word | The t is silent. | Je ne connais pas ce mot. | I don't know this word.
cours | m | cours | A1 | class, lesson; course | Ends in s even in the singular; «la cour» is a yard. | J'ai un cours de français le mardi. | I have a French class on Tuesdays.
classe | f | | A1 | class; classroom | «En classe» = in class. | La classe est au premier étage. | The classroom is on the first floor.
réponse | f | | A1 | answer | From «répondre à». | J'attends toujours sa réponse. | I'm still waiting for her answer.
exercice | m | | A1 | exercise | With c, not s, in the second half. | Faites l'exercice numéro trois. | Do exercise number three.
stylo | m | | A1 | pen | A pencil is «un crayon». | Tu me prêtes ton stylo ? | Can you lend me your pen?
examen | m | | A2 | exam | «Passer un examen» = to take it; to pass is «réussir». | Je passe mon examen vendredi. | I'm taking my exam on Friday.
métier | m | | A2 | job, trade | What you do for a living; «un travail» is more general. | Quel métier veux-tu faire ? | What job do you want to do?
collègue | mf | | A2 | colleague | One form for both genders. | Ma collègue est en congé. | My colleague is on leave.
réunion | f | | A2 | meeting | For work; meeting a person is «une rencontre». | La réunion commence dans cinq minutes. | The meeting starts in five minutes.
université | f | | A2 | university | «La fac» in speech. | Elle étudie la chimie à l'université. | She studies chemistry at university.
patron | m | | A2 | boss; owner | Feminine «patronne». «Un chef» leads a team. | Le patron n'est pas là ce matin. | The boss isn't in this morning. | In Québec «le boss» is very common in speech.
entreprise | f | | A2 | company, firm | «Une société» is close; «une compagnie» is mostly for airlines and insurance. | Son entreprise fabrique des vélos. | His company makes bikes.
emploi | m | | A2 | job, employment | «Un emploi du temps» is a timetable. | Il cherche un emploi à mi-temps. | He's looking for a part-time job.
erreur | f | | A2 | mistake | Feminine; «une faute» is close, more about rules. | C'est mon erreur, désolé. | It's my mistake, sorry.
note | f | | A2 | mark; note; bill | In France marks are usually out of 20. | Elle a eu une bonne note en maths. | She got a good mark in maths.
études | f-pl | | A2 | studies | «Faire des études de droit» = to study law. | Il a fait ses études à Lausanne. | He studied in Lausanne.
stage | m | | B1 | work placement; course | Not a stage, which is «une scène». | Elle fait un stage dans un journal. | She's doing a placement at a newspaper.
salaire | m | | B1 | salary, wage | The minimum wage in France is «le SMIC». | Son salaire est versé le 28. | His salary is paid on the 28th.
entretien | m | | B1 | job interview; upkeep | In the press it's «une interview». | J'ai un entretien d'embauche demain. | I have a job interview tomorrow.
chômage | m | - | B1 | unemployment | «Être au chômage» = to be unemployed. | Le chômage a baissé dans la région. | Unemployment has fallen in the area.
formation | f | | B1 | training | A false friend: seldom English 'formation'. | L'entreprise paie ma formation. | The company is paying for my training.
connaissance | f | | B1 | knowledge; acquaintance | The plural is usual for knowledge: mes connaissances. | Il a de bonnes connaissances en histoire. | He has a good knowledge of history.
grève | f | | B1 | strike | «Être en grève», «faire grève». | Les pilotes sont en grève. | The pilots are on strike.
employé | m | | A2 | employee | Feminine «employée», same sound. | L'employé vérifie mon dossier. | The employee is checking my file.
recherche | f | | B1 | research; search | «Faire des recherches» = to do research. | Elle fait de la recherche en biologie. | She does research in biology.
"""
_N["culture & media"] = """
film | m | | A1 | film | «Un film en VO» is shown in the original language. | On regarde un film ce soir ? | Shall we watch a film tonight?
musique | f | | A1 | music | «Écouter de la musique»: listen to, with no à. | Il écoute de la musique en travaillant. | He listens to music while he works.
téléphone | m | | A1 | telephone | A mobile is «un portable». | Mon téléphone n'a plus de batterie. | My phone's battery is dead. | In Québec a mobile is «un cellulaire».
photo | f | | A1 | photo | Feminine: short for «photographie». | Je prends une photo du lac. | I'm taking a photo of the lake.
histoire | f | | A1 | story; history | The h is silent: l'histoire. | Raconte-moi une histoire. | Tell me a story.
sport | m | | A1 | sport | «Faire du sport»: with the partitive. | Je fais du sport deux fois par semaine. | I do sport twice a week.
jeu | m | jeux | A1 | game | Plural in -x. A match is «un match». | C'est un jeu pour toute la famille. | It's a game for the whole family.
cinéma | m | | A1 | cinema | Masculine in spite of its -a, like most words from Greek. | Nous allons au cinéma dimanche. | We're going to the cinema on Sunday.
télévision | f | | A1 | television | «La télé» in speech; «à la télé» = on TV. | La télévision est allumée pour rien. | The television is on for nothing.
ordinateur | m | | A1 | computer | «Un ordi» in speech. | Mon ordinateur est vieux mais il marche. | My computer is old but it works.
message | m | | A1 | message | Masculine, like most nouns in -age. | Tu as reçu mon message ? | Did you get my message?
lettre | f | | A1 | letter | On paper and in the alphabet. | J'écris une lettre à ma grand-mère. | I'm writing a letter to my grandmother.
journal | m | journaux | A1 | newspaper; diary; news programme | -al becomes -aux. | Elle lit le journal au petit-déjeuner. | She reads the newspaper at breakfast.
adresse | f | | A1 | address | One d in French, two in English. | Quelle est ton adresse ? | What's your address?
musée | m | | A1 | museum | Masculine in spite of -ée. | Le musée est gratuit le dimanche. | The museum is free on Sundays.
fête | f | | A1 | party; festival; holiday | The circumflex replaces an s: compare 'festival'. | On fait une fête samedi. | We're having a party on Saturday.
chanson | f | | A1 | song | «Le chant» is singing. | Cette chanson me rend heureux. | This song makes me happy.
courriel | m | | A2 | email | Official word; in France most people say «un mail» or «un e-mail». | Je vous réponds par courriel. | I'll answer you by email. | In Québec «courriel» is the everyday word.
équipe | f | | A2 | team | Takes a singular verb: l'équipe a gagné. | Notre équipe a gagné trois à deux. | Our team won three two.
piscine | f | | A2 | swimming pool | Watch the sc, said s. | La piscine est chauffée. | The pool is heated.
match | m | matchs | A2 | match | The plural «matches» also exists. | Le match est reporté à demain. | The match is postponed until tomorrow. | In Québec «une partie» or «une game» for hockey.
article | m | | A2 | article; item | In a newspaper, a law or a shop. | J'ai lu un article sur les abeilles. | I read an article about bees.
roman | m | | A2 | novel | «Une nouvelle» is a short story or a piece of news. | Ce roman se passe à Alger. | This novel is set in Algiers.
nouvelle | f | | A2 | (piece of) news; short story | Countable: une bonne nouvelle, des nouvelles. | J'ai une bonne nouvelle ! | I've got good news!
pièce de théâtre | f | pièces de théâtre | A2 | play | «Une pièce» is enough when the topic is clear. | On a vu une pièce de théâtre très drôle. | We saw a very funny play.
spectacle | m | | A2 | show | Theatre, dance, circus: anything on a stage. | Le spectacle commence à 21 h. | The show starts at 9 p.m.
écran | m | | A2 | screen | «Les écrans» also means phones, tablets and TV together. | Les enfants passent trop de temps devant un écran. | Children spend too much time in front of a screen.
réseau | m | réseaux | B1 | network | «Les réseaux sociaux» = social media. | Il n'y a pas de réseau ici. | There's no signal here.
émission | f | | B1 | programme (TV, radio) | Also a release: émissions de gaz. | C'est mon émission préférée. | It's my favourite programme.
personnage | m | | B1 | character | Masculine even for a woman or a girl: le personnage principal. | Le personnage principal est une pirate. | The main character is a woman pirate.
loisir | m | | A2 | leisure activity | Usually plural: mes loisirs. | Mes loisirs sont la lecture et la danse. | My hobbies are reading and dancing.
écrivain | m | | B1 | writer | «Une écrivaine» is now common for a woman. | Cet écrivain vient de la Martinique. | This writer comes from Martinique.
œuvre | f | | B1 | work (of art) | «Une œuvre d'art»; work in general is «le travail». | L'œuvre est exposée à Genève. | The work is on show in Geneva.
lecteur | m | | B1 | reader | Feminine «lectrice». | Le livre a touché beaucoup de lecteurs. | The book has moved many readers.
"""
_N["feelings & ideas"] = """
chose | f | | A1 | thing | «Quelque chose» = something, treated as masculine. | J'ai deux choses à te dire. | I have two things to tell you.
problème | m | | A1 | problem | Masculine: Greek nouns in -ème are. | Pas de problème ! | No problem!
amour | m | | A1 | love | Masculine in the singular. The plural is feminine in poetry. | C'est une histoire d'amour. | It's a love story.
idée | f | | A1 | idea | «Bonne idée !» accepts a suggestion. | C'est une excellente idée. | It's an excellent idea.
chance | f | | A2 | luck | «Avoir de la chance» = to be lucky. An opportunity is «une occasion». | Tu as de la chance ! | You're lucky!
peur | f | | A2 | fear | «Avoir peur de»: you have fear in French. | Il a peur des araignées. | He's afraid of spiders.
envie | f | | A2 | desire; envy | «Avoir envie de» = to feel like. | J'ai envie d'un café. | I feel like a coffee.
besoin | m | | A2 | need | «Avoir besoin de» = to need. | J'ai besoin de toi. | I need you.
joie | f | | A2 | joy | «Avec joie !» accepts an invitation. | Quelle joie de vous revoir ! | What a joy to see you again!
rêve | m | | A2 | dream | Masculine; the verb is «rêver de». | J'ai fait un rêve étrange. | I had a strange dream.
avis | m | avis | A2 | opinion; notice | «À mon avis» = in my opinion. Not advice, which is «un conseil». | À mon avis, c'est trop cher. | In my opinion it's too expensive.
conseil | m | | A2 | piece of advice | Countable: un conseil, des conseils. | Je peux te donner un conseil ? | Can I give you some advice?
raison | f | | A2 | reason | «Avoir raison» = to be right. | Tu as raison, il est tard. | You're right, it's late.
faim | f | - | A1 | hunger | «Avoir faim» = to be hungry, with no article. | J'ai très faim ! | I'm very hungry!
soif | f | - | A1 | thirst | «Avoir soif» = to be thirsty. | Les enfants ont soif. | The children are thirsty.
bonheur | m | | B1 | happiness | Masculine: an exception among abstract nouns in -eur. | Le bonheur tient à peu de chose. | It takes very little to be happy.
colère | f | | A2 | anger | «Être en colère contre» = to be angry with. | Elle est en colère contre son frère. | She's angry with her brother.
surprise | f | | A2 | surprise | «Faire une surprise à quelqu'un». | On lui prépare une surprise. | We're planning a surprise for him.
souvenir | m | | A2 | memory; souvenir | What you remember; the ability is «la mémoire». | J'ai de bons souvenirs de cette école. | I have good memories of that school.
projet | m | | A2 | plan, project | «Des projets» = plans for the future. | Quels sont tes projets pour l'été ? | What are your plans for the summer?
caractère | m | | B1 | temperament | A character in a story is «un personnage». | Elle a un caractère facile. | She's easy to get on with.
choix | m | choix | A2 | choice | The x is silent. | Tu n'as pas le choix. | You have no choice.
vérité | f | | B1 | truth | Nouns in -té for qualities are feminine. | Dis-moi la vérité. | Tell me the truth.
mensonge | m | | B1 | lie | Masculine; the verb is «mentir». | C'est un petit mensonge. | It's a small lie.
confiance | f | | B1 | trust, confidence | «Faire confiance à» = to trust. | Je te fais confiance. | I trust you.
courage | m | | B1 | courage | «Bon courage !» wishes strength for something hard. | Bon courage pour demain ! | Good luck for tomorrow!
sentiment | m | | B1 | feeling | A physical sensation is «une sensation». | Il cache ses sentiments. | He hides his feelings.
habitude | f | | B1 | habit | «D'habitude» = usually. | D'habitude, je prends le bus. | I usually take the bus.
but | m | | B1 | aim; goal | The t is often heard at the end of a group. | Mon but est de réussir le DELF B1. | My aim is to pass the DELF B1.
espoir | m | | B1 | hope | The verb is «espérer». | Il ne faut pas perdre espoir. | You mustn't lose hope.
exemple | m | | A2 | example | With e in French: exemple. | Donnez-moi un exemple. | Give me an example.
défaut | m | | B1 | fault, flaw | The opposite is «une qualité». | Son seul défaut, c'est la jalousie. | His only fault is jealousy.
honte | f | - | B1 | shame | Aspirated h: la honte. «Avoir honte» = to be ashamed. | J'ai honte de mon erreur. | I'm ashamed of my mistake.
enjeu | m | enjeux | B2 | what is at stake, issue | A key noun for a B2 essay. | L'eau est un enjeu majeur. | Water is a major issue.
préjugé | m | | B2 | prejudice | «Un préjudice» is harm done to someone. | Le voyage combat les préjugés. | Travel fights prejudice.
"""
_N["society"] = """
pays | m | pays | A1 | country | Said pé-i, in two syllables. | La Belgique est un petit pays. | Belgium is a small country.
monde | m | | A1 | world; people | «Tout le monde» = everybody, with a singular verb. | Tout le monde est là ? | Is everybody here?
nom | m | | A1 | name; noun | «Nom» alone on a form is the surname. | Quel est votre nom ? | What's your name?
prénom | m | | A1 | first name | On forms it goes in its own box. | Son prénom est très rare. | His first name is very rare.
police | f | - | A1 | police | Singular in French: la police est là. | La police arrive. | The police are coming.
habitant | m | | A2 | inhabitant | The h is silent: les‿habitants. | Le village a deux cents habitants. | The village has two hundred inhabitants.
loi | f | | B1 | law | «Le droit» is law as a subject. | La loi interdit de fumer ici. | The law forbids smoking here.
guerre | f | | B1 | war | Gu keeps the g hard before e. | Son arrière-grand-père a fait la guerre. | His great-grandfather fought in the war.
paix | f | - | B1 | peace | «Laisse-moi en paix !» = leave me alone! | Tout le monde veut la paix. | Everybody wants peace.
droit | m | | B1 | right; law | «Avoir le droit de» = to be allowed to. | On n'a pas le droit d'entrer. | We're not allowed to go in.
président | m | | A2 | president, chair | Feminine «présidente». | La présidente de l'association ouvre la réunion. | The chair of the association is opening the meeting.
papiers | m-pl | | A2 | identity papers | «Le papier», singular, is paper. | Vos papiers, s'il vous plaît. | Your papers, please.
association | f | | B1 | non-profit organisation, club | Very common in France for clubs and charities. | Elle travaille pour une association d'aide aux réfugiés. | She works for an organisation that helps refugees. | In Québec «un organisme» is often used.
citoyen | m | | B1 | citizen | Feminine «citoyenne». | Chaque citoyen peut voter. | Every citizen can vote.
société | f | | B1 | society; company | Two very common meanings. | Notre société change vite. | Our society is changing fast.
gouvernement | m | | B1 | government | With an e before -ment. | Le gouvernement a annoncé une réforme. | The government has announced a reform.
impôt | m | | B1 | tax | «Payer ses impôts». On goods, «la taxe» or «la TVA». | Les impôts financent les écoles. | Taxes pay for the schools.
élection | f | | B1 | election | Often plural: les élections. | Les élections ont lieu dimanche. | The elections are on Sunday.
dépense | f | | B1 | expense | The verb is «dépenser», to spend. | Notez toutes vos dépenses. | Write down all your expenses.
aide | f | | A2 | help, aid | «À l'aide !» = help! | Merci pour votre aide. | Thank you for your help.
sécurité | f | | B1 | safety, security | One word for both English ones. | Attachez votre ceinture de sécurité. | Fasten your seat belt.
liberté | f | | B1 | freedom | -té for a quality is feminine. | La liberté de la presse est protégée. | Freedom of the press is protected.
égalité | f | | B1 | equality | In a match, «égalité» is a draw or deuce. | L'égalité des salaires reste un objectif. | Equal pay is still a goal.
immigré | m | | B1 | immigrant | Feminine «immigrée». | Ses grands-parents étaient des immigrés italiens. | Her grandparents were Italian immigrants.
bénévole | mf | | B1 | volunteer | One form for both genders. | Les bénévoles servent la soupe. | The volunteers serve the soup.
témoin | m | | B1 | witness | Masculine, usually also for a woman. | La police cherche des témoins. | The police are looking for witnesses.
manifestation | f | | B1 | demonstration; event | «Une manif» in speech. | La manifestation part de la gare. | The demonstration starts at the station.
maire | m | | B1 | mayor | «La maire» for a woman; sounds like mère and mer. | Le maire inaugure la piscine. | The mayor is opening the swimming pool.
événement | m | | B1 | event | Also spelled «évènement», closer to the sound. | C'est l'événement de l'année. | It's the event of the year.
croissance | f | | B2 | growth | From «croître», to grow. | La croissance ralentit cette année. | Growth is slowing down this year.
inégalité | f | | B2 | inequality | In-, not, + égalité. | Les inégalités augmentent. | Inequalities are growing.
pauvreté | f | - | B2 | poverty | Based on «pauvre». | La pauvreté recule lentement. | Poverty is slowly decreasing.
mesure | f | | B2 | measure; step | «Prendre des mesures» = to take steps. | La ville prend des mesures contre le bruit. | The town is taking steps against noise.
patrimoine | m | | B2 | heritage | Buildings, traditions, landscapes. | Ce château fait partie du patrimoine. | This castle is part of our heritage.
"""
def _pl(w):
    if w[-1] in "sxz": return w
    if w.endswith("al"): return w[:-2] + "aux"
    return w + ("x" if w.endswith(("eau", "eu")) else "s")
def _items():
    P = []
    for ty, t in _N.items():
        seen = {}
        for line in t.strip().split("\n"):
            f = [x.strip() for x in line.split("|")]
            w, g, pl, lv, en, use, ex, exen = f[:8]
            it = dict(w=w, en=en, type=ty, lvl=lv, use=use, ex=ex, exEn=exen, g=g)
            if not g.endswith("pl") and pl != "-": it["pl"] = pl or _pl(w)
            if len(f) > 8: it["latam"] = f[8]
            seen[lv] = seen.get(lv, 0) + 1; P.append((lv, seen[lv], it))
    return [it for _, _, it in sorted(P, key=lambda p: p[:2])]
D = {"guide": {
  "what": "A noun names a person, a thing, a place or an idea. Every French noun has a gender, masculine or feminine, and usually a plural. The gender decides the article, the adjective and the pronoun around it, so it is part of the word: learn «une table», never just «table». The ending often gives the gender away.",
  "rules": [
    {"t": "Every noun has a gender", "d": "Latin had three genders; French kept two, and the old neuter words mostly joined the masculine. For things the gender is a matter of history, not of meaning: a table is not womanly. That is why you learn it with the article, and why the ending of the word helps more than its sense.", "ex": "Le fauteuil est confortable, la chaise est dure.", "exEn": "The armchair is comfortable, the chair is hard."},
    {"t": "Masculine endings", "d": "-age, -ment, -eau, -isme, -oir and -ier are nearly always masculine, because each of these suffixes comes from a masculine or neuter Latin ending: le voyage, le document, le bureau, le tourisme, le couloir, le papier. Exceptions to know: la plage, la page, l'image, la cage, la nage, la rage; l'eau and la peau are feminine too.", "ex": "Ce village est au bord de la plage.", "exEn": "This village is by the beach."},
    {"t": "Feminine endings", "d": "-tion, -sion, -té, -ette, -ence, -ance, -ure, -ie and -ude are nearly always feminine, since they continue feminine Latin endings used for actions and qualities: la nation, la liberté, la voiture, la patience. Exceptions: l'été, le côté, le comité, le silence, le parapluie, l'incendie, le squelette.", "ex": "La solution demande de la patience.", "exEn": "The solution takes patience."},
    {"t": "A final -e proves nothing by itself", "d": "Many feminine nouns end in -e, because Latin -a weakened to -e in French. But other Latin endings weakened too, so le livre, le verre, le problème and le musée are masculine. Words of Greek origin in -ème and -me are masculine: le système, le programme. Look at the whole ending, not only the last letter.", "ex": "Le problème, c'est le programme.", "exEn": "The problem is the programme."},
    {"t": "-eur: people and machines, or qualities", "d": "When -eur names the one who does something, it is masculine: le vendeur, un ordinateur. When it names a quality or a feeling, it is feminine, because French made these Latin nouns feminine: la chaleur, la peur, une erreur, la couleur. Four common exceptions stay masculine: le bonheur, le malheur, l'honneur and le déshonneur.", "ex": "Le chauffeur se plaint de la chaleur.", "exEn": "The driver is complaining about the heat."},
    {"t": "The feminine of people", "d": "Add -e: un ami, une amie, un voisin, une voisine. Some endings change more, following their Latin or Old French models: -er → -ère, -ien → -ienne, -eur → -euse, -teur → often -trice. Words in -e have one form, and only the article shows the difference: un élève, une élève.", "ex": "Sa voisine est musicienne et son voisin est acteur.", "exEn": "Her neighbour is a musician (she) and her neighbour is an actor (he)."},
    {"t": "Groups of meaning", "d": "Days, months, seasons, languages, trees and metals are masculine: le lundi, le français, le chêne, l'or. Countries in -e are nearly always feminine (la France, la Suisse), the others masculine (le Canada, le Maroc); le Mexique and le Cambodge are exceptions. The group works because its words follow one model noun, such as un jour or un arbre.", "ex": "Le français est parlé au Canada et en Suisse.", "exEn": "French is spoken in Canada and Switzerland."},
    {"t": "The regular plural: a silent -s", "d": "Add -s, which you no longer hear: it was pronounced in Old French and then fell silent, while the spelling kept it. So the ear finds the plural in the article: la table, les tables. A noun that already ends in -s, -x or -z does not change: un bras, deux bras; un prix, des prix.", "ex": "Les voisins ont deux chiens.", "exEn": "The neighbours have two dogs."},
    {"t": "Plurals in -x and -aux", "d": "Nouns in -eau and -eu take -x: des gâteaux, des jeux (but des pneus). Nouns in -al change to -aux: un journal, des journaux, because an l before s turned into a u sound in Old French. Exceptions: bals, carnavals, festivals. Seven in -ou take -x: bijoux, cailloux, choux, genoux, hiboux, joujoux, poux.", "ex": "Les journaux parlent des nouveaux jeux.", "exEn": "The newspapers are talking about the new games."},
    {"t": "Only plural, only singular", "d": "Some nouns live in the plural: les gens, les vacances, les toilettes, les lunettes. Others that look like a group are singular in French, because the group is seen as one thing: la police est là, tout le monde parle, la famille arrive. The verb follows the noun, not the number of people you imagine.", "ex": "Les gens attendent, mais la police ne vient pas.", "exEn": "People are waiting, but the police aren't coming."},
    {"t": "One spelling, two genders", "d": "A few nouns change their meaning with their gender, usually because two different old words have ended up alike, or because the word took on a new use: un livre (book) and une livre (pound), un tour (turn) and une tour (tower), le poste (job) and la poste (post office).", "ex": "Il fait un tour en ville et monte dans la tour.", "exEn": "He walks round the town and goes up the tower."},
  ],
  "mistakes": [
    {"wrong": "J'ai une problème.", "right": "J'ai un problème.", "why": "Greek nouns in -ème are masculine in spite of the final -e."},
    {"wrong": "Les gens est gentil.", "right": "Les gens sont gentils.", "why": "«Gens» is always plural, so the verb and the adjective are too."},
    {"wrong": "La police sont là.", "right": "La police est là.", "why": "«La police» is one body: singular verb, unlike English."},
    {"wrong": "Elle a les journals.", "right": "Elle a les journaux.", "why": "Nouns in -al make their plural in -aux."},
    {"wrong": "J'ai acheté des pantalons noirs. (one pair)", "right": "J'ai acheté un pantalon noir.", "why": "One pair of trousers is singular in French."},
    {"wrong": "C'est ma ami Julie.", "right": "C'est mon amie Julie.", "why": "Before a vowel, ma becomes mon, but the noun stays feminine."},
    {"wrong": "Elle m'a donné du bon conseil.", "right": "Elle m'a donné de bons conseils.", "why": "Advice can be counted in French: un conseil, des conseils; the same with une information."},
    {"wrong": "le voiture de Marc's père", "right": "la voiture du père de Marc", "why": "There is no 's in French: say the thing, then de + the owner; and voiture is feminine."},
    {"wrong": "Je suis allé là trois temps.", "right": "Je suis allé là trois fois.", "why": "Occasions are counted with «fois»; «temps» is time that passes, or the weather."},
  ]},
  "items": _items()}
