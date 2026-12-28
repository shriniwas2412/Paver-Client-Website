"""Product catalogue: PRODUCTS, colours, photos, stock list, home FAQ, and product image helpers."""
import os, re

# ---------- products (sizes and counts are typical values; confirm with the factory) ----------
PRODUCTS = [
  dict(id="rectangular", slug="rectangular-paver-blocks", code="RC", name="Rectangular", full="Rectangular Paver Blocks", alt="Brick-shaped paver", uses=["walk","drive","heavy"], c="grey",
       desc="Classic and versatile. Herringbone for driveways that take turning cars, running bond for paths, basket weave for courtyards.",
       size="200 × 100 mm", thick=[60,80,100], per=4.6, load="Foot to heavy", patterns=["herringbone","bond","basket","stack"],
       best=["Home driveways and porches","Colony roads and car parks","Factory yards (100 mm)"],
       answer="Rectangular paver blocks are 200 × 100 mm concrete blocks made in 60, 80 and 100 mm thickness. Laid in herringbone they handle cars and turning wheels; laid in running bond or basket weave they suit paths and courtyards. About 4.6 blocks cover one square foot."),
  dict(id="zigzag", slug="zig-zag-paver-blocks", code="ZZ", name="Zig-Zag", full="Zig-Zag (Uni) Interlocking Paver Blocks", alt="Wavy interlocking (uni) paver", uses=["drive","heavy"], c="red",
       desc="Also sold as the uni paver, and a common choice for driveways and parking. Wavy edges lock into the next block on every side, which helps the surface hold under braking and turning wheels.",
       size="On request", thick=[60,80,100], per=2.8, load="Cars to heavy", patterns=["zig"],
       best=["Home driveways and society roads","Petrol pumps and parking areas","Industrial yards and roads (100 mm)"],
       answer="Zig-zag paver blocks, also called uni pavers, are interlocking concrete blocks with wavy edges that lock on all sides. They come in 60, 80 and 100 mm and in {colours}. Plan on about 2.8 blocks per square foot; the exact count depends on the mould and is confirmed with your quote."),
  dict(id="ishape", slug="i-shape-paver-blocks", code="IS", name="I-Shape", full="I-Shape (Behaton / Dumbbell) Paver Blocks", alt="Dumbbell (Behaton) interlocking paver", uses=["drive","heavy"], c="grey",
       desc="Known on site as the Behaton or dumbbell block. The I profile locks into four neighbouring blocks and spreads wheel loads, from society roads to truck yards.",
       size="On request", thick=[60,80,100], per=2.6, load="Cars to very heavy", patterns=["ishape"],
       best=["Society internal roads and footpaths","Commercial walkways and parking","Truck yards and warehouses (100 mm)"],
       answer="I-shape paver blocks, also called Behaton or dumbbell pavers, are interlocking concrete blocks that spread wheel loads across the floor. In 80 and 100 mm they suit truck yards, bus stands and warehouses; 60 mm suits home driveways. Plan on about 2.6 blocks per square foot; the exact count is confirmed with your quote."),
  dict(id="square", slug="square-paver-blocks", code="SQ", name="Square", full="Square Paver Blocks", alt="Plain square paver", uses=["walk","drive"], c="grey",
       desc="Clean and symmetrical. A calm surface for paths, courtyards and terraces, laid in a grid or staggered.",
       size="200 × 200 mm", thick=[60,80], per=2.3, load="Foot to light", patterns=["grid","staggered"],
       best=["Courtyards and terraces","Garden paths","Light-traffic driveways (80 mm)"],
       answer="Square paver blocks are 200 × 200 mm concrete blocks in 60 and 80 mm thickness, laid in a grid or staggered. They suit courtyards, terraces and garden paths. About 2.3 blocks cover one square foot."),
  dict(id="combo5", slug="combo-5-series-pavers", code="C5", name="Combo 5 Series", full="Combo 5 Series Paver Set", alt="Five-piece paver set", uses=["walk","drive"], c="yellow",
       desc="Five block sizes laid together for a random, stone-like look. Mix two colours for a richer finish.",
       size="Set of 5 blocks", thick=[60,80], per=None, perSet=2, load="Foot to light", patterns=["combo5"],
       best=["Garden and villa driveways","Clubhouse and resort paths","Courtyards with a natural-stone look"],
       answer="The Combo 5 Series is a set of five block sizes laid together for a random, natural-stone look. It comes in 60 and 80 mm; one set covers about 2 square feet. Mixing two colours gives a richer finish."),
  dict(id="diamond", slug="diamond-paver-blocks", code="DM", name="Diamond", full="Diamond Paver Blocks", alt="Rhombus-shaped paver", uses=["walk","drive"], c="red",
       desc="Diamond-shaped blocks that lock edge to edge in a crisp lattice. Two colours laid in alternate rows give a striking pattern for entrances and plazas.",
       size="On request", thick=[60,80], per=None, load="Foot to light", patterns=["diamond"],
       best=["Entrances and forecourts","Plazas and mall walkways","Society and temple courtyards"],
       answer="Diamond paver blocks are rhombus-shaped concrete blocks that lock edge to edge in a lattice. They come in 60 and 80 mm and suit entrances, forecourts, plazas and courtyards, laid in one colour or in two-colour rows."),
  dict(id="cosmic", slug="cosmic-paver-blocks", code="CS", name="Cosmic", full="Cosmic Paver Blocks", alt="Curved three-arm interlocking paver", uses=["walk","drive"], c="yellow", lay="Interlocking, laid in flowing rows",
       desc="Three curved arms lock into each other for a flowing, decorative floor. The dotted face gives a sure grip underfoot.",
       size="On request", thick=[60], per=1.85, load="Foot to light", patterns=["cosmic"],
       best=["Temple and school courtyards","Society walkways","Decorative driveways"],
       answer="Cosmic paver blocks have three curved arms that lock together in flowing rows. The dotted face gives grip underfoot. They are 60 mm thick, in {colours}, for courtyards, walkways and decorative driveways. About 1.85 blocks cover one square foot."),
  dict(id="hexagon", slug="hexagon-3d-paver-tiles", code="HX", name="Hexagon Tile", full="Hexagon 3D-Cube Paver Tiles", alt="Grooved 3D-cube hexagon tile", uses=["walk"], c="grey", lay="Hexagon grid (3D-cube effect)",
       desc="A hexagon with three grooved faces that read as a 3D cube when laid. The honeycomb layout spreads foot traffic evenly, so it suits wide walkways, parks and plazas as well as terraces and lobbies.",
       size="On request", thick=[60,80], per=2.2, load="Foot traffic", patterns=["hex"],
       best=["Wide walkways, parks and plazas","Building entrances and lobbies","Terraces and feature pathways"],
       answer="Hexagon 3D-cube paver tiles have three grooved faces that read as a cube when laid together in a honeycomb. The grooved tile is 60 mm thick; the plain-faced block comes in 60 and 80 mm. About 2.2 cover one square foot. They suit wide walkways, parks, plazas, building entrances and terraces with foot traffic."),
  dict(id="slate", slug="slate-finish-paver-slabs", code="SL", name="Slate Finish Slab", full="Slate Finish Paver Slabs", alt="Natural slate texture", uses=["walk"], c="grey", lay="Grid or staggered",
       desc="A moulded natural-slate face with soft ripples and veins. It gives a concrete slab the look of split stone.",
       size="On request", thick=[], per=None, load="Foot traffic", patterns=["slab"],
       best=["Garden paths and patios","Poolside decks","Farmhouse and villa landscaping"],
       answer="Slate finish paver slabs have a moulded natural-slate face with ripples and veins, in {colours}. They give a split-stone look for garden paths, patios and poolsides."),
  dict(id="antiskid", slug="anti-skid-paver-blocks", code="AS", name="Anti-Skid Block", full="Anti-Skid Paver Blocks", alt="Leather-grain grip surface", uses=["walk","drive"], c="grey", lay="Stretcher bond or grid",
       desc="A fine leather-grain face made for grip on ramps, steps, poolsides and walkways that get wet.",
       size="On request", thick=[], per=None, load="Foot to light", patterns=["grip"],
       best=["Ramps and steps","Poolsides","Hospital and school walkways"],
       answer="Anti-skid paver blocks have a fine leather-grain face that gives more grip than a smooth block. They are meant for ramps, steps, poolsides and walkways that see heavy monsoon rain. Keep them clean, because moss or mud makes any surface slippery."),
  dict(id="cobble", slug="cobble-stone-pavers", code="CB", name="Cobble Stone", full="Cobble Stone Pavers", alt="Rough split-face cobble", uses=["walk","drive"], c="yellow", lay="Random rows or fan arcs",
       desc="Chunky cobbles with a rough split face for heritage driveways, courtyards, tree surrounds and landscape edging.",
       size="On request", thick=[], per=None, load="Foot to light", patterns=["cobble"],
       best=["Heritage-style driveways","Tree surrounds and edging","Hotel and resort courtyards"],
       answer="Cobble stone pavers are chunky concrete cobbles with a rough split face, in {colours}. They suit heritage-style driveways, courtyards, tree surrounds and landscape edging."),
  dict(id="speckled", slug="speckled-finish-paver-blocks", code="SP", name="Speckled Finish Block", full="Speckled Finish Paver Blocks", alt="Exposed-chip terrazzo look", uses=["walk"], c="grey", lay="Grid or staggered",
       desc="A smooth face scattered with stone chips, like terrazzo. A refined finish for lobbies, terraces and clubhouse paths.",
       size="On request", thick=[], per=None, load="Foot traffic", patterns=["slabst"],
       best=["Lobbies and porches","Terraces","Clubhouse paths"],
       answer="Speckled finish paver blocks have a smooth face scattered with stone chips, like terrazzo. They suit lobbies, porches, terraces and clubhouse paths."),
  dict(id="curved", slug="kerb-stones", code="CK", name="Kerb Stones", full="Concrete Kerb Stones", alt="Straight and curved kerbs", uses=["edge"], c="grey",
       desc="Kerb stones, also called curb stones or curve stones, stand along the sides of roads and hold the paving in place with a clean edge.",
       size="On request", thick=[], per=None, load="Edging", patterns=[],
       best=["Road and colony edges","Driveway and parking edges","Roundabouts, medians and garden beds"],
       answer="Concrete kerb stones (also called curb stones or curve stones) are set along the side of the road, not in the floor. They edge roads, driveways, parking areas, medians and garden beds, and hold paver blocks in place. They are made in straight and curved profiles and are supplied by the running foot."),
  dict(id="tiles", slug="paver-tiles", code="PT", name="Paver Tiles", full="Concrete Paver Tiles", alt="Textured paving tile", uses=["walk"], c="yellow",
       desc="Flat tiles with a moulded face, from brick-weave to rock-face, laid on mortar for a neat finished surface.",
       size="300 × 300 mm", thick=[25,30], per=1.0, load="Foot traffic", patterns=["tiles"],
       best=["Terraces and parking sheds","Footpaths","Building surrounds"],
       answer="Concrete paver tiles are 300 × 300 mm flat tiles, 25 or 30 mm thick, laid on mortar. Faces include brick-weave, four-square and nine-square rock-face, in {colours}. One tile covers about one square foot."),
]
# colours seen in the factory's own photos (used for colour lists only; the published photos are listed in REAL below)
PHOTOS = {
  "rectangular":[{"f":"rect-grey","c":"grey","cap":"Grey rectangular blocks"}],
  "zigzag":[{"f":"zigzag-grey","c":"grey","cap":"Grey zig-zag, 60 mm"},{"f":"zigzag-red","c":"red","cap":"Red zig-zag with grip face"},{"f":"zigzag-blackbrown","c":"black","cap":"Black and brown zig-zag"}],
  "ishape":[{"f":"ishape-red","c":"red","cap":"Red I-shape with grip face"}],
  "square":[{"f":"square-grey","c":"grey","cap":"Grey square block"}],
  "slate":[{"f":"slate-grey","c":"grey","cap":"Grey slate-finish slab"},{"f":"slate-black","c":"black","cap":"Black slate-finish slab, close-up"}],
  "antiskid":[{"f":"antiskid-stack","c":"grey","cap":"Grey anti-skid blocks"},{"f":"antiskid-pair","c":"black","cap":"Black and grey anti-skid blocks"}],
  "cobble":[{"f":"cobble-beige","c":"beige","cap":"Beige split-face cobble"},{"f":"cobble-black","c":"black","cap":"Black split-face cobble"}],
  "speckled":[{"f":"speckled-slab","c":"grey","cap":"Speckled finish block"}],
  "cosmic":[{"f":"cosmic-yellow","c":"yellow","cap":"Yellow cosmic paver"},{"f":"cosmic-red","c":"red","cap":"Red cosmic paver"}],
  "hexagon":[{"f":"hexagon-grey","c":"grey","cap":"Grooved hexagon tile"},{"f":"hexagon-stack","c":"grey","cap":"Hexagon tile with grey blocks"}],
  "curved":[{"f":"kerb-closeup","c":"grey","cap":"Kerb stone, 200 mm"},{"f":"kerb-lineup","c":"grey","cap":"Kerb stone range"}],
  "tiles":[{"f":"tile-yellow","c":"yellow","cap":"Yellow brick-weave tile"},{"f":"tile-red","c":"red","cap":"Red four-square rock-face tile"},{"f":"tile-rockface","c":"grey","cap":"Grey nine-square rock-face tile"},{"f":"tile-black","c":"black","cap":"Black nine-square rock-face tile"},{"f":"tile-brown","c":"brown","cap":"Brown nine-square rock-face tile"}],
}
COLOURS = {"grey":"Grey","red":"Red","yellow":"Yellow","orange":"Orange","black":"Black","brown":"Brown","beige":"Beige"}
HEX = {"grey":"#85837D","red":"#9E4732","yellow":"#C79B4B","orange":"#BF6B3D","black":"#2B2A28","brown":"#4A2A22","beige":"#C9B9A0"}
RENDER_COLOURS = ["grey","red","yellow","orange"]
PATTERN_NAMES = {"cosmic": "Interlocking", "cobble": "Random rows", "slab": "Grid", "slabst": "Staggered", "grip": "Stretcher bond", "diamond": "Diamond", "hex": "Honeycomb", "herringbone":"Herringbone","bond":"Running bond","basket":"Basket weave","stack":"Stack bond","zig":"Stretcher","ishape":"Stretcher","grid":"Grid","staggered":"Staggered","combo5":"Random modular","tiles":"Grid"}

