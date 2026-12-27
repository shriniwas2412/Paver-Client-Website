"""Small shared helpers: HTML escaping, file writing, WhatsApp and Google Maps links."""
import html, os
from .config import CONTACT

e = html.escape
def wa_link(msg):
    from urllib.parse import quote
    return f'https://wa.me/{CONTACT["wa"]}?text={quote(msg)}'
WA_HELLO = "Hello Satyam Pavers, I would like to send an enquiry about paver blocks."
def wa_number(cls="", prefix="", msg=WA_HELLO):
    """The business number, shown as a WhatsApp link. There are no tel: links on this site."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(wa_link(msg))}" target="_blank" rel="noopener">{prefix}<span class="nb">{CONTACT["display"]}</span></a>'
def maps_link(l):
    from urllib.parse import quote_plus
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(l["maps"])
def maps_embed(l):
    from urllib.parse import quote_plus
    return "https://maps.google.com/maps?q=" + quote_plus(l["maps"]) + "&output=embed"

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(text)

_SIZES = {}
def img_size(rel):
    """Real pixel size (w, h) of a site-relative image file, so markup and schema state true dimensions."""
    if rel not in _SIZES:
        from PIL import Image
        _SIZES[rel] = Image.open(rel).size
    return _SIZES[rel]
