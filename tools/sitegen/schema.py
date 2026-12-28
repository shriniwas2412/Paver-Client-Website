"""JSON-LD helpers: Organization, LocalBusiness, breadcrumbs and FAQPage."""
import json
from .config import AREAS, BRAND, CONTACT, EMAIL, GEO, GSTIN, HOURS, LEGAL, LOCATIONS, SAME_AS, SITE_URL, YEARS
from .util import img_size, maps_link, map_exact

# ---------- schema ----------
ORG_ID = SITE_URL + "#organization"
def loc_schema(l):
    # No priceRange anywhere: prices are not published. Office is named exactly BRAND; the factory keeps its listing name (C4).
    # "image" is the logo until there is a real photo of each place: the society-road and factory pictures are illustrations.
    o = {"@type": ["LocalBusiness", "HomeAndConstructionBusiness"], "@id": SITE_URL + l["slug"] + "/#place",
            "name": BRAND if l["id"] == "office" else l["name"], "url": SITE_URL + l["slug"] + "/",
            "image": SITE_URL + "assets/brand/logo-512.png", "parentOrganization": {"@id": ORG_ID},
            "knowsAbout": ["paver blocks", "interlocking tiles", "kerb stones", "paver tiles"],
            "address": {"@type": "PostalAddress", "streetAddress": l["street"], "addressLocality": l["locality"],
                        "addressRegion": "Madhya Pradesh", "postalCode": l["pin"], "addressCountry": "IN"},
            **({"hasMap": maps_link(l)} if map_exact(l) else {}), "areaServed": AREAS, **hours_schema(l)}
    if l["id"] in GEO:
        lat, lon = GEO[l["id"]]
        o["geo"] = {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}
    return o
def hours_schema(l):
    h = HOURS.get(l["id"])
    return {"openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": days, "opens": o, "closes": c} for days, o, c in h]} if h else {}
def org_schema():
    o = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "legalName": LEGAL, "url": SITE_URL,
            "alternateName": "सत्यम पेवर्स", "brand": {"@type": "Brand", "name": BRAND},
            "knowsAbout": ["paver blocks", "interlocking paver blocks", "kerb stones", "paver tiles", "concrete paving"],
            "areaServed": [{"@type": "State", "name": "Madhya Pradesh"}] + [{"@type": "City", "name": a} for a in AREAS],
            "logo": SITE_URL + "assets/brand/logo-512.png",
            "contactPoint": {"@type": "ContactPoint", "url": "https://wa.me/" + CONTACT["wa"], "contactType": "WhatsApp enquiries", "areaServed": "IN", "availableLanguage": ["en", "hi"]},
            "address": {"@type": "PostalAddress", "streetAddress": LOCATIONS[0]["street"], "addressLocality": LOCATIONS[0]["locality"],
                        "addressRegion": "Madhya Pradesh", "postalCode": LOCATIONS[0]["pin"], "addressCountry": "IN"},
            "description": "Concrete paver blocks, kerb stones and paver tiles for Bhopal and central Madhya Pradesh, with a factory in Mandideep and a sales office in MP Nagar, Bhopal."}
    if SAME_AS: o["sameAs"] = SAME_AS
    if YEARS: o["foundingDate"] = str(YEARS)
    if EMAIL: o["email"] = EMAIL
    if GSTIN: o["taxID"] = GSTIN
    return o
def article_schema(headline, desc, lang, url, published, modified, image):
    return {"@type": "Article", "headline": headline, "description": desc, "inLanguage": lang,
            "datePublished": published, "dateModified": modified, "image": SITE_URL + image,
            "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": SITE_URL + url}
# Product schema (pages_core.py, hindi.py) deliberately has no "offers", "aggregateRating" or "review": prices are not
# published and there are no real reviews yet. Never add invented values; add them only from real data in config.REVIEWS.
def ld(graph): return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"
def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + u} for i, (n, u) in enumerate(items)]}
def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def image_nodes(url, name, rel_img, caption, lang):
    """ImageObject for a page's main picture plus a WebPage node that names it as primaryImageOfPage."""
    w, h = img_size(rel_img)
    img_id = SITE_URL + url + "#primaryimage"
    return [{"@type": "ImageObject", "@id": img_id, "url": SITE_URL + rel_img, "contentUrl": SITE_URL + rel_img, "width": w, "height": h,
             "caption": caption, "inLanguage": lang, "encodingFormat": "image/webp"},
            {"@type": "WebPage", "@id": SITE_URL + url + "#webpage", "url": SITE_URL + url, "name": name, "inLanguage": lang,
             "primaryImageOfPage": {"@id": img_id}, "image": {"@id": img_id}}]
