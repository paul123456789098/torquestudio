// everything printed on the cloth: real page text is measured where the browser laid it out and drawn into one mask at screen resolution
import * as T from 'three';
export function runs(el) {
  const R = el.getBoundingClientRect(), out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), rg = document.createRange();
  for (let n; (n = w.nextNode());) {
    const p = n.parentElement, ink = p.closest('.ink'); if (!ink || !n.data.trim() || p.closest('[data-noprint]')) continue; const cs = getComputedStyle(p), f = { el: p, font: `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`, ls: cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing, cream: ink.classList.contains('cream') }; let cur = null;
    for (const m of n.data.matchAll(/[^\s\u00a0-]*-|[^\s\u00a0-]+/g)) { rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length); const q = rg.getClientRects()[0]; if (!q) continue; if (cur && Math.abs(cur.top - q.top) < 2) { cur.s += (/[\s\u00a0]/.test(n.data[m.index - 1] || '') ? ' ' : '') + m[0]; cur.r = q.right - R.left; } else { cur = { ...f, s: m[0], x: q.left - R.left, top: q.top, y: q.top - R.top, r: q.right - R.left, h: q.height }; out.push(cur); } }
  }
  for (const s of el.querySelectorAll('svg.ink')) { const q = s.getBoundingClientRect(), b = s.viewBox.baseVal; if (q.width) for (const p of s.querySelectorAll('path')) out.push({ path: p.getAttribute('d'), m: [q.width / b.width, 0, 0, q.height / b.height, q.left - R.left - b.x * q.width / b.width, q.top - R.top - b.y * q.height / b.height], lw: p.getAttribute('stroke') ? +p.getAttribute('stroke-width') * q.width / b.width : 0, fill: p.getAttribute('fill') !== 'none', x: q.left - R.left, y: q.top - R.top, r: q.right - R.left, h: q.height, cream: s.classList.contains('cream') }); }
  return out;
}
// older Safari cannot space letters on a canvas
const LS = typeof OffscreenCanvasRenderingContext2D !== 'undefined' && 'letterSpacing' in OffscreenCanvasRenderingContext2D.prototype;
export function drawRun(c, o, col = '#fff') {
  c.fillStyle = c.strokeStyle = col;
  if (o.path) { const p = new Path2D(); p.addPath(new Path2D(o.path), new DOMMatrix(o.m)); if (o.fill) c.fill(p); if (o.lw) { c.lineWidth = o.lw; c.lineJoin = 'round'; c.stroke(p); } return; }
  c.font = o.font; if (LS) c.letterSpacing = o.ls; c.fontKerning = 'normal'; c.textBaseline = 'alphabetic'; const m = c.measureText(o.s), a = m.fontBoundingBoxAscent, d = m.fontBoundingBoxDescent; const y = o.y + (o.h - a - d) / 2 + a, ls = LS ? 0 : parseFloat(o.ls) || 0; if (!ls) c.fillText(o.s, o.x, y); else for (let i = 0; i < o.s.length; i++) c.fillText(o.s[i], o.x + c.measureText(o.s.slice(0, i)).width + i * ls, y);
}
export class Print {
  constructor(G, el, k) { this.G = G; this.el = el; this.k = k; }
  async make(idle) {
    const gl = this.G.gl, r = this.G.r, R = this.el.getBoundingClientRect(), k = this.k, W = this.W = Math.round(R.width * k), H = this.H = Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE), Math.round(R.height * k)), ky = H / R.height; /* a very long sheet on a small chip is a little coarser downwards, never cut */ this.w = R.width; this.h = R.height; const L = this.list = runs(this.el);
    const old = this.tex, t = gl.createTexture(), lv = 1 + Math.floor(Math.log2(Math.max(W, H))); const bind = () => { r.state.activeTexture(gl.TEXTURE0); r.state.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 4); }; bind(); gl.texStorage2D(gl.TEXTURE_2D, lv, gl.R8, W, H);
    const CH = 1024, cv = new OffscreenCanvas(W, CH), c = cv.getContext('2d', { willReadFrequently: true });
    for (let y = 0; y < H; y += CH) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = '#000'; c.fillRect(0, 0, W, CH); c.setTransform(k, 0, 0, ky, 0, -y); for (const o of L) if (o.y * ky < y + CH + 8 && (o.y + o.h) * ky > y - 8) drawRun(c, o); bind(); const n = Math.min(CH, H - y); if (n === CH) gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, gl.RED, gl.UNSIGNED_BYTE, cv); else { const im = c.getImageData(0, 0, W, n); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, gl.RED, gl.UNSIGNED_BYTE, im); } if (idle) await idle(); }
    bind(); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameteri(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
    this.tex = new T.ExternalTexture(t); this.raw = t; if (old) gl.deleteTexture(old.sourceTexture);
    // which ink goes where: one small map
    const a = Math.ceil(R.width / 8), b = Math.ceil(R.height / 8), ic = new OffscreenCanvas(a, b), q = ic.getContext('2d'); q.fillStyle = '#000'; q.fillRect(0, 0, a, b); q.fillStyle = '#fff'; const sx = a / R.width, sy = b / R.height; for (const o of L) if (o.cream) { const x0 = Math.floor(o.x * sx) - 1, y0 = Math.floor((o.y + o.h * .16) * sy); q.fillRect(x0, y0, Math.ceil(o.r * sx) + 1 - x0, Math.ceil((o.y + o.h * .97) * sy) - y0); } const i = this.ink || (this.ink = new T.Texture()); i.dispose(); i.image = ic; i.flipY = false; i.generateMipmaps = false; i.minFilter = i.magFilter = T.LinearFilter; i.colorSpace = T.NoColorSpace; i.needsUpdate = true; return this;
  }
}
