#!/usr/bin/env python3
"""Builds the Fair Copy site into public/.

Run:  python3 tools/build.py
Names, prices, copy, FAQ and the bundle all live in this file. CSS is tools/site.css (inlined).
Images come from tools/make_images.py and tools/make_og.py.
"""
import os, re, json, html, datetime
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'public')
SITE = 'https://faircopyscores.com'
BRAND = 'Fair Copy'
CONTACT = 'faircopyscores@gmail.com'
TODAY = datetime.date.today().isoformat()

PRICE = 29.99
BUNDLE = {'slug': 'complete-set', 'name': 'The Complete Set', 'price': 69.99, 'was': 89.97}
BUNDLE['save'] = round(BUNDLE['was'] - BUNDLE['price'], 2)

def usd(x): return f'${x:,.2f}'

TEMPLATES = [
    {
        'slug': 'the-ravel', 'no': 'No. 1', 'name': 'The Ravel',
        'requires': [('Pantheon V', 'https://www.notationcentral.com/product/pantheon-v/', 39.99),
                     ('Risoluto', 'https://www.notationcentral.com/product/risoluto/', 39.99),
                     ('Roman Ionic', 'https://www.notationcentral.com/product/roman-ionic/', 24.99)],
        'tag': 'The concert score',
        'short': 'The engraved elegance of a French concert edition. Warm, ceremonial, and made for the concert hall.',
        'lede': 'Engraved French capitals, a French-house serif for the tempo marks, and the generous spacing of a published concert score.',
        'about': 'The Ravel is the template for the concert hall, drawn from the French engraved editions of the early twentieth century. The title is set in engraved French capitals, the tempo marks in a French-house serif, and the instrument names in a classic book face. It reads like a published edition, and an orchestra plays it like one.',
        'best': 'Concert, pops, and holiday programs',
        'title_font': 'Engraved French capitals', 'tempo_font': 'French-house serif', 'names': 'Classic serif', 'layouts': '1',
        'extra': ['Engraved title capitals and French-house tempo marks', 'Italic bar numbers under every bar of the score'],
    },
    {
        'slug': 'the-shostakovich', 'no': 'No. 2', 'name': 'The Shostakovich',
        'tag': 'The modern score',
        'short': 'Clean, modern, and architectural, with eight title-block layouts. Made for new music, film, and games.',
        'lede': 'Wide-spaced geometric capitals, bold Bodoni tempo marks, and circled rehearsal numbers, with eight title-block layouts built in.',
        'about': 'The Shostakovich is clean, modern, and architectural. Titles are set in wide-spaced geometric capitals between fine rules, tempo marks in bold Bodoni, and rehearsal numbers in circles. It comes as eight files, one for each kind of title block: one or two title lines, with or without a subtitle, with or without a dedication. Choose the one that fits, and the spacing is already right.',
        'best': 'Contemporary, film, and game scores',
        'title_font': 'Wide-spaced geometric capitals', 'tempo_font': 'Bold Bodoni', 'names': 'Geometric sans', 'layouts': '8',
        'extra': ['Eight title-block layouts: 1 or 2 title lines, subtitle, dedication', 'Circled rehearsal numbers and bold Bodoni tempo marks'],
    },
    {
        'slug': 'the-korngold', 'no': 'No. 3', 'name': 'The Korngold',
        'tag': 'The studio score',
        'short': 'The scoring-stage classic. Bold, clear, and readable from the back desk when the clock is running.',
        'lede': 'Bold Times titles, condensed instrument names, and large time signatures: the clear, fast-reading page of the scoring stage.',
        'about': 'The Korngold is the clear, fast-reading page of the scoring stage. Bold Times titles, condensed instrument names, and large time signatures a conductor can catch at a glance. Nothing decorative, nothing in the way. When the red light is on and the clock is running, this is the page to put on the stands.',
        'best': 'Recording sessions and pops concerts',
        'title_font': 'Bold Times', 'tempo_font': 'Bold Times', 'names': 'Condensed bold sans', 'layouts': '1',
        'extra': ['Large time signatures a conductor can read at a glance', 'Condensed bold instrument names and bar numbers under every bar'],
    },
]

COMMON_SPEC = [
    'Studio-ready titles and page numbers on the score and every part',
    'Custom lines for modern techniques, built in',
    'Score and part formatting in US (11 × 17 and 9 × 12) and UK/EU (A3 and A4) sizes',
    'Ready to print yourself or send to the librarian',
    'Type the title, composer, and show once, in File › Info',
]

FAQ = [
    ('What do I get?', 'The Sibelius files for the full score, with part formatting built in, in US sizes (11 × 17 score, 9 × 12 parts) and UK/EU sizes (A3 score, A4 parts). You also get PDFs showing how the score and parts print, and a short read-me.'),
    ('How do I put in my title?', 'Open File › Info in Sibelius and type the title, composer, arranger, show, and version. The score and the parts update together.'),
    ('Are the parts ready to print?', 'The part formatting is: titles, headers, page numbers, and tacet pages all match the score. The score itself is condensed, with pairs of winds and brass sharing a staff, so you separate those into individual players when you make the parts. For any instrument you add, copy the layout from one of the existing parts and it will match perfectly. The read-me shows how.'),
    ('Can I change the instrumentation?', 'Yes. It is an ordinary Sibelius score, so you can hide the staves you don’t need or add instruments in the usual way. To make a new instrument’s part match, copy the layout from one of the existing parts.'),
    ('How do I buy and get the files?', None),
    ('Which fonts do I need?', 'Every download includes the free Norfolk music fonts, an engraved-style set made for Sibelius, along with any other free fonts the template uses. The Shostakovich also uses Futura and PT Serif, which come with every Mac. The Korngold uses Opus, which comes with Sibelius, plus Times New Roman and Arial Narrow. <strong>The Ravel needs three fonts sold separately by Notation Central:</strong> <a href="https://www.notationcentral.com/product/pantheon-v/">Pantheon V</a>, <a href="https://www.notationcentral.com/product/risoluto/">Risoluto</a>, and <a href="https://www.notationcentral.com/product/roman-ionic/">Roman Ionic</a>. Without them it will not look like the previews. Notation Central takes 10% off Risoluto and Roman Ionic when you buy them together.'),
    ('Which versions of Sibelius does it work with?', 'The templates are made for the current version of Sibelius on Mac and Windows. If you use an older version, email us before you buy and we will confirm that it opens.'),
    ('Does it work with Dorico, Finale or MuseScore?', 'Not yet. These are Sibelius files.'),
    ('Can I see it before I buy?', 'Yes. Every template page has a preview PDF of the score and several parts, so you can see exactly how your music will look.'),
]

