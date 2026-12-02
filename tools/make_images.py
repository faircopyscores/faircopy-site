#!/usr/bin/env python3
"""Renders site images from the template PDFs. Usage: make_images.py <folder with the template PDFs>
Outputs WebP at several widths into public/img/, and watermarked raster sample PDFs into public/samples/."""
import sys, os, io
import pymupdf
from PIL import Image
SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
MAP = {
 'the-ravel': 'Hark Style Template/Hark Style Template v1 KG1',
 'the-korngold': 'O Holy Night Style Template/O Holy Night Style Template v1 KG1',
 'the-shostakovich': 'Geometric Template/Geometric v2 KG1 - 2-line title + subtitle',
}
os.makedirs(OUT + '/img', exist_ok=True); os.makedirs(OUT + '/samples', exist_ok=True)
def pil(page, dpi, clip=None):
    pm = page.get_pixmap(dpi=dpi, clip=clip, colorspace=pymupdf.csGRAY)
    return Image.frombytes('L', (pm.width, pm.height), pm.samples)
def save(im, name, widths):
    for w in widths:
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(f'{OUT}/img/{name}-{w}.webp', 'WEBP', quality=82, method=6)
for slug, base in MAP.items():
    score = pymupdf.open(f'{SRC}/{base} - Score.pdf'); parts = pymupdf.open(f'{SRC}/{base} - Parts.pdf')
    stem = f'{slug}-sibelius-orchestral-template'
    save(pil(score[0], 220), f'{stem}-score', [480, 800, 1320, 2200])
    save(pil(score[1], 220), f'{stem}-score-page-2', [480, 800, 1320, 2200])
    save(pil(parts[0], 220), f'{stem}-flute-part', [480, 800, 1320])
    save(pil(score[0], 300, clip=pymupdf.Rect(0, 0, 792, 330)), f'{stem}-title-block', [640, 1100, 1800])
    # sample PDF: rasterised (no embedded fonts or metadata), watermarked
    pages = [pil(score[0], 110), pil(score[1], 110)] + [pil(parts[i], 110) for i in (0, 8, 20)]
    doc = pymupdf.open()
    for im in pages:
        buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
        w, h = im.width * 72 / 110, im.height * 72 / 110
        pg = doc.new_page(width=w, height=h); pg.insert_image(pg.rect, stream=buf.getvalue())
        tw = pymupdf.TextWriter(pg.rect, opacity=0.13)
        tw.append((w * 0.12, h * 0.55), 'SAMPLE  ·  faircopyscores.com', fontsize=w / 16)
        tw.write_text(pg, morph=(pymupdf.Point(w / 2, h / 2), pymupdf.Matrix(-30)))
    doc.set_metadata({'title': f'Fair Copy sample', 'author': 'Fair Copy', 'producer': '', 'creator': ''})
    doc.save(f'{OUT}/samples/fair-copy-{slug}-sample.pdf', garbage=4, deflate=True)
    print(slug, 'ok')
