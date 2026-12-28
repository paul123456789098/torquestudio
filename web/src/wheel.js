import * as T from 'three';
import { decodeWheel, sphere, lathe } from './geo.js';
import { mat, PARTS } from './shade.js';
export const BALL_R = .0105;
const RED = new T.Vector3(.5, .008, .06), BLACK = new T.Vector3(.0062, .0058, .0072), GREEN = new T.Vector3(.006, .165, .085);
export function makeWheel(U, X, J, buf, mode = 0) {
  const G = decodeWheel(J, buf), D = mode ? { MODE: mode } : { TRACE: 1 }, stat = new T.Group(), rot = new T.Group(), root = new T.Group(); root.add(stat, rot);
  const wood = p => mat(U, PARTS.WOOD, { ...D, PART: p }, { tAux: X.aux, tE: [X.Econe, X.Eapron, X.Erim][p] });
  const all = [], add = (g, k, m) => { const o = new T.Mesh(G[k], m); o.lods = [G[k], G.far[k]]; all.push(o); o.name = k; o.frustumCulled = false; g.add(o); return o; };
  const brass = (r, d = {}, b = 0) => mat(U, PARTS.BRASS, { ...D, PART: 9, TURN: '170.', ...d }, { uRough: r, uBrush: b });
  add(stat, 'rimwood', wood(2)); add(stat, 'apron', wood(1)); add(stat, 'track', mat(U, PARTS.LACQ, { ...D, PART: 3 })); add(stat, 'body', mat(U, PARTS.LACQ, { ...D, PART: 4 })); add(stat, 'stops', brass(.09));
  const num = (p, e, d = {}) => mat(U, PARTS.NUM, { ...D, PART: p, ...d }, { tE: e, uRed: RED, uBlack: BLACK, uGreen: GREEN });
  add(rot, 'cone', wood(0)); add(rot, 'turret', brass(.075, { HAS_U: 1, TURN: '1600.' })); const br = brass(.2, { BRUSH: 1 }, .16); add(rot, 'ring', br); add(rot, 'ring2', br); add(rot, 'ring3', brass(.09));
  add(rot, 'num', num(6, X.Enum)); add(rot, 'digits', num(6, X.Enum, { LEAF: 1 })); add(rot, 'floors', num(5, X.Efl, { HAS_U: 1 })); add(rot, 'frets', brass(.12, { FRET: 1 }));
  const ball = new T.Mesh(sphere(BALL_R, 96, 64), mat(U, PARTS.BALL, D)); ball.lods = [ball.geometry, sphere(BALL_R, 32, 20)]; all.push(ball); ball.name = 'ball'; ball.frustumCulled = false; root.add(ball);
  let tris = 0; root.traverse(o => { if (o.geometry) tris += o.geometry.index.count / 3; });
  // 0 next to the ball, 1 the whole wheel from a distance
  return { root, stat, rot, ball, tris, G, lod: i => { for (const o of all) o.geometry = o.lods[i]; } };
}
// padded rail swept round the edge of the table
export function railGeo(hw, n, s, r, k = 40) {
  const P = []; for (const [cx, cy, a] of [[hw - r, n - r, 0], [-(hw - r), n - r, 90], [-(hw - r), s + r, 180], [hw - r, s + r, 270]]) for (let i = 0; i <= k; i++) { const t = (a + 90 * i / k) * Math.PI / 180; P.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); }
  const p0 = [[-.004, -.012], [0, .004], [.004, .014], [.012, .0245], [.024, .0325], [.040, .0365], [.058, .0365], [.075, .0325], [.089, .0225], [.097, .008], [.099, -.010], [.095, -.030], [.082, -.046], [.06, -.054]], prof = [];
  for (let i = 0; i < p0.length - 1; i++) { const a = p0[Math.max(0, i - 1)], b = p0[i], c = p0[i + 1], d = p0[Math.min(p0.length - 1, i + 2)]; for (let j = 0; j < 5; j++) { const t = j / 5, h = q => .5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t * t * t); prof.push([h(0), h(1)]); } } prof.push(p0[p0.length - 1]);
  const m = prof.length, N = P.length, V = [], Q = [], S = [], I = [], U = [], D = [], ac = [0]; let run = 0, all = 0; for (let i = 0; i < N; i++) { const a = P[i], b = P[(i + 1) % N]; all += Math.hypot(b[0] - a[0], b[1] - a[1]); } /* the hide is laid from the far end down both sides, so it stays put however long the table gets */ for (let j = 1; j < m; j++) ac.push(ac[j - 1] + Math.hypot(prof[j][0] - prof[j - 1][0], prof[j][1] - prof[j - 1][1]));
  for (let i = 0; i <= N; i++) { const a = P[(i - 1 + N) % N], b = P[(i + 1) % N], c = P[i % N]; let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty); tx /= l; ty /= l; const nx = ty, ny = -tx; if (i) { const e = P[i - 1]; run += Math.hypot(c[0] - e[0], c[1] - e[1]); }
    for (let j = 0; j < m; j++) { const [u, h] = prof[j], A = prof[Math.max(0, j - 1)], B = prof[Math.min(m - 1, j + 1)]; let du = B[0] - A[0], dh = B[1] - A[1]; const L = Math.hypot(du, dh); du /= L; dh /= L; V.push(c[0] + nx * u, c[1] + ny * u, h); Q.push(-dh * nx, -dh * ny, du); S.push(i >= 3 * (k + 1) ? run - all : run); U.push(ac[j]); D.push(tx, ty); if (i < N && j < m - 1) { const o = i * m + j; I.push(o, o + 1, o + m + 1, o, o + m + 1, o + m); } } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(V, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(Q, 3)); g.setAttribute('aS', new T.Float32BufferAttribute(S, 1)); g.setAttribute('aU', new T.Float32BufferAttribute(U, 1)); g.setAttribute('aT', new T.Float32BufferAttribute(D, 2)); g.setIndex(I); return g;
}
