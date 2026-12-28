// the pinned scenes and the camera between them
import { EYE, FOV, lerp, clamp, sm, seg, quat, T } from './world.js';
import { Ball } from './ball.js';
import { Chase } from './chase.js';
const D = Math.PI / 180, DOWN = -90 * D;
// smooth run through poses: [t, [x, y, z, yaw, pitch, roll, fov], velocity]. A pose without a velocity takes the average of its neighbours, 0 means a stop
export function path(K, t) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const b = K[i], c = K[i + 1], h = c[0] - b[0], u = clamp((t - b[0]) / h), u2 = u * u, u3 = u2 * u, vel = (n, k) => { const q = K[n], m = q[2]; if (m === 0) return 0; if (m) return m[k] || 0; const a = K[Math.max(0, n - 1)], d = K[Math.min(K.length - 1, n + 1)]; return (d[1][k] - a[1][k]) / (d[0] - a[0]); }; return b[1].map((v, k) => (2 * u3 - 3 * u2 + 1) * v + (u3 - 2 * u2 + u) * vel(i, k) * h + (3 * u2 - 2 * u3) * c[1][k] + (u3 - u2) * vel(i + 1, k) * h); }
// matrix that lays a flat piece of the page onto a plane of the scene
export function lay(cam, w, h, A, left, top) { const m = new T.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse).multiply(A).elements; const H = []; for (const j of [0, 1, 3]) { const x = m[j * 4], y = m[j * 4 + 1], q = m[j * 4 + 3]; H.push([(x + q) * w / 2, (q - y) * h / 2, q]); } const f = H.map(([x, y, q]) => [x - left * q, y - top * q, q]); return `matrix3d(${f[0][0]},${f[0][1]},0,${f[0][2]},${f[1][0]},${f[1][1]},0,${f[1][2]},0,0,1,0,${f[2][0]},${f[2][1]},0,${f[2][2]})`; }
export const HERO = [EYE[0], EYE[1], EYE[2], 0, -Math.atan2(EYE[2] - .085, EYE[1] * -1 - .155), 0];
export class Pins {
  constructor(app) {
    this.app = app; const { $, W } = app; this.screen = $('#screen'); this.studio = $('#studio'); this.f1 = $('#f1'); this.steps = $('.steps'); this.li = app.$$('.steps li'); this.h2s = $('.steps h2'); this.h2s.style.visibility = 'hidden'; this.chase = new Chase(W.A.chase); this.cs = {}; this.qa = new T.Quaternion(); this.qb = new T.Quaternion(); this.spinV = 1.35; this.grab = null; this.hold = 0;
    const b = $('#spin'), at = e => { const r = b.getBoundingClientRect(); return Math.atan2(-(e.clientY - r.top - r.height * .55) * 1.9, e.clientX - r.left - r.width / 2); };
    b.addEventListener('pointerdown', e => { this.grab = { a: at(e), t: performance.now(), v: 0, m: 0 }; b.setPointerCapture(e.pointerId); }); b.addEventListener('pointermove', e => { const g = this.grab; if (!g) return; let d = at(e) - g.a; d -= Math.round(d / 2 / Math.PI) * 2 * Math.PI; const t = performance.now(), dt = Math.max(4, t - g.t) / 1000; g.v = lerp(g.v, clamp(d / dt, -9, 9), .4); g.a += d; g.t = t; g.m += Math.abs(d); W.ball.rot += d; W.ball.spin = g.v; app.wake(); });
    const up = () => { const g = this.grab; if (!g) return; this.grab = null; if (g.m < .03) this.throw(); else { this.spinV = clamp(g.v, -7, 7); if (Math.abs(this.spinV) > 1.2) this.throw(this.spinV); } }; b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up); b.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); this.throw(); } });
  }
  throw(spin) { const b = this.app.W.ball, w = spin ?? 1.5; this.spinV = w; b.rim = 1.0; b.launch(Math.random() * 6.28, 8.6 + Math.random() * 1.2, b.rot, w); if (w < 0) { b.v[0] *= -1; b.v[1] *= -1; b.w[2] *= -1; } this.app.wake(); }
  start() { this.throw(); }
  layout(L) {
    this.L = L; const S = L.S, H = L.H; this.t1 = L.f[0][0]; this.y1c = L.y1 - S / 2;
    const v1 = S * (this.t1 / L.vh), v2 = S * ((L.f[1][0] - L.p[1][0]) / L.vh); this.v3 = S * ((L.f[2][0] - L.p[2][0]) / L.vh);
    this.K1 = [[0, [...HERO, FOV], 0], [.30, [0, -2.05, 1.02, 0, -26 * D, 0, FOV]], [.62, [0, -1.55, 1.18, 0, -48 * D, 0, FOV]], [1, [0, this.y1c, H, 0, DOWN, 0, FOV], [0, -v1]]];
    const yc = this.y2c = L.y1b + S / 2; this.K2 = [[0, [0, yc, H, 0, DOWN, 0, FOV], [0, -v2, .3, 0, 1.2]], [.32, [0, yc - 1.03, .985, 0, -30.3 * D, 0, 34], [0, -.12, .06]], [.70, [0, yc - 1.08, 1.01, 0, -30.8 * D, 0, 34], [0, 0, 0]], [1, [0, yc, H, 0, DOWN, 0, FOV], [0, -v2]]]; this.Y = [.38, .70]; this.A1 = new T.Matrix4().set(L.pxm, 0, 0, -L.vw / 2 * L.pxm, 0, -L.pxm, 0, L.y1, 0, 0, 1, 0, 0, 0, 0, 1);
  }
  live(dt, s) {   // the wheel runs in real time while it can be seen
    const { W, L } = this.app, b = W.ball; let on = false; if (s < this.t1 + L.vh * .2 && !this.stage3) { if (!this.grab) { const drag = b.rest ? .42 : .035; this.spinV *= Math.exp(-drag * dt); if (b.rest && Math.abs(this.spinV) < .02) this.spinV = 0; b.spin = this.spinV; } if (b.spin || !b.rest || this.grab) { b.step(dt); on = true; } } return on;
  }
  // second wheel. Three cameras blended: over the page, behind the ball, over the pocket
  pose(o, x, y, z, tx, ty, tz, roll = 0) { const dx = tx - x, dy = ty - y, dz = tz - z; o.p = [x, y, z]; quat(Math.atan2(-dx, dy), Math.atan2(dz, Math.hypot(dx, dy)) + Math.PI / 2, roll, o.q); return o; }
  wheel2(t, jx, jy) {
    const { W, L, G } = this.app, C = this.chase, c = this.cs, S = L.S, oy = W.oy, A = this.A || (this.A = [0, 1, 2].map(() => ({ q: new T.Quaternion(), p: [0, 0, 0] }))); const t0 = .19, t1 = .70, tE = .895, k = C.T / (tE - t1), u = (t - t1) * k, x = Math.max(0, (t1 - t) / (t1 - t0)), r1 = Math.abs(C.w) * k * (t1 - t0); C.at(u, c, r1 * x + (C.laps * 2 * Math.PI - r1) * x * x); W.setBall(c.p, c.rot, c.q);
    // over the page, moving with it
    const down = quat(0, 0, 0, this.qa), ya = L.y2b + S / 2 - oy - this.v3 * t, yb = L.y3 - S / 2 - oy + this.v3 * (1 - t);
    // behind the ball, low over the rail of the wheel
    const a = c.a, q = clamp((u + .1) / .7), aa = u > 0 ? lerp(a, C.end, sm(.1, 1.0, u / C.T)) : a; const b = this.pose(A[0], .302 * Math.cos(aa + .40), .302 * Math.sin(aa + .40), .172, .300 * Math.cos(aa - .60), .300 * Math.sin(aa - .60), .108, .05);
    // over the pocket where it ends
    const e = C.end, f = this.pose(A[1], -.055 * Math.cos(e) + .02, -.055 * Math.sin(e), .405, .232 * Math.cos(e), .232 * Math.sin(e), .06, 0);
    const w1 = sm(.045, t0 + .01, t), w2 = sm(t1 + .02, tE - .01, t), w3 = sm(tE + .035, 1, t); const P = [0, ya, L.H], Q = this.qb.copy(down); let fov = FOV; const mix = (o, w, fv) => { for (let i = 0; i < 3; i++) P[i] = lerp(P[i], o.p[i], w); Q.slerp(o.q, w); fov = lerp(fov, fv, w); };
    if (w1 > 0) mix(b, w1, 52); if (w2 > 0) mix(f, w2, 34); if (w3 > 0) mix({ p: [0, yb, L.H], q: down }, w3, FOV); P[2] += Math.sin(w1 * Math.PI) * .10 * (w1 < 1 ? 1 : 0) + Math.sin(w3 * Math.PI) * .16;
    W.aim(P[0], P[1], P[2], Q, fov, G.w, G.h, jx, jy); W.light(0, t < .5 ? ya : yb);
    const on = t > t0 - .02 && t < tE + .05; this.steps.style.visibility = on ? 'visible' : 'hidden'; const i = t > tE - .015 ? 8 : clamp(Math.floor((t - t0) / (t1 + .06 - t0) * 8), 0, 7); if (i !== this.stepI) { this.stepI = i; this.li.forEach((l, j) => l.classList.toggle('on', j === i)); this.h2s.style.visibility = i === 8 ? 'inherit' : 'hidden'; }
  }
  flatView(yc, n, jx, jy) { const { W, L, G } = this.app; W.look(0, yc - W.oy, L.H, 0, DOWN, 0, FOV, G.w, G.h, jx, jy); W.light(0, yc - W.oy); }
  frame(s, n, jx, jy) {
    const { app, L } = this, { W, G, flow } = app, vh = L.vh, sh = W.sheets; const show = (a, b, c, w, r) => { sh.live.visible = a; sh.connect.visible = b; sh.house.visible = c; W.wheel.root.visible = w; W.rail.visible = r; }; let glow = .5; W.sky.visible = false; W.sim.visible = false; for (const m of W.simSh) m.visible = false; for (const o of [W.game, W.prov, W.aces, W.chips]) o.mesh.visible = false; W.V.uCN.value = 0;
    const p2 = L.p[1][0], p3 = L.p[2][0], q = n ? 1 : app.q; let z = 0;
    if (s < this.t1) { z = 1; const t = s / this.t1; W.at(0); show(true, false, false, true, true); W.sky.visible = true; const b = W.ball; W.setBall(b.p, b.rot, b.q); const k = path(this.K1, t), y = k[1]; W.look(...k, G.w, G.h, jx, jy); W.light(0, Math.min(-.7, y)); this.screen.style.visibility = t > .25 ? 'hidden' : 'visible'; this.studio.style.visibility = t > .3 && t < .75 ? 'visible' : 'hidden'; }
    else { this.screen.style.visibility = 'hidden'; this.studio.style.visibility = 'hidden'; }
    if (!z && s < p2) { z = 2; W.at(0); show(true, false, false, s < this.t1 + vh * .1, false); this.flatView(L.y1 - (s + vh / 2 - L.f[0][0]) * L.pxm, n, jx, jy); }
    if (!z && s < L.f[1][0]) { z = 3; const t = (s - p2) / (L.f[1][0] - p2); W.at(0); const yk = seg(this.Y[0], this.Y[1], t), sim = yk > 0 && yk < 1; show(t < this.Y[0] + .0001, true, false, true, true); W.sim.visible = sim; for (const m of W.simSh) m.visible = sim; W.U.tGround.value = yk > .3 ? W.A.t.ground1b : W.A.t.ground; W.simU.uFr.value = clamp(yk * (W.GF - 1), 0, W.GF - 1.001); W.sky.visible = true; W.look(...path(this.K2, t), G.w, G.h, jx, jy); if (!jx && !jy) { this.f1.style.transform = yk <= 0 ? lay(W.cam, L.vw, L.vh, this.A1, 0, L.f[0][0] - s) : ''; this.f1.style.visibility = yk > 0 ? 'hidden' : ''; } W.light(0, lerp(this.y2c, this.y2c, 1)); const b = W.ball; W.setBall(b.p, b.rot, b.q); }
    if (!z && s < p3) { z = 4; W.at(1); show(false, true, false, false, false); this.flatView(L.y2 - (s + vh / 2 - L.f[1][0]) * L.pxm, n, jx, jy); }
    if (!z && s < L.f[2][0]) { z = 5; const t = (s - p3) / (L.f[2][0] - p3); W.at(1); show(false, true, true, true, true); W.sky.visible = true; this.wheel2(t, jx, jy); }
    if (!z) { z = 6; W.at(1); show(false, false, true, false, true); this.flatView(L.y3 - (s + vh / 2 - L.f[2][0]) * L.pxm, n, jx, jy); }
    if (z !== 3 && this.f1.style.transform) { this.f1.style.transform = ''; } if (z !== 3) this.f1.style.visibility = ''; this.zone = z; flow.place(s, z); G.draw(G.base, G.obj, W.flat, W.solid, W.cam, q, null); app.end(n, glow, 1);
  }
}
