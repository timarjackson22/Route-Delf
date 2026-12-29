"""«Ok Profe» on the real Vosk French model: wake phrases must fire, ordinary sentences (also «le professeur», «profite») must not.
The words come from VoskWake.java, the speech from espeak-ng (several voices and speeds). Run by .github/workflows/vosk-model.yml."""
import json, re, subprocess, sys
from vosk import Model, KaldiRecognizer, SetLogLevel
src = open(sys.argv[2], encoding="utf-8").read(); M = Model(sys.argv[1])
arr = lambda n: re.findall(r'"([^"]+)"', re.search(n + r" = \{(.*?)\}", src).group(1))
LEADS, NAMES, FILL = arr("LEADS"), arr("NAMES"), re.search(r'FILL = "(.*?)"', src).group(1).split()
def known(w):
    r = subprocess.run([sys.executable, "-c", f"from vosk import Model, KaldiRecognizer; import json\nm = Model({sys.argv[1]!r}); KaldiRecognizer(m, 16000, json.dumps([{w!r}, '[unk]']))"], capture_output=True, text=True)
    return "missing in vocabulary" not in r.stderr and "Ignoring" not in r.stderr
print("known:", {w: known(w) for w in LEADS + NAMES}); SetLogLevel(-1)
GRAM = json.dumps([l + " " + n for l in LEADS for n in NAMES] + FILL + ["[unk]"], ensure_ascii=False)
def say(t, v, s):
    raw = subprocess.run(["espeak-ng", "-v", v, "-s", str(s), "--stdout", t], capture_output=True).stdout
    return subprocess.run(["sox", "-t", "wav", "-", "-r", "16000", "-c", "1", "-b", "16", "-t", "raw", "-", "pad", "0.5", "0.8"], input=raw, capture_output=True).stdout
def hit(pcm):
    r = KaldiRecognizer(M, 16000, GRAM); r.SetWords(True); H = []
    for i in range(0, len(pcm), 3200):
        if r.AcceptWaveform(pcm[i:i + 3200]): H.append(json.loads(r.Result()))
    H.append(json.loads(r.FinalResult())); ok = False
    for h in H:
        W = h.get("result", [])
        for a, b in zip(W, W[1:]):
            if b["word"] in NAMES and a["word"] in LEADS and b["start"] - a["end"] < 0.6: ok = True
    return ok, " | ".join(h.get("text", "") for h in H)
V = [("fr", 150), ("fr", 185), ("fr-be", 160), ("fr+f3", 165), ("fr-ch+m3", 150), ("fr+f2", 140)]
POS = ["ok prof", "okay prof", "dis prof", "salut prof", "bonjour prof", "ok prof, quelle heure est-il ?", "dis prof, on continue la leçon"]
NEG = ["quelle heure est-il ?", "le professeur est arrivé en retard", "on en profite un peu", "je vais au bureau le matin", "bonjour, comment allez-vous ?", "salut, ça va ?", "ok, parfait, à demain", "la profession de mon père", "c'est trop profond", "mon prof de maths est malade", "elle est professeure", "dis donc, il fait beau", "je n'ai pas de preuve", "allô, qui est à l'appareil ?", "c'est un problème"]
bad = 0; p = n = 0
for L, want in ((POS, True), (NEG, False)):
    for t in L:
        for v, s in V:
            ok, heard = hit(say(t, v, s)); p += ok and want; n += ok and not want
            if ok != want: print("missed" if want else "FALSE ", v, s, "«" + t + "»  heard:", heard)
np, nn = len(POS) * len(V), len(NEG) * len(V); print(f"wake phrases heard {p} of {np} · false alarms {n} of {nn}")
sys.exit(1 if p < 0.7 * np or n > 0.02 * nn else 0)
