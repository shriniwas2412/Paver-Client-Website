"""Delivery-area town pages and the Madhya Pradesh hub: SERVICE_AREAS, build_area and build_mp_hub.

Every town carries its own route, site types, ground conditions, suitable ranges, order advice and
questions, so the pages are not near-duplicates (task A13). Facts that only the owner can confirm,
such as delivery days or the smallest load worth sending (item C8), are written as "ask us".
Add a town only after the owner confirms delivery there."""
from .config import SITE_URL, SUPPLY_NOTE
from .util import e, write
from .products import P, PRODUCTS
from .schema import crumbs, faq_schema, ld, ORG_ID, org_schema
from .shell import card, enquiry_form, faq_html, footer, head, header

HUB_SLUG = "paver-block-manufacturer-madhya-pradesh"

# ---------- delivery towns ----------
# km: approximate road distance from the Mandideep factory (same figures as the home page reach table).
# picks: (product id, why it suits this town). popular: product ids shown as cards.
SERVICE_AREAS = [
  dict(name="Obedullaganj", slug="paver-blocks-obedullaganj", km=12, district="Raisen",
       desc="Paver blocks, kerb stones and paver tiles for Obedullaganj, 12 km south of our Mandideep factory on NH-46. Ranges for homes, shops and unit yards.",
       label="Nearest town to the factory",
       answer="Obedullaganj is the closest town to our factory: about 12 km south of Mandideep on the Bhopal–Narmadapuram highway. We supply concrete paver blocks, interlocking tiles and kerb stones here, and a truck from the factory does not have to enter Bhopal at all.",
       route="Trucks leave the Mandideep industrial area, join NH-46 and head south towards Narmadapuram. Obedullaganj is the first town on that stretch, so the run is short and stays on the highway. Sites off the main road, in the lanes behind the market or on the village roads around the town, may need a smaller vehicle for the last part. Tell us the width of the lane and whether a truck can turn at the site.",
       sites="The town grows along the highway. Common jobs here are house courtyards and parking in front of new homes, shop fronts and forecourts facing NH-46, compounds of small workshops and warehouses that sit between Obedullaganj and Mandideep, school grounds, and farmhouse approach roads on the outskirts. Highway-facing plots take turning trucks and two-wheelers all day, so the edge of the paving against the road wears hardest.",
       soil="The ground changes within a short distance. Low fields hold black cotton soil that swells when wet and cracks when dry, while plots nearer the Vindhya hills often sit on harder gravelly murrum. Dig a small test pit before you decide the sub-base: black soil needs a deeper, well-compacted stone layer and good falls for water, murrum usually needs less.",
       picks=[("rectangular", "60 mm for house courtyards and front parking where only cars and scooters drive."),
              ("zigzag", "80 mm for shop forecourts and highway-facing parking that sees daily turning traffic."),
              ("ishape", "100 mm for workshop and warehouse compounds where loaded trucks reverse and turn."),
              ("curved", "Kerb stones to hold the edge of paving that meets the highway shoulder.")],
       popular=["rectangular", "zigzag", "ishape"],
       order="Because Obedullaganj is so near, it is the easiest place for us to send a part load or a quick top-up when a job runs a few square feet short. It is also close enough to visit the factory before ordering; message us first so we can fix a time. Ask us for the smallest quantity we can send to your site.",
       faqs=[("Can you send a small quantity to Obedullaganj?", "Ask us with your area and block. Obedullaganj is the nearest town to our factory, so smaller loads and top-ups are easier to arrange here than anywhere else we deliver."),
             ("Can I see the blocks before ordering?", "Our factory in Mandideep is about 12 km away. Message us on WhatsApp before you come, and we will fix a time and tell you which blocks and colours you can see."),
             ("Which thickness for a shop front on the highway?", "Use 80 mm zig-zag or I-shape blocks where cars and light vans park, and 100 mm where trucks turn. Finish the road edge with kerb stones.")]),
  dict(name="Raisen", slug="paver-blocks-raisen", km=50, district="Raisen",
       desc="Paver blocks and kerb stones for Raisen town and Raisen district, about 50 km from our Mandideep factory, which is in the same district. Send an enquiry.",
       label="District headquarters · same district as our factory",
       answer="Raisen is the headquarters of the district our factory belongs to: Mandideep is in Raisen district. The town is about 50 km from the factory by road, and we deliver concrete paver blocks, interlocking tiles and kerb stones there by truck.",
       route="The factory and the district town are in the same district, but Mandideep lies south-east of Bhopal and Raisen town north-east of it. Trucks go north along the eastern edge of Bhopal and then out on the Bhopal–Raisen road. For sites elsewhere in the district, such as Sanchi, Begumganj, Silwani, Udaipura or Bareli, the route and the distance are different; send the location and we will tell you how we can supply it.",
       sites="As the district headquarters, Raisen has government offices, schools, hospitals and bank branches, and many paving jobs are campus paths, office parking and approach roads to public buildings. Residential colonies on the edges of town need internal roads and house driveways. Public works usually come with a written specification for thickness and grade; send it with your enquiry and ask us which test reports are available for the grade you need.",
       soil="Much of the land around Raisen is black cotton soil, which loses strength when it is soaked and shrinks when it dries. The hill slopes around the fort are rockier. On black soil, plan a thicker compacted sub-base, keep water moving off the paving with proper slopes and drains, and finish every open edge with kerb stones so the blocks cannot creep outwards.",
       picks=[("ishape", "80 mm for colony roads and campus roads; the I-shape interlock holds well under turning vehicles."),
              ("zigzag", "80 mm as the other common choice for colony roads and office parking."),
              ("antiskid", "For ramps and entrances at schools and hospitals where people walk on wet paving."),
              ("curved", "Kerb stones to edge roads and car parks on black cotton soil.")],
       popular=["ishape", "zigzag", "curved"],
       order="At about 50 km, a delivery makes most sense as a full or nearly full truckload. If your job is small, add the kerb stones and edging you need to the same load, or ask us whether it can go with another dispatch. For a large campus or colony road, we can split the quantity into phases that follow the site work. Ask us for dispatch dates; they are confirmed with each order.",
       faqs=[("Can you supply government and institutional works in Raisen?", "Send us the specification and quantity. We tell you what we can supply against the grade and thickness it names, and which test reports are available, before you quote."),
             ("Do you deliver to Sanchi, Begumganj or other towns in Raisen district?", "Send your site location. Distances inside the district differ a lot, so we confirm each town and the load that makes sense for it."),
             ("What thickness for a colony road in Raisen?", "Use 80 mm I-shape or zig-zag blocks for colony roads with cars and occasional trucks, on a compacted stone sub-base, with kerb stones on both edges.")]),
  dict(name="Narmadapuram", slug="paver-blocks-narmadapuram", km=55, district="Narmadapuram",
       desc="Paver blocks, kerb stones and anti-skid blocks for Narmadapuram, 55 km south of our Mandideep factory on NH-46. Ask about Itarsi and Budhni sites.",
       label="Straight down NH-46 · Narmada valley",
       answer="Narmadapuram is about 55 km south of our Mandideep factory, straight down NH-46. We deliver concrete paver blocks, interlocking tiles, anti-skid blocks and kerb stones to the town and ask about each site in Itarsi and Budhni.",
       route="This is the simplest long run from the factory: it sits on NH-46, and the same highway goes south through Obedullaganj and Budhni, crosses the Narmada and enters Narmadapuram. There is no city traffic on the way. Itarsi lies beyond Narmadapuram on the same side of the river; send the exact location for any Itarsi site and we will confirm it.",
       sites="Narmadapuram is a division headquarters and a river town. Typical paving jobs include colony roads and house parking, courtyards of temples and community halls, walkways and approach areas near the ghats, school and college campuses, and offices. Itarsi, nearby, is a railway junction with goods yards, warehouses and trading premises where heavier blocks are needed.",
       soil="The Narmada valley has deep black soil and river silt, and low ground near the river stays wet for long spells in the monsoon. Here drainage matters more than block thickness: give the paving a clear fall, leave a way for water to leave the site, and use a well-compacted stone sub-base so the bedding sand is not washed out. See our guide to paving on black cotton soil in the monsoon.",
       picks=[("zigzag", "80 mm for colony roads and parking in town."),
              ("cobble", "For temple and community courtyards and walkways where the look matters and traffic is on foot."),
              ("antiskid", "For paths, steps and approaches that stay wet near the river."),
              ("curved", "Kerb stones to stop edges washing out on soft, wet ground.")],
       popular=["zigzag", "cobble", "antiskid"],
       order="A full truckload is the practical unit at this distance. Paving near the river is best done outside the heaviest monsoon weeks, so plan your dispatch dates with your mason before the rains and tell us the window. Larger works can be sent in phases. Ask us for dispatch dates; they are confirmed with each order.",
       faqs=[("Do you deliver to Itarsi and Budhni?", "Send the site location. Budhni is on the way and Itarsi is beyond Narmadapuram; we confirm each site and the load that makes sense for it."),
             ("Which paver is safe near the ghats where the ground stays wet?", "Use anti-skid blocks for walkways and steps that stay wet, laid on a compacted stone base with a clear fall so water drains away."),
             ("Can I pave during the monsoon in Narmadapuram?", "It is better not to. Wet black soil cannot be compacted properly. Lay before or after the heavy rains and keep the sub-base dry while you work.")]),
  dict(name="Sehore", slug="paver-blocks-sehore", km=65, district="Sehore",
       desc="Paver blocks and paver tiles for Sehore town and the Bhopal–Sehore road belt, about 65 km from our Mandideep factory. Full-truck deliveries on request.",
       label="West of Bhopal · Bhopal–Indore highway",
       answer="Sehore is about 65 km from our Mandideep factory, on the Bhopal–Indore highway west of Bhopal. We deliver concrete paver blocks, paver tiles and kerb stones to Sehore town and to colonies and farmhouses along the Bhopal–Sehore road.",
       route="From the factory on the south-east side of Bhopal, trucks take the Bhopal bypass round the east and north of the city to the Bhopal–Indore highway; Sehore is the first district town on that road. Sites on the Bhopal side of the road belt are a shorter run than the town itself. Tell us the nearest landmark on the highway and whether the site road is paved.",
       sites="The road between Bhopal and Sehore has filled with new residential colonies, farmhouses, schools, colleges, marriage gardens and roadside businesses. In Sehore town itself, typical jobs are house parking, shop fronts, colony roads and the yards of grain traders and warehouses in this farming district. Farmhouses and marriage gardens often want wide driveways and decorative areas in one order.",
       soil="Sehore is farmland country on black cotton soil, and many new colonies are built on former fields. That soil swells in the rains and cracks in summer, so it needs a deeper compacted sub-base than murrum ground, and the paving needs falls and edge restraint. Do not lay straight onto loose filled earth; compact it in layers first.",
       picks=[("rectangular", "60 mm for farmhouse and house driveways with cars only; easy to lay in patterns."),
              ("zigzag", "80 mm for colony roads and marriage-garden parking where many cars turn."),
              ("tiles", "Paver tiles for verandas, lawns and walkways around farmhouses and gardens."),
              ("curved", "Kerb stones for driveway and colony-road edges on black cotton soil.")],
       popular=["rectangular", "zigzag", "tiles"],
       order="Sehore orders work best as full truckloads, planned with your site dates. A colony developer can take blocks road by road; a farmhouse can combine driveway blocks, paver tiles and kerb stones in one load. Ask us for dispatch dates; they are confirmed with each order. For Ashta and towns further along the highway, ask us first.",
       faqs=[("Do you deliver to farmhouses on the Bhopal–Sehore road?", "Yes. Send the nearest landmark on the highway and tell us whether a loaded truck can reach the site."),
             ("Can one truck carry driveway blocks, tiles and kerbs together?", "Yes, a load can mix products. Send the area for each one and we work out the load."),
             ("What sub-base for a driveway on black soil in Sehore?", "Remove the loose topsoil, compact the ground and a stone sub-base in layers, then lay 25–30 mm of bedding sand. Your site engineer confirms the depth for your soil.")]),
  dict(name="Vidisha", slug="paver-blocks-vidisha", km=85, district="Vidisha",
       desc="Paver blocks and kerb stones for Vidisha, about 85 km from our Mandideep factory. Full truckloads for driveways, colony roads and campus jobs.",
       label="North-east of Bhopal · full truckloads",
       answer="Vidisha is about 85 km from our Mandideep factory, north-east of Bhopal on the Betwa. We deliver concrete paver blocks, interlocking tiles and kerb stones there by full truckload, which suits larger driveways, colony roads and campus jobs.",
       route="From the factory, trucks cross the eastern side of Bhopal and take the Bhopal–Vidisha road north-east, passing the Sanchi side before reaching Vidisha. Sites on the far bank of the Betwa or in outlying villages may add distance; send the location so we can plan the run.",
       sites="Vidisha is a district headquarters with colleges, hospitals, government offices and growing residential colonies, and it is a market town for the surrounding farmland. Paving jobs here are mostly colony and campus roads, hospital and college parking, house driveways, and the yards of traders and warehouses that load and unload trucks.",
       soil="Most ground around Vidisha is black cotton soil, and low land towards the Betwa stays damp after rain. Paving here fails when water stays under it, so the sub-base must be compacted and the surface must drain. Roads with trucks need a deeper base and 100 mm blocks; car-only areas can use 80 mm.",
       picks=[("ishape", "80 mm for colony and campus roads; 100 mm for trader yards where trucks load."),
              ("rectangular", "60 mm for house driveways and 80 mm for parking areas."),
              ("zigzag", "80 mm as an alternative for colony roads and hospital parking."),
              ("curved", "Kerb stones to edge campus and colony roads.")],
       popular=["ishape", "rectangular", "curved"],
       order="At this distance a full truckload makes the most sense, so Vidisha orders work best for larger areas: a colony road, a campus, a big driveway, or several neighbours ordering together. For a small courtyard, ask us first whether it can be sent. Ask us for dispatch dates; they are confirmed with each order.",
       faqs=[("Is there a minimum order for Vidisha?", "A full truckload makes the most sense at this distance. Send your area and block, and we tell you how the quantity fits a load. Neighbours can combine orders."),
             ("Which block for a trader's yard where trucks load?", "Use 100 mm I-shape blocks on a deep compacted sub-base, with kerb stones on the open edges."),
             ("Do you deliver to Sanchi or villages around Vidisha?", "Send the site location and we confirm the route and the load before you order.")]),
  dict(name="Indore", slug="paver-blocks-indore", km=215, district="Indore",
       desc="Paver blocks and kerb stones for Indore by full truckload, about 215 km from our Mandideep factory via Sehore and Dewas. For yards, campuses and colonies.",
       label="Long-distance supply · full truckloads",
       answer="Indore is about 215 km from our Mandideep factory, along the Bhopal–Indore highway via Sehore and Dewas. We send concrete paver blocks, interlocking tiles and kerb stones there by full truckload, which suits colony roads, factory and warehouse yards, campuses and larger driveways.",
       route="Trucks take the Bhopal bypass round the city to the Bhopal–Indore highway, then go through Sehore, Ashta and Dewas, and enter Indore from the Dewas side. City entry timings for heavy vehicles can apply; tell us the site location and any timing rules at the gate so the dispatch can be planned around them. Sites in Dewas, on the way, can be asked about too.",
       sites="Indore is the largest commercial city in the state. Jobs that justify supply from Mandideep are usually large: internal roads of new townships, factory and warehouse yards on the city's industrial and logistics belts, school and college campuses, and big commercial parking. Indore has its own paver makers; ordering from us makes sense when you want a range you cannot find there, the same blocks as a project you are also building near Bhopal, or one supplier for a large quantity.",
       soil="Indore sits on the Malwa plateau, where black cotton soil is deep in many areas. Heavy yards on this ground need a properly designed sub-base, with the depth decided by your engineer, 100 mm blocks where trucks run, and solid edge restraint. Car-only colony roads can use 80 mm.",
       picks=[("ishape", "100 mm for factory and warehouse yards where loaded trucks turn."),
              ("zigzag", "80 mm for township and colony roads."),
              ("rectangular", "80 mm for large commercial parking laid in herringbone."),
              ("curved", "Kerb stones for yard and road edges.")],
       popular=["ishape", "zigzag", "curved"],
       order="Indore orders make sense only as full truckloads. For a large job, send the total quantity and your site schedule; we plan the trucks in phases so blocks arrive as each section is ready and you are not storing the whole order on site. Ask us for dispatch dates and how many trucks your quantity needs; both are confirmed with each order.",
       faqs=[("Is it worth ordering paver blocks from Mandideep for an Indore site?", "It works best for large quantities: yards, township roads and campuses. Send the area and we tell you how many full truckloads it needs."),
             ("Can a large Indore order be delivered in phases?", "Yes. Send the total quantity and the order in which areas will be ready, and we plan the trucks to follow your site."),
             ("Which block for a warehouse yard in Indore?", "Use 100 mm I-shape blocks on a sub-base designed for the soil and the truck loads, with kerb stones on the edges.")]),
]

