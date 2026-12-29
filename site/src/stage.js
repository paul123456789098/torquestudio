// the page has one canvas. every 3D place on it is a view: a rectangle of the page with its own scene
import { GL, THREE, fsq, clamp } from './gl.js'; import { slim } from './hero.js';
export const XVS = /* glsl */`attribute vec2 aN; uniform vec3 uLo; uniform float uSc; uniform float uZc; uniform float uOrt; varying float vZ; varying vec3 vN2; varying vec3 vP;
vec3 od(vec2 e){ vec3 v = vec3(e, 1.-abs(e.x)-abs(e.y)); if(v.z<0.) v.xy = (1.-abs(v.yx))*vec2(v.x>=0.?1.:-1., v.y>=0.?1.:-1.); return normalize(v); }
void main(){ vec4 m = modelViewMatrix*vec4(uLo+position*uSc, 1.); vec4 c = modelViewMatrix*vec4(0.,0.,0.,1.); vP = m.xyz; vZ = mix(length(m.xyz), -m.z, uOrt)-uZc; vN2 = normalize(mat3(modelViewMatrix)*od(aN)); gl_Position = projectionMatrix*m; }`;
export const XFS = /* glsl */`precision highp float; uniform vec4 uK; uniform float uShell; varying float vZ; varying vec3 vN2; varying vec3 vP;
void main(){ float s = gl_FrontFacing ? -1. : 1.; vec4 c = uK*(s*vZ); float e = uShell/max(abs(dot(normalize(vN2), normalize(vP))), .10); gl_FragColor = c+uK*e; }`;
/* what each kind of matter takes out of red, green and blue on its way through */
export const XRAY = /* glsl */`
const vec3 kO = vec3(.020,.215,.74), kG = vec3(.47,.105,.40), kB = vec3(1.05,.52,.105); const vec3 XBG = vec3(.957,.965,.969);
vec3 xcol(vec3 t){ t = max(t, vec3(0.)); return exp(-(t.x*kO+t.y*kG+t.z*kB)); }
vec3 xsee(sampler2D m, vec2 uv, vec2 px){ vec3 c = texture2D(m, uv).rgb; vec3 b = (texture2D(m, uv+px*vec2(2.2,0.)).rgb+texture2D(m, uv-px*vec2(2.2,0.)).rgb+texture2D(m, uv+px*vec2(0.,2.2)).rgb+texture2D(m, uv-px*vec2(0.,2.2)).rgb)*.25; return max(c+(c-b)*.85, c*.55); }`;
export const BG = [.957, .965, .969];