# ---------------------------------------------------------------- helpers
CSS = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read()
CSS = re.sub(r'/\*.*?\*/', '', CSS, flags=re.S)
CSS = re.sub(r'\s*\n\s*', '', CSS)
CSS = re.sub(r'\s*([{};,])\s*', r'\1', CSS).replace(';}', '}')

DIMS = {'score': (792, 1224, [480, 800, 1320, 2200]), 'score-page-2': (792, 1224, [480, 800, 1320, 2200]),
        'flute-part': (648, 864, [480, 800, 1320]), 'title-block': (792, 330, [640, 1100, 1800])}

def stem(t, kind): return f'/img/{t["slug"]}-sibelius-orchestral-template-{kind}'
def srcset(t, kind): return ', '.join(f'{stem(t, kind)}-{w}.webp {w}w' for w in DIMS[kind][2])
def src(t, kind, w=None): return f'{stem(t, kind)}-{w or DIMS[kind][2][1]}.webp'

def pic(t, kind, alt, sizes, cls='', eager=False, extra=''):
    pw, ph, ws = DIMS[kind]
    w = ws[1]; h = round(ph * w / pw)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{src(t, kind)}" srcset="{srcset(t, kind)}" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}" {load}{extra}>'

def mail(subject, body=''):
    u = f'mailto:{CONTACT}?subject=' + quote(subject)
    return u + ('&amp;body=' + quote(body) if body else '')

# Payhip checkout. Set PAYHIP_LIVE = True once payments are connected and the products are Visible.
PAYHIP_LIVE = False
PAYHIP = {'The Ravel': 'https://payhip.com/b/OcQvh', 'The Shostakovich': 'https://payhip.com/b/Yjl54',
          'The Korngold': 'https://payhip.com/b/yPExL', 'The Complete Set': 'https://payhip.com/b/HTEif'}
BUY_FAQ = ('Press Buy and pay by card on our secure checkout. Your files are ready to download straight away, with a receipt and your licence number by email. Keep a copy of the files, as the download link works once.'
           if PAYHIP_LIVE else 'Press Buy and send the pre-filled email. We reply with a secure payment link, and your files arrive by email as soon as it is paid.')

def buy_link(name, price):
    if PAYHIP_LIVE and name in PAYHIP: return PAYHIP[name]
    return mail(f'Order: {name}', f'Hi Fair Copy,\n\nI’d like to buy {name} ({usd(price)}).\n\nPaper size I mostly use (US or A3/A4): \n\nThanks!')

FAQ = [(q, a if a is not None else BUY_FAQ) for q, a in FAQ]

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n'

ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': BRAND, 'url': SITE + '/', 'email': CONTACT,
       'logo': SITE + '/icon-512.png', 'description': 'Orchestral score and parts templates for Sibelius.'}

def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}

def product_ld(name, desc, url, image, price, sku):
    return {'@context': 'https://schema.org', '@type': 'Product', 'name': f'{name} — Sibelius orchestral template', 'description': desc,
            'image': [SITE + image], 'sku': sku, 'category': 'Music notation templates', 'brand': {'@type': 'Brand', 'name': BRAND},
            'offers': {'@type': 'Offer', 'url': SITE + url, 'price': f'{price:.2f}', 'priceCurrency': 'USD',
                       'availability': 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/NewCondition'}}

def faq_ld(pairs):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]}

# Cache-busting for the tool's scripts: one short hash of all three, added to every reference.
import hashlib
_JS = os.path.join(os.path.dirname(__file__), '..', 'public', 'js')
_norm = lambda t: re.sub(r"\.mjs\?v=\w+", '.mjs', t)
JSV = hashlib.sha1(''.join(_norm(open(os.path.join(_JS, f'tp-{m}.mjs'), encoding='utf-8').read()) for m in ('app', 'pdf', 'extract')).encode()).hexdigest()[:8]
for _m in ('app', 'pdf', 'extract'):
    _f = os.path.join(_JS, f'tp-{_m}.mjs'); _t = open(_f, encoding='utf-8').read()
    _n = re.sub(r"'\./tp-(\w+)\.mjs(\?v=\w+)?'", lambda m: f"'./tp-{m.group(1)}.mjs?v={JSV}'", _t)
    if _n != _t: open(_f, 'w', encoding='utf-8').write(_n)

def head(title, desc, path, og, extra_head='', body_class=''):
    bc = f' class="{body_class}"' if body_class else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#F4EEE2">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=2" sizes="32x32">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/fonts/playfair.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/garamond.woff2" as="font" type="font/woff2" crossorigin>
{extra_head}<style>{CSS}</style>
<script type="speculationrules">{{"prerender":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"/samples/*"}}}},{{"not":{{"href_matches":"*.pdf"}}}}]}},"eagerness":"moderate"}}]}}</script>
<script>if(!(HTMLScriptElement.supports&&HTMLScriptElement.supports('speculationrules'))){{const d=new Set,t={{}};const g=a=>{{if(d.has(a.href))return;d.add(a.href);fetch(a.href,{{credentials:'same-origin',priority:'low'}}).catch(()=>{{}})}};const f=e=>{{const a=e.target.closest&&e.target.closest('a[href]');if(!a||a.origin!==location.origin||/\\.pdf$/.test(a.pathname)||a.pathname===location.pathname)return null;return a}};addEventListener('mouseover',e=>{{const a=f(e);if(a)t[a.href]=setTimeout(()=>g(a),65)}},{{passive:true}});addEventListener('mouseout',e=>{{const a=f(e);if(a)clearTimeout(t[a.href])}},{{passive:true}});addEventListener('touchstart',e=>{{const a=f(e);if(a)g(a)}},{{passive:true}})}}</script>
</head>
<body{bc}>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap site-header">
  <a class="wordmark" href="/" aria-label="Fair Copy home">Fair Copy</a>
  <nav class="site-nav" aria-label="Main">
    <a href="/#templates">Templates</a>
    <a href="/templates/complete-set/">The Complete Set</a>
    <a href="/title-page-generator/">Title Page Tool</a>
    <a href="/guides/">Guides</a>
    <a href="/faq/">FAQ</a>
  </nav>
</header>
'''

FREEBIE = 'https://payhip.com/b/IcAgn'

def freebie():
    return f'''