FAQ = [
  ("How do I get the price of paver blocks in Bhopal?", "Send an enquiry with your area in square feet, the block you like, its thickness and colour, and your site location. Our sales team replies on WhatsApp with a quote for your quantity and site."),
  ("Which thickness do I need for a car driveway?", "60 mm works for a home driveway with occasional car use. 80 mm is the safer choice for daily cars, SUVs and colony roads. For trucks and forklifts, use 100 mm."),
  ("How many paver blocks are in one square foot?", "About 4.6 rectangular blocks, 2.8 zig-zag blocks, 2.6 I-shape blocks or 2.3 square blocks per sq ft. Add about 5% for cutting at the edges. The pattern studio and enquiry form work this out for you."),
  ("Do you deliver outside Bhopal?", "Yes. Besides Bhopal and Mandideep, we take orders for Obedullaganj, Raisen, Sehore, Vidisha, Narmadapuram and Indore. The delivery date depends on quantity and stock and is confirmed with your order."),
  ("What are uni pavers and Behaton pavers?", "They are trade names for two interlocking shapes. A uni paver is the zig-zag block: a common choice for driveways, parking, petrol pumps and industrial yards, because its wavy edges resist braking and turning wheels. A Behaton (I-shape or dumbbell) paver suits society internal roads, footpaths and commercial walkways. Hexagon pavers form a honeycomb that suits wide walkways, parks and plazas."),
  ("Will the colour fade?", "The pigment is mixed into the concrete, usually in the top layer of the block; it is not a coat of paint. All concrete pavers lighten slightly over years of sun; washing them once or twice a year keeps them bright."),
  ("Can I see the blocks before I order?", "Ask us before you visit. We will fix a time and tell you which blocks and colours we can show you at the sales office in MP Nagar, Bhopal, or at the factory in Mandideep."),
  ("Are pavers better than a concrete slab for a driveway?", "Pavers let rainwater drain through the joints, do not crack across the whole surface, and can be lifted and re-laid if a pipe or cable needs work. A cracked slab has to be broken out."),
]

