#!/usr/bin/env python3
"""Route DELF language pack (re-runnable): storage of its own, French voices and mic, France / Québec, branding."""
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
n0 = s

def rep(old, new, count=1, must=True):
    global s
    if new in s and old not in s: return
    if old not in s:
        if must: raise SystemExit("not found: " + old[:80])
        return
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)

# 1. Storage of its own. Route DELF and Ruta DELE may be served from the same site (github.io), which
#    would share localStorage. Every key this page uses is stored as "delf:" + key, behind a proxy that
#    behaves like localStorage (getItem, setItem, keys, length, Object.keys, bracket access).
SHIM = '''<script>/* ==DELF-STORE== */(function () { try {
  const P = "delf:", ls = window.localStorage, own = () => { const a = []; for (let i = 0; i < ls.length; i++) { const k = ls.key(i); if (k && k.indexOf(P) === 0) a.push(k.slice(P.length)); } return a; };
  const api = { getItem: (k) => ls.getItem(P + k), setItem: (k, v) => ls.setItem(P + k, String(v)), removeItem: (k) => ls.removeItem(P + k),
    clear: () => own().forEach((k) => ls.removeItem(P + k)), key: (i) => own()[i] || null };
  const px = new Proxy(api, { get: (t, k) => k === "length" ? own().length : (k in t ? t[k] : (typeof k === "string" ? ls.getItem(P + k) ?? undefined : undefined)),
    set: (t, k, v) => { ls.setItem(P + k, String(v)); return true; }, deleteProperty: (t, k) => { ls.removeItem(P + k); return true; },
    has: (t, k) => k in t || ls.getItem(P + k) !== null, ownKeys: () => own(), getOwnPropertyDescriptor: (t, k) => { const v = ls.getItem(P + k); return v === null ? undefined : { value: v, enumerable: true, configurable: true, writable: true }; } });
  Object.defineProperty(window, "localStorage", { value: px, configurable: true });
} catch (e) {} })();</script>'''
if "DELF-STORE" not in s:
    s = s.replace("<head>\n", "<head>\n" + SHIM + "\n", 1)

# 2. Page language and branding
rep('<html lang="es"', '<html lang="fr"')
rep('content="Curso de español A1–C2 para el DELE: vocabulario con audio, gramática, ejercicios, historias, pódcast y un banco de más de 10.000 palabras con temas."',
    'content="French course A1–C2 for the DELF and DALF: vocabulary with audio, grammar with the reasons, exercises and a tutor, Profe."')
s = s.replace('<meta name="apple-mobile-web-app-title" content="Ruta DELE">', '<meta name="apple-mobile-web-app-title" content="Route DELF">')
s = re.sub(r"<title>[^<]*</title>", "<title>Route DELF</title>", s, count=1)
s = s.replace("Ruta DELE", "Route DELF")
# exam names shown to the learner: DELE → DELF (C1/C2 are the DALF, handled where the level name is drawn)
s = s.replace('"DELE " + L.name', '(/^c/.test(L.id) ? "DALF " : "DELF ") + L.name')
s = s.replace("'DELE ' + L.name", "(/^c/.test(L.id) ? 'DALF ' : 'DELF ') + L.name")

# 3. France / Québec instead of Spain / Latin America. S.region keeps its two values ("es" = France, "latam" = Québec),
#    so every place that branches on it keeps working; only the names, voices and mic language change.
rep('''const ACC = [["es-ES", "🇪🇸", "Spain", "España", "vosotros · coche · ¿qué tal, tío?", "es"], ["es-MX", "🇲🇽", "Mexico", "México", "ustedes · carro · ¿qué onda?", "latam"],
    ["es-PA", "🇵🇦", "Panama", "Panamá", "ustedes · carro · ¡qué xopá!", "latam"], ["es-CO", "🇨🇴", "Colombia", "Colombia", "ustedes · carro · ¿qué más?", "latam"],
    ["es-419", "🌎", "Latin America", "Any LatAm accent", "ustedes · carro · celular", "latam"]];''',
 '''const ACC = [["fr-FR", "🇫🇷", "France", "France", "le week-end · la voiture · salut !", "es"], ["fr-CA", "🇨🇦", "Québec", "Québec", "la fin de semaine · le char · allô !", "latam"]];''')
