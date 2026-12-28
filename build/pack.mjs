// raw buffers -> simplified, quantised, meshopt-coded models in one binary
import fs from 'fs'; import path from 'path'; import zlib from 'zlib';
import { MeshoptSimplifier as S, MeshoptEncoder as E } from 'meshoptimizer';
await S.ready; await E.ready; S.useExperimentalFeatures = true;
const RAW = process.argv[2], OUT = process.argv[3]; const man = JSON.parse(fs.readFileSync(RAW + '/man.json'));
const ERR = { nulla: .012, tray: .04, lod: 0, low: 0, bag: .05, def: .016 }; const FOLDED = { nulla: 1, kastel: 1, vitrine: 1, grava: 1, parapet: 1, subject: 1 }; const cls = m => /^lens|mirror/.test(m) ? 'glass' : m;
const oct = (x, y, z) => { const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; x /= s; y /= s; if (z < 0) { const a = (1 - Math.abs(y)) * (x >= 0 ? 1 : -1), b = (1 - Math.abs(x)) * (y >= 0 ? 1 : -1); x = a; y = b } return [Math.round(x * 32767), Math.round(y * 32767)] };
const onb = (x, y, z) => { const sg = z >= 0 ? 1 : -1, a = -1 / (sg + z), b = x * y * a; return [[1 + sg * x * x * a, sg * b, -sg * x], [b, sg + y * y * a, -y]] };
const tang = (n, v, nn, mm, idx) => { const T = new Float64Array(n * 3), A = new Float64Array(n), M = new Float64Array(n); // merge by place and normal so that seams share the direction
  const key = new Map(), id = new Int32Array(n); let c = 0; for (let i = 0; i < n; i++) { const k = [v[i * 3], v[i * 3 + 1], v[i * 3 + 2], nn[i * 3], nn[i * 3 + 1], nn[i * 3 + 2]].map((x, j) => Math.round(x * (j < 3 ? 2000 : 200))).join(); let q = key.get(k); if (q === undefined) { q = c++; key.set(k, q) } id[i] = q }
  for (let t = 0; t < idx.length; t += 3) { const a = idx[t], b = idx[t + 1], d = idx[t + 2]; const e1 = [0, 1, 2].map(k => v[b * 3 + k] - v[a * 3 + k]), e2 = [0, 1, 2].map(k => v[d * 3 + k] - v[a * 3 + k]); const u1 = mm[b * 2] - mm[a * 2], w1 = mm[b * 2 + 1] - mm[a * 2 + 1], u2 = mm[d * 2] - mm[a * 2], w2 = mm[d * 2 + 1] - mm[a * 2 + 1]; const det = u1 * w2 - u2 * w1; const cx = Math.hypot(e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]); if (Math.abs(det) < 1e-9 || cx < 1e-9) continue; const sg = det < 0 ? -1 : 1; const g = [0, 1, 2].map(k => (e1[k] * w2 - e2[k] * w1) * sg); const l = Math.hypot(...g) || 1; for (const q of [a, b, d]) { const i = id[q]; for (let k = 0; k < 3; k++) T[i * 3 + k] += g[k] / l * cx; A[i] += Math.abs(det); M[i] += cx } }
  const o = new Uint16Array(n); for (let i = 0; i < n; i++) { const q = id[i], x = nn[i * 3], y = nn[i * 3 + 1], z = nn[i * 3 + 2]; const [t, b] = onb(x, y, z); const c = T[q * 3] * t[0] + T[q * 3 + 1] * t[1] + T[q * 3 + 2] * t[2], d = T[q * 3] * b[0] + T[q * 3 + 1] * b[1] + T[q * 3 + 2] * b[2]; const ang = Math.round((Math.atan2(d, c) / (Math.PI * 2) + 1) % 1 * 256) & 255, st = Math.max(0, Math.min(255, Math.round((Math.log2(M[q] / (A[q] || 1) || 1) + 2) * 32))); o[i] = ang * 256 + st } return o };