# ---------- our own photographs (assets/img/real/, listed in docs/image-credits.md) ----------
# (file, colour key or "" where none applies, year taken, what it shows: English, Hindi). The first one is the product page's main picture.
REAL = {
  "zigzag": [("zigzag-trio", "red", 2021, "Red and grey zig-zag blocks with grip face", "पकड़दार सतह वाले लाल और ग्रे ज़िग-ज़ैग ब्लॉक"),
             ("zigzag-orange", "orange", 2021, "Orange zig-zag block with grip face", "पकड़दार सतह वाला नारंगी ज़िग-ज़ैग ब्लॉक")],
  "ishape": [("ishape-red", "red", 2021, "Red I-shape block with grip face", "पकड़दार सतह वाला लाल आई-शेप ब्लॉक"),
             ("mould-ishape", "", 2020, "A mould for the I-shape block", "आई-शेप ब्लॉक का साँचा")],
  "cosmic": [("cosmic-yellow", "yellow", 2021, "Yellow cosmic block with dotted face", "बिंदीदार सतह वाला पीला कॉस्मिक ब्लॉक"),
             ("cosmic-red", "red", 2021, "Red cosmic block with dotted face", "बिंदीदार सतह वाला लाल कॉस्मिक ब्लॉक")],
  "hexagon": [("hexagon-grooved", "grey", 2015, "Grooved hexagon tile with a 3D-cube face", "3D क्यूब वाली खाँचेदार हेक्सागन टाइल"),
              ("hexagon-plain", "grey", 2022, "Plain-faced grey hexagon block", "सादी सतह वाला ग्रे हेक्सागन ब्लॉक"),
              ("hexagon-stack", "grey", 2015, "Stacked grooved hexagon tiles", "एक के ऊपर एक रखी खाँचेदार हेक्सागन टाइलें")],
  "slate": [("slate-pair", "grey", 2018, "Grey and black slate-finish slabs", "स्लेट फ़िनिश वाले ग्रे और काले स्लैब")],
  "antiskid": [("antiskid-pair", "grey", 2022, "Grey and black anti-skid blocks, close-up", "ग्रे और काले एंटी-स्किड ब्लॉक, पास से")],
  "cobble": [("cobble-pair", "beige", 2026, "Beige and black cobble stones", "बेज और काले कोबल स्टोन")],
  "curved": [("kerbs-range", "grey", 2025, "Kerb stone profiles side by side", "अलग-अलग प्रोफ़ाइल के कर्ब स्टोन"),
             ("kerbs-stack", "grey", 2024, "Kerb stones stacked in the yard", "यार्ड में जमाए हुए कर्ब स्टोन"),
             ("kerbs-rows", "grey", 2024, "Rows of kerb stones in the yard", "यार्ड में क़तारों में रखे कर्ब स्टोन"),
             ("kerbs-pair", "grey", 2024, "Kerb stones with bevelled edges, close-up", "तिरछे किनारे वाले कर्ब स्टोन, पास से")],
  "tiles": [("tile-weave-yellow", "yellow", 2022, "Yellow brick-weave tile", "पीली ब्रिक-वीव टाइल"),
            ("tile-red", "red", 2024, "Red nine-square rock-face tile", "नौ खानों वाली लाल रॉक-फ़ेस टाइल"),
            ("tile-brown", "brown", 2023, "Brown nine-square rock-face tile", "नौ खानों वाली भूरी रॉक-फ़ेस टाइल"),
            ("tile-black", "black", 2023, "Black nine-square rock-face tile", "नौ खानों वाली काली रॉक-फ़ेस टाइल"),
            ("tile-weave-black", "black", 2022, "Black brick-weave tile", "काली ब्रिक-वीव टाइल")],
}
# factory and yard photos, all taken at Mandideep: file -> (year, English, Hindi)
FACTORY = {
  "mixer-press": (2015, "Mixer, block press, moulds and stone dust in the factory shed", "फ़ैक्ट्री शेड में मिक्सर, ब्लॉक प्रेस, साँचे और स्टोन डस्ट"),
  "floor-red": (2015, "Red cosmic blocks drying on the shed floor", "शेड के फ़र्श पर सूखते लाल कॉस्मिक ब्लॉक"),
  "floor-gloss": (2015, "Red cosmic blocks laid out to dry in the shed", "शेड में सूखने के लिए रखे लाल कॉस्मिक ब्लॉक"),
  "stacks-yellow": (2015, "Stacks of yellow cosmic blocks", "पीले कॉस्मिक ब्लॉक के ढेर"),
  "stacks-shed": (2016, "Red and yellow cosmic blocks stacked in the shed", "शेड में जमाए हुए लाल और पीले कॉस्मिक ब्लॉक"),
  "stacks-long": (2016, "Rows of stacked red cosmic blocks in the shed", "शेड में क़तारों में जमाए लाल कॉस्मिक ब्लॉक"),
  "yard-grey": (2016, "Grey zig-zag blocks stacked outside along a wall", "बाहर दीवार के साथ जमाए ग्रे ज़िग-ज़ैग ब्लॉक"),
  "yard-red": (2016, "Grey and red blocks stacked outside the shed", "शेड के बाहर जमाए ग्रे और लाल ब्लॉक"),
  "kerbs-stack": (2024, "Kerb stones stacked in the yard", "यार्ड में जमाए हुए कर्ब स्टोन"),
}
OTHER_REAL = {"samples-shelf": (2019, "Sample blocks on display", "नमूने के ब्लॉक")}
def real_info(name):
    """(year, English, Hindi) of one of our own photos in assets/img/real/."""
    return FACTORY.get(name) or OTHER_REAL.get(name) or next((y, en, hi) for xs in REAL.values() for f, _, y, en, hi in xs if f == name)
