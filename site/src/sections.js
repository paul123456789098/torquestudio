import * as T from 'three';
import { Sec, clamp, lerp, ss } from './sec.js';
import { PAL, Cords } from './parts.js';
import { U, dress, lin, shadowMats } from './gl.js';
import { make, META, thing, tex } from './obj.js';
import { card, ring, stock, metal, lacquer, atlas, inst, iatt, peg } from './kit.js';
import HEAP from './heap.json';
const M4 = new T.Matrix4(), V = (x, y, z) => new T.Vector3(x, y, z), v1 = V(), v2 = V(), qa = new T.Quaternion(), qb = new T.Quaternion(), Y1 = V(0, 1, 0), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const TOP = {}; // attach height of every thing, in its own units
const leaf = (load, s, m, r, cord, o = {}) => ({ load, s, m, r, cord, ...o });
async function offs(spec) { if (spec.kids) { for (const k of spec.kids) await offs(k); } else if (spec.load && !spec.own) { await thing(spec.load); spec.off = (META[spec.load].top || 0) * spec.s; } }

const CT = { value: Array.from({ length: 8 }, () => new T.Vector4(0, 0, 1, 0)) }, AT = { value: Array.from({ length: 6 }, () => new T.Vector4()) }, AK = { value: Array.from({ length: 6 }, () => new T.Vector4(0, .5, 0, 3)) };
let BOARD; // the oak board: baked skin on a rounded edge, shared by the table and the shelf
const board = A => BOARD = BOARD || (async () => {

  const g = new T.BufferGeometry(), P = [], N = [], UV = [], I = [], X = 1700, D = 330, Hh = 38, R = 11, pr = []; for (let i = 0; i <= 13; i++) { const a = i / 13 * Math.PI / 2; pr.push([D - R + Math.sin(a) * R, -R + Math.cos(a) * R, Math.sin(a), Math.cos(a)]); } for (let i = 0; i <= 13; i++) { const a = i / 13 * Math.PI / 2; pr.push([D - R + Math.cos(a) * R, -Hh + R - Math.sin(a) * R, Math.cos(a), -Math.sin(a)]); } const pf = [[0, 0, 0, 1], ...pr, [D - R, -Hh, 0, -1], [0, -Hh, 0, -1]]; let L = 0; const ls = pf.map((p, i) => L += i ? Math.hypot(p[0] - pf[i - 1][0], p[1] - pf[i - 1][1]) : 0);
    for (const x of [-X, X]) pf.forEach((p, i) => { P.push(x, p[1], p[0]); N.push(0, p[3], p[2]); UV.push((x + 850) / 1700, i > pr.length ? 1 - (p[0] + 4) / 375 : 1 - Math.min(ls[i], 373) / 375); }); const n = pf.length; for (let i = 0; i < n - 1; i++) if (i !== pr.length) I.push(i, i + 1, n + i, n + i, i + 1, n + i + 1);
    g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(UV, 2)); g.setIndex(I);
    const [c, nm, o] = A.c_table ? await Promise.all([tex(A.c_table, true, true), tex(A.n_table, false, true), tex(A.o_table, false, true)]) : [null, null, null]; for (const t of [c, nm, o]) if (t) t.wrapS = T.MirroredRepeatWrapping; const m = dress(new T.MeshPhysicalMaterial({ color: c ? 0xffffff : '#b98d58', map: c, normalMap: nm, roughnessMap: o, roughness: c ? 1 : .55, metalness: 0 }), { key: 'table', uniforms: { uCt: CT, uAt: AT, uAk: AK }, vh: 'varying vec3 vBd;', vb: 'vBd=position;', fh: `varying vec3 vBd; uniform vec4 uCt[8],uAt[6],uAk[6];
float rest(vec2 q){ float oc=1.; for(int i=0;i<8;i++){ if(uCt[i].w<.004) continue; vec2 d=(q-uCt[i].xy)/uCt[i].z; float e=dot(d,d); oc*=1.-uCt[i].w*(.62*exp(-e*1.7)+.38*exp(-e*7.)); }
  for(int i=0;i<6;i++){ if(uAk[i].z<.004) continue; vec2 a=uAt[i].xy,b=uAt[i].zw,ab=b-a; float L=length(ab); vec2 t=ab/L; float u=dot(q-a,t)/L,s=uAk[i].y; float cu=clamp(u,-.02,1.02); float k=cu<s?1.-cu/s:(cu-s)/(1.-s); float o=uAk[i].x*(1.-min(k*k,1.)); float d=length(vec2(dot(q-a,vec2(-t.y,t.x))-o,(u-cu)*L))/uAk[i].w; oc*=1.-uAk[i].z*(.60*exp(-d*d*.42)+.24*exp(-d*d*.045)); }
  return oc; }`, fo: 'if(vBd.y>-6.) outgoingLight*=rest(vBd.xz);' }); const sg = new T.BoxGeometry(2 * X, Hh, 150); sg.translate(0, -Hh / 2, 75); return { g, m, sg };
})();

