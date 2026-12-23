"""Route DELF: informal French for the caption window, song lyrics and Words › Informal (engine_videos.py puts it in the page).
SHORT  what is said -> what it stands for (English). SLANG word -> [meaning, where it's used]. PHRASE two words. JARGON sport and weather.
Only words that are informal in most of their uses: a word with a common neutral meaning says so, or stays out."""
SHORT = {}
for ln in """
j'suis=je suis (I am)|chuis=je suis (I am)|j'sais=je sais (I know)|chais=je sais (I know)|j'peux=je peux (I can)|j'veux=je veux (I want)|j'vais=je vais (I'm going)|j'crois=je crois (I think)|j'te=je te (I … you)|j'me=je me (I … myself)|j'dis=je dis (I say)
t'es=tu es (you are)|t'as=tu as (you have)|t'étais=tu étais (you were)|t'avais=tu avais (you had)|t'auras=tu auras (you'll have)|t'aurais=tu aurais (you would have)|t'inquiète=ne t'inquiète pas (don't worry)|t'façon=de toute façon (anyway)
y'a=il y a (there is, there are)|ya=il y a (there is, there are)|y'avait=il y avait (there was)|y'aura=il y aura (there will be)|i'=il (he)|qu'est-c'=qu'est-ce (what)|p'tit=petit (small)|p'tite=petite (small)|p'tits=petits (small)|p'tites=petites (small)|ptit=petit (small)|ptite=petite (small)|p'têt=peut-être (perhaps)|ptet=peut-être (perhaps)|p'is=puis (then)|pis=puis (then, and; Québec)
v'là=voilà (here is)|vlà=voilà (here is)|d'jà=déjà (already)|m'man=maman (mum)|p'pa=papa (dad)|s'te=cette (this)|c'te=cette (this)|s'cuse=excuse-moi (sorry)|scuse=excuse-moi (sorry)|'tain=putain (damn; vulgar)|çui=celui (the one)|quéqu'un=quelqu'un (someone)|quequ'chose=quelque chose (something)
appart=appartement (flat)|appli=application (app)|aprem=après-midi (afternoon)|apéro=apéritif (drinks before a meal)|bac=baccalauréat (the end-of-school exam)|ciné=cinéma (cinema)|resto=restaurant (restaurant)|restos=restaurants (restaurants)|prof=professeur (teacher)|profs=professeurs (teachers)|ado=adolescent (teenager)|ados=adolescents (teenagers)
dispo=disponible (free, available)|sympa=sympathique (nice)|sympas=sympathiques (nice)|dico=dictionnaire (dictionary)|fac=faculté (university)|impec=impeccable (perfect)|manif=manifestation (street protest)|manifs=manifestations (street protests)|exam=examen (exam)|exams=examens (exams)|frigo=réfrigérateur (fridge)|ordi=ordinateur (computer)|perso=personnellement (personally)|petit-déj=petit-déjeuner (breakfast)|déj=déjeuner (lunch)|pub=publicité (advert)|pubs=publicités (adverts)|clim=climatisation (air conditioning)|accro=accroché (hooked, addicted)|coloc=colocataire (flatmate)|colocs=colocataires (flatmates)|kiné=kinésithérapeute (physiotherapist)|véto=vétérinaire (vet)|psy=psychologue (therapist)|maths=mathématiques (maths)|réu=réunion (meeting)|réduc=réduction (discount)|imper=imperméable (raincoat)|intello=intellectuel (brainy)|actu=actualité (the news)|infos=informations (the news)|foot=football (football)|basket=basket-ball (basketball; also 'trainer')|matos=matériel (gear)|proprio=propriétaire (landlord)|alloc=allocation (benefit payment)|bio=biologique (organic)|édito=éditorial (editorial)|hosto=hôpital (hospital)|dirlo=directeur (head teacher)|mdr=mort de rire (laughing out loud)|bcp=beaucoup (a lot)|pk=pourquoi (why)|stp=s'il te plaît (please)|svp=s'il vous plaît (please)|dsl=désolé (sorry)|rdv=rendez-vous (appointment)|cad=c'est-à-dire (that is)
chus=je suis (I am; Québec)|j'vas=je vais (I'm going; Québec)|m'as=je vais (I'm going to; Québec)|icitte=ici (here; Québec)|moé=moi (me; Québec)|toé=toi (you; Québec)|faque=ça fait que (so; Québec)|fait'que=ça fait que (so; Québec)|dépan=dépanneur (corner shop; Québec)|cell=cellulaire (mobile phone; Québec)|astheure=à cette heure (now; Québec, Belgium)|ben=bien (well)
""".strip().split("\n"):
    for p in ln.split("|"):
        a, b = p.split("=", 1); assert "(" in b and b.endswith(")"), p; SHORT[a] = b

