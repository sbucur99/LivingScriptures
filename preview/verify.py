#!/usr/bin/env python3
"""Check a served preview file by file: python3 preview/verify.py URL [BUILT_FOLDER]
Compares every file with preview-files.json and checks file types and that audio can seek."""
import concurrent.futures as cf, hashlib, json, pathlib, sys, time, urllib.request
url = sys.argv[1].rstrip("/") + "/"
def get(rel, **h):
    r = urllib.request.urlopen(urllib.request.Request(url + rel, headers=h), timeout=60); return r, r.read()
local = pathlib.Path(sys.argv[2], "preview-files.json").read_text() if len(sys.argv) > 2 else None
for n in range(12):
    try:
        listing = get("preview-files.json?" + str(time.time()))[1].decode()
        if local in (None, listing): break
    except Exception as e: listing = None; print("waiting:", e)
    time.sleep(10)
else: raise SystemExit("FAIL the new copy never came up")
want = json.loads(listing)
TYPES = {"html": "text/html", "js": "javascript", "webp": "image/webp", "png": "image/png", "mp3": "audio/", "json": "json"}
def one(kv):
    rel, sha = kv
    for n in range(3):
        try:
            r, b = get(rel); t = r.headers.get("content-type", ""); x = rel.rsplit(".", 1)[-1]
            if hashlib.sha256(b).hexdigest() != sha: e = "wrong content"
            elif x in TYPES and TYPES[x] not in t: e = "wrong type " + t
            else: return None
        except Exception as q: e = str(q)
        time.sleep(3)
    return f"{rel}: {e}"
with cf.ThreadPoolExecutor(8) as ex: bad = [b for b in ex.map(one, want.items()) if b]
mp3 = next(f for f in want if f.endswith(".mp3")); r, b = get(mp3, Range="bytes=100-199")
if r.status != 206 or len(b) != 100: bad.append("audio cannot seek")
print("\n".join(bad)); print(f"{len(want) - len(bad)} of {len(want)} files correct at {url}"); sys.exit(1 if bad else 0)