// ---------------------------------------------------------------- hero: a table full of life, lifted by one handle
export class Hero extends Sec {
  constructor(c, el) { super(c, el, { cords: 30, arms: 10, cordR: .62 }); this.lv = 1; }
  async init() {
    const w = this.w, sp = this.spec = { arm: 330, cord: 30, h: 30, yaw: -.12, kids: [
      { arm: 236, cord: 66, h: 24, yaw: .30, kids: [leaf('umbrella', .86, 2.1, 78, 30, { yaw: -.3 }), { arm: 196, cord: 96, h: 20, yaw: -.36, kids: [leaf('acorn', 1.0, .9, 44, 60), leaf('taxes', .86, 1.2, 66, 72, { yaw: -.16 })] }] },
      { arm: 250, cord: 44, h: 24, yaw: -.26, kids: [{ arm: 210, cord: 84, h: 20, yaw: .30, kids: [leaf('will', .84, 1.0, 60, 20, { yaw: .2 }), { arm: 150, cord: 62, h: 16, yaw: -.42, kids: [leaf('bobber', .84, .7, 34, 46), leaf('bootie', .98, .95, 46, 34, { yaw: -.35 })] }] }, leaf('house', 1.04, 1.7, 66, 74, { yaw: -.46 })] }] };
    await offs(sp); this.rx = 302; const { root } = w.hang(sp, this.rx, -178, 176); this.root = root; root.fixed = true; w.minZ = 40; w.soft = .72; w.vm = 760; w.lev = 4.2; w.damp = 2.1; w.x0 = -96;
    this.handle = await make('handle', 1); this.handle.scale.setScalar(.98); this.add(this.handle); this.hp = { x: this.rx, y: -100, v: 0, ox: 0, oy: 0, vx: 0, vy: 0, tilt: 0 };
    await this.loads(); await this.table();
    this.grip = { p: { x: 0, y: 0, z: 176, r: 62, m: 1, fx: 0, fy: 0 }, grip: true, pr: 74 };
    // everything starts where a real drop left it on the table
    w.arms.forEach((a, i) => { const r = HEAP.arms[i], t = r.a * Math.PI / 180, cx = Math.cos(t), cz = -Math.sin(t), al = a.len * a.s, L = a.len; a.rest = { A: [r.x, r.y[0], r.z], B: [r.x + cx * L, r.y[1], r.z + cz * L], P: [r.x + cx * al - cz * a.h * r.b, lerp(r.y[0], r.y[1], a.s) + .5, r.z + cz * al + cx * a.h * r.b] }; for (const o of [a.A, a.B, a.P]) o.w0 = o.w; });
    for (const L of w.loads) { const r = L.rest = HEAP.things[L.name]; L.q0 = new T.Quaternion(...r.q); L.q1 = new T.Quaternion().setFromAxisAngle(Y1, L.yaw0); L.restQ = L.q0.clone(); L.hy = -META[L.name].b[0][1] * L.spec.s; L.fr = L.hy; L.p.w0 = L.p.w; L.ox = L.oz = 0; }
    this.first = true; this.rise = 0; this.go = this.c.DEV;
  }
  async table() { const b = await board(this.c.A); this.tab = new T.Mesh(b.g, b.m); this.tab.userData.lod = b.sg; this.tab.frustumCulled = false; this.add(this.tab); }
  layout() { super.layout(); this.ty = -(this.H - 100); if (this.tab) { this.tab.position.set(0, this.ty, 0); this.w.floor = { y: this.ty, mu: .5 }; U.uFlr.value = this.ty * this.c.s - this.top; } const n = this.note = this.note || this.c.$('#hero .note'); this.nb = n.offsetTop + n.offsetHeight; if (!this.root) return; this.yHi = -92; const r0 = this.w.arms[0].rest.P; this.cords.fl.value = this.ty; this.yLo = this.ty + r0[1] + 102; this.ySt = this.yLo + 128; this.x0 = r0[0]; if (this.first) { this.first = false; this.settle(); } else { for (const a of this.w.arms) if (a.lie >= 1) this.lay(a); this.w.wake(); } }
  settle() { // lay everything down, try the first lift once off stage to learn how much slack each cord needs, lay it down again
    const w = this.w, down = () => { for (const a of w.arms) this.lay(a); for (const L of w.loads) { L.on = true; L.t = 0; L.lie = 1; L.p.w = 0; L.p.kin = true; L.ox = L.oz = 0; L.yaw = L.yaw0; L.yawV = 0; this.sit(L, 0); } this.lift(0); this.hp.y = this.gy; this.hp.x = this.gx; this.hp.v = 0; this.root.x = this.gx; this.root.y = this.gy - 74; w.wake(); };
    const go = this.go, p = this.p; this.p = 0; this.rise = 0; down(); w.sub = (h, f) => this.grab(h, f); this.cal = true; for (const q of [...w.arms, ...w.loads]) q.mx = 0; this.rise = 1; for (let i = 0; i < 170; i++) this.update(1 / 60); this.cal = false;
    for (const L of w.loads) { L.ex = Math.max(0, L.mx * 1.04 + 5 - L.spec.cord); L.cord.len = L.spec.cord + L.ex + L.off; } for (const a of w.arms) { a.ex = a.depth ? Math.max(0, a.mx * 1.04 + 5 - a.spec.cord) : 0; a.cord.len = a.spec.cord + a.ex; }
    this.rise = 0; this.riseT = 0; this.go = go; down(); this.p = p; }
  loose(a) { a.lie = a.home = 0; for (const o of [a.A, a.B, a.P]) { o.w = o.w0; o.kin = false; } }
  lay(a) { a.lie = 1; a.home = 0; const r = a.rest; for (const k of ['A', 'B', 'P']) { const o = a[k], t = r[k]; o.w = 0; o.kin = true; o.x = o.px = t[0]; o.y = o.py = this.ty + t[1]; o.z = o.pz = t[2]; o.vx = o.vy = o.vz = 0; } }
  at(L, t, o) { const r = L.rest; o.x = r.x + L.ox; o.y = this.ty + lerp(r.y, L.hy, t); o.z = r.z + L.oz; return o; }
  sit(L, t) { const p = L.p; this.at(L, t, p); p.px = p.x; p.py = p.y; p.pz = p.z; p.vx = p.vy = p.vz = 0; }
  gap(L, t, len) { this.at(L, t, v2); qa.slerpQuaternions(L.q0, L.q1, t); v1.set(0, L.off, 0).applyQuaternion(qa).add(v2); const f = L.from; return Math.hypot(f.x - v1.x, f.y - v1.y, f.z - v1.z) - len; }
  need(L) { const len = L.cord.len - L.off; if (this.gap(L, 0, len) <= 0) return 0; let a = 0, b = 2; for (let i = 1; i <= 8; i++) if (this.gap(L, i / 8, len) <= 0) { b = i / 8; a = (i - 1) / 8; break; } if (b > 1) return 2; for (let i = 0; i < 7; i++) { const m = (a + b) / 2; if (this.gap(L, m, len) <= 0) b = m; else a = m; } return b; }
  lift(p) { const k = clamp(p / .84), e = k * k * (3 - 2 * k) * .35 + k * .65, y0 = lerp(this.yLo, this.ySt, this.rise); this.gy = lerp(y0, this.yHi, e); this.gx = lerp(this.x0, this.rx, ss(0, .5, k)); this.k = e; }
  pick(x, y) { const q = this.proj(this.hp.x, this.hp.y, 176); if (Math.abs(q.x - x) < 96 * q.k && Math.abs(q.y - y) < 34 * q.k) return this.grip; return super.pick(x, y); }
  take(L, pt) { if (!L.grip) { if (L.on) this.free(L); return super.take(L, pt); } const q = this.unproj(pt.x, pt.y, 176); this.hold = { x: q.x - this.hp.ox, y: q.y - this.hp.oy, tx: this.hp.ox, ty: this.hp.oy }; this.w.wake(); }
  drag(L, pt, vx) { if (!L.grip) return super.drag(L, pt, vx); const q = this.unproj(pt.x, pt.y, 176), up = Math.max(0, this.yHi + 60 - this.gy); this.hold.tx = clamp(q.x - this.hold.x, -300, 190); this.hold.ty = clamp(q.y - this.hold.y, -120, up); this.w.wake(); }
  release(L) { if (!L.grip) return super.release(L); this.hold = null; this.w.wake(); }
  free(L) { L.on = false; L.p.w = L.p.w0; L.p.kin = false; L.up.x = L.up.z = 0; L.up.y = 1; L.yaw = L.yaw0; L.yawV = 0; }
  update(dt) {
    const w = this.w, h = this.hp, ty = this.ty; if (this.rise < 1 && this.go) { this.riseT = (this.riseT || 0) + dt; this.rise = ss(0, 1.5, this.riseT); w.wake(); } this.lift(this.p); const tx = this.hold ? this.hold.tx : 0, tY = this.hold ? this.hold.ty : 0, st = this.hold ? 260 : 46, dm = this.hold ? 26 : 8.5; h.vx += ((tx - h.ox) * st - h.vx * dm) * dt; h.vy += ((tY - h.oy) * st - h.vy * dm) * dt; h.ox += h.vx * dt; h.oy += h.vy * dt;
    const y = this.gy + h.oy, x = this.gx + h.ox; { const d = y - h.y, up = this.hold ? 5200 : 1500, dn = this.hold ? 2100 : 900, top = this.hold ? 1500 : 640, a = Math.abs(d), want = Math.sign(d) * Math.min(top, a * 9, Math.sqrt(2 * (d > 0 ? dn : up) * a) * .9); h.v += clamp(want - h.v, -dn * dt, up * dt); } const moving = Math.abs(h.v) > .6 || Math.abs(y - h.y) > .05 || Math.abs(x - h.x) > .02 || Math.abs(h.vx) + Math.abs(h.vy) > 1; h.y += h.v * dt; const vx = (x - h.x) / Math.max(dt, .004); h.x = x; h.tilt += (clamp(-vx * .0006, -.3, .3) - h.tilt) * (1 - Math.exp(-dt * 9)); if (moving) w.wake(); this.r0 = { x: this.root.x, y: this.root.y }; this.r1 = { x: h.x, y: h.y - 74 }; w.fv.x = clamp(vx, -600, 600); w.fv.y = h.v; if (w.asleep) { this.root.x = h.x; this.root.y = h.y - 74; return moving; }
    for (const L of w.loads) if (!L.on) L.lie *= Math.exp(-dt * 9);
    const r1 = w.step(dt); for (const L of w.loads) if (L.on) { L.restQ.slerpQuaternions(L.q0, L.q1, L.t); L.lie = 1; } return r1 || moving;
  }
  // inside the small steps: what lies on the table stays there until its own cord pulls it up
  grab(dt, f1) {
    const w = this.w, ty = this.ty, R = this.root, y0 = this.r0, xs = 1 - ss(.03, .62, (R.y + 74 - this.ySt) / (this.yHi - this.ySt)); R.x = lerp(y0.x, this.r1.x, f1); R.y = lerp(y0.y, this.r1.y, f1);
    for (const a of w.arms) { const r = a.rest, f = a.cord.a, d = Math.hypot(f.x - r.P[0], f.y - ty - r.P[1], f.z - r.P[2]); if (a.ex) a.cord.len = a.spec.cord + a.ex * xs; if (this.cal) a.mx = Math.max(a.mx, d); if (a.lie >= 1) { if (d > a.cord.len && !(this.cal && a.depth)) this.loose(a); } else if (d < a.cord.len - 2) { const q = 1 - Math.exp(-dt * 7); let m = 0; for (const k of ['A', 'B', 'P']) { const o = a[k], t = r[k], dx = t[0] - o.x, dy = ty + t[1] - o.y, dz = t[2] - o.z; o.x += dx * q; o.y += dy * q; o.z += dz * q; o.vx *= 1 - q; o.vy *= 1 - q; o.vz *= 1 - q; m = Math.max(m, Math.abs(dx) + Math.abs(dy) + Math.abs(dz)); }
        // the last stretch is led by hand, so it always lies down exactly where it was picked up
        if (m < 46 && !a.home) { a.home = 1; for (const o of [a.A, a.B, a.P]) { o.w = 0; o.kin = true; } } if (a.home) { const A = a.A, B = a.B, x = B.x - A.x, y = B.y - A.y, z = B.z - A.z, k = .5 * (1 - a.len / Math.hypot(x, y, z)); A.x += x * k; A.y += y * k; A.z += z * k; B.x -= x * k; B.y -= y * k; B.z -= z * k; w.still = 0; }
        if (m < 2) this.lay(a); } else if (a.home) this.loose(a); }
    for (const L of w.loads) { if (L.ex) L.cord.len = L.spec.cord + L.off + L.ex * xs; if (L.on) { if (this.cal) { L.mx = Math.max(L.mx, this.gap(L, 0, 0)); continue; } const n = this.need(L); if (n > 1) { L.restQ.slerpQuaternions(L.q0, L.q1, L.t); this.sit(L, L.t); this.free(L); continue; } L.t += (n - L.t) * (n > L.t ? 1 : 1 - Math.exp(-dt * 5)); const e = Math.exp(-dt * 3); L.ox *= e; L.oz *= e; this.sit(L, L.t); if (n < L.t - .002 || Math.abs(L.ox) > .2) w.still = 0; }
      else if (!L.goal && L.p.y < ty + L.hy + 4 && (L.q1.setFromAxisAngle(Y1, L.yaw), this.need(L) < 1)) { L.on = true; L.t = 1; L.ox = L.p.x - L.rest.x; L.oz = L.p.z - L.rest.z; L.p.w = 0; L.p.kin = true; } }
  }
  gust(v) { if (this.k < .3) { this.w.wind.on = 0; return; } super.gust(v * .45); }
  extra() { const h = this.hp, H = this.handle; H.position.set(h.x, h.y, 176); H.rotation.set(.12, -.16, h.tilt); for (const k of [-1, 1]) { v1.set(k * 77.4, -18.6, 0).multiplyScalar(.98).applyQuaternion(H.quaternion); this.cords.add(h.x + v1.x, h.y + v1.y, 176 + v1.z, this.root.x, this.root.y, 176, 0, 1.35, PAL[1]); } }
  // the shelf stands proud of the wall: seen from below it covers the small print above it
  shade() { const cut = Math.max(0, this.top - this.c.v + this.nb - this.proj(0, this.ty - 1, 327).y); if (cut === this.nc) return; this.nc = cut; this.note.style.clipPath = cut ? `inset(-1rem -1rem ${cut.toFixed(1)}px)` : ''; }
  after() { this.shade(); this.w.loads.forEach((L, i) => { const h = L.p.y - this.ty - lerp(L.rest.y, L.hy, L.on ? L.t : 1), r = FT[L.name]; CT.value[i].set(L.p.x + r[1], L.p.z + r[2], r[0] * (1 + clamp(h / 90) * .8), r[3] * (1 - ss(0, 90, h))); });
    this.w.arms.forEach((a, i) => { const h = Math.max(a.A.y, a.B.y, a.P.y) - this.ty - 7, cx = (a.B.x - a.A.x) / a.len, cz = (a.B.z - a.A.z) / a.len, d = (a.P.x - a.A.x) * -cz + (a.P.z - a.A.z) * cx; AT.value[i].set(a.A.x, a.A.z, a.B.x, a.B.z); AK.value[i].set(d, a.s, 1 - ss(0, 26, h), 2.7); }); }
}
const FT = { umbrella: [62, 24, 14, .40], house: [84, 0, 6, .80], taxes: [74, 0, 34, .62], will: [64, 0, 28, .62], acorn: [44, 4, 5, .84], bobber: [38, 0, 5, .84], bootie: [54, 6, 6, .80] };

