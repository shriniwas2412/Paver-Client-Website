"""Location pages (sales office and factory): LOC_COPY, the Bhopal area guide and FAQ, and build_location."""
from .config import addr_line, LOCATIONS, SUPPLY_NOTE
from .util import e, maps_frame, maps_link, wa_number, write, map_words, map_note
from .products import P
from .schema import crumbs, faq_schema, ld, loc_schema, org_schema
from .shell import ask_card, card, products_row, enquiry_form, factory_photos, footer, head, header, place_html, reviews_html
from .cards import faq_block, notes, pills
from .uses import USES

# The office scene image is an AI-made illustration (docs/image-credits.md), so its caption says so. The factory page shows our own photos.
LOC_COPY = {
  "office": dict(
    title="Paver Blocks in Bhopal | Sales Office, MP Nagar — Satyam Pavers",
    desc="Buy paver blocks, interlocking tiles and kerb stones in Bhopal. Visit our sales office at Kanha Building, Zone-II, MP Nagar, or send an enquiry.",
    h1="Paver blocks in Bhopal", img="onsite/society-road", img_alt="Illustration of a society road paved with grey zig-zag pavers and red bands",
    img_cap="Computer-generated illustration showing how zig-zag blocks look on a society road. It is not a photograph of a Satyam Pavers site.",
    answer="Satyam Pavers' Bhopal sales office is in Kanha Building, Plot No. 190, Zone-II, MP Nagar, near Hotel Kanha and Sargam Cinema. Homeowners, builders and architects can come here to choose blocks, work out quantities and arrange delivery to a site in Bhopal. Our factory is in Mandideep, about 25 km away.",
    body=[("What you can do at the MP Nagar office", "Talk through blocks, colours and finishes, get a block count for your area, and plan a delivery date for your site. Message us on WhatsApp before you come and ask which samples we can show you."),
          ("Common choices in Bhopal", "Zig-zag (uni) pavers for driveways, parking and petrol pumps, I-shape (Behaton) pavers for society roads and footpaths, grey and red rectangular blocks for porches, and kerb stones to finish society roads.")]),
  "factory": dict(
    title="Paver Block Manufacturer in Mandideep | Factory — Satyam Pavers",
    desc="The Satyam Pavers factory, run by Suveesha Engineers & Industries, is in Mandideep industrial area near Bhopal. Address, directions and how to arrange a visit.",
    h1="Paver block factory in Mandideep", img="real/stacks-yellow",
    photos=("mixer-press", "floor-gloss", "stacks-yellow", "stacks-long", "yard-grey", "kerbs-stack"),
    answer="The Satyam Pavers factory is in Mandideep industrial area, about 25 km from Bhopal, and is run by Suveesha Engineers & Industries. " + SUPPLY_NOTE,
    body=[("How paver blocks are made", "Cement, stone dust, grit and pigment are weighed and mixed, then vibration or pressure packs the mix tight into the mould. The blocks are kept moist for days while the concrete gains strength. IS 15658 sets the tests for size, strength and water absorption; ask us which test reports are available for the grade you need."),
          ("Delivery from Mandideep", "Obedullaganj is about 12 km away, Bhopal 25 km, Raisen 50 km, Narmadapuram 55 km, Sehore 65 km, Vidisha 85 km and Indore 215 km. Dispatch dates are confirmed with each order."),
          ("For builders and contractors", "Send your full quantity and site dates. We tell you what we can supply, in what phases and from when, with kerbs and edging in the same plan.")]),
}

