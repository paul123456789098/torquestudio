// Small-step XPBD for hanging things: loads, rigid arms with a movable pivot, one-sided cords.
// Units are CSS pixels, y points up, z points from the wall to the viewer.
export const G = 2600;
const IT = 3, VM = 1900;

export class World {
  constructor() {
    this.p = []; this.c = []; this.loads = []; this.arms = []; this.cords = [];
    this.floorY = -Infinity; this.floor = null; this.wind = { x: 0, y: 0, z: 0 }; this.asleep = false; this.still = 0; this.t = 0;
    this.minZ = 24; this.damp = .62; this.vm = VM; this.lev = 0; this.fv = { x: 0, y: 0 }; this.x0 = -Infinity;
  }
  part(x, y, z, m, r = 0) {
    const o = { x, y, z, px: x, py: y, pz: z, vx: 0, vy: 0, vz: 0, w: m > 0 ? 1 / m : 0, m, r, fx: 0, fy: 0, fz: 0, drag: 1 };
    this.p.push(o); return o;
  }
  link(a, b, len, one = false) { const c = { a, b, len, one }; this.c.push(c); return c; }
  wake() { this.asleep = false; this.still = 0; }

  // spec: {arm:len, h, cord, yaw, kids:[l,r]} | {load:name, m, cord, r, off, yaw, s}
  hang(spec, x, y, z, mTop = 0) {
    const root = this.part(x, y, z, mTop); root.fixed = true;
    const tree = this._weigh(spec); this._place(tree, root, x, y, z, 0); return { root, tree };
  }
  _weigh(s) {
    if (s.kids) { s.kids.forEach(k => this._weigh(k)); const a = s.kids[0].W, b = s.kids[1].W; s.W = a + b + .42; s.bal = s.s ?? b / (a + b); }
    else s.W = s.m || 1;
    return s;
  }
  _place(s, from, x, y, z, depth) {
    const cord = s.cord ?? 60;
    if (s.kids) {
      const h = s.h ?? 12, L = s.arm, yaw = s.yaw || 0, cx = Math.cos(yaw), cz = Math.sin(yaw), py = y - cord;
      const P = this.part(x, py, z, 0.12), al = L * s.bal, ar = L - al;
      const A = this.part(x - al * cx, py - h, z - al * cz, .3 * (1 - s.bal)), B = this.part(x + ar * cx, py - h, z + ar * cz, .3 * s.bal);
      const arm = { A, B, P, len: L, h, yaw, s: s.bal, bal: s.bal, spec: s, kY: s.kY ?? 1.7, cY: s.cY ?? .32, mA: s.kids[0].W, mB: s.kids[1].W, depth };
      arm.cAB = this.link(A, B, L); arm.cA = this.link(A, P, Math.hypot(al, h)); arm.cB = this.link(B, P, Math.hypot(ar, h));
      arm.cord = this.cord(from, P, cord, s.thick, s.color); this.arms.push(arm); s.ref = arm;
      this._place(s.kids[0], A, A.x, A.y, A.z, depth + 1); this._place(s.kids[1], B, B.x, B.y, B.z, depth + 1); arm.ka = s.kids[0].ref.cord; arm.kb = s.kids[1].ref.cord;
    } else {
      const off = s.off || 0, py = y - cord - off;
      const o = this.part(x, py, z, s.m || 1, s.r || 0); o.drag = s.drag ?? 1;
      const ld = { p: o, spec: s, off, from, yaw: s.yaw || 0, yawV: 0, yaw0: s.yaw || 0, ky: s.kYaw ?? 1.6, cy: s.cYaw ?? 0.55, tx: 0, tz: 0, up: { x: 0, y: 1, z: 0 }, taut: 1, name: s.load };
      ld.cord = this.cord(from, o, cord + off, s.thick, s.color); ld.cord.off = off; ld.cord.load = ld; this.loads.push(ld); s.ref = ld;
    }
  }
  cord(a, b, len, thick = 1.7, color = 0) { const c = this.link(a, b, len, true); c.thick = thick; c.color = color; this.cords.push(c); return c; }
  setPivot(arm, s) { arm.s = s; const al = arm.len * s, ar = arm.len - al; arm.cA.len = Math.hypot(al, arm.h); arm.cB.len = Math.hypot(ar, arm.h); }

