// Front matter layout (title page + instrumentation), drawn to a PDF with pdf-lib or to canvases for the preview.
// Layout is designed on a 792 x 1224 pt page (11 x 17 in), measured from the top, and scaled to the chosen paper.
export const PAPERS = {
  tabloid: { label: 'US score · 11 × 17 in', w: 792, h: 1224 },
  a3: { label: 'UK/EU score · A3', w: 841.89, h: 1190.55 },
  part: { label: 'US part · 9 × 12 in', w: 648, h: 864 },
  a4: { label: 'UK/EU part · A4', w: 595.28, h: 841.89 },
};

export const STYLES = {
  ravel: {
    nm: 'The Ravel', border: 'double', rule: 'lozenge',
    label: { f: 'text', size: 19, tr: 7 },
    title: { f: 'display', size: 66, tr: 5.5, lead: 80, cap: 0.708 },
    artist: { f: 'italic', size: 32 },
    role: { f: 'italic', size: 16, tr: 0 }, name: { f: 'text', size: 22, tr: 0 },
    org: { f: 'text', size: 12.5, tr: 4.6 }, prog: { f: 'text', size: 9.5, tr: 3.5 }, date: { f: 'text', size: 8.5, tr: 3.1 },
    ih: { f: 'display', size: 26, tr: 5.5, underline: true }, il: { f: 'text', size: 11.5, tr: 0.9 },
  },
  shostakovich: {
    nm: 'The Shostakovich', border: 'none', rule: 'thin',
    label: { f: 'text', size: 12, tr: 7 },
    title: { f: 'display', size: 52, tr: 13, lead: 72, cap: 0.7 },
    artist: { f: 'italic', size: 27 },
    role: { f: 'text', size: 9.5, tr: 4.2, upper: true }, name: { f: 'display', size: 15, tr: 4, upper: true },
    org: { f: 'display', size: 12, tr: 6 }, prog: { f: 'text', size: 9.5, tr: 5 }, date: { f: 'text', size: 8.5, tr: 4.4 },
    ih: { f: 'display', size: 19, tr: 10 }, il: { f: 'text', size: 10.5, tr: 2.6 },
  },
  korngold: {
    nm: 'The Korngold', border: 'bars', rule: 'plain',
    label: { f: 'display', size: 17, tr: 2.2 },
    title: { f: 'display', size: 62, tr: 1, lead: 74, cap: 0.66 },
    artist: { f: 'italic', size: 29 },
    role: { f: 'italic', size: 15.5, tr: 0 }, name: { f: 'display', size: 21, tr: 0 },
    org: { f: 'display', size: 12.5, tr: 2.6 }, prog: { f: 'text', size: 10.5, tr: 2 }, date: { f: 'text', size: 9.5, tr: 1.8 },
    ih: { f: 'display', size: 25, tr: 2, underline: true }, il: { f: 'text', size: 12, tr: 0.5 },
  },
};

