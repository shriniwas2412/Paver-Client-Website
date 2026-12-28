"""Picture cards for the pages by use and the guides, English and Hindi: the picture, the short title and the one line of
advice on each card. Styles are the ".tc" block in assets/css/site.css.

Every picture says what it is (our photo, a stock photo or a computer picture): as a tag on the picture on wide screens and
in the line under the grid everywhere."""
from .util import e
from .products import P, view_of
from .viewer import small

KIND = {False: dict(real="Our photo", stock="Stock photo", made="Computer picture"),
        True: dict(real="हमारी फ़ोटो", stock="स्टॉक फ़ोटो", made="कंप्यूटर चित्र")}
NOTE = {False: "The pictures are our own photos, stock photos and computer-generated scenes. Each one is marked on its page.",
        True: "ये चित्र हमारी अपनी फ़ोटो, स्टॉक फ़ोटो और कंप्यूटर से बने दृश्य हैं। हर चित्र के पेज पर लिखा है कि वह क्या है।"}
def kind_of(img): return {"real": "real", "stock": "stock"}.get(img.split("/")[0], "made")

# one line of advice per use; the numbers are the ones in uses.USES
USE_TIPS = {
  "paver-blocks-for-driveway": ("60 mm blocks for an occasional car, 80 mm for daily cars and SUVs.", "कभी-कभार कार के लिए 60 mm ब्लॉक, रोज़ की कारों और एसयूवी के लिए 80 mm।"),
  "parking-paver-blocks": ("80 mm blocks for cars, 100 mm where buses, trucks or vans come in.", "कारों के लिए 80 mm ब्लॉक; जहाँ बस, ट्रक या वैन आएँ, वहाँ 100 mm।"),
  "society-road-paver-blocks": ("80 mm on the road, 60 mm on the footpath, kerb stones on both edges.", "सड़क पर 80 mm, फ़ुटपाथ पर 60 mm, और दोनों किनारों पर कर्ब स्टोन।"),
  "petrol-pump-paver-blocks": ("100 mm blocks, because tankers brake and turn on the same spot all day.", "100 mm ब्लॉक, क्योंकि टैंकर दिन भर एक ही जगह ब्रेक लगाते और मुड़ते हैं।"),
  "factory-yard-paver-blocks": ("100 mm blocks for trucks, in M50 grade where forklifts run.", "ट्रकों के लिए 100 mm ब्लॉक; जहाँ फ़ोर्कलिफ़्ट चलें, वहाँ M50 ग्रेड।"),
  "shopping-mall-paver-blocks": ("60 mm in the plaza, 80 mm in parking, 100 mm in the service yard.", "प्लाज़ा में 60 mm, पार्किंग में 80 mm, सर्विस यार्ड में 100 mm।"),
  "school-college-campus-paver-blocks": ("60 mm on walkways, 80 mm on campus roads, 100 mm in the bus bay.", "पैदल रास्तों पर 60 mm, कैंपस की सड़कों पर 80 mm, बस की जगह पर 100 mm।"),
  "hospital-paver-blocks": ("60 mm on walkways, 80 mm in the ambulance bay, 100 mm in the supply yard.", "पैदल रास्तों पर 60 mm, एंबुलेंस की जगह पर 80 mm, सप्लाई यार्ड में 100 mm।"),
  "stadium-sports-complex-paver-blocks": ("60 to 80 mm on concourses, 80 mm in car parks, 100 mm where coaches turn.", "दर्शकों के रास्तों पर 60 से 80 mm, कार पार्किंग में 80 mm, जहाँ बसें मुड़ें वहाँ 100 mm।"),
  "footpath-public-works-paver-blocks": ("60 mm on the footpath, 80 mm where vehicles cross it.", "फ़ुटपाथ पर 60 mm, और जहाँ से गाड़ियाँ निकलें वहाँ 80 mm।"),
  "garden-landscape-paver-blocks": ("60 mm blocks and decorative finishes, on a lighter stone base.", "60 mm ब्लॉक और सजावटी फ़िनिश, हल्के गिट्टी के बेस पर।"),
}
# three other uses shown at the end of each use page
USE_NEXT = {
  "paver-blocks-for-driveway": ("garden-landscape-paver-blocks", "society-road-paver-blocks", "parking-paver-blocks"),
  "parking-paver-blocks": ("shopping-mall-paver-blocks", "society-road-paver-blocks", "petrol-pump-paver-blocks"),
  "society-road-paver-blocks": ("footpath-public-works-paver-blocks", "parking-paver-blocks", "paver-blocks-for-driveway"),
  "petrol-pump-paver-blocks": ("factory-yard-paver-blocks", "parking-paver-blocks", "society-road-paver-blocks"),
  "factory-yard-paver-blocks": ("petrol-pump-paver-blocks", "parking-paver-blocks", "society-road-paver-blocks"),
  "shopping-mall-paver-blocks": ("parking-paver-blocks", "footpath-public-works-paver-blocks", "hospital-paver-blocks"),
  "school-college-campus-paver-blocks": ("stadium-sports-complex-paver-blocks", "footpath-public-works-paver-blocks", "garden-landscape-paver-blocks"),
  "hospital-paver-blocks": ("school-college-campus-paver-blocks", "parking-paver-blocks", "shopping-mall-paver-blocks"),
  "stadium-sports-complex-paver-blocks": ("parking-paver-blocks", "school-college-campus-paver-blocks", "shopping-mall-paver-blocks"),
  "footpath-public-works-paver-blocks": ("society-road-paver-blocks", "school-college-campus-paver-blocks", "garden-landscape-paver-blocks"),
  "garden-landscape-paver-blocks": ("paver-blocks-for-driveway", "footpath-public-works-paver-blocks", "school-college-campus-paver-blocks"),
}

