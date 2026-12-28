import * as T from 'three';
import { Sec, clamp, lerp, ss } from './sec.js';
import { PAL, Cords } from './parts.js';
import { U, dress, lin } from './gl.js';
import { make, META, thing, tex } from './obj.js';
import { card, ring, stock, metal, lacquer, atlas, inst, iatt } from './kit.js';
import HEAP from './heap.json';
const M4 = new T.Matrix4(), V = (x, y, z) => new T.Vector3(x, y, z), v1 = V(), v2 = V(), qa = new T.Quaternion(), qb = new T.Quaternion(), Y1 = V(0, 1, 0), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const TOP = {}; // attach height of every thing, in its own units
const leaf = (load, s, m, r, cord, o = {}) => ({ load, s, m, r, cord, ...o });
async function offs(spec) { if (spec.kids) { for (const k of spec.kids) await offs(k); } else if (spec.load && !spec.own) { await thing(spec.load); spec.off = (META[spec.load].top || 0) * spec.s; } }

// ---------------------------------------------------------------- hero: a table full of life, lifted by one handle
export class Hero extends Sec {
  constructor(c, el) { super(c, el, { cords: 30, arms: 10 }); }
  async init() {
    const w = this.w, sp = this.spec = { arm: 330, cord: 30, h: 30, yaw: -.12, kids: [
      { arm: 236, cord: 66, h: 24, yaw: .34, kids: [leaf('umbrella', .86, 2.1, 78, 30), { arm: 196, cord: 96, h: 20, yaw: -.42, kids: [leaf('acorn', 1.0, .9, 44, 60), leaf('taxes', .86, 1.2, 66, 40, { yaw: -.16 })] }] },
      { arm: 250, cord: 44, h: 24, yaw: -.30, kids: [{ arm: 210, cord: 104, h: 20, yaw: .36, kids: [leaf('will', .84, 1.0, 60, 44, { yaw: .2 }), { arm: 150, cord: 78, h: 16, yaw: -.5, kids: [leaf('bobber', .84, .7, 34, 46), leaf('bootie', .98, .95, 46, 40, { yaw: -.35 })] }] }, leaf('house', 1.04, 1.7, 66, 74, { yaw: -.46 })] }] };
    await offs(sp); this.rx = 352; const { root } = w.hang(sp, this.rx, -178, 176); this.root = root; root.fixed = true; w.minZ = 40;
    this.handle = await make('handle'); this.handle.scale.setScalar(.98); this.add(this.handle); this.hp = { x: this.rx, y: -100, ox: 0, oy: 0, vx: 0, vy: 0, tilt: 0 };
    await this.loads(); await this.table();
    this.grip = { p: { x: 0, y: 0, z: 176, r: 62, m: 1, fx: 0, fy: 0 }, grip: true, pr: 74 };
    // everything starts where it was left on the table
    for (const L of w.loads) { const r = HEAP[L.name]; L.rest = r; L.restQ = new T.Quaternion(...r.q); L.lie = 1; L.p.w = 0; }
    this.t = -1; this.first = true;
  }
  async table() {
    const A = this.c.A, g = new T.BufferGeometry(), P = [], N = [], UV = [], I = [], X = 1700, D = 330, Hh = 38, R = 11, pr = []; for (let i = 0; i <= 10; i++) { const a = i / 10 * Math.PI / 2; pr.push([D - R + Math.sin(a) * R, -R + Math.cos(a) * R, Math.sin(a), Math.cos(a)]); } for (let i = 0; i <= 10; i++) { const a = i / 10 * Math.PI / 2; pr.push([D - R + Math.cos(a) * R, -Hh + R - Math.sin(a) * R, Math.cos(a), -Math.sin(a)]); } const pf = [[0, 0, 0, 1], ...pr, [0, -Hh, 0, -1]]; let L = 0; const ls = pf.map((p, i) => L += i ? Math.hypot(p[0] - pf[i - 1][0], p[1] - pf[i - 1][1]) : 0);
    for (const x of [-X, X]) pf.forEach((p, i) => { P.push(x, p[1], p[0]); N.push(0, p[3], p[2]); UV.push((x + X) / (2 * X) * 1.0, 1 - ls[i] / 746); }); const n = pf.length; for (let i = 0; i < n - 1; i++) I.push(i, i + 1, n + i, n + i, i + 1, n + i + 1);
    g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(UV, 2)); g.setIndex(I);
    const [c, nm, o] = A.c_table ? await Promise.all([tex(A.c_table, true, true), tex(A.n_table, false, true), tex(A.o_table, false, true)]) : [null, null, null]; const m = dress(new T.MeshPhysicalMaterial({ color: c ? 0xffffff : '#b98d58', map: c, normalMap: nm, roughnessMap: o, roughness: c ? 1 : .55, metalness: 0 }), { key: 'table' }); this.tab = new T.Mesh(g, m); this.tab.frustumCulled = false; this.add(this.tab);
  }
  layout() { super.layout(); this.ty = -(this.H - 112); if (this.tab) { this.tab.position.set(0, this.ty, 0); this.w.floor = { y: this.ty, mu: .5 }; } this.yHi = -104; this.yLo = this.ty + 262; this.t = -1; if (this.first && this.root) this.settle(); }
  settle() { // the resting state, put together directly
    const w = this.w; this.first = false; this.lift(0, true); const arms = w.arms, heap = this.ty + 214; arms.forEach((a, i) => { const y = heap + (arms.length - i) * 9, x0 = this.root.x + [0, -118, -150, 120, 70, 128][i], c = Math.cos(a.yaw * .5), s = Math.sin(a.yaw * .5), k = .86; a.sup = [y - (i % 2) * 7, y - ((i + 1) % 2) * 7]; const L = a.len, al = L * a.s; a.A.x = x0 - al * c; a.B.x = x0 + (L - al) * c; a.A.y = a.sup[0]; a.B.y = a.sup[1]; a.A.z = 178 - al * s * k; a.B.z = 178 + (L - al) * s * k; a.P.x = x0; a.P.y = y + a.h; a.P.z = 178; });
    for (const L of w.loads) { const r = L.rest; L.lie = 1; L.p.w = 0; L.p.x = r.x; L.p.y = this.ty + r.y; L.p.z = r.z; } for (const o of w.p) { o.px = o.x; o.py = o.y; o.pz = o.z; o.vx = o.vy = o.vz = 0; } w.wake();
  }
  lift(p, jump) { const k = ss(0, .80, p), e = k * k * (3 - 2 * k) * .25 + k * .75; this.gy = lerp(this.yLo, this.yHi, e); this.gx = lerp(this.rx + 16, this.rx, e); if (jump) { this.hp.y = this.gy; this.hp.x = this.gx; } this.k = e; }
  pick(x, y) { const q = this.proj(this.hp.x, this.hp.y, 176); if (Math.abs(q.x - x) < 96 * q.k && Math.abs(q.y - y) < 34 * q.k) return this.grip; const L = super.pick(x, y); return L; }
  take(L, pt) { if (!L.grip) { if (L.lie) { L.lie = Math.min(L.lie, .999); } return super.take(L, pt); } const q = this.unproj(pt.x, pt.y, 176); this.hold = { x: q.x - this.hp.ox, y: q.y - this.hp.oy, tx: this.hp.ox, ty: this.hp.oy }; this.w.wake(); }
  drag(L, pt, vx) { if (!L.grip) return super.drag(L, pt, vx); const q = this.unproj(pt.x, pt.y, 176); this.hold.tx = clamp(q.x - this.hold.x, -260, 160); this.hold.ty = clamp(q.y - this.hold.y, -140, 70); this.w.wake(); }
  release(L) { if (!L.grip) return super.release(L); this.hold = null; this.w.wake(); }
  update(dt) {
    const w = this.w, h = this.hp; this.lift(this.p); const tx = this.hold ? this.hold.tx : 0, ty = this.hold ? this.hold.ty : 0, st = this.hold ? 260 : 46, dm = this.hold ? 26 : 8.5; h.vx += ((tx - h.ox) * st - h.vx * dm) * dt; h.vy += ((ty - h.oy) * st - h.vy * dm) * dt; h.ox += h.vx * dt; h.oy += h.vy * dt;
    const y = this.gy + h.oy, x = this.gx + h.ox, dy = y - h.y, mv = clamp(dy, -1500 * dt, 1500 * dt); const nx = x, moving = Math.abs(dy) > .02 || Math.abs(nx - h.x) > .02 || Math.abs(h.vx) + Math.abs(h.vy) > 1; h.y += mv; const vx = (nx - h.x) / Math.max(dt, .004); h.x = nx; h.tilt += (clamp(-vx * .0006, -.3, .3) - h.tilt) * (1 - Math.exp(-dt * 9)); if (moving) w.wake(); this.root.x = h.x; this.root.y = h.y - 74; this.root.z = 176;
    const low = this.k < .55; for (const L of w.loads) {
      const r = L.rest, ry = this.ty + r.y; if (L.lie >= 1) { v1.set(0, L.off, 0).applyQuaternion(L.restQ); const s = L.from, d = Math.hypot(s.x - (r.x + v1.x), s.y - (ry + v1.y), s.z - (r.z + v1.z)); L.p.x = L.p.px = r.x; L.p.y = L.p.py = ry; L.p.z = L.p.pz = r.z; if (d > L.cord.len - L.off + .6 && this.k > .01) { L.p.w = 1 / L.p.m; L.lie = .999; L.up.x = 0; L.up.y = 1; L.up.z = 0; } }
      else { const hgt = L.p.y - ry; L.lie = clamp(1 - ss(4, 84, hgt)) * .999; if (hgt < 90 && low && !L.goal) { const k = 1 - Math.exp(-dt * (3 + (90 - hgt) * .1)); L.p.x += (r.x - L.p.x) * k; L.p.z += (r.z - L.p.z) * k; L.p.vx *= 1 - k; L.p.vz *= 1 - k; if (hgt < 3 && L.p.vy < 5) { L.lie = 1; L.p.w = 0; } } L.fr = r.y * L.lie + (1 - L.lie) * 10; }
    }
    w.soft = this.k > .7 ? 1 : .0001; return w.step(dt) || moving;
  }
  extra() { const h = this.hp, c = Math.cos(h.tilt), s = Math.sin(h.tilt), ex = 76, ey = -26; for (const k of [-1, 1]) this.cords.add(h.x + k * ex * c - ey * s, h.y + k * ex * s + ey * c, 176, this.root.x, this.root.y, 176, 0, this.cr * 1.15, PAL[1]); }
  after() { const h = this.hp; this.handle.position.set(h.x, h.y, 176); this.handle.rotation.set(.12, -.16, h.tilt); }
}

