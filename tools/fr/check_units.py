"""Checks a level's lesson files before they are built: python3 tools/fr/check_units.py a2   (prints every problem, or OK)"""
import os, re, runpy, sys
H = os.path.dirname(os.path.abspath(__file__)); MIN = dict(v=45, g=5, e=14, x=14, mc=10, tr=8, fix=6, pit=5)
N = {"a1": 10, "a2": 10, "b1": 10, "b2": 9, "c1": 8, "c2": 6}
def load(lv): return [u for p in ("part1", "part2") for u in runpy.run_path(os.path.join(H, f"{lv}_{p}.py"))["U"]]
def norm(t): return re.sub(r"\s+", " ", re.sub(r"[?!.,;:«»…]", " ", t.lower())).strip()
def check(lv):
    P = []; U = load(lv); strict = lv != "a1"
    if len(U) != N[lv]: P.append(f"{len(U)} units, the syllabus has {N[lv]}")
    pos = [0, 0, 0, 0, 0]; seen = {}
    for i, u in enumerate(U, 1):
        def bad(m): P.append(f"unit {i} «{u.get('t')}»: {m}")
        for k in ("t", "s", "intro", "v", "g", "e", "d", "xi", "x", "mc", "tr", "fix", "pit", "acc"):
            if not u.get(k): bad("misses " + k)
        cnt = dict(v=sum(len(b["w"]) for b in u["v"]), **{k: len(u.get(k, [])) for k in ("g", "e", "x", "mc", "tr", "fix", "pit")})
        if strict:
            for k, n in MIN.items():
                if cnt[k] < n: bad(f"{k}: {cnt[k]}, at least {n}")
            if len(u["d"]["l"]) < 10: bad(f"dialogue of {len(u['d']['l'])} lines, at least 10")
            if len(u["intro"].split()) < 55: bad("intro too short")
        for b in u["v"]:
            for w in b["w"]:
                if len(w) != 2 or not all(isinstance(z, str) and z.strip() for z in w): bad(f"v: {w}")
        for g in u["g"]:
            if not g.get("r") or (strict and (len(g.get("n", [])) < 2 or not g.get("rows"))): bad(f"grammar «{g['t']}»: needs r, rows and 2+ notes")
            if strict and len(g["r"].split()) < 25: bad(f"grammar «{g['t']}»: the rule is too short to hold its reason")
            for r in g.get("rows", []):
                if len(r) != len(g["h"]) or not all(isinstance(c, str) for c in r): bad(f"grammar «{g['t']}»: row {r} vs header {g['h']}")
            for n in g.get("n", []):
                if n.count("|") != 1: bad(f"note without exactly one |: {n[:60]}")
        for n in u["pit"]:
            if n.count("|") != 1: bad(f"pit without exactly one |: {n[:60]}")
        for z in u["e"]:
            if len(z) != 2: bad(f"e: {z}")
        for z in u["d"]["l"]:
            if len(z) != 3 or not all(z): bad(f"d: {z}")
        for q in u["x"]:
            if len(q) != 3 or q[0].count("___") != 1: bad(f"x needs one ___ and 3 fields: {q}")
            elif re.search(r"^\s|\s$|\|\s|\s\|", q[1]): bad(f"x answer with stray spaces: {q}")
        for q in u["mc"]:
            if len(q) != 4 or not 0 <= q[2] < len(q[1]) or len(set(q[1])) != len(q[1]) or len(q[1]) < (3 if strict else 2): bad(f"mc: {q}")
            else: pos[q[2]] += 1
        for q in u["tr"]:
            if len(q) != 3 or not all(q) or "||" in q[1] or q[1] != "|".join(a.strip() for a in q[1].split("|")): bad(f"tr: {q}")
        for q in u["fix"]:
            if len(q) != 3 or norm(q[0]) in [norm(a) for a in q[1].split("|")] and q[0] in q[1].split("|"): bad(f"fix: the mistake is also an answer: {q}")
        for k in ("e", "x", "tr", "mc", "fix"):
            for q in u[k]:
                key = (k, norm(q[0] if k != "mc" else str(q[0]) + str(q[1])))
                if key in seen: bad(f"{k}: the same as in unit {seen[key]}: {q[0]}")
                seen[key] = i
        for t in re.findall(r"[^\s«(]\s?[?!;:]", " ".join(z[0] for z in u["e"]) + " ".join(z[1] for z in u["d"]["l"])):
            if len(t) == 2 and t[0] not in "?!. " and not (t[0].isdigit()): bad(f"French typography: a space before «{t[-1]}» (…{t})"); break
        if re.search(r"’", repr(u["x"]) + repr(u["tr"]) + repr(u["fix"])): bad("curly apostrophe in an exercise: use '")
    if strict and max(pos) > 0.55 * sum(pos): P.append(f"mc: the right answer is too often in one place {pos}")
    if strict:
        E = runpy.run_path(os.path.join(H, f"{lv}_exam.py")); X = E["EXAM"]
        for k in ("total", "pass", "groups", "tests", "models"): X[k]
        if len(X["tests"]) != (2 if lv == "c2" else 4): P.append("EXAM: number of tests")
        for t in X["tests"]:
            for k in ("n", "en", "min", "tasks", "what", "tips"): assert t[k], (t["n"], k)
            if any(w.count("|") != 1 for w in t["what"]): P.append("EXAM what: «Exercise 1|…»")
        for m in X["models"]:
            for k in ("k", "task", "text", "notes"): m[k]
        if len(E["MOCK"]) < 20 or any(len(q) != 3 or not 0 <= q[2] < len(q[1]) or len(set(q[1])) != len(q[1]) for q in E["MOCK"]): P.append("MOCK: 20 questions [text, options, right index]")
        E["INFO"]["desc"]
    return P
if __name__ == "__main__":
    for lv in sys.argv[1:]:
        P = check(lv); print(f"{lv}: " + ("OK" if not P else f"{len(P)} problems")); [print(" -", p) for p in P[:60]]
