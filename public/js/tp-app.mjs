// Title page generator: everything runs in the browser. The score never leaves the device.
import { extract } from './tp-extract.mjs';
import { makePdf, STYLES } from './tp-pdf.mjs';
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
let bytes = null, run = 0;
async function generate() {
  const mine = ++run; const { style, paper, data } = read();
  try {
    const [{ PDFLib, fontkit }, fonts] = await Promise.all([loadLibs(), fontsFor(style)]);
    const out = await makePdf({ PDFLib, fontkit, fonts, style, paper, data });
    if (mine !== run) return; bytes = out; $('tp-download').disabled = false;
    const lib = await loadPdfjs(); const doc = await lib.getDocument({ data: out.slice() }).promise;
    for (let i = 1; i <= 2; i++) {
      const page = await doc.getPage(i); const c = $('tp-c' + i); const box = c.parentElement.clientWidth || 400;
      const vp1 = page.getViewport({ scale: 1 }); const scale = Math.min(2.5, (box * (window.devicePixelRatio || 1)) / vp1.width); const vp = page.getViewport({ scale });
      if (mine !== run) return; c.width = vp.width; c.height = vp.height; await page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise;
    }
    status('Preview updated. ' + STYLES[style].name + ' style.');
  } catch (e) { console.error(e); status('Something went wrong making the PDF. Please try again.', true); }
}
let timer; const later = () => { clearTimeout(timer); timer = setTimeout(generate, 350); };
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
    generate();
  } catch (e) { console.error(e); status('We could not read that PDF. Fill in the fields by hand.', true); }
}
const drop = $('tp-drop'), file = $('tp-file');
file.addEventListener('change', () => readScore(file.files[0]));
['dragenter', 'dragover'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add('over'); }));
['dragleave', 'drop'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove('over'); }));
drop.addEventListener('drop', e => readScore(e.dataTransfer.files[0]));
document.querySelectorAll('#tp-form input, #tp-form textarea, #tp-form select').forEach(el => { if (el !== file) el.addEventListener(el.type === 'radio' || el.tagName === 'SELECT' ? 'change' : 'input', later); });
$('tp-download').addEventListener('click', () => {
  if (!bytes) return; const a = document.createElement('a'); const name = ($('tp-title').value.replace(/\s+/g, ' ').trim() || 'Score').replace(/[^\w !&'()-]/g, '');
  a.href = URL.createObjectURL(new Blob([bytes], { type: 'application/pdf' })); a.download = `${name} - Front Matter.pdf`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});
generate();
