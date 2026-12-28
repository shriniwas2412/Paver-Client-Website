#!/usr/bin/env python3 -I
"""Re-encode site images (A4). Originals live in reference/img-originals/ (gitignored, never published).

laid/<id>-<colour>.webp  -> the 800x1000 product pictures (made in the 3D scene) stay as they are; this makes their small copies,
                            <name>-400.webp (<= 35 KB) and <name>-600.webp (<= 62 KB), when they are missing or older
other folders            -> re-encoded in place, capped at 1200 px wide, size-targeted to <= 100 KB
Not touched: real/ (edited copies of our own photos), build/ (the scroll scene), og-default.jpg and og-hindi.jpg (share pictures).
Run from the repo root:  python3 -I tools/optimize_images.py
"""
import os, shutil, subprocess, sys, tempfile
from PIL import Image

IMG, ORIG = "assets/img", "reference/img-originals"
CWEBP = shutil.which("cwebp") or "/usr/local/bin/cwebp"

def enc(im, w, limit_kb, out, q_start=None, q_min=None):
    """Resize to at most w px wide, then let cwebp hit the size target (-size)."""
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t: tmp = t.name
    im.save(tmp)
    try:
        for target in (limit_kb * 1000, limit_kb * 900, limit_kb * 800):   # -size can overshoot on noisy textures
            subprocess.run([CWEBP, "-quiet", "-size", str(target), "-m", "4", "-sns", "70", "-f", "40", tmp, "-o", out], check=True)
            if os.path.getsize(out) <= limit_kb * 1000: break
    finally: os.remove(tmp)
    return os.path.getsize(out)

def source(folder, f):
    keep = os.path.join(ORIG, folder, f)
    cur = os.path.join(IMG, folder, f)
    if not os.path.exists(keep):
        os.makedirs(os.path.dirname(keep), exist_ok=True); shutil.copy2(cur, keep)
    return Image.open(keep).convert("RGB")

def main():
    laid = os.path.join(IMG, "laid")
    for f in sorted(os.listdir(laid)):
        if not f.endswith(".webp") or f.endswith(("-400.webp", "-600.webp")): continue
        big = os.path.join(laid, f)
        for w, limit in ((400, 35), (600, 62)):
            out = big[:-5] + f"-{w}.webp"
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(big): continue
            print(f, w, enc(Image.open(big).convert("RGB"), w, limit, out) // 1024)
    for folder in ("onsite", "stock", "generated", "scenes"):
        for f in sorted(os.listdir(os.path.join(IMG, folder))):
            if not f.endswith(".webp"): continue
            cur = os.path.join(IMG, folder, f)
            if os.path.getsize(cur) <= 100 * 1000 and not os.path.exists(os.path.join(ORIG, folder, f)): continue
            im = source(folder, f)
            print(folder, f, enc(im, 1200, 100, cur, q_start=80, q_min=50) // 1024)

if __name__ == "__main__": sys.exit(main())
