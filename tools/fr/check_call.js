// What Profe understands in a video call: names, goodbyes, unclear speech, sounds. Real French sentences must reach him as they were said.
// Run from the repo root: node tools/fr/check_call.js   (opens index.html in a browser, no internet, about 15 s)
const http = require("http"), fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const srv = http.createServer((q, r) => { const f = path.join(process.cwd(), decodeURIComponent(q.url.split("?")[0]).replace(/\/$/, "/index.html")); if (!f.startsWith(process.cwd()) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { "Content-Type": /html$/.test(f) ? "text/html; charset=utf-8" : /js$/.test(f) ? "text/javascript" : "application/octet-stream" }); fs.createReadStream(f).pipe(r); });
srv.listen(0, async () => { const b = await chromium.launch(), p = await b.newPage(), errs = []; p.on("pageerror", (e) => errs.push(e.message));
 await p.goto("http://localhost:" + srv.address().port + "/index.html#curso"); await p.waitForTimeout(1500); await p.evaluate(() => window.__loadVerbs && window.__loadVerbs()); await p.waitForTimeout(1200);
 const A = await p.evaluate(() => { const o = [], ok = (n, a, b) => { if (JSON.stringify(a) !== JSON.stringify(b)) o.push(n + " → " + JSON.stringify(a) + " wanted " + JSON.stringify(b)); }; let n=0;
  const nm = { "Je m'appelle Sam": "Sam", "je m’appelle Anne-Marie": "Anne-Marie", "Bonjour profe je m'appelle Olivier": "Olivier", "moi c'est Julie": "Julie", "Je suis fatigué": "", "je suis Tom": "Tom", "Sam": "Sam", "oui": "", "Bonjour": "", "My name is Sam": "Sam", "I'm tired": "", "mon nom est Kim": "Kim", "Je suis américaine": "", "Je suis en vacances": "", "bonjour, moi je m'appelle Sara et je suis anglaise": "Sara", "mon prénom c'est Zoé": "Zoé", "je ne sais pas": "", "Appelle-moi Max": "Max", "je suis prête": "" };
  for (const k in nm) { n++; ok("name " + k, __vcNameFrom(k), nm[k]); }
  const lv = { "au revoir": 1, "Au revoir, à demain !": 1, "merci, à bientôt": 1, "je dois partir": 1, "je veux aller à Paris": 0, "termine l'appel": 1, "salut": 0, "comment dit-on I want to leave this call": 0, "bonne soirée profe": 1, "il faut que j'y aille": 1, "bye": 1, "I want to end the call": 1, "je dois partir en vacances demain": 0, "c'est tout pour aujourd'hui": 1, "hier j'ai dit au revoir à ma mère": 0, "arrête l’appel s'il te plaît": 1 };
  for (const k in lv) { n++; ok("leave " + k, !!__vcLeave(k), !!lv[k]); }
  const g = { bonjour: "PP o CH u RR", eau: "o", beaucoup: "PP o KK u", manger: "PP a CH e", oui: "WW i", français: "FF RR a SS e", petite: "PP e DD i DD", "j'ai": "CH e", vin: "FF e", bonne: "PP o NN", moi: "PP WW a", fille: "FF i", nation: "NN a SS i o", quatre: "KK a DD RR", montagne: "PP o DD a NN i", nuit: "NN WW i", une: "u NN", temps: "DD a", chien: "CH i e", huit: "WW i DD", travaille: "DD RR a FF a i" };
  for (const k in g) { n++; ok("sound " + k, __g2v(k, false).join(" "), g[k]); }
  const so = [["je mange", "je manges", 0], ["j'ai manger", "j'ai mangé", 0], ["ces livres", "ses livres", 0], ["j'ai allé", "je suis allé", 1], ["le table", "la table", 1], ["euh je veux", "je veux", 0], ["ils parle", "ils parlent", 0]];
  so.forEach(([w, r, c]) => { n++; ok("corrected aloud? " + w + " / " + r, __vcSpokenOk({ wrong: w, right: r }) === true, !!c); });
  const un = ["je suis allé au marché avec ma femme", "j'aime beaucoup le cinéma français", "qu'est-ce que tu as fait hier", "oui bien sûr", "I like coffee", "aujourd'hui il fait beau"];
  un.forEach((t) => { n++; ok("clear: " + t, __vcUnclear(t), ""); });
  const kw = { "je veux pratiquer la conjugaisson": "je veux pratiquer la conjugaison", "tu peux répété": "tu peux répéter", "je voudrais acheter du pain": "je voudrais acheter du pain" }; for (const k in kw) { n++; ok("kw " + k, __vcFixKw(k), kw[k]); }
  return { n, bad: o, ck: ["voiture", "voitures", "vin", "vent", "chat", "jaune", "photo"].map((w) => w + ":" + __vck(w)).join(" "), rest: __vcYesRest("oui c'est ça, et toi ?", "Sam") }; });
 const B = await p.evaluate(() => { const L = []; LISTEN.forEach((x) => x.paras.forEach((q) => q.s.forEach((z) => L.push(z[0])))); const X = L.map((x) => x.replace(/[«»"]/g, "").replace(/’/g, "'").replace(/[.!?…;:,]+/g, " ").replace(/\s+/g, " ").trim()).filter((x) => x && x.split(" ").length <= 16);
  const o = { n: X.length, ctx: [], kw: [], un: [], leave: [], name: [], safe: 0 }; const t0 = performance.now(); window.__vcOn = false;
  for (let i = 0; i < X.length && performance.now() - t0 < 45000; i++) { o.done = i; const t = X[i]; if (window.__vc && window.__vc.st) window.__vc.st.lastPro = L[(i * 7 + 13) % L.length] + " " + L[(i * 3 + 5) % L.length];
   const a = window.__vcCtxFix(t); if (a !== t) o.ctx.push(t + "  →  " + a); const b = window.__vcFixKw(t); if (b !== t) o.kw.push(t + " → " + b); const u = window.__vcUnclear(t); if (u) o.un.push(t + " → " + u); if (window.__vcLeave(t)) o.leave.push(t); const n = window.__vcNameFrom(t); if (n && window.__vcNameFrom.ex !== false && t.split(" ").length > 1) o.name.push(t + " → " + n); }
  return o; });
 // two texts write a mail address and a menu with brackets: nobody says those aloud
 const un = B.un.filter((x) => !/@|\(/.test(x)), leave = B.leave.filter((x) => !/^À bientôt$/.test(x));
 A.bad.concat(B.ctx, B.kw, un, leave, errs).forEach((x) => console.log("WRONG  " + x));
 const n = A.bad.length + B.ctx.length + B.kw.length + un.length + leave.length + errs.length;
 console.log((n ? n + " problem(s)" : "Call OK") + ": " + A.n + " cases, " + (B.done + 1) + " of " + B.n + " sentences unchanged"); await b.close(); srv.close(); process.exit(n ? 1 : 0); });
