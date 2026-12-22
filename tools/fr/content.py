"""Route DELF: what is finished, level by level, and how the build reads it. Add a level here when its files pass their checks:
LESSONS  <lv>_part1.py, <lv>_part2.py, <lv>_exam.py   (check_units.py)
PRACTICE <lv>_read.py, <lv>_write.py, <lv>_roleplay.py, <lv>_trans.py   (check_practice.py)
PAPERS   <lv>_papers.py   (check_papers.py)          GUIDES  guides_<n>.py   (check_guides.py)
WORDS    <lv>_words.py: meanings of words the lists of the lessons don't explain (lexicon.py reads them)"""
import os, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ("a1", "a2", "b1", "b2", "c1", "c2")
LESSONS = ORDER
PRACTICE = ORDER
PAPERS = ORDER
GUIDES = (1, 2)
_C = {}
def load(name):
    if name not in _C: _C[name] = runpy.run_path(os.path.join(HERE, name + ".py"))
    return _C[name]
def units(lv): return load(lv + "_part1")["U"] + load(lv + "_part2")["U"] if lv in LESSONS else []
def all_units(): return [u for lv in LESSONS for u in units(lv)]
def exam(lv): return load(lv + "_exam")
def _per(lv, part, var): return load(f"{lv}_{part}")[var] if lv in PRACTICE else ({} if var == "TR" else [])
def read(): return [x for lv in PRACTICE for x in _per(lv, "read", "R")]
def write(): return [dict(x, lvl=lv, source=x.get("source")) for lv in PRACTICE for x in _per(lv, "write", "W")]
def roleplay(): return [dict(x, lvl=lv) for lv in PRACTICE for x in _per(lv, "roleplay", "RP")]
def trans(): return {lv: {str(k): v for k, v in _per(lv, "trans", "TR").items()} for lv in PRACTICE}
def strs(o):
    """every text inside a piece of content, except the search keys (written without accents)"""
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("kw", "keys", "id"): yield from strs(v)
    elif isinstance(o, (list, tuple)):
        for v in o: yield from strs(v)
def other_texts():
    """tasks, role-plays, translations, papers and guides: their words get a meaning too"""
    return list(strs([write(), roleplay(), trans(), [load(lv + "_papers")["EXAMS"] for lv in PAPERS], [[s.get("e"), s.get("rows")] for g in guides() for s in g["sec"]]]))
def guides(): return [g for n in GUIDES for g in load(f"guides_{n}")["G"]]
GRAMMAR = True   # the Grammar hub (gram_*.py)
def soon():
    """the addresses that stay «Coming in French»: everything not finished above (langpack.py closes them)"""
    L, X = [l for l in ORDER if l not in LESSONS], [l for l in ORDER if l not in PAPERS]
    out = [r"leer-add", r"my-.*", r"esc", r"videos", r"video-.*", r"palabra"]
    if not GRAMMAR: out += [r"verbos-reflexivos", r"gramatica", r"g-[a-z]+"]
    if not GUIDES: out += [r"guias", r"guia-.*", r"chuletas", r"chuleta-.*"]
    if not PAPERS: out += [r"examenes"]
    if X: out += [f"({'|'.join(X)})-examen.*"]
    if L: out += [f"({'|'.join(L)})-(mock|vocab|u\\d+)"]
    return "|".join(out)
