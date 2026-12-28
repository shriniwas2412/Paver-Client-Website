"""Guide pages: GUIDES and build_guide (English and Hindi)."""
from .config import HI_SUPPLY_NOTE, SITE_URL, SUPPLY_NOTE, TODAY
from .util import e, img_size, WA_HELLO, WA_HELLO_HI, write
from .schema import article_schema, crumbs, faq_schema, ld, ORG_ID, org_schema
from .shell import ask_card, closing, enquiry_form, faq_html, footer, head, header
from .cards import grid, guide_card, GUIDE_CARDS, next_guides
from .uses import USES
from .products import img_label, P
from .hindi_guides import HI_GUIDES, HI_GUIDES_INDEX

# ---------- guides ----------
GUIDES = [
  dict(slug="guides/how-to-lay-paver-blocks", published="2026-11-06", title="How to Lay Paver Blocks: Step-by-Step Guide | Satyam Pavers", h1="How to lay paver blocks",
       desc="Step-by-step guide to laying interlocking paver blocks: excavation depth, sub-base, sand bed, kerbs, laying pattern, compaction and joint sand.",
       answer="A paver floor lasts when the ground under it is right. Dig to the depth your load needs, build a compacted stone sub-base, spread a thin even sand bed, fix kerbs at the edges, lay the blocks in pattern, compact them and brush sand into the joints.",
       howto=True,
       steps=[("Mark and dig", "Mark the area with a slope of about 1 in 60 away from the house for drainage. Dig 190–240 mm for footpaths, about 300 mm for car driveways and about 380 mm where trucks drive, and compact the soil."),
              ("Build the sub-base", "Lay crushed stone (GSB or WMM) in layers of about 100 mm and compact each layer with a plate compactor or roller: 100–150 mm in all for garden paths and footpaths, 200 mm for car driveways, 250 mm for buses and trucks, and 300 mm where forklifts run."),
              ("Fix the kerbs", "Set kerb stones on a concrete bed along every open edge before laying. Kerbs stop the blocks from spreading sideways under wheels."),
              ("Spread the sand bed", "Spread 25–30 mm of coarse sharp sand and screed it level. Do not walk on it or compact it before the blocks go down."),
              ("Lay the blocks", "Start from a straight edge or kerb and lay in your chosen pattern, tight against each other, working off the laid blocks. Use herringbone where cars turn. Cut edge pieces with a block cutter."),
              ("Compact and fill the joints", "Run a plate compactor over the blocks two or three times, brush dry fine sand into the joints and compact again. Repeat until the joints stay full. You can then walk and drive on the floor.")]),
  dict(slug="guides/paver-block-maintenance", published="2026-11-06", title="Paver Block Maintenance & Cleaning Guide | Satyam Pavers", h1="Paver block care and maintenance",
       desc="How to clean paver blocks, remove oil stains and weeds, refill joints, fix a sunken patch and keep your paving looking new through the monsoon.",
       answer="Paver blocks need little care: sweep regularly, wash once or twice a year, top up joint sand when it washes out, and lift and re-lay any patch that sinks. Unlike a concrete slab, a paver floor can always be repaired block by block.",
       howto=False,
       steps=[("Regular cleaning", "Sweep weekly, and when you wash, use water and a stiff broom. A pressure washer is fine on a low setting held at an angle, then refill any joint sand it removes."),
              ("Oil and tyre stains", "Soak fresh oil with sawdust or cement powder, then scrub with detergent and warm water. Older stains respond to a concrete degreaser. Avoid acid cleaners, which etch the surface."),
              ("Weeds and moss", "Pull weeds and refill the joint with dry sand: full joints leave weeds no room. In shady damp spots, scrub moss off with a mild bleach solution and rinse well."),
              ("Joint sand", "Check the joints after every monsoon and brush in fresh dry sand where it has washed out. Full joints keep the blocks locked together."),
              ("Sunken or broken blocks", "Lift the blocks in the low area, add and level sand underneath, and re-lay the same blocks. Replace a broken block with one from the same colour batch."),
              ("Sealing (optional)", "A breathable concrete sealer deepens the colour and resists stains. Apply it on clean, dry paving, and re-apply every two to three years.")]),
  dict(slug="guides/paver-block-price-bhopal", published="2026-11-12", title="Paver Block Price in Bhopal: What Sets the Cost | Satyam Pavers", h1="Paver block price in Bhopal: what decides the cost",
       desc="What decides the price of paver blocks in Bhopal: thickness, shape, colour, finish, quantity and delivery. How to compare quotes and get an exact rate.",
       answer="The price of paver blocks in Bhopal depends on six things: thickness, shape, colour, surface finish, quantity and delivery distance. Laying is a separate cost from supply. Send us your area, block, thickness, colour and site location, and we reply with a quote for your order.",
       howto=False, enquiry=True,
       steps=[("Thickness", "Thickness moves the price most, because it sets how much concrete goes into each block. 60 mm costs least, then 80 mm, then 100 mm. Buy the thickness your load needs and no more: 60 mm for paths and light driveways, 80 mm for daily cars and colony roads, 100 mm for trucks and forklifts."),
              ("Shape and coverage", "Quotes come per block or per square foot. Always compare per square foot: a zig-zag block covers more ground than a rectangular one, so you need fewer of them (about 2.8 against 4.6 per sq ft)."),
              ("Colour and finish", "Grey blocks have no added pigment and are usually the lowest-priced. Red, yellow, black and other colours have pigment mixed into the top layer, which adds to the cost. Decorative faces such as slate, cobble, speckled and anti-skid cost more than plain blocks."),
              ("Quantity", "Larger orders usually cost less per block, because a full truckload spreads the delivery cost over more blocks. Builders paving a whole colony can ask for one quote that covers phased delivery."),
              ("Delivery distance and site access", "Our factory is in Mandideep, about 25 km from Bhopal. Sites in Bhopal, Mandideep and Obedullaganj are the shortest runs; Raisen, Sehore, Vidisha, Narmadapuram and Indore are further. Narrow lanes where a truck cannot reach the site add handling."),
              ("Supply and laying are separate", "The supply price covers the blocks and, if the quote says so, delivery to your site. Laying adds labour, sand, the stone sub-base, kerb stones and compaction, and depends on how much digging your site needs. When you compare quotes, compare supply with supply and laying with laying."),
              ("Watch out for very cheap blocks", "A block much cheaper than the rest may be thinner than stated, cured for too short a time or low in cement. Check the thickness with a tape, look for clean, sharp edges and even colour, and ask which strength grade it is made to."),
              ("Get an exact rate in one message", "Send the area in square feet, the block (or what will drive on it), thickness, colour, site location and when you need it. That is everything we need to quote. Use the enquiry form below or WhatsApp.")],
       faqs=[("What is the price of paver blocks per sq ft in Bhopal?", "It depends on thickness, shape, colour, finish, quantity and site location, so we quote for each order. Send those details and we reply with a quote."),
             ("Are grey paver blocks cheaper than coloured ones?", "Usually, yes. Grey blocks have no added pigment; red, yellow and black blocks carry the cost of the pigment in their top layer."),
             ("Is delivery included in the price?", "Give us the exact site location and ask for delivery to be shown in the quote. Check whether unloading is included too, so you can compare quotes on the same basis."),
             ("Where do your blocks come from?", SUPPLY_NOTE)],
       hi=dict(title="भोपाल में पेवर ब्लॉक का रेट कैसे तय होता है | सत्यम पेवर्स", h1="भोपाल में पेवर ब्लॉक का रेट किन बातों पर तय होता है",
               desc="भोपाल में पेवर ब्लॉक का रेट मोटाई, आकार, रंग, फ़िनिश, मात्रा और डिलीवरी पर निर्भर करता है। कोटेशन की तुलना कैसे करें और एक मैसेज में सही रेट कैसे पाएँ।",
               answer="भोपाल में पेवर ब्लॉक का रेट छह बातों पर तय होता है: मोटाई, आकार, रंग, सतह की फ़िनिश, मात्रा और साइट की दूरी। बिछाई (लेइंग) का ख़र्च सप्लाई से अलग होता है। अपना एरिया, ब्लॉक, मोटाई, रंग और साइट की जगह भेजिए, हम कोटेशन के साथ जवाब देंगे।",
               steps=[("मोटाई", "रेट पर सबसे ज़्यादा असर मोटाई का होता है, क्योंकि इसी से तय होता है कि हर ब्लॉक में कितना कंक्रीट लगेगा। 60 mm में सबसे कम लगता है, 80 mm में उससे ज़्यादा और 100 mm में सबसे ज़्यादा। उतनी ही मोटाई लें जितनी ज़रूरत है: पैदल रास्ते और हल्के ड्राइववे के लिए 60 mm, रोज़ की कारों और कॉलोनी की सड़कों के लिए 80 mm, ट्रक और फ़ोर्कलिफ़्ट के लिए 100 mm।"),
                      ("आकार और कवरेज", "रेट प्रति ब्लॉक या प्रति वर्ग फ़ुट बताया जाता है। तुलना हमेशा प्रति वर्ग फ़ुट करें: ज़िग-ज़ैग ब्लॉक रेक्टैंगुलर से ज़्यादा जगह ढकता है, इसलिए कम ब्लॉक लगते हैं (लगभग 2.8 बनाम 4.6 प्रति वर्ग फ़ुट)।"),
                      ("रंग और फ़िनिश", "ग्रे ब्लॉक में अलग से रंग नहीं मिलाया जाता, इसलिए वह आम तौर पर सबसे किफ़ायती होता है। लाल, पीले और काले ब्लॉक की ऊपरी परत में रंग मिलाया जाता है, जिससे क़ीमत बढ़ती है। स्लेट, कोबल, स्पेकल्ड और एंटी-स्किड जैसी डिज़ाइनर सतहें सादे ब्लॉक से महँगी होती हैं।"),
                      ("मात्रा", "बड़े ऑर्डर पर प्रति ब्लॉक ख़र्च आम तौर पर कम पड़ता है, क्योंकि पूरे ट्रक में डिलीवरी का ख़र्च ज़्यादा ब्लॉकों पर बँट जाता है। पूरी कॉलोनी बनाने वाले बिल्डर चरणों में डिलीवरी सहित एक ही कोटेशन माँग सकते हैं।"),
                      ("दूरी और साइट तक पहुँच", "हमारी फ़ैक्ट्री मंडीदीप में है, भोपाल से लगभग 25 किमी। भोपाल, मंडीदीप और ओबेदुल्लागंज सबसे पास हैं; रायसेन, सीहोर, विदिशा, नर्मदापुरम और इंदौर दूर हैं। जहाँ ट्रक साइट तक न पहुँच सके, वहाँ ढुलाई का ख़र्च बढ़ता है।"),
                      ("सप्लाई और बिछाई अलग हैं", "सप्लाई रेट में ब्लॉक आते हैं, और कोटेशन में लिखा हो तो साइट तक डिलीवरी भी। बिछाई में मज़दूरी, रेत, गिट्टी का बेस, कर्ब स्टोन और कॉम्पैक्शन जुड़ते हैं, जो आपकी साइट की खुदाई पर निर्भर हैं। कोटेशन मिलाते समय सप्लाई की तुलना सप्लाई से और बिछाई की बिछाई से करें।"),
                      ("बहुत सस्ते ब्लॉक से सावधान", "जो ब्लॉक बाक़ी से बहुत सस्ता हो, वह बताई गई मोटाई से पतला, कम दिन क्योरिंग वाला या कम सीमेंट वाला हो सकता है। टेप से मोटाई नापें, साफ़ और सीधे किनारे और एक जैसा रंग देखें, और पूछें कि ब्लॉक किस स्ट्रेंथ ग्रेड का है।"),
                      ("एक मैसेज में सही रेट", "एरिया (वर्ग फ़ुट), ब्लॉक (या उस पर क्या चलेगा), मोटाई, रंग, साइट की जगह और कब तक चाहिए — बस इतना भेजिए। नीचे दिया फ़ॉर्म या WhatsApp इस्तेमाल करें।")],
               faqs=[("भोपाल में पेवर ब्लॉक का रेट प्रति वर्ग फ़ुट क्या है?", "रेट मोटाई, आकार, रंग, फ़िनिश, मात्रा और साइट की जगह पर निर्भर है, इसलिए हम हर ऑर्डर के लिए अलग रेट देते हैं। यह जानकारी भेजिए, हम कोटेशन के साथ जवाब देंगे।"),
                     ("क्या ग्रे पेवर ब्लॉक रंगीन ब्लॉक से सस्ते होते हैं?", "आम तौर पर हाँ। ग्रे ब्लॉक में अलग से रंग नहीं मिलाया जाता; लाल, पीले और काले ब्लॉक में रंग का ख़र्च जुड़ता है।"),
                     ("क्या डिलीवरी रेट में शामिल है?", "साइट की सही जगह बताइए और कोटेशन में डिलीवरी अलग से दिखाने को कहिए। यह भी देखिए कि माल उतारने का ख़र्च शामिल है या नहीं, ताकि आप कोटेशन की बराबर तुलना कर सकें।"),
                     ("आपके ब्लॉक कहाँ से आते हैं?", HI_SUPPLY_NOTE)])),
  dict(slug="guides/60mm-vs-80mm-vs-100mm-paver-blocks", published="2026-11-12", title="60 vs 80 vs 100 mm Paver Blocks: Which to Use? | Satyam Pavers", h1="60 mm vs 80 mm vs 100 mm paver blocks",
       desc="Which paver block thickness do you need? 60 mm for paths and light driveways, 80 mm for cars and colony roads, 100 mm for trucks and forklifts, plus base depth.",
       answer="Use 60 mm paver blocks for footpaths, gardens, terraces and home driveways with light car use; 80 mm for daily cars, SUVs, colony roads and car parks; and 100 mm for buses, trucks, petrol pumps, factory yards and forklifts. The stone base under the block matters as much as its thickness.",
       howto=False,
       table=("Thickness at a glance", ["Thickness", "Use it for", "Strength grade", "Stone sub-base", "Dig depth (approx.)"],
              [["60 mm", "Footpaths, gardens, terraces, two-wheelers; also a home driveway with an occasional car, on a 200 mm base", "M30–M35", "100–150 mm", "190–240 mm"],
               ["80 mm", "Daily cars and SUVs, colony roads, car parks", "M35–M40", "200 mm", "about 310 mm"],
               ["100 mm", "Buses, trucks, petrol pumps, factory roads", "M40–M50", "250 mm", "about 380 mm"],
               ["100 mm, M50", "Forklifts, loading bays, heavy factory yards", "M50", "300 mm", "about 430 mm"]]),
       steps=[("Why thicker blocks carry more", "A thicker block is stiffer and locks deeper into its neighbours, so a wheel load spreads over a wider area of base instead of pushing single blocks down. That is why ruts show first on thin blocks under heavy wheels."),
              ("The base matters as much", "An 80 mm block on a poor base sinks sooner than a 60 mm block on a well-compacted one. Build the stone sub-base in compacted layers and fix kerbs at the edges; a thicker block will not rescue a weak base."),
              ("When to step up a size", "Go one thickness up if delivery trucks, water tankers or construction vehicles will use the floor even now and then, or where cars turn sharply in one spot, such as at a gate."),
              ("Which shapes come in which thickness", "Zig-zag, I-shape and rectangular blocks come in 60, 80 and 100 mm. Square, Combo 5 and diamond blocks come in 60 and 80 mm, and cosmic blocks in 60 mm. Decorative finishes such as slate, speckled and hexagon tiles are made for foot traffic.")],
       faqs=[("Is 60 mm paver block enough for cars?", "For a home driveway with light, slow car use on a good base, yes. For daily cars, SUVs or colony roads, use 80 mm."),
             ("Which thickness for a petrol pump or truck yard?", "100 mm, grade M40–M50, on a 250 mm compacted stone base. Use M50 on a 300 mm base where forklifts run. Container yards and ports need thicker, higher-grade blocks and an engineer's pavement design.")]),
  dict(slug="guides/paver-blocks-vs-tiles-vs-concrete-driveway", published="2026-11-12", title="Paver Blocks vs Concrete vs Tiles for a Driveway | Satyam Pavers", h1="Paver blocks vs concrete vs tiles for a driveway",
       desc="Paver blocks, a concrete slab, Kota stone or tiles for your driveway? Load, grip in the rain, drainage, cracks, repairs and looks compared for Indian homes.",
       answer="For a driveway that cars use every day, interlocking paver blocks are usually the best long-term choice: they carry car loads, let some rainwater through the joints, and can be repaired block by block. A concrete slab cracks across and has to be broken out to repair. Kota stone and ceramic or vitrified tiles suit covered porches with foot traffic; on an open driveway they get slippery in the rain and crack under wheels.",
       howto=False,
       table=("Side by side", ["", "Paver blocks", "Concrete slab", "Kota stone", "Ceramic / vitrified tiles"],
              [["Takes car loads", "Yes (60–80 mm)", "Yes, if reinforced", "Thin slabs crack", "Not made for cars"],
               ["Grip when wet", "Good; anti-skid face available", "Good if brushed", "Slippery when polished", "Slippery"],
               ["Rainwater", "Some drains through joints", "Runs off", "Runs off", "Runs off"],
               ["Cracks", "Joints take up movement", "Cracks across the slab", "Slabs crack", "Tiles crack and come loose"],
               ["Repairs", "Lift and re-lay the same blocks", "Break out and re-cast", "Replace the slab", "Replace tiles; hard to match"],
               ["Ready for cars", "As soon as compacted and jointed", "After curing, a week or more", "After the mortar sets", "After the mortar sets"],
               ["Look", "Many shapes, colours, patterns", "Plain grey", "Natural stone", "Many designs"]]),
       steps=[("When paver blocks are the right choice", "Anywhere cars drive, where pipes or cables run underneath, and where monsoon rain stands on the surface. Pavers also let you change the look later by re-laying in a new pattern."),
              ("When a concrete slab makes sense", "For a narrow utility strip or a trolley ramp where a perfectly smooth surface matters. Build it reinforced, with expansion joints, and cure it properly before use."),
              ("Kota stone and tiles", "Kota stone with a rough finish suits verandahs, steps and covered porches. Ceramic and vitrified tiles belong indoors and on covered porches; on an open driveway they get slippery in rain and crack under car wheels."),
              ("A mixed design works well", "A common plan for a house is 80 mm zig-zag or rectangular blocks on the driveway, paver tiles or Kota stone on the covered porch, and kerb stones along the edges.")],
       faqs=[("Are paver blocks cheaper than a concrete driveway?", "The first cost is often similar. Repairs are usually simpler with pavers, because a damaged patch is lifted and re-laid instead of breaking out the slab."),
             ("Can I use tiles on my driveway?", "Not on an open driveway that cars use. Tiles are slippery when wet and crack under wheels. Use 300 × 300 mm concrete paver tiles or Kota stone on a covered porch instead.")]),
]