  step(dt) {
    if (this.asleep) return false;
    this.lag = (this.lag || 0) + dt; if (this.lag < .003) return true; dt = Math.min(this.lag, 1 / 30); this.lag = 0; const SUB = Math.max(2, Math.round(dt * 600)), h = dt / SUB, P = this.p, C = this.c, W = this.wind; this.t += dt;
    const damp = Math.exp(-(this.damp + (this.mv0 < 18 ? 1.5 : 0)) * h), n = P.length, FV = this.fv, VM = this.vm;
    for (const a of this.arms) { // torsion spring of every arm back to its drawn direction, scaled by what its ends carry
      if (a.lie >= 1) continue; const dx = a.B.x - a.A.x, dz = a.B.z - a.A.z, l = Math.hypot(dx, dz) || 1, tx = Math.cos(a.yaw), tz = Math.sin(a.yaw), ux = -dz / l, uz = dx / l;
      const held = c => { const b = c.b; if (b.kin) return 0; const x = b.x - c.a.x, y = b.y - c.a.y, z = b.z - c.a.z; return x * x + y * y + z * z > c.len * c.len * .96 ? 1 : 0; }, mA = .15 + held(a.ka) * a.mA, mB = .15 + held(a.kb) * a.mB;
      const ang = Math.atan2(dx * tz - dz * tx, dx * tx + dz * tz), al = a.len * a.s, ar = a.len - al, om = ((a.B.vx - a.A.vx) * ux + (a.B.vz - a.A.vz) * uz) / l, q = a.kY * a.kY * ang - 2 * a.cY * a.kY * om, fA = -q * al * mA, fB = q * ar * mB;
      a.A.fx += ux * fA; a.A.fz += uz * fA; a.B.fx += ux * fB; a.B.fz += uz * fB;
      if (this.lev) { const ti = Math.atan2(a.B.y - a.A.y, l), ot = (a.B.vy - a.A.vy) / a.len, g = this.lev * this.lev * ti + 2 * .45 * this.lev * ot; a.A.fy += g * al * mA; a.B.fy -= g * ar * mB; } // keeps an arm from see-sawing
    }
    for (const L of this.loads) if (L.goal) { const o = L.p, k = 420 * o.m, c = 34 * o.m; o.fx += (L.goal.x - o.x) * k - o.vx * c; o.fy += (L.goal.y - o.y) * k - o.vy * c + G * o.m; o.fz += (L.goal.z - o.z) * k * .4 - o.vz * c; }
    for (let s = 0; s < SUB; s++) {
      if (this.sub) this.sub(h, (s + 1) / SUB);
      for (let i = 0; i < n; i++) {
        const o = P[i]; if (!o.w) { o.px = o.x; o.py = o.y; o.pz = o.z; continue; }
        const d = o.drag * 0.9;
        o.vx += (o.fx * o.w + (W.x - o.vx) * d * (W.on || 0)) * h; o.vy += (-G + o.fy * o.w + W.y * d) * h; o.vz += (o.fz * o.w + (W.z - o.vz) * d * (W.on || 0)) * h;
        o.vx = FV.x + (o.vx - FV.x) * damp; o.vy = FV.y + (o.vy - FV.y) * damp; o.vz *= damp;
        o.px = o.x; o.py = o.y; o.pz = o.z; o.x += o.vx * h; o.y += o.vy * h; o.z += o.vz * h;
      }
      for (let k = 0; k < IT; k++) {
        const rev = k & 1;
        for (let j = 0; j < C.length; j++) {
          const c = C[rev ? C.length - 1 - j : j], a = c.a, b = c.b, dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, l = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6;
          if (c.one && (l <= c.len || b.kin)) continue; const w = a.w + b.w; if (!w) continue;
          const q = (l - c.len) / l / w; a.x += dx * q * a.w; a.y += dy * q * a.w; a.z += dz * q * a.w; b.x -= dx * q * b.w; b.y -= dy * q * b.w; b.z -= dz * q * b.w;
        }
        this._touch();
      }
      for (let i = 0; i < n; i++) { const o = P[i]; if (!o.w) continue; let vx = (o.x - o.px) / h, vy = (o.y - o.py) / h, vz = (o.z - o.pz) / h; const v2 = vx * vx + vy * vy + vz * vz; if (v2 > VM * VM) { const k = VM / Math.sqrt(v2); vx *= k; vy *= k; vz *= k; } o.vx = vx; o.vy = vy; o.vz = vz; }
    }
    let mv = 0; for (let i = 0; i < n; i++) { const o = P[i]; o.fx = o.fy = o.fz = 0; if (o.w) mv = Math.max(mv, Math.abs(o.vx) + Math.abs(o.vy) + Math.abs(o.vz)); }
    for (const L of this.loads) mv = Math.max(mv, this._pose(L, dt));
    this.mv0 = mv; if (mv < 2.6 && !W.on) { this.still += dt; if (this.still > 0.35) { this.asleep = true; for (const o of P) o.vx = o.vy = o.vz = 0; } } else this.still = 0;
    return true;
  }
  _touch() {
    const L = this.loads, f = this.floor;
    for (let i = 0; i < L.length; i++) {
      const a = L[i].p; if (a.z < this.minZ + a.r * 0.5) a.z = this.minZ + a.r * 0.5; if (a.w && a.x - a.r < this.x0) a.x += (this.x0 - a.x + a.r) * .06;
      if (f && a.y - L[i].fr < f.y) { a.y = f.y + L[i].fr; const k = f.mu ?? 0.5; a.x += (a.px - a.x) * k; a.z += (a.pz - a.z) * k; }
      if (!a.r) continue;
      for (let j = i + 1; j < L.length; j++) {
        const b = L[j].p; if (!b.r) continue; const dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, R = (a.r + b.r) * (this.soft ?? 1), d2 = dx * dx + dy * dy + dz * dz;
        if (d2 >= R * R || d2 < 1e-6) continue; const w = a.w + b.w; if (!w) continue; const d = Math.sqrt(d2), q = (d - R) / d / w * 0.5;
        a.x += dx * q * a.w; a.y += dy * q * a.w; a.z += dz * q * a.w; b.x -= dx * q * b.w; b.y -= dy * q * b.w; b.z -= dz * q * b.w;
      }
    }
    if (f) for (const a of this.arms) for (const o of [a.A, a.B, a.P]) if (o.w && o.y < f.y + 6) o.y = f.y + 6;
  }
  // attitude of a load: it hangs along its cord and turns about it on a soft spring
  _pose(L, dt) {
    const o = L.p, s = L.from, dx = s.x - o.x, dy = s.y - o.y, dz = s.z - o.z, l = Math.hypot(dx, dy, dz) || 1, k = 1 - Math.exp(-dt * 26);
    L.taut = l / L.cord.len; const t = L.taut > 0.985 ? 1 : 0, u = L.up;
    const tx = t ? dx / l : 0, ty = t ? dy / l : 1, tz = t ? dz / l : 0; u.x += (tx - u.x) * k; u.y += (ty - u.y) * k; u.z += (tz - u.z) * k;
    const base = L.armYaw ? L.armYaw() : 0; let d = L.yaw - L.yaw0 - base; if (L.wrap) d = Math.atan2(Math.sin(d), Math.cos(d));
    L.yawV += (-d * L.ky * L.ky * 4 - L.yawV * L.cy * 2.2 + (L.tw || 0)) * dt; L.tw = 0; L.yaw += L.yawV * dt; return Math.abs(L.yawV) * 30;
  }
}
