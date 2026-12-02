# faircopyscores.com

Fair Copy: orchestral Sibelius templates.
Hosted on GitHub Pages (github.com/faircopyscores/faircopy-site); every push to `main` deploys automatically (.github/workflows/pages.yml).

## Layout
- `public/` the live site (GitHub Pages publishes this folder)
- `public/index.html` home
- `public/templates/<slug>/` one page per template (generated)
- `public/css/site.css` the Paper design (cream stock, Playfair Display + EB Garamond, hairline rules, lozenges)
- `public/img/` score, part and title-block images rendered from the template PDFs

## Still to decide
Prices, checkout (Lemon Squeezy or similar), font list per template, licence terms.

## Editing
Names, prices, copy and the bundle live in `tools/build.py`. Run `python3 tools/build.py`, then commit and push.
