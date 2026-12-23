"""Route DELF · French conjugator: conj("se lever") → {tense: [je, tu, il, nous, vous, ils]}, written from the principal parts of each family.
pres, impf, fut, cond, subj, ps (passé simple), si (subjonctif imparfait), imp [tu, nous, vous], pp, ppr. "" = the form does not exist."""
import re
I = ["is", "is", "it", "îmes", "îtes", "irent"]; UU = ["us", "us", "ut", "ûmes", "ûtes", "urent"]; IN = ["ins", "ins", "int", "înmes", "întes", "inrent"]; A = ["ai", "as", "a", "âmes", "âtes", "èrent"]
SI = {"a": ["asse", "asses", "ât", "assions", "assiez", "assent"], "i": ["isse", "isses", "ît", "issions", "issiez", "issent"], "u": ["usse", "usses", "ût", "ussions", "ussiez", "ussent"], "in": ["insse", "insses", "înt", "inssions", "inssiez", "inssent"]}
PSE = {"a": A, "i": I, "u": UU, "in": IN}
FUT = ["ai", "as", "a", "ons", "ez", "ont"]; IMP = ["ais", "ais", "ait", "ions", "iez", "aient"]
def P(s1, s3, nous, ils=None, il=None):          # je/tu stem, il form, nous stem, ils stem
    return [s1 + "s", s1 + "s", s3, nous + "ons", nous + "ez", (ils or nous) + "ent"]
