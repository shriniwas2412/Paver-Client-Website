"""A18: printable one-page A4 specification sheet per product, at /products/<slug>/spec/.

Built only from PRODUCTS (products.py) and CONTACT / LOCATIONS (config.py). No prices, no test results,
no certifications: every value the catalogue does not hold reads "Confirm with us". The page's canonical
points to the product page, and the sheets are left out of sitemap.xml.
"""
import re

from .config import addr_line, BRAND, CONTACT, LEGAL, LOCATIONS, SITE_URL
from .util import e, img_size, write, wa_link
from .products import COLOURS, colours_of, cover_text, DETAILS, images_of, KERB_SECTIONS, laid_colours, LINK, link_text, PATTERN_NAMES, thick_text, view_of
from .schema import crumbs, ld
from .shell import footer, head, header

CONFIRM = "Confirm with us"

def spec_url(p): return f'products/{p["slug"]}/spec/'

def spec_rows(p):
    """(label, value, confirmed) rows. confirmed is False where the value is not held in PRODUCTS."""
    size_ok = p["size"] != "On request"
    cover = cover_text(p)
    if cover == "Ask us": cover = CONFIRM
    pats = ", ".join(PATTERN_NAMES[k] for k in p["patterns"]) or ("Straight runs and curves" if p["id"] == "curved" else p.get("lay", CONFIRM))
    rows = [("Product code", "SP-" + p["code"], True),
            ("Size (L × W)", p["size"] if size_ok else CONFIRM, size_ok),
            ("Thickness", thick_text(p) if p["thick"] else CONFIRM, bool(p["thick"])),
            ("Coverage", cover, cover != CONFIRM),
            ("Load class", p["load"], True),
            ("Laying patterns", pats, pats != CONFIRM),
            ("Colours", ", ".join(COLOURS[c] for c in colours_of(p)), True),
            ("Compressive strength / grade", CONFIRM, False),
            ("Water absorption", CONFIRM, False),
            ("Weight per piece", CONFIRM, False),
            ("Supplied from", "Our Mandideep factory or a partner manufacturer", True)]
    return rows

