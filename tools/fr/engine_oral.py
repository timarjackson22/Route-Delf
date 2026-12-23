# Profe's DELF / DALF oral (run by practice.py): the tasks of <level>_oral.py and the French examiner (engine_oral_a.js, engine_oral_b.js)
import check_oral as _o
SPK = []
for _l in content.ORDER:
    if os.path.exists(os.path.join(HERE, _l + "_oral.py")):
        _p = _o.check(_l)
        if _p and os.environ.get("ORAL_DRAFT"):   # while a level is being written
            try: SPK += _o.tasks(_l)
            except Exception as e: print(_l, "oral skipped", e)
            continue
        if _p: stop(f"{_l}_oral.py: {len(_p)} problems, first: {_p[0]}")
        SPK += _o.tasks(_l)
_i = s.index("const VOICE = ") + 14; _V, _n = json.JSONDecoder().raw_decode(s[_i:]); _V["speaking"] = SPK; s = s[:_i] + dumps(_V) + s[_i + _n:]
def _block(a, b, f):
    """everything from line `a` up to line `b` (not included) becomes the file"""
    global s
    assert s.count(a) == 1 and s.count(b) == 1, (a[:50], s.count(a), b[:50], s.count(b))
    i, j = s.index(a), s.index(b); assert i < j; s = s[:i] + open(os.path.join(HERE, f), encoding="utf-8").read() + s[j:]
_block("  /* v349: DELF oral tasks (VOICE.speaking", "  // practice dropdown: vocab/conj start at once;", "engine_oral_a.js")
_b0 = "  // a question: a question mark (typed), a question word, est-ce que" if "  // a question: a question mark (typed), a question word, est-ce que" in s else "  const SP_Q = /"
_block(_b0, "  /* ---------- rendering ---------- */\n  function md(s)", "engine_oral_b.js")
sub('else if (act === "sp-ready") spGo("ready");', 'else if (act === "sp-full") startFull(t.dataset.v); else if (act === "sp-rec") spRecPlay(); else if (act === "sp-ready") spGo("ready");')
sub('else if (act === "pr-clear" && PR) { PR.text = "";', 'else if (act === "pr-clear" && PR && PR.kind === "sp" && PR.phase === "conv") { PR.ans[PR.qi] = ""; tRender(); if (typeof spMic === "function") spMic(); }\n    else if (act === "pr-clear" && PR) { PR.text = "";')
sub('"DELF oral", sps.length + " DELF speaking tasks"', 'frDx(lvl) + "oral", sps.length + " speaking tasks with an examiner"')
sub('const t = (R.sc && R.sc.t) || (R.sp && R.sp.t) || ""', 'const t = (R.sc && R.sc.t) || (R.sp && R.sp.topic) || ""')
# leaving the practice stops the recording and the clock
sub('PR = null; tCur = null; stopListening(); tRender(); }\n', 'PR = null; tCur = null; stopListening(); spRecStop(); spClock(false); tRender(); }\n')
# the short speaking exercise of «Check yourself»: only tasks that need no document
sub('(typeof VOICE !== "undefined" ? VOICE.speaking || [] : []).filter((x) => x.lvl === T.lvl)', '(typeof VOICE !== "undefined" ? VOICE.speaking || [] : []).filter((x) => x.lvl === T.lvl && !x.docs && !x.rec && (x.mode === "conv" || x.mode === "mono+conv"))')
sub("'<p class=\"sk-exam\">DELF ' + d.lvl.toUpperCase() + ' · Expresión oral", "'<p class=\"sk-exam\">' + frDx(d.lvl) + d.lvl.toUpperCase() + ' · Expresión oral") if "' · Expresión oral · micro task" in s else None
sub("' · Expresión oral · micro task</p><h2 class=\"drq\" lang=\"fr\">' + esc(d.task) + '</h2>", "' · Production orale · short task</p><h2 class=\"drq\" lang=\"fr\">' + esc(d.task) + '</h2><p lang=\"fr\">' + esc((d.prompt || [])[0] || \"\") + '</p>")
# the tip about tenses named the Spanish past; French has the passé composé («perf») there
sub('a2: ["pres", "pret", "near"], b1: ["pres", "pret", "impf", "fut", "perf"], b2: ["pret", "impf", "subj", "cond", "perf"]', 'a2: ["pres", "perf", "near"], b1: ["pres", "perf", "impf", "fut"], b2: ["perf", "impf", "subj", "cond"]')
CSS_O = '''.sp-notes { width: 100%; box-sizing: border-box; margin: 6px 0; padding: 9px 11px; border: 1px solid rgba(31,79,163,.3); border-radius: 10px; font: inherit; background: rgba(255,255,255,.8); color: inherit } .sp-lam .sp-cardl li.on { background: #1F4FA3; color: #fff; font-weight: 700 } .sp-reply { margin: 8px 0; padding: 9px 11px; border-radius: 10px; background: #E4EAF6; color: #1b2a4a } .sp-qa { padding: 6px 0; border-top: 1px solid rgba(0,0,0,.08) } .sp-qa p { margin: 3px 0 } .sp-part { margin: 10px 0; padding: 10px 12px; border-radius: 12px; background: rgba(255,255,255,.96) } .sp-part summary { cursor: pointer } .sp-fullb p { margin: 0 0 8px } .sp-rec { align-items: center; margin-top: 10px } .sp-pts .mk-pt { white-space: normal } .prhome .prcat .muted { text-transform: none; letter-spacing: 0; font-weight: 400 } #tutor .sp-clock { display: inline-block; padding: 3px 11px; border-radius: 999px; background: rgba(255,255,255,.9) }
'''
_h = "/* v349: DELF oral tasks in Profe */\n"; _i = s.index(_h) + len(_h); _j = s.index("\n", _i) + 1 if s[_i:].startswith(".sp-notes {") else _i; s = s[:_i] + CSS_O + s[_j:]