# guides: picture, the part to keep when it is cropped, short titles, one line each, and three guides to read next
_G = "guides/"
GUIDE_CARDS = {
  _G + "how-to-lay-paver-blocks": dict(img="build/step-5", top="build/floor", at="50% 62%", t=("How to lay paver blocks", "पेवर ब्लॉक कैसे बिछाएँ"),
    tip=("Six steps, from digging to joint sand, with the depth each load needs.", "खुदाई से जोड़ों की रेत तक छह क़दम, और हर भार के लिए गहराई।"),
    nxt=("60mm-vs-80mm-vs-100mm-paver-blocks", "paving-black-cotton-soil-monsoon", "kerb-stone-types")),
  _G + "paver-block-maintenance": dict(img="build/step-6", at="50% 60%", t=("Care and maintenance", "देखभाल और रखरखाव"),
    tip=("Cleaning, stains, weeds, joint sand and sunken patches.", "सफ़ाई, दाग़, खरपतवार, जोड़ों की रेत और धँसी हुई जगह।"),
    nxt=("how-to-lay-paver-blocks", "paving-black-cotton-soil-monsoon", "choosing-paver-block-colours")),
  _G + "paver-block-price-bhopal": dict(img="real/yard-red", at="70% 60%", t=("What decides the price in Bhopal", "भोपाल में रेट किससे तय होता है"),
    tip=("Thickness, shape, colour, quantity and distance: what moves the rate.", "मोटाई, आकार, रंग, मात्रा और दूरी: रेट इन्हीं से बदलता है।"),
    nxt=("how-many-paver-blocks-do-i-need", "60mm-vs-80mm-vs-100mm-paver-blocks", "paver-block-quality-checks-before-buying")),
  _G + "60mm-vs-80mm-vs-100mm-paver-blocks": dict(img="build/thickness", sq="build/thickness-sq", t=("60, 80 or 100 mm?", "60, 80 या 100 mm?"),
    tip=("People, cars or trucks: the block and the stone base each one needs.", "पैदल, कार या ट्रक: किसके लिए कौन-सा ब्लॉक और कितना बेस।"),
    nxt=("how-to-lay-paver-blocks", "paver-block-grades-is-15658", "how-many-paver-blocks-do-i-need")),
  _G + "paver-blocks-vs-tiles-vs-concrete-driveway": dict(img="onsite/rectangular", t=("Pavers, concrete or tiles for a driveway?", "ड्राइववे के लिए पेवर, कंक्रीट या टाइल्स?"),
    tip=("Load, grip, rainwater, cracks and repairs, side by side.", "भार, पकड़, बारिश का पानी, दरारें और मरम्मत: तीनों की तुलना।"),
    nxt=("60mm-vs-80mm-vs-100mm-paver-blocks", "interlocking-tiles-vs-paver-blocks", "how-to-lay-paver-blocks")),
  _G + "paver-block-sizes-weight-per-sq-ft": dict(img="real/samples-shelf", at="35% 60%", t=("Sizes, weights and blocks per sq ft", "साइज़, वज़न और प्रति वर्ग फ़ुट ब्लॉक"),
    tip=("Size, weight and count for every common shape, with a worked example.", "हर आम आकार का साइज़, वज़न और गिनती, हल किए उदाहरण के साथ।"),
    nxt=("how-many-paver-blocks-do-i-need", "60mm-vs-80mm-vs-100mm-paver-blocks", "uni-paver-vs-behaton-vs-rectangular")),
  _G + "paver-block-grades-is-15658": dict(img="real/mixer-press", at="45% 50%", t=("Grades and IS 15658 in plain words", "ग्रेड और IS 15658, सरल भाषा में"),
    tip=("What M30, M35 and M40 mean, and which grade suits which traffic.", "M30, M35 और M40 का मतलब, और किस ट्रैफ़िक के लिए कौन-सा ग्रेड।"),
    nxt=("paver-block-quality-checks-before-buying", "60mm-vs-80mm-vs-100mm-paver-blocks", "paver-block-sizes-weight-per-sq-ft")),
  _G + "kerb-stone-types": dict(img="real/kerbs-rows", t=("Kerb stone types", "कर्ब स्टोन के प्रकार"),
    tip=("Barrier, mountable, flush, drop and curved kerbs, and where each one goes.", "बैरियर, माउंटेबल, फ़्लश, ड्रॉप और घुमावदार कर्ब, और कौन-सा कहाँ लगता है।"),
    nxt=("how-to-lay-paver-blocks", "paver-blocks-vs-cc-road", "how-many-paver-blocks-do-i-need")),
  _G + "uni-paver-vs-behaton-vs-rectangular": dict(img="real/ishape-red", t=("Zig-zag, I-shape or rectangular?", "ज़िग-ज़ैग, आई-शेप या रेक्टैंगुलर?"),
    tip=("How each shape locks, and which one suits your load.", "हर आकार कैसे फँसता है, और आपके भार के लिए कौन-सा ठीक है।"),
    nxt=("paver-block-patterns-herringbone-running-bond-basket-weave", "60mm-vs-80mm-vs-100mm-paver-blocks", "paver-block-sizes-weight-per-sq-ft")),
  _G + "interlocking-tiles-vs-paver-blocks": dict(img="real/tile-red", at="50% 40%", t=("Interlocking tiles or paver blocks?", "इंटरलॉकिंग टाइल्स या पेवर ब्लॉक?"),
    tip=("One product with two names, and a thin tile that is something else.", "एक ही चीज़ के दो नाम, और एक पतली टाइल जो अलग चीज़ है।"),
    nxt=("uni-paver-vs-behaton-vs-rectangular", "60mm-vs-80mm-vs-100mm-paver-blocks", "paver-blocks-vs-tiles-vs-concrete-driveway")),
  _G + "paving-black-cotton-soil-monsoon": dict(img="build/step-2", at="50% 60%", t=("Black cotton soil and the monsoon", "काली मिट्टी और मानसून"),
    tip=("Why paving on clay sinks after the rain, and the layers that prevent it.", "चिकनी मिट्टी पर फ़र्श बारिश के बाद क्यों धँसता है, और कौन-सी परतें उसे रोकती हैं।"),
    nxt=("how-to-lay-paver-blocks", "60mm-vs-80mm-vs-100mm-paver-blocks", "kerb-stone-types")),
  _G + "paver-blocks-vs-cc-road": dict(img="onsite/ishape", at="50% 70%", t=("Paver road or concrete road?", "पेवर रोड या सीसी रोड?"),
    tip=("Opening time, pipe repairs, cracks and upkeep compared for colony roads.", "कॉलोनी की सड़क: कब खुलेगी, पाइप की मरम्मत, दरारें और देखभाल।"),
    nxt=("60mm-vs-80mm-vs-100mm-paver-blocks", "kerb-stone-types", "uni-paver-vs-behaton-vs-rectangular")),
  _G + "paver-block-patterns-herringbone-running-bond-basket-weave": dict(img="scenes/after", t=("Laying patterns", "बिछाई के पैटर्न"),
    tip=("Herringbone for wheels, running bond for paths, basket weave for looks.", "पहियों के लिए हेरिंगबोन, रास्तों के लिए रनिंग बॉन्ड, सजावट के लिए बास्केट वीव।"),
    nxt=("uni-paver-vs-behaton-vs-rectangular", "choosing-paver-block-colours", "how-many-paver-blocks-do-i-need")),
  _G + "how-many-paver-blocks-do-i-need": dict(img="real/stacks-long", at="75% 60%", t=("How many blocks do I need?", "मुझे कितने ब्लॉक चाहिए?"),
    tip=("Measure, multiply by blocks per sq ft, add 5% for cuts.", "एरिया नापिए, प्रति वर्ग फ़ुट ब्लॉक से गुणा कीजिए, कटाई के लिए 5% जोड़िए।"),
    nxt=("paver-block-sizes-weight-per-sq-ft", "paver-block-patterns-herringbone-running-bond-basket-weave", "paver-block-price-bhopal")),
  _G + "paver-block-quality-checks-before-buying": dict(img="real/zigzag-trio", t=("Quality checks before you buy", "ख़रीदने से पहले क्वालिटी की जाँच"),
    tip=("Eight simple checks, from sharp edges to the test report.", "आठ आसान जाँचें, सही किनारों से लेकर टेस्ट रिपोर्ट तक।"),
    nxt=("paver-block-grades-is-15658", "paver-block-price-bhopal", "choosing-paver-block-colours")),
  _G + "choosing-paver-block-colours": dict(img="onsite/cosmic", at="50% 70%", t=("Choosing colours", "रंग कैसे चुनें"),
    tip=("Which colours hide stains, stay cooler and work well together.", "कौन-से रंग दाग़ छिपाते हैं, कम गर्म होते हैं और साथ में अच्छे लगते हैं।"),
    nxt=("paver-block-patterns-herringbone-running-bond-basket-weave", "paver-block-maintenance", "paver-block-quality-checks-before-buying")),
}

