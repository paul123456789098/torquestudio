// The first film: daylight on a coin, along the words on its edge, round to the movement that counts the days. The page winds it, the hand spins the coin.
import { clamp, lerp, smooth, path, deg, Spring } from './move.js'; import { cover, piece, Head } from './film.js'; import { Turn } from './hand.js'; import { $, $$, tween, buzz } from './util.js';
const N = 104, A = 827 / 1512, WIN = .52, DAY = 77.8082, IN = 1.05, IT = 2.5; /* the coin turns its face to the visitor while the lamp comes on */
export function open(X) {
  const { S, F, L, hands, lenis } = X, T = new Turn({ snap: 2 * Math.PI, slow: 1.35, k: 22, c: 7 }), H = new Head(0, 15), D = new Spring(0, 260, .72); let P0, P, W = null, lit = 0, beat = 0, d0 = -1, calm = 0, rest = 0, dv = 0, on = false, enter = 0, wait = 0; const li = $$('#days li');
  const rect = e => { const q = $(e).getBoundingClientRect(), y = scrollY; return { t: q.top + y, b: q.bottom + y, h: q.height }; }; const wkA = $('#wkA'); let shown = DAY, mf = null;
  const setDay = i => { li.forEach((e, k) => { e.className = k === i ? 'on' : k < i ? 'was' : ''; }); const a = shown, b = shown = DAY * (i + 1); tween(320, q => { wkA.textContent = '€' + lerp(a, b, q).toFixed(2); }); };
  // phone: the whole coin first, then the film fills the screen, then it leaves room for the week
  const CX = path([[0, .626], [14, .64], [26, .605], [56, .61], [76, .62], [104, .60]]); const mplate = (y, x) => { const M = mf, a = smooth(x, 0, 11), c = clamp((y - M.w0) / M.wh), W1 = Math.max(L.lvh / A, L.vw), W2 = Math.max(M.win * 1.12 / A, L.vw), W = Math.exp(lerp(lerp(Math.log(M.W0), Math.log(W1), a), Math.log(W2), smooth(c))), fx = lerp(lerp(.626, CX(x), a), .585, smooth(c)), fy = lerp(lerp(.52, .5, a), .47, smooth(c)), sy = lerp(lerp(M.cy, L.lvh / 2, a), M.win / 2, smooth(c)); return { x: clamp(L.vw / 2 - fx * W, L.vw - W, 0), y: sy - fy * W * A + L.hold(0, y), w: W, h: W * A }; };
  const box = () => ({ x: P.x + P.w * .626, y: P.y + P.h * .545, r: P.w * .209 });
  hands.add({ hit: (x, y) => { if (!on || H.t > (L.m ? 2 : 14)) return false; const b = box(); return Math.hypot(x - b.x, y - b.y) < b.r; }, down: () => { T.down(); }, move: (dx, dy, dt) => T.move(dx / (P.w * .209) * .9, dt), /* a passing hand moves the air */ brush: dx => { if (!enter && !T.drag && H.x < .5) T.v = clamp(T.v + dx / P.w * 7, -1.5, 1.5); }, up: s => T.up(s), tap: () => { T.flip(); buzz(); } });
  li.forEach((e, i) => e.addEventListener('click', () => { if (L.m) buzz(); lenis.scrollTo(L.m ? mf.s0 + (i + .3) / 6.6 * mf.run : L.days[i] - L.vh * WIN, { duration: L.m ? .5 : .9 }); }));
  return {
    layout() {
      const y = scrollY, r = e => { const q = $(e).getBoundingClientRect(); return { t: q.top + y, b: q.bottom + y }; }, o = r('#open'), f = r('#figs'), w = r('#week'), v = L.vh; L.open = { top: 0, bottom: o.b }; P0 = P = cover(0, 0, L.vw, v, A, .5, .5); L.days = li.map(e => { const q = e.getBoundingClientRect(); return q.top + y + q.height / 2; }); L.rowH = li[0].getBoundingClientRect().height;
      if (L.m) { const sp = rect('#spot'), k = rect('#wkw'), wh = $('#week').offsetHeight, w0 = k.t - v; mf = { cy: (sp.t + sp.b) / 2 - o.t, W0: Math.min(L.vw * 1.86, sp.h * .95 / .421), wh, w0, win: Math.max(v * .34, v - wh), s0: w0 + wh, run: k.h - wh }; L.open.top = o.t; W = path([[0, 0], [v * .10, .5], [v * .50, 11], [v * 1.0, 26], [v * 1.72, 56], [w0, 88], [w0 + wh, N]]); } else W = path([[0, 0], [v * .38, 21], [f.b - v * .10, 55], [w.t - v, 89], [w.t - v * .58, N]]); L.dark = f.b;
    },
    get dark() { return on && H.x > 62; },
    tick(dt, t, y) {
      const v = L.vh; on = y < L.open.bottom; this.on = on; if (!on) return false; let busy = false;
      if (lit < 1.7) { const q = X.calm || F.off || y > 4 ? null : F.reel('turn'), k = q && IN / (2 * Math.PI) * q.n, ok = q && (q.hold(k), q.ready(k)); wait += dt; if (F.still('hero') && (lit || ok || X.calm || F.off || y > 4 || wait > .8)) { if (!lit) { document.documentElement.classList.add('on'); if (ok) { enter = 1e-4; T.u = IN; } } lit += dt; } busy = true; }
      if (enter) { if (T.drag || y > 60) enter = 0; else { enter += dt; const q = Math.min(1, enter / IT), r = 1 - q, u = IN * r * r * r * (1 + 1.5 * q); T.v = (u - T.u) / Math.max(dt, .004); T.u = u; if (q >= 1) T.u = T.v = enter = 0; } busy = true; }
      // the coin has to stand still before the camera goes
      const go = W(y), off = Math.abs(T.u) > .012 || Math.abs(T.v) > .05; if (go > .4) { if (off && !T.drag) { calm = 1; } } if (calm) { const s = 2 * Math.PI, u = ((T.u + Math.PI) % s + s) % s - Math.PI; T.u = u; T.v = 0; T.u *= Math.exp(-dt * 11); if (Math.abs(T.u) < .012) { T.u = 0; calm = 0; } busy = true; } else if (!enter && T.step(dt, false)) busy = true;
      H.t = T.u && go > .4 ? 0 : go; if (H.step(dt)) busy = true; if (window.__hold !== undefined) { H.x = H.t = window.__hold; H.v = window.__v || 0; }
      const x = L.m ? clamp((y - mf.s0) / mf.run * 6.6 - .3, 0, 6) : clamp((y + v * WIN - L.days[0]) / L.rowH, 0, 6), i = Math.min(6, Math.floor(x + .5)), q = x - Math.floor(x); D.t = H.x >= N ? Math.floor(x) + smooth(q, .30, .70) : 0; const o = D.x; if (D.step(dt)) busy = true; dv = (D.x - o) * 6 / dt; const k = H.x > N * .9 ? i : -1; if (k !== d0) { d0 = k; if (L.m) setDay(Math.max(0, k)); else li.forEach((e, n) => { e.className = n === k ? 'on' : n < k ? 'was' : ''; }); }
      if (H.x >= N && !X.calm) { beat += dt; busy = true; } else beat = 0; rest = busy && !(H.x >= N && Math.abs(dv) < .2) ? 0 : rest + dt; if (rest < .5) busy = true; return busy;
    },
    draw(y) {
      const end = L.open.bottom - y; let up = L.m ? 0 : Math.round(clamp(140 - .135 * P0.h - P0.y, 0, Math.max(0, L.vh - 4 - .905 * P0.h - P0.y)) * (1 - smooth(y, 0, L.vh * .32))), down = 0; P = L.m ? mplate(y, H.x) : { ...P0, y: P0.y + up }; if (L.m) { S.clip(-L.pad - 2, end); up = Math.max(0, P.y + L.pad + 2); down = Math.max(0, L.lvh + L.pad - P.y - P.h); if (H.x > 90) down = 0; } else S.clip(0, Math.min(L.vh, end)); const x = H.x, h = F.still('hero'), ev = lit < 1.7 ? lerp(-9.5, -1, 1 - Math.pow(1 - clamp(lit / 1.6), 2.2)) : -1; 
      if (x < N) { const R = F.reel('take'), f = R && (R.hold(x), R.at(x)); if (x < .02 || !f) S.drawStill(h, P, { ev, grain: .02, up, down }); else S.drawFilm(f, P, { v: H.blur, up, down }); if (F.off && x > 40) S.drawStill(F.still('week'), P, { alpha: smooth(x, 40, 70) });
        if (x < 1 && (lit > .4 || enter)) { const C = F.reel('turn'); if (C) { const a = T.u / (2 * Math.PI) * C.n; C.hold(((a % C.n) + C.n) % C.n); if (T.u && x < .02) { const g = C.at(((a % C.n) + C.n) % C.n); if (g) S.drawFilm(g, piece(P, C.r), { plate: P, v: Math.abs(T.v) / (2 * Math.PI) * C.n / 64, fe: [.04, 0, 0, 0], grain: .02, up, ev: ev + 1, alpha: clamp(Math.abs(T.u) / .016) }); } } }
        if (x > 60) F.reel('days'), F.reel('beat'); return; }
      const R = F.reel('days'), d = D.x * 6, g = R && (R.hold(((d % 42) + 42) % 42), R.at(((d % 42) + 42) % 42)), w = F.still('week'), a = smooth(rest, .05, .30); if (g) S.drawFilm(g, P, { v: Math.abs(dv) / 64 }); else if (w) S.drawStill(w, P); else { const Q = F.reel('take'), f = Q && (Q.hold(N - 1), Q.at(N - 1)); if (f) S.drawFilm(f, P); }
      const n = Math.round(D.x), c = n && F.still('day' + n); if (w && a > 0 && g && (!n || c)) { S.drawStill(w, P, { alpha: a }); if (c) S.drawStill(c, piece(P, c.r), { plate: P, alpha: a, fe: [.06, .06, .06, .06] }); }
      const B = F.reel('beat'); if (B) { const b = beat * B.n / 1.143; B.hold(b % B.n); const f = B.at(b % B.n); if (f) S.drawFilm(f, piece(P, B.r), { plate: P, fe: [.05, .05, 0, 0], v: .33, alpha: clamp(beat * 5) }); }
    }
  };
}
