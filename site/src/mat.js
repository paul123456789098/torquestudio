import { THREE } from './gl.js'; import { XVS, XFS } from './stage.js';
const C = THREE.ShaderChunk;
export const VS = /* glsl */`attribute vec2 aN, aM; attribute float aQ; uniform vec3 uLo; uniform float uSc, uMs; uniform vec2 uMl; varying vec3 vW, vN; varying vec2 vUv, vM; varying float vD; varying vec3 vT; varying float vS;
vec3 od(vec2 e){ vec3 v = vec3(e, 1.-abs(e.x)-abs(e.y)); if(v.z<0.) v.xy = (1.-abs(v.yx))*vec2(v.x>=0.?1.:-1., v.y>=0.?1.:-1.); return normalize(v); }
void main(){ vec3 p = uLo+position*uSc; vec4 w = modelMatrix*vec4(p,1.); vW = w.xyz; vec3 n = od(aN); vN = mat3(modelMatrix)*n; { float sg = n.z>=0.?1.:-1., a = -1./(sg+n.z), b = n.x*n.y*a, an = floor(aQ/256.), st = aQ-an*256.; an *= .0245437; vec3 t = vec3(1.+sg*n.x*n.x*a, sg*b, -sg*n.x), bt = vec3(b, sg+n.y*n.y*a, -n.y); vT = mat3(modelMatrix)*(t*cos(an)+bt*sin(an)); vS = st/32.-2.; } vUv = uv; vM = uMl+aM*uMs; vec4 m = viewMatrix*w; vD = -m.z; gl_Position = projectionMatrix*m; }`;

export const LIB = /* glsl */`precision highp float; precision highp int;
${C.common}
${C.tonemapping_pars_fragment}
uniform samplerCube eA, eB; uniform float eLA, eLB; uniform float uEM, uEA, uEB; uniform mat3 uER; uniform float uExp, uCon;
vec3 envS(vec3 d, float r){ d = uER*d; d = vec3(-d.z, d.y, d.x); vec3 c = vec3(0.); if(uEM<.999) c += textureLod(eA, d, eLA*r*(2.-r)).rgb*uEA*(1.-uEM); if(uEM>.001) c += textureLod(eB, d, eLB*r*(2.-r)).rgb*uEB*uEM; return c; }
vec3 oetf(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,vec3(0.)), vec3(1./2.4))-.055, step(.0031308, c)); }
vec3 show(vec3 c){ vec3 d = oetf(clamp(AgXToneMapping(c*uExp),0.,1.)); return mix(d, d*d*(3.-2.*d), uCon); }
vec2 dfg(float r, float nv){ vec4 c0 = vec4(-1.,-.0275,-.572,.022), c1 = vec4(1.,.0425,1.04,-.04); vec4 q = r*c0+c1; float a = min(q.x*q.x, exp2(-9.28*nv))*q.x+q.y; return vec2(-1.04,1.04)*a+q.zw; }
`;