def _tile(href, title, tip, img, root, hi, at="", meta="", level=3, sq=""):
    """One card. The whole card is the link (the title's ::after covers it), and the picture is decoration beside the title.
    sq: a square picture for phones, where a crop of the wide one would lose something that matters."""
    src = f"{root}assets/img/{img}.webp"
    s, m = small(src, root, "c", 260, 66), small(src, root, "m", 560, 66)
    pos = f' style="object-position:{at}"' if at else ""
    more = f'<p class="tc-m">{meta}</p>' if meta else ""
    if sq: sq = f'<source media="(max-width: 700px)" srcset="{small(f"{root}assets/img/{sq}.webp", root, "c", 260, 70)[0]}">'
    return (f'<li class="tc"><div class="tc-ph">{"<picture>" + sq if sq else ""}<img src="{m[0]}" srcset="{s[0]} {s[1]}w, {m[0]} {m[1]}w" sizes="(max-width: 700px) 130px, (min-width: 1080px) 400px, 46vw" alt="" '
            f'width="{m[1]}" height="{m[2]}" loading="lazy"{pos}>{"</picture>" if sq else ""}<span class="tc-k">{KIND[hi][kind_of(img)]}</span></div>'
            f'<div class="tc-b"><h{level}><a href="{href}">{e(title)}</a></h{level}><p>{e(tip)}</p>{more}</div></li>')

