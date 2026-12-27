"""Pavers-by-use pages: USES and build_use."""
from .config import AREAS, SITE_URL
from .util import e, write
from .products import img_label, P
from .schema import crumbs, faq_schema, ld, ORG_ID, org_schema
from .shell import ask_card, card, enquiry_form, faq_html, footer, head, header

# ---------- pages by use (what will drive on the floor) ----------
# Build-up numbers match the home-page load guide (assets/js/site.js LOADS): block + 30 mm sand + compacted stone sub-base.
USES = [
  dict(slug="paver-blocks-for-driveway", short="Home driveways", h1="Paver blocks for a home driveway",
       title="Driveway Paver Blocks in Bhopal | Thickness — Satyam Pavers",
       desc="Which paver block for a home driveway: 60 or 80 mm, zig-zag or rectangular in herringbone, how deep to dig and how many blocks you need.",
       label="Homeowners · cars and SUVs", img="onsite/zigzag", img_alt="Illustration of zig-zag paver blocks laid on a driveway",
       answer="For a home driveway, use 60 mm interlocking blocks if a car parks there now and then, and 80 mm for daily cars and SUVs. Zig-zag (uni) blocks, or rectangular blocks laid in herringbone, hold best under turning wheels. Dig about 300 mm, build a 200 mm compacted stone base with 30 mm of sand on top, and fix kerb stones along the open edges.",
       build=dict(mm="60 / 80 mm", grade="M35–M40", base="150–200 mm", dig="240–310 mm"),
       picks=[("zigzag", "60 or 80 mm. Locks on every side; a common choice for driveways."), ("rectangular", "80 mm in herringbone. A classic look that takes turning cars."),
              ("combo5", "60 or 80 mm. A random, stone-like look for villas and farmhouses."), ("curved", "Kerb stones along the open edges stop blocks spreading.")],
       body=[("Pattern", "Lay rectangular blocks in herringbone (at 45° or 90°) on a driveway: the zig-zag joints spread the push from turning and braking wheels. Avoid stack bond, where long straight joints let blocks creep."),
             ("Slope and drainage", "Give the driveway a fall of about 1 in 60 away from the house, towards the gate or a drain. Water that stands on the sand bed through Bhopal's monsoon is what makes driveways sink."),
             ("Colours", "Grey hides tyre marks better than light colours. A border of red or yellow blocks frames the drive and makes its edges easier to see. Order the whole drive together so the shade stays close.")],
       faqs=[("Is 60 mm enough for a car driveway?", "Yes, for a home driveway where one car parks and drives slowly, as long as the stone base is built and compacted properly. Choose 80 mm for SUVs, daily use, or if delivery trucks or water tankers will come in."),
             ("How many blocks do I need for a 20 × 30 ft driveway?", "A 20 × 30 ft driveway is 600 sq ft. That is about 1,770 zig-zag blocks or about 2,900 rectangular blocks, including 5% extra for cutting at the edges."),
             ("Can paver blocks be laid over my old concrete driveway?", "Only if the old slab is sound and already slopes so water runs off. Lay a 25–30 mm sand bed on it, fix kerbs at the edges and leave a drainage path at the low end. If the slab is cracked or sinking, break it out and build a proper stone base."),
             ("How soon can I drive on a new paver driveway?", "As soon as the blocks are compacted and the joints are filled with sand. Unlike a concrete slab, there is no curing time to wait for.")]),
  dict(slug="parking-paver-blocks", short="Car parks", h1="Paver blocks for parking areas",
       title="Parking Paver Blocks in Bhopal | Car Park Paving — Satyam Pavers",
       desc="Paver blocks for car parks at shops, hospitals, offices and societies: 80 or 100 mm zig-zag and I-shape blocks, bay marking, base depth and block count.",
       label="Shops, hospitals, offices, societies", img="stock/zigzag-parking", img_alt="Zig-zag pavers in a parking bay",
       answer="For a car park, use 80 mm zig-zag (uni) or I-shape (Behaton) interlocking blocks on a 200 mm compacted stone base. Where buses, trucks or delivery vans come in, step up to 100 mm. Mark bays and walkways in a contrasting colour of block instead of paint, so the markings do not wear off the surface.",
       build=dict(mm="80 / 100 mm", grade="M35–M50", base="200–250 mm", dig="310–380 mm"),
       picks=[("zigzag", "80 mm for cars, 100 mm where vans and trucks come in."), ("ishape", "80 or 100 mm. Spreads wheel loads; a common choice for large car parks."),
              ("rectangular", "80 mm in herringbone for smaller parking courts."), ("curved", "Kerbs round islands, medians and the paved edge.")],
       body=[("Mark bays in block, not paint", "Lay bay lines, arrows and walkways in yellow or red blocks against a grey field. The colour runs right through each block, so the markings last as long as the floor."),
             ("Drainage", "Give the car park a fall of about 1 in 60 towards drains. A car park that holds water loses its joint sand first, and the blocks start to rock."),
             ("Repairs without patches", "When a cable or drain line under the car park needs work, lift the blocks, fix it and lay the same blocks back. There is no patch of new concrete to show where you dug.")],
       faqs=[("Which thickness is right for a car park?", "80 mm for cars and SUVs. 100 mm if buses, delivery trucks or water tankers use it, even now and then."),
             ("How many blocks for a 5,000 sq ft car park?", "About 14,700 zig-zag blocks or about 13,650 I-shape blocks, including 5% extra for cutting at the edges."),
             ("Can you supply a large car park in phases?", "Ask us. Send the total quantity and the date each section of the site will be ready, and we confirm what we can supply, by the truckload, and when."),
             ("Can bay lines be made in a different colour?", "Yes. Order a few hundred blocks in yellow or red alongside the grey, and lay them as lines and arrows. Tell us the layout and we will work out the split.")]),
  dict(slug="society-road-paver-blocks", short="Society & colony roads", h1="Paver blocks for society and colony roads",
       title="Paver Blocks for Society & Colony Roads | Bhopal — Satyam Pavers",
       desc="Paver blocks for housing-society and colony internal roads and footpaths: 80 mm I-shape and zig-zag, kerb stones, base depth, and phased supply for builders.",
       label="Builders · housing societies · colonies", img="onsite/society-road", img_alt="Illustration of a society road paved with grey zig-zag pavers and red bands",
       answer="For colony and society internal roads, use 80 mm I-shape (Behaton) or zig-zag interlocking blocks on a 200–250 mm compacted stone base, with kerb stones on both edges. Footpaths beside the road can be 60 mm. Builders can ask for supply phase by phase.",
       build=dict(mm="80 mm (roads) · 60 mm (footpaths)", grade="M35–M40", base="200–250 mm", dig="310–360 mm"),
       picks=[("ishape", "80 mm. Locks on four sides and spreads wheel loads along the road."), ("zigzag", "80 mm. The other common choice for colony roads; resists braking wheels."),
              ("rectangular", "60 mm for footpaths, laid in running bond."), ("curved", "Kerb stones on both edges of every road; curved kerbs at corners.")],
       body=[("Kerbs first", "Set kerb stones on a concrete bed along both edges before any block is laid. Without them the blocks slowly spread sideways under wheels and the road opens up at the edges."),
             ("Bands at gates and junctions", "A band of red or yellow blocks across the road at gates, speed breakers and junctions slows traffic and marks crossings without paint."),
             ("Services under the road", "Water, sewer and cable lines under a paver road can be reached by lifting the blocks and laying the same ones back. With a concrete road the cut stays visible for good."),
             ("Phased supply for builders", "Send your total quantity and phase plan. We confirm what we can supply for each phase, and when. Shades vary a little between batches, so order the blocks for one road or court together.")],
       faqs=[("Which paver block is best for a society road?", "80 mm I-shape (Behaton) or zig-zag (uni) interlocking blocks. Both lock on all sides and spread car loads. Use 100 mm where buses, school vans or construction trucks run daily."),
             ("Why do I need kerb stones?", "Kerbs hold the edge of the paving. Without them the outer blocks move outwards under wheels and the joints open up across the road."),
             ("Can we get the whole colony in one shade?", "Expect a close match, not an exact one, because pigmented concrete varies a little between batches. Tell us the total quantity at the start, order the blocks for each road together, and mix blocks from several pallets as they are laid."),
             ("Do you give a supply plan for builders?", "Yes. Send the road and footpath areas and your phase dates, and we work out the block counts and kerb lengths and confirm what we can supply and when.")]),
  dict(slug="petrol-pump-paver-blocks", short="Petrol pumps", h1="Paver blocks for petrol pumps",
       title="Paver Blocks for Petrol Pumps | Heavy-Duty 100 mm — Satyam Pavers",
       desc="Heavy-duty paver blocks for petrol pump forecourts: 100 mm zig-zag and I-shape, M40–M50 grade, base depth, oil stains and phased paving while the pump stays open.",
       label="Fuel stations · forecourts · tanker areas", img="stock/zigzag-laid", img_alt="Grey zig-zag paving with red bands",
       answer="Petrol pump forecourts carry tankers, trucks and braking cars, so use 100 mm zig-zag (uni) or I-shape (Behaton) interlocking blocks, grade M40–M50, on a 250 mm compacted stone base, with kerb stones round the islands and edges. Oil drips can be cleaned off, and a stained or damaged block can be lifted and swapped.",
       build=dict(mm="100 mm", grade="M40–M50", base="250 mm", dig="about 380 mm"),
       picks=[("zigzag", "100 mm. A common forecourt block; wavy joints resist braking wheels."), ("ishape", "100 mm. Spreads tanker loads; good for the unloading bay."),
              ("antiskid", "For the walkway to the shop and air point, where grip matters in the wet."), ("curved", "Kerbs round fuel islands, medians and the forecourt edge.")],
       body=[("The tanker bay", "The spot where the tanker stands to unload takes the heaviest load on the site. Use 100 mm blocks there and give it the full stone base, even if the car lanes are lighter."),
             ("Oil and fuel stains", "Soak fresh spills with sawdust or cement powder, then scrub with detergent and warm water. A block that stays badly stained can be lifted and replaced with a spare from the same batch."),
             ("Keep the pump open", "Paving can go in section by section. Each section takes traffic as soon as it is compacted and the joints are filled, so part of the forecourt can stay open while the rest is laid.")],
       faqs=[("Which paver thickness for a petrol pump?", "100 mm, grade M40–M50, on a 250 mm compacted stone base. Tankers and trucks turn and brake on a forecourt every day, so thinner blocks wear and rut."),
             ("Will diesel and oil damage paver blocks?", "Spills stain concrete but do not weaken a well-made block. Clean fresh spills quickly; a breathable concrete sealer makes cleaning easier."),
             ("Can the forecourt be paved without closing the pump?", "Yes. Lay it section by section; each section can be used once it is compacted and the joints are filled."),
             ("How many blocks for a 10,000 sq ft forecourt?", "About 29,400 zig-zag blocks or about 27,300 I-shape blocks, including 5% extra for cutting. Send your drawing and we will confirm the count and kerb length.")]),
  dict(slug="factory-yard-paver-blocks", short="Factory & warehouse yards", h1="Heavy-duty paver blocks for factory yards",
       title="Paver Blocks for Factory & Warehouse Yards — Satyam Pavers",
       desc="Heavy-duty 100 mm I-shape and zig-zag paver blocks for factory yards, warehouses, loading bays and truck roads in Mandideep and Bhopal. M50 for forklifts.",
       label="Factories · warehouses · loading bays", img="onsite/ishape", img_alt="Illustration of I-shape paver blocks laid in a yard",
       answer="For factory yards, warehouses and loading bays, use 100 mm I-shape (Behaton) interlocking blocks, grade M50 for forklifts and heavy factory yards, on a 250–300 mm compacted stone base. 100 mm zig-zag suits truck roads. Pavers take point loads from forklift wheels and can be lifted when underground services need work. Container yards and ports need an engineer's design.",
       build=dict(mm="100 mm", grade="M40–M50", base="250–300 mm", dig="380–430 mm"),
       picks=[("ishape", "100 mm, M50. The heavy-duty choice for forklift aisles, heavy factory yards and loading bays."), ("zigzag", "100 mm. Truck roads and turning areas, laid in herringbone."),
              ("curved", "Kerbs along roads, loading-bay edges and green areas.")],
       body=[("Close to Mandideep and Govindpura", "Our factory is in Mandideep industrial area itself, so units in Mandideep and Obedullaganj are the shortest runs, and Govindpura and other Bhopal industrial areas are a trip up NH-46."),
             ("Forklifts and point loads", "Forklift wheels press on a small area, and a loaded forklift puts most of its weight on the front pair. A 100 mm M50 block on a well-compacted 300 mm base spreads that load; a thinner block or a weak base lets it punch down and rock."),
             ("Container yards and ports", "Container stacking yards and port areas are a heavier class of paving. IS 15658:2006 puts them at M55 grade and at least 120 mm thick, and the base has to be designed for the stacking loads. Have a structural or pavement engineer design the yard first, then send us the specification before you order."),
             ("Plan the yard in zones", "Pave forklift aisles and loading bays in 100 mm M50, truck roads in 100 mm, and staff walkways in 60 mm. Zoning keeps the cost in the places that carry the load.")],
       faqs=[("Which paver block for forklifts?", "100 mm I-shape (Behaton) blocks in M50 grade on a 300 mm compacted stone base. Ask your site engineer to confirm the base for your soil."),
             ("Can I use these blocks in a container yard?", "Not without an engineer's design. IS 15658:2006 puts container yards and ports at M55 grade and at least 120 mm thick, on a base designed for the stacking loads. Send us the engineer's specification and we will tell you what we can supply."),
             ("Are paver blocks better than a concrete floor for a yard?", "For outdoor yards, usually yes: pavers do not crack across the whole surface, drain at the joints, and can be lifted to reach cables and pipes. Indoor warehouse floors that need to be dead flat for racking are usually concrete."),
             ("How do I check the quality of the blocks?", "Ask us which test reports are available for the grade you order; IS 15658 sets the tests for size, strength and water absorption. When the blocks arrive, measure a few and look for cracks and chipped edges before you lay them."),
             ("Can you supply a large yard on a schedule?", "Send the area and the date for each zone. We confirm what we can supply, by the truckload, and when.")]),
  # ---------- sector pages (A10): what each sector needs and which ranges suit it ----------
  dict(slug="shopping-mall-paver-blocks", short="Shopping malls & plazas", h1="Paver blocks for shopping malls and commercial plazas",
       title="Paver Blocks for Shopping Malls & Plazas — Satyam Pavers",
       desc="Paver blocks for malls and commercial plazas: 80 mm for drop-off and parking, 100 mm for service yards, decorative 60 mm plazas, kerbs and phased supply.",
       label="Malls · commercial plazas · showrooms", img="stock/rectangular-laid", img_alt="Rectangular paver blocks laid in a pattern",
       answer="A shopping mall or commercial plaza needs three kinds of paving. Pave the entry road, drop-off and car park in 80 mm zig-zag or I-shape interlocking blocks on a 200 mm compacted stone base; the service yard where delivery trucks turn in 100 mm, grade M40–M50; and the front plaza and shopfront walkways in 60 mm decorative ranges such as rectangular blocks in herringbone, hexagon tiles or slate finish slabs. Fix kerb stones at every edge and change of level.",
       build=dict(mm="60 mm (plaza) · 80 mm (parking) · 100 mm (service yard)", grade="M30–M50 by zone", base="150–250 mm", dig="240–380 mm"),
       picks=[("zigzag", "80 mm for the car park and drop-off; 100 mm in the service yard."), ("ishape", "80 mm for large parking decks at grade and the entry road."),
              ("rectangular", "60 mm in herringbone or basket weave for the front plaza."), ("hexagon", "Honeycomb pattern for courtyards and seating areas."),
              ("slate", "A stone-like finish for the shopfront promenade."), ("curved", "Kerbs round islands, planters, tree pits and the drop-off lane.")],
       body=[("Split the site into zones before ordering", "A mall forecourt is not one floor. The drop-off lane takes taxis and buses that brake and turn; the car park takes slow cars all day; the service yard behind takes delivery trucks and the odd crane; the plaza takes crowds on foot. Marking these zones on the site plan before ordering puts thick, high-grade blocks only where the load is, and lets the plaza carry the decorative ranges that would be wasted under trucks."),
             ("A front plaza that leads people in", "Shoppers follow the floor. A band of red or yellow blocks laid from the gate to the main doors works as a guide line without any signage, and a change of pattern, say herringbone at the entry and a hexagon field in the seating court, marks where to walk and where to pause. Order the whole plaza together so the shade stays close across the frontage."),
             ("Drop-off lanes and crossings", "The drop-off lane is where tyres scrub most, so lay zig-zag blocks there, or rectangular blocks in herringbone, never in stack bond. Mark pedestrian crossings in a contrasting colour of block, and set the kerb flush at each crossing so prams, trolleys and wheelchairs roll straight across."),
             ("Kerbs, planters and tree pits", "Kerbs do the holding. Set them on a concrete bed and haunch them before any block goes down: along the drive lanes, round every parking island and planter, and round tree pits, where curved kerbs keep the circle neat. Without a firm edge, the outer rows creep outwards under turning cars and the joints open up within a monsoon or two."),
             ("Drainage on a large hard surface", "A mall site sheds a lot of rain at once. Give the paving a fall of about 1 in 60 towards channel drains, and keep roof downpipes from discharging onto the paving, where they wash the sand bed out from under the blocks. Joints should be filled to the top with fine sand and topped up after the first heavy rain."),
             ("Phased supply while the site is busy", "Large sites are often paved in stages, sometimes while the first shops are fitting out or already open. Tell us the total quantity per zone at the start, and we confirm what we can supply and when. Order each zone together, because shades vary a little between batches, and keep two to three per cent of each block as spares from the same batch for future repairs.")],
       faqs=[("Which paver block is best for a mall car park?", "80 mm zig-zag (uni) or I-shape (Behaton) interlocking blocks on a 200 mm compacted stone base. Use 100 mm, grade M40–M50, in the service yard and anywhere delivery trucks or buses turn."),
             ("Can the plaza use a different block from the car park?", "Yes, and it usually should. The plaza only carries people, so 60 mm decorative ranges such as rectangular blocks in herringbone, hexagon tiles or slate finish slabs work there, while the car park stays in 80 mm interlocking blocks."),
             ("How many blocks for a 20,000 sq ft mall car park?", "About 58,800 zig-zag blocks or about 54,600 I-shape blocks, including 5% extra for cutting at the edges. Use the paver calculator for each zone and send us the totals."),
             ("Can supply follow our construction schedule?", "Send the zone areas and dates. We confirm what we can supply for each zone, by the truckload, and when."),
             ("How do we repair the paving later?", "Lift the damaged or stained blocks, re-level the sand bed and lay spare blocks from the same batch back in. Keeping a small stock of spares at handover makes the repair hard to notice.")]),
  dict(slug="school-college-campus-paver-blocks", short="Schools, colleges & campuses", h1="Paver blocks for schools, colleges and campuses",
       title="Paver Blocks for Schools, Colleges & Campuses — Satyam Pavers",
       desc="Paver blocks for school and college campuses: 100 mm bus bays, 80 mm internal roads, 60 mm walkways and assembly areas, anti-skid steps, kerbs and holiday supply.",
       label="Schools · colleges · universities · hostels", img="stock/park-walkway", img_alt="Paved walkway with a kerb edge running under trees",
       answer="A campus needs 100 mm zig-zag or I-shape blocks in the bus bay where school buses stand and turn, 80 mm interlocking blocks on internal roads and staff parking, and 60 mm rectangular, square or hexagon blocks on walkways, courtyards and the assembly area. Use anti-skid blocks on ramps and steps, kerb stones along every road and garden edge, and plan the paving for the long vacation so it is done before term starts.",
       build=dict(mm="60 mm (walkways) · 80 mm (roads) · 100 mm (bus bay)", grade="M30–M50 by zone", base="150–250 mm", dig="240–380 mm"),
       picks=[("zigzag", "100 mm in the bus bay; 80 mm on internal roads."), ("ishape", "80 mm for staff and visitor parking."),
              ("rectangular", "60 mm for walkways between blocks, laid in running bond."), ("hexagon", "Courtyards and the area round the library or canteen."),
              ("antiskid", "Ramps, steps and the edges of covered corridors."), ("curved", "Kerbs on roads, round lawns and along garden beds.")],
       body=[("The bus bay carries the heaviest load", "School and college buses stop, pull away and turn on the same few square metres every day, fully loaded. That spot needs 100 mm blocks, grade M40–M50, on a 250 mm compacted stone base, even if the rest of the campus road is 80 mm. A bus bay laid in thin blocks is the first place a campus floor ruts and rocks."),
             ("Walkways and the assembly area", "Most of a campus carries only feet: the routes between classroom blocks, the hostel paths, the area where students gather in the morning. 60 mm blocks on a 150 mm base are right here. Rectangular blocks in running bond or square blocks in a grid give a flat, even surface for a large assembly ground, and a coloured border marks rows or house lines without paint."),
             ("Ramps, steps and safe edges", "Children run, and corridors get wet in the monsoon. Lay anti-skid blocks on ramps, at the foot of stairs and along the open edges of covered corridors where rain blows in. Keep a gentle fall on walkways so water does not stand, and set kerbs flush wherever a path crosses a road so there is no lip to trip on."),
             ("Kerbs round lawns and play areas", "A campus has long runs of edge: roads, lawns, flower beds and the line where a paved court meets a sand or grass play area. Kerb stones on a concrete bed hold every one of those edges. Curved kerbs make neat circles round trees, which are common in older campuses where the paving goes in around existing shade."),
             ("Paving in the vacation", "The cleanest time to pave a school is the summer vacation, but in central India that is also the hottest stretch before the monsoon. Ask early: send the total quantity and the dates in the first months of the year, so we can confirm what can be supplied in time and in what sequence. Larger colleges can be paved block by block through the year, with each section fenced off while the work is on."),
             ("Service lines under the paving", "Campuses add cables, water lines and drains over the years. With paver blocks, a trench is reached by lifting the blocks and laying the same ones back, leaving no patched strip across the courtyard.")],
       faqs=[("Which paver thickness for a school bus bay?", "100 mm zig-zag or I-shape interlocking blocks, grade M40–M50, on a 250 mm compacted stone base. Loaded buses brake and turn there every day."),
             ("Is 60 mm enough for school walkways and the assembly area?", "Yes, where only people walk. Use 80 mm on any path that a van, tractor or water tanker will also use, even occasionally."),
             ("Which block suits ramps and steps?", "Anti-skid paver blocks, which have a fine textured face made for grip. Keep the ramp at a gentle slope, the surface clean and the edges firm with kerbs."),
             ("Can you deliver in time for the summer vacation?", "Plan it early. Send the quantities and the start date as soon as the work is decided; dispatch dates are confirmed with the order."),
             ("How many blocks for a 10,000 sq ft assembly area?", "About 48,300 rectangular blocks or about 24,150 square blocks, including 5% extra for cutting at the edges. The paver calculator gives the count for other areas.")]),
  dict(slug="hospital-paver-blocks", short="Hospitals & clinics", h1="Paver blocks for hospitals and clinics",
       title="Paver Blocks for Hospitals & Clinics | Bhopal — Satyam Pavers",
       desc="Paver blocks for hospitals and clinics: 80 mm ambulance bays and drives, 60 mm level walkways for wheelchairs, anti-skid ramps, flush kerbs and phased paving.",
       label="Hospitals · nursing homes · clinics", img="stock/curved-walkway", img_alt="Grey paved walkway laid in curved rows beside a raised edge",
       answer="A hospital needs a smooth, level and firm floor. Use 80 mm zig-zag or I-shape interlocking blocks on the ambulance bay, the casualty drive and the car park, 100 mm where water tankers or oxygen supply trucks unload, and 60 mm rectangular or square blocks laid tight and level on walkways used by wheelchairs and stretchers. Use anti-skid blocks on ramps, and set kerbs flush at every crossing.",
       build=dict(mm="60 mm (walkways) · 80 mm (ambulance bay) · 100 mm (supply yard)", grade="M30–M50 by zone", base="150–250 mm", dig="240–380 mm"),
       picks=[("zigzag", "80 mm for the ambulance bay and casualty drive."), ("ishape", "80 mm for the car park; 100 mm in the supply yard."),
              ("rectangular", "60 mm, laid tight and level, for wheelchair routes."), ("square", "60 mm in a grid for wide, flat entrance courts."),
              ("antiskid", "Ramps, entrance canopies and wet areas."), ("curved", "Flush kerbs at crossings; raised kerbs elsewhere.")],
       body=[("Level matters more than looks", "On a hospital site the paving is used by wheelchairs, stretchers, walkers and people who are unwell. Lay walkway blocks with tight, sand-filled joints and a flat face, choose a plain block such as rectangular or square, and avoid the rough or deeply textured ranges on the main routes. A smooth surface is easier to push across and easier to keep clean."),
             ("The ambulance bay and casualty drive", "Ambulances arrive fast and brake hard under the canopy, and the same few metres take every arrival. Lay 80 mm interlocking blocks there, on a 200 mm compacted stone base, in zig-zag or in herringbone so the floor holds under braking. Where large fire tenders or water tankers also use the drive, step up to 100 mm."),
             ("Ramps and entrances", "Ramps at the main entrance, the casualty door and the outpatient block need a surface with grip for wet days. Anti-skid blocks have a textured face made for that. Keep ramps at the gentle slope the architect has drawn, put a kerb or rail along the open side, and use a colour change at the top and bottom of each ramp so the change of level is easy to see."),
             ("Flush kerbs at crossings", "Every place where a path meets a drive, the kerb should drop flush with the paving so a wheelchair or trolley crosses without a bump. Along the rest of the drive, raised kerbs on a concrete bed hold the block edge and keep cars off the walkway."),
             ("Paving a hospital that cannot close", "A working hospital cannot shut its gate for paving. Do it in sections: keep one entry route and the ambulance lane open while another part is laid, then switch. Paver blocks can take traffic as soon as they are compacted and the joints filled, with no curing time. Send us the sections and dates, and we confirm when the blocks for each one can arrive."),
             ("Drains, cables and gas lines", "Hospitals often add medical gas lines, cables and drains after opening. A paver floor is lifted over the trench and the same blocks laid back, so there is no rough concrete patch on a route used by patients.")],
       faqs=[("Which paver block for an ambulance bay?", "80 mm zig-zag (uni) or I-shape (Behaton) interlocking blocks on a 200 mm compacted stone base. Use 100 mm if fire tenders or water tankers use the same drive."),
             ("Are paver blocks suitable for wheelchair routes?", "Yes, if they are laid flat with tight, sand-filled joints. Use a plain-faced block such as rectangular or square on the main routes, and set kerbs flush at crossings."),
             ("Which surface for hospital ramps?", "Anti-skid paver blocks, which have a textured face made for grip. Keep the ramp clean, and mark its top and bottom with a band of a different colour."),
             ("Can the hospital stay open while the paving is laid?", "Yes. Lay it in sections and keep the ambulance route open. Each section can take traffic as soon as it is compacted and the joints are filled."),
             ("How many blocks for a 3,000 sq ft ambulance and drop-off area?", "About 8,820 zig-zag blocks or about 8,190 I-shape blocks, including 5% extra for cutting. Check other areas with the paver calculator.")]),
  dict(slug="stadium-sports-complex-paver-blocks", short="Stadiums & sports complexes", h1="Paver blocks for stadiums and sports complexes",
       title="Paver Blocks for Stadiums & Sports Complexes — Satyam Pavers",
       desc="Paver blocks for stadiums and sports complexes: 100 mm coach parking and service roads, 80 mm car parks, 60–80 mm concourses for crowds, kerbs and phased supply.",
       label="Stadiums · sports complexes · academies", img="stock/ishape-laid", img_alt="I-shape interlocking paver blocks laid over a wide area",
       answer="A stadium or sports complex has large paved areas that sit empty most days and take crowds and coaches on event days. Use 100 mm I-shape or zig-zag interlocking blocks for coach parking and service roads used by outside-broadcast trucks and fire tenders, 80 mm for car parks, and 60–80 mm blocks for concourses and walkways where crowds gather. Kerb every edge, mark gates and routes in colour, and keep drains clear of the stands.",
       build=dict(mm="60–80 mm (concourse) · 80 mm (cars) · 100 mm (coaches)", grade="M30–M50 by zone", base="150–250 mm", dig="240–380 mm"),
       picks=[("ishape", "100 mm for coach parking and service roads."), ("zigzag", "80 mm for car parks; 100 mm at coach turning circles."),
              ("rectangular", "60–80 mm for concourses round the stands."), ("antiskid", "Stair landings and ramps up to the stands."),
              ("curved", "Kerbs along roads, round turf edges and planters.")],
       body=[("Event-day loads", "A sports complex is quiet for most of the week and then takes thousands of people, dozens of coaches and a few heavy trucks in one evening. Pave for the event day, not the quiet day. Coach parking, the service road behind the stands and the route the fire tender takes need 100 mm blocks, grade M40–M50, on a 250 mm base; ordinary car parks need 80 mm."),
             ("Concourses where crowds gather", "Concourses round the stands carry only people, but very many of them at once, and sometimes a small service vehicle. 60 mm blocks work where vehicles never come; use 80 mm on any concourse that a food-stall van, cleaning machine or ambulance will cross. Rectangular blocks in herringbone or I-shape blocks give a uniform, hard-wearing surface."),
             ("Gates, queues and colour coding", "Large venues guide crowds by colour. Lay bands of red or yellow blocks to mark gate approaches, queue lines, ticket counters and emergency routes. Because the colour runs through the block, the markings do not wear off the surface like paint."),
             ("Edges, turf and drainage", "Where the paving meets the playing field or a lawn, set a kerb on a concrete bed so the edge stays straight and the turf does not creep onto the walkway. Large paved areas round a stadium shed a lot of water; give them a fall towards channel drains, and keep run-off away from the pitch, which has its own drainage."),
             ("Paving a large site in stages", "Sports complexes are often built in stages, starting with one ground or hall and adding others later. Order the total for each stage, and keep the same block, thickness and colour across stages so the site reads as one. Send us the stages and dates, and we confirm what we can supply for each. Shades vary a little between batches, so change from one batch to the next at a border or a joint, not in the middle of a floor."),
             ("Training academies and smaller grounds", "A training academy or a school sports ground needs the same thinking at a smaller scale: 80 mm for the parking and bus drop, 60 mm for walkways and spectator areas, anti-skid blocks on steps, and kerbs round every edge.")],
       faqs=[("Which thickness for stadium coach parking?", "100 mm I-shape or zig-zag interlocking blocks, grade M40–M50, on a 250 mm compacted stone base. Coaches and outside-broadcast trucks are heavy and turn tightly."),
             ("Can concourses be 60 mm?", "Yes, where only people walk. Use 80 mm on any concourse that a van, cleaning machine or ambulance will cross."),
             ("How do we mark gates and queue lines?", "Lay bands of a contrasting colour of block. The colour runs through each block, so the markings last as long as the floor."),
             ("How many blocks for a 50,000 sq ft coach and car park?", "About 136,500 I-shape blocks or about 147,000 zig-zag blocks, including 5% extra for cutting. Send the drawing and we will confirm the counts and kerb lengths."),
             ("Can the supply be spread over several stages?", "Yes. Tell us the stages and dates, and we confirm the truckloads for each. Order the blocks for each stage together so the shade stays close.")]),
  dict(slug="footpath-public-works-paver-blocks", short="Footpaths & public works", h1="Paver blocks for footpaths and public works",
       title="Paver Blocks for Footpaths & Public Works — Satyam Pavers",
       desc="Paver blocks for footpaths, roadside walkways, bus stops and public works: 60 mm footpaths, 80 mm crossings and driveway cuts, kerb stones and phased supply.",
       label="Footpaths · contractors · civic works", img="onsite/curved", img_alt="Illustration of kerb stones edging a colony road and paved footpath",
       answer="For footpaths and roadside walkways, use 60 mm rectangular, zig-zag or I-shape blocks on a 150 mm compacted stone base, held by kerb stones on the road side. Where vehicles cross the footpath, at property entrances, bus stops and service access points, step up to 80 mm on a 200 mm base. Contractors on public works should send the tender specification so the grade, thickness and kerb profile can be confirmed before ordering.",
       build=dict(mm="60 mm (footpath) · 80 mm (vehicle crossings)", grade="M30–M40", base="150–200 mm", dig="240–310 mm"),
       picks=[("rectangular", "60 mm in running bond or herringbone for long footpaths."), ("zigzag", "60 mm footpaths; 80 mm at vehicle crossings."),
              ("ishape", "60 or 80 mm, a common choice on civic footpaths."), ("antiskid", "Slopes, steps and the approach to bus stops."),
              ("curved", "Kerbs on the road side; curved kerbs at corners and bus bays.")],
       body=[("Footpath build-up", "A footpath only carries people and the odd bicycle, so 60 mm blocks on a 150 mm compacted stone base and 25–30 mm of sand are enough. The weak point is not the block but the edge: a footpath without a kerb on the road side spreads outwards as soon as a car mounts it."),
             ("Where vehicles cross", "Every footpath is crossed by vehicles somewhere: shop and house entrances, petrol pump exits, bus stops and the spots where service trucks park. Lay those stretches in 80 mm blocks on a 200 mm base, with a dropped kerb, so the footpath does not sink at every gate."),
             ("Kerbs and channels", "Set kerb stones on a concrete bed with concrete haunching behind them, before the blocks are laid. Use straight kerbs on long runs, curved kerbs at corners and round bus bays, and keep the kerb height consistent along a street so water runs along the channel to the drains rather than across the footpath."),
             ("Utility access without scars", "Footpaths sit over cables, water mains and drains, and every department digs them up sooner or later. A paver footpath is lifted, the trench refilled and compacted, and the same blocks laid back. Done properly, there is no patch to show where the trench was."),
             ("Tender specifications", "Public works contracts usually name a standard, a grade, a thickness and a kerb profile, and often call for test certificates. Send us the tender specification with the quantities before you quote, and we will tell you what we can supply against it and what test reports are available for the grade you need."),
             ("Long runs and phased supply", "Footpath work moves along a road in stretches, often at night or in short traffic blocks. Tell us the total quantity and the order in which stretches will be done, and we plan the truckloads with you, so blocks are not stacked on a narrow roadside for weeks. Order the blocks for one stretch together so the shade stays close.")],
       faqs=[("Which paver block thickness for a footpath?", "60 mm on a 150 mm compacted stone base. Use 80 mm on a 200 mm base wherever vehicles cross the footpath."),
             ("Do footpaths need kerb stones?", "Yes. Kerbs hold the edge of the paving and keep vehicles off it. Without them the outer rows spread and the joints open."),
             ("Can you supply against a public works tender?", "Send the tender specification and quantities. We confirm what we can supply against the named grade, thickness and kerb profile, and which test reports are available, before you quote."),
             ("How many blocks for a 1 km footpath, 1.5 m wide?", "That is about 16,150 sq ft. It needs about 78,000 rectangular blocks or about 47,500 zig-zag blocks, including 5% extra for cutting, plus kerb stones for the road-side edge."),
             ("Can supply follow the work along the road?", "Yes. Send the stretch-by-stretch plan and we confirm the truckloads and dates, so material is not left lying on the roadside.")]),
  dict(slug="garden-landscape-paver-blocks", short="Gardens & landscape", h1="Paver blocks for gardens and landscape projects",
       title="Paver Blocks for Gardens & Landscaping | Bhopal — Satyam Pavers",
       desc="Paver blocks for gardens, parks and landscape projects: 60 mm cobble, hexagon, slate and combo pavers for paths and patios, kerbs for beds and tree rings.",
       label="Homes · farmhouses · parks · landscape architects", img="onsite/cobble", img_alt="Illustration of cobble stone pavers laid in a garden",
       answer="Garden paths, patios and park walkways carry only people, so they can use 60 mm blocks on a 100–150 mm compacted stone base and the decorative ranges: cobble stone, hexagon tiles, slate finish slabs, combo 5 series sets and paver tiles. Use curved kerb stones to edge beds, lawns and tree rings, and leave the joints open to rain so water soaks in near the plants.",
       build=dict(mm="60 mm (paths, patios)", grade="M30–M35", base="100–150 mm", dig="190–240 mm"),
       picks=[("cobble", "Rough-faced cobbles for paths, tree surrounds and heritage-style courtyards."), ("hexagon", "Honeycomb paths and seating areas in parks."),
              ("slate", "A natural stone look for patios and terraces."), ("combo5", "A random, stone-like pattern for farmhouse paths and courtyards."),
              ("tiles", "Mortar-laid tiles for gazebos, pergolas and terrace gardens."), ("curved", "Edging for beds, lawns and tree rings.")],
       body=[("Paths that follow the planting", "Garden paths curve, step and branch, so choose a block that is easy to cut and lay round bends. Cobble stones and combo sets look natural in curves; hexagon tiles suit wide straight paths and seating areas. Keep paths at least 1.2 m wide where two people walk side by side, and wider in parks."),
             ("A lighter build-up", "Paths and patios that only carry people need less depth than a drive: 60 mm blocks, 25–30 mm of sand and a 100–150 mm compacted stone base. Where a garden path is also the route for a car, a tractor or a water tanker, build that stretch like a driveway, in 80 mm on a 200 mm base."),
             ("Edges for beds, lawns and tree rings", "Every garden path has an edge against soil, and soil moves when it is watered. Kerb stones on a concrete bed hold that edge. Curved kerbs make tidy circles round trees and planters; leave enough space round a trunk for it to grow, and fill the ring with cobbles laid loose on sand rather than a tight paving."),
             ("Water and roots", "Sand-filled joints let rain soak into the ground beside the plants instead of running off. Give patios a slight fall away from the house, and keep heavy roots in mind: large trees near a path can lift blocks over the years, and paver blocks can simply be lifted, the bed re-levelled and the same blocks laid back."),
             ("Colour and texture", "Gardens look best with two colours at most: a field in grey, and a border in red or yellow. Rough cobble faces and slate textures hide leaf stains and moss better than smooth faces. Order the whole garden together so the shade stays close."),
             ("Parks and large landscape projects", "For parks, township gardens and resort landscapes, send the landscape architect's plan with the area of each finish. Add the planting dates, and we confirm what we can supply and when.")],
       faqs=[("Which paver block is best for a garden path?", "60 mm blocks on a 100–150 mm compacted stone base. Cobble stone, hexagon tiles, slate finish slabs and combo 5 series sets all suit garden paths; pick by the look you want."),
             ("Do garden paths need kerb stones?", "Yes, wherever the path meets soil or a lawn. Kerbs hold the edge when the soil is watered and stop the outer blocks moving."),
             ("Can paver blocks be laid round trees?", "Yes. Use a ring of curved kerbs with space round the trunk, and fill it with cobbles on sand. If roots lift a block later, it can be taken up and re-laid."),
             ("Which finish hides moss and leaf stains?", "Rough or textured faces such as cobble stone and slate finish hide stains better than smooth faces. A darker field colour also helps."),
             ("Can you supply a park or township landscape in stages?", "Yes. Send the plan with the area of each finish and the programme, and we confirm the dates for each one.")]),
]
# contextual links to the buying guides: (path, English label, Hindi label)
BUY_GUIDES = {"count": ("guides/how-many-paver-blocks-do-i-need/", "how many blocks you need", "ब्लॉक की गिनती"),
              "patterns": ("guides/paver-block-patterns-herringbone-running-bond-basket-weave/", "laying patterns", "पैटर्न"),
              "colours": ("guides/choosing-paver-block-colours/", "choosing colours", "रंग"),
              "quality": ("guides/paver-block-quality-checks-before-buying/", "quality checks before buying", "क्वालिटी जाँच")}