# family ending → (present, future stem, passé simple (kind, stem), participle, options)
F = {
 "tenir": (P("tien", "tient", "ten", "tienn"), "tiendr", ("in", "t"), "tenu"), "venir": (P("vien", "vient", "ven", "vienn"), "viendr", ("in", "v"), "venu"),
 "quérir": (P("quier", "quiert", "quér", "quièr"), "querr", ("i", "qu"), "quis"),
 "courir": (P("cour", "court", "cour"), "courr", ("u", "cour"), "couru"), "mourir": (P("meur", "meurt", "mour", "meur"), "mourr", ("u", "mour"), "mort"),
 "ouvrir": ("er:ouvr", "ouvrir", ("i", "ouvr"), "ouvert"), "offrir": ("er:offr", "offrir", ("i", "offr"), "offert"), "ouffrir": ("er:ouffr", "ouffrir", ("i", "ouffr"), "ouffert"),
 "cueillir": ("er:cueill", "cueiller", ("i", "cueill"), "cueilli"), "ssaillir": ("er:ssaill", "ssaillir", ("i", "ssaill"), "ssailli"), "défaillir": ("er:défaill", "défaillir", ("i", "défaill"), "défailli"),
 "dormir": (P("dor", "dort", "dorm"), "dormir", ("i", "dorm"), "dormi"), "servir": (P("ser", "sert", "serv"), "servir", ("i", "serv"), "servi"), "sentir": (P("sen", "sent", "sent"), "sentir", ("i", "sent"), "senti"), "mentir": (P("men", "ment", "ment"), "mentir", ("i", "ment"), "menti"),
 "partir": (P("par", "part", "part"), "partir", ("i", "part"), "parti"), "sortir": (P("sor", "sort", "sort"), "sortir", ("i", "sort"), "sorti"),
 "vêtir": (P("vêt", "vêt", "vêt"), "vêtir", ("i", "vêt"), "vêtu"), "fuir": (P("fui", "fuit", "fuy", "fui"), "fuir", ("i", "fu"), "fui"),
 "bouillir": (P("bou", "bout", "bouill"), "bouillir", ("i", "bouill"), "bouilli"),
 "recevoir": (P("reçoi", "reçoit", "recev", "reçoiv"), "recevr", ("u", "reç"), "reçu"), "cevoir": (P("çoi", "çoit", "cev", "çoiv"), "cevr", ("u", "ç"), "çu"),
 "prévoir": (P("prévoi", "prévoit", "prévoy", "prévoi"), "prévoir", ("i", "prév"), "prévu"), "pourvoir": (P("pourvoi", "pourvoit", "pourvoy", "pourvoi"), "pourvoir", ("u", "pourv"), "pourvu"), "voir": (P("voi", "voit", "voy", "voi"), "verr", ("i", "v"), "vu"),
 "promouvoir": (P("promeu", "promeut", "promouv", "promeuv"), "promouvr", ("u", "prom"), "promu"), "mouvoir": (P("meu", "meut", "mouv", "meuv"), "mouvr", ("u", "m"), "mû"), "émouvoir": (P("émeu", "émeut", "émouv", "émeuv"), "émouvr", ("u", "ém"), "ému"),
 "asseoir": (P("assied", "assied", "assey"), "assiér", ("i", "ass"), "assis"),
 "prendre": (P("prend", "prend", "pren", "prenn"), "prendr", ("i", "pr"), "pris"), "mettre": (P("met", "met", "mett"), "mettr", ("i", "m"), "mis"), "battre": (P("bat", "bat", "batt"), "battr", ("i", "batt"), "battu"),
 "aincre": (P("ainc", "ainc", "ainqu"), "aincr", ("i", "ainqu"), "aincu"), "rompre": (P("romp", "rompt", "romp"), "rompr", ("i", "romp"), "rompu"), "coudre": (P("coud", "coud", "cous"), "coudr", ("i", "cous"), "cousu"), "moudre": (P("moud", "moud", "moul"), "moudr", ("u", "moul"), "moulu"),
 "résoudre": (P("résou", "résout", "résolv"), "résoudr", ("u", "résol"), "résolu"), "soudre": (P("sou", "sout", "solv"), "soudr", None, "sous"),
 "sourdre": (["", "", "sourd", "", "", "sourdent"], "", None, ""),
 "vivre": (P("vi", "vit", "viv"), "vivr", ("u", "véc"), "vécu"), "suivre": (P("sui", "suit", "suiv"), "suivr", ("i", "suiv"), "suivi"), "écrire": (P("écri", "écrit", "écriv"), "écrir", ("i", "écriv"), "écrit"), "scrire": (P("scri", "scrit", "scriv"), "scrir", ("i", "scriv"), "scrit"), "crire": (P("cri", "crit", "criv"), "crir", ("i", "criv"), "crit"),
 "maudire": (P("maudi", "maudit", "maudiss"), "maudir", ("i", "maud"), "maudit"), "dire": (P("di", "dit", "dis"), "dir", ("i", "d"), "dit"), "suffire": (P("suffi", "suffit", "suffis"), "suffir", ("i", "suff"), "suffi"), "élire": (P("éli", "élit", "élis"), "élir", ("u", "él"), "élu"), "lire": (P("li", "lit", "lis"), "lir", ("u", "l"), "lu"), "ourire": (P("ouri", "ourit", "ouri"), "ourir", ("i", "our"), "ouri"), "rire": (P("ri", "rit", "ri"), "rir", ("i", "r"), "ri"),
 "nuire": (P("nui", "nuit", "nuis"), "nuir", ("i", "nuis"), "nui"), "cuire": (P("cui", "cuit", "cuis"), "cuir", ("i", "cuis"), "cuit"), "duire": (P("dui", "duit", "duis"), "duir", ("i", "duis"), "duit"), "truire": (P("trui", "truit", "truis"), "truir", ("i", "truis"), "truit"), "bruire": (["", "", "bruit", "", "", "bruissent"], "bruir", None, "bruit"),
 "clure": (P("clu", "clut", "clu"), "clur", ("u", "cl"), "clu"), "inclure": (P("inclu", "inclut", "inclu"), "inclur", ("u", "incl"), "inclus"),
 "naître": (P("nai", "naît", "naiss"), "naîtr", ("i", "naqu"), "né"), "connaître": (P("connai", "connaît", "connaiss"), "connaîtr", ("u", "conn"), "connu"), "paître": (P("pai", "paît", "paiss"), "paîtr", None, ""), "repaître": (P("repai", "repaît", "repaiss"), "repaîtr", ("u", "rep"), "repu"), "aître": (P("ai", "aît", "aiss"), "aîtr", ("u", ""), "u"), "accroître": (P("accroi", "accroît", "accroiss"), "accroîtr", ("u", "accr"), "accru"),
 "croire": (P("croi", "croit", "croy", "croi"), "croir", ("u", "cr"), "cru"), "boire": (P("boi", "boit", "buv", "boiv"), "boir", ("u", "b"), "bu"), "plaire": (P("plai", "plaît", "plais"), "plair", ("u", "pl"), "plu"), "taire": (P("tai", "tait", "tais"), "tair", ("u", "t"), "tu"),
 "extraire": (P("extrai", "extrait", "extray", "extrai"), "extrair", None, "extrait"), "distraire": (P("distrai", "distrait", "distray", "distrai"), "distrair", None, "distrait"), "braire": (["", "", "brait", "", "", "braient"], "brair", None, "brait"),
 "éclore": (["éclos", "éclos", "éclot", "", "", "éclosent"], "éclor", None, "éclos"), "clore": (["clos", "clos", "clôt", "", "", "closent"], "clor", None, "clos"),
}
for e, st in (("aindre", "ain"), ("eindre", "ein"), ("oindre", "oin")): F[e] = (P(st, st + "t", st[:-1] + "gn"), e[:-1], ("i", st[:-1] + "gn"), st + "t")
S = {}   # whole verbs: only what differs from the family
def spec(v, **k): S[v] = k
spec("être", pres="suis es est sommes êtes sont", ist="ét", fst="ser", ps=("u", "f"), pp="été", ppr="étant", subj="sois sois soit soyons soyez soient", imp="sois soyons soyez")
spec("avoir", pres="ai as a avons avez ont", ist="av", fst="aur", ps=("u", "e"), pp="eu", ppr="ayant", subj="aie aies ait ayons ayez aient", imp="aie ayons ayez")
spec("aller", pres="vais vas va allons allez vont", ist="all", fst="ir", ps=("a", "all"), pp="allé", ppr="allant", subj="aille ailles aille allions alliez aillent", imp="va allons allez")
for p in ("", "satis", "par", "contre", "dé", "re"): spec(p + "faire", pres=" ".join(p + x for x in "fais fais fait faisons faites font".split()), ist=p + "fais", fst=p + "fer", ps=("i", p + "f"), pp=p + "fait", ppr=p + "faisant", subj=" ".join(p + "fass" + x for x in "e es e ions iez ent".split()), imp=" ".join(p + x for x in "fais faisons faites".split()))
spec("vouloir", pres="veux veux veut voulons voulez veulent", ist="voul", fst="voudr", ps=("u", "voul"), pp="voulu", ppr="voulant", subj="veuille veuilles veuille voulions vouliez veuillent", imp="veuille veuillons veuillez")
spec("pouvoir", pres="peux peux peut pouvons pouvez peuvent", ist="pouv", fst="pourr", ps=("u", "p"), pp="pu", ppr="pouvant", subj="puisse puisses puisse puissions puissiez puissent", imp="")
spec("devoir", pres="dois dois doit devons devez doivent", ist="dev", fst="devr", ps=("u", "d"), pp="dû", ppr="devant", subj="doive doives doive devions deviez doivent", imp="dois devons devez")
spec("savoir", pres="sais sais sait savons savez savent", ist="sav", fst="saur", ps=("u", "s"), pp="su", ppr="sachant", subj="sache saches sache sachions sachiez sachent", imp="sache sachons sachez")
for p, sj in (("", "vaille vailles vaille valions valiez vaillent"), ("équi", None), ("pré", "vale vales vale valions valiez valent")):
    spec(p + "valoir", pres=" ".join(p + x for x in "vaux vaux vaut valons valez valent".split()), ist=p + "val", fst=p + "vaudr", ps=("u", p + "val"), pp=p + "valu", ppr=p + "valant", subj=" ".join(p + x for x in (sj or "vaille vailles vaille valions valiez vaillent").split()), imp=" ".join(p + x for x in "vaux valons valez".split()))
