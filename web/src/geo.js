// wheel geometry: profiles are turned on a lathe here, unit parts come quantised. Metres, z up.
import { BufferGeometry, BufferAttribute } from 'three';
const TAU = Math.PI * 2, MM = 0.001;
export const NP = 37, PITCH = TAU / 37;
export const ORDER = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26];
const RED = new Set([1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]);
export const colourOf = n => (n === 0 ? 'green' : RED.has(n) ? 'red' : 'black');
export const numberAt = j => ORDER[((-j % 37) + 37) % 37];      // j counts counter-clockwise from the zero

function normals2(P) {
  const n = P.length / 2, N = new Float64Array(n * 2), ux = [], uy = [], L = [];
  for (let i = 0; i < n - 1; i++) { const dx = P[2 * i + 2] - P[2 * i], dy = P[2 * i + 3] - P[2 * i + 1], l = Math.hypot(dx, dy) || 1e-9; ux.push(dx / l); uy.push(dy / l); L.push(l); }
  for (let i = 0; i < n; i++) {
    let tx, ty; if (i === 0) { tx = ux[0]; ty = uy[0]; } else if (i === n - 1) { tx = ux[n - 2]; ty = uy[n - 2]; } else { const a = 1 / L[i - 1], b = 1 / L[i]; tx = (ux[i - 1] * a + ux[i] * b) / (a + b); ty = (uy[i - 1] * a + uy[i] * b) / (a + b); }
    const l = Math.hypot(tx, ty) || 1; N[2 * i] = ty / l; N[2 * i + 1] = -tx / l;
  }
  return N;
}
export function lathe(P, M, mod) {
  const n = P.length / 2, N = normals2(P), W = M + 1, pos = new Float32Array(n * W * 3), nor = new Float32Array(n * W * 3), s = new Float32Array(n * W), L = [0];
  for (let i = 1; i < n; i++) L[i] = L[i - 1] + Math.hypot(P[2 * i] - P[2 * i - 2], P[2 * i + 1] - P[2 * i - 1]);
  const C = [], S = []; for (let j = 0; j < W; j++) { C[j] = Math.cos(TAU * (j % M) / M); S[j] = Math.sin(TAU * (j % M) / M); }
  for (let i = 0, k = 0; i < n; i++) for (let j = 0; j < W; j++, k++) {
    const r0 = P[2 * i], z = P[2 * i + 1], r = mod ? r0 + mod(r0, z, TAU * j / M) : r0;
    pos[3 * k] = r * C[j] * MM; pos[3 * k + 1] = r * S[j] * MM; pos[3 * k + 2] = z * MM; s[k] = L[i] / L[n - 1];
    nor[3 * k] = N[2 * i] * C[j]; nor[3 * k + 1] = N[2 * i] * S[j]; nor[3 * k + 2] = N[2 * i + 1];
  }
  if (mod) {   // true normals of the fluted surface
    const g = (i, j, a) => pos[3 * (i * W + ((j + M) % M)) + a];
    for (let i = 0, k = 0; i < n; i++) for (let j = 0; j < W; j++, k++) {
      const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1); const tx = g(i, j + 1, 0) - g(i, j - 1, 0), ty = g(i, j + 1, 1) - g(i, j - 1, 1), tz = g(i, j + 1, 2) - g(i, j - 1, 2), px = g(b, j, 0) - g(a, j, 0), py = g(b, j, 1) - g(a, j, 1), pz = g(b, j, 2) - g(a, j, 2);
      let x = ty * pz - tz * py, y = tz * px - tx * pz, z = tx * py - ty * px; const l = Math.hypot(x, y, z); if (l < 1e-14) continue; const q = x * nor[3 * k] + y * nor[3 * k + 1] + z * nor[3 * k + 2] < 0 ? -1 / l : 1 / l; nor[3 * k] = x * q; nor[3 * k + 1] = y * q; nor[3 * k + 2] = z * q;
    }
  }
  const idx = new Uint32Array((n - 1) * M * 6); let q = 0;
  for (let i = 0; i < n - 1; i++) for (let j = 0; j < M; j++) { const a = i * W + j, b = a + 1, c = a + W + 1, d = a + W; idx[q++] = a; idx[q++] = d; idx[q++] = c; idx[q++] = a; idx[q++] = c; idx[q++] = b; }
  // orient like the normals
  { const m = (((n - 1) >> 1) * W); const e = (i, a) => pos[3 * i + a]; const a = m, b = m + W, c = m + W + 1; const x1 = e(b, 0) - e(a, 0), y1 = e(b, 1) - e(a, 1), z1 = e(b, 2) - e(a, 2), x2 = e(c, 0) - e(a, 0), y2 = e(c, 1) - e(a, 1), z2 = e(c, 2) - e(a, 2); const d = (y1 * z2 - z1 * y2) * nor[3 * a] + (z1 * x2 - x1 * z2) * nor[3 * a + 1] + (x1 * y2 - y1 * x2) * nor[3 * a + 2]; if (d < 0) for (let i = 0; i < idx.length; i += 3) { const t = idx[i + 1]; idx[i + 1] = idx[i + 2]; idx[i + 2] = t; } }
  return make(pos, nor, s, idx);
}
// the same turned surface with only the rings and spokes that can be told apart from where it is seen. W: spokes in the grid, eps: millimetres it may be off, deg: how much its shading may be off, step: every which spoke
export function thin(g, W, eps, deg, step = 1) {
  const A = g.attributes, p = A.position.array, q = A.normal.array, s = A.aS.array, u = A.aU?.array, n = p.length / 3 / W, ct = Math.cos(deg * Math.PI / 180), J = []; eps *= MM; for (let k = 0; k < 24; k++) J.push(Math.round(k * (W - 1) / 24 / 18 * 5) % W);
  const ok = (a, b) => { for (let i = a + 1; i < b; i++) { const t = (s[i * W] - s[a * W]) / (s[b * W] - s[a * W] || 1); if (u && Math.abs(u[a * W] + (u[b * W] - u[a * W]) * t - u[i * W]) > .02) return false; for (const j of J) { const x = 3 * (a * W + j), y = 3 * (b * W + j), z = 3 * (i * W + j); let d = 0, l = 0, c = 0; for (let k = 0; k < 3; k++) { d += (p[x + k] + (p[y + k] - p[x + k]) * t - p[z + k]) ** 2; const v = q[x + k] + (q[y + k] - q[x + k]) * t; l += v * v; c += v * q[z + k]; } if (d > eps * eps || c < ct * Math.sqrt(l)) return false; } } return true; };
  const R = [0]; for (let a = 0; a < n - 1;) { let b = a + 1; while (b + 1 < n && ok(a, b + 1)) b++; R.push(b); a = b; }
  const w = (W - 1) / step + 1, m = R.length, P = new Float32Array(m * w * 3), N = new Float32Array(m * w * 3), S = new Float32Array(m * w), U = u && new Float32Array(m * w), I = new Uint32Array((m - 1) * (w - 1) * 6); let k = 0; for (const i of R) for (let j = 0; j < w; j++, k++) { const o = i * W + j * step; for (let c = 0; c < 3; c++) { P[3 * k + c] = p[3 * o + c]; N[3 * k + c] = q[3 * o + c]; } S[k] = s[o]; if (u) U[k] = u[o]; }
  const x = g.index.array, flip = x[1] !== W; let e = 0; for (let i = 0; i < m - 1; i++) for (let j = 0; j < w - 1; j++) { const a = i * w + j, b = a + 1, c = a + w + 1, d = a + w; if (flip) { I[e++] = a; I[e++] = c; I[e++] = d; I[e++] = a; I[e++] = b; I[e++] = c; } else { I[e++] = a; I[e++] = d; I[e++] = c; I[e++] = a; I[e++] = c; I[e++] = b; } }
  const r = make(P, N, S, I); if (U) r.setAttribute('aU', new BufferAttribute(U, 1)); return r;
}
export function make(pos, nor, s, idx) {
  const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(pos, 3)); g.setAttribute('normal', new BufferAttribute(nor, 3)); g.setAttribute('aS', new BufferAttribute(s, 1)); g.setIndex(new BufferAttribute(idx, 1)); return g;
}
export function decodeWheel(J, buf) {
  const arr = {}; for (const k in J.bin) { const [o, n, c, sc, t] = J.bin[k]; const a = t === 'int16' ? new Int16Array(buf, o, n) : new Uint16Array(buf, o, n); arr[k] = { a, sc }; }
  const f3 = (k, m) => { const { a, sc } = arr[k], r = new Float32Array(a.length); for (let i = 0; i < a.length; i++) r[i] = a[i] * sc * m; return r; };
  const unit = n => { const v = f3(n + '_v', MM), nn = f3(n + '_n', 1), uv = arr[n + '_uv'] ? f3(n + '_uv', 1) : null; return { v, n: nn, uv, f: arr[n + '_f'].a }; };
  const spread = (f, cnt, nv) => { const I = new Uint32Array(f.length * cnt); for (let j = 0; j < cnt; j++) for (let i = 0; i < f.length; i++) I[j * f.length + i] = f[i] + j * nv; return new BufferAttribute(I, 1); }, share = (g, I) => { const f = new BufferGeometry(); for (const a in g.attributes) f.setAttribute(a, g.attributes[a]); f.setIndex(I); return f; };
  // repeat a unit round the axis; aS = v, aU = u, aJ = index
  const ring = (U, cnt, off, jit) => {
    const nv = U.v.length / 3, V = new Float32Array(nv * cnt * 3), N = new Float32Array(nv * cnt * 3), S = new Float32Array(nv * cnt), A = new Float32Array(nv * cnt), I = new Uint32Array(U.f.length * cnt);
    for (let j = 0; j < cnt; j++) { const a = (j + off) * TAU / cnt, c = Math.cos(a), s = Math.sin(a); for (let i = 0; i < nv; i++) { const k = j * nv + i, x = U.v[3 * i], y = U.v[3 * i + 1]; V[3 * k] = x * c - y * s; V[3 * k + 1] = x * s + y * c; V[3 * k + 2] = U.v[3 * i + 2]; const p = U.n[3 * i], q = U.n[3 * i + 1]; N[3 * k] = p * c - q * s; N[3 * k + 1] = p * s + q * c; N[3 * k + 2] = U.n[3 * i + 2]; S[k] = U.uv ? U.uv[2 * i + 1] : 0; A[k] = j + (U.uv ? U.uv[2 * i] : 0); } for (let i = 0; i < U.f.length; i++) I[j * U.f.length + i] = U.f[i] + j * nv; }
    const g = make(V, N, S, I); g.setAttribute('aU', new BufferAttribute(A, 1)); return g;
  };
  // near: the ride behind the ball, a point stands at most a hundredth of a millimetre off. far: the whole wheel across the room
  const G = { far: {} }, z0 = J.z0, tu = k => k === 'turret', two = (k, g, W) => { G[k] = thin(g, W, .012, tu(k) ? .6 : .15, tu(k) ? 2 : 1); G.far[k] = thin(g, W, .06, tu(k) ? 2 : .15, tu(k) ? 2 : 1); };   // lamps are mirrored in it, so the light may be off by a sixth of a degree at most
  const seg = { body: 192, rimwood: 256, track: 256, apron: 256, ring: 256, num: 222, ring2: 222, ring3: 192, cone: 192 };
  for (const k in seg) two(k, lathe(J.prof[k], seg[k]), seg[k] + 1);
  const sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  const tur = lathe(J.prof.turret, 288, (r, zz, th) => { const z = zz - z0; let w = Math.min(1, Math.max(0, (z - 79) / 10)) * Math.min(1, Math.max(0, (118 - z) / 7)); if (!w) return 0; w = w * w * (3 - 2 * w); const k = Math.abs(Math.cos(9 * th)); return -w * 1.75 * (1 - Math.pow(k, .75)) * Math.min(1.1, r / 28); });
  { // where the turret folds inwards the polish never reaches
    const P = J.prof.turret, n = P.length / 2, L = [0], C = []; for (let i = 1; i < n; i++) L[i] = L[i - 1] + Math.hypot(P[2 * i] - P[2 * i - 2], P[2 * i + 1] - P[2 * i - 1]); const at = l => { l = Math.max(0, Math.min(L[n - 1], l)); let i = 1; while (i < n - 1 && L[i] < l) i++; const t = (l - L[i - 1]) / (L[i] - L[i - 1] || 1); return [P[2 * i - 2] + (P[2 * i] - P[2 * i - 2]) * t, P[2 * i - 1] + (P[2 * i + 1] - P[2 * i - 1]) * t]; };
    const g = tur, W = 289, N = g.attributes.normal.array; for (let i = 0; i < n; i++) { let c = 0; for (const d of [.7, 1.6, 3.2]) { const a = at(L[i] - d), b = at(L[i] + d), nr = N[3 * i * W] , nz = N[3 * i * W + 2], q = Math.hypot(nr, nz) || 1; c += (((a[0] + b[0]) / 2 - P[2 * i]) * nr + ((a[1] + b[1]) / 2 - P[2 * i + 1]) * nz) / q / d; } C.push(Math.max(0, Math.min(1, c / 3 * 3.2))); }
    const U = new Float32Array(n * W); for (let i = 0; i < n; i++) U.fill(C[i], i * W, (i + 1) * W); g.setAttribute('aU', new BufferAttribute(U, 1)); two('turret', g, W); }
  const rings = (k, n) => { const U = unit(n), g = G[k] = ring(U, 37, -.5); G.far[k] = share(g, spread(arr[n + '_g'].a, 37, U.v.length / 3)); }; rings('frets', 'fret'); rings('floors', 'floor');
  { // eight ball stops, every other one lies along the circle
    const U = unit('canoe'), A = [326, 113], B = [274, 88], al = Math.atan2(A[1] - B[1], A[0] - B[0]), ca = Math.cos(al), sa = Math.sin(al), nv = U.v.length / 3, V = new Float32Array(nv * 24), N = new Float32Array(nv * 24), S = new Float32Array(nv * 8), I = new Uint32Array(U.f.length * 8), r0 = 300.5 * MM, zz = (B[1] + (300.5 - B[0]) / (A[0] - B[0]) * (A[1] - B[1])) * MM;
    for (let j = 0; j < 8; j++) { const a = j * TAU / 8 + TAU / 16, c = Math.cos(a), s = Math.sin(a); const T = (x, y, z, p) => { if (j & 1) { const t = x; x = -y; y = t; } const X = x * ca - z * sa + (p ? r0 : 0), Z = x * sa + z * ca + (p ? zz : 0); return [X * c - y * s, X * s + y * c, Z]; }; for (let i = 0; i < nv; i++) { V.set(T(U.v[3 * i], U.v[3 * i + 1], U.v[3 * i + 2], 1), 3 * (j * nv + i)); N.set(T(U.n[3 * i], U.n[3 * i + 1], U.n[3 * i + 2], 0), 3 * (j * nv + i)); } for (let i = 0; i < U.f.length; i++) I[j * U.f.length + i] = U.f[i] + j * nv; }
    G.stops = make(V, N, S, I); G.far.stops = share(G.stops, spread(arr.canoe_g.a, 8, nv));
  }
  { // numerals lie on the number ring
    const v = f3('digits_v', MM), n = new Float32Array(v.length), s = new Float32Array(v.length / 3), A = [260.6, 81.9], B = [221.4, 67.6], sl = (A[1] - B[1]) / (A[0] - B[0]), k = Math.hypot(1, sl);
    for (let i = 0; i < s.length; i++) { const r = Math.hypot(v[3 * i], v[3 * i + 1]); n[3 * i] = -sl / k * v[3 * i] / r; n[3 * i + 1] = -sl / k * v[3 * i + 1] / r; n[3 * i + 2] = 1 / k; s[i] = (260.8 - r / MM) / 39.6; }
    G.digits = make(v, n, s, new Uint32Array(arr.digits_f.a)); G.far.digits = share(G.digits, spread(arr.digits_g.a, 1, 0));
  }
  return G;
}
export function sphere(r, a = 96, b = 64) {
  const V = [], N = [], S = [], I = []; for (let i = 0; i <= b; i++) for (let j = 0; j <= a; j++) { const p = Math.PI * i / b, t = TAU * j / a, x = Math.sin(p) * Math.cos(t), y = Math.sin(p) * Math.sin(t), z = Math.cos(p); V.push(x * r, y * r, z * r); N.push(x, y, z); S.push(i / b); if (i < b && j < a) { const k = i * (a + 1) + j; I.push(k, k + a + 1, k + a + 2, k, k + a + 2, k + 1); } }
  return make(new Float32Array(V), new Float32Array(N), new Float32Array(S), new Uint32Array(I));
}