# ---------- Bhopal, part by part: (area, where it is and how trucks get there, the jobs common there) ----------
# Routes describe the usual way in from Mandideep on NH-46. No delivery times: those are confirmed per order.
BHOPAL_AREAS = [
  ("Misrod", "Misrod is where NH-46 from Mandideep enters Bhopal, so it is the nearest part of the city to our factory and the shortest run for a truck.",
   "New colonies, plotted developments and godowns near the highway. Because the run is short, a small top-up load is easiest to arrange here. Ask us for a date."),
  ("Narmadapuram Road", "Trucks come straight up NH-46 past Misrod, with no need to enter the crowded centre of the city.",
   "Showroom and hospital forecourts, petrol pumps, township roads and the colonies behind the highway. Forecourts where trucks and cars turn need 80 mm or 100 mm zig-zag or I-shape blocks; township roads usually take 80 mm with kerb stones on both sides."),
  ("Katara Hills", "Reached from Narmadapuram Road through Bagmugalia, a short run off the highway.",
   "Independent houses and duplex colonies: driveways, porches, parking and garden paths, mostly 60 mm or 80 mm. Many plots here slope, so a kerb along the low side stops blocks creeping downhill."),
  ("Kolar Road", "From NH-46 trucks cross the south of the city through Bawadia Kalan and Shahpura to reach Kolar Road.",
   "One of the busiest house-building belts in the city: independent houses, gated colonies and row houses. Typical jobs are home driveways and porches in 60 mm or 80 mm blocks, and colony roads in 80 mm I-shape or zig-zag with kerbs. Many plots sit on filled black cotton soil, so the base needs extra care."),
  ("Arera Colony", "Arera Colony is next to MP Nagar, so it is easy to visit our office first and then plan the delivery.",
   "Older bungalows being redone: worn concrete driveways replaced with pavers, porches, garden paths and car sheds. Rectangular, square and cobble blocks and paver tiles suit these homes. Some lanes are narrow, so tell us how wide the gate and lane are."),
  ("Govindpura and BHEL", "Govindpura industrial area and the BHEL township, including Piplani, are on the eastern side of the city.",
   "Workshop and factory yards, loading areas and godown floors, where forklifts and trucks call for 100 mm blocks of a high grade on a deep stone base. In the residential parts, houses and housing-society roads use 60 mm and 80 mm blocks."),
  ("Awadhpuri", "Awadhpuri is beside BHEL on the eastern side of the city, reached round the east rather than through the centre.",
   "A large area of independent houses and newer colonies: home driveways, porches, parking strips and colony roads with kerb stones. Zig-zag and I-shape blocks in grey and red are the common choice."),
  ("Ayodhya Bypass", "The bypass runs along the north-east of the city towards Karond. Trucks come round the eastern side of Bhopal rather than through the old city.",
   "New colonies, row-house projects and plotted developments: internal colony roads, parking and footpaths. Paving here often goes in phases, as each block of houses is finished."),
  ("Bairagarh", "Bairagarh (Sant Hirdaram Nagar) is on the far west side, near the Upper Lake and the airport road. It is our longest run inside the city: across the centre, or by the Bhopal bypass, which runs from 11 Mil round the east and north of the city to the Indore road.",
   "Shop fronts, market lanes, home courtyards and parking. Anti-skid and rectangular blocks suit shop fronts that get wet; 80 mm zig-zag suits parking."),
  ("Old city", "The old city around Chowk, Peer Gate, Itwara and Budhwara has narrow lanes, and heavy trucks are restricted on some city roads at some hours.",
   "Courtyards, shop fronts, lane repairs and the grounds of older buildings. Deliveries here are planned around lane width and road timings, sometimes unloading at the nearest wide road. Ask us how we can get blocks to your lane."),
]

def bhopal_areas(root):
    return ('<h2 class="h2 gap">Delivery across Bhopal, area by area</h2>'
      '<p class="lead">Blocks come by truck from Mandideep, about 25 km south-east of the city on NH-46. The date is confirmed with your order, because it depends on the quantity, the block, the colour and what is in stock. Heavy vehicles have set entry hours on many city roads, so some deliveries are planned around those timings. If your area is not listed, send your location with the enquiry and we will confirm.</p>'
      + notes([(e(n), [f"<b>Getting there:</b> {e(route)}", f"<b>Typical jobs:</b> {e(jobs)}"]) for n, route, jobs in BHOPAL_AREAS], level=3))