def only(il, ils, ist, fst, ps, pp, ppr, sj, sjs=""): return dict(pres=["", "", il, "", "", ils], ist=ist, fst=fst, ps=ps, pp=pp, ppr=ppr, subj=["", "", sj, "", "", sjs], imp="", third=1 if ils else 2)
S["pleuvoir"] = only("pleut", "", "pleuv", "pleuvr", ("u", "pl"), "plu", "pleuvant", "pleuve"); S["falloir"] = only("faut", "", "fall", "faudr", ("u", "fall"), "fallu", "", "faille")
S["seoir"] = only("sied", "siéent", "sey", "siér", None, "", "seyant", "siée", "siéent"); S["échoir"] = only("échoit", "échoient", "échoy", "échoir", ("u", "éch"), "échu", "échéant", "échoie", "échoient")
S["sourdre"] = only("sourd", "sourdent", "sourd", "sourdr", None, "", "sourdant", "sourde", "sourdent"); S["braire"] = only("brait", "braient", "bray", "brair", None, "brait", "brayant", "braie", "braient")
S["advenir"] = only("advient", "adviennent", "adven", "adviendr", ("in", "adv"), "advenu", "advenant", "advienne", "adviennent")
S["neiger"] = only("neige", "", "neig", "neiger", ("a", "neig"), "neigé", "neigeant", "neige"); S["neiger"]["isoft"] = S["neiger"]["psoft"] = "neige"
S["gésir"] = dict(pres="gis gis gît gisons gisez gisent", ist="gis", fst="", ps=None, pp="", ppr="gisant", subj="", imp="")
for v in ("quérir", "ouïr"): S[v] = dict(pres="", ist="", fst="", ps=None, pp={"ouïr": "ouï"}.get(v, ""), ppr="", subj="", imp="")
S["faillir"] = dict(pres="", ist="", fst="faillir", ps=("i", "faill"), pp="failli", ppr="", subj="", imp="")
S["haïr"] = dict(pres="hais hais hait haïssons haïssez haïssent", ist="haïss", fst="haïr", psf="haïs haïs haït haïmes haïtes haïrent", sif="haïsse haïsses haït haïssions haïssiez haïssent", pp="haï", ppr="haïssant", subj="haïsse haïsses haïsse haïssions haïssiez haïssent", imp="hais haïssons haïssez")
S["croître"] = dict(pres="croîs croîs croît croissons croissez croissent", ist="croiss", fst="croîtr", psf="crûs crûs crût crûmes crûtes crûrent", sif="crûsse crûsses crût crûssions crûssiez crûssent", pp="crû", ppr="croissant", subj="croisse croisses croisse croissions croissiez croissent", imp="croîs croissons croissez")
FULL6 = lambda x: (x.split() + [""] * 6)[:6] if isinstance(x, str) else list(x)
ELLE = "renouveler chanceler rappeler appeler épeler jeter projeter rejeter".split()                      # doubled consonant; other -eler / -eter take è
def er(v):
    st = v[:-2]; mute = st; soft = st
    if v in ELLE: mute = st + st[-1]
    elif re.search(r"e[^aeiouyé]$", st): mute = st[:-2] + "è" + st[-1]
    elif re.search(r"é([^aeiouy]|[cgpbtdf][rl]|gn|qu|gu)$", st): i = st.rindex("é"); mute = st[:i] + "è" + st[i + 1:]; 
    elif re.search(r"[ou]y$", st): mute = st[:-1] + "i"
    if st[-1] == "g": soft = st + "e"
    if st[-1] == "c": soft = st[:-1] + "ç"
    fst = (st if "é" in st and re.search(r"é([^aeiouy]|[cgpbtdf][rl]|gn|qu|gu)$", st) else mute) + "er"
    if v in ("envoyer", "renvoyer"): fst = st[:-2] + "err"
    return dict(pres=[mute + "e", mute + "es", mute + "e", soft + "ons", st + "ez", mute + "ent"], ist=st, isoft=soft, fst=fst, ps=("a", st), psoft=soft, pp=st + "é", ppr=soft + "ant", imp=[mute + "e", soft + "ons", st + "ez"])
