# scripts/gen-static-seo.py

Generates the **crawlable static SEO layer** into `public/`:
- `public/prints/<handle>/index.html` — one page per print (Product + BreadcrumbList + Organization JSON-LD)
- `public/prints/index.html` — print-shop index (CollectionPage + ItemList)
- `public/trade/index.html` — Trade / Hospitality landing page (Service + FAQ JSON-LD)
- `public/sitemap.xml` — full sitemap (home + prints index + all PDPs + trade)

Run from repo root: `python3 scripts/gen-static-seo.py`

Product data (title, image, story, prices) is currently **embedded** in the `DATA` list
in this script — sourced from the Shopify Admin API on 2026-07-18. When the catalogue
changes, update `DATA` (or, better, refactor to fetch live from the Shopify Storefront
API at build time) and re-run. **Do not hand-edit the generated `public/prints/*` files** —
they are build artifacts; regenerate instead.

> **Before re-running:** the pages in `public/` are newer than `DATA`. PR #7 removed sizes
> that fail the print-resolution check and set some pages to `noindex`, by editing the pages.
> Running the script today would undo that on 30 pages and in the sitemap. Move those rules into `DATA` first.

Each page loads `public/consent.js`: the cookie choice, shared with the React site, and the
visit statistics, which load only after a yes.

These pages are otherwise pure static (no cookies, no external fonts) — the low-risk bridge
that makes the catalogue indexable ahead of the full React SSG migration.