rep('''if (!ACC.some((a) => a[0] === S.accent) || (S.accent === "es-ES") !== (S.region === "es")) S.accent = S.region === "es" ? "es-ES" : (S.accLat || "es-419");''',
    '''if (!ACC.some((a) => a[0] === S.accent) || (S.accent === "fr-FR") !== (S.region === "es")) S.accent = S.region === "es" ? "fr-FR" : "fr-CA";''')
rep('''const ACC_ADJ = { "es-ES": "Spain", "es-MX": "Mexican", "es-PA": "Panamanian", "es-CO": "Colombian", "es-419": "Latin American" };''',
    '''const ACC_ADJ = { "fr-FR": "France", "fr-CA": "Québec" };''')
rep('''const accOf = (c) => ACC.find((a) => a[0] === (c || S.accent)) || ACC[4];''', '''const accOf = (c) => ACC.find((a) => a[0] === (c || S.accent)) || ACC[0];''')
rep('''function ttsLang() { if (S.region === "es") return "es-ES"; try { const v = canSpeak && vxRank("es")[0]; if (v && vxReg(v) > 0) return v.lang; } catch (e) {} return S.accent === "es-MX" ? "es-MX" : "es-US"; }''',
    '''function ttsLang() { if (S.region === "es") return "fr-FR"; try { const v = canSpeak && vxRank("es")[0]; if (v && vxReg(v) > 0) return v.lang; } catch (e) {} return "fr-CA"; }''')
rep('''function regLang() { return S.region === "es" ? "es-ES" : "es-US"; }''', '''function regLang() { return S.region === "es" ? "fr-FR" : "fr-CA"; }''')
rep('''b.textContent = a[0] === "es-419" ? "LatAm" : a[3]; b.setAttribute("aria-label", "Spanish variety: " + a[2] + ". Tap to switch between Spain and Latin America.");''',
    '''b.textContent = a[0] === "fr-CA" ? "QC" : "FR"; b.setAttribute("aria-label", "French variety: " + a[2] + ". Tap to switch between France and Québec.");''')
# voices: the target-language key stays "es" inside the engine; the device voices it matches are French
rep('''const VX_LATAM = /^es[-_](MX|US|419|CO|PA|AR|CL|PE|VE|EC|CR|DO|PR|CU|GT|HN|SV|NI|BO|PY|UY)/i;''', '''const VX_LATAM = /^fr[-_](CA)/i;''')
rep('''    if (S.region === "es") return /^es[-_]ES/i.test(l) ? 40 : 0;
    if (S.accent && S.accent !== "es-419" && new RegExp("^es[-_]" + S.accent.slice(3) + "\\\\b", "i").test(l)) return 44;
    return /^es[-_](US|MX|419)/i.test(l) ? 40 : VX_LATAM.test(l) ? 36 : 0;''',
    '''    if (S.region !== "latam") return /^fr[-_]FR/i.test(l) ? 40 : /^fr[-_](BE|CH)/i.test(l) ? 20 : 0;
    return /^fr[-_]CA/i.test(l) ? 44 : 0;''')
rep('''const vxRegOk = (v) => !v || !/^es/i.test(v.lang || "") || vxReg(v) > 0;''', '''const vxRegOk = (v) => !v || !/^fr/i.test(v.lang || "") || vxReg(v) > 0;''')
rep('''const all = speechSynthesis.getVoices().filter((v) => new RegExp("^" + lang, "i").test(v.lang));''',
    '''const all = speechSynthesis.getVoices().filter((v) => new RegExp("^" + (lang === "es" ? "fr" : lang), "i").test(v.lang));''')
# Whisper hears French
s = s.replace('fd.append("language", "es");', 'fd.append("language", "fr");')
# the language attribute on Spanish (now French) text
s = s.replace(' lang="es"', ' lang="fr"').replace(' lang=\\"es\\"', ' lang=\\"fr\\"')
open(p, "w", encoding="utf-8").write(s)
print("language pack applied" if s != n0 else "language pack: already current")

