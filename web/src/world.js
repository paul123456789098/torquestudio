// the table and everything on it. Metres, wheel at the origin of its station, north is up the page.
import * as T from 'three';
import { uniforms } from './uni.js';
import { makeWheel, railGeo, BALL_R } from './wheel.js';
import { mat, PARTS } from './shade.js';
import { Ball, Track } from './ball.js';
import { Cards, Chips, CHIP_R, CHIP_H } from './things.js';
import * as F from './faces.js';
import { tex } from './tex.js';
import { sheetGeo, SIMV, GF } from './yank.js';
import { CORE, HEAD } from './shade.js';
export const EYE = [0, -1.92854, 0.82918], FOV = 26.4, VH = .27;     // hero camera, metres of table in one screen of the flat page
const col = h => new T.Vector3(...[1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4));
export const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, seg = (a, b, x) => clamp((x - a) / (b - a));
const E3 = new T.Euler(), ZX = 'ZXY';
export const quat = (yaw, pitch, roll, q = new T.Quaternion()) => q.setFromEuler(E3.set(pitch, roll, yaw, ZX));
export class World {
  constructor(G, A) {
    this.G = G; this.A = A; const U = this.U = uniforms(A.lights), X = A.t; Object.assign(U, { tEnv: { value: X.env }, tEnvB: { value: X.envb }, tTR: { value: X.turret }, tTop: { value: X.top }, tStat: { value: X.stat }, tGround: { value: X.ground }, uCA: { value: Array.from({ length: 24 }, () => new T.Vector4()) }, uCB: { value: Array.from({ length: 24 }, () => new T.Vector4()) }, uCN: { value: 0 } });
    // travelling rig: the same camera, tone and studio, its own three lamps
    const V = this.V = { ...U }; for (const k of ['uLP', 'uLU', 'uLV', 'uLN', 'uSP', 'uSU', 'uSV', 'uSN', 'uSC', 'uSH']) V[k] = { value: U[k].value.map(v => v.clone()) }; V.uLR = { value: [.29, .26, .2] }; V.uLS = { value: [21, 11, 8] }; V.uPow = { value: 1 }; V.uBall = { value: new T.Vector4(0, 0, 0, 0) };
    this.lamps = [[-.52, .44, .76], [.80, -.30, .85], [.10, -1.1, .60]]; this.strips = [[.95, .55, .35, .05, .5, 1, .62, .28, 26], [-1.0, -.45, .30, .05, .5, 1, .16, .40, 16]]; this.mouse = [0, 0];
    this.flat = new T.Scene(); this.solid = new T.Scene(); this.cam = new T.PerspectiveCamera(FOV, 1, .02, 60); this.cam.matrixAutoUpdate = false; this.cam.matrixWorldAutoUpdate = false; for (const s of [this.flat, this.solid]) s.matrixWorldAutoUpdate = true;
    const sg = new T.SphereGeometry(20, 32, 16); sg.setAttribute('aS', new T.BufferAttribute(new Float32Array(sg.attributes.position.count), 1)); this.sky = new T.Mesh(sg, mat(U, PARTS.SKY, {}, { tBack: X.back, uEye: new T.Vector3(...EYE) }, { side: T.BackSide, mat: { depthTest: false, depthWrite: false } })); this.sky.frustumCulled = false; this.flat.add(this.sky);
    this.wheel = makeWheel(U, X, A.wheel, A.bin); this.solid.add(this.wheel.root); this.track = new Track(A.wheel.prof); this.ball = new Ball(this.track); this.rot = 0;
    const a8 = { an: 8 }; this.arcs = { live: tex(F.arcArt('LIVE TO PLAY LIVE'), a8), connect: tex(F.arcArt('LUCKYCONNECT', 96), a8), week: tex(F.archArt('LIVE IN UNDER A WEEK', 104), a8) }; const arc = this.arcs.live; this.sheets = {}; const sheet = (n, c0, c1, ar) => { const m = mat(V, PARTS.CLOTH, ar ? { MAT: 1 } : {}, { ...(ar ? { tMat: this.matTex = tex(F.matArt('Lucky Seven'), { an: 8 }), uMat: new T.Vector4(0, -9, .125, .19), uM0: F.lin(F.CLOTHS[0][1]), uM1: F.lin(F.CLOTHS[0][1]), uMT: 1 } : {}), tPrint: arc, tEc: X.Ecloth, tWeave: X.weave, tSheet: null, tInk: null, uPrint: new T.Vector4(-.66, -.66, ar ? 1 / 1.32 : 0, 1 / .42), uEcR: new T.Vector4(-.66, -2.75, 1 / 1.32, 1 / 3.37), uSheet: new T.Vector4(), uC0: col(c0), uC1: col(c1), uInk: new T.Vector3(.76, .43, .09), uCream: new T.Vector3(.93, .84, .70), uOff: new T.Vector2(), uSheetOn: 0, uBaked: 1 }, { mat: { depthTest: false, depthWrite: false } }); const o = new T.Mesh(new T.PlaneGeometry(1, 1), m); o.geometry.setAttribute('aS', new T.BufferAttribute(new Float32Array(4), 1)); o.frustumCulled = false; this.flat.add(o); return this.sheets[n] = o; };
    sheet('connect', '#970049', '#b8035f'); sheet('house', '#122c3a', '#214456'); sheet('live', '#420c58', '#5c1677', true);
    // the same purple cloth as a simulated sheet, and its shadow on the one underneath
    const lu = this.sheets.live.material.uniforms, su = this.simU = { ...lu, tSim: { value: A.yank }, uFr: { value: 0 }, uFlat: { value: 0 }, uSh2: { value: new T.Vector2() } }; const sg2 = sheetGeo(3), fm = (u, o) => new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: u, defines: { SIM: 1, MAT: 1 }, vertexShader: SIMV, fragmentShader: CORE + HEAD.replace('in vec3 vP,vN,vL; in float vS;', 'in vec3 vP,vN;') + PARTS.CLOTH, side: T.DoubleSide, ...o });
    this.sim = new T.Mesh(sg2, fm(su, {})); this.sim.frustumCulled = false; this.sim.visible = false; this.solid.add(this.sim); this.simSh = [[.35, -.35, .16], [.55, -.42, .15], [.75, -.60, .14], [.30, -.85, .12]].map(([x, y, a]) => { const m = new T.Mesh(sg2, fm({ ...su, uFlat: { value: a }, uSh2: { value: new T.Vector2(x, y) } }, { transparent: true, depthTest: false, depthWrite: false, blending: T.NormalBlending })); m.frustumCulled = false; m.visible = false; this.flat.add(m); return m; }); this.GF = GF;
    this.rail = new T.Mesh(new T.BufferGeometry(), mat(V, PARTS.LEATHER, {}, { tLea: X.weave }, { side: T.DoubleSide })); this.rail.frustumCulled = false; this.solid.add(this.rail);
    // cards
    const ct = (c, an = 8) => tex(c, { an }); this.game = new Cards(V, 5, .0805, .1127, .0050, { face: ct(F.gameFaces(A.photos)), back: ct(F.gameBacks()), grid: new T.Vector2(5, 1), gridB: new T.Vector2(3, 2) });
    const back = ct(F.backFace({})); this.prov = new Cards(V, 72, .063, .088, .0034, { face: ct(F.provFaces()), back, grid: new T.Vector2(12, 6) }); this.aces = new Cards(V, 4, .0992, .1378, .0060, { face: ct(F.aceFaces()), back, grid: new T.Vector2(4, 1) }); this.solid.add(this.game.mesh, this.prov.mesh, this.aces.mesh);
    const K = ['#e2055c', '#ffffff', '#3a1150', '#d08e1c', '#2a0c3a', '#fff4dc', '#7cc9bc', '#ffffff', '#15323a', '#3a1150', '#e0ae49', '#ffffff', ...F.CLOTHS.flatMap(c => [c[1], '#e2b04e', c[1]])].map(col); this.chips = new Chips(V, 96, ct(F.inlays()), K); this.solid.add(this.chips.mesh);
    this.q = new T.Quaternion(); this.m = new T.Matrix4(); this.station = 0; this.yW2 = -3.3;
  }
  // sizes of the page turned into places on the table
  layout(L) {
    this.L = L; const g = this.rail.geometry; this.rail.geometry = railGeo(.66, .62, L.yEnd, .30); g.dispose(); this.yW2 = L.yW2; const put = (n, a, b) => { const o = this.sheets[n]; o.userData = { a, b }; }; put('live', .62, L.y1b - 2.); put('connect', .62, L.yW2 + .0); put('house', L.yW2 + .0, L.yEnd);
    for (const [n, y] of [['live', L.y1], ['connect', L.y2], ['house', L.y3]]) { const p = L.prints[n], u = this.sheets[n].material.uniforms; if (p) { u.tSheet.value = p.tex; u.tInk.value = p.ink; u.uSheetOn.value = 1; u.uSheet.value.set(-p.w / 2 * L.pxm, y, 1 / (p.w * L.pxm), 1 / (p.h * L.pxm)); } }
  }
  at(st) { this.station = st; const cu = this.sheets.connect.material.uniforms; cu.tPrint.value = st ? this.arcs.week : this.arcs.connect; cu.uPrint.value.set(-.66, st ? this.yW2 + .24 : -.66, 1 / 1.32, 1 / .42); this.U.tGround.value = st ? this.A.t.ground2 : this.A.t.ground; this.oy = st ? this.yW2 : 0; for (const k in this.sheets) { const o = this.sheets[k], { a, b } = o.userData; o.scale.set(1.32, a - b, 1); o.position.set(0, (a + b) / 2 - this.oy, 0); o.material.uniforms.uOff.value.set(0, this.oy); } this.rail.position.y = -this.oy; }
  // camera from place, heading, tilt and roll; pitch -90 looks straight down with north up
  look(x, y, z, yaw, pitch, roll, fov, w, h, jx = 0, jy = 0) { quat(yaw, pitch + Math.PI / 2, roll, this.q); this.aim(x, y, z, this.q, fov, w, h, jx, jy); }
  aim(x, y, z, q, fov, w, h, jx = 0, jy = 0) {
    const c = this.cam; c.fov = fov; c.aspect = w / h; c.near = .02; c.updateProjectionMatrix(); if (jx || jy) { c.projectionMatrix.elements[8] += 2 * jx / w; c.projectionMatrix.elements[9] += 2 * jy / h; c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); }
    c.position.set(x, y, z); c.quaternion.copy(q); c.matrixWorld.compose(c.position, q, c.scale); c.matrixWorldInverse.copy(c.matrixWorld).invert(); this.U.uCam.value.copy(c.position);
  }
  light(cx, cy) {   // travelling lamps over a point of the table
    const V = this.V, a = new T.Vector3(), t = new T.Vector3(cx, cy, 0); this.lamps.forEach((l, i) => { const p = V.uLP.value[i].set(cx + l[0] + this.mouse[0] * .10, cy + l[1] + this.mouse[1] * .10, l[2]); const n = V.uLN.value[i].copy(t).sub(p).normalize(); V.uLU.value[i].crossVectors(a.set(0, 0, 1), n).normalize(); V.uLV.value[i].crossVectors(n, V.uLU.value[i]); });
    this.strips.forEach((l, i) => { const p = V.uSP.value[i].set(cx + l[0], cy + l[1], l[2]); const n = V.uSN.value[i].copy(t).sub(p).normalize(); V.uSU.value[i].crossVectors(a.set(0, 0, 1), n).normalize(); V.uSV.value[i].crossVectors(n, V.uSU.value[i]); V.uSH.value[i].set(l[3], l[4]); V.uSC.value[i].set(l[5], l[6], l[7]).multiplyScalar(l[8]); });
  }
  caster(i, x, y, z, r, hx = 0, hy = 0, a = 0) { this.V.uCA.value[i].set(x, y, z, r); this.V.uCB.value[i].set(hx, hy, Math.cos(a), Math.sin(a)); }
  setBall(p, rot, q) { this.rot = rot; this.wheel.rot.rotation.z = rot; this.U.uRot.value = rot; this.wheel.ball.position.set(p[0], p[1], p[2]); if (q) this.wheel.ball.quaternion.set(q[0], q[1], q[2], q[3]); this.U.uBall.value.set(p[0], p[1], p[2], BALL_R); }
  name(t) { this.matTex.image = F.matArt(t); this.matTex.needsUpdate = true; }
  dress(i) { const u = this.sheets.live.material.uniforms; u.uM0.value.copy(u.uM1.value); u.uM1.value.copy(F.lin(F.CLOTHS[i][1])); }
}
export { CHIP_R, CHIP_H, T };
