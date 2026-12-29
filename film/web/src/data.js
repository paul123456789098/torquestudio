// pictures and maps packed into the page -> textures, unpacked off the main thread and handed to the GPU one at a time
const b64 = s => { if (Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b = atob(s), n = b.length, a = new Uint8Array(n); for (let i = 0; i < n; i++) a[i] = b.charCodeAt(i); return a; };
export class Data {
  constructor(g) { this.g = g; this.A = window.__A || {}; this.T = new Map(); this.q = []; this.busy = 0; this.meta = this.A.meta; }
  raw(k) { const s = this.A[k]; if (!s) throw new Error('no asset ' + k); return b64(s); }
  async bitmap(k) { return createImageBitmap(new Blob([this.raw(k)], { type: 'image/avif' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); }
  async map(k) { const b = this.raw(k), [w, h0, a, c] = new Uint16Array(b.buffer.slice(b.byteOffset, b.byteOffset + 8)), h = h0 & 4095, top = 2 ** (12 + (h0 >> 12)) - 1, ne = a + c * 65536, s = new Response(new Blob([b.subarray(8)]).stream().pipeThrough(new DecompressionStream('deflate-raw'))), u = new Uint8Array(await s.arrayBuffer()), ex = new Uint16Array(u.buffer, 0, ne), lo = u.subarray(ne * 2), q = new Int32Array(w * h), f = new Float32Array(w * h); let e = 0; for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { let r = lo[i]; if (r === 255) r = ex[e++]; r = r & 1 ? -((r + 1) >> 1) : r >> 1; const p = y ? (x ? q[i - 1] + q[i - w] - q[i - w - 1] : q[i - w]) : x ? q[i - 1] : 0; q[i] = p + r; f[i] = q[i] / top; } return { w, h, f }; }
  async bytes(k) { const u = new Uint8Array(await new Response(new Blob([this.raw(k)]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); return { u }; }
  // pack: names -> how to keep them. nothing is uploaded before put() gets its turn in the frame
  load(id, list) {
    if (this.T.has(id)) return this.T.get(id); const o = { id, t: {}, ready: false, n: Object.keys(list).length, left: Object.keys(list).length }; this.T.set(id, o);
    for (const [k, opt] of Object.entries(list)) (!opt.map && !opt.raw && /(a\d?|mt|vi|wm)$|^s2_h\d$/.test(k) && (opt.r8 = true), opt.raw ? this.bytes(k) : opt.map ? this.map(k) : this.bitmap(k)).then(x => this.q.push({ o, k, x, opt }), e => { console.warn(k, e.message); o.left--; o.ready = o.left <= 0; }); return o;
  }
  put(ms = 4) { const t = performance.now(); let n = 0; while (this.q.length && (n === 0 || performance.now() - t < ms)) { const { o, k, x, opt } = this.q.shift(); n++; if (o.dead) { x.close && x.close(); continue; } if (opt.into) { const [n2, w, h, ox, oy] = opt.into, g = this.g, gl = g.gl, t = o.t[n2] || (o.t[n2] = g.store(w, h, opt.r8)); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t.t); gl.texSubImage2D(gl.TEXTURE_2D, 0, ox, oy, opt.r8 ? gl.RED : gl.RGBA, gl.UNSIGNED_BYTE, x); x.close && x.close(); if (--o.left <= 0) o.ready = true; continue; } o.t[k] = x.u ? x.u : x.f ? this.g.tex(null, { w: x.w, h: x.h, data: x.f, r16f: true, near: opt.near }) : this.g.tex(x, opt); x.close && x.close(); if (--o.left <= 0) o.ready = true; } return n; }
  free(id) { const o = this.T.get(id); if (!o) return; o.dead = true; for (const k in o.t) this.g.drop(o.t[k]); this.T.delete(id); }
}