def real_label(year, text, hi=False): return f'{"हमारी फ़ोटो" if hi else "Our photo"}, {year} · {text}'

# licensed stock photos (Unsplash licence: free commercial use, no attribution required; credited in docs/image-credits.md)
STOCK = {
  "zigzag":[{"f":"stock/zigzag-laid","c":"grey","cap":"Grey zig-zag paving with red bands"},{"f":"stock/zigzag-parking","c":"grey","cap":"Zig-zag pavers in a parking bay"}],
  "ishape":[{"f":"stock/ishape-laid","c":"grey","cap":"Grey I-shape (Behaton) pavers laid"}],
  "rectangular":[{"f":"stock/rectangular-laid","c":"grey","cap":"Rectangular pavers in stretcher bond"},{"f":"stock/rectangular-terrace","c":"grey","cap":"Rectangular pavers on a garden terrace"}],
  "square":[{"f":"stock/square-grass","c":"grey","cap":"Square pavers with grass joints"}],
  "hexagon":[{"f":"stock/hexagon-walkway","c":"grey","cap":"Hexagon pavers in a honeycomb park walkway"}],
}
GEN_COLOUR = {"hexagon":"grey","slate":"grey","antiskid":"grey","cobble":"beige","speckled":"grey","curved":"grey","ishape":"red","tiles":"yellow","zigzag":"grey","rectangular":"grey","square":"grey","cosmic":"red"}
ONSITE_DIR = "assets/img/onsite/"   # AI-generated "laid on site" views made from the owner's prompts (docs/image-prompts-v2.md)
ONSITE_COLOUR = {"cosmic":"red","zigzag":"red","ishape":"grey","rectangular":"grey","square":"grey","combo5":"yellow","hexagon":"grey","slate":"black","cobble":"grey","speckled":"grey","curved":"grey"}
OPEN_LAID = {"hexagon"}
def images_of(p):
    """Published pictures of a product: our own photos first, then the laid-on-site view, the studio product image and stock photos.
    For our own photos "cap" describes what is seen (alt text); "label" and "hi" are the visible captions."""
    out = [{"f": "real/" + f, "c": c, "cap": f"{en}: photograph taken in {year}", "label": real_label(year, en), "hi": real_label(year, hi, True), "kind": "real"}
           for f, c, year, en, hi in REAL.get(p["id"], [])]
    if os.path.exists(ONSITE_DIR + p["id"] + ".webp"):
        out.append({"f": "onsite/" + p["id"], "c": ONSITE_COLOUR.get(p["id"], p["c"]), "cap": p["full"] + " shown laid (computer-generated illustration, not a site photo)", "kind": "onsite"})
    if os.path.exists(GEN_DIR + p["id"] + ".webp"):
        out.append({"f": "generated/" + p["id"], "c": GEN_COLOUR.get(p["id"], p["c"]), "cap": p["full"] + " (computer-generated picture)", "kind": "gen"})
    out += [dict(x, kind="stock") for x in STOCK.get(p["id"], [])]
    # a page opens with its first picture: where our own photo is old or unclear, the laid-on-site view goes first
    return sorted(out, key=lambda x: x["kind"] != "onsite") if p["id"] in OPEN_LAID else out

