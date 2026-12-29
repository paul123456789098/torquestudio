// A reel of film: small groups of eight frames, any group can be opened on its own, so the film winds both ways.
const has = 'VideoDecoder' in globalThis;
export const parseReel = u8 => { const d = new DataView(u8.buffer, u8.byteOffset, u8.byteLength), n = d.getUint32(0, true), h = JSON.parse(new TextDecoder().decode(u8.subarray(4, 4 + n))); let o = 4 + n; const cut = z => z.map(s => { const q = u8.subarray(o, o + s); o += s; return q; }); h.pic = cut(h.sz); h.mot = h.fsz ? cut(h.fsz) : null; return h; };
class Strip {
  constructor(S, codec, data, w, h, gop, keep, motion) { Object.assign(this, { S, codec, data, w, h, gop, keep, motion }); this.c = new Map(); this.free = []; this.q = []; this.on = null; this.at = 0; this.made = 0; this.err = 0; }
  open() {
    if (this.d && this.d.state === 'configured') return true; if (!has) return false; const me = this;
    try { this.d = new VideoDecoder({ output: f => me.got(f), error: e => { me.err++; me.d = null; me.on = null; globalThis.__log?.push('decoder ' + e.message); } }); this.d.configure({ codec: this.codec, codedWidth: this.motion ? this.w * 2 : this.w, codedHeight: this.motion ? this.h * (this.fine ? 4 : 2) + this.cal : this.h, optimizeForLatency: true, hardwareAcceleration: 'no-preference' }); return true; } catch (e) { this.err = 9; globalThis.__log?.push('configure ' + e.message); return false; }
  }
  got(f) { const i = Math.round(f.timestamp / 1000); if (this.dead || this.S.lost) { f.close(); return; } let t = this.c.get(i); if (!t) { t = this.free.pop() || this.spare() || (this.made++, this.S.tex(this.w, this.h, null, false, this.motion)); this.c.set(i, t); } try { this.load(t, this.via ? this.flat(f) : f); } catch (e) { if (!this.via) { this.via = true; globalThis.__log?.push('through a canvas: ' + e.message); try { this.load(t, this.flat(f)); } catch (q) { this.err = 9; } } } f.close(); this.ondone?.(); }
  load(t, src) { if (this.motion) this.gain = this.S.motion(t, src, this.w, this.h, this.cal, this.gain, this.fine); else this.S.put(t, src, this.w, this.h); }
  // a browser that does not take a video frame as a texture takes it as a picture
  flat(f) { const w = this.motion ? this.w * 2 : this.w, h = this.motion ? this.h * (this.fine ? 4 : 2) + this.cal : this.h, c = this.cv || (this.cv = new OffscreenCanvas(w, h)); if (c.width !== w) { c.width = w; c.height = h; } c.getContext('2d', { willReadFrequently: false }).drawImage(f, 0, 0, w, h); return c; }
  // the frame furthest from the hand gives its place
  spare() { if (this.made < this.keep) return null; let far = -1, k = -1; for (const i of this.c.keys()) { const g = Math.floor(i / this.gop); if (g === this.on) continue; const d = Math.abs(i - this.at); if (d > far) { far = d; k = i; } } if (k < 0) return null; const t = this.c.get(k); this.c.delete(k); return t; }
  full(g) { for (let i = g * this.gop; i < Math.min(this.data.length, (g + 1) * this.gop); i++) if (!this.c.has(i)) return false; return true; }
  ask(list) { this.q = list; if (this.on === null) this.pump(); }
  async pump() {
    if (this.pumping) return; this.pumping = true;
    while (!this.dead) { let g; do { g = this.q.shift(); } while (g !== undefined && this.full(g)); if (g === undefined || this.err > 3 || !this.open()) break; this.on = g; try { for (let i = g * this.gop; i < Math.min(this.data.length, (g + 1) * this.gop); i++) this.d.decode(new EncodedVideoChunk({ type: i % this.gop ? 'delta' : 'key', timestamp: i * 1000, data: this.data[i] })); await this.d.flush(); } catch (e) { this.err++; try { this.d?.close(); } catch {} this.d = null; } this.on = null; }
    this.pumping = false;
  }
  near(i) { if (this.c.has(i)) return i; let b = -1, d = 1e9; for (const k of this.c.keys()) { const q = Math.abs(k - i); if (q < d) { d = q; b = k; } } return b; }
  drop() { const g = this.S.g; for (const t of this.c.values()) g.deleteTexture(t); for (const t of this.free) g.deleteTexture(t); this.c.clear(); this.free = []; this.made = 0; this.q = []; }
  close() { this.drop(); try { this.d?.close(); } catch {} this.d = null; }
}
export class Reel {
  constructor(S, u8, { loop = false, keep = 24 } = {}) { const h = this.h = parseReel(u8); this.S = S; this.n = h.n; this.loop = loop; this.w = h.w; this.H = h.h; this.pic = new Strip(S, h.codec, h.pic, h.w, h.h, h.gop, keep); this.mot = h.mot ? new Strip(S, h.codec, h.mot, h.fw, h.fh, h.gop, keep + 8, true) : null; if (this.mot) { this.mot.cal = h.cal || 0; this.mot.fine = h.fine || 0; } this.last = 0; this.dir = 1; }
  // hold a place on the film: everything the hand may need next is opened ahead
  hold(x) {
    const n = this.n, G = this.h.gop, N = Math.ceil(n / G); if (Math.abs(x - this.last) > 1e-4) this.dir = x > this.last ? 1 : -1; this.last = x; const w = i => this.loop ? ((i % n) + n) % n : Math.min(n - 1, Math.max(0, i)); const k = w(Math.floor(x)), k2 = w(Math.floor(x) + 1), g = Math.floor(k / G), L = [g]; const add = q => { q = this.loop ? ((q % N) + N) % N : q; if (q >= 0 && q < N && !L.includes(q)) L.push(q); }; add(Math.floor(k2 / G)); const e = (k % G) / G; if (this.dir > 0 ? e > .3 : e < .7) add(g + this.dir); this.pic.at = k; this.pic.ask(L.slice()); if (this.mot) { this.mot.at = k; this.mot.ask(L.slice()); }
  }
  // textures for a place between two frames; whatever is nearest while the exact ones are on their way
  at(x) {
    const n = this.n, w = i => this.loop ? ((i % n) + n) % n : Math.min(n - 1, Math.max(0, i)); const f = Math.floor(x), k = w(f), k2 = w(f + 1), P = this.pic; const m = this.mot; const o = { w: this.w, h: this.H, sx: this.h.S?.[k] || 0, sx2: this.h.S?.[k2] || 0, asp: this.h.asp || 1, t: 0 };
    if (P.c.has(k) && (P.c.has(k2) || x - f < .01)) { o.a = P.c.get(k); o.b = P.c.get(k2) || o.a; o.t = x - f; if (m && m.c.has(k) && m.c.has(k2)) { o.m = m.c.get(k); o.m2 = m.c.get(k2); } if (!this.loop && f >= n - 1) { o.a = o.b = P.c.get(n - 1); o.t = 0; } o.exact = true; return o; }
    const i = P.near(k); if (i < 0) return null; o.a = o.b = P.c.get(i); return o;
  }
  ready(x = 0) { const o = this.at(x); return !!o?.exact; }
  sleep() { this.pic.close(); this.mot?.close(); }
  revive() { for (const s of [this.pic, this.mot]) if (s) { s.c.clear(); s.free = []; s.made = 0; } }
}
// all frames of a short reel side by side in one stack
export async function stack(S, u8) { const h = parseReel(u8), g = S.g, t = g.createTexture(); g.activeTexture(g.TEXTURE3); g.bindTexture(g.TEXTURE_2D_ARRAY, t); g.texStorage3D(g.TEXTURE_2D_ARRAY, 1, g.RGBA8, h.w, h.h, h.n); for (const [k, v] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D_ARRAY, k, v); if (!has) return null; let bad = null; const d = new VideoDecoder({ output: f => { g.activeTexture(g.TEXTURE3); g.bindTexture(g.TEXTURE_2D_ARRAY, t); g.texSubImage3D(g.TEXTURE_2D_ARRAY, 0, 0, 0, Math.round(f.timestamp / 1000), h.w, h.h, 1, g.RGBA, g.UNSIGNED_BYTE, f); f.close(); }, error: e => { bad = e; } }); d.configure({ codec: h.codec, codedWidth: h.w, codedHeight: h.h, optimizeForLatency: true }); h.pic.forEach((c, i) => d.decode(new EncodedVideoChunk({ type: i % h.gop ? 'delta' : 'key', timestamp: i * 1000, data: c }))); await d.flush(); d.close(); if (bad) throw bad; return { tex: t, n: h.n, w: h.w, h: h.h }; }