# ---------- reference guides (task A14) ----------
# Data-led reference pages. Each has a quotable table, a drawn SVG diagram (FIGS below) and links to two products,
# one use page and the calculator. Section text is trusted HTML written here; "{root}" is replaced at build time.
# Standards are described as what the standard says, never as a claim about Satyam's own certification.
REF_PUBLISHED = "2026-11-18"
GUIDES += [
  dict(slug="guides/paver-block-sizes-weight-per-sq-ft", published=REF_PUBLISHED, ref=True, fig="sizes",
       title="Paver Block Size, Weight and Count per Sq Ft | Satyam Pavers", h1="Paver block sizes, weights and blocks per square foot",
       desc="Paver block sizes, approximate weights, and blocks per sq ft and per sq m for zig-zag, I-shape, rectangular, square and tiles, with a worked order example.",
       answer="One square foot takes about 4.6 rectangular paver blocks (200 × 100 mm), 2.8 zig-zag, 2.6 I-shape, 2.3 square (200 × 200 mm), 2.2 hexagon or 1.85 cosmic blocks. Weight depends mainly on thickness: a laid paver floor weighs roughly 13 kg per square foot at 60 mm, 17.5 kg at 80 mm and 22 kg at 100 mm.",
       howto=False,
       tables=[("Sizes, counts and weights", ["Block", "Size (L × W)", "Thickness", "Per sq ft", "Per sq m", "Approx. weight per block"],
                [["Rectangular", "200 × 100 mm", "60 / 80 / 100 mm", "4.6", "about 50", "2.8 / 3.8 / 4.7 kg"],
                 ["Zig-zag (uni)", "Depends on the mould", "60 / 80 / 100 mm", "2.8", "about 30", "4.7 / 6.2 / 7.8 kg"],
                 ["I-shape (Behaton)", "Depends on the mould", "60 / 80 / 100 mm", "2.6", "about 28", "5.0 / 6.7 / 8.4 kg"],
                 ["Square", "200 × 200 mm", "60 / 80 mm", "2.3", "about 25", "5.6 / 7.5 kg"],
                 ["Hexagon", "Depends on the mould", "60 / 80 mm", "2.2", "about 24", "6.0 / 7.9 kg"],
                 ["Cosmic", "Depends on the mould", "60 mm", "1.85", "about 20", "7.1 kg"],
                 ["Combo 5 Series", "Set of five sizes", "60 / 80 mm", "1 set per 2 sq ft", "about 5.4 sets", "varies by piece"],
                 ["Paver tile", "300 × 300 mm", "25 / 30 mm", "1.0", "about 11", "5.3 / 6.3 kg"]],
                "Counts are before wastage. The zig-zag, I-shape, hexagon and cosmic counts are from our own quotation sheet and change with the mould, so check the count on your quotation. Weights are worked out from the area each block covers and its thickness, at a typical concrete density of about 2,350 kg per cubic metre, and rounded; real blocks vary a little."),
               ("Weight of a laid paver floor", ["Block thickness", "Per sq ft", "Per sq m", "Per 1,000 sq ft"],
                [["60 mm", "about 13 kg", "about 140 kg", "about 13 tonnes"],
                 ["80 mm", "about 17.5 kg", "about 190 kg", "about 17.5 tonnes"],
                 ["100 mm", "about 22 kg", "about 235 kg", "about 22 tonnes"]],
                "Blocks only. Sand, the stone sub-base and kerbs are extra.")],
       sections=[
         ("How the counts are worked out", [
           "One square foot is about 92,900 square millimetres. Divide that by the area one block covers on the ground, including its share of the joint, and you get the count per square foot. Multiply the count per square foot by 10.76 to get the count per square metre.",
           "Shaped blocks are harder to count with a tape measure, because the outline is wavy and the same shape is cast in more than one size. A 225 × 112 mm zig-zag block, for example, works out at about 3.7 per square foot. The zig-zag blocks on our own quotation sheet are larger, at about 2.6 to 2.8 per square foot depending on the mould, so you need fewer of them. Take the count for a shaped block from its maker, and check it on the quotation.",
           "Rectangular, square and tile counts are simpler. A 200 × 100 mm block covers 0.02 square metres, so about 4.6 blocks fill a square foot and about 50 fill a square metre. A 200 × 200 mm square covers twice that, so the count halves."]),
         ("Weight: thickness matters more than shape", [
           "Paver blocks are dense concrete, roughly 2.3 to 2.4 tonnes per cubic metre. So the weight of a laid floor depends almost entirely on its thickness: about 13 kg per square foot at 60 mm, 17.5 kg at 80 mm and 22 kg at 100 mm, whichever shape you choose. The weights per block in the table are worked out the same way, from each block's area and thickness, and rounded.",
           "Treat these as planning figures. Real blocks have chamfered edges and small variations in mix, so actual weights differ a little from batch to batch. If weight is critical, for example paving on a roof terrace or on a slab over a basement, have a structural engineer check the slab first, and ask us to weigh sample blocks of the exact type you will order.",
           "Weight also shows up in labour. A 60 mm rectangular block is easy to lay one-handed all day; a 100 mm I-shape block at around 8 kg is not, and heavy-duty floors take longer to lay for the same area."]),
         ("A worked example", [
           "Say you are paving a 1,000 sq ft car park in 80 mm zig-zag blocks. At 2.8 blocks per square foot that is 2,800 blocks. Add 5% for cutting at kerbs and corners and the order is about 2,940 blocks, weighing roughly 18 tonnes. You will also need bedding sand, joint sand and kerb stones along every open edge.",
           "The same area in 80 mm rectangular blocks laid in herringbone takes 4,600 blocks plus 5%, about 4,830. The total weight is almost the same, because the floor is the same thickness, just cut into smaller pieces."]),
         ("Wastage and edges", [
           "Allow about 5% extra for a simple area with straight kerbs. Allow more where the outline has many corners, curves, manholes or trees to cut around, and for herringbone laid at 45°, where every edge block is cut. A few spare blocks from the same batch are also the easiest way to have matching replacements years later.",
           "Shaped blocks need cut pieces along straight kerbs. Rectangular blocks cut cleanly, which is one reason they are often used for borders even when the main floor is zig-zag or I-shape."]),
         ("Sand and kerbs to go with the blocks", [
           "Bedding sand is spread about 25–30 mm thick under the blocks. At 30 mm that is roughly 10 cubic feet of sand for every 100 square feet of paving, plus fine dry sand to fill the joints. Kerb stones are ordered by the running foot: measure every open edge that is not already held by a wall or an existing slab.",
           "The stone sub-base under the sand is usually the largest quantity of material on the job. Its depth depends on what will drive on the floor and on your soil; the <a class=\"link\" href=\"{root}guides/60mm-vs-80mm-vs-100mm-paver-blocks/\">thickness guide</a> and the <a class=\"link\" href=\"{root}guides/how-to-lay-paver-blocks/\">laying guide</a> give typical depths."]),
         ("Sizes vary between makers", [
           "Zig-zag, I-shape, hexagon and cosmic blocks are cast in more than one size, and blocks from two makers do not always fit each other. Buy one floor from one maker, and ideally from one batch, so the joints stay even and the colour matches.",
           "Diamond, slate, speckled, anti-skid and cobble pavers are listed on request because their sizes and counts depend on the mould. Ask the sales team for the count per square foot of the exact block before you work out an order, and confirm the final count for your layout before you buy."]),
         ("Let the calculator do the arithmetic", [
           "The <a class=\"link\" href=\"{root}tools/paver-calculator/\">paver calculator</a> takes your area in square feet or square metres, uses the count for the block you pick and adds 5% wastage. Use it for a first estimate, then send the result with your enquiry so the count can be checked against your layout."])],
       rel=dict(products=["zigzag", "rectangular"], use="parking-paver-blocks"),
       faqs=[("How many paver blocks are in one square metre?", "About 50 rectangular, 30 zig-zag, 28 I-shape or 25 square blocks, before adding about 5% for cutting at the edges."),
             ("How much does one paver block weigh?", "Roughly 2.8 kg for a 60 mm rectangular block, 6.2 kg for an 80 mm zig-zag block and 8.4 kg for a 100 mm I-shape block. Weight rises with thickness; the table lists each size."),
             ("How many blocks do I need for a 10 × 10 ft area?", "100 sq ft takes about 460 rectangular, 280 zig-zag or 260 I-shape blocks, plus about 5% for cuts.")]),

  dict(slug="guides/paver-block-grades-is-15658", published=REF_PUBLISHED, ref=True, fig="grades",
       title="Paver Block Grades and IS 15658 Explained | Satyam Pavers", h1="Paver block grades and IS 15658, explained in plain words",
       desc="What M30, M35, M40, M50 and M55 mean for paver blocks, the grade and minimum thickness IS 15658 suggests for each traffic type, and what to ask a supplier for.",
       answer="IS 15658 is the Indian Standard for precast concrete blocks for paving. It names five grades by compressive strength: M30, M35, M40, M50 and M55, meaning a specified strength of 30 to 55 N/mm² at 28 days. It suggests M30 for gardens, paths and other non-traffic areas, M35 for light traffic, M40 for medium traffic, M50 for heavy traffic and M55 for very heavy traffic.",
       howto=False,
       tables=[("Grades and traffic categories in IS 15658", ["Traffic category", "Typical places", "Grade", "Minimum block thickness"],
                [["Non-traffic", "Building premises, gardens and parks, domestic drives, paths and patios", "M30", "50 mm"],
                 ["Light traffic", "Pedestrian plazas, car parks, office driveways, housing colonies, residential roads, public footways", "M35", "60 mm"],
                 ["Medium traffic", "City streets, small and medium market roads, low-volume roads", "M40", "80 mm"],
                 ["Heavy traffic", "Bus terminals, industrial complexes, mandi yards, service stations, roads on expansive soil", "M50", "100 mm"],
                 ["Very heavy traffic", "Container yards, ports, mine access roads, airport pavements", "M55", "120 mm"]],
                "Our plain summary of the traffic table in the 2006 edition of IS 15658. The standard was revised in 2021 and the revision changed how the traffic categories are defined, so check the current edition from the Bureau of Indian Standards; an engineer sets the grade and thickness for each project.")],
       sections=[
         ("What IS 15658 is", [
           "IS 15658 is the Bureau of Indian Standards specification for precast concrete blocks for paving, first published in 2006 and revised in 2021. It sets out what the blocks are made of, the sizes and tolerances they must keep, how strong they must be, and how samples are taken and tested. Many tenders and project specifications for paver blocks refer to it.",
           "A companion document, IRC SP:63 from the Indian Roads Congress, gives guidelines for designing and building interlocking concrete block pavements: the base, the sand bed, the edges and the drainage. IS 15658 is about the block; IRC SP:63 is about the pavement the block goes into.",
           "This page is a plain reading of the standard for buyers. It is not a substitute for the published text, and it is not a statement that any particular block meets it."]),
         ("What M30, M35 and M40 mean", [
           "A grade is the letter M followed by a number. The number is the specified compressive strength of the block in newtons per square millimetre (N/mm², the same as megapascals) at 28 days. It is checked on a sample of blocks: the sample has to reach the grade on average, and the standard also limits how far any single block may fall short.",
           "The standard lists five grades: M30, M35, M40, M50 and M55. Strength is measured by crushing whole blocks in a testing machine, and the result is adjusted with correction factors for the block's thickness and its chamfered edges, so blocks of different shapes and thicknesses can be compared on the same basis.",
           "Concrete keeps gaining strength as it cures. A block taken straight off the production line has not reached its grade yet. That is why test results refer to 28 days, and why properly cured stock matters for floors that will take vehicles from the first day."]),
         ("Which grade for which traffic", [
           "The standard groups paved areas into five traffic categories and suggests a grade and a minimum thickness for each, as in the table above. Gardens, paths, patios and domestic drives sit at M30. Pedestrian plazas, car parks, residential roads and housing colonies sit at M35. City streets and market roads sit at M40. Bus terminals, industrial yards and roads on expansive soil sit at M50, and container yards and ports at M55. The categories are defined by the number of commercial vehicles a road carries over its design life, not just by the kind of place.",
           "These are suggestions for typical conditions, not a full design. Soft or expansive soil, frequent heavy vehicles, sharp turning and poor drainage all push the choice up. Our own suggestions by use follow the same pattern: 60 mm at M30 to M35 for paths and light driveways, 80 mm at M35 to M40 for cars and colony roads, and 100 mm at M40 to M50 for trucks, petrol pumps and factory yards. Container-yard duty, which the standard puts at M55 and at least 120 mm, needs an engineer's design."]),
         ("Grade, thickness and base work together", [
           "Grade describes the quality of the concrete. Thickness decides how stiff the block is and how deeply it locks into its neighbours. The stone sub-base under the sand carries the load down to the soil. A high-grade block on a thin, poorly compacted base will still sink; a lower grade on a well-built base can give long service under light traffic.",
           "For how a paved floor performs under vehicles, thickness and the base usually matter more than one step in grade. Grade matters more for the surface itself: a denser, stronger block wears better under steel wheels, dragging and heavy turning."]),
         ("Other things the standard covers", [
           "Strength is not the only requirement. IS 15658 also covers water absorption, which shows how dense and well-compacted the concrete is; abrasion resistance, which shows how the surface stands up to wear; and the sizes and tolerances of the block, so that joints stay even when the blocks are laid.",
           "Low water absorption is worth asking about in central India, where blocks are soaked through the monsoon and baked in May. A dense block resists surface wear and stays cleaner for longer."]),
         ("How to check what you are buying", [
           "Ask the supplier which grade the block is made to, and for a recent test report from an accredited laboratory for that product. Check that the report names the block type and thickness you are buying, and that strength is reported at 28 days or later.",
           "The ISI mark on paver blocks means the maker holds a Bureau of Indian Standards licence for that product. A block can be made to an IS 15658 grade without carrying the mark. If a supplier claims the mark, ask for the licence number; if they claim only a grade, ask for the test report.",
           "On site, measure the thickness with a tape, look for sharp, unbroken edges and an even face and colour, and check blocks from several pallets rather than one from the top. Our sales team can tell you the grade and thickness we suggest for your traffic, and answer questions about testing for your order."])],
       rel=dict(products=["ishape", "zigzag"], use="factory-yard-paver-blocks"),
       faqs=[("Which paver block grade is right for a house driveway?", "Light home driveways sit at the low end of the standard's table, around M30 to M35. For daily cars and SUVs we suggest 80 mm blocks at M35 to M40, which also copes with an occasional heavier vehicle."),
             ("Is M40 stronger than M35?", "Yes. An M40 block should reach a specified compressive strength of 40 N/mm² at 28 days, against 35 N/mm² for M35. Stronger concrete is usually also denser and wears better."),
             ("Does IS 15658 say how thick paver blocks should be?", "Yes, in outline. Its traffic table gives a minimum thickness next to each grade, from 50 mm for non-traffic areas to 120 mm for very heavy traffic, and the standard thicknesses are 60, 80, 100 and 120 mm. The final thickness for a project is part of the engineer's pavement design.")]),

  dict(slug="guides/kerb-stone-types", published=REF_PUBLISHED, ref=True, fig="kerbs",
       title="Kerb Stone Types and Where Each One Goes | Satyam Pavers", h1="Kerb stone types and where each one goes",
       desc="Barrier, mountable, flush, drop and curved kerb stones and drain channels: what each kerb does, where it goes on roads, driveways and gardens, and how it is set.",
       answer="Kerb stones hold the edge of a paved area and guide traffic and rainwater. Barrier kerbs stand tall to keep vehicles off footpaths and medians; mountable kerbs have a sloped face that wheels can climb; flush kerbs sit level with the paving to lock it in; drop kerbs lower the line at gates and ramps; and curved kerbs follow bends, roundabouts and tree rings.",
       howto=False,
       tables=[("Kerb types at a glance", ["Kerb type", "What it looks like", "Where it goes", "Watch for"],
                [["Barrier (upstand) kerb", "Tall, near-vertical face", "Road medians, islands, footpath edges along busier roads", "Not where vehicles must cross"],
                 ["Mountable kerb", "Lower, sloped or rounded face", "Colony roads, parking islands, the edge of a driveway apron", "Guides traffic without blocking it"],
                 ["Flush (edge) kerb", "Top level with the paving", "Driveways, courtyards, paths beside lawns", "Must sit in concrete: it is what holds the blocks in"],
                 ["Drop kerb", "Kerb that ramps down to road level", "Gates, driveway entries, wheelchair ramps, crossings", "Keep a fall so water does not run inside the gate"],
                 ["Curved (radius) kerb", "Made to a curve", "Roundabouts, bends, tree rings, garden beds", "Order to the radius; cut straight kerbs look jagged"],
                 ["Drain channel", "Shallow dished unit", "Along kerbs to carry rainwater to a drain", "Needs a steady fall along its length"],
                 ["Garden edging", "Small, low kerb", "Lawn and flower-bed borders", "Foot traffic only"]],
                "Profiles and sizes vary between makers. Send your layout to confirm which kerbs we can supply for it.")],
       sections=[
         ("Why every paver floor needs a kerb", [
           "Paver blocks stay in place because each one is wedged against its neighbours, with sand packed into the joints. That only works if the outside edge cannot move. Without a kerb, the edge row creeps outwards under wheels and rain, the joints open, and the floor starts to loosen from the edge inwards.",
           "So the kerb is not decoration. It is the frame that the whole floor pushes against, and it has to be stiffer than the paving: a kerb set on concrete, not just pressed into the soil. Kerbs go in before the sand bed is spread and the blocks are laid, so that the blocks are laid tight against a fixed line."]),
         ("Barrier and mountable kerbs on roads", [
           "A barrier kerb stands well above the road surface with a near-vertical face. It keeps vehicles off footpaths, medians and traffic islands, and forms a clear line for drainage along the road edge. Use it where you want to stop vehicles, not where they need to cross.",
           "A mountable kerb is lower, with a sloped or rounded face that a car wheel can climb slowly. It suits colony roads where cars turn into homes along the whole length, parking islands, and the edges of service roads. It still guides traffic and rainwater, but it does not block a vehicle that has to get past."]),
         ("Flush kerbs for driveways and courtyards", [
           "Inside a plot, the kerb usually sits level with the paving. A flush kerb holds a driveway or courtyard in place while leaving a smooth surface for cars, trolleys and lawnmowers to cross. It is the most common kerb on home driveways, along garden lawns and around paved courtyards in schools and temples.",
           "A contrasting colour of block laid as a border just inside a flush kerb marks the edge clearly at night and frames the paving."]),
         ("Drop kerbs and step-free access", [
           "Wherever people or vehicles cross a kerb line, drop the kerb to road level. At a gate this saves wheels and tyres; at pedestrian crossings and building entrances it gives a step-free route for wheelchairs, prams and delivery trolleys. Keep a slight fall at drop kerbs so that rainwater carries on along the road edge instead of turning in through the gate."]),
         ("Curved kerbs, tree rings and garden beds", [
           "Roundabouts, bends, cul-de-sac heads, tree rings and curved garden beds look best with kerbs made to a curve. Short straight kerbs cut and set round a curve leave a jagged, faceted edge and wider joints. Measure the radius of each curve when you order: a tight tree ring and a gentle road bend need different kerbs."]),
         ("How a kerb is set", [
           "Dig a trench along the edge, lay a bed of lean concrete in it, and set each kerb on the fresh bed to a string line at the right height and fall. Then pour a concrete haunch along the back of the kerb, on the side away from the paving, to stop it tipping outwards. Joints between kerbs are kept narrow and even.",
           "Give the concrete a few days to harden before the plate compactor runs alongside the kerb. A kerb knocked out of line while the concrete is green stays out of line, and the blocks next to it will show it."]),
         ("Kerbs and drainage", [
           "Kerbs also decide where rainwater goes. Plan the fall of the paving towards the kerb line and leave outlets or a channel to a drain at the low points. On black cotton soil, keeping water away from the ground under the paving matters even more; our <a class=\"link\" href=\"{root}guides/paving-black-cotton-soil-monsoon/\">black cotton soil guide</a> explains why."]),
         ("How to order kerbs", [
           "Kerbs are supplied by the running foot. Walk the site and measure the length of each type separately: barrier, mountable or flush along each edge, drop kerbs at each gate and crossing, and curved kerbs at each bend with its radius. Add a few spares for breakage and future repairs. Send the list with your block order and we will confirm what we can supply for it."])],
       rel=dict(products=["curved", "rectangular"], use="society-road-paver-blocks"),
       faqs=[("Do I need kerb stones for a home driveway?", "Yes, along every open edge that is not already held by a wall or an existing slab. Without a kerb the edge blocks spread under car wheels and the joints open."),
             ("What is the difference between a barrier kerb and a mountable kerb?", "A barrier kerb is tall with a near-vertical face to stop vehicles; a mountable kerb is lower with a sloped face so a wheel can climb it slowly. Use barrier kerbs at medians and islands, mountable kerbs along colony roads."),
             ("How are kerb stones measured and ordered?", "By the running foot. Measure each kerb type separately, note the radius of every curve, and add a few spares.")]),

  dict(slug="guides/uni-paver-vs-behaton-vs-rectangular", published=REF_PUBLISHED, ref=True, fig="interlock",
       title="Uni vs Behaton vs Rectangular Paver Blocks | Satyam Pavers", h1="Uni paver vs Behaton vs rectangular: which interlocks best",
       desc="Zig-zag (uni), I-shape (Behaton) and rectangular paver blocks compared: how each one interlocks, which laying pattern to use, and which suits each load.",
       answer="All three lock together once they are laid on a compacted base with sand-filled joints. Zig-zag (uni) blocks key into their neighbours on every face and resist turning and braking wheels; I-shape (Behaton) blocks key along their waisted sides and spread loads well in car parks and truck yards; rectangular blocks have straight faces and rely on the laying pattern, so lay them in herringbone wherever vehicles drive.",
       howto=False,
       tables=[("Side by side", ["", "Zig-zag (uni)", "I-shape (Behaton)", "Rectangular"],
                [["Size", "Depends on the mould", "Depends on the mould", "200 × 100 mm"],
                 ["Thickness", "60, 80, 100 mm", "60, 80, 100 mm", "60, 80, 100 mm"],
                 ["Blocks per sq ft", "about 2.8", "about 2.6", "about 4.6"],
                 ["Faces that key in", "All four", "The two waisted sides", "None: straight faces"],
                 ["Laying pattern", "Stretcher (rows)", "Stretcher (rows)", "Herringbone for vehicles; bond or basket weave for paths"],
                 ["Best for", "Driveways, parking, petrol pumps, yards", "Society roads, car parks, warehouses, truck yards", "Driveways in herringbone, paths, courtyards, borders"],
                 ["At straight edges", "Needs cut pieces", "Needs cut pieces", "Cuts cleanly"],
                 ["Look", "Wavy joint lines", "Bold, industrial", "Classic, many patterns"]])],
       sections=[
         ("Three kinds of interlock", [
           "Engineers describe block paving as locking together in three ways. Vertical interlock stops one block being pushed down past its neighbours; it comes from tight joints full of sand. Rotational interlock stops a block tipping when a wheel runs over one edge; it comes from block thickness and the support of the blocks around it. Horizontal interlock stops blocks creeping sideways under braking and turning wheels; it comes from the shape of the block and the laying pattern.",
           "Block shape mostly helps the third kind. Joint sand, compaction, thickness and firm edges give the first two, whatever the shape. That is why a floor of any shape fails if the base is weak or the joints are left half empty."]),
         ("Zig-zag (uni) blocks", [
           "The zig-zag block, sold in the trade as the uni paver, has wavy edges on every side. Each block keys into the blocks around it, so there is no straight joint for a wheel to push along. That makes it forgiving: laid in simple rows, it already resists braking and turning, which is why it is a common choice for home driveways, petrol pumps and parking.",
           "It comes in 60, 80 and 100 mm. The wavy joints also hide small differences in alignment, and a border in a second colour gives it a finished look."]),
         ("I-shape (Behaton) blocks", [
           "The I-shape block, known on site as the Behaton or dumbbell, has a waist on each long side. Laid in rows, each block's flanges sit in the waists of its neighbours, so the blocks key together along those faces and spread a wheel load over a wider area. It is a common choice for society roads, large car parks, warehouses and truck yards, usually at 80 or 100 mm.",
           "Its larger size means fewer blocks per square foot and faster laying on big areas. Like the zig-zag, it needs cut pieces along straight kerbs."]),
         ("Rectangular blocks and why herringbone matters", [
           "A rectangular block has straight faces, so it has no interlock of its own in plan. The laying pattern supplies it. In herringbone, laid at 45° or 90°, there is no straight joint running more than two blocks in any direction, so braking and turning wheels cannot push a row of blocks along. In running bond, the joints run straight along each row, and blocks can creep in that direction. Stack bond, with straight joints both ways, is for footpaths and decoration only.",
           "Laid in herringbone on a good base, rectangular blocks make a strong driveway or car park floor with a classic look. They are also the easiest shape for borders, bands and cut edges."]),
         ("What matters more than shape", [
           "Studies of block paving have generally found that herringbone performs better than stretcher bond under traffic, and that shaped interlocking blocks do somewhat better than plain rectangles laid in rows. They have also found that neither makes up for a weak base, open joints or loose edges. Choose the thickness for the load, build and compact the sub-base properly, set kerbs on concrete and fill the joints to the top.",
           "Strength is a separate question from shape. A block's strength comes from its concrete grade and thickness, which are the same choices for all three shapes; our <a class=\"link\" href=\"{root}guides/paver-block-grades-is-15658/\">grades guide</a> explains them."]),
         ("Choosing by load", [
           "For a home driveway, 60 mm zig-zag or rectangular in herringbone suits light use, and 80 mm suits daily cars and SUVs. For colony roads and car parks, 80 mm zig-zag or I-shape. For petrol pumps, bus stands and factory roads, 100 mm zig-zag or I-shape. For footpaths and courtyards, any of the three, with rectangular giving the most pattern choice.",
           "Do not mix shapes inside one field of paving: they do not fit each other and the joints will open. Use a second shape or colour only as a border or band, separated by a straight line of blocks or a flush kerb."])],
       rel=dict(products=["zigzag", "ishape"], use="parking-paver-blocks"),
       faqs=[("Is a uni paver the same as a zig-zag paver block?", "Yes. Uni paver is the trade name for the zig-zag block with wavy edges on all sides."),
             ("Is Behaton the same as I-shape or dumbbell?", "Yes. Behaton, I-shape and dumbbell are names for the same waisted block."),
             ("Which shape is strongest?", "Strength comes from the concrete grade and thickness, not the shape. Shape and laying pattern decide how well the floor resists blocks creeping under turning and braking wheels.")]),

  dict(slug="guides/interlocking-tiles-vs-paver-blocks", published="2026-11-20", ref=True,
       title="Interlocking Tiles vs Paver Blocks: What to Order | Satyam Pavers", h1="Interlocking tiles vs paver blocks: what to ask for",
       desc="In Bhopal, interlocking tiles usually means interlocking paver blocks. See how they differ from thin paver tiles, and what to ask for when you order.",
       answer="In Bhopal, \u201cinterlocking tiles\u201d almost always means interlocking paver blocks: solid concrete blocks, 60, 80 or 100 mm thick, laid dry on sand and locked together by their shape. Paver tiles are a different product: thin flat tiles, 25 or 30 mm thick, laid on mortar for foot traffic. Say what will drive or walk on the floor and we will name the right one.",
       howto=False,
       tables=[("What people ask for, and what it is", ["What you may hear", "What it is", "Thickness", "Laid on"],
                [["Interlocking tiles, interlocking blocks, pavers", "Interlocking paver blocks: zig-zag, I-shape, rectangular and others", "60, 80 or 100 mm", "Compacted stone base and a sand bed"],
                 ["Uni paver", "The zig-zag block with wavy edges on every side", "60, 80 or 100 mm", "Sand bed"],
                 ["Behaton, dumbbell", "The I-shape block with a waist on each long side", "60, 80 or 100 mm", "Sand bed"],
                 ["Paver tiles", "Thin flat concrete tiles, 300 \u00d7 300 mm", "25 or 30 mm", "Mortar over a slab or screed"],
                 ["Kerb stone", "Not a floor at all: the edge piece that holds the floor in", "Supplied by the running foot", "Concrete bed with a haunch"]],
                "Sizes are typical. Confirm the size and thickness for your order with our team.")],
       sections=[
         ("Why one product has two names", [
           "In everyday Bhopal speech the word \u201ctiles\u201d has stuck to paver blocks. A buyer who says \u201cinterlocking tiles\u201d is almost always describing a concrete block that locks into its neighbours, and a contractor or supplier will take it that way.",
           "The word matters because a real paver tile is a different thing. If \u201ctiles\u201d is taken literally, a driveway can end up quoted in 25 or 30 mm tiles that are meant for a terrace. Naming the use first avoids that."]),
         ("How to tell them apart", [
           "There are three easy checks. Thickness: interlocking blocks are 60 mm or more, while paver tiles are 25 or 30 mm. Bedding: blocks go on a sand bed over a compacted stone base, with dry sand brushed into the joints, while tiles go on a mortar bed over a slab, with mortar in the joints. Behaviour: the sand joints of a block floor let rainwater drain through, and the blocks can be lifted and re-laid when a pipe or cable needs work, while a mortared tile floor has to be broken out.",
           "Blocks take the weight of traffic by spreading it across many blocks locked together. Tiles rely on the slab beneath them, which is why they are meant for foot traffic. Our <a class=\"link\" href=\"{root}guides/uni-paver-vs-behaton-vs-rectangular/\">uni vs Behaton vs rectangular guide</a> shows how each block shape interlocks."]),
         ("Which one to order", [
           "For a driveway, car park, colony road, petrol pump or yard on open ground, order interlocking blocks: the <a class=\"link\" href=\"{root}products/zig-zag-paver-blocks/\">zig-zag (uni)</a> and <a class=\"link\" href=\"{root}products/i-shape-paver-blocks/\">I-shape (Behaton)</a> blocks are the usual choices, in 60 mm for light use, 80 mm for daily cars and 100 mm where trucks or forklifts run. Our <a class=\"link\" href=\"{root}guides/60mm-vs-80mm-vs-100mm-paver-blocks/\">thickness guide</a> explains the choice.",
           "To finish a terrace, a footpath or a building surround on a sound concrete slab, <a class=\"link\" href=\"{root}products/paver-tiles/\">paver tiles</a> can suit. For decorative walkways and courtyards with foot traffic, shapes such as <a class=\"link\" href=\"{root}products/diamond-paver-blocks/\">diamond</a>, <a class=\"link\" href=\"{root}products/cosmic-paver-blocks/\">cosmic</a> and <a class=\"link\" href=\"{root}products/hexagon-3d-paver-tiles/\">hexagon 3D tiles</a> are also available, and we confirm which suit your use. If you are comparing paving with a cast slab, read <a class=\"link\" href=\"{root}guides/paver-blocks-vs-tiles-vs-concrete-driveway/\">paver blocks vs tiles vs concrete</a>."]),
         ("Kerbs belong in the order too", [
           "Whatever you call the blocks, the edge has to hold them. Interlocking blocks stay locked only if the outer row cannot move, so <a class=\"link\" href=\"{root}products/kerb-stones/\">kerb stones</a> are set in concrete along every open edge before the blocks are laid. Add the running length of kerb to your enquiry, next to the area of blocks."]),
         ("What to put in your enquiry", [
           "You do not need the right trade name. Tell us the site location, the area in square feet, what will use the floor (people, cars, trucks or forklifts), the colour you like and the running length of kerb. We reply with the block and thickness we suggest. Use the <a class=\"link\" href=\"{root}tools/paver-calculator/\">paver block calculator</a> for a block count."])],
       rel=dict(products=["zigzag", "tiles"], use="paver-blocks-for-driveway"),
       faqs=[("Are interlocking tiles the same as paver blocks?", "In Bhopal the words are used for the same thing: interlocking paver blocks such as zig-zag (uni) and I-shape (Behaton). Thin paver tiles laid on mortar are a different product, meant mainly for foot traffic."),
             ("Can I use interlocking tiles for a driveway?", "Yes, if you mean interlocking paver blocks. For a home driveway use 60 or 80 mm blocks, and 100 mm where trucks or forklifts will run. Thin paver tiles are not meant for vehicles."),
             ("Do interlocking blocks need mortar?", "No. They are laid dry on a sand bed over a compacted stone base, and dry sand is brushed into the joints. Paver tiles are the product that goes on mortar."),
             ("Do you supply interlocking tiles in Bhopal?", "Yes. We supply interlocking paver blocks, paver tiles and kerb stones across Bhopal. Our sales office is in MP Nagar and our factory is in Mandideep, about 25 km away.")]),
  dict(slug="guides/paving-black-cotton-soil-monsoon", published=REF_PUBLISHED, ref=True, fig="soil",
       title="Paving on Black Cotton Soil and in the Monsoon | Satyam Pavers", h1="Paving on black cotton soil and through the monsoon in central India",
       desc="Why black cotton soil makes paver floors sink and heave, how a capping layer, drainage and kerbs protect them, and how to plan laying around the monsoon.",
       answer="Black cotton soil swells when wet and shrinks and cracks when dry, so paving laid straight on it rises, sinks and opens up. Remove the soft top soil, build a layer of non-expansive material such as good murrum with compacted stone over it, slope the surface to drains, hold every edge with kerbs, and lay outside the heaviest monsoon weeks.",
       howto=False,
       tables=[("Common problems and what prevents them", ["Problem", "Usual cause", "What prevents it"],
                [["Patches sink after the first monsoon", "Water reaches soft soil under a thin base", "Thicker granular layers, proper compaction, drainage"],
                 ["Surface heaves or waves", "Soil swelling unevenly as its moisture changes", "A capping layer of non-expansive material; keep water away from the soil"],
                 ["Joint sand washes out", "Fast run-off over joints that were never filled", "Proper fall, full joints, a top-up after the rains"],
                 ["Edges spread", "No kerb, or a kerb set on bare soil", "Kerbs set on a concrete bed with a haunch"],
                 ["Water stands on the surface", "A flat surface or one that falls the wrong way", "A fall of about 1 in 60 towards drains"],
                 ["Weeds and moss in joints", "Damp, shaded joints with gaps", "Full joints and good drainage"]])],
       sections=[
         ("What black cotton soil is", [
           "Black cotton soil is a dark, clay-rich soil found across much of the Deccan and the Malwa plateau, including large areas of Madhya Pradesh around Bhopal. It gets its name from cotton farming, which it suits well. Its clay swells when it takes up water and shrinks when it dries. In summer it opens into wide, deep cracks; in the monsoon it turns sticky and soft and loses much of its strength.",
           "That movement is what damages paving. A floor laid straight on black cotton soil is lifted in one place and dropped in another every year, so blocks sink in patches, the surface waves, and joints open up."]),
         ("Test the soil before you design", [
           "If you dig and find dark, sticky soil that cracks into blocks when dry, treat it as expansive until a test says otherwise. A soil laboratory can measure how much it swells, for example with the free swell index test, and its plasticity. For roads, car parks and large yards, an engineer should use those results to decide how much soil to remove and how thick the layers above it should be.",
           "For a small home driveway, the same principles apply on a smaller scale: dig out the soft top layer, do not lay the sand bed on soil, and get the water away."]),
         ("Building the layers", [
           "Strip the top soil and any loose or organic material, and compact the soil underneath at a sensible moisture: not bone dry, not waterlogged. Over it, lay a capping layer of non-expansive granular material such as good murrum, compacted in layers. A geotextile sheet between the soil and the stone is often used to stop the clay working up into the base.",
           "Then build the stone sub-base (GSB or WMM) in compacted layers, as on any paver floor, but expect it to be thicker than on firm ground. Spread 25–30 mm of coarse sand, lay the blocks and compact them. Never use extra sand to make up levels: a thick sand bed moves under load. Fix all levels in the stone layers.",
           "Kerbs matter more here than anywhere. Set them on a concrete bed with a haunch behind, so the edge cannot drift as the soil moves."]),
         ("Drainage is the real cure", [
           "Black cotton soil only swells if water reaches it. So the most important design decision is where the rain goes. Give the paving a fall of about 1 in 60 towards a drain or a channel at the low edge. Do not let roof downpipes discharge onto the edge of the paving or into the ground beside it. Where the sub-base could hold water, give it a way out at the low edge so it does not sit soaked through the monsoon.",
           "Joint sand helps too. Full joints let little water through; empty joints let rain run straight into the sand bed and down to the soil."]),
         ("Planning around the monsoon", [
           "In central Madhya Pradesh the south-west monsoon usually arrives in the second half of June and withdraws by late September or early October, with July and August the wettest months. The safest window for paving is from October to early June. Aim to finish the base and the paving a few weeks before the rains, so the floor is compacted and the joints are full before the first heavy storm.",
           "If you have to work during the monsoon: keep the sand stock under a tarpaulin, do not compact a base when the soil under it is waterlogged, do not lay blocks on a wet, slumped sand bed, lay and compact only as much as you can joint the same day, and brush in joint sand in a dry spell. Stop when the site is ponding and restart when it drains."]),
         ("After the first monsoon", [
           "Walk the floor after the rains. Top up joint sand where it has washed out, and lift and re-lay any patch that has dipped, adding sand under it to bring it back to level. Our <a class=\"link\" href=\"{root}guides/paver-block-maintenance/\">care and maintenance guide</a> covers the details. A paver floor can be repaired this way block by block, which is one reason it suits ground that moves; a concrete slab on the same soil tends to crack and has to be broken out."])],
       rel=dict(products=["zigzag", "curved"], use="society-road-paver-blocks"),
       faqs=[("Can paver blocks be laid directly on black cotton soil?", "No. Remove the soft top soil and build a compacted layer of non-expansive material and a stone sub-base first. The sand bed and blocks go on top of those, never on the soil itself."),
             ("What is the best time of year to lay paver blocks in Bhopal?", "From October to early June, finishing a few weeks before the monsoon arrives so the joints are full before the first heavy rain."),
             ("Why did my paver driveway sink after the rains?", "Usually because water reached soft soil under a thin base, or the joints were never filled. Lift the dipped area, check the base and drainage, add sand and re-lay the same blocks.")]),

  dict(slug="guides/paver-blocks-vs-cc-road", published=REF_PUBLISHED, ref=True, fig="road",
       title="Paver Blocks vs CC Road for Colony Roads | Satyam Pavers", h1="Paver blocks vs a cement-concrete road for colony roads",
       desc="Interlocking paver blocks or a cement-concrete (CC) road for a housing colony? Curing time, drainage, pipe and cable repairs, cracks, ride and upkeep compared.",
       answer="For the internal roads of a housing colony, where traffic is slow and pipes and cables run under the road, paver blocks are often the more practical choice: the road can be used as soon as it is compacted, and any patch can be lifted and re-laid. A cement-concrete (CC) road gives a smoother ride for faster through-traffic, but it needs weeks of curing and leaves a visible patch wherever it is cut.",
       howto=False,
       tables=[("Paver road and CC road compared", ["", "Paver block road", "CC road"],
                [["Build-up", "80 mm blocks (100 mm for heavy trucks) on 25–30 mm sand over a compacted stone sub-base, with kerbs", "Concrete slab on a prepared base, with joints cut or formed at intervals"],
                 ["Open to traffic", "As soon as compacted and jointed", "After the concrete has cured, usually a few weeks"],
                 ["Pipe and cable work", "Lift the blocks, repair, re-lay the same blocks", "Cut the concrete, repair, patch: the patch shows"],
                 ["Cracking", "Joints take up small movements", "Can crack if the base, joints or curing are poor"],
                 ["Settlement", "Shows as a dip; re-level that patch", "Slab may crack or rock; break out and re-cast"],
                 ["Rain", "Needs a fall and drains; some water enters joints", "Needs a fall and drains; water runs off"],
                 ["Ride", "Fine at colony speeds; slight joint texture", "Smooth"],
                 ["Markings", "Coloured blocks for parking, crossings and edges", "Paint, which wears"],
                 ["Building in phases", "Easy to extend and match", "New concrete joins old with a joint"],
                 ["Upkeep", "Top up joint sand; re-lay sunken patches", "Reseal joints; repair cracks"]])],
       sections=[
         ("What a colony road has to do", [
           "The internal roads of a housing colony carry slow cars, two-wheelers and people on foot, with an occasional heavier vehicle: a water tanker, a garbage truck, a furniture lorry, and during construction, trucks of building material. Under them run water lines, sewers, cables and gas pipes, and new connections are needed for years as plots are built. Colonies are also often built in phases, with roads extended as each phase opens.",
           "Those needs, rather than a general rule, decide between pavers and concrete."]),
         ("Where paver blocks come out ahead", [
           "Utility work is the biggest difference. When a pipe or cable under a paver road needs work, the blocks are lifted, the job is done, the base is made good and the same blocks go back. There is no patch. On a CC road, the concrete is cut and broken out, and the repair shows as a patch that rarely matches and often cracks at its edges.",
           "A paver road is also ready as soon as it is compacted and jointed, section by section, while a CC road has to be closed while the concrete cures. Paver roads take small ground movements at thousands of joints instead of cracking, which suits the expansive black cotton soils around Bhopal when the base and drainage are built properly. Coloured blocks mark parking bays, speed tables, crossings and edges permanently.",
           "Interlocking block paving for streets is covered by Indian Roads Congress guidance (IRC SP:63), and residential streets and colony roads sit in the light-traffic group of the IS 15658 block standard."]),
         ("Where a CC road comes out ahead", [
           "A well-built CC road gives a smooth, quiet ride and suits roads with faster or heavier through-traffic, such as the main approach road into a large township. It sheds water quickly and needs little routine care when its joints are kept sealed. Where nothing is expected to be dug up and the road carries steady through-traffic, an engineer may well choose concrete or bitumen for that stretch.",
           "Many colonies use both: a concrete or bitumen main road, with paver blocks on internal lanes, parking areas, footpaths and around the clubhouse."]),
         ("Designing a paver colony road", [
           "Use 80 mm blocks for colony roads with cars and occasional tankers, and 100 mm where heavy trucks will run regularly. Zig-zag or I-shape blocks laid in rows, or rectangular blocks in herringbone, all suit vehicle traffic. Build the stone sub-base in compacted layers, set kerbs on concrete along both edges, give the road a camber or cross-fall to drains, and fill every joint.",
           "Lay ducts and pipe crossings before paving wherever you can, so later connections need the minimum of lifting. On slopes, a concrete beam across the road at intervals helps hold the paving in place."]),
         ("Building it", [
           "The usual order is: drains and ducts, then the sub-base, then kerbs on both sides, then the sand bed and blocks, then compaction and joint sand. Each section can open to traffic as soon as it is compacted and jointed, so a long road can stay in use while the next stretch is being laid. Our <a class=\"link\" href=\"{root}guides/how-to-lay-paver-blocks/\">laying guide</a> gives the steps and typical depths."]),
         ("Looking after it", [
           "A paver road needs its joint sand topped up after the first monsoon and then from time to time, and any patch that dips lifted and re-laid. Keep a stock of spare blocks from the original batch for repairs. Done this way, the road can be kept in good shape for many years without breaking any of it out."])],
       rel=dict(products=["zigzag", "ishape"], use="society-road-paver-blocks"),
       faqs=[("Which is better for a colony road, paver blocks or CC?", "For slow internal roads with pipes and cables underneath, paver blocks are usually more practical because they open at once and can be lifted and re-laid. For a main road with faster through-traffic, a CC road gives a smoother ride."),
             ("What thickness of paver block is used for colony roads?", "80 mm for cars and occasional tankers, 100 mm where heavy trucks run regularly, on a compacted stone sub-base with kerbs on both sides."),
             ("How soon can a paver road be used?", "As soon as each section is compacted and its joints are filled with sand. There is no curing time to wait for.")]),
]

