import * as T from 'three';
// The page is a painted wall. z = 0 is the wall and maps 1:1 to CSS pixels; things hang in front of it.
export const MAXP = 14;
export const lin = h => { const c = new T.Color(h); return new T.Vector3(c.r, c.g, c.b); };
export const SUN = new T.Vector3(-0.56, 0.52, 0.645).normalize();

export const U = {
  uV: { value: 0 }, uRes: { value: new T.Vector2(1, 1) }, uDpr: { value: 1 }, uD: { value: 1900 }, uSun: { value: SUN.clone() }, uS: { value: 1 },
  uSunC: { value: new T.Vector3(.47, .435, .375) }, uAmb: { value: new T.Vector3(.555, .568, .592) },
  uPl: { value: null }, uSh: { value: null }, uAo: { value: null },
  uPc: { value: Array.from({ length: MAXP }, () => new T.Vector4(1, 1, 1, 1e9)) }, uPg: { value: Array.from({ length: MAXP }, () => new T.Vector4(1, .5, 0, 0)) },
  uSM: { value: new T.Matrix4() }, uSMap: { value: null }, uSTx: { value: 1 / 2048 }, uOpen: { value: 0 }, uFlr: { value: -1e9 }, uJit: { value: new T.Vector2() },
};
export const COMMON = /* glsl */`
uniform float uV,uDpr,uD,uOpen,uS; uniform vec2 uRes; uniform vec3 uSun,uSunC,uAmb; uniform vec4 uPc[${MAXP}],uPg[${MAXP}]; uniform sampler2D uPl;
// paint: colour blocks down the page (rgb, start y) with a taped edge
int band(float y){ int k=0; for(int i=1;i<${MAXP};i++){ if(y>=uPc[i].w) k=i; } return k; }
// daylight through a tall side window: slanted bands, two uprights, olive leaves outside
// the last wall: a window with slats, uOpen turns them from shut to open
float slats(vec2 p,float soft,int k){
  float s=uS; vec2 q=vec2(p.x,p.y-uPc[k].w)/s; float t=q.y-q.x*.34+452.; t=t>873.?t-888.:t; float w=15.*soft; float win=smoothstep(-w,w,t-14.)*(1.-smoothstep(-w,w,t-846.)); float X=q.x+q.y*.10; float mu=min(abs(X-478.),abs(X-1004.)); win*=smoothstep(9.-w*.4,9.+w*.8,mu); win*=smoothstep(6.-w*.4,6.+w*.8,abs(t-430.));
  float P=37.; float f=fract(t/P); float d=mix(.0,1.10,uOpen); float e=4.2*soft/P; float c=.5; float h=d*.5; float lit=smoothstep(c-h-e,c-h+e,f)*(1.-smoothstep(c+h-e,c+h+e,f)); lit=mix(lit,1.,smoothstep(.86,1.,uOpen))*smoothstep(0.,.06,uOpen);
  return win*lit*mix(1.55,2.35,smoothstep(.80,1.,uOpen)); }
float gob(vec2 p,float soft,int k){
  vec4 g=uPg[k]; if(g.x>1.5) return slats(p,soft,k); float s=uS; vec2 q=vec2(p.x,p.y-uV*g.z)/s; float t=q.y-q.x*.56+g.w; float w=30.*soft;
  float P=840.; float a=mod(t,P); float b1=smoothstep(-w,w,a)*(1.-smoothstep(330.-w,330.+w,a)),b2=smoothstep(376.-w,376.+w,a)*(1.-smoothstep(706.-w,706.+w,a)),b3=smoothstep(P-w,P+w,a);
  float band=max(max(b1,b2),b3); float X=mod(q.x+q.y*.05+250.,430.); band*=1.-(1.-smoothstep(13.-w*.6,13.+w*.9,abs(X-215.)))*.82;
  return mix(1.,band,g.x);
}
vec3 toOut(vec3 c){ // Khronos PBR Neutral, so brand colours stay themselves
  float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); const float s=.76,d=.24;
  if(p>=s){ float n=1.-d*d/(p+d-s); c*=n/p; float g=1.-1./(.15*(p-n)+1.); c=mix(c,vec3(n),g); }
  c=clamp(c,0.,1.); return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); }
`;
const WOUT = /* glsl */`
vec3 wallOut(vec3 c){ c=mix(c,.90+.10*(1.-exp(-(c-.90)/.10)),step(.90,c)); c=clamp(c,0.,1.); c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); return c+(fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))-.5)/255.; }
`;
const FSV = `void main(){ gl_Position=vec4(position.xy,0.,1.); }`;
const wallMain = /* glsl */`
vec3 shadeWall(vec2 p,vec3 alb,float thick){
  vec2 u=p/512.; vec3 n1=texture(uPl,u).rgb,n2=texture(uPl,vec2(u.y,-u.x)*.193+.31).rgb; vec2 g=(n1.xy-.5)*.13+(n2.xy-.5)*.20; float hgt=(n1.z-.5)*.6+(n2.z-.5);
  vec2 L=texture(uSh,gl_FragCoord.xy/uRes).rg; vec3 n=normalize(vec3(g+vec2(0.,thick),1.)); float nl=max(dot(n,uSun),0.)/uSun.z;
  float sun=L.r*1.6*nl; float amb=L.g*(1.+.18*dot(g,vec2(-.4,.9))); float lu=dot(alb,vec3(.3,.6,.1)); alb*=1.+hgt*.022;
  vec3 c=alb*(uSunC*sun+uAmb*amb); c+=.012*sun*pow(max(nl-.62,0.),2.)*(1.-lu); return c; }
`;
const WALL = COMMON + WOUT + `uniform sampler2D uSh; layout(location=0) out highp vec4 o;` + wallMain + /* glsl */`
void main(){ vec2 f=gl_FragCoord.xy/uDpr; vec2 p=vec2(f.x,uRes.y/uDpr-f.y+uV);
  int k=band(p.y); float e=1e9; vec3 a=uPc[k].rgb; float d0=p.y-uPc[k].w; float wob=(texture(uPl,vec2(p.x/900.,.37)).z-.5)*2.4+(texture(uPl,vec2(p.x/170.,.71)).z-.5)*.7;
  float aa=.55; if(k>0){ float t=clamp((d0+wob*.5)/aa+.5,0.,1.); a=mix(uPc[k-1].rgb,a,t); e=d0+wob*.5; }
  if(k<${MAXP - 1}){ float d1=p.y-uPc[k+1].w; if(d1>-4.){ float t=clamp((d1+wob*.5)/aa+.5,0.,1.); a=mix(a,uPc[k+1].rgb,t); if(-d1<abs(e)) e=d1+wob*.5; } }
  float lip=exp(-e*e/1.6)*.22; o=vec4(wallOut(shadeWall(p,a,lip)),1.); }`;
