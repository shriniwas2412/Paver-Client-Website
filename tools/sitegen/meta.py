"""Non-page outputs: sitemap.xml, robots.txt, llms.txt, site.webmanifest and assets/js/data.js."""
import json, os
from .config import DOMAIN, INDEXNOW_KEY
from .config import addr_line, BRAND, CONTACT, EMAIL, LEGAL, LOCATIONS, PROJECTS, SITE_URL, TODAY
from .util import write
from .products import colours_of, FAQ, images_of, laid_colours, PRODUCTS
from .areas import HUB_SLUG, SERVICE_AREAS
from .uses import USES
from .guides import GUIDES
from .hindi import HI_IMG_NOTE, HI_NAMES, HI_PAIRS
from .util import e

def build_meta():
    urls = ([("", "1.0"), ("products/", "0.9")] + [("products/" + p["slug"] + "/", "0.8") for p in PRODUCTS] + [(l["slug"] + "/", "0.9") for l in LOCATIONS]
            + [("uses/", "0.8")] + [("uses/" + u["slug"] + "/", "0.8") for u in USES] + [(HUB_SLUG + "/", "0.8")] + [(a["slug"] + "/", "0.7") for a in SERVICE_AREAS] + [("guides/", "0.7")] + [(g["slug"] + "/", "0.7") for g in GUIDES]
            + [("tools/paver-calculator/", "0.7"), ("contact/", "0.7"), ("about/", "0.6")] + ([("projects/", "0.8")] if PROJECTS else []) + [(v, "0.7") for v in HI_PAIRS.values()])
    def alts(u):
        en = next((k for k, v in HI_PAIRS.items() if v == u), u)
        if en not in HI_PAIRS: return ""
        return "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE_URL}{x}"/>' for h, x in (("en-IN", en), ("hi-IN", HI_PAIRS[en]), ("x-default", en)))
    def imgs(u):
        """image:image entries for product pages, English titles on English pages and Hindi titles on hi/ pages."""
        for p in PRODUCTS:
            hi = u == "hi/products/" + p["slug"] + "/"
            if not (hi or u == "products/" + p["slug"] + "/"): continue
            ims = images_of(p)
            files = [(x["f"], x["kind"], x["cap"]) for x in ims] or [("stock/placeholder", False, p["full"])]
            out = []
            for f, kind, cap in files:
                title = f'{HI_NAMES[p["id"]]}: {HI_IMG_NOTE[kind]}' if hi else cap
                out.append(f"<image:image><image:loc>{SITE_URL}assets/img/{f}.webp</image:loc><image:title>{e(title)}</image:title></image:image>")
            return "".join(out)
        return ""
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "".join(f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{alts(u)}{imgs(u)}</url>\n" for u, pr in urls) + "</urlset>\n")
    bots = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Applebot", "Applebot-Extended"]
    if INDEXNOW_KEY: write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    if DOMAIN: write("CNAME", DOMAIN + "\n")
    elif os.path.exists("CNAME"): os.remove("CNAME")   # a leftover CNAME would break the GitHub Pages address
    write("robots.txt", "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE_URL}sitemap.xml\n")
    lines = [f"# {BRAND}", "", f"> {BRAND} ({LEGAL}) supplies concrete paver blocks, interlocking tiles, paver tiles and kerb stones. It has a factory in Mandideep, Madhya Pradesh, and a sales office in MP Nagar, Bhopal, and takes orders for Bhopal, Raisen, Sehore, Vidisha, Narmadapuram and Indore. Some ranges and orders are supplied from partner manufacturers. Prices are given on enquiry only.", "",
             "## Locations"] + [f"- [{l['role']}]({SITE_URL}{l['slug']}/): {addr_line(l)}" for l in LOCATIONS] + ["", "## Products"] + \
            [f"- [{p['full']}]({SITE_URL}products/{p['slug']}/): {p['answer']}" for p in PRODUCTS] + ["", "## Pavers by use", f"- [Paver blocks by use]({SITE_URL}uses/): index of use and sector pages with thickness, grade and base for each"] + [f"- [{u['h1']}]({SITE_URL}uses/{u['slug']}/): {u['answer']}" for u in USES] + ["", "## Delivery areas", f"- [Paver block manufacturer in Madhya Pradesh]({SITE_URL}{HUB_SLUG}/): product ranges, towns with distances from Mandideep, how long-distance supply works"] + [f"- [Paver blocks in {a['name']}]({SITE_URL}{a['slug']}/): about {a['km']} km from Mandideep" for a in SERVICE_AREAS] + \
            ["", "## Guides", f"- [All paver block guides]({SITE_URL}guides/): index of reference, how-to and buying guides"] + [f"- [{g['h1']}]({SITE_URL}{g['slug']}/): {g['answer']}" for g in GUIDES] + ["", f"- [Paver block calculator]({SITE_URL}tools/paver-calculator/): estimates block count from area, with 5% wastage.", "", "## Common questions"] + [f"- Q: {q}\n  A: {a}" for q, a in FAQ] + \
            ["", "## Hindi pages", f"- [भोपाल में पेवर ब्लॉक]({SITE_URL}hi/)", f"- [पेवर ब्लॉक के प्रकार और सभी 14 रेंज]({SITE_URL}hi/products/)", f"- [उपयोग के हिसाब से पेवर ब्लॉक]({SITE_URL}hi/uses/): ड्राइववे, पार्किंग, सोसाइटी रोड, पेट्रोल पंप, फ़ैक्ट्री, मॉल, कैंपस, अस्पताल, स्टेडियम, फ़ुटपाथ, बगीचे",
             f"- [पेवर ब्लॉक गाइड]({SITE_URL}hi/guides/): साइज़, ग्रेड, कर्ब, बिछाई, देखभाल और रेट", f"- [भोपाल में पेवर ब्लॉक का रेट]({SITE_URL}hi/guides/paver-block-price-bhopal/)",
             f"- [मंडीदीप में पेवर ब्लॉक फ़ैक्ट्री]({SITE_URL}hi/paver-blocks-mandideep/)", f"- [मध्य प्रदेश में पेवर ब्लॉक निर्माता]({SITE_URL}hi/{HUB_SLUG}/): डिलीवरी वाले शहर और दूरियाँ",
             f"- [सत्यम पेवर्स के बारे में]({SITE_URL}hi/about/)",
             f"- [पेवर ब्लॉक कैलकुलेटर]({SITE_URL}hi/tools/paver-calculator/)", f"- [संपर्क और पूछताछ]({SITE_URL}hi/contact/)"] + \
            ["", "## Contact", f"- [About {BRAND}]({SITE_URL}about/): who we are, the legal entity, both addresses, what we supply and from where, how to visit.", f"- [Send an enquiry]({SITE_URL}contact/): enquiries are taken on WhatsApp only, {CONTACT['display']}", f"- {BRAND} is a brand of {LEGAL.rstrip('.')}.", ""]
    write("llms.txt", "\n".join(lines))
    write("site.webmanifest", json.dumps({"name": BRAND, "short_name": BRAND, "start_url": "./", "display": "standalone", "background_color": "#F2F1ED", "theme_color": "#151412",
                                          "icons": [{"src": "assets/brand/logo-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "assets/brand/logo-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    data = {"products": PRODUCTS, "photos": {p["id"]: [{k: v for k, v in x.items() if k != "hi"} for x in images_of(p)] for p in PRODUCTS}, "colours": {p["id"]: colours_of(p) for p in PRODUCTS}, "laid": {p["id"]: laid_colours(p) for p in PRODUCTS}}
    write("assets/js/data.js", "/* generated by tools/build.py — edit the data there */\nwindow.SP_CONTACT = " + json.dumps(dict(CONTACT, email=EMAIL)) + ";\nwindow.SP_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