USE_GUIDES = {"paver-blocks-for-driveway": ["patterns", "count", "colours"], "parking-paver-blocks": ["colours", "count", "patterns"],
              "society-road-paver-blocks": ["count", "quality"], "petrol-pump-paver-blocks": ["quality", "count"], "factory-yard-paver-blocks": ["quality", "count"],
              "shopping-mall-paver-blocks": ["patterns", "colours"], "school-college-campus-paver-blocks": ["colours", "patterns"],
              "hospital-paver-blocks": ["colours", "quality"], "stadium-sports-complex-paver-blocks": ["colours", "count"],
              "footpath-public-works-paver-blocks": ["quality", "count"], "garden-landscape-paver-blocks": ["patterns", "colours"]}
def buy_guides_note(keys, root, hi=False, top=8):
    """One-line note linking the buying guides (count, patterns, colours, quality) in the page language."""
    if not keys: return ""
    links = buy_guides_links(keys, root, hi)
    return f'<p class="note" style="margin-top:{top}px">{"गाइड" if hi else "Before you order"}: {links}</p>'
def buy_guides_links(keys, root, hi=False):
    return " · ".join(f'<a href="{root}{"hi/" if hi else ""}{BUY_GUIDES[k][0]}">{BUY_GUIDES[k][2 if hi else 1]}</a>' for k in keys)
