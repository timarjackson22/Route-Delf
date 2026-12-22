"""Names used in the A1 material: a name is said back as written, never translated."""
NAMES = set("""Léa Daniel Rosa Karim Tom Mamadou Ibrahima Awa Nadia Hugo Victor Julie Paul Claire Marc Hélène Ana Marie Martin Sophie Camille Anna Luc Emma Théo Inès Omar Lucie Nina Sam Alex Louise Brown Dupont Roy Tremblay Diallo Moreau Petit Chloé Morgan Alicia Sandra Léo David Thomas
Paris Lyon Bordeaux Toulouse Nantes Bruxelles Dakar Saint Louis Tours Genève Montréal Québec Kingston Marseille Nice Lille Rennes Toronto Londres Madrid Berlin Rome Strasbourg Grenoble Antoine Hodan Fatou Leïla Éva Nora Gabriel Jean Tran""".split())

import os as _o, runpy as _r
for _lv in ("a2", "b1", "b2", "c1", "c2"):     # names of the levels above A1: NAMES in <lv>_words.py
    _f = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), _lv + "_words.py")
    if _o.path.exists(_f): NAMES |= set(_r.run_path(_f).get("NAMES", "").split())
