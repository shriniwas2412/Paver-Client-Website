"""Core pages: home, products index, product pages, calculator, projects, contact and 404."""
import re
from urllib.parse import urlparse
from .config import addr_line, BRAND, CONTACT, LOCATIONS, PROJECTS, REVIEWS, SITE_URL, SUPPLY_NOTE
from .util import e, maps_frame, maps_link, WA_HELLO, wa_link, wa_number, write, map_words, map_note
from .products import COLOURS, colours_of, cover_text, DETAILS, FAQ, images_of, KERB_SECTIONS, LINK, link_text, NOUNS, P, PATTERN_NAMES, PRODUCTS, laid_colours, thick_text, thickness_answer, unit_of
from .calc import calc_options, calc_script, calc_table
from .cards import ask_tile, grid, guide_card, notes, read_first, _tile, used_for
from .schema import crumbs, faq_schema, image_nodes, ld, loc_schema, ORG_ID, org_schema
from .viewer import viewer
from .shell import ask_card, card, closing, products_row, enquiry_form, faq_html, footer, head, header, place_html, reviews_html
from .uses import uses_for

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
CALC_NEXT = ("how-many-paver-blocks-do-i-need", "paver-block-patterns-herringbone-running-bond-basket-weave", "paver-block-price-bhopal")
def build_calc():
    from .guides import GUIDES  # imported here: guides.py imports the modules that import this one
    root, slug = "../../", "tools/paver-calculator"
    nxt = [next(g for g in GUIDES if g["slug"] == "guides/" + s) for s in CALC_NEXT]
    graph = [org_schema(), crumbs([("Home", ""), ("Paver block calculator", slug + "/")]),
             {"@type": "WebApplication", "name": "Paver block quantity calculator", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "isAccessibleForFree": True}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Paver block calculator</span></nav>
  <div class="label">Tool</div>
  <h1 class="h1">Paver block calculator</h1>
  <p class="answer">Enter the length and width of your floor to see how many blocks it needs, with 5% extra for cutting and breakage.</p>
  <div class="calc">
    <form class="form" id="calc" data-wa="{CONTACT["wa"]}">
      <label>Block type<select name="b">{calc_options()}</select></label>
      <div class="two"><label>Length<input name="l" type="number" min="0" step="any" inputmode="decimal" value="20"></label>
      <label>Width<input name="w" type="number" min="0" step="any" inputmode="decimal" value="10"></label></div>
      <label>Unit<select name="u"><option value="ft">Feet</option><option value="m">Metres</option></select></label>
    </form>
    <div class="calc-side">
      <div class="calc-out" aria-live="polite"><div><b id="c-blocks">–</b><span>blocks (approx.)</span></div><div><b id="c-sqft">–</b><span>sq ft</span></div><div><b id="c-sqm">–</b><span>sq m</span></div></div>
      <p class="err" id="c-note" role="status"></p>
      <a class="btn btn-wa" id="c-wa" href="#" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Send this count on WhatsApp</a>
      <p>We confirm the exact count and the delivery with your quote. Kerb stones are counted by running length, so add the length of the open edges to your message.</p>
    </div>
  </div>
  <h2 class="h2 gap">How many blocks in a square foot?</h2>
  {calc_table(root)}
  <p class="note">Counts vary slightly with the mould and the pattern. One Combo 5 set covers about 2 sq ft. For the other ranges, ask us.</p>
  <div class="next"><h2 class="h2">Read next</h2><a class="link" href="{root}guides/">All guides</a></div>
  {grid([guide_card(g, root) for g in nxt], note=False)}
</div></section></main>
''' + calc_script()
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
                schema=ld(graph), extra='<link rel="preload" as="image" media="(max-width: 760px)" href="assets/img/real/hero-tall.webp" fetchpriority="high">\n'
                      '<link rel="preload" as="image" media="(min-width: 760.02px)" href="assets/img/real/hero-wide.webp" imagesrcset="assets/img/real/hero-wide-1200.webp 1200w, assets/img/real/hero-wide.webp 1920w" imagesizes="100vw" fetchpriority="high">\n')
    write("index.html", page + header("") + body + footer(""))

def size_cell(p): return "—" if p["size"] == "On request" else e(p["size"].replace(" mm", "").replace("Set of 5 blocks", "5 sizes"))   # the unit is in the table's heading
def thick_cell(p): return " / ".join(map(str, p["thick"])) or "—"
def build_products_index():
    root = "../"
    cards = "".join(card(p, root, i, interactive=False) for i, p in enumerate(PRODUCTS)) + ask_tile(root, tag="article")
    rows = "".join(f'<tr><th scope="row"><a class="link" href="{p["slug"]}/">{e(p["name"])}</a></th><td class="nb">{size_cell(p)}</td><td class="nb">{thick_cell(p)}</td><td>{e(p["load"])}</td></tr>' for p in PRODUCTS)
    graph = [org_schema(), crumbs([("Home", ""), ("Products", "products/")]),
             {"@type": "CollectionPage", "name": "Paver blocks, tiles and kerb stones", "url": SITE_URL + "products/", "about": {"@id": ORG_ID}}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Products</span></nav>
  <div class="label">Catalogue</div>
  <h1 class="h1">Paver blocks, tiles &amp; kerb stones</h1>
  <p class="answer">Fourteen ranges for Bhopal and nearby districts: interlocking blocks in 60, 80 and 100 mm for homes, roads and yards, decorative finishes for paths and terraces, paver tiles, and kerb stones for every edge.</p>
  <h2 class="sr-only">All {len(PRODUCTS)} ranges</h2>
  {products_row(cards, top=36)}
  <h2 class="h2 gap">Size and thickness at a glance</h2>
  <div class="tbl"><table class="spec"><thead><tr><th scope="col">Product</th><th scope="col">Size (mm)</th><th scope="col">Thickness (mm)</th><th scope="col">Load</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="note">Typical values. Where you see a dash, we confirm the size or thickness with your order. {SUPPLY_NOTE}</p>
  <h2 class="h2 gap">Interlocking tiles or paver blocks?</h2>
  <div class="cols">
  <p>Many buyers ask for "interlocking tiles". In the trade these are interlocking paver blocks: solid concrete blocks laid dry on a bed of sand, held in place by their shape, by the sand packed into the joints and by kerbs at the edges. Our interlocking shapes are the <a class="link" href="zig-zag-paver-blocks/">zig-zag (uni) block</a>, the <a class="link" href="i-shape-paver-blocks/">I-shape (Behaton) block</a>, the <a class="link" href="cosmic-paver-blocks/">cosmic block</a> and the <a class="link" href="diamond-paver-blocks/">diamond block</a>; rectangular and square blocks lock through their laying pattern.</p>
  <p>They are not the same as <a class="link" href="paver-tiles/">paver tiles</a>, which are thin flat tiles, 25 or 30 mm thick, laid on mortar over an existing slab. Interlocking blocks come in 60, 80 and 100 mm, let rainwater drain through the joints, take vehicles when the right thickness is used, and can be lifted and re-laid if a pipe or cable needs work. If you are paving open ground for cars, you want interlocking blocks; if you are finishing a terrace or a footpath on a slab, paver tiles may suit.</p>
  </div>
  <p class="after">Read more: <a class="link" href="../guides/interlocking-tiles-vs-paver-blocks/">interlocking tiles vs paver blocks</a>, or <a class="link" href="../guides/uni-paver-vs-behaton-vs-rectangular/">which shape interlocks best for each load</a>.</p>
</div></section>
{closing(root, "Not sure which block?", "Tell us what the floor is for, the area and where the site is. We suggest a block and send a quote.", WA_HELLO)}
</main>
'''
    write("products/index.html", head(root, "products/", "Paver Block Types & Sizes | Interlocking Tiles — Satyam Pavers",
          "All 14 Satyam Pavers ranges: zig-zag, I-shape, rectangular, square, diamond, cosmic, hexagon, slate, anti-skid, cobble, tiles and kerb stones. Sizes and uses.", schema=ld(graph)) + header(root) + main + footer(root))

def rich(text, root):
    """Escape copy from products.DETAILS, then turn [[id]] into a product link and [[g:slug|text]] into a site link."""
    t = e(text)
    t = re.sub(r"\[\[g:([\w/-]+)\|([^\]]+)\]\]", lambda m: f'<a class="link" href="{root}{m.group(1)}/">{m.group(2)}</a>', t)
    return LINK.sub(lambda m: f'<a class="link" href="{root}products/{P(m[1])["slug"]}/">{e(link_text(m))}</a>', t)

def product_sections(p, root):
    secs = KERB_SECTIONS if p["id"] == "curved" else DETAILS.get(p["id"], {}).get("sections", [])
    return notes([(e(h), rich(t, root)) for h, t in secs])

def product_faq(p):
    out, many = [], NOUNS[p["id"]][1]
    if p["thick"]:
        out.append((f'What thickness of {many} should I use?', thickness_answer(p)))
    elif p["id"] == "curved":
        out.append(("Which kerb stones do I need?", "Straight kerbs for straight edges, curved kerbs for bends, roundabouts and tree rings, a drop where vehicles or wheelchairs cross, and a channel where rainwater must run along the kerb to a drain. We supply straight and curved kerbs; send your layout and we confirm profiles and sizes for each edge."))
        out.append(("Are you a kerb stone manufacturer in Bhopal?", f"Our factory is in Mandideep, about 25 km from Bhopal, and our sales office is in MP Nagar. {SUPPLY_NOTE} Straight and curved kerbs can go on the same truck as the paver blocks, and the date is confirmed with your order."))
        out.append(("Do I need kerbs for a home driveway?", "Yes, along every open edge that is not already held by a wall or slab. Without a kerb the edge blocks spread under car wheels and the joints open."))
    else:
        out.append((f'What size and thickness are {p["full"]}?', f'We confirm the size and thickness of {p["full"]} with your order. Tell us where they will be laid and what will cross them, and confirm with us before you plan the sub-base, because the base depth depends on the block and the load.'))
    if p.get("per") or p.get("perSet"):
        cov = f'about {p["per"]:g} {unit_of(p, p["per"])} per square foot' if p.get("per") else f'one set per {p["perSet"]} square feet'
        out.append((f'How many {many} do I need?', f'Plan on {cov}, plus about 5% for cutting at the edges. For 1,000 sq ft that is roughly ' + (f'{round(1000*1.05*p["per"]):,} {unit_of(p)}.' if p.get("per") else f'{round(1000*1.05/p["perSet"]):,} sets.')))
    out.append((f'Which colours are available?', 'The colours listed for this range are ' + ", ".join(COLOURS[c].lower() for c in colours_of(p)) + '. Ask us which are in stock, and about other colours for larger orders.'))
    out.append((f'Do you deliver {many} to my site?', 'We take orders across Bhopal and for Obedullaganj, Raisen, Sehore, Vidisha, Narmadapuram and Indore. Send your site location; the delivery date is confirmed with your order.'))
    return out

def build_product(p, idx):
    root = "../../"
    # each picture: file, alt text, kind, short caption that says plainly what the picture is
    gallery = [(root + f'assets/img/{x["f"]}.webp', x["cap"], x["kind"], x.get("label") or (f'Stock photo · {x["cap"]}' if x["kind"] == "stock" else "Computer-generated illustration, not a site photo")) for x in images_of(p)]
    if not p.get("noRender"):
        gallery += [(root + f'assets/img/laid/{p["id"]}-{c}.webp', f'{p["name"]} pattern preview in {COLOURS[c].lower()} (computer-generated)', False, f'{COLOURS[c]} · computer-generated preview') for c in laid_colours(p)]
    if not gallery: gallery = [(root + "assets/img/stock/placeholder.webp", p["full"], False, p["full"])]
    main_img = gallery[0]
    # never more than one "On request" row: an unknown size and thickness share one row
    dims = ([("Size and thickness", "On request: confirm with us for your order")] if p["size"] == "On request" and not p["thick"]
            else [("Size", p["size"]), ("Thickness", thick_text(p))])
    cover = cover_text(p)
    if cover == "Ask us": cover = "Worked out from your area when you enquire"
    spec = dims + [("Coverage", cover),
            ("Load", p["load"]), ("Laying patterns", ", ".join(PATTERN_NAMES[k] for k in p["patterns"]) or ("Straight runs and curves" if p["id"] == "curved" else p.get("lay", "Ask us"))),
            ("Colours", ", ".join(COLOURS[c] for c in colours_of(p))), ("Supplied from", "Our Mandideep factory or a partner manufacturer")]
    spec_rows = "".join(f'<tr><th scope="row">{k}</th><td>{e(v)}</td></tr>' for k, v in spec)
    best = "".join(f"<li>{e(b)}</li>" for b in p["best"])
    faqs = product_faq(p)
    related = [P(i) for i in DETAILS.get(p["id"], {}).get("related", [])] or [q for q in PRODUCTS if q["id"] != p["id"] and set(q["uses"]) & set(p["uses"])][:3]
    rel = "".join(card(q, root, 9, interactive=False) for q in related)
    sections = product_sections(p, root)
    studio = f'<a class="link" href="{root}#studio">Try it in the pattern studio</a>' if p["patterns"] else ""
    wa = e(wa_link(f'Hello Satyam Pavers, I would like to enquire about {p["full"]}.'))
    url = f'products/{p["slug"]}/'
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
  <div class="prod title-first">
    {viewer(gallery, root, p["full"], COLOURS)}
    <div class="prod-info">
      <div class="label">{e(p["alt"])}</div>
      <h1 class="h1">{e(p["full"]).replace("3D-Cube", '<span class="nb">3D-Cube</span>')}</h1>
      <p class="answer">{e(p["answer"])}</p>
      <div class="row2"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Send enquiry</a><a class="btn btn-line" href="spec/">Spec sheet to print</a>{studio}</div>
    </div>
  </div>
  <div class="prod-cols">
    <div><h2 class="h2">Specifications</h2><div class="tbl"><table class="spec"><tbody>{spec_rows}</tbody></table></div>
      <p class="note">Typical values. Confirm the exact size, grade and stock for your order.</p>
      {read_first(p, root)}</div>
    <div><h2 class="h2">Where it works best</h2><ul class="asklist">{best}</ul>
      {used_for(uses_for(p["id"]), root)}
      <div style="margin-top:32px">{ask_card(p["full"])}</div></div>
  </div>
  {sections}
  <div class="faq" style="margin-top:72px"><div><div class="label">FAQ</div><h2 class="h2">{e(p["name"])} questions</h2></div><div>{faq_html(faqs)}</div></div>
  <div class="next"><h2 class="h2">Related products</h2><a class="link" href="{root}products/">All {len(PRODUCTS)} ranges</a></div>
  {products_row(rel)}
</div></section>
{closing(root, f'Need {NOUNS[p["id"]][1]} for your site?', "Tell us your area, thickness and colour, and we will send you a quote.", f'Hello Satyam Pavers, I would like to enquire about {p["full"]}.')}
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
    places = "".join(f'<div class="loc-card"><div class="label">{e(l["role"])}</div><h2 class="h2">{e(l["name"])}</h2><address class="addr">{e(addr_line(l))}</address><div class="row2"><a class="link" href="{maps_link(l)}" target="_blank" rel="noopener">{map_words(l)}</a><a class="link" href="../{l["slug"]}/">About this location</a></div>{map_note(l)}{maps_frame(l, "Map: " + l["name"])}</div>' for l in LOCATIONS)
    graph = [org_schema()] + [loc_schema(l) for l in LOCATIONS] + [crumbs([("Home", ""), ("Contact", "contact/")]), {"@type": "ContactPage", "url": SITE_URL + "contact/", "name": "Contact Satyam Pavers"}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Contact</span></nav>
  <div class="prod-cols first">
    <div><div class="label">Contact</div><h1 class="h1">Send an enquiry</h1>
      <p class="answer">Tell us what you are paving, how big it is and where. Our sales team replies on WhatsApp.</p>
      <h2 class="h3">What helps us quote</h2>
      <ol class="steps">
        <li><div><b>The job</b><p>Driveway, car park, colony road, factory yard or garden, and what will drive on it.</p></div></li>
        <li><div><b>The size</b><p>Area in square feet, or length and width. Our <a class="link" href="../tools/paver-calculator/">calculator</a> counts the blocks.</p></div></li>
        <li><div><b>The place</b><p>Colony or road and the town, so we can plan the truck.</p></div></li>
        <li><div><b>A photo, if you have one</b><p>A picture of the ground helps us suggest the base and the block. You can attach it in WhatsApp.</p></div></li>
      </ol>
      <p style="margin-top:20px">Enquiries are on WhatsApp only: <b class="nb">{wa_number("num")}</b> <button type="button" class="copy-btn" data-copy>Copy number</button></p>
      <p class="note">Please send a message instead of calling.</p></div>
    <div>{enquiry_form(root)}</div>
  </div>
  <div class="locs">{places}</div>
</div></section></main>
'''
    write("contact/index.html", head(root, "contact/", "Contact Satyam Pavers | Paver Block Enquiry, Bhopal & Mandideep",
          "Send an enquiry for paver blocks and kerb stones. Sales office: Kanha Building, Zone-II, MP Nagar, Bhopal. Factory: Mandideep.", schema=ld(graph)) + header(root) + main + footer(root))

def build_404():
    root = urlparse(SITE_URL).path or "/"
    tiles = [_tile(f"{root}products/", "All 14 ranges", "Paver blocks, tiles and kerb stones, with sizes and colours.", "onsite/zigzag", root, False, level=2),
             _tile(f"{root}uses/", "Paver blocks by use", "Driveways, car parks, colony roads, yards and more.", "onsite/society-road", root, False, level=2),
             _tile(f"{root}guides/", "Guides", "Thickness, laying, counting and care in plain words.", "build/step-5", root, False, level=2)]
    main = f'''<main id="main"><section><div class="wrap"><div class="label">Error 404</div><h1 class="h1">We could not find that page</h1>
  <p class="answer">It may have moved, or the address may have a typing mistake. Start from one of these, or <a class="link" href="{root}contact/">send us an enquiry</a>.</p>
  <p lang="hi" style="margin-top:10px">यह पेज नहीं मिला। <a class="link" href="{root}hi/">हिंदी में शुरू कीजिए</a>।</p>
  {grid(tiles)}
</div></section></main>
'''
    page = head(root, "404.html", "Page not found — Satyam Pavers", "This page could not be found.").replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    write("404.html", page + header(root) + main + footer(root))

