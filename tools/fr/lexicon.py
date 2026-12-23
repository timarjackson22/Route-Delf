"""Route DELF · the small French–English dictionary behind tap-a-word, Verbatim and the read-aloud voice switch.
build(units, texts) → {form: [lemma or "", part of speech, English, -1]}: the lessons' vocabulary with its feminines and plurals,
the texts' glossaries, the verbs below with every form A1 meets, and the little words.
missing(TG, sentences) lists the French words nobody explains: practice.py stops on them, so every word a learner can tap has a meaning."""
import re

# ---- verbs ----
ER = """parler=to speak, to talk|habiter=to live (in a place)|travailler=to work|regarder=to watch, to look at|écouter=to listen to|déjeuner=to have lunch|dîner=to have dinner|rentrer=to go home, to come home
chercher=to look for|chanter=to sing|danser=to dance|cuisiner=to cook|voyager=to travel|nager=to swim|jouer=to play|aimer=to like, to love|adorer=to love|détester=to hate|préférer=to prefer|manger=to eat
acheter=to buy|marcher=to walk|demander=to ask|fermer=to close|visiter=to visit (a place)|tourner=to turn|traverser=to cross|coûter=to cost|payer=to pay|réserver=to book|épeler=to spell|appeler=to call
arriver=to arrive|rester=to stay|commencer=to start|donner=to give|trouver=to find|porter=to wear, to carry|étudier=to study|inviter=to invite|téléphoner=to phone|passer=to spend (time), to pass|continuer=to continue
aider=to help|répéter=to repeat|entrer=to go in, to come in|monter=to go up|oublier=to forget|penser=to think|laver=to wash|lever=to raise|coucher=to put to bed|doucher=to shower|habiller=to dress|réveiller=to wake (someone)
apporter=to bring|quitter=to leave (a place)|utiliser=to use|gagner=to win, to earn|louer=to rent|pratiquer=to practise|tutoyer=to say tu to|magasiner=to go shopping (Québec)|souhaiter=to wish|neiger=to snow|raconter=to tell (a story)|présenter=to introduce|compléter=to complete|terminer=to finish|envoyer=to send|discuter=to chat, to discuss|décider=to decide|goûter=to taste"""
# infinitive = gloss : je, tu, il, nous, vous, ils : participle : other forms
IRR = """être=to be:suis,es,est,sommes,êtes,sont:été:était,étais,étaient
avoir=to have:ai,as,a,avons,avez,ont:eu:avait,avais
aller=to go:vais,vas,va,allons,allez,vont:allé:
faire=to do, to make:fais,fais,fait,faisons,faites,font:fait:
prendre=to take:prends,prends,prend,prenons,prenez,prennent:pris:
apprendre=to learn:apprends,apprends,apprend,apprenons,apprenez,apprennent:appris:
comprendre=to understand:comprends,comprends,comprend,comprenons,comprenez,comprennent:compris:
vouloir=to want:veux,veux,veut,voulons,voulez,veulent:voulu:voudrais,voudrait,voudrions,voudriez
pouvoir=can, to be able to:peux,peux,peut,pouvons,pouvez,peuvent:pu:pourrais,pourriez
devoir=to have to, must:dois,dois,doit,devons,devez,doivent:dû:
savoir=to know (a fact, how to):sais,sais,sait,savons,savez,savent:su:
connaître=to know (a person, a place):connais,connais,connaît,connaissons,connaissez,connaissent:connu:
venir=to come:viens,viens,vient,venons,venez,viennent:venu:
partir=to leave:pars,pars,part,partons,partez,partent:parti:
sortir=to go out:sors,sors,sort,sortons,sortez,sortent:sorti:
dormir=to sleep:dors,dors,dort,dormons,dormez,dorment:dormi:
lire=to read:lis,lis,lit,lisons,lisez,lisent:lu:
écrire=to write:écris,écris,écrit,écrivons,écrivez,écrivent:écrit:
dire=to say:dis,dis,dit,disons,dites,disent:dit:
voir=to see:vois,vois,voit,voyons,voyez,voient:vu:
boire=to drink:bois,bois,boit,buvons,buvez,boivent:bu:
mettre=to put:mets,mets,met,mettons,mettez,mettent:mis:
finir=to finish:finis,finis,finit,finissons,finissez,finissent:fini:
choisir=to choose:choisis,choisis,choisit,choisissons,choisissez,choisissent:choisi:
attendre=to wait for:attends,attends,attend,attendons,attendez,attendent:attendu:
rendre=to give back (rendre visite à = to visit someone):rends,rends,rend,rendons,rendez,rendent:rendu:
descendre=to go down:descends,descends,descend,descendons,descendez,descendent:descendu:
vendre=to sell:vends,vends,vend,vendons,vendez,vendent:vendu:
répondre=to answer:réponds,réponds,répond,répondons,répondez,répondent:répondu:
ouvrir=to open:ouvre,ouvres,ouvre,ouvrons,ouvrez,ouvrent:ouvert:
courir=to run:cours,cours,court,courons,courez,courent:couru:
pleuvoir=to rain:,,pleut,,,:plu:
naître=to be born:,,naît,,,naissent:né:
mourir=to die:,,meurt,,,meurent:mort:"""