PRINT_CSS = """
.ss{max-width:860px;margin:0 auto;padding:24px 20px 56px}
.ss-bar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:20px}
.ss-sheet{background:#fff;color:#151412;border:1px solid #d9d6cf;border-radius:14px;padding:34px 38px;font-size:14px;line-height:1.5}
.ss-sheet h1{font:500 38px/1.08 var(--serif);letter-spacing:-.02em;text-transform:none;margin:0 0 8px}
.ss-sheet h2{font:600 13px/1.2 var(--display);letter-spacing:.1em;text-transform:uppercase;color:#8a3a26;margin:18px 0 6px}
.ss-sheet p{margin:0}
.ss-top{display:flex;justify-content:space-between;gap:16px;align-items:flex-start;border-bottom:1.5px solid #151412;padding-bottom:12px;margin-bottom:20px}
.ss-brand{display:flex;align-items:center;gap:8px;font:600 18px/1.1 var(--display);letter-spacing:.06em;text-transform:uppercase}
.ss-kind{font:500 12px/1.3 var(--display);letter-spacing:.1em;text-transform:uppercase;color:#5b574f;margin-top:4px}
.ss-grid{display:grid;grid-template-columns:1fr 1.12fr;gap:26px;margin-top:18px}
.ss-grid.ss-notes{grid-template-columns:minmax(0,var(--a,1fr)) minmax(0,1fr);margin-top:0}
.ss-sheet figure{margin:0}
.ss-sheet img{display:block;width:100%;height:auto;border-radius:8px}
.ss-photo img{aspect-ratio:4/3;object-fit:cover}
.ss-sheet figcaption{font-size:11px;line-height:1.35;color:#5b574f;margin-top:5px}
.ss-sheet table{width:100%;border-collapse:collapse}
.ss-sheet th,.ss-sheet td{text-align:left;vertical-align:top;padding:6px 8px 6px 0;border-bottom:1px solid #e3dfd6;font-size:13px;line-height:1.4}
.ss-sheet th{width:40%;font-weight:600}
.ss-sheet td.ss-c{font-style:italic;color:#5b574f}
.ss-sheet ul{margin:0 0 0 18px;padding:0}
.ss-colours{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.ss-colours img{aspect-ratio:1;object-fit:cover}
.ss-colours figcaption{font-size:12px;color:#151412}
.ss-note{font-size:12px;color:#5b574f}
.ss-foot{display:flex;justify-content:space-between;gap:16px;border-top:1.5px solid #151412;margin-top:20px;padding-top:10px;font-size:12px}
@media (max-width:640px){.ss{padding-inline:16px}.ss-sheet{padding:22px 18px}.ss-sheet h1{font-size:30px}.ss-grid,.ss-grid.ss-notes{grid-template-columns:1fr;gap:16px}.ss-colours{grid-template-columns:repeat(3,1fr)}.ss-top,.ss-foot{flex-direction:column;gap:6px}.ss-top>div,.ss-foot>div{text-align:left!important}.ss-bar .btn{flex:1 1 auto}}
@page{size:A4;margin:12mm}
@media print{
 html,body{background:#fff!important;color:#000!important}
 header.top,footer,.skip,.ss-bar,.ss-hide,svg[aria-hidden]:not(.ss-keep),[class*="float"],[class*="sticky"],[class*="wa-fab"],.toast{display:none!important}
 main,.wrap,.ss{max-width:none!important;margin:0!important;padding:0!important}
 .ss-sheet{border:0;border-radius:0;padding:0;font-size:9.5pt;color:#000;display:flex;flex-direction:column;min-height:250mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .ss-sheet h1{font-size:25pt}
 .ss-sheet h2{margin:9pt 0 3pt;font-size:9.5pt}
 .ss-top{margin-bottom:10pt}
 .ss-grid{grid-template-columns:1fr 1.12fr;gap:7mm;margin-top:9pt}.ss-grid.ss-notes{grid-template-columns:minmax(0,var(--a,1fr)) minmax(0,1fr);margin-top:0}
 .ss-colours{grid-template-columns:repeat(6,1fr);gap:3mm}
 .ss-sheet th,.ss-sheet td{font-size:9pt;padding:3pt 5pt 3pt 0}
 .ss-sheet figcaption,.ss-note,.ss-foot{font-size:8pt}
 .ss-foot{margin-top:auto}
 .ss-top,.ss-foot{flex-direction:row}
 .ss-sheet,.ss-sheet table,.ss-grid,.ss-colours{break-inside:avoid;page-break-inside:avoid}
 a{color:#000!important;text-decoration:none!important}
}
"""

def notes_of(p):
    """The product page's laying and care notes as plain text (no links, since the sheet is made for paper)."""
    secs = dict(KERB_SECTIONS if p["id"] == "curved" else DETAILS.get(p["id"], {}).get("sections", []))
    def plain(t):
        t = re.sub(r"\[\[g:[^|\]]+\|([^\]]+)\]\]", r"\1", t)
        return LINK.sub(link_text, t)
    return [(k, plain(secs[k])) for k in ("Laying notes", "Care notes") if k in secs]

