// The coin leaves the wall, falls and goes through the slot into the account.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, smooth, ease, outC, deg } from './engine.js'; import { Coin } from './coin.js'; import { Turn } from './hand.js'; import { $, $$, tween, money } from './util.js';
const R0 = [['Interest', 'This week', 1131.42], ['Interest', 'Week of 14 Dec', 7899.56], ['Instant withdrawal', '17 Dec 2026', -340000], ['Deposit', '15 Dec 2026', 1250000], ['Interest', 'Week of 7 Dec', 7277.62], ['Deposit', '9 Dec 2026', 900000], ['Interest', 'Week of 30 Nov', 6998.37], ['Instant withdrawal', '3 Dec 2026', -320000], ['Interest', 'Week of 23 Nov', 6814.03], ['Deposit', '26 Nov 2026', 1200000]]; const END = 14542235.23, INT = 142235.23;
export function dash(X) {
  const { E, L, hands } = X; const plate = E.add(new Sprite({ margin: 1.80, ax: 1, ay: .26, dist: 9, lift: .04, z: 9, visible: false, maxAcc: 24, light: { env: 'front', eye: .3 }, shade: [[3, 7, 8, .42], [5, 16, 20, .20]] })); const g = new THREE.Group(); g.rotation.x = Math.PI / 2; plate.scene.add(g); for (const k in X.props) if (X.props[k].group === 'slot') g.add(new THREE.Mesh(X.props[k].geometry, X.mat(X.props[k])));
  const c = new Coin(X, 'eur', { margin: 1.14, ax: 1, ay: 1, z: 8, shadow: false, dist: 8, lift: .02 }), T = new Turn({ snap: 2 * Math.PI }); hands.add({ hit: (x, y) => c.hit(x, y), down: () => T.down(), move: (dx, dy, dt) => T.move(dx / c.s.R, dt), up: q => T.up(q) });
  // the account
  const box = $('#rows'), balE = $('#bal'), sE = $('#sEur'), si = $('#since em'); const li = R0.map(r => { const e = document.createElement('li'); e.innerHTML = `<i class="${r[0][0] === 'D' ? 'd' : r[2] < 0 ? 'w' : 'n'}"></i><b>${r[0]}</b><span>${r[1]}</span><em class="${r[2] > 0 ? 'p' : ''}">${(r[2] > 0 ? '+' : '') + money(r[2])}</em>`; box.appendChild(e); return e; }); let extra = [], shown = -1; let cur = 0, ci = 0;
  const place = () => { const H = L.row || 52; let k = 0; const all = [...extra, ...li.slice(3 - shown + 1)]; for (const e of li) if (!all.includes(e)) e.classList.remove('in'); for (const e of all) { e.style.transform = `translate3d(0,${k * H}px,0)`; e.classList.toggle('in', k < 10); k++; } };
  const goto = (b, i) => { const a = cur, a2 = ci; cur = b; ci = i; tween(620, q => { balE.textContent = sE.textContent = money(lerp(a, b, q)); si.textContent = '+' + money(lerp(a2, i, q)); }); }; let add = 0;
  const rows = n => { if (n === shown) return; const first = shown < 0; shown = n; let b = END, i = INT; for (let k = 0; k < 4 - n; k++) { b -= R0[k][2]; if (R0[k][0] === 'Interest') i -= R0[k][2]; } place(); if (first) { cur = b; ci = i; balE.textContent = sE.textContent = money(b); si.textContent = '+' + money(i); } else goto(b + add, i); };
  const user = (n, v) => { add += v; const e = document.createElement('li'); e.innerHTML = `<i class="${v > 0 ? 'd' : 'w'}"></i><b>${n}</b><span>Today</span><em class="${v > 0 ? 'p' : ''}">${(v > 0 ? '+' : '') + money(v)}</em>`; box.appendChild(e); e.getBoundingClientRect(); extra.unshift(e); if (extra.length > 6) extra.pop().remove(); place(); goto(cur + v, ci); };
  { const W = [[8, '23 Nov'], [6, '30 Nov'], [4, '7 Dec'], [1, '14 Dec'], [0, 'This week']]; $('#wk').innerHTML = W.map(([i, n]) => `<div><em>+${money(R0[i][2])}</em><i style="--h:${(R0[i][2] / 7899.56).toFixed(3)}"></i>${n}</div>`).join(''); }
  // height of the coin over the slot, in radii: 0 stands on it, -2.1 is inside
  let hu = -2.12, hv = 0, mode = 'in', out = false; const drop = () => { if (mode !== 'in') return; mode = 'fall'; hu = out ? hu : 2.6; hv = 0; out = false; X.wake(); }, pop = () => { if (mode !== 'in') { return; } if (out) return; mode = 'pop'; out = true; X.wake(); };
  $('#dep').addEventListener('click', () => { drop(); setTimeout(() => user('Deposit', 100000), 420); }); $('#wit').addEventListener('click', () => { pop(); user('Instant withdrawal', -100000); }); $('#tra').addEventListener('click', () => { const s = $('#subs'); s.classList.remove('nudge'); s.getBoundingClientRect(); s.classList.add('nudge'); });
  $$('#add button').forEach(b => b.addEventListener('click', () => { const k = b.textContent, d = document.createElement('div'); d.innerHTML = `<i></i><span>${{ USD: 'Dollar', GBP: 'Pound', CHF: 'Franc' }[k]} account</span><b class="num">${{ USD: '$', GBP: '£', CHF: 'CHF ' }[k]}0.00</b>`; $('#subs').appendChild(d); b.remove(); }));
  $$('#dash .tb button').forEach(b => b.addEventListener('click', () => { $$('#dash .tb button').forEach(q => q.classList.toggle('on', q === b)); $('#rows').classList.toggle('up', b.textContent === 'Upcoming'); }));
  return {
    sprites: [plate, c.s],
    layout() { const r = $('#app').getBoundingClientRect(), y = scrollY; L.app = { top: r.top + y, h: r.height, left: r.left, w: r.width }; const q = $('#dash').getBoundingClientRect(); L.dashB = q.bottom + y; L.row = Math.max(44, Math.min(54, L.vh * .063)); box.style.height = L.row * 10 + 'px'; if (shown >= 0) place(); },
    tick(dt, t, y) {
      const { vh, vw } = L, lk = X.lock; const sy = L.app.top - y, sx = L.app.left + L.app.w * .80, Rs = Math.min(98, vw * .064); const on = sy > -vh * .6 && lk.docY - y < vh; plate.visible = on && sy < vh * 1.2; plate.R = Rs; plate.x = sx; plate.y = sy; c.s.visible = false;
      // rows come in as the account reaches the visitor
      const n = clamp(Math.floor((y - (L.app.top - vh * .46)) / (vh * .095)) + 1, 0, 4); if (sy < vh * 1.4) rows(n); if (!on) { lk.free = false; return false; }
      let busy = T.step(dt, false); const a = lk.docY - vh * .27, b = L.app.top - vh * .52; const u = clamp((y - a) / (b - a)); lk.free = u > 0 && u <= 1; const from = { x: vw / 2, y: lk.docY - y, R: lk.R };
      if (u > 0) { let P; if (u < 1) { const q = smooth(u, 0, .30), w = clamp((u - .12) / .70), land = .82; const x = lerp(from.x, sx, smooth(u, .10, .74)); const top = sy - Rs * 2.9; let yy = u < land ? lerp(from.y, top, w * w * (3 - 2 * w)) : lerp(top, sy + Rs * 1.12, ((u - land) / (1 - land)) ** 2); const R = lerp(from.R, Rs, smooth(u, .06, .70)); P = { x, y: yy, R, yaw: smooth(u, .12, .80) * 2 * Math.PI, roll: -Math.sin(smooth(u, .06, .82) * Math.PI) * .5 }; mode = 'in'; hu = -2.12; out = false; } else {
          if (mode === 'fall') { hv -= 30 * dt; hu += hv * dt; busy = true; if (hu <= -2.12) { hu = -2.12; mode = 'in'; hv = 0; } } else if (mode === 'pop') { hv += ((-.55 - hu) * 150 - hv * 13) * dt; hu += hv * dt; busy = true; if (Math.abs(hu + .55) < .002 && Math.abs(hv) < .01) { mode = 'in'; hv = 0; } }
          P = { x: sx, y: sy - Rs * (1 + hu), R: Rs, yaw: 0, roll: 0 }; }
        if (P.y - P.R < sy) { c.s.visible = true; c.s.clip = u > .62 ? sy : undefined; P.yaw += T.u; if (c.set(P, dt)) busy = true; } }
      return busy;
    }
  };
}