const FRAG = /* glsl */`varying vec3 vW, vN, vT; varying float vS; varying vec2 vUv, vM; varying float vD;
uniform vec3 uBase, uCam; uniform float uMetal, uRough, uAni, uTS, uNk, uRk, uScr, uWear, uAOk, uPose; uniform sampler2D tTile, tScr, tMap, tDec; uniform vec4 uTint, uDec; uniform float uDir; uniform vec3 uFlash; uniform float uHi;
void main(){
  vec3 N = normalize(vN), V = normalize(cameraPosition-vW); if(!gl_FrontFacing) N = -N;
  vec2 dmx = dFdx(vM), dmy = dFdy(vM);
  vec3 T = normalize(vT-N*dot(N,vT)+1e-6); vec3 B = cross(N,T);
  vec3 dn = dFdx(vN), dm = dFdy(vN); float kap = min((dot(dn,dn)+dot(dm,dm))*.6, .16);
  vec4 map = texture2D(tMap, vUv); float ao = mix(1., pow(mix(map.r, map.g, uPose), 2.), uAOk);
  vec2 q = vM*uTS; vec3 d = texture2D(tTile, q).xyz; vec3 d2 = texture2D(tTile, q*.37+.31).xyz;
  float lod = log2(max(max(length(dmx),length(dmy))*uTS*1024., 1.)); float lost = smoothstep(.5, 5., lod);
  float kN = uNk*(1.-lost*.86)/clamp(exp2(vS), 1., 3.); vec2 nn = ((d.xy-.5)*1.4+(d2.xy-.5)*.35)*2.*kN; 
  vec3 s1 = texture2D(tScr, vM/47.).xyz, s2 = texture2D(tScr, vM.yx/83.+.4).xyz; float cr = 1.-uAni*.62; float sc = max(s1.z, s2.z*cr)*uScr; nn += ((s1.xy-.5)+(s2.yx-.5)*cr)*uScr*2.2;
  // the name, cut into the metal
  vec2 dq = (vM-uDec.xy)/uDec.zw; float cut = 0.; if(dq.x>0. && dq.x<1. && dq.y>0. && dq.y<1.){ if(uDir<0.) dq.x = 1.-dq.x; vec2 e = vec2(.0035, .022); cut = texture2D(tDec, dq).a; vec2 gr = vec2(texture2D(tDec, dq+vec2(e.x,0.)).a-texture2D(tDec, dq-vec2(e.x,0.)).a, texture2D(tDec, dq+vec2(0.,e.y)).a-texture2D(tDec, dq-vec2(0.,e.y)).a); nn += vec2(gr.x*uDir, gr.y)*.75; }
  vec3 n = normalize(N+T*nn.x+B*nn.y);
  float rough = uRough+(d.z-.2)*uRk+lost*uNk*.16; rough = mix(rough, rough*.72, map.b*uWear)+cut*.10;
  rough = clamp(sqrt(rough*rough+kap), .035, 1.); float nv = clamp(dot(n,V), .001, 1.);
  vec3 base = uBase*(1.+(map.b*uWear)*.10+(d2.z-.2)*.05); base *= 1.-cut*.34; vec3 F0 = mix(vec3(.04), base, uMetal);
  vec3 R = reflect(-V, n), spec = vec3(0.);
  if(uAni>.01){ float tot = 0.; for(int j=-3;j<=3;j++){ float f = float(j)/3., w = exp(-f*f*2.2); vec3 nj = normalize(n+B*f*uAni*.30); spec += envS(normalize(mix(reflect(-V,nj), nj, rough*rough*.25)), rough*.80)*w; tot += w; } spec /= tot; }
  else spec = envS(normalize(mix(R, n, rough*rough*.25)), rough);
  float so = clamp(pow(nv+ao, exp2(-16.*rough-1.))-1.+ao, 0., 1.); so *= mix(1., clamp(1.+dot(R,N)*1.6, 0., 1.), .9);
  vec2 ab = dfg(rough, nv); vec3 fss = F0*ab.x+ab.y; float ess = ab.x+ab.y; vec3 fms = fss*(1.-ess)/max(1.-(F0+(1.-F0)*.047)*(1.-ess), vec3(.05));
  vec3 irr = envS(n, 1.); vec3 c = spec*fss*so+irr*fms*ao+irr*base*(1.-uMetal)*ao; c = c*(1.-.35*sc)+uFlash*uHi;
  gl_FragColor = vec4(show(c), 1.); }`;

