// In a video call Profe's face must go with the voice: a woman's voice shows a woman, a man's voice shows a man.
// Run from the repo root: node tools/fr/check_face.js   (simulated phones and computers, no internet, under a minute)
const http = require("http"), fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const srv = http.createServer((q, r) => { const f = path.join(process.cwd(), decodeURIComponent(q.url.split("?")[0]).replace(/\/$/, "/index.html")); if (!f.startsWith(process.cwd()) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { "Content-Type": /html$/.test(f) ? "text/html; charset=utf-8" : /js$/.test(f) ? "text/javascript" : "application/octet-stream" }); fs.createReadStream(f).pipe(r); });
const AND = "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36";
// [name, language, who it really is]
const EDGE = [["Microsoft Denise Online (Natural) - French (France)", "fr-FR", "f"], ["Microsoft Henri Online (Natural) - French (France)", "fr-FR", "m"], ["Microsoft Sylvie Online (Natural) - French (Canada)", "fr-CA", "f"], ["Microsoft Antoine Online (Natural) - French (Canada)", "fr-CA", "m"], ["Microsoft Aria Online (Natural) - English (United States)", "en-US", "f"], ["Microsoft Guy Online (Natural) - English (United States)", "en-US", "m"]];
const CHR = [["Google français", "fr-FR", "f"], ["Google US English", "en-US", "f"], ["Google UK English Male", "en-GB", "m"]];
const MAC = [["Thomas", "fr-FR", "m"], ["Amélie", "fr-CA", "f"], ["Samantha", "en-US", "f"], ["Daniel", "en-GB", "m"]], MACF = [["Audrey (Premium)", "fr-FR", "f"], ["Samantha", "en-US", "f"]];
const PLAIN = [["français France", "fr_FR", "f"], ["français Canada", "fr_CA", "f"], ["anglais États-Unis", "en_US", "f"]];
const CODES = [["fr-fr-x-frb-local", "fr-FR", "m"], ["fr-fr-x-fra-local", "fr-FR", "f"], ["fr-ca-x-caa-local", "fr-CA", "f"], ["fr-ca-x-cad-local", "fr-CA", "m"], ["en-us-x-tpf-local", "en-US", "f"], ["en-us-x-iom-local", "en-US", "m"]];
const SPLIT = [["Thomas", "fr-FR", "m"], ["Audrey", "fr-FR", "f"], ["Samantha", "en-US", "f"]];
const CASES = [
  { n: "Edge, no picture", v: EDGE, want: "p:luis" }, { n: "Edge, Ana", v: EDGE, ts: { pav: "p:ana" }, want: "p:ana" }, { n: "Edge, Québec, Mateo", v: EDGE, ts: { pav: "p:mateo" }, qc: 1, want: "p:mateo" }, { n: "Edge, Québec, Carmen", v: EDGE, ts: { pav: "p:carmen" }, qc: 1, want: "p:carmen" },
  { n: "Edge, Luis with Denise picked by hand", v: EDGE, ts: { pav: "p:luis", pvEs: EDGE[0][0] }, want: "p:ana" }, { n: "Edge, Sofía with Henri picked by hand", v: EDGE, ts: { pav: "p:sofia", pvEs: EDGE[1][0] }, want: "p:mateo" }, { n: "Edge, a man's English voice picked, Ana", v: EDGE, ts: { pav: "p:ana", pvEn: EDGE[5][0] }, want: "p:ana" },
  { n: "Chrome computer, no picture", v: CHR, want: "p:ana" }, { n: "Chrome computer, Diego", v: CHR, ts: { pav: "p:diego" }, want: "p:carmen" }, { n: "Chrome computer, voices arrive late", v: CHR, late: 2600, want: "p:ana" },
  { n: "iPhone, Ana", v: MAC, ts: { pav: "p:ana" }, want: "p:luis" }, { n: "iPhone, Québec", v: MAC, qc: 1, want: "p:ana" }, { n: "Mac, Audrey only", v: MACF, want: "p:ana" }, { n: "French man or woman, English woman only", v: SPLIT, want: "p:ana" },
  { n: "Android Chrome", v: PLAIN, ua: AND, want: "p:ana" }, { n: "Android Chrome, the learner says: a man", v: PLAIN.map((x) => [x[0], x[1], "m"]), ua: AND, ts: { vxg: { "français France": "m" } }, want: "p:luis", enSkip: 1 },
  { n: "Google voices by code, no picture", v: CODES, want: "p:luis" }, { n: "Google voices by code, Sofía, Québec", v: CODES, ts: { pav: "p:sofia" }, qc: 1, want: "p:sofia" },
  { n: "the voice changes during the call", v: EDGE, change: 1, want: "p:ana" }, { n: "corrected in the call", v: PLAIN.map((x) => [x[0], x[1], "m"]), ua: AND, fix: 1, want: "p:luis", enSkip: 1 }, { n: "an old «drawn» setting, Chrome computer", v: CHR, ts: { vc_look: "drawn" }, want: "p:ana" }, { n: "no WebGL: the photo, still", v: EDGE, noGL: 1, want: "p:luis" }];
