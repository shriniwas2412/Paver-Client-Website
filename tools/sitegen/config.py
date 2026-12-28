"""Site-wide business facts: URL, brand, contact, locations, delivery areas and trust facts.

The phone number and addresses are written only here. Trust facts render only when filled in;
docs/client-inputs.md lists what to ask the client for."""
import datetime

# Custom domain, e.g. "satyampavers.in" (no https://, no slash). Empty = the GitHub Pages address below.
# When set, SITE_URL derives from it and the build writes a CNAME file; every canonical, sitemap, schema, robots and llms.txt URL follows.
DOMAIN = ""
GITHUB_PAGES_URL = "https://shriniwas2412.github.io/Paver-Client-Website/"
SITE_URL = f"https://{DOMAIN}/" if DOMAIN else GITHUB_PAGES_URL
TODAY = datetime.date.today().isoformat()
BRAND = "Satyam Pavers"
LEGAL = "Suveesha Engineers & Industries Pvt. Ltd."

# ---------- contact: the only place the number is written ----------
# Enquiries come in on WhatsApp only (owner, 28 Dec 2026): never add tel: links, call buttons or call-back forms.
CONTACT = {"display": "+91 91711 10110", "wa": "919171110110"}

LOCATIONS = [
    {"id": "office", "slug": "paver-blocks-bhopal", "role": "Sales office", "name": "Satyam Pavers — Sales Office, MP Nagar",
     # street/locality/pin are the NAP block (docs/owner-launch-kit.md section 1), used unchanged in schema, footer and listings.
     # Landmarks (near Hotel Kanha and Sargam Cinema) belong only in visible directions text, never in the address.
     "street": "Kanha Building, Plot No. 190, Zone-II, MP Nagar",
     "locality": "Bhopal", "city": "Bhopal", "pin": "462011",
     "maps": "Kanha Building, Plot No. 190, Zone-II, MP Nagar, Bhopal 462011"},
    {"id": "factory", "slug": "paver-blocks-mandideep", "role": "Factory", "name": "Satyam Pavers — Factory, Mandideep (Suveesha Engineers & Industries)",
     "street": "Suveesha Engineers & Industries Pvt. Ltd., Industrial Area",
     "locality": "Mandideep, Raisen district", "city": "Mandideep", "pin": "462046",
     # Google Maps does not know the factory: a search for its name shows other companies' pins, so the map shows the town
     # until the owner sends the exact point (GEO below).
     "maps": "Mandideep, Madhya Pradesh 462046", "near": True},
]
def addr_line(l): return f'{l["street"]}, {l["locality"]}, Madhya Pradesh {l["pin"]}'

# Coordinates per location id, e.g. {"office": (23.2332, 77.4340), "factory": (..., ...)}. Add only verified values;
# schema.py emits "geo" for a location only when it is listed here (item C4), and its maps and "Directions" links then go to that point.
GEO = {}

# Search engine ownership codes. Paste only the content="..." value from each verification meta tag
# (Google Search Console: "HTML tag" method; Bing Webmaster Tools: "Meta tag" method). Empty = no tag.
VERIFY = {"google": "", "bing": ""}
# IndexNow key (Bing, Yandex, Seznam). Not a secret: the build publishes it as <key>.txt at the site root,
# and tools/indexnow.py uses it to tell Bing which pages changed after each push.
INDEXNOW_KEY = "6e5d8bd7975385afbe2c4ca1c884eea0"

AREAS = ["Bhopal", "Mandideep", "Obedullaganj", "Raisen", "Sehore", "Vidisha", "Narmadapuram", "Indore"]

# ---------- where the blocks come from ----------
# Some orders are filled by partner manufacturers, so no page may say that every block is made in our own factory,
# that there is no dealer in between, or that every order leaves from Mandideep. Partners are never named on the site
# without their written permission. When the owner confirms which ranges are made in-house, change these two lines.
SUPPLY_NOTE = "Blocks come from our Mandideep factory or, for some ranges and orders, from partner manufacturers. Ask us which applies to yours."
HI_SUPPLY_NOTE = "ब्लॉक हमारी मंडीदीप फ़ैक्ट्री से आते हैं, या कुछ रेंज और ऑर्डर में हमारे साथी निर्माताओं से। आपके ऑर्डर का माल कहाँ से आएगा, यह हमसे पूछ लीजिए।"

# ---------- trust facts: fill these only with verified details from the client ----------
# Every section below renders only when its value is filled in, so nothing made-up ever goes live.
# docs/client-inputs.md lists what to ask the client for.
EMAIL = ""              # e.g. "sales@satyampavers.in"; adds a "Send by email" option to the enquiry form
YEARS = None            # year the business started, e.g. 2009; shown in the footer and Organization schema
GSTIN = ""              # shown in the footer
HOURS = {}              # per location id: [(["Monday", ..., "Saturday"], "10:00", "19:00")]
SAME_AS = []            # profile URLs: Google Business Profile, IndiaMART, Justdial, Facebook, Instagram
GBP_REVIEW_URL = ""     # Google Business Profile "Ask for reviews" link
GA4_ID = ""             # Google Analytics 4 measurement id, e.g. "G-XXXXXXXXXX". Empty = no script at all
CLARITY_ID = ""         # Microsoft Clarity project id, e.g. "abcde12345". Empty = no script at all
ANALYTICS = {"ga4": GA4_ID, "clarity": CLARITY_ID}
# Real supplied projects: dict(site="Green Valley Society", place="Kolar Road, Bhopal", product="zigzag", sqft=12000,
#   year=2025, photo="assets/img/projects/green-valley.webp", note="80 mm grey with red bands")
PROJECTS = []
CAPACITY = {}           # only if the owner agrees to publish (C15), e.g. {"Production per day": "...", "Delivery trucks": "..."}; shown on /about/
TEAM = []               # only with each person's consent, e.g. [dict(name="...", role="Sales")]; shown on /about/
# Real Google reviews, copied word for word: dict(name="R. Sharma", place="Awadhpuri, Bhopal", text="...", rating=5)
REVIEWS = []