def er_forms(v):
    st, sil = v[:-2], v[:-2]                       # sil = the stem before a silent ending
    if v in ("appeler", "épeler"): sil = st + "l"
    elif v in ("acheter", "lever"): sil = st[:-2] + "è" + st[-1]
    elif v in ("préférer", "répéter", "compléter"): sil = st[:-2] + "è" + st[-1] if st[-2] == "é" else st
    elif re.search("(oy|uy)$", st): sil = st[:-1] + "i"
    nous = st + "e" if st.endswith("g") else st[:-1] + "ç" if st.endswith("c") else st
    pres = [sil + "e", sil + "es", sil + "e", nous + "ons", st + "ez", sil + "ent"]
    pp = st + "é"
    return pres, pp

def verbs():
    out = []
    for e in re.split(r"[|\n]", ER):
        v, g = e.split("=")
        pres, pp = er_forms(v)
        out.append((v, g, pres, pp, []))
    for ln in IRR.split("\n"):
        head, pres, pp, more = ln.split(":")
        v, g = head.split("=", 1)
        out.append((v, g, pres.split(","), pp, [x for x in more.split(",") if x]))
    return out

# ---- the little words ----
SMALL = """pron|je=I|j=I (before a vowel)|tu=you (informal)|il=he, it|elle=she, it, her|on=we, people|nous=we, us|vous=you (polite or plural)|ils=they|elles=they (women)|me=me, myself|m=me, myself|te=you, yourself|t=you, yourself|se=himself, herself, themselves|s=himself, herself; if (s'il)|moi=me|toi=you|lui=him|eux=them|ce=it, this|c=it, this|ça=it, that|cela=that|qui=who|que=that, what|qu=that, what|quoi=what|rien=nothing|personne=nobody|tout=everything, all|y=there|en=in, by; some|celui=the one
det|le=the|la=the|l=the|les=the|un=a, one|une=a, one|des=some, of the|du=some, of the|d=of, some|au=to the, at the|aux=to the, at the|mon=my|ma=my|mes=my|ton=your|ta=your|tes=your|son=his, her|sa=his, her|ses=his, her|notre=our|nos=our|votre=your|vos=your|leur=their|leurs=their|cet=this|cette=this|ces=these|quel=which, what|quelle=which, what|quels=which, what|quelles=which, what|chaque=each|plusieurs=several|autre=other|autres=others|toute=all|tous=all|toutes=all
prep|à=to, at, in|de=of, from|dans=in|sur=on|sous=under|devant=in front of|derrière=behind|entre=between|avec=with|sans=without|pour=for|par=by|chez=at (someone's home)|vers=around, towards|près=near|loin=far|face=opposite (en face de)|côté=side (à côté de = next to)|coin=corner|jusqu=until, as far as|voici=here is|voilà=there is, here you are|depuis=since, for|pendant=during|après=after|avant=before
conj|et=and|ou=or|mais=but|parce=because (parce que)|si=if, so|donc=so|quand=when|comme=like, as|car=because
adv|ne=not (ne … pas)|n=not (n' … pas)|pas=not|plus=more; no longer (ne … plus)|jamais=never|non=no|oui=yes|très=very|bien=well|mal=badly|aussi=also, too|trop=too, too much|assez=quite, enough|ici=here|là=there, that|où=where|comment=how|pourquoi=why|combien=how much, how many|maintenant=now|toujours=always|souvent=often|parfois=sometimes|quelquefois=sometimes|rarement=rarely|beaucoup=a lot|peu=little (un peu = a little)|tôt=early|tard=late|ensuite=then|puis=then|enfin=finally|abord=first (d'abord)|droit=straight (tout droit)|hier=yesterday|demain=tomorrow|aujourd=today|hui=today|loin=far|moins=less, minus, to|encore=again, still|déjà=already|ensemble=together|surtout=especially|environ=about|seulement=only|vite=quickly|vraiment=really|gauche=left|droite=right|est-ce=(question marker)|peut-être=maybe
interj|bonjour=hello, good morning|bonsoir=good evening|salut=hi, bye|merci=thank you|pardon=sorry, excuse me|bravo=well done|allô=hello (on the phone)|euh=er|attention=attention, careful|bienvenue=welcome|bisous=kisses (end of a message)|cordialement=kind regards|désolé=sorry|désolée=sorry|super=great|accord=agreement (d'accord = OK)|plaît=(s'il vous plaît = please)|revoir=(au revoir = goodbye)|bientôt=soon|rendez=meeting (rendez-vous)
num|zéro=zero|deux=two|trois=three|quatre=four|cinq=five|six=six|sept=seven|huit=eight|neuf=nine|dix=ten|onze=eleven|douze=twelve|treize=thirteen|quatorze=fourteen|quinze=fifteen|seize=sixteen|vingt=twenty|vingts=twenties (quatre-vingts = eighty)|trente=thirty|quarante=forty|cinquante=fifty|soixante=sixty|cent=a hundred|cents=hundreds|mille=a thousand|premier=first|première=first|deuxième=second|troisième=third|quatrième=fourth|cinquième=fifth|dernier=last|dernière=last|prochain=next|prochaine=next|demi=half|demie=half past|quart=quarter|midi=noon|minuit=midnight"""
# everyday words the lessons use without listing them
NOUNS = """ami/amis=friend|amie/amies=friend (female)|homme/hommes=man|monde=world (tout le monde = everybody)|heure/heures=hour, time|minute/minutes=minute|jour/jours=day|journée/journées=day|soirée/soirées=evening|matin/matins=morning|midi=noon|soir/soirs=evening|nuit/nuits=night|semaine/semaines=week|week=(week-end = weekend)|end=(week-end = weekend)|mois=month|an/ans=year|année/années=year|date/dates=date|fois=time (une fois = once)
anniversaire/anniversaires=birthday|nom/noms=name, surname|prénom/prénoms=first name|adresse/adresses=address|numéro/numéros=number|mail/mails=email|courriel/courriels=email (Québec)|message/messages=message|carte/cartes=card, menu|photo/photos=photo|ville/villes=town, city|pays=country|centre/centres=centre|train/trains=train|bus=bus|métro/métros=metro|avion/avions=plane|taxi/taxis=taxi|char/chars=car (Québec)|billet/billets=ticket|hôtel/hôtels=hotel|restaurant/restaurants=restaurant|café/cafés=coffee, café|cinéma/cinémas=cinema|magasin/magasins=shop|plage/plages=beach|campagne=countryside|montagne/montagnes=mountain|mer=sea|chose/choses=thing|euro/euros=euro|dollar/dollars=dollar|prix=price, prize|chat/chats=cat|chien/chiens=dog|film/films=film|musique=music|sport/sports=sport|football=football|foot=football|tennis=tennis|guitare/guitares=guitar|piano/pianos=piano|vélo/vélos=bike|randonnée/randonnées=hike|concert/concerts=concert|fête/fêtes=party, festival|jeu/jeux=game|équipe/équipes=team|temps=weather, time|soleil=sun|vent=wind|nuage/nuages=cloud|pluie=rain|neige=snow|froid=cold|degré/degrés=degree|chance=luck|faim=hunger (avoir faim = to be hungry)|soif=thirst (avoir soif = to be thirsty)|visite/visites=visit|télé=TV|dessert/desserts=dessert|déjeuner=lunch|petit-déjeuner=breakfast|croissant/croissants=croissant|chocolat/chocolats=chocolate|gâteau/gâteaux=cake|sandwich/sandwichs=sandwich|sucre=sugar|kilo/kilos=kilo|litre/litres=litre|bouteille/bouteilles=bottle|paquet/paquets=packet|boîte/boîtes=box, tin|espèces=cash|addition=the bill|plat/plats=dish|menu/menus=menu|taille/tailles=size|langue/langues=language|nationalité=nationality|profession/professions=job|travail=work|cours=class, course|classe/classes=class|collègue/collègues=colleague|voisin/voisins=neighbour|voisine/voisines=neighbour (female)|problème/problèmes=problem|question/questions=question|réponse/réponses=answer|place/places=square, seat|pied/pieds=foot|étage/étages=floor|fin=end|réservation/réservations=booking|passeport/passeports=passport|personne/personnes=person|parents=parents|bain/bains=bath|toilettes=toilet|frigo/frigos=fridge|cheveux=hair|yeux=eyes|robe/robes=dress|veste/vestes=jacket|chaussures=shoes|cadeau/cadeaux=present|réunion/réunions=meeting|dîner=dinner|loisir/loisirs=free-time activity|ski=skiing|yoga=yoga|frites=chips|soupe/soupes=soup|glace/glaces=ice cream|ticket/tickets=ticket|jus=juice|orange/oranges=orange|rez=ground floor (rez-de-chaussée)|chaussée=ground floor (rez-de-chaussée)|âge/âges=age|accent/accents=accent|lettre/lettres=letter|omelette/omelettes=omelette|état/états=state (les États-Unis = the United States)|unis=united (les États-Unis)|france=France|canada=Canada|belgique=Belgium|suisse=Switzerland; Swiss|sénégal=Senegal|jamaïque=Jamaica|espagne=Spain|italie=Italy|allemagne=Germany|angleterre=England|europe=Europe"""
ADJ = """grand/grande/grands/grandes=big, tall|bon/bonne/bons/bonnes=good|nouveau/nouvelle/nouveaux/nouvelles=new|nouvel=new|bel=beautiful|vieil=old|joli/jolie/jolis/jolies=pretty|mauvais/mauvaise/mauvais/mauvaises=bad|gros/grosse/gros/grosses=big, fat|chaud/chaude/chauds/chaudes=hot|froid/froide/froids/froides=cold|heureux/heureuse/heureux/heureuses=happy|content/contente/contents/contentes=pleased|malade/malade/malades/malades=ill|fatigué/fatiguée/fatigués/fatiguées=tired|libre/libre/libres/libres=free, available|cher/chère/chers/chères=expensive; dear|gratuit/gratuite/gratuits/gratuites=free (no cost)|calme/calme/calmes/calmes=quiet|facile/facile/faciles/faciles=easy|difficile/difficile/difficiles/difficiles=difficult|délicieux/délicieuse/délicieux/délicieuses=delicious|important/importante/importants/importantes=important|long/longue/longs/longues=long|court/courte/courts/courtes=short|ouvert/ouverte/ouverts/ouvertes=open|fermé/fermée/fermés/fermées=closed|célèbre/célèbre/célèbres/célèbres=famous|préféré/préférée/préférés/préférées=favourite|sud=south|nord=north|sénégalais/sénégalaise/sénégalais/sénégalaises=Senegalese|québécois/québécoise/québécois/québécoises=from Québec"""
FIX = {"entendre": ["", "verb", "to hear"], "entendu": ["entendre", "verb", "heard; agreed (c'est entendu)"], "entendue": ["entendre", "verb", "heard"], "pensée": ["", "noun", "thought"], "pensées": ["pensée", "noun", "thoughts"],
       "heures": ["heure", "noun", "o'clock; hours"], "marché": ["", "noun", "market; walked (from marcher)"], "part": ["partir", "verb", "leaves, is leaving"], "es": ["être", "verb", "are (tu es)"], "a": ["avoir", "verb", "has (il a, il y a)"],
       "suis": ["être", "verb", "am"], "est": ["être", "verb", "is"], "sont": ["être", "verb", "are"], "sommes": ["être", "verb", "are (we)"], "êtes": ["être", "verb", "are (you)"],
       "ai": ["avoir", "verb", "have"], "as": ["avoir", "verb", "have (tu as)"], "ont": ["avoir", "verb", "have"], "fille": ["", "noun", "daughter, girl"], "femme": ["", "noun", "wife, woman"],
       "été": ["", "noun", "summer; been (from être)"], "carte": ["", "noun", "menu, card"], "bureau": ["", "noun", "desk, office"], "tableau": ["", "noun", "picture, board"], "petit": ["", "adj", "small, short"],
       "français": ["", "adj", "French"], "beau": ["", "adj", "beautiful, good-looking; nice (weather)"], "plat": ["", "noun", "dish"], "lit": ["", "noun", "bed; (il lit = he reads)"], "ferme": ["fermer", "verb", "closes"],
       "cuisine": ["", "noun", "kitchen, cooking"], "place": ["", "noun", "square, seat"], "visite": ["", "noun", "visit"], "voudrais": ["vouloir", "verb", "would like (je voudrais)"], "marche": ["marcher", "verb", "walk"],
       "neige": ["", "noun", "snow; (il neige = it's snowing)"], "cours": ["", "noun", "class, course"], "court": ["", "adj", "short"], "son": ["", "det", "his, her"], "en": ["", "prep", "in, by; some"],
       "personne": ["", "pron", "person; nobody (ne … personne)"], "plus": ["", "adv", "more; (ne … plus = not any more)"], "droit": ["", "adv", "straight (tout droit = straight on)"], "tour": ["", "noun", "tower, tour"]}

WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]+")
import lexicon_more as _m
ER += "\n" + _m.ER; NOUNS += "\n" + _m.NOUNS; ADJ += "\n" + _m.ADJ; FIX.update(_m.FIX)

def words(t): return WORD.findall(t)

def plural(w):
    if re.search("[sxz]$", w): return w
    if re.search("(eau|eu)$", w) and w != "bleu": return w + "x"
    if re.search("al$", w): return w[:-2] + "aux"
    return w + "s"

def glossaries():
    """<lv>_words.py: W = "form/form2=pos=English" lines (the first form is the dictionary form)"""
    import os, runpy
    here, G = os.path.dirname(os.path.abspath(__file__)), {}
    for lv in ("a2", "b1", "b2", "c1", "c2"):
        f = os.path.join(here, lv + "_words.py")
        if not os.path.exists(f): continue
        for ln in runpy.run_path(f)["W"].strip().split("\n"):
            fs, pos, en = ln.split("=", 2); fs = [x.strip().lower() for x in fs.split("/")]
            for x in fs: G.setdefault(x, ["" if x == fs[0] else fs[0], pos.strip(), en.strip(), -1])
    return G

def verb_forms():
    """every conjugated form in verbdata/fr-verbs.json → (infinitive, English); commoner verbs first"""
    import json, os
    V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "verbdata", "fr-verbs.json"), encoding="utf-8"))
    F = {}
    for r in sorted(V, key=lambda r: r[4]):
        if re.search(r"^se \S+ \S", r[0]): continue            # se rendre compte, se passer de: phrases, «compte» and «de» are no verbs
        inf = r[0].split()[-1] if r[0].startswith("se ") else re.sub("^s['’]", "", r[0]); t = r[9]
        fs = [inf] + [x for k in ("pres", "impf", "fut", "cond", "subj", "ps", "si", "imp") for x in str(t.get(k) or "").split("|")] + [t.get("ppr") or ""]
        pp = t.get("pp") or ""; fs += [pp, pp + "e", pp if pp.endswith("s") else pp + "s", pp + "es"] if pp else []
        for x in fs:
            for y in words(x)[-1:]: F.setdefault(y.lower(), (inf, {"entendre": "to hear; s'entendre = to get on (with)", "fonder": "to found; se fonder sur = to be based on"}.get(inf, r[1])))
    return F

