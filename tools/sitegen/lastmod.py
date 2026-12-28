"""Per-page modified dates. A page's date changes only when its content changes.

Run after every page and sitemap.xml are written. For each built HTML page it hashes the content
(with the date fields blanked), compares with tools/lastmod.json, and keeps the stored date when
the hash is unchanged (today's date otherwise). The date is then written into the footer
"Page updated" line, any Article dateModified, and the page's <lastmod> in sitemap.xml.
"""
import hashlib, json, os, re
from .config import SITE_URL, TODAY

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STORE = os.path.join(ROOT, "tools", "lastmod.json")
SKIP = {"assets", "docs", "tests", "src", "tools", "reference", "node_modules"}
DATE = r"\d{4}-\d{2}-\d{2}"
FIELDS = [re.compile(r"(Page updated )" + DATE), re.compile(r"(पेज अपडेट: )" + DATE), re.compile(r'("dateModified": ?")' + DATE)]
MONTHS = {"Page updated ": "January February March April May June July August September October November December".split(),
          "पेज अपडेट: ": "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split()}
def _visible(html, date):
    """Write the footer date in words, for example 28 December 2026."""
    y, m, d = date.split("-")
    for label, names in MONTHS.items(): html = re.sub(label + DATE, f"{label}{int(d)} {names[int(m) - 1]} {y}", html)
    return html
ASSET_VER = re.compile(r"(\?v=)[0-9a-f]+")   # cache-busting hash of css/js: a script or style change is not a content change

def _pages():
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and (dirpath != ROOT or d not in SKIP or d == "tools"))   # hi/tools/ is a page, tools/ holds the generator
        if dirpath == os.path.join(ROOT, "tools"): dirs[:] = [d for d in dirs if d == "paver-calculator"]
        for f in files:
            if f.endswith(".html") and (dirpath != ROOT or f in ("index.html", "404.html")) and (dirpath != os.path.join(ROOT, "tools") ):
                yield os.path.join(dirpath, f)

def apply_lastmod():
    try: store = json.load(open(STORE))
    except (OSError, ValueError): store = {}
    out, dates = {}, {}
    for path in _pages():
        rel = os.path.relpath(path, ROOT)
        html = open(path, encoding="utf-8").read()
        norm = html
        for rx in FIELDS: norm = rx.sub(r"\1DATE", norm)
        norm = ASSET_VER.sub(r"\1", norm)
        h = hashlib.sha256(norm.encode()).hexdigest()[:16]
        old = store.get(rel)
        date = old["date"] if old and old["hash"] == h else TODAY
        out[rel] = {"hash": h, "date": date}
        new = html
        for rx in FIELDS: new = rx.sub(r"\g<1>" + date, new)
        new = _visible(new, date)
        if new != html: open(path, "w", encoding="utf-8").write(new)
        url = rel[:-len("index.html")] if rel.endswith("index.html") else rel
        dates[url] = date
    with open(STORE, "w") as f: json.dump(dict(sorted(out.items())), f, indent=1, ensure_ascii=False); f.write("\n")
    sm = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(sm):
        xml = open(sm, encoding="utf-8").read()
        def fix(m):
            return f"<loc>{m.group(1)}</loc><lastmod>{dates.get(m.group(1)[len(SITE_URL):], m.group(2))}</lastmod>"
        new = re.sub(r"<loc>([^<]+)</loc><lastmod>(" + DATE + r")</lastmod>", fix, xml)
        if new != xml: open(sm, "w", encoding="utf-8").write(new)
