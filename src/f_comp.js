// Clients engraved on a drum. It jumps from one to the next, a hand can roll it.
import { clamp, lerp, Spring } from './move.js'; import { cover } from './film.js'; import { $, $$, buzz } from './util.js';
const NAMES = ['Pennylane', 'Malt', 'Bpifrance', 'Solana', 'Fleet', 'AMI Labs', 'Indy', 'SideCare', 'Jump', 'Harmattan AI'], A = 900 / 1512, M = NAMES.length, FACE = .146;
export function comp(X) {
  const { S, F, L, hands } = X; let P = null, on = false, held = false, off = 0, idx = 0, ty = 0, v = 0, rest = 0; const pos = new Spring(0, 150, .62); const next = d => { off += d; buzz(); X.wake(); }; $$('#wn button').forEach((b, i) => b.addEventListener('click', () => next(i ? 1 : -1))); $('#drum').setAttribute('aria-label', NAMES.join(', '));
  hands.add({ hit: (x, y) => on && y > ty + P.y + P.h * .30 && y < Math.min(L.vh, L.say - X.y), down: () => { held = true; pos.v = 0; }, move: (dx, dy, dt) => { const d = dy / (P.w * FACE); pos.x += d; pos.t = pos.x; pos.v = lerp(pos.v, d / dt, .4); }, up: () => { held = false; off = Math.round(pos.x + clamp(pos.v * .16, -2, 2)) - idx; }, tap: () => next(1) });
  return {
    layout() { const y = scrollY, r = $('#drum').getBoundingClientRect(), s = $('.say').getBoundingClientRect(); L.drum = { top: r.top + y, bottom: r.bottom + y, h: r.height }; L.say = s.top + y; P = cover(0, 0, L.vw, L.m ? r.height : Math.max(L.vh, r.height), A, .5, .72); },
    tick(dt, t, y) { const D = L.drum, vh = L.vh; on = this.on = D.top - y < vh && D.bottom - y > 0; if (!on) { off = 0; return false; } ty = L.m ? D.top - y : Math.max(0, D.top - y); const u = clamp((y - (D.top - vh * .55)) / (vh * 1.15)), i = Math.min(5, Math.floor(u * 6)); if (i !== idx) { idx = i; if (!held) off = Math.round(off); } if (!held) pos.t = idx + off; const o = pos.x, b = held || pos.step(dt); v = held ? pos.v : (pos.x - o) / dt; rest = b ? 0 : rest + dt; return b || rest < .4; },
    draw(y) { const p = { ...P, y: P.y + ty }, R = F.reel('drum'); S.clip(L.drum.top - y, Math.min(L.vh + (L.m ? 1e4 : 0), L.drum.bottom - y)); if (!R) { S.drawStill(F.still('drum'), p); return; } const n = R.n, x = ((pos.x * n / M) % n + n) % n; R.hold(x); const f = R.at(x); if (f) S.drawFilm(f, p, { v: Math.abs(v) * n / M / 64 }); else S.drawStill(F.still('drum'), p); }
  };
}
