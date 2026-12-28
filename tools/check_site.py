#!/usr/bin/env python3
"""Read-only checker for the built Satyam Pavers site (task A0).

Run from anywhere:  python3 tools/build.py && python3 tools/check_site.py

Walks every built index.html (plus 404.html) and prints one line per problem:
    FAIL <path>: <message>     (exit code 1 if any FAIL)
    WARN <path>: <message>     (never changes the exit code)
It never writes to the site.
"""
import difflib
import json
import re
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlparse

ROOT = Path(__file__).resolve().parent.parent
SELF = Path(__file__).resolve()
SKIP_DIRS = {".git", ".claude", "node_modules", "tests", "src", "docs", "__pycache__"}
SKIP_EXT_DIRS = {"assets", "reference"}  # never contain built pages

HTML_MAX_KB = 90
IMG_MAX_KB = 120
SIM_WARN = 0.70
TITLE_MAX = 65
DESC_MIN, DESC_MAX = 110, 165

# Forbidden strings are assembled from pieces so this file never trips its own scan.
_FORMER = "Hoshang" + "abad"
_FORMER_HI = "होशंग" + "ाबाद"
FORBIDDEN = [
    ("rupee sign", re.compile("₹")),
    ("Rs followed by a digit", re.compile(r"\bRs\.?\s*\d")),
    ("INR", re.compile(r"\bIN" + "R\\b")),
    ("price in rupees", re.compile(r"\d\s*(?:rupees?|रुपय[ेा]?|रु\.)\b|(?:rupees?|रुपय[ेा]?)\s*\d", re.I)),
    ("per sq ft rate", re.compile(r"(?:[₹]|\bRs\.?)\s*[\d,.]+\s*(?:/|per)\s*sq", re.I)),
    ("former town name (Latin)", re.compile(_FORMER, re.I)),
    ("former town name (Devanagari)", re.compile(_FORMER_HI)),
    ("AI attribution phrase", re.compile("Co-Authored-" + "By|Generated " + "with", re.I)),
    ("Claude/Anthropic mention", re.compile("Cla" + "ude|Anthro" + "pic", re.I)),
    ("duplicated placeholder", re.compile(r"On request,\s*On request|पूछें,\s*पूछें")),
]

# Crawler user-agent names (robots.txt) are not attribution.
CRAWLER_UA = re.compile("Cla" + "ude-SearchBot|Cla" + "ude-User|Cla" + "udeBot|anthro" + "pic-ai", re.I)

# data-wa carries the WhatsApp id that site.js turns into a wa.me link; only the canonical id is allowed there.
PHONE_CANON = ["+91 91711 10110", "wa.me/919171110110", 'data-wa="919171110110"', '"wa":"919171110110"']
# Enquiries are on WhatsApp only (owner, 28 Dec 2026): no call links, call-back forms or phone fields in the structured data.
CALL_LINK = re.compile(r'href="tel:|data-kind="callback"|"telephone"\s*:|\bcall me back\b|\bprefer to call\b|कॉल करें|फ़ोन कर|फ़ोन कीजिए', re.I)
PHONE_LIKE = re.compile(r"(?<![\d.])(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)")

fails, warns = [], []


def fail(path, msg): fails.append((str(path), msg))
def warn(path, msg): warns.append((str(path), msg))
def rel(p): return p.relative_to(ROOT).as_posix()