// painted lettering uses the very same wall shading, so light and shadow run across it
const TEXT_V = `out vec2 vP; out vec2 vT; uniform vec4 uBox; uniform float uV; uniform vec2 uRes; uniform float uDpr; void main(){ vT=uv; vP=vec2(uBox.x+uv.x*uBox.z,uBox.y+(1.-uv.y)*uBox.w); vec2 s=uRes/uDpr; gl_Position=vec4(vP.x/s.x*2.-1.,1.-(vP.y-uV)/s.y*2.,0.,1.); }`;
const TEXT_F = COMMON + WOUT + `uniform sampler2D uSh,uMask; uniform vec3 uInk,uInk2; uniform float uAl; in vec2 vP; in vec2 vT; layout(location=0) out highp vec4 o;` + wallMain + /* glsl */`
void main(){ vec2 m=texture(uMask,vT).rg; float a=m.r; if(a<.004) discard; vec3 ink=mix(uInk,uInk2,m.g/max(m.r,.001)); vec3 c=wallOut(shadeWall(vP,ink,0.)); o=vec4(c*a*uAl,a*uAl); }`;

// how much window light and how much room light reaches every point of the wall: pattern x soft shadows
const LIGHT_F = COMMON + /* glsl */`uniform sampler2D tM,uAo; uniform vec2 uT; uniform float uZ; out vec4 o; const int N=26;
void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 p=vec2(uv.x*uRes.x,(1.-uv.y)*uRes.y)/uDpr; p.y+=uV; int k=band(p.y); vec2 lo=texture(uAo,uv).rg; float sh=0.;
  if(lo.r>.0015){ float s=0.,t=0.; const float R=9.; float zA=lo.g/max(lo.r,.002)*uZ, pA=clamp(zA*.019,1.9,R);
    for(int i=0;i<N;i++){ float fi=float(i)+.5; float r=R*sqrt(fi/float(N)); float a=fi*2.399963; vec2 q=texture(tM,uv+vec2(cos(a),sin(a))*r*uT).rg; float pr=q.r<.01?pA:clamp(q.g/q.r*uZ*.019,1.9,R); float w=smoothstep(pr+1.1,pr-1.1,r)/(pr*pr); s+=q.r*w; t+=w; }
    sh=s/max(t,1e-4); float fr=smoothstep(200.,330.,zA); sh=mix(sh,smoothstep(0.,1.,lo.r)*.74,fr); }
  float amb=1.-lo.r*.30; if(uPg[k].x>1.5) amb*=mix(.62,.92,uOpen);
  o=vec4(gob(p,1.,k)*(1.-sh)/1.6,amb,0.,1.); }`;
