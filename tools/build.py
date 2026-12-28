#!/usr/bin/env python3
"""Builds the static Satyam Pavers site. Run from the repo root:

    python3 tools/build.py

It writes index.html, products/*/index.html, the location and contact pages,
assets/js/data.js, sitemap.xml, robots.txt and llms.txt. Home page markup comes
from src/home.html.

The code lives in tools/sitegen/. Business facts (contact, locations, trust facts)
are in tools/sitegen/config.py, written in exactly one place; products and the
home FAQ are in tools/sitegen/products.py.
"""
import os, sys

sys.dont_write_bytecode = True   # keep __pycache__ out of tools/sitegen (the site is published from the repo)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sitegen.config import LOCATIONS, PROJECTS
from sitegen.products import P, PRODUCTS, import_generated
from sitegen.pages_core import build_404, build_calc, build_contact, build_home, build_product, build_products_index, build_projects
from sitegen.locations import build_location
from sitegen.areas import SERVICE_AREAS, build_area, build_mp_hub
from sitegen.uses import USES, build_use, build_uses_index
from sitegen.hindi_uses import build_hi_use, build_hi_uses_index
from sitegen.guides import GUIDES, build_guide, build_guides_index, build_hi_guides_index
from sitegen.hindi import HI_PAIRS, HI_PRODUCTS, build_hi_bhopal, build_hi_calc, build_hi_contact, build_hi_product, build_hi_products
from sitegen.hindi_local import build_hi_local
from sitegen.about import build_about
from sitegen.specsheets import build_spec
from sitegen.meta import build_meta
from sitegen.minify import build_min
from sitegen.lastmod import apply_lastmod
from sitegen import viewer

if __name__ == "__main__":
    build_min()       # the pages load assets/js/*.min.js and assets/css/*.min.css, rewritten from the sources on every build
    import_generated(); build_home(); build_products_index()
    for i, p in enumerate(PRODUCTS): build_product(p, i); build_spec(p)
    for l in LOCATIONS: build_location(l)
    for a in SERVICE_AREAS: build_area(a)
    build_mp_hub()
    for a in USES:
        build_use(a); build_hi_use(a)
    build_uses_index(); build_hi_uses_index()
    for g in GUIDES:
        build_guide(g)
        if g.get("hi"): build_guide(g, hi=True)
    build_guides_index(); build_hi_guides_index(); build_hi_bhopal(); build_hi_products(); build_hi_calc(); build_hi_contact(); build_hi_local()
    for i in HI_PRODUCTS: build_hi_product(P(i))
    build_projects(); build_calc()
    build_contact(); build_404(); build_about(); build_meta()
    viewer.tidy()     # drop small picture copies that no product page uses any more
    apply_lastmod()   # per-page dates from tools/lastmod.json; run after all pages and sitemap.xml are written
    print("built", 8 + len(PRODUCTS) + len(SERVICE_AREAS) + len(USES) + len(GUIDES) + len(HI_PAIRS) + (1 if PROJECTS else 0), "pages")