NEW_PUBLISHED = "2026-11-24"
GUIDES += [
  dict(slug="guides/paver-block-patterns-herringbone-running-bond-basket-weave", published=NEW_PUBLISHED, ref=True,
       title="Paver Patterns: Herringbone, Running Bond, Basket | Satyam Pavers", h1="Paver block patterns: herringbone, running bond and basket weave",
       desc="Which paver laying pattern for which job? Herringbone, running bond, basket weave, stack bond and grid compared for traffic strength and the blocks that suit them.",
       answer="Herringbone is the strongest pattern under cars and turning wheels, so use it on driveways and car parks. Running bond suits paths and light-traffic areas, basket weave and grid suit courtyards and terraces, and stack bond is for foot traffic only. Our rectangular blocks can be laid in herringbone, running bond, basket weave or stack bond.",
       howto=False,
       tables=[("Patterns at a glance", ["Pattern", "Best for", "Strength under traffic", "Our blocks that suit it"],
                [["Herringbone", "Driveways, car parks, any floor where wheels turn or brake", "Highest: the zig-zag joints lock blocks against sliding", "Rectangular"],
                 ["Running bond", "Footpaths, garden paths, porches, light driveways", "Good for foot and light traffic", "Rectangular"],
                 ["Basket weave", "Courtyards, patios, decorative areas", "Foot traffic and occasional light loads", "Rectangular"],
                 ["Stack bond", "Terraces and plain decorative areas with foot traffic", "Lowest: straight joints run both ways", "Rectangular"],
                 ["Stretcher rows (interlocking shapes)", "Driveways, colony roads, car parks, yards", "High: the block shape locks it on every side", "Zig-zag, I-shape"],
                 ["Grid or staggered", "Courtyards, terraces, lobbies, garden paths", "Foot traffic and light loads", "Square, speckled finish, slate finish, anti-skid, paver tiles"],
                 ["Diamond, honeycomb or random layouts", "Entrances, plazas, parks, decorative courtyards", "Foot traffic and light loads", "Diamond, hexagon, cosmic, Combo 5, cobble"]],
                "Strength notes are general laying practice. The load a floor takes depends mainly on block thickness, grade and the base under it. Confirm the block and pattern for your site with our team.")],
       sections=[
         ("Why the pattern matters", [
           "A paver floor carries load because each block is held by its neighbours. When a wheel brakes or turns, it pushes the blocks sideways, and the floor holds only if the joints stop them from sliding past each other. The pattern decides how well the joints do that job.",
           "Pattern is not a replacement for thickness or a good base. A well-laid pattern on a weak base still sinks. Use the pattern to match the way the floor will be used, and use the <a class=\"link\" href=\"{root}guides/60mm-vs-80mm-vs-100mm-paver-blocks/\">thickness guide</a> to choose the block."]),
         ("Herringbone: for wheels", [
           "In herringbone, rectangular blocks meet at right angles in a zig-zag line, so no joint runs straight for long in any direction. A braking or turning wheel cannot push a whole row along. This is why herringbone is the usual choice for driveways and car parks, and it is the pattern we suggest for rectangular blocks where cars turn.",
           "It can be laid at 90° to the kerb or at 45°. The 45° version is the more decorative and the more tiring to lay, because every block along the kerb has to be cut. Because of that cutting, allow extra blocks for herringbone laid at 45°."]),
         ("Running bond: simple and quick", [
           "Running bond lays the blocks in straight rows with each row offset by half a block, like brickwork. It is quick to lay and needs few cuts. Its joints run straight in one direction, so it is best where wheel loads are light, such as footpaths, garden paths, porches and entrances. Lay the rows across the direction of travel, not along it, where an occasional vehicle will cross."]),
         ("Basket weave and stack bond: for looks", [
           "Basket weave sets pairs of rectangular blocks alternately across and along, giving a woven look suited to courtyards and patios. Stack bond lines every block up in a plain grid with joints running straight both ways. It looks neat and modern, but it gives the least resistance to sliding, so keep it to terraces and walkways that see only people on foot."]),
         ("Interlocking shapes lock themselves", [
           "Zig-zag (uni) and I-shape (Behaton) blocks are shaped to lock into their neighbours on every side, and they are laid in straight rows rather than in a named pattern. That is why they are the usual choice for colony roads, parking areas and yards where wheels turn and brake. The <a class=\"link\" href=\"{root}guides/uni-paver-vs-behaton-vs-rectangular/\">uni vs Behaton vs rectangular guide</a> shows how each shape locks.",
           "Do not mix shapes inside one field of paving: they do not fit each other. Use a second shape or colour only as a border or band."]),
         ("Decorative layouts", [
           "Square blocks and speckled finish blocks go in a grid or staggered layout. Diamond blocks lock edge to edge in a lattice, and two colours in alternate rows make a bold pattern for entrances and plazas. Hexagon tiles form a honeycomb for walkways and parks, cosmic blocks lock in flowing rows, cobbles go in random rows or fan arcs, and the Combo 5 set is laid as a random modular mix. These are made for foot traffic and light loads; ask us before using one on a driveway."]),
         ("Choosing in four questions", [
           "What drives on it? If cars turn or brake, choose herringbone with rectangular blocks, or a zig-zag or I-shape block. If it is feet only, any pattern will do. How much cutting can you accept? Running bond and stretcher rows cut least; herringbone at 45° cuts most. What look do you want? Basket weave and stack bond read as calm and formal; herringbone reads as busy and traditional. Is there a kerb on every open edge? Whatever the pattern, the outer row must be held, so fix <a class=\"link\" href=\"{root}products/kerb-stones/\">kerb stones</a> before laying."]),
         ("Try patterns before you order", [
           "The product pages show a pattern preview of each range in grey, red, yellow and orange, and the <a class=\"link\" href=\"{root}tools/paver-calculator/\">paver calculator</a> gives a block count for the area. Send your plan with an enquiry and we will confirm the pattern and block for your use."])],
       rel=dict(products=["rectangular", "zigzag"], use="paver-blocks-for-driveway"),
       faqs=[("Which paver pattern is strongest for a driveway?", "Herringbone. Its zig-zag joints lock the blocks against braking and turning wheels. Interlocking zig-zag and I-shape blocks laid in rows are the other strong option."),
             ("Can I lay rectangular blocks in running bond on a driveway?", "For light, slow car use on a good base, yes, with the rows laid across the direction of travel. Where cars turn, herringbone is the safer choice."),
             ("Which pattern needs the fewest cuts?", "Running bond and straight rows of interlocking blocks. Herringbone laid at 45° needs the most cutting along the edges."),
             ("Which of your blocks can be laid in herringbone?", "Rectangular blocks, which come in 60, 80 and 100 mm. Zig-zag and I-shape blocks are laid in rows because their shape does the locking.")]),

  dict(slug="guides/how-many-paver-blocks-do-i-need", published=NEW_PUBLISHED,
       title="How Many Paver Blocks Do I Need? Count Guide | Satyam Pavers", h1="How many paver blocks do I need?",
       desc="Work out how many paver blocks your area needs: measure it, use blocks per square foot, add cuts allowance, count kerb running feet and use the calculator.",
       answer="Measure the area in square feet, multiply by the blocks per square foot for your block (about 4.6 rectangular, 2.8 zig-zag, 2.6 I-shape, 2.3 square, 1 tile), then add about 5% for cuts; common practice is 5 to 10%. Measure the open edges in running feet for kerb stones. The paver calculator does this for you.",
       howto=False,
       steps=[("Measure the area", "Measure the length and width of each part in feet and multiply to get square feet. Split an L-shape or an odd plan into rectangles, measure each and add them. For a circle, multiply the radius by itself and then by 3.14. Subtract areas that will not be paved, such as a planter, a tree pit or a manhole you will not pave over."),
              ("Use blocks per square foot", "Each block covers a known area, so the count comes from the area. Typical counts are about 4.6 for a 200 × 100 mm rectangular block, 2.8 for a zig-zag, 2.6 for an I-shape, 2.3 for a 200 × 200 mm square, 2.2 for a hexagon, 1.85 for a cosmic block and 1 for a 300 × 300 mm paver tile. A Combo 5 set covers about 2 square feet. Multiply your area by the figure for your block."),
              ("Add an allowance for cuts", "Blocks along kerbs, corners, curves and manholes have to be cut, and a few break. Adding about 5% is common practice for a plain area with straight edges; allow 7 to 10% for curves, many corners or herringbone laid at 45°. Order the spare blocks with the main batch so the colour matches if you need them later."),
              ("Count the kerb in running feet", "Walk every open edge of the paving that is not already held by a wall or a slab and add up the lengths in feet. That is the running length of kerb stones to order. Add a little for curves and cut corners."),
              ("Do not forget sand and base", "Bedding sand is spread about 25 to 30 mm thick, plus fine dry sand for the joints, and a compacted stone sub-base sits below it. The base depth depends on the load and your soil; see the laying guide."),
              ("Check with the calculator", "Enter your area and block in the paver calculator to see the block count with wastage, then send it with your enquiry. We confirm the count against your layout before you buy.")],
       tables=[("Blocks per area, before cuts", ["Block", "Size", "Per sq ft", "Per sq m", "For 100 sq ft"],
                [["Rectangular", "200 × 100 mm", "4.6", "about 50", "about 460"],
                 ["Zig-zag (uni)", "Depends on the mould", "2.8", "about 30", "about 280"],
                 ["I-shape (Behaton)", "Depends on the mould", "2.6", "about 28", "about 260"],
                 ["Square", "200 × 200 mm", "2.3", "about 25", "about 230"],
                 ["Hexagon", "Depends on the mould", "2.2", "about 24", "about 220"],
                 ["Cosmic", "Depends on the mould", "1.85", "about 20", "about 185"],
                 ["Paver tile", "300 × 300 mm", "1.0", "about 11", "about 100"]],
                "The zig-zag, I-shape, hexagon and cosmic counts are from our own quotation sheet and change with the mould. Diamond, slate, speckled, anti-skid and cobble pavers are counted from the mould too, so ask for the count of the exact block.")],
       sections=[
         ("A worked example", [
           "A courtyard 20 ft by 30 ft is 600 sq ft. In rectangular blocks that is 600 × 4.6 = 2,760 blocks; adding 5% gives about 2,900. In zig-zag blocks it is 600 × 2.8 = 1,680; adding 5% gives about 1,770. If the courtyard has curves and you allow 10%, the rectangular order becomes about 3,040.",
           "If one 30 ft side meets the house wall, the open edges are the other 30 ft side and the two 20 ft sides: 70 running feet of kerb stones. The same area in two parts, say a 20 × 20 ft courtyard and a 10 × 20 ft side path, adds up to the same 600 sq ft."]),
         ("Square feet and square metres", [
           "One square metre is 10.76 square feet. If your plan is in metres, multiply the metre figure by 10.76 to get square feet, or use the per sq m counts in the table. One metre is about 3.28 feet when you convert kerb lengths."]),
         ("Round up and order together", [
           "Always round the count up, never down. Order the whole quantity together, with the spares, because a block from a later batch can differ a little in shade. Keep a few spare blocks aside after laying: they are the easiest way to repair a sunken patch or a pipe cut years later."]),
         ("Related guides", [
           "The <a class=\"link\" href=\"{root}guides/paver-block-sizes-weight-per-sq-ft/\">sizes and weights guide</a> shows how each count is worked out, and the <a class=\"link\" href=\"{root}guides/how-to-lay-paver-blocks/\">laying guide</a> covers the base, sand bed and kerbs. For a first estimate, use the <a class=\"link\" href=\"{root}tools/paver-calculator/\">paver block calculator</a>."])],
       rel=dict(products=["rectangular", "zigzag"], use="parking-paver-blocks"),
       faqs=[("How many paver blocks are in one square foot?", "About 4.6 rectangular, 2.8 zig-zag, 2.6 I-shape or 2.3 square blocks, and 1 paver tile, before adding about 5% for cuts."),
             ("How much extra should I order for cutting?", "About 5% is common practice for a plain area with straight edges. Allow 7 to 10% for curves, many corners or herringbone laid at 45°."),
             ("How do I measure for kerb stones?", "Measure every open edge of the paving that is not held by a wall or slab, in running feet, and add them. Kerb stones are supplied by the running foot."),
             ("How do I find the area of an L-shaped plot?", "Split it into two rectangles, find the area of each in square feet and add them.")]),

  dict(slug="guides/paver-block-quality-checks-before-buying", published=NEW_PUBLISHED,
       title="Paver Block Quality Checks to Do Before Buying | Satyam Pavers", h1="Paver block quality checks to do before you buy",
       desc="Simple on-site checks for paver blocks: size and thickness, sharp edges, cracks, colour match, curing, and how to ask for a test report to IS 15658.",
       answer="Before you accept paver blocks, measure a few for size and thickness, look for cracks and chipped corners, check that edges are sharp and the colour is even, and ask how long they were cured. Ask the maker for a test report against IS 15658 for the grade you are buying. These checks take minutes and catch most problems.",
       howto=False,
       steps=[("Size and thickness", "Measure ten blocks from different stacks with a tape or a vernier gauge. Length, width and thickness should be the same from block to block and match what was quoted. Uneven blocks leave rocking joints and an uneven floor."),
              ("Sharp edges and clean faces", "The arrises, which are the edges and corners, should be clean and sharp, with no chipped corners or crumbling. The face should be even, without honeycombed holes or loose, dusty grains."),
              ("Cracks and the ring test", "Look for hairline cracks across the face. Tap a block with a hammer or against another block: a sound block rings with a clear note, while a dull thud can point to a crack or a weak mix."),
              ("Colour consistency", "Look at blocks from several stacks in daylight. The colour should be part of the concrete, not paint on top: the side of a block shows how deep the coloured layer goes. Slight differences between batches are normal, so order the blocks for one floor together and mix blocks from several stacks as you lay."),
              ("Weight and density", "Blocks of the same size should feel the same weight in your hand. A block that feels light for its size may be low in cement or poorly compacted."),
              ("Curing", "Ask how long the blocks were cured. Fresh blocks that are not fully cured are weaker and chip easily when handled. Blocks should be stacked and cured before they leave the yard, not delivered straight from the machine."),
              ("Ask for a test report", "IS 15658 is the Indian standard for precast concrete blocks for paving, and it sets grades and test methods for strength and water absorption. Ask the maker for a test report for the grade and thickness you are ordering, and check that it names the product and the date."),
              ("Check the delivery", "Check the count and the thickness on arrival, before unloading the full truck, and keep a few blocks aside as a sample. Raise any problem the same day.")],
       sections=[
         ("Why a quick check is worth it", [
           "A paver floor is only as good as its weakest blocks. Thin, cracked or poorly cured blocks wear, chip and sink first, and once they are laid, replacing them means lifting the floor. A few minutes with a tape at delivery costs far less than a repair later."]),
         ("Be wary of very cheap offers", [
           "A block priced well below the rest is often thinner than stated, cured too briefly or low in cement. Compare the same thickness and grade, and compare what each supplier will show you in writing. Our <a class=\"link\" href=\"{root}guides/paver-block-price-bhopal/\">price guide</a> explains what decides the cost, and the <a class=\"link\" href=\"{root}guides/paver-block-grades-is-15658/\">grades guide</a> explains what IS 15658 grades mean."]),
         ("What a test report does and does not tell you", [
           "A test report shows the results of tests on a sample of blocks from one batch. It is useful evidence of what that batch can do, but it does not replace your own checks on the blocks that arrive at your site. Ask who tested the sample, when, and for which grade, and match the report to the block you are buying."]),
         ("Visit and compare", [
           "If you can, see the blocks before you order. You are welcome to visit our sales office in MP Nagar, Bhopal, or the factory in Mandideep to compare blocks, finishes and colours. Send an enquiry first, so we can fix a time and tell you what you can see."])],
       rel=dict(products=["zigzag", "rectangular"], use="paver-blocks-for-driveway"),
       faqs=[("How can I check the thickness of paver blocks?", "Measure several blocks from different stacks with a tape or vernier gauge. The thickness should match what was quoted and be the same from block to block."),
             ("How can I tell if a paver block is cracked?", "Look for hairline cracks on the face and tap the block: a sound block rings, while a dull thud can mean a crack or a weak mix."),
             ("What is IS 15658?", "It is the Indian standard for precast concrete blocks for paving. It sets grades and test methods, including strength and water absorption."),
             ("Should paver colour be the same in every block?", "It should be even across the face of each block. Slight shade differences between batches are normal, so order the whole quantity together and mix blocks from several stacks as you lay.")]),

  dict(slug="guides/choosing-paver-block-colours", published=NEW_PUBLISHED,
       title="Choosing Paver Block Colours: Grey, Red, Yellow | Satyam Pavers", h1="Choosing paver block colours",
       desc="How to pick paver block colours: grey, red, yellow, orange, black and beige by range, sun, heat and dirt, plus coloured bands for parking and campus markings.",
       answer="Most of our paver ranges come in grey, red, yellow and orange. Zig-zag, slate finish and anti-skid blocks also come in black, cobble pavers in beige and black, and paver tiles in black and brown. Lighter colours stay cooler in the sun, darker ones hide dirt, and a second colour laid as bands is a durable way to mark parking bays and campus paths.",
       howto=False,
       tables=[("Colours by range", ["Range", "Colours"],
                [["Rectangular, I-shape, square, Combo 5", "Grey, red, yellow, orange"],
                 ["Zig-zag (uni)", "Grey, red, yellow, orange, black"],
                 ["Diamond, cosmic, hexagon tiles, speckled finish, kerb stones", "Grey, red, yellow, orange"],
                 ["Slate finish, anti-skid", "Grey, red, yellow, orange, black"],
                 ["Cobble stone", "Grey, red, yellow, orange, beige, black"],
                 ["Paver tiles", "Grey, red, yellow, orange, black, brown"]],
                "Each product page lists its colours. Real blocks vary a little in shade, and a screen cannot show them exactly, so ask to see samples.")],
       sections=[
         ("Colour in the concrete, not on it", [
           "The pigment is mixed into the concrete, usually in the top layer of the block, so it does not peel off like paint. Under that layer the block is often plain grey: look at the side of a sample to see how deep the colour goes. All concrete pavers lighten a little over years of sun, and washing them once or twice a year keeps them bright."]),
         ("Heat and sun", [
           "As a general rule, lighter surfaces reflect more sunlight and stay cooler underfoot than dark ones. In the hot summers of central India, grey and light yellow are comfortable choices for open courtyards, terraces and play areas where people may walk barefoot. Dark blocks look rich but can get hot in direct sun."]),
         ("Dirt, oil and stains", [
           "Light colours show oil, tyre marks and dust sooner. Mid-tone grey, red and orange hide everyday dirt better, and black can show dust and salt marks. For driveways and car parks, a mid-tone grey or red is a practical choice. Wash the floor once or twice a year, and follow the <a class=\"link\" href=\"{root}guides/paver-block-maintenance/\">maintenance guide</a> for oil stains."]),
         ("Mixing colours", [
           "One colour across the main floor with a contrasting border or band looks tidy and is simple to lay. Grey with a red or yellow band is a common pairing. Two colours in alternate rows work well with diamond blocks, and the Combo 5 set looks richer in two colours. Keep to two or three colours; more starts to look busy."]),
         ("Markings in parking and on campus", [
           "Coloured blocks make markings that outlast painted lines. In a car park, lay bands of red or yellow to separate bays, mark walking lanes or show entry and exit. On a campus, a coloured band can guide pedestrians along a path or mark crossings and edges. Because the colour is in the concrete, the marking does not peel off and there are no lines to repaint. Plan the layout on paper first and order the coloured blocks together with the grey."]),
         ("Matching a colour with a finish", [
           "Natural-stone looks suit muted colours: slate finish in grey or black, cobble in beige or black. Bright red and yellow suit pattern and play areas. Anti-skid blocks, in grey, red, yellow, orange and black, are a good choice by poolsides and ramps. Check the <a class=\"link\" href=\"{root}guides/paver-block-patterns-herringbone-running-bond-basket-weave/\">patterns guide</a> to match colour with laying pattern."]),
         ("See before you order", [
           "Colours vary a little between batches, so order the full quantity together and keep a few spare blocks. Send an enquiry with your site and use, and we will suggest a colour and tell you which blocks we can show you at the MP Nagar sales office."])],
       rel=dict(products=["zigzag", "rectangular"], use="parking-paver-blocks"),
       faqs=[("Which paver block colours are available?", "Most ranges come in grey, red, yellow and orange. Zig-zag, slate finish and anti-skid blocks also come in black, cobble stone pavers in beige and black, and paver tiles in black and brown."),
             ("Which colour paver stays coolest in the sun?", "As a general rule, lighter colours such as grey and light yellow stay cooler than dark ones, which can get hot in direct summer sun."),
             ("Which colour hides dirt best?", "Mid-tone grey, red and orange hide everyday dust and tyre marks better than very light colours."),
             ("Can I mark parking bays with coloured blocks?", "Yes. Lay bands of a second colour, such as red or yellow, between grey blocks. The colour is in the concrete, so the marking does not peel off like paint.")]),
]

