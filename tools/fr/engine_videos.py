# Videos (#videos, #video-…): the French library (videos.py), words and listening tasks on each video's page, informal French (slang.py),
# French punctuation for captions, song search. Run by practice.py. Captions themselves are read only by the Android app (phase 6).
import videos as _V, slang as _G
_js = lambda name, obj: "const " + name + " = " + dumps(obj) + ";"
def _table(name, obj):
    """a table of the engine written over several lines (it isn't JSON): replaced whole"""
    global s
    k = "  const " + name + " = "; assert s.count(k) == 1, name
    i = s.index(k); j = s.index(";\n", i) + 2
    s = s[:i] + "  " + _js(name, obj) + "\n" + s[j:]
_L = _V.library(); _C = {c[0] for c in _V.CATS}; assert {x[1] for x in _L} == _C == set(_V.TASKS)
_table("VCATS", _V.CATS)
_a, _b = "  const VID_KEEP = new Set([", "  const ytId = (s) =>"
if _a in s:
    _i = s.index(_a); _i = s.rindex("  // 18 Nov 2026: the library is rationed", 0, _i); s = s[:_i] + "  /* ==FR-VIDEOS== */\n" + s[s.index(_b, _i):]
_i = s.index("  /* ==FR-VIDEOS== */\n"); _j = s.index(_b, _i)
s = s[:_i] + """  /* ==FR-VIDEOS== */
  // tools/fr/videos.py: id, category, level, title, channel, seconds, note, words for the topic, lyrics number (songs; the others have French subtitles in the picture). Long ones play their first 4 minutes («Whole video» plays the rest)
  const VTASKS = """ + dumps(_V.TASKS) + """;
  """ + dumps(_L) + """.forEach(([yt, cat, lvl, t, ch, len, note, ws, lrc]) => { const v = { yt, cat, lvl, t, ch, len, note, ws, lrc, q: [], clip: len <= 330 ? null : [0, VCLIP] }; VID_ALL.push(v); VID_START.push(v); });
  const vWordsHTML = (v) => (!v.ws ? "" : '<details class="block vbefore"><summary><b>Before you watch:</b> ' + v.ws.length + ' words for this topic</summary><ul class="vcaught">' + v.ws.map((w) => "<li>" + sayBtn(w[0]) + '<span class="vw"><b lang="fr">' + esc(w[0]) + "</b><small>" + esc(w[1]) + "</small></span></li>").join("") + '</ul><p class="small muted">Useful words for the subject; not every one is said in the video.</p><button class="btn small" data-act="v-wdeck">' + IC("cards") + " Add to flashcards</button></details>");
  const vTasksHTML = (v) => { const T = VTASKS[v.cat]; if (!T || v.mine) return ""; const en = /^[AB]1|A2/.test(v.lvl || "");
    return '<section class="block"><div class="shead"><h2>While you watch</h2></div><ol class="vtasks">' + T.map((x) => '<li><span lang="fr">' + esc(x[0]) + "</span>" + (en ? '<small class="muted">' + esc(x[1]) + "</small>" : "") + '</li>').join("") + '</ol><p class="small muted">Open questions: there is no answer key. Say or write your answers below, and ask Profe to review them.</p></section>'; };
  document.addEventListener("click", (e) => { const t = e.target.closest && e.target.closest('[data-act="v-wdeck"], [data-act="v-whole"]'); if (!t) return; const v = vFind(VP.id); if (!v) return;
    if (t.dataset.act === "v-whole") { v.clip = null; videoPage(v.yt); return; }
    let D = SRD.decks.find((x) => x.name === "Videos"); if (!D) D = dkNew("Videos"); let n = 0; v.ws.forEach((w) => { if (dkAdd(D.id, w[0], w[1], "video:" + v.yt)) n++; });
    try { dkToast(n ? n + ' added to <b>Videos</b> · <a href="#repaso-' + D.id + '">Study ›</a>' : "Already in <b>Videos</b>"); } catch (x) {} });
""" + s[_j:]
if 'id="fr-videos-css"' not in s:
    s = s.replace("</head>", '<style id="fr-videos-css">.vbefore > summary { cursor: pointer; padding: 4px 0 } .vtasks { margin: 8px 0; padding-left: 1.3em; display: grid; gap: 8px } .vtasks small { display: block } .vsec > summary { flex-wrap: nowrap }</style>\n</head>', 1)
