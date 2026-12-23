# Profe's face always goes with the voice you hear: a woman's voice shows a woman, a man's voice shows a man.
# 1. who each French voice is; 2. the voice is chosen first and the face follows it; 3. the check before and during a call; 4. settings.
# The learner's own choice of picture (TS.pav) is kept: when the phone gets a voice that suits it, that face comes back.

# ---------- 1. French voices: man or woman (Readium speech 0.11, voice lists, BSD-3-Clause, github.com/readium/speech; the engine's list was Spanish only)
FR_VOICES = {
  "f": ["Microsoft VivienneMultilingual Online (Natural) - French (France)", "Microsoft Denise Online (Natural) - French (France)", "Microsoft Eloise Online (Natural) - French (France)",
        "Microsoft Charline Online (Natural) - French (Belgium)", "Microsoft Ariane Online (Natural) - French (Switzerland)", "Microsoft Sylvie Online (Natural) - French (Canada)",
        "Microsoft Julie - French (France)", "Microsoft Hortense - French (France)", "Microsoft Hortence - French (France)", "Microsoft Caroline - French (Canada)",
        "Google français", "Google français 1 (Natural)", "Google français 2 (Natural)", "Google français 4 (Natural)", "Chrome OS français 1", "Chrome OS français 2", "Chrome OS français 4",
        "Audrey", "Aurélie", "Marie", "Aude", "Chantal", "Amélie", "Flo", "Grandma", "Sandy", "Shelley"],
  "m": ["Microsoft RemyMultilingual Online (Natural) - French (France)", "Microsoft Henri Online (Natural) - French (France)", "Microsoft Gerard Online (Natural) - French (Belgium)",
        "Microsoft Fabrice Online (Natural) - French (Switzerland)", "Microsoft Antoine Online (Natural) - French (Canada)", "Microsoft Jean Online (Natural) - French (Canada)",
        "Microsoft Thierry Online (Natural) - French (Canada)", "Microsoft Paul - French (France)", "Microsoft Claude - French (Canada)", "Microsoft Claude - French (Switzerland)",
        "Google français 3 (Natural)", "Google français 5 (Natural)", "Chrome OS français 3", "Chrome OS français 5", "Thomas", "Nicolas", "Jacques", "Eddy", "Grandpa", "Reed", "Rocko"]}
FR_CODES = {"fr-fr-x-frc": "f", "fr-fr-x-fra": "f", "fr-fr-x-vlf": "f", "fr-fr-x-frd": "m", "fr-fr-x-frb": "m", "fr-ca-x-caa": "f", "fr-ca-x-cac": "f", "fr-ca-x-cab": "m", "fr-ca-x-cad": "m"}
_k = "const VX_G = "; _i = s.index(_k) + len(_k)
_g, _n = json.JSONDecoder().raw_decode(s[_i:])
for _x, _l in FR_VOICES.items():
    for _v in _l: _g["n"][_v] = _x
_g["c"].update(FR_CODES)
s = s[:_i] + dumps(_g) + s[_i + _n:]

sub('  function vGender(v) { if (!v) return null; const n = String(v.name || ""); if (VX_G.n[n])',
    '  function vGender(v) { if (!v) return null; const n = String(v.name || "").normalize("NFC"); try { if (TS.vxg && TS.vxg[n]) return TS.vxg[n]; } catch (e) {} /* the learner has said who it is */ if (VX_G.n[n])')
# Chrome on Android gives a voice only the name of its language («français France»): the voice Google and Samsung install by default is a woman's.
sub('return VX_G.n[k];\n    return null; }\n', r'''return VX_G.n[k];
    if (/-language$/i.test(n)) return "f"; { const e = /(?:\+|\b)(fe)?male\d*\b|\+([fm])\d+/i.exec(n); if (e) return e[2] ? e[2].toLowerCase() : e[1] ? "f" : "m"; } if (/espeak/i.test(n)) return "m";
    return vGuessed(v) ? "f" : null; }
  // a voice the phone doesn't name: taken for a woman's until the learner says otherwise
  const vGuessed = (v) => { try { const n = String(v && v.name || ""); return !!n && !window.AndroidTTS && /Android/i.test(navigator.userAgent) && !(TS.vxg && TS.vxg[n]) && !/-x-[a-z]{3}|SMT[fm]\d|male/i.test(n) && !VX_G.n[n]; } catch (e) { return false; } };
''')