SLANG = {}
for where, ws in {
 "France, everywhere": "truc=thing, stuff|trucs=things, stuff|machin=thingy, what's-his-name|bidule=thingy|mec=guy, bloke; boyfriend|mecs=guys|nana=girl, woman|nanas=girls|gars=guy, lad|pote=mate, friend|potes=mates, friends|gosse=kid|gosses=kids|gamin=kid|gamine=little girl|môme=kid|boulot=work, job|bosser=to work|bosse=works; also 'bump'|bossé=worked|taf=work, job|fric=money|pognon=money|thune=money|thunes=money|blé=money; also 'wheat'|balles=euros, francs; also 'bullets, balls'|bagnole=car|caisse=car; also 'till, box'|bouffe=food|bouffer=to eat|bouffé=eaten|flic=policeman|flics=police|fringues=clothes|godasses=shoes|pompes=shoes; also 'pumps, press-ups'|flotte=water, rain; also 'fleet'|pinard=wine|clope=cigarette|clopes=cigarettes|bouquin=book|bouquins=books|bouquiner=to read|piaule=room|baraque=house|bled=village, back home (from Arabic)|toubib=doctor (from Arabic)|chouette=great, nice; also 'owl'|génial=great, brilliant|marrant=funny|marrante=funny|rigolo=funny|rigoler=to laugh, to joke|dingue=crazy, amazing|dingues=crazy|ouf=crazy, amazing (fou backwards)|nul=rubbish|nulle=rubbish|moche=ugly|moches=ugly|crevé=worn out|crevée=worn out|vachement=really, very|carrément=totally|hyper=really, very|trouille=fear|flemme=laziness, can't be bothered|cafard=the blues; also 'cockroach'|râler=to grumble|râle=grumbles|engueuler=to tell off, to shout at|piger=to understand|pige=get it, understand|pigé=got it|capter=to get it, to understand|kiffer=to love, to enjoy (from Arabic)|kiffe=loves, enjoys (from Arabic)|kiffé=loved, enjoyed|kif=pleasure (from Arabic)|galère=hassle, struggle|galérer=to struggle|draguer=to chat someone up|largué=dumped; lost|larguée=dumped; lost|foutre=to do, to put (vulgar)|foutu=done for|foutue=done for|foutus=done for|bordel=mess (vulgar)|merde=damn, shit (vulgar)|putain=damn (vulgar)|con=idiot (vulgar)|conne=idiot (vulgar)|connard=bastard (vulgar)|connerie=stupid thing (vulgar)|conneries=nonsense (vulgar)|emmerder=to annoy (vulgar)|chiant=annoying (vulgar)|chiante=annoying (vulgar)|dégueulasse=disgusting|dégueu=disgusting|gueule=face, mouth (rude)|pif=nose|bide=belly; a flop|costaud=strong, sturdy|bourré=drunk|bourrée=drunk|fauché=broke|fauchée=broke|radin=stingy|radine=stingy|fastoche=easy-peasy|dodo=sleep (children's word)|bisou=kiss|bisous=kisses|bosseur=hard worker|baratin=smooth talk|pagaille=mess|gaffe=blunder|bobo=trendy middle-class person; also 'small hurt'|ouais=yeah|bah=well|nan=nope|wesh=hey, what's up (from Arabic)|chelou=weird (louche backwards)|meuf=girl, woman (femme backwards)|meufs=girls (femmes backwards)|keuf=policeman (flic backwards)|keufs=police (flics backwards)|relou=annoying (lourd backwards)|relous=annoying (lourds backwards)|teuf=party (fête backwards)|zarbi=weird (bizarre backwards)|reuf=brother (frère backwards)|reum=mother (mère backwards)|vénère=angry (énervé backwards)|teubé=stupid (bête backwards)|cimer=thanks (merci backwards)|caillera=thug (racaille backwards)|beurette=young woman of North African family (now offensive)|daron=father|daronne=mother|frérot=brother, mate|frangin=brother|frangine=sister|frelon=brother (young people); also 'hornet'|seum=bitterness, being gutted (from Arabic)|bail=thing, plan (young people); also 'lease'|thug=thug, tough guy (from English)|swag=style (from English)|cringe=embarrassing (from English)|stylé=cool, stylish|stylée=cool, stylish|frais=cool; also 'fresh'|banger=great song (from English)|charo=womaniser|bolosse=loser|boloss=loser|blase=name (slang)|poto=mate|miskine=poor thing (from Arabic)|hess=hardship (from Arabic)|zbeul=mess, chaos (from Arabic)|starfoullah=God forgive me (from Arabic)|bicrave=to deal drugs",
 "Québec": "char=car; also 'tank'|chars=cars; also 'tanks'|chum=boyfriend, friend|chums=friends|niaiseux=silly|niaiseuse=silly|niaiser=to mess about, to tease|tannant=annoying|tannante=annoying|tanné=fed up|tannée=fed up|pantoute=not at all|magasiner=to go shopping|magasinage=shopping|dépanneur=corner shop; also 'repairman'|bébelle=gadget, toy|bébelles=gadgets, toys|quétaine=tacky|quétaines=tacky|poutine=chips with cheese curds and gravy|tuque=woolly hat|guenille=cloth, rag|jaser=to chat|jase=chats|barrer=to lock; also 'to cross out'|cellulaire=mobile phone|blonde=girlfriend; also 'blonde'|bienvenue=you're welcome; also 'welcome'|achaler=to bother|capoter=to freak out, to love it|capote=freaks out; also 'coat, condom'|tabarnak=strong swear word (from church vocabulary)|câlisse=strong swear word (from church vocabulary)|crisse=swear word (from church vocabulary)|ostie=swear word (from church vocabulary)|tabarnouche=mild 'damn'|correct=OK, fine|plate=boring; also 'flat'|frette=freezing cold|gosses=balls (vulgar in Québec); 'kids' in France|piasse=dollar|piasses=dollars|cenne=cent|cennes=cents|toune=song|tounes=songs|gang=group of friends; also 'gang'|pogner=to catch, to grab|pogné=stuck, caught|maudit=damned|maudite=damned|coudonc=well, say…|envoye=come on|tiguidou=all good|motton=lump, wad of cash|sacrer=to swear",
 "Belgium": "drache=heavy rain|dracher=to pour with rain|kot=student room|kots=student rooms|guindaille=student party|brol=mess, junk|carabistouille=tall story|carabistouilles=nonsense|septante=seventy|nonante=ninety|gsm=mobile phone|dikkenek=show-off|zwanze=joking, Brussels humour|savoir=can, to be able to; elsewhere 'to know'",
 "Switzerland": "natel=mobile phone|huitante=eighty|panosse=floor cloth, mop|cornet=carrier bag; elsewhere 'cone'|foehn=hairdryer; also a warm wind|santé=bless you, cheers; also 'health'|adieu=hello or bye (informal); elsewhere 'farewell'",
 "West and Central Africa": "go=girl, girlfriend|gnaga=to party|ambiancer=to liven up a party|ambianceur=party lover|ambianceurs=party lovers|sapeur=elegant dresser (Congo); also 'firefighter'|sape=elegant dressing|toubab=white person, European|goudron=tarred road; also 'tar'|maquis=small open-air restaurant; also 'scrubland'|enjailler=to have fun (Côte d'Ivoire)|enjaillement=having fun (Côte d'Ivoire)|djo=guy (Côte d'Ivoire)|gbaka=minibus (Côte d'Ivoire)|dja=to kill it, to shine (Côte d'Ivoire)|gâter=to spoil, to break|cadeauter=to give as a present|essencerie=petrol station|alphabète=person who can read|maboul=crazy (from Arabic)|chap=quickly, fast|kpakpato=gossip, nosy person (Côte d'Ivoire)",
}.items():
    for p in ws.split("|"):
        a, b = p.split("=", 1)
        SLANG.setdefault(a, [b, where])