# the hub
sub('const vLenTxt = (v, d) => { const L = d && d.len; return L ? mmss(L) : v.clip ? "up to 4 min" : ""; };', 'const vLenTxt = (v, d) => { const L = v.len || (d && d.len); return L ? mmss(L) : ""; };')
sub('"Short clips of real French: conversations, interviews, news, weather, sport, music and podcasts. Watch, then practise."', '"A short list you can read along with: dialogues, interviews and stories with French subtitles in the picture, and songs with their lyrics in time. Watch, then practise."')
sub('"</button>", "Ver y practicar")', '"</button>", "Regarder et pratiquer")')
sub('["A1", "A2", "B1", "B2", "C1"].map((l) => chip("l", l, l))', '["A1", "A2", "B1", "B2", "C1", "C2"].filter((l) => VID_START.some((v) => v.lvl === l)).map((l) => chip("l", l, l))')
sub("Clips play from YouTube inside the app, 4 minutes at most; any video that can\\'t play in the app is taken off the list. Levels are estimates. Captions come from YouTube.", "Videos play from YouTube inside the app; long ones play their first 4 minutes, with a button for the whole video. Any video that can\\'t play in the app is taken off the list, and some are not available in every country. Levels are estimates.")
rx(r'card\(\{ ic: "video", c: "#d93a62", wide: true, t: "Videos", href: "#videos", sub: .*?\}\) \+', 'card({ ic: "video", c: "#d93a62", wide: true, t: "Videos", href: "#videos", sub: VID_START.length + " French videos with subtitles or lyrics" + (watched ? " · " + watched + " watched" : ""), extra: thumbs, go: "Watch" }) +', 'sub: VID_START.length + " French videos with subtitles')
# the page of one video
sub("""(v.clip ? '<span class="muted">Clip: ' + mmss(v.clip[0]) + "–" + mmss(v.clip[1]) + "</span> " : "")""", """(v.clip ? '<span class="muted">Clip: ' + mmss(v.clip[0]) + "–" + mmss(Math.min(v.clip[1], v.len || 1e9)) + '</span> <button class="btn small" data-act="v-whole">Whole video' + (v.len ? " (" + mmss(v.len) + ")" : "") + "</button> " : "")""")
sub(""""</button></p>" + "</div>" +\n      '<div class="vframe">""", """"</button></p>" + "</div>" + vWordsHTML(v) +\n      '<div class="vframe">""")
sub("""      vcHTML() +\n      '<section class="block"><div class="shead"><h2>Words you caught""", """      vcHTML() + vTasksHTML(v) +\n      '<section class="block"><div class="shead"><h2>Words you caught""")
sub("In French, say what happened: ¿Quién aparece? ¿Dónde están? ¿Qué pasa? ¿Cómo termina? (3–6 sentences)", "In French, say what it was about: Qui voit-on ? Où sont-ils ? Que se passe-t-il ? Comment ça finit ? (3–6 sentences)")
sub('placeholder="En el vídeo…"', 'placeholder="Dans la vidéo, …"')
sub('cc_lang_pref: "es", hl: "es"', 'cc_lang_pref: "fr", hl: "fr"')
sub("no connectors yet (try y, pero, porque, después)", "no connectors yet (try et, mais, parce que, ensuite)")
sub('    try { const hit = W.find((x) => x[0].toLowerCase() === w); if (hit) return String(hit[2]).split(";")[0]; } catch (e) {}\n    return "";', '    try { const hit = W.find((x) => x[0].toLowerCase() === w); if (hit) return String(hit[2]).split(";")[0]; } catch (e) {}\n    try { if (!/\\s/.test(w)) return cueOne(cueGloss(w)) || ""; } catch (e) {}\n    return "";')
sub("Here, YouTube's French subtitles are shown on the video. Songs get their lyrics in this window everywhere; for other videos the caption window needs the Route DELF app for Android.", "YouTube's own French subtitles are shown on the video when it has them (CC button). Songs also get their lyrics in this window, word by word.")
sub("Nothing yet. While you watch, tap a word in the captions and choose <b>Catch it</b>.", "Nothing yet. Heard a word you want to keep? Tap <b>Type a word you heard</b>. In songs, you can also tap a word in the lyrics.")
sub(""" Add all to flashcards</button></div><ul class="vcaught" id="vcaught">' + vCaughtHTML(d) + "</ul></section>" +""", """ Add all to flashcards</button></div><ul class="vcaught" id="vcaught">' + vCaughtHTML(d) + '</ul><button class="btn small" data-act="v-catch" style="margin-top:8px">' + IC("pen") + " Type a word you heard</button></section>" +""")
# informal French
_table("VDIM", _G.WHOLE); _table("VSHORT", _G.SHORT); _table("VSLANG", _G.SLANG); _table("VPHRASE", _G.PHRASE); _table("VJARGON", _G.JARGON)
rx(r'  Object\.assign\(VSLANG, \{.*?\n  Object\.assign\(VSHORT, \{.*?\}\);\n', '  /* Route DELF: these words are in tools/fr/slang.py */\n', "these words are in tools/fr/slang.py")
sub('if ((x === "tío" || x === "tía") && VFAM.has(prev)) return null; ', "")
rx(r'    let m;\n    if \(\(m = /\^\(\.\{2,\}\)ao.*?\n    return null;\n', r'''    // l'appart, d'fric; then the dropped e of quick speech: j'sais, d'la, l'monde
    const m = /^([jdlmtscn]|qu)'(.+)$/.exec(x); if (!m) return null;
    if (VSHORT[m[2]] || VSLANG[m[2]]) return vInformal(m[2], prev);
    if (m[1].length === 1 && /^[bcdfgjklmnpqrstvwxz]/.test(m[2]) && (tg(m[2]) || lexIdx(m[2]) >= 0)) return { k: "short", base: m[1] + "e " + m[2] };
    return null;
''', "// l'appart, d'fric")
sub('return inf.k === "short" ? (cueOne(cueGloss(inf.base.split(/[ (]/)[0])) || inf.base) + " (" + inf.base.split(" (")[0] + ")"', 'return inf.k === "short" ? ((inf.base.match(/ \\((.+)\\)$/) || [])[1] || cueOne(cueGloss(inf.base.split(" ").pop())) || inf.base).split(";")[0] + " (" + inf.base.split(" (")[0] + ")"')
sub('wordLines(inf && inf.k === "short" ? inf.base.split(/[ (/]/)[0] : word)', 'wordLines(inf && inf.k === "short" ? inf.base.split(" (")[0].split(" ").pop() : word)')
sub('aria-hidden="true">palabra</span> = informal word', 'aria-hidden="true">mot</span> = informal word')
sub('return rows.sort((a, b) => a[0].localeCompare(b[0], "es"));\n  }\n  function infHTML', 'return rows.sort((a, b) => a[0].localeCompare(b[0], "fr"));\n  }\n  function infHTML')
# captions without punctuation: French question words, openers and spacing
rx(r'  const VQW = new Set\(\[.*?\]\);\n  const VOPEN = new Set\(\["bueno".*?\]\);\n  function vcPunct\(ws\) \{.*?\n  \}\n', r'''  const VQW = new Set(["pourquoi", "comment", "combien", "où", "est-ce", "qu'est-ce", "quel", "quelle", "quels", "quelles"]);
  const VOPEN = new Set(["bon", "alors", "bonjour", "salut", "oui", "ouais", "non", "ben", "bah", "eh", "euh", "ah", "oh", "tiens", "dis", "écoute", "écoutez", "pardon", "voilà", "ok", "d'accord", "allez"]);
  function vcPunct(ws) { // one word in, one word out: the marks stick to their word with a narrow no-break space
    const out = ws.slice(), lw = out.map((w) => w.toLowerCase().replace(/’/g, "'")), n = out.length, SP = "\u202f";
    if (n > 2 && VOPEN.has(lw[0])) out[0] += ",";
    for (let i = 2; i < n; i++) if (/^(mais|car)$/.test(lw[i]) && !/[,;:]$/.test(out[i - 1])) out[i - 1] += ",";
    const qi = VQW.has(lw[0]) ? 0 : VOPEN.has(lw[0]) && VQW.has(lw[1]) ? 1 : -1, inv = lw.some((w) => /-(je|tu|il|elle|on|nous|vous|ils|elles)$/.test(w));
    const ex = qi >= 0 && /^quel/.test(lw[qi]) && !inv && n - qi <= 4 && !/^(est|sont|était|étaient|âge|heure|jour|temps|genre|type)$/.test(lw[qi + 1] || ""); // Quel dommage !
    const tag = n > 3 && qi < 0 && (lw[n - 1] === "hein" || lw[n - 1] === "non" || (lw[n - 1] === "pas" && /n'est-ce$/.test(lw[n - 2]))), at = lw[n - 1] === "pas" ? n - 3 : n - 2;
    if (tag) { out[at] = out[at].replace(/,?$/, ","); out[n - 1] += SP + "?"; }
    else if (ex) out[n - 1] += SP + "!";
    else if (qi >= 0 || (inv && n <= 14)) out[n - 1] += SP + "?";
    else out[n - 1] += ".";
    out[0] = out[0].replace(/^(\p{L})/u, (m) => m.toUpperCase());
    return out;
  }
  // words to tap: l'hiver = l' + hiver, j'habite = j' + habite; aujourd'hui, quelqu'un, p'tit, t'es and j'sais stay whole
  function vcTok(text) { const o = []; (String(text).match(/[\p{L}\p{M}'’]+|[^\p{L}\p{M}'’]+/gu) || []).forEach((t) => { const x = t.toLowerCase().replace(/’/g, "'"), m = !VSHORT[x] && /^((?:[jldmtscn]|qu|jusqu|lorsqu|puisqu)['’])([aeiouyhàâéèêëîïôûùœæ].*)$/iu.exec(t); if (m) o.push(m[1], m[2]); else o.push(t); }); return o; }
  // the expression bank counts words its own way (aujourd' + hui): from its count to ours
  const vcXi = (ws) => { const o = []; ws.forEach((w, i) => { for (let k = Math.max(1, frXT(w).length); k; k--) o.push(i); }); return o; };
  // «est-ce» is one word to YouTube and two on screen, «?» alone is none: the times follow what is on screen
  function vcTimes(c) { const o = []; (c.words || []).forEach((x, i) => { const k = vcTok(x.w).filter((y) => /\p{L}/u.test(y)).length, nx = c.words[i + 1], d = Math.min(1, ((nx ? nx.t : c.e) || x.t + 0.4) - x.t); for (let j = 0; j < k; j++) o.push({ t: x.t + (d * j) / k }); }); return o; }
''', "// one word in, one word out")
sub("if (c.words && c.words.length === spans.length) { wi = 0; for (let i = 0; i < c.words.length; i++) if (c.words[i].t <= t + 0.05) wi = i; }", "if (c.words && (c.wt = c.wt || vcTimes(c)).length === spans.length) { wi = 0; for (let i = 0; i < c.wt.length; i++) if (c.wt[i].t <= t + 0.05) wi = i; }")
sub('const VLITTLE = /^(el|la|los|las|lo|un|una|unos|unas|de|del|a|al|y|e|o|u|en|que|con|se|me|te|le|les|nos|os|mi|mis|tu|tus|su|sus|es|por|para|no|ni|si|ya|pues|eh|ah)$/;', "const VLITTLE = /^(le|la|les|l'|un|une|des|du|de|d'|à|au|aux|et|ou|en|y|que|qu'|se|s'|me|m'|te|t'|lui|leur|mon|ma|mes|ton|ta|tes|j'|je|tu|il|elle|on|nous|vous|ils|elles|son|sa|ses|ne|n'|pas|ni|si|est|par|pour|avec|dans|ce|c'|ça|euh|eh|ah|oh)$/;")
sub("const toks = text.match(/[\\p{L}\\p{M}'’]+|[^\\p{L}\\p{M}'’]+/gu) || [], lower", "const toks = vcTok(text), lower")
sub("const ws = c.text.match(/[\\p{L}'’]+/gu) || []; ws.forEach((w, i) => { const lw = w.toLowerCase().replace(/’/g, \"'\"); const name", "const ws = vcTok(c.text).filter((x) => /\\p{L}/u.test(x)); ws.forEach((w, i) => { const lw = w.toLowerCase().replace(/’/g, \"'\"); const name")
sub('const rest = lower.slice(i).filter((y) => /\\p{L}/u.test(y)).slice(0, 5).join(" "), m = xpFind(rest)[0];', 'const rw = lower.slice(i).filter((y) => /\\p{L}/u.test(y)).slice(0, 5), rest = rw.join(" "), xi = vcXi(rw), m0 = xpFind(rest)[0], m = m0 && { a: m0.a, e: m0.e, n: m0.a === 0 ? (xi[m0.n - 1] || 0) + 1 : 0 };')
sub("for (const m of xpFind(ws.join(\" \"))) { if (m.n < 2", "const xi = vcXi(ws); for (const m0 of xpFind(ws.join(\" \"))) { const m = { e: m0.e, a: xi[m0.a], n: xi[m0.a + m0.n - 1] - xi[m0.a] + 1 }; if (!(m.n >= 2)")
sub("function vcIsName(spans, i) {\n    const w = vcWord(spans[i]); if (!/^\\p{Lu}/u.test(w)) return false;", "function vcIsName(spans, i) {\n    const w = vcWord(spans[i]); if (!/^\\p{Lu}/u.test(w) || VDIM[w.toLowerCase()] || VLITTLE.test(w.toLowerCase().replace(/’/g, \"'\"))) return false;")
sub("try { if (XP) { const ws = spans.map(", "try { if (XP) { const ws = [...spans].map(")   # a NodeList has no map: expressions never reached the live bubble
sub("if (VSLANG[w] || VSHORT[w] || VJARGON[w] || vLex()[w]) return true;", "if (VSLANG[w] || VSHORT[w] || VJARGON[w] || VDIM[w] || vLex()[w]) return true;")
sub(".split(\" \").pop() : word); } catch (e) { return []; } })();", ".split(\" \").pop() : word); } catch (e) { return []; } })(); if (!lines.length && VDIM[word.toLowerCase()]) lines.push('<p><b lang=\"fr\">' + esc(word) + '</b> · ' + esc(VDIM[word.toLowerCase()]) + '</p>');")
# songs
sub("/\\b(official (music )?video|video oficial|videoclip|lyrics?|letra|ft\\.|feat\\.|vevo|music)\\b/i.test", "/\\b(official (music )?video|(video)?clip|lyrics?|paroles|ft\\.|feat\\.|vevo|music)\\b/i.test")
sub("[^\\)\\]]*(?:en vivo|live|official|oficial|video|videoclip|lyrics?|letra|audio|", "[^\\)\\]]*(?:en concert|live|official|officiel|video|vidéo|clip|lyrics?|paroles|audio|")
sub("\\b(?:official (?:music )?video|video oficial|videoclip oficial|lyric video|con letra|letra|lyrics)\\b", "\\b(?:official (?:music )?video|clip officiel|vidéo officielle|lyric video|avec paroles|paroles|lyrics)\\b")
sub("(?:ft\\.?|feat\\.?|featuring|con)\\s.*$/i", "(?:ft\\.?|feat\\.?|featuring)\\s.*$/i")
sub("\\b(?:music|official|oficial|tv|records|channel)\\b/gi, \"\").split(/,|&| y | x |", "\\b(?:music|official|officiel|tv|records|channel)\\b/gi, \"\").split(/,|&| et | x |")
sub('+ " letra"); if (!Array.isArray(rows))', '+ " paroles"); if (!Array.isArray(rows))')
sub('return ({ "es-PA": "PA", "es-MX": "MX", "es-CO": "CO", "es-ES": "ES" })[S.accent] || ""; };', 'return S.region === "latam" ? "CA" : "FR"; };')
sub('placeholder="te quiero más que a mi vida…"', 'placeholder="les mots que vous entendez…"')
sub('regLang() : "es-US"); r.continuous = true; r.interimResults = true; r.maxAlternatives = 1;', 'regLang() : "fr-FR"); r.continuous = true; r.interimResults = true; r.maxAlternatives = 1;')
sub("reaction|reacci[oó]n|tutorial|how to play|cifra|acordes|chords|", "reaction|r[ée]action|tutoriel|tutorial|how to play|accords|tablature|chords|")
sub("fan ?made|fanmade|amv|tiktok|1 hour|1 hora|loop", "fan ?made|fanmade|amv|tiktok|1 hour|1 heure|loop")
sub("/\\b(live|en vivo|en directo|concierto|concert|unplugged|ac[uú]stic[oa]? (en vivo|live)|desde )\\b/i", "/\\b(live|en public|en concert|concert|unplugged|acoustique)\\b/i")
sub("(official (music )?video|video oficial|videoclip|clip oficial|v[ií]deo oficial)", "(official (music )?video|clip officiel|vid[ée]oclip|vid[ée]o officielle|\\bclip\\b)")
sub("/(lyric|letra|lyrics)/.test(t)", "/(lyric|paroles)/.test(t)")
sub("/(official audio|audio oficial|\\baudio\\b|visualizer|visualizador)/", "/(official audio|audio officiel|\\baudio\\b|visualizer)/")