def french(units, texts, more=()):
    """the French sentences a learner can tap: examples, dialogues, tables, exercises; the texts; the practice files"""
    for u in units:
        for z in u["e"]: yield z[0]
        for z in u["d"]["l"]: yield z[1]
        for q in u["x"]: yield q[0].split("(")[0]; yield q[1].replace("|", " ")
        for q in u["tr"]: yield q[1]
        for q in u["fix"]: yield q[1]
    for x in texts:
        for p in x["paras"]:
            for z in p["s"]: yield z[0]
        for q in x["q"]: yield q[0]; yield from q[1]
    yield from more

# words the lessons only list inside a hyphenated word: their own meaning, not the compound's (mot ≠ mot-clé)
WORD_ALONE = """noun|pension=pension; board and lodging; guest house|retour=return|grenier=attic|bande=group, gang; strip, tape|annonce=announcement; advertisement|métrage=length (of a film or cloth)|abri=shelter|ciel=sky|parole=word, speech|argument=argument, reason
noun|brousse=the bush, the wilds|mot=word|pensée=thought|pince=pliers, tongs; clip|synonyme=synonym|souris=mouse|dessus=top; above, on top|dessous=underside; below, underneath|être=being; to be|rire=laugh; to laugh|arrière=back, rear|joint=joint, seal; joined, enclosed
pron|soi=oneself|quelques=a few, some|uns=some, ones (les uns = some people)|unes=some, ones
adj|haut=high, tall; the top|chauve=bald
adv|ci=here (ci-dessus = above, ce mois-ci = this month)|quasi=almost, nearly
verb|aller=to go; one-way ticket|entendre=to hear"""

