#!/usr/bin/env python3
"""Route DELF: verbdata/fr-verbs.json — every verb of verbs.py, conjugated by conj.py (verb pages, the verb trainer, the spelling and grammar checks).
Row: [infinitive, English, "", flags, rank, English again, level, auxiliary, group, {tense: "je|tu|il|nous|vous|ils"}].  Flags: I irregular, O spelling change, R reflexive."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import conj, verbs
THIRD = {"s'agir": 2, "s'ensuivre": 1}                                       # only il (2), only il / ils (1)
FIXED_PP = {"se rendre compte", "s'agir", "se rappeler", "s'arroger", "s'octroyer"}   # se is an indirect object (or il is impersonal): no agreement
def group(v, c):
    b = re.sub(r"^(se |s')", "", v).split(" ")[0]
    if b.endswith("er") and b not in ("aller", "envoyer"):
        st = b[:-2]; plain = c["pres"][0] in (st + "e", "") and c["pres"][3] in (st + "ons", "")
        return "er" if plain else "er-o"
    if c["pres"][3].endswith("issons") and not re.search(r"(aître|oître|dire|haïr)$", b): return "ir"
    if b.endswith("re") and c["pres"][2] == b[:-2] and c["pp"] == b[:-2] + "u" and c["pres"][3] == b[:-2] + "ons": return "re"
    return "irr"
def rows():
    out = []
    for k, (v, en, lv, aux) in enumerate(verbs.all_verbs()):
        c = conj.conj(v); t = THIRD.get(v)
        if t:
            for key in ("pres", "impf", "fut", "cond", "subj", "ps", "si"): c[key] = [x if i == 2 or (i == 5 and t == 1) else "" for i, x in enumerate(c[key])]
            c["imp"] = ["", "", ""]
        g = group(v, c); fl = {"er": "", "er-o": "O", "ir": "", "re": "", "irr": "I"}[g] + ("R" if aux == "r" else "")
        F = {x: "|".join(c[x]) for x in ("pres", "impf", "fut", "cond", "subj", "ps", "si", "imp") if any(c[x])}
        if c["pp"]: F["pp"] = c["pp"]
        if c["ppr"]: F["ppr"] = c["ppr"]
        if v in FIXED_PP: F["na"] = 1
        out.append([v, en, "", fl, k + 1, en, lv, aux, g, F])
    return out
if __name__ == "__main__":
    R = rows(); p = os.path.join(HERE, "..", "..", "verbdata", "fr-verbs.json")
    with open(p, "w", encoding="utf-8") as f: json.dump(R, f, ensure_ascii=False, separators=(",", ":"))
    from collections import Counter
    print(f"verbs: {len(R)} conjugated · " + ", ".join(f"{k} {n}" for k, n in Counter(r[8] for r in R).items()))
