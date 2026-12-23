"""python3 -B tools/fr/check_oral.py b1   checks <level>_oral.py (Profe's DELF / DALF oral; CONTENT_BRIEFS.md section 9). --json prints the tasks."""
import json, os, re, runpy, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
PARTS = {  # part: (mode, tasks at least, preparation in minutes, seconds of speaking)
 "a1": {"Partie 1 · Entretien dirigé": ("conv", 7, 0, (60, 90)), "Partie 2 · Échange d'informations": ("cards", 7, 10, (90, 150)), "Partie 3 · Dialogue simulé": ("role", 7, 0, (90, 150))},
 "a2": {"Partie 1 · Entretien dirigé": ("conv", 7, 0, (60, 120)), "Partie 2 · Monologue suivi": ("mono+conv", 8, 10, (90, 150)), "Partie 3 · Exercice en interaction": ("role", 7, 0, (180, 240))},
 "b1": {"Partie 1 · Entretien dirigé": ("conv", 6, 0, (120, 180)), "Partie 2 · Exercice en interaction": ("role", 8, 0, (180, 240)), "Partie 3 · Expression d'un point de vue": ("mono+conv", 8, 10, (180, 300))},
 "b2": {"Monologue suivi et débat": ("mono+conv", 20, 30, (300, 420))},
 "c1": {"Exposé et débat": ("mono+conv", 16, 60, (480, 600))},
 "c2": {"Partie 1 · Compte rendu": ("mono", 7, 60, (300, 600)), "Parties 2 et 3 · Point de vue et débat": ("mono+conv", 9, 0, (480, 600))}}
