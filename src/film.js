// The film library: which piece sits where on its plate, what is opened now, what may go back to the shelf.
import META from './shots.json'; import { asset } from './assets.js'; import { Reel, stack } from './reel.js'; import { clamp } from './move.js';
const CODEC = META.codec || 'hev1.2.4.L153.B0';
export class Library {
  constructor(S, wake) { this.S = S; this.wake = wake; this.r = new Map(); this.i = new Map(); this.k = new Map(); this.now = 0; this.off = !('VideoDecoder' in globalThis); if (!this.off) VideoDecoder.isConfigSupported({ codec: CODEC, codedWidth: 1920, codedHeight: 1050 }).then(q => { if (!q.supported) { this.off = true; window.__log?.push('no film here: ' + CODEC); this.stir(); } }).catch(() => {}); }
  meta(n) { return META[n]; }
  stir() { this.S.need = true; this.wake(); }
  reel(n, o = {}) {
    if (this.off || !META[n]) return null; let e = this.r.get(n); if (!e) { e = { R: null, u: 0 }; this.r.set(n, e); asset(n + '.reel').then(b => { const R = e.R = new Reel(this.S, new Uint8Array(b), { loop: !!META[n].loop, keep: Math.max(17, (o.keep || 24) - (innerWidth < 1080 ? 7 : 0)) }); R.r = META[n].r; const f = () => this.stir(); R.pic.ondone = f; if (R.mot) R.mot.ondone = f; f(); }).catch(q => window.__log?.push('reel ' + n + ' ' + q.message)); } e.u = this.now; if (e.R?.pic.err > 3 && !e.R.pic.c.size) { this.off = true; window.__log?.push('the film does not open: ' + n); this.stir(); return null; } return e.R;
  }
  still(n) {
    const k = 'i_' + n, M = META[k]; if (!M) return null; let e = this.i.get(n); if (!e) { e = { im: null, u: 0 }; this.i.set(n, e); this.open(n, e, M); } e.u = this.now; return e.im;
  }
  async open(n, e, M) { try { const b = await createImageBitmap(new Blob([await asset(n + '.webp')], { type: 'image/webp' }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); if (this.i.get(n) !== e) return; const t = this.S.tex(M.w, M.h); this.S.put(t, b, M.w, M.h); b.close(); e.im = { tex: t, w: M.w, h: M.h, log: M.log, r: M.r }; this.stir(); } catch (q) { window.__log?.push('still ' + n + ' ' + q.message); } }
  fan(n) { if (this.off || !META[n]) return null; let e = this.k.get(n); if (!e) { e = { a: null }; this.k.set(n, e); asset(n + '.reel').then(b => stack(this.S, new Uint8Array(b))).then(a => { if (a) { a.r = META[n].r; e.a = a; this.stir(); } }).catch(q => window.__log?.push('fan ' + n + ' ' + q.message)); } return e.a; }
  // what has not been on the screen for a while gives its memory back
  sweep(t) { this.now = t; for (const e of this.r.values()) if (e.R && t - e.u > 2.5 && (e.R.pic.made || e.R.pic.d)) e.R.sleep(); for (const [n, e] of this.i) if (e.im && t - e.u > 4) { this.S.g.deleteTexture(e.im.tex); this.i.delete(n); } }
  revive() { for (const e of this.r.values()) e.R?.revive(); this.i.clear(); this.k.clear(); this.stir(); }
}
// a plate of a given proportion laid over a window; fx, fy say which side stays when it does not fit
export const cover = (x, y, w, h, a, fx = .5, fy = .5) => { if (h / w > a) { const W = h / a; return { x: x + (w - W) * fx, y, w: W, h }; } const H = w * a; return { x, y: y + (h - H) * fy, w, h: H }; };
export const piece = (P, r) => r ? { x: P.x + r[0] * P.w, y: P.y + r[1] * P.h, w: r[2] * P.w, h: r[3] * P.h } : P;
// a playhead: runs after the hand or runs by itself, knows its speed for the shutter; when the hand rests it comes to a stop on a whole frame, the way it was shot
export class Head {
  constructor(x = 0, k = 14, grid = true) { this.x = this.t = this.l = x; this.k = k; this.v = 0; this.h = 0; this.grid = grid; }
  step(dt) { const o = this.x; this.h = Math.abs(this.t - this.l) > 1e-4 ? 0 : this.h + dt; this.l = this.t; const q = this.grid && this.h > .1 ? Math.round(this.t) : this.t; this.x += (q - this.x) * (1 - Math.exp(-dt * this.k)); if (Math.abs(q - this.x) < .004) this.x = q; const v = (this.x - o) / dt; this.v += (v - this.v) * (1 - Math.exp(-dt * 30)); if (this.x === q && Math.abs(this.v) < .5) this.v = 0; return this.x !== q || this.v !== 0 || (this.grid && this.h <= .1); }
  get blur() { return Math.abs(this.v) / 64; }
}