def build(units, texts, more=()):
    T = {}; PARTS = []
    def put(f, lem, pos, en):
        f = f.lower()
        if f and f not in T: T[f] = ["" if lem == f else lem, pos, en, -1]
    for f, v in FIX.items(): T[f] = [v[0], v[1], v[2], -1]
    for ln in SMALL.split("\n"):
        pos, *es = ln.split("|")
        for e in es:
            k, g = e.split("=", 1); put(k, k, pos, g)
    for e in re.split(r"[|\n]", NOUNS):
        fs, g = e.split("=", 1); fs = fs.split("/")
        for f in fs: put(f, fs[0], "noun", g)
    for e in re.split(r"[|\n]", ADJ):
        fs, g = e.split("=", 1); fs = fs.split("/")
        for f in fs: put(f, fs[0], "adj", g)
    # the lessons' vocabulary and the texts' glossaries: «le père», «un vendeur / une vendeuse», «grand / grande»
    ART = re.compile(r"^((le|la|les|un|une|des|du|se)\s+|[ls]['’])", re.I)
    def head(fr, en, pos0=None):
        alts = re.split(r"\s+/\s+", re.sub(r"\s*\(.*?\)", "", fr)); ens = re.split(r"\s+/\s+", en)
        for i, alt in enumerate(alts):
            alt = alt.strip(" .!?…")
            art = ART.match(alt); w = ART.sub("", alt).strip()
            if not re.fullmatch(r"[A-Za-zÀ-ÿœŒ-]+", w): continue
            g = (ens[i] if len(ens) == len(alts) else ens[0])        # un serveur / une serveuse = a waiter / a waitress
            g = re.sub(r"^(the|a|an) ", "", re.sub(r"\s*\(.*?\)\s*", " ", g).strip())
            day = bool(re.search("(day|ary|ch|il|May|June|July|August|ber)$", g)) and g[:1].isupper() and not art and len(alts) == 1
            pos = "verb" if g.startswith("to ") else "noun" if art and not alt.lower().startswith("se ") or day or g in ("@ (at sign)", "@", "hyphen", "apostrophe", "cedilla", "diaeresis", "dot", "small letter", "capital letter") else "adj"
            put(w, w, pos, g)
            if pos != "verb" and not day and T[w.lower()][1] in ("noun", "adj"): put(plural(w), w, pos, g)
            for part in w.split("-"):
                if part != w and part not in ("rez", "chaussée"): PARTS.append((part, w, pos, g))      # after everything else: «mot» is a word, not a piece of «mot-clé»
    # a month, a day or a nationality keeps its capital in English
    for k, (u, read) in enumerate([(units, texts)]):
        for un in u:
            for grp in un["v"]:
                if grp["t"] in ("L'alphabet",): continue
                for w in grp["w"]: head(w[0], w[1])
        for x in read:
            for g in x.get("gl", []): head(g[0], g[1])
    for v, g, pres, pp, extra in verbs():
        put(v, v, "verb", g)
        for f in pres + extra: put(f, v, "verb", g)
        for f in (pp, pp + "e", pp if pp.endswith("s") else pp + "s", pp + "es"): put(f, v, "verb", g)
    # above A1: a glossary per level (<lv>_words.py), then every form of the 658 verbs of the verb pages, both only for words the content uses
    GL, FV = glossaries(), verb_forms()
    for ln in WORD_ALONE.split("\n"):
        pos, *es = ln.split("|")
        for e in es:
            k, g = e.split("=", 1); put(k, k, pos, g)
            if pos == "noun": put(plural(k), k, pos, g)
    for part, w, pos, g in PARTS:                    # what is left of the hyphenated words
        if part not in GL and part not in FV: put(part, w, pos, g)
    for w in sorted({w.lower() for z in french(units, texts, more) for w in words(z)}):
        if w in T: continue
        if w in GL: T[w] = GL[w]
        elif w in FV: T[w] = ["" if FV[w][0] == w else FV[w][0], "verb", FV[w][1], -1]
        else:                                       # a regular plural or feminine of a word we know
            for c in (w[:-1] if w.endswith("s") else "", w[:-3] + "al" if w.endswith("aux") else "", w[:-1] if w.endswith("x") else "", w[:-1] if w.endswith("e") else "", w[:-2] if w.endswith("es") else ""):
                e = c and (T.get(c) or GL.get(c) or (["", "verb", FV[c][1]] if c in FV and w.endswith(("s", "e")) else None))
                if e and len(c) > 2: T[w] = [e[0] or c, e[1], e[2], -1]; break
    return T

def missing(T, sentences, names=()):
    out = {}
    for s in sentences:
        for i, w in enumerate(words(s)):
            lw = w.lower()
            if lw in T or len(lw) == 1 and lw not in "ày": continue
            if w[0].isupper() and w in names: continue
            out.setdefault(w, s)
    return out
