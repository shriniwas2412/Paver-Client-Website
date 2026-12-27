"""Page shell: <head>, header, footer, product cards, forms, icons and the asset cache-bust hash."""
from .config import VERIFY
from .config import addr_line, ANALYTICS, BRAND, CONTACT, EMAIL, GBP_REVIEW_URL, GSTIN, HOURS, LEGAL, LOCATIONS, REVIEWS, SITE_URL, TODAY, YEARS
from .util import e, maps_link, wa_link, wa_number
from .products import COLOURS, colours_of, HEX, PRODUCTS, view_of

# ---------- asset cache-bust hash ----------
def _ver():
    """Short content hash for asset URLs, so browsers and GitHub Pages never serve a stale script or stylesheet.
    Covers the stylesheet, the scripts and every build source (tools/build.py, then tools/sitegen/*.py sorted by name)."""
    import glob, hashlib
    h = hashlib.md5()
    for f in ["assets/css/site.css", "assets/js/core.js", "assets/js/home.js", "tools/build.py"] + sorted(glob.glob("tools/sitegen/*.py")): h.update(open(f, "rb").read())
    return h.hexdigest()[:8]
from .minify import build_min
build_min()   # pages load assets/js/*.min.js and assets/css/site.min.css, rewritten from the sources on every build
VER = _ver()

# ---------- page shell ----------
# Fonts: each page asks only for the families it uses. Fraunces (serif headings) and Barlow Condensed (labels, buttons)
# are on every page. Mukta is the Hindi body face: Hindi pages load it in full; English pages load only the glyphs of
# the Hindi footer link (Google Fonts "text=" subset). IBM Plex Mono is loaded only on the pages that set three or more
# elements in it (the spec tables); elsewhere .mono falls back to the system monospace.
HI_FOOTER_LINK = "हिंदी में पढ़ें: भोपाल में पेवर ब्लॉक"
# further Hindi pages linked from every footer: (path, label). Their glyphs join the Google Fonts subset below.
HI_FOOTER_PAGES = [("hi/products/", "सभी पेवर ब्लॉक"), ("hi/uses/", "उपयोग के हिसाब से"), ("hi/guides/", "गाइड"), ("hi/tools/paver-calculator/", "कैलकुलेटर"), ("hi/contact/", "संपर्क"),
                   ("hi/products/kerb-stones/", "कर्ब स्टोन"), ("hi/products/zig-zag-paver-blocks/", "ज़िग-ज़ैग"), ("hi/products/i-shape-paver-blocks/", "आई-शेप"),
                   ("hi/products/rectangular-paver-blocks/", "रेक्टैंगुलर"), ("hi/guides/paver-block-price-bhopal/", "क़ीमत किस पर निर्भर"), ("hi/guides/interlocking-tiles-vs-paver-blocks/", "इंटरलॉकिंग टाइल्स")]
MONO_PAGES = {"", "products/", "hi/products/"}
_GF = "https://fonts.googleapis.com/css2?"
def fonts_href(lang="en", mono=False):
    fam = ["Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600", "Barlow+Condensed:wght@500;600;700"]
    if lang == "hi": fam.append("Mukta:wght@400;500;600;700")
    if mono: fam.append("IBM+Plex+Mono:wght@400;500")
    return _GF + "&".join("family=" + f for f in fam) + "&display=swap"
def _hi_subset_href():
    from urllib.parse import quote
    return _GF + "family=Mukta:wght@400&text=" + quote("".join(sorted(set(HI_FOOTER_LINK + "हिंदी में" + "".join(l for _, l in HI_FOOTER_PAGES))))) + "&display=swap"
def font_links(lang="en", mono=False):
    hrefs = [fonts_href(lang, mono)] + ([_hi_subset_href()] if lang != "hi" else [])
    return "".join(f'<link rel="stylesheet" href="{e(h)}" media="print" onload="this.media=\'all\'">\n<noscript><link rel="stylesheet" href="{e(h)}"></noscript>\n' for h in hrefs)