// ---------------------------------------------------------------- services: one cascade under the table
export class Services extends Sec {
  constructor(c, el) { super(c, el, { cords: 24, arms: 8 }); }
  async init() {
    const sp = { arm: 352, s: .17, cord: 300, h: 30, yaw: -.10, kids: [{ arm: 486, s: .82, cord: 396, h: 34, yaw: .10, kids: [leaf('acorn', 2.55, 1.0, 100, 118), { arm: 372, s: .28, cord: 330, h: 30, yaw: -.12, kids: [{ arm: 480, s: .82, cord: 366, h: 34, yaw: .12, kids: [leaf('bobber', 2.75, .9, 100, 130), { arm: 760, s: .62, cord: 300, h: 40, yaw: -.08, kids: [leaf('badge', 1.62, 1, 110, 250, { yaw: .24 }), leaf('will', 1.95, 1.2, 130, 66, { yaw: -.2 })] }] }, leaf('taxes', 1.78, 1.3, 130, 74, { yaw: -.22 })] }] }, leaf('plate', 1.72, 1.2, 130, 34, { yaw: -.14 })] };
    // drawn pivots are kept; weights follow from the lever law
    const fit = s => { if (s.kids) { s.kids.forEach(fit); const [a, b] = s.kids, W = k => k.kids ? k.TW : k.m; const wa = W(a), wb = W(b), want = s.s; const heavy = want < .5 ? 0 : 1; if (heavy === 0) scale(b, wa * want / (1 - want) / wb); else scale(a, wb * (1 - want) / want / wa); s.TW = W(a) + W(b); } }, scale = (k, f) => { if (k.kids) { k.kids.forEach(q => scale(q, f)); k.TW *= f; } else k.m *= f; }; fit(sp);
    await offs(sp); this.w.hang(sp, 104, 84, 150); this.w.minZ = 60; await this.loads();
  }
}

