// The wall. Twenty-four quills leave the rim and go into the steel, a few for every word of proof.
import { clamp, smooth } from './move.js'; import { cover, piece } from './film.js'; import { $, $$, buzz } from './util.js';
const A = 827 / 1512, N = 13, SEC = .52, G = [12, 4, 4, 4]; /* quills for each statement: the left half, then three parts of the right */
const PART = i => { const a = ((165 - 15 * i + 540) % 360) - 180; return a > 82 || a < -97 ? 0 : a > 22 ? 1 : a > -38 ? 2 : 3; }, RANK = Array.from({ length: 24 }, (_, i) => { const p = PART(i), a = ((165 - 15 * i + 540) % 360) - 180; return p === 0 ? Math.abs(Math.abs(a) - 180) / 15 * .5 : (p === 1 ? 82 - a : p === 2 ? 22 - a : -38 - a) / 15; });
export function lock(X) {
  const { S, F, L, hands } = X; let P = null, on = false; const g = $$('#lock .gu'), want = [0, 0, 0, 0], T = Array.from({ length: 24 }, () => -1), b = new Float32Array(24), wait = new Float32Array(24); let still = 0, run = 0; /* T: seconds since a quill was let go, below zero it is in the rim */
  const again = p => { for (let i = 0; i < 24; i++) if (p < 0 || PART(i) === p) wait[i] = .22 + (p < 0 ? i * .022 : RANK[i] * .03); buzz(); X.wake(); };
  hands.add({ hit: (x, y) => on && Math.hypot(x - P.x - P.w * .5, y - (P.y + top()) - P.h * .5) < P.h * .43, down: () => {}, move: () => {}, up: () => {}, tap: () => again(-1) }); g.forEach((e, p) => { e.addEventListener('click', () => { want[p] = 1; again(p); }); });
  let ty = 0; const top = () => ty;
  return {
    layout() { const y = scrollY, r = $('#lock').getBoundingClientRect(); L.lock = { top: r.top + y, bottom: r.bottom + y }; P = cover(0, 0, L.vw, Math.max(L.vh, r.height), A, .5, .5); if (L.m) { const q = $('#sLock').getBoundingClientRect(), W = L.vw * 2, H = W * A; P = { x: -L.vw / 2, y: (q.top + q.bottom) / 2 - r.top - H / 2, w: W, h: H }; } },
    tick(dt, t, y) {
      const v = L.vh, K = L.lock; on = this.on = y > K.top - v && y < K.bottom; if (!on) { const far = (K.top - y) / v; if (far > 1) { run = 0; /* what the wall needs comes one by one while the year is still being laid down */ if (far < 3.2) F.fan('lock'); if (far < 2.5) F.still('lock0'); if (far < 1.9) F.still('lock1'); } return false; } ty = L.m ? K.top - y : Math.max(0, K.top - y); const u = 1 - (K.top - y) / v; let busy = false; if (L.m) { if (ty + P.y + P.h / 2 < v * .72) run += dt; else if (ty > v) run = 0; [.05, .45, .80, 1.15].forEach((q, p) => { want[p] = run > q ? 1 : 0; }); if (run > 0 && run < 1.3) busy = true; } else [.60, .74, .86, .97].forEach((q, p) => { want[p] = u > q ? 1 : 0; });
      for (let i = 0; i < 24; i++) { const p = PART(i); if (wait[i] > 0) { wait[i] -= dt; busy = true; b[i] = Math.max(0, b[i] - dt * 70); if (wait[i] <= 0) T[i] = 0; continue; } if (want[p]) { if (T[i] < 0) T[i] = -RANK[i] * .034 - 1e-4 > T[i] ? -RANK[i] * .034 - 1e-4 : T[i]; if (T[i] < SEC) { T[i] += dt; if (T[i] < 0 && T[i] + dt >= 0) T[i] = 1e-3; busy = true; } b[i] = clamp(T[i] / SEC) * N; } else { if (b[i] > 0) { b[i] = Math.max(0, b[i] - dt * 60); busy = true; } T[i] = -9; } }
      g.forEach((e, p) => { if (e._on !== want[p]) { e._on = want[p]; e.classList.toggle('on', !!want[p]); } }); still = busy ? 0 : still + dt; return busy || still < .4;
    },
    draw(y) {
      const K = L.lock, p = { ...P, y: P.y + ty }, o = L.m ? { up: Math.max(0, P.y), down: Math.max(0, K.bottom - K.top - P.y - P.h) } : {}; S.clip(K.top - y, L.m ? K.bottom - y : Math.min(L.vh, K.bottom - y)); const sum = b.reduce((a, q) => a + q, 0), full = sum > N * 24 - .01, none = sum < .01, w0 = F.still('lock0'), w1 = F.still('lock1'); S.drawStill(full ? w1 || w0 : w0 || w1, p, o); if (full || none) return; const a = F.fan('lock'); if (a) { const d = piece(p, a.r); S.drawFan(a, d, { plate: p, b, ax: [.5, .5, d.w, d.h], fe: [.06, 0, .06, 0] }); }
    }
  };
}
