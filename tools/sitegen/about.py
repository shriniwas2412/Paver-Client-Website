"""About page (/about/): who Satyam Pavers is, the legal entity, both addresses, what is supplied and from where,
how paver blocks are made in general, what they are used for (no client names) and how to visit.

Only facts already in config.py, products.py and the existing site copy are used. Founding year, GSTIN,
hours, email, capacity and team render only when filled in config.py (docs/seo-growth-plan.md Part C)."""
from . import config
from .config import addr_line, BRAND, EMAIL, GSTIN, HOURS, LEGAL, LOCATIONS, SITE_URL, SUPPLY_NOTE, YEARS
from .util import e, maps_link, WA_HELLO, wa_number, write, map_words
from .products import PRODUCTS
from .schema import crumbs, ld, loc_schema, ORG_ID, org_schema
from .shell import closing, factory_photos, footer, head, header
from .cards import notes, top_photo

URL = "about/"
TITLE = "About Satyam Pavers | Paver Blocks, Bhopal & Mandideep"
DESC = ("Satyam Pavers is the paving brand of Suveesha Engineers & Industries Pvt. Ltd., with a factory in Mandideep "
        "and a sales office in MP Nagar, Bhopal.")

# What pavers are used for, by type of site (same list as the home page). These are uses, not customers:
# no clients are confirmed for publication (C9).
SECTORS = [
    ("Malls and commercial complexes", "forecourts, walkways and parking that take heavy footfall"),
    ("Schools and colleges", "campus roads, assembly grounds and anti-skid paths"),
    ("Stadiums and sports complexes", "spectator plazas, approach roads and parking for big crowds"),
    ("Hospitals and institutions", "anti-skid ramps, entrances and ambulance driveways"),
    ("Government and city roads", "footpaths, medians and kerbs"),
    ("Factories and warehouses", "100 mm yards for trucks, forklifts and loading bays"),
    ("Housing societies and colonies", "internal roads, footpaths and kerbs"),
    ("Petrol pumps and parking", "zig-zag paving, which resists braking and turning wheels"),
    ("Homes, farmhouses and temples", "driveways, porches, gardens and courtyards"),
]

# How concrete paver blocks are made in general. Not a promise about any one batch: test reports are "ask us" (C10).
STEPS = [
    ("Batch", "Cement, stone dust, grit and pigment are weighed and mixed."),
    ("Press", "Vibration or pressure packs the mix tight into the mould."),
    ("Cure", "Blocks are kept moist for days while the concrete gains strength."),
    ("Check", "IS 15658 sets the tests for size, strength and water absorption."),
    ("Dispatch", "Cured blocks are counted, stacked and loaded on a truck."),
]

def _facts():
    """Company facts that render only when the owner has confirmed them in config.py."""
    rows = [("Brand", BRAND), ("Legal entity", LEGAL)]
    if YEARS: rows.append(("Making paver blocks since", str(YEARS)))
    if GSTIN: rows.append(("GSTIN", GSTIN))
    for label, value in (getattr(config, "CAPACITY", None) or {}).items():   # e.g. {"Production per day": "..."} (C15)
        rows.append((label, value))
    rows.append(("WhatsApp", wa_number()))
    if EMAIL: rows.append(("Email", f'<a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>'))
    body = "".join(f'<tr><th scope="row">{e(k)}</th><td>{v if k in ("WhatsApp", "Email") else e(v)}</td></tr>' for k, v in rows)
    return f'<table class="spec">{body}</table>'

def _team():
    team = getattr(config, "TEAM", None) or []   # e.g. [dict(name="...", role="...")], only with the person's consent
    if not team: return ""
    items = "".join(f'<li><b>{e(t["name"])}</b>, {e(t["role"])}</li>' for t in team)
    return f'<h2 class="h2 gap">Our team</h2><ul class="asklist">{items}</ul>'

def _hours(l):
    h = HOURS.get(l["id"])
    if not h: return ""
    return "<br>Hours: " + "; ".join(f'{days[0][:3]}–{days[-1][:3]} {o}–{c}' if len(days) > 1 else f'{days[0][:3]} {o}–{c}' for days, o, c in h)