// ---------------------------------------------------------------- price tags with no price
export class More extends Sec {
  constructor(c, el) { super(c, el, { cords: 60, arms: 0, cordCol: lin('#7a2a00'), cordR: 1.1 }); }
  async init() {
    const names = $$('#tagList li').map(l => l.textContent), w = this.w, N = names.length, W = 172, Hh = 118; this.tags = [];
    const at = atlas(516, 354, 4, 5, (g, i, a, b) => { if (i >= N) { if (i === N) { g.fillStyle = '#FF6B1A'; g.fillRect(0, 0, a, b); g.fillStyle = '#fff'; g.font = '300 92px Ivy'; g.textAlign = 'center'; g.fillText('Included', a / 2, b * .68); } return; } g.fillStyle = '#FBF8F1'; g.fillRect(0, 0, a, b); g.fillStyle = '#00303C'; g.textAlign = 'center'; const wd = names[i].split(' '); let best = [names[i]]; if (names[i].length > 13) { let bd = 99; for (let k = 1; k < wd.length; k++) { const p = [wd.slice(0, k).join(' '), wd.slice(k).join(' ')], d = Math.abs(p[0].length - p[1].length); if (d < bd) { bd = d; best = p; } } } let f = 62; g.font = `300 ${f}px Ivy`; const mw = Math.max(...best.map(t => g.measureText(t).width)); if (mw > a - 70) f *= (a - 70) / mw; g.font = `300 ${f}px Ivy`; best.forEach((t, k) => g.fillText(t, a / 2, b * (best.length > 1 ? .52 : .60) + k * f * 1.0)); g.fillStyle = '#d24c05'; g.font = '600 33px Proxima'; g.fillText('Included', a / 2, b * .90); });
    const g = card(W, Hh, { r: 7, clip: 20, holes: [[0, Hh / 2 - 15, 5.4]], d: 2.4 }); iatt(g, 'aCell', names.flatMap((_, i) => [i % 4, i / 4 | 0]), 2); iatt(g, 'aTint', names.flatMap(() => [1, 1, 1]), 3);
    const m = stock({ map: at, atlas: new T.Vector2(4, 5), key: 'tag', backMap: `if(vSd<-.4){ vec2 a2=(vec2(0.,4.)+vec2(vUv0.x,1.-vUv0.y))/uAn; a2.y=1.-a2.y; diffuseColor.rgb=texture(uAt,a2).rgb; }` }); this.im = this.add(inst(g, m, N)); this.ey = this.add(inst(ring(8.2, 1.9, 0, Hh / 2 - 15, 0), metal('#e3b061', .26), N));
    // two lines strung wall to wall
    const line = (y, sag, k0, xs) => { const n = 25, X = 900, ps = []; for (let i = 0; i < n; i++) { const x = lerp(-X, X, i / (n - 1)), e = i === 0 || i === n - 1, o = w.part(x, y - sag * (1 - (x / X) ** 2), 92, e ? 0 : .5); ps.push(o); if (i) { const a = ps[i - 1], c = w.link(a, o, Math.hypot(o.x - a.x, o.y - a.y) * 1.0); w.cords.push(Object.assign(c, { thick: 1.5, col: PAL[2] })); } } xs.forEach((x, j) => { let b = 0; for (let i = 1; i < n - 1; i++) if (Math.abs(ps[i].x - x) < Math.abs(ps[b].x - x)) b = i; const s = { load: 0, own: 1, m: .42, r: 0, cord: 40 + (j % 3) * 26, off: Hh / 2 - 14, kYaw: 1.2, cYaw: .42, drag: 1.4 }; w._weigh(s); w._place(s, ps[b], ps[b].x, ps[b].y, 92 + (j % 2) * 16, 0); const L = w.loads.at(-1); L.pr = 84; L.i = k0 + j; L.wrap = false; this.tags.push(L); }); };
    const X8 = [-656, -468, -281, -94, 94, 281, 468, 656]; line(-372, 26, 0, X8); line(-600, 22, 8, X8.map(x => x + (x < 0 ? 26 : -26) * 0 + 0));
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
    const w = this.w, n = this.n = 31, R = this.R = 11.5; this.tu = []; this.yr = -96; const lg = new T.LatheGeometry([[0, 0], [.5, 0], [.93, 0], [1, -.0001], [1, -1], [.83, -1], [.83, -.02]].map(p => new T.Vector2(p[0], p[1])), 40); lg.computeVertexNormals(); const g1 = lg.toNonIndexed(); g1.computeVertexNormals(); { const p = g1.attributes.position, q = g1.attributes.normal; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z); if (Math.abs(q.getY(i)) < .5 && r > .8) q.setXYZ(i, x / r * (r > .9 ? 1 : -1), 0, z / r * (r > .9 ? 1 : -1)); } }
    const br = dress(new T.MeshPhysicalMaterial({ color: '#e2ab62', roughness: .27, metalness: 1 }), { key: 'tube', vh: 'varying vec3 vL;', vb: 'vL=position;', fh: 'varying vec3 vL;', fc: 'float an=atan(vL.z,vL.x); float bs=texture(uPl,vec2(an*.9,vL.y*.35)).z*.6+texture(uPl,vec2(an*3.7+.3,vL.y*.12)).z*.4; diffuseColor.rgb*=.88+.24*bs; if(length(vL.xz)<.9) diffuseColor.rgb*=.18;', fr: 'roughnessFactor+=(bs-.5)*.34;' });
    this.t1 = this.add(inst(g1, br, n)); this.t2 = this.add(inst(g1.clone(), lacquer('#FF6B1A', .22), n)); this.pc = [];
    const rl = new T.CylinderGeometry(4.6, 4.6, 1420, 28); rl.rotateZ(Math.PI / 2); this.rail = this.add(new T.Mesh(rl, metal('#dca55e', .24, 'r'))); this.rail.position.set(0, this.yr, 96);
    for (let i = 0; i < n; i++) { const x = lerp(-664, 664, i / (n - 1)), s = { load: 0, own: 1, m: 1, r: 0, cord: 16, off: 16, cYaw: 1 }; w.hang(s, x, this.yr - 4, 96); const L = w.loads.at(-1); L.i = i; L.x0 = x; L.pr = 24; this.tu.push(L); const a = { x, y: 0, px: 0, py: 0, vx: 0, vy: 0 }, b = { x, y: 0, px: 0, py: 0, vx: 0, vy: 0 }; this.pc.push({ i, a, b, len: 0, s: 0, k: 0 }); }
    this.o = new T.Object3D(); this.ui = { n: this.c.$('#yrN'), v: this.c.$('#yrV'), a: this.c.$('#bigA'), b: this.c.$('#bigB'), g: this.c.$('#gap'), bt: $$('#fee .sw button') }; this.ui.bt.forEach((b, i) => b.addEventListener('click', () => this.c.sc.to(this.rtop + this.len * (i ? .97 : .55)))); this.t = 0; this.drop = 0; this.tl = 0;
    this.led = this.add(new T.Mesh(new T.BoxGeometry(3400, 16, 150), dress(new T.MeshPhysicalMaterial({ color: '#04323e', roughness: .62 }), { key: 'std0' }))); this.led.frustumCulled = false;
  }
  layout() { super.layout(); this.fy = -(this.H - 8); this.K = (this.H - 96 - 150) / 8.65; if (this.led) this.led.position.set(0, this.fy - 8, 75); }
  len_(i, t) { return val(Math.min(i, t)) * this.K; }
  update(dt) {
    const w = this.w, p = this.p; const T0 = 30 * ss(-.04, .50, p); this.t += (T0 - this.t) * (1 - Math.exp(-dt * 14)); if (Math.abs(T0 - this.t) < .002) this.t = T0; let mv = Math.abs(T0 - this.t) > .002;
    for (const L of this.tu) { const a = this.len_(L.i, this.t), q = this.pc[L.i], cut = q.s ? (val(Math.min(L.i, this.t)) - vfee(Math.min(L.i, this.t))) * this.K : 0, l = a - cut; L.full = a; L.cutL = (val(Math.min(L.i, this.t)) - vfee(Math.min(L.i, this.t))) * this.K; L.len = l; const off = a / 2; if (Math.abs(off - L.off) > .01) { L.off = off; L.cord.off = off; L.cord.len = 16 + off; mv = true; } }
    if (mv) w.wake(); const go = clamp((p - .60) / .30); for (const q of this.pc) { const on = q.i > 0 && go > q.i / 31 * .92 + .02; if (on && !q.s) this.cut(q); else if (!on && q.s) this.back(q); }
    const r = w.step(dt); for (let k = 0; k < 2; k++) for (let i = 1; i < this.n; i++) { const a = this.tu[i - 1].p, b = this.tu[i].p, ra = this.tu[i - 1], d = b.x - a.x, m = 2 * this.R + .6; void ra; if (d < m && !w.asleep) { const e = (m - d) / 2; a.x -= e; b.x += e; const t = a.vx; a.vx = b.vx * .9; b.vx = t * .9; } }
    const f = this.fall(dt); this.hud(); return r || mv || f;
  }
  cut(q) { const L = this.tu[q.i]; q.len = Math.max(2.2, L.cutL); v1.set(L.up.x, L.up.y, L.up.z).normalize(); const y = L.off, X = L.p.x, Yy = L.p.y; q.a.x = X - v1.x * (y - q.len); q.a.y = Yy - v1.y * (y - q.len); q.b.x = X - v1.x * y; q.b.y = Yy - v1.y * y; for (const o of [q.a, q.b]) { o.vx = (Math.random() - .5) * 60; o.vy = -40; } q.a.vx += (Math.random() - .5) * 90; q.s = 1; q.k = 0; q.sl = 0; }
  back(q) { q.s = 0; q.k = 1; q.from = [q.a.x, q.a.y, q.b.x, q.b.y]; }
  fall(dt) {
    const P = this.pc.filter(q => q.s && !(q.sl > .5)); let act = false; for (const q of this.pc) if (!q.s && q.k > 0) { q.k = Math.max(0, q.k - dt * 2.4); act = true; } if (!P.length) return act; const all = this.pc.filter(q => q.s), S = 8, h = Math.min(dt, 1 / 40) / S, R = this.R, fy = this.fy + R, X = 744;
    for (let s = 0; s < S; s++) { for (const q of all) for (const o of [q.a, q.b]) { o.px = o.x; o.py = o.y; if (q.sl > .5) continue; o.vy -= 2300 * h; o.vx *= .9995; o.x += o.vx * h; o.y += o.vy * h; }
      for (let it = 0; it < 3; it++) { for (const q of all) { const { a, b } = q, dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || .01, e = (l - q.len) / l / 2; a.x += dx * e; a.y += dy * e; b.x -= dx * e; b.y -= dy * e; for (const o of [a, b]) { if (o.y < fy) { o.y = fy; o.x += (o.px - o.x) * .35; } if (o.x < -X) o.x = -X; if (o.x > X) o.x = X; } }
        for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const p = all[i], q = all[j]; if (Math.max(p.a.y, p.b.y) + 24 < Math.min(q.a.y, q.b.y) || Math.max(q.a.y, q.b.y) + 24 < Math.min(p.a.y, p.b.y) || Math.max(p.a.x, p.b.x) + 24 < Math.min(q.a.x, q.b.x) || Math.max(q.a.x, q.b.x) + 24 < Math.min(p.a.x, p.b.x)) continue; const [u, v, dx, dy, d] = seg(p, q), m = 2 * R; if (d >= m || d < 1e-5) continue; const nx = dx / d, ny = dy / d, w1 = (1 - u) ** 2 + u * u, w2 = (1 - v) ** 2 + v * v, e = (m - d) / (w1 + w2) * .8; p.a.x -= nx * e * (1 - u); p.a.y -= ny * e * (1 - u); p.b.x -= nx * e * u; p.b.y -= ny * e * u; q.a.x += nx * e * (1 - v); q.a.y += ny * e * (1 - v); q.b.x += nx * e * v; q.b.y += ny * e * v; if (it === 0) { p.sl = Math.max(0, p.sl - .3); q.sl = Math.max(0, q.sl - .3); } } }
      for (const q of all) for (const o of [q.a, q.b]) { o.vx = (o.x - o.px) / h; o.vy = (o.y - o.py) / h; const v = Math.hypot(o.vx, o.vy); if (v > 2600) { o.vx *= 2600 / v; o.vy *= 2600 / v; } } }
    let mv = 0; for (const q of all) { const v = Math.abs(q.a.vx) + Math.abs(q.a.vy) + Math.abs(q.b.vx) + Math.abs(q.b.vy); mv = Math.max(mv, v); } this.quiet = mv < 34 ? (this.quiet || 0) + dt : 0; if (this.quiet > .5) { for (const q of all) { q.sl = 1; for (const o of [q.a, q.b]) o.vx = o.vy = 0; } return act; } return true;
  }
  breeze(x, y, vx, vy) { super.breeze(x, y, vx, vy); const c = this.unproj(x, y, 96); for (const q of this.pc) if (q.s) { const mx = (q.a.x + q.b.x) / 2, my = (q.a.y + q.b.y) / 2; if (Math.abs(mx - c.x) < q.len / 2 + 26 && Math.abs(my - c.y) < 26) { for (const o of this.pc) o.sl = 0; this.quiet = 0; q.a.vx += clamp(vx, -900, 900) * .5; q.b.vx += clamp(vx, -900, 900) * .3; q.a.vy += Math.min(260, Math.abs(vx) * .25 + Math.max(0, -vy) * .3); } } }
  hover(x, y) { const c = this.unproj(x, y, 96); this.hv = c.y < this.yr + 20 && c.y > this.fy + 60 && x > 0 ? clamp(Math.round((c.x + 664) / 1328 * 30), 0, 30) : -1; if (this.hv >= 0 && c.y < this.yr - this.len_(this.hv, this.t) - 60) this.hv = -1; this.c.kick(); }
  hud() { const u = this.ui, fee = this.p > .62, h = this.hv ?? -1, t = h >= 0 ? Math.min(h, Math.round(this.t)) : Math.round(this.t); const v = fee ? vfee(t) : val(t), a = t === 0 ? 'Today' : 'Year ' + t, b = t === 30 ? (fee ? '$7M' : '$8.65M') : usd(v); if (u._a !== a) u.n.textContent = u._a = a; if (u._b !== b) u.v.textContent = u._b = b; const g = this.p > .86; if (u._g !== g) u.g.classList.toggle('on', u._g = g); if (u._f !== fee) { u._f = fee; u.bt.forEach((x, i) => x.setAttribute('aria-pressed', String(!!i === fee))); } }
  pose() {
    const o = this.o; for (const L of this.tu) { this.place(L, o); const u = v1.set(0, 1, 0).applyQuaternion(o.quaternion).clone(), tp = V(L.p.x, L.p.y, L.p.z).addScaledVector(u, L.off), q = this.pc[L.i], main = L.full - L.cutL; o.position.copy(tp); o.scale.set(this.R, Math.max(main - 1.2, 1), this.R); o.updateMatrix(); this.t1.setMatrixAt(L.i, o.matrix);
      const e = tp.clone().addScaledVector(u, -main); if (L.cutL < .7) { o.scale.set(1e-4, 1e-4, 1e-4); } else if (!q.s && q.k <= 0) { o.position.copy(e); o.scale.set(this.R, L.cutL, this.R); } else { let ax, ay, bx, by; if (q.s) { ax = q.a.x; ay = q.a.y; bx = q.b.x; by = q.b.y; } else { const k = ss(0, 1, 1 - q.k), f = q.from, g = e.clone().addScaledVector(u, -L.cutL); ax = lerp(f[0], e.x, k); ay = lerp(f[1], e.y, k); bx = lerp(f[2], g.x, k); by = lerp(f[3], g.y, k); } v2.set(ax - bx, ay - by, 0).normalize(); o.quaternion.setFromUnitVectors(Y1, v2); o.position.set(ax, ay, 96 + (q.i % 3 - 1) * 3); o.scale.set(this.R, Math.max(2, Math.hypot(ax - bx, ay - by)), this.R); } o.updateMatrix(); this.t2.setMatrixAt(L.i, o.matrix); }
    this.t1.instanceMatrix.needsUpdate = this.t2.instanceMatrix.needsUpdate = true;
  }
}
function seg(p, q) { const ax = p.a.x, ay = p.a.y, dx = p.b.x - ax, dy = p.b.y - ay, ex = q.b.x - q.a.x, ey = q.b.y - q.a.y, rx = ax - q.a.x, ry = ay - q.a.y, a = dx * dx + dy * dy + 1e-9, e = ex * ex + ey * ey + 1e-9, f = ex * rx + ey * ry, c = dx * rx + dy * ry, b = dx * ex + dy * ey, dn = a * e - b * b; let s = dn > 1e-6 ? clamp((b * f - c * e) / dn) : .5, t = (b * s + f) / e; if (t < 0) { t = 0; s = clamp(-c / a); } else if (t > 1) { t = 1; s = clamp((b - c) / a); } const X = q.a.x + ex * t - ax - dx * s, Y = q.a.y + ey * t - ay - dy * s; return [s, t, X, Y, Math.hypot(X, Y)]; }

