#!/usr/bin/env python3
"""Route DELF: are the library's videos (videos.py) still on YouTube and still allowed to play in other apps? Run by hand now and then (needs the network, about 20 s).
It asks YouTube's public oEmbed service: 200 = fine, 401 = the owner no longer allows it outside YouTube, 404 = gone. Take those lines out of videos.py, then rebuild."""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import videos
def ask(v):
    u = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote("https://www.youtube.com/watch?v=" + v[0], safe="")
    try: j = json.load(urllib.request.urlopen(u, timeout=20)); return v, 200, j["author_name"]
    except urllib.error.HTTPError as e: return v, e.code, ""
    except Exception as e: return v, 0, str(e)
L = videos.library()
with ThreadPoolExecutor(5) as ex: R = list(ex.map(ask, L))
bad = [r for r in R if r[1] != 200]
for v, code, why in bad: print(code or "no answer", v[0], v[1], v[3], "·", v[4], why)
print(len(R) - len(bad), "of", len(R), "videos play in other apps")
sys.exit(1 if bad else 0)
