#!/usr/bin/env python3
"""Builds the Fair Copy site into public/ from the TEMPLATES list below.

Run:  python3 tools/build.py
Edit names, prices, copy or the bundle here, rebuild, commit, push.
"""
import os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
SITE = 'https://faircopyscores.com'
CONTACT = 'faircopyscores@gmail.com'
CSS_V = '4'

PRICE = '$29.99'
BUNDLE = {
    'name': 'The Complete Set',
    'price': '$69.99',
    'was': '$89.97',
    'save': 'Save $19.98',
    'line': 'All three house styles, one download.',
}

TEMPLATES = [
    {
        'slug': 'the-ravel', 'no': 'No. 1', 'name': 'The Ravel',
        'short': 'Victorian engraved capitals and a French-house serif for tempo marks. Ceremonial, warm, unmistakably a concert score.',
        'lede': 'Victorian engraved capitals, a French-house serif for tempos, and the spacing of a printed concert score.',
        'best': 'Concert and holiday programs',
        'title_font': 'Victorian engraved capitals', 'tempo_font': 'French-house serif', 'layouts': '1',
    },
    {
        'slug': 'the-shostakovich', 'no': 'No. 2', 'name': 'The Shostakovich',
        'short': 'Wide-tracked Futura capitals, bold Bodoni tempos, circled rehearsal numbers. Eight title-block layouts, so nothing needs nudging.',
        'lede': 'Wide-tracked Futura capitals, bold Bodoni tempos and circled rehearsal numbers, with eight title-block layouts.',
        'best': 'Contemporary, film and games',
        'title_font': 'Wide-tracked Futura', 'tempo_font': 'Bold Bodoni', 'layouts': '8',
    },
    {
        'slug': 'the-korngold', 'no': 'No. 3', 'name': 'The Korngold',
        'short': 'Bold Times, condensed instrument names, nothing in the way. The studio and session classic, readable from the back desk.',
        'lede': 'Bold Times and condensed instrument names: the plain, fast-reading page of the scoring stage.',
        'best': 'Film sessions and pops concerts',
        'title_font': 'Bold Times', 'tempo_font': 'Bold Times', 'layouts': '1',
    },
]

def img(t, kind):
    return f'/img/fair-copy-{t["slug"]}-' + ('title-block.png' if kind == 'title' else f'sibelius-template-{kind}.png')

def mail(subject):
    from urllib.parse import quote
    return f'mailto:{CONTACT}?subject=' + quote(subject)

def head(title, desc, path, image):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{image}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
</head>
<body>

<header class="wrap site-header">
  <a class="wordmark" href="/">Fair Copy</a>
  <nav class="site-nav" aria-label="Main">
    <a href="/#templates">Templates</a>
    <a href="/#set">The set</a>
    <a href="/#inside">What’s inside</a>
    <a href="/#about">About</a>
  </nav>
</header>
'''

FOOT = '''
<footer class="site-footer">
  <div class="wrap">
    <a class="wordmark" href="/">Fair Copy</a>
    <span class="caps-sm">Orchestral templates for Sibelius</span>
  </div>
</footer>
'''

ORULE = '<div class="orule" aria-hidden="true"><span></span><i></i><span></span></div>'

def bundle_block():
    names = ', '.join(t['name'] for t in TEMPLATES[:-1]) + ' and ' + TEMPLATES[-1]['name']
    thumbs = ''.join(f'<img src="{img(t, "score")}" alt="" loading="lazy">' for t in TEMPLATES)
    return f'''
<section id="set" class="wrap section">
  <div class="set">
    <div class="set-sheets" aria-hidden="true">{thumbs}</div>
    <div class="set-copy">
      <div class="caps">The best value</div>
      <h2>{BUNDLE["name"]}</h2>
      <p class="lede">{BUNDLE["line"]} {names}.</p>
      {ORULE}
      <div class="priceline"><span class="price">{BUNDLE["price"]} <s>{BUNDLE["was"]}</s></span><span class="caps-sm save">{BUNDLE["save"]}</span></div>
      <a class="btn btn-solid" href="{mail("Fair Copy — The Complete Set")}">Buy the set</a>
    </div>
  </div>
</section>
'''

def card(t):
    return f'''      <article class="card">
        <a class="card-img" href="/templates/{t["slug"]}/"><img src="{img(t, "title")}" alt="{t["name"]} title block" loading="lazy"></a>
        <div class="card-body">
          <div class="caps" style="font-size:13px;letter-spacing:.3em">{t["no"]}</div>
          <h3><a href="/templates/{t["slug"]}/">{t["name"]}</a></h3>
          <p>{t["short"]}</p>
          <div class="card-foot"><span class="price">{PRICE}</span><a href="/templates/{t["slug"]}/">See the pages</a></div>
        </div>
      </article>