# words whose neutral sense is the usual one: colouring them in every caption would mislead
for w in ("bosse", "blé", "caisse", "flotte", "frais", "correct", "plate", "blonde", "bienvenue", "savoir", "adieu", "santé", "go", "gang", "cornet", "maquis", "goudron", "barrer", "balles", "pompes", "capote", "bail", "nul", "nulle", "alphabète", "gâter", "maudit", "maudite", "beurette", "sacrer", "bide", "motton", "guenille", "dja", "chap", "foehn", "poutine", "râle", "jase", "gnaga", "sape", "frelon", "blase"): SLANG.pop(w, None)

PHRASE = {k: v.split("@") for k, v in (p.split("=", 1) for p in """du coup=so, as a result (filler)@France
en mode=like, being all (filler)@France
genre que=like, as if@France
ça roule=all good, deal@everywhere
ça marche=OK, deal; also 'it works'@everywhere
ça gaze=how's it going? all good@France
ça baigne=everything's fine@France
ça craint=that's bad, dodgy@France
ça déchire=it's awesome@France
laisse tomber=forget it, drop it@everywhere
tu parles=you must be joking; you bet@everywhere
bon ben=well then@everywhere
ben oui=of course, well yes@everywhere
ben non=of course not@everywhere
n'importe quoi=nonsense; anything@everywhere
pas mal=not bad; quite a lot@everywhere
tant pis=too bad, never mind@everywhere
quoi d'neuf=what's new?@everywhere
ta gueule=shut up (vulgar)@everywhere
fait chier=damn, it's a pain (vulgar)@everywhere
mon vieux=mate, old chap@France
ma puce=sweetheart@France
mon pote=mate@France
le fun=fun@Québec
ben là=come on now@Québec
une fois=(at the end of a sentence) just, now; also 'once'@Belgium
on dit quoi=how's it going?@West Africa""".split("\n")) if len(k.split()) == 2}

