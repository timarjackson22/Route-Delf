  /* ==FR-TEXTS== (tools/fr/engine_texts.js) the learner's own texts in French: word look-up, sentences, page furniture, expressions, questions */
  const frApo = (t) => String(t || "").toLowerCase().replace(/[’ʼ`´]/g, "'");
  // every dictionary entry a written form can belong to, most used first (suis → être, suivre; été → summer, être)
  function frLexAll(word) {
    if (!LEX) return [];
    const w = frApo(word).replace(/'$/, ""), out = [], add = (k) => { if (k != null && k >= 0 && !out.includes(k)) out.push(k); }, at = (y) => { add(LEX.LEM.get(y)); add(LEX.F.get(y)); (LEX.X.get(y) || []).forEach(add); };
    at(w); if (out.length) return out;
    const c = []; // spellings and endings the list doesn't write out
    if (/oe/.test(w)) c.push(w.replace(/oe/g, "œ")); if (/[sx]$/.test(w)) c.push(w.slice(0, -1)); if (/aux$/.test(w)) c.push(w.slice(0, -3) + "al"); if (/e$/.test(w)) c.push(w.slice(0, -1)); if (/es$/.test(w)) c.push(w.slice(0, -2));
    for (const y of c) { if (y.length > 1) at(y); if (out.length) return out; }
    return out;
  }
  function lexIdx(w) { if (!LEX) return -1; const k = LEX.F.get(frApo(w)); if (k != null) return k; const a = frLexAll(w); return a.length ? a[0] : -1; }
  // a word written without its accents (ETAT, evenement): only to show a meaning, never to accept a spelling
  function frNoAcc(word) {
    const strip0 = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/œ/g, "oe").replace(/æ/g, "ae");
    if (!LEX.N) { LEX.N = new Map(); LEX.LEM.forEach((k, w) => { const y = strip0(w); if (y !== w && !LEX.N.has(y)) LEX.N.set(y, k); }); LEX.F.forEach((k, w) => { const y = strip0(w); if (y !== w && !LEX.N.has(y)) LEX.N.set(y, k); }); }
    const k = LEX.N.get(strip0(frApo(word))); return k == null ? [] : [k];
  }
  const FR_G = { m: "masculine", f: "feminine", mf: "masculine or feminine", fm: "masculine or feminine" };
  function lexOne(k) {
    const e = LEX.L[k], row = (p, g) => ' <span class="tag">' + esc(p) + (p === "noun" && FR_G[e[5]] ? ", " + FR_G[e[5]] : "") + "</span> · " + esc(g);
    return "<p><b>" + esc(e[0]) + "</b>" + row(e[1], e[2]) + (k >= LEX.nf ? ' <span class="pill new">less common</span>' : "") + "</p>" + (e[4] || []).map((x) => "<p><b>" + esc(e[0]) + "</b>" + row(x[0], x[1]) + "</p>").join("");
  }
  function lexLine(word) { if (!LEX) return null; let a = frLexAll(word); if (!a.length && String(word).length > 2) a = frNoAcc(word); return a.length ? a.slice(0, 3).map(lexOne).join("") : null; }
  // the lessons' meaning comes first; in the learner's own text the other meanings follow, because their text may use one the lessons didn't teach
  function frMore(w, tg) {
    if (!tg || !LEX || !CUR || CUR.cat !== "mine") return "";
    const said = new Set(String(tg[2]).toLowerCase().replace(/\([^)]*\)/g, "").split(/[;,]/).map((x) => x.trim())), l = frLexAll(w).slice(0, 3).filter((k) => { const e = LEX.L[k]; return e[2].toLowerCase().replace(/\([^)]*\)/g, "").split(/[;,]/).some((x) => x.trim() && !said.has(x.trim())) || (e[4] || []).length; });
    return l.length ? '<details class="small frmore"><summary>More meanings</summary>' + l.map(lexOne).join("") + "</details>" : "";
  }

  /* ---------- sentences ---------- */
  const FR_ABBR = /(?:^|[\s(«"'])(?:M|MM|Mme|Mmes|Mlle|Mlles|Dr|Drs|Pr|Me|Mgr|St|Ste|etc|env|ex|p|pp|chap|art|vol|n|no|nos|t|tél|av|apr|J|J\.-C|boul|bd|fig|éd|cf|c\.-à-d|hab|min|max|janv|févr|avr|juill|sept|oct|nov|déc|[A-ZÀ-ÖØ-Þ])\.$/;
  function splitSents(t) {
    t = String(t).replace(/\s+/g, " ").trim(); if (!t) return [];
    const parts = t.split(/(?<=[.!?…](?:\s?[»”"])?)\s+(?=(?:[«“"(]\s?|[—–-]\s?)?[A-ZÀ-ÖØ-ÞŒ0-9])/), out = [];
    // «etc.» can end a sentence; the others are followed by a name or a number
    parts.forEach((p) => { const q = out[out.length - 1]; if (q && FR_ABBR.test(q) && !(/etc\.$/.test(q) && /^[A-ZÀ-ÖØ-ÞŒ]/.test(p))) out[out.length - 1] += " " + p; else out.push(p); });
    return out.flatMap((x) => (x.length > 380 ? x.split(/(?<=[;:])\s+(?!»)/) : [x])).map((x) => x.trim()).filter((x) => /\p{L}/u.test(x));
  }

  /* ---------- page furniture: what French sites put around an article ---------- */
  // whole phrases that are never part of a text
  const FR_JUNK = /^(lire aussi|à lire aussi|à lire également|lire également|lire la suite|voir aussi|à voir aussi|sur le même sujet|sur le même thème|dans la même rubrique|pour aller plus loin|articles? (?:similaires?|liés?|associés?)|contenus? (?:sponsorisés?|partenaires?)|abonnez[- ]vous|je m['’]abonne|s['’]abonner|déjà abonné|inscrivez[- ]vous|recevez (?:chaque|tous|toute|notre|nos|gratuitement)|suivez[- ]nous|partagez (?:cet|cette|sur)|partager (?:cet|cette|sur|l['’]article)|rejoignez[- ]nous|se connecter|connectez[- ]vous|mot de passe oublié|tous droits réservés|mentions légales|politique de (?:confidentialité|cookies)|conditions générales|gérer (?:mes|les|vos) cookies|nous utilisons des cookies|accepter (?:et|les|tous?)|tout (?:accepter|refuser)|continuer sans accepter|crédits? photos?|photo (?:d['’]illustration|:)|photos? ?:|illustration ?:|image ?:|légende ?:|source ?:|sources ?:|vidéo ?:|en images|écouter (?:cet|l['’]) ?article|temps de lecture|lecture ?:? ?\d+|publié (?:le|il y a|hier|aujourd)|mis à jour|modifié le|dernière mise à jour|(?:la )?rédaction (?:de|avec|du)|par la rédaction|laisser un commentaire|ajouter un commentaire|voir (?:tous )?les commentaires|\d+ commentaires?|cliquez ici|téléchargez? (?:notre|l['’]) ?application|les plus (?:lus|vus|partagés)|le plus lu|article réservé aux abonnés|réservé aux abonnés|offre d['’]abonnement|©|copyright|afp|reuters|getty)(?![\p{L}])/iu;
  // single words that are a label when they stand alone («Partager»), a sentence when they don't («Partager un repas, c'est…»)
  const FR_LABEL = /^(partager|publicité|annonce|newsletter|whatsapp|telegram|facebook|twitter|instagram|tiktok|youtube|linkedin|pinterest|messenger|e-?mail|courriel|copier le lien|imprimer|enregistrer|écouter|commentaires?|réagir|cookies?|accepter|refuser|fermer|menu|rechercher|recherche|accueil|connexion|inscription|s['’]inscrire|abonnement|mon compte|suivant|précédent|suite|retour|en direct|dernière minute|à la une|tendances|étiquettes?|tags?|mots-clés|thèmes?|rubriques?|sommaire|voir plus|afficher plus|charger plus|en savoir plus|plus d['’]infos)(?![\p{L}])/iu;
  function junkBlock(b) {
    const t = String(b).trim(), w = toks(t).length, sentence = /[.!?…»"”]$/.test(t);
    if (FR_JUNK.test(t) && w < 25 && !(sentence && w > 9 && !/cookies|abonn|réservé|droits|newsletter/i.test(t))) return true;
    if (FR_LABEL.test(t) && w < 7 && !sentence) return true;
    if (/^il y a\s+(\d+|une?|quelques)\s+(secondes?|minutes?|heures?|jours?|semaines?|mois|ans?)$/i.test(t)) return true;
    if (/^(\d{1,2}[\/.-]\d{1,2}[\/.-]\d{2,4}|(?:le )?(?:(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche),? )?(?:le )?\d{1,2}(?:er)? (?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)(?: \d{4})?)(?:\s*(?:[àa|·,–-]|$))/i.test(t) && w < 12 && !sentence) return true; // the date line of an article, not «Le 3 mai, nous partons.»
    if (/^(par|by|texte de|propos recueillis par)\s+\p{Lu}[\p{L}.'’-]+(\s+\p{Lu}[\p{L}.'’-]+){0,3}\s*([|·,–-]|$)/iu.test(t) && /^(par|by|texte de|propos recueillis par)\s+\p{Lu}/u.test(t.charAt(0).toLowerCase() + t.slice(1)) && w < 12 && !sentence) return true;
    if ((t.match(/[|·•›]/g) || []).length >= 3 && w < 30) return true; // menus and breadcrumbs
    if (/https?:\/\/|www\.|@\w/.test(t) && w < 15 && !sentence) return true;
    if (w > 1 && w < 7 && !/[.!?:…,]$/.test(t) && /\p{Lu}{3}/u.test(t) && t === t.toUpperCase()) return true; // SHOUTED LABELS
    return false;
  }
  // «Le MondeIl y a 37 minutesLes…»: pieces of a page that lost the space between them; names written with a capital inside stay whole
  function glueSplit(b) { return String(b).split(/(?<=\p{Ll}{3}|\p{Ll}[.!?])(?=\p{Lu}\p{Ll})/u).reduce((a, x) => { const p = a[a.length - 1] || ""; if (/(?:Whats|Play|Face|Master|Snap|Super|Power|Micro|Doct|Bla|Black|Air|Le|Mac)$/.test(p) && /^(?:App|Station|Time|Card|Chat|Point|Soft|Lib|Car|Bla|Berry|Bnb|Book)/.test(x)) a[a.length - 1] = p + x; else a.push(x); return a; }, []).map((x) => x.trim()).filter(Boolean); }
  function cleanBlocks(blocks) {
    const seen = new Set();
    return blocks.flatMap((b) => glueSplit(b)).map((b) => b.replace(/\u00ad/g, "").replace(/[ \t\u00a0\u202f]+/g, " ").trim()).filter((b) => { const n = toks(b).length; if (!n || junkBlock(b)) return false; if (n < 8) return true; /* «Oui.» and a refrain can come twice */ const k = b.toLowerCase(); if (seen.has(k)) return false; seen.add(k); return true; });
  }
  // little words that French has and Spanish, Italian, Portuguese and English don't
  function frLooks(words) { const n = words.filter((w) => /^(les|des|du|et|est|une|dans|pour|pas|ne|il|elle|je|vous|nous|au|aux|sur|avec|qui|que|d|l|qu|c|j|ce|cette|ces|mais|ou|où|sont|leur|plus|être|avoir|à)$/i.test(w)).length; return n / Math.max(1, words.length); }

  // level: fitted on 221 graded texts of this app (tools/FRENCH_PORT.md): length of the sentences, then rare words; 8 in 10 land within one level
  function estimateLevel(sents) {
    const words = sents.flatMap(toks); if (!words.length) return "b1"; let n = 0, rare = 0;
    if (LEX) words.forEach((t) => { const lw = t.toLowerCase(); if (/^\p{Lu}/u.test(t) && !LEX.F.has(lw)) return; n++; const k = lexIdx(lw); if (k < 0 || k >= 3000) rare++; });
    const v = 3.53 * Math.log(Math.min(words.length / sents.length, 20)) + 3.9 * (n ? rare / n : 0.07) - 6.52;
    return ["a1", "a2", "b1", "b2", "c1", "c2"][Math.min(5, Math.max(0, Math.round(v)))];
  }

  /* ---------- glossary and quiz ---------- */
  const FR_KN = {}; // the words the lessons of the levels below have taught: not «harder words»
  function frTaught(lv) { if (!FR_KN[lv]) { const o = (FR_KN[lv] = new Set()); for (const l of ["a1", "a2", "b1", "b2", "c1", "c2"]) { if (l === lv) break; (VOCAB[l] || []).forEach((t) => t.w.forEach((w) => { const q = toks(w[0]); if (q.length < 4) q.forEach((y) => { if (y.length > 2) frLexAll(y).slice(0, 2).forEach((k) => o.add(k)); }); })); } } return FR_KN[lv]; }
  const FR_VULG = /\b(fuck|shit|cunt|whore|slut|bitch|asshole|bastard|dick|prick|cock|piss|crap|arse|ass|tits?|boobs?|penis|vagina|nigger|faggot|fag|dyke|slur|vulgar|offensive|sexual|sex|semen|sperm|orgasm|masturbat\w*|erection)\b/i;
  const frFirst = (g) => String(g || "").replace(/\s*\([^)]*\)/g, "").split(/[;,]/)[0].replace(/\s+/g, " ").trim();
  function makeGlossary(x) {
    if (!LEX) return [];
    const cnt = new Map(), first = new Map(), from = BANDS[x.lvl] || 1800, done = frTaught(x.lvl);
    x.paras.forEach((p) => p.s.forEach((s) => toks(s[0]).forEach((t, i) => {
      const lw = t.toLowerCase(); if (lw.length < 3) return;
      if (/^\p{Lu}/u.test(t) && (i > 0 || !LEX.F.has(lw))) return; // names
      const k = lexIdx(lw); if (k < from || done.has(k) || LEX.L[k][1] === "name" || FR_VULG.test(LEX.L[k][2])) return;
      cnt.set(k, (cnt.get(k) || 0) + 1); if (!first.has(k)) first.set(k, t);
    })));
    // a noun is learned with its article: un enjeu, une démarche
    const art = (e) => (e[1] === "noun" && /^(m|f)$/.test(e[5] || "") && !(/s$/.test(e[0]) && !e[3] && /s\b/.test(frFirst(e[2]))) ? (e[5] === "f" ? "une " : "un ") + e[0] : e[0]);
    return [...cnt.entries()].sort((a, b) => b[1] - a[1] || a[0] - b[0]).slice(0, 16).map(([k]) => { const e = LEX.L[k]; return [art(e), e[2].split(";").slice(0, 2).join(";").trim(), first.get(k)]; });
  }
  function vocabQuiz(x) {
    if (!LEX || !x.gl.length) return [];
    const sents = x.paras.flatMap((p) => p.s.map((s) => s[0])), q = [];
    // only words with one clear meaning: the question asks what the word means here
    const sure = (g) => { const a = frLexAll(g[2]), e = a.length === 1 && LEX.L[a[0]]; return !!e && !(e[4] || []).length && e[2].split(";").length < 3; };
    for (const g of x.gl.filter(sure)) {
      if (q.length >= 5) break;
      const form = g[2], at = new RegExp("(^|[^\\p{L}])" + form + "([^\\p{L}]|$)", "u"), s = sents.find((y) => at.test(y)); if (!s) continue;
      const right = frFirst(g[1]), pos = LEX.L[frLexAll(form)[0]][1], ds = []; if (!right || right.toLowerCase() === form.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")) continue; // terminal = terminal: nothing to ask
      for (let n = 0; ds.length < 2 && n < 400; n++) { const e = LEX.L[600 + Math.floor(Math.random() * 5000)]; if (!e || e[1] !== pos || (e[4] || []).length || FR_VULG.test(e[2])) continue; const d = frFirst(e[2]); if (d && d.length < 32 && d.toLowerCase() !== right.toLowerCase() && !ds.includes(d) && !g[1].includes(d)) ds.push(d); }
      if (ds.length < 2) continue;
      const i = s.indexOf(form), short = s.length > 170 ? "…" + s.slice(Math.max(0, i - 70), i + form.length + 70) + "…" : s;
      q.push(shuffleQ("« " + short.replace(/^«\s*|\s*»$/g, "") + " » — Que veut dire « " + form + " » ici ?", [right, ds[0], ds[1]], 0));
    }
    return q;
  }
  // questions written by the AI: a question line, A) B) C), «Réponse : B»
  function parseQs(t) {
    const out = []; let q = "", o = [];
    String(t).replace(/\r|\*\*/g, "").split("\n").forEach((l) => {
      l = l.trim(); let m;
      if ((m = l.match(/^\(?([ABC])[).:]\s*(.+)$/))) o["ABC".indexOf(m[1])] = m[2].trim();
      else if ((m = l.match(/^(?:bonne |la bonne )?(?:réponse|correcte?|answer)(?: correcte| exacte)?\s*[:\-]?\s*\(?([ABC])\b/i))) { if (q && o.filter(Boolean).length === 3) out.push(shuffleQ(q, o, "ABC".indexOf(m[1].toUpperCase()))); q = ""; o = []; }
      else if (/\?\s*$/.test(l)) { q = l.replace(/^(?:Question|Q(?=\s*\d))?\s*\d*\s*[.):]*\s*/i, "").replace(/\s*\?$/, " ?"); o = []; }
    });
    return out.slice(0, 6);
  }