def grid(cards, hi=False, note=True, cls=""):
    line = f'\n  <p class="note card-note">{NOTE[hi]}</p>' if note else ""
    return f'<ul class="tcs{cls}">{"".join(cards)}</ul>{line}'

def use_card(u, root, hi=False, level=3):
    if hi:
        from .hindi_uses import HI_USES  # imported here: hindi_uses.py imports this module
        title, base = HI_USES[u["slug"]]["short"], "गिट्टी का बेस"
    else: title, base = u["short"], "Stone base"
    return _tile(f'{root}{"hi/" if hi else ""}uses/{u["slug"]}/', title, USE_TIPS[u["slug"]][hi], u["img"], root, hi, meta=f'{base} <span class="nb">{e(u["build"]["base"])}</span>', level=level)

def pick_rows(picks, root, hi=False):
    """The blocks suggested for a job or a town: a small picture, the name and why it suits. picks: (product id, reason)."""
    from .hindi import HI_NAMES, hi_href  # imported here: hindi.py imports the modules that import this one
    out = ""
    for i, why in picks:
        p = P(i)
        src = view_of(p, p["c"], root, card=True)[0]
        m = small(src, root, "c", 260, 66)
        name, href = (HI_NAMES[i], hi_href(p, root)) if hi else (p["full"], f'{root}products/{p["slug"]}/')
        out += (f'<li class="tc"><div class="tc-ph"><img src="{m[0]}" alt="" width="{m[1]}" height="{m[2]}" loading="lazy"></div>'
                f'<div class="tc-b"><h3><a href="{href}">{e(name)}</a></h3><p>{e(why)}</p></div></li>')
    note = ("ब्लॉक के चित्र कंप्यूटर से बने हैं। ज़्यादातर प्रोडक्ट पेज पर हमारी अपनी फ़ोटो भी हैं।" if hi else
            "The block pictures are computer-generated. Most product pages also show our own photos.")
    return f'<ul class="tcs row n{len(picks)}">{out}</ul>\n  <p class="note card-note">{note}</p>'