// ---------------------------------------------------------------- services: one cascade under the table
// a mobile drawn by its places on the wall: {x, y, h, l, r}; weights and cords follow from the drawing (y is measured down)
async function draw(d, x0, y0) {
  const heavy = k => k.kids ? k.TW : k.m, mul_ = (k, f) => { if (k.kids) { k.kids.forEach(q => mul_(q, f)); k.TW = heavy(k.kids[0]) + heavy(k.kids[1]) + .42; } else k.m *= f; };
  const go = async (n, y) => {
    if (n.load) { await thing(n.load); const off = META[n.load].top * n.s; return { m: 1, r: 60, ...n, off, cord: n.y - off - y }; }
    const h = n.h || 30, l = await go(n.l, n.y + h), r = await go(n.r, n.y + h), L = n.r.x - n.l.x, s = (n.x - n.l.x) / L, wl = heavy(l), wr = heavy(r), need = wl * s / (1 - s); // lever law: the lighter side is made heavier
    if (need > wr) mul_(r, need / wr); else mul_(l, wr * (1 - s) / s / wl); return { arm: L, s, h, cord: n.y - y, yaw: n.yaw || 0, kY: n.kY || 2.1, kids: [l, r], TW: heavy(l) + heavy(r) + .42 };
  };
  void x0; return go(d, y0);
}
export class Services extends Sec {
  constructor(c, el) { super(c, el, { cords: 24, arms: 8, cordR: .74 }); this.gk = 3.4; }
  async init() {
    const sp = await draw({ x: 104, y: 250, yaw: -.10, r: { x: 392, load: 'plate', s: 2.0, y: 480, yaw: -.14 }, l: { x: 34, y: 780, h: 34, yaw: .10, l: { x: -366, load: 'acorn', s: 3.0, y: 1050, r: 100 }, r: { x: 124, y: 1190, yaw: -.12, r: { x: 392, load: 'taxes', s: 2.05, y: 1530, yaw: -.22, r: 130 }, l: { x: -6, y: 1740, h: 34, yaw: .12, l: { x: -374, load: 'bobber', s: 3.1, y: 2010, r: 100 }, r: { x: 110, y: 2170, h: 40, yaw: -.08, r: { x: 392, load: 'will', s: 2.25, y: 2480, yaw: -.2, r: 130 }, l: { x: -352, load: 'badge', s: 2.0, y: 2900, yaw: .24, r: 110 } } } } } }, 104, -68);
    this.w.hang(sp, 104, 68, 150); this.w.minZ = 60; await this.loads();
    const pl = this.objs.get(this.w.loads.find(L => L.name === 'plate')), km = dress(new T.MeshPhysicalMaterial({ color: '#0b3b47', roughness: .78 }), { key: 'std' }); // the thread is tied round both eyes of the name plate
    for (const k of [-1, 1]) { const g = new T.TorusGeometry(2.15, .95, 10, 26); g.applyQuaternion(qa.setFromUnitVectors(V(0, 0, 1), V(k * .845, .535, 0).normalize())); g.translate(k * 56, 30.8, 0); const m = new T.Mesh(g, km); pl.add(m); this.c.st.cast(m); }
  }
}

// ---------------------------------------------------------------- price tags with no price
export class More extends Sec {
  constructor(c, el) { super(c, el, { cords: 60, arms: 0, cordCol: lin('#7a2a00'), cordR: 1.1 }); this.gk = 2.4; }
  async init() {
    const names = $$('#tagList li').map(l => l.textContent), w = this.w, N = names.length, W = 172, Hh = 118; this.tags = [];
    const at = atlas(516, 354, 4, 5, (g, i, a, b) => { if (i >= N) { if (i === N) { g.fillStyle = '#FF6B1A'; g.fillRect(0, 0, a, b); g.fillStyle = '#fff'; g.font = '300 92px Ivy'; g.textAlign = 'center'; g.fillText('Included', a / 2, b * .68); } return; } g.fillStyle = '#FBF8F1'; g.fillRect(0, 0, a, b); g.fillStyle = '#00303C'; g.textAlign = 'center'; const wd = names[i].split(' '); let best = [names[i]]; if (names[i].length > 13) { let bd = 99; for (let k = 1; k < wd.length; k++) { const p = [wd.slice(0, k).join(' '), wd.slice(k).join(' ')], d = Math.abs(p[0].length - p[1].length); if (d < bd) { bd = d; best = p; } } } let f = 62; g.font = `300 ${f}px Ivy`; const mw = Math.max(...best.map(t => g.measureText(t).width)); if (mw > a - 70) f *= (a - 70) / mw; g.font = `300 ${f}px Ivy`; best.forEach((t, k) => g.fillText(t, a / 2, b * (best.length > 1 ? .52 : .60) + k * f * 1.0)); g.fillStyle = '#d24c05'; g.font = '600 33px Proxima'; g.fillText('Included', a / 2, b * .90); });
    const g = card(W, Hh, { r: 7, clip: 20, holes: [[0, Hh / 2 - 15, 5.4]], d: 2.4 }); iatt(g, 'aCell', names.flatMap((_, i) => [i % 4, i / 4 | 0]), 2); iatt(g, 'aTint', names.flatMap(() => [1, 1, 1]), 3);
    const m = stock({ map: at, atlas: new T.Vector2(4, 5), key: 'tag', backMap: `if(vSd<-.4){ vec2 a2=(vec2(0.,4.)+vec2(vUv0.x,1.-vUv0.y))/uAn; a2.y=1.-a2.y; diffuseColor.rgb=texture(uAt,a2).rgb; }` }); this.im = this.add(inst(g, m, N)); this.ey = this.add(inst(ring(8.2, 1.9, 0, Hh / 2 - 15, 0), metal('#e3b061', .26), N));
    // two lines strung wall to wall, a knot wherever a tag hangs
    const line = (y, sag, k0, xs) => { const X = 940, q = [-X, ...xs.flatMap((x, i) => [i ? (x + xs[i - 1]) / 2 : (x - X) / 2, x]), (X + xs.at(-1)) / 2, X], ps = q.map((x, i) => w.part(x, y - sag * (1 - (x / X) ** 2), 92, i === 0 || i === q.length - 1 ? 0 : .5)); for (let i = 1; i < ps.length; i++) { const a = ps[i - 1], b = ps[i], c = w.link(a, b, Math.hypot(b.x - a.x, b.y - a.y)); w.cords.push(Object.assign(c, { thick: 1.5, col: PAL[2], plain: 1 })); }
      xs.forEach((x, j) => { const n = ps[q.indexOf(x)], s = { load: 0, own: 1, m: .42, r: 0, cord: [34, 74, 52, 26, 66, 40, 80, 46][(j + k0 / 4) % 8], off: Hh / 2 - 14, kYaw: 1.2, cYaw: .42, drag: 1.4, thick: 1.1 }; w._weigh(s); w._place(s, n, n.x, n.y, 92 + (j % 2) * 14, 0); const L = w.loads.at(-1); L.pr = 78; L.i = k0 + j; this.tags.push(L); }); };
    const X8 = [-655, -468, -281, -94, 93, 280, 467, 654]; line(-352, 24, 0, X8); line(-606, 20, 8, X8);
    this.o = new T.Object3D();
  }
  release(L) { super.release(L); }
  pose() { const o = this.o; for (const L of this.tags) { this.place(L, o); o.updateMatrix(); this.im.setMatrixAt(L.i, o.matrix); this.ey.setMatrixAt(L.i, o.matrix); } this.im.instanceMatrix.needsUpdate = this.ey.instanceMatrix.needsUpdate = true; }
  hover(x, y) { const L = this.pick(x, y); if (L && L !== this.last) { L.yaw0 = L.yaw0 ? 0 : Math.PI; L.yawV += (L.yaw0 ? 3 : -3); this.w.wake(); } this.last = L; }
}

