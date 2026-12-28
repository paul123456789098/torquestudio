// The coin rolls over the news, drops to the table, spins and lies down.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, smooth, ease, outC, deg } from './engine.js'; import { TableShadow } from './shadow.js'; import { runMovement } from './coin3d.js'; import { $ } from './util.js';
export function run(X) {
  const { E, L, hands } = X; const s = E.add(new Sprite({ margin: 1.42, ax: .84, ay: 1, look: new THREE.Vector3(0, 0, -.32), dist: 7.6, lift: .065, z: 7, visible: false, maxAcc: 24, sizeStep: 32, light: { env: 'table', expo: 1.05 } })); const root = new THREE.Group(), f = new THREE.Group(), c = X.kit.make('eur'); f.add(c.group); root.add(f); s.scene.add(root); const sd = new TableShadow({ zp: -1, half: 2.8 }); sd.caster(X.proxy, c.group); s.under = sd.layer(1.95, 1.55);
  // the last seconds of a spinning coin, counted backwards from the moment it lies still
  const D = 1 / 240; let S = null; const make = (T, th0, up) => { const n = Math.round(T / D), th = new Float32Array(n + 1), ph = new Float32Array(n + 1), ps = new Float32Array(n + 1); ph[n] = 0; ps[n] = up; for (let i = n; i >= 0; i--) { th[i] = th0 * Math.pow(1 - i / n, .62); if (i < n) { const w = Math.min(46, 7.6 / Math.sqrt(Math.sin(Math.max(th[i], .01)))); ph[i] = ph[i + 1] - w * D; ps[i] = ps[i + 1] + w * Math.cos(th[i]) * D; } } return { T, n, th, ph, ps }; };
  const spin = make(4.4, 80 * deg, 0); const q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), qz = new THREE.Quaternion(), qy = new THREE.Quaternion(), ex = new THREE.Vector3(1, 0, 0), ey = new THREE.Vector3(0, 1, 0), ez = new THREE.Vector3(0, 0, 1), nn = new THREE.Vector3(); const spinQ = (out, tau) => { const i = clamp(tau / D, 0, spin.n), a = Math.floor(i), b = Math.min(spin.n, a + 1), k = i - a, g = r => lerp(r[a], r[b], k); out.setFromAxisAngle(ez, g(spin.ph)).multiply(qy.setFromAxisAngle(ex, g(spin.th))).multiply(qz.setFromAxisAngle(ez, g(spin.ps))); return out; };
  let tau = -1, from = new THREE.Quaternion(), key = '', arm = false; const mv = { t: 0, day: 4, rotor: 0, rv: 0, wind: 0 }; const kick = () => { from.copy(root.quaternion); tau = 0; X.wake(); };
  let sw = 0; hands.add({ hit: (x, y) => s.on && Math.hypot(x - s.x, (y - s.y) * 1.2) < s.R * 1.1, down: () => { sw = 0; }, move: dx => { sw += dx; }, up: (st, lost) => { if (arm && !lost) kick(); } });
  // the pose is ready in q1: put it on the table and draw it
  let busy = false; const lay = (el, er, x, rr, lift, air) => { s.x = x; s.R = rr; s.lift = lift; const w = sd.plane.material.uniforms; w.uX.value.set((el - x) / rr, (er - x) / rr); w.uS.value = .62 * (!air ? 1 : air < .5 ? 1 - smooth(air, 0, .16) : smooth(air, .88, 1)); }; const draw = (dt, el, x, rr, lift) => {
    root.quaternion.copy(q1); nn.set(0, 0, 1).applyQuaternion(q1); const sn = Math.sqrt(Math.max(0, 1 - nn.z * nn.z)); root.position.set(0, 0, -1 + sn + .13 * Math.abs(nn.z));
    const vd = -nn.y * Math.cos(lift) + nn.z * Math.sin(lift); c.front.visible = vd > -.17; c.rear.visible = vd < .17; s.light.expo = lerp(1.05, .74, smooth(-vd, -.05, .25)); if (c.rear.visible && L.seen(s)) { mv.t += dt; runMovement(c, mv); busy = true; s.touch(); }
    const k = q1.x.toFixed(4) + q1.y.toFixed(4) + q1.z.toFixed(4) + q1.w.toFixed(4) + rr.toFixed(2) + lift.toFixed(3) + (el - x).toFixed(1); s.pose = k; if (k !== key) { key = k; s.touch(); } };
  const wheel = roll => { qz.setFromAxisAngle(ez, -13 * deg); q1.copy(qz).multiply(qy.setFromAxisAngle(ex, Math.PI / 2)).multiply(q0.setFromAxisAngle(ez, roll)); }, whirl = dt => { if (X.hold !== undefined) tau = X.hold; if (tau < spin.T && s.on) { tau += dt; busy = true; } spinQ(q0, tau); const k = smooth(tau, 0, .5); q1.copy(from).slerp(q0, k); };
  // ---- phone: along the top of every photo, there and back, and then big on the last screen ----
  let come = 0; const mtick = (dt, y) => {
    const { vh, vw } = L, r = Math.min(66, vw * .09), R = L.R1, cy = L.finC - y, N = [L.n1.t, L.n2.t, L.n3.t]; busy = false; s.visible = false; arm = false;
    if (L.near(cy - R * 1.4, cy + R * 1.4)) { if (!come && cy < vh * .74) come = 1e-4; s.visible = come > 0; if (!come) return false; const T = 1.25; let x = vw / 2; const x0 = vw + R * 1.4; if (come < T) { come = cy < -vh * .2 ? T : come + dt; busy = true; const q = clamp(come / T); x = lerp(x0, vw / 2, 1 - (1 - q) * (1 - q)); } wheel(-(x - x0) / R); if (come >= T) { arm = true; if (tau < 0) { from.copy(q1); tau = 0; } whirl(dt); } s.y = cy; lay(-1e5, 1e5, x, R, .56, 0); draw(dt, -1e5, x, R, .56); return busy; }
    const e = [N[1], N[2], N[2] + Math.min(vh * .72, L.finC - R * 1.4 - L.vh - L.pad + vh * .95 - N[2])]; for (let i = 0; i < 3; i++) { const q = (y + vh * .95 - N[i]) / (e[i] - N[i]); if (q <= 0 || q >= 1) continue; const a = -r * 1.35, b = vw + r * 1.35, x = i === 1 ? lerp(b, a, q) : lerp(a, b, q); s.visible = true; wheel(-(x - (i === 1 ? b : a)) / r); s.y = N[i] - y - r + r * .32 * Math.cos(.065); lay(-1e5, 1e5, x, r, .065, 0); draw(dt, -1e5, x, r, .065); }
    return busy;
  };
  return {
    sprites: [s],
    layout() { const y = scrollY, r = e => { const q = $(e).getBoundingClientRect(); return { l: q.left, r: q.right, t: q.top + y, b: q.bottom + y, h: q.height }; }; L.n1 = r('#n1'); L.n2 = r('#n2'); L.n3 = r('#n3'); L.fin = r('#fin'); L.foot = r('#foot'); if (L.m) { const a = r('#fin h2'), b = r('#fin .fb'); L.finC = (a.b + b.t) / 2; } key = ''; },
    tick(dt, t, y) {
      if (L.m) return mtick(dt, y); const { vh, vw } = L, A = L.n1, B = L.n2, C = L.n3, F = L.fin; const r = Math.min(48, vw * .032), R = Math.min(vh * .262, vw * .158), tab = F.t + F.h * .625;
      // ledge, drop, ledge, drop, and back along the last one; every stretch happens in the middle of the screen
      const a0 = A.t - vh * .84, a1 = A.t - vh * .42, a2 = a1 + vh * .07, a3 = B.t - vh * .27, a4 = C.t - vh * .74, a5 = C.t - vh * .34, a7 = F.t - vh * .10, a6 = a7 - vh * .24; const vis = y > a0 - 40 && y < L.foot.t + 40; s.visible = vis; if (!vis) { tau = -1; arm = false; return false; }
      const gx = Math.min(vw - r - 5, B.r + r + 6), cx = vw / 2, x0 = -r * 1.3, x1 = A.r + r * .3, x2 = B.l + r * .8, x5 = C.l - r * .3, x6 = C.l - r * 2.6; let x, z, rr = r, lift = .065, air = 0; busy = false; const seg = (a, b) => clamp((y - a) / (b - a)); let q, el = -1e5, er = 1e5;
      if (y < a1) { x = lerp(x0, x1, seg(a0, a1)); z = A.t - r; el = A.l; er = A.r; } else if (y < a2) { q = seg(a1, a2); x = lerp(x1, x2, q); z = lerp(A.t, B.t, q * q) - r; air = q; el = q < .5 ? A.l : B.l; er = q < .5 ? A.r : B.r; } else if (y < a3) { x = lerp(x2, B.r, seg(a2, a3)); z = B.t - r; el = B.l; er = B.r; } else if (y < a4) { q = seg(a3, a4); x = lerp(B.r, gx, smooth(q, 0, .3)); z = lerp(B.t, C.t, q * q * .5 + q * .5) - r; air = q; el = q < .5 ? B.l : C.l; er = q < .5 ? B.r : vw; } else if (y < a5) { x = lerp(gx, x5, seg(a4, a5)); z = C.t - r; el = C.l; } else if (y < a6) { q = seg(a5, a6); x = lerp(x5, x6, smooth(q, 0, .4)); z = lerp(C.t, tab, q * q * .5 + q * .5) - r; air = q; el = q < .5 ? C.l : -1e5; } else { const e = smooth(seg(a6, a7)); rr = lerp(r, R, e); x = lerp(x6, cx, e); z = tab - rr * lerp(1, .87, e); lift = lerp(.065, .56, e); }
      const roll = y < a6 ? -(x - x0) / r : -(x6 - x0) / r - (x - x6) / lerp(r, R, .6); arm = y >= a7 - 2; const yf = a7;
      s.y = z - y + rr * .32 * Math.cos(lift); lay(el, er, x, rr, lift, air); wheel(roll);
      if (arm && tau < 0 && y > yf - 2) { from.copy(q1); tau = 0; } if (!arm) tau = -1;
      if (tau >= 0) whirl(dt);
      draw(dt, el, x, rr, lift); return busy;
    }
  };
}
