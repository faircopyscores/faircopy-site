# Builds public/free/fair-copy-orchestral-parts-checklist.pdf (US Letter, 2 pages).
import os
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import Color

ROOT = os.path.join(os.path.dirname(__file__), '..', 'public')
F = os.path.join(ROOT, 'fonts', 'pdf')
pdfmetrics.registerFont(TTFont('Blk', os.path.join(F, 'ravel-display.ttf')))
pdfmetrics.registerFont(TTFont('Reg', os.path.join(F, 'ravel-text.ttf')))
pdfmetrics.registerFont(TTFont('It', os.path.join(F, 'ravel-italic.ttf')))
INK = Color(0.11, 0.09, 0.07); SOFT = Color(0.42, 0.37, 0.30); RULE = Color(0.75, 0.69, 0.58)
W, H = 612, 792; M = 60

SECTIONS = [
    ('Before you start', [
        'Page size set before entering music: 9 × 12 in (US) or A4 (UK/EU)',
        'Staff size around 7 mm, larger than the score',
        'Same fonts, articulations and text styles as the score',
    ]),
    ('First page', [
        'Part name in the top left, large enough to read from a step away',
        'Title, composer, lyricist and arranger credits',
        'Tempo mark and metronome mark at the first bar',
        'Version or date in the footer',
    ]),
    ('Every page', [
        'Running header with part name and title',
        'Page number, including on single-page parts',
        'Even number of systems per page, with room for markings',
    ]),
    ('Page turns', [
        'Every turn falls on rests at the bottom of a right-hand page',
        'No turns in the middle of a solo or an exposed passage',
        '"V.S." where the turn has to be quick',
    ]),
    ('Rests, cues and counting', [
        'Multirests break at rehearsal marks, double bars and key, time or tempo changes',
        'Cues before entries after long rests, labelled with the instrument',
        'Rehearsal marks match the score exactly',
        'Bar numbers at least at the start of every system (every bar for sessions)',
    ]),
    ('Instructions', [
        'Instrument changes given with enough bars to change, and repeated at the entry',
        'Mutes on and off, divisi and solo marked clearly',
        'Tempo changes above the staff, early enough to act on',
    ]),
    ('Tacets and doubles', [
        'TACET pages for movements or cues where the instrument does not play',
        'Doubling instruments named on the first page (e.g. Flute 3 doubling Piccolo)',
    ]),
    ('Proof and print', [
        'Every entry, rest count, key change and dynamic checked against the score',
        'Test page printed at full size and read on a music stand',
        'PDF named clearly: "Title - Part Name.pdf"',
        'Score and parts sent at the right paper size for the orchestra',
    ]),
]

def rule(c, y, x0=M, x1=W - M, lw=0.6):
    c.setStrokeColor(RULE); c.setLineWidth(lw); c.line(x0, y, x1, y)

def header(c, page):
    c.setFillColor(INK); c.setFont('Blk', 13); c.drawString(M, H - 46, 'Fair Copy')
    c.setFont('Reg', 8.5); c.setFillColor(SOFT)
    c.drawRightString(W - M, H - 46, f'THE ORCHESTRAL PARTS CHECKLIST  ·  {page} / 2')
    rule(c, H - 56)

def footer(c):
    rule(c, 58)
    c.setFillColor(SOFT); c.setFont('It', 9.5)
    c.drawCentredString(W / 2, 42, 'Sibelius orchestral templates with every one of these already done  ·  faircopyscores.com')

def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def build(out):
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle('The Orchestral Parts Checklist'); c.setAuthor('Fair Copy'); c.setCreator('Fair Copy'); c.setProducer('Fair Copy')
    page = 1; header(c, page)
    c.setFillColor(INK); c.setFont('Blk', 34); c.drawString(M, H - 112, 'The Orchestral')
    c.drawString(M, H - 150, 'Parts Checklist')
    c.setFont('It', 13); c.setFillColor(SOFT)
    for i, l in enumerate(wrap('Go through this before every part goes to a player. Each item is something a section has had to stop and ask about.', 'It', 13, W - 2 * M)):
        c.drawString(M, H - 180 - i * 18, l)
    y = H - 232
    for title, items in SECTIONS:
        need = 34 + sum(len(wrap(t, 'Reg', 11.5, W - 2 * M - 26)) * 16 + 6 for t in items)
        if y - need < 80:
            footer(c); c.showPage(); page += 1; header(c, page); y = H - 96
        c.setFillColor(INK); c.setFont('Blk', 15); c.drawString(M, y, title); y -= 8
        rule(c, y, lw=0.5); y -= 20
        for t in items:
            c.setStrokeColor(INK); c.setLineWidth(0.8); c.rect(M + 1, y - 2, 10, 10)
            c.setFillColor(INK); c.setFont('Reg', 11.5)
            for i, l in enumerate(wrap(t, 'Reg', 11.5, W - 2 * M - 26)):
                c.drawString(M + 24, y, l); y -= 16
            y -= 6
        y -= 12
    footer(c); c.save()

if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, '..', 'lead'), exist_ok=True)
    build(os.path.join(ROOT, '..', 'lead', 'Fair Copy - Orchestral Parts Checklist.pdf'))