# subtitles: nothing on top of the ones in the picture, nor on top of the lyrics window
sub('cc_load_policy: 1, cc_lang_pref: "fr"', '...(v.mine || v.pv ? { cc_load_policy: 1 } : {}), cc_lang_pref: "fr"')
sub("""      vcState("app"); return; }\n    let hit = vcCache""", """      { const v0 = vFind(id); vcState(v0 && !v0.mine && !v0.pv && !v0.lrc ? "pic" : "app"); } return; }\n    let hit = vcCache""")
# lyrics: the library's songs use the version checked against that very video (videos.py, LYRICS); any other song, the version nearest in length
sub("const Q = vlQueries(id); if (!Q.length) return null; const v = vFind(id) || {};", """const Q = vlQueries(id); if (!Q.length) return null; const v = vFind(id) || {};
    if (v.lrc) try { const ac = new AbortController(), tm = setTimeout(() => ac.abort(), 7000), r = await fetch("https://lrclib.net/api/get/" + v.lrc, { signal: ac.signal }); clearTimeout(tm); const x = r.ok ? await r.json() : null, lines = x ? vlParse(x.syncedLyrics) : [];
      if (lines.length > 4) return { src: v.lrc, track: x.trackName, artist: x.artistName, dur: x.duration, lines, off: 0, guessed: false, at: Date.now() }; } catch (e) { pvl("checked lyrics not reached: " + e); }""")
