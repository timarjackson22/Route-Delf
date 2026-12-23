#!/usr/bin/env python3
"""Route DELF: dict_fr.json.gz — the full French-English dictionary for the learner's own texts. Run once, by hand, only to refresh it (needs the internet):
    python3 tools/fr/make_dict.py
Sources (CC BY-SA 4.0): English Wiktionary's French entries, extracted by wiktextract (kaikki.org) and published, with base forms, genders, frequency ranks and the common
senses first, as the npm packages @langle/fr and @langle/fr-en. The versions and their checksums are fixed below. The rebuild (dictionary.py) reads only the .gz.
Out: {"L": [[word, pos, meaning, [other forms], [[pos, meaning], …], gender]], "P": [[expression, pos, meaning]]}, most used words first."""
import base64, gzip, hashlib, io, json, os, re, sys, tarfile, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "dict_fr.json.gz")
PK = {"fr": ("2026.1214.0", "hBmXIPIr8B/B/5nlSWpYfRgoJG6LrnJqXD7PcMfiuqOUX3pRoQ9VqTmELTDcmGfixbwfSG+NSeCZw+lUhFKO2Q=="), "fr-en": ("2026.1206.0", "m1LoYbr6Hku+FoSTbzUORlGABRxqtbH2qw5jD3SLgtBP15QAg8Y+P2cQK/RZkPCZKy2F/RdfDpQDrecobasKRA==")}
POS = {"noun": "noun", "verb": "verb", "auxiliary": "verb", "reflexive": "verb", "adjective": "adj", "adverb": "adv", "interjection": "intj", "phrase": "phrase", "preposition": "prep", "prepositional phrase": "phrase",
       "proper noun": "name", "pronoun": "pron", "proverb": "proverb", "conjunction": "conj", "numeral": "num", "determiner": "det", "article": "art", "contraction": "prep", "particle": "adv"}
NOISE = re.compile(r"^(The \w+ letter of|[a-zé]+, the name of the)|Latin[- ]script|apocopic form|Appendix:|^(post|pre)-1990 spelling of", re.I)

def fetch(name):
    v, want = PK[name]; u = f"https://registry.npmjs.org/@langle/{name}/-/{name}-{v}.tgz"
    b = urllib.request.urlopen(u, timeout=90).read(); got = base64.b64encode(hashlib.sha512(b).digest()).decode()
    if got != want: sys.exit(f"{name} {v}: the checksum is {got}")
    out = {}
    with tarfile.open(fileobj=io.BytesIO(b)) as t:              # read in memory: nothing from the archive is written to the disk
        for m in t.getmembers():
            if m.isfile() and m.name.endswith(".json"): out[m.name.split("/", 1)[1]] = json.loads(t.extractfile(m).read())
    return out

def tidy(g):
    g = re.sub(r"\s*\([^()]*(?:usage notes|Appendix)[^()]*\)", "", g); g = re.sub(r"\s+", " ", g).strip().rstrip(".;, "); return g if len(g) <= 90 else re.sub(r"[\s,;(]+\S*$", "", g[:88]) + "…"

def senses(rows):
    """[[pos, 'sense; sense; sense'], …] in the source's order (common senses first)"""
    by = {}
    for r in rows:
        p = POS.get(r[0]); g = tidy(r[1])
        if not p or not g or NOISE.search(r[1]): continue
        L = by.setdefault(p, []); k = re.sub(r"\s*\([^)]*\)", "", g).lower()
        if len(L) < 5 and not any(re.sub(r"\s*\([^)]*\)", "", x).lower() == k for x in L): L.append(g)
    return [[p, "; ".join(L)] for p, L in by.items()]

def main():
    A, B = fetch("fr"), fetch("fr-en")
    D, LM = {}, {}
    for k, v in B.items():
        if k.startswith("dict-"): D.update(v)
    for k, v in A.items():
        if k.startswith("lemmas/dict-"): LM.update(v)
    rank = {w: i for i, w in enumerate(A["freq.json"])}; G = {}
    for g, ws in A["gender.json"].items():
        for w in ws: G[w] = g
    forms = {}
    for f, ls in LM.items():
        for l in ([ls] if isinstance(ls, str) else ls): forms.setdefault(l, []).append(f)
    L, P = [], []
    for w, rows in D.items():
        s = senses(rows)
        if not s: continue
        if re.search(r"[ '’\-]", w):
            if re.fullmatch(r"[^\W\d_]+['’]", w): continue             # l', qu': forms of le, que
        if re.search(r"[ '’\-]", w):
            if re.fullmatch(r"[^\W\d_]+(?:[ '’\-]+[^\W\d_]+)*[ '’]?", w) and len(w.split()) <= 9: P.append([w.replace("’", "'"), s[0][0], "; ".join(s[0][1].split("; ")[:3])])
            continue
        if not re.fullmatch(r"[^\W\d_]+", w): continue
        order = [POS.get(p) for p in A["pos.json"].get(w, [])]; s.sort(key=lambda x: order.index(x[0]) if x[0] in order else 99)
        L.append([w, s[0][0], s[0][1], sorted({f.rstrip("'’") for f in forms.get(w, []) if f != w and re.fullmatch(r"[^\W\d_]+['’]?", f)}), s[1:], G.get(w, "") if any(x[0] == "noun" for x in s) else ""])
    L.sort(key=lambda e: (rank.get(e[0], 10 ** 6), e[0])); P.sort(key=lambda e: (rank.get(e[0], 10 ** 6), e[0]))
    raw = json.dumps({"ranked": sum(e[0] in rank for e in L), "L": L, "P": P}, ensure_ascii=False, separators=(",", ":")).encode()
    with open(OUT, "wb") as f: f.write(gzip.compress(raw, 9, mtime=0))
    print(f"dictionary: {len(L)} words, {sum(len(e[3]) for e in L)} other forms, {len(P)} expressions · {os.path.getsize(OUT) // 1024} KB")
if __name__ == "__main__": main()