// Layout shared by the PDF and the live preview. R is a renderer working in page points, measured from the top.
export function layout(R, style = 'ravel', paper = 'tabloid', data) {
  const st = STYLES[style], pp = PAPERS[paper];
  const W = pp.w, H = pp.h, S = Math.min(W / 792, H / 1224), ox = (W - 792 * S) / 2, oy = (H - 1224 * S) / 2, CX = 396;
  const X = x => ox + x * S, Y = t => oy + t * S;
  const tidy = (f, s) => [...String(s || '')].filter(ch => ch === '♭' || R.has(f, ch)).join('');
  const FLAT = 0.42;
  const segW = (f, seg, size) => R.width(f, seg, size);
  const width = (f, s, size, tr) => s.split('♭').reduce((a, seg, i) => a + (i ? size * FLAT + tr : 0) + segW(f, seg, size) + tr * [...seg].length, 0) - tr;
  function text(str, sp, t, o = {}) {
    let s = tidy(sp.f, sp.upper || o.upper ? String(str).toUpperCase() : str); if (!s) return 0;
    let size = o.size || sp.size, tr = sp.tr || 0;
    if (o.maxW) { const w0 = width(sp.f, s, size, tr); if (w0 > o.maxW) { const k = o.maxW / w0; size *= k; tr *= k; } }
    const w = width(sp.f, s, size, tr); let x = (o.cx ?? CX) - w / 2; if (o.left !== undefined) x = o.left;
    s.split('♭').forEach((seg, i) => {
      if (i) { // draw a flat sign
        R.flat(X(x), Y(t), size / 100 * S, Math.max(0.5, size * 0.07) * S);
        x += size * FLAT + tr;
      }
      if (seg) {
        R.text(sp.f, seg, X(x), Y(t), size * S, tr * S);
        x += segW(sp.f, seg, size) + tr * [...seg].length;
      }
    });
    return w;
  }
  const line = (x0, x1, t, th) => R.line(X(x0), X(x1), Y(t), th * S);
  const loz = (x, t, r, white) => R.loz(X(x), Y(t), r * S, white);
  function rule(t, half = 150) {
    if (st.rule === 'lozenge') { line(CX - half, CX - 24, t, 0.7); line(CX + 24, CX + half, t, 0.7); loz(CX, t, 3.5); }
    else if (st.rule === 'thin') line(CX - half * 0.55, CX + half * 0.55, t, 0.5);
    else line(CX - half, CX + half, t, 1);
  }
  function frame() {
    if (st.border === 'double') {
      R.rect(X(54), Y(54), 684 * S, 1116 * S, 7 * S);
      R.rect(X(68), Y(68), 656 * S, 1088 * S, 0.7 * S);
      for (const [x, t] of [[68, 68], [724, 68], [68, 1156], [724, 1156]]) { loz(x, t, 6, true); loz(x, t, 4); }
    } else if (st.border === 'bars') { line(72, 720, 96, 2.5); line(72, 720, 1128, 2.5); }
  }
  const lines = s => String(s || '').split(/\n/).map(x => x.trim()).filter(Boolean);

  // ---------------- page 1: title
  R.page(W, H); frame();
  text(data.label || 'Full Score', st.label, 195, { upper: true, maxW: 560 });
  rule(308);
  const tl = lines(data.title).slice(0, 3); const T = st.title;
  let ts = T.size; for (const l of tl) { const w = width(T.f, tidy(T.f, l.toUpperCase()), T.size, T.tr); if (w > 590) ts = Math.min(ts, T.size * 590 / w); }
  const k = ts / T.size, lead = T.lead * k, capH = ts * T.cap, blockH = lead * (tl.length - 1) + capH;
  tl.forEach((l, i) => text(l, { f: T.f, size: ts, tr: T.tr * k }, 417 - blockH / 2 + capH + lead * i, { upper: true }));
  rule(526, st.rule === 'thin' ? 55 : 150);
  if (data.subtitle) text(data.subtitle, st.artist, 590, { maxW: 600 });
  const cr = (data.credits || []).filter(c => c && c.name).slice(0, 4);
  const step = cr.length > 3 ? 82 : 98; let cy = cr.length <= 2 ? 769 : cr.length === 3 ? 715 : 672;
  if (cr.length === 1) cy = 818;
  for (const c of cr) { if (c.role) text(c.role, st.role, cy, { maxW: 560 }); text(c.name, st.name, cy + 30, { maxW: 580 }); cy += step; }
  if (st.rule === 'lozenge') { line(CX - 230, CX - 24, 990, 0.7); line(CX + 24, CX + 230, 990, 0.7); loz(CX, 990, 5); }
  else if (st.rule === 'thin') line(CX - 30, CX + 30, 990, 0.5); else line(CX - 230, CX + 230, 990, 1);
  let fy = 1063;
  if (data.org) { text(data.org, st.org, fy, { upper: true, maxW: 600 }); fy += 20; }
  if (data.programme) text(data.programme, st.prog, fy, { upper: true, maxW: 600 });
  if (data.date) text(data.date, st.date, st.border === 'bars' ? 1112 : 1133, { upper: true, maxW: 500 });

  // ---------------- page 2: instrumentation
  R.page(W, H); frame();
  const rows = []; for (const r of (data.instruments || [])) { const v = String(r).trim(); if (v || (rows.length && rows[rows.length - 1] !== '')) rows.push(v); }
  while (rows.length && rows[rows.length - 1] === '') rows.pop();
  const n = rows.filter(Boolean).length; const two = n > 22;
  let cols = [rows];
  if (two) { // split at the group gap nearest the middle
    let best = Math.ceil(rows.length / 2), bestD = 1e9; rows.forEach((r, i) => { if (r === '' && Math.abs(i - rows.length / 2) < bestD) { bestD = Math.abs(i - rows.length / 2); best = i; } });
    cols = [rows.slice(0, best), rows.slice(rows[best] === '' ? best + 1 : best)];
  }
  let stepR = 23, gap = 13; const colH = c => c.reduce((a, r) => a + (r ? stepR : gap), 0);
  let maxH = Math.max(...cols.map(colH)); if (maxH > 760) { const q = 760 / maxH; stepR *= q; gap *= q; maxH = 760; }
  const total = 86 + maxH + 39 - stepR, top = Math.max(150, 612 - total / 2 + 10);
  const hw = text('Instrumentation', st.ih, top, { upper: true });
  if (st.ih.underline) line(CX - hw / 2, CX + hw / 2, top + 9, 1);
  rule(top + 36, st.rule === 'thin' ? 55 : 150);
  const xs = two ? [CX - 150, CX + 150] : [CX]; let endY = top;
  cols.forEach((c, ci) => { let y = top + 86; for (const r of c) { if (r) { text(r, { ...st.il, size: st.il.size * (stepR / 23 > 0.8 ? 1 : stepR / 23 / 0.8) }, y, { upper: true, cx: xs[ci], maxW: two ? 270 : 560 }); y += stepR; } else y += gap; } endY = Math.max(endY, y); });
  rule(endY - stepR + 39, 222);
}