def build_about():
    root = "../"
    office, factory = (next(l for l in LOCATIONS if l["id"] == i) for i in ("office", "factory"))
    prods = "".join(f'<li><a class="link" href="{root}products/{p["slug"]}/">{e(p["full"])}</a></li>' for p in PRODUCTS)
    sectors = "".join(f'<li><b>{e(n)}</b>: {e(t)}</li>' for n, t in SECTORS)
    steps = "".join(f'<li><b>{e(n)}</b><p>{e(t)}</p></li>' for n, t in STEPS)
    places = "".join(
        f'<div class="place"><div><h3>{e(l["role"])}</h3><p><b>{e(l["name"])}</b><br>{e(addr_line(l))}{_hours(l)}</p></div>'
        f'<div class="row2"><a class="link" href="{root}{l["slug"]}/">{e(l["role"])} page</a>'
        f'<a class="link" href="{maps_link(l)}" target="_blank" rel="noopener">{map_words(l)}</a></div></div>' for l in (office, factory))
    since = f" The business has been making paver blocks since {YEARS}." if YEARS else ""

    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>About</span></nav>
  <div class="prod title-first">
    {top_photo("real/floor-gloss", root, "Red cosmic blocks laid out to dry in our factory shed")}
    <div class="prod-info">
      <div class="label">About us</div>
      <h1 class="h1">About Satyam Pavers</h1>
      <p class="answer">Satyam Pavers is our brand for concrete paver blocks, interlocking tiles, paver tiles and kerb stones. The company behind it is {e(LEGAL)}, with a factory in Mandideep, about 25 km from Bhopal, and a sales office in MP Nagar, Bhopal.{since}</p>
      <div class="row2"><a class="btn btn-primary" href="{root}contact/">Send enquiry</a><a class="link" href="{root}products/">See all {len(PRODUCTS)} ranges</a></div>
    </div>
  </div>

  <div class="prod-cols">
    <div class="stack"><h2 class="h2">Who we are</h2>
      <p>The Mandideep factory runs under the company name. The sales office in Bhopal helps you choose blocks, colours and quantities, and arranges the delivery. {SUPPLY_NOTE}</p>
      <p>We work in English and Hindi. Homeowners, builders, contractors, architects and site engineers all send enquiries the same way: tell us what you are paving, the area in square feet and where the site is, and our sales team comes back with a suitable block, thickness and quantity.</p></div>
    <div><h2 class="h2">At a glance</h2><div class="tbl">{_facts()}</div></div>
  </div>

  <h2 class="h2 gap">How paver blocks are made</h2>
  <p class="lead">Concrete paver blocks go through five steps. When you compare suppliers, curing time and test reports are the two things most worth asking about. Ask us which test reports are available for the grade you need.</p>
  <ol class="five">{steps}</ol>

  <h2 class="h2 gap">From our Mandideep factory</h2>
  <p class="lead">Our own photos from the factory and yard. Each photo is marked with the year it was taken, so what you see on a visit today may differ.</p>
  {factory_photos(root, ("mixer-press", "floor-red", "stacks-shed", "yard-red"), cls=" quad")}

  <h2 class="h2 gap">What we supply</h2>
  <p class="lead">Interlocking pavers such as the zig-zag (uni) and I-shape (Behaton) blocks come in 60, 80 and 100 mm, for loads from home driveways to truck yards. Decorative ranges are for walkways, plazas, gardens and landscaping. Kerb stones finish the edge of roads, driveways and garden beds and keep the paving in place.</p>
  <ul class="asklist two-up">{prods}</ul>
  <p class="note">Sizes and block counts are typical values, and colours of real blocks vary slightly in shade. Prices are given on enquiry, because they depend on the block, thickness, colour, quantity and delivery distance.</p>

  <h2 class="h2 gap">What pavers are used for</h2>
  <p class="lead">Paver blocks suit floors that carry people and vehicles, from one home driveway to a large site. These are typical uses. Each has <a class="link" href="{root}uses/">its own page</a> with the right thickness and stone base.</p>
  <ul class="asklist two-up">{sectors}</ul>

  {notes([("Large sites", "Send the full quantity and your site dates. We tell you what we can supply, in what phases and from when. Order the blocks for one floor together, because shades vary a little between batches."),
          ("Where we deliver", f'Blocks go to your site by truck. We take orders across Bhopal and for Obedullaganj, Raisen, Sehore, Vidisha, Narmadapuram and Indore. Dispatch dates are confirmed with each order. See the <a class="link" href="{root}paver-blocks-bhopal/">Bhopal page</a> for how trucks reach each part of the city.')])}

  <h2 class="h2 gap">Visit us</h2>
  <p class="lead">Come to the MP Nagar sales office to talk through blocks, colours and finishes, get a block count for your area and plan a delivery. You can also ask to visit the factory in Mandideep, on NH-46 past Misrod. Send an enquiry on WhatsApp before you visit, so we can fix a time and tell you which blocks we can show you.</p>
  <div class="places">{places}</div>
  {_team()}
</div></section>
{closing(root, "Planning a floor?", "Tell us what you are paving, the area and where the site is. We reply on WhatsApp with a block and a quote.", WA_HELLO)}
</main>
'''
    graph = [org_schema()] + [loc_schema(l) for l in LOCATIONS] + [crumbs([("Home", ""), ("About", URL)]),
             {"@type": "AboutPage", "@id": SITE_URL + URL + "#webpage", "url": SITE_URL + URL, "name": "About Satyam Pavers",
              "description": DESC, "inLanguage": "en-IN", "about": {"@id": ORG_ID}, "mainEntity": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}}]
    write(URL + "index.html", head(root, URL, TITLE, DESC, schema=ld(graph)) + header(root) + main + footer(root))
