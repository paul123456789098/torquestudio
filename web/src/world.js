// the table and everything on it. Metres, wheel at the origin of its station, north is up the page.
import * as T from 'three';
import { uniforms } from './uni.js';
import { makeWheel, railGeo, BALL_R } from './wheel.js';
import { mat, PARTS } from './shade.js';
import { Ball, Track } from './ball.js';
import { Cards, Chips, CHIP_R, CHIP_H } from './things.js';
import * as F from './faces.js';
import { tex } from './tex.js';
import { sheetGeo, SIMV, GF, clothAt } from './yank.js';
import { CORE, HEAD } from './shade.js';
import { Rig } from './rig.js';
export const EYE = [0, -1.92854, 0.82918], FOV = 26.4, VH = .27;     // hero camera, metres of table in one screen of the flat page
const col = h => new T.Vector3(...[1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4));
export const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, seg = (a, b, x) => clamp((x - a) / (b - a));
const AX = new T.Vector3(1, 0, 0), AZ = new T.Vector3(0, 0, 1), qt = new T.Quaternion();
export const quat = (yaw, tilt, roll, q = new T.Quaternion()) => { q.setFromAxisAngle(AZ, yaw).multiply(qt.setFromAxisAngle(AX, tilt)); return roll ? q.multiply(qt.setFromAxisAngle(AZ, roll)) : q; };
// heading, tilt and roll of a matrix, as look() takes them
export const heading = m => { const e = m.elements, l = Math.hypot(e[8], e[9], e[10]), f = [-e[8] / l, -e[9] / l, -e[10] / l], yaw = Math.atan2(-f[0], f[1]), pit = Math.asin(f[2]), k = quat(yaw, pit + Math.PI / 2, 0).invert(), x = new T.Vector3(e[0], e[1], e[2]).normalize().applyQuaternion(k); return [yaw, pit, Math.atan2(x.y, x.x)]; };
const CELLV = 'in vec4 iC; in uint iM; flat out uint vMask; out vec3 vP,vN,vL; out float vS; void main(){ vMask=iM; vP=vec3(iC.xy+position.xy*iC.zw,0.); vL=vP; vS=0.; vN=vec3(0.,0.,1.); gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }';
export class World {
  constructor(G, A) {
    this.G = G; this.A = A; const U = this.U = uniforms(A.lights), X = A.t; Object.assign(U, { tN: { value: X.noise }, tEnv: { value: X.env }, tEnvB: { value: X.envb }, tTR: { value: X.turret }, tTop: { value: X.top }, tStat: { value: X.stat }, tGround: { value: X.ground }, uCA: { value: Array.from({ length: 24 }, () => new T.Vector4()) }, uCB: { value: Array.from({ length: 24 }, () => new T.Vector4()) }, uCN: { value: 0 } });
    // travelling rig: the same camera, tone and studio, its own three lamps
    const V = this.V = { ...U }; for (const k of ['uLP', 'uLU', 'uLV', 'uLN', 'uLC', 'uSP', 'uSU', 'uSV', 'uSN', 'uSC', 'uSH']) V[k] = { value: U[k].value.map(v => v.clone()) }; V.uLR = { value: [.17, .22, .2] }; V.uLS = { value: [30, 9, 5] }; [[1, .955, .89], [.74, .80, 1.10], [1, .62, .80]].forEach((c, i) => V.uLC.value[i].set(...c)); V.uPow = { value: 1 }; V.uBall = { value: new T.Vector4(0, 0, 0, 0) };
    this.lamps = [[-.37, .31, .48], [.75, -.12, .70], [.10, -1.1, .60]]; this.strips = [[.95, .55, .35, .05, .5, 1, .62, .28, 26], [-1.0, -.45, .30, .05, .5, 1, .16, .40, 16]]; this.mouse = [0, 0];
    this.flat = new T.Scene(); this.solid = new T.Scene(); this.cam = new T.PerspectiveCamera(FOV, 1, .02, 60); this.cam.matrixAutoUpdate = false; this.cam.matrixWorldAutoUpdate = false; for (const s of [this.flat, this.solid]) s.matrixWorldAutoUpdate = true;
    const sg = new T.SphereGeometry(20, 32, 16); sg.setAttribute('aS', new T.BufferAttribute(new Float32Array(sg.attributes.position.count), 1)); this.sky = new T.Mesh(sg, mat(U, PARTS.SKY, {}, { tBack: X.back, uEye: new T.Vector3(...EYE), uDim: .8, uBl: 0 }, { side: T.BackSide, mat: { depthTest: false, depthWrite: false } })); this.sky.frustumCulled = false; this.flat.add(this.sky);
    this.wheel = makeWheel(U, X, A.wheel, A.bin); this.solid.add(this.wheel.root); this.track = new Track(A.wheel.prof); this.ball = new Ball(this.track); this.rot = 0;
    const a8 = { an: 8 }; this.arcs = { live: tex(F.arcArt('LIVE TO PLAY LIVE'), a8), connect: tex(F.arcArt('LUCKYCONNECT', 96), a8), week: tex(F.archArt('LIVE IN UNDER A WEEK', 104), a8) }; const arc = this.arcs.live; this.sheets = {}; const sheet = (n, c0, c1, ar) => { const m = mat(V, PARTS.CLOTH, ar ? { MAT: 1, CELL: 1 } : { CELL: 1 }, { ...(ar ? { tMat: this.matTex = tex(F.matArt('Lucky Seven'), { an: 8 }), uMat: new T.Vector4(0, -9, .125, .19), uM0: F.lin(F.CLOTHS[0][1]), uM1: F.lin(F.CLOTHS[0][1]), uMT: 1 } : {}), tPrint: arc, tEc: X.Ecloth, tWeave: X.weave, tSheet: null, tInk: null, uPrint: new T.Vector4(-.66, -.66, ar ? 1 / 1.32 : 0, 1 / .42), uEcR: new T.Vector4(-.66, -2.75, 1 / 1.32, 1 / 3.37), uSheet: new T.Vector4(), uC0: col(c0), uC1: col(c1), uInk: new T.Vector3(.76, .43, .09), uCream: new T.Vector3(.93, .84, .70), uOff: new T.Vector2(), uSheetOn: 0, uBaked: 1, uOpen: 0 }, { mat: { depthTest: false, depthWrite: false } }); m.vertexShader = CELLV; const o = new T.Mesh(this.cellGeo(), m); o.frustumCulled = false; this.flat.add(o); return this.sheets[n] = o; };
    sheet('connect', '#970049', '#b8035f'); sheet('house', '#122c3a', '#214456'); { const h = this.sheets.house.material; h.defines.LEA = 1; h.uniforms.tLea = { value: X.leather }; h.uniforms.uLea = { value: new T.Vector2(-9, .2) }; } sheet('live', '#420c58', '#5c1677', true);
    // the same purple cloth as a simulated sheet, and its shadow on the one underneath
    const lu = this.sheets.live.material.uniforms, su = this.simU = { ...lu, tSim: { value: A.yank }, uFr: { value: 0 }, uLift: { value: 0 }, uFlat: { value: 0 }, uSh2: { value: new T.Vector2() } }; const sg2 = sheetGeo(3), fm = (u, o) => new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: u, defines: { SIM: 1, MAT: 1 }, vertexShader: SIMV, fragmentShader: CORE + HEAD.replace('in vec3 vP,vN,vL; in float vS;', 'in vec3 vP,vN;') + PARTS.CLOTH, side: T.DoubleSide, ...o });
    this.sim = new T.Mesh(sg2, fm(su, {})); this.sim.frustumCulled = false; this.sim.visible = false; this.solid.add(this.sim); this.simSh = [[.35, -.35, .16], [.55, -.42, .15], [.75, -.60, .14], [.30, -.85, .12]].map(([x, y, a]) => { const m = new T.Mesh(sg2, fm({ ...su, uFlat: { value: a }, uSh2: { value: new T.Vector2(x, y) } }, { transparent: true, depthTest: false, depthWrite: false, blending: T.NormalBlending })); m.frustumCulled = false; m.visible = false; this.flat.add(m); return m; }); this.GF = GF;
    this.rail = new T.Mesh(new T.BufferGeometry(), mat(V, PARTS.LEATHER, {}, { tLea: X.leather }, { side: T.DoubleSide })); this.rail.frustumCulled = false; this.solid.add(this.rail);
    // cards
    const ct = (c, an = 8) => tex(c, { an }); this.game = new Cards(V, 5, .0805, .1127, .0050, { face: ct(F.gameFaces(A.photos)), back: ct(F.gameBacks()), grid: new T.Vector2(5, 1), gridB: new T.Vector2(3, 2), gloss: .42 });
    const back = ct(F.backFace({})); this.prov = new Cards(V, 69, .063, .088, .0034, { face: ct(F.provFaces()), back, grid: new T.Vector2(12, 6), gloss: .42 }); this.aces = new Cards(V, 4, .0992, .1378, .0060, { face: ct(F.aceFaces()), back, grid: new T.Vector2(4, 1), gloss: .42 }); this.solid.add(this.game.mesh, this.prov.mesh, this.aces.mesh);
    const K = ['#e2055c', '#ffffff', '#3a1150', '#d08e1c', '#2a0c3a', '#fff4dc', '#7cc9bc', '#ffffff', '#15323a', '#3a1150', '#e0ae49', '#ffffff', ...F.CLOTHS.flatMap(c => [c[1], '#e2b04e', c[1]])].map(col); this.chips = new Chips(V, 140, ct(F.inlays()), K); this.solid.add(this.chips.mesh);
    this.rig = new Rig(U, A.rig, A.rigGeo, X.Erig, X.leather);
    this.q = new T.Quaternion(); this.m = new T.Matrix4(); this.station = 0; this.yW2 = -3.3;
  }
  cellGeo() { const N = 2400, g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); const a = new T.InstancedBufferAttribute(new Float32Array(N * 4), 4), m = new T.InstancedBufferAttribute(new Uint32Array(N), 1); m.gpuType = T.IntType; a.setUsage(T.DynamicDrawUsage); m.setUsage(T.DynamicDrawUsage); g.setAttribute('iC', a); g.setAttribute('iM', m); g.instanceCount = 0; return g; }
  // part of the screen that holds anything solid, as shares of width and height
  bounds() { const c = this.cam, C = this.V.uCA.value, B = this.V.uCB.value, n = this.V.uCN.value, v = this.v3 || (this.v3 = new T.Vector3()); let x0 = 2, x1 = -2, y0 = 2, y1 = -2; for (let k = 0; k < n; k++) { const a = C[k], b = B[k], r = (a.w < 0 ? -a.w : Math.hypot(b.x, b.y)) + .004; for (const z of [0, Math.min(.45, a.z + .012)]) for (const [i, j] of [[-1, -1], [1, 1], [-1, 1], [1, -1]]) { v.set(a.x + i * r, a.y + j * r, z).project(c); x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y); } } return [x0 * .5 + .496, y0 * .5 + .494, x1 * .5 + .504, y1 * .5 + .506]; }
  // lay out the visible cells of every cloth on show; called after the shadows of the frame are known
  cells() {
    const c = this.cam, C = this.V.uCA.value, B = this.V.uCB.value, n = this.V.uCN.value, L = this.V.uLP.value, R = this.V.uLR.value, CS = .045, v = this.v3 || (this.v3 = new T.Vector3()); // what of the table can be seen at all
    let x0 = 9, x1 = -9, y0 = 9, y1 = -9; const E = 1.02; for (const [a, b] of [[-E, -E], [E, -E], [E, E], [-E, E]]) { v.set(a, b, .5).unproject(c).sub(c.position).normalize(); const dz = v.z, t = dz < -1e-4 ? Math.min(12, -c.position.z / dz) : 12 / Math.hypot(v.x, v.y); const x = c.position.x + v.x * t, y = c.position.y + v.y * t; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } if (c.isOrthographicCamera) { x0 = c.left; x1 = c.right; y0 = c.bottom; y1 = c.top; }
    // reach of every shadow on the cloth
    const bx = this.bx || (this.bx = new Float32Array(96)); for (let k = 0; k < n; k++) { const a = C[k], b = B[k], r = a.w < 0 ? -a.w : Math.hypot(b.x, b.y), z = a.z; let X0 = a.x - r - .02, X1 = a.x + r + .02, Y0 = a.y - r - .02, Y1 = a.y + r + .02; for (let i = 0; i < 2; i++) { const t = z / (L[i].z - z), cx = a.x + (a.x - L[i].x) * t, cy = a.y + (a.y - L[i].y) * t, q = r * (1 + t) + R[i] * t * .9 + .002; X0 = Math.min(X0, cx - q); X1 = Math.max(X1, cx + q); Y0 = Math.min(Y0, cy - q); Y1 = Math.max(Y1, cy + q); } bx[k * 4] = X0; bx[k * 4 + 1] = X1; bx[k * 4 + 2] = Y0; bx[k * 4 + 3] = Y1; }
    for (const s in this.sheets) { const o = this.sheets[s], g = o.geometry; if (!o.visible) continue; const { a, b } = o.userData, ya = a - this.oy, yb = b - this.oy, A = g.attributes.iC, M = g.attributes.iM; const i0 = Math.max(-15, Math.floor(x0 / CS)), i1 = Math.min(14, Math.floor(x1 / CS)), j0 = Math.floor(Math.max(y0, yb) / CS), j1 = Math.floor(Math.min(y1, ya) / CS); let q = 0; for (let j = j1; j >= j0 && q < 2399; j--) { const Y0 = Math.max(yb, j * CS), Y1 = Math.min(ya, (j + 1) * CS); if (Y1 <= Y0) continue; for (let i = i0; i <= i1 && q < 2399; i++) { const X0 = Math.max(-.66, i * CS), X1 = Math.min(.66, (i + 1) * CS); let m = 0; for (let k = 0; k < n; k++) if (bx[k * 4] < X1 && bx[k * 4 + 1] > X0 && bx[k * 4 + 2] < Y1 && bx[k * 4 + 3] > Y0) m |= 1 << k; A.array[q * 4] = X0; A.array[q * 4 + 1] = Y0; A.array[q * 4 + 2] = X1 - X0; A.array[q * 4 + 3] = Y1 - Y0; M.array[q] = m >>> 0; q++; } } g.instanceCount = q; A.clearUpdateRanges(); A.addUpdateRange(0, q * 4); M.clearUpdateRanges(); M.addUpdateRange(0, q); A.needsUpdate = M.needsUpdate = true; }
  }
  // sizes of the page turned into places on the table
  layout(L) {
    this.L = L; const g = this.rail.geometry; this.rail.geometry = railGeo(.66, .62, L.yEnd, .30); g.dispose(); this.yW2 = L.yW2; const put = (n, a, b) => { const o = this.sheets[n]; o.userData = { a, b }; }; put('live', .62, L.y1b - 2.); put('connect', .62, L.yW2 + .0); put('house', L.yW2 + .0, L.y3b - .4); this.sheets.house.material.uniforms.uLea.value.set(L.yLea, L.yLea - L.y3b);
    for (const [n, y] of [['live', L.y1], ['connect', L.y2], ['house', L.y3]]) { const p = L.prints[n], u = this.sheets[n].material.uniforms; if (p) { u.tSheet.value = p.tex; u.tInk.value = p.ink; u.uSheetOn.value = 1; u.uSheet.value.set(-p.w / 2 * L.pxm, y, 1 / (p.w * L.pxm), 1 / (p.h * L.pxm)); } }
  }
  at(st) { this.station = st; const cu = this.sheets.connect.material.uniforms; cu.tPrint.value = st ? this.arcs.week : this.arcs.connect; cu.uPrint.value.set(-.66, st ? this.yW2 + .24 : -.66, 1 / 1.32, 1 / .42); this.U.tGround.value = st ? this.A.t.ground2 : this.A.t.ground; this.oy = st ? this.yW2 : 0; for (const k in this.sheets) { const o = this.sheets[k], { a, b } = o.userData; o.scale.set(1.32, a - b, 1); o.position.set(0, (a + b) / 2 - this.oy, 0); o.material.uniforms.uOff.value.set(0, this.oy); o.material.uniforms.uOpen.value = st; } this.rail.position.y = -this.oy; }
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
  clothAt(x, y, out) { return clothAt(this.A.yank, x, y, this.simU.uFr.value, out); }
  name(t) { this.matTex.image = F.matArt(t); this.matTex.needsUpdate = true; }
  dress(i) { const u = this.sheets.live.material.uniforms; u.uM0.value.copy(u.uM1.value); u.uM1.value.copy(F.lin(F.CLOTHS[i][1])); }
}
export { CHIP_R, CHIP_H, T };
