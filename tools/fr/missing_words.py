#!/usr/bin/env python3
"""python3 -B tools/fr/missing_words.py b1  →  the French words of a level (lessons, papers, practice) that no list explains yet: write them in <lv>_words.py"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content, lexicon
from names import NAMES
lv = sys.argv[1]; out = {}
have = lambda part: os.path.exists(os.path.join(content.HERE, f"{lv}_{part}.py"))
def strs(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k != "kw": yield from strs(v)       # kw = search keys, written without accents
    elif isinstance(o, (list, tuple)):
        for v in o: yield from strs(v)
U = content.units(lv); R = content.load(lv + "_read")["R"] if have("read") else []
more = []
if have("trans"): more += [y for L in content.load(lv + "_trans")["TR"].values() for x in L for y in x[1].split("|")]
if have("roleplay"): more += [t for r in content.load(lv + "_roleplay")["RP"] for z in r["steps"] for t in (z["say"][0], z["model"], z["ok"][0])]
if have("write"): more += [w.get("model") or "" for w in content.load(lv + "_write")["W"] if isinstance(w.get("model"), str)]
if have("papers"):
    for x in strs(content.load(lv + "_papers")): 
        if re.search("[a-zà-ÿ] [a-zà-ÿ]", x) and len(re.findall(r"\b(le|la|les|des|est|une|et|vous|je|du)\b", x)) >= 1 and not re.search(r"\b(the|and|you|with)\b", x): more.append(x)
T = lexicon.build(content.all_units(), R, more)
for w, s in sorted(lexicon.missing(T, lexicon.french(U, R, more), NAMES).items()):
    i = s.lower().find(w.lower()); print(w, "\t", s[max(0, i - 30):i + 40].replace("\n", " "))
