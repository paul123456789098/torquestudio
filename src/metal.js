// One physically based shader for everything struck, blued, brushed or enamelled.
// Finishes are written in object space, so they stay sharp at any distance and need no UVs.
import { DataTexture, RedFormat, RepeatWrapping, LinearMipmapLinearFilter, LinearFilter, ShaderMaterial, GLSL3, Vector3, Vector4, Color, Matrix3, FrontSide, DoubleSide } from 'three';

const TONE = /* glsl */`
vec3 agxFit(vec3 x){ vec3 x2=x*x; vec3 x4=x2*x2; return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; }
vec3 agx(vec3 c){
  const mat3 S2R=mat3(vec3(.6274,.0691,.0164),vec3(.3293,.9195,.0880),vec3(.0433,.0113,.8956));
  const mat3 R2S=mat3(vec3(1.6605,-.1246,-.0182),vec3(-.5876,1.1329,-.1006),vec3(-.0728,-.0083,1.1187));
  const mat3 I=mat3(vec3(.856627153315983,.137318972929847,.11189821299995),vec3(.0951212405381588,.761241990602591,.0767994186031903),vec3(.0482516061458583,.101439036467562,.811302368396859));
  const mat3 O=mat3(vec3(1.1271005818144368,-.1413297634984383,-.14132976349843826),vec3(-.11060664309660323,1.157823702216272,-.11060664309660294),vec3(-.016493938717834573,-.016493938717834257,1.2519364065950405));
  c=I*(S2R*c); c=log2(max(c,1e-10)); c=clamp((c+12.47393)/16.5,0.,1.); c=agxFit(c);
  // a touch more body than the neutral curve: silver needs its blacks
  float l=dot(c,vec3(.2126,.7152,.0722)); c=pow(max(c,0.),vec3(uPunch.x)); l=dot(c,vec3(.2126,.7152,.0722)); c=max(l+uPunch.y*(c-l),0.);
  c=O*c; c=pow(max(vec3(0.),c),vec3(2.2)); return clamp(R2S*c,0.,1.);
}
vec3 srgb(vec3 c){ return mix(1.055*pow(max(c,0.),vec3(1./2.4))-.055,12.92*c,step(c,vec3(.0031308))); }`;

const VERT = /* glsl */`
in vec4 color;
#ifdef QUILL
uniform vec4 uQR[7]; uniform float uQB[7];
#endif
#ifdef USE_INSTANCING
#endif
#ifdef SPRING
uniform float uPhi;
#endif
out vec3 vO; out vec3 vNO; out vec3 vW; out vec3 vN; out vec4 vC; out vec3 vTx; out vec3 vTy; out vec3 vTz;
#ifdef INST_DATA
in vec4 aInst; out vec4 vInst;
#endif
void main(){
  vec3 p=position; vec3 n=normal;
  #ifdef SPRING
  { float r=length(p.xy); float k=clamp((r-.036)/.114,0.,1.); float a=uPhi*(1.-k); float c=cos(a),s=sin(a); mat2 R2=mat2(c,s,-s,c); p.xy=R2*p.xy*(1.+uPhi*.035*sin(k*3.1416)); n.xy=R2*n.xy; }
  #endif
  mat4 M=modelMatrix;
  #ifdef USE_INSTANCING
  M=modelMatrix*instanceMatrix;
  #endif
  #ifdef INST_DATA
  vInst=aInst;
  #endif
  vO=p; vNO=n; vC=color;
  #ifdef QUILL
  { int id=int(color.b*8.+.5); if(id<7){ vec4 q=uQR[id]; float a=uQB[id]*smoothstep(0.,.13,color.g), c=cos(a), k=sin(a); vec2 d=p.xy-q.xy; float s=dot(d,q.zw), m=dot(n.xy,q.zw); p=vec3(p.xy+q.zw*(s*c-p.z*k-s),p.z*c+s*k); n=vec3(n.xy+q.zw*(m*c-n.z*k-m),n.z*c+m*k); } }
  #endif
  vec4 w=M*vec4(p,1.); vW=w.xyz; mat3 R=mat3(M); vN=normalize(R*n); vTx=normalize(R[0]); vTy=normalize(R[1]); vTz=normalize(R[2]);
  gl_Position=projectionMatrix*viewMatrix*w;
}`;

