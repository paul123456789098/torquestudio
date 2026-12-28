// One canvas over the page. Every object is rendered into its own multisampled square, then placed on whole device pixels.
// Nothing is drawn while nothing changes; when an object rests, it keeps refining itself.
import * as THREE from 'three';
const QV = 'out vec2 v; uniform vec4 uR; uniform vec4 uU; void main(){ v=mix(uU.xy,uU.zw,uv); gl_Position=vec4(mix(uR.xy,uR.zw,uv)*2.-1.,0.,1.); }';
export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const ease = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const outC = (x, a = 0, b = 1) => 1 - Math.pow(1 - clamp((x - a) / (b - a)), 3);
export const deg = Math.PI / 180;

export class Engine {
  constructor(canvas) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true, depth: false, stencil: false, powerPreference: 'high-performance', premultipliedAlpha: true });
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.autoClear = false; r.setClearColor(0, 0); r.info.autoReset = false;
    this.sprites = []; this.dirty = true; this.shared = null; this.envs = {}; this.draws = 0;
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(1, 1)); this.quad.frustumCulled = false; this.qs = new THREE.Scene(); this.qs.add(this.quad); this.qc = new THREE.Camera();
    const m = (f, u, x = {}) => new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: QV, fragmentShader: 'precision highp float; in vec2 v; out vec4 o;' + f, uniforms: { uR: { value: new THREE.Vector4(0, 0, 1, 1) }, uU: { value: new THREE.Vector4(0, 0, 1, 1) }, ...u }, depthTest: false, depthWrite: false, ...x });
    this.mPlace = m('uniform sampler2D t; uniform float a; void main(){ o=texture(t,v)*a; }', { t: { value: null }, a: { value: 1 } }, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor });
    // the soft shade of an object on the page: its outline, taken small, blurred and laid back with a shift
    this.mDown = m('uniform sampler2D t; uniform float a; uniform vec2 uB; void main(){ o=vec4((texture(t,v+uB).a+texture(t,v-uB).a+texture(t,v+uB*vec2(1.,-1.)).a+texture(t,v+uB*vec2(-1.,1.)).a)*.25*step(0.,v.x)*step(v.x,1.)*step(0.,v.y)*step(v.y,1.),0.,0.,1.); }', { t: { value: null }, a: { value: 1 }, uB: { value: new THREE.Vector2() } });
    this.mBlur = m('uniform sampler2D t; uniform float a; uniform vec2 uB; void main(){ float s=0.,w=0.; for(int i=-9;i<=9;i++){ float x=float(i)/9., g=exp(-x*x*2.6); s+=texture(t,v+uB*x).r*g; w+=g; } o=vec4(s/w,0.,0.,1.); }', { t: { value: null }, a: { value: 1 }, uB: { value: new THREE.Vector2() } });
    this.mTint = m('uniform sampler2D t; uniform float a; void main(){ float s=texture(t,v).r*a; o=vec4(vec3(.012,.05,.19)*s,s); }', { t: { value: null }, a: { value: 1 } }, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor });
    this.mAcc = m('uniform sampler2D t; uniform float a; void main(){ o=vec4(texture(t,v).rgba)*a; }', { t: { value: null }, a: { value: 1 } }, { transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor });
    // running parts under a still eye: one sample a frame, moved within the pixel, gathered over time and kept inside what the neighbours allow
    this.mTaa = m('uniform sampler2D t; uniform sampler2D h; uniform float a; void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec4 c=texelFetch(t,p,0), m1=c, m2=c*c; ivec2 z=textureSize(t,0)-1; for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ if(x==0&&y==0)continue; vec4 q=texelFetch(t,clamp(p+ivec2(x,y),ivec2(0),z),0); m1+=q; m2+=q*q; } m1/=9.; m2=sqrt(max(m2/9.-m1*m1,0.)); vec4 H=texelFetch(h,p,0); vec4 lo=m1-1.3*m2-.004, hi=m1+1.3*m2+.004; o=mix(clamp(H,lo,hi),c,a); }', { t: { value: null }, h: { value: null }, a: { value: 1 } });
    this.resize();
  }
  resize(w = innerWidth, h = innerHeight, top = 2) { this.w = w; this.h = h; this.oy = this.oy || 0; this.dpr = Math.min(top, devicePixelRatio || 1); this.r.setPixelRatio(this.dpr); this.r.setSize(this.w, this.h, false); this.r.domElement.style.height = this.h + 'px'; for (const s of this.sprites) s.need = true; this.dirty = true; }
  blit(tex, target, mat, rect, a = 1, uv) { this.quad.material = mat; mat.uniforms.t.value = tex; mat.uniforms.a.value = a; mat.uniforms.uR.value.set(...(rect || [0, 0, 1, 1])); mat.uniforms.uU.value.set(...(uv || [0, 0, 1, 1])); this.r.setRenderTarget(target); this.r.render(this.qs, this.qc); }
  shades(s, k) {
    const S = s.sh || (s.sh = s.shade.map(() => ({ rt: null }))); s.shade.forEach((q, i) => {
      const o = S[i], B = q[2] * k, d = B < 22 ? 3 : 6, p = Math.ceil(B / d + 2) * d, w = Math.ceil((s.pw + 2 * p) / d), h = Math.ceil((s.ph + 2 * p) / d); o.q = q; o.p = p; if (o.rt && o.t === s.tex && o.n === s.stamp && o.w === w && o.h === h) return; o.t = s.tex; o.n = s.stamp;
      if (!o.rt || o.w !== w || o.h !== h) { o.rt?.dispose(); o.r2?.dispose(); const f = { type: THREE.HalfFloatType, format: THREE.RedFormat, internalFormat: 'R16F', depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; o.rt = new THREE.WebGLRenderTarget(w, h, f); o.r2 = new THREE.WebGLRenderTarget(w, h, f); o.w = w; o.h = h; }
      const u = p / s.pw, v = p / s.ph; this.mDown.uniforms.uB.value.set(d * .25 / s.pw, d * .25 / s.ph); this.blit(s.tex, o.rt, this.mDown, null, 1, [-u, -v, 1 + u, 1 + v]); this.mBlur.uniforms.uB.value.set(B / (w * d), 0); this.blit(o.rt.texture, o.r2, this.mBlur); this.mBlur.uniforms.uB.value.set(0, B / (h * d)); this.blit(o.r2.texture, o.rt, this.mBlur);
    }); return S;
  }
  add(s) { this.sprites.push(s); s.e = this; return s; }
  light(s) { const u = this.shared, L = s.light || {}; u.uEnv.value = this.envs[L.env || 'main']; u.uEyeK.value = L.eye || 1; u.uExpo.value = L.expo || (L.env === 'front' ? 1.22 : L.env ? 1 : 1.12); const p = L.spot; if (p) u.uSpot.value.copy(p); else u.uSpot.value.w = 0; const g = L.gems; for (let i = 0; i < 8; i++) if (g) u.uGem.value[i].copy(g[i]); else u.uGem.value[i].set(9, 9, 0, 0); }
  // returns true while something still moves or refines
  frame() {
    if (this.lost) return false; let busy = false, redraw = this.dirty; const vis = [], k = this.dpr; let cost = 0;
    for (const s of this.sprites) {
      const hw = s.half * s.ax, hh = s.half * s.ay, sy = Math.round((s.y + this.oy) * 64) / 64; const on = s.visible && s.x + hw > 0 && s.x - hw < this.w && sy + hh > 0 && sy - hh < this.h && !(s.clip !== undefined && s.y - hh > s.clip);
      if (on !== s.on) { s.on = on; redraw = true; if (on) s.need = true; }
      if (!on) { if ((s.ms || s.one) && !s.keep && (s.y > this.h * 2.6 || s.y < -this.h * 1.6 || !s.visible)) s.free(); continue; }
      vis.push(s); s.measure(k); const sc = 1 / (s.res || 1); s.pw = s.mw * sc; s.ph = s.mh * sc; const px = Math.round(s.x * k - s.pw / 2), py = Math.round(sy * k - s.ph / 2), cl = s.clip === undefined ? 1e9 : Math.round((s.clip + this.oy) * k); if (px !== s.dx || py !== s.dy || cl !== s.dc) { s.dx = px; s.dy = py; s.dc = cl; redraw = true; }
      // refinement is spread out: one resting object per frame, moving ones always
      if (s.need || s.live) { if (s.draw()) { redraw = true; s.stamp = (s.stamp || 0) + 1; } } else if (s.n < s.maxAcc && !cost) { cost = 1; if (s.draw()) redraw = true; }
      if (s.need || (s.n < s.maxAcc && !s.live)) busy = true;
    }
    if (redraw) { const r = this.r; r.setRenderTarget(null); r.setClearColor(0, 0); r.clear(true, false, false); const W = this.w * k, H = this.h * k; vis.sort((a, b) => a.z - b.z); for (const s of vis) if (s.tex) { if (s.under) { const q = s.under, cx = s.dx + s.pw / 2, cy = s.dy + s.ph / 2, w2 = q.pw / 2, h2 = q.ph / 2; let top = cy - h2 + q.oy * k, bot = cy + h2 + q.oy * k, u0 = 0; if (bot > s.dc) { u0 = (bot - s.dc) / (bot - top); bot = s.dc; } if (u0 < 1) this.blit(q.rt.texture, null, this.mPlace, [(cx - w2) / W, 1 - bot / H, (cx + w2) / W, 1 - top / H], 1, [0, u0, 1, 1]); } let b = s.dy + s.ph, u0 = 0; if (b > s.dc) { u0 = (b - s.dc) / s.ph; b = s.dc; if (u0 >= 1) continue; } if (s.shade) for (const q of this.shades(s, k)) { const x0 = s.dx - q.p + q.q[0] * k, y0 = s.dy - q.p + q.q[1] * k; this.blit(q.rt.texture, null, this.mTint, [x0 / W, 1 - (y0 + s.ph + 2 * q.p) / H, (x0 + s.pw + 2 * q.p) / W, 1 - y0 / H], q.q[3]); } this.blit(s.tex, null, this.mPlace, [s.dx / W, 1 - b / H, (s.dx + s.pw) / W, 1 - s.dy / H], s.alpha, [0, u0, 1, 1]); } this.dirty = false; }
    this.r.info.reset(); return busy || redraw;
  }
}

