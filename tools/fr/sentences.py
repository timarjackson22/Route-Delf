"""Every correct French sentence of the A1 material, as a JSON list (for check_fixes.js)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import a1_part1, a1_part2, a1_read
out = []
for u in a1_part1.U + a1_part2.U:
    out += [e[0] for e in u.get("e", [])]
    for q in u.get("x", []) + u.get("tr", []) + u.get("fix", []):   # the right answers of the exercises
        a = q[1] if isinstance(q[1], str) else q[1][0]
        for y in a.split("|"):
            f = q[0].replace("___", y) if "___" in q[0] else y
            f = re.sub(r"\s*\([^)]*\)", "", f)
            if len(f.split()) > 2: out.append(f)
    for d in u.get("dd", []): out += [x[1] if isinstance(x, (list, tuple)) else x for x in d.get("l", [])]
for r in a1_read.R: out += [z[0] for p in r["paras"] for z in p["s"]]
for name, get in (("a1_write", lambda m: [x["model"] for x in m.W if x.get("model")] + [p[0] for x in m.W for p in x["phrases"]]), ("a1_roleplay", lambda m: [t for r in m.RP for s in r["steps"] for t in (s["say"][0], s["model"], s["ok"][0])]), ("a1_trans", lambda m: [a for L in m.TR.values() for x in L for a in x[1].split("|")])):
    try: out += get(__import__(name))
    except ModuleNotFoundError: pass
print(json.dumps([x for x in out if isinstance(x, str) and "___" not in x], ensure_ascii=False))