/* glass is order-free: first it darkens what is behind, then it adds what it reflects */
const LENST = /* glsl */`varying vec3 vW, vN; varying vec2 vUv, vM; varying float vD; uniform vec3 uT, uTg; uniform float uF0;
void main(){ vec3 N = normalize(vN), V = normalize(cameraPosition-vW); float nv = abs(dot(N,V)); float g = clamp((uTg.x-vM.y)/(uTg.x-uTg.y), 0., 1.); g = mix(1., mix(1.25, .50, g*g*(3.-2.*g)), uTg.z); float f = uF0+(1.-uF0)*pow(1.-nv,5.); vec3 t = pow(uT, vec3(g/max(sqrt(1.-(1.-nv*nv)/2.31),.2)*.62))*(1.-f)*(1.-f); vec3 o = oetf(clamp(t,0.,1.)); gl_FragColor = vec4(o, 1.-dot(o, vec3(.333))); }`;
const LENSR = /* glsl */`varying vec3 vW, vN; varying vec2 vUv, vM; varying float vD; uniform vec3 uT, uCoat; uniform float uF0, uSm; uniform sampler2D tScr;
void main(){ vec3 N = normalize(vN), V = normalize(cameraPosition-vW); if(!gl_FrontFacing) N = -N; vec3 s = texture2D(tScr, vM/61.).xyz; N = normalize(N+vec3((s.xy-.5)*.05,0.)); float nv = clamp(dot(N,V),0.,1.); float f = uF0+(1.-uF0)*pow(1.-nv,5.);
  vec3 R = reflect(-V,N); vec3 e = envS(R, uSm); vec3 c = e*uCoat*(f+f*(1.-f)*(1.-f)*uT*uT*.9)+envS(N,1.)*.002; c += e*s.z*.02; gl_FragColor = vec4(show(c)-show(vec3(0.)), 1.); }`;
const SIL = /* glsl */`varying vec3 vW, vN; varying vec2 vUv, vM; varying float vD;
void main(){ vec3 N = normalize(vN), V = normalize(cameraPosition-vW); if(!gl_FrontFacing) N = -N; float nv = clamp(dot(N,V),0.,1.); float f = .034+.966*pow(1.-nv,5.); vec3 c = envS(reflect(-V,N),.22)*f+envS(N,1.)*.16+envS(-V+N*.4,.8)*.20*(1.-f); gl_FragColor = vec4(show(c), .52+.4*f); }`;

export const KIND = {
  alu: { b: [.775, .78, .787], m: 1, r: .20, a: .44, t: 'brush', ts: 1 / 24, n: .085, rk: .08, s: .032, w: 1 },
  aluraw: { b: [.70, .705, .71], m: 1, r: .30, a: .45, t: 'brush', ts: 1 / 13, n: .36, rk: .12, s: .22, w: 1 },
  polished: { b: [.86, .863, .868], m: 1, r: .07, a: .12, t: 'brush', ts: 1 / 34, n: .016, rk: .03, s: .035, w: .5 },
  blasted: { b: [.415, .432, .395], m: 1, r: .42, a: 0, t: 'blast', ts: 1 / 30, n: .62, rk: .10, s: .06, w: 1 },
  blackened: { b: [.070, .072, .079], m: 1, r: .30, a: .35, t: 'brush', ts: 1 / 20, n: .20, rk: .08, s: .07, w: 2.4 },
  steel: { b: [.60, .595, .585], m: 1, r: .17, a: 0, t: 'blast', ts: 1 / 30, n: .06, rk: .05, s: .08, w: 1 },
  steelp: { b: [.755, .75, .74], m: 1, r: .075, a: 0, t: 'blast', ts: 1 / 34, n: .02, rk: .03, s: .05, w: 1 },
  nylon: { b: [.0155, .0165, .0185], m: 0, r: .47, a: 0, t: 'grain', ts: 1 / 34, n: .42, rk: .10, s: .05, w: 1 },
  rubber: { b: [.010, .010, .011], m: 0, r: .5, a: 0, t: 'grain', ts: 1 / 40, n: .1, rk: .04, s: 0, w: 0 },
  black: { b: [.012, .012, .013], m: 0, r: .34, a: 0, t: 'blast', ts: 1 / 30, n: .12, rk: .05, s: .1, w: 0 },
  pp: { b: [.235, .245, .262], m: 0, r: .40, a: 0, t: 'grain', ts: 1 / 90, n: .22, rk: .08, s: .5, w: 1 }
};
export const GLASS = {
  lens: { t: [.026, .0275, .030], f: .043, c: [1, 1, 1], sm: .012 }, lensdark: { t: [.020, .021, .024], f: .043, c: [1, 1, 1], sm: .012 },
  lensbrown: { t: [.085, .040, .014], f: .046, c: [1, .97, .92], sm: .014 }, mirror: { t: [.05, .05, .053], f: .60, c: [.94, .96, 1.], sm: .012 }
};

