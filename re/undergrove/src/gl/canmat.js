import {THREE,R,Pass,rnd} from './core.js';
import {SUNFS} from './sun.js'; import {H,RAD} from './can.js'; import {WINFS,WIN} from './win.js';
export const ENVFS=`uniform samplerCube envMap; vec3 ENV(vec3 d,float r){ return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb; }`;
/* condensation: four sizes of drops on jittered grids, each one is a lens with its own centre, so it can grow, be wiped and stay whole */
export const DEWFS=`
vec3 h3(vec2 p){ vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973)); q+=dot(q,q.yxz+33.33); return fract((q.xxy+q.yzz)*q.zyx); }
uniform sampler2D wet; uniform float dewA; uniform vec4 run[8]; uniform float spin,dofs,fineD,dn;
float wetAt(vec2 c){ float y=c.y-dofs; return texture2D(wet,vec2(fract(c.x/180.327+.5),y/155.73)).r*smoothstep(4.5,25.,y)*smoothstep(150.5,129.,y); }
float calmR(vec2 c){ float x=abs(c.x-180.327*floor(c.x/180.327+.5)), y=c.y-dofs; return x<22.&&y>11.6&&y<17.4?.19:x<24.&&y>19.6&&y<35.4?.62:x<33.&&y>90.&&y<103.?.70:9.; }
/* q.xy slope inside the drop, q.z how high it stands 0..1, q.w shade it throws */
void dewL(vec2 p,float s,vec2 rr,float dens,float sd,inout vec4 q,inout float R0){
  mat2 m=mat2(cos(sd),-sin(sd),sin(sd),cos(sd)); vec2 g=m*p/s, b=floor(g-.5); for(int i=0;i<2;i++)for(int j=0;j<2;j++){ vec2 k=b+vec2(float(i),float(j)); vec3 h=h3(k+sd*17.); if(h.z>dens*dn) continue; vec2 c=((k+.5+(h.xy-.5)*.72)*m)*s; float w=wetAt(c); float h2=fract(h.z*91.7+h.x*13.1); float r=mix(rr.x,rr.y,h2*h2)*smoothstep(h.x*.62,h.x*.62+.38,w)*dewA; r=min(r,calmR(c)*(.7+.6*h.x)); if(r<.02) continue;
    vec2 d=p-c; float an=atan(d.y,d.x); r*=1.+.075*sin(an*2.+h.x*6.)+.045*sin(an*3.+h.y*6.); d.y*=d.y>0.?.90:1.04; float l=length(d); if(l<r&&r>R0){ R0=r; float n=l/r; q.xy=d/r; q.z=sqrt(1.-n*n); } vec2 e=d-vec2(.30,-.34)*r; float l2=length(e); q.w=max(q.w,(1.-smoothstep(r*.72,r*1.18,l2))*.8*min(1.,r/.35)); } }
vec4 dew(vec2 p,out float R0){ vec4 q=vec4(0.); R0=0.; p.y+=dofs; p+=.10*vec2(sin(p.y*2.3+p.x),sin(p.x*2.9-p.y));
  dewL(p,5.6,vec2(.7,2.05),.50,.31,q,R0); dewL(p,2.5,vec2(.34,.98),.72,1.13,q,R0); if(R0==0.){ dewL(p,1.18,vec2(.20,.50),.86,2.21,q,R0); if(R0==0.&&fineD>.5) dewL(p,.62,vec2(.10,.27),.92,.77,q,R0); }
  for(int i=0;i<8;i++){ vec4 D=run[i]; if(D.z<=0.) continue; vec2 d=p-D.xy; d.y-=dofs; d.x-=180.327*floor(d.x/180.327+.5); d.y*=d.y>0.?1./(1.+D.w):1.; float l=length(d)/D.z; if(l<1.){ q.xy=d/D.z; q.z=sqrt(1.-l*l); R0=D.z; } q.w=max(q.w,(1.-smoothstep(.7,1.2,length(d/D.z-vec2(.3,-.34))))*.7); }
  return q; }`;
