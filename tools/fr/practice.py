#!/usr/bin/env python3
"""Route DELF: the practice material of every finished level (content.py) and the French half of the engine that serves it (re-runnable; run by rebuild.sh).

Shared: lexicon.py + names.py  (what every word means: tap-a-word, Verbatim, voice switching)
Every file is checked before anything is written: a wrong answer index, a word without a meaning or a missing English stops the build."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import content, lexicon
from names import NAMES
page = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(page, encoding="utf-8").read(); s0 = s
UNITS = content.all_units()
dumps = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
def stop(msg): raise SystemExit("practice.py: " + msg)

def data(name, obj):
    """replace the value of `const NAME = <json>;`"""
    global s
    k = "const " + name + " = "
    if s.count(k) != 1: stop(f"{k!r} found {s.count(k)} times")
    i = s.index(k) + len(k)
    _, n = json.JSONDecoder().raw_decode(s[i:])
    s = s[:i] + dumps(obj) + s[i + n:]

def sub(old, new, every=False):
    """replace engine text; already done = fine, neither found = stop (the engine changed: look before you patch)"""
    global s
    if old in s and not (new in s and old in new): s = s.replace(old, new) if every else s.replace(old, new, 1)
    elif new not in s: stop("engine text not found: " + old[:90])

def rx(pat, new, mark):
    """the same with a regular expression; `mark` = text that shows it is done"""
    global s
    if new in s: return
    m0 = re.search(pat, s, flags=re.S)
    if mark in s and not (m0 and mark in m0.group(0)): pat = re.escape(new[:24]) + ".*?" + re.escape(new[-24:].rstrip("\n"))   # an older version of our own text
    s, n = re.subn(pat, lambda m: new if m.group(0).endswith("\n") else new.rstrip("\n"), s, count=1, flags=re.S)
    if not n: stop("engine pattern not found: " + pat[:90])

# ---------------------------------------------------------------- 1. content checks
MISS = []
def need_words(where, sentences):
    miss = lexicon.missing(TG, sentences, NAMES)
    if miss: MISS.append(f"{where}: no meaning for " + "; ".join(f"{w} («{x[:50]}»)" for w, x in list(miss.items())[:12]))

READ = content.read()
TG = lexicon.build(UNITS, READ, content.other_texts())
ids = set()
for x in READ:
    assert x["id"] not in ids, x["id"]; ids.add(x["id"])
    assert 1 <= x["u"] <= len(content.units(x["lvl"])), x["id"]
    for p in x["paras"]:
        for z in p["s"]: assert z[0].strip() and z[1].strip(), (x["id"], z)
    assert len(x["q"]) >= 3, x["id"]
    for q in x["q"]: assert 0 <= q[2] < len(q[1]) and len(set(q[1])) == len(q[1]), (x["id"], q)
    need_words(x["id"], [re.sub(r"\S+@\S+", "", z[0]) for p in x["paras"] for z in p["s"]] + [t for q in x["q"] for t in [q[0]] + q[1]])

# ---------------------------------------------------------------- 2. data
data("LISTEN", READ)
data("TG", TG)
data("VOCAB", {lv: [{"t": u["t"], "en": u["s"], "w": [w for g in u["v"] for w in g["w"] if len(w[0]) > 1]} for u in content.units(lv)] for lv in content.LESSONS})   # the Vocabulary page of a level: its lessons' lists
data("PANAMA_W", {"words": [], "extra": []})
titles = {x["id"]: x["en"] for x in READ}
i = s.index('id="pv-titles">') + len('id="pv-titles">'); j = s.index("</script>", i); s = s[:i] + dumps(titles) + s[j:]
with open(os.path.join(os.path.dirname(os.path.abspath(page)), "dictdata", "fr-en.json"), "w", encoding="utf-8") as f: f.write(dumps(lexicon.lex_json(TG)))
sub('fetch("dictdata/es-en.json")', 'fetch("dictdata/fr-en.json")')
rx(r'XPP = Promise\.all\(\[fetch\("dictdata/es-xp\.json"\).*?\]\)\.then\(\(\[b, f\]\)', 'XPP = Promise.resolve([{ P: [], W: {} }, {}]) /* Route DELF: no French expression bank yet */.then(([b, f])', "no French expression bank yet")

# ---------------------------------------------------------------- 3. French letters in every word pattern
LOW, UP = "àâçèêëîïôûùœæ", "ÀÂÇÈÊËÎÏÔÛÙŒÆ"
for c in ("A-Za-zÁÉÍÓÚÜÑáéíóúüñ", "A-Za-zÁÉÍÓÚÑáéíóúñü", "A-Za-zÁÉÍÓÚÑáéíóúñ", "A-ZÁÉÍÓÚÑ"):
    add = UP + (LOW if "a-z" in c else "")
    s = re.sub(re.escape(c) + "(?![áéíóúüñ" + UP[0] + "])", c + add, s)

# pages built before the levels above A1: the same patches in their A1-only form
for a, b in (('cl === "a1" ? frReach() : 99', 'frReach(cl)'), ('(cl === "a1" && (x.u || 1) > frReach())', '(x.u || 1) > frReach(x.lvl)'), ('if (lv === "a1" && i >= frReach()) return;', 'if (i >= frReach(lv)) return;'),
             ("(lv === \"a1\" ? '<p class", "(L && L.units.length ? '<p class"), ('+ frReach() + ", as far as you have got in the lessons', '+ frReach(lv) + ", as far as you have got in the " + lv.toUpperCase() + " lessons'),
             ('(cl !== "a1" || r.u <= frReach())', 'r.u <= frReach(cl)'), ('(cl !== "a1" || t.u <= frReach())', 't.u <= frReach(cl)'), ('lv === "a1" ? frReach() : 99', 'frReach(lv)'), ('it.ui < frReach())', 'it.ui < frReach(PR.lv))'),
             ('bank: () => adBank("a1"), pick: () => frPickTr("a1")', 'bank: (l) => adBank(l || "a1"), pick: (l) => frPickTr(l || "a1")'), ("come with its lessons. A1 is ready now.", "come with its lessons. The levels before it are ready."),
             ("/^t:a1-(\\d+)$/", "/^t:([abc][12])-(\\d+)$/"), ('u = m && LV.a1 && LV.a1.units[+m[1]]; if (u) return "Unit " + (+m[1] + 1)', 'u = m && LV[m[1]] && LV[m[1]].units[+m[2]]; if (u) return (m[1] === "a1" ? "" : m[1].toUpperCase() + " ") + "Unit " + (+m[2] + 1)'),
             ("The DELF A1 writing paper has two parts in 30 minutes: a <b>form</b> to fill in, and a <b>message</b> of about 40 words. Write in", "' + FR_WLEAD[cur] + ' Write in")): s = s.replace(a, b)

for part in ("engine_read.py", "engine_check.py", "engine_write.py", "engine_roleplay.py", "engine_trans.py", "engine_verbs.py", "engine_exam.py", "engine_guides.py", "engine_words.py", "engine_library.py", "engine_conj.py", "engine_grammar.py", "engine_mark.py", "engine_oral.py", "engine_biz.py"):
    exec(compile(open(os.path.join(HERE, part), encoding="utf-8").read(), part, "exec"))

if MISS: stop(f"{len(MISS)} texts with words nobody explains (add them to <lv>_words.py):\n" + "\n".join(MISS))
open(page, "w", encoding="utf-8").write(s)
print(f"practice ({', '.join(content.PRACTICE)}): {len(READ)} texts · dictionary {len(TG)} forms" + ("" if s != s0 else " (already current)"))
