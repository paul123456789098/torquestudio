// headings leave the page and stand in the picture: drawn once, then lit and hidden by whatever is in front of them
export class Type {
  constructor(g) { this.g = g; this.m = {}; }
  build(dpr) {
    for (const k in this.m) this.g.drop(this.m[k].tex); this.m = {}; const lim = Math.min(4096, this.g.max);
    for (const h of document.querySelectorAll('[data-gl]')) { const id = h.dataset.gl, L = [...h.querySelectorAll('.l')].map(l => { const mk = document.createElement('i'); mk.style.cssText = 'display:inline-block;width:0;height:0'; l.appendChild(mk); const by = mk.getBoundingClientRect().bottom; mk.remove(); return { l, by, r: l.getBoundingClientRect() }; }), hr = h.getBoundingClientRect(), fs = parseFloat(getComputedStyle(h).fontSize), pad = Math.ceil(fs * .28); let x0 = 1e9, x1 = -1e9; const runs = [];
      L.forEach(({ l, by }, i) => { const w = document.createTreeWalker(l, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { if (!n.textContent.trim()) continue; const r = document.createRange(); r.selectNodeContents(n); const q = r.getClientRects(); if (!q.length) continue; const cs = getComputedStyle(n.parentNode); runs.push({ t: n.textContent.replace(/\s+$/, ''), x: q[0].left, y: by, f: `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`, s: cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing, i }); x0 = Math.min(x0, q[0].left); x1 = Math.max(x1, q[q.length - 1].right); } });
      const y0 = L[0].by - fs * 1.05, y1 = L[L.length - 1].by + fs * .42, W = x1 - x0 + pad * 2, H = y1 - y0, k = Math.min(dpr, lim / W, lim / H), c = document.createElement('canvas'); c.width = Math.ceil(W * k); c.height = Math.ceil(H * k); const x = c.getContext('2d', { willReadFrequently: true }); x.scale(c.width / W, c.height / H); x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.textBaseline = 'alphabetic'; x.fontKerning = 'normal';
      for (const r of runs) { x.font = r.f; x.letterSpacing = r.s; if (id === 'mow') { const g = x.createLinearGradient(pad, 0, W - pad, 0), n = L.length; g.addColorStop(0, `rgb(255,${Math.round(r.i / n * 235)},0)`); g.addColorStop(1, `rgb(255,${Math.round((r.i + 1) / n * 235)},0)`); x.fillStyle = x.strokeStyle = g; x.lineJoin = 'round'; x.lineWidth = fs * .017; x.strokeText(r.t, r.x - x0 + pad, r.y - y0); } else x.fillStyle = '#fff'; x.fillText(r.t, r.x - x0 + pad, r.y - y0); }
      this.m[id] = { el: h, tex: this.g.tex(c, id === 'mow' ? { mip: 1 } : {}), w: W, h: H, dx: x0 - pad - hr.left, dy: y0 - hr.top }; }
  }
  // where the heading is now, in shares of the window
  rect(id, W, H) { const m = this.m[id]; if (!m) return { tex: this.g.black, rect: [0, 0, 1, 1] }; const r = m.el.getBoundingClientRect(); return { tex: m.tex, rect: [(r.left + m.dx) / W, (r.top + m.dy) / H, m.w / W, m.h / H] }; }
}
