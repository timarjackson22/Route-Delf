// Route DELF: every script of the page parses (a name used twice stops the whole app). node tools/fr/syntax.js [page]
const fs = require("fs"), vm = require("vm"), s = fs.readFileSync(process.argv[2] || "index.html", "utf8"); let n = 0;
for (const m of s.matchAll(/<script(?![^>]*(?:type="(?:application|text\/(?!javascript))|src=))[^>]*>([\s\S]*?)<\/script>/g)) { n++; try { new vm.Script(m[1], { filename: "script" + n }); } catch (e) { if (/import|export/.test(e.message)) continue; console.error("script " + n + ": " + e.message + "\n" + String(e.stack).split("\n").slice(0, 3).join("\n").slice(0, 400)); process.exit(1); } }
console.log("syntax: " + n + " scripts parse");
try { new vm.Script(fs.readFileSync("sw.js", "utf8")); } catch (e) { console.error("sw.js: " + e.message + " (the app can't install, work offline or update)"); process.exit(1); }