# 4. French letters in word patterns, and French function words for telling French from English.
s = open(p, encoding="utf-8").read(); n1 = s
FR = "àâçèêëîïôûùœæ"
for cls in ("a-záéíóúüñ", "a-záéíóúñü", "a-záéíóúñ"):
    s = re.sub(re.escape(cls) + "(?!" + FR[0] + ")", cls + FR, s)
OLD_ES_W = '''const ES_W = /\\b(el|la|los|las|que|de|del|es|y|en|un|una|unos|unas|por|para|con|muy|bien|yo|tú|usted|qué|cómo|está|son|hola|gracias|se|lo|le|les|me|te|nos|mi|tu|su|al|ha|he|has|han|hay|no|sí|pero|como|más|este|esta|ya|nunca|todavía|ayer|hoy)\\b/gi;'''
NEW_ES_W = '''const ES_W = /(?<![\\p{L}])(le|la|les|un|une|des|du|de|et|est|sont|suis|je|j|tu|il|elle|nous|vous|ils|elles|on|ce|c|ces|cet|cette|ne|n|pas|que|qu|qui|avec|pour|dans|sur|au|aux|mon|ma|mes|ton|ta|tes|son|sa|ses|très|bien|oui|non|merci|bonjour|salut|l|d|s|m|t|y|en|mais|ou|où|aussi|ici|voilà|c'est|il y a|ça|chez|leur|leurs|notre|votre)(?![\\p{L}])/giu;'''
if OLD_ES_W in s: s = s.replace(OLD_ES_W, NEW_ES_W)
OLD_LO = '''    if (/[áéíóúñ]/i.test(t) || /(ción|ciones|dad|dades|mente|encias?|ancias?|ismo|ías?|iones)\\b/i.test(t)) return "es";
    const ws = t.toLowerCase().match(/\\p{L}+/gu) || [];
    const esEnd = ws.filter((w) => /(os|as|o|a|ar|er|ir|ado|ido)$/.test(w) && w.length > 2).length;'''
NEW_LO = '''    if (/[àâçèéêëîïôûùœ]/i.test(t) || /\\b[cdjlmnst]['’][a-zàâéèêhiïîôuû]/.test(t) || /(eux|euse|ette|oir|aux|eau|ais|ait|aient|ons|ez)\\b/i.test(t)) return "es";
    const ws = t.toLowerCase().match(/\\p{L}+/gu) || [];
    const esEnd = ws.filter((w) => /(e|es|er|ez|ent|ais|ait|eau|eux|oi|ou)$/.test(w) && w.length > 2).length;'''
if OLD_LO in s: s = s.replace(OLD_LO, NEW_LO)
s = s.replace('''es = (t.match(ES_W) || []).length + (/[¿¡ñ]/.test(t) ? 2 : 0) + ((t.match(/[áéíóú]/gi) || []).length ? 0.5 : 0);''',
              '''es = (t.match(ES_W) || []).length + (/[çœ]|\\b[cdjlmnst]['’]/.test(t) ? 2 : 0) + ((t.match(/[àâèéêëîïôûù]/gi) || []).length ? 0.5 : 0);''')
open(p, "w", encoding="utf-8").write(s)
print("letters + French detection" + ("" if s != n1 else ": already current"))

# 5. Interface words: France is the default variety; Spanish labels in the lesson pages become French; DELE → DELF;
#    "Spanish" → "French" in what the learner reads and hears from the interface.
s = open(p, encoding="utf-8").read(); n2 = s
s = s.replace('S.region = S.region === "es" ? "es" : "latam";', 'S.region = S.region === "latam" ? "latam" : "es";')
LBL = {"(Errores comunes)": "(Erreurs fréquentes)", "(Dominio)": "(Maîtrise)", "(pruebas)": "(épreuves)", "(examen de prueba)": "(examen blanc)",
       "(conocimientos)": "(connaissances)", "(Vocabulario)": "(Vocabulaire)", "(Lectura)": "(Lecture)", "(Gramática)": "(Grammaire)",
       "(Explicación)": "(Explication)", "(Ejemplos)": "(Exemples)", "(Diálogos)": "(Dialogues)", "(Diálogo)": "(Dialogue)", "(Cómo decidir)": "(Comment choisir)"}
