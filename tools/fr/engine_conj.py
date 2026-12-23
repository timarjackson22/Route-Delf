# Profe's conjugation practice in French (run by practice.py): the drill of the engine, our forms, our explanations
part = open(os.path.join(HERE, "engine_conj.js"), encoding="utf-8").read()
if "/* ---------- Profe's conjugation practice in French" in s:
    i = s.index("  /* ---------- Profe's conjugation practice in French"); j = s.index("  window.__fcj = ", i); j = s.index("\n", j) + 1
    s = s[:i] + s[j:]
at = "  /* ---------- conjugation: verbs grouped by how they behave, so similar ones follow a mistake ---------- */\n"
assert s.count(at) == 1; s = s.replace(at, part + at)
rx(r'const TENSES_BY = \{.*?\};', 'const TENSES_BY = { a1: ["pres", "+pres"], a2: ["pres", "+pres", "impf", "fut", "cond"], b1: ["+pres", "impf", "+impf", "fut", "cond", "subj"], b2: ["+impf", "fut", "+fut", "cond", "+cond", "subj", "+subj"], c1: ["+cond", "subj", "+subj", "+fut", "ps"], c2: ["ps", "subj", "+subj", "si", "+cond"] };', 'const TENSES_BY = { a1: ["pres", "+pres"]')
rx(r'const AD_TN_ES = \{.*?\};', 'const AD_TN_ES = { pres: "présent", impf: "imparfait", fut: "futur simple", cond: "conditionnel présent", subj: "subjonctif présent", ps: "passé simple", si: "subjonctif imparfait", imp: "impératif", perf: "passé composé", "+pres": "passé composé", "+impf": "plus-que-parfait", "+fut": "futur antérieur", "+cond": "conditionnel passé", "+subj": "subjonctif passé" };', 'pres: "présent", impf: "imparfait", fut: "futur simple", cond: "conditionnel présent", subj: "subjonctif présent", ps: "passé simple", si: "subjonctif imparfait", imp:')
rx(r'const AD_TN = \{.*?\};', 'const AD_TN = { pres: "present", impf: "imparfait", fut: "future", cond: "conditional", perf: "passé composé", plusc: "plus-que-parfait", subj: "subjunctive", imp: "imperative", ps: "passé simple", si: "imperfect subjunctive", "+pres": "passé composé", "+impf": "plus-que-parfait", "+fut": "futur antérieur", "+cond": "past conditional", "+subj": "past subjunctive" };', 'const AD_TN = { pres: "present", impf: "imparfait"')
sub('return (AD_TN[b] || b) + (c ? " · " + (AD_GRP[c] || c) : "");', 'return (AD_TN[b] || b) + (c ? " · " + (FCJ_G[c] || c) : "");')
sub("  function adGroup(v, t) {\n", "  function adGroup(v, t) { return fcjGrp(v, t);\n")
sub("  function adCjPool(lv) { const n =", "  function adCjPool(lv) { const F = fcjPool(lv); return F.length ? F : [\"être\", \"avoir\", \"parler\", \"finir\", \"aller\", \"faire\"]; const n =")
rx(r'const mk = \(v, t\) => \{ const p = adPick1\(P\), R = adConj\(v\).*?\n', 'const mk = (v, t) => fcjItem(v, t) || fcjItem("parler", t);\n', 'const mk = (v, t) => fcjItem(v, t)')
sub('if (PR.kind === "cj") { const ok = (" " + nrm(s)', 'if (PR.kind === "cj") chk = fcjCheck(s, it); else if (0) { const ok = (" " + nrm(s)')
sub('PR.kind === "cj" ? [adCjWhy(it, chk.issues[0].said, lvl)]', 'PR.kind === "cj" ? [fcjWhy(it, chk.issues[0].said, lvl, chk.issues[0].who)]')
sub('["go", "e>ie", "o>ue", "e>i", "uv", "u", "i", "j", "stem", "reg-ar", "reg-er", "reg-ir"].forEach((g) => keys.push("c:" + t + ":" + g))', '["er", "er-o", "ir", "re", "irr", "etre", "avoir"].forEach((g) => keys.push("c:" + t + ":" + g))')
sub('pat: (opts && opts.pat) || null,', 'pat: (opts && opts.pat) || null, cv: (opts && opts.cv) || null,')
sub('imp: "guia-present", pp: "guia-passe-compose" };', 'imp: "guia-present", pp: "guia-passe-compose", "+pres": "guia-passe-compose", "+impf": "guia-temps-passes", "+fut": "guia-futur-conditionnel", "+cond": "guia-futur-conditionnel", "+subj": "guia-subjonctif", si: "guia-subjonctif" };')
# «practise the verb aller» in the chat opens the same practice on that verb
sub("  function drStart(I, q) {\n", "  function drStart(I, q) { { const v = I && I.v, r = v && typeof FRVB !== \"undefined\" && (FRVB[v] || FRVB[\"se \" + v] || FRVB[\"s'\" + v]); if (!r) return null; setTimeout(() => { try { adStart(\"cj\", { cv: r[0] }); } catch (e) {} }, 900); return \"On y va : **\" + r[0] + \"** (\" + r[1] + \"). I give you a person and a tense, you say or type the form.\"; }\n")
s = s.replace('"", "Tu plan")', '"", "Votre plan")').replace('mc: ["Choose the right option", "Elige"]', 'mc: ["Choose the right option", "Choisissez"]')
s = s.replace('"Complete the sentence", "Completa"', '"Complete the sentence", "Complétez"').replace('"Translate into French", "Traduce"', '"Translate into French", "Traduisez"').replace('"Correct the mistake", "Corrige"', '"Correct the mistake", "Corrigez"')
s = s.replace('PA_TXT("-ar"', 'PA_TXT("-er"').replace('PA_TXT("+ión"', 'PA_TXT("+tion"')
