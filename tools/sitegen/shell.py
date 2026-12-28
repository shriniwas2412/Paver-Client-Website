"""Page shell: <head>, header, footer, product cards, forms, icons and the asset cache-bust hash."""
from .config import VERIFY
from .config import addr_line, ANALYTICS, BRAND, CONTACT, EMAIL, GBP_REVIEW_URL, GSTIN, HOURS, LEGAL, LOCATIONS, REVIEWS, SITE_URL, TODAY, YEARS
from .util import img_size, e, hi_wa_number, maps_link, WA_HELLO, WA_HELLO_HI, wa_link, wa_number, map_words
import os, re
from .products import COLOURS, colours_of, FACTORY, PRODUCTS, real_label, view_of

# ---------- asset cache-bust hash ----------
def _ver():
    """Short content hash for asset URLs, so browsers and GitHub Pages never serve a stale script or stylesheet.
    Covers the stylesheet, the scripts and every build source (tools/build.py, then tools/sitegen/*.py sorted by name)."""
    import glob, hashlib
    h = hashlib.md5()
    for f in ["assets/css/site.css", "assets/css/home.css", "assets/js/core.js", "assets/js/home.js", "assets/js/home-hi.js", "assets/js/motion.js", "tools/build.py"] + sorted(glob.glob("tools/sitegen/*.py")): h.update(open(f, "rb").read())
    return h.hexdigest()[:8]
VER = _ver()

# ---------- page shell ----------
# Fonts: each page asks only for the families it uses. Fraunces (serif headings) and Barlow Condensed (labels, buttons) are on
# every page. Hindi pages add Tiro Devanagari Hindi (headings) and Mukta (text). The few Hindi words on English pages (footer links,
# language button) use the visitor's own Devanagari font.
_GF = "https://fonts.googleapis.com/css2?"
def fonts_href(lang="en"):
    fam = ["Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600", "Barlow+Condensed:wght@500;600;700"]
    if lang == "hi": fam += ["Tiro+Devanagari+Hindi", "Mukta:wght@400;500;600"]
    return _GF + "&".join("family=" + f for f in fam) + "&display=swap"
