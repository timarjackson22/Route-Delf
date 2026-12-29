# The Android app of Route DELF is its own app (android/, package app.routedelf): its download, its updates and the names of the files it saves
s = s.replace("https://github.com/timarjackson22/Ruta-dele/releases/download/apk/ruta-dele.apk", "https://github.com/timarjackson22/Route-Delf/releases/download/apk/route-delf.apk")
s = s.replace("https://api.github.com/repos/timarjackson22/Ruta-dele/releases/tags/apk", "https://api.github.com/repos/timarjackson22/Route-Delf/releases/tags/apk")
for _n in ("autobackup.json", "daily.ics", "curriculum.xlsx", "curriculum-audit.json"): s = s.replace('"ruta-dele-' + _n + '"', '"route-delf-' + _n + '"')
s = s.replace('crSave("ruta-dele-" + what', 'crSave("route-delf-" + what')
s = s.replace("(ruta-dele-autobackup.json)", "(route-delf-autobackup.json)")
sub('(j.assets || []).find((x) => /\\.apk$/.test(x.name))', '(j.assets || []).find((x) => x.name === "route-delf.apk")')
