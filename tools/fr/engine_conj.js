  /* ---------- Profe's conjugation practice in French (tools/fr/engine_conj.py; forms from verbdata/fr-verbs.json) ---------- */
  // compound tenses keep the key of the verb pages: «+pres» = passé composé
  const FCJ_LV = { a1: ["pres", "+pres"], a2: ["pres", "+pres", "impf", "fut", "cond"], b1: ["+pres", "impf", "+impf", "fut", "cond", "subj"], b2: ["+impf", "fut", "+fut", "cond", "+cond", "subj", "+subj"], c1: ["+cond", "subj", "+subj", "+fut", "ps"], c2: ["ps", "subj", "+subj", "si", "+cond"] };
  const FCJ_N = { pres: "présent", impf: "imparfait", fut: "futur simple", cond: "conditionnel présent", subj: "subjonctif présent", ps: "passé simple", si: "subjonctif imparfait", "+pres": "passé composé", "+impf": "plus-que-parfait", "+fut": "futur antérieur", "+cond": "conditionnel passé", "+subj": "subjonctif passé" };
  const FCJ_G = { er: "regular -er verbs (parler)", "er-o": "-er verbs whose spelling changes (manger → nous mangeons, acheter → j'achète)", ir: "regular -ir verbs (finir)", re: "regular -re verbs (vendre)", irr: "irregular verbs", etre: "verbs with être (je suis allé)", avoir: "verbs with avoir (j'ai parlé)" };
  const FCJ_P = [["je", 0], ["tu", 1], ["il", 2], ["elle", 2], ["on", 2], ["nous", 3], ["vous", 4], ["ils", 5], ["elles", 5]];
  // the endings and the reason, said after a mistake
  const FCJ_WHY = {
    pres: { er: "Regular -er verbs take -e, -es, -e, -ons, -ez, -ent. Only -ons and -ez are heard; the others are silent, but you write them.", "er-o": "The endings are those of -er verbs; the spelling moves so that the sound of the stem stays right (g + e before -ons, è before a silent ending).", ir: "Verbs like finir take -is, -is, -it, -issons, -issez, -issent: the -iss- appears in the plural.", re: "Verbs like vendre take -s, -s, nothing, -ons, -ez, -ent.", irr: "This verb is irregular: its stem changes, usually between nous / vous and the other persons." },
    impf: "Take the nous form of the present, drop -ons, and add -ais, -ais, -ait, -ions, -iez, -aient (only être differs: ét-).", fut: "The future is the infinitive (without a final -e) + -ai, -as, -a, -ons, -ez, -ont: the endings are those of avoir. Some verbs have their own stem (ser-, aur-, ir-, fer-).", cond: "The conditional takes the stem of the future with the endings of the imparfait: -ais, -ais, -ait, -ions, -iez, -aient.",
    subj: "Take the ils form of the present, drop -ent, and add -e, -es, -e, -ions, -iez, -ent; nous and vous look like the imparfait.", ps: "The passé simple is the past of written stories: -ai, -as, -a… for -er verbs, -is or -us for most others.", si: "Take the tu form of the passé simple and add -se, -ses; only il / elle is common, with a circumflex: qu'il parlât, qu'il fût.",
    etre: "This verb takes être, so the participle agrees with the subject: elle est partie, ils sont partis.", avoir: "This verb takes avoir + the past participle, which doesn't agree with the subject: elle a parlé." };
  const fcjRow = (v) => FRVB[v], fcjComp = (t) => t[0] === "+";
  const fcjGrp = (v, t) => { const r = fcjRow(v); return !r ? "irr" : fcjComp(t) ? (/^[erb]$/.test(r[7]) ? "etre" : "avoir") : r[8]; };
  // «allé(e)(s)» written out for one subject: the first is the one shown
  function fcjAgree(f, p) { if (!/\(/.test(f)) return [f]; const b = f.replace(/\(.*$/, ""), fem = /^elles?$/.test(p), many = /^(nous|ils|elles)$/.test(p), sg = b.replace(/s$/, ""), pl = (x) => (/s$/.test(x) ? x : x + "s"), base = p === "nous" || p === "ils" || p === "elles" ? (f.includes("(es)") ? b : b) : b;
    if (p === "il") return [base]; if (fem) return [many ? pl(base + "e") : base + "e"]; if (p === "ils") return [pl(base)]; if (p === "nous") return [pl(base), pl(base + "e")]; if (p === "vous") return [base, base + "e", pl(base), pl(base + "e")]; if (p === "on") return [base, base + "e", pl(base), pl(base + "e")]; return [base, base + "e"]; }
  function fcjForms(v, t, pi, p) { const r = fcjRow(v); if (!r) return null; const F = frVForms(r, t), f = F && F[pi]; if (!f) return null;
    const one = (x) => { let y = frVWith(r, pi, x, true); const s = p === "je" && frVowV(y) && r[7] !== "r" ? "j'" + y : p + " " + y; return /^\+?s(ubj|i)$/.test(t) ? (/^(il|elle|on)/.test(p) ? "qu'" : "que ") + s : s; };
    const out = fcjAgree(f, p).map(one); if (r[7] === "b" && fcjComp(t)) FRV_AUX.a[t.slice(1)][pi] && out.push(one(FRV_AUX.a[t.slice(1)][pi] + " " + r[9].pp)); return out; }
  const fcjBare = (x) => String(x).toLowerCase().replace(/[’`]/g, "'").replace(/[.!?,;:«»"]/g, " ").replace(/\s+/g, " ").trim().replace(/^(?:que |qu')/, "");
  const fcjNoPro = (x) => x.replace(/^(?:j'|(?:je|tu|il|elle|on|nous|vous|ils|elles) )/, "");
  // typed: letter by letter (accents apart); spoken: what is heard, since «parle» and «parles» sound the same
  function fcjCheck(s, it) { const S0 = fcjBare(s), S1 = fcjNoPro(S0), typed = !!window.__prTyped, A = it.all.map(fcjBare); const same = (n) => A.find((a) => n(S0) === n(a) || n(S1) === n(fcjNoPro(a)) || n(S0) === n(fcjNoPro(a)));
    const pr = /^(?:(j)'|(je|tu|il|elle|on|nous|vous|ils|elles) )/.exec(S0), who = pr && (pr[1] ? "je" : pr[2]); if (who && who !== it.p && !(fcjRow(it.v)[7] === "r" && /^(nous|vous)$/.test(who))) return { ok: false, issues: [{ type: "cj", said: S0, who }], accents: [] };
    if (same((x) => x)) return { ok: true, issues: [], accents: [] }; const acc = same(adAcc); if (acc) return { ok: true, issues: [], accents: typed ? [{ l: S0.split(" ").pop(), a: acc }] : [] };
    if (!typed && same((x) => sounds(x))) return { ok: true, issues: [], accents: [] }; return { ok: false, issues: [{ type: "cj", said: S0 }], accents: [] }; }
  // which form the learner gave instead, then the rule
  function fcjWhy(it, said, lvl, who) { const w = fcjNoPro(fcjBare(said)), r = fcjRow(it.v), want = "**" + it.p + "** · **" + FCJ_N[it.t] + "**"; let why = "";
    if (who) why = "You answered for «" + who + "». We need " + want + ".";
    else if (!w) why = "We need " + want + ".";
    else { for (const t of [it.t].concat(Object.keys(FCJ_N).filter((x) => x !== it.t))) { const hit = FCJ_P.find(([p, pi]) => (fcjForms(it.v, t, pi, p) || []).some((f) => fcjNoPro(fcjBare(f)) === w)); if (hit) { why = "«" + w + "» is the **" + hit[0] + "** form of the **" + FCJ_N[t] + "**. We need " + want + "."; break; } }
      if (!why) why = "«" + w + "» isn't a form of **" + it.v + "**. We need " + want + "."; }
    if (lvl >= 2) { const g = fcjGrp(it.v, it.t), W = fcjComp(it.t) ? FCJ_WHY[g] : typeof FCJ_WHY[it.t] === "string" ? FCJ_WHY[it.t] : (FCJ_WHY[it.t] || {})[g]; if (W) why += " 💡 " + W + (r && r[9].pp && fcjComp(it.t) && lvl >= 3 ? " Its participle is «" + r[9].pp + "»." : ""); }
    return why; }
  function fcjPool(lv) { const o = ["a1", "a2", "b1", "b2", "c1", "c2"], k = Math.max(0, o.indexOf(lv)); if (PR && PR.cv && FRVB[PR.cv]) return [PR.cv]; return (VI || []).filter((r) => o.indexOf(r[6]) <= k && r[9] && r[9].pres && r[9].pres.split("|").every(Boolean)).map((r) => r[0]); }
  function fcjItem(v, t) { for (let i = 0; i < 12; i++) { const [p, pi] = adPick1(FCJ_P), all = fcjForms(v, t, pi, p); if (all && all[0]) { const g = fcjGrp(v, t); return { v, t, p, pi, all, ans: all[0], grp: g, tags: ["c:" + t + ":" + g, "v:" + t, "c:" + t], id: "cj-" + v + "-" + t + "-" + p }; } } return null; }
  window.__fcj = { forms: fcjForms, item: fcjItem, check: fcjCheck, why: fcjWhy, pool: fcjPool, lv: FCJ_LV, persons: FCJ_P };