export async function makePdf({ PDFLib, fontkit, fonts, style = 'ravel', paper = 'tabloid', data }) {
  const { PDFDocument, rgb, setCharacterSpacing } = PDFLib;
  const doc = await PDFDocument.create(); doc.registerFontkit(fontkit);
  doc.setTitle((data.title || 'Score').replace(/\n/g, ' ') + ' — front matter'); doc.setProducer('Fair Copy · faircopyscores.com'); doc.setCreator('Fair Copy');
  const F = {}; for (const k of ['display', 'text', 'italic']) F[k] = await doc.embedFont(fonts[k], { subset: true });
  const sets = {}; const ink = rgb(0.105, 0.1, 0.09), white = rgb(1, 1, 1);
  let page, H;
  const R = {
    page(w, h) { page = doc.addPage([w, h]); H = h; },
    has: (f, ch) => (sets[f] || (sets[f] = new Set(F[f].getCharacterSet()))).has(ch.codePointAt(0)),
    width: (f, s, size) => F[f].widthOfTextAtSize(s, size),
    text(f, s, x, t, size, tr) { page.pushOperators(setCharacterSpacing(tr)); page.drawText(s, { x, y: H - t, size, font: F[f], color: ink }); page.pushOperators(setCharacterSpacing(0)); },
    flat(x, t, u, lw) { page.drawSvgPath('M 6 -78 L 6 0 C 22 -8 36 -20 36 -32 C 36 -46 18 -46 6 -30', { x, y: H - t, scale: u, borderColor: ink, borderWidth: lw }); },
    line(x0, x1, t, th) { page.drawLine({ start: { x: x0, y: H - t }, end: { x: x1, y: H - t }, thickness: th, color: ink }); },
    loz(x, t, r, w) { page.drawSvgPath(`M 0 ${-r} L ${r} 0 L 0 ${r} L ${-r} 0 Z`, { x, y: H - t, color: w ? white : ink }); },
    rect(x, t, w, h, lw) { page.drawRectangle({ x, y: H - t - h, width: w, height: h, borderColor: ink, borderWidth: lw }); },
  };
  layout(R, style, paper, data);
  return await doc.save();
}
