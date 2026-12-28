import {THREE,rnd,clamp,ss,lerp} from './core.js';
import {H,RAD} from './can.js';
import {MAC,TRU} from './layout.js';
import {Fluid} from './fluid.js';
/* what stands in the lower half of the can. the front is a clean section, everything behind it is traced: refraction, the far wall, the mirror under the surface, the domed floor */
export const LIQ=`
uniform float yL,yB,time,day,base,dark; uniform vec3 key; uniform sampler2D dye,tally; uniform vec4 dom; uniform float inWater;
const float RR=28.42;
float caus(vec2 p,float t){ mat2 m=mat2(-2.,-1.,2.,1.)/3.; vec3 a=vec3(p,t); float d=1.; vec2 q=p; for(int i=0;i<4;i++){ float s=float(i)*1.7; q=mat2(.8,-.6,.6,.8)*q*1.45+vec2(t*.35+s,-t*.28); vec2 w=q+.55*sin(q.yx*1.3+t*.6+s); float v=abs(sin(w.x)+sin(w.y))*.5; d=min(d,v+.03*float(i)); } return pow(1.-clamp(d,0.,1.),9.); }
vec3 sig(float c){ return vec3(.0050,.0215,.0660)*c*2.1+vec3(.0040,.0016,.0010); }
vec2 dUV(vec3 p){ return vec2(p.x/57.4+.5,clamp((p.y-dom.x)/dom.y,0.,1.)); }
float conc(vec3 p){ return base+texture2D(dye,dUV(p)).x; }`;
export class Liquid{
  constructor(env){
    this.f=new Fluid(96,168,384,672); this.t=0; this.p0=0; this.em=[]; this.idle=9;
    const c=this.tc=document.createElement('canvas'); c.width=1024;c.height=2048; this.tt=new THREE.CanvasTexture(c); this.tt.flipY=false; this.tt.colorSpace=THREE.NoColorSpace; this.tt.generateMipmaps=true; this.tt.minFilter=THREE.LinearMipmapLinearFilter; this.tt.anisotropy=8; this.nT=-1; this.drawTally(0);
    const u=this.u={yL:{value:0},yB:{value:0},time:{value:0},day:{value:0},base:{value:0},dark:{value:0},key:{value:new THREE.Vector3(3,2.7,2.2)},dye:{value:this.f.tex},tally:{value:this.tt},dom:{value:new THREE.Vector4()},inWater:{value:1},envMap:{value:env},mac:{value:0},drop:{value:Array.from({length:4},()=>new THREE.Vector4(0,0,-9,0))}};
    const vs='varying vec3 W; void main(){ vec4 w=modelMatrix*vec4(position,1.); W=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }';
    const shade=`
     uniform samplerCube envMap; vec3 ENV(vec3 d,float r){return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb;}
      uniform float mac; uniform vec4 drop[4]; varying vec3 W; ${LIQ}
     vec3 wall(vec3 p,vec3 d,float deep){ vec3 n=normalize(vec3(-p.x,0.,-p.z)); float s=atan(p.x,-p.z)*RR; /* arc length from the middle of the far wall */
       float br=sin(s*7.3+sin(p.y*.05)*2.)*.5+sin(s*17.1+1.3)*.3+sin(s*41.7+p.y*.02)*.25; n=normalize(n+vec3(br*.020*n.z,0.,-br*.020*n.x));
       vec4 ta=texture2D(tally,vec2(s/40.+.5,(yL-p.y)/80.)); vec2 g=(ta.xy-.5)*2.*mac*step(abs(s),19.9); n=normalize(n+vec3(g.x*n.z,g.y,-g.x*n.x)*1.15);
       vec3 r=reflect(d,n); vec3 e=ENV(r,mix(.34,.16,ta.b*mac))*1.0+ENV(n,1.)*.35; vec3 al=mix(vec3(.78,.70,.52),vec3(.95,.94,.92),ta.b*mac);
       float cs=caus(vec2(s*.085,p.y*.10+time*.05),time*.55)*exp(-deep*.030); float down=exp(-deep*.012);
       return al*(e*(.40+.60*down)+key*(.050+.34*cs)*down*(.35+.65*smoothstep(-1.,.6,n.x*-.5+n.y+.4))); }
     vec3 floor_(vec3 p,vec3 d,float deep){ vec3 c=vec3(0.,yB+10.86-46.,0.); vec3 n=normalize(p-c); vec3 r=reflect(d,n); vec3 e=ENV(r,.30); float cs=caus(p.xz*.09,time*.55)*exp(-deep*.02); float rim=smoothstep(20.8,17.5,length(p.xz)); return vec3(.80,.74,.60)*(e*.9+key*(.05+.4*cs)*exp(-deep*.012))*mix(.25,1.,rim); }
     float turb(vec3 p){ return mix(.036,.0035,smoothstep(.0,.95,day))*min(1.4,conc(p)*1.3); }
     /* light gathered on the way: path from a along d for t millimetres */
     vec3 march(vec3 a,vec3 d,float t,vec3 back){ vec3 T=vec3(1.),L=vec3(0.); float dt=t/7.; for(int i=0;i<7;i++){ vec3 p=a+d*dt*(float(i)+.5); float c=conc(p), tb=turb(p), dp=max(0.,yL-p.y); vec3 s=sig(c); vec3 li=key*exp(-s*dp*.55)*exp(-dp*.010)*.105+vec3(.02,.013,.007); vec3 st=exp(-(s+tb)*dt); L+=T*li*tb*vec3(1.,.90,.72)*dt; T*=st; } return back*T+L; }
     vec3 trace(vec3 a,vec3 d,out float t){ /* a is inside the liquid */
       vec3 acc=vec3(0.); float A=d.x*d.x+d.z*d.z,B=a.x*d.x+a.z*d.z,C=a.x*a.x+a.z*a.z-RR*RR; float tw=(-B+sqrt(max(0.,B*B-A*C)))/max(A,1e-5); float ts=d.y>1e-4?(yL-a.y)/d.y:1e5; vec3 cc=vec3(0.,yB+10.86-46.,0.),oc=a-cc; float b2=dot(oc,d),c2=dot(oc,oc)-46.*46.,h=b2*b2-c2; float tf=h>0.&&d.y<0.?-b2-sqrt(h):1e5; if(tf<0.)tf=1e5; vec3 pf=a+d*tf; if(length(pf.xz)>21.)tf=1e5;
       float tg=d.y<-1e-4?(yB+1.6-a.y)/d.y:1e5;
       if(ts<tw&&ts<tf){ /* mirror under the surface */ vec3 p=a+d*ts; vec2 w=vec2(0.); for(int i=0;i<4;i++){ vec2 q=p.xz-drop[i].xy; float r=length(q),ag=drop[i].z; if(ag>0.&&ag<4.) w+=q/max(r,.3)*sin(r*1.9-ag*13.)*exp(-ag*1.1-abs(r-ag*7.)*.35)*.16; } vec3 n=normalize(vec3(w.x+.012*sin(p.x*.9+time),-1.,w.y+.012*sin(p.z*1.1-time*1.2))); vec3 r=reflect(d,n); A=r.x*r.x+r.z*r.z;B=p.x*r.x+p.z*r.z;C=p.x*p.x+p.z*p.z-RR*RR; float t2=(-B+sqrt(max(0.,B*B-A*C)))/max(A,1e-5); vec3 q=p+r*t2; t=ts+t2; return march(a,d,ts,march(p,r,t2,wall(q,r,yL-q.y)*.94)); }
       if(tf<tw){ t=tf; return march(a,d,tf,floor_(pf,d,yL-pf.y)); }
       if(tg<tw){ t=tg; vec3 p=a+d*tg; return march(a,d,tg,vec3(.05,.035,.02)); }
       t=tw; vec3 p=a+d*tw; float lo=smoothstep(yB+1.5,yB+12.,p.y); return march(a,d,tw,wall(p,d,yL-p.y)*mix(.18,1.,lo)); }`;
    const mk=(fs,o={})=>{ const m=new THREE.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:'#include <common>\n#include <packing>\n'+shade+fs,...o}); m.envMap=env; return m; };
    /* the clean cut in front */
    this.sect=new THREE.Mesh(new THREE.PlaneGeometry(1,1),mk(`void main(){ vec3 v=normalize(W-cameraPosition); float th=RR*RR-W.x*W.x; if(th<0.||W.y>yL||W.y<yB) discard; vec2 g=vec2(texture2D(dye,dUV(W+vec3(.4,0.,0.))).x-texture2D(dye,dUV(W-vec3(.4,0.,0.))).x,texture2D(dye,dUV(W+vec3(0.,.4,0.))).x-texture2D(dye,dUV(W-vec3(0.,.4,0.))).x);
      vec3 n=normalize(vec3(-g*.16,1.)); vec3 d=refract(v,n,1./1.335); float t; vec3 c=trace(vec3(W.xy,-.001),d,t); vec3 r=reflect(v,vec3(0.,0.,1.)); c+=ENV(r,.05)*.022; float e=yL-W.y; c*=1.-.55*exp(-pow((e-.55)/.32,2.)); c+=key*.42*exp(-pow((e-.16)/.10,2.)); gl_FragColor=vec4(c*(1.-dark),1.); }`));
    this.sect.renderOrder=-5; this.sect.material.depthWrite=true; this.sect.frustumCulled=false;
    /* the surface seen from above */
    const g=new THREE.CircleGeometry(RAD-.3,96,Math.PI,Math.PI); g.rotateX(-Math.PI/2); /* half disc behind the cut */
    this.top=new THREE.Mesh(g,mk(`void main(){ vec3 v=normalize(W-cameraPosition); vec2 w=vec2(0.); for(int i=0;i<4;i++){ vec2 q=W.xz-drop[i].xy; float r=length(q),ag=drop[i].z; if(ag>0.&&ag<4.) w+=q/max(r,.3)*sin(r*1.9-ag*13.)*exp(-ag*1.1-abs(r-ag*7.)*.35)*.22; }
      vec3 n=normalize(vec3(w.x+.02*sin(W.x*.8+time)+.012*sin(W.z*1.7-time*1.6),1.,w.y+.02*sin(W.z*.9+time*1.1))); float f=.02+.98*pow(1.-max(0.,dot(-v,n)),5.); vec3 r=reflect(v,n); vec3 re=ENV(r,.08)*1.2; vec3 d=refract(v,n,1./1.335); float t; vec3 c=trace(W-vec3(0.,.01,0.),d,t); gl_FragColor=vec4(mix(c,re,f)*(1.-dark),1.); }`,{side:THREE.DoubleSide}));
    this.g=new THREE.Group(); this.g.add(this.sect,this.top);
    /* bubbles: real spheres of gas, drawn as facing discs */
    const N=this.N=240, bg=new THREE.InstancedBufferGeometry(); bg.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3)); bg.setIndex([0,1,2,0,2,3]); this.bp=new Float32Array(N*4); this.bb=new THREE.InstancedBufferAttribute(this.bp,4); this.bb.setUsage(THREE.DynamicDrawUsage); bg.setAttribute('b',this.bb); bg.instanceCount=N; const r=rnd(5); this.bs=Array.from({length:N},()=>({x:0,z:0,y:-999,r:0,s:r()*9,v:0,k:r()}));
    this.bub=new THREE.Mesh(bg,new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,premultipliedAlpha:true,vertexShader:'attribute vec4 b; varying vec2 q; varying float r; varying vec3 W; void main(){ q=position.xy; r=b.w; vec4 p=viewMatrix*vec4(b.xyz,1.); p.xy+=q*b.w*1.04; W=b.xyz; gl_Position=projectionMatrix*p; }',
      fragmentShader:`${'#include <common>\n#include <packing>\n'} uniform samplerCube envMap; vec3 ENV(vec3 d,float r){return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb;} ${LIQ} varying vec2 q; varying float r; varying vec3 W; void main(){ float d=length(q)*1.04; if(d>1.||r<=0.) discard; float z=sqrt(1.-d*d); vec3 n=vec3(q*1.04,z); float dp=max(0.,yL-W.y); vec3 s=sig(base*.9+.1); vec3 T=exp(-s*(-W.z))*exp(-dp*.012); float aa=smoothstep(1.,.93,d);
        float rim=smoothstep(.62,.98,d); vec3 rr=reflect(vec3(0.,0.,-1.),n); vec3 e=ENV(rr,.03); float tir=smoothstep(.70,.80,d)*(1.-smoothstep(.93,1.,d)); vec3 c=e*T*(.10+.95*tir)*(n.y*.45+.62); float hi=pow(max(0.,dot(n,normalize(vec3(-.42,.62,.66)))),140.)*7.+pow(max(0.,dot(n,normalize(vec3(.35,-.62,.70)))),50.)*.5; c+=key*hi*.32*T; float a=rim*.62+.05; gl_FragColor=vec4(c*aa*(1.-dark),a*aa); }`}));
    this.bub.material.envMap=env; this.bub.frustumCulled=false; this.bub.renderOrder=3; this.g.add(this.bub); this.drops=[];
  }
  drawTally(n){ /* 21 scratches in the lacquer: rg = slope, b = bare metal */
    if(n===this.nT) return; this.nT=n; const c=this.tc,x=c.getContext('2d'),W=c.width,S=W/40; x.globalCompositeOperation='source-over'; x.fillStyle='rgb(128,128,0)'; x.fillRect(0,0,W,c.height); const r=rnd(77); const line=(x0,y0,x1,y1,w)=>{ const m=26; const L=Math.hypot(x1-x0,y1-y0),nx=-(y1-y0)/L,ny=(x1-x0)/L; const bend=(r()-.5)*.5; for(let pass=0;pass<3;pass++){ const o=(pass-1)*.12+(r()-.5)*.05, k=pass===1?1:.5; let p=null; for(let i=0;i<=m;i++){ const t=i/m,j=(r()-.5)*.035, q=[x0+(x1-x0)*t+nx*(o+j+bend*Math.sin(t*3.14)),y0+(y1-y0)*t+ny*(o+j+bend*Math.sin(t*3.14))]; if(p){ const ww=w*k*(.55+.6*Math.sin(Math.min(1,t*1.15)*3.0))*S; for(const s of[-1,1]){ x.strokeStyle=`rgb(${128+s*nx*105|0},${128-s*ny*105|0},${pass===1?235:150})`; x.lineWidth=ww*.62; x.lineCap='round'; x.beginPath(); x.moveTo((p[0]+s*nx*w*.24)*S,(p[1]+s*ny*w*.24)*S); x.lineTo((q[0]+s*nx*w*.24)*S,(q[1]+s*ny*w*.24)*S); x.stroke(); } } p=q; } } };
    for(let i=0;i<21;i++){ const g=Math.floor(i/5),k=i%5; const X=14.2,Y=11+g*13.6; const a=[(r()-.5)*.7,(r()-.5)*.8,(r()-.5)*.7,(r()-.5)*.8]; if(i>=n) continue; k<4?line(X+k*2.7+a[0],Y+a[1],X+k*2.7+a[2]-.25,Y+8.2+a[3],.42):line(X-1.7,Y+6.6+a[1],X+10.1,Y+1.1+a[3],.46); }
    this.tt.needsUpdate=true; }
  layout(mac){ const u=this.u; const yL=H-(mac?MAC.level:TRU.level), yB=H-(mac?MAC.bottom:H); u.yL.value=yL;u.yB.value=yB; const h=yL-yB; this.sect.scale.set(57.4,h,1); this.sect.position.set(0,(yL+yB)/2,0); this.top.position.y=yL; u.dom.value.set(H-MAC.bottom,MAC.bottom-MAC.level,0,0); if(!mac) u.dom.value.set(yB,100,0,0); u.mac.value=mac; }
  update(dt,p,ctx){ /* p: 0..1 through the 21 days */
    const u=this.u; this.t+=dt; u.time.value=this.t; u.day.value=p; const dp=Math.max(0,p-this.p0); this.p0=p; u.base.value=.10+.90*Math.pow(clamp(p*1.06),.85); 
    const em=[]; if(ctx.vis){ if(dp>0||this.pour>0){ this.pour=clamp((this.pour||0)+dp*16,0,1); } this.pour=(this.pour||0)*Math.exp(-dt*1.7); if(this.pour>.02&&p<.93){ const a=this.t*1.3; em.push({x:.5+.045*Math.sin(a*1.7),y:.965,r:.030,fy:-1.1*this.pour*dt*6,fx:.35*Math.sin(a*2.3)*this.pour*dt*6,q:this.pour*dt*3.4},{x:.43+.05*Math.sin(a+2.),y:.975,r:.022,fy:-.8*this.pour*dt*6,q:this.pour*dt*2.1},{x:.58+.05*Math.cos(a*.8),y:.97,r:.024,fy:-.9*this.pour*dt*6,q:this.pour*dt*2.3}); }
      if(ctx.stir){ const s=ctx.stir; em.push({x:s.x,y:s.y,r:.06,fx:s.fx,fy:s.fy,q:0}); if(Math.abs(s.fx)+Math.abs(s.fy)>.002) this.idle=0; }
      if(ctx.shake) em.push({x:.3,y:.5,r:.22,fy:ctx.shake},{x:.75,y:.4,r:.2,fy:-ctx.shake*.8});
      this.f.step(Math.min(dt,.033),em,.55); u.dye.value=this.f.tex; }
    /* bubbles come off the wall and the root, more of them in the first week */
    const yL=u.yL.value,yB=u.yB.value; const lively=ctx.vis?lerp(1,.16,ss(.1,1,p)):0; let k=0; for(const b of this.bs){ if(b.y<-900){ b.s-=dt*(.25+lively*2.4); if(b.s<0&&ctx.vis){ const a=(Math.random()-.5)*2.7, rr=ctx.half; b.a=a; b.R=RAD-1.4-Math.random()*Math.random()*22; b.x=Math.sin(a)*b.R; b.z=-Math.abs(Math.cos(a))*b.R-.8; b.y=lerp(Math.max(yB+3,ctx.y-rr*1.1),Math.min(yL-4,ctx.y+rr*.8),Math.random()); b.r=.10+Math.pow(Math.random(),2.4)*.85; b.g=0; } }
      else { b.g=Math.min(1,b.g+dt*1.4); const v=2.2+b.r*13; b.y+=v*dt*ss(.5,1,b.g); b.x+=Math.sin(this.t*(3+b.k*3)+b.k*20)*dt*(.5+b.r); if(b.y>yL-b.r*.9){ b.y=yL-b.r*.9; b.pop=(b.pop||0)+dt; if(b.pop>.35+b.k*1.2){ b.y=-999; b.pop=0; b.s=Math.random()*3; } } }
      this.bp[k++]=b.x;this.bp[k++]=b.y;this.bp[k++]=b.z;this.bp[k++]=b.y<-900?0:b.r*Math.sqrt(b.g||0); } this.bb.needsUpdate=true;
    this.drawTally(ctx.days); return ctx.vis; }
}
