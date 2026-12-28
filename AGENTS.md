# Issraa PS — Project Guide

Static HTML website for "Société Issraa des produits spéciaux" (STE Issraa), a Tunisian
specialty-products company. Built on the "Industro" Bootstrap template by HTML Codex
(see `docs/READ-ME.txt`, `docs/LICENSE.txt` — author credit link in the footer must be kept).

## Live site pages (main navigation)

- `index.html` — home
- `about.html` — about us
- `service.html` — services
- `catalogue.html` — product catalogue (category-filtered, image grid)
- `contact.html` — contact
- `404.html` — error page

## Template demo pages (orphaned, not linked from main nav)

`team.html`, `testimonial.html`, `project.html`, `feature.html` are unused Industro
template demo pages with placeholder content and empty social `href=""` attributes.
They are kept intentionally; they are not part of the live site navigation.
Known issue: `project.html` references `img/project-1..6.jpg` which never existed.

## Runtime assets

- `css/` — `bootstrap.min.css`, `style.css`
- `js/main.js` — template interactions (used by all pages)
- `js/product-catalogue.js` — product catalogue data (names + image paths), used only by `catalogue.html`
- `lib/` — vendored JS/CSS libs (owlCarousel, wow, waypoints, counterup, easing, animate)
- `scss/` — SCSS source for the template (not used at runtime; `css/style.css` is compiled)
- `img/` — site images; `img/products/` (~530 MB, 2,405 files) contains catalogue product images referenced by `product-catalogue.js`
- `dataset/Catalogue-articles/*.xls` — source Excel files the catalogue was built from

## Offline tooling & data (not used at runtime)

- `tools/` — one-off Python ETL/mapping scripts used to build the catalogue.
  Historical artifacts: they wrote outputs to the repo root via relative paths and
  are not re-runnable in place without path fixes.
- `data/` — JSON intermediates and catalogue source data (`product_catalogue.json`,
  `hidden_products.json`, `geko_catalogue.json`), TXT URL dumps, XML sitemaps.
- `archive/scraped-pages/` — downloaded supplier HTML snapshots and `tripied_img.png`
  used as data sources.
- `archive/` — `sb_data.js`, `sb_product-images.js` (orphaned Smartbat experiment data).
- `archive/pdfs/` — downloaded third-party catalogues (Sopal, Smartbat, Vitrafix,
  Aplicor, Chimie Couleurs, Algicida). Reference only.
- `docs/` — `READ-ME.txt`, `LICENSE.txt`, `CATALOGUE_VERIFICATION_REPORT.md`,
  `geko_audit.csv`, `industrial-html-template.jpg`.

## Notes

- No build step, no package.json, no backend — open `index.html` directly or serve
  the folder statically.
- `catalogue.html` reads `?category=` query params matching keys in `product-catalogue.js`.
- Product images must keep the exact filenames referenced in `js/product-catalogue.js`.