<section class="freebie" aria-labelledby="freebie-h">
  <div class="wrap freebie-in">
    <img src="/img/parts-checklist-360.webp" srcset="/img/parts-checklist-360.webp 360w, /img/parts-checklist-720.webp 720w" sizes="160px" width="160" height="207" alt="The Orchestral Parts Checklist, page one" loading="lazy" decoding="async">
    <div>
      <div class="caps-sm">Free download</div>
      <h2 id="freebie-h">The Orchestral Parts Checklist</h2>
      <p>Two pages to run through before any part reaches a player: page turns, cues, multirests, headers, tacets, and printing. It comes with the occasional email about new templates and guides.</p>
      <a class="btn btn-solid" href="{FREEBIE}" rel="noopener">Get the free checklist</a>
    </div>
  </div>
</section>'''

def foot():
    links = ''.join(f'<a href="/templates/{t["slug"]}/">{t["name"]}</a>' for t in TEMPLATES)
    return freebie() + f'''
<footer class="site-footer">
  <div class="wrap">
    <a class="wordmark" href="/">Fair Copy</a>
    <nav class="foot-nav" aria-label="Footer">{links}<a href="/templates/complete-set/">The Complete Set</a><a href="/title-page-generator/">Title Page Tool</a><a href="/guides/">Guides</a><a href="/faq/">FAQ</a><a href="mailto:{CONTACT}">Contact</a></nav>
    <span class="caps-sm">Orchestral templates for Sibelius</span>
  </div>
</footer>
'''

ORULE = '<div class="orule" aria-hidden="true"><span></span><i></i><span></span></div>'
def roster(cls=''):
    return f'''<div class="roster {cls}">
  <p class="roster-k">Music written in these templates has been performed by</p>
  <ul><li>New York Philharmonic</li><li>San Francisco Symphony</li><li>BBC Concert Orchestra</li></ul>
  <p class="roster-more">and by concert and studio orchestras in Los Angeles, London, Nashville, Vienna, and Budapest</p>
</div>'''

PROOF = 'Scores set in these templates have been performed by the New York Philharmonic, the San Francisco Symphony and the BBC Concert Orchestra, and by concert and studio orchestras in Los Angeles, London, Nashville, Vienna, and Budapest.'

def faq_html(pairs, open_first=True):
    return ''.join(f'<details{" open" if i == 0 and open_first else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(pairs))

def set_block(tag='h2', cta='Buy the set'):
    names = ', '.join(t['name'] for t in TEMPLATES[:-1]) + ', and ' + TEMPLATES[-1]['name']
    thumbs = ''.join(pic(t, 'score', '', '(max-width:700px) 40vw, 240px') for t in TEMPLATES)
    return f'''<div class="set">
    <div class="set-sheets" aria-hidden="true">{thumbs}</div>
    <div class="set-copy">
      <div class="caps">Best value · Save {usd(BUNDLE["save"])}</div>
      <{tag}>{BUNDLE["name"]}</{tag}>
      <p class="lede">All three house styles in one download: {names}. The right page for the concert hall, the scoring stage, and everything in between.</p>
      {ORULE}
      <div class="priceline"><span class="price">{usd(BUNDLE["price"])} <s>{usd(BUNDLE["was"])}</s></span><span class="caps-sm">Three templates · one price</span></div>
      <a class="btn btn-solid" href="{buy_link(BUNDLE["name"], BUNDLE["price"])}">{cta} · {usd(BUNDLE["price"])}</a>
      <p class="note-fonts"><strong>Before you buy:</strong> {requires_inline(TEMPLATES[0])}</p>
    </div>
  </div>'''

def card(t):
    u = f'/templates/{t["slug"]}/'
    return f'''      <article class="card">
        <a class="card-img" href="{u}" aria-label="{t["name"]}: see the pages">{pic(t, "title-block", t["name"] + " Sibelius template: title block of the full score", "(max-width:700px) 92vw, 380px")}</a>
        <div class="card-body">
          <div class="caps" style="font-size:13px">{t["no"]} · <span class="tag" style="letter-spacing:.02em;text-transform:none;font-size:16px">{t["tag"]}</span></div>
          <h3><a href="{u}">{t["name"]}</a></h3>
          <p>{t["short"]}</p>
          {'<p class="note-fonts"><a href="' + u + '#fonts">Needs three fonts, sold separately →</a></p>' if t.get('requires') else ''}
          <div class="card-foot"><span class="price">{usd(PRICE)}</span><a href="{u}">See the pages</a></div>
        </div>
      </article>
'''

# ---------------------------------------------------------------- pages
def home():
    hero = [TEMPLATES[2], TEMPLATES[1], TEMPLATES[0]]
    sz = '(max-width:700px) 52vw, 360px'
    sheets = ''.join('\n    ' + pic(t, 'score', f'{t["name"]} Sibelius orchestral template, first page of the full score', sz, cls=f's{i+1}', eager=(i == 2)) for i, t in enumerate(hero))
    preload = f'<link rel="preload" as="image" href="{src(TEMPLATES[0], "score")}" imagesrcset="{srcset(TEMPLATES[0], "score")}" imagesizes="{sz}" fetchpriority="high">\n'
    rows = [('Title', 'title_font'), ('Tempo marks', 'tempo_font'), ('Instrument names', 'names'), ('Title layouts', 'layouts'), ('Best for', 'best')]
    th = ''.join(f'<th scope="col"><a href="/templates/{t["slug"]}/">{t["name"]}</a></th>' for t in TEMPLATES)
    trs = ''.join('<tr><th scope="row">' + lab + '</th>' + ''.join(f'<td data-label="{t["name"]}">{t[k]}</td>' for t in TEMPLATES) + '</tr>' for lab, k in rows)
    trs += '<tr class="row-price"><th scope="row">Price</th>' + ''.join(f'<td class="price">{usd(PRICE)}</td>' for t in TEMPLATES) + '</tr>'
    desc = f'Three Sibelius orchestral templates with studio-ready titles and page numbering, and parts styled to match. Print-ready in US and A3/A4. {usd(PRICE)} each, or all three for {usd(BUNDLE["price"])}.'
    lds = ld({'@context': 'https://schema.org', '@graph': [ORG,
              {'@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': BRAND, 'publisher': {'@id': SITE + '/#org'}},
              {'@type': 'ItemList', 'name': 'Sibelius orchestral templates', 'itemListElement': [
                  {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/templates/{t["slug"]}/', 'name': t['name']} for i, t in enumerate(TEMPLATES)]}]})
    lds += ld(faq_ld(FAQ[:5]))
    return head('Sibelius Orchestral Templates: Score & Parts | Fair Copy', desc, '/', '/og/fair-copy.png', preload + lds) + f'''
