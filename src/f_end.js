// The coin spins down and lies still; under it the name in steel, lit by whoever comes near.
import { clamp, lerp, smooth } from './move.js'; import { cover, piece, Head } from './film.js'; import { $, buzz } from './util.js';
export function fin(X) {
  const { S, F, L, hands } = X, A = 827 / 1512, N = 95, SEC = 3.7; let P = null, on = false, x = 0, go = false, v = 0, rest = 0; const again = () => { x = 0; go = true; buzz(); X.wake(); };
  hands.add({ hit: (px, py) => { if (!on) return false; const p = P(X.y), u = (px - p.x) / p.w, w = (py - p.y) / p.h; return u > .30 && u < .70 && w > .42 && w < .94; }, down: () => {}, move: () => {}, up: (s, lost) => { if (!lost) again(); } });
  return {
    layout() { const y = scrollY, r = $('#fin').getBoundingClientRect(), t = r.top + y; L.fin = { top: t, bottom: r.bottom + y, h: r.height }; const q = cover(0, 0, L.vw, L.m ? r.height : Math.max(L.vh, r.height), A, .5, .5); P = s => ({ ...q, y: q.y + Math.max(0, t - s) }); if (L.m) { const e = $('#sFin').getBoundingClientRect(), W = L.vw * 2.17, H = W * A, o = e.bottom + y - H; P = s => ({ x: (L.vw - W) / 2, y: o - s, w: W, h: H }); } },
    tick(dt, t, y) { const K = L.fin, vh = L.vh; on = this.on = K.top - y < vh && K.bottom - y > 0; if (!on) { if (K.top - y > vh) { x = 0; go = false; } return false; } if (!go && !x && K.top + K.h * .72 - y < vh * .98) go = true; const o = x; if (go) { x = Math.min(N, x + dt * N / SEC); if (x === N) go = false; } v = (x - o) / dt; rest = x === o ? rest + dt : 0; return x !== o || rest < .4; },
    draw(y) { const p = P(y), R = F.reel('fin'), f = R && (R.hold(x), R.at(x)), w = F.still('fin'), a = x >= N ? 1 - smooth(rest, .02, .30) : 1; S.clip(L.fin.top - y, L.fin.bottom - y); const up = Math.max(0, p.y - L.fin.top + y); if (w) S.drawStill(w, p, { up }); if (f && a > 0) S.drawFilm(f, piece(p, R.r), { plate: p, v: Math.abs(v) / 48, alpha: a, fe: w ? [.05, .05, .05, 0] : undefined }); }
  };
}
export function foot(X) {
  const { S, F, L, hands } = X, A = 560 / 1512, N = 35, H = new Head(0, 6); let P = null, on = false; const C = [0, .006, .035];
  return {
    layout() { const y = scrollY, r = $('#mark').getBoundingClientRect(), k = $('#foot').getBoundingClientRect(); L.foot = { top: k.top + y, bottom: k.bottom + y }; const w = L.vw * (L.m ? 1.16 : 1), h = w * A; P = { x: (L.vw - w) / 2, y: r.top + y, w, h }; },
    tick(dt, t, y) { const K = L.foot, vh = L.vh; on = this.on = K.top - y < vh && K.bottom - y > 0; if (!on) return false; const near = hands.x > -1e3 && hands.y > K.top - y; H.t = N * (near ? clamp(hands.x / L.vw, .02, .98) : lerp(.05, .52, smooth((vh - (K.top - y)) / Math.min(vh * 1.05, K.bottom - K.top)))); return H.step(dt); },
    draw(y) { const K = L.foot, p = { ...P, y: P.y - y }; S.clip(); S.fill({ x: 0, y: K.top - y, w: L.vw, h: L.vh + 2 * (L.pad || 0) + 400 }, C); S.clip(K.top - y, 1e5); const R = F.reel('word'), f = R && (R.hold(H.x), R.at(H.x)); if (f) S.drawFilm(f, p, { fe: [0, 0, 0, .16], grain: .02 }); else S.drawStill(F.still('word'), p, { fe: [0, 0, 0, .16] }); }
  };
}