'''

def home():
    hero = [TEMPLATES[1], TEMPLATES[2], TEMPLATES[0]]
    sheets = ''.join(f'\n    <img class="s{i+1}" src="{img(t, "score")}" alt="{t["name"]}, first page of the full score" width="1320" height="2040">' for i, t in enumerate(hero))
    rows = [('Title', 'title_font'), ('Tempo marks', 'tempo_font'), ('Title layouts', 'layouts'), ('Best for', 'best')]
    th = ''.join(f'<th scope="col">{t["name"]}</th>' for t in TEMPLATES)
    trs = ''.join('<tr><th scope="row">' + lab + '</th>' + ''.join(f'<td>{t[k]}</td>' for t in TEMPLATES) + '</tr>' for lab, k in rows)
    trs += '<tr><th scope="row">Price</th>' + ''.join(f'<td class="price">{PRICE}</td>' for t in TEMPLATES) + '</tr>'
    return head('Fair Copy — Orchestral templates for Sibelius',
                'Sibelius orchestral templates from a working orchestrator: a full score and 24 parts, styled and spaced like a published edition.',
                '/', img(TEMPLATES[0], 'score')) + f'''
<main>
<section class="wrap hero">
  <div class="hero-copy">
    <div class="caps">Orchestral templates for Sibelius</div>
    <h1>Start from<br>a fair copy.</h1>
    {ORULE}
    <p>Present a polished, professional set of score and parts to every ensemble you work with. Styled and spaced the way a publisher would hand them to an orchestra, with studio-ready titles and page numbering throughout.</p>
    <div class="actions">
      <a class="btn btn-solid" href="#templates">See the templates</a>
      <a class="btn" href="#set">All three for {BUNDLE["price"]}</a>
    </div>
  </div>
  <div class="sheets">{sheets}
  </div>
</section>

<section id="templates" class="band">
  <div class="wrap section">
    <div class="center">
      <div class="caps">The collection</div>
      <h2 class="h2-italic">Three house styles</h2>
    </div>
    <div class="grid3">
{"".join(card(t) for t in TEMPLATES)}    </div>
    <div class="compare">
      <table>
        <thead><tr><th></th>{th}</tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>
  </div>
</section>
{bundle_block()}
<section id="inside" class="band">
  <div class="wrap inside">
  <div class="inside-intro">
    <h2>What’s in<br>every file</h2>
    <p>Spacing lives in the styles and engraving rules, not in hand-dragged objects. Change the paper size and the layout follows.</p>
  </div>
  <dl class="facts">
    <div><dt>Studio-ready titling</dt><dd>Every score and part is titled and page-numbered the way scoring stages and orchestra librarians expect, so players find their place at a glance.</dd></div>
    <div><dt>Custom lines</dt><dd>Lines for the techniques and transitions that come up in modern music, built in and ready to drop on the page.</dd></div>
    <div><dt>Print-ready</dt><dd>Ready to print yourself or send straight to the orchestra librarian.</dd></div>
    <div><dt>US and UK/EU sizes</dt><dd>Every template comes formatted for both: US paper (11 × 17 in score, 9 × 12 in parts) and UK/EU paper (A3 score, A4 parts).</dd></div>
    <div><dt>Full score and 24 parts</dt><dd>Mirrored score margins; titles and spacing set for every part.</dd></div>
    <div><dt>Full orchestra</dt><dd>Triple winds, four horns, harp, organ, choir, three percussion staves, strings.</dd></div>
    <div><dt>One place to type</dt><dd>Title, composer, show and version all read from File › Info.</dd></div>
    <div><dt>House style</dt><dd>Text, rehearsal marks, tempos and chord symbols, all styled.</dd></div>
    <div><dt>A sample PDF</dt><dd>See every page before you buy.</dd></div>
  </dl>
  </div>
</section>

<section id="about" class="quote">
  <div class="caps">Heard in concert</div>
  <p style="margin-top:24px">Scores set in these templates have been performed by the New York Philharmonic, the San Francisco Symphony and the BBC Concert Orchestra, and by concert and studio orchestras in Los Angeles, London, Nashville and Budapest.</p>
</section>
</main>
''' + FOOT + '\n</body>\n</html>\n'

def product(t):
    others = [o for o in TEMPLATES if o is not t]
    also = ''.join(f'<a href="/templates/{o["slug"]}/"><img src="{img(o, "title")}" alt="" loading="lazy"><span><strong>{o["name"]}</strong>{PRICE}</span></a>' for o in others)
    thumbs = [('score', 'Show the score', 'first page of the full score'), ('part', 'Show the flute part', 'first page of the flute part'), ('title', 'Show the title block', 'title block')]
    tb = ''.join(f'\n      <button type="button" aria-pressed="{"true" if i == 0 else "false"}" aria-label="{lab}" data-src="{img(t, k)}" data-alt="{t["name"]}, {alt}"><img src="{img(t, k)}" alt=""></button>' for i, (k, lab, alt) in enumerate(thumbs))
    return head(f'{t["name"]} — Sibelius orchestral template · Fair Copy',
                f'{t["name"]}: {t["lede"]} Full score and 24 parts for Sibelius, in US and UK/EU sizes.',
                f'/templates/{t["slug"]}/', img(t, 'score')) + f'''