const FRAG = /* glsl */`
precision highp float; precision highp samplerCube;
uniform samplerCube uEnv; uniform float uEnvLod; uniform mat3 uEnvRot; uniform float uExpo; uniform vec2 uPunch; uniform float uEyeK; uniform vec4 uSpot; uniform vec3 uSpotC; uniform vec4 uGem[8];
uniform sampler2D tMicro; uniform vec3 uBase; uniform vec3 uBase2; uniform float uRough; uniform float uFan; uniform float uGrain; uniform vec3 uPitch; uniform float uSmudge; uniform vec3 uInner; uniform float uCoat; uniform float uAO; uniform float uFade;
#if defined(FACE_AO) || FINISH==11
uniform sampler2D tFace;
#endif
in vec3 vO; in vec3 vNO; in vec3 vW; in vec3 vN; in vec4 vC; in vec3 vTx; in vec3 vTy; in vec3 vTz;
#ifdef INST_DATA
in vec4 vInst;
#endif
layout(location=0) out vec4 outColor;
${TONE}
// 1D brushing line baked with its mips: octaves disappear by themselves when they fall under a pixel
uniform sampler2D tGrain;
float grain(float x,float f0){ return (texture(tGrain,vec2(x*f0*(1./128.),.5)).r-.5)*2.; }
vec3 env(vec3 d,float r){ r=clamp(r,0.,1.); return textureLod(uEnv,vec3(d.x,d.z,-d.y),uEnvLod*r*(2.-r)).rgb; }
mat3 frame(){ return mat3(vTx,vTy,vTz); }
void main(){
  vec3 N=normalize(vN); if(!gl_FrontFacing) N=-N; vec3 V=normalize(cameraPosition-vW); vec3 Ve=normalize(cameraPosition*uEyeK-vW); mat3 F=frame();
  vec3 nO=normalize(vNO); vec2 p=vO.xy; float rough=uRough; vec3 base=uBase; float ao=mix(1.,vC.r,uAO);
  #ifdef FACE_AO
  vec2 fuv=vec2(p.x*.5+.5,.5-p.y*.5); ao=texture(tFace,fuv).r;
  #endif
  // curvature of the smooth normal widens the lobe: no sparkle on thin edges
  vec3 dn=max(abs(dFdx(N)),abs(dFdy(N))); float geo=max(max(dn.x,dn.y),dn.z);
  bool flatTop=abs(nO.z)>.75;
  // ---- micro surface: hairlines, wipe marks, prints ----
  vec2 uv=flatTop?p:vec2(atan(p.y,p.x)*max(length(p),.05),vO.z*1.);
  #ifdef INST_DATA
  uv+=vInst.xy*7.31;
  #endif
  #if MICRO==1
  vec4 mA=texture(tMicro,uv*1.35), mB=texture(tMicro,uv.yx*3.7+.37);
  #else
  const vec4 mA=vec4(.5,.5,.3,.5), mB=vec4(.5);
  #endif
  vec2 hair=(mA.rg-.5)*1.0+(mB.rg-.5)*.7; float smudge=mA.b; float fine=mB.a;
  vec3 T=vec3(0.); float fan=0.; vec3 Np=N;
  vec3 e1=F[0], e2=F[1];
  #if FINISH==1   // sunray: lines run out from the centre
    { float a=atan(p.y,p.x); vec2 er=normalize(p+1e-5); vec2 et=vec2(-er.y,er.x); float g=grain(a,uPitch.x)+.6*grain(a+length(p)*.03,uPitch.x*3.1); T=F*vec3(et,0.); fan=uFan; Np=normalize(N+T*g*uGrain); rough+=.05*g*uGrain; }
  #elif FINISH==10 // snailing: spiral sunbursts of a winding wheel
    { float r=length(p); float a=atan(p.y,p.x)+r*9.; vec2 er=normalize(p+1e-5), et=vec2(-er.y,er.x); vec2 d=normalize(et+er*r*9.*.55); float g=grain(a,uPitch.x)+.5*grain(a,uPitch.x*.21); T=F*vec3(d,0.); fan=uFan; Np=normalize(N+T*g*uGrain); }
  #elif FINISH==2 // turned: lines run round the centre
    { float r=length(p); vec2 er=normalize(p+1e-5); float g=grain(r,uPitch.x); T=F*vec3(er,0.); fan=uFan; Np=normalize(N+T*g*uGrain); }
  #elif FINISH==3 // Geneva stripes
    { vec2 q=vec2(p.x*uPitch.y-p.y*uPitch.z,p.x*uPitch.z+p.y*uPitch.y); float s=q.y*uPitch.x; float u=fract(s)*2.-1.; float id=floor(s); float ang=u*1.05; vec2 lineDir=vec2(cos(ang),sin(ang)); vec2 nd=vec2(-lineDir.y,lineDir.x);
      vec2 nw=vec2(nd.x*uPitch.y+nd.y*uPitch.z,-nd.x*uPitch.z+nd.y*uPitch.y); float arc=q.x-sqrt(max(0.,1.21-u*u))/uPitch.x*.55; float g=grain(arc,170.)+.3*grain(arc+id*3.,60.); float e=1.-smoothstep(.0,.09,1.-abs(u));
      T=F*vec3(nw,0.); fan=uFan; vec2 yd=vec2(uPitch.z,uPitch.y); Np=normalize(N+T*g*uGrain+F*vec3(yd,0.)*(u*.10+sign(u)*e*.16)); }
  #elif FINISH==4 // perlage: overlapping spots, last one wins
    { float P=uPitch.x; vec2 q=p*P; vec2 best=vec2(0.); float bk=-1e9; for(int j=-1;j<=2;j++)for(int i=-1;i<=2;i++){ vec2 c=floor(q)+vec2(float(i),float(j)); vec2 cc=c+vec2(mod(c.y,2.)*.5,0.); vec2 d=q-cc; float k=c.y*100.+c.x; if(dot(d,d)<.86&&k>bk){bk=k;best=d;} }
      float r=length(best); vec2 er=best/max(r,1e-4); float g=grain(r,uPitch.y); T=F*vec3(er,0.); fan=uFan*smoothstep(0.,.12,r); Np=normalize(N+T*(g*uGrain+(r-.5)*.10)); rough+=.06*smoothstep(.75,.93,r); }
  #elif FINISH==5 // frosted, sandblasted
    { float g=fine-.5; Np=normalize(N+F*vec3((mB.rg-.5)*.35*uGrain+(mA.ab-.5)*.1*uGrain,0.)); rough+=.1*g; }
  #elif FINISH==6 // straight brushing along uPitch.yz
    { vec2 d=uPitch.yz; vec2 c=vec2(-d.y,d.x); float x=flatTop?dot(p,c):vO.z*1.; float g=grain(x,uPitch.x)+.5*grain(x+dot(p,d)*.02,uPitch.x*2.7); T=flatTop?F*vec3(c,0.):F[2]; fan=uFan; Np=normalize(N+T*g*uGrain); }
  #endif
  #if FINISH==8   // flinque: engraved waves running out from the centre, then brushed
    { float r=length(p), a=atan(p.y,p.x); vec2 er=normalize(p+1e-5), et=vec2(-er.y,er.x); float n=uPitch.x; float ph=a*n+uPitch.z*sin(r*uPitch.y); float px=n/max(r,.02); float fw=fwidth(p.x)+fwidth(p.y); float amp=(1.-smoothstep(1.2,3.2,px*fw))*smoothstep(.02,.10,r); float s=sin(ph);
      float g=grain(a,uPitch.x*1.9); T=F*vec3(et,0.); fan=uFan; Np=normalize(N+T*(s*amp*uGrain+g*.05)-F*vec3(er,0.)*s*amp*uGrain*uPitch.z*uPitch.y*cos(r*uPitch.y)/px); rough+=.05*(1.-amp); }
  #endif
  #if FINISH==7   // engraved waves under clear enamel
    { float r=length(p), a=atan(p.y,p.x); float k=uPitch.x; float w=r*k+sin(a*uPitch.y)*uPitch.z*k; float fw=fwidth(w); float amp=1.-smoothstep(.35,1.1,fw); float s=sin(w*6.2832); float ds=cos(w*6.2832); vec2 er=normalize(p+1e-5), et=vec2(-er.y,er.x); vec2 g=er+et*cos(a*uPitch.y)*uPitch.y*uPitch.z/max(r,.05);
      Np=normalize(N+F*vec3(-g*ds*uGrain*amp,0.)); rough=mix(rough,rough+.22,1.-amp); }
  #endif
  #if FINISH==11   // light coin of the year ring: reeds, field and relief are drawn, not modelled
    { float r=length(p); vec2 er=normalize(p+1e-5), et=vec2(-er.y,er.x);
      if(abs(nO.z)<.5){ float a=atan(p.y,p.x)*vInst.w; float w=fwidth(vO.x)+fwidth(vO.y); float k=1.-smoothstep(.10,.42,w*vInst.w); float s=sin(a); float band=smoothstep(.030,.038,abs(vO.z)); base=uBase2; Np=normalize(N+F*vec3(et,0.)*s*1.1*k*band); rough+=.20*(1.-k)*band; if(band<.5) base=uBase; ao*=mix(1.,.62+.38*smoothstep(-.9,.2,s),k*band); }
      else if(r<.897){ float cov=vInst.z>.5?texture(tFace,vec2(p.x*.5+.5,.5-p.y*.5)).g*smoothstep(.16,.42,dot(N,V)):0.; vec2 gd=vec2(dFdx(cov),dFdy(cov)); float g=grain(atan(p.y,p.x),180.); T=F*vec3(et,0.); fan=uFan; base=mix(uBase,uBase2,cov); fan*=1.-cov; Np=normalize(N+T*g*uGrain); ao=texture(tFace,vec2(p.x*.5+.5,.5-p.y*.5)).r; }
      else { base=r>.932?uBase2:uBase; } }
  #endif
  if(flatTop) Np=normalize(Np+(F[0]*hair.x+F[1]*hair.y)*uSmudge*.10); else Np=normalize(Np+(F[2]*hair.x)*uSmudge*.05);
  rough=clamp(rough+smudge*uSmudge*.16+min(geo*.55,.28),.02,1.);
  // ---- reflection ----
  float nv=clamp(dot(Np,V),1e-3,1.); vec3 spec=vec3(0.);
  if(fan>0.){ float W=0.; for(int i=0;i<FANS;i++){ float t=(float(i)+uFade)/float(FANS)*2.-1.; float w=exp(-t*t*2.2); float th=t*fan; vec3 Ni=normalize(Np*cos(th)+T*sin(th)); vec3 R=reflect(-Ve,Ni); spec+=w*env(R,max(rough,fan*1.5/float(FANS))); W+=w; } spec/=W; }
  else { vec3 R=reflect(-Ve,Np); spec=env(normalize(mix(R,Np,rough*rough*rough*rough)),rough); }
  #ifdef FACE_AO
  { // the relief mirrored in the polished field: walk the reflected ray through the height of the relief
    vec3 Rw=reflect(-Ve,normalize(mix(N,Np,.35))); vec3 Ro=vec3(dot(Rw,F[0]),dot(Rw,F[1]),dot(Rw,F[2])); vec2 dd=Ro.xy/max(abs(Ro.z),.25); float oc=0.; for(int i=0;i<5;i++){ float h=.004+.0075*float(i); vec2 pp=p+dd*h; oc=max(oc,texture(tFace,vec2(pp.x*.5+.5,.5-pp.y*.5)).g*(1.-.13*float(i))); }
    spec=mix(spec,uInner*(.6+1.2*env(Rw,.6)),oc*.86*smoothstep(.0,.02,.9-length(p))); }
  #endif
  // what is hidden from the room reflects the metal next to it
  float so=clamp(pow(nv+ao,exp2(-8.*rough-1.))-1.+ao,0.,1.); so=mix(so,ao,.35);
  vec3 F0=base; float fr=pow(1.-nv,5.); vec3 Fr=F0+(max(vec3(1.-rough),F0)-F0)*fr;
  vec3 inner=uInner*(.25+.75*ao);
  vec3 col=mix(inner*F0,spec*Fr,so);
  #if FINISH==9
  { // ruby: light goes in, comes back red, glass on top
    vec3 Rr=refract(-V,Np,1./1.76); vec3 back=reflect(Rr,-N); vec3 g1=env(normalize(Rr+N*.9),.25), g2=env(back,.12); float Fg=.076+.924*pow(1.-nv,5.);
    vec3 deep=(g1*.55+g2*.75)*(.35+.65*ao); float lum=min(dot(deep,vec3(.3,.5,.2)),1.7); col=uBase*(lum*1.25+.06)+vec3(.55,.0,.02)*lum*lum*.10; col+=min(spec,vec3(4.))*Fg*mix(.12,.32,so); }
  #endif
  #ifdef COAT
  { // clear enamel: colour is depth, the surface is glass
    vec3 Nc=normalize(N+(F[0]*hair.x+F[1]*hair.y)*uSmudge*.035); float nc=clamp(dot(Nc,V),1e-3,1.); float Fc=.045+.955*pow(1.-nc,5.); vec3 Rc=reflect(-Ve,Nc);
    float path=1./max(.35,sqrt(1.-(1.-nc*nc)/2.25)); vec3 tint=pow(uBase2,vec3(path)); col=min(col*.85,vec3(1.15))*tint*(1.-Fc); col+=env(Rc,.03+smudge*uSmudge*.10)*Fc*uCoat*mix(.35,1.,so); }
  #endif
  if(uSpot.w>0.){ // a small lamp close to the work: only what it touches answers
    vec3 Lv=uSpot.xyz-vW; float d2=dot(Lv,Lv); vec3 L=Lv/sqrt(d2); vec3 H=normalize(L+V); float at=uSpot.w/(d2+.03); float a2=max(rough,fan>0.?.24:.09); a2*=a2; a2*=a2; float D=0.;
    if(fan>0.){ float W=0.; for(int i=0;i<5;i++){ float t=float(i)/4.*2.-1.; float w=exp(-t*t*2.2); float th=t*fan*1.5; vec3 Ni=normalize(Np*cos(th)+T*sin(th)); float nh=max(dot(Ni,H),0.); float q=nh*nh*(a2-1.)+1.; D+=w*a2/(q*q); W+=w; } D/=W; } else { float nh=max(dot(Np,H),0.); float q=nh*nh*(a2-1.)+1.; D=a2/(q*q); }
    float nl=max(dot(N,L),0.); vec3 lit=uSpotC*at*(D*.24+.06)*nl*mix(.4,1.,so);
    #if FINISH==9
    col+=uSpotC*at*nl*(uBase*.9+D*.06);
    #elif defined(COAT)
    col+=lit*uBase2+uSpotC*at*nl*.0;
    #else
    col+=lit*base;
    #endif
  }
  #if FINISH==9
  { float g=0.; for(int i=0;i<8;i++){ vec2 q=vO.xy-uGem[i].xy; g=max(g,uGem[i].z*smoothstep(.045,.0,length(q)-.012)); } float rr=pow(nv,1.5); if(uSpot.w>0.) col*=.40; /* by night a stone is dark until its turn comes */ col+=vec3(1.,.016,.045)*g*(.45+1.05*rr); }
  #else
  { float g=0.; for(int i=0;i<8;i++){ float q=length(vO.xy-uGem[i].xy); g+=uGem[i].z*exp(-q*q*210.)*.42; } col=mix(col,col*vec3(1.,.42,.46),min(g*1.6,1.)*GEMK)+vec3(1.,.03,.07)*g*F0*GEMK; }
  #endif
  outColor=vec4(srgb(agx(col*uExpo)),1.);
}`;

