// cards and chips: real thickness, bend and gloss, many at once
import * as T from 'three';
import { CORE, PARTS } from './shade.js';
const inst = (n, k) => { const a = new T.InstancedBufferAttribute(new Float32Array(n * k), k); a.setUsage(T.DynamicDrawUsage); return a; };
const COMMON = `in vec4 iA,iQ,iP; vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);} `;
// ---------------------------------------------------------------- cards
// a rounded sheet. It only ever bends across, so the detail goes that way: k upright columns between the corners, one for a card that lies flat.
// The corners are fans: thin upright slivers all along the edge would make the graphics chip work twice in exactly the part of a fanned card that shows
export function cardGeo(n, w, h, r, th = .0004, k = Math.max(4, Math.round((w - 2 * r) / (h / 16)))) {
  const g = new T.InstancedBufferGeometry(), V = [], F = [], I = [], a = w / 2 - r, b = h / 2 - r, C = 8, X = [-w / 2]; for (let j = 0; j <= k; j++) X.push(-a + 2 * a * j / k); X.push(w / 2);
  for (const f of [1, -1]) {
    const at = (x, y) => (V.push(x, y, f * th / 2), F.push(f), V.length / 3 - 1), tri = (p, q, s) => f > 0 ? I.push(p, q, s) : I.push(p, s, q);
    const lo = X.map(x => at(x, -b)), hi = X.map(x => at(x, b)), dn = X.slice(1, -1).map(x => at(x, -h / 2)), up = X.slice(1, -1).map(x => at(x, h / 2)); for (let j = 0; j < X.length - 1; j++) { tri(lo[j], lo[j + 1], hi[j + 1]); tri(lo[j], hi[j + 1], hi[j]); }
    for (let j = 0; j < k; j++) { tri(dn[j], dn[j + 1], lo[j + 2]); tri(dn[j], lo[j + 2], lo[j + 1]); tri(hi[j + 1], hi[j + 2], up[j + 1]); tri(hi[j + 1], up[j + 1], up[j]); }
    for (const [c, p, q, x, y, t] of [[hi[k + 1], hi[k + 2], up[k], a, b, 0], [hi[1], up[0], hi[0], -a, b, 1], [lo[1], lo[0], dn[0], -a, -b, 2], [lo[k + 1], dn[k], lo[k + 2], a, -b, 3]]) { let l = p; for (let i = 1; i <= C; i++) { const u = (t + i / C) * Math.PI / 2, m = i < C ? at(x + r * Math.cos(u), y + r * Math.sin(u)) : q; tri(c, l, m); l = m; } }
  }
  const P = []; for (const [x, y, t] of [[a, b, 0], [-a, b, 1], [-a, -b, 2], [a, -b, 3]]) { for (let i = 0; i <= C; i++) { const u = (t + i / C) * Math.PI / 2; P.push([x + r * Math.cos(u), y + r * Math.sin(u)]); } if (t === 0) for (let j = k - 1; j > 0; j--) P.push([X[j + 1], h / 2]); if (t === 2) for (let j = 1; j < k; j++) P.push([X[j + 1], -h / 2]); }
  const N = P.length, o = V.length / 3; for (const z of [th / 2, -th / 2]) for (const p of P) { V.push(p[0], p[1], z); F.push(0); } for (let i = 0; i < N; i++) { const a = o + i, b = o + (i + 1) % N, c = a + N, d = b + N; I.push(a, c, d, a, d, b); }
  g.setAttribute('position', new T.Float32BufferAttribute(V, 3)); g.setAttribute('aF', new T.Float32BufferAttribute(F, 1)); g.setIndex(I); g.setAttribute('iA', inst(n, 4)); g.setAttribute('iQ', inst(n, 4)); g.setAttribute('iP', inst(n, 4)); g.setAttribute('iR', inst(n, 4)); g.instanceCount = n; g.hw = w / 2; g.hh = h / 2; return g;
}
const CV = `${COMMON} in float aF; in vec4 iR; uniform vec2 uHalf; out vec3 vP,vN; out vec2 vU; out float vF; flat out vec4 vI; flat out float vId,vJ;
void main(){ vJ=iP.z; vec3 p=position; float s=iA.w; vec2 u=p.xy/uHalf; float b=iP.x,c=iP.y; float z=b*(1.-u.x*u.x)+c*(1.-u.y*u.y); vec3 n=normalize(vec3(2.*b*u.x/uHalf.x,2.*c*u.y/uHalf.y,1.)); p.z+=z; if(aF==0.)n=vec3(normalize(u),0.); else n*=aF; p*=s; vP=qr(iQ,p)+iA.xyz; vN=qr(iQ,n); vU=u*.5+.5; vF=aF; vI=iR; vId=iP.w; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`;
const CF = PARTS.SHADE + `uniform sampler2D tFace,tBack2; uniform vec2 uGrid,uGridB; flat in float vJ; uniform float uSelf0,uGloss,uStep; in vec3 vP,vN; in vec2 vU; in float vF; flat in vec4 vI; flat in float vId; out vec4 fragColor;
#ifdef PAL
uniform vec3 uPB[7],uPF[7];   // ground and ink
#endif
void main(){ GATHER vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 alb;
  if(vF>.5){ vec2 g=vec2(mod(vI.x,uGrid.x),floor(vI.x/uGrid.x)); vec2 u=(g+vec2(vU.x,1.-vU.y))/uGrid;
#ifdef PAL
    int pi=int(mod(floor(vI.x+.5)*5.+floor((vI.x+.5)/23.)*2.,7.)); vec3 t=mix(uPB[pi],uPF[pi],texture(tFace,u).r);
#else
    vec3 t=texture(tFace,u).rgb;
#endif
    alb=pow(t,vec3(2.2)); }
  else if(vF<-.5){ vec2 g=vec2(mod(vJ,uGridB.x),floor(vJ/uGridB.x)); alb=pow(texture(tBack2,(g+vec2(1.-vU.x,1.-vU.y))/uGridB).rgb,vec3(2.2)); } else alb=vec3(.70,.68,.64);
  vec2 q=(vU*2.-1.)*uHalfG; vec3 Tn=normalize(cross(vec3(0.,1.,0.01),N)),B=cross(N,Tn); vec2 e=vec2(0.); float op=1.,rg=.24,haze=0.; vec4 we=texture(tWear,q*5.+vId*vec2(.37,.61)+(vF<0.?.5:0.)); vec2 ws=sl(we); float hair=sat(length(ws)*2.4),grease=smoothstep(.02,.45,we.b);
  if(abs(vF)>.5){
#if STOCK==0      // linen finish: the stock is pressed with a woven roller, one thread over, one under
    vec2 k=q*2000.,i=floor(k),f=k-i-.5; float far=smoothstep(.62,.22,max(fwidth(k.x),fwidth(k.y))),up=mod(i.x+i.y,2.); vec2 w=sin(f*TAU); e=(up<.5?w*vec2(1.,.42):w*vec2(.42,.86))*.062*far; vec2 ff=abs(f)*2.; float m=max(ff.x,ff.y); op=1.-(.13*m*m*m*m)*far; e+=ws*.012; rg=.23+.05*grease; haze=.010+.010*hair+.018*grease;
#elif STOCK==1    // pearl photo paper
    vec4 pw=texture(tPow,q/.0135); e=sl(pw)*.085+ws*.010; rg=.21; haze=.010+.010*hair+.018*grease;
#else             // heavy cotton paper, no coating at all
    vec4 pw=texture(tPow,q/.019+vId*.37),su=texture(tSue,q/.052+vId*.21); e=sl(pw)*.17+sl(su)*.055; op=mix(.80,1.,pw.a)*(.955+.075*su.b); rg=.46; haze=.016;
#endif
    // corners and edges go first
    vec2 ed=uHalfG-abs(q); float dg=min(ed.x,ed.y); float wr=smoothstep(.0013,.0,dg)*(.35+.65*smoothstep(.40,.62,vnoise(q*900.+vId*7.))); alb=mix(alb,alb*.80+vec3(.050,.046,.040),wr*.55*float(STOCK<2)); }
  vec3 Nn=normalize(N+Tn*e.x+B*e.y);
  float self=vI.y>=0.?vI.y:-9.; vec3 E=lit(vP,normalize(N+(Tn*e.x+B*e.y)*1.4),self)+ambient(N)*1.2; E*=nearDark(vP.xy,vP.z,self)*op; if(uStep>0.){float k=vU.x;E*=mix(1.,1.-.62*smoothstep(uStep*.45,uStep,k)*(1.-smoothstep(uStep,uStep*1.02,k)),vI.z);}   // the next card in the fan keeps light from the edge it covers
  // stacked neighbours keep light from the covered edge
  vec3 c=alb*E*1.02; vec3 R=reflect(-V,Nn); float F=fresnel(.045,dot(Nn,V))*uGloss; c=c*(1.-F)+F*(studio(vP,R,.14)+max(lamps(vP,R,.055),ggx(vP,Nn,V,rg)*.95)*(R.z>0.?1.:0.))*(1.-.22*grease); c+=haze*soft(vP,normalize(Nn+(Tn*ws.x+B*ws.y)*.06),V,.36)*(N.z>0.?1.:0.); c+=alb*vI.w; OUTPUT(c,alb,E); }`;