const blobs = []; let at = 0; const put = b => { const o = at; const p = (4 - b.length % 4) % 4; blobs.push(Buffer.from(b), Buffer.alloc(p)); at += b.length + p; return [o, b.length] };
const outMan = {}; let TV = 0, TT = 0;
for (const [name, m] of Object.entries(man)) {
  const raw = fs.readFileSync(`${RAW}/${name}.raw`); const groups = {};
  let t0 = 0, t1 = 0;
  for (const it of m.items) {
    const n = it.nv; let o = it.at; const f = k => { const a = new Float32Array(raw.buffer.slice(raw.byteOffset + o, raw.byteOffset + o + n * k * 4)); o += n * k * 4; return a };
    const v = f(3), nn = f(3), uv = f(2), mm = f(2); let idx = new Uint32Array(raw.buffer.slice(raw.byteOffset + o, raw.byteOffset + o + it.nt * 12)); t0 += it.nt; const tq = tang(n, v, nn, mm, idx); if (name in FOLDED && n > 300) { const pd = 3.2 / (name === 'nulla' ? 2048 : 1024); for (const k of [0, 1]) { let a = 9, b = -9; for (let i = 0; i < n; i++) { a = Math.min(a, uv[i * 2 + k]); b = Math.max(b, uv[i * 2 + k]) } if (b - a > pd * 8) for (let i = 0; i < n; i++) uv[i * 2 + k] = Math.min(b - pd, Math.max(a + pd, uv[i * 2 + k])) } }
    const err = name in FOLDED && it.grp !== 'front' && !/steel$|aluraw/.test(it.mat) ? .006 : ERR[name] ?? ERR.def;
    if (err) {
      const at = new Float32Array(n * 5); for (let i = 0; i < n; i++) { at[i * 5] = nn[i * 3]; at[i * 5 + 1] = nn[i * 3 + 1]; at[i * 5 + 2] = nn[i * 3 + 2]; at[i * 5 + 3] = mm[i * 2]; at[i * 5 + 4] = mm[i * 2 + 1] }
      const [r] = S.simplifyWithAttributes(idx, v, 3, at, 5, (it.grp !== 'front' && name in FOLDED ? [1.1, 1.1, 1.1, .0006, .0006] : [.55, .55, .55, .0006, .0006]), null, 0, err, ['ErrorAbsolute', 'LockBorder']); idx = r;
    }
    t1 += idx.length / 3; const key = it.grp + '|' + it.mat; const g = groups[key] ??= { v: [], n: [], uv: [], mm: [], q: [], i: [], c: 0 };
    const map = new Int32Array(n).fill(-1); for (const q of idx) { if (map[q] < 0) { map[q] = g.c++; g.v.push(v[q * 3], v[q * 3 + 1], v[q * 3 + 2]); g.n.push(nn[q * 3], nn[q * 3 + 1], nn[q * 3 + 2]); g.uv.push(uv[q * 2], uv[q * 2 + 1]); g.mm.push(mm[q * 2], mm[q * 2 + 1]); g.q.push(tq[q]) } g.i.push(map[q]) }
  }
  const parts = [];
  for (const [key, g] of Object.entries(groups)) {
    const [grp, mat] = key.split('|'); const n = g.c; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n * 3; i++) { lo[i % 3] = Math.min(lo[i % 3], g.v[i]); hi[i % 3] = Math.max(hi[i % 3], g.v[i]) }
    const sc = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / 65535 || 1; let ml = [1e9, 1e9], mh = [-1e9, -1e9]; for (let i = 0; i < n * 2; i++) { ml[i % 2] = Math.min(ml[i % 2], g.mm[i]); mh[i % 2] = Math.max(mh[i % 2], g.mm[i]) } const ms = Math.max(mh[0] - ml[0], mh[1] - ml[1]) / 65535 || 1;
    const ab = new ArrayBuffer(n * 20), u = new Uint16Array(ab), s = new Int16Array(ab);
    for (let i = 0; i < n; i++) { const b = i * 10; for (let k = 0; k < 3; k++) u[b + k] = Math.round((g.v[i * 3 + k] - lo[k]) / sc); u[b + 3] = g.q[i]; const [ox, oy] = oct(g.n[i * 3], g.n[i * 3 + 1], g.n[i * 3 + 2]); s[b + 4] = ox; s[b + 5] = oy; u[b + 6] = Math.round(g.uv[i * 2] * 65535); u[b + 7] = Math.round(g.uv[i * 2 + 1] * 65535); u[b + 8] = Math.round((g.mm[i * 2] - ml[0]) / ms); u[b + 9] = Math.round((g.mm[i * 2 + 1] - ml[1]) / ms) }
    let I = new Uint32Array(g.i), V = new Uint8Array(ab); const [rm, un] = E.reorderMesh(I, true, true); const W = new Uint8Array(un * 20); for (let i = 0; i < n; i++) if (rm[i] !== 0xffffffff) W.set(V.subarray(i * 20, i * 20 + 20), rm[i] * 20);
    const vb = put(E.encodeVertexBuffer(W, un, 20)), ib = put(E.encodeIndexBuffer(new Uint8Array(I.buffer), I.length, 4)); parts.push({ g: grp, m: mat, n: un, c: I.length, v: vb, i: ib, lo: lo.map(x => +x.toFixed(4)), s: +sc.toPrecision(7), ml: ml.map(x => +x.toFixed(4)), ms: +ms.toPrecision(7) }); TV += un; TT += I.length / 3;
  }
  const { items, ...rest } = m; outMan[name] = { ...rest, parts }; console.log(name, 'tris', t0, '->', t1, 'verts', parts.reduce((a, p) => a + p.n, 0), 'draws', parts.length);
}
const bin = Buffer.concat(blobs); fs.writeFileSync(OUT + '/models.bin', bin); fs.writeFileSync(OUT + '/models.json', JSON.stringify(outMan)); const z = zlib.deflateRawSync(bin, { level: 9 }); fs.writeFileSync(OUT + '/models.bin.z', z); console.log('verts', TV, 'tris', TT, 'bin', bin.length, 'deflated', z.length);