class Page(HTMLParser):
    VOID_SKIP = {"script", "style", "noscript", "svg", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h1 = 0
        self.ids = []
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.canonical = None
        self.jsonld = []
        self._in_ld = False
        self._ld_buf = ""
        self.links = []   # (kind, url)
        self.images = []  # attrs dicts
        self.main = []
        self._skip = 0
        self._stack_main = 0
        self.has_main = False
        self._chrome = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1": self.h1 += 1
        if a.get("id"): self.ids.append(a["id"])
        if tag == "title": self._in_title = True
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta[k] = a.get("content", "")
            if k in ("og:image", "twitter:image") and a.get("content"): self.links.append(("meta", a["content"]))
        if tag == "link":
            if "canonical" in (a.get("rel") or "").split(): self.canonical = a.get("href")
            if a.get("href") and (a.get("rel") or "") != "canonical":  # hreflang alternates must resolve too
                self.links.append(("link", a["href"]))
        if tag == "script":
            if a.get("type") == "application/ld+json":
                self._in_ld, self._ld_buf = True, ""
            elif a.get("src"): self.links.append(("script", a["src"]))
        if tag == "a" and a.get("href"): self.links.append(("a", a["href"]))
        if tag == "img":
            self.images.append(a)
            if a.get("src"): self.links.append(("img", a["src"]))
            for u in re.split(r"\s*,\s*", a.get("srcset", "")):
                if u.strip(): self.links.append(("img", u.split()[0]))
        if tag == "source":
            for u in re.split(r"\s*,\s*", a.get("srcset", "")):
                if u.strip(): self.links.append(("img", u.split()[0]))
        if tag == "main": self.has_main = True; self._stack_main += 1
        if tag in self.VOID_SKIP: self._skip += 1
        if tag in ("nav", "header", "footer"): self._chrome += 1

    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.jsonld.append(self._ld_buf)
        if tag == "main": self._stack_main -= 1
        if tag in self.VOID_SKIP and self._skip: self._skip -= 1
        if tag in ("nav", "header", "footer") and self._chrome: self._chrome -= 1

    def handle_data(self, data):
        if self._in_title: self.title += data
        if self._in_ld: self._ld_buf += data
        elif not self._skip and not self._chrome and self._stack_main: self.main.append(data)


def find_pages():
    pages = []
    for p in sorted(ROOT.rglob("*.html")):
        parts = set(p.relative_to(ROOT).parts[:-1])
        if parts & SKIP_DIRS or (parts & SKIP_EXT_DIRS and p.parent == ROOT / "assets"):
            continue
        r = p.relative_to(ROOT).parts
        if r[0] in SKIP_EXT_DIRS: continue
        if p.name == "index.html" or r == ("404.html",):
            pages.append(p)
    return pages


def page_url(p, site):
    r = rel(p)
    return site + ("" if r == "index.html" else r[:-len("index.html")])


def resolve(page, url, site):
    """Return the on-disk Path an internal URL points at, or None if external/ignorable."""
    url = url.strip()
    if not url or url.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "sms:", "whatsapp:")):
        return None
    url, _ = urldefrag(url)
    if url.startswith(site): url = url[len(site):]; base = ROOT
    elif re.match(r"^[a-z][a-z0-9+.-]*:|^//", url, re.I): return None
    elif url.startswith("/"):
        base = ROOT
        pre = urlparse(site).path  # site is served under a sub-path (GitHub Pages project site)
        url = (url[len(pre) - 1:] if pre.endswith("/") and url.startswith(pre) else url).lstrip("/")
    else: base = page.parent
    url = unquote(urlparse(url).path)
    if url == "": return base if base != page.parent else page
    t = (base / url).resolve()
    if url.endswith("/") or t.is_dir(): t = t / "index.html"
    return t


def group_of(p):
    r = rel(p).split("/")
    lead = "hi/" if r[0] == "hi" else ""
    r = r[1:] if lead else r
    if r[0] == "index.html": return lead + "home"
    d = r[0]
    return lead + ("towns" if d.startswith("paver-blocks-") else d)


def main_words(parser):
    return re.sub(r"\s+", " ", " ".join(parser.main)).strip().split(" ")


def scan_forbidden():
    targets = [(p, p.read_text(encoding="utf-8", errors="ignore")) for p in find_pages()]
    ll = ROOT / "llms.txt"
    if ll.exists(): targets.append((ll, ll.read_text(encoding="utf-8", errors="ignore")))
    for p in sorted((ROOT / "tools").rglob("*")):
        if p.is_file() and p.resolve() != SELF and "__pycache__" not in p.parts \
                and p.suffix in (".py", ".html", ".js", ".json", ".txt", ".md", ".css", ""):
            targets.append((p, p.read_text(encoding="utf-8", errors="ignore")))
    seen = set()
    for p, text in targets:
        if p in seen: continue
        seen.add(p)
        for label, rx in FORBIDDEN:
            scan = CRAWLER_UA.sub(" ", text) if label.startswith("Claude") else text
            hits = list(rx.finditer(scan))
            if hits:
                m = hits[0]
                line = text.count("\n", 0, m.start()) + 1
                fail(rel(p), f"forbidden: {label} ({len(hits)}x, first at line {line}: {m.group(0)!r})")
        if p.suffix == ".html" or p.name == "llms.txt":
            m = CALL_LINK.search(text)
            if m: fail(rel(p), f"offers a phone call; the site is WhatsApp only: {m.group(0)!r}")
            rest = text
            for c in PHONE_CANON: rest = rest.replace(c, " ")
            rest = re.sub(r"https?://[^\s\"'<>]+", " ", rest)  # long URLs hold ids, not phones
            for m in PHONE_LIKE.finditer(rest):
                fail(rel(p), f"phone number in a non-canonical format: {m.group(0)!r}")