def layers(root, hi=False):
    """The cut-away picture of a paver floor, next to the build-up table."""
    src = root + "assets/img/build/floor.webp"
    m = small(src, root, "l", 600, 70)
    alt, cap = (("पेवर फ़र्श का कटा हुआ चित्र: दबाई हुई मिट्टी, गिट्टी, रेत, ज़िग-ज़ैग ब्लॉक और किनारे पर कर्ब स्टोन", "कंप्यूटर से बना चित्र: नीचे से ऊपर मिट्टी, गिट्टी, रेत और ब्लॉक।") if hi else
                ("Cut-away picture of a paver floor: compacted soil, crushed stone, a sand bed and zig-zag blocks held by kerb stones", "Computer-generated picture: soil, crushed stone, sand and blocks, from the bottom up."))
    return f'<figure class="layers"><img src="{m[0]}" alt="{e(alt)}" width="{m[1]}" height="{m[2]}" loading="lazy"><figcaption class="note">{cap}</figcaption></figure>'

def notes(items, flow=False, level=2):
    """Short sections side by side, two or three to a row: (heading, text or list of paragraphs), all trusted HTML.
    flow: sections of very different length run down two columns instead, so no row leaves a hole."""
    if not items: return ""
    cls = " flow" if flow else " n3" if len(items) % 3 == 0 else ""
    paras = lambda t: "".join(f"<p>{x}</p>" for x in ([t] if isinstance(t, str) else t))
    return f'<div class="notes{cls}">' + "".join(f"<div><h{level}>{h}</h{level}>{paras(t)}</div>" for h, t in items) + "</div>"