def build_area(a):
    root = "../"
    n = a["name"]
    picks = "".join(f'<li><a class="link" href="{root}products/{P(i)["slug"]}/">{e(P(i)["full"])}</a><br><span class="note" style="font-size:.92rem">{e(t)}</span></li>' for i, t in a["picks"])
    cards = "".join(card(P(i), root, 9, interactive=False) for i in a["popular"])
    facts = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in [
        ("Road distance from factory", f'<span class="mono">about {a["km"]} km</span>'), ("District", e(a["district"])),
        ("Supplied from", f'<a class="link" href="{root}paver-blocks-mandideep/">Mandideep factory</a> or a partner manufacturer'),
        ("Delivery date", "Ask us; confirmed with your order")])
    others = " · ".join(f'<a class="link" href="{root}{x["slug"]}/">{e(x["name"])}</a>' for x in SERVICE_AREAS if x is not a)
    secs = "".join(f'<h2 class="h2" style="margin-top:40px">{h}</h2><p style="margin-top:10px;max-width:68ch">{e(t)}</p>' for h, t in [
        (f"Route from Mandideep to {e(n)}", a["route"]), (f"Typical sites in {e(n)}", a["sites"]), ("Ground and drainage", a["soil"]), ("Order size at this distance", a["order"])])
    graph = [org_schema(), {"@type": "Service", "name": f"Paver block supply in {n}", "serviceType": "Concrete paver block and kerb stone supply",
              "provider": {"@id": ORG_ID}, "areaServed": {"@type": "City", "name": n, "containedInPlace": {"@type": "State", "name": "Madhya Pradesh"}}},
             crumbs([("Home", ""), ("Madhya Pradesh", HUB_SLUG + "/"), (f"Paver blocks in {n}", a["slug"] + "/")]), faq_schema(a["faqs"])]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../{HUB_SLUG}/">Madhya Pradesh</a> / <span>Paver blocks in {e(n)}</span></nav>
  <div class="label">{e(a["label"])} · {a["km"]} km from our factory</div>
  <h1 class="h1">Paver blocks in {e(n)}</h1>
  <p class="answer">{e(a["answer"])}</p>
  <div class="row2" style="margin-top:20px"><a class="btn btn-primary" href="#enquiry">Send enquiry</a><a class="link" href="../products/">See all 14 ranges</a></div>
  <div class="prod-cols" style="margin-top:40px">
    <div><h2 class="h2">{e(n)} at a glance</h2><div class="tbl" style="margin-top:14px"><table class="spec"><tbody>{facts}</tbody></table></div></div>
    <div><h2 class="h2">Ranges that suit {e(n)}</h2><ul class="asklist" style="margin-top:14px">{picks}</ul></div>
  </div>
  {secs}
  <p class="note" style="margin-top:16px;max-width:68ch">Build-ups and thickness: <a href="../guides/60mm-vs-80mm-vs-100mm-paver-blocks/">60 vs 80 vs 100 mm</a> · <a href="../guides/paving-black-cotton-soil-monsoon/">paving on black cotton soil</a> · <a href="../tools/paver-calculator/">count your blocks</a>. We have no office or depot in {e(n)}; our only premises are the factory in Mandideep and the sales office in Bhopal.</p>
  <h2 class="h2" style="margin-top:56px">Blocks for {e(n)}</h2>
  <div class="products" style="margin-top:20px">{cards}</div>
  <div class="prod-cols" style="margin-top:56px" id="enquiry">
    <div>{enquiry_form(root, city=n)}</div>
    <div><h2 class="h2">Questions about {e(n)}</h2><div class="faq" style="margin-top:16px">{faq_html(a["faqs"])}</div>
      <p style="margin-top:20px">Other towns: {others} · <a class="link" href="../{HUB_SLUG}/">Supply in Madhya Pradesh</a></p>
      <p style="margin-top:8px">Factory in <a class="link" href="../paver-blocks-mandideep/">Mandideep</a> · Sales office in <a class="link" href="../paver-blocks-bhopal/">MP Nagar, Bhopal</a></p></div>
  </div>