def parts(v):
    if v in S: return dict(S[v])
    if v.endswith("er"): return er(v)
    best = max((e for e in F if v.endswith(e)), key=len, default=None)
    if v in ("répartir", "assortir", "investir", "asservir", "ressortir à"): best = None
    if best:
        p = v[:-len(best)]; pr, fst, ps, pp = F[best][:4]
        if isinstance(pr, str): st = p + pr[3:]; d = dict(pres=[st + x for x in ("e", "es", "e", "ons", "ez", "ent")], imp=[st + "e", st + "ons", st + "ez"])
        else: d = dict(pres=[p + x if x else "" for x in pr])
        d.update(fst=p + fst, ps=(ps[0], p + ps[1]) if ps else None, pp=p + pp if pp else "")
        if v == "dire": d["pres"][4] = "dites"
        if best == "extraire" or best == "distraire": pass
        return d
    if v.endswith("re"):
        st = v[:-2]; return dict(pres=[st + "s", st + "s", st, st + "ons", st + "ez", st + "ent"], fst=st + "r", ps=("i", st), pp=st + "u")
    if v.endswith("ir"):
        st = v[:-1]; r = st[:-1]; return dict(pres=[r + "is", r + "is", r + "it", r + "issons", r + "issez", r + "issent"], fst=v, ps=("i", r), pp=r + "i")
    raise ValueError(v)
