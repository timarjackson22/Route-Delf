  /* v349: DELF oral tasks (VOICE.speaking; Route DELF: tools/fr/<level>_oral.py, engine_oral.py) run like the real test: the
     documents or the situation, the preparation time with notes, a talk with its clock and/or the examiner's lines one at a time
     (Profe says each and listens), then ONE grade: deleGrade (the four criteria /25, speech mode) + the task's own points.
     «Full oral»: one task of each part in a row, marked at the end, as in the exam. */
  const SPI = { mono: "You speak on your own", conv: "The examiner asks", "mono+conv": "You speak, then the examiner asks", role: "Role-play", cards: "You ask the questions" };
  const spLed = (sp) => sp.mode === "conv" || sp.mode === "role" || sp.mode === "cards";
  function spBegin() { return spLed(PR.sp) ? "conv" : "mono"; }
  const spOpen = (sp) => ({ conv: "Bonjour. Asseyez-vous. Nous allons commencer.", role: "Nous allons jouer une scène. Je commence.", cards: "À vous de me poser des questions, avec les mots des cartes." }[sp.mode] || "");
  function startSpeaking(id, full) { const sp = VOICE.speaking.find((r) => r.id === id); if (!sp) return; tCur = null; spClock(false); try { stopListening(); } catch (e) {} spRecStop();
    PR = { kind: "sp", sp, text: "", ans: [], qi: 0, fb: null, phase: sp.prep ? "prep" : "", t0: Date.now(), notes: "", plays: 0, full: full || null }; if (!sp.prep) PR.phase = spBegin(); const me = PR;
    ensureSession("Speaking", frDx(sp.lvl) + "oral: " + sp.task); logMsg("a", "🗣️ " + sp.exam + " · " + sp.task + ": " + sp.prompt[0]); tView = "practice"; tRender(); spClock(true); try { const b = document.querySelector("#tutor .tscroll"); if (b) b.scrollTop = 0; } catch (e) {}
    speakMixed([full && full.i ? ["Merci. Passons à la partie suivante.", true] : null, [sp.prompt[0], true], !sp.prep && spOpen(sp) ? [spOpen(sp), true] : null].filter(Boolean), () => { if (PR !== me) return; if (PR.phase === "conv" && !PR.asked) spAsk(); else if (PR.phase === "mono") spMic(); }); }
  // one task of each part, those not done yet first
  function startFull(lv) { const L = VOICE.speaking.filter((r) => r.lvl === lv), B = S.spd || {}, ids = [...new Set(L.map((r) => r.tarea))].map((t) => { const g = L.filter((r) => r.tarea === t), f = g.filter((r) => B[r.id] == null), P = f.length ? f : g; return P[Math.floor(Math.random() * P.length)].id; }); if (ids.length) startSpeaking(ids[0], { lv, ids, i: 0, res: [] }); }
  let SPC = null; /* one clock, only while a task screen is open */
  function spClock(on) { if (SPC) { clearInterval(SPC); SPC = null; } if (!on) return;
    SPC = setInterval(() => { const el = document.getElementById("sp-clock"); if (!el || !PR || PR.kind !== "sp" || PR.phase === "done") { clearInterval(SPC); SPC = null; return; } el.textContent = spClockTxt(); }, 1000); }
  const spMS = (n) => Math.floor(n / 60) + ":" + String(Math.max(0, n) % 60).padStart(2, "0");
  function spClockTxt() { const sp = PR.sp, el = Math.round((Date.now() - PR.t0) / 1000);
    if (PR.phase === "prep") { const left = sp.prep * 60 - el; return left > 0 ? "Preparation · " + spMS(left) + " left" : "Preparation time is up · start when ready"; }
    const [a, b] = sp.secs || [60, 120]; if (PR.phase === "conv" && !spLed(sp)) return "Discussion · " + spMS(el); return (PR.phase === "conv" ? "Conversation" : "Speaking") + " · " + spMS(el) + " · aim " + spMS(a) + "–" + spMS(b); }
  const spMic = () => { if (PR && PR.kind === "sp" && (PR.phase === "conv" || PR.phase === "mono") && CAN_MIC && !listening) listen(prAnswer, { continuous: true }); };
  function spAsk(before) { if (!PR || PR.kind !== "sp" || PR.phase !== "conv") return; PR.asked = 1; const sp = PR.sp, q = (sp.asks || [])[PR.qi]; if (!q) return spReport();
    const cards = sp.mode === "cards", me = PR, qi = PR.qi; if (!cards) logMsg("a", "🎙️ " + q); tRender(); const say = (before ? [[before, true]] : []).concat(cards ? [] : [[q, true]]);
    const go = () => { if (PR === me && PR.qi === qi) spMic(); }; if (say.length) speakMixed(say, go); else go(); }
  function spGo(w) { if (!PR || PR.kind !== "sp") return; try { stopListening(); } catch (e) {} spRecStop(); const sp = PR.sp, me = PR;
    if (w === "ready") { PR.phase = spBegin(); PR.t0 = Date.now(); tRender(); spClock(true); if (PR.phase === "conv") spAsk(spOpen(sp)); else speakMixed([["Très bien. Quand vous voulez, commencez.", true]], () => { if (PR === me && PR.phase === "mono") spMic(); }); }
    else if (w === "mono") { if (sp.mode === "mono+conv") { PR.phase = "conv"; PR.t0 = Date.now(); PR.qi = 0; spClock(true); spAsk("Merci. J'ai maintenant quelques questions."); } else spReport(); }
    else if (w === "next") { const rep = sp.mode === "cards" && String(PR.ans[PR.qi] || "").trim() ? (sp.replies || [])[PR.qi] : ""; if (rep) { (PR.reps = PR.reps || [])[PR.qi] = rep; logMsg("a", rep); } PR.qi++; if (PR.qi >= (sp.asks || []).length) { if (rep) speakMixed([[rep, true]], () => { if (PR === me) spReport(); }); else spReport(); } else spAsk(rep); }
  }
  // the recording of the C2 test: two voices, two plays
  let SPR = 0; const spRecStop = () => { SPR++; try { speechSynthesis.cancel(); } catch (e) {} };
  function spRecPlay() { if (!PR || !PR.sp.rec || !canSpeak || PR.plays >= 2) return; PR.plays++; tRender(); spRecStop(); const gen = SPR, L = PR.sp.rec, who = {}; let nv = 0, i = 0;
    const next = () => { if (gen !== SPR || i >= L.length) return; const [n, t] = L[i++]; if (!(n in who)) who[n] = nv++; const v = who[n] % 2, u = utter(t.replace(/\s*\[[^\]]*\]\s*/g, " "), "es", 0.95, V2[v] || V2[0], (V2[1] && V2[1] !== V2[0] ? 1 : v ? 0.8 : 1.05) * (who[n] > 1 ? 0.9 : 1)); u.onend = u.onerror = () => setTimeout(next, 350); speechSynthesis.speak(u); }; next(); }
  document.addEventListener("input", (e) => { if (e.target && e.target.id === "sp-notes" && PR && PR.kind === "sp") PR.notes = e.target.value; });
  window.__spGo = spGo; window.__spFull = startFull; window.__spState = () => PR && PR.kind === "sp" ? PR : null;