</div></section></main>
'''
    write(a["slug"] + "/index.html", head(root, a["slug"] + "/", f"Paver Blocks in {n} | From Mandideep — Satyam Pavers", a["desc"],
          img="assets/img/stock/colony-road.webp", schema=ld(graph)) + header(root) + main + footer(root))

# ---------- Madhya Pradesh hub ----------
HUB_FAQS = [
    ("Where do Satyam Pavers paver blocks come from?", SUPPLY_NOTE + " The factory is in Mandideep industrial area, Raisen district, about 25 km from Bhopal, and sales are handled from our office in MP Nagar, Bhopal."),
    ("Which towns in Madhya Pradesh do you deliver to?", "Bhopal, Mandideep, Obedullaganj, Raisen, Narmadapuram, Sehore, Vidisha and Indore. For any other town, send the site location and quantity and we tell you whether we can supply it."),
    ("Do you deliver to Jabalpur, Gwalior, Sagar or Ujjain?", "We have not listed these towns yet. Send your location and quantity, and we confirm whether a delivery can be arranged before you plan around it."),
    ("How are long-distance orders delivered?", "By truck, usually as full truckloads. Ask us about splitting a large order into phases that follow your site work. Dispatch dates are confirmed with each order."),
    ("Do you have branches in other towns?", "No. We have two premises: the factory in Mandideep and the sales office in MP Nagar, Bhopal."),
]
_FAMILIES = [("Interlocking blocks for roads and parking", ["zigzag", "ishape", "rectangular", "square"]),
             ("Decorative and special blocks", ["combo5", "diamond", "cosmic", "cobble", "speckled", "antiskid"]),
             ("Tiles and slabs for foot traffic", ["tiles", "hexagon", "slate"]),
             ("Edging", ["curved"])]

def build_mp_hub():
    root = "../"
    url = HUB_SLUG + "/"
    h1 = "Paver block manufacturer in Madhya Pradesh"
    fam = "".join(f'<li><b>{e(t)}:</b> ' + ", ".join(f'<a class="link" href="{root}products/{P(i)["slug"]}/">{e(P(i)["name"])}</a>' for i in ids) + '</li>' for t, ids in _FAMILIES)
    bhopal_rows = (f'<tr><td><a class="link" href="{root}paver-blocks-mandideep/">Mandideep</a></td><td>Raisen</td><td class="mono">factory</td><td class="col-note">Our factory</td></tr>'
                   f'<tr><td><a class="link" href="{root}paver-blocks-bhopal/">Bhopal</a></td><td>Bhopal</td><td class="mono">about 25 km</td><td class="col-note">Sales office in MP Nagar</td></tr>')
    rows = bhopal_rows + "".join(f'<tr><td><a class="link" href="{root}{a["slug"]}/">{e(a["name"])}</a></td><td>{e(a["district"])}</td><td class="mono">about {a["km"]} km</td><td class="col-note">{e(a["label"])}</td></tr>' for a in SERVICE_AREAS)
    districts = ["Bhopal", "Raisen", "Sehore", "Vidisha", "Narmadapuram", "Indore"]
    cards = "".join(card(P(i), root, 9, interactive=False) for i in ["zigzag", "ishape", "curved"])
    graph = [org_schema(),
             {"@type": "Service", "name": "Paver block and kerb stone supply in Madhya Pradesh", "serviceType": "Concrete paver block and kerb stone supply", "provider": {"@id": ORG_ID},
              "areaServed": [{"@type": "AdministrativeArea", "name": d + " district", "containedInPlace": {"@type": "State", "name": "Madhya Pradesh"}} for d in districts]},
             {"@type": "ItemList", "name": "Delivery towns in Madhya Pradesh", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"Paver blocks in {a['name']}", "url": f"{SITE_URL}{a['slug']}/"} for i, a in enumerate(SERVICE_AREAS)]},
             crumbs([("Home", ""), ("Madhya Pradesh", url)]), faq_schema(HUB_FAQS)]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Madhya Pradesh</span></nav>
  <div class="label">Factory in Mandideep · delivery in central Madhya Pradesh</div>
  <h1 class="h1">{h1}</h1>
  <p class="answer">Satyam Pavers has its factory in Mandideep, Raisen district, and supplies concrete paver blocks, paver tiles and kerb stones by truck to sites in Bhopal, Raisen, Sehore, Vidisha, Narmadapuram and Indore districts. Sales are handled from our office in MP Nagar, Bhopal. Prices are given on enquiry only.</p>
  <div class="row2" style="margin-top:20px"><a class="btn btn-primary" href="#enquiry">Send enquiry</a><a class="link" href="../products/">See all {len(PRODUCTS)} ranges</a></div>
  <h2 class="h2" style="margin-top:48px">What we supply</h2>
  <p style="margin-top:10px;max-width:68ch">We supply {len(PRODUCTS)} ranges of concrete paving. The usual colours are on each product page. {SUPPLY_NOTE}</p>
  <ul class="asklist" style="margin-top:14px">{fam}</ul>
  <h2 class="h2" style="margin-top:48px">Towns we deliver to</h2>
  <p style="margin-top:10px;max-width:68ch">Approximate road distances from the factory. Each town page covers the route, the sites common there, the ground, and the ranges that suit it.</p>
  <div class="tbl" style="margin-top:14px"><table class="spec"><thead><tr><th>Town</th><th>District</th><th>From Mandideep</th><th class="col-note">Note</th></tr></thead><tbody>{rows}</tbody></table></div>
  <h2 class="h2" style="margin-top:48px">How long-distance supply works</h2>
  <p style="margin-top:10px;max-width:68ch">For sites near the factory, such as Obedullaganj, ask us for the smallest quantity we can send. Further away, in Raisen, Narmadapuram, Sehore, Vidisha and Indore, a full truckload makes the most sense. A large job does not have to arrive at once: send the total quantity and the order in which areas will be ready, and we confirm the truckloads and dates for each phase. Kerb stones and tiles can travel in the same load as the blocks. Dispatch dates are confirmed with each order; ask us rather than plan around a fixed number of days.</p>
  <p style="margin-top:10px;max-width:68ch">For thickness and truckload sizes, see <a href="../guides/paver-block-sizes-weight-per-sq-ft/">paver block sizes and weights</a> and <a href="../guides/60mm-vs-80mm-vs-100mm-paver-blocks/">60 vs 80 vs 100 mm</a>. Most of this region is on black cotton soil; read <a href="../guides/paving-black-cotton-soil-monsoon/">paving on black cotton soil in the monsoon</a> before you plan a sub-base.</p>
  <h2 class="h2" style="margin-top:48px">Other towns</h2>
  <p style="margin-top:10px;max-width:68ch">If your site is somewhere not listed, such as Jabalpur, Gwalior, Sagar, Ujjain, Dewas, Itarsi or Betul, send the location and quantity. We confirm whether we can deliver before you plan around it.</p>
  <h2 class="h2" style="margin-top:48px">Where to find us</h2>
  <p style="margin-top:10px;max-width:68ch">We have two premises only: the <a href="../paver-blocks-mandideep/">factory in Mandideep</a> and the <a href="../paver-blocks-bhopal/">sales office in MP Nagar, Bhopal</a>. We have no office or depot in the other towns.</p>
  <h2 class="h2" style="margin-top:56px">Common choices for roads and yards</h2>
  <div class="products" style="margin-top:20px">{cards}</div>
  <div class="prod-cols" style="margin-top:56px" id="enquiry">
    <div>{enquiry_form(root)}</div>
    <div><h2 class="h2">Questions</h2><div class="faq" style="margin-top:16px">{faq_html(HUB_FAQS)}</div></div>
  </div>
</div></section></main>
'''
    write(url + "index.html", head(root, url, "Paver Block Manufacturer in Madhya Pradesh | Satyam Pavers",
          "Paver blocks, kerb stones and paver tiles for Bhopal, Raisen, Sehore, Vidisha, Narmadapuram and Indore. Factory in Mandideep. Towns and distances.",
          img="assets/img/stock/colony-road.webp", schema=ld(graph)) + header(root) + main + footer(root))