MODEL = {"a2": (95, 160), "b1": (190, 280), "b2": (320, 440), "c1": (420, 540)}
DOC = {"b1": (85, 140), "b2": (115, 170), "c1": (160, 235)}
wc = lambda t: len(re.findall(r"[A-Za-zÀ-ÿœŒ0-9]+(?:['’-][A-Za-zÀ-ÿœŒ0-9]+)*", t))
plain = lambda t: " " + re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFD", t.lower().replace("œ", "oe")).encode("ascii", "ignore").decode()) + " "
ES = re.compile(r"[ñ¿¡]|ción\b|\b(los|las|pero|muy|usted|para|está)\b")
KEYS = {"part", "topic", "ins", "en", "mode", "minw", "pts", "asks", "ans", "cues", "model", "replies", "role", "docs", "rec"}
def load(lv): return runpy.run_path(os.path.join(H, lv + "_oral.py"))["ORAL"]
def said(t): return "\n".join(filter(None, [t.get("model", "")] + list(t.get("ans", []))))
def check(lv):
    P, O, seen = [], load(lv), set()
    for part, (mode, n, *_) in PARTS[lv].items():
        k = sum(t.get("part") == part for t in O)
        if k < n: P.append(f"{part}: {k} tasks of {n}")
    for t in O:
        w = t.get("topic", "?"); mode = t.get("mode")
        if t.get("part") not in PARTS[lv]: P.append(f"{w}: part {t.get('part')!r}"); continue
        if PARTS[lv][t["part"]][0] != mode: P.append(f"{w}: mode {mode}")
        if set(t) - KEYS: P.append(f"{w}: unknown fields {set(t) - KEYS}")
        for k in ("topic", "ins", "en", "minw", "pts"):
            if not t.get(k): P.append(f"{w}: no {k}")
        if w in seen: P.append(f"{w}: twice")
        seen.add(w); A, B = t.get("asks", []), t.get("ans", [])
        if len(A) != len(B): P.append(f"{w}: {len(A)} examiner lines, {len(B)} answers")
        if mode != "mono" and len(A) < (2 if lv == "a2" and "mono" in mode else 3 if "mono" in mode else 5): P.append(f"{w}: too few examiner lines")
        if mode == "cards" and (len(A) != 6 or len(t.get("replies", [])) != 6 or any("?" not in b for b in B)): P.append(f"{w}: six cards, six questions, six replies")
        if mode == "role" and not t.get("role"): P.append(f"{w}: no role")
        if "mono" in mode and (not t.get("model") or not 3 <= len(t.get("cues", [])) <= 6): P.append(f"{w}: model or cues")
        m = wc(t.get("model", "")); lo, hi = MODEL.get(lv, (0, 999)) if lv != "c2" else ((240, 360) if t.get("rec") else (420, 540))
        if "mono" in mode and not lo <= m <= hi: P.append(f"{w}: the talk has {m} words, {lo}–{hi}")
        for h, b in t.get("docs", []):
            if lv in DOC and mode == "mono+conv" and not DOC[lv][0] <= wc(b) <= DOC[lv][1]: P.append(f"{w}: «{h}» has {wc(b)} words, {DOC[lv]}")
        if lv in DOC and mode == "mono+conv" and len(t.get("docs", [])) != (2 if lv == "c1" else 1): P.append(f"{w}: documents")
        if lv == "c2" and mode == "mono" and not 520 <= wc(" ".join(x for _, x in t.get("rec", []))) <= 740: P.append(f"{w}: the recording has {wc(' '.join(x for _, x in t.get('rec', [])))} words")
        hay = plain(said(t)); all_ = wc(said(t))
        if not 0.4 * all_ <= t.get("minw", 0) <= 0.8 * all_: P.append(f"{w}: minw {t.get('minw')} for a sample of {all_} words")
        if not 4 <= len(t.get("pts", [])) <= 6: P.append(f"{w}: 4 to 6 points")
        for lab, kw in t.get("pts", []):
            K = [plain(x).strip() for x in kw.split("|") if x.strip()]
            if len(K) < 4: P.append(f"{w}: «{lab}» needs more keywords")
            if any(len(x) < 3 for x in K): P.append(f"{w}: «{lab}»: keyword too short")
            if not any(" " + x in hay for x in K): P.append(f"{w}: the sample misses «{lab}»")
        for x in [t["ins"], t.get("model", ""), t.get("role", "")] + A + B + list(t.get("replies", [])) + list(t.get("cues", [])) + [b for _, b in t.get("docs", []) + t.get("rec", [])]:
            if ES.search(x): P.append(f"{w}: not French? {ES.search(x).group(0)}")
            if "’" in x: P.append(f"{w}: straight apostrophes"); break
            if re.search(r"[A-Za-zà-ÿ0-9»][?!;:](\s|$)", x): P.append(f"{w}: a space goes before ? ! : ; in «{re.search(r'.{0,20}[A-Za-zà-ÿ0-9»][?!;:]', x).group(0)}»")
    return P
def tasks(lv):
    out = []
    for k, t in enumerate(load(lv)):
        _, _, prep, secs = PARTS[lv][t["part"]]; ex = ("DALF " if lv[0] == "c" else "DELF ") + lv.upper()
        d = {"id": f"sp-{lv}-{k + 1:02d}", "lvl": lv, "exam": ex, "tarea": t["part"], "name": t["part"].split(" · ")[-1], "topic": t["topic"], "task": t["part"].split(" · ")[-1] + " · " + t["topic"],
             "prompt": [t["ins"], t["en"]], "prep": prep, "secs": list(secs), "minWords": t["minw"], "points": [[a, [plain(x).strip() for x in b.split("|") if x.strip()]] for a, b in t["pts"]], "mode": t["mode"], "model": t.get("model", "")}
        for k2 in ("asks", "ans", "cues", "replies", "role", "docs", "rec"):
            if t.get(k2): d[k2] = t[k2]
        out.append(d)
    return out
if __name__ == "__main__":
    L = [a for a in sys.argv[1:] if a in PARTS]
    if "--json" in sys.argv: print(json.dumps([t for l in L for t in tasks(l)], ensure_ascii=False)); sys.exit()
    bad = 0
    for l in L or list(PARTS):
        P = check(l); bad += len(P); print(f"{l}: OK · {len(load(l))} oral tasks" if not P else f"{l}: {len(P)} problems\n - " + "\n - ".join(P[:30]))
    sys.exit(1 if bad else 0)
