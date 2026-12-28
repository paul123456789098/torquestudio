// a rigid ball on a real wheel: rim, slope, eight stops, turning rotor, thirty-seven separators.
// unit mass, metres and seconds. The rotor turns counter-clockwise, the ball is thrown clockwise.
import { PITCH, NP } from './geo.js';
const A = .0105, G = 9.81, DT = 1 / 2400, IN = .4 * A * A;
export class Track {
  constructor(prof) {   // profiles in mm: which one belongs to the rotor
    const S = []; const add = (P, rot, mu, e) => { for (let i = 0; i < P.length - 2; i += 2) { const s = [P[i] / 1000, P[i + 1] / 1000, P[i + 2] / 1000, P[i + 3] / 1000, rot, mu, e]; if (Math.hypot(s[2] - s[0], s[3] - s[1]) > 1e-6) S.push(s); } };
    add(prof.track, 0, .16, .32); add(prof.apron, 0, .22, .42); add(prof.ring, 1, .2, .45); add(prof.num, 1, .22, .42); add(prof.ring2, 1, .2, .45); add([219.2, 60, 219.0, 55.2, 218.6, 55, 181, 51.6, 180.4, 52], 1, .3, .30); add(prof.ring3, 1, .2, .4); add(prof.cone, 1, .2, .42);
    // turret as radius by height, everything else as height by radius: the last word if a hard knock ever pushes the ball inside
    this.H = new Float32Array(420).fill(-1); for (const s of S) { const a = Math.min(s[0], s[2]), b = Math.max(s[0], s[2]); for (let i = Math.floor(a * 1000); i <= Math.floor(b * 1000) && i < 420; i++) { const t = b - a < 1e-6 ? 1 : Math.min(1, Math.max(0, ((i + .5) / 1000 - s[0]) / (s[2] - s[0]))); const z = s[1] + (s[3] - s[1]) * t; if (z < .13 && z > this.H[i]) this.H[i] = z; } } for (let i = 1; i < 420; i++) if (this.H[i] < 0) this.H[i] = this.H[i - 1];
    this.R = new Float32Array(300); const Q = prof.turret; for (let i = 0; i < Q.length; i += 2) { const k = Math.round(Q[i + 1]); if (k >= 0 && k < 300) this.R[k] = Math.max(this.R[k], Q[i] / 1000); } for (let i = 90; i < 262; i++) if (!this.R[i]) this.R[i] = this.R[i - 1];
    this.bin = []; for (let i = 0; i < 420; i++) { const r = (i + .5) / 1000; this.bin[i] = S.filter(s => Math.min(s[0], s[2]) - .013 < r && Math.max(s[0], s[2]) + .013 > r); }
  }
}
export class Ball {
  constructor(track) { this.t = track; this.p = [0, 0, 0]; this.v = [0, 0, 0]; this.w = [0, 0, 0]; this.q = [0, 0, 0, 1]; this.rot = 0; this.spin = 0; this.time = 0; this.rest = false; this.pocket = -1; this.hits = 0; this.phase = 0; this.drag = .10; this.rim = .10; this.roll = .010; this.acc = 0; this.lock = null; }
  // put the ball into the groove at angle a with clockwise speed (rad/s)
  launch(a, speed, rot, spin) { const r = .3395; this.p = [r * Math.cos(a), r * Math.sin(a), .1300]; const s = speed * r; this.v = [s * Math.sin(a), -s * Math.cos(a), 0]; const c = s / A; this.w = [c * Math.cos(a) * .3, c * Math.sin(a) * .3, -c * .9]; this.rot = rot; this.spin = spin; this.time = 0; this.rest = false; this.pocket = -1; this.hits = 0; this.phase = 0; this.lock = null; this.acc = 0; this.still = 0; }
  hit(nx, ny, nz, pen, sx, sy, mu, e) {   // contact normal, depth, speed of the surface
    const p = this.p, v = this.v, w = this.w; p[0] += nx * pen; p[1] += ny * pen; p[2] += nz * pen;
    const rx = -A * nx, ry = -A * ny, rz = -A * nz; let cx = v[0] + w[1] * rz - w[2] * ry - sx, cy = v[1] + w[2] * rx - w[0] * rz - sy, cz = v[2] + w[0] * ry - w[1] * rx; const vn = cx * nx + cy * ny + cz * nz; if (vn >= 0) return 0;
    const k = vn < -.045 ? e : 0, jn = -(1 + k) * vn; cx -= vn * nx; cy -= vn * ny; cz -= vn * nz; const vt = Math.hypot(cx, cy, cz); let jt = 0; if (vt > 1e-7) { jt = Math.min(mu * jn, vt * 2 / 7) / vt; }
    const jx = jn * nx - jt * cx, jy = jn * ny - jt * cy, jz = jn * nz - jt * cz; v[0] += jx; v[1] += jy; v[2] += jz; w[0] += (ry * jz - rz * jy) / IN; w[1] += (rz * jx - rx * jz) / IN; w[2] += (rx * jy - ry * jx) / IN; return -vn;
  }
  sub() {
    const dt = DT, p = this.p, v = this.v, w = this.w; this.time += dt; this.rot += this.spin * dt;
    const sp = Math.hypot(v[0], v[1], v[2]), d = Math.exp(-(this.phase ? this.drag : this.rim) * sp * dt * .5) * (1 - this.roll * dt); v[0] *= d; v[1] *= d; v[2] = v[2] * d - G * dt; const wd = 1 - (.10 + this.roll) * dt; w[0] *= wd; w[1] *= wd; w[2] *= wd;
    p[0] += v[0] * dt; p[1] += v[1] * dt; p[2] += v[2] * dt; let r = Math.hypot(p[0], p[1]), z = p[2], hit = 0;
    // surfaces of revolution: nearest point of the profile, up to two contacts
    for (let pass = 0; pass < 2; pass++) {
      const L = this.t.bin[Math.min(419, Math.max(0, (r * 1000) | 0))]; let bd = A, bs = null, bx = 0, by = 0; if (!L) break;
      for (const s of L) { const ex = s[2] - s[0], ey = s[3] - s[1]; let t = ((r - s[0]) * ex + (z - s[1]) * ey) / (ex * ex + ey * ey); t = t < 0 ? 0 : t > 1 ? 1 : t; const qx = r - s[0] - ex * t, qy = z - s[1] - ey * t, q = Math.hypot(qx, qy); if (q < bd) { bd = q; bs = s; bx = qx; by = qy; } }
      if (!bs) break; const n = bd || 1e-9, nr = bx / n, nz = by / n, c = p[0] / r, s = p[1] / r, f = bs[4] ? this.spin * r : 0; const h = this.hit(nr * c, nr * s, nz, A - bd, -s * f, c * f, bs[5], bs[6]); if (h > hit) hit = h; r = Math.hypot(p[0], p[1]); z = p[2];
    }
    if (r < .2235 && r > .176 && z < .0775) {       // separators, in the frame of the rotor
      const th = Math.atan2(p[1], p[0]) - this.rot, k = Math.round(th / PITCH - .5) + .5, da = th - k * PITCH, t = r * Math.sin(da), rr = r * Math.cos(da); let u = (.2186 - rr) / .0376; u = u < 0 ? 0 : u > 1 ? 1 : u; const zt = (65.6 - 2.6 * u - 2.2 * Math.sin(Math.PI * u) - .72) / 1000; const dz = z > zt ? z - zt : 0, rc = rr > .2186 ? rr - .2186 : rr < .181 ? rr - .181 : 0, D = Math.hypot(t, dz, rc);
      if (D < A + .0008 && D > 1e-7) { const a = k * PITCH + this.rot, c = Math.cos(a), s = Math.sin(a), nt = t / D, nr = rc / D, nz = dz / D, f = this.spin * r; const h = this.hit(nr * c - nt * s, nr * s + nt * c, nz, A + .0008 - D, -Math.sin(a) * f, Math.cos(a) * f, .22, .46); if (h > hit) hit = h; }
    }
    if (r > .279 && r < .324 && z < .125) {          // canoe stops
      const th = Math.atan2(p[1], p[0]), k = Math.round((th - Math.PI / 8) / (Math.PI / 4)), a = k * Math.PI / 4 + Math.PI / 8, c = Math.cos(a), s = Math.sin(a), al = .44822, ca = Math.cos(al), sa = Math.sin(al); const x0 = p[0] * c + p[1] * s - .3005, y0 = -p[0] * s + p[1] * c, z0 = z - .10074; let X = x0 * ca + z0 * sa, Z = -x0 * sa + z0 * ca, Y = y0; const odd = k & 1; if (odd) { const t = X; X = Y; Y = -t; }
      // ellipsoid grown by the radius of the ball
      const ax = .0150 + A * .82, ay = .0046 + A, az = .0053 + A, k0 = Math.hypot(X / ax, Y / ay, Z / az); if (k0 < 1 && Z > -.002) { let nx = X / (ax * ax), ny = Y / (ay * ay), nz = Z / (az * az); const l = Math.hypot(nx, ny, nz) || 1; const pen = k0 * (1 - k0) / l * .9; nx /= l; ny /= l; nz /= l; if (odd) { const t = nx; nx = -ny; ny = t; } const wx = nx * ca - nz * sa, wz = nx * sa + nz * ca; const h = this.hit(wx * c - ny * s, wx * s + ny * c, wz, pen, 0, 0, .18, .55); if (h > hit) hit = h; }
    }
    if (r < .075) { const R = this.t.R[Math.min(299, Math.max(0, Math.round(z * 1000)))]; if (R && r < R + A) { const c = p[0] / r, s = p[1] / r; const h = this.hit(c, s, 0, R + A - r, -s * this.spin * R, c * this.spin * R, .2, .5); if (h > hit) hit = h; } }
    if (r < .186 && r > .160 && z > .068 && z < .080 && sp < .35) { v[0] += p[0] / r * 1.1 * dt; v[1] += p[1] / r * 1.1 * dt; }   // nothing may balance on the lip of the cone
    if (r < .34) { const H = this.t.H[(r * 1000) | 0]; if (z < H + .003) { p[2] = z = H + A; if (v[2] < 0) v[2] *= -.3; } }
    if (hit > .12) { this.hits++; this.last = hit; }
    const q = this.q, h = dt / 2, [x, y, zz, o] = q; q[0] += h * (w[0] * o + w[1] * zz - w[2] * y); q[1] += h * (w[1] * o + w[2] * x - w[0] * zz); q[2] += h * (w[2] * o + w[0] * y - w[1] * x); q[3] += h * (-w[0] * x - w[1] * y - w[2] * zz); const l = 1 / Math.hypot(q[0], q[1], q[2], q[3]); q[0] *= l; q[1] *= l; q[2] *= l; q[3] *= l;
    if (!this.phase && r < .322) this.phase = 1; if (this.phase === 1 && r < .272) this.phase = 2;
    // settled: carried round by its pocket
    if (r < .216 && z < .0665) { const f = this.spin, rx = v[0] + f * p[1], ry = v[1] - f * p[0]; if (Math.hypot(rx, ry, v[2]) < .02) this.still += dt; else this.still = 0; if (this.still > .12) { this.rest = true; const th = Math.atan2(p[1], p[0]) - this.rot; this.pocket = ((Math.round(th / PITCH) % NP) + NP) % NP; this.lock = [r, th, z]; } }
  }
  step(dt) { if (this.rest) { this.rot += this.spin * dt; const [r, th, z] = this.lock, a = th + this.rot; this.p[0] = r * Math.cos(a); this.p[1] = r * Math.sin(a); this.p[2] = z; return; } this.acc += Math.min(dt, .05); while (this.acc >= DT) { this.acc -= DT; this.sub(); if (this.rest) { this.acc = 0; break; } } }
}