# ---------- drawn diagrams (inline SVG, themed by CSS variables) ----------
FIG_CSS = ('<style>.gd text{font-family:var(--body);font-size:15px;fill:var(--ink)}.gd .m{fill:var(--muted)}.gd .b{font-weight:600}'
           '.gd .blk{fill:var(--soft);stroke:var(--ink);stroke-width:1.5}.gd .acc{fill:none;stroke:var(--laterite);stroke-width:4;stroke-linejoin:round}'
           '.gd .sand{fill:var(--marigold);fill-opacity:.35;stroke:var(--line)}.gd .stone{fill:var(--muted);fill-opacity:.3;stroke:var(--line)}'
           '.gd .cap{fill:var(--marigold);fill-opacity:.15;stroke:var(--line)}.gd .soil{fill:var(--ink);fill-opacity:.72}.gd .crack{stroke:var(--bg);stroke-width:2;fill:none}'
           '.gd .conc{fill:var(--muted);fill-opacity:.55;stroke:var(--ink)}.gd .ln{stroke:var(--muted);stroke-width:1;fill:none}.gd .bar{fill:var(--laterite)}'
           '.gd .pipe{fill:var(--surface);stroke:var(--ink);stroke-width:2}.gd .dash{stroke:var(--ink);stroke-dasharray:6 4;fill:none}</style>')