/* x-ray: organic, light inorganic, metal. how much of each a millimetre of the part counts for */
export const XK = { alu: [0, 1, 0], aluraw: [0, 1, 0], polished: [0, 1, 0], blasted: [0, 1, 0], blackened: [0, 1.1, 0], steel: [0, 0, 1], steelp: [0, 0, 1], nylon: [.62, 0, 0], rubber: [.8, 0, 0], black: [.7, 0, 0], silicone: [.75, 0, 0], pp: [.075, 0, 0], lens: [0, .50, 0], lensdark: [0, .55, 0], lensbrown: [.12, .5, 0], mirror: [0, .5, .10], leather: [.13, 0, 0], plastic: [.20, 0, 0], board: [.06, .22, 0], cell: [.17, .035, .01], copper: [0, .05, .42], glassy: [0, .16, 0], water: [.016, 0, 0], aluminium: [0, .20, 0] };
export const ORT = { value: 0 };
const XSH = { alu: .10, polished: .10, blasted: .10, blackened: .10, steel: .03, steelp: .05, nylon: .12, pp: .20, lens: .06, lensdark: .06, lensbrown: .06, mirror: .05, leather: .12, plastic: .10, steel2: .03 };
export const xmat = (kind, p, zc) => new THREE.ShaderMaterial({ vertexShader: XVS, fragmentShader: XFS, uniforms: { uLo: { value: new THREE.Vector3(...p.lo) }, uSc: { value: p.s }, uZc: zc, uOrt: ORT, uK: { value: new THREE.Vector4(...XK[kind], 0) }, uShell: { value: XSH[kind] || 0 } }, side: THREE.DoubleSide, depthTest: false, depthWrite: false, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor });
export class Mats {
  constructor(gl) {
    this.gl = gl; this.lib = LIB;
    this.scr = gl.tile('scratch', 1024); const c = document.createElement('canvas'); c.width = 1024; c.height = 256; const x = c.getContext('2d'); x.font = '700 262px "Heros Cn"'; x.letterSpacing = '-4px'; const w = x.measureText('Obskura').width; x.scale(1000 / w, 1); x.fillText('Obskura', 6, 222); this.name = new THREE.CanvasTexture(c); this.name.flipY = false; this.name.generateMipmaps = true; this.name.minFilter = THREE.LinearMipmapLinearFilter; this.name.anisotropy = 8; this.name.colorSpace = THREE.NoColorSpace;
  }
  light(a, b = a) { const e = this.gl.envs; return { eA: { value: e[a].t }, eB: { value: e[b].t }, eLA: { value: e[a].lod }, eLB: { value: e[b].lod }, uEM: { value: 0 }, uEA: { value: 1 }, uEB: { value: 1 }, uER: { value: new THREE.Matrix3() }, uExp: { value: 1 }, uCon: { value: 0 }, toneMappingExposure: { value: 1 }, uFlash: { value: new THREE.Color(0, 0, 0) }, uPose: { value: 0 } } }
  geo(p) { return { uLo: { value: new THREE.Vector3(...p.lo) }, uSc: { value: p.s }, uMl: { value: new THREE.Vector2(...p.ml) }, uMs: { value: p.ms } } }
  solid(kind, light, p, map) {
    const k = KIND[kind]; return new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: this.lib + FRAG, uniforms: { ...light, ...this.geo(p), uBase: { value: new THREE.Vector3(...k.b) }, uMetal: { value: k.m }, uRough: { value: k.r }, uAni: { value: k.a }, uTS: { value: k.ts }, uNk: { value: k.n }, uRk: { value: k.rk }, uScr: { value: k.s }, uWear: { value: k.w }, uAOk: { value: 1 }, uPose: light.uPose, uHi: { value: 0 }, tTile: { value: this.gl.tile(k.t) }, tScr: { value: this.scr }, tMap: { value: map }, tDec: { value: this.name }, uDec: { value: new THREE.Vector4(-1e5, 0, 1, 1) }, uDir: { value: 1 } }, side: THREE.DoubleSide });
  }
  glass(kind, light, p, tg) {
    const g = GLASS[kind], u = { ...light, ...this.geo(p), uT: { value: new THREE.Vector3(...g.t) }, uF0: { value: g.f }, uCoat: { value: new THREE.Vector3(...g.c) }, uSm: { value: g.sm }, tScr: { value: this.scr }, uTg: { value: new THREE.Vector3(...tg) } };
    const T = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: this.lib + LENST, uniforms: u, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor });
    const R = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: this.lib + LENSR, uniforms: u, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor }); return [T, R];
  }
  silicone(light, p) { return new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: this.lib + SIL, uniforms: { ...light, ...this.geo(p) }, transparent: true, depthWrite: true, side: THREE.DoubleSide }) }
}

