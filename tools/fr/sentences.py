"""Every correct French sentence of the finished levels, as a JSON list (for check_fixes.js)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import content
out = []
for u in content.all_units():
    out += [e[0] for e in u.get("e", [])]
    for q in u.get("x", []) + u.get("tr", []) + u.get("fix", []):   # the right answers of the exercises
        a = q[1] if isinstance(q[1], str) else q[1][0]
        for y in a.split("|"):
            f = q[0].replace("___", y) if "___" in q[0] else y
            f = re.sub(r"\s*\([^)]*\)", "", f)
            if len(f.split()) > 2: out.append(f)
    for d in u.get("dd", []): out += [x[1] if isinstance(x, (list, tuple)) else x for x in d.get("l", [])]
for r in content.read(): out += [z[0] for p in r["paras"] for z in p["s"]]
for u in content.all_units(): out += [x[1] for x in u["d"]["l"]]
out += [x["model"] for x in content.write() if x.get("model")] + [p[0] for x in content.write() for p in x["phrases"]]
out += [t for r in content.roleplay() for s in r["steps"] for t in (s["say"][0], s["model"], s["ok"][0])]
out += [y for B in content.trans().values() for L in B.values() for x in L for y in x[1].split("|")]
import check_oral
for lv in content.ORDER:                          # Profe's oral: questions, sample answers, documents, recordings
    if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), lv + "_oral.py")): continue
    for x in check_oral.tasks(lv):
        out += [x["prompt"][0], x.get("role"), x.get("model")] + (x.get("ans") or []) + (x.get("replies") or []) + [d[1] for d in x.get("docs") or []] + [r[1] for r in x.get("rec") or []]
        if x["mode"] != "cards": out += x.get("asks") or []
import check_biz
out += [c[2] for th in check_biz.themes() for c in th["w"]]
print(json.dumps([x for x in out if isinstance(x, str) and "___" not in x], ensure_ascii=False))