def _pts(pts, s=1.0, ox=0, oy=0):
    return " ".join(f"{ox + x * s:.1f},{oy + y * s:.1f}" for x, y in pts)

# block outlines in millimetres (simplified)
ZIG = [(0, 8), (28, 0), (56, 8), (84, 0), (112, 8), (141, 0), (169, 8), (197, 0), (225, 8), (233, 60), (225, 112), (197, 104), (169, 112), (141, 104), (112, 112), (84, 104), (56, 112), (28, 104), (0, 112), (8, 60)]
ISH = [(0, 0), (165, 0), (165, 40), (130, 70), (130, 130), (165, 160), (165, 200), (0, 200), (0, 160), (35, 130), (35, 70), (0, 40)]

def fig_sizes():
    s, base = 0.6, 200
    items = [("Rectangular", "200 × 100 mm", "4.6 per sq ft", [(0, 0), (200, 0), (200, 100), (0, 100)], 200, 100),
             ("Zig-zag (uni)", "size by mould", "2.8 per sq ft", ZIG, 233, 112),
             ("I-shape (Behaton)", "size by mould", "2.6 per sq ft", ISH, 165, 200),
             ("Square", "200 × 200 mm", "2.3 per sq ft", [(0, 0), (200, 0), (200, 200), (0, 200)], 200, 200)]
    out, x = [], 24
    for name, size, per, pts, w, h in items:
        out.append(f'<polygon class="blk" points="{_pts(pts, s, x, base - h * s)}"/>')
        cx = x + w * s / 2
        out.append(f'<text x="{cx:.0f}" y="{base + 26}" text-anchor="middle" class="b">{name}</text><text x="{cx:.0f}" y="{base + 46}" text-anchor="middle" class="m">{size}</text><text x="{cx:.0f}" y="{base + 66}" text-anchor="middle" class="m">{per}</text>')
        x += w * s + 40
    return ("Plan outlines of rectangular, zig-zag, I-shape and square paver blocks, with blocks per square foot.",
            '<svg viewBox="0 0 640 280">' + "".join(out) + "</svg>",
            "Block outlines, simplified and not to scale. Counts are typical, before wastage.")

