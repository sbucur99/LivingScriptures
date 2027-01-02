#!/usr/bin/env python3
"""Assemble the PREVIEW copy of this branch into a folder: python3 preview/build.py OUT
Reads the 215 manifest assets from the live site (read only) and checks each sha256; adds this
branch's index.html, assets/three.min.js and assets/boards. Nothing here is committed or sent to the live site."""
import concurrent.futures as cf, hashlib, json, pathlib, shutil, subprocess, sys, time
BASE = "https://the-living-scriptures.pages.dev/"
root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]).resolve(); assert not out.exists(), f"{out} already exists"
sha = lambda b: hashlib.sha256(b).hexdigest()

def get(row):
    rel, size, want = row; err = ""
    for n in range(4):
        try:
            b = subprocess.run(["curl", "-fsS", "-m", "60", BASE + rel], check=True, capture_output=True).stdout  # the site refuses Python's own downloader
            if len(b) == int(size) and sha(b) == want: return rel, b
            err = "fingerprint differs"
        except Exception as e: err = str(e)
        time.sleep(2 * (n + 1))
    raise SystemExit(f"FAIL {rel}: {err}")

rows = [l.split("\t") for l in (root / "ASSETS-MANIFEST.tsv").read_text().splitlines()[1:] if l.strip()]
with cf.ThreadPoolExecutor(8) as ex:
    for rel, b in ex.map(get, rows):
        p = out / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
own = subprocess.check_output(["git", "ls-files", "assets"], cwd=root, text=True).split()
for rel in own:
    p = out / rel; p.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(root / rel, p)

# Only the labels differ from the branch, so the preview cannot be mistaken for the real game.
s = (root / "index.html").read_bytes()
for a, b in ((b"<title>THE LIVING SCRIPTURES", b"<title>PREVIEW \xc2\xb7 THE LIVING SCRIPTURES"),
             (b'web-app-title" content="Living Scriptures"', b'web-app-title" content="LS Preview"'),
             (b"<title>", b'<meta name="robots" content="noindex,nofollow" />\n<title>')):
    assert 0 <= s.find(a) < s.index(b"</head>"), a; s = s.replace(a, b, 1)  # the page's own head only
# After a headset session, one line of numbers the tester can read back (preview copy only).
note = b"""<script>(function(){ var seen=null, el=null; setInterval(function(){ var V=window.VRHub, d=V&&V._diag, s=d&&d.speed; if(V&&V.presenting&&el){ el.remove(); el=null; } if(!s||V.presenting||d===seen)return; seen=d;
  el=document.createElement("div"); el.textContent="VR test: "+s.fps+" pictures a second, "+s.long+" long pauses in "+s.secs+" s, work "+s.script+" ms, lowest sharpness "+Math.round((s.scale||1)*100)+"%"+(s.live?"":" (fixed)")+(window.VRTwin?", new drawing "+(VRTwin.n>9&&VRTwin.want?"on":"off ("+(VRTwin.why||(VRTwin.n?"short":"never began"))+")"):"")+". Tap to close.";
  el.style.cssText="position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:99999;max-width:92vw;padding:10px 16px;border-radius:10px;background:#111d;color:#fff;font:16px sans-serif"; el.onclick=function(){ el.remove(); }; document.body.appendChild(el); },1000); })();</script>
"""
i = s.rindex(b"</body>"); s = s[:i] + note + s[i:]
(out / "index.html").write_bytes(s)
m = out / "assets/manifest.webmanifest"; j = json.loads(m.read_text()); j["name"] = "LS PREVIEW"; j["short_name"] = "LS Preview"
m.write_text(json.dumps(j))
files = sorted(str(p.relative_to(out)) for p in out.rglob("*") if p.is_file())
(out / "preview-files.json").write_text(json.dumps({f: sha((out / f).read_bytes()) for f in files}))
print(f"built {len(files)} files, {sum((out / f).stat().st_size for f in files) / 1e6:.1f} MB ({len(rows)} fetched, {len(own)} from the branch)")
