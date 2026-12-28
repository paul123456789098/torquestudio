// one frame in the hand: turn it, move the scanner across it. at the end the lights go out
import { THREE, fsq, clamp, comp, textTex, setLines, XRAY, BG } from './stage.js'; import { lerp, sm } from './gl.js'; import { Frame, ORT } from './mat.js';
export const PARTS = [['alu', 'Rim and temples', '7075 aluminium'], ['aluraw', 'Hinges', 'Raw 7075'], ['steel', 'Screws', 'Steel, T4'], ['lens', 'Shield', 'Mineral glass, 1.4 mm'], ['rubber', 'Gasket', 'Black rubber'], ['silicone', 'Nose pads', 'Clear silicone']];
const WALL = /* glsl */`precision highp float; varying vec2 vUv; uniform sampler2D tT, tS; uniform vec4 uBox, uO, uSh; uniform vec2 uSz; uniform float uD, uLit;
float h21(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); vec3 c = vec3(.957,.965,.969); vec2 q = (p-uBox.xy)/uBox.zw; float t = q.x>0.&&q.x<1.&&q.y>0.&&q.y<1. ? texture2D(tT, q).a : 0.; c = mix(c, vec3(.039,.043,.047), t);
  vec2 s = (p-uSh.xy)/uSh.zw; float k = s.x>0.&&s.x<1.&&s.y>0.&&s.y<1. ? texture2D(tS, vec2(s.x, 1.-s.y)).r : 0.; c *= 1.-k*vec3(.33,.315,.30); c = mix(vec3(.0196,.0196,.0235), c, uLit); gl_FragColor = vec4(c+(h21(f)-.5)/255.*uLit, 1.); }`;
const COMP = /* glsl */`precision highp float; uniform sampler2D tR, tX, tT; uniform vec4 uBox, uO; uniform vec2 uCv, uPx; uniform float uQ, uD, uLine, uLit; uniform vec2 uSpan;
${XRAY}
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), uv = f/uCv*uQ; vec3 c;
  if(p.x > uLine){ vec2 q = (p-uBox.xy)/uBox.zw; float t = 0., b = 0.; if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ t = texture2D(tT, q).a; b = texture2D(tT, q, 4.5).a; } c = XBG*xcol(xsee(tX, uv, uPx))*exp(-(t*.34+max(t-b,0.)*.75)*vec3(1.05,.52,.105)); c = mix(vec3(.0196,.0196,.0235), c, uLit); }
  else c = texture2D(tR, uv).rgb; float dl = abs(p.x-uLine); c = mix(c, vec3(.039,.043,.047), (1.-smoothstep(1.,1.55,dl))*uLit*step(uSpan.x,p.y)*step(p.y,uSpan.y)); gl_FragColor = vec4(c, 1.); }`;
