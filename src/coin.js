// A standing coin with its own picture on the page.
import * as THREE from 'three'; import { Sprite, deg, clamp } from './engine.js'; import { TableShadow } from './shadow.js'; import { runMovement } from './coin3d.js';
const FACE = { expo: 1.24 }, REAR = { expo: 1.0 };
export class Coin {
  constructor(X, face, o = {}) {
    const { shadow = true, back = true, ...sp } = o; const c = this.c = X.kit.make(face, { back }); this.X = X; this.back = back;
    this.yaw = new THREE.Group(); this.tilt = new THREE.Group(); this.f = new THREE.Group(); this.f.rotation.x = Math.PI / 2; this.f.add(c.group); this.tilt.add(this.f); this.yaw.add(this.tilt);
    const s = this.s = X.E.add(new Sprite({ margin: 1.075, ax: 1, ay: 1, dist: 7.6, lift: .065, visible: false, maxAcc: 24, sizeStep: 32, ...sp })); s.scene.add(this.yaw); this.key = ''; this.m = { t: 0, day: 0, rotor: 0, rv: 0, wind: 0, last: null };
    if (shadow) { const sd = this.sd = new TableShadow({ zp: -1, half: 2.6, ...(o.sh || {}) }); const px = this.px = new THREE.Object3D(); px.rotation.x = Math.PI / 2; this.tilt.add(px); sd.caster(X.proxy, px); s.under = sd.layer(1.95, 1.34); }
  }
  hit(x, y, k = 1.02) { const s = this.s; return s.on && Math.hypot(x - s.x, y - s.y) < s.R * k && (s.clip === undefined || y < s.clip); }
  // p: x, y, R, yaw, tilt, roll. Returns whether the movement is running in view.
  set(p, dt = 0) {
    const s = this.s, c = this.c; s.x = p.x; s.y = p.y; s.R = p.R; if (p.lift !== undefined) s.lift = p.lift; const yw = p.yaw || 0, tl = p.tilt || 0, rl = p.roll || 0; this.yaw.rotation.z = yw; this.tilt.rotation.x = tl; c.group.rotation.z = rl;
    const n = Math.cos(yw) * Math.cos(tl + s.lift); const rear = this.back && n < .17; c.rear.visible = rear; c.front.visible = n > -.17;
    const run = rear && s.on && !document.hidden && !p.stop; if (run) this.run(dt, yw); else this.m.last = null;
    const k = yw.toFixed(4) + tl.toFixed(4) + rl.toFixed(4) + p.R.toFixed(2) + s.lift.toFixed(4) + (p.key || ''); s.pose = k; if (k !== this.key || run) { this.key = k; s.touch(); } s.live = run; if (!s.light || !s.light.env) s.light = rear ? REAR : FACE; return run;
  }
  run(dt, yw) { const m = this.m; m.t += dt; const acc = m.last === null ? 0 : yw - m.last; m.last = yw; m.rv += (-Math.sin(m.rotor) * 34 - m.rv * 1.1) * dt + acc * 7.5; m.rv = clamp(m.rv, -16, 16); m.rotor += m.rv * dt; m.wind += Math.abs(m.rv) * dt * .035 + dt * .012; runMovement(this.c, m); }
}