# ---------- generated product images ----------
# Drop a downloaded image named after the product id (e.g. zigzag.png, ishape.jpg) into
# assets/img/generated/; the build converts it to a 1200 px WebP and uses it as the
# product's main picture.
GEN_DIR = "assets/img/generated/"
def import_generated():
    from PIL import Image
    for f in os.listdir(GEN_DIR):
        name, ext = os.path.splitext(f)
        if ext.lower() in (".png", ".jpg", ".jpeg") and any(p["id"] == name for p in PRODUCTS):
            im = Image.open(GEN_DIR + f).convert("RGB")
            # cards are 4:3: extend a wide image with ground texture sampled from its own corners
            # (no mirroring, which would ghost the block), and cover the generator's corner watermark
            im = fill_ground(im)
            im.thumbnail((1200, 1200))
            im.save(GEN_DIR + name + ".webp", "WEBP", quality=84, method=6); os.remove(GEN_DIR + f)
def fill_ground(im):
    """Make a wide image 4:3 by extending its (already out-of-focus) ground above and below,
    and hide the generator's sparkle watermark in the bottom-right corner."""
    from PIL import Image, ImageFilter
    import numpy as np
    w, h = im.size
    ww, wh = int(w * .06), int(h * .08)                    # watermark corner: cover with the ground just left of it
    im.paste(im.crop((w - 2 * ww, h - wh, w - ww, h)).transpose(Image.FLIP_LEFT_RIGHT), (w - ww, h - wh))
    th = round(w * 3 / 4)
    if th <= h: return im
    pt = (th - h) // 2; pb = th - h - pt; band = max(8, h // 40); feather = h // 20
    rng = np.random.default_rng(7)
    def extend(strip, height):
        ext = strip.resize((w, height + feather), Image.BILINEAR).filter(ImageFilter.GaussianBlur(h / 60))
        a = np.asarray(ext).astype(np.float32); a += rng.normal(0, 4, a.shape[:2])[..., None]   # keep a little grain
        return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    top = extend(im.crop((0, 0, w, band)), pt); bot = extend(im.crop((0, h - band, w, h)), pb)
    out = Image.new("RGB", (w, th)); out.paste(top, (0, 0)); out.paste(bot, (0, pt + h - feather))
    ramp = np.linspace(0, 255, feather).astype("uint8")
    mask = Image.new("L", (w, h), 255); m = np.asarray(mask).copy()
    m[:feather] = ramp[:, None]; m[h - feather:] = ramp[::-1][:, None]
    out.paste(im, (0, pt), Image.fromarray(m))
    return out

# Visible picture labels. Only "real" pictures are our own photos: "gen" and "onsite" were made with
# an image generator and "stock" is from Unsplash (docs/image-credits.md), so the labels say so.
def img_label(img, hi=False):
    """The line under a large picture: img is a path under assets/img/, e.g. "onsite/zigzag", "stock/ishape-laid" or "real/yard-red"."""
    if img.startswith("real/"):
        year, en, hin = real_info(img[5:])
        return real_label(year, hin if hi else en, hi)
    if img.startswith("stock/"): return "स्टॉक फ़ोटो, हमारी साइट की नहीं" if hi else "Stock photo, not one of our sites"
    return "कंप्यूटर-निर्मित चित्र, असली साइट की फ़ोटो नहीं" if hi else "Computer-generated illustration, not a site photo"
def P(i): return next(p for p in PRODUCTS if p["id"] == i)
def colours_of(p):
    cs = [] if p.get("noRender") else list(RENDER_COLOURS)
    for x in PHOTOS.get(p["id"], []):
        if x["c"] not in cs: cs.append(x["c"])
    return cs
def laid_colours(p):
    """The colours of a product that have a computer-made picture of a laid floor in assets/img/laid/."""
    return [] if p.get("noRender") else [c for c in colours_of(p) if os.path.exists(f'assets/img/laid/{p["id"]}-{c}.webp')]
def _join_en(xs): return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else xs[0]
for _p in PRODUCTS:
    if "{colours}" in _p["answer"]:
        _p["answer"] = _p["answer"].replace("{colours}", _join_en([COLOURS[c].lower() for c in colours_of(_p)]))
def view_of(p, c, root, card=False):
    if card and c in laid_colours(p):
        return root + f'assets/img/laid/{p["id"]}-{c}.webp', False, f'{p["name"]} pattern in {COLOURS[c].lower()}'
    ims = [x for x in images_of(p) if x["kind"] != "real"]   # cards and spec sheets keep their pictures; our photos are on product pages
    ph = (ims[0] if ims and c == p["c"] else None) or next((x for x in ims if x["c"] == c), None) or (ims[0] if ims and p.get("noRender") else None)
    if ph: return root + f'assets/img/{ph["f"]}.webp', ph["kind"], ph["cap"]
    if p.get("noRender"): return root + "assets/img/stock/placeholder.webp", False, p["full"]
    return root + f'assets/img/laid/{p["id"]}-{c}.webp', False, f'{p["name"]} pattern preview in {COLOURS[c].lower()}'
def per_text(p):
    if p.get("per"): return f'≈ {p["per"]}'
    if p.get("perSet"): return f'1 set per {p["perSet"]} sq ft'
    return "Sold by running foot" if p["id"] == "curved" else "Ask us"
# how a range is named inside a sentence (one piece, several pieces), and the short word that links to it: "the zig-zag block"
NOUNS = {"rectangular": ("rectangular block", "rectangular blocks"), "zigzag": ("zig-zag block", "zig-zag blocks"), "ishape": ("I-shape block", "I-shape blocks"),
         "square": ("square block", "square blocks"), "combo5": ("Combo 5 set", "Combo 5 sets"), "diamond": ("diamond block", "diamond blocks"),
         "cosmic": ("cosmic block", "cosmic blocks"), "hexagon": ("hexagon tile", "hexagon tiles"), "slate": ("slate slab", "slate slabs"),
         "antiskid": ("anti-skid block", "anti-skid blocks"), "cobble": ("cobble stone paver", "cobble stone pavers"), "speckled": ("speckled block", "speckled blocks"),
         "curved": ("curved kerb", "kerb stones"), "tiles": ("paver tile", "paver tiles")}
