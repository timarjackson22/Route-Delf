"""Route DELF: the business deck (biz_1.py … biz_6.py). Run: python3 -B tools/fr/check_biz.py [1 … 6]   (no number = all)
B = [dict(t="French title", en="English title", w='''one card per line''')]   card: French|English|example in French|its English|note (optional)"""
import os, re, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES, THEMES, MIN = range(1, 7), 6, 56
ART = r"(un|une|le|la|les|des|du|de la|l')"
def load(n):
    p = os.path.join(HERE, f"biz_{n}.py"); return runpy.run_path(p)["B"] if os.path.exists(p) else None
def cards(th): return [(ln.split("|") + [""])[:5] for ln in th["w"].strip().split("\n") if ln.strip()]
def themes(): return [dict(t=th["t"], en=th["en"], w=cards(th)) for n in FILES for th in (load(n) or [])]
def key(fr):
    fr = re.sub(r"^(un / une|le / la) ", "un ", fr)
    return re.sub(r"^(un|une|le|la|les|des|du|de la|se) |^[ls]['’]", "", re.sub(r"\s*\([^)]*\)", "", fr.lower()).split(" / ")[0]).strip(" .,:;!?…")
def stems(t): return {re.sub(r"[^a-z]", "", x.translate(str.maketrans("éèêëàâîïôûùüç", "eeeeaaiiouuuc")).replace("œ", "oe"))[:4] for x in re.findall(r"[\wà-ÿœ]+", t.lower())}
def check(only=None):
    out, seen = [], {}
    for n in FILES:
        B = load(n)
        if B is None:
            if not only or n == only: out.append(f"biz_{n}.py is missing")
            continue
        P = []
        if len(B) != THEMES: P.append(f"{len(B)} topics, {THEMES} wanted")
        for th in B:
            C = cards(th); T = th["t"]
            if len(C) < MIN: P.append(f"{T}: {len(C)} cards, at least {MIN}")
            for ln in th["w"].strip().split("\n"):
                f = ln.split("|")
                if len(f) not in (4, 5) or not all(x.strip() for x in f[:4]): P.append(f"{T}: 4 or 5 fields needed: {ln[:80]}"); continue
                if any(x != x.strip() for x in f): P.append(f"{T}: spaces around |: {ln[:60]}")
                fr, en, e, ee = f[:4]; k = key(fr)
                if k in seen and seen[k][1] != ln: P.append(f"{T}: «{fr}» is already in {seen[k][0]}")
                seen.setdefault(k, (f"{n} {T}", ln))
                if len(fr) > 58 or len(en) > 70: P.append(f"{T}: too long: {fr} | {en}")
                if re.match(r"l['’]", fr) and not re.search(r"\((m|f)\.\)", fr): P.append(f"{T}: «{fr}» hides its gender: un / une, or add (m.) / (f.)")
                if re.match(r"(les|des) ", fr) and not re.search(r"\((m|f)\. pl\.\)", fr): P.append(f"{T}: «{fr}»: add (m. pl.) or (f. pl.)")
                if en.startswith("to ") and re.match(ART + r"\b ", fr): P.append(f"{T}: a noun with a verb's meaning: {fr} | {en}")
                nw = len(e.split())
                if not 4 <= nw <= 20: P.append(f"{T}: example of {nw} words (4–20): {e}")
                if not re.search(r"[.!?…»]$", e) or not re.search(r"[.!?…\"”]$", ee): P.append(f"{T}: example without its full stop: {e} | {ee}")
                w = [x for x in stems(k) if len(x) > 3] or list(stems(k))
                if w and not (set(w) & stems(e)) and not re.search(r"\b(aller|avoir|etre|être|faire|tenir|mettre|venir|pouvoir|voir|dire|devoir|savoir)\b", k): P.append(f"{T}: the example doesn't use «{fr}»: {e}")
                if "'" in fr + e and "’" in fr + e: P.append(f"{T}: mixed apostrophes: {e}")
        if not only or n == only: out += [f"{n} · {x}" for x in P]
    return out
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else None
    p = check(n); T = [th for m in FILES if not n or m == n for th in (load(m) or [])]
    print("\n".join(" - " + x for x in p[:60]) or "OK", f"· {len(T)} topics, {sum(len(cards(t)) for t in T)} cards" + (f" · {len(p)} problems" if p else ""))
    sys.exit(bool(p))