<main>
<div class="wrap crumbs"><a href="/#templates">Templates</a> <span aria-hidden="true">◆</span> {t["name"]}</div>

<section class="wrap product">
  <div class="gallery">
    <img id="main-sheet" class="main" src="{img(t, "score")}" alt="{t["name"]}, first page of the full score" width="1320" height="2040">
    <div class="thumbs">{tb}
    </div>
  </div>

  <aside class="buybox">
    <div class="caps">{t["no"]} · Sibelius template</div>
    <h1>{t["name"]}</h1>
    <p class="lede">{t["lede"]}</p>
    {ORULE}
    <div class="priceline"><span class="price">{PRICE}</span><span class="caps-sm" style="font-size:14px">Instant download</span></div>
    <a class="btn btn-solid" href="{mail("Fair Copy — " + t["name"])}">Buy {t["name"]}</a>
    <a class="btn" href="/#set">Or all three for {BUNDLE["price"]}</a>
    <ul class="spec">
      <li>For Sibelius, Mac and Windows</li>
      <li>Full score and 24 parts, in US (11 × 17 / 9 × 12 in) and UK/EU (A3 / A4) sizes</li>
      <li>Studio-ready titles and page numbering on score and parts</li>
      <li>Custom lines for modern techniques, built in</li>
      <li>Print-ready: print it yourself or send it to the librarian</li>
      <li>Title, composer and show typed once in File › Info</li>
      <li>Best for: {t["best"]}</li>
    </ul>
  </aside>
</section>

<section class="band">
  <div class="wrap section split">
    <div class="side">
      <h2>The orchestra</h2>
      <p style="margin:20px 0 0;max-width:360px">Hide the staves you don’t need. Every part already has its own title block and tacet page.</p>
    </div>
    <div class="main-col groups">
      <div><h3>Woodwinds</h3><p>Flutes 1.2, Piccolo 3, Oboes 1.2, English Horn, Clarinets 1.2 in B♭, Bass Clarinet, Bassoons 1.2, Contrabassoon</p></div>
      <div><h3>Brass</h3><p>Horns 1.3 and 2.4 in F, Trumpets 1.2 and 3 in B♭, Trombones 1.2, Bass Trombone, Tuba</p></div>
      <div><h3>Percussion &amp; keys</h3><p>Timpani, three percussion staves, Organ and Pedals, Harp</p></div>
      <div><h3>Voices &amp; strings</h3><p>Choir, 1st and 2nd Violins, Violas, Cellos, Basses</p></div>
    </div>
  </div>
</section>

<section class="wrap section split">
  <div class="side"><h2>Questions</h2></div>
  <div class="main-col">
    <details open>
      <summary>How do I put in my title?</summary>
      <p>Open File › Info and type it. The score and all 24 parts update together.</p>
    </details>
    <details>
      <summary>Which fonts do I need?</summary>
      <p>The full font list will be published here before launch.</p>
    </details>
    <details>
      <summary>Does it work with Dorico?</summary>
      <p>Not yet. These are Sibelius files.</p>
    </details>
  </div>
</section>

<section class="band">
  <div class="wrap" style="padding-top:72px;padding-bottom:72px">
    <h2 class="caps center" style="font-weight:500;margin:0">Also in the collection</h2>
    <div class="also">{also}</div>
  </div>
</section>
</main>
''' + FOOT + '''
<script>
document.querySelectorAll('.thumbs button').forEach(function (b) {
  b.addEventListener('click', function () {
    var m = document.getElementById('main-sheet');
    m.src = b.dataset.src; m.alt = b.dataset.alt;
    document.querySelectorAll('.thumbs button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
  });
});
</script>
</body>
</html>
'''

def redirect(to):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}"><meta http-equiv="refresh" content="0; url={to}"></head><body><a href="{to}">This page has moved.</a></body></html>\n'

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)

write('index.html', home())
for t in TEMPLATES:
    write(f'templates/{t["slug"]}/index.html', product(t))
for old, new in [('hark-style', 'the-ravel'), ('the-williams', 'the-korngold')]:
    write(f'templates/{old}/index.html', redirect(f'/templates/{new}/'))
urls = ['/'] + [f'/templates/{t["slug"]}/' for t in TEMPLATES]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
print('built', urls)
