// Four currencies roll in out of the blur; each of them can be spun with a finger.
import { clamp, lerp, smooth, deg, Spring } from './move.js'; import { piece, Head } from './film.js'; import { Turn } from './hand.js'; import { $, $$, tween, buzz } from './util.js';
export const RATES = [[4.65, 2.84, 4.44, .24], [3.97, 2.49, 4.06, null], [3.14, 1.46, null, null]]; const CUR = ['usd', 'eur', 'gbp', 'chf'], A = 800 / 1512, CX = [.152, .384, .616, .848], N = 60, EDGE = 68 * deg; /* a coin that is not offered turns its edge to you */
export function ways(X) {
  const { S, F, L, hands } = X, H = new Head(0, 11); let P = null, on = false, rest = 0; const C = CUR.map((c, i) => ({ c, i, t: new Turn({ snap: 2 * Math.PI, slow: 1.4, k: 24, c: 7.5 }), e: new Spring(0, 60, .9) }));
  C.forEach(q => hands.add({ hit: (x, y) => { if (!on || H.x < N - 4) return false; const p = plate(X.y); return Math.hypot(x - p.x - p.w * CX[q.i], y - p.y - p.h * .478) < p.w * .092; }, down: () => q.t.down(), move: (dx, dy, dt) => q.t.move(dx / (P.w * .087), dt), up: s => q.t.up(s), tap: () => { q.t.flip(); buzz(); } }));
  const tabs = $$('#tabs button'), num = $$('#rates b'), lis = $$('#rates li'), ab = $$('#about>div'); const pick = k => { tabs.forEach((b, i) => b.setAttribute('aria-selected', i === k)); ab.forEach((e, i) => e.classList.toggle('on', i === k)); RATES[k].forEach((v, i) => { const from = parseFloat(num[i].dataset.v ?? num[i].textContent) || 0; lis[i].classList.toggle('no', v === null); if (v !== null) { num[i].dataset.v = v; tween(520, q => num[i].textContent = lerp(from, v, q).toFixed(2) + '%'); } C[i].e.t = v === null ? 1 : 0; }); X.wake(); }; tabs.forEach((b, i) => b.addEventListener('click', () => pick(i)));
  const plate = y => ({ ...P, y: P.y - y });
  return {
    layout() { const y = scrollY, r = $('#band').getBoundingClientRect(), w = L.vw, h = w * A; P = { x: 0, y: r.bottom + y - h, w, h }; const s = $('#ways').getBoundingClientRect(); L.ways = { top: s.top + y, bottom: s.bottom + y }; },
    tick(dt, t, y) {
      const p = plate(y), v = L.vh; on = p.y < v && p.y + p.h > 0; this.on = L.ways.top - y < v && L.ways.bottom - y > 0; if (p.y > v * 1.6 || p.y + p.h < -v * .6) return false; const u = clamp((v * .86 - p.y) / (v * .86 - (v - p.h) * .5 + v * .02)); H.t = u * (N - 1); let busy = H.step(dt); for (const q of C) { const a = q.t.step(dt, false), b = q.e.step(dt); if (a || b) busy = true; } rest = busy || H.x < N - 1 ? 0 : rest + dt; return busy || (H.x >= N - 1 && rest < .5);
    },
    draw(y) {
      const p = plate(y), R = F.reel('ways'), top = L.ways.top - y, up = Math.max(0, p.y - top), down = Math.max(0, L.ways.bottom - y - p.y - p.h); S.clip(top, L.ways.bottom - y); const f = R && (R.hold(H.x), R.at(H.x)), w = H.x > N - 6 ? F.still('ways') : null, a = smooth(rest, .05, .30); if (f) S.drawFilm(f, p, { v: H.blur, up, down }); if (w && (a > 0 || !f)) S.drawStill(w, p, { alpha: f ? a : 1, up, down });
      if (H.x >= N - 1) for (const q of C) { const u = q.t.u + q.e.x * EDGE; if (Math.abs(u) < 1e-3 && !q.t.v) continue; const r = F.reel('spin_' + q.c, { keep: 16 }); if (!r) continue; const x = ((u / (2 * Math.PI) * r.n) % r.n + r.n) % r.n; r.hold(x); const g = r.at(x); if (g) S.drawFilm(g, piece(p, r.r), { plate: p, v: Math.abs(q.t.v) / (2 * Math.PI) * r.n / 64, fe: [.05, .05, .05, .05] }); }
    }
  };
}
