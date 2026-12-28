// The movement by night. It runs on eight rubies, one for each backer, and a small lamp finds them.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, smooth, deg } from './engine.js'; import { TableShadow } from './shadow.js'; import { runMovement } from './coin3d.js'; import { $, $$ } from './util.js';
const P = [['index', 'Index Ventures', 'Venture capital firm'], ['nea', 'NEA', 'Venture capital firm'], ['revolut', 'Nikolay Storonsky', 'CEO - Revolut'], ['blackstone', 'Lionel Assant', 'Global Co-CIO - Blackstone'], ['wise', 'Harsh Sinha', 'CTO - Wise'], ['alan', 'Jean-Charles Samuelian-Werve', 'CEO - Alan'], ['pennylane', 'Arthur Waller', 'CEO - Pennylane'], ['kyriba', 'Jean-Luc Robert', 'Founder - Kyriba']];
const J = [[.043, .428, .076], [.602, -.012, .076], [.196, -.112, .078], [.330, -.318, .078], [.182, -.436, .078], [.014, -.468, .078], [-.108, -.452, .050], [-.305, -.385, .108]];
export function back(X) {
  const { E, L, hands } = X; const spot = new THREE.Vector4(0, -1, 1, .0), gems = J.map(j => new THREE.Vector4(j[0], j[1], 0, 0)); const s = E.add(new Sprite({ margin: 1.10, ax: 1, ay: .92, dist: 5.4, lift: .02, z: 4, depth: 2.6, visible: false, maxAcc: 8, light: { env: 'dark', eye: 1, spot, gems } }));
  const lay = new THREE.Group(), turn = new THREE.Group(), f = new THREE.Group(), c = X.kit.make('eur'); f.rotation.x = Math.PI / 2; f.rotation.y = 0; f.add(c.group); turn.add(f); lay.add(turn); s.scene.add(lay); c.group.rotation.y = Math.PI; c.front.visible = false;
  const pts = J.map(j => { const o = new THREE.Object3D(); o.position.set(...j); c.rear.add(o); return o; }), wp = J.map(() => new THREE.Vector3()), tmp = new THREE.Vector3(); const mv = { t: 0, day: 0, rotor: .3, rv: 0, wind: 0, amp: 2.35 };
  const bl = $('#bl'); const B = P.map((p, i) => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', p[1]); b.innerHTML = `<img src="${$('#bk-' + p[0]).src}" alt="">`; bl.appendChild(b); b.addEventListener('click', () => { pick = i; hold = performance.now() + 2600; X.wake(); }); return b; }); const tag = $('#tag'), ti = $('#tagi'), tn = $('#tagn'), tr = $('#tagr'); let pick = -1, hold = 0, act = -1, lx = 0; const gx = J.map(() => new Spring(0, 90, .8)); const px = new Spring(0, 60), py = new Spring(0, 60), pz = new Spring(.5, 60), yw = new Spring(0, 30), pow = new Spring(0, 30);
  const set = i => { if (i === act) return; act = i; B.forEach((b, k) => b.classList.toggle('on', k === i)); ti.src = $('#bk-' + P[i][0]).src; tn.textContent = P[i][1]; tr.textContent = P[i][2]; gx.forEach((g, k) => g.t = k === i ? 1 : 0); };
  return {
    sprites: [s],
    layout() { const r = $('#back').getBoundingClientRect(), y = scrollY; L.back = { top: r.top + y, bottom: r.bottom + y }; },
    tick(dt, t, y) {
      const { vh, vw } = L, S = L.back; const pin = y < S.top ? S.top - y : y > S.bottom - vh ? S.bottom - vh - y : 0; const vis = pin < vh * .98 && pin > -vh * .98; s.visible = vis; if (!vis) return false; const R = Math.min(vw * .335, vh * .62); s.R = R; s.x = vw * .575; s.y = pin + vh * .575; s.clip = S.bottom - y; const run = s.on && !document.hidden;
      const p = clamp((y - (S.top - vh * .42)) / (S.bottom - vh * 1.04 - (S.top - vh * .42))); const now = performance.now(); let i = Math.min(7, Math.floor(p * 8)); if (now < hold) i = pick; 
      lay.rotation.x = -50 * deg; const near = hands.x > -1e3 && s.on; yw.t = near ? clamp((hands.x - s.x) / vw, -.5, .5) * .22 : 0; yw.step(dt); turn.rotation.y = 0; turn.rotation.z = (p - .5) * .30 + yw.x; lay.updateMatrixWorld(true); pts.forEach((o, k) => o.getWorldPosition(wp[k]));
      // the lamp: scroll leads it from stone to stone, the hand takes it over
      let T = wp[i]; const moved = Math.abs(y - lx) > .5; lx = y; if (near && !moved && now > hold) { const q = s.cam, k = E.dpr; q.clearViewOffset(); q.updateMatrixWorld(); tmp.set((hands.x * k - s.dx) / s.tw * 2 - 1, 1 - (hands.y * k - s.dy) / s.th * 2, .5).unproject(q).sub(q.position); const n = new THREE.Vector3(0, -Math.cos(50 * deg), Math.sin(50 * deg)); const d = -q.position.dot(n) / tmp.dot(n); const h = tmp.multiplyScalar(d).add(q.position); if (h.length() < 1.02) { let b = 9; wp.forEach((w, k) => { const e = w.distanceTo(h); if (e < b) { b = e; i = k; } }); T = b < .16 ? wp[i] : h; if (b > .5) i = act < 0 ? 0 : act; } }
      set(i); px.t = T.x - .10; py.t = T.y - .30; pz.t = T.z + .34; pow.t = pin < vh * .7 && pin > -vh * .8 ? 1 : 0; px.step(dt); py.step(dt); pz.step(dt); pow.step(dt); spot.set(px.x, py.x, pz.x, .62 * pow.x); gx.forEach((g, k) => { g.step(dt); gems[k].z = g.x * pow.x + .05 * pow.x; });
      if (run) { mv.t += dt; mv.day = 0; mv.rv += (-Math.sin(mv.rotor) * 20 - mv.rv * .8) * dt; mv.rotor += mv.rv * dt; mv.wind += dt * .012; runMovement(c, mv); s.touch(); }
      const w = wp[i], q = tmp.copy(w).project(s.cam); if (s.tw) { const k = E.dpr; const tx = (s.dx + (q.x * .5 + .5) * s.tw) / k, ty = (s.dy + (.5 - q.y * .5) * s.th) / k - pin; tag.style.transform = `translate3d(${clamp(tx + 26, 40, vw - 460).toFixed(1)}px,${clamp(ty - 96, 60, vh - 170).toFixed(1)}px,0)`; }
      return run;
    }
  };
}
