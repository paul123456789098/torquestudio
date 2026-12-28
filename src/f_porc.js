// The mascot. It keeps calm while a hand lies on it, and puts its quills up when it is left alone.
import { clamp, smooth } from './move.js'; import { cover, piece } from './film.js'; import { $, buzz } from './util.js';
const A = 827 / 1512, N = 43, SEC = 1.25;
export function porc(X) {
  const { S, F, L, hands } = X; let P = null, on = false, x = 0, held = false, up = false, v = 0, rest = 0;
  hands.add({ hit: (px, py) => { if (!on) return false; const p = P(X.y); const u = (px - p.x) / p.w, w = (py - p.y) / p.h; return u > .46 && u < .91 && w > .20 && w < .89; }, down: () => { held = true; }, move: () => {}, up: () => { held = false; up = true; buzz(); } });
  return {
    layout() { const y = scrollY, r = $('#terms').getBoundingClientRect(), t = r.top + y; L.terms = { top: t, bottom: r.bottom + y, h: r.height }; const q = cover(0, 0, L.vw, L.m ? r.height : Math.max(L.vh, r.height), A, .62, .5); P = s => ({ ...q, y: q.y + (L.m ? t - s : Math.max(0, t - s)) }); },
    tick(dt, t, y) { const W = L.terms, m = W.top + W.h / 2 - y, v0 = L.vh; on = this.on = W.top - y < v0 && W.bottom - y > 0; if (!on) { if (W.top - y > v0) { up = false; x = 0; } return false; } if (m < v0 * .72) up = true; const o = x; x = held || !up ? Math.max(0, x - dt * 130) : Math.min(N, x + dt * N / SEC); v = (x - o) / dt; rest = x === o ? rest + dt : 0; return x !== o || rest < .4; },
    draw(y) { const p = P(y), R = F.reel('porc'); S.clip(L.terms.top - y, L.terms.bottom - y); const end = x >= N ? 'porc1' : x <= 0 ? 'porc0' : null, f = R && (R.hold(x), R.at(x)), w = end && F.still(end), base = w || F.still('porc0') || F.still('porc1'), a = smooth(rest, .02, .25); if (base) S.drawStill(base, p, {}); if (f && !(w && a >= 1)) S.drawFilm(f, piece(p, R.r), { plate: p, v: Math.abs(v) / 64, fe: base ? [.05, 0, 0, 0] : undefined }); if (w && f && a > 0 && a < 1) S.drawStill(w, p, { alpha: a }); }
  };
}
