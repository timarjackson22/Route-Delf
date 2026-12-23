"""Checks the exam papers of a level: python3 tools/fr/check_papers.py b1   (every problem, or OK)"""
import os, re, runpy, sys
H = os.path.dirname(os.path.abspath(__file__))
NQ = dict(a1=([5, 5, 5, 5], [5, 5, 5, 5]), a2=([6, 6, 6, 4], [6, 6, 6, 6]), b1=([6, 8, 8], [8, 8, 8]), b2=([8, 8, 6], [8, 8, 6]), c1=([12, 6], [15]), c2=([], []))
NT = dict(a1=(2, 3), a2=(2, 3), b1=(1, 3), b2=(1, 2), c1=(2, 2), c2=(1, 3))
wc = lambda t: len(re.findall(r"[A-Za-zÀ-ÿœŒ0-9]+", t))
def load(lv): return runpy.run_path(os.path.join(H, lv + "_papers.py"))["EXAMS"]
def check(lv):
    P = []; E = load(lv)
    if len(E) < 2: P.append("two papers")
    for n, x in enumerate(E, 1):
        for ki, k in enumerate(("auditiva", "lectura")):
            got = [len(t["q"]) for t in x[k]]
            if got != NQ[lv][ki]: P.append(f"paper {n} {k}: questions {got}, the format is {NQ[lv][ki]}")
            long_ = tot = 0
            for t in x[k]:
                w = f"paper {n} {k} {t.get('t')}"
                for f in ("t", "ins", "en"): assert t[f].strip(), w
                if k == "auditiva" and not t.get("audio"): P.append(w + ": no audio")
                if k == "lectura" and not t.get("texts"): P.append(w + ": no text")
                for l in t.get("audio", []):
                    if not (isinstance(l, str) or (len(l) == 2 and all(l))): P.append(f"{w}: audio {l}")
                for q in t["q"]:
                    o = t.get("opts") or q.get("o") or []
                    if len(set(o)) != len(o) or len(o) < 3 or not 0 <= q["a"] < len(o) or not q["q"].strip(): P.append(f"{w}: {q}")
                    elif "o" in q: tot += 1; long_ += len(o[q["a"]]) > 1.25 * max(len(z) for i, z in enumerate(o) if i != q["a"])
                if t.get("opts"):
                    if len(t["opts"]) <= len(t["q"]) and lv in ("a2",): P.append(w + ": matching needs distractors")
            if tot and long_ > 0.4 * tot: P.append(f"paper {n} {k}: the right option is the longest too often ({long_}/{tot})")
        for ki, k in enumerate(("escritura", "oral")):
            if len(x[k]) != NT[lv][ki]: P.append(f"paper {n} {k}: {len(x[k])} tasks, not {NT[lv][ki]}")
            for t in x[k]:
                w = f"paper {n} {k} {t.get('t')}"
                for f in ("t", "ins", "en"): assert t[f].strip(), w
                if t.get("form"):
                    if len(t["form"]) != 10: P.append(w + ": ten lines in the form")
                    continue
                for f in ("task", "words", "points", "model"):
                    if not t.get(f): P.append(f"{w}: misses {f}")
                if P and P[-1].startswith(w): continue
                m = wc(t["model"])
                if not t["words"][0] <= m <= t["words"][1] * 1.1: P.append(f"{w}: the model has {m} words, the task {t['words']}")
                hay = re.sub(r"[^a-z0-9' ]", " ", __import__("unicodedata").normalize("NFD", t["model"].lower()).encode("ascii", "ignore").decode())
                for p in t["points"]:
                    if not p.get("es") or not p.get("en") or not p.get("kw"): P.append(f"{w}: point {p}")
                    elif not any(z in hay for z in p["kw"]): P.append(f"{w}: the model does not cover «{p['es']}» {p['kw']}")
                if k == "oral" and ("prep" not in t or "speak" not in t): P.append(w + ": prep / speak")
        txt = repr(x)
        if "’" in txt: P.append(f"paper {n}: curly apostrophe")
        for a in re.findall(r"[a-zéè]([?!;])", " ".join(str(l) for k in ("auditiva", "lectura") for l in x[k]))[:1]: P.append(f"paper {n}: a space before «{a}»")
    return P
if __name__ == "__main__":
    for lv in sys.argv[1:]:
        P = check(lv); print(f"{lv}: " + ("OK" if not P else f"{len(P)} problems")); [print(" -", p[:300]) for p in P[:60]]
