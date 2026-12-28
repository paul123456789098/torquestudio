// Day and date window: the clients ride on a disc that jumps like a calendar.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp } from './engine.js'; import { $, $$ } from './util.js'; import LOGOS from './logos.json';
const C = [['pennylane', 2024, .40], ['malt', 2026, .40], ['bpifrance', 2025, .42], ['solana', 2026, .37], ['fleet', 2025, .42], ['ami', 2026, .46], ['indy', 2025, .44], ['sidecare', 2024, .33], ['jump', 2024, .44], ['harmattan', 2024, .37]]; const NM = { ami: 'AMI Labs', harmattan: 'Harmattan AI', bpifrance: 'Bpifrance', sidecare: 'SideCare' };
export function comp(X) {
  const { E, L, hands } = X; const mk = (n, w, h) => { const s = E.add(new Sprite({ margin: w / 2 + .30, ax: 1, ay: (h / 2 + .30) / (w / 2 + .30), dist: 34, lift: 0, depth: 3, z: 4, visible: false, maxAcc: 16, light: { env: 'front', eye: .22 }, shade: [[2, 6, 7, .30], [6, 20, 26, .22]] })); const g = new THREE.Group(); g.rotation.x = Math.PI / 2; s.scene.add(g); for (const k in X.props) if (X.props[k].group === n) g.add(new THREE.Mesh(X.props[k].geometry, X.mat(X.props[k]))); return s; }; const A = mk('winA', 10.7, 3.3), B = mk('winB', 2.9, 3.3);
  const disc = $('#disc'), yd = $('#yd'); const li = C.map(([k, yr, w]) => { const o = LOGOS[k], d = document.createElement('div'); d.innerHTML = `<svg viewBox="0 0 ${o.w} ${o.h}" role="img" aria-label="${NM[k] || k[0].toUpperCase() + k.slice(1)}"><path fill-rule="evenodd" d="${o.d}"/></svg>`; disc.appendChild(d); const sv = d.firstChild; sv.style.width = `calc(var(--u)*${(o.w / Math.sqrt(o.w * o.h) * w * 6.3).toFixed(3)})`; const q = document.createElement('b'); q.className = 'num'; q.textContent = yr; yd.appendChild(q); return { d, q }; });
  const pos = new Spring(0, 170, .60); let off = 0, idx = 0, held = 0, last = null; const N = C.length; const inA = (x, y) => { const r = L.wins; if (!r) return false; const yy = y + scrollY; return x > r.l && x < r.l + r.w && yy > r.top && yy < r.top + r.h && A.on; };
  hands.add({ hit: inA, down: () => { held = 1; pos.v = 0; }, move: (dx, dy, dt) => { pos.x -= dx / (L.u * 11.2); pos.t = pos.x; pos.v = lerp(pos.v, -dx / (L.u * 11.2) / dt, .4); }, up: () => { held = 0; const g = Math.round(pos.x + clamp(pos.v * .16, -1, 1)); off = g - idx; pos.t = g; } });
  const step = 36; let su = 0;
  return {
    sprites: [A, B],
    layout() { const r = $('#wins').getBoundingClientRect(), y = scrollY; L.u = r.width / 13.84; L.wins = { l: r.left, w: r.width, h: r.height, top: r.top + y }; },
    tick(dt, t, y) {
      const { vh } = L, W = L.wins; const top = W.top - y, vis = top < vh * 1.05 && top + W.h > -40; A.visible = B.visible = vis; if (!vis) { off = 0; return false; } const u = L.u; if (u !== su) { su = u; const k = clamp(u / 96, .2, 1.4); A.shade = B.shade = [[2 * k, 6 * k, 7 * k, .30], [6 * k, 18 * k, 24 * k, .22]]; } A.R = B.R = u; A.x = W.l + 5.35 * u; B.x = W.l + W.w - 1.45 * u; A.y = B.y = top + W.h / 2;
      const p = clamp((vh * .80 - (top + W.h / 2)) / (vh * .66)); const i = Math.min(N - 1, Math.floor(p * N)); if (i !== idx) { idx = i; off = 0; } if (!held) pos.t = idx + off; const b = held ? true : pos.step(dt);
      if (last !== pos.x) { last = pos.x; li.forEach(({ d, q }, k) => { let a = ((k - pos.x) % N + N * 1.5) % N - N / 2; const v = Math.abs(a) < 1.02; const s = v ? `rotate(${(a * step).toFixed(3)}deg)` : ''; d.style.visibility = q.style.visibility = v ? 'visible' : 'hidden'; if (v) { d.style.transform = s; q.style.transform = s; } }); }
      return b;
    }
  };
}
