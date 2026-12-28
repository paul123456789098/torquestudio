import * as T from 'three';
import { World } from './phys.js';
import { Cords, Arms, PAL } from './parts.js';
import { make } from './obj.js';
import { peg, pegMetal } from './kit.js';
let BR;
const Y1 = new T.Vector3(0, 1, 0), v1 = new T.Vector3(), qa = new T.Quaternion(), qb = new T.Quaternion();
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t, ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
// One stretch of the wall. Everything inside is in design units (1512 wide), y up from the section's top edge.
export class Sec {
  constructor(c, el, o = {}) {
    this.c = c; this.el = el; this.g = new T.Group(); this.g.visible = false; c.st.scene.add(this.g); this.w = new World(); this.top = 0; this.h = 800; this.p = 0; this.objs = new Map(); this.awake = 0;
    if (o.cords !== 0) { this.cords = new Cords(o.cords || 60); this.g.add(this.cords.mesh); c.st.cast(this.cords.mesh); }
    if (o.arms !== 0) { this.arms = new Arms(o.arms || 16, o.armCol); this.g.add(this.arms.mesh); c.st.cast(this.arms.mesh); }
    this.cc = o.cordCol || PAL[0]; this.cr = o.cordR || 1.25; this.ar = o.armR || 2.7;
  }
  async init() { }
  add(o, cast = true) { this.g.add(o); if (cast) this.c.st.cast(o); return o; }
  async load(L) { const o = await make(L.spec.load, this.lv || 0), s = L.spec.s || 1; o.scale.setScalar(s); this.objs.set(L, o); this.add(o); return o; }
  async loads() { await Promise.all(this.w.loads.filter(L => L.spec.load && !L.spec.own).map(L => this.load(L))); }
  pin(x, y, z) { const m = new T.Mesh(peg(z), BR = BR || pegMetal()); m.position.set(x, y, 0); this.add(m); return m; }
  static off(h, s) { return (h.top || 0) * s; }
  place(L, o) { o.position.set(L.p.x, L.p.y, L.p.z); qa.setFromUnitVectors(Y1, v1.set(L.up.x, L.up.y, L.up.z).normalize()); qb.setFromAxisAngle(Y1, L.yaw); o.quaternion.copy(qa).multiply(qb); if (L.lie > 0) o.quaternion.slerp(L.restQ, L.lie); }
  sync() { // copy the simulation into what is drawn
    const w = this.w; if (this.cords) { this.cords.begin(); for (const c of w.cords) { if (c.hide) continue; const vb = c.load && c.load.vp || c.b; let x = vb.x, y = vb.y, z = vb.z, len = c.len; if (c.off) { const L = c.load; if (L) { const ob = this.objs.get(L); if (ob) qb.copy(ob.quaternion); else qb.setFromUnitVectors(Y1, v1.set(L.up.x, L.up.y, L.up.z).normalize()); v1.set(0, c.off, 0).applyQuaternion(qb); x += v1.x; y += v1.y; z += v1.z; len -= c.off; } } let ax = c.a.x, ay = c.a.y, az = c.a.z; if (c.a.eye) { const e = 4.6 * (w.floor ? clamp((ay - w.floor.y - 8) / 24) : 1); ay -= e; len -= e; } if (c.under) { const [U, f] = c.under; v1.set(0, 10 - f, -5).applyQuaternion(this.objs.get(U).quaternion); const by = U.p.y + v1.y, t = clamp((ay - by) / Math.max(1, ay - y)); ax += (x - ax) * t; ay += (y - ay) * t; az = U.p.z + v1.z; len *= 1 - t; } this.cords.add(ax, ay, az, x, y, z, len, c.thick ? this.cr * c.thick : this.cr, c.col || this.cc, c.plain); } this.extra && this.extra(); this.cords.end(); }
    if (this.arms) { this.arms.begin(); for (const a of w.arms) this.arms.add(a.A, a.B, a.h, a.s, a.r || this.ar, a.col || this.arms.color, a.arch ?? 1, a.P); this.arms.end(); }
  }
  pose() { for (const [L, o] of this.objs) this.place(L, o); }
  layout() { this.g.scale.setScalar(this.c.s); this.g.position.y = -this.top; this.H = (this.hs || this.c.H) / this.c.s; this.W = this.c.W / this.c.s; }
  near(v) { return v + this.c.H > this.top - 260 * this.c.s && v < this.top + this.h + 60; }
  // 0..1 through a pinned stretch, or through the viewport for the rest
  prog() { return this.p; }
  step(dt) { const r = this.w.step(dt); return r; }
  update(dt) { return this.step(dt); }
  // where a point of this section lands on screen, and back
  proj(x, y, z) { const c = this.c, k = c.D / (c.D - z * c.s), ex = c.st.ex, ey = c.st.ey, Y = -this.top + y * c.s + c.v + c.H / 2; return { x: c.W / 2 + ex + (x * c.s - ex) * k, y: c.H / 2 - ey - (Y - ey) * k, k: k * c.s }; }
  unproj(px, py, z) { const c = this.c, k = c.D / (c.D - z * c.s), ex = c.st.ex, ey = c.st.ey; return { x: ((px - c.W / 2 - ex) / k + ex) / c.s, y: ((c.H / 2 - py - ey) / k + ey - c.v - c.H / 2 + this.top) / c.s }; }
  pick(px, py) { let b = null, bd = 1e9; for (const L of this.w.loads) { if (L.nopick) continue; const P = L.vp || L.p, q = this.proj(P.x, P.y, P.z), r = (L.pr || L.p.r || 40) * q.k * 1.08, d = Math.hypot(q.x - px, q.y - py); if (d < r && d / r - L.p.z * .002 < bd) { bd = d / r - L.p.z * .002; b = L; } } return b; }
  breeze(px, py, vx, vy) { let hit = false; for (const L of this.w.loads) { if (L.lie >= 1) continue; const P = L.vp || L.p, q = this.proj(P.x, P.y, P.z), r = (L.p.r || 40) * q.k + 40, d = Math.hypot(q.x - px, q.y - py); if (d < r) { const f = (1 - d / r) * L.p.m * 9; L.p.fx += clamp(vx, -900, 900) * f * .10; L.p.fy += clamp(vy, -900, 900) * f * .04; L.tw = (L.tw || 0) + clamp(vx, -900, 900) * .010 * (1 - d / r); hit = true; } } if (hit) this.w.wake(); return hit; }
  take(L, pt) { L.z0 = L.p.z; L.hx = L.p.x; L.hy0 = L.p.y; const q = this.unproj(pt.x, pt.y, L.p.z); L.gx = L.p.x - q.x; L.gy = L.p.y - q.y; L.goal = { x: L.p.x, y: L.p.y, z: L.p.z }; this.w.wake(); }
  // what is held gives way like something on a string: easily at first, never far from where it hangs
  drag(L, pt, vx) { const q = this.unproj(pt.x, pt.y, L.z0), dx = q.x + L.gx * .6 - L.hx, dy = q.y + L.gy * .6 - L.hy0, d = Math.hypot(dx, dy) || 1, R = this.reach || 180, k = R * (1 - Math.exp(-d / R)) / d; L.goal.x = L.hx + dx * k; L.goal.y = L.hy0 + dy * k; L.goal.z = L.z0 + 30; L.tw = (L.tw || 0) + clamp(vx, -2400, 2400) * .055; this.w.wake(); }
  release(L) { L.goal = null; this.w.wake(); }
  gust(v) { const w = this.w; if (Math.abs(v) < 40) { w.wind.on = 0; return; } const k = 1700 * Math.tanh(v / this.c.s / 1700) * (this.gk || 1), t = w.t; w.wind.on = .55; w.wind.x = k * .055 * Math.sin(t * 2.1); w.wind.z = Math.abs(k) * .02 * Math.sin(t * 1.7 + 1); w.wind.y = k * .10 / (this.gk || 1); for (let i = 0; i < w.loads.length; i++) { const L = w.loads[i]; L.tw = (L.tw || 0) + k * .0011 * Math.sin(i * 2.4 + 1) / Math.sqrt(this.gk || 1); } w.wake(); }
}