// ---------------------------------------------------------------- memberships: the only tags with a price
export class Pricing extends Sec {
  constructor(c, el) { super(c, el, { cords: 8, arms: 0, cordCol: PAL[1], cordR: 1.7 }); }
  async init() {
    const w = this.w, W = 420, Hh = 690; this.b = []; const cols = ['#FFFDF8', '#FF6B1A', '#063C49']; const rl = new T.CylinderGeometry(6, 6, 1420, 32); rl.rotateZ(Math.PI / 2); this.rail = this.add(new T.Mesh(rl, metal('#dca55e', .22, 'r'))); this.rail.position.set(0, -402, 84);
    for (let i = 0; i < 3; i++) { const x = [-474, 0, 474][i], g = card(W, Hh, { r: 16, clip: 46, holes: [[0, Hh / 2 - 34, 11]], d: 5 }), m = new T.Mesh(g, stock({ color: cols[i], key: 'pl' })), G = new T.Group(); G.add(m, new T.Mesh(ring(17, 4.2, 0, Hh / 2 - 34, 0), metal('#e3b061', .22, 'r'))); this.add(G); const s = { load: 0, own: 1, m: 3, r: 0, cord: 40, off: Hh / 2 - 27, kYaw: 2.2, cYaw: 1.1 }; w.hang(s, x, -408, 84); const L = w.loads.at(-1); L.i = i; L.o = G; L.x0 = x; L.pr = 330; this.b.push({ L, G, el: this.c.$('.p' + (i + 1) + ' .in') }); this.objs.set(L, G); }
  }
  pick(x, y) { for (const { L } of this.b) { const q = this.proj(L.p.x, L.p.y, L.p.z); if (Math.abs(q.x - x) < 210 * q.k && Math.abs(q.y - y) < 345 * q.k) return L; } return null; }
  breeze(x, y, vx, vy) { const L = this.pick(x, y); if (L && Math.abs(vx) > 60) { L.tw = (L.tw || 0) + clamp(vx, -700, 700) * .0011; L.p.fx += clamp(vx, -700, 700) * .5; this.w.wake(); } void vy; }
  drag(L, pt, vx) { super.drag(L, pt, vx * .22); }
  after() { const c = this.c; for (const { L, G, el } of this.b) { const q = this.proj(L.p.x, L.p.y, L.p.z), r = { x: c.W / 2 + L.x0 * c.s, y: c.H / 2 + (-(-476 - 345) * c.s + this.top) - (c.v + c.H / 2) }; const e = new T.Euler().setFromQuaternion(G.quaternion, 'ZXY'); el.style.transform = `translate(${(q.x - r.x).toFixed(2)}px,${(q.y - r.y).toFixed(2)}px) perspective(${c.D | 0}px) rotateZ(${(-e.z).toFixed(4)}rad) rotateX(${(-e.x).toFixed(4)}rad) rotateY(${e.y.toFixed(4)}rad) scale(${(q.k / c.s).toFixed(4)})`; } }
}

