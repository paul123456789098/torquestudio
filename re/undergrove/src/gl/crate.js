import {THREE,clamp,lerp,ss,rnd} from './core.js';
import {sweep,profile,RAD,H} from './can.js'; import {ENVFS,canMaterial} from './canmat.js'; import {SUNFS} from './sun.js';
/* twelve cans in a corrugated tray, seen from above */
export const ZC=470, TX=430, NX=4, NZ=3, CELL=58.4; const TW=NX*CELL+3, TD=NZ*CELL+3, TH=64, T=3.4;
function kraft(env,sun,print){
  const u={envMap:{value:env},pr:{value:print},sSeed:{value:0},...sun.u};
  const m=new THREE.ShaderMaterial({uniforms:u,side:THREE.DoubleSide,vertexShader:'attribute vec4 s; varying vec4 q; varying vec3 W,N,O; void main(){ q=s; O=position; vec4 w=modelMatrix*vec4(position,1.); W=w.xyz; N=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }',
   fragmentShader:`#include <common>
   uniform sampler2D pr; varying vec4 q; varying vec3 W,N,O; ${ENVFS} ${SUNFS}
   float h1(vec2 p){ vec3 a=fract(vec3(p.xyx)*.1031); a+=dot(a,a.yzx+33.33); return fract((a.x+a.y)*a.z); } float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1.,0.)),f.x),mix(h1(i+vec2(0.,1.)),h1(i+vec2(1.,1.)),f.x),f.y); }
   void main(){ vec3 n=normalize(N); vec3 V=normalize(W-cameraPosition); if(dot(n,V)>0.) n=-n; vec2 p=q.xy; float fib=n2(p*vec2(1.1,9.))*.5+n2(p*vec2(3.7,2.1)+7.)*.3+n2(p*11.)*.2; vec3 al=mix(vec3(.300,.178,.092),vec3(.455,.300,.170),fib); al*=1.-.30*smoothstep(.80,.92,n2(p*vec2(.9,6.5)+31.)); float ao=1.;
     if(q.z>.5&&q.z<1.5){ /* raw edge: two liners and the wave between them */ float d=p.y/${T.toFixed(1)}, w=.5+.36*sin(p.x*6.2832/6.6); float px=fwidth(d); float line=smoothstep(.10+px,.10,abs(d-w)), li=smoothstep(.085+px,.085,min(d,1.-d)); float k=max(line,li); al=mix(al*.10,al*1.05,k); }
     else { float fl=.5+.5*sin(p.x*6.2832/6.6); al*=.955+.06*fl; if(q.z>1.5&&q.z<2.5){ float t=texture2D(pr,vec2(p.x/240.+.5,1.-p.y/64.)).r; al=mix(al,vec3(.0075,.040,.024)*(.75+.5*fib),t*(.90-.25*smoothstep(.55,.9,n2(p*14.)))); } if(q.z>2.5) ao=mix(.16,1.,smoothstep(0.,64.,W.y))*mix(.25,1.,smoothstep(-2.,30.,abs(O.x)-90.)*0.+.35); }
     float vis=sunVis(W,n,.6,14); vec3 E=sCol*vis*max(0.,dot(n,sDir))/3.14159+ENV(n,1.)*ao*mix(.55,1.,smoothstep(0.,26.,W.y)); vec3 h=normalize(sDir-V); gl_FragColor=vec4(al*E+sCol*vis*pow(max(0.,dot(n,h)),18.)*.010,1.); }`}); m.envMap=env; return m; }