def verify_tags():
    """Search Console / Bing Webmaster ownership tags, only when codes are set in config.VERIFY."""
    names = {"google": "google-site-verification", "bing": "msvalidate.01"}
    return "".join(f'<meta name="{names[k]}" content="{e(v)}">\n' for k, v in VERIFY.items() if v and k in names)

def analytics_tags():
    """Only the ids go in the page; core.js loads GA4 and Clarity after the page has loaded. Empty ids = nothing emitted."""
    ids = {k: ANALYTICS[k] for k in ("ga4", "clarity") if ANALYTICS.get(k)}
    if not ids: return ""
    import json
    return "<script>window.SP_ANALYTICS=" + json.dumps(ids, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
def head(root, path, title, desc, img="assets/img/og-default.jpg", schema="", extra="", lang="en"):
    from .hindi import HI_PAIRS  # imported here: hindi.py imports this module
    url = SITE_URL + path
    en_path = next((k for k, v in HI_PAIRS.items() if v == path), path) if lang == "hi" else path
    hi_path = HI_PAIRS.get(en_path)
    alt_attr, alts = "", ""
    if hi_path is not None:
        alts = (f'<link rel="alternate" hreflang="en-IN" href="{SITE_URL}{en_path}">\n<link rel="alternate" hreflang="hi-IN" href="{SITE_URL}{hi_path}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{en_path}">\n')
        alt_attr = f' data-alt="{root}{hi_path if lang == "en" else en_path}"'
    import json
    contact_json = json.dumps(dict(CONTACT, email=EMAIL), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    # the pattern studio, paving engine and compare (home.js) and the product data they use (data.js) load only on the home page
    home_js = f'<script src="{root}assets/js/data.js?v={VER}" defer></script>\n<script src="{root}assets/js/home.min.js?v={VER}" defer></script>\n' if path == "" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}" data-root="{root}"{alt_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alts}<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="referrer" content="strict-origin-when-cross-origin">
{verify_tags()}<meta name="theme-color" content="#151412">
<meta name="geo.region" content="IN-MP"><meta name="geo.placename" content="Bhopal">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:locale" content="{"hi_IN" if lang == "hi" else "en_IN"}">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}{img}"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/brand/apple-touch-icon.png">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{font_links(lang, path in MONO_PAGES)}<link rel="stylesheet" href="{root}assets/css/site.min.css?v={VER}">
{extra}{schema}{analytics_tags()}
<script>window.SP_CONTACT={contact_json}</script>
<script src="{root}assets/js/core.min.js?v={VER}" defer></script>
{home_js}</head>
<body>
'''

ICONS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></symbol>
  <symbol id="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.5" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
  <symbol id="moon" viewBox="0 0 24 24"><path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></symbol>
  <symbol id="logo" viewBox="0 0 64 64"><path d="M6 14l8-8 8 8 8-8 8 8v16l-8 8-8-8-8 8-8-8z" fill="#C4553A"/><path d="M26 34l8-8 8 8 8-8 8 8v16l-8 8-8-8-8 8-8-8z" fill="#D99A22"/></symbol>
</svg>
'''

def header(root):
    from .areas import HUB_SLUG, SERVICE_AREAS  # imported here: areas.py imports this module
    towns = "".join(f'<a href="{root}{a["slug"]}/">{e(a["name"])}</a>' for a in SERVICE_AREAS)
    return ICONS + f'''<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{root or './'}">
      <svg width="34" height="34" aria-hidden="true"><use href="#logo"/></svg>
      <span><b>{BRAND}</b><small>Paver blocks · Kerb stones</small></span>
    </a>
    <nav class="menu" aria-label="Main">
      <a href="{root}products/" data-i18n="nav.products">Products</a>
      <a href="{root}uses/" data-i18n="nav.uses">By use</a>
      <a href="{root}guides/" data-i18n="nav.guides">Guides</a>
      <a href="{root}paver-blocks-bhopal/" data-i18n="nav.bhopal">Bhopal</a>
      <a href="{root}paver-blocks-mandideep/" data-i18n="nav.factory">Factory</a>
      <a href="{root}about/" data-i18n="nav.about">About</a>
      <details class="menu-more">
        <summary><span data-i18n="nav.delivery">Delivery areas</span></summary>
        <div class="menu-pop"><a href="{root}{HUB_SLUG}/" data-i18n="nav.mp">Madhya Pradesh</a>{towns}</div>
      </details>
    </nav>
    <div class="tools">
      <button class="icon-btn" type="button" id="langBtn" aria-label="हिं, switch language to Hindi">हिं</button>
      <button class="icon-btn" type="button" id="themeBtn" aria-label="Switch to dark mode"><svg><use href="#moon"/></svg></button>
      <a class="btn btn-primary" href="{root}contact/" data-i18n="nav.quote">Send enquiry</a>
      <button class="icon-btn menu-btn" type="button" id="menuBtn" aria-label="Open menu" aria-haspopup="dialog"><svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
    </div>
  </div>
</header>
'''

def footer(root, hi=False):
    from .areas import HUB_SLUG, SERVICE_AREAS  # imported here: areas.py imports this module
    from .guides import GUIDES  # imported here: guides.py imports this module
    from .uses import USES  # imported here: uses.py imports this module
    locs = "".join(f'<li><b>{e(l["role"])}:</b> {e(addr_line(l))}</li>' for l in LOCATIONS)
    prods = "".join(f'<li><a href="{root}products/{p["slug"]}/">{e(p["name"])}</a></li>' for p in PRODUCTS)
    wa = e(wa_link("Hello Satyam Pavers, I would like to send an enquiry about paver blocks."))
    area_links = " · ".join(f'<a href="{root}{a["slug"]}/">{a["name"]}</a>' for a in SERVICE_AREAS)
    use_links = "".join(f'<li><a href="{root}uses/{u["slug"]}/">{e(u["short"])}</a></li>' for u in USES)
    hi_links = " · ".join(f'<a href="{root}{h}" lang="hi">{l}</a>' for h, l in HI_FOOTER_PAGES)
    guide_links = "".join(f'<li><a href="{root}{g["slug"]}/">{e(g["h1"])}</a></li>' for g in GUIDES)
    hours = "".join(f'<li>{e(l["role"])} hours: ' + "; ".join(f'{days[0][:3]}–{days[-1][:3]} {o}–{c}' if len(days) > 1 else f'{days[0][:3]} {o}–{c}' for days, o, c in HOURS[l["id"]]) + '</li>' for l in LOCATIONS if HOURS.get(l["id"]))
    facts = " ".join(x for x in [f"Making paver blocks since {YEARS}." if YEARS else "", f"GSTIN {e(GSTIN)}." if GSTIN else ""] if x)
    email = f'<li>Email: <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></li>' if EMAIL else ""
    foot = _footer_hi(root, hours, email, SERVICE_AREAS) if hi else f'''<footer><div class="wrap">
  <div><b class="foot-brand"><svg width="28" height="28" aria-hidden="true"><use href="#logo"/></svg>{BRAND}</b><p style="margin-top:8px;max-width:30em">Concrete paver blocks, kerb stones and paver tiles for Bhopal and central Madhya Pradesh. Factory in Mandideep, sales office in MP Nagar.</p>
    <p style="margin-top:14px"><a class="btn btn-primary" href="{root}contact/">Send enquiry</a></p>
    <p style="margin-top:14px"><a href="{root}hi/" lang="hi">{HI_FOOTER_LINK}</a></p></div>
  <div><h2>Products</h2><ul class="cols2">{prods}<li><a href="{root}products/">All products →</a></li></ul></div>
  <div><h2><a href="{root}uses/">Pavers by use</a></h2><ul class="cols2">{use_links}<li><a href="{root}uses/">All uses →</a></li></ul>
    <h2 style="margin-top:20px"><a href="{root}guides/">Guides</a></h2><ul>{guide_links}<li><a href="{root}guides/">All guides →</a></li></ul></div>
  <div><h2>Visit us</h2><ul>{locs}{hours}<li><a href="{root}paver-blocks-bhopal/">Paver blocks in Bhopal</a></li><li><a href="{root}paver-blocks-mandideep/">Paver blocks in Mandideep</a></li><li><a href="{root}about/">About Satyam Pavers</a></li><li><a href="{root}contact/">Contact &amp; enquiry</a></li><li><a href="{root}tools/paver-calculator/">Paver block calculator</a></li><li>Delivery: {area_links}</li><li><a href="{root}paver-block-manufacturer-madhya-pradesh/">Supply in Madhya Pradesh</a></li><li class="num">WhatsApp: {wa_number()}</li>{email}</ul>
    <h2 style="margin-top:20px" lang="hi">हिंदी में</h2><p lang="hi" class="hi-links">{hi_links}</p></div>
  <div class="legal">{BRAND} is a brand of {e(LEGAL)}, Madhya Pradesh. {facts} Sizes and block counts are typical values; colours of real blocks vary slightly in shade. Page updated {TODAY}.</div>
</div></footer>'''
    return foot + f'''

<aside aria-label="WhatsApp enquiry"><a class="float-wa" href="{wa}" target="_blank" rel="noopener" aria-label="Send enquiry on WhatsApp"><svg><use href="#wa"/></svg></a></aside>
<nav class="mbar" aria-label="Quick actions">
  <a href="{root}contact/" data-i18n="bar.quote">Enquiry form</a>
  <a class="go" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>
</nav>
<div class="toast" id="toast" role="status" hidden></div>

<dialog class="sheet" id="menu" aria-label="Menu">
  <div class="sheet-head"><span class="label">Menu</span><button class="d-close" type="button" data-close aria-label="Close menu">×</button></div>
  <nav class="sheet-nav" aria-label="Sections">
    <a href="{root}products/" data-i18n="nav.products">Products</a>
    <a href="{root}uses/" data-i18n="nav.uses">By use</a>
    <a href="{root}guides/" data-i18n="nav.guides">Guides</a>
    <a href="{root}paver-blocks-bhopal/" data-i18n="nav.bhopal">Bhopal</a>
    <a href="{root}paver-blocks-mandideep/" data-i18n="nav.factory">Factory</a>
    <a href="{root}{HUB_SLUG}/" data-i18n="nav.delivery">Delivery areas</a>
    <a href="{root}about/" data-i18n="nav.about">About</a>
    <a href="{root}contact/" data-i18n="nav.quote">Send enquiry</a>
  </nav>
  <nav class="sheet-nav sheet-sub" aria-label="On the home page">
    <a href="{root}#studio" data-i18n="nav.studio">Pattern studio</a>
    <a href="{root}#load" data-i18n="nav.load">Load guide</a>
    <a href="{root}#desk" id="navDesk2">Home guide</a>
    <a href="{root}#faq">FAQ</a>
  </nav>
  <div class="sheet-block">
    <span class="label" data-i18n="mode.label">I am a</span>
    <div class="seg seg-full" role="group" aria-label="Who are you?" id="modeSeg2">
      <button type="button" id="mode2-home" data-mode="home" aria-pressed="true" data-i18n="mode.home">Homeowner</button>
      <button type="button" id="mode2-builder" data-mode="builder" aria-pressed="false" data-i18n="mode.builder">Builder</button>
      <button type="button" id="mode2-architect" data-mode="architect" aria-pressed="false" data-i18n="mode.architect">Architect</button>
    </div>
  </div>
  <div class="sheet-block sheet-row">
    <button type="button" class="btn btn-line" id="themeBtn2">Dark mode</button>
    <button type="button" class="btn btn-line" id="langBtn2">हिंदी</button>
  </div>
  <div class="sheet-block">
    <a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Send enquiry on WhatsApp</a>
  </div>
</dialog>
</body>
</html>
'''

HI_TOWNS = {"Obedullaganj": "ओबेदुल्लागंज", "Raisen": "रायसेन", "Narmadapuram": "नर्मदापुरम", "Sehore": "सीहोर", "Vidisha": "विदिशा", "Indore": "इंदौर"}
EN_FOOTER_PAGES = [("products/", "Products"), ("uses/", "Pavers by use"), ("guides/", "Guides"), ("tools/paver-calculator/", "Calculator"), ("contact/", "Contact"),
                   ("about/", "About us"), ("paver-blocks-mandideep/", "Factory, Mandideep"), ("paver-block-manufacturer-madhya-pradesh/", "Supply in Madhya Pradesh")]
def _footer_hi(root, hours, email, areas):
    """Footer for Hindi pages: same layout as the English footer, Hindi labels, links to the Hindi twins where they exist."""
    from .guides import GUIDES
    from .uses import USES
    from .hindi import HI_LOC, HI_NAMES
    from .hindi_uses import HI_USES
    locs = "".join(f'<li><b>{HI_LOC[l["id"]]["role"]}:</b> {e(HI_LOC[l["id"]]["addr"].format(pin=l["pin"]))}</li>' for l in LOCATIONS if l["id"] in HI_LOC)
    prods = "".join(f'<li><a href="{root}hi/products/{p["slug"]}/">{e(HI_NAMES[p["id"]].replace(" पेवर ब्लॉक", ""))}</a></li>' for p in PRODUCTS)
    use_links = "".join(f'<li><a href="{root}hi/uses/{u["slug"]}/">{e(HI_USES[u["slug"]]["short"])}</a></li>' for u in USES if u["slug"] in HI_USES)
    guide_links = "".join(f'<li><a href="{root}hi/{g["slug"]}/">{e(g["hi"]["h1"])}</a></li>' for g in GUIDES if g.get("hi"))
    area_links = " · ".join(f'<a href="{root}hi/{a["slug"]}/">{HI_TOWNS.get(a["name"], e(a["name"]))}</a>' for a in areas)
    en_links = " · ".join(f'<a href="{root}{h}" hreflang="en">{l}</a>' for h, l in EN_FOOTER_PAGES)
    hours = hours.replace("<li>", '<li lang="en">')
    return f'''<footer><div class="wrap">
  <div><b class="foot-brand"><svg width="28" height="28" aria-hidden="true"><use href="#logo"/></svg>{BRAND}</b><p style="margin-top:8px;max-width:30em">भोपाल और आसपास के मध्य प्रदेश के लिए कंक्रीट पेवर ब्लॉक, कर्ब स्टोन और पेवर टाइल्स। फैक्ट्री मंडीदीप में, बिक्री कार्यालय एमपी नगर में।</p>
    <p style="margin-top:14px"><a class="btn btn-primary" href="{root}hi/contact/">पूछताछ भेजें</a></p>
    <p style="margin-top:14px"><a href="{root}paver-blocks-bhopal/" lang="en" hreflang="en">Read in English: Paver blocks in Bhopal</a></p></div>
  <div><h2>उत्पाद</h2><ul class="cols2">{prods}<li><a href="{root}hi/products/">सभी उत्पाद →</a></li></ul></div>
  <div><h2><a href="{root}hi/uses/">उपयोग के हिसाब से</a></h2><ul class="cols2">{use_links}<li><a href="{root}hi/uses/">सभी उपयोग →</a></li></ul>
    <h2 style="margin-top:20px"><a href="{root}hi/guides/">गाइड</a></h2><ul>{guide_links}<li><a href="{root}hi/guides/">सभी गाइड →</a></li></ul></div>
  <div><h2>हमसे मिलें</h2><ul>{locs}{hours}<li><a href="{root}hi/">भोपाल में पेवर ब्लॉक</a></li><li><a href="{root}hi/paver-blocks-mandideep/">मंडीदीप में पेवर ब्लॉक फैक्ट्री</a></li><li><a href="{root}hi/about/">सत्यम पेवर्स के बारे में</a></li><li><a href="{root}hi/contact/">संपर्क और पूछताछ</a></li><li><a href="{root}hi/tools/paver-calculator/">पेवर ब्लॉक कैलकुलेटर</a></li><li>डिलीवरी: {area_links}</li><li><a href="{root}hi/paver-block-manufacturer-madhya-pradesh/">मध्य प्रदेश में सप्लाई</a></li><li class="num">WhatsApp: {wa_number()}</li>{email}</ul>
    <h2 style="margin-top:20px" lang="en">In English</h2><p lang="en" class="hi-links">{en_links}</p></div>
  <div class="legal">{BRAND}, {e(LEGAL)}, मध्य प्रदेश का ब्रांड है। साइज़ और ब्लॉक की गिनती सामान्य मान हैं; असली ब्लॉक के रंग के शेड में हल्का फ़र्क़ हो सकता है। पेज अपडेट: {TODAY}।</div>
</div></footer>'''

# ---------- shared blocks ----------
def srcset_of(src, sizes="(min-width: 1000px) 25vw, (min-width: 600px) 33vw, 50vw"):
    """srcset/sizes for laid-pattern images, which exist at 400w (-400.webp) and 800w."""
    if "/laid/" not in src or not src.endswith(".webp"): return ""
    return f' srcset="{src[:-5]}-400.webp 400w, {src} 800w" sizes="{sizes}"'

def card(p, root, i=0, interactive=True):
    src, real, cap = view_of(p, p["c"], root, card=True)
    href = f'{root}products/{p["slug"]}/'
    tag = "" if p["size"] == "On request" else f'<span class="tag">{e(p["size"])}</span>'
    dots = "".join(f'<button type="button" class="dot sm" id="dot-{p["id"]}-{c}" data-p="{p["id"]}" data-c="{c}" aria-label="{COLOURS[c]}" title="{COLOURS[c]}" aria-pressed="{str(c == p["c"]).lower()}" style="background:{HEX[c]}"></button>' for c in colours_of(p)) if interactive else ""
    cmp = f'<button type="button" class="cmp" id="cmp-{p["id"]}" data-cmp="{p["id"]}" aria-pressed="false"><b>✓</b>Compare</button>' if interactive else ""
    return (f'<article class="p" data-uses="{" ".join(p["uses"])}">'
            f'<a class="ph" href="{href}"><img id="img-{p["id"]}" src="{src}"{srcset_of(src)} alt="{e(cap)}" loading="{"eager" if i < 1 else "lazy"}" width="800" height="1000">{tag}</a>'
            f'<div class="row"><h3><a href="{href}" style="text-decoration:none">{e(p["name"])}</a></h3><div class="dots">{dots}</div></div>'
            f'<div class="sub">{e(p["alt"])} · {e(p["load"])}</div>'
            f'<div class="actions"><a class="link" href="{href}">Details</a><a class="ask" id="ask-{p["id"]}" href="{e(wa_link("Hello Satyam Pavers, I would like to enquire about " + p["name"] + " (" + COLOURS[p["c"]].lower() + ")."))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Enquire</a>{cmp}</div>'
            '</article>')

def faq_html(items, open_first=True):
    return "".join(f'<details{" open" if open_first and i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(items))

def place_html(l, root):
    return (f'<div class="place"><div><h3>{e(l["role"])}</h3><p>{e(addr_line(l))}</p></div>'
            f'<div class="row2"><a class="link" href="{root}{l["slug"]}/">About this location</a><a class="link" href="{maps_link(l)}" target="_blank" rel="noopener">Directions</a></div></div>')

def enquiry_form(root, product="", city="", message="", hi=False):
    if hi:
        from .hindi import HI_NAMES  # imported here: hindi.py imports this module
    # option values stay English so the WhatsApp message and form handling are identical on both languages
    opts = "".join(f'<option value="{e(p["full"])}"{" selected" if p["full"] == product else ""}>{e(HI_NAMES[p["id"]] if hi else p["full"])}</option>' for p in PRODUCTS)
    T = (dict(h="पूछताछ भेजें", note="आपकी पूछताछ WhatsApp में लिखी हुई खुलेगी। वहाँ भेजें दबाने तक कुछ नहीं जाता।", name="आपका नाम",
              product="ब्लॉक", unsure="पता नहीं — आप सुझाइए", area="एरिया (लगभग वर्ग फ़ुट)", city="साइट की जगह", ph_city="जैसे कोलार रोड, भोपाल",
              msg="और कुछ", ph_msg="मोटाई, रंग, कब तक चाहिए…", send="पूछताछ भेजें") if hi else
         dict(h="Send enquiry", note="Your enquiry opens in WhatsApp, typed in and ready. Nothing is sent until you press send there.", name="Your name",
              product="Product", unsure="Not sure yet — please suggest", area="Area in sq ft (approx.)", city="Site location", ph_city="e.g. Kolar Road, Bhopal",
              msg="Anything else", ph_msg="Thickness, colour, timeline…", send="Send enquiry"))
    return f'''<form class="form enq" novalidate{' data-lang="hi"' if hi else ''}>
  <div><div class="label" style="color:var(--ink)">{T["h"]}</div><p class="note">{T["note"]}</p></div>
  <label>{T["name"]}<input name="name" autocomplete="name" required></label>
  <label>{T["product"]}<select name="product"><option value="">{T["unsure"]}</option>{opts}</select></label>
  <label>{T["area"]}<input name="area" type="number" min="1" inputmode="numeric"></label>
  <label>{T["city"]}<input name="city" value="{e(city)}" placeholder="{T["ph_city"]}"></label>
  <label>{T["msg"]}<input name="message" value="{e(message)}" placeholder="{T["ph_msg"]}"></label>
  <button class="btn btn-wa" type="submit"><svg><use href="#wa"/></svg>{T["send"]}</button>
  <div class="enq-done" role="status" tabindex="-1" hidden></div>
</form>'''

def ask_card(topic, hi=False):
    """One-tap WhatsApp question for visitors who are not ready to fill in the enquiry form."""
    h, n, b = (("पहले कुछ पूछना है?", "WhatsApp पर लिखिए। साइट की फ़ोटो भेजेंगे तो ब्लॉक सुझाना आसान होगा।", "WhatsApp पर पूछें") if hi else
               ("Have a question first?", "Ask us on WhatsApp. A photo of your site helps us suggest a block.", "Ask on WhatsApp"))
    return f'''<div class="form ask-card">
  <div><div class="label" style="color:var(--ink)">{h}</div><p class="note">{n}</p></div>
  <div><a class="btn btn-ink" href="{e(wa_link(f"Hello Satyam Pavers, I have a question about {topic}."))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{b}</a></div>
</div>'''

# trust block: renders only when REVIEWS is filled in (config.py)
def reviews_html(root, hi=False):
    if not REVIEWS: return ""
    items = "".join(f'<figure class="review"><div class="stars" aria-label="{r.get("rating", 5)} out of 5">{"★" * int(r.get("rating", 5))}</div><blockquote>{e(r["text"])}</blockquote>'
                    f'<figcaption><b>{e(r["name"])}</b> · {e(r["place"])}</figcaption></figure>' for r in REVIEWS)
    more = f'<a class="link" href="{e(GBP_REVIEW_URL)}" target="_blank" rel="noopener">{"Google पर रिव्यू लिखें" if hi else "Review us on Google"}</a>' if GBP_REVIEW_URL else ""
    return f'''<section class="reviews" style="margin-top:56px"><div class="label">{"ग्राहकों की राय" if hi else "Reviews from Google"}</div>
  <h2 class="h2">{"ग्राहक क्या कहते हैं" if hi else "What customers say"}</h2><div class="review-grid">{items}</div><p style="margin-top:14px">{more}</p></section>'''