for a, b in LBL.items():
    s = s.replace('class="es">' + a, 'class="es">' + b)
s = s.replace('"Unidad " + (i + 1)', '"Unité " + (i + 1)').replace('"Unidad " + (ui + 1)', '"Unité " + (ui + 1)')
# whole words only, never inside identifiers or URLs
s = re.sub(r"(?<![\w/.-])DELE(?![\w/-])", "DELF", s)
s = re.sub(r"(?<![\w/.-])Spanish(?![\w/-])", "French", s)
s = re.sub(r"(?<![\w/.-])spanish(?![\w/_-])", "french", s)
s = s.replace("Instituto Cervantes", "France Éducation international")
open(p, "w", encoding="utf-8").write(s)
print("interface words" + ("" if s != n2 else ": already current"))

# 6. Speech: French voices read numbers, times and abbreviations themselves; the Spanish number-to-words and
#    Spanish abbreviation rules must not touch French text (they said «veintiún ans»).
s = open(p, encoding="utf-8").read(); n3 = s
s = s.replace("  function numsEs(x) {\n", "  function numsEs(x) { return x; /* Route DELF: French voices read numbers themselves */\n", 1) if "Route DELF: French voices read numbers" not in s else s
s = s.replace("  function ttsSay(x, L) {\n", "  function ttsSay(x, L) { if (L === \"es\") return x; /* Route DELF: no Spanish speech rules on French text */\n", 1) if "no Spanish speech rules on French" not in s else s
open(p, "w", encoding="utf-8").write(s)
print("speech rules" + ("" if s != n3 else ": already current"))

# 7. Modules whose content is still Spanish show «Coming in French» instead of Spanish material, until their
#    French content is written (FRENCH_PORT.md lists them). Lessons, Mastery, Check yourself, the A1 exam guide,
#    flashcards of the lessons, Profe's chat, progress and settings stay open.
s = open(p, encoding="utf-8").read(); n4 = s
GUARD = '''    if (window.__frSoon && window.__frSoon(h)) return; /* ==FR-SOON== */
'''
if "==FR-SOON==" not in s:
    a = s.find("  function route0() {\n")
    b = s.find("\n", s.find('const sh = document.getElementById("sheet")', a)) + 1
    s = s[:b] + GUARD + s[b:]
SOON = '''<script>/* ==FR-SOON-DEF== */
window.__frSoonRx = /^(leer-add|my-.*|verbos.*|verbo-\\d+|gramatica|g-[a-z]+|guias|guia-.*|recursos|esc|nivel|(a1|a2|b1|b2|c1|c2)-(mock|vocab|examen.*)|examenes|videos|video-.*|palabras?|palabra-.*|visual(\\/.*)?|sinonimos|wordbuilder(\\/.*)?|frases|chuletas|chuleta-.*|plan)$/;
window.__frSoon = function (h) {
  let soon = window.__frSoonRx.test(h);
  if (!soon && /^repaso-/.test(h)) soon = !/^repaso-(a1|a2|b1|b2|c1|c2|mine|u-.*)$/.test(h);
  if (!soon) return false;
  const app = document.getElementById("app");
  app.innerHTML = '<div class="stack fr-soon"><p class="eyebrow">Route DELF</p><h1>Coming in French</h1>' +
    '<p>This part of the app is being written in French. Until it is ready this page stays closed, so everything you study here is French.</p>' +
    '<p><b>Ready now:</b> the A1 lessons (vocabulary, grammar with the reasons, examples, dialogues and Mastery exercises), Read &amp; Listen, the Quick drill, Check yourself, the writing tasks, the lesson flashcards, the DELF A1 exam guide, and Profe’s chat, role-plays and translation.</p>' +
    '<p><a class="btn" href="#curso">Go to the lessons</a></p></div>';
  try { window.scrollTo(0, 0); } catch (e) {}
  return true;
};
</script>'''
if "FR-SOON-DEF" not in s:
    s = s.replace("<head>\n", "<head>\n" + SOON + "\n", 1)
