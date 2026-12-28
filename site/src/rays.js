// what the scanner sees in the same shot: the trays and the frames as they stand in the film, by thickness and matter, through the same lens
import { THREE, XRAY, comp } from './stage.js'; import { xmat } from './matter.js'; import { stock, GRAIN } from './cine.js';
export const CAM = { at: [-275, 352, 925], to: [2, 44, -56], lens: 77 }, PITCH = 470, SET = { nulla: [-9, -16, 6], kastel: [7, -20, -9], vitrine: [-4, -16, 4], grava: [11, -18, 10], parapet: [-13, -18, -6], subject: [5, -14, 8] };
/* the tray as one closed skin, from the middle of its floor round the rim to the middle of its foot */
function tray() {
  const A = 166, B = 128, R = 36, H = 27, P = [[166, 2.6], [90, 2.6], [25, 2.6], [16.5, 2.9], [14.6, 4.6], [11.3, 24.6], [9, 26.6], [2, 27], [.4, 26.2], [0, 24.6], [0, 18], [2.6, 18], [2.6, 24.2], [8.6, 24.2], [13.2, 1.2], [15, 0], [27, 0], [90, 0], [166, 0]], M = 88, v = [], n = [], ix = [];
  const ring = d => { const o = []; if (d > 120) { for (let i = 0; i < M; i++) o.push([0, 0]); return o } const a = Math.max(1, A - d), b = Math.max(1, B - d), r = Math.min(Math.max(R - d, 4), b * .9); for (let i = 0; i < M; i++) { const q = Math.floor(i / (M / 4)), t = (i % (M / 4)) / (M / 4 - 1) * Math.PI / 2, s = [[1, 1], [-1, 1], [-1, -1], [1, -1]][q], u = q % 2 ? Math.PI / 2 - t : t; o.push([s[0] * (a - r + r * Math.cos(u)), s[1] * (b - r + r * Math.sin(u))]) } return o };
  P.forEach(([d, y]) => ring(d).forEach(([x, z]) => v.push(x, y, z))); for (let j = 0; j < P.length - 1; j++) for (let i = 0; i < M; i++) { const a = j * M + i, b = j * M + (i + 1) % M, c = a + M, e = b + M; ix.push(a, c, b, b, c, e) }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(v), 3)); g.setIndex(ix); g.computeVertexNormals(); const N = g.attributes.normal.array, o = new Float32Array(N.length / 3 * 2); for (let i = 0; i < N.length / 3; i++) { let x = N[i * 3], y = N[i * 3 + 1], z = N[i * 3 + 2]; const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; x /= s; y /= s; if (z < 0) { const a = (1 - Math.abs(y)) * (x >= 0 ? 1 : -1), b = (1 - Math.abs(x)) * (y >= 0 ? 1 : -1); x = a; y = b } o[i * 2] = x; o[i * 2 + 1] = y }
  g.setAttribute('aN', new THREE.BufferAttribute(o, 2)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
  // the skin must face outwards: the scanner adds and subtracts by it
  let vol = 0; for (let i = 0; i < ix.length; i += 3) { const [a, b, c] = [ix[i] * 3, ix[i + 1] * 3, ix[i + 2] * 3]; vol += v[a] * (v[b + 1] * v[c + 2] - v[b + 2] * v[c + 1]) - v[a + 1] * (v[b] * v[c + 2] - v[b + 2] * v[c]) + v[a + 2] * (v[b] * v[c + 1] - v[b + 1] * v[c]) } if (vol < 0) { const q = g.index.array; for (let i = 0; i < q.length; i += 3) { const t = q[i]; q[i] = q[i + 1]; q[i + 1] = t } for (let i = 0; i < o.length; i++) o[i] = o[i] } return g;
}
export class XFrame {
  constructor(gl, id) {
    const m = gl.man[id]; this.m = m; this.root = new THREE.Group(); this.arms = {}; this.zc = { value: 0 }; for (const [g, sx] of [['tl', 1], ['tr', -1]]) { const o = this.arms[g] = new THREE.Group(); o.position.set(m.pivot[0] * sx, m.pivot[1], m.pivot[2]); this.root.add(o) }
    for (const p of m.parts) { const o = new THREE.Mesh(gl.geometry(id, p), xmat(p.m, p, this.zc)); o.frustumCulled = false; (this.arms[p.g] || this.root).add(o) }
  }
  eye(cam) { this.root.getWorldPosition(TV); this.zc.value = TV.distanceTo(cam.position) }
}
const TV = new THREE.Vector3(), RAD = Math.PI / 180;
export class Rays {
  constructor(gl, data) {
    this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 16 / 9, 50, 4000); this.cam.position.set(...CAM.at); this.cam.lookAt(...CAM.to); this.cam.fov = 2 * Math.atan(18 / CAM.lens * 9 / 16) / RAD; this.cam.updateProjectionMatrix(); const tg = this.tg = tray();
    this.items = data.map((d, i) => { const g = new THREE.Group(), zc = { value: 0 }, t = new THREE.Mesh(tg, xmat('pp', { lo: [0, 0, 0], s: 1 }, zc)); t.frustumCulled = false; g.add(t); const f = new XFrame(gl, d.id), [yaw, dz, dx] = SET[d.id], P = gl.man[d.id].stand, h = new THREE.Group(); h.rotation.y = yaw * RAD; h.position.set(dx, 0, dz); f.root.applyMatrix4(new THREE.Matrix4().set(...P.R[0], P.t[0], ...P.R[1], P.t[1], ...P.R[2], P.t[2], 0, 0, 0, 1)); h.add(f.root); g.add(h); this.scene.add(g); return { d, g, f, zc } });
  }
  /* the tray that is still inside, or is just coming out: its place on the page and its number */
  where(s, fit) { let i = Math.max(0, Math.min(5, Math.ceil((s + 215) / PITCH))); if (s - PITCH * i < -470) i = Math.max(0, i - 1); const c = this.cam; c.clearViewOffset(); c.updateMatrixWorld(); TV.set(4, 24, s - PITCH * i).project(c); return [fit.x + (TV.x * .5 + .5) * fit.z, fit.y + (.5 - TV.y * .5) * fit.w, i] }
  /* s: travel of the belt. fit: where the picture lies; box: the part of it wanted, both in page pixels */
  draw(st, rt, s, fit, box, k) {
    for (const it of this.items) { const i = this.items.indexOf(it), z = s - PITCH * i; it.g.visible = z > -760 && z < 420; it.g.position.set(0, .25, z) } this.scene.updateMatrixWorld(); for (const it of this.items) if (it.g.visible) { it.f.eye(this.cam); it.zc.value = it.g.position.distanceTo(this.cam.position) }
    return shoot(st, rt, this.scene, this.cam, fit, box, k);
  }
}
/* the same for the turning table: one frame on it, turned by a degrees */
export class TurnRays {
  constructor(gl) { this.gl = gl; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 16 / 9, 50, 4000); this.cam.position.set(-70, 186, 905); this.cam.lookAt(13, 25, 40); this.cam.fov = 2 * Math.atan(18 / 96 * 9 / 16) / RAD; this.cam.updateProjectionMatrix(); this.t = new THREE.Group(); this.t.position.set(0, 7.1, 64); this.scene.add(this.t); this.f = {} }
  use(id) { this.now = this.f[id] ??= (() => { const f = new XFrame(this.gl, id), P = this.gl.man[id].stand; f.root.applyMatrix4(new THREE.Matrix4().set(...P.R[0], P.t[0], ...P.R[1], P.t[1] - 2.38, ...P.R[2], P.t[2] - 6, 0, 0, 0, 1)); this.t.add(f.root); return f })(); for (const k in this.f) this.f[k].root.visible = this.f[k] === this.now }
  /* where a point of the frame stands on the page */
  at(x, y, z, a, fit) { const c = this.cam; c.clearViewOffset(); c.updateMatrixWorld(); this.t.rotation.y = a * RAD; this.t.updateMatrixWorld(); TV.set(x, y, z).applyMatrix4(this.t.matrixWorld).project(c); return [fit.x + (TV.x * .5 + .5) * fit.z, fit.y + (.5 - TV.y * .5) * fit.w] }
  draw(st, rt, a, fit, box, k) { this.t.rotation.y = a * RAD; this.scene.updateMatrixWorld(); this.now.eye(this.cam); return shoot(st, rt, this.scene, this.cam, fit, box, k) }
}
/* the part of the picture that is wanted, both in page pixels */
const shoot = (st, rt, scene, cam, fit, box, k) => { const w = Math.round(box[2] * k), h = Math.round(box[3] * k); cam.setViewOffset(fit.z * k, fit.w * k, (box[0] - fit.x) * k, (box[1] - fit.y) * k, w, h); const r = st.r; rt.viewport.set(0, 0, w, h); rt.scissor.set(0, 0, w, h); rt.scissorTest = true; r.setRenderTarget(rt); r.setClearColor(0, 0); r.clear(true, false, false); r.render(scene, cam); return [w, h] };
/* the monitor: a window of the picture where matter is seen instead of light */
const MON = /* glsl */`precision highp float; uniform sampler2D tX, tG; uniform vec4 uO, uW; uniform vec2 uCv, uSz, uGo; uniform float uD, uGr;
${XRAY}
${GRAIN}
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uW.xy)/uW.zw; vec2 o = max(uW.xy-p, p-uW.xy-uW.zw); float d = length(max(o, 0.));
  /* it is a lit screen in a dark hall: a little of its light spills into the lens */
  if(d > 0.){ if(d > 150.) discard; vec3 g = vec3(.30,.085,.03)*exp(-d/4.5)*.55+vec3(.105,.11,.115)*exp(-d/30.); gl_FragColor = vec4(stock(g, f)*step(.002, g.g), .35*exp(-d/2.)*0.); return; }
  vec2 uv = vec2(q.x, 1.-q.y)*uSz/uCv; vec3 c = XBG*xcol(xsee(tX, uv, 1./uCv)); vec2 e = min(q, 1.-q)*uW.zw; c *= .972+.028*smoothstep(0., 60., min(e.x, e.y)); gl_FragColor = vec4(clamp(stock(c, f), 0., 1.), 1.); }`;
export const monitor = () => comp(MON, { tX: { value: null }, uO: { value: new THREE.Vector4() }, uW: { value: new THREE.Vector4() }, uCv: { value: new THREE.Vector2() }, uSz: { value: new THREE.Vector2() }, uD: { value: 1 }, tG: { value: stock() }, uGo: { value: new THREE.Vector2(0, 1.4) }, uGr: { value: .05 } });
