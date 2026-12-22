#!/bin/sh
# Route DELF: run after ANY change to the page (a tools/patch_*.py, sync_profe.py, or French content).
# build.py writes the French course; langpack.py re-applies the French language pack (both are re-runnable).
set -e
cd "$(dirname "$0")/../.."
python3 tools/fr/build.py index.html
python3 tools/fr/langpack.py index.html
