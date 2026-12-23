#!/usr/bin/env python3
"""Route DELF: examdata/<level>.json from <level>_papers.py. Formats: France Éducation international (SYLLABUS.md). The right answers are
spread over a, b, c with a fixed seed, so every build is the same. A level without papers gets no file and stays «being written»."""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import check_papers, content
P4 = "50/100 to pass, with at least 5/25 in every test"
FORMAT = {
 "a1": dict(auditiva="about 20 min · 4 exercises", lectura="30 min · 4 exercises", escritura="30 min · a form and a message", oral="5 to 7 min + 10 min to prepare · 3 parts", mins=dict(auditiva=20, lectura=30, escritura=30, oral=7)),
 "a2": dict(auditiva="about 25 min · 4 exercises", lectura="30 min · 4 exercises", escritura="45 min · 2 texts", oral="6 to 8 min + 10 min to prepare · 3 parts", mins=dict(auditiva=25, lectura=30, escritura=45, oral=8)),
 "b1": dict(auditiva="about 25 min · 3 exercises", lectura="45 min · 3 exercises", escritura="45 min · 1 text", oral="15 min + 10 min to prepare · 3 parts", mins=dict(auditiva=25, lectura=45, escritura=45, oral=15)),
 "b2": dict(auditiva="about 30 min · 3 exercises", lectura="1 h · 3 exercises", escritura="1 h · 1 argued text", oral="20 min + 30 min to prepare · monologue and debate", mins=dict(auditiva=30, lectura=60, escritura=60, oral=20)),
 "c1": dict(auditiva="about 40 min · 2 exercises", lectura="50 min · 1 long text", escritura="2 h 30 · synthesis and essay", oral="30 min + 1 h to prepare · talk and discussion", mins=dict(auditiva=40, lectura=50, escritura=150, oral=30)),
 "c2": dict(oral="30 min + 1 h to prepare · listening and speaking together · out of 50", escritura="3 h 30 · reading and writing together · out of 50", mins=dict(oral=30, escritura=210)),
}
def build(lv):
    X = json.loads(json.dumps(check_papers.load(lv)))
    for n, x in enumerate(X, 1):
        for k in ("lectura", "auditiva"):
            for ti, t in enumerate(x[k]):
                R = random.Random(f"{lv}-{n}-{k}-{ti}")
                if t.get("opts"):
                    o = list(range(len(t["opts"]))); R.shuffle(o); t["opts"] = [t["opts"][i] for i in o]
                    for q in t["q"]: q["a"] = o.index(q["a"])
                else:
                    for q in t["q"]: o = list(range(len(q["o"]))); R.shuffle(o); q["o"] = [q["o"][i] for i in o]; q["a"] = o.index(q["a"])
        if lv == "c2": del x["lectura"], x["auditiva"]
    F = dict(FORMAT[lv]); F["pass"] = "50/100 to pass, with at least 10/50 in each of the two tests" if lv == "c2" else P4
    return dict(lvl=lv, format=F, exams=X)
def ready(lv): return lv in content.PAPERS
if __name__ == "__main__":
    out = []
    for lv in FORMAT:
        if not ready(lv): continue
        bad = check_papers.check(lv)
        if bad: raise SystemExit(f"{lv}_papers.py: " + bad[0])
        d = build(lv); out.append(f"{lv} {len(d['exams'])}")
        with open(os.path.join(HERE, "..", "..", "examdata", lv + ".json"), "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
    print("exam papers: " + (", ".join(out) or "none yet"))
