// node tools/fr/grade_oral.js b1 [b2 …]: every sample answer of <level>_oral.py marked by the app itself (needs Playwright)
const { chromium } = require("playwright"), http = require("http"), fs = require("fs"), path = require("path"), cp = require("child_process");
const root = path.join(__dirname, "..", ".."), lv = process.argv.slice(2), types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".css": "text/css" };
const T = JSON.parse(cp.execFileSync("python3", ["-B", path.join(__dirname, "check_oral.py"), "--json", ...(lv.length ? lv : ["a1", "a2", "b1", "b2", "c1", "c2"])], { maxBuffer: 1e9 }));
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0]) === "/" ? "index.html" : decodeURIComponent(q.url.split("?")[0])); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); });
srv.listen(0, async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ serviceWorkers: "block" })).newPage(); let bad = 0;
  await p.goto(`http://localhost:${srv.address().port}/index.html#inicio`); await p.waitForFunction(() => window.__spGrade && window.__raLex); await p.waitForTimeout(2500);
  const R = await p.evaluate((T) => T.map((t) => { const G = window.__spGrade(t, [t.model].concat(t.ans || []).filter(Boolean).join("\n")); return { id: t.id, topic: t.topic, total: G.total, sc: G.sc, miss: t.points.filter((x, k) => !G.A.pts[k]).map((x) => x[0]), items: G.items.map((f) => f.from + " → " + f.to + (f.why ? " (" + String(f.why).slice(0, 70) + ")" : "")) }; }), T);
  R.forEach((r) => { if (r.total < 23 || r.miss.length || r.items.length) { bad++; console.log(`${r.id} ${r.topic}: ${r.total}/25 ${JSON.stringify(r.sc)}${r.miss.length ? " · missing: " + r.miss.join(", ") : ""}${r.items.length ? "\n   " + r.items.join("\n   ") : ""}`); } });
  console.log(`${R.length} oral tasks marked · ${R.length - bad} without remarks`); await b.close(); srv.close(); process.exit(R.some((r) => r.total < 23 || r.miss.length) ? 1 : 0);
});