# ---------- 2. the voice first, then the face
rx(r'  function pvGender\(\) \{.*?\n  const vxG = [^\n]*\n', r'''  // the face the learner picked (no picture = Luis, «el Profe»), and the one of the other gender that takes its place when the voice asks for it
  const PV_PAIR = { "p:luis": "p:ana", "p:ana": "p:luis", "p:diego": "p:carmen", "p:carmen": "p:diego", "p:mateo": "p:sofia", "p:sofia": "p:mateo" };
  let VXSAY = null, VXW = null, PVLAST = null; // VXSAY: the French voice really heard in this call; VXW: the gender every voice is chosen for
  const pvChosen = () => { try { const k = pvMine(); return PV_PORTRAITS[k] ? k : "p:luis"; } catch (e) { return "p:luis"; } };
  const pvWant = () => { try { return PV_PORTRAITS[pvChosen()].g; } catch (e) { return "m"; } };
  const pvVoice = () => VXSAY || (V2 && V2[0]) || (VXPIN && VXPIN.es ? { name: VXPIN.es, lang: VXPIN.esLang } : null); // the last voice, while the phone's list is still loading
  function pvFaceKey() { const k = pvChosen(); try { const g = vGender(pvVoice()); return g && g !== PV_PORTRAITS[k].g ? PV_PAIR[k] : k; } catch (e) { return k; } }
  function pvGender() { try { return PV_PORTRAITS[pvFaceKey()].g; } catch (e) { return "m"; } } // who Profe is right now: face, voice and «ravi / ravie»
  const vxG = (v) => { const want = VXW || pvWant(), g = vGender(v); return !want || !g ? 0 : g === want ? 10 : -10; };
''', "const PV_PAIR = {")
sub('const pvKey = () => { const a = TS.pav || "P"; return PV_PORTRAITS[a] ? a : PV_OLD[a] || "P"; };',
    'const pvMine = () => { const a = TS.pav || "P"; return PV_PORTRAITS[a] ? a : PV_OLD[a] || "P"; };\n  const pvKey = () => pvMine() === "P" ? "P" : pvFaceKey(); // the letter stays a letter; a face goes with the voice')
sub("(ok ? 200 : 0) + (ok ? vxG(v) * 10 : 0) + q]", '(ok ? 200 : 0) + (ok ? vxG(v) * 10 : VX_ROBOT.test(v.name || "") ? 0 : vxG(v) * 5) + q]')
sub('const es = vxRank("es"), en = vxRank("en"); if (!es.length && !en.length) return;\n      const prefEs = prefVoice("es"), prefEn = prefVoice("en");\n', r'''let ready = true; try { ready = !!PV_PORTRAITS; } catch (e) { ready = false; } // the page is still starting: choose, but don't save the choice
      VXW = null; let es = vxRank("es"), en = vxRank("en"); if (!es.length && !en.length) return;
      const prefEs = prefVoice("es");
      // French and English must sound like one person: if only the other gender has a good voice in both, take that one (the face follows)
      if (prefEs) VXW = vGender(prefEs); else { const w = pvWant(), o = w === "m" ? "f" : "m", H = (L, g, r) => L.some((v) => (!r || vxReg(v) > 0) && !VX_ROBOT.test(v.name || "") && vGender(v) === g);
        if (H(es, o, 1) && (!H(es, w, 1) || (H(en, o) && en.some((v) => vGender(v)) && !H(en, w)))) { VXW = o; es = vxRank("es"); } }
''')
sub('(S.accent || "") + "|" + (pvGender() || "");', '(S.accent || "") + "|" + (VXW || pvWant());')
sub('      // a second French voice for dialogues:', '      VXW = vGender(a) || VXW; en = vxRank("en"); const prefEn = prefVoice("en"); // the English voice is the same person\n      // a second French voice for dialogues:')
sub('voice = a; VX.ready = true;\n      if (a && !prefEs) {', 'voice = a; VX.ready = true;\n      if (ready && a && !prefEs) {')
sub('localStorage.setItem("ruta-vxpin", JSON.stringify(n)); } catch (e) {} } }\n    } catch (e) {}', 'localStorage.setItem("ruta-vxpin", JSON.stringify(n)); } catch (e) {} } }\n      if (ready) pvSync();\n    } catch (e) {}')
sub('return v && (lang === "en" || vxRegOk(v)) && vxG(v) >= 0 ? v : null;', 'return v && (lang === "en" ? vxG(v) >= 0 : vxRegOk(v)) ? v : null;')   # a French voice picked by hand always wins: the face changes, not the voice
sub('const want = es ? TS.pvEs : TS.pvEn, v = want ? all.find((x) => x.name === want) : null;', 'const v = prefVoice(es ? "es" : "en");')
sub('  function applyRegionVoice() { pickVoices(); }', r'''  // the face changed with the voice: redraw it wherever it is on the screen
  function pvSync() { try { const k = pvFaceKey(); if (k === PVLAST) return; const first = PVLAST === null; PVLAST = k; try { fabLook(); } catch (e) {} if (first) return;
      try { window.__vlog("call", "Profe's face: " + PV_PORTRAITS[k].n + " (voice " + ((pvVoice() || {}).name || "?") + ")"); } catch (e) {}
      if (window.__vcFaceSwap) window.__vcFaceSwap(); } catch (e) {} }
  function pvHeard(u) { try { const v = u && u.voice; if (!v || !/^fr/i.test(v.lang || u.lang || "") || !vGender(v)) return; VXSAY = { name: v.name, lang: v.lang }; pvSync(); } catch (e) {} } // the voice that is about to speak in a call
  const pvCallReady = () => { VXSAY = null; pickVoices(); pvSync(); }; // before the picture comes up
  window.__pvFaceNow = () => ({ key: pvFaceKey(), g: pvGender(), pick: pvMine(), voice: (pvVoice() || {}).name || null, vg: vGender(pvVoice()), en: VEN ? VEN.name : null, eng: vGender(VEN) });
  window.__faceSetup = (ts, qc) => { Object.assign(TS, ts); tsave(); if (qc) { S.region = "latam"; S.accent = "fr-CA"; save(); } }; // for tools/fr/check_face.js
  function applyRegionVoice() { pickVoices(); }''')
