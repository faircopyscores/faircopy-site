// Reads the first page of a score PDF (pdf.js text items) and guesses title, credits and instruments.
const INSTR = /\b(flutes?|piccolos?|oboes?|english horn|cor anglais|clarinets?|bassoons?|contrabassoon|saxophones?|sax|horns?|trumpets?|cornets?|flugelhorn|trombones?|euphonium|tubas?|timpani|percussion|drums?|drum ?set|cymbals?|glockenspiel|xylophone|vibraphone|marimba|chimes|harps?|piano|celesta|celeste|organ|pedals?|keyboards?|synth\w*|guitars?|banjo|mandolin|accordion|choir|chorus|soprano|alto|tenor|baritone|vocals?|voices?|violins?|violas?|cellos?|violoncellos?|violoncelli|basses|bass|contrabass(es)?|strings)\b/i;
const clean = s => s.replace(/[\u0000-\u001f-]/g, '').replace(/\s+/g, ' ').trim();
export function fixName(s) {
  s = clean(s).replace(/^[^A-Za-z0-9]+/, '');
  s = s.replace(/\b(in [ABE])\s*(b|♭|[^\sA-Za-z0-9.,)])?\s*$/i, (m, a, f) => f ? a + '♭' : a);
  s = s.replace(/\b([ABE])bb?\b/g, '$1♭');
  s = s.replace(/(\d)\s*\.\s*(\d)/g, '$1.$2').replace(/^1\s+Violins?/i, '1st Violins').replace(/^2\s+Violins?/i, '2nd Violins');
  return s.replace(/\b1\s*st\b/i, '1st').replace(/\b2\s*nd\b/i, '2nd');
}
const detrack = s => { const t = s.trim().split(/\s+/); if (t.length < 3) return s; const avg = t.join('').length / t.length; return avg < 1.6 ? t.join('') : s; };
export function linesOf(items, pageW, pageH) {
  const toks = [];
  for (const it of items) {
    if (!it.str) continue;
    const sp = !it.str.trim();
    toks.push({ x: it.transform[4], y: pageH - it.transform[5], size: Math.abs(it.transform[3]) || it.height || 0, str: sp ? ' ' : detrack(it.str), w: sp ? 0 : (it.width || 0), font: it.fontName, sp });
  }
  toks.sort((a, b) => a.y - b.y || a.x - b.x);
  const bands = [];
  for (const t of toks) {
    const band = bands.length && Math.abs(bands[bands.length - 1].y - t.y) < Math.max(2, Math.min(t.size, bands[bands.length - 1].size) * 0.3) ? bands[bands.length - 1] : null;
    if (band) band.toks.push(t); else bands.push({ y: t.y, size: t.size, toks: [t] });
  }
  const rows = [];
  const finish = r => {
    const tk = r.toks; const short = tk.filter(t => t.str.length <= 2).length;
    const tracked = tk.length >= 4 && short / tk.length >= 0.6;
    const gaps = tk.slice(1).map(t => t.gap).sort((a, b) => a - b); const med = gaps[Math.floor(gaps.length / 2)] || 0;
    let text = '';
    tk.forEach((t, i) => {
      if (i) { const space = tracked ? t.gap > med * 1.6 + 0.6 : (t.spBefore || (t.fontChange && t.gap > r.size * 0.25)); if (space) text += ' '; }
      text += tracked ? t.str.replace(/ /g, '') : t.str;
    });
    r.text = clean(text); r.cx = (r.x0 + r.x1) / 2; delete r.toks;
  };
  for (const band of bands) {
    band.toks.sort((a, b) => a.x - b.x);
    let cur = null, last = null, sp = false;
    for (const t of band.toks) {
      if (t.sp) { sp = true; continue; }
      const gap = last ? t.x - (last.x + last.w) : 0;
      const fontChange = !!last && t.font !== last.font;
      if (!cur || gap > Math.max(t.size * 3, 36) || (fontChange && gap > Math.min(t.size, last.size) * 0.4)) {
        cur = { y: t.y, x0: t.x, x1: t.x + t.w, size: t.size, toks: [] }; rows.push(cur);
      }
      cur.toks.push({ str: t.str, gap, spBefore: sp, fontChange }); sp = false;
      cur.x1 = Math.max(cur.x1, t.x + t.w); cur.size = Math.max(cur.size, t.size); last = t;
    }
  }
  rows.forEach(finish);
  return rows.filter(r => r.text).sort((a, b) => a.y - b.y || a.x0 - b.x0);
}
export function respace(s) {
  let c = s.replace(/\s+/g, '');
  c = c.replace(/in([A-G])(♭|b)?$/, ' in $1$2');
  return c.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/([A-Za-z])(\d)/g, '$1 $2');
}
const lettery = s => { const l = (s.match(/[A-Za-z]/g) || []).length; return l >= 2 && l / s.replace(/\s/g, '').length > 0.6; };
export function extract(items, pageW, pageH) {
  const rows = linesOf(items, pageW, pageH);
  const out = { title: '', subtitle: '', composer: '', lyricist: '', arranger: '', org: '', programme: '', instruments: [] };
  // instruments: left-margin lines that name an instrument
  const left = rows.filter(r => r.x1 < pageW * 0.24 && r.y > pageH * 0.08 && r.text.length < 40).map(r => {
    const stray = /(^| )[A-Za-z]( |$)/.test(r.text.replace(/ in [A-G](♭|b)?\s*\S?$/, ''));
    const rs = respace(r.text);
    return (stray || !INSTR.test(r.text)) && INSTR.test(rs) ? Object.assign({}, r, { text: rs }) : r;
  }).filter(r => INSTR.test(r.text));
  const seen = new Set(); let lastY = null; const gaps = [];
  for (const r of left) { if (lastY !== null) gaps.push(r.y - lastY); lastY = r.y; }
  const med = gaps.slice().sort((a, b) => a - b)[Math.floor(gaps.length / 2)] || 0; lastY = null;
  for (const r of left) {
    const n = fixName(r.text); const key = n.toLowerCase();
    if (seen.has(key)) continue; seen.add(key);
    if (lastY !== null && med && r.y - lastY > med * 1.45 && out.instruments.length && out.instruments[out.instruments.length - 1] !== '') out.instruments.push('');
    out.instruments.push(n); lastY = r.y;
  }
  const firstStaffY = left.length ? left[0].y : pageH * 0.3;
  // header zone = above the first staff
  const headRows = rows.filter(r => r.y < firstStaffY - 2 && lettery(r.text) && !/^tempo\b/i.test(r.text) && !/[=]/.test(r.text));
  const centred = headRows.filter(r => Math.abs(r.cx - pageW / 2) < pageW * 0.12 && r.y > pageH * 0.03);
  if (centred.length) {
    const big = Math.max(...centred.map(r => r.size));
    const titleRows = centred.filter(r => r.size > big * 0.9);
    out.title = titleRows.map(r => r.text).join('\n');
    const t0 = titleRows[0].y, t1 = titleRows[titleRows.length - 1].y;
    const above = centred.filter(r => r.y < t0 && r.size < big * 0.9).pop();
    if (above) { const p = above.text.split(/\s*[|·•—–]\s*/); out.org = p[0] || ''; out.programme = p.slice(1).join(' · '); }
    const below = centred.find(r => r.y > t1 && r.size < big * 0.9);
    if (below) out.subtitle = below.text;
  }
  const right = headRows.filter(r => r.x0 > pageW * 0.55 && r.y > pageH * 0.045 && !out.title.includes(r.text));
  const LABEL = /^(lyr\w*|words|text|arr\w*|orch\w*|music|comp\w*)(\s+by)?\s*[:.]?$/i;
  const kind = l => /^(lyr|words|text)/i.test(l) ? 'lyricist' : /^(arr|orch)/i.test(l) ? 'arranger' : 'composer';
  let pending = null;
  for (const r of right) {
    const t = r.text; let m;
    if (pending && Math.abs(pending.y - r.y) < 4) { out[pending.k] = t; pending = null; continue; }
    if (LABEL.test(t) && /[:.]$|by$/i.test(t)) { pending = { k: kind(t), y: r.y }; continue; }
    if ((m = t.match(/^(lyr\w*|words|text|arr\w*|orch\w*|music|comp\w*)(?:\s+by\s+|\s*[:.]\s*)(.+)$/i))) out[kind(m[1])] = m[2].replace(/^(&|and)\s*\w+\.?\s*/i, '');
    else if (!out.composer) out.composer = t;
  }
  return out;
}