def unit_of(p, n=2): return ("set" if p.get("perSet") else NOUNS[p["id"]][0].split()[-1] if NOUNS[p["id"]][0].split()[-1] in ("tile", "slab") else "block") + ("" if n == 1 else "s")
def link_words(pid, noun):
    """Text of a [[id]] link: the short name, and the noun that follows it in the sentence if there is one."""
    word = "paver tiles" if pid == "tiles" else NOUNS[pid][0].rsplit(" ", 1)[0]
    return f"{word} {noun}" if noun else word
LINK = re.compile(r"\[\[(\w+)\]\](?: (blocks?|sets?|slabs?|tiles?|pavers?|kerbs?)\b)?")
def link_text(m):
    t = link_words(m[1], m[2])
    return t[0].upper() + t[1:] if m.start() == 0 or m.string[:m.start()].endswith(". ") else t
def cover_text(p): return f'≈ {p["per"]:g} {unit_of(p, p["per"])} per sq ft' if p.get("per") else per_text(p)
def thick_text(p): return " / ".join(map(str, p["thick"])) + " mm" if p["thick"] else "On request"

# ---------- product page depth: comparison, laying and care notes, curated related products ----------
# Kept out of PRODUCTS so assets/js/data.js stays small. In the text, [[id]] links to a product page and
# [[g:slug|text]] links to a guide or use page (slug relative to the site root). No sizes, weights or
# thicknesses appear here unless PRODUCTS already has them; where a figure is unknown the text says so.
DETAILS = {
  "rectangular": dict(related=["zigzag", "ishape", "curved"], sections=[
    ("How it differs from the zig-zag block", "A rectangular block has straight sides, so it locks through the laying pattern and the sand in its joints rather than through its shape. Laid in herringbone it holds firm under turning cars; laid in running bond it is best kept to paths and light use. A [[zigzag]] locks on every side whatever the pattern, which is why it is the usual pick for busy parking. Choose rectangular when you want the classic brick look or more than one pattern on the same site. The [[g:guides/uni-paver-vs-behaton-vs-rectangular|uni vs Behaton vs rectangular guide]] compares all three."),
    ("Laying notes", "On driveways, lay herringbone so that no joint runs straight for long in the direction of travel. Keep running bond and basket weave for paths, porches and courtyards. Start from a fixed kerb, keep the lines true with a string, and cut the edge pieces with a block cutter rather than filling gaps with mortar. Our [[g:guides/how-to-lay-paver-blocks|laying guide]] covers the sub-base and sand bed."),
    ("Care notes", "Sweep regularly and top up the joint sand after the monsoon, because full joints keep the pattern locked. A single cracked or stained block can be lifted and replaced without breaking the floor around it."),
  ]),
  "zigzag": dict(related=["ishape", "rectangular", "curved"], sections=[
    ("How it differs from the I-shape block", "Both are interlocking blocks. The zig-zag (uni) block has many short wavy edges, which resist the sideways push of braking and turning wheels; it is the common choice for driveways, petrol pumps and car parks. The [[ishape]] (Behaton) block is larger, so fewer blocks cover the same area, and its I profile spreads load along society roads and truck yards. For a plain brick look in several patterns, see the [[rectangular]] block."),
    ("Laying notes", "Lay zig-zag blocks in stretcher rows across the main direction of traffic, tight against a kerb on every open edge. Compact the blocks, brush dry sand into the joints and compact again until the joints are full. Where trucks or forklifts run, build the deeper sub-base the [[g:guides/60mm-vs-80mm-vs-100mm-paver-blocks|thickness guide]] describes."),
    ("Care notes", "Soak fresh oil spots with sawdust before they set, and wash the floor once or twice a year. Check the joints after each monsoon; a floor with full joints stays locked for years."),
  ]),
  "ishape": dict(related=["zigzag", "rectangular", "curved"], sections=[
    ("How it differs from the zig-zag block", "The I-shape (Behaton or dumbbell) block is wider than the [[zigzag]] block and locks into four neighbours through its waisted sides. Fewer, larger blocks make a quicker lay on long society roads and wide yards. The zig-zag block has more interlocking edge per square foot and is the usual pick where cars brake and turn tightly, such as at petrol pumps and parking entries."),
    ("Laying notes", "Lay I-shape blocks in stretcher rows with the long side across the direction of traffic. Set kerbs along both edges of a road before laying, and keep a camber or fall so that rainwater runs to the kerb line. For yards that take trucks, use the 100 mm block on a well-compacted stone sub-base."),
    ("Care notes", "On roads and yards, sweep grit away before it grinds into the surface, and refill joints where water has washed the sand out. A block damaged by a dropped load can be lifted and replaced on its own."),
  ]),
  "square": dict(related=["slate", "speckled", "rectangular"], sections=[
    ("How it differs from the rectangular block", "A square block gives a calm, even grid, while the [[rectangular]] block offers herringbone and other patterns that lock better under turning cars. For a stone-like face on a terrace or patio, look at the [[slate]] slab or the [[speckled]] block. Square blocks suit courtyards, terraces and paths, and the 80 mm block can take light car use."),
    ("Laying notes", "Lay square blocks in a straight grid or staggered by half a block. A staggered layout hides small differences in line and holds together a little better where cars cross. Keep joints even and fill them fully with dry sand."),
    ("Care notes", "Sweep and wash as needed. On terraces, make sure water can drain off the edge so it does not stand in the joints."),
  ]),
  "combo5": dict(related=["cobble", "slate", "cosmic"], sections=[
    ("How it differs from cobble stone pavers", "Both give a natural-stone look. The Combo 5 set mixes five block sizes in a random pattern with a smooth face, and it comes in 60 and 80 mm for paths and light driveways. [[cobble]] blocks have a rough split face for a heritage feel. For a flowing decorative floor, see the [[cosmic]] block."),
    ("Laying notes", "Open the sets and mix the five sizes as you lay so that no size repeats in a line. If you use two colours, mix them from different pallets across the whole area rather than laying one colour first. Set kerbs before laying so that the random edge is cut neatly against a fixed line."),
    ("Care notes", "Sweep and wash as needed and keep the joints full of sand. Keep a few spare sets from the same batch for future repairs, so that colour and size match."),
  ]),
  "diamond": dict(related=["cosmic", "hexagon", "antiskid"], sections=[
    ("How it differs from the cosmic block", "Both are decorative interlocking blocks. Diamond blocks come in 60 and 80 mm, lock edge to edge in a crisp lattice and look best in two colours laid in alternate rows. [[cosmic]] blocks are 60 mm thick, with three curved arms for a flowing pattern. For a grooved honeycomb face on wide walkways, see the [[hexagon]] tile, and for ramps and steps the [[antiskid]] block."),
    ("Laying notes", "Plan the colour rows before you start and lay from a straight kerb, checking the lattice lines with a string every few rows. Diamond shapes leave triangular gaps at straight edges, so allow time and a block cutter for edge pieces. Ask us for the size of the block when you plan the layout."),
    ("Care notes", "Wash entrances and forecourts regularly, since they carry the most dirt. Keep spare blocks of each colour from the same batch for future repairs."),
  ]),
  "cosmic": dict(related=["diamond", "antiskid", "combo5"], sections=[
    ("How it differs from the diamond block", "Both are decorative interlocking blocks. The cosmic block is 60 mm thick; its three curved arms give flowing rows, and its dotted face gives grip underfoot. The [[diamond]] block forms a crisp straight lattice and also comes in 80 mm, for places where cars drive every day. If grip on a slope or step is the main need, the [[antiskid]] block is made for that; for a random stone look, see the [[combo5]] set."),
    ("Laying notes", "Lay cosmic blocks in rows, each arm locked into the next block, starting from a straight kerb. Curved arms leave shaped gaps at the edges, so plan for cut pieces or a border of plain blocks inside the kerb. Ask us for the size of the block when you plan the layout."),
    ("Care notes", "Brush dirt out of the dotted face with a stiff broom and wash once or twice a year. Refill the joints after the monsoon so the arms stay locked."),
  ]),
  "hexagon": dict(related=["speckled", "slate", "diamond"], sections=[
    ("How it differs from the diamond block", "The hexagon tile is a foot-traffic paver whose three grooved faces read as a 3D cube in a honeycomb. The [[diamond]] block is a 60 or 80 mm interlocking block for entrances and light cars. Choose hexagon for wide walkways, parks, plazas and lobbies; choose diamond where cars also cross. For a smooth, refined face indoors and on terraces, see the [[speckled]] block or the [[slate]] slab."),
    ("Laying notes", "The cube effect only works when every tile faces the same way, so set out the first row carefully against a straight line and check the direction of the grooves as you go. Plan the edges: a honeycomb meets a straight kerb with part tiles. Ask us for the size and thickness of the tile when you plan the base, and confirm with us before you lay it anywhere cars drive."),
    ("Care notes", "Sweep dust out of the grooves and wash with water and a stiff broom. On shaded walkways, scrub any moss early so the grooves keep their grip."),
  ]),
  "slate": dict(related=["speckled", "antiskid", "cobble"], sections=[
    ("How it differs from the speckled block", "Both are finishes for foot traffic. The slate slab has a rippled, veined face that looks like split natural stone, so it suits gardens, patios and farmhouse landscaping. The [[speckled]] block has a smooth face scattered with stone chips, closer to terrazzo, for lobbies and terraces. Where people walk on wet ground, such as poolsides and ramps, the [[antiskid]] block has a grip face made for it. For a rougher heritage look, see [[cobble]] pavers."),
    ("Laying notes", "Slate slabs are for paths, patios and poolsides, not driveways. Lay them in a straight grid or staggered, on a level, well-compacted bed, with a gentle fall so that rain runs off the face. A staggered layout looks closer to natural stone paving, while a straight grid looks neater around a square patio or a pool. Dry-lay the first few slabs and turn some of them round, so that the same ripple does not repeat side by side. Around a pool, keep the fall away from the water. Ask us for the size and thickness of the slab for your layout, and confirm with us before you plan the base."),
    ("Care notes", "Wash the textured face with water and a stiff brush; avoid acid cleaners, which etch concrete. A breathable sealer deepens the colour and helps against stains on patios. Our [[g:guides/paver-block-maintenance|care guide]] covers stains and moss."),
  ]),
  "antiskid": dict(related=["slate", "speckled", "tiles"], sections=[
    ("How it differs from the slate slab", "Both suit wet areas, but they do different jobs. The anti-skid block has a fine leather-grain face made for grip on ramps, steps, poolsides and monsoon walkways, and it can take light car use. The [[slate]] slab is chosen for its natural-stone look on foot-traffic paths and patios. For a smooth decorative floor in a dry lobby or terrace, see the [[speckled]] block; for a flat tile laid on mortar, see [[tiles]]."),
    ("Laying notes", "On ramps, lay the blocks so that the slope runs along the line of travel and keep the joints tight; fix a kerb or edge restraint at the bottom of every slope so the floor cannot creep downhill. Leave a fall so that water drains off the surface rather than standing in the grain. Ask us for the size and thickness of the block, and confirm with us whether it suits the vehicles that will use your ramp."),
    ("Care notes", "Grip depends on a clean face. Scrub off moss and algae in shaded wet spots, sweep grit away, and wash the surface before the monsoon. Avoid wax or gloss sealers, which can make the face slippery."),
  ]),
  "cobble": dict(related=["combo5", "slate", "curved"], sections=[
    ("How it differs from the Combo 5 set", "Both give a natural-stone look. Cobble stone pavers are chunky with a rough split face, for heritage driveways, courtyards, tree surrounds and edging. The [[combo5]] set is smooth-faced, mixes five block sizes and comes in 60 and 80 mm for paths and light driveways. For a flatter stone look on a patio, see the [[slate]] slab. Cobbles also make a neat border inside a [[curved]] kerb."),
    ("Laying notes", "Lay cobbles in random rows or in fan arcs, and keep the joints a little wider and fully packed with sand so the split faces sit level with each other. Around trees, leave room for the trunk and roots to grow. For driveways, ask us for the size and thickness of the cobble and confirm with us that it suits your vehicles before you plan the base."),
    ("Care notes", "Brush joints clear of weeds and refill them with dry sand. The rough face hides dust, but wash it once or twice a year to keep the colour fresh."),
  ]),
  "speckled": dict(related=["slate", "hexagon", "antiskid"], sections=[
    ("How it differs from the slate slab", "The speckled block has a smooth face scattered with stone chips, a refined terrazzo look for lobbies, porches, terraces and clubhouse paths. The [[slate]] slab has a textured split-stone face for gardens and patios. Smooth faces can be slick when wet, so for ramps, steps and poolsides choose the [[antiskid]] block. For a patterned walkway, see the [[hexagon]] tile."),
    ("Laying notes", "Speckled blocks are for foot traffic. Lay them in a grid or staggered on a level base and keep a fall so that rain runs off. Under covered porches and lobbies, the same base and sand-joint method applies as outdoors. Ask us for the size and thickness of the block and confirm with us before you plan the base."),
    ("Care notes", "Sweep grit off regularly, because grit scratches a smooth face more than a textured one. Wash with a mild detergent and avoid acid cleaners. A breathable sealer helps the chips stand out and resists stains."),
  ]),
  "curved": dict(related=["zigzag", "rectangular", "cobble"], sections=[]),
  "tiles": dict(related=["antiskid", "speckled", "square"], sections=[
    ("How it differs from paver blocks", "Paver tiles are thin flat tiles, 25 or 30 mm thick, laid on a mortar bed over a concrete or screed base. Paver blocks such as the [[square]] block are solid and laid dry on sand, so they drain through the joints and can be lifted and re-laid. Choose tiles to finish a terrace, footpath or building surround on an existing slab; choose blocks for ground paving. Where grip is the main need, see the [[antiskid]] block."),
    ("Laying notes", "Lay tiles on a mortar bed over a sound, level base with a fall for drainage, and fill the joints with mortar. Mix tiles from several pallets as you lay to spread any small colour difference. Let the mortar set before people walk on it."),
    ("Care notes", "Wash with water and a stiff broom, and use a mild detergent on stains. Avoid acid cleaners, which etch concrete. Replace a cracked tile by cutting out its mortar and bedding a new one from the same batch."),
  ]),
}

