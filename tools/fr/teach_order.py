"""Teach before you test: words of the translation bank and of the role-play and writing models that no unit up to theirs has shown.
Run: python3 tools/fr/teach_order.py   (a list to look through, not a build step: close relatives of a taught word are fine)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import a1_part1, a1_part2, a1_read, a1_trans, a1_roleplay, a1_write, lexicon
from names import NAMES
U = a1_part1.U + a1_part2.U; TG = lexicon.build(U, a1_read.R)
lem = lambda w: (TG.get(w) or [""])[0] or w
seen, by = set(), []
for u in U:
    for w in lexicon.words(json.dumps(u, ensure_ascii=False).lower()): seen.add(w); seen.add(lem(w))
    by.append(set(seen))
def check(tag, n, t):
    bad = [w for w in lexicon.words(t) if w not in NAMES and len(w) > 1 and w.lower() not in by[n - 1] and lem(w.lower()) not in by[n - 1]]
    if bad: print(f"{tag} (unit {n}): {', '.join(bad)}   «{t[:70]}»")
for n, L in a1_trans.TR.items():
    for x in L: check("translation", n, x[1].replace("|", " | "))
for r in a1_roleplay.RP:
    for s in r["steps"]: check("role-play " + r["id"], r["u"], s["model"])
    for s in r["steps"]: check("  said to the learner " + r["id"], r["u"], s["say"][0] + " " + s["ok"][0])
for x in a1_write.W: check("writing " + x["id"], x["u"], x["model"])
