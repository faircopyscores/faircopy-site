# faircopyscores.com

Fair Copy: orchestral Sibelius templates.
Hosted on GitHub Pages; every push to `main` deploys automatically (.github/workflows/pages.yml).

## Layout
- `public/` the live site (GitHub Pages publishes this folder). Everything in it is generated.
- `tools/build.py` all pages: names, prices, copy, FAQ, bundle, structured data. Run `python3 tools/build.py`.
- `tools/site.css` the Paper design (cream stock, Playfair Display + EB Garamond, hairline rules, lozenges). Inlined into every page.
- `tools/make_images.py <pdf folder>` renders WebP images and watermarked sample PDFs from the template PDFs.
- `tools/make_og.py` share images and icons.
- `public/fonts/` Playfair Display and EB Garamond (SIL Open Font License), self-hosted.

## Speed rules
No external requests. CSS inline. Fonts preloaded. Images WebP with srcset and fixed dimensions. No frameworks.

## Still to decide
Checkout (currently email orders), font list per template, licence terms.

## Title page generator (/title-page-generator/)
Runs entirely in the browser. `public/js/tp-extract.mjs` reads a score PDF (pdf.js), `tp-pdf.mjs` draws the two pages (pdf-lib),
`tp-app.mjs` is the form. Libraries are in `public/vendor/` (pdf-lib MIT, fontkit MIT, pdf.js Apache-2.0); PDF fonts in `public/fonts/pdf/` (OFL / Apache-2.0).
