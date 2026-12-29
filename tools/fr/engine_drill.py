# Profe's verb and translation drills in French, in the chat and in a call (run by practice.py; the code is engine_drill.js)
part = open(os.path.join(HERE, "engine_drill.js"), encoding="utf-8").read()
_a = "  /* ---------- Profe's verb and translation drills in French"; _z = "  /* ==/FR-DRILL== */\n"
if _a in s: _i = s.index(_a); s = s[:_i] + s[s.index(_z, _i) + len(_z):]
_at = "  function ssOffer(text) {\n"
if s.count(_at) != 1: stop("engine_drill: ssOffer")
s = s.replace(_at, part + _z + _at)
sub("window.__drillOn = () => !!(tCur &&", "window.__drillOn = () => (window.__frd && window.__frd.on()) || !!(tCur &&")
sub("window.__drillAsk = () => { try { if (tCur", "window.__drillAsk = () => { try { if (window.__frd && window.__frd.on()) return window.__frd.ask(); if (tCur")
# chat: after the conduct policy and the test lock, before everything else
sub('    /* v430: «practicar / conjugar', '    if (tCur && !window.__vcOn) { const r = window.__frd.turn(lastU, null, lastVoice || voiceMode); if (r && r.md) { AI_TURN = { k: "drreq" }; return { reply: r.md }; } }\n    /* v430: «practicar / conjugar')
sub("        const back = T && !T.done && T.side === 1 ?", '        const fb = window.__frd.back(); if (fb) { text = text.replace(/\\s*$/, "") + fb; onText(text); }\n        const back = T && !T.done && T.side === 1 ?')
sub("const back = (() => { try { const T = tCur && tCur.trd;", "const back = (() => { try { const fb = window.__frd.back(); if (fb) return fb; const T = tCur && tCur.trd;")
sub("      { const D = tCur && tCur.drill; if (D && !D.done) { try { const R = CONJ", '      try { if (window.__frd.on()) window.__frd.words().forEach((w) => out.size < 90 && out.add(w)); } catch (e) {}\n      { const D = tCur && tCur.drill; if (D && !D.done) { try { const R = CONJ')
sub("window.__freshAfterCall = () => { try { if (tCur)", "window.__freshAfterCall = () => { try { window.__frd.stop(); if (tCur)")
# call: once the name, the corrections and the goodbye are dealt with
sub('    if (cmd === "stop" && !(window.__drillOn && window.__drillOn())) {', '''    if (cmd !== "end") { try { if (window.__frd.req(t) || window.__frd.on()) await loadIndex(); } catch (e) {} if (!VC.on || g !== VC.gen) return; let L0 = window.__sttLast; const r = window.__frd.turn(t, cmd, !(L0 && L0.typed && Date.now() - (L0.t || 0) < 8000)); if (r && r.wait) { VC.patient = Date.now() + 30000; vcListen(); return; }
      if (r) { VC.lad = null; VC.goal = null; VC.lastPro = r.plain; vcSay(r.say, () => vcListen()); return; } }
    if (cmd === "stop" && !(window.__drillOn && window.__drillOn())) {''')
