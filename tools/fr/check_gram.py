"""python3 tools/fr/check_gram.py noms adverbes … checks the Grammar hub files gram_<name>.py (no name = all)."""
import re, sys, pathlib, importlib.util
H = pathlib.Path(__file__).parent
MIN = dict(noms=360, articles=10, pronoms=65, determinants=45, nombres=75, adjectifs=140, adverbes=130, interjections=75, prepositions=75, conjonctions=65, connecteurs=95, pronominaux=100)
ES = re.compile(r"[ñ¿¡]|ción\b|\b(el|los|las|que es|para|pero|muy|con)\b")
def check(n):
    sp = importlib.util.spec_from_file_location("g_" + n, H / f"gram_{n}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D, bad = m.D, []
    G = D["guide"]
    if not 8 <= len(G["rules"]) <= 13: bad.append(f"{len(G['rules'])} rules")
    if len(G["mistakes"]) < 7: bad.append("too few mistakes")
    for r in G["rules"]:
        if set(r) != {"t", "d", "ex", "exEn"} or not all(r.values()): bad.append(f"rule {r.get('t')}: fields")
        if len(r["d"].split()) < 22: bad.append(f"rule {r['t']}: too short, say why")
    if len(D["items"]) < MIN[n]: bad.append(f"{len(D['items'])} items, at least {MIN[n]}")
    seen = set()
    for it in D["items"]:
        w = it.get("w", "?")
        for k in ("w", "en", "type", "lvl", "use", "ex", "exEn"):
            if not it.get(k): bad.append(f"{w}: no {k}")
        if set(it) - {"w", "en", "type", "lvl", "use", "ex", "exEn", "latam", "g", "pl", "fem"}: bad.append(f"{w}: unknown field")
        if it.get("lvl") not in ("A1", "A2", "B1", "B2", "C1", "C2"): bad.append(f"{w}: lvl")
        if n == "noms" and it.get("g") not in ("m", "f", "mf", "m-pl", "f-pl"): bad.append(f"{w}: g")
        key = (w, it.get("type"), it.get("g"))
        if key in seen: bad.append(f"{w}: twice")
        seen.add(key)
        if ES.search(it.get("ex", "")): bad.append(f"{w}: Spanish? {it['ex']}")
        if re.search(r"[^\s\u00a0\u202f«(!?…][?!;:](\s|$)", it.get("ex", "")): bad.append(f"{w}: a space goes before ? ! : ;")
        if "’" in it.get("ex", "") + w: bad.append(f"{w}: straight apostrophes")
    t = {it.get("type") for it in D["items"]}
    if len(t) > 14: bad.append(f"{len(t)} types, 12 at most")
    print(f"{n}: OK · {len(D['items'])} words" if not bad else f"{n}: {len(bad)} problems\n - " + "\n - ".join(bad[:25])); return not bad
if __name__ == "__main__":
    N = sys.argv[1:] or [f.stem[5:] for f in sorted(H.glob("gram_*.py"))]
    sys.exit(0 if all([check(n) for n in N]) else 1)
