// the lettering. condensed capitals, every line is drawn out to the place it has to fill, the way the name stands on the first screen. a line is pressed flat and pulled tall, it never fades and is never cut
const LS = -.026; let M = null; const seen = {};
const pen = () => { if (M) return M; const x = document.createElement('canvas').getContext('2d'); x.font = '700 1000px "Heros Cn"'; const m = x.measureText('H'); return M = { x, cap: m.actualBoundingBoxAscent / 1000, up: m.fontBoundingBoxAscent / 1000, down: m.fontBoundingBoxDescent / 1000 } };
/* three pairs would touch at this tightness: they stand as far apart as their neighbours */
const APART = { KA: .054, TT: .053, FT: .032 }, TOUCH = /KA|TT|FT/, step = (x, t, i, F) => { const p = t.slice(i, i + 2); return x.measureText(p).width - x.measureText(t[i + 1]).width + (LS + (APART[p] || 0)) * F };
/* a line in shares of the height of its capitals: how wide its ink is, where the ink begins */
export function gauge(t) {
  if (seen[t]) return seen[t]; const { x, cap } = pen(); let w = 0; for (let i = 0; i < t.length; i++) w += i < t.length - 1 ? step(x, t, i, 1000) : 0; const a = x.measureText(t[0]), z = x.measureText(t[t.length - 1]), l = -a.actualBoundingBoxLeft; return seen[t] = { w: (w + z.actualBoundingBoxRight - l) / 1000 / cap, l: l / 1000 };
}
/* the same line on a canvas: x, y the top left corner of its capitals, w and h their size */
export function ink(c, t, x, y, w, h, k = 1) { const { cap } = pen(), g = gauge(t), F = 400, sy = h / (F * cap), sx = w / (g.w * F * cap); c.save(); c.setTransform(k * sx, 0, 0, k * sy, k * (x - g.l * F * sx), k * (y + h)); c.font = `700 ${F}px "Heros Cn"`; let p = 0; for (let i = 0; i < t.length; i++) { c.fillText(t[i], p, 0); if (i < t.length - 1) p += step(c, t, i, F) } c.restore() }
/* one line in the page. f: the height of the capitals it is set in, never less than it is going to be shown at */
export class Line {
  constructor(el, t) { this.t = t; this.g = null; const i = this.i = document.createElement('i'); i.className = 'ln'; this.say(t); i.setAttribute('aria-hidden', 'true'); el.append(i) }
  say(t) { const i = this.i; if (!TOUCH.test(t)) { i.textContent = t; return } const { x } = pen(); i.style.fontKerning = 'none'; i.replaceChildren(...[...t].map((c, k) => { const s = document.createElement('span'); s.textContent = c; if (k < t.length - 1) s.style.letterSpacing = ((step(x, t, k, 1000) - x.measureText(c).width) / 1000).toFixed(4) + 'em'; return s })) }
  size(h) { const { cap, up, down } = pen(); this.f = h; this.fs = h / cap; this.cap = (this.fs + (up - down) * this.fs) / 2 - h; this.i.style.fontSize = this.fs.toFixed(2) + 'px'; this.key = '' }
  put(x, y, w, h) { const g = gauge(this.t), sx = w / (g.w * this.f), sy = h / this.f, k = `translate(${(x - g.l * this.fs * sx).toFixed(2)}px,${(y - this.cap * sy).toFixed(2)}px) scale(${sx.toFixed(5)},${sy.toFixed(5)})`; if (k !== this.key) { this.key = k; this.i.style.transform = k } }
}
/* a block: all lines as wide as the block. tall: how much taller than drawn, fill: the height it has to take instead */
export class Wall {
  constructor(el, lines) { this.el = el; el.classList.add('wl'); el.textContent = ''; this.L = lines.map(t => new Line(el, t)); this.n = lines.length }
  layout(W, { tall = 1, fill = 0, gap, max = 1 } = {}) {
    const a = this.L.map(l => W / gauge(l.t).w); this.gap = gap ?? Math.max(6, W * .0105); const s = a.reduce((p, q) => p + q), k = fill ? (fill - this.gap * (this.n - 1)) / s : tall; this.W = W; this.a = a.map(h => h * k); this.H = s * k + this.gap * (this.n - 1); this.L.forEach((l, i) => l.size(Math.max(this.a[i], a[i]) * max)); this.el.style.width = W + 'px'; this.el.style.height = this.H.toFixed(1) + 'px'; this.set();
  }
  /* w: the share of every line. the height of the block stays as it is */
  set(w) { let y = 0, h = this.a; if (w) { const t = this.H - this.gap * (this.n - 1), b = this.a.map((q, i) => q * w[i]), s = b.reduce((p, q) => p + q); h = b.map(q => q / s * t) } this.L.forEach((l, i) => { l.put(0, y, this.W, h[i]); y += h[i] + this.gap }); this.y = h }
}
export const capText = s => s.toUpperCase();