// fractal value noise, 128 cells per repeat, 4 octaves; every mip is a true average
function grainTex() { const N = 4096, a = new Float32Array(N); let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; let tot = 0; for (let o = 0, amp = 1; o < 4; o++, amp *= .72) { const c = 128 << o, v = Float32Array.from({ length: c }, rnd); for (let i = 0; i < N; i++) { const x = i / N * c, k = Math.floor(x), f = x - k, u = f * f * (3 - 2 * f); a[i] += amp * (v[k % c] * (1 - u) + v[(k + 1) % c] * u - .5); } tot += amp; } const d = new Uint8Array(N); for (let i = 0; i < N; i++) d[i] = Math.max(0, Math.min(255, Math.round((a[i] / tot + .5) * 255))); const t = new DataTexture(d, N, 1, RedFormat); t.wrapS = RepeatWrapping; t.generateMipmaps = true; t.minFilter = LinearMipmapLinearFilter; t.magFilter = LinearFilter; t.needsUpdate = true; return t; }
let shared = null;
export function initMetal(env, lod, micro) {
  shared = {
    uEnv: { value: env }, uEnvLod: { value: lod }, uEnvRot: { value: new Matrix3() }, uExpo: { value: 1.0 }, uPunch: { value: [1.22, 1.14] }, uEyeK: { value: 1 }, uSpot: { value: new Vector4(0, 0, 0, 0) }, uSpotC: { value: new Vector3(1, .97, .93) }, uGem: { value: Array.from({ length: 8 }, () => new Vector4(9, 9, 0, 0)) },
    tMicro: { value: micro }, tGrain: { value: grainTex() }, uFade: { value: .5 }
  };
  return shared;
}
const F = { lod: 11, gem: 9, snail: 10, flinque: 8, polish: 0, sun: 1, turn: 2, geneva: 3, perlage: 4, frost: 5, brush: 6, wave: 7 };
export function metal(o = {}) {
  const d = { FINISH: F[o.finish || 'polish'], FANS: o.fans || 11, GEMK: o.gemk ? '1.' : '0.', MICRO: o.finish === 'frost' || (o.smudge ?? .5) > .22 ? 1 : 0 }; if (o.coat) d.COAT = 1; if (o.inst) d.INST_DATA = 1; if (o.face && o.finish !== 'lod') d.FACE_AO = 1; if (o.spring) d.SPRING = 1; if (o.quill) d.QUILL = 1;
  const v = (a, b = 0, c = 0) => new Vector3(a, b, c), col = c => c.isColor ? new Vector3(c.r, c.g, c.b) : new Vector3(...c);
  return new ShaderMaterial({
    glslVersion: GLSL3, vertexShader: VERT, fragmentShader: FRAG, defines: d, side: o.double ? DoubleSide : FrontSide,
    uniforms: { ...shared, uBase: { value: col(o.base || [.9, .91, .93]) }, uBase2: { value: col(o.base2 || [1, 1, 1]) }, uRough: { value: o.rough ?? .06 }, uFan: { value: o.fan ?? .35 }, uGrain: { value: o.grain ?? .06 },
      uPitch: { value: v(...(o.pitch || [40, 1, 0])) }, uSmudge: { value: o.smudge ?? .5 }, uInner: { value: col(o.inner || [.34, .37, .43]) }, uCoat: { value: o.coat || 0 }, uAO: { value: o.ao ?? 1 }, ...(o.face ? { tFace: { value: o.face } } : {}), ...(o.spring ? { uPhi: { value: 0 } } : {}), ...(o.quill ? { uQR: { value: Array.from({ length: 7 }, () => new Vector4()) }, uQB: { value: new Array(7).fill(0) } } : {}) }
  });
}
export { TONE };