// ---------------------------------------------------------------- how it works: move the hanger and the arm comes level
export class How extends Sec {
  constructor(c, el) { super(c, el, { cords: 26, arms: 8, armCol: PAL[0], armR: 3.2 }); }
  async init() {
    const sp = { arm: 520, cord: 60, h: 62, yaw: 0, kids: [{ arm: 300, cord: 48, h: 58, yaw: .16, kids: [leaf('acorn', 1.12, 1.0, 50, 44), leaf('taxes', .98, 1.5, 76, 40, { yaw: -.15 })] }, { arm: 340, cord: 30, h: 58, yaw: -.16, kids: [leaf('house', 1.12, 1.9, 72, 40, { yaw: -.42 }), { arm: 230, cord: 120, h: 52, yaw: .2, kids: [leaf('bobber', 1.0, .8, 42, 40), leaf('will', .86, 1.2, 62, 40, { yaw: .15 })] }] }] };
    await offs(sp); this.X = 330; this.w.hang(sp, this.X, 0, 170); this.sp = sp; const w = this.w; w.minZ = 50; for (const a of w.arms) { a.arch = 0; a.off = [-.11, .15, -.13, .17][w.arms.indexOf(a)]; }
    const s = await thing('slider'), n = w.arms.length; this.sl = this.add(inst(s.g, s.m, n)); this.slR = s.h.R; const sg = new T.CylinderGeometry(1, 1, 1, 18); sg.translate(0, .5, 0); this.stem = this.add(inst(sg, metal('#dca55e', .22, 'r'), n)); this.top_ = this.add(inst(ring(5.2, 1.6), metal('#dca55e', .22, 'r'), n));
    this.ev = {}; const A = w.arms, add = async (name, end, s, m, cord, yaw) => { const h = await thing(name), off = (h.h.top || 0) * s, sp = { load: name, s, m: .001, r: 40, cord, off, yaw, thick: 1 }; w._place(sp, end, end.x, end.y, end.z, 0); const L = w.loads.at(-1); this.ev[name] = { L, m, on: 0, len: cord + off }; await this.load(L); L.cord.hide = true; L.nopick = true; this.objs.get(L).visible = false; L.p.r = 0; };
    const [a, b, c, d] = A; await add('bootie', b.A, 1.12, 1.2, 214, -.35); await add('badge', c.A, .92, 1.1, 186, .2); await add('rings', d.A, .9, .6, 150, .3); await add('pennant', a.B, .84, 1.2, 34, -.1); await add('umbrella', b.B, .84, 1.8, 250, 0); void c;
    await this.loads(); this.o = new T.Object3D(); this.li = $$('#how .steps li'); this.box = this.c.$('#ev'); $$('#ev button').forEach(x => x.addEventListener('click', () => { const e = this.ev[x.dataset.ev]; this.user = true; this.set(x.dataset.ev, !e.on); })); this.bt = {}; $$('#ev button').forEach(x => this.bt[x.dataset.ev] = x); this.weigh(); w.arms.forEach(a => { a.cur = clamp(a.tar + a.off, .1, .9); w.setPivot(a, a.cur); });
  }
  async loads() { const w = this.w; await Promise.all(w.loads.filter(L => !this.objs.has(L)).map(L => this.load(L))); }
  weigh() { const w = this.w, W = p => { let s = 0; for (const L of w.loads) if (L.from === p && L.p.m > .01) s += L.p.m; for (const a of w.arms) if (a.cord.a === p) s += W(a.A) + W(a.B) + .1; return s; }; for (const a of w.arms) { const l = W(a.A), r = W(a.B); a.tar = clamp(r / (l + r), .08, .92); } }
  set(n, on) { const e = this.ev[n], L = e.L; if (!!e.on === on) return; e.on = on ? 1 : 0; this.bt[n].setAttribute('aria-pressed', String(on)); if (on) { L.p.m = e.m; L.p.w = 1 / e.m; L.p.x = L.from.x + 4; L.p.y = L.from.y - e.len * .55; L.p.z = L.from.z + 6; L.p.vx = L.p.vz = 0; L.p.vy = -260; L.p.r = 40; L.cord.hide = false; L.nopick = false; this.objs.get(L).visible = true; } else { L.p.m = .001; L.p.w = 1000; L.p.r = 0; L.cord.hide = true; L.nopick = true; this.objs.get(L).visible = false; } this.weigh(); this.wait = .55; this.w.wake(); }
  update(dt) {
    const p = this.p, st = p < .27 ? 0 : p < .60 ? 1 : 2; if (st !== this.st) { this.st = st; this.li.forEach((l, i) => l.classList.toggle('on', i === st)); this.box.classList.toggle('on', st === 2); if (st < 2) { for (const k in this.ev) this.set(k, false); this.user = false; } this.w.wake(); } if (st === 2 && !this.user) { this.set('bootie', p > .66); this.set('badge', p > .84); }
    this.wait = Math.max(0, (this.wait || 0) - dt); const k = st === 0 ? 0 : st === 1 ? ss(.29, .50, p) : 1; let mv = false; for (const a of this.w.arms) { const t = a.tar + a.off * (1 - k), sp = this.wait > 0 ? 0 : st === 2 ? 3.2 : 12, d = (t - a.cur) * (1 - Math.exp(-dt * sp)); if (Math.abs(t - a.cur) > .0004) { mv = true; a.cur += d; this.w.setPivot(a, clamp(a.cur, .06, .94)); this.w.wake(); } } return this.w.step(dt) || mv;
  }
  pose() { super.pose(); const o = this.o, w = this.w; w.arms.forEach((a, i) => { const f = v1.set(lerp(a.A.x, a.B.x, a.s), lerp(a.A.y, a.B.y, a.s), lerp(a.A.z, a.B.z, a.s)).clone(); v2.set(a.P.x - f.x, a.P.y - f.y, a.P.z - f.z); const l = v2.length(); o.quaternion.setFromUnitVectors(Y1, v2.normalize()); o.position.copy(f); o.scale.set(1.9, l - 3, 1.9); o.updateMatrix(); this.stem.setMatrixAt(i, o.matrix); o.position.set(a.P.x, a.P.y, a.P.z); o.scale.setScalar(1); o.updateMatrix(); this.top_.setMatrixAt(i, o.matrix); const yw = Math.atan2(-(a.B.z - a.A.z), a.B.x - a.A.x); o.quaternion.multiply(qb.setFromAxisAngle(Y1, yw)); o.position.copy(f).addScaledVector(v2, 1); o.scale.setScalar(this.slR * 1.18); o.updateMatrix(); this.sl.setMatrixAt(i, o.matrix); }); this.sl.instanceMatrix.needsUpdate = this.stem.instanceMatrix.needsUpdate = this.top_.instanceMatrix.needsUpdate = true; }
}