def fig_grades(hi=False):
    cats = ["बिना ट्रैफ़िक", "हल्का ट्रैफ़िक", "मध्यम ट्रैफ़िक", "भारी ट्रैफ़िक", "बहुत भारी ट्रैफ़िक"] if hi else ["Non-traffic", "Light traffic", "Medium traffic", "Heavy traffic", "Very heavy traffic"]
    rows = list(zip(["M30", "M35", "M40", "M50", "M55"], [30, 35, 40, 50, 55], cats))
    out = []
    for i, (g, v, cat) in enumerate(rows):
        y = 24 + i * 50
        out.append(f'<text x="16" y="{y + 18}" class="b">{g}</text><text x="16" y="{y + 36}" class="m" style="font-size:13px">{cat}</text>'
                   f'<rect class="bar" x="150" y="{y + 4}" width="{v * 7.0:.0f}" height="26"/><text x="{150 + v * 7.0 + 8:.0f}" y="{y + 23}">{v} N/mm²</text>')
    out.append('<line class="ln" x1="150" y1="16" x2="150" y2="272"/>')
    if hi:
        return ("IS 15658 के पाँच पेवर ब्लॉक ग्रेड, M30 से M55, का बार चार्ट: हर ग्रेड की निर्दिष्ट संपीड़न मज़बूती और ट्रैफ़िक श्रेणी।",
                '<svg viewBox="0 0 640 280">' + "".join(out) + "</svg>",
                "हर ग्रेड की 28 दिन पर निर्दिष्ट संपीड़न मज़बूती, और वह ट्रैफ़िक श्रेणी जिसके लिए IS 15658 उसे सुझाता है।")
    return ("Bar chart of the five IS 15658 paver block grades, M30 to M55, with their specified compressive strength and traffic category.",
            '<svg viewBox="0 0 640 280">' + "".join(out) + "</svg>",
            "Specified compressive strength at 28 days for each grade, with the traffic category IS 15658 suggests it for.")

