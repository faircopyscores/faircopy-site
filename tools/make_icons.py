"""Favicon and app icons: an engraved F in a framed paper square, like a Fair Copy title page.
Needs: fonttools, brotli, cairosvg, pillow."""
import os, io
import cairosvg
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
INK, PAPER = '#1B1A17', '#F4EEE2'
f = TTFont(os.path.join(PUB, 'fonts', 'playfair.woff2'))
if 'fvar' in f: f = instancer.instantiateVariableFont(f, {'wght': 900})
gs = f.getGlyphSet(); g = gs[f.getBestCmap()[ord('F')]]
pen = SVGPathPen(gs); g.draw(pen); bp = BoundsPen(gs); g.draw(bp); x0, y0, x1, y1 = bp.bounds

def F(cx, base, h):
    s = h / (y1 - y0); tx = cx - (x1 - x0) * s / 2 - x0 * s
    return f'<path d="{pen.getCommands()}" fill="{INK}" transform="translate({tx:.2f},{base:.2f}) scale({s:.4f},{-s:.4f})"/>'

def svg(rounded=True):
    rx, rx2 = (12, 9) if rounded else (0, 3)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="{rx}" fill="{PAPER}"/>'
            f'<rect x="5" y="5" width="54" height="54" rx="{rx2}" fill="none" stroke="{INK}" stroke-width="3.5"/>{F(32, 48.5, 34)}</svg>')

def png(s, size):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=size, output_height=size))).convert('RGBA')

open(os.path.join(PUB, 'favicon.svg'), 'w').write(svg())
png(svg(), 48).save(os.path.join(PUB, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
for size, name in [(180, 'apple-touch-icon.png'), (192, 'icon-192.png'), (512, 'icon-512.png')]:
    png(svg(rounded=False), size).convert('RGB').save(os.path.join(PUB, name), optimize=True)
print('icons ok')
