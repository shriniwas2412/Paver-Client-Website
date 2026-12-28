"""Small shared helpers: HTML escaping, file writing, WhatsApp and Google Maps links."""
import html, os, re
from .config import CONTACT, GEO

e = html.escape
def wa_link(msg):
    from urllib.parse import quote
    return f'https://wa.me/{CONTACT["wa"]}?text={quote(msg)}'
WA_HELLO = "Hello Satyam Pavers, I would like to send an enquiry about paver blocks."
WA_HELLO_HI = "नमस्ते Satyam Pavers, मुझे पेवर ब्लॉक के बारे में पूछताछ करनी है।"
def wa_number(cls="", prefix="", msg=WA_HELLO):
    """The business number, shown as a WhatsApp link. There are no tel: links on this site."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(wa_link(msg))}" target="_blank" rel="noopener">{prefix}<span class="nb">{CONTACT["display"]}</span></a>'
def hi_wa_number(cls="", prefix=""):
    return wa_number(cls, prefix, WA_HELLO_HI)
def _map_q(l):
    from urllib.parse import quote_plus
    at = GEO.get(l["id"])
    return f"{at[0]},{at[1]}" if at else quote_plus(l["maps"])
def maps_link(l): return "https://www.google.com/maps/search/?api=1&query=" + _map_q(l)
def maps_embed(l): return "https://maps.google.com/maps?q=" + _map_q(l) + "&output=embed"
def maps_frame(l, title):
    """The box for a map. Google's scripts for one weigh more than the page itself, so core.js puts the map in only when the visitor
    comes near it. Without JavaScript the browser loads it."""
    s, t = e(maps_embed(l)), e(title)
    return (f'<div class="map" data-map="{s}" data-title="{t}"><noscript><iframe title="{t}" src="{s}" loading="lazy" '
            'referrerpolicy="no-referrer-when-downgrade"></iframe></noscript></div>')
def map_exact(l): return l["id"] in GEO or not l.get("near")
def map_words(l, hi=False, exact=("Directions", "रास्ता देखें")):
    """What a map link says: directions, or only a map of the town while the exact point is not known."""
    return (exact if map_exact(l) else (f'Map of {l["city"]}', "मंडीदीप का नक्शा"))[hi]
def map_note(l, hi=False):
    if map_exact(l): return ""
    return '<p class="note">' + ("नक्शे में सिर्फ़ शहर दिखता है। आने से पहले WhatsApp पर हमसे सही लोकेशन माँग लीजिए।" if hi else "The map shows the town only. Ask us for the exact location on WhatsApp before you come.") + "</p>"

_SLIM = re.compile(r"(<(pre|textarea|script|style)\b.*?</\2>)|<!--.*?-->|\n\s+", re.S)
def slim(html):
    """A finished page without its comments and indentation. Scripts, styles, <pre> and <textarea> stay as written."""
    return _SLIM.sub(lambda m: m[1] or ("\n" if m[0][0] == "\n" else ""), html)
def _twin(html):
    """The footer's link to the other language opens the same page there (head() wrote its address on <html>); pages without a twin keep the general one."""
    m = re.search(r'<html[^>]* data-alt="([^"]+)"', html)
    return re.sub(r'href="([^"]*)" data-twin', lambda x: f'href="{m[1] if m else x[1]}"', html)
def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(slim(_twin(text)) if path.endswith(".html") else text)

_SIZES = {}
def img_size(rel):
    """Real pixel size (w, h) of a site-relative image file, so markup and schema state true dimensions."""
    if rel not in _SIZES:
        from PIL import Image
        _SIZES[rel] = Image.open(rel).size
    return _SIZES[rel]