# Kerb stones: a fuller page. Straight and curved kerbs are in PRODUCTS; other profiles are confirmed per order.
KERB_SECTIONS = [
  ("Kerb stones for Bhopal", "We supply concrete kerb stones from our sales office in MP Nagar, Bhopal. Our factory is in Mandideep, about 25 km away on NH-46. Straight and curved kerbs are used for colony and society roads, driveway and parking edges, medians, roundabouts, tree rings and garden beds. They can travel on the same truck as the paver blocks they hold in place. The delivery date is confirmed with your order, because it depends on the quantity and what is in stock."),
  ("Kerb stone, curb stone or curve stone?", "They are the same product. Kerb is the British and Indian spelling, curb is the American spelling, and many buyers in Bhopal call it curve stone. Whatever the name, it is the concrete edging that stands along the side of a road, driveway or parking area, not part of the floor itself. It sits a little higher than the paving, marks where the road ends and the footpath or garden begins, and stops the paver blocks from spreading outwards."),
  ("Kerb types and where each one goes", "Straight kerbs line roads, colony streets, driveways and parking edges. Curved kerbs follow bends, roundabouts, cul-de-sac heads, tree rings and garden beds; a straight kerb cut to follow a curve leaves a jagged edge and wide joints. Drop kerbs bring the kerb line down to road level at gates, driveway entries and ramps, so wheels, wheelchairs and trolleys can cross. Channel kerbs are shallow dished units laid along the kerb line to carry rainwater to a drain. We supply straight and curved kerbs; tell us where you need drop or channel kerbs and we confirm what we can supply for your layout. The [[g:guides/kerb-stone-types|kerb stone types guide]] compares each type in a table."),
  ("How kerbs hold paving in place", "Paver blocks stay put because each block is wedged against its neighbours with sand packed into the joints. That only works if the outside row cannot move. Without a kerb, the edge blocks creep outwards under wheels and rain, the joints open, and the floor loosens from the edge inwards. A kerb set in concrete is the fixed frame the whole floor pushes against, so it goes in before the sand bed and the blocks."),
  ("Laying kerb stones", "Dig a trench along the edge, lay a bed of lean concrete, and set each kerb on the fresh bed to a string line at the right height and fall. Pour a concrete haunch along the back of the kerb, on the side away from the paving, so it cannot tip outwards. Keep the joints between kerbs narrow and even. Let the concrete harden for a few days before a plate compactor runs alongside. Our [[g:guides/how-to-lay-paver-blocks|laying guide]] shows where kerbs fit in the full build-up."),
  ("Kerbs and drainage", "The kerb line decides where rainwater goes. Give the paving a fall towards the kerb and leave outlets or a channel to a drain at the low points. On black cotton soil this matters even more; see [[g:guides/paving-black-cotton-soil-monsoon|paving on black cotton soil]]."),
  ("Which blocks to pair with kerbs", "On driveways and colony roads, kerbs usually frame [[zigzag]] or [[rectangular]] blocks; on society roads and yards, [[ishape]] blocks. In gardens, a curved kerb with a border of [[cobble]] pavers makes a neat tree ring or bed edge."),
  ("How to order kerbs", "Kerbs are supplied by the running foot. Walk the site and measure each type separately: straight runs along each edge, the radius of every curve, and each gate or crossing where a drop is needed. Add a few spares for breakage and later repairs. Send the list with your block order; we confirm profiles and sizes for your layout, so confirm with us before you set out the trench."),
]