// ---------------------------------------------------------------- the 1% fee: thirty tubes, one per year
const val = t => { const f = .5 * 1.07 ** t + .05 * (1.07 ** t - 1) / Math.log(1.07); return f * (1 + (8.65 / 8.6924 - 1) * t / 30); }, vfee = t => { const f = .5 * 1.06 ** t + .05 * (1.06 ** t - 1) / Math.log(1.06); return f * (1 + (7 / 6.9421 - 1) * t / 30); }, usd = m => m >= 1 ? '$' + m.toFixed(2) + 'M' : '$' + Math.round(m * 1000) + 'K';
export class Fee extends Sec {
  constructor(c, el) { super(c, el, { cords: 40, arms: 0, cordCol: PAL[2], cordR: 1.0 }); }
  async init() {
    const w = this.w, n = this.n = 31, R = this.R = 12.5; this.tu = []; this.yr = -92; this.mix = { value: 0 };
    // a pipe with a wall: outside, rounded lip, the dark inside; y runs 0 (top) .. -1, the lips keep their size
    const tubeGeo = () => { const P = [], N = [], I = [], E = [], S = 56, pf = [[.80, 0, -1, 0, -.9], [.80, 0, -1, 0, 0], [.83, 0, -.7, .7, .0], [.90, .0, 0, 1, .06], [.97, 0, .7, .7, .0], [1, 0, 1, 0, -.09], [1, 1, 1, 0, .09], [.97, 1, .7, -.7, 0], [.90, 1, 0, -1, -.06], [.83, 1, -.7, -.7, 0], [.80, 1, -1, 0, .1], [.80, 1, -1, 0, .9]]; pf.forEach(([r, y, nr, ny, e]) => { for (let j = 0; j <= S; j++) { const a = j / S * Math.PI * 2, c = Math.cos(a), q = Math.sin(a); P.push(r * c, -y, r * q); N.push(nr * c, ny, nr * q); E.push(e); } }); for (let i = 0; i < pf.length - 1; i++) for (let j = 0; j < S; j++) { const a = i * (S + 1) + j, d = a + S + 1; I.push(a, a + 1, d, d, a + 1, d + 1); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aE', new T.Float32BufferAttribute(E, 1)); g.setIndex(I); return g; };
    const VT = 'attribute float aE; varying vec3 vL; varying float vIn;', VBb = 'vL=position; vIn=length(position.xz); { float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }', FC = 'float an=atan(vL.z,vL.x)/6.2832; float bs=texture(uPl,vec2(an*3.,vL.y*.35)).z*.6+texture(uPl,vec2(an*11.+.3,vL.y*.12)).z*.4; diffuseColor.rgb*=.90+.20*bs; if(vIn<.815) diffuseColor.rgb*=.14;';
    const pipe = mx => dress(new T.MeshPhysicalMaterial({ color: '#f0bd78', roughness: .30, metalness: 1, clearcoat: .001, clearcoatRoughness: .08, side: T.DoubleSide }), { key: 'tube', uniforms: { uMx: mx }, vh: VT, vb: VBb, fh: 'varying vec3 vL; varying float vIn; uniform float uMx;', fc: FC + 'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103)*(vIn<.815?.2:1.),uMx);', fr: 'roughnessFactor=mix(roughnessFactor+(bs-.5)*.30,.26,uMx);', fm: 'metalnessFactor=1.-uMx;' }), br = pipe({ value: 0 }), or = pipe(this.mix); or.clearcoat = .6;
    const sm = shadowMats({ vh: 'attribute float aE;', vb: '{ float sy=length(instanceMatrix[1].xyz); transformed.y+=sign(aE)*min(abs(aE)*12.5,sy*.47)/max(sy,.001); }' });
    this.t1 = inst(tubeGeo(), br, n); this.t2 = inst(tubeGeo(), or, n); for (const t of [this.t1, this.t2]) { t.userData.depthMat = sm.depthMat; t.userData.maskMat = sm.maskMat; this.add(t); } this.pc = [];
    const rl = new T.CylinderGeometry(5, 5, 3400, 28); rl.rotateZ(Math.PI / 2); this.rail = this.add(new T.Mesh(rl, metal('#e6b26b', .24, 'r'))); this.rail.frustumCulled = false; this.rail.position.set(0, this.yr, 96);
    for (let i = 0; i < n; i++) { const x = lerp(-664, 664, i / (n - 1)), s = { load: 0, own: 1, m: 1, r: 0, cord: 16, off: 16, cYaw: 1 }; w.hang(s, x, this.yr - 4, 96); const L = w.loads.at(-1); L.i = i; L.x0 = x; L.pr = 24; this.tu.push(L); const a = { x, y: 0, px: 0, py: 0, vx: 0, vy: 0 }, b = { x, y: 0, px: 0, py: 0, vx: 0, vy: 0 }; this.pc.push({ i, a, b, len: 0, s: 0, k: 0 }); }
    this.o = new T.Object3D(); this.ui = { l: this.c.$('#yr'), n: this.c.$('#yrN'), v: this.c.$('#yrV'), g: this.c.$('#gap'), bt: $$('#fee .sw button') }; this.ui.bt.forEach((b, i) => b.addEventListener('click', () => this.c.sc.to(this.rtop + this.len * (i ? .97 : .52)))); this.t = 0; this.lx = null;
    this.led = this.add(new T.Mesh(new T.BoxGeometry(3400, 16, 150), dress(new T.MeshPhysicalMaterial({ color: '#04323e', roughness: .62 }), { key: 'std' }))); this.led.frustumCulled = false; { const g = new T.BoxGeometry(3400, 16, 44); g.translate(0, 0, -53); this.led.userData.lod = g; }
  }
  layout() { super.layout(); this.fy = -(this.H - 38); this.K = (this.H - 92 - 226) / 8.65; if (this.led) this.led.position.set(0, this.fy - 8, 75); }
  len_(i, t) { return val(Math.min(i, t)) * this.K; }
  update(dt) {
    const w = this.w, p = this.p; const T0 = 30 * ss(-.05, .50, p); this.t += (T0 - this.t) * (1 - Math.exp(-dt * 14)); if (Math.abs(T0 - this.t) < .002) this.t = T0; let mv = Math.abs(T0 - this.t) > .002; const mx = ss(.52, .60, p); if (Math.abs(mx - this.mix.value) > .001) { this.mix.value += (mx - this.mix.value) * (1 - Math.exp(-dt * 12)); mv = true; }
    for (const L of this.tu) { const v = Math.min(L.i, this.t), a = val(v) * this.K, q = this.pc[L.i], c = (val(v) - vfee(v)) * this.K, l = a; L.full = a; L.cutL = c; L.len = l; const off = a / 2; if (Math.abs(off - L.off) > .01) { const d = off - L.off, u = L.up, o = L.p; o.x -= u.x * d; o.y -= u.y * d; o.z -= u.z * d; L.off = off; L.cord.off = off; L.cord.len = 16 + off; mv = true; } void q; }
    if (mv) w.wake(); const go = clamp((p - .61) / .28); for (const q of this.pc) { const on = q.i > 0 && go > q.i / 31 * .92 + .02; if (on && !q.s) this.cut(q); else if (!on && q.s) this.back(q); }
    const r = w.step(dt); for (let k = 0; k < 2; k++) for (let i = 1; i < this.n; i++) { const a = this.tu[i - 1].p, b = this.tu[i].p, d = b.x - a.x, m = 2 * this.R + .6; if (d < m && !w.asleep) { const e = (m - d) / 2; a.x -= e; b.x += e; const t = a.vx; a.vx = b.vx * .9; b.vx = t * .9; } }
    const f = this.fall(dt); this.hud(dt); return r || mv || f;
  }
  cut(q) { const L = this.tu[q.i]; q.len = Math.max(2.2, L.cutL); v1.set(L.up.x, L.up.y, L.up.z).normalize(); const y = L.off, X = L.p.x, Yy = L.p.y; q.a.x = X - v1.x * (y - q.len); q.a.y = Yy - v1.y * (y - q.len); q.b.x = X - v1.x * y; q.b.y = Yy - v1.y * y; for (const o of [q.a, q.b]) { o.vx = (Math.random() - .5) * 60; o.vy = -40; } q.a.vx += (Math.random() - .5) * 90; q.s = 1; q.k = 0; q.sl = 0; }
  back(q) { q.s = 0; q.k = 1; q.from = [q.a.x, q.a.y, q.b.x, q.b.y]; }
  fall(dt) {
    const P = this.pc.filter(q => q.s && !(q.sl > .5)); let act = false; for (const q of this.pc) if (!q.s && q.k > 0) { q.k = Math.max(0, q.k - dt * 2.4); act = true; } if (!P.length) return act; const all = this.pc.filter(q => q.s), S = 8, h = Math.min(dt, 1 / 40) / S, R = this.R, fy = this.fy + R, X = 744;
    for (let s = 0; s < S; s++) { for (const q of all) for (const o of [q.a, q.b]) { o.px = o.x; o.py = o.y; if (q.sl > .5) continue; o.vy -= 2300 * h; o.vx *= .9995; o.x += o.vx * h; o.y += o.vy * h; }
      for (let it = 0; it < 3; it++) { for (const q of all) { const { a, b } = q, dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || .01, e = (l - q.len) / l / 2; a.x += dx * e; a.y += dy * e; b.x -= dx * e; b.y -= dy * e; for (const o of [a, b]) { if (o.y < fy) { o.y = fy; o.x += (o.px - o.x) * .35; } if (o.x < -X) o.x = -X; if (o.x > X) o.x = X; } }
        for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const p = all[i], q = all[j]; if (Math.max(p.a.y, p.b.y) + 26 < Math.min(q.a.y, q.b.y) || Math.max(q.a.y, q.b.y) + 26 < Math.min(p.a.y, p.b.y) || Math.max(p.a.x, p.b.x) + 26 < Math.min(q.a.x, q.b.x) || Math.max(q.a.x, q.b.x) + 26 < Math.min(p.a.x, p.b.x)) continue; const [u, v, dx, dy, d] = seg(p, q), m = 2 * R; if (d >= m || d < 1e-5) continue; const nx = dx / d, ny = dy / d, w1 = (1 - u) ** 2 + u * u, w2 = (1 - v) ** 2 + v * v, e = (m - d) / (w1 + w2) * .8; p.a.x -= nx * e * (1 - u); p.a.y -= ny * e * (1 - u); p.b.x -= nx * e * u; p.b.y -= ny * e * u; q.a.x += nx * e * (1 - v); q.a.y += ny * e * (1 - v); q.b.x += nx * e * v; q.b.y += ny * e * v; if (it === 0) { p.sl = Math.max(0, p.sl - .3); q.sl = Math.max(0, q.sl - .3); } } }
      for (const q of all) for (const o of [q.a, q.b]) { o.vx = (o.x - o.px) / h; o.vy = (o.y - o.py) / h; const v = Math.hypot(o.vx, o.vy); if (v > 2600) { o.vx *= 2600 / v; o.vy *= 2600 / v; } } }
    let mv = 0; for (const q of all) { const v = Math.abs(q.a.vx) + Math.abs(q.a.vy) + Math.abs(q.b.vx) + Math.abs(q.b.vy); mv = Math.max(mv, v); } this.quiet = mv < 34 ? (this.quiet || 0) + dt : 0; if (this.quiet > .5) { for (const q of all) { q.sl = 1; for (const o of [q.a, q.b]) o.vx = o.vy = 0; } return act; } return true;
  }
  breeze(x, y, vx, vy) { super.breeze(x, y, vx, vy); const c = this.unproj(x, y, 96); for (const q of this.pc) if (q.s) { const mx = (q.a.x + q.b.x) / 2, my = (q.a.y + q.b.y) / 2; if (Math.abs(mx - c.x) < q.len / 2 + 26 && Math.abs(my - c.y) < 26) { for (const o of this.pc) o.sl = 0; this.quiet = 0; q.a.vx += clamp(vx, -900, 900) * .5; q.b.vx += clamp(vx, -900, 900) * .3; q.a.vy += Math.min(260, Math.abs(vx) * .25 + Math.max(0, -vy) * .3); } } }
  hover(x, y) { const c = this.unproj(x, y, 96); this.hv = c.y < this.yr + 20 && c.y > this.fy + 90 && x > 0 ? clamp(Math.round((c.x + 664) / 1328 * 30), 0, 30) : -1; if (this.hv >= 0 && c.y < this.yr - this.len_(this.hv, this.t) - 40) this.hv = -1; this.c.kick(); }
  hud(dt) { // the figure walks along the ends of the pipes
    const u = this.ui, fee = this.p > .63, h = this.hv ?? -1, tt = h >= 0 ? Math.min(h, this.t) : this.t, t = Math.round(tt), v = fee ? vfee(t) : val(t), a = t === 0 ? 'Today' : 'Year ' + t, b = t === 30 ? (fee ? '$7M' : '$8.65M') : usd(v); if (u._a !== a) u.n.textContent = u._a = a; if (u._b !== b) u.v.textContent = u._b = b; const g = this.p > .84; if (u._g !== g) u.g.classList.toggle('on', u._g = g); if (u._f !== fee) { u._f = fee; u.bt.forEach((x, i) => x.setAttribute('aria-pressed', String(!!i === fee))); u.l.classList.toggle('fee', fee); }
    const x = lerp(-664, 664, tt / 30), y = this.yr - 20 - val(tt) * this.K; if (this.lx === null) { this.lx = x; this.ly = y; } const k = 1 - Math.exp(-dt * 16); this.lx += (x - this.lx) * k; this.ly += (y - this.ly) * k; const q = this.proj(this.lx, this.ly, 96), wd = u.l.offsetWidth / 2, m = 72 * this.c.s, oy = this.top - this.c.v; const X = clamp(q.x, m + wd, this.c.W - m - wd); if (Math.abs(X - (u.x || 0)) > .1 || Math.abs(q.y - oy - (u.y || 0)) > .1 || u.wd !== wd) { u.x = X; u.y = q.y - oy; u.wd = wd; u.l.style.transform = `translate(${(X - wd - (this.c.W - 1512 * this.c.s) / 2).toFixed(1)}px,${(q.y + 14 * this.c.s - oy).toFixed(1)}px)`; } }
  pose() {
    const o = this.o; for (const L of this.tu) { this.place(L, o); const u = v1.set(0, 1, 0).applyQuaternion(o.quaternion).clone(), tp = V(L.p.x, L.p.y, L.p.z).addScaledVector(u, L.off), q = this.pc[L.i], one = this.mix.value < .012 && !q.s && q.k <= 0, main = one ? L.full : L.full - L.cutL; o.position.copy(tp); o.scale.set(this.R, Math.max(main, 1), this.R); o.updateMatrix(); this.t1.setMatrixAt(L.i, o.matrix);
      const e = tp.clone().addScaledVector(u, -main); if (one || L.cutL < .7) { o.scale.set(1e-4, 1e-4, 1e-4); } else if (!q.s && q.k <= 0) { o.position.copy(e); o.scale.set(this.R * .999, L.cutL, this.R * .999); } else { let ax, ay, bx, by; if (q.s) { ax = q.a.x; ay = q.a.y; bx = q.b.x; by = q.b.y; } else { const k = ss(0, 1, 1 - q.k), f = q.from, g = e.clone().addScaledVector(u, -L.cutL); ax = lerp(f[0], e.x, k); ay = lerp(f[1], e.y, k); bx = lerp(f[2], g.x, k); by = lerp(f[3], g.y, k); } v2.set(ax - bx, ay - by, 0).normalize(); o.quaternion.setFromUnitVectors(Y1, v2); o.position.set(ax, ay, 96 + (q.i % 3 - 1) * 3); o.scale.set(this.R, Math.max(2, Math.hypot(ax - bx, ay - by)), this.R); } o.updateMatrix(); this.t2.setMatrixAt(L.i, o.matrix); }
    this.t1.instanceMatrix.needsUpdate = this.t2.instanceMatrix.needsUpdate = true;
  }
}
function seg(p, q) { const ax = p.a.x, ay = p.a.y, dx = p.b.x - ax, dy = p.b.y - ay, ex = q.b.x - q.a.x, ey = q.b.y - q.a.y, rx = ax - q.a.x, ry = ay - q.a.y, a = dx * dx + dy * dy + 1e-9, e = ex * ex + ey * ey + 1e-9, f = ex * rx + ey * ry, c = dx * rx + dy * ry, b = dx * ex + dy * ey, dn = a * e - b * b; let s = dn > 1e-6 ? clamp((b * f - c * e) / dn) : .5, t = (b * s + f) / e; if (t < 0) { t = 0; s = clamp(-c / a); } else if (t > 1) { t = 1; s = clamp((b - c) / a); } const X = q.a.x + ex * t - ax - dx * s, Y = q.a.y + ey * t - ay - dy * s; return [s, t, X, Y, Math.hypot(X, Y)]; }

// ---------------------------------------------------------------- memberships: the only tags with a price
export class Pricing extends Sec {
  constructor(c, el) { super(c, el, { cords: 8, arms: 0, cordCol: PAL[1], cordR: 1.7 }); }
  async init() {
    const w = this.w, W = 420, Hh = 690; this.b = []; const cols = ['#FFFDF8', '#FF6B1A', '#063C49']; const rl = new T.CylinderGeometry(6, 6, 1420, 32); rl.rotateZ(Math.PI / 2); this.rail = this.add(new T.Mesh(rl, metal('#dca55e', .22, 'r'))); this.rail.position.set(0, -402, 84); for (const x of [-676, 676]) this.pin(x, -402, 84);
    for (let i = 0; i < 3; i++) { const x = [-474, 0, 474][i], g = card(W, Hh, { r: 16, clip: 46, holes: [[0, Hh / 2 - 34, 11]], d: 5 }), m = new T.Mesh(g, stock({ color: cols[i], key: 'pl' })), G = new T.Group(); G.add(m, new T.Mesh(ring(17, 4.2, 0, Hh / 2 - 34, 0), metal('#e3b061', .22, 'r'))); this.add(G); const s = { load: 0, own: 1, m: 3, r: 0, cord: 40, off: Hh / 2 - 27, kYaw: 2.2, cYaw: 1.1 }; w.hang(s, x, -408, 84); const L = w.loads.at(-1); L.i = i; L.o = G; L.x0 = x; L.pr = 330; this.b.push({ L, G, el: this.c.$('.p' + (i + 1) + ' .in') }); this.objs.set(L, G); }
  }
  pick(x, y) { for (const { L } of this.b) { const q = this.proj(L.p.x, L.p.y, L.p.z); if (Math.abs(q.x - x) < 210 * q.k && Math.abs(q.y - y) < 345 * q.k) return L; } return null; }
  breeze(x, y, vx, vy) { const L = this.pick(x, y); if (L && Math.abs(vx) > 60) { L.tw = (L.tw || 0) + clamp(vx, -700, 700) * .0011; L.p.fx += clamp(vx, -700, 700) * .5; this.w.wake(); } void vy; }
  drag(L, pt, vx) { super.drag(L, pt, vx * .22); L.goal.x = clamp(L.goal.x, L.x0 - 62, L.x0 + 62); L.goal.y = clamp(L.goal.y, L.hy0 - 8, L.hy0 + 9); }
  // the tags hang close to each other: one that swings knocks its neighbour, nothing slides over the text
  update(dt) {
    const r = this.step(dt), G = 24, P = this.b.map(b => b.L); if (this.w.asleep) return r; for (let n = 0; n < 2; n++) for (let i = 0; i < 2; i++) { const A = P[i], B = P[i + 1], e = A.p.x - A.x0 - B.p.x + B.x0 - G; if (e <= 0) continue; const a = A.goal ? 0 : B.goal ? 1 : .5, v = A.p.vx - B.p.vx; A.p.x -= e * a; B.p.x += e * (1 - a); if (v > 0) { const j = .9 * v; if (A.goal) B.p.vx += 1.8 * v; else if (B.goal) A.p.vx -= 1.8 * v; else { A.p.vx -= j; B.p.vx += j; } } }
    for (const L of P) { const d = L.p.x - L.x0, m = clamp(d, -46, 46); if (m !== d) { L.p.x = L.x0 + m; if (L.p.vx * d > 0) L.p.vx *= -.4; } } return r;
  }
  after() { const c = this.c; for (const { L, G, el } of this.b) { const q = this.proj(L.p.x, L.p.y, L.p.z), r = { x: c.W / 2 + L.x0 * c.s, y: c.H / 2 + (-(-476 - 345) * c.s + this.top) - (c.v + c.H / 2) }; const e = new T.Euler().setFromQuaternion(G.quaternion, 'ZXY'); el.style.transform = `translate(${(q.x - r.x).toFixed(2)}px,${(q.y - r.y).toFixed(2)}px) perspective(${c.D | 0}px) rotateZ(${(-e.z).toFixed(4)}rad) rotateX(${(-e.x).toFixed(4)}rad) rotateY(${e.y.toFixed(4)}rad) scale(${(q.k / c.s).toFixed(4)})`; } }
}

// ---------------------------------------------------------------- how it works: move the hanger and the arm comes level
export class How extends Sec {
  constructor(c, el) { super(c, el, { cords: 26, arms: 8, armCol: PAL[0], armR: 3.2 }); this.lv = 1; }
  async init() {
    const kY = 2.4, sp = { arm: 430, cord: 40, h: 62, yaw: 0, kY, kids: [{ arm: 262, cord: 54, h: 58, yaw: .16, kY, kids: [leaf('acorn', 1.12, 1.1, 50, 40), leaf('taxes', .98, 1.5, 76, 36, { yaw: -.15 })] }, { arm: 276, cord: 26, h: 58, yaw: -.16, kY, kids: [leaf('house', 1.12, 1.9, 72, 34, { yaw: -.42 }), { arm: 216, cord: 54, h: 52, yaw: .2, kY, kids: [leaf('will', .86, 1.2, 62, 34, { yaw: .15 }), leaf('bobber', 1.06, .95, 42, 40)] }] }] };
    await offs(sp); this.X = 234; this.w.damp = 1.7; this.w.vm = 900; this.w.hang(sp, this.X, -66, 170); this.sp = sp; this.pin(this.X, -66, 170); const w = this.w; w.minZ = 50; for (const a of w.arms) { a.arch = 0; a.off = [-.042, .066, -.055, .07][w.arms.indexOf(a)]; }
    const s = await thing('slider'), n = w.arms.length; this.sl = this.add(inst(s.gs[1], s.m, n)); this.slR = s.h.R; const sg = new T.CylinderGeometry(1, 1, 1, 18); sg.translate(0, .5, 0); this.stem = this.add(inst(sg, metal('#dca55e', .22, 'r'), n)); this.top_ = this.add(inst(ring(5.2, 1.6), metal('#dca55e', .22, 'r'), n));
    // life events: each one hangs from the foot of the thing above it
    this.ev = {}; const A = w.arms, at = (n, end) => w.loads.find(L => L.name === n && L.from === end), add = async (name, end, un, s, m, yaw, gap = 26) => { const h = await thing(name), off = (h.h.top || 0) * s, U = at(un, end), M = META[un], foot = -M.b[0][1] * U.spec.s, cord = U.spec.cord + (M.top || 0) * U.spec.s + foot + gap, sp = { load: name, s, m: .001, r: 40, cord, off, yaw, thick: 1 }; w._place(sp, end, end.x, end.y, end.z, 0); const L = w.loads.at(-1), e = this.ev[name] = { L, m, on: 0, len: cord + off }; L.evt = e; await this.load(L); L.cord.hide = true; L.cord.under = [U, foot]; L.nopick = true; this.objs.get(L).visible = false; L.p.r = 0; };
    const [, b, c, d] = A; await add('bootie', b.A, 'acorn', 1.12, .42, -.35); await add('badge', b.B, 'taxes', .84, .5, .2, 20); await add('pennant', c.A, 'house', .84, .4, -.1); await add('umbrella', d.A, 'will', .76, .6, 0, 20); await add('rings', d.B, 'bobber', .95, .3, .3, 6);
    await this.loads(); this.o = new T.Object3D(); this.li = $$('#how .steps li'); this.box = this.c.$('#ev'); $$('#ev button').forEach(x => x.addEventListener('click', () => { const e = this.ev[x.dataset.ev]; this.user = true; this.set(x.dataset.ev, !e.on); })); this.bt = {}; $$('#ev button').forEach(x => this.bt[x.dataset.ev] = x); this.weigh(); w.arms.forEach(a => { a.cur = clamp(a.tar + a.off, .1, .9); w.setPivot(a, a.cur); });
  }
  async loads() { const w = this.w; await Promise.all(w.loads.filter(L => !this.objs.has(L)).map(L => this.load(L))); }
  weigh() { const w = this.w, W = p => { let s = 0; for (const L of w.loads) if (L.from === p && !(L.evt && !L.evt.on)) s += L.p.m; for (const a of w.arms) if (a.cord.a === p) s += W(a.A) + W(a.B) + .42; return s; }; for (const a of w.arms) { const l = W(a.A), r = W(a.B); a.tar = clamp(r / (l + r), .08, .92); } }
  set(n, on) {
    const e = this.ev[n], L = e.L; if (!!e.on === on) return; e.on = on ? 1 : 0; this.bt[n].setAttribute('aria-pressed', String(on));
    if (on) { L.p.m = e.m; L.p.w = 1 / e.m; L.p.x = L.from.x + 4; L.p.y = L.from.y - e.len * .74; L.p.z = L.from.z - 14; L.p.vx = L.p.vz = 0; L.p.vy = -120; L.cord.len = e.len; L.cord.hide = false; L.nopick = false; this.objs.get(L).visible = true; }
    else { L.cord.len = 1e7; L.cord.hide = true; L.nopick = true; L.p.r = 0; L.goal = null; L.yawV += 2; } // the cord is cut and it drops out of the picture
    this.weigh(); this.wait = .55; this.w.wake(); }
  drop() { for (const k in this.ev) { const { L, on } = this.ev[k]; if (!on && L.p.m > .01 && L.p.y < -this.H - 280) { L.p.m = .001; L.p.w = 0; L.p.vy = 0; this.objs.get(L).visible = false; } } }
  update(dt) {
    const p = this.p, st = p < .27 ? 0 : p < .60 ? 1 : 2; if (st !== this.st) { this.st = st; this.li.forEach((l, i) => l.classList.toggle('on', i === st)); this.box.classList.toggle('on', st === 2); if (st < 2) { for (const k in this.ev) this.set(k, false); this.user = false; } this.w.wake(); } if (st === 2 && !this.user) { this.set('bootie', p > .66); this.set('badge', p > .84); }
    this.drop(); this.wait = Math.max(0, (this.wait || 0) - dt); const k = st === 0 ? 0 : st === 1 ? ss(.29, .50, p) : 1; let mv = false; for (const a of this.w.arms) { const t = a.tar + a.off * (1 - k), sp = this.wait > 0 ? 0 : st === 2 ? 3.2 : 12, d = (t - a.cur) * (1 - Math.exp(-dt * sp)); if (Math.abs(t - a.cur) > .0004) { mv = true; a.cur += d; this.w.setPivot(a, clamp(a.cur, .06, .94)); this.w.wake(); } } return this.w.step(dt) || mv;
  }
  pose() { super.pose(); const o = this.o, w = this.w; w.arms.forEach((a, i) => { const f = v1.set(lerp(a.A.x, a.B.x, a.s), lerp(a.A.y, a.B.y, a.s), lerp(a.A.z, a.B.z, a.s)).clone(); v2.set(a.P.x - f.x, a.P.y - f.y, a.P.z - f.z); const l = v2.length(); o.quaternion.setFromUnitVectors(Y1, v2.normalize()); o.position.copy(f); o.scale.set(1.9, l - 3, 1.9); o.updateMatrix(); this.stem.setMatrixAt(i, o.matrix); o.position.set(a.P.x, a.P.y, a.P.z); o.scale.setScalar(1); o.updateMatrix(); this.top_.setMatrixAt(i, o.matrix); const yw = Math.atan2(-(a.B.z - a.A.z), a.B.x - a.A.x); o.quaternion.multiply(qb.setFromAxisAngle(Y1, yw)); o.position.copy(f).addScaledVector(v2, 1); o.scale.setScalar(this.slR * 1.18); o.updateMatrix(); this.sl.setMatrixAt(i, o.matrix); }); this.sl.instanceMatrix.needsUpdate = this.stem.instanceMatrix.needsUpdate = this.top_.instanceMatrix.needsUpdate = true; }
}

// ---------------------------------------------------------------- advisors: thirteen portraits on one frame
export class Advisors extends Sec {
  constructor(c, el) { super(c, el, { cords: 40, arms: 16, armR: 2.4 }); this.gk = 2.8; }
  async init() {
    const A = this.c.A, li = $$('#advisors .names li'), n = li.length, im = await Promise.all(li.map((_, i) => createImageBitmapFrom(A['p' + i]))); const S = 420, at = atlas(S, S, 4, 4, (g, i) => { if (i < n) { g.fillStyle = '#e2e0dc'; g.fillRect(0, 0, S, S); const b = im[i], z = i < 4 ? 1.10 : 1.02; g.drawImage(b, S / 2 - S * z / 2, S / 2 - S * z / 2 + (i < 4 ? 14 : 0), S * z, S * z); } });
    const R = 76, g = new T.CylinderGeometry(R, R, 5, 96, 1); g.rotateX(Math.PI / 2); const p = g.attributes.position, q = g.attributes.normal, uv = new Float32Array(p.count * 2), sd = new Float32Array(p.count); for (let i = 0; i < p.count; i++) { uv[i * 2] = p.getX(i) / R * .5 + .5; uv[i * 2 + 1] = p.getY(i) / R * .5 + .5; const z = q.getZ(i); sd[i] = z > .5 ? 1 : z < -.5 ? -1 : 0; if (z < -.5) uv[i * 2] = 1 - uv[i * 2]; } g.setAttribute('uv', new T.BufferAttribute(uv, 2)); g.setAttribute('aSide', new T.BufferAttribute(sd, 1)); iatt(g, 'aCell', li.flatMap((_, i) => [i % 4, i / 4 | 0]), 2); iatt(g, 'aTint', li.flatMap(() => [1, 1, 1]), 3);
    this.im = this.add(inst(g, stock({ map: at, atlas: new T.Vector2(4, 4), rough: .5, key: 'ph', back: '#00303C', backMap: `if(vSd<-.4){ vec2 z=(vUv0-.5)*vec2(94.,63.)/.62; diffuseColor.rgb=vec3(0.,.030,.045); vec2 m=z+vec2(31.2,21.); m.y=42.-m.y; float e=.6; float inR=step(0.,m.y)*step(m.y,42.); float dl=m.x-(41.36-m.y*23.42/42.); float d1=smoothstep(-e,e,dl)*step(m.x,42.2)+step(42.2,m.x)*smoothstep(21.+e,21.-e,length((m-vec2(42.2,21.))*vec2(21./20.2,1.))); float t0=m.x-(16.53-m.y*16.53/42.), t1=(41.36-m.y*41.36/42.)-m.x; float d2=smoothstep(-e,e,t0)*smoothstep(-e,e,t1); float mk=clamp(d1+d2,0.,1.)*inR; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103),mk); }` }), n));
    this.rm = this.add(inst(new T.TorusGeometry(R, 3.1, 16, 110), metal('#dfa964', .2, 'r'), n)); this.ey = this.add(inst(ring(5, 1.5, 0, R + 7.6, 0), metal('#dfa964', .2, 'r'), n));
    const w = this.w; w.rig = 1; w.damp = 1.3; const rows = [-664, -868, -1072], X = i => (i - (n - 1) / 2) * 101, ord = [0, 7, 4, 9, 1, 5, 12, 2, 10, 6, 3, 8, 11], lv = i => rows[[0, 2, 1][i % 3]]; this.L = [];
    const tree = (a, b, y) => { if (a === b) { const cy = lv(a); return { W: 1, x: X(a), leaf: ord[a], i: a, cy, y }; } const m = (a + b) >> 1, l = tree(a, m, y - 35), r = tree(m + 1, b, y - 35), x = (l.W * l.x + r.W * r.x) / (l.W + r.W); return { W: l.W + r.W + w.rig, x, y, l, r }; }; const t = tree(0, n - 1, -424);
    const spec = (t, py) => t.l ? { arm: t.r.x - t.l.x, cord: py - t.y, h: 16, yaw: 0, kY: 9, kids: [spec(t.l, t.y - 16), spec(t.r, t.y - 16)] } : { load: 0, own: 1, m: 1, r: 0, cord: py - t.cy - R - 9, off: R + 9, kYaw: 1.5, cYaw: .5, id: t.leaf }; w.hang(spec(t, -92), t.x, -92, 120); this.pin(t.x, -92, 120);
    w.loads.forEach(L => { L.i = L.spec.id; L.pr = R + 4; const e = li[L.i]; L.lab = e; L.lx = L.p.x; L.ly = L.p.y; e.style.left = (75.6 + L.p.x / 10) + 'rem'; e.style.top = (-L.p.y + R + 13) / 10 + 'rem'; }); this.o = new T.Object3D(); this.root = w.p[0]; if (!matchMedia('(prefers-reduced-motion: reduce)').matches) w.loads.forEach(L => { L.back = 1; L.yaw = L.yaw0 = (L.i % 2 ? 1 : -1) * Math.PI; L.ky = 1.9; L.cy = 2.3; L.lab.style.opacity = 0; }); this.turn = w.loads.filter(L => L.back);
  }
  update(dt) {
    if (this.turn.length) { const c = this.c; let k = 0; for (const L of this.turn) { if (L.back === 1) { const q = this.proj(L.lx, L.ly, 120); if (q.y > c.H * (.93 - .10 * q.x / c.W)) continue; L.wait = (L.wait ?? .12 * q.x / c.W + .05 * (k++ % 5)) - dt; if (L.wait > 0) { this.w.wake(); continue; } L.back = 2; L.yaw0 = 0; this.w.wake(); } else if (Math.abs(L.yaw) < .02 && Math.abs(L.yawV) < .06) { L.back = 0; L.ky = 1.5; L.cy = .5; L.lab.style.opacity = ''; } } if (this.turn.some(L => !L.back)) this.turn = this.turn.filter(L => L.back); }
    return this.step(dt);
  }
  pose() { const o = this.o; for (const L of this.w.loads) { this.place(L, o); o.updateMatrix(); this.im.setMatrixAt(L.i, o.matrix); this.rm.setMatrixAt(L.i, o.matrix); this.ey.setMatrixAt(L.i, o.matrix); } this.im.instanceMatrix.needsUpdate = this.rm.instanceMatrix.needsUpdate = this.ey.instanceMatrix.needsUpdate = true; }
  after() { const c = this.c, H = this.w.loads.find(L => L.goal), h = H && this.proj(H.p.x, H.p.y, H.p.z); for (const L of this.w.loads) { const q = this.proj(L.p.x, L.p.y - 89, L.p.z), x = q.x - c.W / 2 - L.lx * c.s, y = q.y - (this.top - c.v) - (89 - L.ly) * c.s; L.lab.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; if (L.back) L.lab.style.opacity = ss(.35, .95, Math.cos(L.yaw)).toFixed(3); else { const o = h && H !== L ? ss(70, 104, Math.hypot((q.x - h.x) * .72, q.y + 12 * h.k - h.y) / h.k) : 1; if (o !== (L.op ?? 1)) { L.op = o; L.lab.style.opacity = o < 1 ? o.toFixed(3) : ''; } } } }
}
async function createImageBitmapFrom(u) { return createImageBitmap(await (await fetch(u)).blob()); }

// ---------------------------------------------------------------- two thousand and sixteen paper houses
export class Homes extends Sec {
  constructor(c, el) { super(c, el, { cords: 0, arms: 0 }); }
  async init() {
    const g = new T.BufferGeometry(), P = [], F = (...q) => { for (let i = 1; i < q.length - 1; i++) P.push(...q[0], ...q[i], ...q[i + 1]); }, w = 8.4, d = 6.6, h = 9.5, r = 17.4, o = 1.9, e = .9; F([-w, 0, d], [w, 0, d], [w, h, d], [0, r, d], [-w, h, d]); F([w, 0, -d], [-w, 0, -d], [-w, h, -d], [0, r, -d], [w, h, -d]); F([w, 0, d], [w, 0, -d], [w, h, -d], [w, h, d]); F([-w, 0, -d], [-w, 0, d], [-w, h, d], [-w, h, -d]); const sl = (r - h) / w, ex = w + o, ey = h - sl * o + e; F([0, r + e, d + o], [ex, ey, d + o], [ex, ey, -d - o], [0, r + e, -d - o]); F([0, r + e, -d - o], [-ex, ey, -d - o], [-ex, ey, d + o], [0, r + e, d + o]);
    for (let i = 1; i < P.length; i += 3) P[i] -= 9; g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); const roof = new Float32Array(P.length / 3); for (let i = 0; i < roof.length; i++) roof[i] = i >= roof.length - 12 ? 1 : 0; g.setAttribute('aRf', new T.BufferAttribute(roof, 1));
    // the big house, in section units: x from the centre, y down from the shelf
    const cx = 404, by = 824, hw = 258, wh = 316, ap = 566, ov = 50, eye = 480, mg = 7, rnd = mul(29), inR = (x, a, c, y, t, b) => x > a && x < c && y > t && y < b;
    const kind = (x, y) => { const X = x - cx, Y = by - y; if (Y < 0) return 0; const rf = ap - Math.abs(X) * (ap - wh + 34) / (hw + ov); if (Y > rf) return inR(X, 118, 184, Y, 200, ap + 8) && Y > rf ? 3 : 0; if (Y > rf - 82 && Math.abs(X) < hw + ov) return 2; if (Math.abs(X) > hw || Y > rf - 82) return 0; if (Math.abs(X) < 44 + mg && (Y < 124 || Math.hypot(X, Y - 124) < 44 + mg)) return 0; if (inR(Math.abs(X), 108 - mg, 190 + mg, Y, 132 - mg, 216 + mg)) return 0; if (Math.hypot(X, Y - 326) < 34 + mg) return 0; return 1; };
    const N = this.N = 2016, SN = this.SN = 236; this.st = []; for (let i = 0; i < SN; i++) { const u = (i + .5) / SN, x = cx - hw - ov + u * 2 * (hw + ov); this.st.push({ x, X: x, z: 0, hs: [], ax: 0, az: 0, vx: 0, vz: 0, f: 1.7 + rnd() * .7, o: 0, vo: 0, k: rnd(), ph: rnd() * 6.28 }); } for (let i = SN - 1; i > 0; i--) { const j = rnd() * (i + 1) | 0; void j; } const zs = Array.from({ length: SN }, (_, i) => 40 + 148 * ((i * .618034) % 1)); this.st.forEach((s, i) => { s.z = zs[i]; s.kz = 1902 / (1902 - s.z); s.X = s.x; s.x = s.X / s.kz; });
    // as many as there is room for on every string, 2016 in all
    let len = 0; const ext = this.st.map(s => { const v = []; for (let y = 40; y < by; y += 2) { const k = kind(s.X, y); if (k) v.push(y); if (k === 3) v.push(y); } len += v.length; return v; }); let acc = 0, put = 0; ext.forEach((v, i) => { acc += v.length / len * N; const m = Math.round(acc) - put; put += m; const s = this.st[i], j0 = rnd(); for (let j = 0; j < m; j++) { const y = v[Math.min(v.length - 1, Math.floor((j + .25 + .5 * ((j0 + j * .37) % 1)) / m * v.length))]; s.hs.push({ y: eye + (y - eye) / s.kz, t: kind(s.X, y) }); } });
    const tint = new Float32Array(N * 3), C1 = lin('#FBF6EC'), C2 = lin('#FF6B1A'), C3 = lin('#EADFC9'), C4 = lin('#F4E7D2'); this.ho = []; let q = 0; this.st.forEach((s, si) => s.hs.forEach(H => { const c = H.t === 2 ? C2 : H.t === 3 ? C2 : rnd() < .5 ? C1 : rnd() < .5 ? C3 : C4, v = .92 + rnd() * .14; tint.set([c.x * v, c.y * v, c.z * v], q * 3); this.ho.push({ s: si, y: H.y, yaw: (rnd() - .5) * 1.5 + (rnd() < .5 ? .35 : -.35), dy: 0, vy: 0, sc: 1.02 + rnd() * .34, ph: rnd() * 6.28 }); q++; })); this.N = q; g.setAttribute('aT', new T.InstancedBufferAttribute(tint, 3));
    const m = dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .85, side: T.DoubleSide, flatShading: false }), { key: 'home', vh: 'attribute vec3 aT; attribute float aRf; varying vec3 vT; varying float vR; varying vec3 vO;', vb: 'vT=aT; vR=aRf; vO=position;', fh: 'varying vec3 vT; varying float vR; varying vec3 vO;', fc: 'float win=0.; if(vR<.5&&abs(vO.z)>6.5){ vec2 q=vec2(abs(vO.x)-4.1,vO.y+3.4); win=smoothstep(1.75,1.35,max(abs(q.x),abs(q.y))); vec2 dr=vec2(vO.x,vO.y+6.4); win=max(win,smoothstep(1.7,1.4,abs(dr.x))*step(dr.y,1.9)); } diffuseColor.rgb=vT*(vR>.5?1.:.93); diffuseColor.rgb*=1.-.74*win;', fo: 'if(!gl_FrontFacing) outgoingLight*=.62;' });
    this.im = this.add(inst(g, m, N)); const tg = new T.CylinderGeometry(.5, .5, 1, 5, 1, true); tg.translate(0, -.5, 0); this.th = this.add(inst(tg, dress(new T.MeshPhysicalMaterial({ color: '#8fb0b2', roughness: .8 }), { key: 'std' }), SN), false); this.o = new T.Object3D(); this.live = 1;
    const bd = await board(this.c.A); this.sh = new T.Mesh(bd.g, bd.m); this.sh.userData.lod = bd.sg; this.sh.frustumCulled = false; this.sh.position.set(0, 19, 0); this.sh.scale.z = .66; this.add(this.sh);
    for (const s of this.st) { s.a = (s.k < .5 ? -1 : 1) * (70 + 250 * rnd()); s.dl = clamp((s.X - cx + hw + ov) / 2 / (hw + ov)); }
    this.rv = $$('#homes .rev'); this.i = 0; const go = d => { this.rv[this.i].classList.remove('on'); this.i = (this.i + d + 4) % 4; this.rv[this.i].classList.add('on'); this.puff(d); }; this.c.$('#rN').addEventListener('click', () => go(1)); this.c.$('#rP').addEventListener('click', () => go(-1));
  }
  puff(d) { for (const s of this.st) { s.vx += d * .46 * (1 - .6 * s.dl); s.vo += (s.k - .5) * 260; } this.live = 1; }
  pick() { return null; } hover() { }
  breeze(px, py, vx, vy) { const sp = Math.hypot(vx, vy); if (sp < 30) return; const c = this.c; for (const s of this.st) { const k = c.D / (c.D - s.z * c.s), sx = c.W / 2 + s.x * c.s * k; if (Math.abs(sx - px) > 110) continue; const f = 1 - Math.abs(sx - px) / 110; s.vx += clamp(vx, -1500, 1500) * .00030 * f; s.vz += clamp(vy, -1500, 1500) * .00012 * f; this.live = 1; } for (const h of this.ho) { const s = this.st[h.s], k = c.D / (c.D - s.z * c.s), sx = c.W / 2 + s.x * c.s * k, Y = -this.top - (h.y + s.o) * c.s, sy = c.H / 2 - (Y + c.v + c.H / 2) * k; if (Math.abs(sx - px) < 90 && Math.abs(sy - py) < 90) h.vy += clamp(vx, -1500, 1500) * .010 * (1 - Math.hypot(sx - px, sy - py) / 128); } }
  gust(v) { if (Math.abs(v) < 40) return; const k = clamp(v / this.c.s, -2200, 2200), t = performance.now() * .001; this.live = 1; for (const s of this.st) { s.vx += k * .0000062 * Math.sin(s.x * .011 + t * 1.6); s.vz += k * .000005 * Math.cos(s.x * .017 + t); } }
  update(dt) {
    const pr = clamp((this.c.v + this.c.H - this.top) / this.c.H); if (pr !== this.pr0) { this.pr0 = pr; this.live = 1; } if (!this.live) return false; let m = 0;
    for (const s of this.st) { const e = ss(0, 1, clamp((pr - .30 - s.dl * .16) / .42)), t = s.a * (1 - e); s.vo += ((t - s.o) * 46 - s.vo * 9.5) * dt; s.o += s.vo * dt; const w2 = s.f * s.f; s.vx += (-s.ax * w2 * 1.6 - s.vx * 1.9) * dt; s.vz += (-s.az * w2 * 1.6 - s.vz * 1.9) * dt; s.ax += s.vx * dt; s.az += s.vz * dt; m = Math.max(m, Math.abs(s.vx) * 6 + Math.abs(s.vz) * 6 + Math.abs(s.ax) + Math.abs(s.az) + Math.abs(s.vo) * .02 + Math.abs(t - s.o) * .02); }
    for (const h of this.ho) { h.vy += (-h.dy * 2.2 - h.vy * 1.5) * dt; h.dy += h.vy * dt; m = Math.max(m, (Math.abs(h.vy) + Math.abs(h.dy)) * .06); } if (m < .004) this.live = 0; return true;
  }
  pose() {
    const o = this.o, a = this.im.instanceMatrix.array, b = this.th.instanceMatrix.array; for (let i = 0; i < this.N; i++) { const h = this.ho[i], s = this.st[h.s], L = h.y + s.o + 19, sx = Math.sin(s.ax), sz = Math.sin(s.az), cy = Math.cos(s.ax) * Math.cos(s.az), show = h.y + s.o > 14; o.position.set(s.x + sx * L, 19 - 38 - cy * (L - 38), s.z + sz * L); o.rotation.set(s.az, h.yaw + h.dy, s.ax, 'ZXY'); o.scale.setScalar(show ? h.sc : 1e-4); o.updateMatrix(); o.matrix.toArray(a, i * 16); }
    this.st.forEach((s, i) => { const L = s.hs.at(-1).y + s.o - 8; o.position.set(s.x, -19, s.z); o.rotation.set(s.az, 0, s.ax, 'ZXY'); o.scale.set(.75, Math.max(1, L), .75); o.updateMatrix(); o.matrix.toArray(b, i * 16); }); this.im.instanceMatrix.needsUpdate = this.th.instanceMatrix.needsUpdate = true;
  }
  sync() { }
}
const mul = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------------------------------------------------------------- press: five stars that answer to the review
export class Press extends Sec {
  constructor(c, el) { super(c, el, { cords: 8, arms: 0 }); this.gk = 2.8; }
  async init() {
    const w = this.w, xs = [-560, -292, -14, 262, 536], ln = [150, 84, 172, 100, 158]; for (let i = 0; i < 5; i++) { const s = leaf('star', 1.62, 1, 0, ln[i], { yaw: [-.2, .16, -.1, .2, -.16][i], cYaw: .5 }); await offs(s); w.hang(s, xs[i], -64, 120); this.pin(xs[i], -64, 120); w.loads.at(-1).pr = 80; } await this.loads(); this.uh = { value: 0 };
    const L = w.loads[4], o = this.objs.get(L).children[0]; const t = await thing('star'); const m = t.m.clone(); m.userData = {}; dress(m, { key: 'half', uniforms: { uHf: this.uh }, vh: 'varying float vX;', vb: 'vX=position.x;', fh: 'varying float vX; uniform float uHf;', fc: 'float hf=uHf*step(0.,vX); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.004,.040,.055),hf);', fr: 'metalnessFactor=0.;'.replace('metalnessFactor=0.;', '') + 'roughnessFactor=mix(roughnessFactor,.55,uHf*step(0.,vX));' }); o.material = m;
    this.pr = $$('#pl .pr'); this.pr.forEach((p, i) => p.firstElementChild.addEventListener('click', () => this.show(i))); this.show(0, true);
  }
  show(i, quiet) { this.i = i; this.pr.forEach((p, k) => { p.classList.toggle('on', k === i); p.firstElementChild.setAttribute('aria-expanded', String(k === i)); }); const r = +this.pr[i].dataset.r; this.uh.value = r === 4.5 ? 1 : 0; this.w.loads.forEach((L, k) => { const full = r > k, b = [-.2, .16, -.1, .2, -.16][k]; L.yaw0 = full ? b : Math.PI / 2 + b * .3; if (!quiet) L.yawV += full ? 4.2 - k * .3 : 2.2; }); this.w.wake(); this.c.kick(); }
}

