// cards and chips: real thickness, bend and gloss, many at once
import * as T from 'three';
import { CORE, PARTS } from './shade.js';
const inst = (n, k) => { const a = new T.InstancedBufferAttribute(new Float32Array(n * k), k); a.setUsage(T.DynamicDrawUsage); return a; };
const COMMON = `in vec4 iA,iQ,iP; vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);} `;
// ---------------------------------------------------------------- cards
export function cardGeo(n, w, h, r, th = .0004) {   // rounded sheet as rings, so it bends without corners showing
  const O = [], M = 24, g = new T.InstancedBufferGeometry(), V = [], F = [], I = []; for (const [cx, cy, a] of [[w / 2 - r, h / 2 - r, 0], [-(w / 2 - r), h / 2 - r, 90], [-(w / 2 - r), -(h / 2 - r), 180], [w / 2 - r, -(h / 2 - r), 270]]) { for (let i = 0; i <= 8; i++) { const t = (a + 90 * i / 8) * Math.PI / 180; O.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); } }
  // subdivide the straight runs
  const P = []; for (let i = 0; i < O.length; i++) { const a = O[i], b = O[(i + 1) % O.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.max(1, Math.round(l / (h / M))); for (let j = 0; j < k; j++) P.push([a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k]); }
  const N = P.length, R = [0, .2, .4, .6, .8, .93, 1]; const side = f => { const o = V.length / 3; for (const t of R) for (const p of P) { V.push(p[0] * t, p[1] * t, f * th / 2); F.push(f); } for (let k = 0; k < R.length - 1; k++) for (let i = 0; i < N; i++) { const a = o + k * N + i, b = o + k * N + (i + 1) % N, c = a + N, d = b + N; if (f > 0) I.push(a, c, d, a, d, b); else I.push(a, d, c, a, b, d); } }; side(1); side(-1);
  const o = V.length / 3; for (const z of [th / 2, -th / 2]) for (const p of P) { V.push(p[0], p[1], z); F.push(0); } for (let i = 0; i < N; i++) { const a = o + i, b = o + (i + 1) % N, c = a + N, d = b + N; I.push(a, c, d, a, d, b); }
  g.setAttribute('position', new T.Float32BufferAttribute(V, 3)); g.setAttribute('aF', new T.Float32BufferAttribute(F, 1)); g.setIndex(I); g.setAttribute('iA', inst(n, 4)); g.setAttribute('iQ', inst(n, 4)); g.setAttribute('iP', inst(n, 4)); g.setAttribute('iR', inst(n, 4)); g.instanceCount = n; g.hw = w / 2; g.hh = h / 2; return g;
}
const CV = `${COMMON} in float aF; in vec4 iR; uniform vec2 uHalf; out vec3 vP,vN; out vec2 vU; out float vF; flat out vec4 vI; flat out float vId,vJ;
void main(){ vJ=iP.z; vec3 p=position; float s=iA.w; vec2 u=p.xy/uHalf; float b=iP.x,c=iP.y; float z=b*(1.-u.x*u.x)+c*(1.-u.y*u.y); vec3 n=normalize(vec3(2.*b*u.x/uHalf.x,2.*c*u.y/uHalf.y,1.)); p.z+=z; if(aF==0.)n=vec3(normalize(u),0.); else n*=aF; p*=s; vP=qr(iQ,p)+iA.xyz; vN=qr(iQ,n); vU=u*.5+.5; vF=aF; vI=iR; vId=float(gl_InstanceID); gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`;
const CF = PARTS.SHADE + `uniform sampler2D tFace,tBack2; uniform vec2 uGrid,uGridB; flat in float vJ; uniform float uSelf0,uGloss,uStep; in vec3 vP,vN; in vec2 vU; in float vF; flat in vec4 vI; flat in float vId; out vec4 fragColor;
void main(){ vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 alb;
  if(vF>.5){ vec2 g=vec2(mod(vI.x,uGrid.x),floor(vI.x/uGrid.x)); vec2 u=(g+vec2(vU.x,1.-vU.y))/uGrid; vec3 t=texture(tFace,u).rgb; alb=pow(t,vec3(2.2)); }
  else if(vF<-.5){ vec2 g=vec2(mod(vJ,uGridB.x),floor(vJ/uGridB.x)); alb=pow(texture(tBack2,(g+vec2(1.-vU.x,1.-vU.y))/uGridB).rgb,vec3(2.2)); } else alb=vec3(.70,.68,.64);
  // linen finish: tiny air pockets pressed into the stock
  vec2 q=vU*uHalfG*2.; vec2 e=vec2(cos(q.x*7400.)*sin(q.y*7400.),sin(q.x*7400.)*cos(q.y*7400.)); float far=smoothstep(1.9,.7,max(fwidth(q.x),fwidth(q.y))*7400.); vec3 Tn=normalize(cross(vec3(0.,1.,0.01),N)),B=cross(N,Tn); vec3 Nn=abs(vF)>.5?normalize(N+(Tn*e.x+B*e.y)*.018*far):N;
  float self=vI.y>=0.?vI.y:-9.; vec3 E=lit(vP,N,self)+ambient(N)*1.2; E*=nearDark(vP.xy,vP.z,self); if(uStep>0.){float k=vF>0.?vU.x:1.-vU.x;E*=mix(1.,1.-.62*smoothstep(uStep*.45,uStep,k)*(1.-smoothstep(uStep,uStep*1.02,k)),vI.z);}   // the next card in the fan keeps light from the edge it covers
  // stacked neighbours keep light from the covered edge
  vec3 c=alb*E*1.02; vec3 R=reflect(-V,Nn); float F=fresnel(.045,dot(Nn,V))*uGloss; c=c*(1.-F)+F*(studio(vP,R,.14)+max(lamps(vP,R,.055),ggx(vP,Nn,V,.24)*.9)*(R.z>0.?1.:0.)); c+=alb*vI.w; OUTPUT(c,alb,E); }`;