// ---------------------------------------------------------------- advisors: thirteen portraits on one frame
export class Advisors extends Sec {
  constructor(c, el) { super(c, el, { cords: 40, arms: 16, armR: 2.4 }); }
  async init() {
    const A = this.c.A, li = $$('#advisors .names li'), n = li.length, im = await Promise.all(li.map((_, i) => createImageBitmapFrom(A['p' + i]))); const S = 420, at = atlas(S, S, 4, 4, (g, i) => { if (i < n) { g.fillStyle = '#e2e0dc'; g.fillRect(0, 0, S, S); const b = im[i], z = i < 4 ? 1.10 : 1.02; g.drawImage(b, S / 2 - S * z / 2, S / 2 - S * z / 2 + (i < 4 ? 14 : 0), S * z, S * z); } });
    const R = 76, g = new T.CylinderGeometry(R, R, 5, 96, 1); g.rotateX(Math.PI / 2); const p = g.attributes.position, q = g.attributes.normal, uv = new Float32Array(p.count * 2), sd = new Float32Array(p.count); for (let i = 0; i < p.count; i++) { uv[i * 2] = p.getX(i) / R * .5 + .5; uv[i * 2 + 1] = p.getY(i) / R * .5 + .5; const z = q.getZ(i); sd[i] = z > .5 ? 1 : z < -.5 ? -1 : 0; if (z < -.5) uv[i * 2] = 1 - uv[i * 2]; } g.setAttribute('uv', new T.BufferAttribute(uv, 2)); g.setAttribute('aSide', new T.BufferAttribute(sd, 1)); iatt(g, 'aCell', li.flatMap((_, i) => [i % 4, i / 4 | 0]), 2); iatt(g, 'aTint', li.flatMap(() => [1, 1, 1]), 3);
    this.im = this.add(inst(g, stock({ map: at, atlas: new T.Vector2(4, 4), rough: .5, key: 'ph', back: '#00303C', backMap: `if(vSd<-.4){ vec2 z=(vUv0-.5)*vec2(94.,63.)/.62; diffuseColor.rgb=vec3(0.,.030,.045); vec2 m=z+vec2(31.2,21.); m.y=42.-m.y; float e=.6; float inR=step(0.,m.y)*step(m.y,42.); float dl=m.x-(41.36-m.y*23.42/42.); float d1=smoothstep(-e,e,dl)*step(m.x,42.2)+step(42.2,m.x)*smoothstep(21.+e,21.-e,length((m-vec2(42.2,21.))*vec2(21./20.2,1.))); float t0=m.x-(16.53-m.y*16.53/42.), t1=(41.36-m.y*41.36/42.)-m.x; float d2=smoothstep(-e,e,t0)*smoothstep(-e,e,t1); float mk=clamp(d1+d2,0.,1.)*inR; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.147,.0103),mk); }` }), n));
    this.rm = this.add(inst(new T.TorusGeometry(R, 3.1, 16, 110), metal('#dfa964', .2, 'r'), n)); this.ey = this.add(inst(ring(5, 1.5, 0, R + 7.6, 0), metal('#dfa964', .2, 'r'), n));
    const w = this.w, rows = [-560, -772, -984], X = i => (i - (n - 1) / 2) * 106, ord = [0, 7, 4, 9, 1, 5, 12, 2, 10, 6, 3, 8, 11], lv = i => rows[[0, 2, 1][i % 3]]; this.L = [];
    const tree = (a, b, y) => { if (a === b) { const cy = lv(a); return { W: 1, x: X(a), leaf: ord[a], i: a, cy, y }; } const m = (a + b) >> 1, l = tree(a, m, y - 42), r = tree(m + 1, b, y - 42), x = (l.W * l.x + r.W * r.x) / (l.W + r.W); return { W: l.W + r.W, x, y, l, r }; }; const t = tree(0, n - 1, -382);
    const spec = (t, py) => t.l ? { arm: t.r.x - t.l.x, cord: py - t.y, h: 16, yaw: 0, kY: 9, kids: [spec(t.l, t.y - 16), spec(t.r, t.y - 16)] } : { load: 0, own: 1, m: 1, r: 0, cord: py - t.cy - R - 9, off: R + 9, kYaw: 1.5, cYaw: .5, id: t.leaf }; w.hang(spec(t, -300), t.x, -300, 120);
    w.loads.forEach(L => { L.i = L.spec.id; L.pr = R + 4; const e = li[L.i]; L.lab = e; L.lx = L.p.x; L.ly = L.p.y; e.style.left = (75.6 + L.p.x / 10) + 'rem'; e.style.top = (-L.p.y + R + 13) / 10 + 'rem'; }); this.o = new T.Object3D(); this.root = w.p[0];
  }
  pose() { const o = this.o; for (const L of this.w.loads) { this.place(L, o); o.updateMatrix(); this.im.setMatrixAt(L.i, o.matrix); this.rm.setMatrixAt(L.i, o.matrix); this.ey.setMatrixAt(L.i, o.matrix); } this.im.instanceMatrix.needsUpdate = this.rm.instanceMatrix.needsUpdate = this.ey.instanceMatrix.needsUpdate = true; }
  after() { for (const L of this.w.loads) { const dx = L.p.x - L.lx, dy = L.p.y - L.ly; L.lab.style.transform = `translate(${(dx * this.c.s).toFixed(1)}px,${(-dy * this.c.s).toFixed(1)}px)`; } }
}
async function createImageBitmapFrom(u) { return createImageBitmap(await (await fetch(u)).blob()); }