sub('  setTimeout(fabLook, 0);\n', '  setTimeout(() => { try { pickVoices(); } catch (e) {} fabLook(); }, 0); // the first choice ran before the pictures were known\n')
# every other place that fell back to Luis
s = s.replace('(typeof pvKey === "function" && PV_PORTRAITS[pvKey()]) ? pvKey() : "p:luis"', 'pvFaceKey()')
sub('const k = (typeof pvKey === "function" ? pvKey() : "") || "p:luis"; return (P[k]', 'const k = pvFaceKey(); return (P[k]')
sub('const k0 = (typeof pvKey === "function" ? pvKey() : "") || keys[0],', 'const k0 = pvFaceKey(),')
sub('const k = (typeof pvKey === "function" ? pvKey() : "") || ""; return window.PV_PHOTO', 'const k = pvFaceKey(); return window.PV_PHOTO')
sub('(TS.pcol || "") + "|" + (typeof pvKey === "function" ? pvKey() : "")', '(TS.pcol || "") + "|" + pvKey()')

# ---------- 3. the call: checked before it opens, and again with every sentence
sub('    if (!vcEnabled()) return; if (VC.on) { vcResume(); return; }\n', '    if (!vcEnabled()) return; if (VC.on) { vcResume(); return; }\n    try { pvCallReady(); } catch (e) {} // the face for the voice he will speak with\n')
sub('        if (VC.on && u && !u.__vcw) { u.__vcw = 1;', '        if (VC.on && u && !u.__vcw) { pvHeard(u); u.__vcw = 1;')
_vf = r'''  const vcFace = () => { const k = phKey(), D = window.PV_PHOTO && window.PV_PHOTO[k]; return vcScene() + (D ? '<img class="vc-still" alt="" src="' + D.img + '">' : ""); }; // the photo; the drawn scene under it only gives the movements
'''
s = s.replace('  const vcFace = vcScene;\n  window.__vcFaceShown', _vf + '  window.__vcFaceShown')
sub('  const vcFace = vcScene;\n', _vf + r'''  window.__vcFaceShown = () => { const e = document.getElementById("vc-st"); return { key: PH.cv ? PH.key : pvFaceKey(), photo: !!PH.cv, label: !!(e && e.textContent.indexOf(vcLook()) >= 0) }; };
  window.__vcFaceSwap = () => { const root = document.getElementById("vcall"), f = root && !root.hidden && root.querySelector(".vc-face"); if (!f || !VC.on) return;
    const th = f.querySelector(".vc-thk"); phOff(); f.innerHTML = vcFace(); if (th) f.appendChild(th); phOpen(root); vcSet(VC.st); };
''')