def build_spec(p):
    root = "../../../"
    url = spec_url(p)
    page_url = f'products/{p["slug"]}/'
    # our own photo where we have one, else the computer-made picture, and the caption says which
    real = next((x for x in images_of(p) if x["kind"] == "real"), None)
    if real: src, cap, note = root + "assets/img/" + real["f"] + ".webp", real["cap"], real["label"]
    else:
        src, _kind, cap = view_of(p, p["c"], root)
        if "computer-generated" not in cap: cap += " (computer-generated)"
        note = cap
    w, h = img_size(src[len(root):])
    rows = "".join('<tr><th scope="row">%s</th><td%s>%s</td></tr>' % (e(k), "" if ok else ' class="ss-c"', e(v)) for k, v, ok in spec_rows(p))
    best = "".join(f"<li>{e(b)}</li>" for b in p["best"])
    laid = laid_colours(p)
    swatches = f'''
    <h2>Colours</h2>
    <div class="ss-colours">{"".join(f'<figure><img src="{root}assets/img/laid/{p["id"]}-{c}-400.webp" alt="{e(p["name"])} in {COLOURS[c].lower()}, computer-generated" width="400" height="500"><figcaption>{COLOURS[c]}</figcaption></figure>' for c in laid)}</div>
    <p class="ss-note" style="margin-top:4px">Computer-generated previews. Shades vary between batches, so ask to see a block before a large order.</p>''' if laid else ""
    notes = "".join(f"<div><h2>{e(k)}</h2><p>{e(v)}</p></div>" for k, v in notes_of(p))
    if notes:   # the longer note gets the wider column, so the sheet stays on one page
        size = [len(v) for _k, v in notes_of(p)]
        wide = max(1, min(2.4, size[0] / size[1])) if len(size) == 2 else 1
        notes = f'''
    <div class="ss-grid ss-notes" style="--a:{wide:.2g}fr">{notes}</div>'''
    sites = "".join(f'<div><b>{e(l["role"])}:</b> {e(addr_line(l))}</div>' for l in LOCATIONS)
    title = next(t for t in (f'{p["full"]} Specification Sheet — {BRAND}', f'{p["full"]} Spec Sheet — {BRAND}', f'{p["name"]} Spec Sheet — {BRAND}') if len(t) <= 60)
    desc = next(d for d in (f'Printable A4 specification sheet for {p["full"]}: size, thickness, coverage, load class, colours. Unknown values say confirm with us.',
                            f'Printable A4 spec sheet for {p["name"]}: size, thickness, coverage, load class, colours. Unknown values say confirm with us.',
                            f'Printable A4 spec sheet for {p["name"]}: size, thickness, coverage, load and colours. Confirm unknowns with us.') if len(d) <= 160)
    wa = e(wa_link(f'Hello {BRAND}, please confirm the specification for {p["full"]}.'))
    main = f'''<main id="main"><div class="wrap ss">
  <div class="ss-bar"><a class="btn btn-line" href="{root}{page_url}">Back to product page</a><button class="btn btn-primary" type="button" onclick="window.print()">Print or save as PDF</button><span class="note">Sized for A4. Values are typical; confirm with us for your order.</span></div>
  <article class="ss-sheet">
    <div class="ss-top"><div><div class="ss-brand"><svg class="ss-keep" width="26" height="26" aria-hidden="true"><use href="#logo"/></svg>{BRAND}</div><div class="ss-kind">Product specification sheet</div></div><div style="text-align:right"><div class="ss-kind">{e(LEGAL)}</div><div>WhatsApp <b>{e(CONTACT["display"])}</b></div></div></div>
    <h1>{e(p["full"])}</h1>
    <p>{e(p["alt"])}. {e(p["desc"])}</p>
    <div class="ss-grid">
      <div><figure class="ss-photo"><img src="{src}" alt="{e(cap)}" width="{w}" height="{h}"><figcaption>{e(note)}. For reference, not a contract sample.</figcaption></figure>
        <h2>Where it works best</h2><ul>{best}</ul></div>
      <div><table><tbody>{rows}</tbody></table></div>
    </div>{swatches}{notes}
    <p class="ss-note" style="margin-top:14px">Typical values from our product range. Rows in italics are not yet confirmed for this product: confirm with us before you specify or order. Prices are quoted separately.</p>
    <div class="ss-foot"><div>{sites}</div><div style="text-align:right">WhatsApp enquiries: <b>{e(CONTACT["display"])}</b><br>{SITE_URL[8:].rstrip("/")}/{page_url}</div></div>
  </article>
  <p class="ss-hide note" style="margin-top:14px"><a class="link" href="{wa}" target="_blank" rel="noopener">Ask us to confirm these values on WhatsApp</a></p>
</div></main>
'''
    html = head(root, url, title, desc, img=src[len(root):], schema=ld([crumbs([("Home", ""), ("Products", "products/"), (p["full"], page_url), ("Specification sheet", url)])]),
                extra=f"<style>{PRINT_CSS}</style>\n") + header(root) + main + footer(root)
    # the sheet is a print view of the product page: canonical points there
    html = html.replace(f'<link rel="canonical" href="{SITE_URL}{url}">', f'<link rel="canonical" href="{SITE_URL}{page_url}">', 1)
    write(url + "index.html", html)