def bhopal_extra(root):
    g = lambda slug, text: f'<a class="link" href="{root}guides/{slug}/">{text}</a>'
    pr = lambda slug, text: f'<a class="link" href="{root}products/{slug}/">{text}</a>'
    calc = f'<a class="link" href="{root}tools/paver-calculator/">paver block calculator</a>'
    return notes([
      ("Bhopal soil and the monsoon", [
        "Much of Bhopal sits on black cotton soil, a dark clay that swells when wet and shrinks and cracks when dry. The hills, such as Shyamla, Arera and Katara, have firmer, rockier ground in places, but the plains and the filled plots of newer colonies on Kolar Road, Narmadapuram Road and the Ayodhya Bypass are often clay. Paving laid straight on that clay sinks in patches after the first monsoon.",
        "Bhopal gets most of its rain between the second half of June and September, often in heavy bursts. Three things decide whether a paver floor survives it: dig out the soft top soil and build a compacted stone base on firm material, give the surface a fall towards a drain, and hold every edge with kerb stones set in concrete. Lay before or after the heaviest rain if you can. Our guide to " + g("paving-black-cotton-soil-monsoon", "paving on black cotton soil and through the monsoon") + " explains the layers, and the " + g("how-to-lay-paver-blocks", "laying guide") + " goes through the work step by step."]),
      ("Interlocking tiles in Bhopal", [
        "In Bhopal most people ask for “interlocking tiles” when they mean interlocking paver blocks: the " + pr("zig-zag-paver-blocks", "zig-zag (uni) block") + " and the " + pr("i-shape-paver-blocks", "I-shape (Behaton) block") + ". They are thick concrete blocks laid on sand and locked together by their shape, so a car or truck load spreads across many blocks. They are the right choice for driveways, parking, colony roads, petrol pumps and yards.",
        "True " + pr("paver-tiles", "paver tiles") + " are different: thin, flat tiles laid on mortar for terraces, footpaths, parking sheds and building surrounds, mainly for foot traffic. If you are not sure which you need, tell us what will drive or walk on the floor, or read " + g("interlocking-tiles-vs-paver-blocks", "interlocking tiles vs paver blocks") + " and " + g("paver-blocks-vs-tiles-vs-concrete-driveway", "pavers vs tiles vs concrete") + "."]),
      ("Kerb stones in Bhopal", [
        "Every paver floor needs a firm edge, or the blocks slowly spread apart, and this matters even more on clay soil that moves with the seasons. We supply " + pr("kerb-stones", "concrete kerb stones") + " in straight and curved profiles for colony and society roads, driveway and parking edges, medians, roundabouts, tree rings and garden beds. Set them on a concrete bed with a haunch behind before the blocks go down. Our " + g("kerb-stone-types", "guide to kerb stone types") + " shows which profile goes where.",
        "Looking for a kerb stone manufacturer in Bhopal? Our factory is in Mandideep, about 25 km from the city, and kerbs can go by truck to your site with the paver blocks. Kerbs are supplied by the running foot: measure each straight run and each curve, and send the list with your enquiry."]),
      ("Roadsides and footpaths", "Paver blocks suit roadsides and footpaths for reasons that apply to any street. The sand-filled joints let rainwater drain through, and the blocks can be lifted and re-laid when a pipe or cable under the surface needs work, so there is no broken patch to cut out and re-cast. Footpaths and light pedestrian strips are usually 60 mm blocks, parking bays and roads that take daily cars 80 mm, and heavier roads 100 mm, with " + pr("kerb-stones", "kerb stones") + " set in concrete along both edges. Society and colony committees repaving an internal road face the same choices; our " + g("paver-blocks-vs-cc-road", "paver blocks vs CC road guide") + " and the page on " + f'<a class="link" href="{root}uses/footpath-public-works-paver-blocks/">paver blocks for footpaths and public works</a>' + " go through them."),
      ("Working out how much you need", "Measure the length and width of each part of the floor and use our " + calc + " to get a block count with wastage. Then send the figure with your enquiry, or bring your site plan to the MP Nagar office and we will work it out with you. Prices are given on enquiry, because they depend on the block, thickness, colour, quantity and delivery distance; " + g("paver-block-price-bhopal", "how paver block prices work in Bhopal") + " explains what affects them."),
    ], flow=True)