const INIT = (c) => {
  if (c.noGL) { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k) { return /webgl/.test(k) ? null : g.apply(this, arguments); }; }
  const L = c.v.map(([name, lang]) => ({ name, lang, localService: true, default: false, voiceURI: name })); let on = !c.late; const H = [];
  const ss = { speaking: false, pending: false, paused: false, onvoiceschanged: null, getVoices: () => on ? L.slice() : [], cancel() {}, pause() {}, resume() {}, addEventListener(t, f) { H.push(f); }, removeEventListener() {},
    speak(u) { const f = window.__pvFaceNow ? window.__pvFaceNow() : {}; (window.__SP = window.__SP || []).push({ v: u.voice && u.voice.name, call: !!window.__vcOn, face: f.key, t: u.text }); setTimeout(() => { ss.speaking = true; u.onstart && u.onstart({}); setTimeout(() => { ss.speaking = false; u.onend && u.onend({}); }, 120); }, 20); } };
  Object.defineProperty(window, "speechSynthesis", { value: ss, configurable: true }); window.SpeechSynthesisUtterance = function (t) { this.text = t; this.rate = 1; this.pitch = 1; };
  if (c.late) setTimeout(() => { on = true; ss.onvoiceschanged && ss.onvoiceschanged(); H.forEach((f) => f()); }, c.late);
};
srv.listen(0, async () => { const b = await chromium.launch(), url = "http://localhost:" + srv.address().port + "/index.html#inicio"; let bad = 0, said = 0;
  const run = async (c) => { const x = await b.newContext({ viewport: { width: 412, height: 860 }, serviceWorkers: "block", ...(c.ua ? { userAgent: c.ua } : {}) }), p = await x.newPage(), errs = []; p.on("pageerror", (e) => errs.push(e.message)); await p.addInitScript(INIT, c);
    await p.goto(url); await p.waitForTimeout(700);
    if (c.ts || c.qc) { await p.evaluate((c) => window.__faceSetup(c.ts || {}, c.qc), c); await p.reload(); }
    await p.waitForTimeout(c.late ? 100 : 900); await p.evaluate(() => { const b = document.createElement("button"); b.dataset.act = "vc-open"; document.body.appendChild(b); b.click(); b.remove(); }); await p.waitForTimeout(300); const first = await p.evaluate(() => window.__pvFaceNow());
    await p.waitForTimeout(c.late ? 4200 : 1600);
    if (c.change) await p.waitForTimeout(2500); if (c.change) await p.evaluate(() => { const u = new SpeechSynthesisUtterance("Bonjour !"); u.voice = speechSynthesis.getVoices()[0]; u.lang = "fr-FR"; speechSynthesis.speak(u); });
    if (c.fix) await p.evaluate(() => { document.querySelector('#vcall [data-act="vc-set"]').click(); document.querySelector('#vcall [data-k="vg"][data-v="m"]').click(); });
    await p.waitForTimeout(500);
    const r = await p.evaluate(() => ({ now: window.__pvFaceNow(), ph: window.__vcFaceShown(), sp: window.__SP || [], st: (document.getElementById("vc-st") || {}).textContent, drawn: getComputedStyle(document.querySelector("#vcall .vc-scene")).visibility !== "hidden", still: (() => { const i = document.querySelector("#vcall .vc-still"); return !!i && i.naturalWidth > 0 && i.src === window.PV_PHOTO[window.__pvFaceNow().key].img; })() }));
    const who = Object.fromEntries(c.v.map((v) => [v[0], v[2]])), G = { "p:luis": "m", "p:diego": "m", "p:mateo": "m", "p:ana": "f", "p:sofia": "f", "p:carmen": "f" }, W = [];
    if (r.drawn) W.push("a drawn face is showing"); if (!r.still) W.push("no photo under the moving one"); if (!!c.noGL === r.ph.photo) W.push("moving photo: " + r.ph.photo);
    if (r.now.key !== c.want) W.push("face " + r.now.key + ", expected " + c.want); if (r.ph.key !== r.now.key) W.push("on screen: " + r.ph.key); if (/Connect/.test(r.st) && !r.ph.label) W.push("no name on screen: " + r.st);
    const call = r.sp.filter((s) => s.call && s.v); if (!call.length) W.push("nobody spoke"); said += call.length;
    call.forEach((s) => { const g = who[s.v], en = /^en/.test((c.v.find((v) => v[0] === s.v) || [])[1]); if (c.fix || (en && c.enSkip)) return; if (g !== G[s.face]) W.push("«" + s.t.slice(0, 30) + "» said by " + s.v + " (" + g + ") with " + s.face); });
    if (!c.late && !c.change && !c.fix && first.key !== c.want) W.push("the call opened with " + first.key);
    errs.forEach((e) => W.push("page error: " + e)); if (process.env.SHOT && c.shot !== 0) await p.screenshot({ path: path.join(process.env.SHOT, "face-" + CASES.indexOf(c) + ".png") });
    if (W.length) { bad++; console.log("WRONG  " + c.n + ": " + W.join(" · ")); } await x.close(); };
  const Q = CASES.slice(); await Promise.all([0, 1, 2].map(async () => { while (Q.length) { const c = Q.shift(); try { await run(c); } catch (e) { bad++; console.log("WRONG  " + c.n + ": " + e.message.slice(0, 200)); } } }));
  console.log((bad ? bad + " problem(s)" : "Faces OK") + ": " + CASES.length + " phones and computers, " + said + " sentences spoken"); await b.close(); srv.close(); process.exit(bad ? 1 : 0); });
