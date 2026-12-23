  /* ==FR-XP== (tools/fr/engine_texts_x.js) French expressions inside a sentence: «je me suis mis à» → se mettre à, «il tombe dans les pommes» → tomber dans les pommes */
  const frXT = (t) => String(t || "").toLowerCase().replace(/[’ʼ]/g, "'").match(/[\p{L}\p{M}]+'?/gu) || [];
  const XP_CL = new Set(["se", "s'", "y", "en", "le", "la", "l'", "les"]), XP_SE = /^(me|m'|te|t'|se|s'|nous|vous|toi)$/, XP_GAP = /^(pas|plus|jamais|rien|bien|mal|déjà|toujours|encore|aussi|tout|toute|très|vraiment|vite|souvent|un|peu|beaucoup|donc|même|trop|je|tu|il|elle|on|nous|vous|ils|elles|suis|es|est|sommes|êtes|sont|été)$/;
  const XP_LIGHT = /^(être|avoir|aller|faire|dire|venir|pouvoir|devoir|vouloir|savoir|voir|prendre|mettre|passer|laisser|donner|rester|parler|partir|sortir|penser|croire)$/, XP_WEAK = /^(à|de|d'|en|y|le|la|l'|les|un|une|des|du|au|que|qu'|pour|par|sur|avec|pas|ne|se|s'|ça|tout|bien|il|on)$/;
  const xpVerbs = new Map();
  function xpVerbOf(t) { // the verbs a form can be, by dictionary word
    if (xpVerbs.has(t)) return xpVerbs.get(t); const o = new Set(), w = t.replace(/'$/, "");
    if (typeof TG !== "undefined" && TG[w] && TG[w][1] === "verb") o.add(TG[w][0] ? TG[w][0].toLowerCase() : w);
    const lex = typeof LEX !== "undefined" && LEX; if (lex) frLexAll(w).forEach((k) => { if (LEX.L[k][1] === "verb") o.add(LEX.L[k][0]); }); if (lex) xpVerbs.set(t, o); return o; }
  function xpPrep(e) { // [little words before the verb, the verb, what follows] or plain words
    const t = frXT(e[0]); e.t = t; if (e[1] !== "verb" || /[?!,]/.test(e[0])) return t[0];
    let i = 0; while (i < t.length - 1 && (XP_CL.has(t[i]) || /^(ne|n'|pas)$/.test(t[i]))) i++;
    if (!/(er|ir|re|oir)$/.test(t[i])) return t[0]; e.cl = t.slice(0, i).filter((x) => !/^(ne|n'|pas)$/.test(x)); e.v = t[i]; e.rest = t.slice(i + 1); return "V:" + e.v;
  }
  function xpRisky(e) { // too general to announce inside a sentence: avoir à, être en, faire de
    const t = e.t || frXT(e[0]); if (t.length < 2) return true; if (/^(il y a|y avoir)$/.test(e[0])) return false;
    if (/^(pas de|à la|à le|en le|de la|en revenir|en être|y être|à un|un de|avec ça)$/.test(e[0])) return true; if (e.v) return !(e.cl || []).some((x) => /^(se|s')$/.test(x)) && XP_LIGHT.test(e.v) && e.rest.every((x) => XP_WEAK.test(x)) || (!e.rest.length && !(e.cl || []).length) || (!e.rest.length && /^(se|s'|le|la|l'|les)$/.test(e.cl.join(" ")));
    return t.length < 3 && !/^(adv|conj|prep)$/.test(e[1]) && t.every((x) => XP_WEAK.test(x));
  }
  const xpSame = (a, b, last) => a === b || (a.length > 3 && (b === a + "s" || b === a + "x")) || (/^(de|d')$/.test(a) && /^(de|d')$/.test(b)) || (last && /^(de|d')$/.test(a) && /^(du|des)$/.test(b)) || (last && a === "à" && /^(au|aux)$/.test(b)) || (/^(le|la|l')$/.test(a) && /^(le|la|l')$/.test(b)) || (/^(que|qu')$/.test(a) && /^(que|qu')$/.test(b)) ||
    (/^(son|sa|ses)$/.test(a) && /^(mon|ma|mes|ton|ta|tes|son|sa|ses|notre|nos|votre|vos|leur|leurs)$/.test(b));
  function xpFit(e, T, i) { // [first word, number of words] of e when its key word is at i
    if (!e.v) { for (let q = 1; q < e.t.length; q++) if (!T[i + q] || !xpSame(e.t[q], T[i + q], q === e.t.length - 1)) return null; return [i, e.t.length]; }
    let a = i, p = i + 1; // little words: before the verb (je me suis mis, il s'en va) or after it (va-t'en, mets-toi)
    for (const c of e.cl) { const ok = (b) => (/^(se|s')$/.test(c) ? XP_SE.test(b) : xpSame(c, b)); let f = -1; for (let z = i - 1; z >= Math.max(0, i - 5); z--) if (ok(T[z])) { f = z; break; } else if (!XP_GAP.test(T[z]) && !XP_CL.has(T[z]) && !XP_SE.test(T[z]) && !xpVerbOf(T[z]).has("avoir") && !xpVerbOf(T[z]).has("être")) break;
      if (f < 0 && T[p] && ok(T[p]) && (i < 2 || !T[p + 1]) && (/^(toi|vous|nous|te|t')$/.test(T[p]) || /^(y|en)$/.test(c))) p++; else if (f < 0) return null; else a = Math.min(a, f); }
    for (let q = 0; q < e.rest.length; q++) { let g = 0; while (q === 0 && g < 2 && T[p] && !xpSame(e.rest[q], T[p], q === e.rest.length - 1) && XP_GAP.test(T[p])) { p++; g++; } if (!T[p] || !xpSame(e.rest[q], T[p], q === e.rest.length - 1)) return null; p++; }
    return [a, p - a];
  }
  function xpFind(text) {
    if (!XP || !text) return [];
    const T = frXT(text), out = [];
    for (let i = 0; i < T.length; i++) { let best = null;
      for (const h of [T[i]].concat(/..[sx]$/.test(T[i]) ? [T[i].slice(0, -1)] : [], [...xpVerbOf(T[i])].map((v) => "V:" + v))) for (const e of XP.H.get(h) || []) { if (e.risky && T.length > e.t.length) continue; const m = xpFit(e, T, i); if (m && (!best || m[1] > best.n)) best = { a: m[0], n: m[1], e }; }
      if (best && !out.some((o) => o.a <= best.a && o.a + o.n >= best.a + best.n)) out.push(best); }
    return out;
  }
