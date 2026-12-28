import {THREE,rnd,clamp,ss,lerp} from './core.js';
import {H,RAD,inner,profile} from './can.js';
import {MAC,TRU} from './layout.js';
import {Fluid} from './fluid.js'; import {Caustics} from './caustics.js';
/* what stands in the lower half of the can. the front is a clean section, everything behind it is traced: refraction, the far wall, the mirror under the surface, the domed floor */
export const LIQ=`
uniform float yL,yB,time,day,base,dark; uniform vec3 key; uniform sampler2D dye,tally; uniform vec4 dom; uniform float lit,tyo,tal; uniform vec3 lamp,lampP;
const float RR=28.42;
uniform sampler2D tC; vec3 caus(vec2 u,float b){ vec2 e=vec2(.00085,-.00085); vec3 a=(texture2D(tC,u+e.xx,b+.4).rgb+texture2D(tC,u+e.xy,b+.4).rgb+texture2D(tC,u+e.yx,b+.4).rgb+texture2D(tC,u+e.yy,b+.4).rgb)*.25; return max(vec3(0.),a*.62+texture2D(tC,vec2(-u.x,u.y)*vec2(.71,.77)+vec2(.31,.17),b+.9).rgb*.38-.34); }
vec3 sig(float c){ return vec3(.0078,.0300,.0860)*c*1.55+vec3(.0330,.0066,.0052)*max(0.,1.-c*1.3); }
vec2 dUV(vec3 p){ return vec2(p.x/57.4+.5,clamp((p.y-dom.x)/dom.y,0.,1.)); }
float conc(vec3 p){ return base+texture2D(dye,dUV(p)).x; }`;
/* the cut face of the liquid: walls, foot and dome of the real can below, flat on top */
function sectGeo(h){ const q=inner(profile.outer).filter(p=>p[1]<90), top=h-40, sh=new THREE.Shape(); const R=q.map(p=>[p[0],p[1]]); let i=R.findIndex(p=>p[0]>28.3); if(i<0)i=R.length-1; const o=R.slice(0,i+1); sh.moveTo(0,o[0][1]); for(const p of o) sh.lineTo(p[0],p[1]); sh.lineTo(28.44,h||1); sh.lineTo(-28.44,h||1); for(let j=o.length-1;j>=0;j--) sh.lineTo(-o[j][0],o[j][1]); const g=new THREE.ShapeGeometry(sh); return g; }
export class Liquid{
  constructor(env){
    this.ca=new Caustics(); this.gs=[]; this.f=new Fluid(96,168,384,672); this.t=0; this.p0=0; this.step=6.2; this.em=[]; this.idle=9;
    const c=this.tc=document.createElement('canvas'); c.width=1024;c.height=2048; this.tt=new THREE.CanvasTexture(c); this.tt.flipY=false; this.tt.colorSpace=THREE.NoColorSpace; this.tt.generateMipmaps=true; this.tt.minFilter=THREE.LinearMipmapLinearFilter; this.tt.anisotropy=8; this.nT=-1; this.drawTally(0);
    const u=this.u={yL:{value:0},yB:{value:0},time:{value:0},day:{value:0},base:{value:0},dark:{value:0},key:{value:new THREE.Vector3(3,2.7,2.2)},dye:{value:this.f.tex},tally:{value:this.tt},dom:{value:new THREE.Vector4()},lit:{value:1},tyo:{value:0},tal:{value:0},lamp:{value:new THREE.Vector3()},lampP:{value:new THREE.Vector3(0,0,-6)},envMap:{value:env},mac:{value:0},tC:{value:this.ca.tex},drop:{value:Array.from({length:4},()=>new THREE.Vector4(0,0,-9,0))}};
    const vs='varying vec3 W; void main(){ vec4 w=modelMatrix*vec4(position,1.); W=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }';
    const shade=`
     uniform samplerCube envMap; vec3 ENV(vec3 d,float r){return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb;}
      uniform float mac; uniform vec4 drop[4]; varying vec3 W; ${LIQ}
     vec3 lampL(vec3 p,vec3 n,vec3 d,float gl){ vec3 l=lampP-p; float q=length(l); l/=q; vec3 h=normalize(l-d); vec3 t=normalize(vec3(-n.z,0.,n.x)); float ht=dot(h,t),hb=h.y; float sp=exp(-(ht*ht/.105+hb*hb/.030)/max(.05,dot(h,n)*dot(h,n))); return lamp*exp(-sig(.2+base)*q)*(max(0.,dot(n,l))*.15+sp*gl)/(1.+q*q*.0150); }
     vec3 wall(vec3 p,vec3 d,float deep){ vec3 n=normalize(vec3(-p.x,0.,-p.z)); float s=atan(p.x,-p.z)*RR; /* arc length from the middle of the far wall */
       float py=p.y-yB; float br=sin(s*7.3+sin(py*.05)*2.)*.5+sin(s*17.1+1.3)*.3+sin(s*41.7+py*.02)*.25; n=normalize(n+vec3(br*.020*n.z,0.,-br*.020*n.x));
       vec4 ta=texture2D(tally,vec2(s/40.+.5,(tyo-p.y)/80.)); vec2 g=(ta.xy-.5)*2.*tal*step(abs(s),19.9)*step(p.y,tyo)*step(tyo-80.,p.y); float m=ta.b*tal*step(abs(s),19.9)*step(p.y,tyo)*step(tyo-80.,p.y); n=normalize(n+vec3(g.x*n.z,g.y,-g.x*n.x)*1.15);
       vec3 r=reflect(d,n); vec3 e=ENV(r,mix(.40,.16,m))*.52+ENV(n,1.)*.22; vec3 al=mix(vec3(.78,.785,.76),vec3(.97,.96,.94),m);
       float wob=.6*sin(py*.11+s*.07+time*.35); vec3 cs=min(vec3(7.),caus(vec2(s*.0385+wob*.010,py*.0165),mix(2.2,.0,smoothstep(0.,9.,deep))+smoothstep(26.,110.,deep)*2.0)); float down=exp(-deep*.024); float side=.35+.65*smoothstep(-26.,20.,s); float sh=.55+.45*sin(s*.13-py*.035+1.2+.4*sin(time*.2)); 
       return al*(e*(.10+.42*down)*side*(.20+.80*lit)+key*(.010+.125*cs*down*sh)*side*lit)+al*lampL(p,n,d,.85+2.4*m); }
     vec3 floor_(vec3 p,vec3 d,float deep){ vec3 c=vec3(0.,yB+10.86-46.,0.); vec3 n=normalize(p-c); vec3 r=reflect(d,n); vec3 e=ENV(r,.30); vec3 cs=min(vec3(4.),caus(p.xz*.030,1.6))*exp(-deep*.02); float rim=smoothstep(20.8,17.5,length(p.xz)); return vec3(.80,.74,.60)*(e*.42+key*(.02+.16*cs)*exp(-deep*.012)*lit+lampL(p,n,d,.6))*mix(.2,1.,rim); }
     float turb(vec3 p){ return mix(.030,.0045,smoothstep(.0,.95,day))*min(1.4,conc(p)*1.3)+.0016; }
     /* light gathered on the way: path from a along d for t millimetres */
     vec3 march(vec3 a,vec3 d,float t,vec3 back){ vec3 T=vec3(1.),L=vec3(0.); float dt=t/7.; for(int i=0;i<7;i++){ vec3 p=a+d*dt*(float(i)+.5); float c=conc(p), tb=turb(p), dp=max(0.,yL-p.y); vec3 s=sig(c); vec3 ll=lampP-p; float lq=dot(ll,ll); vec3 li=(key*exp(-s*dp*.55)*exp(-dp*.012)*.095*lit+mix(vec3(.0028,.0058,.0062),vec3(.006,.0055,.0045),min(1.,c*1.7))+lamp*exp(-s*sqrt(lq))*.15/(1.+lq*.016)); vec3 st=exp(-(s+tb)*dt); L+=T*li*tb*mix(vec3(.42,.93,1.),vec3(1.,.90,.72),min(1.,c*1.7))*dt; T*=st; } return back*T+L; }
     vec3 trace(vec3 a,vec3 d,out float t){ /* a is inside the liquid */
       vec3 acc=vec3(0.); float A=d.x*d.x+d.z*d.z,B=a.x*d.x+a.z*d.z,C=a.x*a.x+a.z*a.z-RR*RR; float tw=(-B+sqrt(max(0.,B*B-A*C)))/max(A,1e-5); float ts=d.y>1e-4?(yL-a.y)/d.y:1e5; vec3 cc=vec3(0.,yB+10.86-46.,0.),oc=a-cc; float b2=dot(oc,d),c2=dot(oc,oc)-46.*46.,h=b2*b2-c2; float tf=h>0.&&d.y<0.?-b2-sqrt(h):1e5; if(tf<0.)tf=1e5; vec3 pf=a+d*tf; if(length(pf.xz)>21.)tf=1e5;
       float tg=d.y<-1e-4?(yB+1.6-a.y)/d.y:1e5;
       if(ts<tw&&ts<tf){ /* mirror under the surface */ vec3 p=a+d*ts; vec2 w=vec2(0.); for(int i=0;i<4;i++){ vec2 q=p.xz-drop[i].xy; float r=length(q),ag=drop[i].z; if(ag>0.&&ag<4.) w+=q/max(r,.3)*sin(r*1.9-ag*13.)*exp(-ag*1.1-abs(r-ag*7.)*.35)*.16; } vec3 n=normalize(vec3(w.x+.012*sin(p.x*.9+time),-1.,w.y+.012*sin(p.z*1.1-time*1.2))); vec3 r=reflect(d,n); A=r.x*r.x+r.z*r.z;B=p.x*r.x+p.z*r.z;C=p.x*p.x+p.z*p.z-RR*RR; float t2=(-B+sqrt(max(0.,B*B-A*C)))/max(A,1e-5); vec3 q=p+r*t2; t=ts+t2; return march(a,d,ts,march(p,r,t2,wall(q,r,yL-q.y)*.94)); }
       if(tf<tw){ t=tf; return march(a,d,tf,floor_(pf,d,yL-pf.y)); }
       if(tg<tw){ t=tg; vec3 p=a+d*tg; return march(a,d,tg,vec3(.05,.035,.02)); }
       t=tw; vec3 p=a+d*tw; float lo=smoothstep(yB+1.5,yB+12.,p.y); return march(a,d,tw,wall(p,d,yL-p.y)*mix(.18,1.,lo)); }`;
    const mk=(fs,o={})=>{ const m=new THREE.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:'#include <common>\n#include <packing>\n'+shade+fs,...o}); m.envMap=env; return m; };
    /* the clean cut in front */
    this.sect=new THREE.Mesh(sectGeo(0),mk(`void main(){ vec3 v=normalize(W-cameraPosition); vec2 g=vec2(texture2D(dye,dUV(W+vec3(.4,0.,0.))).x-texture2D(dye,dUV(W-vec3(.4,0.,0.))).x,texture2D(dye,dUV(W+vec3(0.,.4,0.))).x-texture2D(dye,dUV(W-vec3(0.,.4,0.))).x);
      vec3 n=normalize(vec3(-g*.16,1.)); vec3 d=refract(v,n,1./1.335); float t; vec3 c=trace(vec3(W.xy,-.001),d,t); vec3 r=reflect(v,vec3(0.,0.,1.)); c+=ENV(r,.05)*.022; float e=yL-W.y; c*=1.-.55*exp(-pow((e-.55)/.32,2.)); float ml=.42+.75*pow(.5+.5*sin(W.x*.37+1.3*sin(W.x*.21+time*.4)+time*.3),2.); c+=key*.34*ml*exp(-pow((e-.13)/.065,2.))*(.4+.6*lit); gl_FragColor=vec4(c*(1.-dark),1.); }`));
    this.sect.renderOrder=-5; this.sect.material.depthWrite=true; this.sect.frustumCulled=false;
    /* the surface seen from above */
    const g=new THREE.CircleGeometry(RAD-.3,96,0,Math.PI); g.rotateX(-Math.PI/2); /* half disc behind the cut */
    this.top=new THREE.Mesh(g,mk(`void main(){ vec3 v=normalize(W-cameraPosition); vec2 w=vec2(0.); for(int i=0;i<4;i++){ vec2 q=W.xz-drop[i].xy; float r=length(q),ag=drop[i].z; if(ag>0.&&ag<4.) w+=q/max(r,.3)*sin(r*1.9-ag*13.)*exp(-ag*1.1-abs(r-ag*7.)*.35)*.22; }
      vec3 n=normalize(vec3(w.x+.02*sin(W.x*.8+time)+.012*sin(W.z*1.7-time*1.6),1.,w.y+.02*sin(W.z*.9+time*1.1))); float f=.02+.98*pow(1.-max(0.,dot(-v,n)),5.); vec3 r=reflect(v,n); vec3 re=ENV(r,.08)*1.2; vec3 d=refract(v,n,1./1.335); float t; vec3 c=trace(W-vec3(0.,.01,0.),d,t); gl_FragColor=vec4(mix(c,re,f)*(1.-dark),1.); }`,{side:THREE.DoubleSide}));
    this.g=new THREE.Group(); this.g.add(this.sect,this.top);
    /* bubbles: real spheres of gas, drawn as facing discs */
    const M=this.M=780, N=this.N=300+M, bg=new THREE.InstancedBufferGeometry(); bg.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3)); bg.setIndex([0,1,2,0,2,3]); this.bp=new Float32Array(N*4); this.bb=new THREE.InstancedBufferAttribute(this.bp,4); this.bb.setUsage(THREE.DynamicDrawUsage); bg.setAttribute('b',this.bb); bg.instanceCount=N; const r=rnd(5); this.cl=Array.from({length:M},(_,i)=>{ const a=(r()-.5)*2.72, q=.10+Math.pow(r(),3.1)*.92; return {a,h:3+r()*112,r:q,id:Math.pow((i+.5)/M,.8),g:0,st:0,x:0,y:0,z:0,v:0,k:r(),wait:0}; }); this.bs=Array.from({length:300},()=>({x:0,z:0,y:-999,r:0,s:r()*9,v:0,k:r()}));
    this.bub=new THREE.Mesh(bg,new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,premultipliedAlpha:true,vertexShader:'attribute vec4 b; varying vec2 q; varying float r; varying vec3 W; void main(){ q=position.xy; r=b.w; float zc=cameraPosition.z, k=(zc-.35)/(zc-b.z/1.335); vec3 c=vec3(cameraPosition.xy+(b.xy-cameraPosition.xy)*k,.35); vec4 p=viewMatrix*vec4(c,1.); p.xy+=q*b.w*1.04*k; W=b.xyz; gl_Position=projectionMatrix*p; }',
      fragmentShader:`${'#include <common>\n#include <packing>\n'} uniform samplerCube envMap; vec3 ENV(vec3 d,float r){return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb;} ${LIQ} varying vec2 q; varying float r; varying vec3 W; void main(){ float d=length(q)*1.04; if(d>1.||r<=0.) discard; float z=sqrt(1.-d*d); vec3 n=vec3(q*1.04,z); float dp=max(0.,yL-W.y); vec3 s=sig(base*.9+.1); vec3 T=exp(-s*(-W.z))*exp(-dp*.012); float aa=smoothstep(1.,.93,d);
        float rim=smoothstep(.62,.98,d); vec3 rr=reflect(vec3(0.,0.,-1.),n); vec3 e=ENV(rr,.03); float tir=smoothstep(.70,.80,d)*(1.-smoothstep(.93,1.,d)); vec3 c=e*T*(.10+.95*tir)*(n.y*.45+.62); float hi=pow(max(0.,dot(n,normalize(vec3(-.42,.62,.66)))),140.)*7.+pow(max(0.,dot(n,normalize(vec3(.35,-.62,.70)))),50.)*.5; c+=key*hi*.32*T*(.06+.94*lit); { vec3 l=lampP-W; float q=length(l); l/=q; vec3 lp=lamp*exp(-s*q)*.55/(1.+q*q*.012); vec3 h2=normalize(l+vec3(0.,0.,1.)); float cr=pow(max(0.,dot(normalize(vec3(n.xy,0.)+1e-4),-normalize(vec3(l.xy,.25)))),2.)*smoothstep(.25,.80,d)*(1.-smoothstep(.90,1.,d)); c+=lp*(pow(max(0.,dot(n,h2)),90.)*2.4+cr*.85+.05*(1.-rim)); } float a=rim*mix(.62,.80,1.-lit)+.05; gl_FragColor=vec4(c*aa*(1.-dark),a*aa); }`}));
    this.bub.material.envMap=env; this.bub.frustumCulled=false; this.bub.renderOrder=3; this.g.add(this.bub); this.drops=[];
  }
  drawTally(n){ /* 21 scratches in the lacquer: rg = slope, b = bare metal */
    if(n===this.nT) return; this.nT=n; const c=this.tc,x=c.getContext('2d'),W=c.width,S=W/40; x.globalCompositeOperation='source-over'; x.fillStyle='rgb(128,128,0)'; x.fillRect(0,0,W,c.height); const r=rnd(77); const line=(x0,y0,x1,y1,w)=>{ const m=26; const L=Math.hypot(x1-x0,y1-y0),nx=-(y1-y0)/L,ny=(x1-x0)/L; const bend=(r()-.5)*.5; for(let pass=0;pass<3;pass++){ const o=(pass-1)*.12+(r()-.5)*.05, k=pass===1?1:.5; let p=null; for(let i=0;i<=m;i++){ const t=i/m,j=(r()-.5)*.035, q=[x0+(x1-x0)*t+nx*(o+j+bend*Math.sin(t*3.14)),y0+(y1-y0)*t+ny*(o+j+bend*Math.sin(t*3.14))]; if(p){ const ww=w*k*(.55+.6*Math.sin(Math.min(1,t*1.15)*3.0))*S; for(const s of[-1,1]){ x.strokeStyle=`rgb(${128-s*nx*112|0},${128+s*ny*112|0},${pass===1?255:120})`; x.lineWidth=ww*.62; x.lineCap='round'; x.beginPath(); x.moveTo((p[0]+s*nx*w*.24)*S,(p[1]+s*ny*w*.24)*S); x.lineTo((q[0]+s*nx*w*.24)*S,(q[1]+s*ny*w*.24)*S); x.stroke(); } } p=q; } } };
    for(let i=0;i<21;i++){ const [X,Y,bar]=this.at(i); const a=[(r()-.5)*.7,(r()-.5)*.8,(r()-.5)*.7,(r()-.5)*.8]; if(i>=n) continue; bar?line(X-4.2,Y+1.5+a[1]*.6,X+4.3,Y-1.7+a[3]*.6,.27):line(X+a[0]*.7,Y-2.55+a[1]*.7,X+a[2]*.7-.2,Y+2.55+a[3]*.7,.235); }
    this.tt.needsUpdate=true; }
  /* where scratch n sits on the far wall, seen from the front: [x,y] at the depth of the lamp */
  spot(n){ const [X,Y]=this.at(n-1); return [28.4*Math.sin((X-20)/28.4)*.80,this.u.tyo.value-Y]; }
  /* scratch i: [mm from the left of the strip, mm from its top, is it the bar] */
  at(i){ const g=Math.floor(i/5),k=i%5; const x0=23.9+[0,.25,-.2,.15,0][g], y=8+this.step*g; return k<4?[x0+k*1.92,y+(k-1.5)*.10,false]:[x0+2.9,y,true]; }
  layout(mac){ const u=this.u; const yL=H-(mac?MAC.level:TRU.level), yB=H-(mac?MAC.bottom:H); u.yL.value=yL;u.yB.value=yB; const h=yL-yB; if(this.sm!==!!mac){ this.sm=!!mac; const o=this.sect.geometry; this.sect.geometry=this.gs[mac?1:0]||(this.gs[mac?1:0]=sectGeo(h)); } this.sect.position.set(0,yB,0); this.top.position.y=yL; u.dom.value.set(H-MAC.bottom,MAC.bottom-MAC.level,0,0); if(!mac) u.dom.value.set(yB,MAC.bottom-MAC.level,0,0); u.mac.value=mac; }
  update(dt,p,ctx){ /* p: 0..1 through the 21 days */
    const u=this.u, calm=ctx.calm===undefined?1:ctx.calm; dt*=calm; this.t+=dt; u.time.value=this.t; if(ctx.vis||ctx.near) this.ca.run(this.t); u.day.value=p; const dp=Math.max(0,p-this.p0); this.p0=p; u.base.value=.02+.98*Math.pow(clamp(p*1.06),.9); u.lit.value=lerp(.85,1-.965*ss(0,.14,p),ctx.cm); 
    const em=[]; if(ctx.vis){ if(dp>0||this.pour>0){ this.pour=clamp((this.pour||0)+dp*16,0,1); } this.pour=Math.max((this.pour||0)*Math.exp(-dt*1.5),p<.9?.24*(ctx.leak||0):0); const rt=ctx.root; if(this.pour>.02&&p<.95&&rt){ const a=this.t*1.3, k=this.pour*dt; rt.forEach((q,i)=>em.push({x:q[0]+.012*Math.sin(a*(1.1+i*.3)+i*2),y:q[1],r:.020+.006*i,fy:-(3.4+i)*k,fx:1.6*Math.sin(a*1.7+i*2.1)*k,q:k*(4.2-i*.6)})); }
      if(ctx.stir){ const s=ctx.stir; em.push({x:s.x,y:s.y,r:.06,fx:s.fx,fy:s.fy,q:0}); if(Math.abs(s.fx)+Math.abs(s.fy)>.002) this.idle=0; }
      if(ctx.shake) em.push({x:.3,y:.5,r:.22,fy:ctx.shake},{x:.75,y:.4,r:.2,fy:-ctx.shake*.8});
      this.f.step(Math.min(dt,.033),em,.55); u.dye.value=this.f.tex; }
    /* bubbles come off the wall and the root, more of them in the first week */
    const yL=u.yL.value,yB=u.yB.value; const lively=ctx.vis?lerp(1,.16,ss(.1,1,p)):0; let k=0; for(const b of this.bs){ if(b.y<-900){ b.s-=dt*(.4+lively*4.5); if(b.s<0&&ctx.vis){ const a=(Math.random()-.5)*2.7, rr=ctx.half; b.a=a; b.R=RAD-1.4-Math.random()*Math.random()*22; b.x=Math.sin(a)*b.R; b.z=-Math.abs(Math.cos(a))*b.R-.8; b.y=lerp(Math.max(yB+3,ctx.y-rr*1.1),Math.min(yL-4,ctx.y+rr*.8),Math.random()); b.r=.09+Math.pow(Math.random(),2.6)*.80; b.g=0; } }
      else { b.g=Math.min(1,b.g+dt*1.4); const v=2.2+b.r*13; b.y+=v*dt*ss(.5,1,b.g); b.x+=Math.sin(this.t*(3+b.k*3)+b.k*20)*dt*(.5+b.r); if(b.y>yL-b.r*.9){ b.y=yL-b.r*.9; b.pop=(b.pop||0)+dt; if(b.pop>.35+b.k*1.2){ b.y=-999; b.pop=0; b.s=Math.random()*3; } } }
      this.bp[k++]=b.x;this.bp[k++]=b.y;this.bp[k++]=b.z;this.bp[k++]=b.y<-900||(!ctx.mac&&b.y>yL)?0:b.r*Math.sqrt(b.g||0); }
    const cz=ctx.cam[1], cy=ctx.cam[0], pj=(v,z,c)=>c+(v-c)*(cz-.35)/(cz-z/1.335), up=[], P=ctx.stir&&ctx.touch?ctx.touch:null, full=ctx.vis?.05+1.05*clamp(p*1.25):0; for(const b of this.cl) if(b.st) up.push(b);
    for(const b of this.cl){ if(!b.st){ b.x=Math.sin(b.a)*(27.9-b.r*.7); b.z=-Math.cos(b.a)*(27.9-b.r*.7); b.y=yB+b.h; b.wait-=dt; const T=b.id<full&&b.wait<=0?1:0; b.g+=(T-b.g)*Math.min(1,dt*(T?.9:5)); if(ctx.vis&&b.g>.25&&Math.abs(b.y-ctx.y)<ctx.half+3){ let go=0; if(P){ const X=pj(b.x,b.z,0),Y=pj(b.y,b.z,cy),dx=X-P[0],dy=Y-P[1]; if(dx*dx+dy*dy<7.5+b.r*4) go=1; } if(!go) for(const q of up){ const dx=q.x-b.x,dy=q.y-b.y,s=(q.r+b.r)*1.25; if(dx*dx+dy*dy<s*s){ go=1; break; } } if(go){ b.st=1; b.v=0; } } }
      else { const V=5+b.r*22; b.v+=(V-b.v)*Math.min(1,dt*3.2); b.y+=b.v*dt; b.x+=Math.sin(this.t*(5+b.k*4)+b.k*20)*dt*(1.2+b.r*2.4); b.z+=dt*(1.2+b.k); if(b.y>yL-b.r*.9||b.y>ctx.y+ctx.half+6){ b.st=0; b.g=0; b.wait=1.5+b.k*5; } }
      const show=b.g>.03&&(ctx.mac||b.y<yL-b.r); this.bp[k++]=b.x;this.bp[k++]=b.y;this.bp[k++]=b.z;this.bp[k++]=show?b.r*Math.sqrt(b.g):0; }
    this.bb.needsUpdate=true;
    this.drawTally(ctx.days); return ctx.vis&&calm>.002; }
}
