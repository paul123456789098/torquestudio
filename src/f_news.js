// The coin rolls along the top of the pictures, falls to the next one and goes back.
import { clamp, lerp, smooth } from './move.js'; import { $ } from './util.js';
const K = 2.956; /* side of the frame, in radii of the coin */
export function news(X) {
  const { S, F, L, hands } = X; let on = false, x = 0, z = 0, r = 60, roll = 0, v = 0, extra = 0, ev = 0;
  hands.add({ hit: (px, py) => on && Math.hypot(px - x, py + X.y - z) < r, down: () => { ev = 0; }, move: (dx, dy, dt) => { extra += dx / r; ev = lerp(ev, dx / r / dt, .4); }, up: () => {}, tap: () => { ev = 9; } });
  return {
    layout() { const y = scrollY, q = e => { const b = $(e).getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top + y, b: b.bottom + y }; }; L.n1 = q('#n1'); L.n2 = q('#n2'); L.n3 = q('#n3'); L.news = q('#news'); r = L.m ? Math.min(66, L.vw * .09) : Math.min(66, L.vw * .044); },
    tick(dt, t, y) {
      const vh = L.vh, A = L.n1, B = L.n2, C = L.n3, o = roll; let q; const seg = (a, b) => clamp((y - a) / (b - a)); on = false; if (y < L.news.t - vh || y > L.news.b) { this.on = false; return false; }
      if (L.m) { const e = [B.t, C.t, C.t + vh * .8]; [A, B, C].forEach((n, i) => { q = (y + vh * .95 - n.t) / (e[i] - n.t); if (q <= 0 || q >= 1) return; const a = -r * 1.4, b = L.vw + r * 1.4; x = i === 1 ? lerp(b, a, q) : lerp(a, b, q); z = n.t - r; roll = (i === 1 ? x - b : x - a) / r; on = true; }); }
      else { const a0 = A.t - vh * .92, a1 = A.t - vh * .40, a2 = a1 + vh * .11, a3 = B.t - vh * .22, a4 = C.t - vh * .66, a5 = C.t - vh * .06, x0 = -r * 1.5, x1 = A.r, x2 = B.l + r * .9, x3 = L.vw + r * 1.5; on = y > a0 && y < a5;
        if (y < a1) { x = lerp(x0, x1, seg(a0, a1)); z = A.t - r; } else if (y < a2) { q = seg(a1, a2); /* over the corner first, then down */ if (q < .4) { const f = q / .4 * .9; x = x1 + r * Math.sin(f); z = A.t - r * Math.cos(f); } else { q = (q - .4) / .6; x = lerp(x1 + r * .783, x2, q); z = lerp(A.t - r * .622, B.t - r, q * q); } } else if (y < a3) { x = lerp(x2, x3, seg(a2, a3)); z = B.t - r; } else if (y < a4) on = false; else { x = lerp(x3, C.l - r * 2, seg(a4, a5)); z = C.t - r; } roll = (x - x0) / r; }
      this.on = on; if (ev) { extra += ev * dt; ev *= Math.exp(-dt * 1.6); if (Math.abs(ev) < .05) ev = 0; } v = lerp(v, (roll - o) / dt + ev, .5); if (Math.abs(v) < .02) v = 0; return !!ev || v !== 0;
    },
    draw(y) { const R = F.reel('roll', { keep: 17 }); if (!R) return; const n = R.n, a = (roll + extra) / (2 * Math.PI) * n, k = ((a % n) + n) % n; R.hold(k); const f = R.at(k), s = r * K; if (f) S.drawFilm(f, { x: x - s / 2, y: z - y - s / 2, w: s, h: s }, { grain: 0, v: Math.min(Math.abs(v), 40) / (2 * Math.PI) * n / 90 }); }
  };
}
