#!/bin/sh
# Route DELF: run after ANY change to the page (a tools/patch_*.py, sync_profe.py, or French content).
# build.py writes the French course; langpack.py re-applies the French language pack; practice.py writes the A1 practice
# material (texts, tasks, role-plays, sentences) and the French half of the engine behind it (all three are re-runnable).
set -e
cd "$(dirname "$0")/../.."
python3 tools/fr/make_verbs.py
python3 tools/fr/make_papers.py
python3 tools/fr/build.py index.html
python3 tools/fr/langpack.py index.html
python3 tools/fr/practice.py index.html
node tools/fr/syntax.js index.html