def conj(inf):
    v = re.sub(r"^(se |s')", "", inf); v = v.split(" ")[0]; d = parts(v); pres = FULL6(d["pres"]); third = d.get("third")
    nous = pres[3][:-3] if pres[3] else ""; ils = pres[5][:-3] if pres[5].endswith("ent") else ""
    ist = d.get("ist") if "ist" in d else (nous or ils)
    soft = d.get("isoft", ist)
    impf = [(ist if k in (3, 4) else soft) + IMP[k] for k in range(6)] if ist else [""] * 6
    f = d["fst"]; fut = [f + x for x in FUT] if f else [""] * 6; cond = [f + x for x in IMP] if f else [""] * 6
    if "subj" in d: subj = FULL6(d["subj"])
    else: ns = d.get("ist") or nous; subj = [ils + x for x in ("e", "es", "e")] + [ns + "ions" if ns else "", ns + "iez" if ns else "", ils + "ent"]
    if "psf" in d: ps, si = d["psf"].split(), d["sif"].split()
    elif d.get("ps"):
        k, st = d["ps"]; so = d.get("psoft", st); ps = [(st if k == "a" and i == 5 else so) + x for i, x in enumerate(PSE[k])]; si = [so + x for x in SI[k]]
    else: ps = si = [""] * 6
    if "imp" in d: imp = (d["imp"].split() if isinstance(d["imp"], str) else d["imp"]) or ["", "", ""]
    else: imp = [pres[1], pres[3], pres[4]]
    ppr = d.get("ppr", nous + "ant" if nous else "")
    out = dict(pres=pres, impf=impf, fut=fut, cond=cond, subj=subj, ps=ps, si=si)
    if third:
        for t in out: out[t] = [x if i == 2 or (i == 5 and third == 1) else "" for i, x in enumerate(out[t])]
    return dict(out, imp=imp, pp=d["pp"], ppr=ppr)