# ---------- 4. settings: what the learner sees and can put right
sub('aria-pressed="\' + (pvKey() === a) + \'"', 'aria-pressed="\' + (pvMine() === a) + \'"')
rx(r'''      \(\(\) => \{ const m = pvVoiceMatch\(\), g = pvGender\(\) === "m" .*?\}\)\(\) \+\n''', r'''      pvVoiceLine() +
''', "      pvVoiceLine() +\n")
sub('  function looksHTML() {\n', r'''  function pvVoiceLine() { const v = pvVoice(), g = v && vGender(v); if (!g) return '<p class="small muted" style="margin:6px 0 0">Profe’s face follows the voice. This phone doesn’t say who speaks: tap Listen, then say it here. ' + pvVB("f") + " " + pvVB("m") + "</p>";
    const W = { f: "a woman’s", m: "a man’s" }, now = PV_PORTRAITS[pvFaceKey()].n, sw = pvFaceKey() !== pvChosen();
    return '<p class="small' + (sw ? "" : " muted") + '" style="margin:6px 0 0">' + (sw ? "The voice is " + W[g] + ", so Profe appears as <b>" + now + "</b>. " + PV_PORTRAITS[pvChosen()].n + " comes back when this phone has " + W[g === "f" ? "m" : "f"] + " French voice for this variety, or when you pick one above."
      : "The voice is " + W[g] + " and so is Profe’s face (" + now + ").") + " Does it sound wrong? " + pvVB(g === "f" ? "m" : "f") + "</p>"; }
  const pvVB = (g) => '<button class="btn small" data-act="pv-vg" data-v="' + g + '">It’s a ' + (g === "f" ? "woman’s" : "man’s") + " voice</button>";
  function pvSetVG(g) { const v = pvVoice(); if (!v || !v.name) return false; const n = String(v.name).normalize("NFC"); TS.vxg = Object.assign({}, TS.vxg, { [n]: g }); tsave(); pickVoices(); pvSync(); return true; }
  function looksHTML() {
''')
sub('else if (t.dataset.act === "pv-av") { TS.pav = t.dataset.v; tsave(); try { pickVoices(); } catch (e) {} tRender(); fabLook(); }',
    'else if (t.dataset.act === "pv-av") { TS.pav = t.dataset.v; try { const w = pvWant(), all = speechSynthesis.getVoices(); ["pvEs", "pvEn"].forEach((k) => { const v = TS[k] && all.find((x) => x.name === TS[k]), g = vGender(v); if (g && g !== w) TS[k] = ""; }); /* a new face: the voice picked for the other one goes back to Automatic */ pickVoices(); } catch (e) {} tsave(); tRender(); fabLook(); }\n'
    '    else if (t.dataset.act === "pv-vg") { pvSetVG(t.dataset.v); tRender(); fabLook(); }')
sub('tsave(); pickVoices(); } else if (id === "pv-en") { TS.pvEn = e.target.value; tsave(); pickVoices(); }', 'tsave(); pickVoices(); tRender(); fabLook(); } else if (id === "pv-en") { TS.pvEn = e.target.value; tsave(); pickVoices(); }')
sub('''      '<p class="vc-l">Check what I said</p>' +''', '''      '<p class="vc-l">The voice I hear is</p><div class="vc-opts" role="group">' + [["f", "A woman’s"], ["m", "A man’s"]].map(([v, n]) => '<button class="vc-o" data-act="vc-opt" data-k="vg" data-v="' + v + '" aria-pressed="' + (vGender(pvVoice()) === v) + '">' + n + "</button>").join("") + '</div><p class="vc-note">Profe’s face follows the voice. Tap the right one if they don’t match.</p>' +
      '<p class="vc-l">Check what I said</p>' +''')
sub('    if (a === "vc-opt" && b.dataset.k === "look") {', '    if (a === "vc-opt" && b.dataset.k === "vg") { pvSetVG(b.dataset.v); const s = document.getElementById("vc-sheet"); if (s) s.innerHTML = vcSheet(); vcToast("Profe’s face goes with the voice now"); return; }\n    if (a === "vc-opt" && b.dataset.k === "look") {')

# ---------- 5. always a real person: the photo, never the drawn face (the owner, December 2026)
# The drawn scene stays in the page, unseen: the photo's lips, eyes and head take their movements from it. While the moving photo loads,
# and on a device that can't move it (no WebGL), the same photo is shown still.
sub(".vc-phcv { position: absolute;", ".vc-still { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; pointer-events: none; transform: translateY(13%) scale(1.55) }\n#vcall .vc-face svg.vc-scene { visibility: hidden }\n.vc-phcv { position: absolute;")
sub('return !!window.PV_PHOTO && vcP("look", "photo") !== "drawn" && !window.__noPhoto;', 'return !!window.PV_PHOTO && !window.__noPhoto;')
sub('if (ph && ph.th && !(typeof TS !== "undefined" && TS.vc_look === "drawn")) return', 'if (ph && ph.th) return')
sub('(window.PV_PHOTO ? \'<p class="vc-l">Profe’s look</p>\' + opt("look", { photo: ["Real person · photo"], drawn: ["Drawn"] }, "photo") : "") + /* v381 */\n', '')
sub('if (PH.cv === cv) phOff("graphics context lost"); }, false);', 'if (PH.cv === cv) { phOff("graphics context lost"); if ((VC.phRe = (VC.phRe || 0) + 1) <= 3) setTimeout(() => { const r = document.getElementById("vcall"); if (VC.on && r && !PH.cv) phOpen(r); }, 1200); } }, false);')
