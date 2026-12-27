"""Core pages: home, products index, product pages, calculator, projects, contact and 404."""
import re
from urllib.parse import urlparse
from .config import addr_line, BRAND, CONTACT, LOCATIONS, PROJECTS, REVIEWS, SITE_URL, SUPPLY_NOTE
from .util import e, img_size, maps_embed, maps_link, wa_link, wa_number, write
from .products import COLOURS, colours_of, DETAILS, FAQ, images_of, KERB_SECTIONS, P, PATTERN_NAMES, per_text, PRODUCTS, RENDER_COLOURS, thick_text, thickness_answer
from .schema import crumbs, faq_schema, image_nodes, ld, loc_schema, ORG_ID, org_schema
from .shell import ask_card, card, enquiry_form, faq_html, footer, srcset_of, head, header, place_html, reviews_html
from .uses import buy_guides_note, product_guides, uses_for
from .hindi import HI_PRODUCTS

def product_meta_desc(p):
    """Meta description (110-165 chars). Never prints a placeholder: with an unknown size or thickness it is built from the product's answer text."""
    cols = ", ".join(COLOURS[c].lower() for c in colours_of(p)[:4])
    if p["thick"]:
        size = "" if p["size"] == "On request" else p["size"] + ", "
        load = "For foot traffic." if p["load"] == "Foot traffic" else p["load"] + " use."
        for tail in (" Sales office in MP Nagar. Send an enquiry.", " Send an enquiry.", ""):
            d = f'{p["full"]} in Bhopal: {size}{thick_text(p)}, {cols}. {load}{tail}'
            if 110 <= len(d) <= 165: return d
    d = ""
    for sent in re.split(r"(?<=[.])\s+", p["answer"]):
        if len(d) + len(sent) + 1 <= 165: d = (d + " " + sent).strip()
        else: break
    for tail in (" Supplied in Bhopal and Mandideep.", " Supplied in Bhopal.", " Send an enquiry."):
        if len(d) < 110 and len(d + tail) <= 165: d += tail
    if len(d) < 110 or len(d) > 165:
        d = p["answer"][:162].rsplit(" ", 1)[0].rstrip(",;:") + "."
    return d