def thickness_answer(p):
    """Thickness advice that is correct for one, two or three options and never puts a decorative block under trucks or forklifts."""
    t, full = p["thick"], p["full"]
    heavy, drive = "heavy" in p["uses"], "drive" in p["uses"]
    opts = " and ".join(f"{x} mm" for x in t) if len(t) < 3 else ", ".join(f"{x} mm" for x in t[:-1]) + f" and {t[-1]} mm"
    one = full.endswith("Set")
    lead = f"{full} {'comes' if one else 'come'} in {t[0]} mm only." if len(t) == 1 else f"{full} {'comes' if one else 'come'} in {opts}."
    if not drive and not heavy:
        body = (" They are for foot traffic." if len(t) == 1 else f" Both are for foot traffic; {t[-1]} mm gives more margin on busy public paths.") + " Ask us before using them anywhere vehicles drive or park."
    elif heavy:
        parts = {60: "60 mm for paths and home driveways with occasional cars", 80: "80 mm for daily cars, SUVs and colony roads", 100: "100 mm where trucks, buses or forklifts drive"}
        body = " Use " + "; ".join(parts.get(x, f"{x} mm") for x in t) + "."
    else:
        if len(t) == 1: body = " They suit paths, courtyards and occasional cars; where cars drive every day, choose a block that comes in 80 mm."
        else: body = f" Use {t[0]} mm for paths, courtyards and occasional cars, and {t[-1]} mm where cars drive every day."
        body += f" {'It is' if one else 'They are'} not meant for trucks or forklifts; for those, use 100 mm zig-zag or I-shape blocks."
    return lead + body + " Our team confirms the right thickness for your site."