const GAUS_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT,uDir; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=vec2(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); s+=texture(tM,uv+uDir*uT*float(i)).rg*k; w+=k; } o=vec4(s/w,0.,1.); }`;
// first a true average of every 8 x 8 block, so a thread is never missed, wherever it hangs
const BOX_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ vec2 s=vec2(0.); for(int i=0;i<4;i++) for(int j=0;j<4;j++) s+=texture(tM,(gl_FragCoord.xy+(vec2(i,j)-1.5)*.25)*uT).rg; o=vec4(s/16.,0.,1.); }`;
const COMP_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); }`;

const SV = new T.Vector3(), SX = new T.Vector3(0, 1, 0).cross(SUN).normalize(), SY = SUN.clone().cross(SX).normalize();
export class Stage {
  constructor(canvas) {
    this.r = new T.WebGLRenderer({ canvas, antialias: false, alpha: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: false });
    this.r.autoClear = false; this.r.outputColorSpace = T.LinearSRGBColorSpace; this.r.toneMapping = T.NoToneMapping; this.r.shadowMap.enabled = false; this.r.info.autoReset = false;
    this.scene = new T.Scene(); this.scene.matrixWorldAutoUpdate = true; this.cam = new T.PerspectiveCamera(24, 1.8, 100, 6000); this.sunCam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 3000);
    this.casters = new Set(); this.fs = new T.Mesh(new T.PlaneGeometry(2, 2), null); this.fs.frustumCulled = false; this.fsS = new T.Scene(); this.fsS.add(this.fs); this.fsC = new T.Camera();
    const raw = (f, u, o = {}) => new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: FSV, fragmentShader: f, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false, ...o });
    this.mWall = raw(WALL, U);
    this.mBlur = raw(LIGHT_F, { ...U, tM: { value: null }, uT: { value: new T.Vector2() }, uZ: { value: 640 } });
    this.mGaus = raw(GAUS_F, { tM: { value: null }, uT: { value: new T.Vector2() }, uDir: { value: new T.Vector2() } });
    this.mBox = raw(BOX_F, { tM: { value: null }, uT: { value: new T.Vector2() } });
    this.mAcc = raw(`precision highp float; uniform sampler2D tM; uniform vec2 uT; uniform float uK; out vec4 o; void main(){ vec4 c=texture(tM,gl_FragCoord.xy*uT); o=vec4(c.rgb,c.a); }`, { tM: { value: null }, uT: { value: new T.Vector2() }, uK: { value: 1 } }, { transparent: true, blending: T.CustomBlending, blendSrc: T.ConstantAlphaFactor, blendDst: T.OneMinusConstantAlphaFactor, blendEquation: T.AddEquation });
    this.mComp = raw(COMP_F, { tM: { value: null }, uT: { value: new T.Vector2() } }, { transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendEquation: T.AddEquation });
    const rt = (o) => new T.WebGLRenderTarget(4, 4, { depthBuffer: false, minFilter: T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: false, ...o });
    this.tMask = rt({ samples: 4, format: T.RGBAFormat, resolveDepthBuffer: false }); const hf = this.r.extensions.has('EXT_color_buffer_float') || this.r.extensions.has('EXT_color_buffer_half_float') ? { type: T.HalfFloatType } : {}; this.hf = hf; this.tSh = rt(hf); this.tA = rt(hf); this.tB = rt(hf); this.tAcc = null; this.nAcc = 0; this.tObj = rt({ samples: 4, depthBuffer: true, resolveDepthBuffer: false });
    const N = this.SN = 2048, dt = new T.DepthTexture(N, N, T.UnsignedIntType); dt.compareFunction = T.LessEqualCompare; dt.minFilter = dt.magFilter = T.LinearFilter; this.tSun = new T.WebGLRenderTarget(N, N, { depthTexture: dt, depthBuffer: true, minFilter: T.NearestFilter, magFilter: T.NearestFilter }); U.uSMap.value = dt; U.uSTx.value = 1 / N;
    U.uSh.value = this.tSh.texture; U.uAo.value = this.tA.texture;
    this.sunLight = new T.DirectionalLight(0xffffff, 1); this.sunLight.position.copy(SUN).multiplyScalar(1000); this.scene.add(this.sunLight); this.scene.add(this.sunLight.target);
    this.texts = []; this.textS = new T.Scene(); this.lv = 0; this.kx = this.ky = 1;
  }
  resize(w, h, dpr) {
    this.w = w; this.h = h; this.dpr = dpr; this.r.setPixelRatio(dpr); this.r.setSize(w, h, false); const W = Math.round(w * dpr), H = Math.round(h * dpr); U.uRes.value.set(W, H); U.uDpr.value = dpr;
    const D = h * 2.3; U.uD.value = D; this.D = D; this.cam.fov = 2 * Math.atan(h / 2 / D) * 180 / Math.PI; this.cam.aspect = w / h; this.cam.near = 60; this.cam.far = D + 60; this.cam.updateProjectionMatrix();
    const sd = this.sd = Math.min(1.25, dpr); this.tMask.setSize(Math.round(w * sd), Math.round(h * sd)); this.tSh.setSize(Math.round(w * sd), Math.round(h * sd)); this.tA.setSize(Math.ceil(w / 8), Math.ceil(h / 8)); this.tB.setSize(Math.ceil(w / 8), Math.ceil(h / 8)); this.tObj.setSize(W, H); this.dirty = true;
  }
  cast(o) { o.traverse(m => { if (m.isMesh) this.casters.add(m); }); }
  uncast(o) { o.traverse(m => this.casters.delete(m)); }
  pass(mat, target) { this.fs.material = mat; this.r.setRenderTarget(target); this.r.render(this.fsS, this.fsC); }
  prof(n) { const P = this.P; if (!P) return; const gl = this.r.getContext(); if (P.cur) { gl.endQuery(P.x.TIME_ELAPSED_EXT); P.cur = null; } if (n) { const q = gl.createQuery(); gl.beginQuery(P.x.TIME_ELAPSED_EXT, q); P.cur = q; P.w.push([n, q]); } else { P.w = P.w.filter(([k, q]) => { if (!gl.getQueryParameter(q, gl.QUERY_RESULT_AVAILABLE)) return true; (P.r[k] = P.r[k] || []).push(gl.getQueryParameter(q, gl.QUERY_RESULT) / 1e6); gl.deleteQuery(q); return false; }); } }
  // get one scene ready off stage, a small piece at a time, so nothing has to be compiled or uploaded while the page moves
  async prep(root) {
    const ms = []; root.traverse(o => { if (o.isMesh) ms.push(o); }); const P = []; for (const k of [0, 1, 2]) { const M = ms.map(m => m.material); ms.forEach(m => { if (k) m.material = this.casters.has(m) ? m.userData[k > 1 ? 'maskMat' : 'depthMat'] || this[(m.isInstancedMesh ? 'i' : '') + (k > 1 ? 'maskMat' : 'depthMat')] : m.material; }); const v = root.visible; root.visible = true; P.push(this.r.compileAsync(root, this.cam, this.scene)); ms.forEach((m, i) => { m.material = M[i]; }); root.visible = v; }
    return Promise.all(P).catch(() => 0);
  }
  prepPage() { for (const t of [this.tSun, this.tObj, this.tMask, this.tSh, this.tA, this.tB]) { this.r.setRenderTarget(t); this.r.clear(); } this.r.setRenderTarget(null); const P = [this.mWall, this.mBlur, this.mBox, this.mGaus, this.mComp, this.mAcc].map(m => { this.fs.material = m; return this.r.compileAsync(this.fsS, this.fsC); }); if (this.textS.children.length) P.push(this.r.compileAsync(this.textS, this.fsC)); return Promise.all(P).catch(() => 0); }
  async warm(root, rest) {
    const r = this.r, ms = [], tx = new Set(), tw = this.tW = this.tW || new T.WebGLRenderTarget(8, 8, { samples: 4, depthBuffer: true, resolveDepthBuffer: false }); root.traverse(o => { if (o.isMesh) { ms.push(o); for (const k in o.material) { const t = o.material[k]; if (t && t.isTexture) tx.add(t); } for (const t of o.material.userData.tx || []) tx.add(t); } });
    const LG = window.__lg, T0 = () => performance.now(), nt = (k, t) => LG && LG.push([k, Math.round(performance.now() - t)]);
    for (const t of tx) { const q = T0(); r.initTexture(t); nt('tex ' + (t.image?.width || 0), q); await rest(); }
    const one = (m, mat, geo, cam, target) => { const M = m.material, G = m.geometry, V = ms.map(o => o.visible), gv = root.visible, others = this.scene.children.filter(o => o !== root && o.visible && !o.isLight); for (const o of others) o.visible = false; root.visible = true; for (const o of ms) o.visible = o === m; m.material = mat || M; if (geo) m.geometry = geo; r.setRenderTarget(target); r.render(this.scene, cam); m.material = M; m.geometry = G; ms.forEach((o, i) => { o.visible = V[i]; }); root.visible = gv; for (const o of others) o.visible = true; r.setRenderTarget(null); };
    const mats = m => { const u = m.userData, i = m.isInstancedMesh ? 'i' : ''; return this.casters.has(m) ? [u.depthMat || this[i + 'depthMat'], u.maskMat || this[i + 'maskMat']] : []; };
    { const q = T0(); await this.prep(root); nt('compile', q); await rest(); }
    for (const m of ms) { let q = T0(); one(m, null, null, this.cam, tw); nt('mesh ' + (m.parent.name || '') + ' ' + (m.material.userData.key || ''), q); await rest(); const [d, k] = mats(m); if (d) { q = T0(); one(m, d, m.userData.lod, this.sunCam, this.tSun); one(m, k, m.userData.lod, this.cam, tw); nt('shade ' + (m.parent.name || '') + ' ' + (m.material.userData.key || ''), q); await rest(); } }
  }
  async warmText(rest) { for (const m of this.textS.children.slice()) { const t = m.material.uniforms.uMask.value; if (m.parent) this.r.initTexture(t); await rest(); } }
  // a busy graphics card: moving things are drawn a little coarser until it is free again; the still picture is always drawn in full
  pace(ms, moving) {
    const P = this.pc = this.pc || { b: 1e9, e: 0, n: 0, q: [], wait: 0 }; if (ms > 60 || ms < 3) { P.n = 0; return; }
    if (!moving) { P.n = 0; P.q.push(ms); if (P.q.length > 21) { P.q.sort((a, b) => a - b); P.b = Math.min(P.b * 1.02, Math.max(4, P.q[8])); P.q = []; } return; }
    P.e = P.n++ ? P.e + (ms - P.e) * .07 : ms; P.wait--; if (P.n < 24 || P.wait > 0) return; const b = P.b < 1e8 ? P.b : 16.7;
    if (P.e > Math.max(b * 1.32, 10) && this.lv < 2) { this.lv++; P.wait = 30; } else if (P.e < b * 1.07 && this.lv > 0) { this.lv--; P.wait = P.drop && performance.now() - P.drop < 9000 ? 1800 : 420; P.drop = performance.now(); }
  }
  // when nothing moves, sixteen slightly shifted frames melt into one: clean edges, soft contact shadows
  still(v) {
    const r = this.r, c = this.cam, n = this.nAcc; if (n >= 20) return false; if (!this.tAcc) { this.tAcc = new T.WebGLRenderTarget(this.tObj.width, this.tObj.height, { depthBuffer: false, minFilter: T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: false, ...this.hf }); }
    if (this.tAcc.width !== this.tObj.width || this.tAcc.height !== this.tObj.height) this.tAcc.setSize(this.tObj.width, this.tObj.height);
    const hal = (i, b) => { let f = 1, o = 0; while (i > 0) { f /= b; o += f * (i % b); i = Math.floor(i / b); } return o; }, jx = hal(n + 1, 2) - .5, jy = hal(n + 1, 3) - .5, a = n * 2.39996, q = Math.sqrt((n + .5) / 20) * .021;
    this.sunJ = [Math.cos(a) * q, Math.sin(a) * q]; c.setViewOffset(this.tObj.width, this.tObj.height, jx, jy, this.tObj.width, this.tObj.height); this.things(v); c.clearViewOffset(); this.sunJ = null;
    const p = this.mAcc.uniforms; p.tM.value = this.tObj.texture; p.uT.value.set(1 / this.tObj.width, 1 / this.tObj.height); this.mAcc.blendAlpha = 1 / (n + 1); this.mAcc.blending = n ? T.CustomBlending : T.NoBlending; this.pass(this.mAcc, this.tAcc); this.nAcc++;
    this.paint(this.nAcc > 5 ? this.tAcc : null); return this.nAcc < 20;
  }
  render(v) { this.nAcc = 0; this.things(v, true); this.paint(null); }
  things(v, full) {
    const r = this.r, c = this.cam; r.info.reset(); U.uV.value = v; c.position.set(0, -(v + this.h / 2), this.D); c.updateMatrixWorld(); this.scene.updateMatrixWorld();
    // sun depth map over the visible slab of space; for the still picture the sun is a disc, not a point
    const sc = this.sunCam, R = Math.hypot(this.w, this.h) * .56, J = this.sunJ, S = SV.copy(SUN); if (J) S.addScaledVector(SX, J[0]).addScaledVector(SY, J[1]).normalize(); sc.left = -R; sc.right = R; sc.top = R; sc.bottom = -R; sc.near = 1; sc.far = 3600; const cy = c.position.y; sc.position.set(S.x * 1800, cy + S.y * 1800, 90 + S.z * 1800); sc.lookAt(0, cy, 90); sc.updateProjectionMatrix(); sc.updateMatrixWorld();
    U.uSM.value.multiplyMatrices(sc.projectionMatrix, sc.matrixWorldInverse);
    const list = []; for (const m of this.casters) { let o = m, vis = true; while (o) { if (!o.visible) { vis = false; break; } o = o.parent; } if (vis) list.push(m); }
    const swap = key => { for (const m of list) { const u = m.userData; u._m = m.material; u._g = m.geometry; if (u.lod) m.geometry = u.lod; m.material = u[key] || (m.isInstancedMesh ? this['i' + key] : this[key]) || m.material; } }, back = () => { for (const m of list) { m.material = m.userData._m; m.geometry = m.userData._g; } };
    const hidden = [], gh = list.filter(m => m.userData.ghost), veil = v => { for (const m of gh) m.visible = v; }; this.scene.traverse(o => { if (o.isMesh && o.visible && !this.casters.has(o)) { hidden.push(o); o.visible = false; } }); veil(false);
    this.prof('sun'); r.setClearColor(0xffffff, 1); swap('depthMat'); r.setRenderTarget(this.tSun); r.clear(); r.render(this.scene, sc); back();
    if (full) {
      veil(true); this.prof('mask'); r.setClearColor(0x000000, 0); swap('maskMat'); r.setRenderTarget(this.tMask); r.clear(); r.render(this.scene, c); back(); veil(false);
      this.prof('gaus'); const T8 = [1 / this.tA.width, 1 / this.tA.height], bx = this.mBox.uniforms, g = this.mGaus.uniforms; bx.uT.value.set(...T8); bx.tM.value = this.tMask.texture; this.pass(this.mBox, this.tA); g.uT.value.set(...T8);
      for (const [x, y, a, b] of [[1, 0, this.tA, this.tB], [0, 1, this.tB, this.tA], [.9, .5, this.tA, this.tB], [-.5, .9, this.tB, this.tA]]) { g.tM.value = a.texture; g.uDir.value.set(x, y); this.pass(this.mGaus, b); }
      this.prof('blur'); const b = this.mBlur.uniforms; b.tM.value = this.tMask.texture; b.uT.value.set(1 / this.tMask.width, 1 / this.tMask.height); this.pass(this.mBlur, this.tSh);
    }
    for (const o of hidden) o.visible = true; this.prof('obj'); const k = full ? [1, .8, .62][this.lv] : 1, t = this.tObj; this.kx = Math.round(t.width * k); this.ky = Math.round(t.height * k); t.viewport.set(0, 0, this.kx, this.ky); r.setClearColor(0x000000, 0); r.setRenderTarget(t); r.clear(); r.render(this.scene, c); veil(true); this.tri = r.info.render.triangles;
  }
  paint(acc) { // wall, painted letters, then the things
    const r = this.r; this.prof('wall'); this.pass(this.mWall, null); this.prof('text'); r.setRenderTarget(null); if (this.textS.children.length) r.render(this.textS, this.fsC);
    this.prof('comp'); const t = acc || this.tObj, p = this.mComp.uniforms; p.tM.value = t.texture; if (acc) p.uT.value.set(1 / t.width, 1 / t.height); else p.uT.value.set(this.kx / t.width / t.width, this.ky / t.height / t.height); this.pass(this.mComp, null); this.prof(null);
  }
  textMat(tex, ink, ink2, box) { return new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: TEXT_V, fragmentShader: TEXT_F, uniforms: { ...U, uMask: { value: tex }, uInk: { value: lin(ink) }, uInk2: { value: lin(ink2 || ink) }, uAl: { value: 1 }, uBox: { value: box } }, depthTest: false, depthWrite: false, transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, toneMapped: false }); }
}

// ---- materials of things ----
const VH = `out vec3 vWP; flat out int vK; flat out vec3 vPc;\nuniform vec4 uPc[${MAXP}]; uniform vec2 uRes; uniform float uDpr;\n`, VB = `{ vec4 wp4=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n wp4=instanceMatrix*wp4;\n#endif\n vWP=(modelMatrix*wp4).xyz; vK=0; for(int i=1;i<${MAXP};i++) if(-vWP.y>=uPc[i].w) vK=i; vPc=uPc[vK].rgb; }`;
const FH = COMMON + /* glsl */`in vec3 vWP; flat in int vK; flat in vec3 vPc; uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform float uSTx; uniform float uEnvK; uniform float uFlr;
const vec2 PT[6]=vec2[6](vec2(.0,.42),vec2(-.72,-.18),vec2(.70,-.30),vec2(-.42,.80),vec2(.62,.66),vec2(-.10,-.92));
float sunSee(vec3 w,vec3 n){ vec3 q=w+n*1.6; vec3 c=(uSM*vec4(q,1.)).xyz*.5+.5; float v=0.; for(int i=0;i<6;i++) v+=texture(uSMap,vec3(c.xy+PT[i]*2.2*uSTx,c.z-.00045)); v/=6.; if(v<.004) return 0.; vec2 h=w.xy-uSun.xy/uSun.z*w.z; return v*min(gob(vec2(h.x+uRes.x/uDpr*.5,-h.y),1.,vK),1.3); }
vec3 wallGlow(){ return vPc*(uSunC*.60+uAmb*.86); }
`;
const LB = T.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', `getDirectionalLightInfo( directionalLight, directLight ); { vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); directLight.color=uSunC/uSun.z*3.14159*sunSee(vWP,nW)*.98; }`);
const LM = T.ShaderChunk.lights_fragment_maps + /* glsl */`
{ vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); float k=smoothstep(.45,-.9,nW.z); vec3 wg=wallGlow(); irradiance=mix(irradiance*uEnvK,wg*3.14159*.86,k); float hF=vWP.y-uFlr, nF=hF>-2.?exp(-max(hF,0.)/(150.*uS)):0.; const vec3 oak=vec3(.40,.262,.150); irradiance=mix(irradiance,oak*2.6,nF*smoothstep(.15,-.85,nW.y)*.92);
  vec3 rW=inverseTransformDirection(reflect(-geometryViewDir,geometryNormal),viewMatrix); float f=smoothstep(.04,-.10,rW.z), fF=nF*smoothstep(.02,-.22,rW.y); vec3 wr=wg; wr=mix(wr,oak*.82,fF); radiance=mix(mix(radiance*uEnvK*mix(1.,1.8,metalnessFactor),oak*.82,fF),wr,f*(1.-.35*material.roughness));
#ifdef USE_CLEARCOAT
  clearcoatRadiance=mix(mix(clearcoatRadiance*uEnvK,oak*.82,fF),wr,f);
#endif
}`;
export function dress(m, o = {}) { // hook a standard material into the wall's light
  m.toneMapped = false; m.userData.key = o.key; m.userData.tx = Object.values(o.uniforms || {}).map(u => u.value).filter(v => v && v.isTexture); m.userData.envK = m.userData.envK || { value: o.env ?? 1 };
  m.onBeforeCompile = s => {
    for (const k of ['uV', 'uRes', 'uDpr', 'uD', 'uSun', 'uSunC', 'uAmb', 'uPc', 'uPg', 'uPl', 'uSM', 'uSMap', 'uSTx', 'uOpen', 'uS', 'uFlr']) s.uniforms[k] = U[k]; s.uniforms.uEnvK = m.userData.envK; if (o.uniforms) Object.assign(s.uniforms, o.uniforms);
    s.vertexShader = VH + (o.vh || '') + '\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + (o.vb || '')).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n' + (o.vn || '')).replace('#include <project_vertex>', '#include <project_vertex>\n' + VB);
    s.fragmentShader = FH + (o.fh || '') + '\n' + s.fragmentShader.replace('#include <lights_fragment_begin>', LB).replace('#include <lights_fragment_maps>', LM).replace('#include <opaque_fragment>', (o.fo || '') + '\n#include <opaque_fragment>\n gl_FragColor.rgb=toOut(gl_FragColor.rgb);').replace('#include <map_fragment>', '#include <map_fragment>\n' + (o.fc || '')).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n' + (o.fr || '')).replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + (o.fm || ''));
    s.fragmentShader = s.fragmentShader.replace('#include <tonemapping_fragment>', '').replace('#include <colorspace_fragment>', '');
  };
  m.customProgramCacheKey = () => (o.key || 'dm') + (o.vb ? 1 : 0) + (o.fc ? 1 : 0) + (o.fr ? 1 : 0) + (o.fo ? 1 : 0); return m;
}
// shadow passes: depth from the sun, and a flattened silhouette on the wall that remembers its height
export function shadowMats(o = {}) {
  const body = `\n#include <begin_vertex>\n${o.vb || ''}\n vec4 w=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n w=instanceMatrix*w;\n#endif\n w=modelMatrix*w;`;
  const side = T.DoubleSide, un = { uSun: U.uSun, ...(o.uniforms || {}) };
  const depthMat = new T.ShaderMaterial({ uniforms: un, side, vertexShader: (o.vh || '') + `\nvoid main(){ vec3 objectNormal=normal; ${o.vn || ''} ${body} gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `void main(){ gl_FragColor=vec4(1.); }` });
  const maskMat = new T.ShaderMaterial({ uniforms: un, side, depthTest: false, depthWrite: false, transparent: true, blending: T.CustomBlending, blendEquation: T.MaxEquation, blendSrc: T.OneFactor, blendDst: T.OneFactor, vertexShader: (o.vh || '') + `\nuniform vec3 uSun; varying float vZ; void main(){ vec3 objectNormal=normal; ${o.vn || ''} ${body} vZ=w.z; w.xy-=uSun.xy/uSun.z*w.z; w.z=0.; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `varying float vZ; void main(){ gl_FragColor=vec4(1.,clamp(vZ/640.,0.,1.),0.,1.); }` });
  return { depthMat, maskMat };
}
