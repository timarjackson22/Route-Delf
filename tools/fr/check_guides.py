"""Checks the grammar guides: python3 tools/fr/check_guides.py 1 2   (every problem, or OK)"""
import os, re, runpy, sys
H = os.path.dirname(os.path.abspath(__file__)); MIN = dict(sec=8, decide=6, pit=8, x=20, mc=10, fix=8)
def load(n): return runpy.run_path(os.path.join(H, f"guides_{n}.py"))["G"]
def check(n):
    P = []
    for g in load(n):
        def bad(m): P.append(f"{g['id']}: {m}")
        for k in ("id", "t", "en", "lvl", "intro", "ai"): assert g[k].strip(), (g.get("id"), k)
        for k, m in MIN.items():
            if len(g[k]) < m: bad(f"{k}: {len(g[k])}, at least {m}")
        if len(g["intro"].split()) < 80: bad("intro too short")
        if not 500 <= len(g["ai"]) <= 1100: bad(f"ai: {len(g['ai'])} characters")
        for b in g["sec"]:
            if len(b["r"].split()) < 25: bad(f"«{b['t']}»: the rule is too short to hold its reason")
            if len(b.get("e", [])) < 3 or any(len(z) != 2 for z in b["e"]): bad(f"«{b['t']}»: 3+ examples [fr, en]")
            for r in b.get("rows", []):
                if len(r) != len(b["h"]): bad(f"«{b['t']}»: row {r}")
            if any(z.count("|") != 1 for z in b.get("n", [])): bad(f"«{b['t']}»: a note without one |")
        if any(z.count("|") != 1 for z in g["pit"]): bad("pit without one |")
        for q in g["x"]:
            if len(q) != 3 or q[0].count("___") != 1 or q[1] != "|".join(z.strip() for z in q[1].split("|")): bad(f"x: {q}")
        pos = [0] * 5
        for q in g["mc"]:
            if len(q) != 4 or len(q[1]) < 3 or len(set(q[1])) != len(q[1]) or not 0 <= q[2] < len(q[1]): bad(f"mc: {q}")
            else: pos[q[2]] += 1
        if max(pos) > 6: bad(f"mc: right answers in one place {pos}")
        for q in g["fix"]:
            if len(q) != 3 or q[0] in q[1].split("|"): bad(f"fix: {q}")
        if "’" in repr(g["x"]) + repr(g["fix"]): bad("curly apostrophe")
    return P
if __name__ == "__main__":
    for n in sys.argv[1:]:
        P = check(n); print(f"guides {n}: " + ("OK" if not P else f"{len(P)} problems")); [print(" -", p[:300]) for p in P[:60]]