sub("let x = vlGet(id); if (!x) await vlLen();", "let x = vlGet(id); { const v0 = vFind(id); if (x && v0 && v0.lrc && x.src !== v0.lrc) x = null; } /* saved before the lyrics were checked */ if (!x) await vlLen();")
# the word being sung: about 0.3 s a syllable from the start of its line, never spread over the music that follows
sub("tot = ws.reduce((a, b) => a + b.length + 1, 0), dur = Math.max(0.5, (e - c.s) * 0.85); let acc = 0;\n      const words = ws.map((w) => { const t = c.s + (dur * acc) / tot; acc += w.length + 1; return { t, w }; });",
    "tot = ws.reduce((a, b) => a + frSylN(b), 0), dur = Math.max(0.5, Math.min((e - c.s) * 0.92, Math.max(1.2, tot * 0.3))); let acc = 0;\n      const words = ws.map((w) => { const t = c.s + (dur * acc) / Math.max(1, tot); acc += frSylN(w); return { t, w }; });")
sub("  function vcSentences(cues, en, kind) {", """  // syllables of a French word, roughly: groups of vowels, without the silent e at the end\n  const frSylN = (w) => { const x = String(w).toLowerCase().replace(/[^a-zà-ÿœ]/g, ""); if (!x) return 0; const n = (x.replace(/([^aeiouy])(?:es?|ent)$/, "$1").match(/[aeiouyà-æè-öù-ÿœ]+/g) || []).length; return Math.max(1, n); };\n  function vcSentences(cues, en, kind) {""")
sub("syl = (x) => Math.max(1, (x.toLowerCase().match(/[aeiouáéíóúü]+/g) || []).length)", "syl = (x) => Math.max(1, frSylN(x))")
sub("""' <button class="lnk" data-act="v-report" hidden>Report a playback problem</button>';""", """(VCAP.kind === "lyrics" && (vlGet(VCAP.id) || {}).guessed ? '<span class="vlguess"> These lyrics are from a recording of another length, so they may be out of time. <button class="btn small" data-act="vl-tap">Tap when the singing starts</button></span>' : "") + ' <button class="lnk" data-act="v-report" hidden>Report a playback problem</button>';""")
sub("""error: "Couldn't load the captions" + (why""", """pic: "The French subtitles are in the picture, so they are always in time. Pause to read one again.", error: "Couldn't load the captions" + (why""")
# sung lines in brackets («(Où t'es ?)») are lyrics, not notes about the sound
sub("""'">' + esc(l.text) + "</text>"; }).join("") + "</transcript>";\n    vcGot(""", """'">' + esc(l.text.replace(/[()]/g, "").trim() || "♪") + "</text>"; }).join("") + "</transcript>";\n    vcGot(""")