def _blocks(x0, x1, y, h, w=30):
    return "".join(f'<rect class="blk" x="{x}" y="{y}" width="{min(w, x1 - x)}" height="{h}"/>' for x in range(x0, x1, w))

def fig_kerbs():
    o = []
    # cross-section: kerb on a concrete bed with a haunch, paving to its right
    o.append('<rect class="soil" x="20" y="232" width="440" height="40"/>')
    o.append('<rect class="stone" x="205" y="166" width="255" height="66"/>')
    o.append('<rect class="sand" x="205" y="154" width="255" height="12"/>')
    o.append(_blocks(205, 460, 124, 30))
    o.append('<rect class="conc" x="120" y="200" width="98" height="32"/>')
    o.append('<polygon class="conc" points="160,140 160,200 124,200"/>')
    o.append('<polygon class="blk" points="160,96 196,96 205,105 205,200 160,200"/>')
    for y, t in ((139, "Paver blocks"), (163, "Sand bed, 25–30 mm"), (200, "Compacted stone sub-base"), (256, "Compacted soil")):
        o.append(f'<line class="ln" x1="462" y1="{y}" x2="478" y2="{y}"/><text x="482" y="{y + 5}">{t}</text>')
    for (x, y, tx, ty, t) in ((182, 104, 60, 70, "Kerb stone"), (140, 178, 24, 120, "Concrete haunch"), (130, 222, 24, 300, "Concrete bed")):
        o.append(f'<line class="ln" x1="{x}" y1="{y}" x2="{tx + 40}" y2="{ty - 6}"/><text x="{tx}" y="{ty}">{t}</text>')
    # profiles
    o.append('<text x="24" y="340" class="b">Profiles</text>')
    prof = [("Barrier", "0,0 30,0 34,4 34,54 0,54", 0), ("Mountable", "0,24 14,24 34,44 34,54 0,54", 0), ("Flush", "0,40 34,40 34,54 0,54", 0), ("Drop", "0,40 34,52 34,54 0,54", 0)]
    for i, (n, pts, _) in enumerate(prof):
        x = 150 + i * 120
        o.append(f'<line class="ln" x1="{x - 20}" y1="394" x2="{x + 70}" y2="394"/><polygon class="blk" transform="translate({x},340)" points="{pts}"/><text x="{x + 17}" y="416" text-anchor="middle" class="m">{n}</text>')
    return ("Cross-section of a kerb stone set on a concrete bed with a concrete haunch, holding paver blocks on a sand bed and stone sub-base, with barrier, mountable, flush and drop kerb profiles.",
            '<svg viewBox="0 0 680 430">' + "".join(o) + "</svg>",
            "A kerb set on a concrete bed with a haunch behind it holds the paving edge. Below: four common profiles, road surface on the right.")

def fig_interlock():
    s = 0.55
    o = []
    rect = [(0, 0), (200, 0), (200, 100), (0, 100)]
    # rectangular: no keyed faces
    o.append(f'<polygon class="blk" points="{_pts(rect, s, 20, 70)}"/>')
    # zig-zag: every face keys in
    o.append(f'<polygon class="blk" points="{_pts(ZIG, s, 180, 66)}"/><polygon class="acc" points="{_pts(ZIG, s, 180, 66)}"/>')
    # I-shape: the waisted sides key in
    o.append(f'<polygon class="blk" points="{_pts(ISH, s, 345, 40)}"/>')
    for side in (ISH[2:6], ISH[8:12]):
        o.append(f'<polyline class="acc" points="{_pts(side, s, 345, 40)}"/>')
    for x, t in ((75, "Rectangular"), (244, "Zig-zag (uni)"), (390, "I-shape (Behaton)")):
        o.append(f'<text x="{x}" y="180" text-anchor="middle" class="b">{t}</text>')
    o.append('<text x="75" y="200" text-anchor="middle" class="m">no keyed faces</text><text x="244" y="200" text-anchor="middle" class="m">all four faces</text><text x="390" y="200" text-anchor="middle" class="m">two waisted sides</text>')
    # 90° herringbone patch of rectangular blocks
    u, X, Y, W, H = 16, 480, 30, 150, 140
    hb = []
    for m in range(-6, 8):
        for k in range(-12, 14):
            bx, by = k + 2 * m, k - 2 * m
            hb.append(f'<rect class="blk" x="{X + bx * u}" y="{Y + by * u}" width="{2 * u}" height="{u}"/><rect class="blk" x="{X + bx * u}" y="{Y + (by + 1) * u}" width="{u}" height="{2 * u}"/>')
    o.append(f'<clipPath id="hbclip"><rect x="{X}" y="{Y}" width="{W}" height="{H}"/></clipPath><g clip-path="url(#hbclip)">{"".join(hb)}</g><rect class="ln" x="{X}" y="{Y}" width="{W}" height="{H}"/>')
    o.append(f'<text x="{X + W / 2:.0f}" y="200" text-anchor="middle" class="m">rectangular in herringbone</text>')
    o.append('<line class="acc" x1="40" y1="236" x2="76" y2="236"/><text x="86" y="241">Faces that key into the next block</text>')
    return ("Plan outlines of rectangular, zig-zag and I-shape paver blocks with the faces that key into neighbouring blocks highlighted, and a patch of rectangular blocks in herringbone.",
            '<svg viewBox="0 0 650 260">' + "".join(o) + "</svg>",
            "Highlighted edges key into the next block. Rectangular blocks get their interlock from the pattern instead, so herringbone is used where vehicles drive.")

def fig_soil():
    o = []
    o.append('<rect class="soil" x="20" y="226" width="440" height="78"/>')
    o.append("".join(f'<polyline class="crack" points="{x},304 {x + 6},280 {x - 4},258 {x + 3},240"/>' for x in (60, 150, 250, 340, 420)))
    o.append('<rect class="cap" x="20" y="182" width="440" height="44"/>')
    o.append('<line class="dash" x1="20" y1="226" x2="460" y2="226"/>')
    o.append('<rect class="stone" x="20" y="124" width="400" height="58"/>')
    o.append('<rect class="sand" x="20" y="112" width="400" height="12"/>')
    o.append(_blocks(20, 400, 82, 30))
    o.append('<polygon class="blk" points="400,70 420,70 420,182 400,182"/><rect class="conc" x="392" y="182" width="40" height="14"/>')
    o.append('<path class="conc" d="M420 96 h40 v86 h-40 z"/><path d="M426 104 q14 28 28 0" class="pipe"/>')
    o.append('<path class="acc" d="M60 60 L330 66"/><polygon points="330,60 344,66 330,72" style="fill:var(--laterite)"/><text x="60" y="48">Fall about 1 in 60 towards the drain</text>')
    for y, t in ((97, "Paver blocks"), (118, "Sand bed, 25–30 mm"), (153, "Compacted stone sub-base"), (204, "Capping layer, e.g. good murrum"), (230, "Geotextile (often used)"), (270, "Black cotton soil")):
        o.append(f'<line class="ln" x1="462" y1="{y}" x2="478" y2="{y}"/><text x="482" y="{y + 5}">{t}</text>')
    o.append('<text x="440" y="90" text-anchor="middle" class="m" style="font-size:13px">drain</text>')
    return ("Cross-section of a paver floor on black cotton soil: blocks, sand bed, stone sub-base, a capping layer of non-expansive material and a geotextile over cracked black soil, with a kerb and a drain at the low edge.",
            '<svg viewBox="0 0 720 320">' + "".join(o) + "</svg>",
            "Keep the clay dry and separate: granular layers over the soil, a fall to a drain, and a kerb on concrete at the edge. Layer depths are set by your engineer.")

def fig_road():
    o = []
    # paver road, left
    o.append('<text x="20" y="28" class="b">Paver block road</text>')
    o.append('<rect class="soil" x="20" y="150" width="290" height="70"/><rect class="stone" x="20" y="102" width="290" height="48"/><rect class="sand" x="20" y="92" width="290" height="10"/>')
    o.append(_blocks(20, 140, 64, 28) + _blocks(200, 310, 64, 28))
    o.append('<rect class="blk" x="140" y="40" width="30" height="28" transform="rotate(-12 155 54)"/><rect class="blk" x="172" y="36" width="28" height="28" transform="rotate(10 186 50)"/>')
    o.append('<circle class="pipe" cx="170" cy="186" r="16"/>')
    o.append('<text x="20" y="246">Lift the blocks, repair the pipe,</text><text x="20" y="266">re-lay the same blocks: no patch</text>')
    # CC road, right
    o.append('<text x="350" y="28" class="b">CC road</text>')
    o.append('<rect class="soil" x="350" y="150" width="290" height="70"/><rect class="stone" x="350" y="116" width="290" height="34"/>')
    o.append('<rect class="conc" x="350" y="64" width="110" height="52"/><rect class="conc" x="540" y="64" width="100" height="52"/>')
    o.append('<rect x="460" y="64" width="80" height="52" style="fill:var(--marigold);fill-opacity:.45;stroke:var(--ink);stroke-dasharray:5 3"/>')
    o.append('<line class="ln" x1="600" y1="64" x2="600" y2="116"/>')
    o.append('<circle class="pipe" cx="500" cy="186" r="16"/>')
    o.append('<text x="350" y="246">Cut and break out the slab, repair,</text><text x="350" y="266">re-cast: the patch shows</text>')
    return ("Two road cross-sections over a buried pipe: on a paver road the blocks are lifted and re-laid; on a cement-concrete road the slab is cut out and patched.",
            '<svg viewBox="0 0 660 280">' + "".join(o) + "</svg>",
            "Getting to a pipe or cable under each kind of road. Layers are not to scale.")

FIGS = dict(sizes=fig_sizes, grades=fig_grades, kerbs=fig_kerbs, interlock=fig_interlock, soil=fig_soil, road=fig_road)

def figure_html(name, hi=False):
    label, svg, cap = FIGS[name](hi) if hi else FIGS[name]()
    svg = svg.replace("<svg ", f'<svg class="gd" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:var(--surface);border:1px solid var(--line)" ', 1)
    svg = svg.replace(">", ">" + FIG_CSS, 1)
    return f'<figure class="draw">{svg}<figcaption class="note">{e(cap)}</figcaption></figure>'

