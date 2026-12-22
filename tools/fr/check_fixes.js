// The French checker must never «correct» right French, and must catch the mistakes of the list below.
// Run from the repo root: node tools/fr/check_fixes.js   (reads the functions and tables out of index.html; no browser)
const fs = require("fs"), s = fs.readFileSync("index.html", "utf8");
const a = s.indexOf("/* ==FR-ENGINE== */"), b = s.indexOf("/* ==/FR-ENGINE== */"), ti = s.indexOf("const TG = "), tj = s.indexOf(";\n", ti);
const ctx = "const document={addEventListener(){}},CONJ={},LV={};const S={};const window={};const skNA=(x)=>String(x).normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');const skShuf=(x)=>x;" + s.slice(ti, tj + 1) + s.slice(a, b);
const F = new Function(ctx + ";return {frFixes,frApply,frSpell,frTenses};")();
const { execSync } = require("child_process");
const good = JSON.parse(execSync("python3 tools/fr/sentences.py", { maxBuffer: 1e8 }).toString());
let bad = 0;
// spoken French shown as spoken French (level B2 and up): right as speech, and the checker is right to mention «ne» in writing
const SPOKEN = /j'ai pas (eu le temps|faim)|salut, on a pas encore/i;
good.forEach((x) => { const f = F.frFixes(x, { write: 1 }).filter((y) => !(y.rule === "ne" && SPOKEN.test(x))); if (f.length) { bad++; console.log("FALSE  " + x + "  →  " + f.map((y) => y.from + " → " + y.to + " [" + y.rule + "]").join("; ")); } const sp = F.frSpell(x); if (sp.length) { bad++; console.log("SPELL  " + x + "  →  " + sp.map((y) => y.from + " → " + y.to).join("; ")); } });
const MIST = [["Je ai un chat.", "J'ai un chat."], ["Je habite à Lyon.", "J'habite à Lyon."], ["Le hôtel est grand.", "L'hôtel est grand."], ["Ce est mon frère.", "C'est mon frère."], ["Je vais à le marché.", "Je vais au marché."], ["C'est le livre de le professeur.", "C'est le livre du professeur."],
  ["Je suis 30 ans.", "J'ai 30 ans."], ["Elle est vingt-deux ans.", "Elle a vingt-deux ans."], ["Il est faim.", "Il a faim."], ["Je parles français.", "Je parle français."], ["Nous parle anglais.", "Nous parlons anglais."], ["Tu a deux frères.", "Tu as deux frères."], ["Je manger une pomme.", "Je mange une pomme."], ["Je as un chien.", "J'ai un chien."],
  ["Ils est professeurs.", "Ils sont professeurs."], ["Je ne veux pas un café.", "Je ne veux pas de café."], ["Il n'a pas une amie.", "Il n'a pas d'amie."], ["Je ne mange pas de la viande.", "Je ne mange pas de viande."], ["Je suis Canadien.", "Je suis canadien."], ["Je travaille le Lundi.", "Je travaille le lundi."], ["Je suis un professeur.", "Je suis professeur."],
  ["J'ai beaucoup des amis.", "J'ai beaucoup d'amis."], ["C'est une livre et un table.", null], ["Ma amie habite ici.", "Mon amie habite ici."], ["Le maison est grande.", "La maison est grande."], ["J'ai deux frère.", "J'ai deux frères."], ["J'habite en Paris.", "J'habite à Paris."], ["Je vais à France.", "Je vais en France."], ["Il habite en Canada.", "Il habite au Canada."],
  ["Je vais mange une pizza.", "Je vais manger une pizza."], ["J'aime mange du pain.", "J'aime manger du pain."], ["Hier, j'ai manger une pomme.", "Hier, j'ai mangé une pomme."], ["J'ai allé au cinéma.", "Je suis allé au cinéma."], ["Elle est petit et brun.", "Elle est petite et brune."], ["Ils sont grand.", "Ils sont grands."], ["Je joue le tennis.", "Je joue au tennis."],
  ["Il joue la guitare.", "Il joue de la guitare."], ["Je travaille dans le matin.", "Je travaille le matin."], ["Je vais a Paris.", "Je vais à Paris."], ["Tu habites ou ?", "Tu habites où ?"], ["Je vais visiter ma grand-mère.", "Je vais rendre visite à ma grand-mère."], ["Je aime pas le froid.", null], ["J'aime pas le froid.", "Je n'aime pas le froid."], ["Je se lève à sept heures.", null], ["Nous nous lèvent tôt.", "Nous nous levons tôt."]];
MIST.forEach(([x, y]) => { const f = F.frFixes(x, { write: 1 }), r = F.frApply(x, f); if (y ? r !== y : 0) { bad++; console.log("MISSED " + x + "  →  " + r + "   (expected " + y + ")"); } });
[["hopital", "hôpital"], ["appelle", null], ["etes", "êtes"], ["profeseur", "professeur"], ["francais", "français"]].forEach(([x, y]) => { const r = (F.frSpell("je " + x)[0] || {}).to || null; if (r !== y) { bad++; console.log("SPELL  " + x + " → " + r + " (expected " + y + ")"); } });
console.log((bad ? bad + " problem(s)" : "French checker OK") + ": " + good.length + " correct sentences, " + MIST.length + " mistakes");
process.exit(bad ? 1 : 0);