elif SOON not in s:      # the list changed: a module was opened
    a = s.index("<script>/* ==FR-SOON-DEF== */"); b = s.index("</script>", a) + 9
    s = s[:a] + SOON + s[b:]
# the video call speaks Spanish lines of its own: off until it is translated
s = re.sub(r"const VC_FLAG = true;", "const VC_FLAG = false; /* Route DELF: calls are Spanish-only for now */", s)
open(p, "w", encoding="utf-8").write(s)
print("coming-soon guard" + ("" if s != n4 else ": already current"))

# 8. Greetings and tab eyebrows in French; levels with no units yet and today's plan are «coming»
s = open(p, encoding="utf-8").read(); n5 = s
s = s.replace('greet = hr < 12 ? "¡Buenos días!" : hr < 19 ? "¡Buenas tardes!" : "¡Buenas noches!";', 'greet = hr < 18 ? "Bonjour !" : "Bonsoir !";')
s = s.replace('sal = hr < 12 ? "¡Buenos días" : hr < 19 ? "¡Buenas tardes" : "¡Buenas noches"', 'sal = hr < 18 ? "Bonjour" : "Bonsoir"')
for a, b in (('"Tu ruta"', '"Ta route"'), ('"¡A practicar!"', '"On pratique !"'), ('"La biblioteca"', '"La bibliothèque"')):
    s = s.replace(a, b)
s = s.replace("|drill|plan)$/;", "|drill|plan|hoy|(a2|b1|b2|c1|c2)-u\\d+)$/;")
open(p, "w", encoding="utf-8").write(s)
print("greetings" + ("" if s != n5 else ": already current"))
s = open(p, encoding="utf-8").read(); s2 = s.replace("Palabra del día · Word of the day", "Mot du jour · Word of the day")
for a, b in (('"Leer y escuchar"', '"Lire et écouter"'), ('"Escribir"', '"Écrire"'), ('"Hablar"', '"Parler"')):
    s2 = s2.replace(a, b)
if s2 != s: open(p, "w", encoding="utf-8").write(s2)

# 9. Profe's brief: French varieties, a French home, French examples (the Spanish brief named Spain / Latin America).
s = open(p, encoding="utf-8").read(); n6 = s
s = s.replace('''const PV_HOME = { "es-ES": ["Sevilla", "España", "el gazpacho y el flamenco"], "es-MX": ["Guadalajara", "México", "los tacos y el mariachi"],
    "es-PA": ["la Ciudad de Panamá", "Panamá", "el sancocho y pasear por el Casco Viejo"], "es-CO": ["Medellín", "Colombia", "la bandeja paisa y la salsa"],
    "es-419": ["la Ciudad de Panamá", "Panamá", "el sancocho y pasear por el Casco Viejo"] };''',
 '''const PV_HOME = { "fr-FR": ["Lyon", "France", "la cuisine lyonnaise et les balades au bord du Rhône"], "fr-CA": ["Montréal", "Québec", "les festivals d'été et la poutine"],
    "es-ES": ["Lyon", "France", "la cuisine lyonnaise et les balades au bord du Rhône"], "es-419": ["Montréal", "Québec", "les festivals d'été et la poutine"] };''')
s = s.replace('''return a[0] === "es-ES" || a[0] === "es-419" ? "" : ''', '''return a[0] === "fr-FR" ? "" : ''')
s = s.replace("Use Latin American French. Talk about Panama only if the learner mentions it.", "Use standard French as spoken in " + "\" + (S.region === \"latam\" ? \"Québec\" : \"France\") + \". Talk about the learner's country only if they mention it.")
s = s.replace('''"Speak natural Latin American French with no simplification." : "Speak simple Latin American French for level "''', '''"Speak natural French with no simplification." : "Speak simple French for level "''')
s = s.replace('''" Use " + (es ? "Spain French" : "Latin American French (ustedes, not vosotros)") + accNote() + ".\\n"''', '''" Use " + (es ? "French from France" : "Québec French (mention the France word when it differs)") + accNote() + ".\\n"''')
s = s.replace('''"Variety: use " + (es ? "Peninsular French (vosotros, Spain vocabulary), mentioning Latin American alternatives when useful" : "Latin American French (ustedes, no vosotros; Latin American vocabulary such as carro, celular, manejar), mentioning Spain alternatives when useful") + accNote() + ".\\n"''',
              '''"Variety: use " + (es ? "French from France, mentioning Québec alternatives when useful" : "Québec French (fin de semaine, char, magasiner, courriel), giving the France word when it differs") + accNote() + ".\\n"''')
