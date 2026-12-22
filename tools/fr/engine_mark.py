# Which words of an explanation are French (run by practice.py): they are read by the French voice, and long ones are in italics.
# The engine's version split words at à, è, ç… and used the letters of another language.
rx(r'  function markRun\(t\) \{.*?\n  \}\n', r'''  function markRun(t) {
    if (!/[a-zà-ÿœæ]/i.test(t)) return null; const L = raLex(), e = (x) => x.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
    // a whole paragraph in French: one run, no patchwork
    const ws = t.match(/[A-Za-zÀ-ÿŒœæ]+/g) || [], enw = ws.filter((x) => /^(the|of|is|are|and|to|in|it|with|you|that|this|for|not|when|a|an|your|as|or|but)$/i.test(x) && !/^a$/i.test(x)).length, frw = ws.filter((x) => /^(le|la|les|de|des|du|et|un|une|que|qui|en|dans|pour|est|vous|il|on|au|se|ne|pas|sur|par|je|elle|nous|ce|à)$/i.test(x)).length;
    if (ws.length > 7 && frw / ws.length > 0.2 && enw / ws.length < 0.04) return '<i class="es-w es-k" lang="fr">' + e(t) + "</i>";
    const toks = t.split(/([^A-Za-zÀ-ÿŒœæ'’-]+)/), bare = (x) => x.toLowerCase().replace(/’/g, "'").replace(/^['-]+|['-]+$/g, "");
    // 2 = French for certain, 1 = French if it stands next to French, 0 = English; «l'eau», «c'est» go by their second half
    const kind = toks.map((x, k) => { if (k % 2) return null; const w = bare(x); if (!w) return 0; const m = /^(?:[cdjlmnst]|qu|jusqu|lorsqu|puisqu|quelqu)'(.+)$/.exec(w), b = m ? m[1] : w; if (/^(it|he|she|that|what|there|let|who|i)'s$|n't$|'(re|ve|ll|d|m)$|^i'm$/.test(w)) return 0;
      if (m && !/^s$/.test(b)) return 2; if (/^(café|cafés|résumé|résumés|cliché|clichés|fiancé|fiancée|façade|québec|montréal|déjà)$/.test(b)) return 1; if (/[àâçèéêëîïôûùüœ]/.test(b) || b === "y") return b === "y" ? 1 : 2;
      const P = b.split("-"), fr = P.every((p) => L.es.has(p) || TG[p] || FR_FORM[p]), en = P.every((p) => L.en.has(p) || (L.common && L.common.has(p)) || (/s$/.test(p) && L.en.has(p.slice(0, -1)))); if (!fr || /^(none|fits?|use|uses|used|lots|train|trains|tickets?|sentences?|phrases?|styles?|exceptions?|articles?|cases?|times|notes?|types?|uses|regions?|accents?|dates?|minutes?|sound|sounds)$/.test(b)) return fr && en ? 1 : 0; if (b.length < 2 || /^(a|on|me|or|as|an|but|son|the|des|dire|par|sale|pain|chair|main|sort|tire|rare|police|qui|ton|mare|fin|if|in|at|to|he|do|so|no|we|us|am|is|pour|tout|sous|coin|four|car|comment|dent|chat|chose|pays|plus|date|site|laid|rue|slip|bras|bride|front|fond|court|bout|pays|lit|pire|seize|cent|six|main|nous)$/.test(b)) return en || /^(a|on|me|or|as|an|but|son|pain|chair|main|sort|tire|four|car|comment|chat|chose|pays|lit|pire|seize|cent|six|court|bout|front|fond|if)$/.test(b) ? 1 : 2; return en ? 1 : 2; });
    const isEs = kind.map((k) => k === 2), gap = (k) => /^\s*$/.test(toks[k]);
    for (let pass = 0; pass < 3; pass++) for (let k = 0; k < toks.length; k += 2) { if (kind[k] !== 1 || isEs[k]) continue; const l = k >= 2 && isEs[k - 2] && gap(k - 1), r = k + 2 < toks.length && isEs[k + 2] && gap(k + 1); if (/^(a|on|me|or|as|an|but|if)$/.test(bare(toks[k])) ? l && r : l || r) isEs[k] = true; }
    if (!isEs.some(Boolean)) return null; let html = "", open = false;
    for (let k = 0; k < toks.length; k++) { const x = toks[k]; if (k % 2 === 0) { if (isEs[k] && !open) { html += '<i class="es-w" lang="fr">'; open = true; } if (!isEs[k] && open && x) { html += "</i>"; open = false; } html += e(x); } else { if (open && !(isEs[k + 1] && gap(k))) { html += "</i>"; open = false; } html += e(x); } }
    return html + (open ? "</i>" : "");
  }
''', '// a whole paragraph in French: one run, no patchwork')
sub("function raQEn(t) { t = String(t).trim(); if (/[áéíóúñ¿¡ü]/i.test(t))", "function raQEn(t) { t = String(t).trim(); if (/[àâçèéêëîïôûùüœ]/i.test(t))")
rx(r'  const RA_ES_EXTRA = ".*?";\n', '  const RA_ES_EXTRA = "";\n', 'const RA_ES_EXTRA = "";')
sub('if (m && m[1].trim() && langOf(m[1]) === "es") { changed', 'if (m && m[1].trim() && markRun(m[1]) === \'<i class="es-w" lang="fr">\' + esc2(m[1]) + "</i>") { changed')
sub('return r; } return esc2(pc);', 'return r; } return esc2(pc); /* brackets: judged word by word like the rest */')
s = s.replace("<b>Accents (tildes):</b>", "<b>Accents:</b>").replace("about accents or tildes", "about accents")