// ---------------------------------------------------------------- two thousand and sixteen paper houses
export class Homes extends Sec {
  constructor(c, el) { super(c, el, { cords: 0, arms: 0 }); }
  async init() {
    const g = new T.BufferGeometry(), P = [], F = (...q) => { for (let i = 1; i < q.length - 1; i++) P.push(...q[0], ...q[i], ...q[i + 1]); }, w = 8.4, d = 6.6, h = 9.5, r = 17.4, o = 1.9, e = .9; F([-w, 0, d], [w, 0, d], [w, h, d], [0, r, d], [-w, h, d]); F([w, 0, -d], [-w, 0, -d], [-w, h, -d], [0, r, -d], [w, h, -d]); F([w, 0, d], [w, 0, -d], [w, h, -d], [w, h, d]); F([-w, 0, -d], [-w, 0, d], [-w, h, d], [-w, h, -d]); const sl = (r - h) / w, ex = w + o, ey = h - sl * o + e; F([0, r + e, d + o], [ex, ey, d + o], [ex, ey, -d - o], [0, r + e, -d - o]); F([0, r + e, -d - o], [-ex, ey, -d - o], [-ex, ey, d + o], [0, r + e, d + o]);
    for (let i = 1; i < P.length; i += 3) P[i] -= r + e; g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); const roof = new Float32Array(P.length / 3); for (let i = 0; i < roof.length; i++) roof[i] = i >= roof.length - 12 ? 1 : 0; g.setAttribute('aRf', new T.BufferAttribute(roof, 1));
    const N = this.N = 2016, tint = new Float32Array(N * 3), rnd = mul(11), C1 = lin('#F7F2E8'), C2 = lin('#FF6B1A'), C3 = lin('#E9DFCB'); this.h = []; for (let i = 0; i < N; i++) { const u = rnd(), a = rnd(), z = 34 + 560 * rnd() ** 1.15, edge = lerp(-70, 90, Math.sin(a * 9) * .5 + .5); const x = lerp(edge, 860, u ** .92), y = -20 - a * 1190; const s = lerp(1.05, 1.75, rnd()), k = rnd() < .06; const c = k ? C2 : rnd() < .5 ? C1 : C3; tint.set([c.x, c.y, c.z], i * 3); this.h.push({ x, y, z, s, yaw: rnd() * 6.28, ax: 0, az: 0, vx: 0, vz: 0, vy: 0, dy: 0, f: 2.0 + rnd() * 1.2, L: 220 + rnd() * 260, ph: rnd() * 6.28 }); } g.setAttribute('aT', new T.InstancedBufferAttribute(tint, 3));
    const m = dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .85, side: T.DoubleSide, flatShading: false }), { key: 'home', vh: 'attribute vec3 aT; attribute float aRf; varying vec3 vT; varying float vR; varying vec3 vO;', vb: 'vT=aT; vR=aRf; vO=position;', fh: 'varying vec3 vT; varying float vR; varying vec3 vO;', fc: 'float win=0.; if(vR<.5&&abs(vO.z)>6.5){ vec2 q=vec2(abs(vO.x)-4.1,vO.y+11.9); win=smoothstep(1.75,1.35,max(abs(q.x),abs(q.y))); vec2 dr=vec2(vO.x,vO.y+15.4); } diffuseColor.rgb=vT*(vR>.5?1.:.95); diffuseColor.rgb*=1.-.72*win;', fo: 'if(!gl_FrontFacing) outgoingLight*=.62;' });
    this.im = this.add(inst(g, m, N)); const tg = new T.BoxGeometry(.5, 1, .5); tg.translate(0, .5, 0); this.th = this.add(inst(tg, dress(new T.MeshPhysicalMaterial({ color: '#c9d2cf', roughness: .9 }), { key: 'std0' }), N), false); this.o = new T.Object3D(); this.live = 1; this.rv = $$('#homes .rev'); this.i = 0; const go = d => { this.rv[this.i].classList.remove('on'); this.i = (this.i + d + 4) % 4; this.rv[this.i].classList.add('on'); this.puff(d); }; this.c.$('#rN').addEventListener('click', () => go(1)); this.c.$('#rP').addEventListener('click', () => go(-1));
  }
  puff(d) { for (const h of this.h) h.vx += d * (1.4 + Math.sin(h.y * .01) * .5) * clamp(1.2 - (h.x + 60) / 900, .2, 1.2); this.live = 1; }
  pick() { return null; } hover() { }
  breeze(px, py, vx, vy) { const sp = Math.hypot(vx, vy); if (sp < 30) return; const c = this.c; for (const h of this.h) { const k = c.D / (c.D - h.z * c.s), sx = c.W / 2 + h.x * c.s * k; if (Math.abs(sx - px) > 150) continue; const Y = -this.top + h.y * c.s, sy = c.H / 2 - (Y + c.v + c.H / 2) * k; const d = Math.hypot(sx - px, sy - py); if (d < 150) { const f = (1 - d / 150); h.vx += clamp(vx, -1500, 1500) * .0011 * f; h.vz += clamp(vy, -1500, 1500) * .0007 * f; h.vy += clamp(vx, -1500, 1500) * .006 * f; this.live = 1; } } }
  gust(v) { if (Math.abs(v) < 40) return; const k = clamp(v / this.c.s, -3000, 3000); this.live = 1; const t = performance.now() * .001; for (const h of this.h) { h.vx += k * .000036 * Math.sin(h.y * .006 + h.x * .003 + t * 1.6); h.vz += k * .000024 * Math.cos(h.x * .007 + t); h.vy += k * .00012 * Math.sin(h.ph + t); } }
  update(dt) { if (!this.live) return false; let m = 0; for (const h of this.h) { const w2 = h.f * h.f; h.vx += (-h.ax * w2 - h.vx * .75) * dt; h.vz += (-h.az * w2 - h.vz * .75) * dt; h.vy += (-h.dy * 1.1 - h.vy * .7) * dt; h.ax += h.vx * dt; h.az += h.vz * dt; h.dy += h.vy * dt; m = Math.max(m, Math.abs(h.vx) + Math.abs(h.vz) + Math.abs(h.ax) * .5 + Math.abs(h.dy) * .2 + Math.abs(h.vy) * .2); } if (m < .004) this.live = 0; return true; }
  pose() { const o = this.o, a = this.im.instanceMatrix.array, b = this.th.instanceMatrix.array; for (let i = 0; i < this.N; i++) { const h = this.h[i]; const sx = Math.sin(h.ax), sz = Math.sin(h.az); o.position.set(h.x + sx * h.L, h.y + (1 - Math.cos(h.ax) * Math.cos(h.az)) * h.L, h.z + sz * h.L); o.rotation.set(h.az, h.yaw + h.dy, h.ax, 'ZXY'); o.scale.setScalar(h.s); o.updateMatrix(); o.matrix.toArray(a, i * 16); o.rotation.set(h.az, 0, h.ax, 'ZXY'); o.scale.set(.8, 1500, .8); o.updateMatrix(); o.matrix.toArray(b, i * 16); } this.im.instanceMatrix.needsUpdate = this.th.instanceMatrix.needsUpdate = true; }
  sync() { }
}
const mul = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------------------------------------------------------------- press: five stars that answer to the review
export class Press extends Sec {
  constructor(c, el) { super(c, el, { cords: 8, arms: 0 }); }
  async init() {
    const w = this.w, xs = [-560, -292, -14, 262, 536], ln = [240, 176, 262, 194, 250]; for (let i = 0; i < 5; i++) { const s = leaf('star', 1.62, 1, 0, ln[i], { yaw: [-.2, .16, -.1, .2, -.16][i], cYaw: .5 }); await offs(s); w.hang(s, xs[i], 60, 120); w.loads.at(-1).pr = 80; } await this.loads(); this.uh = { value: 0 };
    const L = w.loads[4], o = this.objs.get(L).children[0]; const t = await thing('star'); const m = t.m.clone(); m.userData = {}; dress(m, { key: 'half', uniforms: { uHf: this.uh }, vh: 'varying float vX;', vb: 'vX=position.x;', fh: 'varying float vX; uniform float uHf;', fc: 'float hf=uHf*step(0.,vX); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.004,.040,.055),hf);', fr: 'metalnessFactor=0.;'.replace('metalnessFactor=0.;', '') + 'roughnessFactor=mix(roughnessFactor,.55,uHf*step(0.,vX));' }); o.material = m;
    this.pr = $$('#pl .pr'); this.pr.forEach((p, i) => p.firstElementChild.addEventListener('click', () => this.show(i))); this.show(0, true);
  }
  show(i, quiet) { this.i = i; this.pr.forEach((p, k) => { p.classList.toggle('on', k === i); p.firstElementChild.setAttribute('aria-expanded', String(k === i)); }); const r = +this.pr[i].dataset.r; this.uh.value = r === 4.5 ? 1 : 0; this.w.loads.forEach((L, k) => { const full = r > k, b = [-.2, .16, -.1, .2, -.16][k]; L.yaw0 = full ? b : Math.PI / 2 + b * .3; if (!quiet) L.yawV += full ? 4.2 - k * .3 : 2.2; }); this.w.wake(); this.c.kick(); }
}

