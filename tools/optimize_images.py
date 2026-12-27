#!/usr/bin/env python3 -I
"""Re-encode site images (A4). Originals live in reference/img-originals/ (gitignored, never published).

laid/<id>-<colour>.webp  -> 800w (<= 90 KB) plus laid/<id>-<colour>-400.webp (<= 35 KB)
other folders            -> re-encoded in place, capped at 1200 px wide, size-targeted to <= 100 KB
og-default.jpg           -> 1200x630 JPEG from the hero scene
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
    for f in sorted(os.listdir(os.path.join(IMG, "laid"))):
        if not f.endswith(".webp") or f.endswith("-400.webp"): continue
        im = source("laid", f)
        keep = os.path.join(ORIG, "laid", f)
        if os.path.getsize(keep) <= 90 * 1000 and im.width <= 800:
            # Already small (e.g. curved-*): size-targeting would inflate it, so keep the original bytes
            # and encode the 400w copy at a fixed quality instead of up to the 35 KB ceiling.
            shutil.copy2(keep, os.path.join(IMG, "laid", f)); a = os.path.getsize(keep)
            small = im.resize((400, round(im.height * 400 / im.width)), Image.LANCZOS)
            out = os.path.join(IMG, "laid", f[:-5] + "-400.webp")
            small.save(out, "WEBP", quality=80, method=6); b = os.path.getsize(out)
        else:
            a = enc(im, 800, 90, os.path.join(IMG, "laid", f))
            b = enc(im, 400, 35, os.path.join(IMG, "laid", f[:-5] + "-400.webp"))
        print(f, a // 1024, b // 1024)
    for folder in ("onsite", "stock", "generated", "scenes"):
        for f in sorted(os.listdir(os.path.join(IMG, folder))):
            if not f.endswith(".webp"): continue
            cur = os.path.join(IMG, folder, f)
            if os.path.getsize(cur) <= 100 * 1000 and not os.path.exists(os.path.join(ORIG, folder, f)): continue
            im = source(folder, f)
            print(folder, f, enc(im, 1200, 100, cur, q_start=80, q_min=50) // 1024)
    hero = source("scenes", "hero.webp")
    w, h = hero.size; nh = round(w * 630 / 1200)
    top = max(0, (h - nh) // 2)
    og = hero.crop((0, top, w, top + nh)).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(IMG, "og-default.jpg"), "JPEG", quality=82, optimize=True, progressive=True)

if __name__ == "__main__": sys.exit(main())