BHOPAL_FAQ = [
  ("Do you deliver paver blocks across Bhopal?", "Yes. We take orders for Kolar Road, Narmadapuram Road, Misrod, Katara Hills, Arera Colony, Govindpura, BHEL, Awadhpuri, the Ayodhya Bypass, Bairagarh and the old city. Send your location with the enquiry, and we confirm the date and whether a truck can reach your lane."),
  ("How soon can you deliver in Bhopal?", "Ask us. The delivery date depends on the quantity, the block, the colour and what is in stock, and we confirm it with your order."),
  ("Where is your office in Bhopal?", "Our sales office is in Kanha Building, Plot No. 190, Zone-II, MP Nagar, Bhopal 462011, near Hotel Kanha and Sargam Cinema. Send an enquiry on WhatsApp before you visit."),
  ("Can I see samples before I order?", "Ask us before you visit. We will tell you which blocks and colours we can show you at the MP Nagar office. Builders can also ask to visit the factory in Mandideep."),
  ("Which thickness should I use for a house driveway in Bhopal?", "60 mm for paths and a driveway with light car use, 80 mm for daily cars and SUVs, and 100 mm where trucks, tankers or forklifts will run. On black cotton soil the stone base matters as much as the block."),
  ("Do paver blocks work on Bhopal's black cotton soil?", "Yes, if the soft top soil is removed, a compacted stone base is built on firm material, the surface falls towards a drain, and every edge is held with kerb stones. Laid straight on clay, any paving will sink after the monsoon."),
  ("Are interlocking tiles the same as paver blocks?", "In Bhopal the words are used for the same thing: interlocking paver blocks such as zig-zag (uni) and I-shape (Behaton). Thin paver tiles laid on mortar are a different product, meant mainly for foot traffic."),
  ("Do you supply kerb stones in Bhopal?", "Yes. We supply straight and curved concrete kerb stones for colony roads, driveways, parking edges, medians and garden beds, and they can go on the same truck as the paver blocks."),
]

def factory_extra(root):
    office = next(x for x in LOCATIONS if x["id"] == "office")
    return [
      ("Visit the factory", [
        "Builders, contractors, architects and anyone buying a large quantity can ask to visit. Seeing blocks in daylight is the best way to judge a colour. You can also check the finish and edges of the blocks in the yard, and talk through thickness, quantities and a delivery plan for your site.",
        "Please message us on WhatsApp at " + wa_number("link") + " before you come. We will fix a time and tell you which blocks you can see that day. This is a working yard with trucks and loaders moving, so wear closed shoes, stay with the person showing you round, and keep children close.",
        "If you only want to talk through colours and quantities, our sales office in MP Nagar, Bhopal, is closer for most people."]),
      ("Directions from Bhopal", [
        "Mandideep is about 25 km south-east of Bhopal on NH-46, the Bhopal–Narmadapuram road. From MP Nagar, head south to Narmadapuram Road and follow it out of the city past Misrod and 11 Mil. Continue on the highway to Mandideep and turn into the industrial area. Message us on WhatsApp before you set out and we send you the exact location of the factory.",
        "Coming from Kolar Road, cross to Narmadapuram Road through Shahpura and Bawadia Kalan. Coming from the Indore road side, the Bhopal bypass runs from Bhauri round the north and east of the city and joins NH-46 at 11 Mil, avoiding the centre. Coming from Awadhpuri, BHEL or the Ayodhya Bypass, cross to Narmadapuram Road and continue south. Mandideep also has a railway station on the Bhopal–Itarsi line, but most visitors drive.",
        "Our office is at " + e(addr_line(office)) + ", if you would like to meet there first."]),
      ("What to send with a factory order", "One complete message saves a lot of back and forth. Tell us the site location and the nearest landmark; the area to be paved, or the block count from the calculator; what will use the floor, such as people, cars, trucks or forklifts; the shape, thickness and colour you have in mind; the running length of kerb stones; and when the site will be ready for blocks. Mention any limits on access, such as a narrow gate, a lane that trucks cannot enter or fixed unloading hours. We reply with the blocks we suggest, a supply plan and a quote."),
      ("Collection and loading", "The truck is chosen for the quantity and for the access at your site. If you would rather collect with your own vehicle, ask us when you order and we will confirm where and when to load. For colony roads and larger projects, ask about sending blocks in phases, with kerb stones in the same plan. Use our " + f'<a class="link" href="{root}tools/paver-calculator/">paver block calculator</a>' + " to work out quantities before you message us."),
      ("Why Mandideep", "Mandideep is one of the main industrial areas near Bhopal, on the highway and rail line between Bhopal and Itarsi. Being here puts the factory close to Bhopal while trucks to Raisen, Narmadapuram, Sehore, Vidisha and beyond can leave on the highway without crossing the city. Read how the base under the blocks should be built in our " + f'<a class="link" href="{root}guides/paving-black-cotton-soil-monsoon/">guide to paving on black cotton soil</a>' + ", which applies across this part of Madhya Pradesh."),
    ]