def ask_tile(root, hi=False, tag="li"):
    """The last place in a grid of cards: ask us."""
    from .util import wa_link
    h, t, b, m = (("कुछ और बनवाना है?", "बताइए कि फ़र्श पर क्या चलेगा, हम ब्लॉक सुझाएँगे।", "WhatsApp पर पूछें", "नमस्ते Satyam Pavers, मेरी साइट के लिए ब्लॉक सुझाइए। फ़र्श पर यह चलेगा: ") if hi else
                  ("Something else?", "Tell us what will walk or drive on the floor, and we will suggest a block.", "Ask on WhatsApp", "Hello Satyam Pavers, please suggest a block for my site. It is used by: "))
    return (f'<{tag} class="tc ask-tile"><div><h2>{h}</h2><p>{t}</p>'
            f'<a class="btn btn-wa" href="{e(wa_link(m))}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{b}</a></div></{tag}>')

def pills(links):
    """A row of links: (href, text)."""
    return '<div class="pills">' + "".join(f'<a href="{h}">{e(t)}</a>' for h, t in links) + "</div>"

def faq_block(title, items, hi=False):
    """Questions with their heading at the side."""
    from .shell import faq_html  # imported here: shell.py imports this module for its footer
    return f'<div class="faq gap"><div><div class="label">{"सवाल-जवाब" if hi else "Questions"}</div><h2 class="h2">{title}</h2></div><div>{faq_html(items)}</div></div>'

def top_photo(img, root, alt, hi=False, cls=""):
    """The large picture beside a page's title, with the line that says what kind of picture it is."""
    from .products import img_label
    from .util import img_size
    w, h = img_size(f"assets/img/{img}.webp")
    return f'<figure class="gal wide{cls}"><img src="{root}assets/img/{img}.webp" alt="{e(alt)}" width="{w}" height="{h}" fetchpriority="high"><figcaption>{img_label(img, hi)}</figcaption></figure>'

def used_for(uses, root, hi=False):
    """The pages by use on which a product is suggested."""
    from .hindi_uses import HI_USES
    if not uses: return ""
    return (f'<h3 class="h3">{"इन कामों के लिए" if hi else "Used for"}</h3>'
            + pills([(f'{root}{"hi/" if hi else ""}uses/{u["slug"]}/', HI_USES[u["slug"]]["short"] if hi else u["short"]) for u in uses]))

def read_first(p, root, hi=False):
    """Guides to read before ordering a product, five at most, by their short titles."""
    ids = (["60mm-vs-80mm-vs-100mm-paver-blocks"] if len(p["thick"]) > 1 else []) + (["how-many-paver-blocks-do-i-need"] if p.get("per") or p.get("perSet") else []) + ["paver-block-price-bhopal"]
    ids += (["kerb-stone-types", "how-to-lay-paver-blocks"] if p["id"] == "curved" else ["interlocking-tiles-vs-paver-blocks"] + (["paver-block-patterns-herringbone-running-bond-basket-weave"] if p["patterns"] else []) + ["choosing-paver-block-colours"])
    return (f'<h3 class="h3">{"ऑर्डर से पहले पढ़िए" if hi else "Before you order"}</h3>'
            + pills([(f'{root}{"hi/" if hi else ""}guides/{s}/', GUIDE_CARDS[_G + s]["t"][hi]) for s in ids[:5]]))

def next_uses(u, uses, root, hi=False):
    by = {x["slug"]: x for x in uses}
    return grid([use_card(by[s], root, hi) for s in USE_NEXT[u["slug"]]], hi, note=False)

def guide_card(g, root, hi=False, level=3):
    c = GUIDE_CARDS[g["slug"]]
    return _tile(f'{root}{"hi/" if hi else ""}{g["slug"]}/', c["t"][hi], c["tip"][hi], c["img"], root, hi, c.get("at", ""), level=level, sq=c.get("sq", ""))

def next_guides(g, guides, root, hi=False):
    by = {x["slug"]: x for x in guides}
    return grid([guide_card(by[_G + s], root, hi) for s in GUIDE_CARDS[g["slug"]]["nxt"]], hi, note=False)
