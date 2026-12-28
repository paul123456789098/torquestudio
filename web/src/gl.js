// targets and passes. The table is drawn once per pixel, only the things on it get four samples, everything meets in one pass to the screen.
import * as T from 'three';
const VS = `out vec2 uv0; void main(){ uv0=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }`;
const quad = new T.BufferGeometry(); quad.setAttribute('position', new T.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
export class GL {
  constructor(canvas) {
    const r = this.r = new T.WebGLRenderer({ canvas, antialias: false, depth: false, stencil: false, alpha: false, powerPreference: 'high-performance', preserveDrawingBuffer: false });
    r.outputColorSpace = T.LinearSRGBColorSpace; r.toneMapping = T.NoToneMapping; r.autoClear = false; r.setPixelRatio(1); r.info.autoReset = false; r.sortObjects = false;
    this.gl = r.getContext(); this.cam0 = new T.Camera(); this.mesh = new T.Mesh(quad, null); this.mesh.frustumCulled = false; this.sc = new T.Scene(); this.sc.add(this.mesh); this.w = this.h = 0; this.gl.getExtension('EXT_color_buffer_float'); this.gl.getExtension('EXT_color_buffer_half_float');
    const M = (fs, u, o = {}) => new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: VS, fragmentShader: 'precision highp float; in vec2 uv0; out vec4 o; ' + fs, uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false, ...o });
    const HS = 'float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}';
    this.mMix = M(HS + `uniform sampler2D a,b,g1,g2; uniform vec2 s,lim; uniform float glow,fade,s2; void main(){ vec2 u=min(uv0*s,lim); vec3 c=texture(a,u).rgb; vec4 k=texture(b,s2>0.?uv0*s2:u); c=c*(1.-k.a)+k.rgb; vec3 g=texture(g1,uv0).rgb*.6+texture(g2,uv0).rgb*.7; c=1.-(1.-c)*(1.-g*glow); o=vec4(c*fade+(h12(gl_FragCoord.xy)-.5)/255.,1.); }`, { a: null, b: null, g1: null, g2: null, s: new T.Vector2(1, 1), lim: new T.Vector2(1, 1), glow: .5, fade: 1, s2: 0 });
    this.mAcc = M(`uniform sampler2D a,b; void main(){ vec3 c=texture(a,uv0).rgb; vec4 k=texture(b,uv0); o=vec4(c*(1.-k.a)+k.rgb,1.); }`, { a: null, b: null }, { transparent: true, blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: T.ConstantAlphaFactor, blendDst: T.OneMinusConstantAlphaFactor, blendAlpha: 1 });
    this.mBright = M(`uniform sampler2D a,b; uniform vec2 px,s; vec3 f(vec2 u){vec3 c=texture(a,u).rgb;vec4 k=texture(b,u);c=c*(1.-k.a)+k.rgb;float l=max(c.r,max(c.g,c.b));return c*smoothstep(.80,1.,l);} void main(){ vec2 u=uv0*s; o=vec4((f(u+px*vec2(-1,-1))+f(u+px*vec2(1,-1))+f(u+px*vec2(-1,1))+f(u+px))*.25,1.); }`, { a: null, b: null, px: new T.Vector2(), s: new T.Vector2(1, 1) });
    this.mBlur = M(`uniform sampler2D a; uniform vec2 d; void main(){ vec3 c=texture(a,uv0).rgb*.2270270; c+=(texture(a,uv0+d*1.3846154).rgb+texture(a,uv0-d*1.3846154).rgb)*.3162162; c+=(texture(a,uv0+d*3.2307692).rgb+texture(a,uv0-d*3.2307692).rgb)*.0702703; o=vec4(c,1.); }`, { a: null, d: new T.Vector2() });
    // round lens blur over a whole layer
    this.mDof = M(HS + `uniform sampler2D a; uniform vec2 r; uniform vec2 s; void main(){ vec4 c=vec4(0.); float w=0.; float j=h12(gl_FragCoord.xy)*6.2831853; for(int i=0;i<64;i++){float f=sqrt((float(i)+.5)/64.),t=float(i)*2.3999632+j*.0; vec2 u=(uv0+vec2(cos(t),sin(t))*f*r)*s; vec4 k=texture(a,clamp(u,vec2(0.),s)); float l=1.+3.5*pow(max(k.r,max(k.g,k.b)),5.); c+=k*l; w+=l;} o=c/w; }`, { a: null, r: new T.Vector2(), s: new T.Vector2(1, 1) });
    // the taps of the lens stand a little apart, this closes the gaps between them
    this.mSoft = M(`uniform sampler2D a; uniform vec2 r; void main(){ vec4 c=texture(a,uv0); for(int i=0;i<12;i++){float f=sqrt((float(i)+1.)/12.),t=float(i)*2.3999632; c+=texture(a,uv0+vec2(cos(t),sin(t))*f*r);} o=c/13.; }`, { a: null, r: new T.Vector2() });
    this.mCopy = M(`uniform sampler2D a; uniform float k; void main(){ o=texture(a,uv0)*k; }`, { a: null, k: 1 }, { transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor });
    this.cov = { tCov: { value: null }, uCov: { value: new T.Vector3() } }; this.msaa = Math.min(4, this.gl.getParameter(this.gl.MAX_SAMPLES));
  }
  rt(w, h, o = {}) { const t = new T.WebGLRenderTarget(w, h, { depthBuffer: false, type: T.UnsignedByteType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, ...o }); t.texture.colorSpace = T.NoColorSpace; return t; }
  // four-sample target that can be resolved in part
  ms(w, h) {
    const gl = this.gl, st = this.r.state, fb = gl.createFramebuffer(), c = gl.createRenderbuffer(), d = gl.createRenderbuffer(); st.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.bindRenderbuffer(gl.RENDERBUFFER, c); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, this.msaa, gl.RGBA8, w, h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, c);
    gl.bindRenderbuffer(gl.RENDERBUFFER, d); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, this.msaa, gl.DEPTH_COMPONENT24, w, h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, d); gl.bindRenderbuffer(gl.RENDERBUFFER, null); st.bindFramebuffer(gl.FRAMEBUFFER, null);
    const p = new T.WebGLRenderTarget(w, h, { depthBuffer: true }); this.r.setRenderTargetFramebuffer(p, fb); p.scissorTest = true; const out = this.rt(w, h); this.r.initRenderTarget(out);
    return { p, fb, out, w, h, free: () => { gl.deleteFramebuffer(fb); gl.deleteRenderbuffer(c); gl.deleteRenderbuffer(d); out.dispose(); p.dispose(); } };
  }
  resolve(m, x, y, w, h) {
    const gl = this.gl, st = this.r.state, dst = this.r.properties.get(m.out).__webglFramebuffer; st.setScissorTest(false); st.bindFramebuffer(gl.READ_FRAMEBUFFER, m.fb); st.bindFramebuffer(gl.DRAW_FRAMEBUFFER, dst);
    gl.blitFramebuffer(x, y, x + w, y + h, x, y, x + w, y + h, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.COLOR_ATTACHMENT0, gl.DEPTH_ATTACHMENT]); st.bindFramebuffer(gl.READ_FRAMEBUFFER, null); st.bindFramebuffer(gl.DRAW_FRAMEBUFFER, null);
  }
  size(w, h) {
    if (w === this.w && h === this.h) return; this.w = w; this.h = h; this.r.setSize(w, h, false); for (const k of ['base', 'acc', 'q1', 'q2', 's1', 's2', 'obj']) this[k]?.free ? this[k].free() : this[k]?.dispose();
    this.base = this.rt(w, h); this.obj = this.ms(w, h); this.acc = null; const a = Math.ceil(w / 4), b = Math.ceil(h / 4), c = Math.ceil(w / 16), d = Math.ceil(h / 16); this.q1 = this.rt(a, b); this.q2 = this.rt(a, b); this.s1 = this.rt(c, d); this.s2 = this.rt(c, d);
  }
  pass(m, target, vw, vh) { const r = this.r; this.mesh.material = m; if (target) { target.viewport.set(0, 0, vw ?? target.width, vh ?? target.height); target.scissorTest = false; } r.setRenderTarget(target); if (!target) { r.setViewport(0, 0, this.w, this.h); r.setScissorTest(false); } r.render(this.sc, this.cam0); }
  // draw a scene into base (flat things) and obj (solid things), at a share q of full resolution. Solid things first: the flat ones skip what stands in front of them
  draw(base, m, flat, solid, cam, q, rect) {
    const r = this.r, w = Math.round(base.width * q), h = Math.round(base.height * q), c = this.cov; if (flat) this.before?.();
    const x = rect ? Math.max(0, Math.floor(rect[0] * w)) : 0, y = rect ? Math.max(0, Math.floor(rect[1] * h)) : 0, X = rect ? Math.min(w, Math.ceil(rect[2] * w)) : w, Y = rect ? Math.min(h, Math.ceil(rect[3] * h)) : h, any = solid && X > x && Y > y;
    if (!any || X - x < w || Y - y < h) { r.setRenderTarget(m.out); r.setClearColor(0, 0); m.out.scissorTest = false; r.clear(true, false, false); }
    if (any) { m.p.viewport.set(0, 0, w, h); m.p.scissor.set(x, y, X - x, Y - y); r.setRenderTarget(m.p); r.setClearColor(0, 0); r.clear(true, true, false); r.render(solid, cam); this.resolve(m, x, y, X - x, Y - y); }
    if (flat) { c.tCov.value = m.out.texture; c.uCov.value.set(1 / m.out.width, 1 / m.out.height, any ? 1 : 0); base.viewport.set(0, 0, w, h); base.scissorTest = false; r.setRenderTarget(base); r.render(flat, cam); }
    return [w, h];
  }
  glow(a, b, q) {
    const u = this.mBright.uniforms; u.a.value = a; u.b.value = b; u.s.value.set(q, q); u.px.value.set(q / this.q1.width * .5, q / this.q1.height * .5); this.pass(this.mBright, this.q1); const B = (s, d, x, y) => { this.mBlur.uniforms.a.value = s.texture; this.mBlur.uniforms.d.value.set(x, y); this.pass(this.mBlur, d); };
    B(this.q1, this.q2, 1.3 / this.q1.width, 0); B(this.q2, this.q1, 0, 1.3 / this.q1.height); B(this.q1, this.s1, 1 / this.s1.width, 0); B(this.s1, this.s2, 0, 1 / this.s1.height); B(this.s2, this.s1, 1.6 / this.s1.width, 0); B(this.s1, this.s2, 0, 1.6 / this.s1.height);
  }
  present(a, b, q, glow, fade = 1, target = null) { const u = this.mMix.uniforms; u.a.value = a; u.b.value = b; u.s.value.set(q, q); u.lim.value.set(q - .5 / this.w, q - .5 / this.h); u.g1.value = this.q1.texture; u.g2.value = this.s2.texture; u.glow.value = glow; u.fade.value = fade; this.pass(this.mMix, target); }
  // one layer blurred as a lens would: radius as a share of the height
  dof(src, dst, rad, q = 1) { const u = this.mDof.uniforms; u.a.value = src; u.r.value.set(rad * this.h / this.w, rad); u.s.value.set(q, q); const t = this.extra().soft, g = rad * .17; this.pass(this.mDof, t); const v = this.mSoft.uniforms; v.a.value = t.texture; v.r.value.set(g * this.h / this.w, g); this.pass(this.mSoft, dst); }
  extra() { if (this.x && this.x.w === this.w && this.x.h === this.h) return this.x; if (this.x) for (const k of ['far', 'farB', 'near', 'soft', 'lcd']) this.x[k].dispose(); const h = [Math.ceil(this.w / 2), Math.ceil(this.h / 2)]; return this.x = { w: this.w, h: this.h, far: this.rt(this.w, this.h), farB: this.rt(...h), near: this.rt(...h), soft: this.rt(...h), lcd: this.rt(Math.min(2048, this.w), this.h > this.w ? Math.min(2048, this.h) : Math.min(1120, Math.round(Math.min(2048, this.w) * this.h / this.w)), { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, anisotropy: 8 }) }; }
  accumulate(a, b, n) { if (!this.acc) this.acc = this.rt(this.w, this.h, { type: T.HalfFloatType }); this.mAcc.uniforms.a.value = a; this.mAcc.uniforms.b.value = b; this.mAcc.blendAlpha = 1 / n; this.pass(this.mAcc, this.acc); }
}