<main id="main">
<section class="wrap hero">
  <div class="hero-copy">
    <div class="caps">Sibelius orchestral templates</div>
    <h1>Start from<br>a fair copy.</h1>
    {ORULE}
    <p>Present a polished, professional score and parts to every ensemble you work with. Three Sibelius templates, made by a working orchestrator and proven on the concert stage and the scoring stage.</p>
    <div class="actions">
      <a class="btn btn-solid" href="#templates">Choose a template · {usd(PRICE)}</a>
      <a class="btn" href="/templates/complete-set/">All three · {usd(BUNDLE["price"])}</a>
    </div>
    <p class="micro">One-time purchase. Instant download. Free updates.</p>
  </div>
  <div class="sheets">{sheets}
  </div>
</section>

<div class="wrap proof">{roster()}</div>

<section id="templates" class="band">
  <div class="wrap section">
    <div class="center">
      <div class="caps">Tools for working composers</div>
      <h2 class="h2-italic">Three house styles for the orchestra</h2>
      <p class="sub">Each is a complete Sibelius score for full orchestra, with titles, page numbers, and a matching style for the parts, ready to print on US or A3/A4 paper.</p>
    </div>
    <div class="grid3">
{"".join(card(t) for t in TEMPLATES)}    </div>
    <div class="compare">
      <table>
        <caption class="caps" style="caption-side:top;text-align:left;padding-bottom:14px">Compare the templates</caption>
        <thead><tr><th></th>{th}</tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="wrap section">
  <div class="center">
    <div class="caps">Tested where it counts</div>
    <h2 class="h2-italic">Built properly, so you can spend your time writing</h2>
  </div>
  <div class="three">
    <div><h3>Publication-quality layout</h3><p>Every title, tempo mark, rehearsal mark, and bar number is set to the standard of a published edition, on the score and on every part. First impressions are made before a single note is played.</p></div>
    <div><h3>Everything in its place</h3><p>Titles, tempo marks, rehearsal marks, and page numbers sit exactly where players and conductors expect them, clear and easy to read.</p></div>
    <div><h3>Hours back on every project</h3><p>Every style, position, and spacing rule is already set. Skip the layout work and start writing in bar one.</p></div>
  </div>
</section>

<section id="set" class="wrap" style="padding-bottom:88px">
  {set_block()}
</section>

<section id="inside" class="band">
  <div class="wrap section inside">
  <div class="inside-intro">
    <h2>What’s in<br>every template</h2>
    <p>Everything a copyist would set up by hand, done once and done properly.</p>
  </div>
  <dl class="facts">
    <div><dt>Studio-ready titling</dt><dd>Every page of the score and parts is titled and numbered the way scoring stages and orchestra librarians expect.</dd></div>
    <div><dt>Custom lines</dt><dd>The lines modern music calls for, built in and ready to use.</dd></div>
    <div><dt>Print-ready</dt><dd>Print it yourself, or send it straight to the orchestra librarian.</dd></div>
    <div><dt>US and UK/EU sizes</dt><dd>11 × 17 score and 9 × 12 parts for the US. A3 score and A4 parts for the UK and Europe.</dd></div>
    <div><dt>Score and parts that match</dt><dd>Parts carry the same titles, headers, and house style as the score, with tacet pages ready.</dd></div>
    <div><dt>Full orchestra</dt><dd>Triple winds, full brass, percussion, harp, organ, choir, and strings. Use what you need and hide the rest.</dd></div>
    <div><dt>One place to type</dt><dd>Type the title, composer, and show once, and every page updates.</dd></div>
    <div><dt>A complete house style</dt><dd>Text, tempos, rehearsal marks, dynamics, and chord symbols, all designed to match.</dd></div>
  </dl>
  </div>
</section>

<section class="wrap section">
  <div class="center">
    <div class="caps">How it works</div>
    <h2 class="h2-italic">From download to first rehearsal</h2>
  </div>
  <div class="three">
    <div><div class="num">1</div><h3>Open the template</h3><p>Choose the US or A3/A4 file and open it in Sibelius. The full orchestra is set up and waiting.</p></div>
    <div><div class="num">2</div><h3>Type your title once</h3><p>Fill in File › Info, and the title block, headers, and footers update on the score and every part.</p></div>
    <div><div class="num">3</div><h3>Write, then print</h3><p>Write your music, then print the set yourself or send the PDFs to the librarian.</p></div>
  </div>
</section>


<section class="wrap section split">
  <div class="side"><h2>Questions</h2><p style="margin:18px 0 0"><a href="/faq/">Read all the questions</a></p></div>
  <div class="main-col">{faq_html(FAQ[:5])}</div>
</section>

<section class="cta">
  <h2>Make the first impression count.</h2>
  <div class="actions">
    <a class="btn btn-solid" href="#templates">Choose a template · {usd(PRICE)}</a>
    <a class="btn" href="/templates/complete-set/">All three · {usd(BUNDLE["price"])}</a>
  </div>
