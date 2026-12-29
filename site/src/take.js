// a take: the pictures of one shot and the motion between them, all inside the page. any moment of it opens at once, in both directions
import { THREE, clamp } from './gl.js'; import { bitmap, tex } from './assets.js';
const LV = 'avc1.640033', UA = navigator.userAgent, WK = /iP(hone|ad|od)/.test(UA) || /Safari/.test(UA) && !/Chrome|Chromium|Android/.test(UA);   // Safari takes a video picture in full colour only
/* one row of pictures in groups of twelve. whole groups are opened, the pictures next to the reading point are kept as textures */
class Row {
  constructor(take, k, w, h, cap, grey, dw, dh) {
    const q = take.h[k]; this.T = take; this.k = k; this.w = w; this.h = h; this.dw = dw || w; this.dh = dh || h; this.grey = grey; this.base = 0; this.o = q.o; this.d = q.d; this.slots = []; this.has = new Map(); this.cap = cap; this.fly = new Set(); this.wait = new Map(); this.groups = q.k.map((u, i) => { const e = i + 1 < q.k.length ? q.k[i + 1] : q.d.length; let a = 1e9, b = -1; for (let j = u; j < e; j++) { a = Math.min(a, q.d[j]); b = Math.max(b, q.d[j]) } return { u, e, a, b } }); this.of = i => this.groups.find(g => i >= g.a && i <= g.b);
  }
  open() { if (this.dec) return; this.dec = new VideoDecoder({ output: f => this.got(f), error: e => { console.warn('take', this.k, e.message); this.T.fail(e) } }); this.dec.configure({ codec: LV, codedWidth: this.w, codedHeight: this.h }) }
  close() { try { this.dec?.close() } catch (e) { } this.dec = null; this.fly.clear(); this.busy = 0; for (const f of this.wait.values()) f.close(); this.wait.clear(); const g = this.T.g; for (const s of this.slots) g.deleteTexture(s.x); this.slots = []; this.has.clear() }
  /* how soon a picture will be needed: what lies behind the movement counts as further away */
  far(i) { const a = (i - this.T.p + this.base) * (this.T.dir || 1); return a < -.999 ? a * -2.6 : Math.abs(a) }
  /* out of the decoder: into the queue. or away with it, when nearer ones already fill every place */
  got(f) {
    const i = Math.round(f.timestamp / 1000); this.fly.delete(i); let ok = !this.has.has(i) && !this.wait.has(i) && !!this.dec; if (ok && this.has.size + this.wait.size >= this.cap) { let m = 0; for (const k of this.has.keys()) m = Math.max(m, this.far(k)); for (const k of this.wait.keys()) m = Math.max(m, this.far(k)); ok = this.far(i) < m }
    if (!ok) { f.close(); return } this.wait.set(i, f); this.T.fresh = true;
  }
  /* the most urgent ones go on the card, a few at every step: a dozen at once would cost a frame */
  feed(n) { const t = performance.now(); while (n-- > 0 && this.wait.size) { let i = -1, d = 1e9; for (const k of this.wait.keys()) { const e = this.far(k); if (e < d) { d = e; i = k } } if (d >= 1 && performance.now() - t > 1.5) return; const f = this.wait.get(i); this.wait.delete(i); try { this.put(f, i, d) } catch (e) { try { f.close() } catch (x) { } this.T.fail(e); return } } }
  slot(d) {
    const g = this.T.g; if (this.slots.length < this.cap) { const x = g.createTexture(); this.T.raw(x); g.texStorage2D(g.TEXTURE_2D, 1, this.grey ? g.R8 : g.RGBA8, this.dw, this.dh); for (const [a, b] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, a, b); const t = new THREE.Texture(); const p = this.T.r.properties.get(t); p.__webglTexture = x; p.__webglInit = true; const s = { x, t, i: -1 }; this.slots.push(s); return s }
    let w = null, m = d; for (const s of this.slots) { if (s === this.T.sa || s === this.T.sb || s === this.T.sm) continue; const e = s.i < 0 ? 1e9 : this.far(s.i); if (e > m) { m = e; w = s } } return w;
  }
  put(f, i, d) {
    if (!this.sure) for (let k = 0; k < 8 && this.T.g.getError(); k++);
    const s = this.slot(d), g = this.T.g; if (!s) { f.close(); return } this.has.delete(s.i); s.i = i; this.has.set(i, s);
    if (this.dw !== this.w || this.grey && WK) { const sc = this.T.scratch(this.w, this.h); this.T.raw(sc.x); g.texSubImage2D(g.TEXTURE_2D, 0, 0, 0, g.RGBA, g.UNSIGNED_BYTE, f); g.bindFramebuffer(g.READ_FRAMEBUFFER, sc.f); g.bindFramebuffer(g.DRAW_FRAMEBUFFER, sc.o); g.framebufferTexture2D(g.DRAW_FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, s.x, 0); g.disable(g.SCISSOR_TEST); g.blitFramebuffer(0, 0, this.w, this.h, 0, 0, this.dw, this.dh, g.COLOR_BUFFER_BIT, g.LINEAR); g.bindFramebuffer(g.FRAMEBUFFER, null) }
    else { this.T.raw(s.x); g.texSubImage2D(g.TEXTURE_2D, 0, 0, 0, this.grey ? g.RED : g.RGBA, g.UNSIGNED_BYTE, f) }
    f.close(); this.T.fresh = true; if (!this.sure) { this.sure = true; const e = g.getError(); if (e) throw new Error('picture ' + e) }   // some browsers refuse quietly: asked once, after the first picture
  }
  /* list: the pictures wanted, most urgent first */
  ask(list) {
    if (this.busy >= 2) return; for (const i of list) { if (i < 0 || i >= this.d.length || this.has.has(i) || this.fly.has(i) || this.wait.has(i)) continue; const q = this.of(i); this.open(); this.busy = (this.busy || 0) + 1; for (let j = q.a; j <= q.b; j++) this.fly.add(j);
      try { for (let u = q.u; u < q.e; u++) this.dec.decode(new EncodedVideoChunk({ type: u === q.u ? 'key' : 'delta', timestamp: this.d[u] * 1000, duration: 1000, data: this.T.d.subarray(this.o[u], this.o[u + 1]) })); this.dec.flush().then(() => { this.busy--; for (let j = q.a; j <= q.b; j++) this.fly.delete(j); this.T.fresh = true }).catch(() => { this.busy = 0; this.fly.clear() }) } catch (e) { this.T.fail(e); return }
      if (this.busy >= 2) return }
  }
}
export class Take {
  constructor(gl, buf, o = {}) {
    const n = new DataView(buf).getUint32(0, true); this.h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))); this.d = new Uint8Array(buf, 4 + n); this.n = this.h.n; this.at = this.h.at; this.G = gl; this.r = gl.r; this.g = gl.r.getContext(); this.p = 0; this.fresh = false; this.dead = !window.VideoDecoder; this.o = o;
    const k = o.small ? .75 : 1, w = this.h.w, h = this.h.h; if (!this.dead) { this.c = new Row(this, 'c', w, h, o.small ? 15 : 22, false, Math.round(w * k), Math.round(h * k)); if (this.h.m) this.m = new Row(this, 'm', this.h.tw * 2, this.h.th * 3, o.small ? 15 : 22, true); if (this.h.s) { this.s = new Row(this, 's', this.h.sw, this.h.sh, 22, true); this.s.base = this.h.s0 } }
  }
  /* raw drawing calls next to three.js: it is told afterwards that its notes are out of date */
  raw(x) { const g = this.g; if (!this.G.touched) { this.G.touched = true; g.activeTexture(g.TEXTURE0) } g.bindTexture(g.TEXTURE_2D, x); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, false); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE); g.pixelStorei(g.UNPACK_ALIGNMENT, 1) }
  settle() { this.G.settle() }
  scratch(w, h) { const G = this.G.sc ??= {}, k = w + 'x' + h; if (G[k]) return G[k]; const g = this.g, x = g.createTexture(); this.raw(x); g.texStorage2D(g.TEXTURE_2D, 1, g.RGBA8, w, h); const f = g.createFramebuffer(); g.bindFramebuffer(g.FRAMEBUFFER, f); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, x, 0); g.bindFramebuffer(g.FRAMEBUFFER, null); return G[k] = { x, f, o: g.createFramebuffer() } }
  fail(e) { if (this.dead) return; this.dead = true; this.c?.close(); this.m?.close(); this.s?.close(); this.stills(); this.o.fail?.(e) }
  /* a browser that cannot open films gets a few photographs of the same shot */
  stills() { const n = this.o.stills; if (!n || this.fl) return; this.fl = n.map(() => null); n.forEach(async (k, i) => { try { this.fl[i] = tex(await bitmap(k), { mip: false }) } catch (e) { console.warn(k) } }) }
  close() { this.c?.close(); this.m?.close(); this.s?.close(); this.sa = this.sb = this.sm = null }
  /* place of a moment in the row: x is in the units of the shot (millimetres of belt, number of the frame) */
  find(x) { const a = this.at; if (x <= a[0]) return 0; const n = a.length - 1; if (x >= a[n]) return n; let i = 0, j = n; while (j - i > 1) { const m = (i + j) >> 1; if (a[m] <= x) i = m; else j = m } return i + (x - a[i]) / (a[i + 1] - a[i]) }
  /* and back: what the row shows at a place */
  value(p) { const a = this.at, i = Math.min(Math.max(0, Math.floor(p)), a.length - 2); return a[i] + (a[i + 1] - a[i]) * (p - i) }
  /* p: place in the row, v: where it is going. returns what to draw: two pictures, the motion between them and the share of the second */
  seek(p, v = 0) {
    if (this.dead) { if (!this.fl) this.stills(); const k = this.fl?.[Math.min(this.fl.length - 1, Math.floor(clamp(p, 0, this.n - 1) / this.n * this.fl.length))]; return k ? { a: k, b: k, m: null, f: 0, i: Math.round(p), fm: 1, p } : null } const N = this.n - 1; p = clamp(p, 0, N); this.p = p; if (!this.c.has.size) { const t = performance.now(); if (t - (this.last || t) > 400) this.t0 = 0; this.last = t; this.t0 ||= t; if (t - this.t0 > 6000) this.fail(new Error('no picture')) }   // asked for six seconds without an answer: photographs then
    const i = Math.min(Math.floor(p), N - 1), f = p - i, dir = this.dir = v < 0 ? -1 : 1, L = [i, i + 1]; const A = this.o.small ? 7 : 12; for (let k = 1; k <= A; k++) L.push(dir > 0 ? i + 1 + k : i - k); for (let k = 1; k <= 3; k++) L.push(dir > 0 ? i - k : i + 1 + k);
    this.c.feed(3); this.m?.feed(4); this.s?.feed(4); if (this.dead) return null; this.c.ask(L.filter(x => x >= 0 && x <= N)); this.m?.ask(L.filter(x => x >= 0 && x < N)); if (this.s) this.s.ask(L.map(x => x - this.h.s0).filter(x => x >= 0 && x < this.h.sn));
    const a = this.c.has.get(i), b = this.c.has.get(i + 1), m = this.m?.has.get(i); if (a && b && (m || !this.m && f >= .01 && f <= .99)) return this.keep(a, b, m, f, i, p); if (a && f < .01) return this.keep(a, a, null, 0, i, p); if (b && f > .99) return this.keep(b, b, null, 0, i + 1, p);
    let q = null, d = 1e9; for (const [k, s] of this.c.has) { const e = Math.abs(k - p); if (e < d) { d = e; q = s } } return q ? { ...this.keep(q, q, null, 0, q.i, p), late: d } : null;
  }
  keep(a, b, m, f, i, p) { this.sa = a; this.sb = b; this.sm = m; return { a: a.t, b: b.t, m: m?.t || null, two: !this.m && a !== b, f, i, fm: this.h.fm?.[i] || 1 } }
}