export function canMaterial(o){
  const u={label:{value:o.label},envMap:{value:o.env},ink:{value:new THREE.Vector3(...(o.ink||[.01,.05,.03]))},sSeed:{value:0},spin:{value:0},wet:o.dew?o.dew.uWet:{value:null},dewA:{value:o.dew?1:0},run:o.dew?o.dew.uRun:{value:Array.from({length:8},()=>new THREE.Vector4())},shade:{value:1},seat:{value:0},dofs:{value:0},fineD:{value:1},dn:{value:o.dn||1},deep:{value:o.deep||0},win:WIN,...o.sun.u};
  const m=new THREE.ShaderMaterial({uniforms:u,side:THREE.FrontSide,defines:o.dew?{DEW:1}:{},vertexShader:`attribute vec4 tangent; varying vec3 W,N,T; varying vec2 vU; varying vec3 O; varying vec2 Cx; void main(){ O=position; Cx=modelMatrix[3].xz; vec4 w=modelMatrix*vec4(position,1.); W=w.xyz; N=normalize(mat3(modelMatrix)*normal); T=normalize(mat3(modelMatrix)*tangent.xyz); vU=uv; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader:`#include <common>
    uniform sampler2D label; uniform vec3 ink; uniform float shade,seat,deep; ${WINFS} varying vec3 W,N,T,O; varying vec2 vU,Cx; ${ENVFS} ${SUNFS} ${DEWFS}
    vec3 ENVG(vec3 d,float r){ vec3 e=ENV(d,r); if(deep>0.) return e*mix(1.,.34,smoothstep(.25,-.45,d.y))*mix(1.,.55+1.7*winP(W,d),win*smoothstep(.05,.4,d.y)); if(d.y<-.01&&W.y<40.&&seat>0.){ vec2 q=(W.xz+d.xz*(-W.y/d.y)-Cx)/28.7; float l=length(q); vec2 sd=normalize(-sDir.xz); float sh=smoothstep(1.2,.8,abs(q.x*sd.y-q.y*sd.x))*smoothstep(0.,.7,dot(q,sd)); e*=mix(1.,mix(.24,1.42,smoothstep(1.,1.27,l))*mix(1.,.46,sh),seat*smoothstep(40.,14.,W.y)*smoothstep(.0,.12,-d.y)); } return e; }
    float v1(float x){ float i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(fract(sin(i*127.1)*43758.5),fract(sin((i+1.)*127.1)*43758.5),f); }
    vec3 metal(vec3 V,vec3 n,vec3 t,float br,float rg,float sp){ vec3 s=vec3(0.); float w=0.; for(int i=-3;i<=3;i++){ float k=float(i); vec3 m=normalize(n+t*(k*sp+br)); float g=exp(-k*k*.16); s+=ENVG(reflect(V,m),rg)*g; w+=g; } return s/w; }
    void main(){
      vec3 n=normalize(N), t=normalize(T), V=normalize(W-cameraPosition); vec2 p=vec2((vU.x-.5)*180.327-spin*28.7,vU.y*155.73); 
      vec3 b=vec3(0.,1.,0.); vec4 dq=vec4(0.); float dr=0.; float wt=0.;
      #ifdef DEW
      if(dewA>0.&&p.y>4.5&&p.y<150.5){ wt=wetAt(p+vec2(0.,dofs))*dewA; dq=dew(p,dr); }
      #endif
      vec2 lp=p; if(dq.z>0.) lp-=dq.xy*dr*(.15+.42*(1.-dq.z)); vec2 lu=vec2(lp.x/180.327+.5,1.-lp.y/155.73); float L=texture2D(label,lu).r; float e=.0011; float Lx=texture2D(label,lu+vec2(e*.35,0.)).r-texture2D(label,lu-vec2(e*.35,0.)).r, Ly=texture2D(label,lu-vec2(0.,e*.4)).r-texture2D(label,lu+vec2(0.,e*.4)).r;
      if(O.y<14.&&length(O.xz)<24.2) L=Lx=Ly=0.; /* the domed foot is bare metal */ float ik=clamp(L*2.,0.,1.), cr=clamp(L*2.-1.,0.,1.); float px=fwidth(p.x)+fwidth(p.y); float fine=1.-smoothstep(.05,.5,px);
      float br=(v1(p.x*31.+sin(p.y*.02)*3.)-.5)*.085*fine+(v1(p.x*9.7+7.)-.5)*.060+(v1(p.x*3.1)-.5)*.035; float ch=(v1(p.y*1.9+3.)-.5)*.006;
      vec3 ng=normalize(n-t*Lx*.10-b*Ly*.10+b*ch);
      vec3 ir=ENV(n,1.); float mist=wt*.42*(1.-step(.001,dq.z)); 
      float vis=sunVis(W,n,.45,16)*shade; float nl=max(0.,dot(n,sDir)); float ao=mix(1.,.55,smoothstep(16.,0.,W.y)*seat)*mix(1.,.72,smoothstep(134.,152.,p.y)*seat);
      vec3 sun=sCol*nl*vis;
      /* bare aluminium: ironed lengthwise, so the light spreads round the can */
      vec3 al=metal(V,ng,t,br,mix(.20,.42,mist),.085)*vec3(.930,.925,.915); vec3 h=normalize(sDir-V); float ht=dot(h,t)+br*.8,hb=dot(h,b),hn=max(.05,dot(h,n)); float sp=exp(-(ht*ht/(.17*.17)+hb*hb/(.095*.095))/(hn*hn)); al=al*ao*mix(.62,1.,vis)+sCol*vis*sp*.95*nl*vec3(.95,.94,.92); al=mix(al,(ir*.75+sun*.32)*vec3(.86,.87,.86),mist*.42);
      /* ink: pigment in a clear binder, metal glows through it, satin varnish on top */
      float F=.04+.96*pow(1.-max(0.,dot(-V,ng)),5.); vec3 vr=ENV(reflect(V,ng),mix(.36,.58,mist)); float spi=pow(max(0.,dot(ng,h)),mix(70.,22.,mist))*1.1;
      vec3 df=ir*ao+sun/3.14159; vec3 un=metal(V,n,t,br*.7,.46,.12); vec3 ic=ink*df*.95+ink*un*(1.25*ao*mix(.6,1.,vis))+vr*F*ao*.42+sCol*vis*spi*nl*.055; ic+=vec3(.015,.017,.016)*(ir+sun*.35)*mist;
      vec3 cw=vec3(.80,.755,.635)*df+vr*F*ao*.7+sCol*vis*spi*nl*.05;
      vec3 c=mix(mix(al,ic,ik),cw,cr); c+=(Lx*-.35+Ly*.5)*sCol*.05*nl*vis*step(dq.z,.001);
      #ifdef DEW
      if(dq.z>0.){ vec3 c0=c; float s=dq.z, sz=dr/max(px*.5,1e-4), fs=smoothstep(1.1,4.2,sz), rf=mix(.42,.02,smoothstep(1.,7.,sz)); /* sz: how many pixels the drop is wide */ vec3 dn=normalize(n*(s*1.05+.12)+(t*dq.x+b*dq.y)*1.0); vec2 ls=normalize(vec2(dot(sDir,t),dot(sDir,b))+1e-4); float ca=dot(dq.xy,-ls); float rim=1.-s;
        c*=mix(1.,.50,smoothstep(.45,1.,rim)); c*=1.-.34*smoothstep(.0,.8,-ca); c+=(c*1.5+vec3(.020))*pow(max(0.,ca),2.2)*(1.-pow(rim,6.))*(1.1+1.6*vis*nl)*mix(.45,1.,fs); vec3 rr=reflect(V,dn); float fr=.025+.975*pow(1.-max(0.,dot(-V,dn)),5.); c+=ENV(rr,rf)*(fr*.75+.02)*mix(.6,1.,fs); float hs=pow(max(0.,dot(dn,h)),mix(60.,900.,fs)); c+=sCol*hs*mix(.35,9.,fs*fs)*vis*nl; float lo=mix(1.,.42,sQ); c=mix(c0,c,smoothstep(lo*.8,lo*2.4,sz)); /* a drop smaller than a pixel is only noise */ }
      else c*=1.-dq.w*.42;
      #endif
      c*=mix(vec3(1.),mix(vec3(.15,.135,.115),vec3(1.),smoothstep(46.,150.,W.y)),deep); /* deep in the tray it gets dark */ gl_FragColor=vec4(c,1.); }`});
  m.envMap=o.env; return m;
}
/* the film of water on the hero can: how wet each spot is, who wiped it, and a few drops heavy enough to run */
export class Dew{
  constructor(){ const mk=()=>new THREE.WebGLRenderTarget(512,442,{type:THREE.HalfFloatType,format:THREE.RedFormat,depthBuffer:false,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.RepeatWrapping}); this.a=[mk(),mk()]; this.uWet={value:this.a[0].texture}; this.uRun0={value:Array.from({length:8},()=>new THREE.Vector4())}; this.uRun={value:Array.from({length:8},()=>new THREE.Vector4(0,0,0,0))};
    this.p=new Pass('uniform sampler2D a;uniform float dt,first;uniform vec4 s[10];uniform vec4 e[10];uniform int n;float seg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;q.x-=180.327*floor(q.x/180.327+.5);return length(q-d*clamp(dot(q,d)/max(dot(d,d),1e-4),0.,1.));}void main(){float w=first>0.?1.:min(1.,texture(a,v).r+dt);vec2 p=vec2((v.x-.5)*180.327,v.y*155.73);for(int i=0;i<10;i++){if(i>=n)break;float d=seg(p,s[i].xy,e[i].xy);w*=mix(1.,smoothstep(s[i].z*.72,s[i].z,d),s[i].w);}o=vec4(w,0.,0.,1.);}',{a:{value:null},dt:{value:0},first:{value:1},s:{value:Array.from({length:10},()=>new THREE.Vector4())},e:{value:Array.from({length:10},()=>new THREE.Vector4())},n:{value:0}});
    this.p.run(this.a[0]); this.p.u.first.value=0; this.left=0; this.d=[]; this.next=1.5; this.r=rnd(12); this.edge=0; }
  spawn(x,y,r){ if(this.d.length<8) this.d.push({x,y,r,v:0,hold:.25+this.r()*.8,s:.2,ph:this.r()*9,stop:4+this.r()*26}); }
  /* wipe: {x0,y0,x1,y1} in mm on the wall or null */
  step(dt,wipe,active){ const u=this.p.u; let n=0; const put=(x0,y0,x1,y1,r,k)=>{ if(n<10){ u.s.value[n].set(x0,y0,r,k); u.e.value[n].set(x1,y1,0,0); n++; } };
    if(wipe){ const l=Math.hypot(wipe.x1-wipe.x0,wipe.y1-wipe.y0); put(wipe.x0,wipe.y0,wipe.x1,wipe.y1,5.4,.985); this.left=9; this.edge+=l; if(this.edge>26){ this.edge=0; this.spawn(wipe.x1+(this.r()-.5)*7,wipe.y1-5.2,1.05+this.r()*.8); } }
    this.next-=dt; if(active&&this.next<0){ this.next=3.2+this.r()*5; this.spawn((this.r()-.5)*70,70+this.r()*62,1.1+this.r()*.7); }
    for(const d of this.d){ d.hold-=dt; if(d.hold>0){ d.r+=dt*.10; continue; } const g=(d.r-.72)*38; d.v+=(g*(.6+.4*Math.sin(d.y*.8+d.ph))-d.v)*Math.min(1,dt*4); const y0=d.y,x0=d.x; d.y-=d.v*dt; d.x+=Math.sin(d.y*.32+d.ph)*d.v*dt*.10; d.r-=d.v*dt*.0085; d.s+=((d.v>8?.75:.15)-d.s)*Math.min(1,dt*5); put(x0,y0+d.r*.6,d.x,d.y,d.r*.92,.97); this.left=9; if(d.y<9||d.r<.74) d.dead=true; }
    this.d=this.d.filter(d=>!d.dead); for(let i=0;i<8;i++){ const d=this.d[i]; d?this.uRun.value[i].set(d.x,d.y,d.r,d.s):this.uRun.value[i].set(0,0,0,0); }
    if(this.left<=0) return false; this.left-=dt; u.n.value=n; u.dt.value=dt/6.5; u.a.value=this.a[0].texture; this.p.run(this.a[1]); this.a.reverse(); this.uWet.value=this.a[0].texture; return true; }
}
