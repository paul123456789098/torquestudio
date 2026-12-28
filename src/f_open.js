// The first film: daylight on a coin, along the words on its edge, round to the movement that counts the days. The page winds it, the hand spins the coin.
import { clamp, lerp, smooth, path, deg, Spring } from './move.js'; import { cover, piece, Head } from './film.js'; import { Turn } from './hand.js'; import { $, $$, tween, buzz } from './util.js';
const N = 104, A = 827 / 1512, WIN = .52, DAY = 77.8082;
export function open(X) {
  const { S, F, L, hands, lenis } = X, T = new Turn({ snap: 2 * Math.PI, slow: 1.35, k: 22, c: 7 }), H = new Head(0, 15), D = new Spring(0, 260, .72); let P0, P, W = null, lit = 0, beat = 0, d0 = -1, calm = 0, rest = 0, dv = 0, on = false; const li = $$('#days li');
  const box = () => ({ x: P.x + P.w * .626, y: P.y + P.h * .545, r: P.w * .209 });
  hands.add({ hit: (x, y) => { if (!on || H.t > 14 || L.m) return false; const b = box(); return Math.hypot(x - b.x, y - b.y) < b.r; }, down: () => { T.down(); }, move: (dx, dy, dt) => T.move(dx / (P.w * .209) * .9, dt), up: s => T.up(s), tap: () => { T.flip(); buzz(); } });
  li.forEach((e, i) => e.addEventListener('click', () => { if (!L.m) lenis.scrollTo(L.days[i] - L.vh * WIN, { duration: .9 }); }));
  return {
    layout() {
      const y = scrollY, r = e => { const q = $(e).getBoundingClientRect(); return { t: q.top + y, b: q.bottom + y }; }, o = r('#open'), f = r('#figs'), w = r('#week'), v = L.vh; L.open = { top: 0, bottom: o.b }; P0 = P = cover(0, 0, L.vw, v, A, .5, .5); L.days = li.map(e => { const q = e.getBoundingClientRect(); return q.top + y + q.height / 2; }); L.rowH = li[0].getBoundingClientRect().height;
      W = path([[0, 0], [v * .38, 21], [f.b - v * .10, 55], [w.t - v, 89], [w.t - v * .58, N]]); L.dark = f.b;
    },
    get dark() { return on && H.x > 62; },
    tick(dt, t, y) {
      const v = L.vh; on = y < L.open.bottom; this.on = on; if (!on) return false; let busy = false;
      if (lit < 1.7) { if (F.still('hero')) lit += dt; busy = true; }
      // the coin has to stand still before the camera goes
      const go = W(y), off = Math.abs(T.u) > .012 || Math.abs(T.v) > .05; if (go > .4) { if (off && !T.drag) { calm = 1; } } if (calm) { const s = 2 * Math.PI, u = ((T.u + Math.PI) % s + s) % s - Math.PI; T.u = u; T.v = 0; T.u *= Math.exp(-dt * 11); if (Math.abs(T.u) < .012) { T.u = 0; calm = 0; } busy = true; } else if (T.step(dt, false)) busy = true;
      H.t = T.u && go > .4 ? 0 : go; if (H.step(dt)) busy = true; if (window.__hold !== undefined) { H.x = H.t = window.__hold; H.v = window.__v || 0; }
      const x = clamp((y + v * WIN - L.days[0]) / L.rowH, 0, 6), i = Math.min(6, Math.floor(x + .5)), q = x - Math.floor(x); D.t = H.x >= N ? Math.floor(x) + smooth(q, .30, .70) : 0; const o = D.x; if (D.step(dt)) busy = true; dv = (D.x - o) * 6 / dt; const k = H.x > N * .9 ? i : -1; if (k !== d0) { d0 = k; li.forEach((e, n) => { e.className = n === k ? 'on' : n < k ? 'was' : ''; }); }
      if (H.x >= N) { beat += dt; busy = true; } else beat = 0; rest = busy && !(H.x >= N && Math.abs(dv) < .2) ? 0 : rest + dt; if (rest < .5) busy = true; return busy;
    },
    draw(y) {
      const end = L.open.bottom - y, up = L.m ? 0 : Math.round(L.vh * .038 * (1 - smooth(y, 0, L.vh * .30))), P = { ...P0, y: P0.y + up }; S.clip(0, Math.min(L.vh, end)); const x = H.x, h = F.still('hero'), ev = lit < 1.7 ? lerp(-9.5, -1, 1 - Math.pow(1 - clamp(lit / 1.6), 2.2)) : -1; 
      if (x < N) { const R = F.reel('take'), f = R && (R.hold(x), R.at(x)); if (x < .02 || !f) S.drawStill(h, P, { ev, grain: .02, up }); else S.drawFilm(f, P, { v: H.blur, up });
        if (x < 1 && lit > .4) { const C = F.reel('turn'); if (C) { const a = T.u / (2 * Math.PI) * C.n; C.hold(((a % C.n) + C.n) % C.n); if (T.u && x < .02) { const g = C.at(((a % C.n) + C.n) % C.n); if (g) S.drawFilm(g, piece(P, C.r), { plate: P, v: Math.abs(T.v) / (2 * Math.PI) * C.n / 64, fe: [.04, 0, .03, 0], grain: .02, up }); } } }
        if (x > 60) F.reel('days'), F.reel('beat'); return; }
      const R = F.reel('days'), d = D.x * 6, g = R && (R.hold(((d % 42) + 42) % 42), R.at(((d % 42) + 42) % 42)), w = F.still('week'), a = smooth(rest, .05, .30); if (g) S.drawFilm(g, P, { v: Math.abs(dv) / 64 }); else if (w) S.drawStill(w, P); else { const Q = F.reel('take'), f = Q && (Q.hold(N - 1), Q.at(N - 1)); if (f) S.drawFilm(f, P); }
      const n = Math.round(D.x), c = n && F.still('day' + n); if (w && a > 0 && g && (!n || c)) { S.drawStill(w, P, { alpha: a }); if (c) S.drawStill(c, piece(P, c.r), { plate: P, alpha: a, fe: [.06, .06, .06, .06] }); }
      const B = F.reel('beat'); if (B) { const b = beat * 21; B.hold(b % B.n); const f = B.at(b % B.n); if (f) S.drawFilm(f, piece(P, B.r), { plate: P, fe: [.05, .05, 0, 0], v: .33, alpha: clamp(beat * 5) }); }
    }
  };
}