export function cardMat(U, X, def = {}, side = T.FrontSide) {
  return new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, uHalf: { value: X.half }, uHalfG: { value: X.half }, tFace: { value: X.face }, tBack2: { value: X.back }, uGrid: { value: X.grid }, uGridB: { value: X.gridB || new T.Vector2(1, 1) }, uSelf0: { value: 0 }, uStep: { value: X.step || 0 }, uGloss: { value: X.gloss ?? 1 } }, defines: def, vertexShader: CV, fragmentShader: CORE + 'uniform vec2 uHalfG;\n' + CF, side });
}
export class Cards {
  constructor(U, n, w, h, r, X) { this.n = n; this.w = w; this.h = h; this.g = cardGeo(n, w, h, r, X.th); this.mesh = new T.Mesh(this.g, cardMat(U, { ...X, half: new T.Vector2(w / 2, h / 2) })); this.mesh.frustumCulled = false; this.q = new T.Quaternion(); }
  set(i, x, y, z, s, q, b = 0, c = 0, face = i, self = -1, dark = 0, glow = 0, back = 0) { const g = this.g.attributes; g.iA.setXYZW(i, x, y, z, s); g.iQ.setXYZW(i, q.x, q.y, q.z, q.w); g.iP.setXYZW(i, b, c, back, 0); g.iR.setXYZW(i, face, self, dark, glow); }
  push() { const g = this.g.attributes; g.iA.needsUpdate = g.iQ.needsUpdate = g.iP.needsUpdate = g.iR.needsUpdate = true; }
}
// ---------------------------------------------------------------- chips, 39 mm
export const CHIP_R = .0195, CHIP_H = .0034;
function chipGeo(n) {
  const p = [[0, .5], [.40, .5], [.405, .485], [.62, .485], [.625, .5], [.93, .5], [.965, .47], [.988, .40], [1, .28], [1, -.28], [.988, -.40], [.965, -.47], [.93, -.5], [.625, -.5], [.62, -.485], [.405, -.485], [.40, -.5], [0, -.5]].map(a => [a[0] * CHIP_R, a[1] * CHIP_H]), W = 96, V = [], N = [], I = [];
  for (let i = 0; i < p.length; i++) { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)]; let nx = b[1] - a[1], nz = -(b[0] - a[0]); const l = Math.hypot(nx, nz) || 1; nx /= -l; nz /= -l; for (let j = 0; j <= W; j++) { const t = j / W * Math.PI * 2; V.push(p[i][0] * Math.cos(t), p[i][0] * Math.sin(t), p[i][1]); N.push(nx * Math.cos(t), nx * Math.sin(t), nz); if (i < p.length - 1 && j < W) { const q = i * (W + 1) + j; I.push(q, q + W + 1, q + W + 2, q, q + W + 2, q + 1); } } }
  const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(V, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setIndex(I); g.setAttribute('iA', inst(n, 4)); g.setAttribute('iQ', inst(n, 4)); g.setAttribute('iP', inst(n, 4)); g.instanceCount = n; return g;
}
const PV = `${COMMON} out vec3 vP,vN,vL; flat out vec4 vI; void main(){ vL=position; vP=qr(iQ,position*iA.w)+iA.xyz; vN=qr(iQ,normal); vI=iP; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`;
const PF = PARTS.SHADE + `uniform sampler2D tInlay; uniform vec3 uCh[27]; in vec3 vP,vN,vL; flat in vec4 vI; out vec4 fragColor;
float dia(vec2 p,float s){p=abs(p);return (p.x+p.y)-s;}
void main(){ vec3 N=normalize(vN),V=normalize(uCam-vP); float r=length(vL.xy)/${CHIP_R.toFixed(4)},a=atan(vL.y,vL.x); float top=step(.44*${CHIP_H.toFixed(4)},abs(vL.z)); int k=int(vI.x)*3; vec3 A=uCh[k],B=uCh[k+1],C=uCh[k+2];
  float px=fwidth(r)+1e-5; float n=mod(a/TAU*8.+.5,1.)-.5; float ap=fwidth(a)/TAU*8.+1e-5; if(ap>.5)ap=.02; float w=abs(n)*r; vec3 col=A; float ins=smoothstep(.150+ap,.150-ap,abs(n))*smoothstep(.655-px,.655+px,r);        // eight moulded inserts run through to the edge
  float ins2=smoothstep(.052+ap,.052-ap,abs(n))*smoothstep(.655-px,.655+px,r); col=mix(col,B,ins); col=mix(col,C,ins2);
  float g=fbm(vL.xy*1900.+vI.y*7.)*.5+vnoise(vL.xy*5200.+vI.y)*.5; col*=.90+.2*g; vec3 n2=N; float rough=.46;
  if(top>.5){ // pressed ring of diamonds, then the printed inlay under its film
    float rd=(r-.80)/.085; float an=(mod(a/TAU*32.,1.)-.5)*2.2; float d=dia(vec2(an,rd),1.); float h=smoothstep(-.22,.02,d)*step(abs(rd),1.6); vec2 gd=vec2(dFdx(h),dFdy(h)); vec3 dx=dFdx(vP),dy=dFdy(vP); vec3 gr=(cross(dy,N)*gd.x+cross(N,dx)*gd.y)/max(abs(dot(dx,cross(dy,N))),1e-12); n2=normalize(N-gr*.00016*sign(1.)); col*=1.-.20*(1.-h)*step(abs(rd),1.2);
    if(r<.615&&vI.x>3.5){ col=A*(.82+.36*vnoise(vL.xy*2600.))*.95; col=mix(col,B,smoothstep(.022+px,.022-px,abs(r-.54))); rough=.7; } else if(r<.615){ vec2 u=vL.xy/${CHIP_R.toFixed(4)}/.615*.5+.5; float row=vI.x; vec2 t=vec2((row+(vL.z>0.?u.x:1.-u.x))/4.,1.-u.y); vec4 q=texture(tInlay,t); col=pow(q.rgb,vec3(2.2)); rough=.20; } }
  float self=vI.w; vec3 E=lit(vP,N,self)+ambient(N)*1.2; E*=mix(1.,vI.z,smoothstep(.3,-.2,N.z)); float under=N.z<.5?smoothstep(0.,.010,vP.z)*.45+.55:1.; E*=under; vec3 c=col*E; vec3 R=reflect(-V,n2); float F=fresnel(.045,dot(n2,V)); c=c*(1.-F)+F*(studio(vP,R,rough)+ggx(vP,n2,V,rough)+(rough<.3?lamps(vP,R,.05):vec3(0.))*(R.z>0.?1.:0.)); OUTPUT(c,col,E); }`;
export class Chips {
  constructor(U, n, tInlay, cols) { this.n = n; this.g = chipGeo(n); this.mesh = new T.Mesh(this.g, new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, tInlay: { value: tInlay }, uCh: { value: cols } }, vertexShader: PV, fragmentShader: CORE + PF })); this.mesh.frustumCulled = false; for (let i = 0; i < n; i++) this.set(i, 0, 0, 0, 0, { x: 0, y: 0, z: 0, w: 1 }, 0); }
  set(i, x, y, z, s, q, kind, seed = i, ao = 1, self = -9) { const g = this.g.attributes; g.iA.setXYZW(i, x, y, z, s); g.iQ.setXYZW(i, q.x, q.y, q.z, q.w); g.iP.setXYZW(i, kind, seed, ao, self); }
  push() { const g = this.g.attributes; g.iA.needsUpdate = g.iQ.needsUpdate = g.iP.needsUpdate = true; }
}