const rgb = q => new T.Vector3(...[1, 3, 5].map(i => parseInt(q.slice(i, i + 2), 16) / 255));
export function cardMat(U, X, def = {}, side = T.FrontSide) {
  return new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, uHalf: { value: X.half }, uHalfG: { value: X.half }, tFace: { value: X.face }, tBack2: { value: X.back }, uGrid: { value: X.grid }, uGridB: { value: X.gridB || new T.Vector2(1, 1) }, uSelf0: { value: 0 }, uStep: { value: X.step || 0 }, uGloss: { value: X.gloss ?? 1 }, ...(X.pal ? { uPB: { value: X.pal.map(p => rgb(p[0])) }, uPF: { value: X.pal.map(p => rgb(p[1])) } } : {}) }, defines: { STOCK: X.stock || 0, ...(X.pal ? { PAL: 1 } : {}), ...def }, vertexShader: CV, fragmentShader: CORE + 'uniform vec2 uHalfG;\n' + CF, side });
}
export class Cards {
  // bent cards and flat ones are two models of the same sheet
  constructor(U, n, w, h, r, X) { this.n = n; this.w = w; this.h = h; const m = cardMat(U, { ...X, half: new T.Vector2(w / 2, h / 2) }); this.g = [cardGeo(n, w, h, r, X.th), cardGeo(n, w, h, r, X.th, 1)]; [this.mesh, this.flat] = this.g.map(g => { const o = new T.Mesh(g, m); o.frustumCulled = false; return o; }); this.mesh.add(this.flat); this.st = new Float32Array(n * 16); this.ids = [[], []]; }
  set(i, x, y, z, s, q, b = 0, c = 0, face = i, self = -1, dark = 0, glow = 0, back = 0) { const a = this.st, k = i * 16; a[k] = x; a[k + 1] = y; a[k + 2] = z; a[k + 3] = s; a[k + 4] = q.x; a[k + 5] = q.y; a[k + 6] = q.z; a[k + 7] = q.w; a[k + 8] = b; a[k + 9] = c; a[k + 10] = back; a[k + 11] = i; a[k + 12] = face; a[k + 13] = self; a[k + 14] = dark; a[k + 15] = glow; }
  // only those there are; with keys, what lies on top goes first, so the covered part of the next card is never worked out
  push(key) {
    const a = this.st, D = this.ids; D[0].length = D[1].length = 0; for (let i = 0; i < this.n; i++) if (a[i * 16 + 3] !== 0) D[Math.abs(a[i * 16 + 8]) + Math.abs(a[i * 16 + 9]) > 1e-6 ? 0 : 1].push(i);
    for (let m = 0; m < 2; m++) { const G = this.g[m], g = G.attributes, A = [g.iA, g.iQ, g.iP, g.iR], L = D[m]; G.instanceCount = L.length; if (!L.length) continue; if (key) L.sort((p, q) => key[q] - key[p]); L.forEach((i, k) => { for (let f = 0; f < 4; f++) { const o = A[f].array; for (let c = 0; c < 4; c++) o[k * 4 + c] = a[i * 16 + f * 4 + c]; } }); for (const t of A) { t.clearUpdateRanges(); t.addUpdateRange(0, L.length * 4); t.needsUpdate = true; } }
    if (!D[0].length && !D[1].length) this.mesh.visible = false;
  }
}
// ---------------------------------------------------------------- chips, 39 mm
export const CHIP_R = .0195, CHIP_H = .0034;
function chipGeo(n) {
  const p = [[0, .5], [.40, .5], [.405, .485], [.62, .485], [.625, .5], [.93, .5], [.965, .47], [.988, .40], [1, .28], [1, -.28], [.988, -.40], [.965, -.47], [.93, -.5], [.625, -.5], [.62, -.485], [.405, -.485], [.40, -.5], [0, -.5]].map(a => [a[0] * CHIP_R, a[1] * CHIP_H]), W = 64, V = [], N = [], I = [];
  for (let i = 0; i < p.length; i++) { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)]; let nx = b[1] - a[1], nz = -(b[0] - a[0]); const l = Math.hypot(nx, nz) || 1; nx /= -l; nz /= -l; for (let j = 0; j <= W; j++) { const t = j / W * Math.PI * 2; V.push(p[i][0] * Math.cos(t), p[i][0] * Math.sin(t), p[i][1]); N.push(nx * Math.cos(t), nx * Math.sin(t), nz); if (i < p.length - 1 && j < W) { const q = i * (W + 1) + j; I.push(q, q + W + 1, q + W + 2, q, q + W + 2, q + 1); } } }
  const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(V, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setIndex(I); g.setAttribute('iA', inst(n, 4)); g.setAttribute('iQ', inst(n, 4)); g.setAttribute('iP', inst(n, 4)); g.instanceCount = n; return g;
}
const PV = `${COMMON} out vec3 vP,vN,vL; flat out vec4 vI; void main(){ vL=position; vP=qr(iQ,position*iA.w)+iA.xyz; vN=qr(iQ,normal); vI=iP; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`;
const PF = PARTS.SHADE + `uniform sampler2D tInlay,tChip; uniform vec3 uCh[27]; in vec3 vP,vN,vL; flat in vec4 vI; out vec4 fragColor;
void main(){ GATHER vec3 N=normalize(vN),V=normalize(uCam-vP); float r=length(vL.xy)/${CHIP_R.toFixed(4)},a=atan(vL.y,vL.x); float top=step(.44*${CHIP_H.toFixed(4)},abs(vL.z)); int k=int(vI.x)*3; vec3 A=uCh[k],B=uCh[k+1],C=uCh[k+2];
  // moulded clay: grain, pits, knocks, a ring of suits standing proud of it
  vec2 cq=vL.xy/.040+.5; float ca=cos(vI.y*2.4),sa=sin(vI.y*2.4); vec4 re=top>.5?texture(tChip,cq):texture(tPow,vec2(a*.0195,vL.z)/.022+vI.y*.37); vec2 rs=sl(re); vec4 gr=texture(tPow,(top>.5?vL.xy:vec2(a*.0195,vL.z))/.0175+vI.y*vec2(.37,.61)); vec2 gs=sl(gr); vec4 we=texture(tWear,vec2(ca*vL.x-sa*vL.y,sa*vL.x+ca*vL.y)*6.+vI.y*vec2(.29,.53)); vec2 ws=sl(we);
  float jig=(vnoise(vL.xy*480.+vI.y*3.)-.5)*.013+(vnoise(vL.xy*1500.+vI.y*5.)-.5)*.005; float px=fwidth(r)+1e-5; float n=mod(a/TAU*8.+.5,1.)-.5; float ap=fwidth(a)/TAU*8.+1e-5; if(ap>.5)ap=.02; vec3 col=A; float ins=smoothstep(.150+ap,.150-ap,abs(n)+jig)*smoothstep(.655-px,.655+px,r);        // eight moulded inserts run through to the edge
  float ins2=smoothstep(.052+ap,.052-ap,abs(n)+jig*.8)*smoothstep(.655-px,.655+px,r); col=mix(col,B,ins); col=mix(col,C,ins2); float seam=(bell((abs(n)-.150+jig)/.010)+bell((abs(n)-.052+jig*.8)/.010))*smoothstep(.655-px,.655+px,r)*smoothstep(.02,.008,ap);
  float g=fbm(vL.xy*520.+vI.y*7.); col*=(.80+.40*gr.b)*(.90+.20*g)*(1.-.22*seam); vec3 Tn=normalize(cross(vec3(0.,1.,.01),N)),Bn=cross(N,Tn); if(top<.5){Tn=normalize(cross(vec3(0.,0.,1.),N));Bn=cross(N,Tn);} vec2 e=gs*.17; float rough=.44+.10*gr.b,op=mix(.70,1.,gr.a),film=0.;
  float rim=smoothstep(.915,.985,r)*smoothstep(.36,.62,vnoise(vL.xy*620.+vL.z*2100.+vI.y)); col=mix(col,col*.72+vec3(.050,.046,.043),rim*.60);
  if(top>.5){ e+=rs*.95; op*=mix(.40,1.,re.a); col*=.86+.24*smoothstep(.55,.95,re.b);
    if(r<.615&&vI.x>3.5){ vec4 cl=texture(tCl,vL.xy*15.); vec3 cc=A*(.66+.60*cl.b)*mix(.35,1.,cl.a); float rg=smoothstep(.022+px,.022-px,abs(r-.54)); vec4 fo=texture(tFoil,vL.xy*60.); col=mix(cc,B*(.80+.35*fo.b),rg); e=mix(sl(cl)*.85,sl(fo)*.30,rg); op=1.; rough=mix(.75,.30,rg); }
    else if(r<.615){ vec2 u=vL.xy/${CHIP_R.toFixed(4)}/.615*.5+.5; float row=vI.x; vec2 t=vec2((row+(vL.z>0.?u.x:1.-u.x))/4.,1.-u.y); vec4 q=texture(tInlay,t); col=pow(q.rgb,vec3(2.2))*(.95+.08*gr.b); rough=.20+.07*smoothstep(.02,.4,we.b); film=1.; vec2 lk=vL.xy*3400.; e=vec2(cos(lk.x)*sin(lk.y),sin(lk.x)*cos(lk.y))*.045*smoothstep(1.9,.7,max(fwidth(lk.x),fwidth(lk.y)))+rs*.25; op=1.; } }
  e+=ws*.045; vec3 n2=normalize(N+Tn*e.x+Bn*e.y);
  float self=vI.w; vec3 E=lit(vP,normalize(N+(Tn*e.x+Bn*e.y)*.85),self)+ambient(N)*1.2; E*=mix(1.,vI.z,smoothstep(.3,-.2,N.z))*op; float under=N.z<.5?smoothstep(0.,.010,vP.z)*.45+.55:1.; E*=under; vec3 c=col*E; vec3 R=reflect(-V,n2); float F=fresnel(.045,dot(n2,V)); c=c*(1.-F)+F*(studio(vP,R,rough)+ggx(vP,n2,V,rough)+(film>.5?lamps(vP,R,.05):vec3(0.))*(R.z>0.?1.:0.))*op; c+=(.012+.030*sat(length(ws)*2.4))*soft(vP,n2,V,.40)*step(0.,N.z); OUTPUT(c,col,E); }`;
export class Chips {
  constructor(U, n, tInlay, cols) { this.n = n; this.g = chipGeo(n); this.mesh = new T.Mesh(this.g, new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: { ...U, tInlay: { value: tInlay }, uCh: { value: cols } }, vertexShader: PV, fragmentShader: CORE + PF })); this.mesh.frustumCulled = false; for (let i = 0; i < n; i++) this.set(i, 0, 0, 0, 0, { x: 0, y: 0, z: 0, w: 1 }, 0); }
  set(i, x, y, z, s, q, kind, seed = i, ao = 1, self = -9) { const g = this.g.attributes; g.iA.setXYZW(i, x, y, z, s); g.iQ.setXYZW(i, q.x, q.y, q.z, q.w); g.iP.setXYZW(i, kind, seed, ao, self); }
  // only as many as there are
  push(n) { const g = this.g.attributes; this.g.instanceCount = n; this.mesh.visible = n > 0; for (const k of ['iA', 'iQ', 'iP']) { const a = g[k]; a.clearUpdateRanges(); a.addUpdateRange(0, n * 4); a.needsUpdate = true; } }
}