def build_location(l):
    root = "../"
    c = LOC_COPY[l["id"]]
    office = l["id"] == "office"
    other = next(x for x in LOCATIONS if x is not l)
    body = [(e(h), e(t)) for h, t in c["body"]]
    graph = [org_schema(), loc_schema(l), crumbs([("Home", ""), (c["h1"], l["slug"] + "/")])]
    if office: graph.append(faq_schema(BHOPAL_FAQ))
    if office:
        texts = "".join(f'<h2 class="h2">{h}</h2><p>{t}</p>' for h, t in body)
        middle = f'''<div class="prod-cols mid">
    <div class="stack">{texts}</div>
    <figure class="layers"><img src="{root}assets/img/{c["img"]}.webp" alt="{e(c["img_alt"])}" loading="lazy" width="1200" height="900"><figcaption class="note">{e(c["img_cap"])}</figcaption></figure>
  </div>
  {bhopal_areas(root)}
  {bhopal_extra(root)}
  <h2 class="h2 gap">Pavers by use</h2>
  {pills([(f'{root}uses/{u["slug"]}/', u["short"]) for u in USES])}
  <div class="next"><h2 class="h2">Common choices in Bhopal</h2><a class="link" href="{root}products/">All 14 ranges</a></div>
  {products_row("".join(card(P(i), root, 9, interactive=False) for i in ["zigzag", "ishape", "curved"]))}
  {faq_block("Paving in Bhopal", BHOPAL_FAQ)}
  {reviews_html(root)}'''
    else:
        middle = f'''<h2 class="h2 gap">From our factory and yard</h2>
  <p class="lead">Our own photos from Mandideep. Each shows the year it was taken, so what you see on a visit today may differ.</p>
  {factory_photos(root, c["photos"])}
  {notes(body + factory_extra(root), flow=True)}'''
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>{e(c["h1"])}</span></nav>
  <div class="prod">
    <div class="prod-info" style="padding:0">
      <div class="label">{e(l["role"])}</div>
      <h1 class="h1">{e(c["h1"])}</h1>
      <p class="answer">{e(c["answer"])}</p>
      <address class="addr"><b>{e(l["name"])}</b><br>{e(addr_line(l))}<br>WhatsApp: {wa_number()}</address>
      <div class="row2"><a class="btn btn-primary" href="#enquiry">Send enquiry</a><a class="btn btn-line" href="{maps_link(l)}" target="_blank" rel="noopener">{map_words(l, exact=("Get directions", ""))}</a></div>{map_note(l)}
    </div>
    {maps_frame(l, "Map: " + l["name"])}
  </div>
  {middle}
  <div class="prod-cols" id="enquiry">
    <div>{enquiry_form(root, city=l["city"])}</div>
    <div><h2 class="h2">Our other location</h2><div class="places">{place_html(other, root)}</div>
      <div style="margin-top:28px">{ask_card(c["h1"][0].lower() + c["h1"][1:])}</div></div>
  </div>
</div></section></main>
'''
    write(l["slug"] + "/index.html", head(root, l["slug"] + "/", c["title"], c["desc"], img=f'assets/img/{c["img"]}.webp', schema=ld(graph)) + header(root) + main + footer(root))
