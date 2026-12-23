"""Route DELF: the tables behind the French checker (frFixes in engine.js): verbs by person, adjectives by gender and number, nouns by gender."""
import re
import lexicon
GENDER = """m:ami,homme,jour,midi,mois,an,anniversaire,nom,prénom,mail,courriel,message,pays,centre,train,bus,métro,avion,taxi,char,hôtel,restaurant,cinéma,magasin,euro,dollar,prix,chat,chien,film,sport,football,foot,tennis,piano,jeu,soleil,vent,nuage,degré,croissant,chocolat,sandwich,sucre,menu,travail,problème,pied,étage,passeport,frigo,cadeau,loisir,ski,yoga,ticket,accent,âge,garçon,vélo,rendez-vous
f:amie,heure,minute,journée,soirée,nuit,année,date,fois,adresse,plage,campagne,montagne,mer,chose,équipe,pluie,chance,visite,addition,taille,langue,nationalité,profession,classe,question,réponse,réservation,robe,veste,réunion,glace,lettre,école,université,eau"""
NOT_SURE = "architecte guide comptable mort garde poêle médecin peu collègue enfant petit petite poste fin personne élève livre voie place cours lieu autre généraliste pour contre tout même une un de du des à en tour moyen double".split()   # both genders, or two words with one spelling

def tables(units, texts, content=None):
    g = {}
    def put(w):
        for m in re.finditer(r"\b(un|une|le|la) ([a-zà-ÿœ-]+)", w): g.setdefault(m[2], set()).add("m" if m[1] in ("un", "le") else "f")
    for u in units:
        for gr in u.get("v", []):
            for w in gr["w"]: put(w[0])
    for r in texts:
        for x in r["gl"]: put(x[0])
    G = {k: min(v) for k, v in g.items() if len(v) == 1}
    for ln in GENDER.split("\n"):
        k, ws = ln.split(":")
        for w in ws.split(","): G[w] = k
    for w in NOT_SURE + [w for w in G if w.endswith(("iste", "logue"))]: G.pop(w, None)     # un ou une journaliste, collègue…
    V, P = {}, {}
    for v, _, pres, pp, more in lexicon.verbs(): V[v] = pres; P[v] = pp
    A = {}
    for e in re.split(r"[|\n]", lexicon.ADJ):
        fs = e.split("=")[0].split("/")
        if len(fs) == 4: A[fs[0]] = fs[1:]
    for u in units:                                   # «petit / petite» in the vocabulary lists
        for gr in u.get("v", []):
            for w in gr["w"]:
                m = re.fullmatch(r"([a-zà-ÿ]+) / ([a-zà-ÿ]+)", w[0])
                if m and m[1][:3] == m[2][:3] and m[1] not in A and m[1] not in G and not w[1].startswith("the "): A[m[1]] = [m[2], lexicon.plural(m[1]), m[2] + "s"]
    return {"v": V, "pp": P, "a": A, "g": G}
