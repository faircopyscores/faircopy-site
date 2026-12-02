#!/usr/bin/env python3
"""Share images (1200x630) and app icons. Needs: pillow, fonttools, brotli."""
import os, io
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
def font(name, size, wght):
    f = TTFont(f'{PUB}/fonts/{name}.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); b.seek(0)
    ft = ImageFont.truetype(b, size); ft.set_variation_by_axes([wght]); return ft
PAPER, INK = (244, 238, 226), (27, 26, 23)
def og(out, kicker, title, sub, slug):
    im = Image.new('RGB', (1200, 630), PAPER); d = ImageDraw.Draw(im)
    sc = Image.open(f'{PUB}/img/{slug}-sibelius-orchestral-template-score-800.webp').convert('RGB')
    sc = sc.resize((430, round(sc.height * 430 / sc.width)), Image.LANCZOS)
    sh = Image.new('RGB', (sc.width + 8, sc.height + 8), (214, 204, 186)); im.paste(sh, (716, 66)); im.paste(sc, (710, 58))
    d.text((70, 70), 'Fair Copy', font=font('playfair', 34, 900), fill=INK)
    d.text((70, 200), kicker.upper(), font=font('garamond', 22, 500), fill=INK, spacing=4)
    y = 240
    for line in title.split('\n'):
        d.text((70, y), line, font=font('playfair', 84, 900), fill=INK); y += 92
    d.line((70, y + 26, 330, y + 26), fill=INK, width=2)
    d.multiline_text((70, y + 50), sub, font=font('garamond-italic', 30, 400), fill=INK, spacing=8)
    im.save(out, 'PNG', optimize=True)
os.makedirs(f'{PUB}/og', exist_ok=True)
og(f'{PUB}/og/fair-copy.png', 'Sibelius orchestral templates', 'Start from\na fair copy.', 'Score and 24 parts, studio-ready,\nprint-ready in US and A3/A4.', 'the-ravel')
for slug, name, sub in [('the-ravel', 'The Ravel', 'The concert score.\nA Sibelius orchestral template.'), ('the-shostakovich', 'The\nShostakovich', 'The modern score.\nA Sibelius orchestral template.'), ('the-korngold', 'The Korngold', 'The studio score.\nA Sibelius orchestral template.')]:
    og(f'{PUB}/og/{slug}.png', 'Fair Copy template', name, sub, slug)
for size, name in [(180, 'apple-touch-icon.png'), (192, 'icon-192.png'), (512, 'icon-512.png')]:
    im = Image.new('RGB', (size * 4, size * 4), PAPER); d = ImageDraw.Draw(im); c = size * 2; r = size * 1.15
    d.polygon([(c, c - r), (c + r, c), (c, c + r), (c - r, c)], fill=INK)
    im.resize((size, size), Image.LANCZOS).save(f'{PUB}/{name}', 'PNG', optimize=True)
print('og ok')
