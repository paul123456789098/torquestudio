// pictures and maps packed into the page -> textures, unpacked off the main thread and handed to the GPU one at a time
const b64 = s => { if (Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b = atob(s), n = b.length, a = new Uint8Array(n); for (let i = 0; i < n; i++) a[i] = b.charCodeAt(i); return a; };
export class Data {
  constructor(g) { this.g = g; this.A = window.__A || {}; this.T = new Map(); this.q = []; this.jobs = []; this.fly = 0; this.lim = 14; this.meta = this.A.meta; }
  raw(k) { const s = this.A[k]; if (!s) throw new Error('no asset ' + k); return b64(s); }
  async bitmap(k) { return createImageBitmap(new Blob([this.raw(k)], { type: 'image/avif' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); }
  async map(k) { const b = this.raw(k), [w, h0, a, c] = new Uint16Array(b.buffer.slice(b.byteOffset, b.byteOffset + 8)), h = h0 & 4095, top = 2 ** (12 + (h0 >> 12)) - 1, ne = a + c * 65536, s = new Response(new Blob([b.subarray(8)]).stream().pipeThrough(new DecompressionStream('deflate-raw'))), u = new Uint8Array(await s.arrayBuffer()), ex = new Uint16Array(u.buffer, 0, ne), lo = u.subarray(ne * 2), q = new Int32Array(w * h), f = new Float32Array(w * h); let e = 0; for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { let r = lo[i]; if (r === 255) r = ex[e++]; r = r & 1 ? -((r + 1) >> 1) : r >> 1; const p = y ? (x ? q[i - 1] + q[i - w] - q[i - w - 1] : q[i - w]) : x ? q[i - 1] : 0; q[i] = p + r; f[i] = q[i] / top; } return { w, h, f }; }
  async bytes(k) { const u = new Uint8Array(await new Response(new Blob([this.raw(k)]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); return { u }; }
  // pack: names -> how to keep them. nothing is uploaded before put() gets its turn in the frame
  load(id, list) {
    if (this.T.has(id)) return this.T.get(id); const o = { id, t: {}, ready: false, n: Object.keys(list).length, left: Object.keys(list).length }; this.T.set(id, o);
    for (const [k, opt] of Object.entries(list)) { if (!opt.map && !opt.raw && /(a\d?|mt|vi|wm)$|^s2_h\d$/.test(k)) opt.r8 = true; this.jobs.push({ o, k, opt }); } this.go(); return o;
  }
  go() { // a few at a time: unpacking must not take the processor away from a page that is rolling
    while (this.jobs.length && this.fly < this.lim) { let i = this.jobs.findIndex(j => j.o.id === this.first); const { o, k, opt } = this.jobs.splice(i < 0 ? 0 : i, 1)[0]; if (o.dead) continue; this.fly++; (async () => { try { const x = await (opt.raw ? this.bytes(k) : opt.map ? this.map(k) : this.bitmap(k)); this.q.push({ o, k, x, opt }); } catch (e) { console.warn(k, e.message); o.left--; o.ready = o.left <= 0; } this.fly--; this.go(); })(); }
  }
  put(ms = 4) { // big pictures go over in strips, so that no single frame has to wait for one
    const t0 = performance.now(), g = this.g, gl = g.gl; let n = 0; while (this.q.length && (n === 0 || performance.now() - t0 < ms)) { const J = this.q[0], { o, k, x, opt } = J; n++; if (o.dead) { this.q.shift(); x.close && x.close(); continue; }
      if (x.u || x.f) { o.t[k] = x.u ? x.u : g.tex(null, { w: x.w, h: x.h, data: x.f, r16f: true, near: opt.near }); this.q.shift(); if (--o.left <= 0) o.ready = true; continue; }
      if (!J.t) { if (opt.into) { const [n2, w, h] = opt.into; J.t = o.t[n2] || (o.t[n2] = g.store(w, h, opt.r8)); J.ox = opt.into[3]; J.oy = opt.into[4]; } else { J.t = o.t[k] = g.room(x.width, x.height, opt); J.ox = J.oy = 0; } J.y = 0; J.rows = Math.max(64, Math.ceil(1.3e6 * (opt.r8 ? 2 : 1) / x.width)); }
      const h = Math.min(J.rows, x.height - J.y); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, J.t.t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_SKIP_ROWS, J.y); gl.texSubImage2D(gl.TEXTURE_2D, 0, J.ox, J.oy + J.y, x.width, h, opt.r8 ? gl.RED : gl.RGBA, gl.UNSIGNED_BYTE, x); gl.pixelStorei(gl.UNPACK_SKIP_ROWS, 0); J.y += h; if (J.y < x.height) continue; if (opt.mip && !opt.into) gl.generateMipmap(gl.TEXTURE_2D); this.q.shift(); x.close && x.close(); if (--o.left <= 0) o.ready = true; }
    return n;
  }
  free(id) { const o = this.T.get(id); if (!o) return; o.dead = true; for (const k in o.t) this.g.drop(o.t[k]); this.T.delete(id); }
}