s = s.replace("The learner lives in Panama.\\n", "")
s = s.replace("(accents, gender, agreement, conjugation, ser/estar, por/para, subjunctive triggers)", "(accents, gender, agreement, conjugation, avoir or être in the passé composé, elision, subjunctive triggers)")
s = s.replace("«Try this one», «Here's another», «Your turn», «A ver esta», «Te toca»", "«Try this one», «Here's another», «Your turn», «À toi», «Essaie celle-ci»")
s = s.replace("including regional alternatives (carro/coche, ustedes/vosotros in Spain)", "including regional alternatives (week-end / fin de semaine, voiture / char, courriel / e-mail)")
s = s.replace("«¿En qué puedo ayudarte?» or «¿Cómo estás", "«Comment puis-je t'aider ?» or «Comment ça va")
s = s.replace("(for example «tía» for «día»)", "(for example «vers» for «vert»)")
open(p, "w", encoding="utf-8").write(s)
print("Profe brief" + ("" if s != n6 else ": already current"))
s = open(p, encoding="utf-8").read(); s2 = s.replace("French variety · Variedad", "French variety · Variété")
s2 = s2.replace('''"</li><li><b>You plural</b>: " + (S.region === "es" ? "vosotros (informal) and ustedes (formal)" : "ustedes only; vosotros tables are hidden") + "</li><li><b>Pronunciation</b>: " + (S.region === "es" ? "z and soft c sound like English th (distinción)" : "z and soft c sound like s (seseo)") + "</li><li><b>Profe</b> speaks, corrects and chooses words " + (S.accent === "es-419" ? "in neutral Latin American French" : "the way people do in " + accOf()[2]) + ", and the mic listens for " + (S.region === "es" ? "Spain" : "Latin American") + " French</li></ul>''',
 '''"</li><li><b>Words</b>: " + (S.region === "es" ? "France words (le week-end, la voiture, l'e-mail), with Québec ones mentioned" : "Québec words (la fin de semaine, le char, le courriel), with France ones mentioned") + "</li><li><b>Profe</b> speaks, corrects and chooses words the way people do in " + accOf()[2] + ", and the mic listens for " + (S.region === "es" ? "France" : "Québec") + " French</li></ul>''')
if s2 != s: open(p, "w", encoding="utf-8").write(s2)

# 10. The Spanish vocabulary themes (VOCAB) must not feed French levels; Profe's practice keeps only what is French now.
s = open(p, encoding="utf-8").read(); n7 = s
s = s.replace("COURSE.forEach((l) => { l.themes = VOCAB[l.id] || []; });", "COURSE.forEach((l) => { l.themes = l.themes || []; }); /* Route DELF: VOCAB is Spanish */")
CSS = '<style id="fr-hide">/* Route DELF: practice with no French content yet */ #tutor [data-act="pr-pat"], #tutor [data-act="pr-conj"], #tutor [data-act="pr-syn"], #tutor [data-act="pr-wb"], #tutor [data-act="pr-type"][data-v="sp"], .rd-addsm, .lh-my, .lh-addl, .lh-pills [data-v="mine"], a[href^="#palabra-"] { display: none !important }</style>'
if 'id="fr-hide"' not in s:
    s = s.replace("</head>", CSS + "\n</head>", 1)
elif CSS not in s:
    a = s.index('<style id="fr-hide">'); b = s.index("</style>", a) + 8
    s = s[:a] + CSS + s[b:]
open(p, "w", encoding="utf-8").write(s)
print("practice filter" + ("" if s != n7 else ": already current"))