def guide_table(t, n):
    cap, heads, rows = t[:3]
    note = f'<p class="note">{e(t[3])}</p>' if len(t) > 3 else ""
    th = "".join(f'<th scope="col">{e(h)}</th>' for h in heads)
    body = "".join("<tr>" + "".join(f'<th scope="row">{e(c)}</th>' if i == 0 else f"<td>{e(c)}</td>" for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<h2 id="t{n}">{e(cap)}</h2><div class="tbl"><table class="spec"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>{note}'

def related_html(g, root):
    """Links every reference guide carries: two products, one use page and the calculator."""
    r = g["rel"]
    use = next(u for u in USES if u["slug"] == r["use"])
    prods = "".join(f'<li><a class="link" href="{root}products/{P(i)["slug"]}/">{e(P(i)["full"])}</a>: {e(P(i)["answer"].split(". ")[0])}.</li>' for i in r["products"])
    return (f'<h2 id="rel">Products and tools for this</h2><ul class="asklist">{prods}'
            f'<li><a class="link" href="{root}uses/{use["slug"]}/">{e(use["h1"])}</a>: thickness, base depth and block count for this use.</li>'
            f'<li><a class="link" href="{root}tools/paver-calculator/">Paver block calculator</a>: how many blocks your area needs, with 5% wastage.</li></ul>')

for _g in GUIDES:   # Hindi copy lives in hindi_guides.py (the price guide's is inline above)
    if _g["slug"] in HI_GUIDES: _g["hi"] = HI_GUIDES[_g["slug"]]

def related_html_hi(g, root):
    """Hindi twin of related_html: two products, one use page and the calculator, all linked to their Hindi pages."""
    from .hindi import HI_COPY, HI_NAMES, hi_href
    from .hindi_uses import HI_USES
    r = g["rel"]
    use = next(u for u in USES if u["slug"] == r["use"])
    prods = "".join(f'<li><a class="link" href="{hi_href(P(i), root)}">{e(HI_NAMES[i])}</a>: {e(HI_COPY[i]["answer"].split("। ")[0].rstrip("।") + "।")}</li>' for i in r["products"])
    return (f'<h2 id="rel">इससे जुड़े उत्पाद और टूल</h2><ul class="asklist">{prods}'
            f'<li><a class="link" href="{root}hi/uses/{use["slug"]}/">{e(HI_USES[use["slug"]]["h1"])}</a>: इस उपयोग के लिए मोटाई, बेस की गहराई और ब्लॉक की गिनती।</li>'
            f'<li><a class="link" href="{root}hi/tools/paver-calculator/">पेवर ब्लॉक कैलकुलेटर</a>: आपके एरिया के लिए कितने ब्लॉक चाहिए, 5% कटाई सहित।</li></ul>')

# pictures for the steps of the laying guide (assets/img/build/step-1 to step-6): what each one shows
STEP_ALT = [("Grass and soft soil dug out to a level bed", "घास और नरम मिट्टी हटाकर बनाई गई समतल सतह"), ("Crushed stone poured into the dug area", "खुदी हुई जगह में डाली जा रही गिट्टी"),
            ("Kerb stones standing along two edges of the stone base", "गिट्टी के बेस के दो किनारों पर खड़े कर्ब स्टोन"), ("Sand being levelled between the kerbs with a straight edge", "कर्ब के बीच सीधी पट्टी से समतल की जा रही रेत"),
            ("Grey and red zig-zag blocks being laid on the sand", "रेत पर बिछाए जा रहे ग्रे और लाल ज़िग-ज़ैग ब्लॉक"), ("Dry sand swept into the joints with a broom", "झाड़ू से जोड़ों में भरी जा रही सूखी रेत")]
TOC = {False: ("In this guide", "Questions"), True: ("इस गाइड में", "सवाल-जवाब")}

def build_guide(g, hi=False):
    root = "../../../" if hi else "../../"
    G = dict(g, **g["hi"]) if hi else g
    url = ("hi/" if hi else "") + g["slug"] + "/"
    card = GUIDE_CARDS[g["slug"]]
    pic = card.get("top") or card["img"]
    w, h = img_size(f"assets/img/{pic}.webp")
    pos = f' style="object-position:{card["at"]}"' if card.get("at") and not card.get("top") else ""
    toc = []                                                   # (anchor, heading) for the list at the side
    def step(i, head_, text):
        toc.append((f"s{i}", head_))
        if not g["howto"]: return f'<li id="s{i}"><h2>{e(head_)}</h2><p>{e(text)}</p></li>'
        src, alt = f"assets/img/build/step-{i}.webp", STEP_ALT[i - 1][hi]
        return (f'<li id="s{i}"><img src="{root}{src}" alt="{e(alt)}" width="900" height="675" loading="lazy"><div><h2>{e(head_)}</h2><p>{e(text)}</p></div></li>')
    src = g["hi"] if hi else g
    tables = ([src["table"]] if src.get("table") else []) + src.get("tables", [])
    toc += [(f"t{i}", t[0]) for i, t in enumerate(tables, 1)]
    table = "".join(guide_table(t, i) for i, t in enumerate(tables, 1))
    steps = "".join(step(i, a, t) for i, (a, t) in enumerate(G.get("steps", []), 1))
    if steps:
        made = "" if not g["howto"] else f'<p class="note">{"कंप्यूटर से बने चित्र।" if hi else "Computer-generated pictures."}</p>'
        steps = f'<ol class="guide-steps{" pics" if g["howto"] else ""}">{steps}</ol>{made}'
    sections = ""
    for i, (a, ps) in enumerate(G.get("sections", []), 1):
        toc.append((f"p{i}", a))
        sections += f'<h2 id="p{i}">{e(a)}</h2>' + "".join(f'<p>{p.replace("{root}", root)}</p>' for p in ps)
    faqs = G.get("faqs", [])
    if faqs: toc.append(("faq", TOC[hi][1]))
    trail = ([("होम", "hi/"), ("गाइड", "hi/guides/")] if hi else [("Home", ""), ("Guides", "guides/")]) + [(G["h1"], url)]
    graph = [org_schema(), crumbs(trail),
             article_schema(G["h1"], G["desc"], "hi-IN" if hi else "en-IN", url, g["published"], TODAY, f"assets/img/{pic}.webp")]
    if g["howto"]:
        graph.append({"@type": "HowTo", "name": G["h1"], "description": G["answer"], "step": [{"@type": "HowToStep", "position": i, "name": a, "text": t, "url": f"{SITE_URL}{url}#s{i}", "image": f"{SITE_URL}assets/img/build/step-{i}.webp"} for i, (a, t) in enumerate(G["steps"], 1)]})
    if faqs: graph.append(faq_schema(faqs))
    fig = figure_html(g["fig"], hi) if g.get("fig") and (not hi or g["fig"] == "grades") else ""
    faq = f'<h2 id="faq">{TOC[hi][1]}</h2><div class="faq one">{faq_html(faqs)}</div>' if faqs else ""
    rel = (related_html_hi(g, root) if hi else related_html(g, root)) if g.get("rel") else ""
    form = f'<div style="margin-top:56px" id="enquiry">{enquiry_form(root, hi=hi)}</div>' if g.get("enquiry") else ""
    side = "".join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in toc)
    en = f'<a class="link" href="{root}{g["slug"]}/" lang="en">Read in English</a>' if hi else ""
    crumb_nav = (f'<a href="{root}hi/">होम</a> / <a href="{root}hi/guides/">गाइड</a>' if hi else f'<a href="{root}">Home</a> / <a href="{root}guides/">Guides</a>')
    band = (closing(root, "साइट पर काम शुरू करना है?", "एरिया, उस पर चलने वाली गाड़ियाँ और साइट की जगह भेजिए। हम ब्लॉक, मोटाई और रेट के साथ जवाब देंगे।", WA_HELLO_HI, hi=True) if hi else
            closing(root, "Have a site to pave?", "Send the area, the traffic and where the site is. We reply with a block, a thickness and a quote.", WA_HELLO))
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb">{crumb_nav} / <span>{e(G["h1"])}</span></nav>
  <div class="prod title-first g-head">
    <figure class="gal wide"><img src="{root}assets/img/{pic}.webp" alt="" width="{w}" height="{h}" fetchpriority="high"{pos}><figcaption>{img_label(pic, hi)}</figcaption></figure>
    <div class="prod-info">
      <div class="label">{"गाइड" if hi else "Guide"}</div>
      <h1 class="h1">{e(G["h1"])}</h1>
      <p class="answer">{e(G["answer"])}</p>
      {f'<div class="row2">{en}</div>' if en else ""}
    </div>
  </div>
  <div class="g-body">
    <div class="g-main">
      {table}
      {fig}
      {steps}
      {sections}
      {faq}
      {rel}
      {form}
    </div>
    <aside class="g-side"><nav class="toc" aria-label="{TOC[hi][0]}"><b>{TOC[hi][0]}</b><ol>{side}</ol></nav>{ask_card(G["h1"], hi=hi)}</aside>
  </div>
  <div class="next"><h2 class="h2">{"आगे पढ़ें" if hi else "Read next"}</h2><a class="link" href="{root}{"hi/" if hi else ""}guides/">{"सभी गाइड" if hi else "All guides"}</a></div>
  {next_guides(g, GUIDES, root, hi)}
</div></section>
{band}
</main>
'''
    write(url + "index.html", head(root, url, G["title"], G["desc"], img=f"assets/img/{pic}.webp", schema=ld(graph), lang="hi" if hi else "en") + header(root, hi=hi) + main + footer(root, hi=hi))

GUIDES_INDEX = dict(title="Paver Block Guides: Sizes, Grades and Laying | Satyam Pavers", h1="Paver block guides",
                    desc="Plain guides to paver blocks: sizes and counts, IS 15658 grades, kerb stones, interlocking shapes, black cotton soil, laying, care and what sets the cost.",
                    answer="Plain-language guides to choosing, laying and looking after concrete paver blocks and kerb stones in central India. Building soon? Start with the thickness guide, then the laying guide.")

# the order on the guides page: first what people need when they plan and buy, then the reference guides
PLAN = ["60mm-vs-80mm-vs-100mm-paver-blocks", "how-to-lay-paver-blocks", "how-many-paver-blocks-do-i-need", "paver-block-price-bhopal",
        "paver-block-quality-checks-before-buying", "choosing-paver-block-colours", "paver-blocks-vs-tiles-vs-concrete-driveway", "paver-block-maintenance"]
def split_guides():
    by = {g["slug"]: g for g in GUIDES}
    plan = [by["guides/" + s] for s in PLAN]
    return plan, [g for g in GUIDES if g not in plan]

def build_guides_index():
    root, url, I = "../", "guides/", GUIDES_INDEX
    plan, ref = split_guides()
    graph = [org_schema(), crumbs([("Home", ""), ("Guides", url)]),
             {"@type": "CollectionPage", "name": I["h1"], "description": I["desc"], "url": SITE_URL + url, "inLanguage": "en-IN", "publisher": {"@id": ORG_ID},
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + g["slug"] + "/", "name": g["h1"]} for i, g in enumerate(plan + ref)]}}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a> / <span>Guides</span></nav>
  <div class="label">Guides</div>
  <h1 class="h1">{e(I["h1"])}</h1>
  <p class="answer">{e(I["answer"])}</p>
  <h2 class="h2 gap">Planning and buying</h2>
  {grid([guide_card(g, root) for g in plan], note=False, cls=" four")}
  <h2 class="h2 gap">Blocks, soil and standards</h2>
  {grid([guide_card(g, root) for g in ref], cls=" four")}
  <p class="after">Work out how many blocks your area needs with the <a class="link" href="{root}tools/paver-calculator/">paver block calculator</a>, look up your job on the <a class="link" href="{root}uses/">pages by use</a>, or browse <a class="link" href="{root}products/">all 14 product ranges</a>.</p>
</div></section>
{closing(root, "Have a site to pave?", "Send the area, the traffic and where the site is. We reply with a block, a thickness and a quote.", WA_HELLO)}
</main>
'''
    write(url + "index.html", head(root, url, I["title"], I["desc"], schema=ld(graph)) + header(root) + main + footer(root))

def build_hi_guides_index():
    root, url, I = "../../", "hi/guides/", HI_GUIDES_INDEX
    plan, ref = split_guides()
    graph = [org_schema(), crumbs([("होम", "hi/"), ("गाइड", url)]),
             {"@type": "CollectionPage", "name": I["h1"], "description": I["desc"], "url": SITE_URL + url, "inLanguage": "hi-IN", "publisher": {"@id": ORG_ID},
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + "hi/" + g["slug"] + "/", "name": g["hi"]["h1"]} for i, g in enumerate(plan + ref)]}}]
    main = f'''<main id="main"><section><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}hi/">होम</a> / <span>गाइड</span></nav>
  <div class="label">गाइड</div>
  <h1 class="h1">{e(I["h1"])}</h1>
  <p class="answer">{e(I["answer"])}</p>
  <p class="note"><a class="link" href="{root}guides/" lang="en">Read in English</a></p>
  <h2 class="h2 gap">योजना और ख़रीदारी</h2>
  {grid([guide_card(g, root, hi=True) for g in plan], hi=True, note=False, cls=" four")}
  <h2 class="h2 gap">ब्लॉक, मिट्टी और मानक</h2>
  {grid([guide_card(g, root, hi=True) for g in ref], hi=True, cls=" four")}
  <p class="after"><a class="link" href="{root}hi/tools/paver-calculator/">पेवर ब्लॉक कैलकुलेटर</a> से जानिए कि आपके एरिया के लिए कितने ब्लॉक चाहिए, <a class="link" href="{root}hi/uses/">उपयोग के पेज</a> पर अपना काम देखिए, या <a class="link" href="{root}hi/products/">सभी 14 रेंज</a> देखिए।</p>
</div></section>
{closing(root, "साइट पर काम शुरू करना है?", "एरिया, उस पर चलने वाली गाड़ियाँ और साइट की जगह भेजिए। हम ब्लॉक, मोटाई और रेट के साथ जवाब देंगे।", WA_HELLO_HI, hi=True)}
</main>
'''
    write(url + "index.html", head(root, url, I["title"], I["desc"], schema=ld(graph), lang="hi") + header(root, hi=True) + main + footer(root, hi=True))