function trayGeo(){ const P=[],N=[],S=[],I=[]; const quad=(a,b,c,d,n,s)=>{ const o=P.length/3; for(const[v,q]of[[a,s[0]],[b,s[1]],[c,s[2]],[d,s[3]]]){ P.push(...v); N.push(...n); S.push(...q); } I.push(o,o+1,o+2,o,o+2,o+3); }; const X=TW/2,Z=TD/2;
  const side=(ax,x0,x1,o,sg,pr)=>{ const at=(u,y,d)=>ax?[sg*(o-d),y,u]:[u,y,sg*(o-d)]; const n=ax?[sg,0,0]:[0,0,sg], m=ax?[-sg,0,0]:[0,0,-sg]; quad(at(x0,0,0),at(x1,0,0),at(x1,TH,0),at(x0,TH,0),n,[[x0,0,pr?2:0,0],[x1,0,pr?2:0,0],[x1,TH,pr?2:0,0],[x0,TH,pr?2:0,0]]); quad(at(x0,0,T),at(x1,0,T),at(x1,TH,T),at(x0,TH,T),m,[[x0,0,3,0],[x1,0,3,0],[x1,TH,3,0],[x0,TH,3,0]]); quad(at(x0,TH,0),at(x1,TH,0),at(x1,TH,T),at(x0,TH,T),[0,1,0],[[x0,0,1,0],[x1,0,1,0],[x1,T,1,0],[x0,T,1,0]]); };
  side(0,-X-T,X+T,Z+T,1,true); side(0,-X-T,X+T,Z+T,-1,false); side(1,-Z,Z,X+T,1,false); side(1,-Z,Z,X+T,-1,false); quad([-X,T,-Z],[X,T,-Z],[X,T,Z],[-X,T,Z],[0,1,0],[[-X,-Z,3,0],[X,-Z,3,0],[X,Z,3,0],[-X,Z,3,0]]);
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3)); g.setAttribute('s',new THREE.Float32BufferAttribute(S,4)); g.setIndex(I); return g; }
export class Crate{
  constructor(w,row){ this.w=w; this.row=row; this.mix=[0,1,2,3,4,0,1,2,3,4,0,4]; this.hot=-1; this.c=[]; this.onchange=null; }
  init(){
    const w=this.w, env=w.env.studio, S=w.sh; const g=this.g=new THREE.Group(); g.position.set(TX,0,ZC); const c=document.createElement('canvas'); c.width=2048;c.height=546; const x=c.getContext('2d'); x.fillStyle='#000'; x.fillRect(0,0,2048,546); x.scale(2048/240,546/64); x.fillStyle='#fff'; x.textBaseline='alphabetic'; x.font='21px Sport'; x.letterSpacing='-.95px'; x.textAlign='left'; x.fillText('Undergrove',12,39); x.letterSpacing='0px'; x.font='600 5.6px Hanken'; x.textAlign='right'; x.fillText('This way up,',228,31.5); x.fillText('roots down.',228,39); const t=new THREE.CanvasTexture(c); t.flipY=false; t.anisotropy=8; t.colorSpace=THREE.NoColorSpace;
    this.tray=new THREE.Mesh(trayGeo(),kraft(env,S,t)); g.add(this.tray); const pr=profile.outer.filter(v=>v[1]>30), body=sweep([[RAD,18],...pr.filter((v,i)=>i%3===0||i>pr.length-3)],-180,180,64); const r=rnd(8); this.mats=w.inks.map((k,f)=>{ const m=canMaterial({label:this.row.mats[f].uniforms.label.value,env,sun:S,ink:k,deep:1,dn:.42,dew:{uWet:{value:this.row.mats.wet1},uRun:w.dew.uRun0}}); m.uniforms.dofs.value=(f+1)*37.7; m.uniforms.fineD.value=0; return m; });
    for(let i=0;i<12;i++){ const G=new THREE.Group(), q={g:G,i,y:0,vy:0,a:r()*6.28,sp:0,ta:0,f:this.mix[i],hop:0,x:((i%NX)-(NX-1)/2)*CELL,z:(Math.floor(i/NX)-(NZ-1)/2)*CELL}; q.a0=(r()-.5)*.9; q.a=q.a0; q.body=new THREE.Mesh(body,this.mats[q.f]); q.pn=new THREE.Mesh(w.geo.panel_lite,this.row.lids[q.f]); q.pn.position.y=profile.panelY; const tb=new THREE.Mesh(w.geo.tab_lite,w.tab.material); tb.position.y=profile.panelY+.62; const lid=q.lid=new THREE.Group(); lid.rotation.y=r()*6.28; lid.add(q.pn,tb); G.add(q.body,new THREE.Mesh(this.row.rim.seam,w.alM),new THREE.Mesh(this.row.rim.ring,w.alM),lid); G.position.set(q.x,T,q.z); g.add(G); this.c.push(q); }
    this.casters=[[this.tray,null],...this.c.flatMap(q=>[[q.body,null],[q.g.children[1],null]])]; }
  set(i,f,del=0){ const q=this.c[i]; if(this.mix[i]===f) return; this.mix[i]=f; q.next=f; q.wait=del; q.jump=1; this.onchange&&this.onchange(); }
  fill(f){ for(let i=0;i<12;i++) this.set(i,f,(i%NX+Math.floor(i/NX))*.055); }
  /* one more or one less of a flavour, taken from whichever there is most of */
  step(f,d){ const n=this.counts(); if(d>0){ if(n[f]===12) return; let m=-1; n.forEach((v,k)=>{ if(k!==f&&(m<0||v>n[m])) m=k; }); const i=this.mix.lastIndexOf(m); this.set(i,f); } else { if(!n[f]) return; let m=-1; n.forEach((v,k)=>{ if(k!==f&&(m<0||v<n[m])) m=k; }); this.set(this.mix.lastIndexOf(f),m); } }
  counts(){ const n=[0,0,0,0,0]; for(const f of this.mix) n[f]++; return n; }
  /* which lid is under the pointer */
  seek(m,cam){ const v=this._v||(this._v=new THREE.Vector3()); v.set(m.nx,m.ny,.5).unproject(cam).sub(cam.position).normalize(); const t=(H+T-cam.position.y)/v.y, x=cam.position.x+v.x*t-TX, z=cam.position.z+v.z*t-ZC; const ix=Math.round(x/CELL+(NX-1)/2), iz=Math.round(z/CELL+(NZ-1)/2); return ix>=0&&ix<NX&&iz>=0&&iz<NZ&&Math.hypot(x-(ix-(NX-1)/2)*CELL,z-(iz-(NZ-1)/2)*CELL)<29?iz*NX+ix:-1; }
  update(c,on){
    this.g.visible=on; this.w.stage.u.rk.value=on?1:0; if(!on){ this.hot=-1; return false; } this.w.stage.u.rect.value.set(TX,ZC,TW/2+T,TD/2+T); let live=false; const m=c.mouse, cam=c.cam; this.hot=m.in&&this.reach?this.seek(m,cam):-1;
    for(const q of this.c){ if(q.jump){ q.wait-=c.dt; live=true; if(q.wait<=0){ q.jump=0; q.vy=330; q.sp=9.5; } } if(q.next!==undefined&&q.y>30&&q.vy<140){ q.f=q.next; q.next=undefined; q.body.material=this.mats[q.f]; q.pn.material=this.row.lids[q.f]; }
      const T0=this.hot===q.i?9:0; const air=q.y>T0+.5&&(q.vy>0||q.y>T0+2); if(air&&q.sp>0){ q.vy-=1150*c.dt; } else { q.vy+=((T0-q.y)*260-q.vy*(q.sp>0?9:20))*c.dt; if(q.sp>0&&Math.abs(q.vy)<30) q.sp=0; } q.y+=q.vy*c.dt; if(q.y<0){ q.y=0; q.vy=q.vy<-60?-q.vy*.26:0; if(q.next!==undefined){ q.f=q.next; q.next=undefined; q.body.material=this.mats[q.f]; q.pn.material=this.row.lids[q.f]; } }
      if(q.sp>0) q.a+=q.sp*c.dt; else { let d=(q.a0-q.a)%6.28318; if(d>3.14159)d-=6.28318; if(d<-3.14159)d+=6.28318; q.a+=d*Math.min(1,c.dt*6); if(Math.abs(d)>.004) live=true; } if(Math.abs(q.vy)>.3||Math.abs(q.y-T0)>.05||q.sp>0) live=true; else { q.y=T0; q.vy=0; } q.g.position.y=T+q.y; q.g.rotation.y=q.a; }
    return live; }
  sig(){ return this.g.visible?this.c.map(q=>q.y.toFixed(1)).join():''; }
}