def main():
    t0 = time.time()
    pages = find_pages()
    home = ROOT / "index.html"
    m = re.search(r'<link rel="canonical" href="([^"]+)"', home.read_text(encoding="utf-8"))
    site = m.group(1) if m else ""
    parsed, titles, descs, heavy = {}, {}, {}, {}

    for p in pages:
        r = rel(p)
        raw = p.read_text(encoding="utf-8")
        pr = Page(); pr.feed(raw); parsed[p] = pr
        is404 = r == "404.html"
        if pr.h1 != 1: fail(r, f"expected exactly one H1, found {pr.h1}")
        twice = sorted({i for i in pr.ids if pr.ids.count(i) > 1})
        if twice: fail(r, f"the same id is used twice: {', '.join(twice)}")
        t = re.sub(r"\s+", " ", pr.title).strip()
        d = pr.meta.get("description", "").strip()
        if not t: fail(r, "missing title")
        else:
            if len(t) > TITLE_MAX: fail(r, f"title is {len(t)} characters (max {TITLE_MAX}): {t}")
            if not is404: titles.setdefault(t, []).append(r)
        if not d: fail(r, "missing meta description")
        else:
            if not is404 and not DESC_MIN <= len(d) <= DESC_MAX: fail(r, f"meta description is {len(d)} characters (need {DESC_MIN}-{DESC_MAX})")
            if not is404: descs.setdefault(d, []).append(r)
        if not is404:
            if not pr.canonical: fail(r, "missing canonical")
            elif r.endswith("/spec/index.html") and r.startswith("products/"):   # A18 print sheet: canonical is the product page
                if pr.canonical != page_url(p.parent.parent / "index.html", site): fail(r, f"spec sheet canonical {pr.canonical} should be the product page")
            elif pr.canonical != page_url(p, site): fail(r, f"canonical {pr.canonical} != own URL {page_url(p, site)}")
        for i, blob in enumerate(pr.jsonld, 1):
            try: json.loads(blob)
            except ValueError as e: fail(r, f"JSON-LD block {i} does not parse: {e}")
        seen = set()
        for kind, url in pr.links:
            tgt = resolve(p, url, site)
            if tgt is None or (kind, url) in seen: continue
            seen.add((kind, url))
            if not tgt.exists(): fail(r, f"broken internal {kind}: {url}")
        for im in pr.images:
            src = im.get("src", "?")
            for attr in ("alt", "width", "height"):
                if attr not in im: fail(r, f"<img {src}> missing {attr}")
        if len(raw.encode()) > HTML_MAX_KB * 1024:
            warn(r, f"HTML is {len(raw.encode()) // 1024} KB (budget {HTML_MAX_KB} KB)")
        for kind, url in pr.links:
            if kind == "img":
                tgt = resolve(p, url, site)
                if tgt and tgt.is_file() and tgt.stat().st_size > IMG_MAX_KB * 1024:
                    heavy.setdefault(tgt, set()).add(r)

    for label, d in (("title", titles), ("meta description", descs)):
        for text, where in d.items():
            if len(where) > 1: fail(", ".join(where), f"duplicate {label}: {text[:80]}")

    for img, used in sorted(heavy.items()):
        warn(rel(img), f"image is {img.stat().st_size // 1024} KB (budget {IMG_MAX_KB} KB), used on {len(used)} page(s)")

    # sitemap vs built pages
    sm = ROOT / "sitemap.xml"
    if not sm.exists(): fail("sitemap.xml", "missing")
    else:
        urls = set(re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8")))
        built = {page_url(p, site) for p in pages if rel(p) != "404.html" and not rel(p).endswith("/spec/index.html")}   # print sheets are not in the sitemap
        for u in sorted(built - urls): fail("sitemap.xml", f"built page missing from sitemap: {u}")
        for u in sorted(urls - built): fail("sitemap.xml", f"sitemap URL has no built page: {u}")

    scan_forbidden()

    # duplicate-content check within groups
    groups = {}
    for p in pages:
        if rel(p) != "404.html" and not rel(p).endswith("/spec/index.html"): groups.setdefault(group_of(p), []).append(p)   # print sheets share one template by design
    for g, ps in groups.items():
        words = {p: main_words(parsed[p]) for p in ps}
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                a, b = words[ps[i]], words[ps[j]]
                if len(a) < 40 or len(b) < 40: continue
                sm_ = difflib.SequenceMatcher(None, a, b, autojunk=False)
                if sm_.real_quick_ratio() < SIM_WARN or sm_.quick_ratio() < SIM_WARN: continue
                ratio = sm_.ratio()
                if ratio > SIM_WARN:
                    warn(f"{rel(ps[i])} ~ {rel(ps[j])}", f"main-text similarity {ratio:.2f} (group {g}, warn above {SIM_WARN})")

    # inbound internal link counts (informational)
    inbound = {p: 0 for p in pages}
    for p in pages:
        targets = set()
        for kind, url in parsed[p].links:
            if kind == "a":
                t = resolve(p, url, site)
                if t in inbound and t != p: targets.add(t)
        for t in targets: inbound[t] += 1

    for path, msg in fails: print(f"FAIL {path}: {msg}")
    for path, msg in warns: print(f"WARN {path}: {msg}")
    low = sorted(inbound.items(), key=lambda kv: kv[1])[:5]
    print("\nLowest inbound-link counts: " + ", ".join(f"{rel(p)}={n}" for p, n in low))
    print(f"Checked {len(pages)} pages in {time.time() - t0:.1f}s: {len(fails)} failures, {len(warns)} warnings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