# ---------- calculator ----------
CALC = [("Rectangular 200×100 mm", 50), ("Zig-Zag (Uni) interlocking", 30), ("I-Shape (Behaton)", 28), ("Square 200×200 mm", 25), ("Hexagon", 24), ("Cosmic interlocking", 20), ("Paver tiles 300×300 mm", 11)]
def build_calc():
    root, slug = "../../", "tools/paver-calculator"
    opts = "".join(f'<option value="{n}">{e(t)}</option>' for t, n in CALC)
    graph = [org_schema(), crumbs([("Home", ""), ("Paver block calculator", slug + "/")]),
             {"@type": "WebApplication", "name": "Paver block quantity calculator", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "isAccessibleForFree": True}]
    main = f'''<main id="main"><section><div class="wrap" style="max-width:820px">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Paver block calculator</span></nav>
  <div class="label">Tool</div>
  <h1 class="h1">Paver block quantity calculator</h1>
  <p class="answer">Enter your area to see roughly how many paver blocks you need, with 5% extra for cutting and breakage. Send the result to us on WhatsApp and we will confirm the exact count and delivery.</p>
  <form class="form" id="calc" data-wa="{CONTACT["wa"]}" style="margin-top:28px;display:grid;gap:16px;max-width:520px">
    <label>Block type<select name="b">{opts}</select></label>
    <label>Length<input name="l" type="number" min="0" step="0.1" inputmode="decimal" value="20"></label>
    <label>Width<input name="w" type="number" min="0" step="0.1" inputmode="decimal" value="10"></label>
    <label>Unit<select name="u"><option value="ft">Feet</option><option value="m">Metres</option></select></label>
  </form>
  <div class="calc-out" aria-live="polite"><div><b id="c-blocks">–</b><span>blocks (approx.)</span></div><div><b id="c-sqft">–</b><span>sq ft</span></div><div><b id="c-sqm">–</b><span>sq m</span></div></div>
  <div class="row2" style="margin-top:20px"><a class="btn btn-primary" id="c-wa" href="#" target="_blank" rel="noopener">Send on WhatsApp</a><a class="link" href="{root}guides/how-to-lay-paver-blocks/">How to lay paver blocks</a></div>
  <p class="muted" style="margin-top:24px;font-size:.9rem">Counts vary slightly with block thickness and pattern. Kerb stones are counted by running length, so tell us the edge length in your message.</p>
  <p style="margin-top:12px">Step by step, with a worked example and kerb lengths: <a class="link" href="{root}guides/how-many-paver-blocks-do-i-need/">how many paver blocks do I need?</a> Then pick a <a class="link" href="{root}guides/paver-block-patterns-herringbone-running-bond-basket-weave/">laying pattern</a> and <a class="link" href="{root}guides/choosing-paver-block-colours/">colour</a>.</p>
</div></section></main>
<script>(()=>{{const f=document.getElementById("calc"),$=i=>document.getElementById(i);function run(){{const l=+f.l.value||0,w=+f.w.value||0,m=f.u.value==="m"?l*w:l*w*0.0929,n=Math.ceil(m*+f.b.value*1.05);$("c-sqm").textContent=m.toFixed(1);$("c-sqft").textContent=Math.round(m*10.764);$("c-blocks").textContent=n.toLocaleString("en-IN");$("c-wa").href="https://wa.me/"+f.dataset.wa+"?text="+encodeURIComponent("Hello Satyam Pavers, I need about "+n+" "+f.b.selectedOptions[0].text+" blocks for "+Math.round(m*10.764)+" sq ft. Please confirm.")}}f.addEventListener("input",run);run()}})()</script>
'''
    write(slug + "/index.html", head(root, slug + "/", "Paver Block Calculator: How Many Do I Need? | Satyam Pavers", "Free paver block quantity calculator. Enter length and width in feet or metres to estimate how many interlocking paver blocks you need, with wastage.", schema=ld(graph)) + header(root) + main + footer(root))

# ---------- pages ----------
def build_home():
    body = open("src/home.html").read()
    body = body.replace('<main id="home">', '<main id="main">', 1)
    body = body.replace("{{GRID}}", "".join(card(p, "", i) for i, p in enumerate(sorted(PRODUCTS, key=lambda p: not (images_of(p) or not p.get("noRender"))))))
    body = body.replace("{{PLACES}}", "".join(place_html(l, "") for l in LOCATIONS))
    body = body.replace("{{FAQ}}", faq_html(FAQ))
    trust = projects_strip("") + (f'<section><div class="wrap">{reviews_html("")}</div></section>' if REVIEWS else "")
    body = body.replace("<!-- VISIT -->", trust + "\n  <!-- VISIT -->", 1)
    graph = [org_schema(), {"@type": "WebSite", "@id": SITE_URL + "#website", "name": BRAND, "url": SITE_URL, "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN"}] + [loc_schema(l) for l in LOCATIONS] + [faq_schema(FAQ),
             {"@type": "ItemList", "name": "Satyam Pavers products", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + "products/" + p["slug"] + "/", "name": p["full"]} for i, p in enumerate(PRODUCTS)]}]
    page = head("", "", "Paver Block Manufacturer in Bhopal & Mandideep | Satyam Pavers",
                "Concrete paver blocks, interlocking tiles and kerb stones for Bhopal and Mandideep. 14 ranges, 60–100 mm. Design your floor online and send an enquiry.",
                schema=ld(graph), extra='<link rel="preload" as="image" href="assets/img/scenes/hero.webp" fetchpriority="high">\n')
    write("index.html", page + header("") + body + footer(""))