</section>
</main>
''' + foot() + '</body>\n</html>\n'

GALLERY_JS = '''<script>
document.querySelectorAll('.thumbs button').forEach(function(b){b.addEventListener('click',function(){
var m=document.getElementById('main-sheet'),z=document.getElementById('zoom');
m.srcset=b.dataset.srcset;m.src=b.dataset.src;m.alt=b.dataset.alt;m.width=b.dataset.w;m.height=b.dataset.h;z.href=b.dataset.full;
document.querySelectorAll('.thumbs button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});});});
</script>'''

def fonts_total(t):
    # Notation Central takes 10% off Risoluto and Roman Ionic bought together (applied at checkout).
    req = {n: p for n, _, p in t['requires']}
    pair = round((req.get('Risoluto', 0) + req.get('Roman Ionic', 0)) * 0.9, 2)
    return round(sum(req.values()) - req.get('Risoluto', 0) - req.get('Roman Ionic', 0) + pair, 2)

def requires_inline(t):
    req = t.get('requires')
    links = ', '.join(f'<a class="nw" href="{u}" rel="noopener">{n}</a>' for n, u, _ in req[:-1]) + ', and ' + f'<a class="nw" href="{req[-1][1]}" rel="noopener">{req[-1][0]}</a>'
    return f'{t["name"]} also needs three fonts from Notation Central, sold separately: {links} <span class="nw">({usd(fonts_total(t))} with their bundle discount)</span>. The other two need nothing extra.'

def requires_html(t, where='box'):
    req = t.get('requires')
    if not req: return ''
    items = ''.join(f'<li><a href="{u}" rel="noopener">{n}</a> · {usd(p)}</li>' for n, u, p in req)
    names = ', '.join(n for n, _, _ in req[:-1]) + ', and ' + req[-1][0]
    return f'''<div class="requires" id="fonts" role="note">
      <strong>Fonts sold separately.</strong> {t["name"]} is built around three engraving fonts from Notation Central: {names}. They are not included, and the template will not look right without them. Buy and install them before you open the file.
      <ul>{items}</ul>
      <p class="requires-deal">Buy Risoluto and Roman Ionic together and Notation Central takes 10% off both at checkout, so all three come to <span class="nw">{usd(fonts_total(t))}</span>.</p>
      <em>Everything else it needs is included or already on your computer.</em>
    </div>'''

def product(t):
    url = f'/templates/{t["slug"]}/'
    others = [o for o in TEMPLATES if o is not t]
    also = ''.join(f'<a href="/templates/{o["slug"]}/">{pic(o, "title-block", "", "130px")}<span><strong>{o["name"]}</strong>{o["tag"]} · {usd(PRICE)}</span></a>' for o in others)
    also += f'<a href="/templates/complete-set/">{pic(TEMPLATES[0], "score", "", "130px")}<span><strong>{BUNDLE["name"]}</strong>All three · {usd(BUNDLE["price"])}</span></a>'
    views = [('score', 'the first page of the full score', 'Score, page 1'), ('score-page-2', 'the second page of the full score', 'Score, page 2'),
             ('flute-part', 'the first page of the flute part', 'Flute part'), ('title-block', 'the title block', 'Title block')]
    tb = ''
    for i, (k, alt, lab) in enumerate(views):
        pw, ph, ws = DIMS[k]
        tb += f'\n      <button type="button" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Show {lab.lower()}" data-src="{src(t, k)}" data-srcset="{srcset(t, k)}" data-full="{src(t, k, ws[-1])}" data-w="{ws[1]}" data-h="{round(ph * ws[1] / pw)}" data-alt="{t["name"]} Sibelius template, {alt}">{pic(t, k, "", "120px")}</button>'
    spec = ''.join(f'\n      <li>{s}</li>' for s in t['extra'] + COMMON_SPEC + [f'Best for: {t["best"].lower()}'])
    desc = f'{t["name"]} is {t["tag"].lower()} for Sibelius: an orchestral template with studio-ready titles, page numbering, and matching part formatting, in US and A3/A4. {usd(PRICE)}.'
    sz = '(max-width:900px) 92vw, 680px'
    preload = f'<link rel="preload" as="image" href="{src(t, "score")}" imagesrcset="{srcset(t, "score")}" imagesizes="{sz}" fetchpriority="high">\n'
    faqs = FAQ[:6]
    lds = ld(product_ld(t['name'], desc, url, src(t, 'score', 1320), PRICE, 'FC-' + t['slug'].upper())) + ld(crumbs_ld([('Templates', '/#templates'), (t['name'], url)])) + ld(faq_ld(faqs))
    sample = f'/samples/fair-copy-{t["slug"]}-sample.pdf'
    return head(f'{t["name"]}: Sibelius Orchestral Score Template | Fair Copy', desc, url, f'/og/{t["slug"]}.png', preload + lds, 'has-bar') + f'''
<main id="main">
<nav class="wrap crumbs" aria-label="Breadcrumb"><a href="/#templates">Templates</a> <span aria-hidden="true">◆</span> {t["name"]}</nav>

<section class="wrap product">
  <div class="gallery">
    <a id="zoom" class="zoom" href="{src(t, "score", 2200)}" target="_blank" rel="noopener" aria-label="Open the page at full size">{pic(t, "score", f'{t["name"]} Sibelius orchestral template, the first page of the full score', sz, cls="main", eager=True, extra=' id="main-sheet"')}</a>
    <div class="thumbs">{tb}
    </div>
    <small>Click the page to see it at full size.</small>
  </div>

  <aside class="buybox">
    <div class="caps">{t["no"]} · {t["tag"]}</div>
    <h1>{t["name"]}</h1>
    <p class="lede">{t["lede"]}</p>
    {ORULE}
    <div class="priceline"><span class="price">{usd(PRICE)}</span><span class="caps-sm">One-time purchase</span></div>
    {requires_html(t)}
    <a class="btn btn-solid" href="{buy_link(t["name"], PRICE)}">Buy {t["name"]} · {usd(PRICE)}</a>
    <a class="btn" href="/templates/complete-set/">All three · {usd(BUNDLE["price"])}</a>
    <a class="btn" href="{sample}">Preview the pages (PDF)</a>
    <ul class="spec">{spec}
    </ul>
  </aside>
</section>

<section class="band">
  <div class="wrap section split">
    <div class="side"><h2>{t["tag"]}</h2></div>
    <div class="main-col">
      <p style="margin:0;font-size:22px">{t["about"]}</p>
      {roster('roster-left')}
    </div>
  </div>
</section>

<section class="wrap section split">
  <div class="side">
    <h2>The orchestra</h2>
    <p style="margin:18px 0 0;max-width:360px">A full symphonic line-up, ready to trim. Hide the staves you don’t need. Winds and brass are condensed in the score, so separate them into individual players when you make the parts. Copy the layout from an existing part to any you add, and they will match perfectly.</p>
  </div>
  <div class="main-col groups">
    <div><h3>Woodwinds</h3><p>Flutes 1.2, Piccolo 3, Oboes 1.2, English Horn, Clarinets 1.2 in B♭, Bass Clarinet, Bassoons 1.2, Contrabassoon</p></div>
    <div><h3>Brass</h3><p>Horns 1.3 and 2.4 in F, Trumpets 1.2 and 3 in B♭, Trombones 1.2, Bass Trombone, Tuba</p></div>
    <div><h3>Percussion &amp; keys</h3><p>Timpani, three percussion staves, Organ and Pedals, and Harp</p></div>
    <div><h3>Voices &amp; strings</h3><p>Choir, 1st and 2nd Violins, Violas, Cellos, and Basses</p></div>
  </div>
</section>

<section class="band">
  <div class="wrap section split">
    <div class="side"><h2>Questions</h2><p style="margin:18px 0 0"><a href="/faq/">Read all the questions</a></p></div>
    <div class="main-col">{faq_html(faqs)}</div>
  </div>
</section>

<section class="wrap" style="padding-top:72px;padding-bottom:72px">
  <h2 class="caps center" style="font-weight:500;margin:0">Also in the collection</h2>
  <div class="also">{also}</div>
</section>
</main>
<div class="buybar"><span>{t["name"]} · {usd(PRICE)}</span><a href="{buy_link(t["name"], PRICE)}">Buy</a></div>
''' + foot() + GALLERY_JS + '\n</body>\n</html>\n'

def bundle():
    url = '/templates/complete-set/'
    desc = f'All three Fair Copy Sibelius orchestral templates in one download: The Ravel, The Shostakovich, and The Korngold. {usd(BUNDLE["price"])}, save {usd(BUNDLE["save"])}.'
    lds = ld(product_ld(BUNDLE['name'], desc, url, src(TEMPLATES[0], 'score', 1320), BUNDLE['price'], 'FC-COMPLETE-SET')) + ld(crumbs_ld([('Templates', '/#templates'), (BUNDLE['name'], url)]))
    cards = ''.join(card(t) for t in TEMPLATES)
    return head('The Complete Set — 3 Sibelius Orchestral Templates | Fair Copy', desc, url, '/og/fair-copy.png', lds, 'has-bar') + f'''
<main id="main">
<nav class="wrap crumbs" aria-label="Breadcrumb"><a href="/#templates">Templates</a> <span aria-hidden="true">◆</span> {BUNDLE["name"]}</nav>
<section class="wrap" style="padding-top:32px;padding-bottom:72px">
  {set_block(tag='h1', cta='Buy the set')}
</section>
<section class="band">
  <div class="wrap section">
    <div class="center"><div class="caps">What’s in the set</div><h2 class="h2-italic">A style for every room you write for</h2>
    <p class="sub">Bought separately, the three come to {usd(BUNDLE["was"])}. Together, {usd(BUNDLE["price"])}.</p></div>
    <div class="grid3">
{cards}    </div>
  </div>
</section>
<section class="wrap section split">
  <div class="side"><h2>In every template</h2></div>
  <div class="main-col"><ul class="spec" style="margin:0">{"".join(f"<li>{s}</li>" for s in COMMON_SPEC)}</ul>
  {roster('roster-left')}</div>
</section>
</main>
<div class="buybar"><span>{BUNDLE["name"]} · {usd(BUNDLE["price"])}</span><a href="{buy_link(BUNDLE["name"], BUNDLE["price"])}">Buy</a></div>
''' + foot() + '</body>\n</html>\n'

def faq_page():
    desc = 'Answers about Fair Copy Sibelius orchestral templates: what you get, paper sizes, fonts, Sibelius versions and how to buy.'
    lds = ld(faq_ld(FAQ)) + ld(crumbs_ld([('FAQ', '/faq/')]))
    return head('Sibelius Orchestral Template FAQ | Fair Copy', desc, '/faq/', '/og/fair-copy.png', lds) + f'''
<main id="main">
<div class="wrap prose">
  <div class="caps">Questions</div>
  <h1>Frequently asked questions</h1>
  <p class="lede">Everything people ask before they buy.</p>
  <div style="margin-top:36px">{faq_html(FAQ, open_first=False)}</div>
  <div class="callout"><h2>Still not sure?</h2><p>Email <a href="mailto:{CONTACT}">{CONTACT}</a> and a working orchestrator will answer, usually within a day. Or <a href="/#templates">look through the three templates</a> and preview their pages.</p></div>
</div>
</main>
''' + foot() + '</body>\n</html>\n'

def guide():
    url = '/guides/orchestral-score-template-sibelius/'
    desc = 'How to lay out an orchestral score and parts in Sibelius: paper sizes, title blocks, page numbering, tempo marks, and parts, the way studios and librarians expect.'
    r, s, k = TEMPLATES[0], TEMPLATES[1], TEMPLATES[2]
    lds = ld({'@context': 'https://schema.org', '@type': 'Article', 'headline': 'How to lay out an orchestral score and parts in Sibelius', 'description': desc,
              'image': [SITE + src(r, 'score', 1320)], 'datePublished': '2026-12-02', 'dateModified': TODAY,
              'author': {'@id': SITE + '/#org'}, 'publisher': ORG, 'mainEntityOfPage': SITE + url}) + ld(crumbs_ld([('Guides', '/guides/'), ('Score layout in Sibelius', url)]))
    fig = lambda t, kind, cap: f'<figure>{pic(t, kind, cap, "(max-width:760px) 92vw, 720px")}<figcaption>{cap}</figcaption></figure>'
    return head('How to Lay Out an Orchestral Score in Sibelius | Fair Copy', desc, url, '/og/fair-copy.png', lds) + f'''
<main id="main">
<article class="wrap prose">
  <div class="caps">Guide</div>
  <h1>How to lay out an orchestral score and parts in Sibelius</h1>
  <p class="lede">A score that looks professional gets a better first reading. Here is what orchestras, scoring stages, and librarians expect to see on the page, and how to set it up in Sibelius.</p>

  <h2>1. Use the paper sizes players expect</h2>
  <p>In the US, full scores are usually printed on tabloid paper (11 × 17 in) and parts on 9 × 12 in. In the UK and Europe the usual pair is A3 for the score and A4 for parts. Set the size in Layout › Document Setup before you write anything, because changing it later reflows every page. For a bound score, mirror the margins so the inside edge has room for the binding.</p>

  <h2>2. Build a title block that reads at a glance</h2>
  <p>The first page should show the title, the composer, lyricist, and arranger, and what the chart is for: the orchestra, the show, or the session. In Sibelius, type these once in File › Info and let the text on the page read from those fields. Then the score and every part stay in step when something changes.</p>
  {fig(r, 'title-block', 'A title block that reads from File › Info: show, title, composer, lyricist, and arranger.')}

  <h2>3. Put a title and page number on every page</h2>
  <p>On a session, pages get separated and stands get swapped. Every page of the score and of each part should carry the part name, the title, and the page number in its header, and a version in the footer, so anyone can pick up a loose page and know where it belongs.</p>

  <h2>4. Number the bars and put tempo marks where conductors look</h2>
  <p>Studio scores number every bar, usually beneath the bottom staff, so anyone can call a bar number and everyone can find it. Tempo text and rehearsal marks belong above the top staff and again above the strings. In Sibelius these are system objects: choose where they appear in Appearance › House Style › System Object Positions.</p>
  {fig(k, 'score', 'Bar numbers under every bar, large time signatures, and tempo marks above the top staff and the strings.')}

  <h2>5. Keep spacing in the styles, not in dragged objects</h2>
  <p>Text nudged by hand falls out of place the moment the page size or the music changes. Set positions in the text styles, Default Positions, and Appearance › Engraving Rules instead, and the layout holds.</p>

  <h2>6. Make the parts as carefully as the score</h2>
  <p>Players see only their own part. Each one needs its own title block, sensible multirests, a clear tacet page when the instrument doesn’t play, and the same fonts and marks as the score.</p>
  {fig(s, 'flute-part', 'A part with its own title block, header, and tacet bar.')}

  <div class="callout">
    <h2>Or start with all of this already done</h2>
    <p>Fair Copy templates are complete Sibelius scores, with matching part formatting, set up exactly this way, in US and A3/A4 sizes. Choose <a href="/templates/{r["slug"]}/">{r["name"]}</a> for the concert hall, <a href="/templates/{s["slug"]}/">{s["name"]}</a> for a modern page, or <a href="/templates/{k["slug"]}/">{k["name"]}</a> for the scoring stage. Each is {usd(PRICE)}, or <a href="/templates/complete-set/">all three for {usd(BUNDLE["price"])}</a>.</p>
    <div class="actions"><a class="btn btn-solid" href="/#templates">See the templates</a></div>
  </div>
  {more_guides('orchestral-score-template-sibelius')}
</article>
</main>
''' + foot() + '</body>\n</html>\n'

import re as _re
from guides import GUIDES
GUIDE_LIST = [{'slug': 'orchestral-score-template-sibelius', 'title': 'How to lay out an orchestral score and parts in Sibelius',
               'desc': 'Paper sizes, title blocks, page numbering, tempo marks, and parts, the way studios and librarians expect.'}] + GUIDES

def more_guides(cur):
    items = ''.join(f'<li><a href="/guides/{g["slug"]}/">{g["title"]}</a></li>' for g in GUIDE_LIST if g['slug'] != cur)
    return f'<h2>More guides</h2><ul>{items}</ul>'

def guide_page(g):
    url = f'/guides/{g["slug"]}/'
    tmap = {t['slug']: t for t in TEMPLATES}
    first = []
    def figrep(m):
        t = tmap[m.group(1)]; first.append(t)
        return f'<figure>{pic(t, m.group(2), m.group(3), "(max-width:760px) 92vw, 720px")}<figcaption>{m.group(3)}</figcaption></figure>'
    body = _re.sub(r'\{fig:([a-z-]+):([a-z0-9-]+):([^}]+)\}', figrep, g['body'])
    img = [SITE + src(first[0], 'score', 1320)] if first else []
    lds = ld({'@context': 'https://schema.org', '@type': 'Article', 'headline': g['title'], 'description': g['desc'], 'image': img,
              'datePublished': g['date'], 'dateModified': TODAY, 'author': {'@id': SITE + '/#org'}, 'publisher': ORG,
              'mainEntityOfPage': SITE + url}) + ld(crumbs_ld([('Guides', '/guides/'), (g['title'], url)]))
    return head(g['seo_title'] + ' | Fair Copy', g['desc'], url, '/og/fair-copy.png', lds) + f"""
<main id="main">
<article class="wrap prose">
  <div class="caps"><a href="/guides/">Guides</a></div>
  <h1>{g['title']}</h1>
  <p class="lede">{g['lede']}</p>
{body}
  {more_guides(g['slug'])}
</article>
</main>
""" + foot() + '</body>\n</html>\n'

def guides_index():
    url = '/guides/'
    desc = 'Free guides to orchestral score and parts layout: score order, formatting parts, paper sizes, and setting up Sibelius.'
    lds = ld({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Fair Copy guides', 'url': SITE + url, 'description': desc,
              'hasPart': [{'@type': 'Article', 'headline': g['title'], 'url': f'{SITE}/guides/{g["slug"]}/'} for g in GUIDE_LIST]}) + ld(crumbs_ld([('Guides', url)]))
    cards = ''.join(f'<li><h2><a href="/guides/{g["slug"]}/">{g["title"]}</a></h2><p>{g["desc"]}</p></li>' for g in GUIDE_LIST)
    return head('Orchestral Score & Parts Layout Guides | Fair Copy', desc, url, '/og/fair-copy.png', lds) + f"""
<main id="main">
<div class="wrap prose">
  <div class="caps">Guides</div>
  <h1>Guides to orchestral score layout</h1>
  <p class="lede">How professional scores and parts are put together, from score order to paper sizes. Written for composers, arrangers, and orchestrators.</p>
  <ul class="guide-list">{cards}</ul>
  <div class="callout"><h2>Skip the setup</h2><p>Fair Copy templates arrive with all of this already done, in US and A3/A4 sizes.</p><div class="actions"><a class="btn btn-solid" href="/#templates">See the templates</a></div></div>
</div>
</main>
""" + foot() + '</body>\n</html>\n'

def tool():
    url = '/title-page-generator/'
    desc = 'Free score title page generator. Drop in your score PDF or type the details, pick a style, and download a title page and instrumentation page as a print-ready PDF.'
    lds = ld({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Fair Copy Title Page Generator', 'url': SITE + url, 'description': desc,
              'applicationCategory': 'DesignApplication', 'operatingSystem': 'Any', 'browserRequirements': 'Requires JavaScript',
              'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'publisher': {'@id': SITE + '/#org'}}) + ld(crumbs_ld([('Title page generator', url)]))
    styles = ''.join(f'<label><input type="radio" name="tp-style" value="{t["slug"][4:]}"{" checked" if i == 0 else ""}><span>{t["name"]}<small>{t["tag"]}</small></span></label>' for i, t in enumerate(TEMPLATES))
    demo = 'Flutes 1.2\nOboes 1.2\nClarinets 1.2 in B♭\nBassoons 1.2\n\nHorns 1.2 in F\nTrumpets 1.2 in B♭\nTrombones 1.2\nTuba\n\nTimpani\nPercussion\nHarp\n\n1st Violins\n2nd Violins\nViolas\nCellos\nBasses'
    pre = ''.join(f'<link rel="modulepreload" href="/js/{m}.mjs?v={JSV}">' for m in ('tp-app', 'tp-pdf', 'tp-extract')) + ''.join(f'<link rel="preload" href="/fonts/pdf/ravel-{k}.woff2" as="font" type="font/woff2" crossorigin>' for k in ('display', 'text', 'italic')) + '\n'
    return head('Free Score Title Page Generator (PDF) | Fair Copy', desc, url, '/og/fair-copy.png', lds + pre) + f'''
<main id="main">
<div class="wrap" style="padding-top:48px">
  <div class="caps">Free tool</div>
  <h1 style="margin:14px 0 0;font-family:var(--d);font-weight:900;font-size:clamp(40px,5.4vw,68px);line-height:1.02">Score title page generator</h1>
  <p class="lede" style="max-width:760px">Drop in your score and get a title page and an instrumentation page in seconds, in any of the three Fair Copy styles. Everything happens in your browser, so your score never leaves your computer.</p>
</div>
<section class="wrap tool">
  <form id="tp-form" onsubmit="return false">
    <label class="drop" id="tp-drop"><input type="file" id="tp-file" accept="application/pdf,.pdf"><strong>Drop your score PDF here</strong>or click to choose a file. The title, credits, and instrument names are read from the first page.</label>
    <p id="tp-status" role="status" aria-live="polite"></p>

    <fieldset><legend>Style</legend><div class="styles">{styles}</div></fieldset>

    <div class="field"><label class="lab" for="tp-title">Title (one or two lines)</label><textarea id="tp-title" rows="2">Title of\nthe Piece</textarea></div>
    <div class="field"><label class="lab" for="tp-subtitle">Composer or artist line</label><input id="tp-subtitle" value="Composer Name"></div>
    <fieldset><legend>Credits (what they did, and who)</legend>
      <div class="row2" style="margin-top:0"><input aria-label="Credit 1 role" id="tp-role1" value="Arranged and Orchestrated by"><input aria-label="Credit 1 name" id="tp-name1" value="Your Name"></div>
      <div class="row2"><input aria-label="Credit 2 role" id="tp-role2" value="Conducted by"><input aria-label="Credit 2 name" id="tp-name2" value="Conductor Name"></div>
      <div class="row2"><input aria-label="Credit 3 role" id="tp-role3" placeholder="Lyrics by"><input aria-label="Credit 3 name" id="tp-name3" placeholder="Name"></div>
    </fieldset>
    <div class="row2" style="margin-top:16px">
      <div><label class="lab" for="tp-org">Orchestra or client</label><div class="field" style="margin:0"><input id="tp-org" value="City Symphony"></div></div>
      <div><label class="lab" for="tp-prog">Concert or project</label><div class="field" style="margin:0"><input id="tp-prog" value="Holiday Pops"></div></div>
    </div>
    <div class="row2" style="margin-top:16px">
      <div><label class="lab" for="tp-date">Date</label><div class="field" style="margin:0"><input id="tp-date" value="December 2026"></div></div>
      <div><label class="lab" for="tp-label">Header</label><div class="field" style="margin:0"><select id="tp-label"><option>Full Score</option><option>Transposed Score</option><option>Score in C</option><option>Conductor’s Score</option></select></div></div>
    </div>
    <div class="field"><label class="lab" for="tp-instr">Instrumentation (one per line, blank line between sections)</label><textarea id="tp-instr" rows="14">{demo}</textarea></div>
    <div class="field"><label class="lab" for="tp-paper">Paper size</label><select id="tp-paper"><option value="tabloid">US score · 11 × 17 in</option><option value="a3">UK/EU score · A3</option><option value="part">US part · 9 × 12 in</option><option value="a4">UK/EU part · A4</option></select></div>
  </form>

  <div class="preview">
    <div class="pages">
      <figure><canvas id="tp-c1" width="396" height="612" aria-label="Preview of the title page"></canvas><figcaption>Title page</figcaption></figure>
      <figure><canvas id="tp-c2" width="396" height="612" aria-label="Preview of the instrumentation page"></canvas><figcaption>Instrumentation</figcaption></figure>
    </div>
    <div class="actions"><button class="btn btn-solid" id="tp-download" type="button" style="flex:1 1 100%">Download the PDF · free</button></div>
    <p class="micro">Two print-ready pages for the front of your score.</p>
  </div>
</section>

<section class="band">
  <div class="wrap section">
    <div class="center"><div class="caps">Make the rest of the score match</div><h2 class="h2-italic">The title page is the start. The templates do the rest.</h2>
    <p class="sub">Each style has a matching Sibelius template: a full score with matching part formatting, titled, numbered, and ready to print.</p></div>
    <div class="grid3">
{"".join(card(t) for t in TEMPLATES)}    </div>
  </div>
</section>

<section class="wrap section split">
  <div class="side"><h2>How it works</h2></div>
  <div class="main-col">
    <details open><summary>Is my score uploaded anywhere?</summary><p>No. Your browser reads the PDF on your own computer. It is never sent to us or to anyone else.</p></details>
    <details><summary>What does it read from my score?</summary><p>The title, the composer, lyricist, and arranger, the orchestra or concert line, and the instrument names down the left of the first page of music. You can correct anything before you download.</p></details>
    <details><summary>What if nothing fills in?</summary><p>The tool can only read PDFs exported from notation software such as Sibelius, Dorico, or Finale. A scanned or photographed score is just a picture, so the boxes stay empty. Type your title, credits, and instruments into the boxes yourself and the pages are made the same way.</p></details>
    <details><summary>Is it free?</summary><p>Yes. Use the pages on any score you like, as often as you like.</p></details>
  </div>
</section>
</main>
''' + foot() + f'<script type="module" src="/js/tp-app.mjs?v={JSV}"></script>\n</body>\n</html>\n'

def notfound():
    return head('Page not found | Fair Copy', 'This page could not be found.', '/404.html', '/og/fair-copy.png').replace('index, follow, max-image-preview:large', 'noindex') + '''
<main id="main" class="wrap center" style="padding-top:120px;padding-bottom:120px"><div class="caps">Tacet</div><h1 style="font-family:var(--d);font-weight:900;font-size:64px;margin:16px 0">Page not found</h1><p><a href="/">Back to the templates</a></p></main>
''' + foot() + '</body>\n</html>\n'

def redirect(to):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head><body><a href="{to}">This page has moved.</a></body></html>\n'

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)

write('index.html', home())
for t in TEMPLATES:
    write(f'templates/{t["slug"]}/index.html', product(t))
write('templates/complete-set/index.html', bundle())
write('faq/index.html', faq_page())
write('title-page-generator/index.html', tool())
write('guides/orchestral-score-template-sibelius/index.html', guide())
write('guides/index.html', guides_index())
for g in GUIDES:
    write(f'guides/{g["slug"]}/index.html', guide_page(g))
write('404.html', notfound())
for old, new in [('hark-style', 'the-ravel'), ('the-williams', 'the-korngold')]:
    write(f'templates/{old}/index.html', redirect(f'/templates/{new}/'))
urls = ['/'] + [f'/templates/{t["slug"]}/' for t in TEMPLATES] + ['/templates/complete-set/', '/title-page-generator/', '/guides/', '/guides/orchestral-score-template-sibelius/'] + [f'/guides/{g["slug"]}/' for g in GUIDES] + ['/faq/']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
write('site.webmanifest', json.dumps({'name': BRAND, 'short_name': BRAND, 'start_url': '/', 'display': 'browser', 'background_color': '#F4EEE2', 'theme_color': '#F4EEE2',
      'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}))
print('built', urls)