def product_guides(p): return ["count"] + (["patterns"] if p["patterns"] else []) + ["colours", "quality"]

def uses_for(pid): return [u for u in USES if any(i == pid for i, _ in u["picks"])]

def build_use(u):
    root = "../../"
    url = f'uses/{u["slug"]}/'
    b = u["build"]
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{e(v)}</td></tr>' for k, v in [("Block thickness", b["mm"]), ("Strength grade", b["grade"]), ("Bedding sand", "25–30 mm"), ("Stone sub-base (compacted)", b["base"]), ("Total dig depth (approx.)", b["dig"])])
    picks = "".join(f'<li><a class="link" href="{root}products/{P(i)["slug"]}/">{e(P(i)["full"])}</a><br><span class="note" style="font-size:.92rem">{e(t)}</span></li>' for i, t in u["picks"])
    cards = "".join(card(P(i), root, 9, interactive=False) for i, _ in u["picks"][:3])
    secs = "".join(f'<h2 class="h2" style="margin-top:40px">{e(h)}</h2><p style="margin-top:10px;max-width:68ch">{e(t)}</p>' for h, t in u["body"])
    others = " · ".join(f'<a class="link" href="{root}uses/{x["slug"]}/">{e(x["short"])}</a>' for x in USES if x is not u)
    graph = [org_schema(), {"@type": "Service", "name": u["h1"], "serviceType": "Concrete paver block supply", "description": u["answer"], "provider": {"@id": ORG_ID},
              "areaServed": [{"@type": "City", "name": a} for a in AREAS]},
             crumbs([("Home", ""), ("Pavers by use", "uses/"), (u["h1"], url)]), faq_schema(u["faqs"])]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <a href="{root}uses/">Pavers by use</a> / <span>{e(u["h1"])}</span></nav>
  <div class="prod">
    <figure class="gal"><img src="{root}assets/img/{u["img"]}.webp" alt="{e(u["img_alt"])}" width="1100" height="825" fetchpriority="high"><figcaption>{img_label(u["img"])}</figcaption></figure>
    <div class="prod-info">
      <div class="label">{e(u["label"])}</div>
      <h1 class="h1">{e(u["h1"])}</h1>
      <p class="answer">{e(u["answer"])}</p>
      <div class="row2"><a class="btn btn-primary" href="#enquiry">Send enquiry</a><a class="link" href="{root}tools/paver-calculator/">Count your blocks</a></div>
    </div>
  </div>
  <div class="prod-cols">
    <div><h2 class="h2">Build-up</h2><div class="tbl" style="margin-top:14px"><table class="spec"><tbody>{rows}</tbody></table></div>
      <p class="note" style="margin-top:8px">Typical build-up. Your site engineer confirms the sub-base for your soil. See the <a href="{root}#load">load guide</a> and <a href="{root}guides/how-to-lay-paver-blocks/">how to lay paver blocks</a>.</p>
      {buy_guides_note(USE_GUIDES.get(u["slug"]), root)}</div>
    <div><h2 class="h2">Blocks we suggest</h2><ul class="asklist" style="margin-top:14px">{picks}</ul></div>
  </div>
  {secs}
  <h2 class="h2" style="margin-top:56px">Suggested blocks</h2>
  <div class="products" style="margin-top:20px">{cards}</div>
  <div class="prod-cols" style="margin-top:56px" id="enquiry">
    <div>{enquiry_form(root, message="For: " + u["short"].lower())}</div>
    <div><h2 class="h2">Questions</h2><div class="faq" style="margin-top:16px">{faq_html(u["faqs"])}</div>
      <div style="margin-top:24px">{ask_card(u["h1"])}</div>
      <p style="margin-top:20px">Other uses: {others} · <a class="link" href="{root}uses/">All uses</a></p></div>
  </div>
