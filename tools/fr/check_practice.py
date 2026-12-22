"""Checks a level's practice files: python3 tools/fr/check_practice.py a2   (every problem, or OK)"""
import os, re, runpy, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); N = {"a1": 10, "a2": 10, "b1": 10, "b2": 9, "c1": 8, "c2": 6}
SIZE = dict(a1=(30, 200), a2=(110, 200), b1=(200, 330), b2=(350, 520), c1=(500, 760), c2=(600, 900))
def load(lv, p, v): return runpy.run_path(os.path.join(H, f"{lv}_{p}.py"))[v]
wc = lambda t: len(re.findall(r"[A-Za-zÀ-ÿœŒ0-9]+", t))
plain = lambda t: unicodedata.normalize("NFD", t.lower().replace("œ", "oe")).encode("ascii", "ignore").decode()
def check(lv):
    P = []; n = N[lv]; R, W, RP, TR = load(lv, "read", "R"), load(lv, "write", "W"), load(lv, "roleplay", "RP"), load(lv, "trans", "TR")
    keys = set().union(*({k for k in x} for x in load("a1", "read", "R")))
    if {x["u"] for x in R} != set(range(1, n + 1)) and lv != "a1": P.append("R: one text for every unit")
    if lv != "a1" and len({x.get("kind", x["cat"]) for x in R}) < 4: P.append("R: at least four kinds of text")
    for x in R:
        w = x["id"]
        for k in ("cat", "u", "country", "t", "en", "s", "gl", "q", "paras"): assert x.get(k), (w, k)
        assert x["lvl"] == lv and (lv == "a1" or x["id"].startswith("reading-" + lv)), w
        if set(x) - keys: P.append(f"{w}: unknown fields {set(x) - keys}")
        size = wc(" ".join(z[0] for p in x["paras"] for z in p["s"]))
        if not SIZE[lv][0] <= size <= SIZE[lv][1]: P.append(f"{w}: {size} words, the level has {SIZE[lv]}")
        if any(not z[0].strip() or not z[1].strip() for p in x["paras"] for z in p["s"]): P.append(w + ": a sentence without English")
        if len(x["q"]) < (3 if lv == "a1" else 5) or any(len(q[1]) < 3 or len(set(q[1])) != len(q[1]) or not 0 <= q[2] < len(q[1]) for q in x["q"]): P.append(w + ": questions")
    if len(W) < 6: P.append("W: 6 tasks or more")
    for x in W:
        w = "writing " + x["id"]
        for k in ("u", "tarea", "type", "reg", "words", "mins", "en", "es", "points", "phrases", "model"): assert x.get(k), (w, k)
        assert x["lvl"] == lv if "lvl" in x else True
        m = wc(x["model"])
        if not x["words"][0] <= m <= x["words"][1] * 1.05: P.append(f"{w}: the model has {m} words, the task {x['words']}")
        hay = re.sub(r"[^a-z0-9']+", " ", plain(x["model"]))
        for p in x["points"]:
            if not p.get("rx") and not any(plain(k) in hay for k in p["kw"]): P.append(f"{w}: the model does not cover «{p['es']}»")
            if p.get("rx") and not re.search(p["rx"], x["model"], re.I | re.M): P.append(f"{w}: rx fails on the model «{p['es']}»")
    if len(RP) < 8: P.append("RP: 8 role-plays")
    for r in RP:
        if not 4 <= len(r["steps"]) <= 8 or not r["id"].startswith("rp-" + lv): P.append(r["id"] + ": steps / id")
        for z in r["steps"]:
            hay = " " + plain(z["model"]) + " "
            for g in z["accept"]:
                if not any(k.startswith("@") or plain(k) in hay for k in g): P.append(f"{r['id']}: the model «{z['model']}» does not meet {g}")
            for ks, why in z.get("reject", []):
                if any(plain(k) in hay for k in ks): P.append(f"{r['id']}: the model is rejected by {ks}")
    if set(TR) != set(range(1, n + 1)): P.append("TR: every unit")
    for u, L in TR.items():
        if len(L) < (6 if lv == "a1" else 10): P.append(f"TR unit {u}: {len(L)} sentences")
        for x in L:
            if len(x) != 3 or not all(z.strip() for z in x) or "||" in x[1] or x[1] != "|".join(z.strip() for z in x[1].split("|")): P.append(f"TR {x}")
    if "’" in repr(TR) + repr(RP): P.append("curly apostrophe in RP / TR")
    return P
if __name__ == "__main__":
    for lv in sys.argv[1:]:
        P = check(lv); print(f"{lv}: " + ("OK" if not P else f"{len(P)} problems")); [print(" -", p[:300]) for p in P[:60]]
