// Title page generator: everything runs in the browser. The score never leaves the device.
import { extract } from './tp-extract.mjs?v=1047c9fa';
import { makePdf, layout, STYLES } from './tp-pdf.mjs?v=1047c9fa';
const $ = id => document.getElementById(id);
const status = (m, bad) => { const s = $('tp-status'); s.textContent = m; s.style.color = bad ? '#8a1f11' : ''; };
const script = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
let libs, pdfjs; const fontCache = {};
async function loadLibs() {
  if (!libs) libs = Promise.all([script('/vendor/pdf-lib.min.js'), script('/vendor/fontkit.umd.min.js')]).then(() => ({ PDFLib: window.PDFLib, fontkit: window.fontkit }));
  return libs;
}
async function loadPdfjs() {
  if (!pdfjs) pdfjs = import('/vendor/pdf.min.mjs').then(m => { m.GlobalWorkerOptions.workerSrc = '/vendor/pdf.worker.min.mjs'; return m; });
  return pdfjs;
}
async function fontsFor(style) {
  if (!fontCache[style]) fontCache[style] = Promise.all(['display', 'text', 'italic'].map(k => fetch(`/fonts/pdf/${style}-${k}.ttf`).then(r => r.arrayBuffer()))).then(([display, text, italic]) => ({ display, text, italic }));
  return fontCache[style];
}
const val = id => $(id).value.trim();
function read() {
  return {
    style: document.querySelector('input[name=tp-style]:checked').value, paper: $('tp-paper').value,
    data: {
      label: $('tp-label').value, title: $('tp-title').value, subtitle: val('tp-subtitle'),
      credits: [1, 2, 3].map(i => ({ role: val('tp-role' + i), name: val('tp-name' + i) })),
      org: val('tp-org'), programme: val('tp-prog'), date: val('tp-date'),
      instruments: $('tp-instr').value.split('\n'),
    },
  };
}
// Live preview: the same layout drawn straight onto two canvases with web fonts. No PDF is made until Download.
const faces = {};
function webFonts(style) {
  if (!faces[style]) faces[style] = Promise.all(['display', 'text', 'italic'].map(k => {
    const ff = new FontFace(`fc-${style}-${k}`, `url(/fonts/pdf/${style}-${k}.woff2) format("woff2")`);
    return ff.load().then(f => document.fonts.add(f));
  }));
  return faces[style];
}
const ctxW = document.createElement('canvas').getContext('2d'); const widths = {};
function charW(fam, ch) { const m = widths[fam] || (widths[fam] = {}); if (m[ch] === undefined) { ctxW.font = `100px "${fam}"`; m[ch] = ctxW.measureText(ch).width / 100; } return m[ch]; }
function draw() {
  const { style, paper, data } = read(); const cv = [$('tp-c1'), $('tp-c2')]; let ci = -1, c, k;
  const fam = f => `fc-${style}-${f}`; const ink = '#1b1a17';
  const R = {
    page(w, h) {
      const el = cv[++ci]; const box = el.parentElement.clientWidth || 400; k = Math.min(3, box * (window.devicePixelRatio || 1) / w);
      el.width = Math.round(w * k); el.height = Math.round(h * k); c = el.getContext('2d');
      c.setTransform(k, 0, 0, k, 0, 0); c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = ink; c.strokeStyle = ink; c.lineCap = 'butt';
    },
    has: () => true,
    width: (f, s, size) => { let w = 0; for (const ch of s) w += charW(fam(f), ch); return w * size; },
    text(f, s, x, t, size, tr) { c.font = `${size}px "${fam(f)}"`; for (const ch of s) { c.fillText(ch, x, t); x += charW(fam(f), ch) * size + tr; } },
    flat(x, t, u, lw) { c.save(); c.translate(x, t); c.scale(u, u); c.lineWidth = lw / u; c.beginPath(); c.moveTo(6, -78); c.lineTo(6, 0); c.bezierCurveTo(22, -8, 36, -20, 36, -32); c.bezierCurveTo(36, -46, 18, -46, 6, -30); c.stroke(); c.restore(); },
    line(x0, x1, t, th) { c.lineWidth = th; c.beginPath(); c.moveTo(x0, t); c.lineTo(x1, t); c.stroke(); },
    loz(x, t, r, w) { c.fillStyle = w ? '#fff' : ink; c.beginPath(); c.moveTo(x, t - r); c.lineTo(x + r, t); c.lineTo(x, t + r); c.lineTo(x - r, t); c.closePath(); c.fill(); c.fillStyle = ink; },
    rect(x, t, w, h, lw) { c.lineWidth = lw; c.strokeRect(x, t, w, h); },
  };
  layout(R, style, paper, data);
}
let frame = 0, ready = 0;
function preview() {
  const want = read().style;
  webFonts(want).then(() => { if (frame) return; frame = requestAnimationFrame(() => { frame = 0; draw(); if (!ready++) status(''); }); })
    .catch(() => status('Could not load the fonts. Please reload the page.', true));
}
const later = preview;
// The PDF libraries (1.3 MB) load only when someone is about to download, and are warmed as soon as they interact.
let warmed = false; const warm = () => { if (warmed) return; warmed = true; const go = () => { loadLibs(); fontsFor(read().style); }; (window.requestIdleCallback || setTimeout)(go, { timeout: 1500 }); };
async function readScore(file) {
  if (!file) return;
  if (file.type && file.type !== 'application/pdf') return status('That file is not a PDF.', true);
  status('Reading your score…');
  try {
    const lib = await loadPdfjs(); const doc = await lib.getDocument({ data: new Uint8Array(await file.arrayBuffer()) }).promise;
    let best = null;
    for (let i = 1; i <= Math.min(4, doc.numPages); i++) {
      const page = await doc.getPage(i); const vp = page.getViewport({ scale: 1 }); const tc = await page.getTextContent();
      const r = extract(tc.items, vp.width, vp.height); const n = r.instruments.filter(Boolean).length;
      if (!best || n > best.n) best = { r, n }; if (n >= 4) break;
    }
    const r = best.r;
    if (!best.n && !r.title) return status('We could not find text in that PDF (it may be a scan). Fill in the fields by hand.', true);
    const set = (id, v) => { if (v) $(id).value = v; };
    set('tp-title', r.title); $('tp-subtitle').value = r.composer || r.subtitle || '';
    const cr = []; if (r.arranger) cr.push(['Arranged by', r.arranger]); if (r.lyricist) cr.push(['Lyrics by', r.lyricist]);
    [1, 2, 3].forEach(i => { $('tp-role' + i).value = cr[i - 1] ? cr[i - 1][0] : ''; $('tp-name' + i).value = cr[i - 1] ? cr[i - 1][1] : ''; });
    $('tp-org').value = r.org || ''; $('tp-prog').value = r.programme || '';
    if (best.n) $('tp-instr').value = r.instruments.join('\n');
    status(`Found the title${best.n ? ' and ' + best.n + ' instruments' : ''}. Check the fields, then download.`);
    preview(); warm();
  } catch (e) { console.error(e); status('We could not read that PDF. Fill in the fields by hand.', true); }
}
const drop = $('tp-drop'), file = $('tp-file');
file.addEventListener('change', () => readScore(file.files[0]));
['dragenter', 'dragover'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add('over'); loadPdfjs(); }));
['pointerenter', 'focusin', 'touchstart'].forEach(ev => drop.addEventListener(ev, () => loadPdfjs(), { once: true, passive: true }));
['dragleave', 'drop'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove('over'); }));
drop.addEventListener('drop', e => readScore(e.dataTransfer.files[0]));
document.querySelectorAll('#tp-form input, #tp-form textarea, #tp-form select').forEach(el => { if (el !== file) el.addEventListener(el.type === 'radio' || el.tagName === 'SELECT' ? 'change' : 'input', () => { later(); warm(); }); });
document.querySelectorAll('input[name=tp-style]').forEach(el => el.parentElement.addEventListener('pointerenter', () => webFonts(el.value), { passive: true }));
const dl = $('tp-download'); ['pointerenter', 'focus', 'touchstart'].forEach(ev => dl.addEventListener(ev, warm, { passive: true }));
addEventListener('resize', () => preview(), { passive: true });
dl.disabled = false;
dl.addEventListener('click', async () => {
  const { style, paper, data } = read(); const label = dl.textContent; dl.disabled = true; dl.textContent = 'Making your PDF…';
  try {
    const [{ PDFLib, fontkit }, fonts] = await Promise.all([loadLibs(), fontsFor(style)]);
    const bytes = await makePdf({ PDFLib, fontkit, fonts, style, paper, data });
    const a = document.createElement('a'); const name = ($('tp-title').value.replace(/\s+/g, ' ').trim() || 'Score').replace(/[^\w !&'()-]/g, '');
    a.href = URL.createObjectURL(new Blob([bytes], { type: 'application/pdf' })); a.download = `${name} - Front Matter.pdf`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    status(STYLES[style].nm + ' style PDF downloaded.');
  } catch (e) { console.error(e); status('Something went wrong making the PDF. Please try again.', true); }
  dl.disabled = false; dl.textContent = label;
});
preview();