</div></section></main>
'''
    write(url + "index.html", head(root, url, u["title"], u["desc"], img=f'assets/img/{u["img"]}.webp', schema=ld(graph)) + header(root) + main + footer(root))
    # build.py loops over USES; the /uses/ index is written once, after the last use page
    if u is USES[-1]: build_uses_index()

USES_INDEX = dict(title="Paver Blocks by Use: Which Block Where — Satyam Pavers", h1="Paver blocks by use",
                  desc="Which paver block for each job: driveways, car parks, society roads, petrol pumps, factory yards, malls, campuses, hospitals, stadiums, footpaths and gardens.",
                  answer="The right paver block depends on what moves over it. Foot traffic needs 60 mm blocks, cars need 80 mm, and buses, trucks and forklifts need 100 mm on a deeper stone base. Pick the job below for the block, thickness, pattern, base build-up, kerbs and supply plan that suit it.")

def build_uses_index():
    root, url, I = "../", "uses/", USES_INDEX
    rows = "".join(f'<tr><th scope="row"><a class="link" href="{root}uses/{u["slug"]}/">{e(u["short"])}</a></th><td>{e(u["build"]["mm"])}</td><td>{e(u["build"]["grade"])}</td><td>{e(u["build"]["base"])}</td></tr>' for u in USES)
    items = "".join(f'<li style="padding:18px 0;border-top:1px solid var(--line)"><div class="label">{e(u["label"])}</div><h3 style="margin:4px 0 0;font-size:1.2rem"><a class="link" href="{root}uses/{u["slug"]}/">{e(u["h1"])}</a></h3>'
                    f'<p style="margin-top:6px;max-width:64ch">{e(u["answer"].split(". ")[0])}.</p>'
                    f'<p class="note" style="margin-top:4px">Suggested: ' + ", ".join(f'<a href="{root}products/{P(i)["slug"]}/">{e(P(i)["name"])}</a>' for i, _ in u["picks"]) + '</p></li>' for u in USES)
    graph = [org_schema(), crumbs([("Home", ""), ("Pavers by use", url)]),
             {"@type": "CollectionPage", "name": I["h1"], "description": I["desc"], "url": SITE_URL + url, "inLanguage": "en-IN", "publisher": {"@id": ORG_ID},
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + "uses/" + u["slug"] + "/", "name": u["h1"]} for i, u in enumerate(USES)]}}]
    main = f'''<main id="main"><section><div class="wrap" style="max-width:860px">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Pavers by use</span></nav>
  <div class="label">Applications</div>
  <h1 class="h1">{e(I["h1"])}</h1>
  <p class="answer">{e(I["answer"])}</p>
  <h2 class="h2" style="margin-top:40px">Thickness and base at a glance</h2>
  <div class="tbl" style="margin-top:14px"><table class="spec"><thead><tr><th scope="col">Use</th><th scope="col">Block thickness</th><th scope="col">Grade</th><th scope="col">Stone sub-base</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="note" style="margin-top:8px">Typical values on a 25–30 mm sand bed. Your site engineer confirms the sub-base for your soil. Container yards and ports are a heavier class and need an engineer's design.</p>
  <h2 class="h2" style="margin-top:40px">Choose your job</h2>
  <ul style="list-style:none;padding:0;margin:14px 0 0">{items}</ul>
  <h2 class="h2" style="margin-top:40px">Next steps</h2>
  <p style="margin-top:12px">Count your blocks with the <a class="link" href="{root}tools/paver-calculator/">paver block calculator</a>, read the <a class="link" href="{root}guides/">paver block guides</a>, or browse <a class="link" href="{root}products/">all product ranges</a>.</p>
  <div class="row2" style="margin-top:24px"><a class="btn btn-primary" href="{root}contact/">Send enquiry</a></div>
</div></section></main>
'''
    write(url + "index.html", head(root, url, I["title"], I["desc"], schema=ld(graph)) + header(root) + main + footer(root))
