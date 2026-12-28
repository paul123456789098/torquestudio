// First screen, the working week and the shelf: one coin goes through all three.
import { Spring, clamp, lerp, smooth, ease, outC, deg } from './engine.js'; import { Coin } from './coin.js'; import { Turn } from './hand.js'; import { $, $$, tween, buzz } from './util.js';
export const RATES = [[4.65, 2.84, 4.44, .24], [3.97, 2.49, 4.06, null], [3.14, 1.46, null, null]]; const CUR = ['usd', 'eur', 'gbp', 'chf'];
export function open(X) {
  const { L, hands } = X; const flip = t => { if (L.m) { t.flip(); buzz(); } }; const main = new Coin(X, 'eur', { z: 6 }); const T = new Turn(); const px = new Spring(0, 40), py = new Spring(0, 40), day = new Spring(0, 420, .62); let lastY = 0, d0 = -1; const li = $$('#days li');
  hands.add({ hit: (x, y) => main.hit(x, y), down: () => T.down(), move: (dx, dy, dt) => T.move(dx / main.s.R, dt), up: s => T.up(s), tap: () => flip(T) });
  // the three neighbours on the shelf
  const side = [0, 2, 3].map(i => { const c = new Coin(X, CUR[i], { z: 5 }), t = new Turn(); hands.add({ hit: (x, y) => c.hit(x, y), down: () => t.down(), move: (dx, dy, dt) => t.move(dx / c.s.R, dt), up: s => t.up(s), tap: () => flip(t) }); return { i, c, t, e: new Spring(0, 60, .9) }; }); const mainEdge = new Spring(0, 60, .9);
  const REST = -11 * deg; let prod = 0; const col = i => L.g + (L.vw - 2 * L.g) * (i + .5) / 4;
  // product switch: a coin that is not offered turns its edge to you
  const tabs = $$('#tabs button'), num = $$('#rates b'), lis = $$('#rates li'), ab = $$('#about>div'); const pick = k => { prod = k; tabs.forEach((b, i) => { b.setAttribute('aria-selected', i === k); }); ab.forEach((e, i) => e.classList.toggle('on', i === k)); RATES[k].forEach((v, i) => { const from = parseFloat(num[i].dataset.v ?? num[i].textContent) || 0; lis[i].classList.toggle('no', v === null); if (v !== null) { num[i].dataset.v = v; tween(520, q => num[i].textContent = lerp(from, v, q).toFixed(2) + '%'); } const e = v === null ? 1 : 0; if (i === 1) mainEdge.t = e; else side.find(s => s.i === i).e.t = e; }); X.wake(); }; tabs.forEach((b, i) => b.addEventListener('click', () => pick(i)));
  // ---- phone: every place has its own coin, days are chosen with a finger ----
  let P = null; const wkA = $('#wkA'), DAY = 77.8082; const phone = () => { if (P) return P; const mk = o => { const c = new Coin(X, 'eur', { z: 5, ...o }), t = new Turn(); hands.add({ hit: (x, y) => c.hit(x, y), down: () => t.down(), move: (dx, dy, dt) => t.move(dx / c.s.R, dt), up: s => t.up(s), tap: () => flip(t) }); return { c, t }; }; P = { wk: mk(), eu: mk(), on: [0, 0], roll: [new Spring(0, 15, 1), new Spring(0, 15, 1)], day: 0, run: 0, at: 0 }; return P; };
  let shown = DAY; const setDay = i => { const p = phone(); p.day = i; day.t = i; li.forEach((e, k) => { e.className = k === i ? 'on' : k < i ? 'was' : ''; }); const a = shown, b = shown = DAY * (i + 1); tween(320, q => { wkA.textContent = '€' + lerp(a, b, q).toFixed(2); }); X.wake(); };
  li.forEach((e, i) => e.addEventListener('click', () => { if (!L.m) return; phone().run = 3; setDay(i); buzz(); }));
  let nudge = 0; const mtick = (dt, y) => {
    const { vh, vw } = L, p = phone(); let busy = false;
    // it gives a small turn once, so that the hand wants to try
    if (nudge < 1.3 && main.s.tex) { nudge = T.drag || y > 60 ? 9 : nudge + dt; busy = true; if (nudge >= 1.3 && nudge < 9) T.v = -2.6; }
    { const R = L.R1, cy = L.spot - y, on = L.near(cy - R * 2, cy + R * 2); main.s.visible = on; if (on) { const b = T.step(dt, false), q = clamp(y / (L.spot - R * .9)); if (main.set({ x: vw / 2, y: cy, R, yaw: lerp(-20, 197, smooth(q, .05, .86)) * deg + T.u }, dt) || b) busy = true; } }
    { const R = L.R2, cy = L.wkc - y, on = L.near(cy - R * 2, cy + R * 2), { c, t } = p.wk; c.s.visible = on; if (on) { const b = t.step(dt, false), m = day.step(dt); c.m.day = day.x; const q = clamp((vh * 1.05 - cy) / (vh * .52)); if (c.set({ x: vw / 2, y: cy, R, yaw: (194 - 76 * (1 - smooth(q))) * deg + t.u }, dt) || b || m) busy = true;
        // the week runs through once by itself, then it belongs to the finger
        if (p.run === 0 && cy < vh * .66 && cy > vh * .1) { p.run = 1; p.at = .55; } if (p.run === 1) { busy = true; p.at -= dt; if (p.at < 0) { p.at = .30; if (p.day < 6) setDay(p.day + 1); else p.run = 2; } } } }
    // two shelves, two coins roll in on each
    const R = L.R3, all = [{ i: 0, c: side[0].c, t: side[0].t, e: side[0].e }, { i: 1, c: p.eu.c, t: p.eu.t, e: mainEdge }, { i: 2, c: side[1].c, t: side[1].t, e: side[1].e }, { i: 3, c: side[2].c, t: side[2].t, e: side[2].e }];
    for (let r = 0; r < 2; r++) { const sy = L.shelf[r] - y, on = L.near(sy - R * 2.4, sy + R), s = p.roll[r]; if (sy < vh * .90) s.t = 1; if (sy < 0) { s.x = 1; s.v = 0; } if (on && s.step(dt)) busy = true; for (const a of all.slice(r * 2, r * 2 + 2)) { const c = a.c; c.s.visible = on; const g = a.e.step(dt), b = a.t.step(dt, false); if (!on) continue; const left = a.i % 2 === 0, off = (1 - s.x) * (left ? -1 : 1) * (vw / 4 + R * 2.1); if (c.set({ x: L.col[a.i % 2] + off, y: sy - R, R, yaw: REST + a.t.u + a.e.x * 101 * deg, roll: -off / R }, dt) || g || b) busy = true; } }
    lastY = y; return busy;
  };
  return {
    sprites: [main.s, ...side.map(s => s.c.s)],
    layout() { const r = $('#week').getBoundingClientRect(), y = scrollY; L.week = { top: r.top + y, bottom: r.bottom + y }; const h = $('#hero').getBoundingClientRect(); L.heroB = h.bottom + y; const o = $('#spot').getBoundingClientRect(); L.spot = o.top + o.height / 2 + y; L.days = li.map(e => { const q = e.getBoundingClientRect(); return q.top + y + q.height / 2; }); L.rowH = li[0].getBoundingClientRect().height; L.slab = $('#slab').getBoundingClientRect().top + y + 14; const b = $('#ways').getBoundingClientRect(); L.ways = { top: b.top + y, bottom: b.bottom + y }; if (L.m) { const v = L.vw; L.R1 = Math.min(230, v * .31, L.vh * .36); L.R2 = Math.min(290, v * .38, L.vh * .42); L.R3 = Math.min(230, v * .34) / 2; L.wkc = wkA.getBoundingClientRect().top + y - 30 - L.R2; const q = lis.map(e => e.getBoundingClientRect()); L.shelf = [q[0].top + y + L.R3 * 2 + 19, q[2].top + y + L.R3 * 2 + 19]; L.col = [q[0].left + q[0].width / 2, q[1].left + q[1].width / 2]; d0 = -1; if (!P) { phone(); setDay(0); } } else if (P) { P.wk.c.s.visible = P.eu.c.s.visible = false; } },
    tick(dt, t, y) {
      if (L.m) return mtick(dt, y); const { vh, vw } = L; if (y > L.ways.bottom + vh * .5) { for (const s of [main, ...side.map(q => q.c)]) if (s.s.visible) { s.s.visible = false; } return false; } main.s.visible = true;
      const m = L.m, R0 = m ? Math.min(vh * .17, vw * .34) : Math.min(vh * .290, vw * .164), R1 = m ? vw * .182 : Math.min(vh * .43, vw * .232), R2 = Math.min(vw * (m ? .106 : .099), vh * .185);
      const a = clamp(y / (L.week.top + 240 - vh * .42)), k = ease(a, .02, .96); const heroY = m ? L.spot : L.heroB - R0 - 34, yPin = vh * .515; const x1 = m ? vw - L.g * .6 - R1 : vw * .735;
      let P = { x: lerp(vw / 2, x1, k), y: lerp(heroY - y, yPin, smooth(a, 0, .8)), R: lerp(R0, R1, k), yaw: lerp(-20, 194, ease(a, 0, .92)) * deg, roll: 0 };
      // from the week down to the shelf
      const way = vh * (m ? .62 : 1.06), y1 = L.slab - vh * .73, y0 = y1 - way, u = clamp((y - y0) / (y1 - y0)), sy = L.slab - y; const uc = clamp(1 - (vh * .95 - vh * .73) / way); // the moment the shelf reaches the coin
      const xc = lerp(x1, col(1), .30); if (u > 0) { const q = smooth(u, 0, uc), w = outC(u, uc, 1); const R = lerp(R1, R2, q); const x = u < uc ? lerp(x1, xc, q) : lerp(xc, col(1), w); const bot = u < uc ? lerp(yPin + R1, vh * .95, q) : sy; const r0 = (xc - col(1)) / R2; P = { x, y: Math.min(bot, sy) - R, R, yaw: lerp(194 * deg, 360 * deg + REST, smooth(u, 0, uc)), roll: u < uc ? -r0 * q * 1.0 - (1 - q) * 0 : -(x - col(1)) / R2 }; }
      const moving = Math.abs(y - lastY) > .5; const b1 = T.step(dt, moving && !T.drag); const m1 = px.step(dt), m2 = py.step(dt), me = mainEdge.step(dt);
      px.t = main.s.on && hands.x > -1e3 ? clamp((hands.x - P.x) / vw, -.6, .6) * .20 : 0; py.t = main.s.on && hands.x > -1e3 ? clamp((hands.y - P.y) / vh, -.6, .6) * (u > .5 ? 0 : .09) : 0;
      P.yaw += T.u + px.x + mainEdge.x * 101 * deg * smooth(u, .9, 1); P.tilt = py.x;
      // the day under the index follows the row in the middle of the screen
      const mid = y + vh * .56; let d = 0; for (let i = 0; i < 7; i++) if (mid > L.days[i] - L.rowH / 2) d = i; if (d !== d0) { d0 = d; day.t = d; li.forEach((e, i) => { e.className = i === d ? 'on' : i < d ? 'was' : ''; }); } const md = day.step(dt); main.m.day = day.x;
      const run = main.set(P, dt); let busy = run || b1 || m1 || m2 || md || me;
      // wheels coming in on the shelf
      const on = sy < vh * 1.3; for (const s of side) { const c = s.c; c.s.visible = on; if (!on) continue; const from = s.i === 0 ? -(col(0) + R2 * 1.7) : vw - col(s.i) + R2 * 1.7, e = outC(u, uc - .03 + (s.i === 3 ? .0 : .02), .985 + (s.i === 2 ? .015 : 0)); const off = from * (1 - e); const b = s.t.step(dt, moving && !s.t.drag), g = s.e.step(dt); const rr = c.set({ x: col(s.i) + off, y: sy - R2, R: R2, yaw: REST + s.t.u + s.e.x * 101 * deg, roll: -off / R2 }, dt); if (b || g || rr) busy = true; }
      lastY = y; return busy || moving;
    }
  };
}