export class Spin {   // turned by hand, keeps its swing for a while
  constructor() { this.q = new THREE.Quaternion(); this.w = new THREE.Vector3(); this.t = new THREE.Quaternion() }
  push(dx, dy) { this.w.set(dy, dx, 0).multiplyScalar(1); this.apply(this.w.x, this.w.y) }
  apply(x, y) { this.t.setFromEuler(E.set(x, y, 0, 'XYZ')); this.q.premultiply(this.t).normalize() }
  tick(dt, held) { const m = Math.abs(this.w.x) + Math.abs(this.w.y); if (held) { this.w.multiplyScalar(Math.exp(-dt * 18)); return m > 1e-5 } if (m < 2e-5) { this.w.set(0, 0, 0); return false } this.w.multiplyScalar(Math.exp(-dt * 2.6)); this.apply(this.w.x * dt * 60, this.w.y * dt * 60); return true }
}
const E = new THREE.Euler(), M1 = new THREE.Matrix4();
export class Shade {  // soft shadow on the wall behind, from the same models
  constructor(st) { this.st = st; const o = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; this.a = new THREE.WebGLRenderTarget(512, 512, o); this.b = new THREE.WebGLRenderTarget(512, 512, o); this.c = new THREE.WebGLRenderTarget(512, 512, o); this.cam = new THREE.OrthographicCamera(-150, 150, 150, -150, 1, 2000); this.cam.layers.set(1);
    const g = d => fsq(`precision highp float; varying vec2 vUv; uniform sampler2D t; uniform float r; void main(){ float s = 0., w = 0.; for(int i=-12;i<=12;i++){ float f = float(i)/12., k = exp(-f*f*2.4); vec4 c = texture2D(t, vUv+${d}*f*r); s += k*(${d === 'vec2(1.,0.)' ? '1.-exp(-1.15*max(c.r+c.g+c.b,0.))' : 'c.r'}); w += k; } gl_FragColor = vec4(s/w); }`, { t: { value: null }, r: { value: .07 } }); this.h = g('vec2(1.,0.)'); this.v = g('vec2(0.,1.)') }
  /* everything is slid along the light until it meets a wall k behind the middle of the object */
  draw(scene, at, dir, r, k) { const R = this.st.r, c = this.cam; c.position.set(at.x, at.y, at.z + 700); c.quaternion.identity(); c.updateMatrixWorld(); c.updateProjectionMatrix(); const sx = -dir.x / dir.z, sy = -dir.y / dir.z, z0 = 700 + k; M1.set(1, 0, sx, sx * z0, 0, 1, sy, sy * z0, 0, 0, 1, 0, 0, 0, 0, 1); c.projectionMatrix.multiply(M1); c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); ORT.value = 1; R.setRenderTarget(this.a); R.setClearColor(0, 0); R.clear(true, false, false); R.render(scene, c); ORT.value = 0; this.h.u.t.value = this.a.texture; this.h.u.r.value = r; R.setRenderTarget(this.b); R.render(this.h.scene, this.h.cam); this.v.u.t.value = this.b.texture; this.v.u.r.value = r; R.setRenderTarget(this.c); R.render(this.v.scene, this.v.cam); return this.c.texture }
}
export class Hand {
  constructor(st, mats, A) {
    this.st = st; this.el = document.querySelector('#hand'); this.h2 = this.el.querySelector('.gh'); const L = this.L = mats.light('studio', 'dark'); L.uExp.value = 1.05; L.uCon.value = .35; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 1, 50, 3000); this.f = new Frame(st.gl, mats, 'nulla', L, A.map_nulla); this.g = new THREE.Group(); this.f.root.position.set(0, 0, 52); this.g.add(this.f.root); this.scene.add(this.g); this.sp = new Spin(); this.sh = new Shade(st); this.lit = 1; this.line = null; this.sel = null; this.k = PARTS.map(() => 1);
    const U = { tT: { value: null }, uBox: { value: new THREE.Vector4() }, uO: { value: new THREE.Vector4() }, uD: { value: 1 }, uLit: { value: 1 } }; this.U = U;
    this.wall = fsq(WALL, { ...U, tS: { value: null }, uSh: { value: new THREE.Vector4() }, uSz: { value: new THREE.Vector2() } }); this.c2 = comp(COMP, { ...U, tR: { value: null }, tX: { value: null }, uCv: { value: new THREE.Vector2() }, uPx: { value: new THREE.Vector2() }, uLine: { value: 0 }, uQ: { value: 1 }, uSpan: { value: new THREE.Vector2() } });
    const ul = document.querySelector('#parts'); ul.innerHTML = PARTS.map((p, i) => `<li tabindex="0" data-i="${i}"><b>${p[1]}</b><span>${p[2]}</span></li>`).join(''); const on = e => { const li = e.target.closest('li'); this.sel = li ? +li.dataset.i : null; this.touchd = true }, off = () => { this.sel = null; this.touchd = true }; ul.addEventListener('pointerover', on); ul.addEventListener('pointerleave', off); ul.addEventListener('focusin', on); ul.addEventListener('focusout', off);
    this.kk = this.f.xm.map(m => m.uniforms.uK.value.clone()); this.ss = this.f.xm.map(m => m.uniforms.uShell.value);
  }
  layout(S) {
    const r = this.el.getBoundingClientRect(); this.y0 = r.top + scrollY; this.h = r.height; const { W, H, D } = S; const P = W < 820; this.ppm = P ? W * .0056 : Math.min(W * .00405, H * .0076); this.d = 640; const c = this.cam; c.fov = 2 * Math.atan(this.h / this.ppm / 2 / this.d) * 180 / Math.PI; c.aspect = W / this.h; c.position.set(0, 0, this.d); c.updateProjectionMatrix();
    this.px = P ? W * .5 : W * .565; this.py0 = this.py = P ? 330 + W * .03 : Math.min(H * .635, this.h * .60); const t = setLines(this.st.gl, this.h2, { x: 0, y: this.y0 }, D, this.U.tT.value); this.U.tT.value = t.t; this.U.uBox.value.set(...t.box); this.U.uD.value = D; this.c2.u.uSpan.value.set(this.py - 64 * this.ppm, this.py + 64 * this.ppm); this.c2.u.uCv.value.set(this.st.w, this.st.h); this.c2.u.uPx.value.set(1 / this.st.w, 1 / this.st.h); this.g.position.set((this.px - W / 2) / this.ppm, -(this.py - this.h / 2) / this.ppm, 0); this.p = null;
  }
  rect(S) { return { x: 0, y: this.y0, w: S.W, h: this.h } }
  place(S) { const d = Math.max(0, S.y - (this.y0 + this.h - S.H * .80)); const M = Math.max(20, this.h - this.py0 - 34 * this.ppm - 10), py = this.py0 + M * (1 - Math.exp(-d * .8 / M)); if (py !== this.py) { this.py = py; this.g.position.y = -(py - this.h / 2) / this.ppm; this.c2.u.uSpan.value.set(py - 64 * this.ppm, py + 64 * this.ppm); return true } return false }
  hit(x, y, S) { const dx = x - this.px, dy = y + S.y - this.y0 - this.py; return Math.abs(dx) < 105 * this.ppm && Math.abs(dy) < 62 * this.ppm }
  update(S, vis) {
    if (!vis) return false; let dirty = !!this.touchd; this.touchd = false; if (this.place(S)) dirty = true; const p = clamp((S.y + S.H - this.y0) / (this.h + S.H)); if (p !== this.p) { this.p = p; dirty = true }
    if (this.sp.tick(S.dt, this.held)) dirty = true; const q = this.g.quaternion; q.setFromEuler(E.set(.10 + (p - .45) * -.55, lerp(1.0, -.72, sm(.10, .95, p)), (p - .45) * -.10, 'XYZ')).premultiply(this.sp.q);
    // which part is asked for
    this.k = this.k.map((v, i) => { const t = this.sel === null || this.sel === i ? 1 : .13, n = v + (t - v) * (1 - Math.exp(-S.dt * 16)); if (Math.abs(n - v) > .002) { dirty = true; return n } return t }); this.f.parts.forEach((o, j) => { const i = PARTS.findIndex(p => p[0] === o.p.m), k = i < 0 ? (this.sel === null ? 1 : Math.min(...this.k)) : this.k[i]; this.f.xm[j].uniforms.uK.value.copy(this.kk[j]).multiplyScalar(k); });
    const inside = S.over && !S.touch && S.my + S.y > this.y0 && S.my + S.y < this.y0 + this.h; let L = this.px + 26 * this.ppm; if (this.lit < .5) { L = S.W + 40; this.line = this.line === null || this.line > S.W * .9 ? this.line : S.W + 40 } else if (this.sel !== null) L = -20; else if (this.held) L = this.hl; else if (inside) L = S.mx; if (this.line === null) this.line = L; const pl = this.line; this.line += (L - this.line) * (1 - Math.exp(-S.dt * 13)); if (Math.abs(this.line - pl) > .05) dirty = true; else this.line = L; this.c2.u.uLine.value = this.line;
    if (this.lit !== this.U.uLit.value) { this.U.uLit.value = this.lit; dirty = true } this.L.uEM.value = 1 - this.lit; this.L.uExp.value = lerp(1.25, 1.05, this.lit); return dirty;
  }
  real(st, c) {
    this.U.uO.value.set(Math.round(c.x * st.q), Math.round(c.y * st.q) + Math.round(c.h * st.q), c.ox, c.oy); this.U.uD.value = st.S.D * st.q; this.scene.updateMatrixWorld(); this.wall.u.tS.value = this.sh.draw(this.scene, this.g.position, V1.set(-.15, .27, 1), .017, 112); const s = 300 * this.ppm; this.wall.u.uSh.value.set(this.px - s / 2, this.py - s / 2, s, s);
    const L = c.x + (this.line - c.ox) * st.S.D; st.look(this.cam, this.R, c); st.into(st.rt, c); if (!st.sub(st.rt, c, c.x, L + 2)) return; st.r.clear(false, true, false); st.r.render(this.wall.scene, this.wall.cam); this.cam.layers.set(0); st.r.render(this.scene, this.cam)
  }
  xray(st, c) { const L = c.x + (this.line - c.ox) * st.S.D; st.look(this.cam, this.R, c); st.into(st.xr, c); if (!st.sub(st.xr, c, L - 3, 1e6)) return; st.r.setClearColor(0, 0); st.r.clear(true, false, false); this.f.eye(this.cam); this.cam.layers.set(1); st.r.render(this.scene, this.cam) }
  comp(st, c, w) { const u = this.c2.u; u.tR.value = st.rt.texture; u.tX.value = st.xr.texture; u.uQ.value = st.q; this.U.uD.value = st.S.D; this.U.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.c2.draw(st.r, w) }
}
const V1 = new THREE.Vector3();