// An object with its own light, camera and shadow, placed at (x, y) css px with `R` css px per world unit.
export class Sprite {
  constructor(o) {
    Object.assign(this, { x: 0, y: 0, z: 0, R: 200, margin: 1.35, ax: 1, ay: 1, dist: 7.2, lift: .07, alpha: 1, visible: true, need: true, n: 0, maxAcc: 24, live: false, samples: 4, depth: 3 }, o);
    this.scene = this.scene || new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 1, .05, 80); this.cam.up.set(0, 0, 1); this.dx = this.dy = this.dc = null; this.look = this.look || new THREE.Vector3();
  }
  get half() { return this.R * this.margin; }
  touch() { this.need = true; }
  // whole even pixels, in steps, so that a growing object does not reallocate every frame and never shifts
  measure(k) { k *= this.res || 1; const st = this.sizeStep || 2; this.vh = 2 * this.half * this.ay * k; this.mw = Math.ceil(2 * this.half * this.ax * k / st) * st; this.mh = Math.ceil(this.vh / st) * st; }
  // the layer underneath: same eye, wider and coarser picture
  drawUnder(r, k) { const u = this.under, c = this.cam; u.pw = 2 * this.R * u.mx * k; u.ph = 2 * this.R * u.my * k; u.oy = 0; const w = Math.max(8, Math.ceil(u.pw * u.res / 16) * 16), h = Math.max(8, Math.ceil(u.ph * u.res / 16) * 16); if (!u.rt || u.rt.width !== w || u.rt.height !== h) { u.rt?.dispose(); u.rt = new THREE.WebGLRenderTarget(w, h, { depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); } u.size?.(w, h); const f = c.fov, a = c.aspect; c.clearViewOffset(); c.fov = 2 * Math.atan(u.my / this.dist) / deg; c.aspect = u.mx / u.my; c.updateProjectionMatrix(); r.setRenderTarget(u.rt); r.setClearColor(0, 0); r.clear(true, false, false); r.render(u.scene, c); c.fov = f; c.aspect = a; c.updateProjectionMatrix(); }
  drawLive(r, tw, th) {
    const e = this.e, c = this.cam; if (!this.one || this.one.width !== tw || this.one.height !== th) { this.one?.dispose(); this.H?.forEach(q => q.dispose()); const o = { depthBuffer: false, type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; this.one = new THREE.WebGLRenderTarget(tw, th, { depthBuffer: true, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); this.H = [new THREE.WebGLRenderTarget(tw, th, o), new THREE.WebGLRenderTarget(tw, th, o)]; this.tn = 0; }
    const i = (this.tk = ((this.tk || 0) + 1) % 16) + 1; let jx = 0, jy = 0, f = .5, k = i; while (k) { jx += f * (k & 1); k >>= 1; f /= 2; } f = 1 / 3; k = i; while (k) { jy += f * (k % 3); k = Math.floor(k / 3); f /= 3; } c.setViewOffset(tw, th, jx - .5, jy - .5, tw, th);
    r.setRenderTarget(this.one); r.setClearColor(0, 0); r.clear(true, true, false); r.render(this.scene, c); c.clearViewOffset(); const [a, b] = this.H; this.H = [b, a]; e.mTaa.uniforms.h.value = a.texture; this.tn = Math.min(40, this.tn + 1); e.blit(this.one.texture, b, e.mTaa, null, this.tn < 2 ? 1 : Math.max(this.moving ? .30 : .09, 1 / this.tn)); this.tex = b.texture;
  }
  free() { this.sh?.forEach(o => { o.rt?.dispose(); o.r2?.dispose(); }); this.sh = null; this.one?.dispose(); this.H?.forEach(q => q.dispose()); this.one = this.H = null; this.under?.rt?.dispose(); if (this.under) { this.under.rt = null; this.under.key = null; } this.ms?.dispose(); this.acc?.dispose(); this.out?.dispose(); this.ms = this.acc = this.out = this.tex = null; this.tw = this.th = 0; this.n = 0; this.need = true; }
  targets(tw, th) {
    if (this.ms && this.ms.width === tw && this.ms.height === th) { this.tw = tw; this.th = th; return; } this.ms?.dispose(); this.acc?.dispose(); this.out?.dispose(); this.tw = tw; this.th = th;
    this.ms = new THREE.WebGLRenderTarget(tw, th, { samples: this.samples, depthBuffer: true, resolveDepthBuffer: false, storeMultisampledDepthBuffer: false, generateMipmaps: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); this.acc = null; this.out = null; this.n = 0;
  }
  draw() {
    const e = this.e, r = e.r, k = e.dpr; if (!this.mw) this.measure(k); const tw = this.mw, th = this.mh;
    if (this.need) { this.need = false; this.n = 0; } else if (this.live) { this.n = 0; }
    else if (this.n >= this.maxAcc) return false;
    if (this.tw !== tw || this.th !== th) this.n = 0; this.tw = tw; this.th = th; const c = this.cam, m = th / 2 / k / (this.res || 1) / this.R; c.fov = 2 * Math.atan(m / this.dist) / deg; c.aspect = tw / th; c.near = Math.max(.05, this.dist - this.depth); c.far = this.dist + this.depth + 2;
    c.position.set(this.look.x, this.look.y - this.dist * Math.cos(this.lift), this.look.z + this.dist * Math.sin(this.lift)); c.lookAt(this.look); c.updateProjectionMatrix();
    const first = this.n === 0; if (this.under && first && this.under.key !== this.pose) { c.clearViewOffset(); c.updateMatrixWorld(); } if (!first) { const i = this.n, jx = (i * .7548776662 + .5) % 1 - .5, jy = (i * .5698402909 + .5) % 1 - .5; c.setViewOffset(tw, th, jx, jy, tw, th); } else c.clearViewOffset();
    this.pre?.(r, this.n); if (this.under && first && this.under.key !== this.pose) { this.under.key = this.pose; this.under.update(r); this.drawUnder(r, k); } e.light(this); this.n++; e.draws++; const moved = this.pose !== this.pose0; this.pose0 = this.pose; if (this.live && (this.taa === 'always' || !moved)) { this.moving = moved; this.drawLive(r, tw, th); return true; } this.tn = 0; this.n--; e.draws--; this.targets(tw, th); r.setRenderTarget(this.ms); r.setClearColor(0, 0); r.clear(true, true, false); r.render(this.scene, c); this.tex = this.ms.texture; this.n++; e.draws++;
    if (!this.live && this.maxAcc > 1) {
      if (!this.acc) { const o = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }; this.acc = new THREE.WebGLRenderTarget(tw, th, o); this.out = new THREE.WebGLRenderTarget(tw, th, { depthBuffer: false }); }
      if (first) { r.setRenderTarget(this.acc); r.clear(true, false, false); }
      e.blit(this.ms.texture, this.acc, e.mAcc, null, 1); if (this.n > 1) { r.setRenderTarget(this.out); r.clear(true, false, false); e.blit(this.acc.texture, this.out, e.mAcc, null, 1 / this.n); this.tex = this.out.texture; }
    }
    return true;
  }
}

// a critically damped follower; `v` lets a hand throw it
export class Spring { constructor(x = 0, k = 120, d = 1) { this.x = this.t = x; this.v = 0; this.k = k; this.z = d; } step(dt) { if (this.x === this.t && !this.v) return false; const w = Math.sqrt(this.k); let n = Math.max(1, Math.ceil(dt / .006)); const h = dt / n; while (n--) { const a = this.k * (this.t - this.x) - 2 * this.z * w * this.v; this.v += a * h; this.x += this.v * h; } if (Math.abs(this.v) < 1e-3 && Math.abs(this.t - this.x) < 1e-4) { this.x = this.t; this.v = 0; return false; } return true; } }