# the home page switches to Hindi in place (home-hi.js), so its script loads these when that happens
HI_SWITCH_FONTS = _GF + "family=Tiro+Devanagari+Hindi&family=Mukta:wght@400;500;600&display=swap"
def font_links(lang="en"):
    h = e(fonts_href(lang))
    return f'<link rel="stylesheet" href="{h}" media="print" onload="this.media=\'all\'">\n<noscript><link rel="stylesheet" href="{h}"></noscript>\n'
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
def head(root, path, title, desc, img=None, schema="", extra="", lang="en"):
    from .hindi import HI_PAIRS  # imported here: hindi.py imports this module
    url = SITE_URL + path
    img = img or ("assets/img/og-hindi.jpg" if lang == "hi" else "assets/img/og-default.jpg")   # the picture WhatsApp and others show with a shared link
    en_path = next((k for k, v in HI_PAIRS.items() if v == path), path) if lang == "hi" else path
    hi_path = HI_PAIRS.get(en_path)
    alt_attr, alts = "", ""
    if hi_path is not None:
        alts = (f'<link rel="alternate" hreflang="en-IN" href="{SITE_URL}{en_path}">\n<link rel="alternate" hreflang="hi-IN" href="{SITE_URL}{hi_path}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{en_path}">\n')
        alt_attr = f' data-alt="{root}{hi_path if lang == "en" else en_path}"'
    import json
    contact_json = json.dumps(dict(CONTACT, email=EMAIL), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    # home page only: the pattern studio, paving engine and compare (home.js) with their product data (data.js), and the
    # scroll scene and motion (motion.js, home.css). The class "live" is set before first paint, so the tall scroll scene
    # never changes the page height later; people who ask for less motion or less data get the still picture instead. If a script
    # does not arrive or fails (core.js sets window.SP, motion.js window.SP_MOTION), the classes go again and everything shows.
    home = path == ""
    home_js = (f'<script src="{root}assets/js/data.js?v={VER}" defer></script>\n<script src="{root}assets/js/home.min.js?v={VER}" defer></script>\n'
               f'<script src="{root}assets/js/motion.min.js?v={VER}" defer></script>\n') if home else ""
    # A visitor who chose Hindi before gets it from the start: "hi-wait" hides the English text (home.css) until home.js has swapped it.
    home_css = (f'<link rel="stylesheet" href="{root}assets/css/home.min.css?v={VER}">\n'
                f'<script>window.SP_HI_FONTS="{HI_SWITCH_FONTS}";(function(){{var d=document,s,f;try{{if(localStorage.getItem("sp.lang")!=="hi")return}}catch(e){{return}}d.documentElement.classList.add("hi-wait");setTimeout(function(){{d.documentElement.classList.remove("hi-wait")}},1600);'
                f'f=d.createElement("link");f.rel="stylesheet";f.href=SP_HI_FONTS;d.head.appendChild(f);s=d.createElement("script");s.id="hiJs";s.onerror=function(){{s.remove()}};s.src="{root}assets/js/home-hi.min.js?v={VER}";d.head.appendChild(s)}})()</script>\n'
                '<script>(function(){var c=navigator.connection||{},d=document.documentElement.classList;d.add("js");if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&!c.saveData&&!/2g/.test(c.effectiveType||""))d.add("live");document.addEventListener("DOMContentLoaded",function(){if(!window.SP)d.remove("js");if(!window.SP_MOTION)d.remove("live")})})()</script>\n') if home else ""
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
<meta property="og:image" content="{SITE_URL}{img}"><meta property="og:image:width" content="{img_size(img)[0]}"><meta property="og:image:height" content="{img_size(img)[1]}"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/brand/apple-touch-icon.png">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{font_links(lang)}<link rel="stylesheet" href="{root}assets/css/site.min.css?v={VER}">
{home_css}{extra}{schema}{analytics_tags()}
<script>window.SP_CONTACT={contact_json}</script>
<script src="{root}assets/js/core.min.js?v={VER}" defer></script>
{home_js}</head>
<body{' class="home"' if home else ''}>
'''

ICONS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></symbol>
  <symbol id="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.5" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
  <symbol id="moon" viewBox="0 0 24 24"><path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></symbol>
  <symbol id="logo" viewBox="0 0 64 64"><path d="M6 14l8-8 8 8 8-8 8 8v16l-8 8-8-8-8 8-8-8z" fill="#C4553A"/><path d="M26 34l8-8 8 8 8-8 8 8v16l-8 8-8-8-8 8-8-8z" fill="#D99A22"/></symbol>
</svg>
'''

_HI_UI = []
def _hi_words():
    """The words the home page uses when it switches to Hindi: HI in core.js (by key) and WORDS in home-hi.js (by English text)."""
    if not _HI_UI:
        pair = re.compile(r'"((?:[^"\\]|\\.)+)":\s*"((?:[^"\\]|\\.)*)"')
        core, home = (open("assets/js/" + f, encoding="utf-8").read() for f in ("core.js", "home-hi.js"))
        _HI_UI.extend([dict(pair.findall(core[core.index("const HI = {"):core.index("const EN = {")])),
                       dict(pair.findall(home[home.index("const WORDS = {"):home.index("const ONLY_ATTR")]))])
    return _HI_UI

def hi_word(text): return _hi_words()[1][text]

def _to_hindi(html, root):
    """The shared header, menu and bottom bar for a Hindi page: Hindi words, and links to a page's Hindi twin where there is one."""
    from .hindi import HI_PAIRS
    keys, words = _hi_words()
    html = html.replace('aria-label="हिं, switch language to Hindi">हिं<', 'aria-label="EN, switch language to English">EN<').replace('id="langBtn2">हिंदी<', 'id="langBtn2">English<')
    html = re.sub(r'(data-i18n="([\w.]+)"[^>]*>)[^<]*', lambda m: m[1] + keys.get(m[2], m[0][len(m[1]):]), html)
    html = re.sub(r'(?<=>)[^<>]*[A-Za-z][^<>]*(?=<)', lambda m: words.get(m[0].strip(), m[0]), html)
    html = re.sub(r'(?<=aria-label=")[^"]+(?=")', lambda m: words.get(m[0], m[0]), html)
    return re.sub('href="' + re.escape(root) + r'([^"#?]*)', lambda m: f'href="{root}{HI_PAIRS.get(m[1], m[1])}', html)

def header(root, hi=False):
    if hi: return _to_hindi(header(root), root)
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

# what the footer lists; everything else is one click further, on the "all" pages
FOOT_PRODUCTS = ["zigzag", "ishape", "rectangular", "square", "tiles", "curved"]
FOOT_USES = ["paver-blocks-for-driveway", "parking-paver-blocks", "society-road-paver-blocks", "petrol-pump-paver-blocks", "factory-yard-paver-blocks", "footpath-public-works-paver-blocks"]
FOOT_GUIDES = ["how-to-lay-paver-blocks", "60mm-vs-80mm-vs-100mm-paver-blocks", "how-many-paver-blocks-do-i-need", "paver-block-price-bhopal", "kerb-stone-types"]

def footer(root, hi=False):
    from .areas import HUB_SLUG  # imported here: areas.py imports this module
    foot = _foot(root, hi)
    wa = e(wa_link(WA_HELLO_HI if hi else WA_HELLO))
    bar = f'''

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
    return foot + (_to_hindi(bar, root) if hi else bar)

def _foot(root, hi):
    """The footer, English or Hindi: who we are, four short lists of links, both addresses and the legal line."""
    from .cards import GUIDE_CARDS  # imported here: these modules import this one
    from .hindi import HI_LOC, HI_NAMES
    from .hindi_uses import HI_USES
    from .uses import USES
    b = root + ("hi/" if hi else "")
    li = lambda href, text: f'<li><a href="{href}">{e(text)}</a></li>'
    short = lambda i: HI_NAMES[i].replace(" पेवर ब्लॉक", "") if hi else next(p["name"] for p in PRODUCTS if p["id"] == i)
    slug = {p["id"]: p["slug"] for p in PRODUCTS}
    use = {u["slug"]: (HI_USES[u["slug"]]["short"] if hi else u["short"]) for u in USES}
    T = (dict(about="भोपाल और आसपास के ज़िलों के लिए कंक्रीट पेवर ब्लॉक, कर्ब स्टोन और पेवर टाइल्स।", send="पूछताछ भेजें", prod="उत्पाद", all_prod=f"सभी {len(PRODUCTS)} रेंज →",
              use="उपयोग", all_use="सभी उपयोग →", guide="गाइड", all_guide="सभी गाइड →", firm="सत्यम पेवर्स", other='<a href="' + root + 'paver-blocks-bhopal/" data-twin lang="en" hreflang="en">Read in English</a>') if hi else
         dict(about="Concrete paver blocks, kerb stones and paver tiles for Bhopal and central Madhya Pradesh.", send="Send enquiry", prod="Products", all_prod=f"All {len(PRODUCTS)} ranges →",
              use="By use", all_use="All uses →", guide="Guides", all_guide="All guides →", firm="Satyam Pavers", other=f'<a href="{root}hi/" data-twin lang="hi" hreflang="hi">हिंदी में पढ़ें</a>'))
    firm = ([("hi/about/", "हमारे बारे में"), ("hi/", "भोपाल में पेवर ब्लॉक"), ("hi/paver-blocks-mandideep/", "मंडीदीप की फ़ैक्ट्री"), ("hi/paver-block-manufacturer-madhya-pradesh/", "डिलीवरी के शहर"),
             ("hi/tools/paver-calculator/", "ब्लॉक कैलकुलेटर"), ("hi/contact/", "संपर्क")] if hi else
            [("about/", "About us"), ("paver-blocks-bhopal/", "Paver blocks in Bhopal"), ("paver-blocks-mandideep/", "Factory in Mandideep"), ("paver-block-manufacturer-madhya-pradesh/", "Delivery areas"),
             ("tools/paver-calculator/", "Block calculator"), ("contact/", "Contact")])
    def hours(l):
        h = HOURS.get(l["id"])
        return "<br>" + "; ".join(f'{d[0][:3]}–{d[-1][:3]} {o}–{c}' if len(d) > 1 else f'{d[0][:3]} {o}–{c}' for d, o, c in h) if h else ""
    where = "".join(f'<div><h2>{e(HI_LOC[l["id"]]["role"] if hi else l["role"])}</h2><p>{e(HI_LOC[l["id"]]["addr"].format(pin=l["pin"]) if hi else addr_line(l))}{hours(l)}</p></div>' for l in LOCATIONS)
    mail = f'<br><a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>' if EMAIL else ""
    facts = "" if hi else " ".join(x for x in [f"Making paver blocks since {YEARS}." if YEARS else "", f"GSTIN {e(GSTIN)}." if GSTIN else ""] if x) + " "
    legal = (f"{BRAND}, {e(LEGAL)} (मध्य प्रदेश) का ब्रांड है। साइज़ और ब्लॉक की गिनती सामान्य मान हैं; असली ब्लॉक के रंग के शेड में हल्का फ़र्क़ हो सकता है। पेज अपडेट: {TODAY}।" if hi else
             f"{BRAND} is a brand of {e(LEGAL)}, Madhya Pradesh. {facts.lstrip()}Sizes and block counts are typical values; colours of real blocks vary slightly in shade. Page updated {TODAY}.")
    return f'''<footer><div class="wrap">
  <div class="foot-who"><b class="foot-brand"><svg width="28" height="28" aria-hidden="true"><use href="#logo"/></svg>{BRAND}</b><p>{T["about"]}</p>
    <p><a class="btn btn-primary" href="{b}contact/">{T["send"]}</a></p><p>{T["other"]}</p></div>
  <div><h2>{T["prod"]}</h2><ul>{"".join(li(f"{b}products/{slug[i]}/", short(i)) for i in FOOT_PRODUCTS)}{li(b + "products/", T["all_prod"])}</ul></div>
  <div><h2>{T["use"]}</h2><ul>{"".join(li(f"{b}uses/{x}/", use[x]) for x in FOOT_USES)}{li(b + "uses/", T["all_use"])}</ul></div>
  <div><h2>{T["guide"]}</h2><ul>{"".join(li(f"{b}guides/{x}/", GUIDE_CARDS["guides/" + x]["t"][hi]) for x in FOOT_GUIDES)}{li(b + "guides/", T["all_guide"])}</ul></div>
  <div><h2>{T["firm"]}</h2><ul>{"".join(li(root + h, t) for h, t in firm)}</ul></div>
  <div class="foot-where">{where}<div><h2>WhatsApp</h2><p class="num">{hi_wa_number() if hi else wa_number()}{mail}</p></div></div>
  <div class="legal">{legal}</div>
</div></footer>'''

def closing(root, title, text, msg, hi=False):
    """The dark band at the end of product, use and guide pages: one question and two ways to ask."""
    label, wa, form = ("पूछताछ भेजें", "WhatsApp पर भेजें", "पूछताछ फ़ॉर्म") if hi else ("Send enquiry", "Send enquiry on WhatsApp", "Enquiry form")
    return f'''<div class="final"><div class="wrap"><div><div class="label">{label}</div><h2>{e(title)}</h2><p>{e(text)}</p></div>
  <div class="phone"><a class="btn btn-wa" href="{e(wa_link(msg))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{wa}</a><a class="btn btn-line" href="{root}{"hi/" if hi else ""}contact/">{form}</a></div></div></div>'''

# ---------- shared blocks ----------
def factory_photos(root, names, hi=False, cls=""):
    """A grid of our own factory and yard photos (products.FACTORY), each with its year."""
    figs = ""
    for n in names:
        year, en, hin = FACTORY[n]
        src = f"{root}assets/img/real/{n}.webp"
        w, h = img_size(src[len(root):])
        figs += (f'<figure class="pg real"><img src="{src}"{srcset_of(src, "(min-width: 641px) 360px, 100vw")} alt="{e(hin if hi else en)}" loading="lazy" width="{w}" height="{h}">'
                 f'<figcaption>{e(real_label(year, hin if hi else en, hi))}</figcaption></figure>')
    return f'<div class="pgs factory{cls}">{figs}</div>'

def srcset_of(src, sizes="(min-width: 1000px) 25vw, (min-width: 600px) 33vw, 50vw"):
    """srcset/sizes for laid-pattern images, which exist at 400w (-400.webp), 600w (-600.webp) and 800w, and for our own
    photos, whose smaller copy is named after its width (-600, -700 or -1200)."""
    if "/real/" in src:
        rel = src[src.index("assets/"):-5]
        for w in (600, 700, 1200):
            if os.path.exists(f"{rel}-{w}.webp"):
                return f' srcset="{src[:-5]}-{w}.webp {w}w, {src} {img_size(rel + ".webp")[0]}w" sizes="{sizes}"'
        return ""
    if "/laid/" not in src or not src.endswith(".webp"): return ""
    mid = f", {src[:-5]}-600.webp 600w" if os.path.exists(src[src.index("assets/"):-5] + "-600.webp") else ""
    return f' srcset="{src[:-5]}-400.webp 400w{mid}, {src} 800w" sizes="{sizes}"'

# product cards in the home page carousel; phones get the 600 px copy, which is sharp enough at that size and a third lighter
REEL_SIZES = "(max-width: 760px) 53vw, (min-width: 2300px) 394px, (min-width: 1800px) 338px, 300px"
def card(p, root, i=0, interactive=True):
    src, real, cap = view_of(p, p["c"], root, card=True)
    href = f'{root}products/{p["slug"]}/'
    tag = "" if p["size"] == "On request" else f'<span class="tag">{e(p["size"])}</span>'
    dots = "".join(f'<button type="button" class="dot sm c-{c}" id="dot-{p["id"]}-{c}" data-p="{p["id"]}" data-c="{c}" aria-label="{COLOURS[c]}" aria-pressed="{str(c == p["c"]).lower()}"></button>' for c in colours_of(p)) if interactive else ""
    # in the carousel the picture repeats the name link below it, so keyboards and screen readers get only the name
    hush = ' tabindex="-1" aria-hidden="true"' if interactive else ""
    cmp = f'<button type="button" class="cmp" id="cmp-{p["id"]}" data-cmp="{p["id"]}" aria-pressed="false"><b>✓</b>Compare</button>' if interactive else ""
    return (f'<article class="p" data-uses="{" ".join(p["uses"])}">'
            f'<a class="ph" href="{href}"{hush}><img id="img-{p["id"]}" src="{src}"{srcset_of(src, REEL_SIZES) if interactive else srcset_of(src)} alt="{e(cap)}" loading="{"eager" if i < 1 else "lazy"}" width="800" height="1000">{tag}</a>'
            f'<div class="row"><h3><a href="{href}">{e(p["name"])}</a></h3><div class="dots">{dots}</div></div>'
            f'<div class="sub">{e(p["alt"])} · {e(p["load"])}</div>'
            f'<div class="actions"><a class="link" href="{href}" aria-label="Details: {e(p["name"])}">Details</a><a class="ask" id="ask-{p["id"]}" aria-label="Enquire about {e(p["name"])}" href="{e(wa_link("Hello Satyam Pavers, I would like to enquire about " + p["name"] + " (" + COLOURS[p["c"]].lower() + ")."))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Enquire</a>{cmp}</div>'
            '</article>')

def products_row(cards, hi=False, top=20):
    """A row or grid of product cards. The pictures look like photos, so a line under them says that they are not."""
    note = ("ब्लॉक के चित्र कंप्यूटर से बने हैं। ज़्यादातर प्रोडक्ट पेज पर हमारी अपनी फ़ोटो भी हैं।" if hi else
            "The block pictures are computer-generated. Most product pages also show our own photos.")
    gap = f' style="margin-top:{top}px"' if top else ""
    few = " few" if cards.count("<article") < 4 else ""      # three cards: a row to swipe on phones, not two and a hole
    return f'<div class="products{few}"{gap}>{cards}</div>\n  <p class="note card-note">{note}</p>'

def faq_html(items, open_first=True):
    return "".join(f'<details{" open" if open_first and i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(items))

def place_html(l, root):
    return (f'<div class="place"><div><h3>{e(l["role"])}</h3><p>{e(addr_line(l))}</p></div>'
            f'<div class="row2"><a class="link" href="{root}{l["slug"]}/">About this location</a><a class="link" href="{maps_link(l)}" target="_blank" rel="noopener">{map_words(l)}</a></div></div>')

def enquiry_form(root, product="", city="", message="", hi=False):
    if hi:
        from .hindi import HI_NAMES  # imported here: hindi.py imports this module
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
    msg = f"नमस्ते Satyam Pavers, मुझे {topic} के बारे में कुछ पूछना है।" if hi else f"Hello Satyam Pavers, I have a question about {topic}."
    h, n, b = (("पहले कुछ पूछना है?", "WhatsApp पर लिखिए। साइट की फ़ोटो भेजेंगे तो ब्लॉक सुझाना आसान होगा।", "WhatsApp पर पूछें") if hi else
               ("Have a question first?", "Ask us on WhatsApp. A photo of your site helps us suggest a block.", "Ask on WhatsApp"))
    return f'''<div class="form ask-card">
  <div><div class="label" style="color:var(--ink)">{h}</div><p class="note">{n}</p></div>
  <div><a class="btn btn-ink" href="{e(wa_link(msg))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{b}</a></div>
</div>'''

# trust block: renders only when REVIEWS is filled in (config.py)
def reviews_html(root, hi=False):
    if not REVIEWS: return ""
    items = "".join(f'<figure class="review"><div class="stars" aria-label="{r.get("rating", 5)} out of 5">{"★" * int(r.get("rating", 5))}</div><blockquote>{e(r["text"])}</blockquote>'
                    f'<figcaption><b>{e(r["name"])}</b> · {e(r["place"])}</figcaption></figure>' for r in REVIEWS)
    more = f'<a class="link" href="{e(GBP_REVIEW_URL)}" target="_blank" rel="noopener">{"Google पर रिव्यू लिखें" if hi else "Review us on Google"}</a>' if GBP_REVIEW_URL else ""
    return f'''<section class="reviews" style="margin-top:56px"><div class="label">{"ग्राहकों की राय" if hi else "Reviews from Google"}</div>
  <h2 class="h2">{"ग्राहक क्या कहते हैं" if hi else "What customers say"}</h2><div class="review-grid">{items}</div><p style="margin-top:14px">{more}</p></section>'''
