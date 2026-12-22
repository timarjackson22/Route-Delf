"""Route DELF: Word Builder. WB: list of dicts (format: CONTENT_BRIEFS.md, section 5).
g "en" = English → French patterns, "es" = French word families (the engine's name for the target language).
e: source | target | English | French sentence | its English | optional note; the changing part in [brackets]."""
WB = [
# ---------- English → French ----------
dict(g="en", id="tion", t="-tion, -sion → -tion, -sion", ex=["information", "information"], lv="a1", use="in a short sentence about your day or your plans",
  pts=["r|Same ending, new sound: *information* ends in 'syon'", "g|Always feminine: *la solution, une décision*", "s|Accents appear: *réservation, télévision*", "w|vacation → *des vacances*"],
  how="English took hundreds of these nouns from French, and both languages got the ending from Latin. So the spelling is nearly the same, but the French ending is said 'syon', with a nasal vowel, and the weight falls on it: informa-TION.",
  lim="Not every English -tion word has a twin. A vacation is «des vacances», a translation is «une traduction», an explanation is «une explication». And «une location» is a rental, not a place.",
  sp="All these nouns are feminine: une question, la situation. Add the French accents (réservation, éducation, décision) and an -s in the plural. -tion is said with an s sound, except after s, where the t is heard: question, gestion.",
  e="""informa[tion] | informa[tion] | information | J'ai besoin d'une information. | I need a piece of information. | One piece of information is «une information»; several are «des informations».
educa[tion] | éduca[tion] | education | L'éducation est importante pour eux. | Education is important to them. | School subjects and studies: also «les études».
situa[tion] | situa[tion] | situation | La situation est compliquée. | The situation is complicated.
conversa[tion] | conversa[tion] | conversation | Nous avons eu une longue conversation. | We had a long conversation.
solu[tion] | solu[tion] | solution | Il y a toujours une solution. | There's always a solution.
sta[tion] | sta[tion] | station (underground, radio) | Je descends à la prochaine station. | I'm getting off at the next station. | A railway station is «une gare».
direc[tion] | direc[tion] | direction; management | Vous êtes dans la bonne direction. | You're going in the right direction. | «La direction» is also the management of a firm.
reserva[tion] | réserva[tion] | reservation, booking | J'ai fait une réservation pour deux. | I've made a reservation for two.
transla[tion] | traduc[tion] | translation | Cette traduction est très bonne. | This translation is very good.
explana[tion] | explica[tion] | explanation | Merci pour votre explication. | Thank you for your explanation.
invita[tion] | invita[tion] | invitation | Elle a accepté mon invitation. | She accepted my invitation.
televi[sion] | télévi[sion] | television | On regarde peu la télévision. | We don't watch much television.
deci[sion] | déci[sion] | decision | C'est une décision difficile. | It's a difficult decision.
discus[sion] | discus[sion] | discussion, talk | La discussion a duré deux heures. | The discussion lasted two hours."""),
dict(g="en", id="te", t="-ty → -té", ex=["liberty", "liberté"], lv="a2", use="in a short sentence about yourself or your town",
  pts=["r|-ty → *-té*: *qualité, sécurité*", "g|Always feminine: *la liberté*", "s|Plural in -s, and no extra e: *des activités*", "w|city → *ville*; *la cité* is a special word"],
  how="Both endings go back to the same Latin one. French wore it down to -té, and English borrowed it from French and spelled it -ty. Take off -ty, add -té, and you have a noun for a quality or a state.",
  lim="Some pairs change their stem as well: safety is «sécurité», beauty is «beauté», property (a house) is «propriété». Facility is a trap: «facilité» means ease; sports facilities are «des installations sportives».",
  sp="All feminine, with é and no extra e: la qualité, not «qualitée». In the plural add -s: des activités. Accents also appear inside the word: réalité, sécurité, électricité.",
  e="""liber[ty] | liber[té] | freedom, liberty | La liberté de la presse est un droit. | Freedom of the press is a right.
quali[ty] | quali[té] | quality | Ces fruits sont de bonne qualité. | This fruit is of good quality.
activi[ty] | activi[té] | activity | Quelle est ton activité préférée ? | What's your favourite activity?
universi[ty] | universi[té] | university | Elle étudie le droit à l'université. | She studies law at university. | In everyday speech in France, «la fac».
reali[ty] | réali[té] | reality | En réalité, il n'aime pas voyager. | Actually, he doesn't like travelling. | «En réalité» = actually, in fact.
electrici[ty] | électrici[té] | electricity | Il y a eu une panne d'électricité. | There was a power cut.
communi[ty] | communau[té] | community | La communauté a créé un jardin. | The community has made a garden.
securi[ty] | sécuri[té] | safety, security | Mettez votre ceinture de sécurité. | Put on your seat belt.
nationali[ty] | nationali[té] | nationality | Quelle est votre nationalité ? | What is your nationality?
socie[ty] | socié[té] | society; company | Il a créé sa propre société. | He set up his own company. | In business, «une société» is a company.
curiosi[ty] | curiosi[té] | curiosity | J'ai ouvert la lettre par curiosité. | I opened the letter out of curiosity.
difficul[ty] | difficul[té] | difficulty | Elle a trouvé la gare sans difficulté. | She found the station without difficulty.
priori[ty] | priori[té] | priority; right of way | La santé est ma priorité. | Health is my priority. | On the road, «la priorité» is the right of way.
identi[ty] | identi[té] | identity | Avez-vous une pièce d'identité ? | Do you have proof of identity?"""),
dict(g="en", id="eux", t="-ous → -eux / -euse", ex=["dangerous", "dangereux"], lv="a2", adj=1, use="to describe something or someone you know",
  pts=["r|Feminine in -euse: *dangereux · dangereuse*", "s|Masculine plural: no change, *des chiens dangereux*", "w|famous → *célèbre*; *fameux* is often 'first-rate'", "w|serious → *sérieux*, but a serious illness is *grave*"],
  how="English borrowed many of these adjectives from older French, and the ending settled as -ous. In French it is -eux for the masculine and -euse for the feminine: the x is silent, the s of -euse sounds like z.",
  lim="Not every -ous word works: famous is usually «célèbre» or «connu»; «fameux» tends to mean first-rate or much talked about. Enormous is «énorme», and ridiculous is «ridicule».",
  sp="-eux already ends in x, so the masculine plural is the same: un chien dangereux, des chiens dangereux. Feminine: -euse, -euses. Watch the stem: danger → dangereux, and English y becomes i in mystérieux.",
  e="""danger[ous] | danger[eux] | dangerous | Ce virage est très dangereux. | This bend is very dangerous.
nerv[ous] | nerv[eux] | nervous | Je suis nerveux avant l'examen. | I'm nervous before the exam. | For stage fright and worry, French also says «stressé» or «avoir le trac».
seri[ous] | séri[eux] | serious, reliable | C'est un étudiant sérieux. | He's a hard-working student. | A serious illness or accident is «grave».
curi[ous] | curi[eux] | curious; odd | Mon chat est trop curieux. | My cat is too curious.
delici[ous] | délici[eux] | delicious | Ton gâteau est délicieux ! | Your cake is delicious!
gener[ous] | génér[eux] | generous | Merci, vous êtes très généreux. | Thank you, you're very generous.
religi[ous] | religi[eux] | religious | C'est un chant religieux. | It's a religious song.
mysteri[ous] | mystéri[eux] | mysterious | J'ai reçu un message mystérieux. | I got a mysterious message.
preci[ous] | préci[eux] | precious, valuable | L'eau est un bien précieux. | Water is a precious resource.
ambiti[ous] | ambiti[eux] | ambitious | C'est un projet ambitieux. | It's an ambitious project.
luxuri[ous] | luxu[eux] | luxurious | Ils ont dormi dans un hôtel luxueux. | They slept in a luxury hotel. | «Luxuriant» describes plants: lush.
numer[ous] | nombr[eux] | numerous, many | Le public était nombreux. | There was a large audience. | In the plural before a noun: «de nombreux amis».
jeal[ous] | jal[oux] | jealous | Il est jaloux de son frère. | He's jealous of his brother. | Feminine: «jalouse», because the ending here is -oux.
spac[ious] | spac[ieux] | spacious | Le salon est spacieux et clair. | The living room is spacious and bright."""),
dict(g="en", id="ique", t="-ic, -ical → -ique", ex=["fantastic", "fantastique"], lv="a1", adj=1, use="to describe a place, a thing or an experience",
  pts=["r|-ic and -ical both give *-ique*: *typique, pratique*", "g|One form for both genders: *un film comique, une scène comique*", "s|que keeps the k sound before e", "w|public → *public · publique*"],
  how="The Latin ending -icus became -ique in French. The spelling -que is needed because a c before e would sound like s. English -ical has no separate partner: classical and classic are both «classique».",
  lim="A few adjectives have -ic in the masculine and -ique only in the feminine: «public, publique». And some meanings drift: «sympathique» is nice, not sympathetic, and «pathétique» is moving or pitiful.",
  sp="The final -e is always there, so masculine and feminine look the same; add -s in the plural: des endroits magnifiques. English k and ch sounds often keep Greek spellings: technique, psychologique.",
  e="""fantast[ic] | fantast[ique] | fantastic | La vue est fantastique ! | The view is fantastic!
typ[ical] | typ[ique] | typical | C'est un plat typique de la région. | It's a typical dish of the region.
pract[ical] | prat[ique] | practical, handy | Ce sac est très pratique. | This bag is very handy. | The c of practical is gone.
class[ical] | class[ique] | classical; classic | J'écoute de la musique classique. | I listen to classical music.
romant[ic] | romant[ique] | romantic | Ils ont vu un film romantique. | They saw a romantic film.
polit[ical] | polit[ique] | political | Le débat politique commence à 20 h. | The political debate starts at 8 p.m. | «La politique» as a noun = politics, policy.
econom[ic] | économ[ique] | economic; economical | Cette petite voiture est économique. | This small car is economical.
histor[ical] | histor[ique] | historic, historical | Nous visitons le centre historique. | We're visiting the historic centre.
electr[ic] | électr[ique] | electric | Il roule en vélo électrique. | He rides an electric bike.
trop[ical] | trop[ical] | tropical | Le climat est tropical en Guadeloupe. | The climate is tropical in Guadeloupe. | An exception: -ical stays; the masculine plural is «tropicaux».
automat[ic] | automat[ique] | automatic | Les portes sont automatiques. | The doors are automatic.
artist[ic] | artist[ique] | artistic | Elle fait du patinage artistique. | She does figure skating. | «Patinage artistique» = figure skating.
log[ical] | log[ique] | logical | C'est logique, bien sûr. | It's logical, of course.
scientif[ic] | scientif[ique] | scientific | C'est une revue scientifique. | It's a scientific journal."""),
dict(g="en", id="isme", t="-ism, -ist → -isme, -iste", ex=["tourist", "touriste"], lv="a2", use="in a short sentence about people or ideas",
  pts=["r|-ism → *-isme*, the idea; *-iste*, the person", "g|-isme is masculine: *le tourisme*", "g|-iste is both: *un artiste, une artiste*", "w|scientist → *un / une scientifique*"],
  how="Both endings came from Greek through Latin and spread across Europe with new ideas and movements. French adds a final -e to the English form. The person in -iste has a single form, and only the article shows whether it is a man or a woman.",
  lim="A scientist is «un scientifique» and a novelist is «un romancier». In the other direction, French makes -iste words English doesn't have: «un garagiste» (a garage owner or mechanic), «un fleuriste» (a florist).",
  sp="-isme nouns are all masculine and are said 'eesm', with an s sound. -iste takes -s in the plural. Neither needs a capital: «le bouddhisme», «un socialiste», even for religions and parties' ideas.",
  e="""tour[ist] | tour[iste] | tourist | Un touriste m'a demandé son chemin. | A tourist asked me the way.
tour[ism] | tour[isme] | tourism | L'île vit du tourisme. | The island lives on tourism.
art[ist] | art[iste] | artist | Cette artiste vient de Dakar. | This artist comes from Dakar.
journal[ist] | journal[iste] | journalist | La journaliste pose des questions. | The journalist asks questions.
journal[ism] | journal[isme] | journalism | Il fait des études de journalisme. | He's studying journalism.
dent[ist] | dent[iste] | dentist | J'ai rendez-vous chez le dentiste. | I have a dentist's appointment.
optim[ist] | optim[iste] | optimist; optimistic | Reste optimiste, tout ira bien. | Stay optimistic, everything will be fine. | Also the adjective: English needs «optimistic».
pessim[ist] | pessim[iste] | pessimist; pessimistic | Ne sois pas si pessimiste ! | Don't be so pessimistic!
special[ist] | spécial[iste] | specialist | Il faut consulter un spécialiste. | You need to see a specialist.
rac[ism] | rac[isme] | racism | Cette association lutte contre le racisme. | This organisation fights racism.
flor[ist] | fleur[iste] | florist | Le fleuriste ouvre à neuf heures. | The florist opens at nine. | From «une fleur», a flower.
pian[ist] | pian[iste] | pianist | Sa mère est pianiste. | His mother is a pianist.
femin[ist] | fémin[iste] | feminist | C'est une revue féministe. | It's a feminist magazine.
volunteer[ism] | bénévol[at] | volunteering | Je fais du bénévolat le samedi. | I do volunteer work on Saturdays. | An exception: the person is «un / une bénévole»."""),
dict(g="en", id="ment", t="-ment → -ment (nouns)", ex=["apartment", "appartement"], lv="a2", use="in a short sentence about your home, work or town",
  pts=["r|Same ending, nasal sound: 'mahn', silent t", "g|Masculine: *un document, le gouvernement*", "s|Often an e before it: *appartement, développement*", "w|*un commentaire* = a comment"],
  how="This ending makes a noun out of a verb: to move, movement. English took it from French, so many words are shared. In French the last syllable is nasal, the t is silent, and the weight falls on the end.",
  lim="Some words that look alike don't match: an argument between people is «une dispute» («un argument» is a reason in a debate), and an appointment is «un rendez-vous». A payment is «un paiement».",
  sp="These nouns are masculine. French often keeps an e before -ment where English has none: government → gouvernement, development → développement. Watch double letters: appartement has two p's, développement two p's and one l.",
  e="""apart[ment] | apparte[ment] | flat, apartment | Ils cherchent un appartement au centre. | They're looking for a flat in the centre. | Two p's and an e in the middle.
docu[ment] | docu[ment] | document | Signez ce document, s'il vous plaît. | Sign this document, please.
govern[ment] | gouverne[ment] | government | Le gouvernement a changé la loi. | The government has changed the law.
mo[ment] | mo[ment] | moment | Attendez un moment. | Wait a moment.
move[ment] | mouve[ment] | movement | Faites des mouvements lents. | Make slow movements.
develop[ment] | développe[ment] | development | Le développement de la ville est rapide. | The town is developing fast.
monu[ment] | monu[ment] | monument | Quel monument veux-tu visiter ? | Which monument do you want to visit?
equip[ment] | équipe[ment] | equipment | L'équipement de cette cuisine est moderne. | The equipment in this kitchen is modern.
instru[ment] | instru[ment] | instrument | Tu joues d'un instrument ? | Do you play an instrument?
agree[ment] | [accord] | agreement | Les deux pays ont signé un accord. | The two countries signed an agreement. | An exception; «d'accord» = OK, agreed.
depart[ment] | départe[ment] | department (area of France) | Ce département est dans le Sud. | This department is in the south. | One of the areas France is divided into; a department in a shop is «un rayon».
encourage[ment] | encourage[ment] | encouragement | Merci pour tes encouragements. | Thanks for your encouragement. | Often plural in French.
treat[ment] | traite[ment] | treatment | Le traitement dure dix jours. | The treatment lasts ten days.
pay[ment] | paie[ment] | payment | Le paiement se fait par carte. | Payment is by card."""),
dict(g="en", id="ly", t="-ly → -ment", ex=["exactly", "exactement"], lv="a2", use="in a sentence about how or how often something happens",
  pts=["r|-ly → *-ment*, added to the feminine: *exacte → exactement*", "g|Adverbs never agree", "s|-ent → *-emment*: *récemment*, said 'amment'", "w|actually ≠ *actuellement* (at present)"],
  how="English -ly once meant 'in the shape of'; French -ment comes from the Latin word for 'mind': exactement was 'with an exact mind'. That Latin word was feminine, which is why -ment sits on the feminine adjective.",
  lim="Not every adverb has -ment: fast is «vite», often is «souvent», hard is «dur». And «actuellement» means at present, not actually, while «éventuellement» means possibly, not eventually.",
  sp="Feminine + -ment: directe → directement. An adjective that ends in a vowel takes -ment directly: absolu → absolument. -ent gives -emment and -ant gives -amment, both said the same way.",
  e="""exact[ly] | exacte[ment] | exactly | C'est exactement ce que je cherche. | It's exactly what I'm looking for.
normal[ly] | normale[ment] | normally | Normalement, le bus passe à huit heures. | Normally the bus comes at eight.
rapid[ly] | rapide[ment] | quickly, rapidly | Elle a répondu rapidement. | She answered quickly. | In speech, «vite» is even more common.
probab[ly] | probable[ment] | probably | Il va probablement neiger. | It's probably going to snow.
direct[ly] | directe[ment] | directly, straight | Allez directement à la caisse. | Go straight to the till.
total[ly] | totale[ment] | totally | J'ai totalement oublié ! | I totally forgot!
simp[ly] | simple[ment] | simply | Je voulais simplement vous remercier. | I simply wanted to thank you.
absolute[ly] | absolu[ment] | absolutely | Il faut absolument goûter ce fromage. | You absolutely must taste this cheese. | The adjective ends in a vowel, so no extra e.
recent[ly] | réc[emment] | recently | Nous avons déménagé récemment. | We moved house recently. | -emment is said like «amment».
final[ly] | finale[ment] | in the end, finally | Finalement, on est restés à la maison. | In the end we stayed at home. | At last, with relief: «enfin».
natural[ly] | naturelle[ment] | naturally | Ses cheveux sont naturellement bouclés. | Her hair is naturally curly.
general[ly] | générale[ment] | generally, usually | Je me lève généralement à sept heures. | I usually get up at seven.
immediate[ly] | immédiate[ment] | immediately | Le médecin est arrivé immédiatement. | The doctor came immediately.
perfect[ly] | parfaite[ment] | perfectly | Tu as parfaitement raison. | You're perfectly right."""),
dict(g="en", id="eur", t="-er, -or → -eur", ex=["doctor", "docteur"], lv="a2", use="in a short sentence about a job or a machine",
  pts=["r|-or → *-eur*: *acteur, directeur*", "g|People: *-eur* → *-euse* or *-rice*", "g|Machines in -eur are masculine: *un ordinateur*", "w|*un professeur*: any teacher, not only at university"],
  how="The Latin ending -or named the one who does the action. It became -eur in French, and English took many of these words over with -or or -er. The same ending names machines, which are doers too: a computer, a lift.",
  lim="It is a pattern for words the two languages share, not for every English -er: a baker is «un boulanger», a painter is «un peintre», a teacher is «un professeur» or, at primary school, «un instituteur».",
  sp="Jobs have a feminine: acteur → actrice, danseur → danseuse, directeur → directrice. For professeur and docteur, «une professeure» and «une docteure» are now widely written.",
  e="""doct[or] | doct[eur] | doctor | Bonjour, docteur, j'ai mal au dos. | Hello, doctor, my back hurts. | The job is usually «un médecin»; «docteur» is how you address one.
act[or] | act[eur] | actor | Cet acteur est très connu. | This actor is very well known. | Feminine: «une actrice».
direct[or] | direct[eur] | director, head, manager | Le directeur est en réunion. | The director is in a meeting. | A film director is «un réalisateur».
profess[or] | profess[eur] | teacher | Mon professeur est belge. | My teacher is Belgian. | At any level from secondary school up.
visit[or] | visit[eur] | visitor | Le musée reçoit beaucoup de visiteurs. | The museum gets a lot of visitors.
danc[er] | dans[eur] | dancer | C'est un danseur sénégalais. | He's a Senegalese dancer. | Feminine: «une danseuse»; French has an s.
sing[er] | chant[eur] | singer | Ce chanteur vient du Québec. | This singer comes from Quebec. | From «chanter»; feminine: «une chanteuse».
comput[er] | ordinat[eur] | computer | Mon ordinateur est trop lent. | My computer is too slow.
investigat[or] | enquêt[eur] | investigator | L'enquêteur interroge un témoin. | The investigator is questioning a witness. | From «une enquête»; feminine: «une enquêtrice».
play[er] | jou[eur] | player | Chaque joueur reçoit cinq cartes. | Each player gets five cards.
work[er] | travaill[eur] | worker | Les travailleurs demandent une pause. | The workers are asking for a break.
invent[or] | invent[eur] | inventor | L'inventeur a présenté sa machine. | The inventor presented his machine.
translat[or] | traduct[eur] | translator | Elle cherche un traducteur. | She's looking for a translator. | Feminine: «une traductrice».
col[our] | coul[eur] | colour | Quelle est ta couleur préférée ? | What's your favourite colour? | Not a person: this one is feminine, «une couleur»."""),
dict(g="en", id="prefixes", t="Prefixes: anti-, inter-, pré-, sur-, sous-", ex=["subtitle", "sous-titre"], lv="b1", use="to talk about the news, a trip or your home",
  pts=["r|sur- = over, *sous-* = under", "s|Mostly joined: *antivol, préhistoire*", "s|sous- takes a hyphen: *un sous-titre*", "w|prévoir = to foresee, not to preview"],
  how="Most prefixes came into both languages from Latin and Greek, so anti-, inter- and pre- need no translation. For over- and under-, French uses its own prepositions sur and sous: the picture is the same.",
  lim="A prefix is not free: you can't put sur- on any verb. To overeat is «trop manger», to oversleep is «se réveiller trop tard». When in doubt, use trop or pas assez.",
  sp="Write anti-, inter-, pré- and sur- joined to the word: antivol, surpoids. Sous- takes a hyphen before most nouns: sous-sol. Anti- takes one before an i: anti-inflammatoire. Pré- has its accent.",
  e="""[anti]virus | [anti]virus | antivirus | Il faut installer un antivirus. | You need to install an antivirus.
[anti]-theft device | [anti]vol | lock, anti-theft device | Mets un antivol à ton vélo. | Put a lock on your bike. | «Le vol» here is theft, not flight.
[inter]national | [inter]national | international | C'est un festival international. | It's an international festival.
[inter]view | [entre]tien | interview (for a job) | J'ai un entretien demain matin. | I have an interview tomorrow morning. | «Une interview» is for the press. Inter- also has a French form, entre-.
[pre]history | [pré]histoire | prehistory | Ce musée présente la préhistoire. | This museum is about prehistory.
[fore]see | [pré]voir | to foresee, to plan | Nous avons prévu un pique-nique. | We've planned a picnic.
[fore]name | [pré]nom | first name | Quel est votre prénom ? | What's your first name?
[pre]judice | [pré]jugé | prejudice | Ce livre lutte contre les préjugés. | This book fights prejudice. | «Un préjudice» is harm done to someone.
[over]load | [sur]charger | to overload | Ne surchargez pas l'ascenseur. | Don't overload the lift.
[over]weight | [sur]poids | excess weight | Le chat est en surpoids. | The cat is overweight.
[over]fly | [sur]voler | to fly over | Nous survolons le désert. | We're flying over the desert.
[sub]title | [sous]-titre | subtitle | Je regarde le film avec les sous-titres. | I watch the film with subtitles.
[under]ground floor | [sous]-sol | basement | Le parking est au sous-sol. | The car park is in the basement.
[under]estimate | [sous]-estimer | to underestimate | Ne sous-estime pas ce travail. | Don't underestimate this work."""),
dict(g="en", id="fauxamis", t="False friends", ex=["librairie", "bookshop"], lv="a2", mode="ff", use="in a short sentence with its real meaning",
  pts=["x|library ≠ *librairie* (bookshop)", "x|actually ≠ *actuellement* (at present)", "x|to attend ≠ *attendre* (to wait for)", "w|Learn each one as a pair"],
  how="Thousands of words are shared by English and French, so your guess is usually good. These are the ones that drifted apart: after they were borrowed, each language went on using them in its own way.",
  lim="Many false friends are only half false: «une expérience» is an experience and also an experiment; «un caractère» is a person's temperament, not a character in a film («un personnage»).",
  sp="Pay attention to small differences of spelling that announce a different word: library / librairie, journey / journée, isolation / isolation (insulation).",
  e="""library | librairie | bookshop | J'ai acheté ce roman à la librairie. | I bought this novel at the bookshop. | Library = «une bibliothèque».
actually | actuellement | currently, at present | Elle vit actuellement à Genève. | She currently lives in Geneva. | Actually = «en fait».
attend | attendre | to wait for | J'attends le bus depuis dix minutes. | I've been waiting for the bus for ten minutes. | To attend = «assister à».
assist | assister | to attend, to witness | Nous avons assisté à un concert. | We attended a concert. | With «à». To assist = «aider».
sensible | sensible | sensitive | Il a la peau très sensible. | He has very sensitive skin. | Sensible = «raisonnable».
journey | journée | day | Bonne journée ! | Have a nice day! | Journey = «un voyage», «un trajet».
rest | rester | to stay | Je reste à la maison ce soir. | I'm staying at home tonight. | To rest = «se reposer».
location | location | rental | La location d'une voiture coûte cher. | Renting a car is expensive. | A location = «un endroit».
pass | passer | to sit, to take (an exam) | Je passe mon examen lundi. | I'm taking my exam on Monday. | To pass = «réussir».
chance | chance | luck | Tu as de la chance ! | You're lucky! | A chance to do something = «une occasion».
eventually | éventuellement | possibly | On pourrait éventuellement partir lundi. | We could possibly leave on Monday. | Eventually = «finalement».
deception | déception | disappointment | Quelle déception, le match est annulé ! | What a disappointment, the match is off! | Deception = «une tromperie».
pretend | prétendre | to claim | Il prétend qu'il parle six langues. | He claims to speak six languages. | To pretend = «faire semblant».
ignore | ignorer | not to know | J'ignore son adresse. | I don't know his address. | It can also mean to ignore a person.
college | collège | lower secondary school | Mon fils a douze ans, il est au collège. | My son is twelve, he's at lower secondary school. | About ages 11 to 15 in France. In Québec, a cégep comes between school and university.
important | important | large, considerable | Il a perdu une somme importante. | He lost a large sum. | Also 'important'; with amounts it means large."""),
# ---------- French word families ----------
dict(g="es", id="feminins", t="Jobs: -eur → -euse, -teur → -trice", ex=["vendeur", "vendeuse"], lv="a2", use="to say what someone does",
  pts=["r|Verb inside? *vendre → vendeur → vendeuse*", "r|-teur mostly gives *-trice*: *lectrice, directrice*", "r|-er → *-ère*, -ien → *-ienne*", "w|chanter → *chanteuse*: the t belongs to the verb"],
  how="If the noun is made from a French verb you can still hear, its feminine is -euse: danser, danseur, danseuse. Older learned words in -teur, taken from Latin, keep the Latin feminine and give -trice: acteur, actrice.",
  lim="A few jobs don't change: un / une dentiste, un / une journaliste, un / une médecin. For others the feminine with -e is recent and now usual: une professeure, une ingénieure, une autrice or une auteure.",
  sp="-er takes a grave accent in the feminine: infirmier → infirmière. -ien doubles the n: musicien → musicienne. In Québec, feminine job names have long been standard, in adverts and on business cards.",
  e="""vend[eur] (salesman) | vend[euse] | saleswoman, shop assistant | La vendeuse m'a montré trois modèles. | The shop assistant showed me three models.
serv[eur] (waiter) | serv[euse] | waitress | La serveuse apporte la carte. | The waitress is bringing the menu.
coiff[eur] (hairdresser) | coiff[euse] | hairdresser (woman) | Ma coiffeuse ouvre à dix heures. | My hairdresser opens at ten.
chant[eur] (singer) | chant[euse] | singer (woman) | Cette chanteuse a une voix superbe. | This singer has a superb voice.
ac[teur] (actor) | ac[trice] | actress | L'actrice joue le rôle d'une juge. | The actress plays a judge.
direc[teur] (director) | direc[trice] | head, director (woman) | La directrice accueille les parents. | The head is welcoming the parents.
traduc[teur] (translator) | traduc[trice] | translator (woman) | La traductrice travaille chez elle. | The translator works at home.
lec[teur] (reader) | lec[trice] | reader (woman) | C'est une grande lectrice de romans policiers. | She's a great reader of detective novels.
infirm[ier] (nurse) | infirm[ière] | nurse (woman) | L'infirmière passe le matin. | The nurse comes in the morning.
caiss[ier] (cashier) | caiss[ière] | cashier (woman) | La caissière est très aimable. | The cashier is very friendly.
pharmac[ien] (chemist) | pharmac[ienne] | chemist (woman) | Demande conseil à la pharmacienne. | Ask the chemist for advice.
music[ien] (musician) | music[ienne] | musician (woman) | Sa sœur est musicienne. | His sister is a musician.
avoc[at] (lawyer) | avoc[ate] | lawyer (woman) | Mon avocate connaît bien la loi. | My lawyer knows the law well.
agricul[teur] (farmer) | agricul[trice] | farmer (woman) | L'agricultrice vend ses légumes au marché. | The farmer sells her vegetables at the market."""),
dict(g="es", id="boutiques", t="Shops and shopkeepers: -erie, -er, -ier", ex=["boulanger", "boulangerie"], lv="a2", use="to say where you buy something or who you go to",
  pts=["r|The person: *-er* or *-ier*; the shop: *-erie*", "g|The shop is feminine: *la boucherie*", "w|chez + person, à + place: *chez le boucher, à la boucherie*", "s|n doubles: *poisson → poissonnerie*"],
  how="One word gives you a small street. Take the product or the craft: -er or -ier names the person, -erie the place where the work is done. The ending -erie also names a kind of goods or activity, as in «la pâtisserie», cakes in general.",
  lim="You can't form every shop this way: vegetables are sold in «un magasin de fruits et légumes» or «chez le primeur», shoes in «un magasin de chaussures», and a chemist's is «une pharmacie».",
  sp="The shop is always feminine. After a final n the consonant doubles: poisson → poissonnier, poissonnerie. The person's feminine is in -ère: une boulangère. A corner shop in Québec is «un dépanneur».",
  e="""boulang[er] (baker) | boulang[erie] | bakery, baker's | La boulangerie est au coin de la rue. | The bakery is on the corner.
bouch[er] (butcher) | bouch[erie] | butcher's shop | J'achète la viande à la boucherie. | I buy meat at the butcher's.
pâtiss[er] (to make pastry) | pâtiss[erie] | cake shop; pastry, cake | On vend de bons gâteaux dans cette pâtisserie. | They sell good cakes in this cake shop.
poisson (fish) | poisson[nerie] | fishmonger's | La poissonnerie est fermée le lundi. | The fishmonger's is closed on Mondays.
fromage (cheese) | froma[gerie] | cheese shop | Cette fromagerie propose cent fromages. | This cheese shop has a hundred cheeses.
fromage (cheese) | froma[ger] | cheesemonger | Demande au fromager un fromage de chèvre. | Ask the cheesemonger for a goat's cheese.
épic[ier] (grocer) | épic[erie] | grocer's, food shop | L'épicerie reste ouverte jusqu'à minuit. | The grocer's stays open until midnight. | In Québec, «faire l'épicerie» = to do the food shopping.
livre (book) | libr[aire] | bookseller | La libraire m'a conseillé ce roman. | The bookseller recommended this novel to me. | An older stem, libr-, as in «librairie».
bijou (jewel) | bijou[terie] | jeweller's | Il a choisi la bague dans une bijouterie. | He chose the ring at a jeweller's. | A t is slipped in between the vowels.
bijou (jewel) | bijou[tier] | jeweller | Le bijoutier répare aussi les montres. | The jeweller repairs watches too.
papier (paper) | pape[terie] | stationer's | J'ai besoin d'un cahier : je vais à la papeterie. | I need an exercise book: I'm going to the stationer's.
crêpe (pancake) | crêp[erie] | pancake restaurant | On dîne à la crêperie ce soir. | We're having dinner at the pancake restaurant tonight.
jardin (garden) | jardin[ier] | gardener | Le jardinier plante des tulipes. | The gardener is planting tulips.
cuisine (kitchen, cooking) | cuisin[ier] | cook | Le cuisinier prépare le plat du jour. | The cook is preparing the dish of the day. | «Une cuisinière» is a woman cook, and also a cooker."""),
dict(g="es", id="ette", t="Small things: -ette", ex=["fille", "fillette"], lv="b1", use="to talk about small things around you",
  pts=["r|-ette = small: *maison → maisonnette*", "g|Nearly always feminine: *une fourchette*", "w|Many have a meaning of their own: *une cigarette*", "t|To say 'little' freely, use *petit*"],
  how="The ending -ette makes the thing smaller, and often nicer. English borrowed it too, in kitchenette and cigarette. In most words the small size has become a separate object: une fourchette is a fork, no longer 'a little pitchfork'.",
  lim="You can't add -ette to any noun as you please. French usually says «un petit» or «une petite» + noun: une petite table, not «une tablette», which is a tablet or a bar of chocolate.",
  sp="Words in -ette are feminine: une assiette, une serviette. The few masculine ones, such as un squelette, do not contain this ending. The consonant may double: maison → maisonnette.",
  e="""fille (girl) | fill[ette] | little girl | Une fillette joue dans le parc. | A little girl is playing in the park.
maison (house) | maison[nette] | small house, cottage | Ils louent une maisonnette au bord du lac. | They rent a cottage by the lake.
fourche (pitchfork) | fourch[ette] | fork | Il me manque une fourchette. | I'm missing a fork.
table (table) | tabl[ette] | tablet; bar (of chocolate) | J'ai mangé une tablette de chocolat. | I ate a bar of chocolate.
camion (lorry) | camion[nette] | van | On a loué une camionnette pour déménager. | We hired a van to move house.
cloche (bell) | cloch[ette] | small bell | La clochette sonne quand on entre. | The little bell rings when you go in.
chaîne (chain) | chaîn[ette] | fine chain | Elle porte une chaînette en or. | She wears a fine gold chain.
boule (ball) | boul[ette] | meatball; small ball | Ces boulettes sont délicieuses. | These meatballs are delicious.
trompe (horn; trunk) | tromp[ette] | trumpet | Mon fils apprend la trompette. | My son is learning the trumpet.
opéra (opera) | opér[ette] | operetta | Ma grand-mère adore l'opérette. | My grandmother loves operetta.
statue (statue) | statu[ette] | statuette | Cette statuette vient du Mali. | This statuette comes from Mali.
poche (pocket) | poch[ette] | small bag; sleeve, cover | Range tes papiers dans cette pochette. | Put your papers in this wallet.
chemise (shirt) | chemis[ette] | short-sleeved shirt | Il fait chaud, mets une chemisette. | It's hot, put on a short-sleeved shirt.
barbe (beard) | barb[ichette] | goatee | Il s'est laissé pousser une barbichette. | He has grown a goatee. | Two small endings at once: -iche and -ette."""),
dict(g="es", id="contraires", t="Opposites: in-, im-, il-, ir-, mal-", ex=["possible", "impossible"], lv="b1", adj=1, use="to describe a situation or a person",
  pts=["r|*utile → inutile* · *heureux → malheureux*", "s|im- before p, b, m · ill- before l · irr- before r", "s|One n before a vowel: *inutile, inattendu*", "w|*sensible* has its own opposite: *insensible*"],
  how="In- comes from Latin and means 'not'. It bends to the next sound because it is easier to say: im- before p and b, il- before l, ir- before r. English borrowed the same rule, so most pairs look familiar. A second prefix, mal-, says 'badly'.",
  lim="Not every adjective accepts a prefix. Then use peu or pas: «pas cher», «peu pratique». And a few in- words are not negative at all: «inflammable» means that it catches fire.",
  sp="Before a vowel or a silent h, in- is said 'een': i-nutile, i-nhabité. Before a consonant it is nasal: incroyable. The double letters are written: illégal, irrégulier, immobile.",
  e="""possible (possible) | [im]possible | impossible | C'est impossible avant mardi. | It's impossible before Tuesday.
utile (useful) | [in]utile | useless, no use | Inutile de crier, il n'entend pas. | No use shouting, he can't hear.
patient (patient) | [im]patient | impatient | Je suis impatient de te voir. | I can't wait to see you.
connu (known) | [in]connu | unknown | Ce chanteur est inconnu en France. | This singer is unknown in France.
poli (polite) | [im]poli | rude, impolite | C'est impoli de téléphoner à table. | It's rude to phone at the table.
croyable (believable) | [in]croyable | incredible | Il m'est arrivé une histoire incroyable. | Something incredible happened to me.
complet (complete) | [in]complet | incomplete | Votre dossier est incomplet. | Your file is incomplete. | Feminine: «incomplète».
juste (fair) | [in]juste | unfair | Cette règle est injuste. | This rule is unfair.
légal (legal) | [il]légal | illegal | Se garer ici est illégal. | Parking here is illegal.
lisible (legible) | [il]lisible | illegible | Son écriture est illisible. | His handwriting is illegible.
régulier (regular) | [ir]régulier | irregular | « Aller » est un verbe irrégulier. | 'Aller' is an irregular verb.
responsable (responsible) | [ir]responsable | irresponsible | Conduire si vite, c'est irresponsable. | Driving so fast is irresponsible.
heureux (happy) | [mal]heureux | unhappy | Il est malheureux loin de sa famille. | He's unhappy far from his family.
honnête (honest) | [mal]honnête | dishonest | Ce vendeur est malhonnête. | This salesman is dishonest."""),
dict(g="es", id="defaire", t="Undoing: dé-, dés-, dis-", ex=["faire", "défaire"], lv="b1", use="to say what you do, did or will do",
  pts=["r|Undoes the action: *brancher → débrancher*", "s|dés- before a vowel or silent h: *désagréable, déshabiller*", "s|s doubled in *desserrer*: no accent", "w|*demander* and *devenir* have no such prefix"],
  how="Dé- comes from the Latin prefix dis-, 'apart'. On a verb it takes the action back: you do something up, then you undo it. Before a vowel the old s is still there, and is heard as z: dés‿habiller.",
  lim="Many verbs begin with de- or dé- without any idea of undoing: demander, décider, déjeuner. And some opposites are different words altogether: ouvrir / fermer, allumer / éteindre.",
  sp="Dé- before a consonant, dés- before a vowel or a silent h. Before a stem in s-, the spelling is often dess- without an accent: serrer → desserrer. Learned words keep dis-: disparaître.",
  e="""faire (to do) | [dé]faire | to undo, to unpack | Je défais ma valise. | I'm unpacking my suitcase.
brancher (to plug in) | [dé]brancher | to unplug | Débranche la lampe avant de la réparer. | Unplug the lamp before you repair it.
monter (to put up) | [dé]monter | to take apart | Il a démonté le lit pour le transporter. | He took the bed apart to move it.
coller (to stick) | [dé]coller | to take off; to unstick | L'avion décolle à midi. | The plane takes off at noon.
ranger (to tidy) | [dé]ranger | to disturb; to mess up | Excusez-moi de vous déranger. | I'm sorry to disturb you.
charger (to load, to charge) | [dé]charger | to unload; to run down | Aide-moi à décharger la voiture. | Help me unload the car.
geler (to freeze) | [dé]geler | to thaw | Le lac dégèle en avril. | The lake thaws in April.
bloquer (to block) | [dé]bloquer | to unblock | On m'a aidé à débloquer mon téléphone. | Somebody helped me unlock my phone.
couvrir (to cover) | [dé]couvrir | to discover | J'ai découvert un petit restaurant. | I've discovered a little restaurant.
conseiller (to advise) | [dé]conseiller | to advise against | Je te déconseille ce film. | I don't recommend that film.
habiller (to dress) | [dés]habiller | to undress | Il déshabille le bébé pour le bain. | He's undressing the baby for the bath.
obéir (to obey) | [dés]obéir | to disobey | Elle a désobéi à ses parents. | She disobeyed her parents.
agréable (pleasant) | [dés]agréable | unpleasant | Il y a une odeur désagréable ici. | There's an unpleasant smell here.
paraître (to appear) | [dis]paraître | to disappear | Mes lunettes ont disparu ! | My glasses have disappeared!"""),
dict(g="es", id="refaire", t="Again: re-, ré-, r-", ex=["faire", "refaire"], lv="b1", use="to say what you have done again or will do again",
  pts=["r|re- before a consonant: *relire*", "s|r- or ré- before a vowel: *rouvrir, réécrire*", "r|Also 'back': *revenir, rapporter*", "w|*regarder* is not 'to guard again'"],
  how="Re- says that the action happens again, or goes back to the start: revenir is to come back. English has it in rewrite and rebuild, but French uses it far more, even on everyday verbs: «rebonjour», hello again.",
  lim="With some verbs re- has lost its meaning: retourner is to go back, but also to turn over; remarquer is to notice; regarder is to look at. If the verb doesn't accept re-, add «encore une fois» or «de nouveau».",
  sp="Before a consonant re-, without an accent: relire, redire. Before a vowel, r- in older words (rouvrir, rajouter) and ré- in many others (réutiliser, réorganiser). Before s the letter often doubles: ressortir.",
  e="""faire (to do) | [re]faire | to do again | Je dois refaire cet exercice. | I have to do this exercise again.
lire (to read) | [re]lire | to read again | Relis ton texte avant de l'envoyer. | Read your text again before you send it.
venir (to come) | [re]venir | to come back | Revenez nous voir bientôt ! | Come back and see us soon!
prendre (to take) | [re]prendre | to take back; to start again | Les cours reprennent en septembre. | Classes start again in September. | «Reprendre du fromage» = to have some more cheese.
dire (to say) | [re]dire | to say again | Tu peux redire ton nom ? | Can you say your name again?
commencer (to begin) | [re]commencer | to start again | Il recommence à pleuvoir. | It's starting to rain again.
trouver (to find) | [re]trouver | to find again; to meet up with | J'ai retrouvé mes clés sous le lit. | I found my keys under the bed.
partir (to leave) | [re]partir | to set off again | Nous repartons demain matin. | We're setting off again tomorrow morning.
voir (to see) | [re]voir | to see again | J'espère vous revoir bientôt. | I hope to see you again soon. | «Au revoir» = until we see each other again.
construire (to build) | [re]construire | to rebuild | On a reconstruit l'école après l'incendie. | They rebuilt the school after the fire.
chauffer (to heat) | [ré]chauffer | to warm up, to reheat | Je réchauffe la soupe. | I'm warming up the soup.
ouvrir (to open) | [r]ouvrir | to reopen | Le musée rouvre ses portes lundi. | The museum reopens on Monday.
utiliser (to use) | [ré]utiliser | to reuse | Elle réutilise les bocaux en verre. | She reuses glass jars.
appeler (to call) | [r]appeler | to call back; to remind | Je vous rappelle dans cinq minutes. | I'll call you back in five minutes."""),
dict(g="es", id="verbenom", t="Verb → noun: -age, -ment, -ation, short forms", ex=["changer", "changement"], lv="b1", use="in a short sentence about your work or your plans",
  pts=["r|-ment: *changer → changement*", "r|-ation: *réparer → réparation*", "r|-age: *garer → garage*, often a technical action", "g|-ment, -age masculine; -ation, -ure feminine", "w|You can't predict which: learn the pairs"],
  how="A noun lets you put a whole action into one word, and that is the secret of headlines and essays: «On a fermé l'usine» becomes «la fermeture de l'usine». The endings go back to Latin; -age tends to name practical or technical work.",
  lim="The ending can't be guessed from the verb, and two nouns from one verb may differ: «le changement» is any change, «le change» is currency exchange. Some nouns are simply short: arrêter → un arrêt, essayer → un essai.",
  sp="-ment and -age are masculine, -ation, -tion, -ure and -ée are feminine. Verbs in -ir often add -iss-: établir → établissement. -quer becomes -cation: expliquer → explication.",
  e="""chang[er] (to change) | change[ment] | change | Il y a un changement de programme. | There's a change of plan.
déménag[er] (to move house) | déménage[ment] | house move | Le déménagement est prévu samedi. | The move is planned for Saturday.
log[er] (to house) | loge[ment] | housing, accommodation | Trouver un logement est difficile ici. | Finding somewhere to live is hard here.
enseign[er] (to teach) | enseigne[ment] | teaching | Elle travaille dans l'enseignement. | She works in teaching.
répar[er] (to repair) | répar[ation] | repair | La réparation coûte cent euros. | The repair costs a hundred euros.
prépar[er] (to prepare) | prépar[ation] | preparation | La préparation dure vingt minutes. | It takes twenty minutes to prepare.
organis[er] (to organise) | organis[ation] | organisation | L'organisation du festival est parfaite. | The festival is perfectly organised.
augment[er] (to increase) | augment[ation] | increase; pay rise | J'ai demandé une augmentation. | I asked for a pay rise.
nettoy[er] (to clean) | nettoy[age] | cleaning | Le nettoyage du bureau se fait le soir. | The office is cleaned in the evening.
jardin[er] (to garden) | jardin[age] | gardening | Mon père adore le jardinage. | My father loves gardening.
bricol[er] (to do odd jobs) | bricol[age] | DIY | Il passe ses week-ends à faire du bricolage. | He spends his weekends doing DIY. | In Québec, the weekend is «la fin de semaine».
ouvr[ir] (to open) | ouver[ture] | opening | L'ouverture du magasin est à neuf heures. | The shop opens at nine.
arriv[er] (to arrive) | arriv[ée] | arrival | Appelle-moi à ton arrivée. | Call me when you arrive.
arrêt[er] (to stop) | arrê[t] | stop | Descendez au prochain arrêt. | Get off at the next stop. | A short form: no ending at all."""),
dict(g="es", id="adjnom", t="Adjective → noun: -esse, -té, -eur, -ise", ex=["triste", "tristesse"], lv="b1", use="to talk about a quality or a feeling",
  pts=["r|-esse: *gentil → gentillesse*", "r|-eur for sizes and colours: *grand → grandeur*", "g|All feminine here: *la douceur, la beauté*", "w|*la bêtise* is stupidity, and also a silly thing done"],
  how="These nouns name a quality on its own: sadness, beauty, width. The endings go back to Latin. -eur is found with sizes and sensations, -té and -ité above all with ideas, -esse and -ise with character.",
  lim="Many everyday qualities have another kind of noun: courageux → le courage, calme → le calme, silencieux → le silence. As usual, learn the pair rather than building it.",
  sp="The nouns in this list are all feminine, even those in -eur: la largeur, la chaleur (unlike people and machines in -eur). Start from the feminine for many: gentille → gentillesse, douce → douceur.",
  e="""triste (sad) | trist[esse] | sadness | Elle a lu la lettre avec tristesse. | She read the letter with sadness.
gentil (kind) | gentil[lesse] | kindness | Merci de votre gentillesse. | Thank you for your kindness.
jeune (young) | jeun[esse] | youth | Il a vécu à Alger dans sa jeunesse. | He lived in Algiers in his youth.
riche (rich) | rich[esse] | wealth, richness | La richesse de cette langue m'étonne. | The richness of this language amazes me.
beau (beautiful) | beau[té] | beauty | J'admire la beauté du paysage. | I admire the beauty of the landscape.
propre (clean) | propre[té] | cleanliness | La propreté des rues est une priorité. | Clean streets are a priority. | Not «propriété», which is property.
facile (easy) | facil[ité] | ease | Elle apprend avec facilité. | She learns with ease.
égal (equal) | égal[ité] | equality | Ils défendent l'égalité entre les femmes et les hommes. | They defend equality between women and men.
grand (big) | grand[eur] | size, greatness | Ces deux boîtes sont de la même grandeur. | These two boxes are the same size.
large (wide) | larg[eur] | width | Mesure la largeur de la fenêtre. | Measure the width of the window.
doux (soft, mild) | douc[eur] | softness, gentleness | Il parle toujours avec douceur. | He always speaks gently.
chaud (hot) | chal[eur] | heat | Je ne supporte pas la chaleur. | I can't stand the heat. | Froid → «le froid»: no special ending.
gourmand (fond of food) | gourmand[ise] | love of food; treat | J'ai repris du dessert par gourmandise. | I had more dessert because I love my food.
franc (frank) | franch[ise] | frankness | J'apprécie ta franchise. | I appreciate your frankness. | From the feminine «franche»."""),
dict(g="es", id="adverbes", t="Adjective → adverb: -ment", ex=["heureux", "heureusement"], lv="b1", use="to say how somebody does something",
  pts=["r|Feminine + -ment: *lente → lentement*", "r|Ends in a vowel? Straight on: *poli → poliment*", "s|-ant → *-amment* · -ent → *-emment*", "w|bon → *bien* · mauvais → *mal*"],
  how="Say the feminine aloud and add -ment: heureuse, heureusement. The rule is so regular because the ending was once a separate feminine noun, and the adjective agreed with it. Adjectives in -ant and -ent didn't have a feminine of their own in Old French, hence -amment, -emment.",
  lim="Not every adjective gives an adverb in use: with content or fatigué, French says «d'un air content», «d'un air fatigué». Some adjectives serve as adverbs as they are: parler fort, sentir bon, travailler dur.",
  sp="-amment and -emment are pronounced alike and always have two m's. A few adverbs take an é: précis → précisément, énorme → énormément. Lent is an exception among the -ent words: lentement.",
  e="""heureux (happy) | heureuse[ment] | fortunately | Heureusement, personne n'est blessé. | Fortunately nobody is hurt.
lent (slow) | lente[ment] | slowly | Pouvez-vous parler plus lentement ? | Can you speak more slowly?
doux (soft) | douce[ment] | gently, quietly | Ferme la porte doucement. | Close the door gently.
sérieux (serious) | sérieuse[ment] | seriously | Elle travaille sérieusement. | She works seriously.
franc (frank) | franche[ment] | frankly | Franchement, je préfère l'autre. | Frankly, I prefer the other one.
long (long) | longue[ment] | at length | Ils ont longuement parlé de l'avenir. | They talked at length about the future.
facile (easy) | facile[ment] | easily | On trouve facilement une place ici. | You easily find a space here.
poli (polite) | poli[ment] | politely | Il a poliment refusé. | He politely refused.
vrai (true) | vrai[ment] | really | Tu es vraiment sûr ? | Are you really sure?
gentil (kind) | genti[ment] | kindly, nicely | Elle m'a gentiment aidé. | She kindly helped me. | The l disappears.
précis (precise) | précisé[ment] | precisely | Dites-moi précisément l'heure. | Tell me the time precisely.
constant (constant) | const[amment] | constantly | Il regarde constamment son téléphone. | He's constantly looking at his phone.
évident (obvious) | évid[emment] | obviously, of course | Évidemment, j'ai oublié mes clés ! | Of course, I've forgotten my keys! | It means 'of course' more often than 'evidently'.
prudent (careful) | prud[emment] | carefully | Conduisez prudemment, il y a du verglas. | Drive carefully, there's black ice."""),
]