const LEVELS = [[1, 1], [.82, 1], [.82, 0], [.66, 0], [.5, 0]];
export class Stage {
  constructor(canvas, man, bin) {
    this.gl = new GL(canvas, man, bin); this.r = this.gl.r; this.cv = canvas; this.views = []; this.still = 0; this.need = 3; this.q = 1; this.lv = 0; this.ema = 8; this.best = 16.7; this.run = 0; this.calm = 0; this.slow = 0; this.S = { W: 1, H: 1, D: 1, y: 0, mx: -1, my: -1, over: false, t: 0, dt: .016, M: 0, T: false, P: false }; this._fix = 0;
    this.r.info.autoReset = true;
  }
  resize() {
    // on a touch screen the bars of the browser come and go: the page is laid out for the tall window, and the canvas has a margin above and below, because the finger is always a frame ahead
    const S = this.S, W = document.documentElement.clientWidth, T = matchMedia('(pointer:coarse)').matches, V = this.vh ??= ['100lvh', '100svh'].map(h => { const e = document.createElement('i'); e.style.cssText = `position:fixed;left:-9px;top:0;width:1px;height:${h};visibility:hidden;pointer-events:none`; document.body.append(e); return e });
    const H = T ? V[0].offsetHeight || innerHeight : innerHeight, Hs = T ? Math.min(H, V[1].offsetHeight || H) : H, P = slim(W, H), M = T ? 90 : 0, D = Math.min(devicePixelRatio || 1, P ? 3 : 2, Math.sqrt((P ? 2.9e6 : 6.4e6) / (W * (H + 2 * M)))); if (W === S.W && H === S.H && D === S.D) return false;
    S.W = W; S.H = H; S.D = D; S.T = T; S.P = P; S.M = M; S.Hs = Hs; const w = Math.round(W * D), h = Math.round((H + 2 * M) * D); this.w = w; this.h = h; this.r.setPixelRatio(1); this.r.setSize(w, h, false); this.cv.style.width = W + 'px'; this.cv.style.height = H + 2 * M + 'px';
    if (T && !this.box) { const b = this.box = document.createElement('div'), p = this.pole = document.createElement('div'); b.id = 'cvb'; p.style.cssText = 'position:absolute;left:0;right:0'; this.cv.style.position = 'sticky'; this.cv.before(b); b.append(p); p.append(this.cv) }
    for (const k of ['rt4', 'rt0', 'xr', 'acc']) this[k]?.dispose(); this.ft?.forEach(t => t.dispose()); this.ft = []; this.two?.dispose(); this.two = null;
    this.rt4 = new THREE.WebGLRenderTarget(w, h, { samples: 4, type: THREE.UnsignedByteType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
    this.rt0 = new THREE.WebGLRenderTarget(w, h, { samples: 0, type: THREE.UnsignedByteType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false }); this.rt = this.rt4;
    this.xr = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
    this.acc = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }); this.need = 3; this.still = 0; return true;
  }
  /* where a film is worked out before it goes on the page. one for the page, one for what lies over it */
  film(p) { return this.ft[p.hi ? 1 : 0] ??= new THREE.WebGLRenderTarget(this.w, this.h, { type: THREE.UnsignedByteType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false }) }
  pair() { return this.two ??= new THREE.WebGLRenderTarget(this.w, this.h, { count: 2, type: THREE.UnsignedByteType, depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }) }
  /* visible part of a page rectangle, in pixels of the canvas (y up) */
  clip(R, cut = 1e9) { const { W, D } = this.S, y = this.S.y - this.S.M, H = this.S.H + 2 * this.S.M; const x0 = Math.max(0, R.x), x1 = Math.min(W, R.x + R.w), y0 = Math.max(0, R.y - y), y1 = Math.min(H, R.y - y + R.h, cut - y); if (x1 - x0 < 1 || y1 - y0 < 1) return null; const X0 = Math.round(x0 * D), X1 = Math.round(x1 * D), Y0 = Math.round(y0 * D), Y1 = Math.round(y1 * D); return { x: X0, y: this.h - Y1, w: X1 - X0, h: Y1 - Y0, ox: X0 / D - R.x, oy: Y0 / D - (R.y - y) } }
  /* camera sees the whole rectangle, draws only the visible part of it. jx, jy: part of a pixel, for smoothing at rest */
  look(cam, R, c, dx = 0, dy = 0) { const q = this.q, k = this.S.D * q; cam.setViewOffset(Math.round(R.w * k), Math.round(R.h * k), (c.ox + dx) * k + this.jx, (c.oy + dy) * k + this.jy, Math.round(c.w * q), Math.round(c.h * q)) }
  into(rt, c, clear) { const r = this.r, q = this.q, x = Math.round(c.x * q), y = Math.round(c.y * q), w = Math.round(c.w * q), h = Math.round(c.h * q); rt.viewport.set(x, y, w, h); rt.scissor.set(x, y, w, h); rt.scissorTest = true; r.setRenderTarget(rt); if (clear) { r.setClearColor(0, clear === 1 ? 0 : 1); r.clear(true, true, false) } }
  sub(rt, c, x0, x1) { const q = this.q, a = Math.max(c.x * q, x0 * q), b = Math.min((c.x + c.w) * q, x1 * q); rt.scissor.set(Math.floor(a), Math.round(c.y * q), Math.max(Math.ceil(b) - Math.floor(a), 0), Math.round(c.h * q)); this.r.setRenderTarget(rt); return b > a }
  suby(rt, c, y0, y1) { const q = this.q, D = this.S.D, t = c.y + c.h, a = Math.max(c.y, t - y1 * D) * q, b = Math.min(t, t - y0 * D) * q; rt.scissor.set(Math.round(c.x * q), Math.floor(a), Math.round(c.w * q), Math.max(Math.ceil(b) - Math.floor(a), 0)); this.r.setRenderTarget(rt); return b > a }
  /* the canvas travels with the page, so that a flick moves both at once. where the page stands still the browser itself holds the canvas, by the same rule */
  set fix(v) { this._fix = v; if (this.pole) { const S = this.S; this.pole.style.top = -S.M + 'px'; this.pole.style.height = v + S.H + 2 * S.M + 'px'; this.cv.style.top = -S.M + 'px'; this.sd = -1; this.seat() } }
  seat() { const S = this.S; if (!this.pole) return; const d = Math.max(0, S.y - this._fix); if (d !== this.sd) { this.sd = d; this.cv.style.transform = d ? `translate3d(0,${d.toFixed(2)}px,0)` : 'none' } }
  /* quality steps: fewer pixels first, then fewer samples. only while things move */
  pace(ms) {
    if (ms > 60) return; this.run++; if (this.run < 6) return; this.best = Math.min(this.best, Math.max(ms, 6.5)); this.ema += (ms - this.ema) * .08; const goal = Math.max(8.4, Math.min(this.best, 16.8)); if (this.ema > goal * 1.32 && this.lv < LEVELS.length - 1 && ++this.slow > 10) { this.lv++; this.slow = 0; this.ema = goal; this.calm = 0; this.hold = (this.hold || 0) + 1 } else if (this.ema < goal * 1.1) { this.slow = 0; if (++this.calm > 260 * (1 + (this.hold || 0)) && this.lv > 0) { this.lv--; this.calm = 0 } }
  }
  /* close-ups share the buffers with the page below, so the page is finished first */
  pass(jx, jy, blend, w) {
    this.gl.settle(); this.jx = jx; this.jy = jy; const r = this.r, T = blend ? this.acc : null; r.setRenderTarget(T); if (!T || w === 1) { if (T) { T.scissorTest = false; T.viewport.set(0, 0, this.w, this.h); r.setRenderTarget(T) } else { r.setScissorTest(false); r.setViewport(0, 0, this.w, this.h) } r.setClearColor(0, 0); r.clear(true, false, false) }
    if (this.pr && !T) this.first(this.pr);
    for (const g of [this.on.filter(v => !v.over), this.on.filter(v => v.over)]) {
      for (const v of g) v.real?.(this, v.c); for (const v of g) v.xray?.(this, v.c); r.setRenderTarget(T);
      for (const v of g) { const c = v.c; if (T) { T.viewport.set(c.x, c.y, c.w, c.h); T.scissor.set(c.x, c.y, c.w, c.h); T.scissorTest = true; r.setRenderTarget(T) } else { r.setViewport(c.x, c.y, c.w, c.h); r.setScissor(c.x, c.y, c.w, c.h); r.setScissorTest(true) } v.comp(this, c, blend ? w : 0) }
    }
    if (!T) r.setScissorTest(false);
  }
  /* plain darkness, as much of it as asked */
  sheet() { return comp('precision highp float; uniform float uA; void main(){ gl_FragColor = vec4(0.,0.,0.,uA); }', { uA: { value: 1 } }) }
  /* the driver builds its last piece of a shader at the first real draw. so every place is drawn once, a few pixels in size, under the picture that covers it */
  prime(v) { this.pr = v; this.need = Math.max(this.need, 1) }
  first(v) {
    this.pr = null; const r = this.r, S = this.S, R = v.R, sl = v.slot; v.R = v.rect(S) || { x: 0, y: S.y, w: S.W, h: S.H }; const c = { x: 0, y: 0, w: 8, h: 8, ox: v.R.w * .5, oy: v.R.h * .5 };
    try { if (v.slot !== undefined) v.slot = 300; if (!v.over && v.slot === undefined) v.update?.(S, true); v.pj?.warm?.(this, c); v.real?.(this, c); v.xray?.(this, c); r.setRenderTarget(null); r.setViewport(0, 0, 8, 8); r.setScissor(0, 0, 8, 8); r.setScissorTest(true); v.comp(this, c, 0) } catch (e) { if (window.MANUAL) console.error('prime', e) }
    if (sl !== undefined) v.slot = sl; v.R = R; r.setRenderTarget(null)
  }
  /* returns true when something was drawn */
  frame(dt, moved) {
    const S = this.S; S.dt = dt; S.t += dt; let dirty = moved || this.need > 0; if (this.need > 0) this.need--; this.on = [];
    for (const v of this.views) { v.R = v.rect(S); const c = v.R && this.clip(v.R, v.cut); const was = v.c; v.c = c; if (v.update?.(S, !!c)) { if (c) dirty = true } if (c) this.on.push(v); else if (was) dirty = true } if (this.solo) this.on = this.on.filter(v => v === this.solo);
    if (dirty) { this.still = 0; const L = LEVELS[this.lv]; this.q = L[0]; this.rt = L[1] ? this.rt4 : this.rt0; this.pass(0, 0, false); this.seat(); return true }
    if (!this.on.length || this.on.some(v => v.live)) return false;
    this.still++; const n = this.still - 5, N = 20; if (n < 1 || n > N) return false; this.q = 1; this.rt = this.rt0; this.run = 0;
    this.pass(halton(n, 2) - .5, halton(n, 3) - .5, true, 1 / n); if (n >= 3) { const r = this.r; r.setRenderTarget(null); r.setViewport(0, 0, this.w, this.h); r.setScissorTest(false); r.setClearColor(0, 0); r.clear(true, false, false); const q = this.blit ??= fsq('varying vec2 vUv; uniform sampler2D t; void main(){ gl_FragColor = texture2D(t, vUv); }', { t: { value: null } }); q.u.t.value = this.acc.texture; r.render(q.scene, q.cam) } return true;
  }
}
export const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b) } return r };
/* composite pass of a view: straight to the page, or a share of the average at rest */
export function comp(frag, uniforms) {
  const q = fsq(frag, uniforms, { blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor, transparent: true }); const m = q.mesh.material;
  q.draw = (r, w) => { if (w) { m.blendSrc = m.blendSrcAlpha = THREE.ConstantAlphaFactor; m.blendDst = m.blendDstAlpha = THREE.OneMinusConstantAlphaFactor; m.blendAlpha = w } else { m.blendSrc = m.blendSrcAlpha = THREE.OneFactor; m.blendDst = m.blendDstAlpha = THREE.OneMinusSrcAlphaFactor } r.render(q.scene, q.cam) }; return q;
}
/* draw the lines of a heading exactly where the page has set them */
export function setLines(gl, el, R, D, prev, ink = '#000') {
  const cs = getComputedStyle(el), fs = parseFloat(cs.fontSize), ls = cs.letterSpacing; const sp = [...el.querySelectorAll('span')], rs = sp.map(s => s.getBoundingClientRect()), oy = scrollY; const x0 = Math.floor(Math.min(...rs.map(r => r.left)) - fs * .08), y0 = Math.floor(rs[0].top + oy - fs * .2), x1 = Math.ceil(Math.max(...rs.map(r => r.right)) + fs * .08), y1 = Math.ceil(rs[rs.length - 1].bottom + oy + fs * .28);
  const t = textTex(gl, x1 - x0, y1 - y0, D, x => { x.font = `${cs.fontWeight} ${fs}px ${cs.fontFamily}`; x.letterSpacing = ls; x.fillStyle = ink; const m = x.measureText('H'), as = m.fontBoundingBoxAscent, ds = m.fontBoundingBoxDescent; sp.forEach((s, i) => x.fillText(s.textContent.trim(), rs[i].left - x0, rs[i].top + oy - y0 + (rs[i].height - as - ds) / 2 + as)) }, prev); return { t, box: [x0 - R.x, y0 - R.y, x1 - x0, y1 - y0] };
}
/* lettering drawn once by the page's own fonts */
export function textTex(gl, W, H, D, draw, prev) {
  const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(W * D)); c.height = Math.max(1, Math.round(H * D)); const x = c.getContext('2d'); x.scale(D, D); draw(x, W, H); prev?.dispose();
  const t = new THREE.CanvasTexture(c); t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 8; t.premultiplyAlpha = true; t.colorSpace = THREE.NoColorSpace; return t;
}
export { THREE, fsq, clamp };