const TV = new THREE.Vector3();
/* name on the temples: start behind the hinge, middle of the side, cap height and height of one surface unit, mm */
const ENG = { nulla: [8, 6.3, 6.4, 1.97], kastel: [9, 8.6, 4.4, 1.14], vitrine: [10, 5.3, 3.8, 1.24], grava: [10, 5.95, 3.6, 1.27], parapet: [9, 3.2, 1.9, 1.18], subject: [9, 2.25, 1.15, 1.16] };
/* the tint is deeper at the brow and lets go towards the cheek: from, to (mm), how much */
const TINT = { nulla: [21, -20, 1], kastel: [17, -19, .55], vitrine: [20, -20, .4], grava: [16, -17, .85], parapet: [16, -20, .75], subject: [11, -11, .7] };
/* a pair of glasses: front, two arms on their hinges */
export class Frame {
  constructor(gl, mats, name, light, map) {
    const m = gl.man[name]; this.name = name; this.m = m; this.root = new THREE.Group(); this.arms = {}; this.solid = []; this.parts = []; this.zc = { value: 0 }; this.xm = [];
    for (const [g, sx] of [['tl', 1], ['tr', -1]]) { const o = this.arms[g] = new THREE.Group(); o.position.set(m.pivot[0] * sx, m.pivot[1], m.pivot[2]); o.rotation.order = 'YXZ'; this.root.add(o) }
    for (const p of m.parts) {
      const geo = gl.geometry(name, p), par = this.arms[p.g] || this.root; let ms;
      if (/^lens|mirror/.test(p.m)) ms = mats.glass(p.m, light, p, TINT[name] || [20, -20, 0]); else if (p.m === 'silicone') ms = [mats.silicone(light, p)]; else { ms = [mats.solid(p.m, light, p, map || gl.white)]; this.solid.push(ms[0]); const e = ENG[name]; if (e && p.g !== 'front' && !/steel$|aluraw/.test(p.m)) { const H = e[2] / .729 * (256 / 262) / e[3], W = e[2] * (1024 / 1000) * 3.46; ms[0].uniforms.uDec.value.set(e[0], e[1] - H * (222 / 256) + e[2] / e[3] / 2, W, H); ms[0].uniforms.uDir.value = p.g === 'tl' ? -1 : 1 } }
      ms.forEach((mt, i) => { const o = new THREE.Mesh(geo, mt); o.frustumCulled = false; o.renderOrder = /^lens|mirror/.test(p.m) ? 10 + i : p.m === 'silicone' ? 5 : 0; par.add(o) }); const xm = xmat(p.m, p, this.zc), xo = new THREE.Mesh(geo, xm); xo.frustumCulled = false; xo.layers.set(1); par.add(xo); this.xm.push(xm); this.parts.push({ p, geo, par, xo, ms });
    }
    this.fold(0);
  }
  /* distance from the eye, so that thickness is measured from the object's own middle */
  eye(cam) { this.root.getWorldPosition(TV); this.zc.value = TV.distanceTo(cam.position) }
  fold(k) { this.k = k; const f = this.m.fold, r = Math.PI / 180; this.arms.tl.rotation.y = -f[0] * k * r; this.arms.tr.rotation.y = f[1] * k * r }
}
