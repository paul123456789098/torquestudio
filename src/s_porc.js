// The mascot. Calm on its own; when a hand or a falling coin comes close it puts up its quills.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, smooth, deg } from './engine.js'; import { $ } from './util.js';
// seven blades: where each one is hinged on the back, which way it points, how long it is
const Q = [[.5898, .3885, -.5547, .832, .4517], [.4715, .3157, -.7689, .6394, .6164], [.3231, .2293, -.9224, .3863, .8467], [.1323, .1382, -.9851, .172, .863], [-.0521, .0189, -.9966, -.0819, .8419], [-.2141, -.1454, -.9561, -.2931, .7728], [-.3923, -.3818, -.8487, -.5289, .7161]];
const NONE = { on: false }, FAN = [-17, -8.5, 0, 8.5, 17], N = Q.length * FAN.length;
export function porc(X) {
  const { E, L, hands } = X; const s = E.add(new Sprite({ margin: 1.56, ax: 1, ay: .84, dist: 6.2, lift: .02, z: 10, visible: false, maxAcc: 24, sizeStep: 16, look: new THREE.Vector3(-.12, 0, .03), light: { expo: 1.16 }, shade: [[4, 10, 12, .36], [12, 32, 40, .22]] }));
  const yaw = new THREE.Group(), tl = new THREE.Group(), g = new THREE.Group(); g.rotation.x = Math.PI / 2; tl.add(g); yaw.add(tl); s.scene.add(yaw); const h = X.props['porc.porc'], M = X.mat(h); g.add(new THREE.Mesh(h.geometry, M)); Q.forEach((q, i) => M.uniforms.uQR.value[i].set(q[0], q[1], q[2], q[3]));
  const mk = n => { const p = X.props[n], m = new THREE.InstancedMesh(p.geometry, X.mat(p.mat === 'blue' ? { ...p, mat: 'blueq' } : p), N); m.frustumCulled = false; g.add(m); return m; }; const need = [mk('quill.quills'), mk('quill.blue')];
  const B = Q.map(() => new Spring(0, 210, .30)), wait = Q.map(() => 0), px = new Spring(0, 46), py = new Spring(0, 46); let ly = 0, scare = 0, key = '', met = 0;
  const seg = (x, y, q) => { const t = clamp((x - q[0]) * q[2] + (y - q[1]) * q[3], 0, q[4]); return Math.hypot(x - q[0] - q[2] * t, y - q[1] - q[3] * t); };
  const inside = (x, y) => s.on && Math.abs(x - s.x) < s.R * 1.12 && Math.abs(y - s.y) < s.R * .86;
  hands.add({ hit: inside, down: () => { scare = performance.now() + 620; B.forEach((b, i) => { wait[i] = performance.now() + i * 26; }); }, move: () => {}, up: () => {} });
  const m4 = new THREE.Matrix4(), T = new THREE.Matrix4(), R = new THREE.Matrix4(), S = new THREE.Matrix4(), ax = new THREE.Vector3();
  const place = () => { let k = 0; Q.forEach((q, i) => { const b = B[i].x, a = Math.max(-.12, b) * 27 * deg, open = clamp(b, 0, 1.25); M.uniforms.uQB.value[i] = a; ax.set(q[3], -q[2], 0); const turn = Math.atan2(q[3], q[2]);
      for (const d of FAN) { const e = Math.abs(d) / 17, len = q[4] * (.50 + open * (1.02 - .34 * e)); T.makeTranslation(q[0], q[1], .016 - .006 * e); m4.copy(T).multiply(R.makeRotationAxis(ax, a * (1 + .30 * e))).multiply(R.makeRotationZ(turn + d * deg * open)); m4.multiply(S.makeScale(len / .56, .46, .46)); need[0].setMatrixAt(k, m4); need[1].setMatrixAt(k, m4); k++; } }); need.forEach(n => { n.instanceMatrix.needsUpdate = true; }); }; place();
  return {
    sprites: [s],
    layout() { const r = $('#terms').getBoundingClientRect(), y = scrollY; L.terms = { top: r.top + y, h: r.height }; },
    tick(dt, t, y) {
      const { vh, vw, m } = L, W = L.terms; s.R = m ? Math.min(vw * .36, 270) : Math.min(vw * .192, vh * .365); s.x = m ? vw * .53 : vw * .735; const doc = m ? W.top + W.h - s.R * 1.16 : W.top + W.h * .515; s.y = doc - y; s.visible = m ? L.near(s.y - s.half, s.y + s.half) : s.y > -s.half && s.y < vh + s.half; if (!s.visible) { ly = y; return false; }
      const now = performance.now(); if (m && !met && s.y < vh * .66) { met = 1; scare = now + 1150; B.forEach((b, i) => { wait[i] = now + 160 + i * 60; }); } const near = hands.x > -1e3 && s.on, hx = (hands.x - s.x) / s.R - .12, hy = (s.y - hands.y) / s.R, f = m ? NONE : X.fall, cx = (f.x - s.x) / s.R - .12, cy = (s.y - f.y) / s.R, dy = clamp(y - ly, -80, 80); ly = y; let busy = false;
      B.forEach((b, i) => { const q = Q[i]; let a = 0; if (near) a = 1 - smooth(seg(hx, hy, q), .10, .50); if (f.on) a = Math.max(a, .92 * (1 - smooth(seg(cx, cy, q), f.R / s.R * .7, f.R / s.R + .34))); if (now < scare) { a = now > wait[i] ? 1.18 : a; busy = true; } if (Math.abs(a - b.t) > .004) b.t = a; if (dy) b.v += dy * .010 * (i % 2 ? 1 : .7); if (b.step(dt)) busy = true; });
      px.t = near ? clamp((hands.x - s.x) / vw, -.5, .5) * .34 : 0; py.t = near ? clamp((hands.y - s.y) / vh, -.5, .5) * .22 : 0; if (px.step(dt) | py.step(dt)) busy = true; const k = B.map(b => b.x.toFixed(4)).join() + px.x.toFixed(4) + py.x.toFixed(4) + s.R.toFixed(2); if (k !== key) { key = k; s.pose = k; place(); yaw.rotation.z = px.x; tl.rotation.x = py.x; s.touch(); }
      return busy;
    }
  };
}
