// World B: a field of game tiles. The bomb and the letters slam into it, the last blast turns every tile to its cover
import * as THREE from 'three';
import {bindFrame,U,LIGHT,lods,thing,coreBall,bothFaces} from './jewel.js';
import {clamp,mix,seg,smooth,easeOut,easeIO,halton} from './stage.js';
const D=Math.PI/180,V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),Qe=(x,y,z,o='XYZ')=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x,y,z,o));
const FOV=30,TF=Math.tan(15*D),KL=1.86,RB=.735*KL,NX=19,NZ=15,PX=.985,PZ=.672,KT=.62,ZF=2.27; // ZF front edge of the platform
export const TB={B:.02,O:.13,M:.24,charge:[.40,.50],boom:.505,cam:[.47,.74],panel:.60};
export function createB(S,G,T){
  const {gl}=S,sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(FOV,1,.05,60);const objs=[];sc.matrixAutoUpdate=false;
  const add=(geo,o={},inst=0)=>thing(sc,objs,geo,o,inst);
  const bg=S.quadMat(LIGHT+`uniform mat4 iVP;uniform vec3 uCam;uniform float uZF;void main(){vec4 q=iVP*vec4(v*2.-1.,1.,1.);vec3 d=normalize(q.xyz/q.w-uCam);vec3 c=mix(vec3(.0085,.0050,.0290),vec3(.026,.012,.075),exp(-pow(length((v-vec2(.5,.8))*vec2(1.1,1.6)),2.)*4.));
      if(d.y<-.001){float t=-uCam.y/d.y;vec3 p=uCam+d*t;if(p.z>uZF)discard;float k=exp(-dot(p.xz,p.xz)*.018);vec3 irr=softDiff(p,vec3(0,1,0),1.)*.3183;c=mix(c,vec3(.010,.006,.030)*irr*.35,smoothstep(16.,9.,length(p.xz)));}
      o=vec4(c,1.);}`,{...U,iVP:{value:new THREE.Matrix4()},uCam:{value:V()},uZF:{value:ZF-.05}});const floor=S.backdrop(bg);sc.add(floor);
  // ---------- tiles
  const NT=NX*NZ,to={iso:1,pat:3,patP:[0,0,260,34],map:T.field,tint:[.066,.030,.30],coat:.24},tiles=add(lods(G,'plaque','ls'),to,NT),tilesF=add(lods(G,'plaque','sx'),to,NT),tl=[];
  {const used=[];for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i;let c=((i*5+j*11)%64+64)%64;const near=[[-1,0],[-2,0],[0,-1],[-1,-1],[1,-1],[2,-1],[0,-2],[-2,-1],[-3,0],[3,-1],[-3,-1],[-4,0]];let g=0;while(near.some(([a,b])=>used[(j+b)*NX+i+a]===c&&i+a>=0&&i+a<NX)&&g++<64)c=(c+7)%64;used[k]=c;
      const col=c%8,row=c>>3;tl.push({uv:[(col*384+4)/3072,1-(row*256+3+250)/2048,376/3072,250/2048],x:(i-(NX-1)/2)*PX,z:ZF-.36-(NZ-1-j)*PZ,h:0,tx:0,ty:0,cover:c});}}
  // ---------- letters and the bomb
  const LX={B:-2.20,O:-1.33,M:1.25},BX=.62,Y0=.05,ZL=-.42;let mode={pt:false},dz=0;const P0={B:V(LX.B*KL,Y0,ZL),O:V(LX.O*KL,Y0,ZL),M:V(LX.M*KL,Y0,ZL),bomb:V(BX*KL,Y0+RB,ZL+.55*KL)},K0={B:KL,O:KL,M:KL},Z0={B:ZL,O:ZL,M:ZL,bomb:ZL};let PS=P0,KS=K0,ZR=Z0;const let_={};for(const k of['B','O','M'])let_[k]={m:add(lods(G,k),{pat:1,patP:[BX-LX[k],.735,430,26]}),x:LX[k]*KL};
  const shell=[],R0=Qe(.02,-.10,-.20,'ZYX');const plate=(k,ry,lat,lon)=>{const g=lods(G,k,'dls',q=>ry&&q.rotateY(ry));const la=lat*D;shell.push({m:add(g,{pat:2,patP:[0,0,110,13]}),n:V(Math.cos(la)*Math.sin(lon),Math.sin(la),Math.cos(la)*Math.cos(lon))});};
  plate('p_front',0,0,0);const w0=(46+268/12)*D;for(let i=0;i<6;i++){const a=w0+i*268/6*D;plate('p_mid',a,0,a);}for(let i=0;i<8;i++){plate('p_up',i*Math.PI/4,44,i*Math.PI/4);plate('p_low',i*Math.PI/4,-42,i*Math.PI/4);}
  shell.push({m:add(lods(G,'neck'),{side:THREE.DoubleSide,knurl:1}),n:V(0,1,0)});shell.push({m:add(lods(G,'plug'),{side:THREE.DoubleSide}),n:V(0,-1,0)});const badge=add(lods(G,'badge')),heart=add(coreBall(),{metal:[.07,.06,.11]});heart.renderOrder=1;
  let seed=5;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};shell.forEach(s=>{s.v=s.n.clone().multiplyScalar(4+R()*4).add(V((R()-.5)*3,8+R()*5,(R()-.5)*2+1.5));s.ax=V(R()-.5,R()-.5,R()-.5).normalize();s.w=4+R()*8;});shell[shell.length-1].v.set(-11,7,-4);
  const NC=70,coins=add(lods(G,'coin','ls'),{pat:4,patP:[0,0,84,19],coin:1,iso:1},NC),loops=add(bothFaces(lods(G,'r_loop','ls')),{},NC),cs=Array.from({length:NC},()=>({p:V(R()-.5,R()-.5,R()-.5).multiplyScalar(1.1),v:V((R()-.5)*13,7+R()*9,(R()-.5)*9+1),q:Qe(R()*6,R()*6,R()*6),ax:V(R()-.5,R()-.5,R()-.5).normalize(),w:5+R()*12}));
  const panel=add(lods(G,'panel'),{pat:1,patP:[0,0,300,20],tint:[.050,.024,.25],coat:.30});
  // front edge of the platform
  const edge=(()=>{const prof=[];for(let i=0;i<=8;i++){const a=Math.PI/2*(1-i/8);prof.push([ZF-.05+Math.cos(a)*.05,-.05+Math.sin(a)*.05,Math.cos(a),Math.sin(a)]);}prof.push([ZF,-.16,1,0],[ZF-.018,-.165,1,.2],[ZF-.018,-.19,1,0],[ZF-.004,-.195,1,-.2],[ZF-.004,-2.2,1,0]);const P=[],Q=[],A=[],Sx=[],M=[],I=[];prof.forEach(([z,y,nz,ny],i)=>{for(const x of[-14,14]){P.push(x,y,z);const l=Math.hypot(nz,ny);Q.push(0,ny/l,nz/l);A.push(i<9?1:i<14?.42:.10);Sx.push(.2);M.push(0);}if(i){const a=i*2;I.push(a-2,a,a+1,a-2,a+1,a-1);}});const g=new THREE.BufferGeometry(),at=(k,a,z)=>g.setAttribute(k,new THREE.BufferAttribute(new Float32Array(a),z));at('position',P,3);at('normal',Q,3);at('aAO',A,1);at('aS',Sx,1);at('aM',M,1);g.setIndex(I);const e=add(g,{metal:[.16,.13,.30]});e.frustumCulled=false;return e;})();
  const coreM=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{uP:{value:V()},uR:{value:1},uE:{value:0}},vertexShader:'uniform vec3 uP;uniform float uR;out vec2 p;void main(){p=position.xy*2.;vec4 c=viewMatrix*vec4(uP,1.);c.xy+=position.xy*2.*uR;gl_Position=projectionMatrix*c;}',fragmentShader:'precision highp float;in vec2 p;out vec4 o;uniform float uE;void main(){float d=length(p);if(d>1.)discard;float f=exp(-d*d*5.)-exp(-5.);float a=atan(p.y,p.x);float st=.72+.28*sin(a*9.+3.*sin(a*4.))*sin(a*23.+1.7);vec3 c=mix(vec3(1.,.12,.045),vec3(1.,.74,.42),pow(max(1.-d*1.7,0.),1.5));o=vec4(c*f*mix(st,1.,exp(-d*7.))*uE,0.);}'});const core=new THREE.Mesh(new THREE.PlaneGeometry(1,1),coreM);core.frustumCulled=false;core.renderOrder=5;core.visible=false;sc.add(core);
  // ---------- light
  const L=S.lamp;const rig0=[L([-3.8,7.4,4.6],[0,.8,0],5.0,2.6,[17,15.6,15.4]),L([7.2,3.0,-3.0],[0,.9,0],.9,5.0,[10,5.5,36]),L([-7.4,2.4,-2.0],[0,.9,0],.7,4.6,[34,5.0,10]),L([.6,5.6,-6.4],[0,.8,0],8.0,1.0,[12,9.5,18]),L([6.6,4.4,6.4],[0,.8,0],2.0,3.4,[9,7.8,9]),L([-1.0,2.2,10.4],[0,1.,0],7.0,.8,[5,4.3,4.6])];
  const rig1=[L([-9.4,7.4,4.6],[0,0,0],5.0,2.6,[34,31,30]),L([10.5,3.2,-2.2],[0,.0,0],1.1,4.6,[12,7.5,32]),L([-10.5,2.6,-1.6],[0,.0,0],.9,4.2,[28,5.0,10]),L([.6,3.4,-11.6],[0,.0,0],8.0,1.0,[12,10,15]),L([9.0,6.0,6.4],[0,.0,0],3.4,2.2,[19,17,17.6]),L([0,2.0,11.4],[0,.0,0],7.0,1.0,[8,7,7.2])];
  const rig0t=[L([-4.6,8.4,6.4],[0,.8,-.6],5.4,3.0,[21,19.4,19.4]),L([6.2,3.0,-3.6],[0,.9,-.6],.9,5.0,[10,5.5,36]),L([-6.2,2.4,-2.8],[0,.9,-.6],.7,4.6,[34,5.0,10]),L([.4,3.4,-9.0],[0,.8,-.6],8.0,1.0,[9,7,14]),L([5.6,5.4,8.0],[0,.8,0],2.4,3.4,[11,9.4,11]),L([-1.0,2.2,12.4],[0,1.,0],7.0,.8,[5,4.3,4.6])];
  const mixRig=(a,b,t)=>a.map((l,i)=>{const m=b[i],f=(p,q)=>p.map((v,k)=>mix(v,q[k],t));return{c:f(l.c,m.c),u:l.u.clone().lerp(m.u,t),v:l.v.clone().lerp(m.v,t),e:f(l.e,m.e),k:1};});
  const room=S.room(`float y=n.y;c=mix(vec3(.022,.010,.045),vec3(.075,.050,.19),smoothstep(-.7,.5,y));float a=atan(n.x,-n.z);c+=vec3(.95,.80,.70)*smoothstep(.45,.85,y)*(.35+.65*smoothstep(-.2,.75,sin(a*3.+.6)))*.42;c+=vec3(.42,.31,.30)*smoothstep(.25,.95,n.z)*smoothstep(-.25,.3,y)*.45;`);
  // ---------- events: every one is a clock that runs forward when passed and back when returned
  const ev={bomb:{t:0,max:3},B:{t:0,max:3},O:{t:0,max:3},M:{t:0,max:3},boom:{t:0,max:3},panel:{t:0,max:3}};const YP=.60,k1=(W,H)=>W/H<1.05?Math.max(1,H/2/TF/(W*.9/3.3)/7.5):Math.max(1,1.70*H/W);const TFALL=.40,WV=8.5;
  const B={cam,sc,ev,objs,off:0,flash:0,rays:[.5,.5,0],stats:{},hover:null,panelP:V(),clicks:[],KL,LX,tl};
  const _p=V(),_q=new THREE.Quaternion(),_q2=new THREE.Quaternion(),_s=V(),_m=new THREE.Matrix4(),_m2=new THREE.Matrix4();
  const slot=k=>PS[k].clone();
  const run=(e,on,dt)=>{const a=e.t;if(on)e.t=Math.min(e.max,e.t+dt);else e.t=e.t>1.1?1.1:Math.max(0,e.t-dt*1.7);return a!==e.t;};
  const proj=p=>{_p.copy(p).project(cam);return[(_p.x*.5+.5)*S.W,(.5-_p.y*.5)*S.H,_p.z];};B.proj=proj;
  // st4: {p pin progress, d entry distance in px (0..H), H,W, hand:{x,y,r,q} pose of the bomb when it left the table}
  B.update=(s4,dt,st)=>{const {p,d,H,W}=s4;let busy=false;const asp=W/H;
    const on={bomb:!!s4.handOn,B:p>=TB.B&&d>=H*.98,O:p>=TB.O,M:p>=TB.M,boom:p>=TB.boom,panel:p>=TB.panel&&ev.boom.t>.95};for(const k in ev)if(run(ev[k],on[k],dt))busy=true;
    if(ev.boom.t<=0&&!on.boom&&ev.panel.t>0)ev.panel.t=0;
    // camera
    const c=smooth(seg(p,...TB.cam)),mp=mode.pt,el=mix(mp?mode.el:27,64,c)*D,dist=mix(mp?mode.dist:11.9*Math.max(1,1.70/asp),7.5*k1(W,H),c),tx=mix(mp?0:-.04,.0,c),ty=mix(mp?0:2.34,.0,c),tz=mix(mp?mode.tz:-.35,.18,c);let shx=0,shy=0;for(const k in ev){const e=ev[k];const tt=e.t-(k==='boom'?0:TFALL);if(tt>0&&tt<.6){const a=(k==='boom'?.10:k==='panel'?.035:.05)*Math.exp(-tt*9);shx+=a*Math.sin(tt*71);shy+=a*Math.cos(tt*58);}}
    cam.position.set(tx+(st.px||0)*.16*(1-c),ty+dist*Math.sin(el)+shy,tz+dist*Math.cos(el));cam.lookAt(tx+shx*.4,ty+shy*.4,tz);cam.fov=FOV;cam.aspect=asp;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);B.off=s4.off;
    // bomb: from the table edge into the word
    const charge=smooth(seg(p,...TB.charge)),bt=ev.boom.t,bs=slot('bomb');const e0=ev.bomb.t,b0=on.bomb||e0>0;let bp=bs.clone(),bq=R0.clone();
    if(s4.hand){const h=s4.hand;const px=h.x/W*2-1,py=1-(h.y)/H*2;const dir=V(px*TF*asp,py*TF,-1).applyQuaternion(cam.quaternion);const dd=RB/(h.r/(H/2)*TF);const P0=cam.position.clone().addScaledVector(dir,dd/dir.length()*Math.hypot(px*TF*asp,py*TF,1));const q0=cam.quaternion.clone().multiply(h.q);
      const f=clamp(e0/TFALL),g=f*f;if(f<1){bp.set(mix(P0.x,bs.x,f),mix(P0.y,bs.y,g),mix(P0.z,bs.z,easeOut(f,1.4)));bq=q0.slerp(R0,smooth(f));}}
    const bounce=(t,a=.16,T=.24)=>{const q=t-TFALL;return q>0&&q<T?a*4*(q/T)*(1-q/T):0;};bp.y+=bounce(e0);
    const bombOn=b0&&bt<=0;B.bombOn=b0;
    shell.forEach((s,i)=>{s.m.visible=bombOn||(bt>0&&bt<1.25);if(!s.m.visible)return;const uu=s.m.userData.u;uu.uGlow.value=bt>0?18*Math.exp(-bt*8):charge*charge*22;
      if(bt<=0){_p.copy(s.n).multiplyScalar(charge*charge*.03).applyQuaternion(bq).multiplyScalar(RB).add(bp);if(charge>0)_p.x+=Math.sin(st.t*90+i)*charge*charge*.006;s.m.matrix.compose(_p,bq,_s.setScalar(RB));}
      else{const t=bt;_p.copy(s.n).multiplyScalar(.98).applyQuaternion(bq).multiplyScalar(RB).add(bp).addScaledVector(s.v,t*1.25);_p.y-=6*t*t;_q.setFromAxisAngle(s.ax,s.w*t).multiply(bq);s.m.matrix.compose(_p,_q,_s.setScalar(RB));_m.makeTranslation(-s.n.x*.95,-s.n.y*.95,-s.n.z*.95);s.m.matrix.multiply(_m);}});
    heart.visible=bombOn;if(bombOn){heart.matrix.compose(bp,bq,_s.setScalar(RB));heart.userData.u.uGlow.value=charge*charge*22;}
    badge.visible=shell[0].m.visible;badge.matrix.copy(shell[0].m.matrix);
    coins.visible=loops.visible=bt>0&&bt<1.35;if(coins.visible){cs.forEach((c,i)=>{const t=bt;_p.copy(c.p).add(bs).addScaledVector(c.v,t);_p.y-=7*t*t;_q.setFromAxisAngle(c.ax,c.w*t).multiply(c.q);for(const m of[coins,loops]){_m.compose(_p,_q,_s.setScalar(.24));m.setMatrixAt(i,_m);m.userData.B.setXYZW(i,_q.x,_q.y,_q.z,_q.w);}});for(const m of[coins,loops]){m.instanceMatrix.needsUpdate=true;m.userData.B.needsUpdate=true;}}
    // letters
    for(const k in let_){const l=let_[k],t=ev[k].t;l.m.visible=t>0&&bt<1.1;if(!l.m.visible)continue;const f=clamp(t/TFALL),w=t-TFALL;const tilt=(k==='O'?-1:1)*(f<1?(1-f)*.45:.05*Math.exp(-w*7)*Math.sin(w*26));_p.copy(slot(k));_p.y+=(1-f*f)*(mp?1.25:9.5)+bounce(t,.12,.2)+Math.abs(tilt)*.25;if(mp)_p.x+=(k==='M'?1:-1)*(1-f)*4.6;
      _q.copy(Qe(f<1?(1-f)*.3:0,(k==='M'?-.05:.04),tilt));const cx=G[k].boundingSphere.center,KL=KS[k];
      if(bt>0){const T=bt,dx=k==='M'?7:k==='O'?-3.6:-8;_p.x+=dx*T;_p.y+=(k==='O'?17:15)*T-7*T*T;_p.z+=(k==='O'?2:3.4)*T;_q.premultiply(Qe(T*(k==='O'?3.4:-2.6),T*1.2,T*(k==='M'?-2.6:2.4)));}
      _m.compose(_p,_q,_s.setScalar(KL));if(bt>0){_m.compose(_p.add(_s.set(cx.x*KL,cx.y*KL,0)),_q,V(KL,KL,KL)).multiply(_m2.makeTranslation(-cx.x,-cx.y,0));}l.m.matrix.copy(_m);}
    // board for the text
    const pt=ev.panel.t;panel.visible=pt>0;if(pt>0){const f=clamp(pt/TFALL),w=pt-TFALL;const A=(18*D);const x=B.px??-2.35,z=B.pz??.55;_p.set(x,YP+(1-f*f)*7+bounce(pt,.10,.18),z);_q.copy(Qe(-64*D+(f<1?(1-f)*.5:0),0,(f<1?(1-f)*.35:.012*Math.exp(-w*8)*Math.sin(w*30))));panel.matrix.compose(_p,_q,_s.setScalar(1));}
    // tiles
    const hv=B.hover;const imp=[];for(const k of['bomb','B','O','M','panel']){const t=ev[k].t-TFALL;if(t>0&&t<2.6){const s=k==='panel'?{x:B.px??-2.35,z:B.pz??.55}:slot(k);imp.push([s.x,k==='panel'?s.z:ZR[k],t,k==='panel'?.5:1]);}}
    for(let i=B.clicks.length-1;i>=0;i--){const c=B.clicks[i];c.t+=dt;busy=true;if(c.t>2.4)B.clicks.splice(i,1);}
    const foot=[];if(bt<=0){for(const k of['bomb','B','O','M'])if(ev[k].t>TFALL*.7){const s=slot(k);foot.push(k==='bomb'?[s.x,s.z,.55,.55]:[s.x+G[k].boundingSphere.center.x*KS[k],ZR[k],.46*KS[k],.30]);}}
    if(pt>TFALL*.6)foot.push([B.px??-2.35,(B.pz??.55),1.72,1.12]);
    const fwd=V(0,0,-1).applyQuaternion(cam.quaternion),rgt=V(1,0,0).applyQuaternion(cam.quaternion),upv=V(0,1,0).applyQuaternion(cam.quaternion),pxu=H/2/TF;let n1=0,n2=0;for(let i=0;i<NT;i++){const q=tl[i];if(mp&&bt<=.03&&q.z-.34<mode.zc)continue;let y=0,rot=0;let calm=1;for(const f of foot){const d=Math.max(Math.abs(q.x-f[0])-f[2]-.47,Math.abs(q.z-f[1])-f[3]-.31);calm=Math.min(calm,clamp(d/.9+.04));if(d<.06)calm=0;}
      for(const [ix,iz,t,k] of imp){const dd=Math.hypot(q.x-ix,q.z-iz),tt=t-dd/WV;if(tt>0&&tt<.62){const g=tt/.62,am=k*Math.max(0,1-dd/8.5);y+=Math.sin(Math.PI*g)*.46*am*calm;if(k===1&&dd<6.8&&calm>.5)rot+=easeIO(g)*2;}}
      if(bt>0){const dd=Math.hypot(q.x-bs.x,q.z-ZR.bomb),tt=bt*1.0-dd/9.5;if(tt>0){const g=clamp(tt/.66);y+=Math.sin(Math.PI*g)*.8;rot+=easeIO(g);}}
      for(const c of B.clicks){const dd=Math.hypot(q.x-c.x,q.z-c.z),tt=c.t-dd/7;if(tt>0&&tt<.7){const g=tt/.7,am=Math.max(0,1-dd/6);y+=Math.sin(Math.PI*g)*.75*am*calm;if(dd<4.2&&calm>.5)rot+=easeIO(g)*2;}}
      const h=hv&&B.pickable?Math.max(0,1-Math.hypot(q.x-hv.x,(q.z-hv.z)*1.2)/1.15):0;const ph=q.h;q.h+=(h-q.h)*Math.min(1,dt*9);if(Math.abs(q.h-ph)>.0008)busy=true;let ax=0,az=0;if(q.h>.002&&hv){ax=clamp((q.z-hv.z)*.9,-1,1)*q.h*.28;az=-clamp((q.x-hv.x)*.9,-1,1)*q.h*.28;}
      _p.set(q.x,.026+y+q.h*q.h*.20,q.z);_q.copy(Qe(Math.PI/2-rot*Math.PI,0,0));if(ax||az)_q.premultiply(Qe(ax,0,az));_s.copy(_p).sub(cam.position);const dz=_s.dot(fwd),ex=.52;if(dz<.2||Math.abs(_s.dot(rgt))>dz*TF*asp+ex||Math.abs(_s.dot(upv))>dz*TF+ex)continue;const far=.93*pxu/dz<118,m=far?tilesF:tiles,j=far?n2++:n1++;_m.compose(_p,_q,_s.setScalar(KT));m.setMatrixAt(j,_m);m.userData.B.setXYZW(j,_q.x,_q.y,_q.z,_q.w);m.userData.A.setXYZW(j,...q.uv);}
    tiles.count=n1;tilesF.count=n2;tiles.visible=n1>0;tilesF.visible=n2>0;
    for(const m of[tiles,tilesF]){m.instanceMatrix.needsUpdate=m.userData.A.needsUpdate=m.userData.B.needsUpdate=true;m.userData.u.uCool.value=.10;m.userData.u.uDim.value.set(1.1,6.6,mix(.16,1,c));}
    // flash
    core.visible=charge>0&&bt<.8;if(core.visible){coreM.uniforms.uP.value.copy(bp);coreM.uniforms.uR.value=bt>0?mix(1.6,6.5,easeOut(clamp(bt*3))):1.3;coreM.uniforms.uE.value=bt>0?34*Math.exp(-bt*10):charge*charge*1.6;}
    B.flash=bt>0?1.1*Math.exp(-Math.pow((bt-.03)/.07,2)):0;const P=proj(bp);B.rays=[P[0]/W,1-(P[1]-s4.off)/H,bt>0?1.1*Math.exp(-bt*9):charge*charge*.8];
    B.coreE=bt>0?90*Math.exp(-bt*6):charge*charge*2.2;B.coreP=bp;
    B.rig=mixRig(mp?rig0t:rig0,rig1,c);B.c=c;B.lens=.022*(1-c)+.010;B.focus=mix(mp?mode.focus:10.2,7.5*k1(W,H),c);
    // captions follow their letters
    for(const k of['B','O','bomb','M']){const s=slot(k),t=ev[k].t;const w=k==='bomb'?V(bs.x,Y0+RB,bs.z):V(s.x+G[k].boundingSphere.center.x*KS[k],Y0+KS[k]*.5,ZR[k]);const q=proj(w),q2=proj(V(bs.x+.35,Y0+RB*2.26,bs.z)),gr=mp&&mode.grid&&mode.grid[k];B.stats[k]={x:gr?gr[0]:q[0],y:gr?gr[1]:q2[1]-H*.066,t:t-TFALL,on:t>TFALL,out:bt};}
    B.bt=bt;B.pt=pt;B.calm=!imp.length&&!(bt>0&&bt<1.7)&&!B.clicks.length;B.pickable=c>.95&&bt>1.2;return busy;};
  // the front of the platform always meets the lower edge of the window in the last view; on a tall window the word stands in two rows under the numbers
  B.layout=(W,H,pt,o={})=>{const z1=7.5*.2637*(k1(W,H)-1);if(z1!==dz){tl.forEach(q=>q.z+=z1-dz);dz=z1;edge.matrix.makeTranslation(0,0,dz);bg.uniforms.uZF.value=ZF-.05+dz;}
    if(!pt){mode={pt:false};PS=P0;KS=K0;ZR=Z0;for(const k in let_)let_[k].m.userData.u.uPatP.value.set(BX-LX[k],.735,430,26);return;}
    const bb=k=>G[k].boundingBox||(G[k].computeBoundingBox(),G[k].boundingBox),zf=1.05,zb=-2.40,kb=KL*1.13,wd=(k,s)=>(bb(k).max.x-bb(k).min.x)*s,gp=.13;KS={B:kb,O:KL,M:KL};
    const w1=wd('O',KL)+gp+wd('M',KL),w0=wd('B',kb)+gp+RB*2,at=(k,l,s)=>l-bb(k).min.x*s;PS={B:V(at('B',-w0/2,kb),Y0,zb),bomb:V(w0/2-RB,Y0+RB,zb+.45),O:V(at('O',-w1/2,KL),Y0,zf),M:V(at('M',w1/2-wd('M',KL),KL),Y0,zf)};ZR={B:zb,bomb:zb+.2,O:zf,M:zf};
    for(const k in let_){const s=KS[k];let_[k].m.userData.u.uPatP.value.set((PS.bomb.x-PS[k].x)/s,k==='B'?RB/s:1.9,430,26);}
    const el=38*D,sn=Math.sin(el),cs=Math.cos(el),y0=o.top||H*.4,hs=H/2/TF;let yb=H*.86,sF=Math.min(W*.865/w1,(H-y0-58)/4.25),dist=20,tz=0;
    for(let i=0;i<6;i++){const n=1-2*yb/H,a=n*TF/(n*TF*cs-sn);dist=hs/sF/(1-a*cs);tz=zf+.39-a*dist;const up=(y,z)=>{const e=z-tz;return H/2-(y*cs-e*sn)/(dist-e*cs-y*sn)*hs;};const top=up(Y0+RB*2.24,zb+.2),h=yb-top,want=y0+Math.max(6,(H-y0-h)*.34);yb+=want-top;}
    // rows that would stand behind the numbers join only with the blast
    {let z=-12;const e0=H/2-(y0+8);z=tz-dist*e0/(hs*sn+e0*cs);mode.zc=z;}
    mode={pt:true,zc:mode.zc,el:38,dist,tz,grid:o.grid,focus:dist-(-.4-tz)*cs-1.3*sn};};
  // the board stands where the caption wants it in the final view; returns px per unit there
  B.place=(W,H,x,y)=>{const asp=W/H,el=64*D,dist=7.5*k1(W,H);cam.position.set(0,dist*Math.sin(el),.18+dist*Math.cos(el));cam.lookAt(0,0,.18);cam.fov=FOV;cam.aspect=asp;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);const d=V(x/W*2-1,1-y/H*2,.5).unproject(cam).sub(cam.position).normalize(),t=(YP+.07-cam.position.y)/d.y;B.px=cam.position.x+d.x*t;B.pz=cam.position.z+d.z*t;return H/2/TF/(t*Math.abs(d.dot(V(0,0,-1).applyQuaternion(cam.quaternion))));};
  B.corners=()=>{const m=panel.matrix;return[[-1.65,1.125],[1.65,1.125],[1.65,-1.125],[-1.65,-1.125]].map(([x,y])=>{const q=proj(V(x*.955,y*.93,.05).applyMatrix4(m));return[q[0],q[1]-B.off];});};
  B.setField=t=>{for(const m of[tiles,tilesF]){m.userData.u.uMap.value=t;m.userData.u.uMapOn.value=1;}};
  const hide=[core,floor,loops];
  const setCam=(rt,n)=>{const w=S.pw,h=S.ph,k0=h/S.H;let ox=S.jit[0],oy=S.jit[1]+B.off*k0;cam.position.copy(B.cp);if(n>1&&B.lens>0){const r=Math.sqrt(halton(n,5))*B.lens,a=halton(n,7)*6.283,lx=Math.cos(a)*r,ly=Math.sin(a)*r;cam.position.addScaledVector(V(1,0,0).applyQuaternion(cam.quaternion),lx).addScaledVector(V(0,1,0).applyQuaternion(cam.quaternion),ly);const k=h/2/TF/B.focus;ox-=lx*k;oy+=ly*k;}cam.setViewOffset(w,h,ox,oy,w,h);cam.updateMatrixWorld(true);};
  B.prepare=(rt,n)=>{if(!B.rig){B.rig=rig0;B.coreP=V();B.coreE=0;}B.cp=B.cp||V();if(!n||n===1)B.cp.copy(cam.position);sc.updateMatrixWorld(true);setCam(rt,n);S.rig(B.rig);S.setRoom(room,1);U.uGold.value=.26;U.uShOn.value=1;U.uSparkE.value.setScalar(0);U.uCore.value.set(B.coreP.x,B.coreP.y,B.coreP.z,.08);U.uCoreC.value.set(1,.50,.20).multiplyScalar(B.coreE);if(mode.pt)U.uFloor.value.set(...[.38,.115,.29].map((x,i)=>mix(x,[.012,.008,.040][i],B.c||0)),1);else U.uFloor.value.set(.012,.008,.040,1);S.level(objs,2);S.shadow(sc,B.rig[0],[0,.5,-.2],58,n,B.calm?[...hide,tiles,tilesF]:hide);};
  B.draw=(rt,n)=>{bg.uniforms.iVP.value.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);bg.uniforms.uCam.value.copy(cam.position);S.level(objs,S.rest?0:1);for(const o of objs)if(o.visible)bindFrame(o,cam);gl.render(sc,cam);};
  B.done=()=>{cam.position.copy(B.cp);cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);};
  B.RB=RB;B.panel=panel;return B;
}
