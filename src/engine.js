// One canvas over the page. Every object is rendered into its own multisampled square, then placed on whole device pixels.
// Nothing is drawn while nothing changes; when an object rests, it keeps refining itself.
import * as THREE from 'three';
const QV = 'out vec2 v; uniform vec4 uR; void main(){ v=uv; gl_Position=vec4(mix(uR.xy,uR.zw,uv)*2.-1.,0.,1.); }';
export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const ease = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const outC = x => 1 - Math.pow(1 - clamp(x), 3);
export const deg = Math.PI / 180;

export class Engine {
  constructor(canvas) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true, depth: false, stencil: false, powerPreference: 'high-performance', premultipliedAlpha: true });
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.autoClear = false; r.setClearColor(0, 0); r.info.autoReset = false;
    this.sprites = []; this.jobs = []; this.time = 0; this.dirty = true;
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(1, 1)); this.quad.frustumCulled = false; this.qs = new THREE.Scene(); this.qs.add(this.quad); this.qc = new THREE.Camera();
    const m = (f, u, x = {}) => new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: QV, fragmentShader: 'precision highp float; in vec2 v; out vec4 o;' + f, uniforms: { uR: { value: new THREE.Vector4(0, 0, 1, 1) }, ...u }, depthTest: false, depthWrite: false, ...x });
    this.mPlace = m('uniform sampler2D t; uniform float a; void main(){ o=texture(t,v)*a; }', { t: { value: null }, a: { value: 1 } }, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor });
    this.mAcc = m('uniform sampler2D t; uniform float a; void main(){ o=vec4(texture(t,v).rgba)*a; }', { t: { value: null }, a: { value: 1 } }, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor });
    this.resize();
  }
  resize() { this.w = innerWidth; this.h = innerHeight; this.dpr = Math.min(2, devicePixelRatio || 1); this.r.setPixelRatio(this.dpr); this.r.setSize(this.w, this.h, false); for (const s of this.sprites) s.need = true; this.dirty = true; }
  blit(tex, target, mat, rect, a = 1) { this.quad.material = mat; mat.uniforms.t.value = tex; mat.uniforms.a.value = a; mat.uniforms.uR.value.set(...(rect || [0, 0, 1, 1])); this.r.setRenderTarget(target); this.r.render(this.qs, this.qc); }
  add(s) { this.sprites.push(s); s.e = this; return s; }
  // returns true while something still moves or refines
  frame() {
    let busy = false, redraw = this.dirty; const vis = [];
    for (const s of this.sprites) { const on = s.visible && s.x + s.half > 0 && s.x - s.half < this.w && s.y + s.half > 0 && s.y - s.half < this.h; if (on !== s.on) { s.on = on; redraw = true; if (on) s.need = true; } if (!on) continue; vis.push(s); const k = s.px + '|' + s.py; const px = Math.round((s.x - s.half * s.ax) * this.dpr), py = Math.round((s.y - s.half * s.ay) * this.dpr); if (px !== s.dx || py !== s.dy) { s.dx = px; s.dy = py; redraw = true; } if (s.draw()) redraw = true; if (s.need || s.n < s.maxAcc && !s.live) busy = true; }
    if (redraw) { const r = this.r; r.setRenderTarget(null); r.clear(true, false, false); const W = this.w * this.dpr, H = this.h * this.dpr; vis.sort((a, b) => a.z - b.z); for (const s of vis) if (s.tex) this.blit(s.tex, null, this.mPlace, [s.dx / W, 1 - (s.dy + s.th) / H, (s.dx + s.tw) / W, 1 - s.dy / H], s.alpha); this.dirty = false; }
    this.r.info.reset(); return busy || redraw;
  }
}

// An object with its own light, camera and shadow, placed at (x, y) css px with `R` css px per world unit.
export class Sprite {
  constructor(o) {
    Object.assign(this, { x: 0, y: 0, z: 0, R: 200, margin: 1.35, ax: 1, ay: 1, dist: 7.2, lift: .07, alpha: 1, visible: true, need: true, n: 0, maxAcc: 24, live: false, samples: 4, maxPx: 2600 }, o);
    this.scene = this.scene || new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 1, .05, 80); this.cam.up.set(0, 0, 1); this.dx = this.dy = null; this.look = this.look || new THREE.Vector3();
  }
  get half() { return this.R * this.margin; }
  touch() { this.need = true; }
  targets(tw, th) {
    if (this.tw === tw && this.th === th) return; this.tw = tw; this.th = th; this.ms?.dispose(); this.acc?.dispose(); this.out?.dispose();
    this.ms = new THREE.WebGLRenderTarget(tw, th, { samples: this.samples, depthBuffer: true, generateMipmaps: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
    this.acc = null; this.out = null; this.n = 0;
  }
  draw() {
    const e = this.e, r = e.r, k = e.dpr; let tw = 2 * Math.ceil(this.half * this.ax * k), th = 2 * Math.ceil(this.half * this.ay * k);
    if (this.live || this.need) { if (this.live && !this.need) return false; }
    else if (this.n >= this.maxAcc) return false;
    // sizes move in steps so a growing object does not reallocate every frame
    if (this.need) { this.need = false; this.n = 0; }
    const st = this.sizeStep || 1; this.vw = tw; this.vh = th; tw = Math.ceil(tw / st) * st; th = Math.ceil(th / st) * st; this.targets(tw, th);
    const c = this.cam, m = this.half * this.ay * (th / this.vh) / this.R; c.fov = 2 * Math.atan(m / this.dist) / deg; c.aspect = tw / th; c.near = Math.max(.05, this.dist - (this.depth || 3)); c.far = this.dist + (this.depth || 3) + 2;
    c.position.set(this.look.x, this.look.y - this.dist * Math.cos(this.lift), this.look.z + this.dist * Math.sin(this.lift)); c.lookAt(this.look); c.updateProjectionMatrix();
    const first = this.n === 0; if (!first) { const i = this.n, jx = (i * .7548776662 + .5) % 1 - .5, jy = (i * .5698402909 + .5) % 1 - .5; c.setViewOffset(tw, th, jx, jy, tw, th); } else c.clearViewOffset();
    this.pre?.(r, this.n); r.setRenderTarget(this.ms); r.setClearColor(0, 0); r.clear(true, true, false); r.render(this.scene, c); this.tex = this.ms.texture; this.n++;
    if (!this.live && this.maxAcc > 1) {
      if (!this.acc) { const o = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; this.acc = new THREE.WebGLRenderTarget(tw, th, o); this.out = new THREE.WebGLRenderTarget(tw, th, { depthBuffer: false }); }
      if (first) { r.setRenderTarget(this.acc); r.clear(true, false, false); }
      e.blit(this.ms.texture, this.acc, e.mAcc, null, 1); if (this.n > 1) { r.setRenderTarget(this.out); r.clear(true, false, false); e.blit(this.acc.texture, this.out, e.mAcc, null, 1 / this.n); this.tex = this.out.texture; }
    }
    return true;
  }
}

// a critically damped follower; `v` lets a hand throw it
export class Spring { constructor(x = 0, k = 120, d = 1) { this.x = this.t = x; this.v = 0; this.k = k; this.z = d; } step(dt) { const w = Math.sqrt(this.k); let n = Math.max(1, Math.ceil(dt / .008)); const h = dt / n; while (n--) { const a = this.k * (this.t - this.x) - 2 * this.z * w * this.v; this.v += a * h; this.x += this.v * h; } if (Math.abs(this.v) < 1e-4 && Math.abs(this.t - this.x) < 1e-5) { this.x = this.t; this.v = 0; return false; } return true; } }
