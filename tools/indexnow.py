#!/usr/bin/env python3 -I
"""Tell Bing (and other IndexNow engines) which pages changed. Run after a push, once the
"Publish site" action has finished:

    python3 -I tools/indexnow.py              # pages whose date in tools/lastmod.json is today
    python3 -I tools/indexnow.py 2026-11-26   # pages changed on or after that date
    python3 -I tools/indexnow.py --all        # every page in sitemap.xml
    python3 -I tools/indexnow.py --dry-run    # show the URLs without sending

Bing is the index behind ChatGPT search, so fresh Bing data matters for AI answers.
Google does not use IndexNow; it reads sitemap.xml through Search Console.
"""
import datetime, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.dont_write_bytecode = True
from sitegen.config import INDEXNOW_KEY, SITE_URL  # noqa: E402

ENDPOINT = "https://api.indexnow.org/indexnow"

def page_url(rel):
    """'about/index.html' -> SITE_URL + 'about/'; 'index.html' -> SITE_URL."""
    return SITE_URL + rel[: -len("index.html")] if rel.endswith("index.html") else SITE_URL + rel

def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    if not INDEXNOW_KEY:
        print("INDEXNOW_KEY is empty in tools/sitegen/config.py: skipping."); return
    sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    listed = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
    if args and args[0] == "--all":
        urls = sorted(listed)
    else:
        since = args[0] if args else datetime.date.today().isoformat()
        dates = json.load(open(os.path.join(ROOT, "tools", "lastmod.json"), encoding="utf-8"))
        urls = sorted(u for u in (page_url(rel) for rel, v in dates.items() if v["date"] >= since) if u in listed)
    if not urls:
        print("No changed pages to send."); return
    print(f"{len(urls)} URL(s):"); [print("  " + u) for u in urls]
    if dry: return
    host = re.match(r"https?://([^/]+)", SITE_URL).group(1)
    body = json.dumps({"host": host, "key": INDEXNOW_KEY, "keyLocation": SITE_URL + INDEXNOW_KEY + ".txt", "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow answered", r.status, "(200 or 202 means accepted)")
    except urllib.error.HTTPError as err:
        hint = {403: "the key file is not live yet: wait for the Publish site action, then retry",
                422: "a URL does not match the host or key location", 429: "too many requests: try later"}.get(err.code, "")
        sys.exit(f"IndexNow answered {err.code}. {hint}")

if __name__ == "__main__":
    main(sys.argv[1:])
