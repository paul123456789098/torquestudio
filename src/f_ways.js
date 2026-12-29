// Four currencies roll in out of the blur; each of them can be spun with a finger.
import { clamp, lerp, smooth, deg, Spring } from './move.js'; import { piece, Head } from './film.js'; import { Turn } from './hand.js'; import { $, $$, tween, buzz } from './util.js';
export const RATES = [[4.65, 2.84, 4.44, .24], [3.97, 2.49, 4.06, null], [3.14, 1.46, null, null]]; const CUR = ['usd', 'eur', 'gbp', 'chf'], A = 800 / 1512, CX = [.152, .384, .616, .848], EDGE = 68 * deg; /* a coin that is not offered turns its edge to you */
export function ways(X) {
  const { S, F, L, hands } = X, H = new Head(0, 11), N = F.meta('ways')?.n || 60; let P = null, on = false, rest = 0, stay = null; const FROM = [46, 50, 55, 60], C = CUR.map((c, i) => ({ c, i, t: new Turn({ snap: 2 * Math.PI, slow: 1.4, k: 24, c: 7.5 }), e: new Spring(0, 60, .9) }));
  C.forEach(q => hands.add({ hit: (x, y) => { if (!on || H.x < FROM[q.i]) return false; const p = plate(X.y, q.i); return Math.hypot(x - p.x - p.w * CX[q.i], y - p.y - p.h * .478) < p.w * .092; }, down: () => { q.t.down(); stay = X.y; /* the rest of them hurry to their places */ }, move: (dx, dy, dt) => q.t.move(dx / (P.w * .087), dt), brush: dx => { if (H.x > N - 3 && !q.t.drag && !q.e.t) q.t.v = clamp(q.t.v + dx / P.w * 9, -1.8, 1.8); }, up: s => q.t.up(s), tap: () => { q.t.flip(); buzz(); } }));
  const tabs = $$('#tabs button'), num = $$('#rates b'), lis = $$('#rates li'), ab = $$('#about>div'); const pick = k => { tabs.forEach((b, i) => b.setAttribute('aria-selected', i === k)); ab.forEach((e, i) => e.classList.toggle('on', i === k)); RATES[k].forEach((v, i) => { const from = parseFloat(num[i].dataset.v ?? num[i].textContent) || 0; lis[i].classList.toggle('no', v === null); if (v !== null) { num[i].dataset.v = v; tween(520, q => num[i].textContent = lerp(from, v, q).toFixed(2) + '%'); } C[i].e.t = v === null ? 1 : 0; }); X.wake(); }; tabs.forEach((b, i) => b.addEventListener('click', () => pick(i)));
  const plate = (y, i = 0) => L.m ? { ...P, x: (i > 1 ? -1.0775 : -.0776) * L.vw, y: P.r[i >> 1] - y } : { ...P, y: P.y - y };
  return {
    layout() { const y = scrollY, r = $('#band').getBoundingClientRect(), w = L.vw, h = w * A; P = { x: 0, y: r.bottom + y - h, w, h }; const s = $('#ways').getBoundingClientRect(); L.ways = { top: s.top + y, bottom: s.bottom + y }; if (L.m) { const W = 2.155 * w, H = W * A, q = lis.map(e => e.getBoundingClientRect()); P = { x: 0, y: q[0].top + y - .19 * H, w: W, h: H, r: [q[0].top + y - .19 * H, q[2].top + y - .19 * H], e: [q[0].bottom + y, q[2].top + y] }; } },
    tick(dt, t, y) {
      const p = plate(y), v = L.vh; on = p.y < v && p.y + p.h > 0; this.on = L.ways.top - y < v && L.ways.bottom - y > 0; if (p.y > v * 1.6 || p.y + p.h < -v * .6) return false; const u = L.m ? clamp((v * .80 - p.y) / (v * .50)) : clamp((v * .86 - p.y) / (v * .80 - Math.max(0, v - p.h))); if (stay !== null && (Math.abs(y - stay) > 60 || u >= 1)) stay = null; H.t = stay === null ? u * (N - 1) : N - 1; let busy = H.step(dt); for (const q of C) { const a = q.t.step(dt, false), b = q.e.step(dt); if (a || b) busy = true; } rest = busy || H.x < N - 1 ? 0 : rest + dt; return busy || (H.x >= N - 1 && rest < .5);
    },
    draw(y) {
      const R = F.reel('ways'), f = R && (R.hold(H.x), R.at(H.x)), w = F.off || H.x > N - 6 ? F.still('ways') : null, a = smooth(rest, .05, .30), T = L.ways.top - y, B = L.ways.bottom - y;
      for (let r = 0; r < (L.m ? 2 : 1); r++) {
        const p = plate(y, r * 2), t = L.m && r ? P.e[1] - y : T, b = L.m && !r ? P.e[1] - y : B, up = Math.max(0, p.y - t), down = Math.max(0, b - p.y - p.h); S.clip(t, b); if (f) S.drawFilm(f, p, { v: H.blur, up, down }); if (w && (a > 0 || !f)) S.drawStill(w, p, { alpha: f ? a : 1, up, down });
        if (H.x > N - 3) for (const q of C) { if (L.m && q.i >> 1 !== r) continue; const u = q.t.u + q.e.x * EDGE; if (Math.abs(u) < 1e-3 && !q.t.v) continue; const k = F.reel('spin_' + q.c, { keep: 17 }); if (!k) continue; const x = ((u / (2 * Math.PI) * k.n) % k.n + k.n) % k.n; k.hold(x); const g = k.at(x); if (g) S.drawFilm(g, piece(p, k.r), { plate: p, v: Math.abs(q.t.v) / (2 * Math.PI) * k.n / 64, fe: [.05, .05, .05, .05] }); }
      }
    }
  };
}
