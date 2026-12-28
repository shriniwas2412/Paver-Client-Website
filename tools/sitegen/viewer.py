"""The photo viewer at the top of each product page, English and Hindi. Styles and script are the
"photo viewer" blocks in assets/css/site.css and assets/js/core.js. Without JavaScript it is a plain
scrolling row in which every picture keeps its caption and links to its largest file.

gallery: (src, alt, kind, caption) for each picture, in the order shown."""
import os, zlib
from .util import e, img_size
from .products import laid_colours
from .shell import srcset_of

SIZES = "(min-width: 861px) 560px, 100vw"
TEXT = {
  False: dict(group="Pictures of {}", prev="Previous picture", next="Next picture", close="Close large view",
              open="Open large picture", show="Show picture {}", pick="Choose a picture", see="See it in:",
              tag={"real": "Our photo", "stock": "Stock", "made": "Computer"}),
  True: dict(group="{} की तस्वीरें", prev="पिछली तस्वीर", next="अगली तस्वीर", close="बड़ी तस्वीर बंद करें",
             open="बड़ी तस्वीर खोलें", show="तस्वीर {} दिखाएँ", pick="तस्वीर चुनें", see="इस रंग में देखें:",
             tag={"real": "हमारी फ़ोटो", "stock": "स्टॉक", "made": "कंप्यूटर"}),
}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{}"/></svg>'
PREV, NEXT, CLOSE = ARROW.format("M15 5l-7 7 7 7"), ARROW.format("M9 5l7 7-7 7"), ARROW.format("M6 6l12 12M18 6L6 18")

def hi_gallery(p, root, first_alt, name, notes, colours):
    """The Hindi page's pictures, in the same order as the English page."""
    from .products import images_of
    out = [(root + f'assets/img/{x["f"]}.webp', x.get("hi") or notes[x["kind"]], x["kind"]) for x in images_of(p)]
    out += [(root + f'assets/img/laid/{p["id"]}-{c}.webp', f'{colours[c]} · {notes[False]}', False) for c in laid_colours(p)]
    return [(src, f'{name}: {cap}' if i else first_alt, kind, cap) for i, (src, cap, kind) in enumerate(out)]

USED = set()
def small(src, root, suffix, short, quality=72):
    """A smaller copy of a picture, made at build time in assets/img/pv/. Its name carries a checksum of the original, so a
    changed picture gets a new copy and an unchanged one is left alone. Returns (url, width, height)."""
    rel = src[len(root):]
    sig = zlib.crc32(open(rel, "rb").read())
    out = f'assets/img/pv/{rel[len("assets/img/"):-5].replace("/", "-")}-{sig:08x}-{suffix}.webp'
    USED.add(os.path.basename(out))
    if not os.path.exists(out):
        from PIL import Image
        im = Image.open(rel).convert("RGB")
        k = short / min(im.size)
        os.makedirs("assets/img/pv", exist_ok=True)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        for q in range(quality, 40, -6):              # a very detailed picture is saved a little softer, to stay under 118 KB
            im.save(out, "WEBP", quality=q, method=6)
            if os.path.getsize(out) < 118 * 1024: break
    return (root + out, *img_size(out))

def tidy():
    """After a build: remove small copies that no page uses any more."""
    for f in os.listdir("assets/img/pv"):
        if f.endswith(".webp") and f not in USED: os.remove("assets/img/pv/" + f)

def viewer(gallery, root, name, colour_names, hi=False):
    T = TEXT[hi]
    slides, thumbs, chips = [], [], []
    for i, (src, alt, kind, cap) in enumerate(gallery):
        w, h = img_size(src[len(root):])
        srcset = srcset_of(src, SIZES)
        if not srcset and w > 800:
            mid = small(src, root, "640", round(640 * min(w, h) / w), 58)
            srcset = f' srcset="{mid[0]} {mid[1]}w, {src} {w}w" sizes="{SIZES}"'
        real = ' real' if kind == "real" else ""
        load = 'loading="lazy"' if i else 'fetchpriority="high"'
        slides.append(f'<figure class="pv-s{real}"><a class="pv-f" href="{src}" aria-label="{T["open"]}: {e(alt)}">'
                      f'<img src="{src}"{srcset} alt="{e(alt)}" width="{w}" height="{h}" {load}></a><figcaption>{e(cap)}</figcaption></figure>')
        t = small(src, root, "t", 180)
        now = "" if i else ' aria-current="true"'
        tag = "" if "placeholder" in src else T["tag"].get(kind, T["tag"]["made"])
        what = f'{cap.split(" · ", 1)[1]}. {tag}' if kind == "real" else cap   # the name includes the visible word
        thumbs.append(f'<button type="button" class="pv-b{real}"{now} aria-label="{T["show"].format(i + 1)}: {e(what)}">'
                      f'<img src="{t[0]}" alt="" width="{t[1]}" height="{t[2]}" loading="lazy">{tag}</button>')
        if "/laid/" in src:
            c = src[:-5].rsplit("-", 1)[1]
            chips.append(f'<button type="button" data-i="{i}"><i class="c-{c}"></i>{colour_names[c]}</button>')
    colours = f'<div class="pv-c{" pv-c3" if len(chips) > 4 else ""}" role="group" aria-label="{T["see"][:-1]}"><span>{T["see"]}</span>{"".join(chips)}</div>' if len(chips) > 1 else ""
    off = lambda cls: ' aria-disabled="true"' if "prev" in cls else ""   # the first picture is on screen at the start
    btn = lambda cls, label, icon: f'<button type="button" class="{cls}"{off(cls)} aria-label="{label}">{icon}</button>'
    return (f'<div class="pv" data-pv><div class="pv-stage"><div class="pv-row" role="group" aria-label="{e(T["group"].format(name))}">{"".join(slides)}</div>'
            f'<div class="pv-over">{btn("pv-prev", T["prev"], PREV)}{btn("pv-next", T["next"], NEXT)}<span class="pv-n" aria-hidden="true">1 / {len(gallery)}</span></div></div>'
            f'<div class="pv-t" role="group" aria-label="{T["pick"]}">{"".join(thumbs)}</div>{colours}'
            f'<dialog class="pv-d" aria-label="{e(T["group"].format(name))}">{btn("pv-x", T["close"], CLOSE)}<div class="pv-box"><img alt="" width="1200" height="900">'
            f'<p aria-live="polite"></p><div>{btn("pv-prev", T["prev"], PREV)}<span class="pv-n" aria-hidden="true"></span>{btn("pv-next", T["next"], NEXT)}</div></div></dialog></div>')