def build_products_index():
    root = "../"
    cards = "".join(card(p, root, i, interactive=False) for i, p in enumerate(PRODUCTS))
    rows = "".join(f'<tr><td><a href="{p["slug"]}/">{e(p["full"])}</a></td><td class="mono">{e(p["size"])}</td><td class="mono">{thick_text(p)}</td><td>{e(p["load"])}</td></tr>' for p in PRODUCTS)
    graph = [org_schema(), crumbs([("Home", ""), ("Products", "products/")]),
             {"@type": "CollectionPage", "name": "Paver blocks, tiles and kerb stones", "url": SITE_URL + "products/", "about": {"@id": ORG_ID}}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Products</span></nav>
  <div class="head"><div><div class="label">Catalogue</div><h1 class="h1">Paver blocks, tiles &amp; kerb stones</h1>
  <p class="answer">{BRAND} supplies 14 ranges of concrete paving in Bhopal and nearby districts: interlocking paver blocks (zig-zag, I-shape, rectangular, square, diamond, cosmic, Combo 5), decorative finishes (slate, anti-skid, cobble, speckled, hexagon 3D tiles), concrete paver tiles and kerb stones, in 60, 80 and 100 mm for foot traffic up to heavy vehicles.</p></div></div>
  <div class="products">{cards}</div>
  <h2 class="h2" style="margin-top:64px">Size and thickness at a glance</h2>
  <div class="tbl" style="margin-top:16px"><table class="spec"><thead><tr><th>Product</th><th>Size</th><th>Thickness</th><th>Load</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="note" style="margin-top:8px">Typical values. Confirm the exact size and thickness for your order with our team. {SUPPLY_NOTE}</p>
  <h2 class="h2" style="margin-top:64px">Interlocking tiles or paver blocks?</h2>
  <p style="margin-top:12px;max-width:72ch">Many buyers ask for "interlocking tiles". In the trade these are interlocking paver blocks: solid concrete blocks laid dry on a bed of sand, held in place by their shape, by the sand packed into the joints and by kerbs at the edges. Our interlocking shapes are the <a class="link" href="zig-zag-paver-blocks/">zig-zag (uni) block</a>, the <a class="link" href="i-shape-paver-blocks/">I-shape (Behaton) block</a>, the <a class="link" href="cosmic-paver-blocks/">cosmic block</a> and the <a class="link" href="diamond-paver-blocks/">diamond block</a>; rectangular and square blocks lock through their laying pattern.</p>
  <p style="margin-top:12px;max-width:72ch">They are not the same as <a class="link" href="paver-tiles/">paver tiles</a>, which are thin flat tiles, 25 or 30 mm thick, laid on mortar over an existing slab. Interlocking blocks come in 60, 80 and 100 mm, let rainwater drain through the joints, take vehicles when the right thickness is used, and can be lifted and re-laid if a pipe or cable needs work. If you are paving open ground for cars, you want interlocking blocks; if you are finishing a terrace or a footpath on a slab, paver tiles may suit. The <a class="link" href="../guides/uni-paver-vs-behaton-vs-rectangular/">uni vs Behaton vs rectangular guide</a> explains which shape interlocks best for each load, and <a class="link" href="kerb-stones/">kerb stones</a> hold every edge. For the names buyers use and what to ask for, read <a class="link" href="../guides/interlocking-tiles-vs-paver-blocks/">interlocking tiles vs paver blocks</a>.</p>
</div></section></main>
'''
    write("products/index.html", head(root, "products/", "Paver Block Types & Sizes | Interlocking Tiles — Satyam Pavers",
          "All 14 Satyam Pavers ranges: zig-zag, I-shape, rectangular, square, diamond, cosmic, hexagon, slate, anti-skid, cobble, tiles and kerb stones. Sizes and uses.", schema=ld(graph)) + header(root) + main + footer(root))

def rich(text, root):
    """Escape copy from products.DETAILS, then turn [[id]] into a product link and [[g:slug|text]] into a site link."""
    t = e(text)
    t = re.sub(r"\[\[g:([\w/-]+)\|([^\]]+)\]\]", lambda m: f'<a class="link" href="{root}{m.group(1)}/">{m.group(2)}</a>', t)
    return re.sub(r"\[\[(\w+)\]\]", lambda m: f'<a class="link" href="{root}products/{P(m.group(1))["slug"]}/">{e(P(m.group(1))["full"])}</a>', t)

def product_sections(p, root):
    secs = KERB_SECTIONS if p["id"] == "curved" else DETAILS.get(p["id"], {}).get("sections", [])
    return "".join(f'<h2 class="h2" style="margin-top:56px">{e(h)}</h2><p style="margin-top:12px;max-width:72ch">{rich(t, root)}</p>' for h, t in secs)

def product_faq(p):
    out = []
    if p["thick"]:
        out.append((f'What thickness of {p["name"].lower()} should I use?', thickness_answer(p)))
    elif p["id"] == "curved":
        out.append(("Which kerb stones do I need?", "Straight kerbs for straight edges, curved kerbs for bends, roundabouts and tree rings, a drop where vehicles or wheelchairs cross, and a channel where rainwater must run along the kerb to a drain. We supply straight and curved kerbs; send your layout and we confirm profiles and sizes for each edge."))
        out.append(("Are you a kerb stone manufacturer in Bhopal?", f"Our factory is in Mandideep, about 25 km from Bhopal, and our sales office is in MP Nagar. {SUPPLY_NOTE} Straight and curved kerbs can go on the same truck as the paver blocks, and the date is confirmed with your order."))
        out.append(("Do I need kerbs for a home driveway?", "Yes, along every open edge that is not already held by a wall or slab. Without a kerb the edge blocks spread under car wheels and the joints open."))
    else:
        out.append((f'What size and thickness are {p["full"]}?', f'We confirm the size and thickness of {p["full"]} with your order. Tell us where they will be laid and what will cross them, and confirm with us before you plan the sub-base, because the base depth depends on the block and the load.'))
    if p.get("per") or p.get("perSet"):
        cov = f'about {p["per"]} blocks per square foot' if p.get("per") else f'one set per {p["perSet"]} square feet'
        out.append((f'How many {p["name"].lower()} blocks do I need?', f'Plan on {cov}, plus about 5% for cutting at the edges. For 1,000 sq ft that is roughly ' + (f'{round(1000*1.05*p["per"]):,} blocks.' if p.get("per") else f'{round(1000*1.05/p["perSet"]):,} sets.')))
    out.append((f'Which colours are available?', 'The colours listed for this range are ' + ", ".join(COLOURS[c].lower() for c in colours_of(p)) + '. Ask us which are in stock, and about other colours for larger orders.'))
    out.append((f'Do you deliver {p["name"].lower()} to my site?', 'We take orders across Bhopal and for Obedullaganj, Raisen, Sehore, Vidisha, Narmadapuram and Indore. Send your site location; the delivery date is confirmed with your order.'))
    return out

def build_product(p, idx):
    root = "../../"
    # each picture: file, alt text, kind, short caption that says plainly what the picture is
    gallery = [(root + f'assets/img/{x["f"]}.webp', x["cap"], x["kind"], f'Stock photo · {x["cap"]}' if x["kind"] == "stock" else "Computer-generated illustration, not a site photo") for x in images_of(p)]
    if not p.get("noRender"):
        gallery += [(root + f'assets/img/laid/{p["id"]}-{c}.webp', f'{p["name"]} pattern preview in {COLOURS[c].lower()} (computer-generated)', False, f'{COLOURS[c]} · computer-generated preview') for c in RENDER_COLOURS]
    if not gallery: gallery = [(root + "assets/img/stock/placeholder.webp", p["full"], False, p["full"])]
    main_img = gallery[0]
    thumbs = "".join(f'<figure class="pg"><img src="{s}"{srcset_of(s, "(min-width: 900px) 220px, 50vw")} alt="{e(c)}" loading="lazy" width="{img_size(s[len(root):])[0]}" height="{img_size(s[len(root):])[1]}"><figcaption>{e(cap)}</figcaption></figure>' for s, c, r, cap in gallery[1:])
    # never more than one "On request" row: an unknown size and thickness share one row
    dims = ([("Size and thickness", "On request: confirm with us for your order")] if p["size"] == "On request" and not p["thick"]
            else [("Size", p["size"]), ("Thickness", thick_text(p))])
    cover = per_text(p) + (" blocks per sq ft" if p.get("per") else "")
    if cover == "Ask us": cover = "Worked out from your area when you enquire"
    spec = dims + [("Coverage", cover),
            ("Load", p["load"]), ("Laying patterns", ", ".join(PATTERN_NAMES[k] for k in p["patterns"]) or ("Straight runs and curves" if p["id"] == "curved" else p.get("lay", "Ask us"))),
            ("Colours", ", ".join(COLOURS[c] for c in colours_of(p))), ("Supplied from", "Our Mandideep factory or a partner manufacturer")]
    spec_rows = "".join(f'<tr><th scope="row">{k}</th><td>{e(v)}</td></tr>' for k, v in spec)
    best = "".join(f"<li>{e(b)}</li>" for b in p["best"])
    faqs = product_faq(p)
    related = [P(i) for i in DETAILS.get(p["id"], {}).get("related", [])] or [q for q in PRODUCTS if q["id"] != p["id"] and set(q["uses"]) & set(p["uses"])][:3]
    rel = "".join(card(q, root, 9, interactive=False) for q in related)
    others = " · ".join(f'<a href="{root}products/{q["slug"]}/">{e(q["full"])}</a>' for q in PRODUCTS if q["id"] != p["id"])
    sections = product_sections(p, root)
    studio = f'<a class="link" href="{root}#studio">Try it in the pattern studio</a>' if p["patterns"] else ""
    wa = e(wa_link(f'Hello Satyam Pavers, I would like to enquire about {p["full"]}.'))
    url = f'products/{p["slug"]}/'
    ul = uses_for(p["id"])
    uses_links = ('<p class="note" style="margin-top:10px">Used for: ' + " · ".join(f'<a href="{root}uses/{u["slug"]}/">{e(u["short"])}</a>' for u in ul) + '</p>') if ul else ""
    itl = '' if p["id"] == "curved" else f'<p class="note" style="margin-top:10px">Asked for "interlocking tiles"? Read <a href="{root}guides/interlocking-tiles-vs-paver-blocks/">interlocking tiles vs paver blocks</a>.</p>'
    hi_link = f' · <a href="{root}hi/products/{p["slug"]}/" lang="hi">हिंदी में पढ़ें</a>' if p["id"] in HI_PRODUCTS else ""
    graph = [org_schema(), crumbs([("Home", ""), ("Products", "products/"), (p["full"], url)]),
             {"@type": "Product", "@id": SITE_URL + url + "#product", "name": p["full"], "description": p["answer"], "sku": "SP-" + p["code"],
              "image": [SITE_URL + s[len(root):] for s, *_ in gallery], "brand": {"@type": "Brand", "name": BRAND},
              "category": "Concrete paving", "material": "Concrete",
              "additionalProperty": [{"@type": "PropertyValue", "name": k, "value": v} for k, v in spec[:5]]},
             faq_schema(faqs)] + image_nodes(url, p["full"], main_img[0][len(root):], main_img[1], "en-IN")
    title = next(t for t in (f'{p["full"]} in Bhopal | Sizes, Thickness & Colours — {BRAND}', f'{p["full"]} in Bhopal | Sizes & Colours — {BRAND}', f'{p["full"]} in Bhopal — {BRAND}', f'{p["full"]} — {BRAND}') if len(t) <= 60 or t.endswith(f'— {BRAND}') and len(t) <= 65)
    desc = product_meta_desc(p)
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <a href="{root}products/">Products</a> / <span>{e(p["full"])}</span></nav>
  <div class="prod">
    <figure class="gal"><img src="{main_img[0]}"{srcset_of(main_img[0], "(min-width: 900px) 50vw, 100vw")} alt="{e(main_img[1])}" width="{img_size(main_img[0][len(root):])[0]}" height="{img_size(main_img[0][len(root):])[1]}" fetchpriority="high"><figcaption>{e(main_img[3])}</figcaption></figure>
    <div class="prod-info">
      <div class="label">{e(p["alt"])}</div>
      <h1 class="h1">{e(p["full"])}</h1>
      <p class="answer">{e(p["answer"])}</p>
      <p>{e(p["desc"])}</p>
      <div class="row2"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Send enquiry</a>{studio}</div>
    </div>
  </div>
  <div class="prod-cols">
    <div><h2 class="h2">Specifications</h2><div class="tbl" style="margin-top:14px"><table class="spec"><tbody>{spec_rows}</tbody></table></div>
      <p class="note" style="margin-top:8px">Typical values. Confirm exact size, grade and stock for your order. <a class="link" href="spec/">Printable A4 specification sheet</a></p></div>
    <div><h2 class="h2">Where it works best</h2><ul class="asklist" style="margin-top:14px">{best}</ul>
      <p class="note" style="margin-top:14px">Not sure about thickness? See the <a href="{root}#load">load guide</a>.</p>
      {uses_links}
      {itl}
      <p class="note" style="margin-top:10px">Pricing: <a href="{root}guides/paver-block-price-bhopal/">what decides the price of paver blocks</a>{hi_link}</p>
      {buy_guides_note(product_guides(p), root, top=10)}
      <div style="margin-top:20px">{ask_card(p["full"])}</div></div>
  </div>
  {f'<div class="pgs">{thumbs}</div>' if thumbs else ''}
  {sections}
  <div class="faq" style="margin-top:72px"><div><div class="label">FAQ</div><h2 class="h2">{e(p["name"])} questions</h2></div><div>{faq_html(faqs)}</div></div>
  <h2 class="h2" style="margin-top:72px">Related products</h2>
  <div class="products" style="margin-top:20px">{rel}</div>
  <p class="note" style="margin-top:20px;max-width:80ch">The full range: {others}.</p>
</div></section>
<div class="final"><div class="wrap"><div><div class="label">Send enquiry</div><h2>Need {e(p["name"].lower())} for your site?</h2><p style="color:var(--hero-muted);margin-top:8px">Tell us your area, thickness and colour, and we will send you a quote.</p></div>
  <div class="phone"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Send enquiry on WhatsApp</a><a class="btn btn-line" href="{root}contact/">Enquiry form</a></div></div></div>
</main>
'''
    write(url + "index.html", head(root, url, title, desc, img=main_img[0][len(root):], schema=ld(graph)) + header(root) + main + footer(root))

# ---------- projects: render only when PROJECTS is filled in (config.py) ----------
def project_card(pr, root):
    p = P(pr["product"])
    img = f'<img src="{root}{pr["photo"]}" alt="{e(p["name"])} paver blocks at {e(pr["site"])}, {e(pr["place"])}" loading="lazy" width="1200" height="900">' if pr.get("photo") else ""
    facts = " · ".join(x for x in [f'{pr["sqft"]:,} sq ft' if pr.get("sqft") else "", str(pr["year"]) if pr.get("year") else ""] if x)
    return (f'<article class="project">{img}<div class="project-body"><div class="label">{e(pr["place"])}</div><h3>{e(pr["site"])}</h3>'
            f'<p><a href="{root}products/{p["slug"]}/">{e(p["full"])}</a>{" · " + e(pr["note"]) if pr.get("note") else ""}</p><p class="note">{facts}</p></div></article>')

def projects_strip(root):
    if not PROJECTS: return ""
    return f'''<section id="projects"><div class="wrap"><div class="head"><div><div class="label">Projects</div><h2>Sites we have supplied</h2></div></div>
  <div class="project-grid">{"".join(project_card(pr, root) for pr in PROJECTS[:3])}</div>
  <p style="margin-top:20px"><a class="link" href="{root}projects/">See all projects</a></p></div></section>'''

def build_projects():
    if not PROJECTS: return
    root = "../"
    graph = [org_schema(), crumbs([("Home", ""), ("Projects", "projects/")]), {"@type": "CollectionPage", "name": "Satyam Pavers projects", "url": SITE_URL + "projects/", "about": {"@id": ORG_ID}}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Projects</span></nav>
  <div class="label">Projects</div><h1 class="h1">Paver projects in Bhopal and nearby</h1>
  <p class="answer">Driveways, colony roads, car parks and yards paved with blocks supplied by {BRAND}.</p>
  <div class="project-grid" style="margin-top:28px">{"".join(project_card(pr, root) for pr in PROJECTS)}</div>
  {reviews_html(root)}
</div></section></main>
'''
    write("projects/index.html", head(root, "projects/", "Paver Block Projects in Bhopal | Satyam Pavers", "Driveways, colony roads, car parks and factory yards in Bhopal and nearby towns, paved with blocks supplied by Satyam Pavers.", schema=ld(graph)) + header(root) + main + footer(root))

def build_contact():
    root = "../"
    places = "".join(f'<div class="loc-card"><div class="label">{e(l["role"])}</div><h2 class="h2" style="font-size:1.8rem">{e(l["name"])}</h2><address class="addr">{e(addr_line(l))}</address><div class="row2"><a class="link" href="{maps_link(l)}" target="_blank" rel="noopener">Directions</a><a class="link" href="../{l["slug"]}/">Location page</a></div><iframe class="map" title="Map: {e(l["name"])}" src="{maps_embed(l)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>' for l in LOCATIONS)
    graph = [org_schema()] + [loc_schema(l) for l in LOCATIONS] + [crumbs([("Home", ""), ("Contact", "contact/")]), {"@type": "ContactPage", "url": SITE_URL + "contact/", "name": "Contact Satyam Pavers"}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Contact</span></nav>
  <div class="prod-cols" style="margin-top:0;align-items:start">
    <div><div class="label">Contact</div><h1 class="h1">Send an enquiry</h1>
      <p class="answer">Tell us what you are paving, the area in square feet and your site location. Our sales team replies on WhatsApp.</p>
      <p style="margin-top:16px">Enquiries are on WhatsApp only: <b>{wa_number("num")}</b> <button type="button" class="copy-btn" data-copy>Copy number</button></p>
      <p class="note" style="margin-top:6px">Please send a message instead of calling.</p></div>
    <div>{enquiry_form(root)}</div>
  </div>
  <div class="locs">{places}</div>
</div></section></main>
'''
    write("contact/index.html", head(root, "contact/", "Contact Satyam Pavers | Paver Block Enquiry, Bhopal & Mandideep",
          "Send an enquiry for paver blocks and kerb stones. Sales office: Kanha Building, Zone-II, MP Nagar, Bhopal. Factory: Mandideep.", schema=ld(graph)) + header(root) + main + footer(root))

def build_404():
    root = urlparse(SITE_URL).path or "/"
    main = f'<main id="main"><section><div class="wrap"><h1 class="h1">Page not found</h1><p class="answer">This page has moved. Try our <a href="{root}products/">products</a> or <a href="{root}contact/">send an enquiry</a>.</p></div></section></main>'
    page = head(root, "404.html", "Page not found — Satyam Pavers", "This page could not be found.").replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    write("404.html", page + header(root) + main + footer(root))