// ---------------------------------------------------------------- questions: a plumb line for straight answers
export class Faq extends Sec {
  constructor(c, el) { super(c, el, { cords: 4, arms: 0, cordCol: PAL[1], cordR: 1.7 }); }
  async init() { const s = leaf('plumb', 2.05, 3, 0, 560, { yaw: .4 }); await offs(s); this.w.hang(s, -430, 40, 150); this.w.loads[0].pr = 100; await this.loads(); $$('#faq .qa').forEach((q, i) => q.firstElementChild.addEventListener('click', () => { const on = !q.classList.contains('on'); $$('#faq .qa').forEach(x => { x.classList.remove('on'); x.firstElementChild.setAttribute('aria-expanded', 'false'); }); if (on) { q.classList.add('on'); q.firstElementChild.setAttribute('aria-expanded', 'true'); } const L = this.w.loads[0]; L.p.vx += 190; L.yawV += 3; this.w.wake(); void i; })); }
}

// ---------------------------------------------------------------- the cord by the window
export class End extends Sec {
  constructor(c, el) { super(c, el, { cords: 6, arms: 0, cordCol: PAL[2], cordR: 1.9 }); }
  async init() { const w = this.w; this.o_ = await make('handle'); this.o_.scale.setScalar(1.35); this.add(this.o_); w.hang({ load: 0, own: 1, m: 2, r: 0, cord: 330, off: 84 }, 392, 60, 160); const L = this.L = w.loads[0]; L.pr = 120; L.cord.off = 0; L.cord.len = 414; L.cord.hide = true; this.open = 0; this.tar = 0; this.objs.set(L, this.o_); }
  release(L) { super.release(L); if (this.pull > 60) { this.tar = this.tar ? 0 : 1; } this.pull = 0; }
  drag(L, pt, vx) { super.drag(L, pt, vx * .3); }
  update(dt) { const L = this.L, w = this.w, len = 414; if (L.goal) { const d = 60 - L.p.y - len; this.pull = Math.max(this.pull || 0, d); L.cord.len = clamp(60 - L.goal.y, len, len + 130); } else L.cord.len += (len - L.cord.len) * (1 - Math.exp(-dt * 9)); const o = this.tar - this.open; if (Math.abs(o) > .001) { this.open += o * (1 - Math.exp(-dt * 2.2)); U.uOpen.value = this.open; w.wake(); return w.step(dt) || true; } return w.step(dt); }
  extra() { const L = this.L, u = L.up, jx = L.p.x + u.x * 84, jy = L.p.y + u.y * 84, jz = L.p.z + u.z * 84; this.cords.add(L.from.x, L.from.y, L.from.z, jx, jy, jz, 0, this.cr); const q = this.o_.quaternion; for (const k of [-1, 1]) { v1.set(k * 104, 14, 0).applyQuaternion(q); this.cords.add(jx, jy, jz, L.p.x + v1.x, L.p.y + v1.y, L.p.z + v1.z, 0, this.cr * .9); } }
}
