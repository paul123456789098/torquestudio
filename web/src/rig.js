// the camera this page is shot with: its monitor shows the first screen, the real wheel stands behind it
import * as T from 'three'; import { CORE, PARTS } from './shade.js'; import { tex } from './tex.js';
export async function unrig(J, buf) {
  const b = new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()), n = J.nv; let p = 0; const dl = (k, f) => { const o = new Float32Array(n * k), m = n * k; for (let c = 0, i = 0; c < k; c++) { let a = 0; for (let j = 0; j < n; j++, i++) { const u = b[p + i] | b[p + m + i] << 8; a = (a + ((u >> 1) ^ -(u & 1))) & 65535; o[j * k + c] = f(a, c); } } p += 2 * m; return o; };
  const P = dl(3, (a, c) => J.lo[c] + a / 65535 * (J.hi[c] - J.lo[c])), U = dl(2, a => a / 65535), N = new Float32Array(n * 3); for (let c = 0; c < 3; c++) for (let j = 0; j < n; j++) N[j * 3 + c] = (b[p++] << 24 >> 24) / 127; const M = new Float32Array(n); for (let j = 0; j < n; j++) M[j] = b[p++]; const m = J.nf * 3, I = new Uint32Array(m); let a = 0; for (let i = 0; i < m; i++) { const u = b[p + i] | b[p + m + i] << 8 | b[p + 2 * m + i] << 16; a += (u >>> 1) ^ -(u & 1); I[i] = a; }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3)); g.setAttribute('uv', new T.BufferAttribute(U, 2)); g.setAttribute('aM', new T.BufferAttribute(M, 1)); g.setIndex(new T.BufferAttribute(I, 1)); return g;
}
const RV = `in float aM; out vec3 vP,vN; out vec2 vU; out float vM; void main(){ vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=mat3(modelMatrix)*normal; vU=uv; vM=aM; gl_Position=projectionMatrix*viewMatrix*w; }`;
const RF = PARTS.METAL + `uniform sampler2D tE,tLea; in vec3 vP,vN; in vec2 vU; in float vM; out vec4 fragColor;
void main(){ vec3 N=normalize(vN),V=normalize(uCam-vP); int k=int(vM+.5); bool edge=k>7; if(edge)k-=8; vec3 e=texture(tE,vU).rgb; vec3 E=e*e*4.; float occ=clamp(dot(E,vec3(.4))*1.6+.12,0.,1.);
  vec3 a=vec3(.017,.017,.019); float r=.40,mt=0.; float g=fbm(vP.xy*420.+vP.z*610.);
  if(k==1){a=vec3(.011);r=.60;} else if(k==2){a=vec3(.16,.16,.17);r=.30;mt=.85;} else if(k==3){a=vec3(.52,.012,.022);r=.32;} else if(k==5){a=vec3(.012,.011,.013);r=.74;} else if(k==6){a=vec3(.74,.70,.62);r=.7;}
  if(edge){a=mix(a,vec3(.085),.55);r*=.72;} N=normalize(N+(vec3(vnoise(vP.xy*2100.+vP.z*vec2(1730.,-1390.)),vnoise(vP.yz*2100.+vP.x*vec2(1730.,-1390.)),vnoise(vP.zx*2100.+vP.y*vec2(1730.,-1390.)))-.5)*(k==5?.15:.06)); r+=.035*(g-.4);
  vec3 F0=mix(vec3(.045),a,mt); float f=pow(1.-sat(dot(N,V)),5.); vec3 F=F0+(1.-F0)*f*(1.-r*.7); vec3 c=a*(1.-mt)*E; c+=F*(studio(vP,reflect(-V,N),r)*occ+ggx(vP,N,V,r)*occ);
  { // spill of the operator's lamp and of the picture itself
    vec3 L=normalize(vec3(-.62,-.62,.48)); float nl=sat(dot(N,L)); vec3 H=normalize(L+V); float al=max(r*r,.02),d2=al*al,nh=sat(dot(N,H)),D=d2/(PI*pow(nh*nh*(d2-1.)+1.,2.)); vec3 K=vec3(.62,.72,1.)*.85; c+=(a*(1.-mt)*.55+F*min(D*.25,6.))*nl*K; }
  if(k==7)c=vec3(.95,.012,.02); fragColor=vec4(grade(toS(AgX(c)))+(hash12(gl_FragCoord.xy)-.5)/255.,1.); }`;
const LV = `out vec2 vU; out vec3 vP,vN; void main(){ vU=uv; vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=mat3(modelMatrix)*vec3(0.,0.,1.); gl_Position=projectionMatrix*viewMatrix*w; }`;
const LF = `uniform sampler2D tLcd; uniform float uGlass; in vec2 vU; in vec3 vP,vN; out vec4 fragColor; void main(){ vec3 c=texture(tLcd,vU).rgb; vec3 V=normalize(uCam-vP),N=normalize(vN); vec3 R=reflect(-V,N); vec3 g=grade(toS(AgX(studio(vP,R,.06)*.05+lamps(vP,R,.05)*.03)))*uGlass; fragColor=vec4(1.-(1.-c)*(1.-g),1.); }`;
export const LW = .160, LH = .0875;
export class Rig {
  constructor(U, J, geo, E, tLea) {
    this.scene = new T.Scene(); this.body = new T.Mesh(geo, new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, tE: { value: E }, tLea: { value: tLea } }, vertexShader: RV, fragmentShader: CORE + RF, side: T.DoubleSide })); this.body.frustumCulled = false; this.scene.add(this.body);
    const m = J.mon; this.M = new T.Matrix4().set(...m.flat()); this.lcd = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, tLcd: { value: null }, uGlass: { value: 1 } }, vertexShader: LV, fragmentShader: CORE + LF })); this.lcd.frustumCulled = false; this.lcd.matrixAutoUpdate = false; this.scene.add(this.lcd); this.size(LW / LH);
    // a strip of gaffer tape on the battery
    const c = new OffscreenCanvas(640, 280), x = c.getContext('2d'); x.fillStyle = '#e9e2d2'; x.fillRect(0, 0, 640, 280); x.fillStyle = '#1b1720'; x.font = '700 112px Caveat'; x.textAlign = 'center'; x.rotate(-.02); x.fillText('CAM 1  wheel', 312, 172); const r = new T.Matrix4().set(...J.rig.flat()); this.tape = new T.Mesh(new T.PlaneGeometry(.076, .033), new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, tT: { value: tex(c, {}) } }, vertexShader: LV, fragmentShader: CORE + `uniform sampler2D tT; in vec2 vU; in vec3 vP,vN; out vec4 fragColor; void main(){ vec3 c=pow(texture(tT,vec2(vU.x,1.-vU.y)).rgb,vec3(2.2))*.42; fragColor=vec4(grade(toS(AgX(c))),1.); }` })); this.tape.matrixAutoUpdate = false; this.tape.matrix.copy(r).multiply(new T.Matrix4().makeTranslation(.002, -.6352, .026)).multiply(new T.Matrix4().makeRotationX(Math.PI / 2)); this.scene.add(this.tape);
  }
  // picture area follows the proportions of the window; the monitor stays as it is
  size(ar) { const w = Math.min(LW * 1.012, LH * ar), h = w / ar; this.w = w; this.h = h; this.L = new T.Matrix4().copy(this.M).multiply(new T.Matrix4().makeTranslation(0, -.0004, -.006)).multiply(new T.Matrix4().makeRotationX(Math.PI / 2)); this.lcd.matrix.copy(this.L).multiply(new T.Matrix4().makeScale(w, h, 1)); this.lcd.matrixWorldNeedsUpdate = true; }
}
