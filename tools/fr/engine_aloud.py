# Read-aloud and Profe's voice: French words to the French voice, English words to the English one (run by practice.py; the code is engine_aloud.js)
part = open(os.path.join(HERE, "engine_aloud.js"), encoding="utf-8").read()
_a = "  /* ---------- which voice reads which words, French or English"; _z = "  /* ==/FR-ALOUD== */\n"
if _a in s: _i = s.index(_a); s = s[:_i] + s[s.index(_z, _i) + len(_z):]
_at = "  function raSplitEs(t) {\n"
if s.count(_at) != 1: stop("engine_aloud: raSplitEs")
s = s.replace(_at, part + _z + _at)
sub(_at + "    const L = raLex(), out = [], parts", _at + "    { const R = faSplit(t, null); return R.length ? R : [[String(t), false]]; }\n    const L = raLex(), out = [], parts")
sub("  function langOf(t) {\n", "  function langOf(t) {\n    try { const l = faLang(t); if (l) return l; } catch (e) {}\n")
sub("        // French examples in brackets inside an English sentence get the French voice\n        t.split", "        { let bl = base; const bk = n.parentElement && n.parentElement.closest(\"p, li, td, th, h1, h2, h3, h4, .gnote, .tip, .rule, .card\"); if (bk) bl = langOf(bk.textContent) === \"es\"; if (/^\\s*\\p{Lu}[^:.!?]{0,30}:\\s*$/u.test(t)) { const el0 = n.parentElement, all = bk && el0 ? bk.textContent : \"\", at = all.indexOf(t.trim()), nx = at >= 0 ? all.slice(at + t.trim().length, at + t.trim().length + 70) : \"\"; if (nx.trim() && !faLang(t)) { push0(t, langOf(nx) === \"es\"); return; } } faSplit(t, bl).forEach(([x, e]) => push0(x, e)); return; }\n        // French examples in brackets inside an English sentence get the French voice\n        t.split")
# the context rules after it were tuned to Spanish: only the ones on numbers and punctuation stay
sub("a.es = true; continue; }\n      const ws = a.t.trim().split(/\\s+/);", "a.es = true; continue; }\n      if (window.__fa) continue;\n      const ws = a.t.trim().split(/\\s+/);")
# a bold word whose spelling doesn't say (son, plus, on): in an explanation it is the French word; a speaker's name goes with what they say
sub('es = t.length > 1 && langOf(t) === "es"; }\n      else if (n.matches("td.en,', 'es = t.length > 1 && langOf(t) === "es"; if (!faLang(t) && /\\p{L}{2}/u.test(t)) { let nb = n.nextSibling; while (nb && !String(nb.textContent || "").trim()) nb = nb.nextSibling; const nx = nb ? String(nb.textContent || "").trim() : ""; if (/^:/.test(nx) || /:$/.test(t)) es = langOf(nx.slice(0, 80)) === "es"; else if (raLex().es.has(t.toLowerCase())) es = true; } }\n      else if (n.matches("td.en,')