JARGON = dict(p.split("=", 1) for p in """remontada=a spectacular comeback (sport)
penalty=penalty kick (football)
penaltys=penalty kicks (football)
corner=corner kick (football)
doublé=two goals or two titles (sport)
triplé=three goals or three titles (sport)
mercato=the transfer market (football)
lucarne=the top corner of the goal (football); also 'small window'
gardien=goalkeeper (sport); also 'caretaker'
buteur=goal scorer (football)
vestiaire=dressing room (sport)
peloton=the main group of riders (cycling)
échappée=a breakaway (cycling)
grimpeur=a climber (cycling)
ippon=a full-point throw (judo)
waza=technique; waza-ari, a half point (judo)
bleus=France's national team (sport); also 'blue'
mêlée=scrum (rugby)
rondelle=puck (ice hockey, Québec); also 'slice, washer'
palet=puck (ice hockey, France)
éclaircie=a sunny spell (weather)
éclaircies=sunny spells (weather)
averse=a shower (weather)
averses=showers (weather)
bruine=drizzle (weather)
crachin=fine drizzle (weather)
anticyclone=a high-pressure system (weather)
canicule=a heatwave (weather)
verglas=black ice (weather)
poudrerie=blowing snow (weather, Québec)
redoux=a mild spell (weather)
giboulée=a sudden spring shower (weather)
giboulées=sudden spring showers (weather)
mistral=a strong cold north wind (weather, Provence)
tramontane=a cold north-west wind (weather, Languedoc)
embellie=a bright spell (weather)""".split("\n"))

# words with an apostrophe of their own, which the dictionary files in two pieces
WHOLE = {k: v for a, v in {"aujourd'hui": "today", "quelqu'un": "someone", "quelqu'une": "someone (feminine)", "presqu'île": "peninsula", "prud'homme": "member of an employment court", "prud'hommes": "employment court", "main-d'œuvre": "workforce", "entr'acte": "interval", "chef-d'œuvre": "masterpiece"}.items() if "-" not in a for k in (a, a.replace("'", "\u2019"))}
