#!/usr/bin/env python3
"""Download Publish #76 index.html + binary assets from the public door and verify sha256.
Assets are not in git (binary/size); run first in any cloud session.
Never commit fetched assets/ (gitignored)."""
import hashlib, pathlib, re, sys, urllib.request
BASE="https://the-living-scriptures.pages.dev/"
root=pathlib.Path(__file__).resolve().parent
rows=[l.rstrip("\n").split("\t") for l in (root/"ASSETS-MANIFEST.tsv").read_text().splitlines()[1:] if l.strip()]

# index.html (5.7 MB game code) also fetched: too large for initial repo upload.
# Served copy = baseline + 214 B Cloudflare analytics beacon before </body>; strip + verify.
INDEX_SHA="d1ed9ec0f7189bce5eff0eba750287ed38df53dff786e02b324bd1a83087e497"
INDEX_SIZE=5701303
dest=root/"index.html"
if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest()==INDEX_SHA:
    print("index.html: already-good")
else:
    data=urllib.request.urlopen(BASE+"index.html",timeout=60).read()
    data=re.sub(rb"<!-- Cloudflare Pages Analytics -->.*?</script><!-- Cloudflare Pages Analytics -->",b"",data,flags=re.S)
    if len(data)!=INDEX_SIZE or hashlib.sha256(data).hexdigest()!=INDEX_SHA:
        print("FAIL verify index.html",len(data),INDEX_SIZE); sys.exit(1)
    dest.write_bytes(data); print("index.html: downloaded, beacon stripped, sha256 verified")
ok=skip=fail=0
for rel,size,sha in rows:
    dest=root/rel
    if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest()==sha:
        skip+=1; continue
    dest.parent.mkdir(parents=True,exist_ok=True)
    try:
        data=urllib.request.urlopen(BASE+rel,timeout=60).read()
    except Exception as e:
        print("FAIL download",rel,e); fail+=1; continue
    if len(data)!=int(size) or hashlib.sha256(data).hexdigest()!=sha:
        print("FAIL verify",rel,len(data),size); fail+=1; continue
    dest.write_bytes(data); ok+=1
print(f"assets: downloaded {ok}, already-good {skip}, failed {fail}, total {len(rows)}")
sys.exit(1 if fail else 0)
