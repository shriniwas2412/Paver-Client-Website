"""A18: printable one-page A4 specification sheet per product, at /products/<slug>/spec/.

Built only from PRODUCTS (products.py) and CONTACT / LOCATIONS (config.py). No prices, no test results,
no certifications: every value the catalogue does not hold reads "Confirm with us". The page's canonical
points to the product page, and the sheets are left out of sitemap.xml.
"""
from .config import addr_line, BRAND, CONTACT, LEGAL, LOCATIONS, SITE_URL
from .util import e, write, wa_link
from .products import COLOURS, colours_of, PATTERN_NAMES, per_text, thick_text, view_of
from .schema import crumbs, ld
from .shell import footer, head, header

CONFIRM = "Confirm with us"

def spec_url(p): return f'products/{p["slug"]}/spec/'

def spec_rows(p):
    """(label, value, confirmed) rows. confirmed is False where the value is not held in PRODUCTS."""
    size_ok = p["size"] != "On request"
    cover = per_text(p) + (" blocks per sq ft" if p.get("per") else "")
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
.ss{max-width:820px;margin:0 auto;padding:24px 20px 56px}
.ss-bar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:20px}
.ss-sheet{background:#fff;color:#151412;border:1px solid #d9d6cf;padding:28px 32px;font-size:14px;line-height:1.5}
.ss-sheet h1{font-size:26px;line-height:1.15;margin:4px 0 6px}
.ss-top{display:flex;justify-content:space-between;gap:16px;align-items:flex-start;border-bottom:2px solid #151412;padding-bottom:10px;margin-bottom:14px}
.ss-brand{font:600 15px/1.2 "Barlow Condensed",sans-serif;letter-spacing:.08em;text-transform:uppercase}
.ss-kind{font:500 12px/1.2 "Barlow Condensed",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#5b574f}
.ss-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:12px}
.ss-sheet img{display:block;width:100%;height:auto;border:1px solid #d9d6cf}
.ss-sheet figcaption{font-size:11px;color:#5b574f;margin-top:3px}
.ss-sheet table{width:100%;border-collapse:collapse;margin-top:12px}
.ss-sheet th,.ss-sheet td{text-align:left;vertical-align:top;padding:5px 8px;border-bottom:1px solid #d9d6cf;font-size:13px}
.ss-sheet th{width:38%;font-weight:600}
.ss-sheet td.ss-c{font-style:italic;color:#5b574f}
.ss-sheet h2{font-size:15px;margin:14px 0 4px}
.ss-sheet ul{margin:0 0 0 18px;padding:0}
.ss-note{font-size:12px;color:#5b574f;margin-top:10px}
.ss-foot{display:flex;justify-content:space-between;gap:16px;border-top:2px solid #151412;margin-top:16px;padding-top:8px;font-size:12px}
@media (max-width:640px){.ss{padding-inline:16px}.ss-sheet{padding:18px 16px}.ss-grid{grid-template-columns:1fr}.ss-top,.ss-foot{flex-direction:column;gap:6px}.ss-top>div,.ss-foot>div{text-align:left!important}.ss-bar .btn{flex:1 1 auto}}
@page{size:A4;margin:12mm}
@media print{
 html,body{background:#fff!important;color:#000!important}
 header.top,footer,.skip,.ss-bar,.ss-hide,svg[aria-hidden]:not(.ss-keep),[class*="float"],[class*="sticky"],[class*="wa-fab"],.toast{display:none!important}
 main,.wrap,.ss{max-width:none!important;margin:0!important;padding:0!important}
 .ss-sheet{border:0;padding:0;font-size:11pt;color:#000}
 .ss-sheet h1{font-size:20pt}
 .ss-sheet th,.ss-sheet td{font-size:10pt;padding:3pt 6pt}
 .ss-sheet img{max-height:78mm;width:auto;max-width:100%;object-fit:contain}
 .ss-sheet,.ss-sheet table,.ss-grid{break-inside:avoid;page-break-inside:avoid}
 a{color:#000!important;text-decoration:none!important}
}
"""

def build_spec(p):
    root = "../../../"
    url = spec_url(p)
    page_url = f'products/{p["slug"]}/'
    src, _kind, cap = view_of(p, p["c"], root)
    rows = "".join('<tr><th scope="row">%s</th><td%s>%s</td></tr>' % (e(k), "" if ok else ' class="ss-c"', e(v)) for k, v, ok in spec_rows(p))
    best = "".join(f"<li>{e(b)}</li>" for b in p["best"])
    sites = "".join(f'<div><b>{e(l["role"])}:</b> {e(addr_line(l))}</div>' for l in LOCATIONS)
    title = next(t for t in (f'{p["full"]} Specification Sheet — {BRAND}', f'{p["full"]} Spec Sheet — {BRAND}', f'{p["name"]} Spec Sheet — {BRAND}') if len(t) <= 60)
    desc = next(d for d in (f'Printable A4 specification sheet for {p["full"]}: size, thickness, coverage, load class, colours. Unknown values say confirm with us.',
                            f'Printable A4 spec sheet for {p["name"]}: size, thickness, coverage, load class, colours. Unknown values say confirm with us.',
                            f'Printable A4 spec sheet for {p["name"]}: size, thickness, coverage, load and colours. Confirm unknowns with us.') if len(d) <= 160)
    wa = e(wa_link(f'Hello {BRAND}, please confirm the specification for {p["full"]}.'))
    main = f'''<main id="main"><div class="wrap ss">
  <div class="ss-bar"><a class="btn btn-line" href="{root}{page_url}">Back to product page</a><button class="btn btn-primary" type="button" onclick="window.print()">Print or save as PDF</button><span class="note">Sized for A4. Values are typical; confirm with us for your order.</span></div>
  <article class="ss-sheet">
    <div class="ss-top"><div><div class="ss-brand">{BRAND}</div><div class="ss-kind">Product specification sheet</div></div><div style="text-align:right"><div class="ss-kind">{e(LEGAL)}</div><div>WhatsApp <b>{e(CONTACT["display"])}</b></div></div></div>
    <h1>{e(p["full"])}</h1>
    <p>{e(p["alt"])}. {e(p["desc"])}</p>
    <div class="ss-grid">
      <div><figure><img src="{src}" alt="{e(cap)}" width="1100" height="825"><figcaption>{e(cap)}. Illustration, not a contract sample.</figcaption></figure>
        <h2>Where it works best</h2><ul>{best}</ul></div>
      <div><table><tbody>{rows}</tbody></table></div>
    </div>
    <p class="ss-note">Typical values from our product range. Rows in italics are not yet confirmed for this product: confirm with us before you specify or order. Prices are quoted separately.</p>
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