// ---------------------------------------------------------------- questions: a plumb line for straight answers
export class Faq extends Sec {
  constructor(c, el) { super(c, el, { cords: 4, arms: 0, cordCol: PAL[1], cordR: 1.7 }); this.gk = 2.4; }
  async init() { const s = leaf('plumb', 2.05, 3, 0, 470, { yaw: .4 }); await offs(s); this.w.hang(s, -262, -62, 150); this.pin(-262, -62, 150); this.w.loads[0].pr = 100; await this.loads(); $$('#faq .qa').forEach((q, i) => q.firstElementChild.addEventListener('click', () => { const on = !q.classList.contains('on'); $$('#faq .qa').forEach(x => { x.classList.remove('on'); x.firstElementChild.setAttribute('aria-expanded', 'false'); }); if (on) { q.classList.add('on'); q.firstElementChild.setAttribute('aria-expanded', 'true'); } const L = this.w.loads[0]; L.p.vx += 190; L.yawV += 3; this.w.wake(); void i; })); }
}

// ---------------------------------------------------------------- the cord by the window
export class End extends Sec {
  constructor(c, el) { super(c, el, { cords: 6, arms: 0, cordCol: PAL[2], cordR: 1.5 }); }
  async init() { const w = this.w; this.o_ = await make('handle'); this.o_.scale.setScalar(1.35); this.add(this.o_); w.hang({ load: 0, own: 1, m: 2, r: 0, cord: 214, off: 84 }, 392, -84, 160); this.pin(392, -84, 160); const L = this.L = w.loads[0]; L.pr = 120; this.cl = 298; L.cord.off = 0; L.cord.len = this.cl; L.cord.hide = true; this.open = 0; this.tar = 0; this.objs.set(L, this.o_); w.damp = 1.1; const b = this.c.$('#endCta'); b.addEventListener('pointerenter', () => { L.p.vy -= 260; L.yawV += 1.2; w.wake(); });
    // out of the picture the whole mobile hangs in the window: only its shadow comes in, over the footer
    const g = this.gh = new Sec(this.c, this.el, { cords: 20, arms: 8, cordR: 1.5, armR: 4.2 }); g.lv = 1; const S = .92, sp = { arm: 330, cord: 90, h: 30, yaw: -.10, kids: [
      { arm: 250, cord: 66, h: 24, yaw: .16, kids: [leaf('umbrella', .86, 2.1, 0, 30), { arm: 196, cord: 96, h: 20, yaw: -.2, kids: [leaf('acorn', 1.05, .9, 0, 50), leaf('bootie', 1.0, 1.0, 0, 86)] }] },
      { arm: 262, cord: 44, h: 24, yaw: -.16, kids: [{ arm: 206, cord: 84, h: 20, yaw: .2, kids: [leaf('bobber', .95, .8, 0, 70), leaf('rings', 1.0, .7, 0, 40)] }, leaf('house', 1.1, 1.7, 0, 60)] }] };
    const big = n => { if (n.kids) { n.arm *= S; n.h *= S; n.kids.forEach(big); } else n.s *= S; n.cord *= S; }; big(sp); await offs(sp); g.w.damp = .8; g.w.lev = 2; g.w.hang(sp, -560, -352, 250); await g.loads(); g.g.traverse(o => { if (o.isMesh) { o.userData.ghost = true; o.frustumCulled = false; } }); this.g.add(g.g); g.g.visible = true; }
  pose() { super.pose(); this.gh.pose(); }
  sync() { super.sync(); this.gh.sync(); }
  gust(v) { super.gust(v); this.gh.gust(v * .8); }
  breeze(x, y, vx, vy) { super.breeze(x, y, vx, vy); const w = this.gh.w; for (const L of w.loads) { const q = this.proj(L.p.x + .868 * L.p.z, L.p.y - .806 * L.p.z, 0), r = 130 * this.c.s, d = Math.hypot(q.x - x, q.y - y); if (d < r) { const f = (1 - d / r) * L.p.m; L.p.fx += clamp(vx, -900, 900) * f * 1.1; L.p.fy += clamp(vy, -900, 900) * f * .3; L.tw = (L.tw || 0) + clamp(vx, -900, 900) * .009 * (1 - d / r); w.wake(); } } }
  // the handle works the blinds: they follow the pull, a full pull or a tap turns them over, scrolling on takes them back
  take(L, pt) { super.take(L, pt); this.tk = performance.now(); this.pull = 0; this.o0 = this.tar; this.o1 = this.open < .5 ? 1 : .03; }
  release(L) { super.release(L); const tap = this.pull < 12 && performance.now() - this.tk < 280; if (tap) { L.p.vy -= 640; } if (tap || this.pull > 46) { this.man = this.o1; this.my = this.c.v; } this.pull = 0; this.w.wake(); }
  drag(L, pt, vx) { super.drag(L, pt, vx * .3); }
  update(dt) {
    const L = this.L, w = this.w, c = this.c, a = clamp((c.v + c.H - this.top) / c.H, 0, 2), auto = ss(.42, 1.52, a) * .97 + .03; if (this.man !== undefined && !L.goal && Math.abs(c.v - this.my) > 240 * c.s) this.man = undefined; this.tar = L.goal ? lerp(this.o0, this.o1, clamp(this.pull / 84)) : this.man ?? auto; const len = this.cl + 74 * this.open;
    if (L.goal) { this.pull = clamp(-84 - L.goal.y - this.cl - 74 * this.o0, 0, 130); L.cord.len = clamp(-84 - L.goal.y, len, len + 120); } else L.cord.len += (len - L.cord.len) * (1 - Math.exp(-dt * 9)); const o = this.tar - this.open; let mv = Math.abs(o) > .0008; if (mv) { this.open += o * (1 - Math.exp(-dt * (this.man !== undefined ? 4 : 7))); w.wake(); } if (U.uOpen.value !== this.open) { U.uOpen.value = this.open; mv = true; } const sh = this.gh.w.step(dt); return w.step(dt) || mv || sh;
  }
  extra() { const L = this.L, u = L.up, jx = L.p.x + u.x * 84, jy = L.p.y + u.y * 84, jz = L.p.z + u.z * 84; this.cords.add(L.from.x, L.from.y, L.from.z, jx, jy, jz, 0, this.cr, this.cc); const q = this.o_.quaternion; for (const k of [-1, 1]) { v1.set(k * 104, 14, 0).applyQuaternion(q); this.cords.add(jx, jy, jz, L.p.x + v1.x, L.p.y + v1.y, L.p.z + v1.z, 0, this.cr * .9, this.cc); } }
}
