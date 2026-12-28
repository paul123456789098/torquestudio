// World A: the word BOOM on the studio floor -> the blast -> ring of games -> Hold and Win tray -> table with the news cord
import * as THREE from 'three';
import {bindFrame,U,lods,thing,coreBall,bothFaces} from './jewel.js';
import {clamp,mix,seg,smooth,easeOut,easeIn,easeIO,halton} from './stage.js';
import {makeTable,cordMap,NB} from './table.js';
import {ropeGeometry} from './rope.js';
const D=Math.PI/180,HC=5.2,CZ=.42,V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),Qe=(x,y,z,o='XYZ')=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x,y,z,o));
export const TL={burn:[0,.50],glow:[.42,.62],blast:[.60,1.32],ring:[1.24,3.30],fall:[3.28,4.42],pin:3.6};
const KT=.80;
export const TRAY={x:-1.50,z:CZ-4.9/Math.tan(50*D),y:.3,k:KT};
export const PITCH=1.20*KT,NRING=16;
const RB=.735,BP=V(.57,RB,.47);
// two compositions of the first screen: a wide window and a tall one
const HERO={
  w:{B:[-2.23,0,.05,1],O:[-1.36,-.05,-.03,1],M:[1.12,-.16,-.05,1],bp:[.57,RB,.47],r0:[.06,-.16,-.22],cam:[.112,1.35,6.6],aim:[.74,6.6],cen:[.112,1.35,5.9],kw:.3886,min:.195,focus:6.15,cr:.036,
    cord:(n,u)=>[n,n.clone().addScaledVector(u,.16),V(.872,1.735,.45),V(1.055,1.815,.39),V(1.29,1.745,.31),V(1.465,1.585,.31),V(1.655,1.485,.34),V(1.86,1.525,.33),V(2.01,1.625,.30),V(2.125,1.665,.28)]},
  t:{B:[-1.60,-1.62,.05,1.30],O:[-1.24,1.10,.02,1.05],M:[-.06,1.08,-.03,1.05],bp:[.64,RB,-1.50],r0:[-.20,-.14,-.17],cam:[0,5.0,8.9],aim:[1.26,8.9],cen:[0,5.0,8.2],kw:.156,min:.15,focus:9.9,cr:.046,
    cord:(n,u)=>[n,n.clone().addScaledVector(u,.15),V(.82,2.02,-1.62),V(.60,2.22,-1.60),V(.24,2.15,-1.56),V(-.12,1.96,-1.52),V(-.48,1.86,-1.50),V(-.84,1.94,-1.50),V(-1.12,2.08,-1.50),V(-1.34,2.15,-1.50)]}};
const rng=(s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;});
export function createA(S,G,T){
  let TH=Math.tan(18*D),FV=36,HM=HERO.w,pt=false;
  const {gl}=S,sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(24,1,.05,60);sc.matrixAutoUpdate=false;const objs=[];
  const add=(geo,o={},inst=0)=>thing(sc,objs,geo,o,inst);
  const table=makeTable(S),tu=table.uniforms,floor=S.backdrop(table);sc.add(floor);tu.uTxt.value=T.boom;
  const roomA=S.room(`float y=n.y;vec3 wall=mix(vec3(.010,.007,.032),vec3(.034,.022,.105),smoothstep(-.1,.5,y));wall+=vec3(.05,.028,.16)*exp(-pow(length(n-normalize(vec3(.1,.18,-1.)))*1.5,2.));wall=mix(wall,vec3(.006,.0045,.015),smoothstep(.55,1.,y));wall+=vec3(.030,.020,.040)*smoothstep(.1,.9,n.z)*smoothstep(-.2,.6,y);vec3 fl=vec3(.0055,.004,.014)+vec3(.02,.012,.05)*exp(-abs(y)*9.);c=y<0.?fl:wall;`);
  const roomB=S.room(`float y=n.y;c=mix(vec3(.030,.014,.050),vec3(.085,.058,.21),smoothstep(-.7,.5,y));float a=atan(n.x,-n.z);c+=vec3(.95,.80,.70)*smoothstep(.28,.62,y)*(.35+.65*smoothstep(-.2,.75,sin(a*3.+.6)))*.62;c+=vec3(.42,.31,.30)*smoothstep(.25,.95,n.z)*smoothstep(-.25,.3,y)*.55;c+=vec3(.42,.16,.10)*smoothstep(-.35,-.95,y)*.45;c*=1.-.75*exp(-pow((y-.16)*9.,2.));`);
  const roomT=S.room(`float y=n.y;c=mix(vec3(.020,.010,.040),vec3(.050,.034,.125),smoothstep(-.7,.5,y));float a=atan(n.x,-n.z);float band=smoothstep(.15,.55,sin(n.x*7.5+1.1))*.9+.10;float ring=smoothstep(.30,.60,y)*(1.-.72*smoothstep(.90,.985,y));c+=vec3(1.05,.90,.78)*ring*band*.78;c+=vec3(.42,.31,.30)*smoothstep(.25,.95,n.z)*smoothstep(-.25,.3,y)*.40;`);
  // ---------- letters
  const LET={B:{x:-2.23,z:0,ry:.05,s:1,ps:[-66,7.2,8,1.5]},O:{x:-1.36,z:-.05,ry:-.03,s:1,ps:[128,-7.8,7.6,1.6]},M:{x:1.12,z:-.16,ry:-.05,s:1,ps:[52,8.2,8.2,1.5]}};
  for(const k in LET){const l=LET[k];l.m=add(lods(G,k),{pat:1,patP:[BP.x-l.x,RB,430,26]});l.a=[0,0];l.v=[0,0];l.w=k==='M'?1.1:k==='O'?.93:.75;}
  // ---------- bomb shell; every plate keeps its place on the ball so the engraving runs across the seams
  const R=rng(11),shell=[],R0=Qe(.06,-.16,-.22,'ZYX');
  const plate=(k,ry,lat,lon)=>{const g=lods(G,k,'dls',q=>ry&&q.rotateY(ry));const la=lat*D,n=V(Math.cos(la)*Math.sin(lon),Math.sin(la),Math.cos(la)*Math.cos(lon));shell.push({m:add(g,{pat:2,patP:[0,0,110,13]}),n});return shell[shell.length-1];};
  const front=plate('p_front',0,0,0);const w0=(46+268/12)*D;for(let i=0;i<6;i++){const a=w0+i*268/6*D;plate('p_mid',a,0,a);}for(let i=0;i<8;i++){plate('p_up',i*Math.PI/4,44,i*Math.PI/4);plate('p_low',i*Math.PI/4,-42,i*Math.PI/4);}
  shell.push({m:add(lods(G,'neck'),{side:THREE.DoubleSide,knurl:1}),n:V(0,1,0),neck:1});shell.push({m:add(lods(G,'plug'),{side:THREE.DoubleSide}),n:V(0,-1,0)});const badge={m:add(lods(G,'badge'))},heart=add(coreBall(),{metal:[.07,.06,.11]});heart.renderOrder=1;
  // where every piece hangs after the blast: yaw, elevation, distance, size
  {const N=shell.length;shell.forEach((s,i)=>{const up=i%2?1:-1;const yaw=(i*137.5+20)%360,el=up*(15.5+R()*10),r=5.7+R()*2.6;s.ps=[yaw,el,r,(1.5+R()*.45)*RB];const q=new THREE.Quaternion().setFromUnitVectors(s.n,V(0,0,-1));const tw=Qe((R()-.5)*1.1+(up>0?.35:-.35),(R()-.5)*1.1,R()*6.28);s.q1=tw.multiply(q);s.ax=V(R()-.5,R()-.5,R()-.5).normalize();s.sp=2.5+R()*4;s.dl=R()*.32;});
    front.ps=[-24,-17.5,5.2,1.62*RB];front.q1=Qe(-.25,.5,.18).multiply(new THREE.Quaternion().setFromUnitVectors(front.n,V(0,0,-1)));}
  // ---------- coins and chips thrown by the blast
  const NC=132,NCn=18,NH=44,cg={pat:4,patP:[0,0,84,19],coin:1,iso:1},coinF=add(lods(G,'coin','ls'),cg,NC),coinFl=add(bothFaces(lods(G,'r_loop','ls')),{},NC),chips=add(lods(G,'chip','ls'),{},NH),chipL=add(bothFaces(lods(G,'r_loop','ls'),.92,.018),{},NH);
  const mkBit=(i,near)=>{const u=R(),up=R()<.5?1:-1;const r=near?2.35+R()*.9:3.4+u*u*5,yaw=near?i*20+R()*9:R()*360,el=near?up*(17.2+R()*5):(r>5.8&&R()<.30?(R()-.5)*15:up*(14.5+R()*13));
    return{p0:V((R()-.5),(R()-.5),(R()-.5)).multiplyScalar(.55),q0:Qe(R()*6,R()*6,R()*6),ps:[yaw,el,r,near?.175+R()*.03:.17+R()*.05],q1:Qe((R()-.5)*1.7,(R()-.5)*1.9,R()*6.28),ax:V(R()-.5,R()-.5,R()-.5).normalize(),sp:4+R()*9,dl:R()*.34,roll:(R()-.5)*1.4};};
  const bits=[];for(let i=0;i<NC;i++)bits.push(mkBit(i,i<NCn));const cb=[];for(let i=0;i<NH;i++){const b=mkBit(i,i<6);b.ps[3]=.19+R()*.03;b.ps[0]+=11;cb.push(b);}
  {const R2=rng(29);for(const q of[...bits.slice(NCn),...cb.slice(6)])if(R2()<.46){q.dl=.34+R2()*.33;q.late=1;}}
  for(const q of[...bits,...cb]){const e=Math.abs(q.ps[1]),up=q.ps[1]>0;if(e>13)q.ps[1]=(up?1:-1)*Math.max(e,(up?14.4:13.4)+Math.asin(Math.min(.3,q.ps[3]*1.06/q.ps[2]))/D);}
  const CC=[[.62,.018,.045],[.075,.045,.30],[.78,.76,.74],[.030,.026,.055]];
  // ---------- ring of games
  const uvR=i=>{const c=i%4,r=i>>2;return[(c*1024+8)/4096,1-(r*688+8+672)/2752,1008/4096,672/2752];};
  const ring=add(lods(G,'plaque'),{iso:1,pat:3,patP:[0,0,260,34],map:T.ring,tint:[.16,.07,.62]},NRING);const uvs=Array.from({length:NRING},(_,i)=>uvR(i));
  const rs=Array.from({length:NRING},(_,i)=>({t:V(),h:0,dl:R()*.22,ax:(R()-.5)*1.4,px:0,py:0}));
  // ---------- blast core: hot sphere of light, drawn as a sprite behind and between the plates
  const coreM=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{uP:{value:V()},uR:{value:1},uE:{value:0},uH:{value:0}},vertexShader:'uniform vec3 uP;uniform float uR;out vec2 p;void main(){p=position.xy*2.;vec4 c=viewMatrix*vec4(uP,1.);c.xy+=position.xy*2.*uR;gl_Position=projectionMatrix*c;}',
    fragmentShader:'precision highp float;in vec2 p;out vec4 o;uniform float uE,uH;void main(){float d=length(p);if(d>1.)discard;float f=exp(-d*d*5.)-exp(-5.);float a=atan(p.y,p.x);float st=.72+.28*sin(a*9.+3.*sin(a*4.))*sin(a*23.+1.7);vec3 c=mix(vec3(1.,.12,.045),vec3(1.,.74,.42),pow(max(1.-d*mix(1.,1.9,uH),0.),1.5));o=vec4(c*f*mix(st,1.,exp(-d*7.))*uE,0.);}'});
  const core=new THREE.Mesh(new THREE.PlaneGeometry(1,1),coreM);core.frustumCulled=false;core.renderOrder=5;sc.add(core);
  // embers: thin hot streaks
  const NE=260,emb=(()=>{const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([0,-1,0,1,-1,0,0,1,0,1,1,0]),3));g.setIndex([0,1,2,2,1,3]);const a=new Float32Array(NE*4),b=new Float32Array(NE*2);for(let i=0;i<NE;i++){const v=V(R()-.5,R()-.42,R()-.5).normalize(),s=3+R()*7.5;a.set([v.x*s,v.y*s,v.z*s,.5+R()],i*4);b.set([R(),.5+R()*.9],i*2);}
    g.setAttribute('a',new THREE.InstancedBufferAttribute(a,4));g.setAttribute('b',new THREE.InstancedBufferAttribute(b,2));g.instanceCount=NE;
    const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{uP:{value:V()},uT:{value:0},uC:{value:V()},uK:{value:1}},vertexShader:'in vec4 a;in vec2 b;uniform vec3 uP,uC;uniform float uT,uK;out float h;out vec2 q;void main(){float e=1.-exp(-uT*(2.2+b.x*2.));float e0=1.-exp(-max(uT-.045*b.y,0.)*(2.2+b.x*2.));vec3 p1=uP+a.xyz*e,p0=uP+a.xyz*e0;vec3 d=p1-p0;vec3 w=mix(p0,p1,position.x);vec3 s=normalize(cross(d+vec3(1e-5),uC-w));w+=s*position.y*.0052*a.w;h=(1.-smoothstep(.35+.5*b.x,1.1,uT))*uK;q=position.xy;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
      fragmentShader:'precision highp float;in float h;in vec2 q;out vec4 o;void main(){float e=(1.-abs(q.y))*smoothstep(0.,1.,q.x);o=vec4(mix(vec3(1.,.13,.02),vec3(1.,.70,.32),h)*e*h*9.,0.);}'});const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.renderOrder=6;sc.add(o);return o;})();
  // ---------- hero cord
  const heroCord=()=>{const u=V(0,1,0).applyQuaternion(R0),n=BP.clone().addScaledVector(u,RB*1.08);return ropeGeometry(HM.cord(n,u).map(p=>p.toArray()),HM.cr);};
  const cord=add(heroCord(),{rope:1});let cL=cord.geometry.userData.L,cC=cord.geometry.userData.curve;const sNeck=.10*1;
  // ---------- tray, its nine coins, gland
  const tray=add(lods(G,'tray'),{pat:1,patP:[0,0,420,16],leds:1});tray.matrix.compose(V(TRAY.x,0,TRAY.z),Qe(-Math.PI/2,0,0),V(KT,KT,KT));
  const gland=add(lods(G,'gland'));const GS=.70,glP=V(TRAY.x,.104,TRAY.z+1.99*KT+.063);const setGland=x=>{glP.x=x;gland.matrix.compose(glP,Qe(-Math.PI/2,0,0),V(GS,GS,GS));};setGland(TRAY.x);
  const KEYS=['weekly','mobile','licensed','global','rgs','promo','wallet','custom','support'],CS=.425*KT,ty=(.42-.185)*KT+.098*CS;
  const tc=KEYS.map((k,i)=>{const a=add(lods(G,'coin'),{...cg,iso:0}),b=add(lods(G,'r_'+k),{});const x=TRAY.x+(i%3-1)*PITCH,z=TRAY.z+((i/3|0)-1)*PITCH;return{a,b,x,z,t:-1,go:false,lift:0,tx:0,ty:0,led:0,ax:V(R()-.5,0,R()-.5).normalize(),sp:7+R()*4,ph:R()*6};});
  // ---------- news: cord on the table, plaques, second bomb
  const N={key:['goldline','bingo','express','jinglebass','holly','buffalo2'],k:1.2,x0:.42,dx:2.13,zn:0,ze:0,xb:0,cx:TRAY.x,ready:false};N.n=N.key.length;N.c0=0;N.zu=-.66;N.zd=.95;N.lead=1.35;N.path=q=>N.c0+(N.end-N.c0)*q;
  N.set=t=>{N.cx=t?TRAY.x-1.12:TRAY.x;N.k=t?1.44:1.2;N.x0=t?TRAY.x+.238:.42;N.dx=t?2.38:2.13;N.c0=t?TRAY.x:0;N.zu=t?-.87:-.66;N.zd=t?1.13:.95;N.lead=t?.92:1.35;N.xl=N.x0+(N.n-1)*N.dx+(t?0:.14);N.xb=N.xl+(t?2.95:N.dx+1.15);N.t=t;};N.set(false);
  N.fit=hw=>{N.end=N.t?N.xb-.22:Math.max(N.xl-.75*N.k+hw*.8968,N.xb+RB-.9*hw);};N.fit(3.09);
  const RING_KEYS=['goldline','vampires','express','oinkster','bingo','hercules','jinglebass','primal','lucky','raccoon','holly','regal','buffalo2','boomstick','greedy','tastyrush'];
  const news=add(lods(G,'plaque'),{pat:3,patP:[0,0,260,34],map:T.ring,tint:[.16,.07,.62]},N.n);N.key.forEach((k,i)=>news.userData.A.setXYZW(i,...uvR(RING_KEYS.indexOf(k))));
  const ns=N.key.map((k,i)=>({f:0,to:0,h:0,x:0,up:i%2===0})),nsX=()=>ns.forEach((n,i)=>n.x=i===N.n-1?N.xl:N.x0+i*N.dx);nsX();
  let cord2=null,cC2=null,cL2=0,edge=null;const xs=[];
  const layoutNews=(z0n,ze)=>{ze+=.075;const zn=z0n+(N.dz||0); // depends on the window proportions only through the distance between tray and news line
    N.zn=z0n;N.ze=ze;ns.forEach(n=>n.z=zn+(n.up?N.zu:N.zd));
    const yc=.052,cx=N.cx,zc=zn+.14;const p=[[cx,.104,glP.z-.06],[cx,.103,glP.z+.08],[cx+.01,.078,glP.z+.27],[cx+.02,yc,glP.z+.50]];
    const z0=glP.z+.50,zz=zc-.62,rz=glP.z-.075;const nn=Math.max(2,Math.round((zz-z0)/.7));for(let i=1;i<=nn;i++){const t=i/nn;p.push([cx+.02+.10*Math.sin(t*Math.PI*2)*(1-t*.3),yc,mix(z0,zz,t)]);}
    p.push([cx+.07,yc,zc-.33],[cx+.26,yc,zc-.08]);for(let i=0;i<N.n;i++){const a=ns[i];p.push([a.x-.55,yc,zc+(a.up?.075:-.075)],[a.x+.45,yc,zc+(a.up?.05:-.05)]);}
    const b=N.bp=V(N.xb,RB,zn+.36);N.bq=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(...(()=>{const y=V(-.34,.16,-.93).normalize(),z=V(0,1,0).addScaledVector(y,-y.y).normalize(),x=V().crossVectors(y,z);return[x,y,z];})()));
    const nd=V(0,1,0).applyQuaternion(N.bq),nt=b.clone().addScaledVector(nd,RB*1.10);const ex=N.xb-1.35;
    p.push([ex-.2,yc,zc+.05],[ex+.18,yc,zc-.12],[ex+.36,yc,zc-.55],[ex+.62,yc,zn-1.02],[ex+.92,.30,zn-1.13],[nt.x+nd.x*.30,nt.y+nd.y*.30+.04,nt.z+nd.z*.30],[nt.x+nd.x*.12,nt.y+nd.y*.12,nt.z+nd.z*.12],[nt.x,nt.y,nt.z]);
    const g=ropeGeometry(p,.050,{sides:8});if(cord2){cord2.geometry.dispose();cord2.geometry=g;}else cord2=add(g,{rope:1});cord2.userData.u.uRope.value.set(-1,1,0,.050);cC2=g.userData.curve;cL2=g.userData.L;
    xs.length=0;const q=V();for(let i=0;i<=1200;i++){cC2.getPointAt(i/1200,q);xs.push([q.x,q.y,q.z]);}
    const rect=[cx-.5,rz,N.xb+1.2-(cx-.5),zn+.9-rz];if(tu.uCordT.value)tu.uCordT.value.dispose();tu.uCordT.value=cordMap(cC2,cL2,rect,!gl.extensions.has('OES_texture_float_linear'));tu.uCordR.value.set(...rect);
    tu.uTxtR.value.set(-2.2,zn-1.56,19.2,3.12);
    // front lip of the table top
    const prof=[];for(let i=0;i<=8;i++){const a=Math.PI/2*(1-i/8);prof.push([ze-.05+Math.cos(a)*.05,-.05+Math.sin(a)*.05,Math.cos(a),Math.sin(a)]);}prof.push([ze,-.16,1,0],[ze-.018,-.165,1,.2],[ze-.018,-.19,1,0],[ze-.004,-.195,1,-.2],[ze-.004,-1.5,1,0]);
    const P=[],Q=[],A=[],Sx=[],M=[],I=[];const xa=-8,xb=N.xb+8;prof.forEach(([z,y,nz,ny],i)=>{for(const x of[xa,xb]){P.push(x,y,z);const l=Math.hypot(nz,ny);Q.push(0,ny/l,nz/l);A.push(i<9?1:i<14?.42:.10);Sx.push(.2);M.push(0);}if(i){const a=i*2;I.push(a-2,a,a+1,a-2,a+1,a-1);}});
    const eg=new THREE.BufferGeometry(),at=(k,a,z)=>eg.setAttribute(k,new THREE.BufferAttribute(new Float32Array(a),z));at('position',P,3);at('normal',Q,3);at('aAO',A,1);at('aS',Sx,1);at('aM',M,1);eg.setIndex(I);if(edge){edge.geometry.dispose();edge.geometry=eg;}else edge=add(eg,{metal:[.16,.13,.30]});edge.frustumCulled=false;N.ready=true;};
  // ---------- light rigs
  const L=S.lamp;
  const rigH=[L([-2.4,3.9,3.2],[0,.5,0],3.6,1.7,[19,17.6,17.6]),L([3.9,1.9,-1.6],[.2,.6,0],.5,3.2,[9,4.5,34]),L([-4.1,1.5,-1.4],[0,.6,0],.4,3.0,[30,4.0,9]),L([.4,3.4,-2.4],[.2,.7,.1],4.6,.5,[13,10.5,20]),L([4.4,3.0,4.2],[.6,.7,0],1.6,2.6,[6.5,5.4,7.2]),L([-1.2,5.6,5.4],[0,.6,0],5.2,1.1,[4.6,4.2,4.4])];
  const rigHt=[L([-2.7,5.4,4.0],[0,.5,-.2],3.8,2.0,[23,21,21]),L([3.3,2.3,-2.8],[.2,.6,-.2],.5,3.6,[10,5,38]),L([-3.7,1.9,-2.4],[0,.6,-.2],.45,3.4,[32,4.4,10]),L([0,3.3,-6.6],[0,.6,0],6.2,1.0,[15,11.5,25]),L([.4,1.5,6.4],[0,.6,.4],5.6,1.7,[15,13,14.4]),L([-.2,6.6,8.0],[0,.5,.4],5.2,1.7,[15,13.2,14])];
  const c0=V(0,HC,CZ),rel=(c,t,w,h,e)=>L([c[0],c[1]+HC,c[2]+CZ],[t[0],t[1]+HC,t[2]+CZ],w,h,e);
  const rigR=[rel([0,5.4,1.6],[0,0,-2.6],7.5,2.2,[8.5,7.6,7.4]),rel([5.6,.6,4.0],[0,0,-2.5],.9,5.2,[13,8,20]),rel([-5.6,.6,4.0],[0,0,-2.5],.9,5.2,[20,7,10]),rel([0,-5.2,-2.0],[0,0,-3.4],7.,1.6,[11,2.6,2.0]),rel([3.2,3.6,3.2],[0,0,-3],2.2,.5,[12,10.5,9]),rel([-3.2,-2.6,3.4],[0,0,-3],2.2,.4,[9,4.5,4])];
  const rigRt=[rel([0,5.4,1.6],[0,0,-3.2],6.5,.55,[16,14.4,14]),rel([4.2,.6,3.6],[0,0,-3.0],.7,5.2,[13,8,20]),rel([-4.2,.6,3.6],[0,0,-3.0],.7,5.2,[20,7,10]),rel([0,-5.2,-1.2],[0,0,-3.6],6.,.6,[16,4,3]),rel([1.6,3.4,3.4],[0,0,-3.2],2.6,.16,[14,12.4,11]),rel([-1.4,-2.8,3.4],[0,0,-3.2],2.4,.16,[10,5,4.6])];
  const tz=TRAY.z,tx=TRAY.x;
  const rigT=[L([tx-2.9,5.6,tz-1.2],[tx,0,tz],2.6,3.4,[8.6,7.8,7.2]),L([tx+4.6,2.4,tz-2.2],[tx,.3,tz],.6,4.0,[8,5,24]),L([tx-4.4,1.4,tz+1.8],[tx,.3,tz],.5,3.2,[22,3.6,7]),L([tx+.6,4.6,tz-5.6],[tx,.3,tz],5.4,1.5,[4.0,3.3,3.4]),L([tx+3.2,5.8,tz+2.6],[tx,0,tz],1.4,1.4,[8,7.4,8]),L([tx,3.0,tz+5.5],[tx,.3,tz],5.,.5,[4,3.2,4.4])];
  const rigN=(x,z)=>[L([x-3.6,5.0,z-5.6],[x,0,z],4.2,2.0,[21,19,18.4]),L([x+7.6,3.6,z-2.0],[x,0,z],1.0,4.6,[10,6.5,26]),L([x-7.4,2.6,z+2.6],[x,0,z],.9,4.0,[20,4.5,8]),L([x+3.2,4.6,z-6.6],[x,0,z],5.6,.9,[11,9,11]),L([x+4.0,4.4,z+6.2],[x,0,z],4.6,1.0,[7,6,7.4]),L([x-3.0,4.2,z+6.4],[x,0,z],4.0,.6,[5,4,5.4])];
  const mixRig=(a,b,t)=>t<=0?a:t>=1?b:a.map((l,i)=>{const m=b[i],f=(p,q)=>p.map((v,k)=>mix(v,q[k],t));return{c:f(l.c,m.c),u:l.u.clone().lerp(m.u,t),v:l.v.clone().lerp(m.v,t),e:f(l.e,m.e),k:mix(l.k,m.k,t)};});
  // ---------- state
  const A={cam,sc,TRAY,N,ns,tc,rs,LET,objs,idx:0,yawOff:0,offT:0,yawV:0,spin:0,spinV:0,drag:null,sel:0,hoverCoin:-1,spark:{x:0,y:0,on:0,a:0},flash:0,layoutNews,ring,news,locked:0,phase:'hero',shAt:[0,.4,0],shFov:48,rays:[.5,.5,0],sh:0,hero:{t:.34,sh:0}};
  const _q=new THREE.Quaternion(),_q2=new THREE.Quaternion(),_q3=new THREE.Quaternion(),_p=V(),_s=V(),_m=new THREE.Matrix4(),_m2=new THREE.Matrix4(),UP=V(0,1,0);
  const cen=V(0,HC,CZ),REEL={d:3.22,r:1.26,y:.02,a:.46,b:.50}; // front of the reel, its radius; free band between the heading and the name
  // falling things leave under the viewer, before they could reach the table
  const drop=(p,f,g,near=3.2)=>{p.y-=f*f*g;const d=cen.z-p.z;if(f>0&&d>near)p.z+=(d-near)*smooth(clamp(f*1.75));return p.y>.25;};
  const AX=V(1,0,0);
  const face=(th,q)=>pt?q.setFromAxisAngle(AX,th):q.setFromAxisAngle(UP,-th);
  let ASP=1;const place=(ps,yaw,out,rad=.2)=>{let th=ps[0]*D-yaw;if(pt){const e=Math.sign(ps[1])*(8.8+Math.max(0,Math.abs(ps[1])-13)*.62)*D,r=Math.max(ps[2]*1.25,4.4);let x=r*Math.sin(e);
      // things part in front of the heading, the name and the buttons
      const w=Math.atan2(Math.sin(th),Math.cos(th));if(Math.abs(w)<1.3){const t=Math.tan(w)/TH,k=t>0?1.06*smooth(seg(t,REEL.b-.16,REEL.b)):.70*smooth(seg(-t,REEL.a-.14,REEL.a))+.42*smooth(seg(-t,.70,.86));if(k>0)x=Math.sign(x)*Math.max(Math.abs(x),k*(TH*ASP*r*Math.cos(e)*Math.cos(w)+rad));}
      out.set(cen.x+x,cen.y-r*Math.cos(e)*Math.sin(th),cen.z-r*Math.cos(e)*Math.cos(th));return th;}const el=ps[1]*D;out.set(cen.x+ps[2]*Math.cos(el)*Math.sin(th),cen.y+ps[2]*Math.sin(el),cen.z-ps[2]*Math.cos(el)*Math.cos(th));return th;};
  const inst=(m,i,p,q,s)=>{_m.compose(p,q,_s.setScalar(s));m.setMatrixAt(i,_m);m.userData.B.setXYZW(i,q.x,q.y,q.z,q.w);};
  const flush=(m,n)=>{if(n!==undefined)m.count=n;m.instanceMatrix.needsUpdate=true;m.userData.B.needsUpdate=true;m.userData.A.needsUpdate=true;};
  let tanW=1;const seen=(p,r)=>{const x=p.x-cam.position.x,z=cam.position.z-p.z;return z>-r&&Math.abs(x)<Math.max(z,0)*tanW+r*1.6;};
  const keep=(p,rm)=>{_s.copy(p).sub(cam.position);const d=_s.length();if(d<rm)p.copy(cam.position).addScaledVector(_s,rm/(d+1e-5));};
  const proj=p=>{_p.copy(p).project(cam);return[(_p.x*.5+.5)*S.W,(.5-_p.y*.5+A.sh)*S.H,_p.z];};A.proj=proj;
  // y0..y1: the free band of the window in px
  A.setReel=(W,H,y0,y1)=>{REEL.d=Math.max(3.22,1.30*H/(TH*(y1-y0))-.745);REEL.y=(H/2-(y0+y1)/2)*2*TH*REEL.d/H;REEL.a=1-2*y0/H;REEL.b=2*y1/H-1;};
  A.setTH=v=>{TH=v;FV=2*Math.atan(v)/D;};
  A.setMode=v=>{if(v===pt)return;pt=v;N.set(v);nsX();setGland(N.cx);HM=pt?HERO.t:HERO.w;BP.set(...HM.bp);R0.copy(Qe(...HM.r0,'ZYX'));for(const k in LET){const l=LET[k],h=HM[k];l.x=h[0];l.z=h[1];l.ry=h[2];l.s=h[3];const row=Math.abs(l.z-BP.z)<1;l.m.userData.u.uPatP.value.set((BP.x-l.x)/l.s,row?RB/l.s:2.0,430,26);}
    cord.geometry.dispose();cord.geometry=heroCord();cL=cord.geometry.userData.L;cC=cord.geometry.userData.curve;};
  A.trayBox=(W,H)=>{const c=new THREE.PerspectiveCamera(FV,W/H,.05,60);c.position.set(pt?TRAY.x:0,HC,CZ);c.rotation.set(-50*D,0,0);c.updateMatrixWorld(true);let a=1e9,b=-1e9;for(const x of[-1,1])for(const z of[-1,1])for(const y of[0,.34]){_p.set(TRAY.x+x*1.99*KT,y,TRAY.z+z*1.99*KT).project(c);const q=-_p.y*H/2;a=Math.min(a,q);b=Math.max(b,q);}return[a,b];};
  A.nearest=()=>((Math.round(A.idx+A.yawOff)%NRING)+NRING)%NRING;
  // st: {y,H,W,yTray (scroll when the tray is centred),yNews (news pin start),newsLen,t}
  A.update=(st,dt)=>{
    const {y,H,W}=st,u=y/H,asp=W/H;let busy=false;ASP=asp;
    const burn=seg(u,...TL.burn),glow=seg(u,...TL.glow),b=seg(u,...TL.blast),rp=seg(u,...TL.ring);
    const s=y-st.yTray,fall=seg(u,TL.fall[0],pt?3.90:TL.fall[1]);A.b=b;A.u=u;A.fall=fall;
    // ---- camera
    const eb=smooth(smooth(b)),hf=st.hf||2*Math.atan(pt?A.hero.t:Math.max(HM.min,HM.kw/asp))/D,px=st.px||0,py=st.py||0;
    let pitch,cx=0,cy=HC,cz=CZ,fov=FV;
    const S3=st.yNews-st.yTray,f0=(50*D)-Math.atan(2*TH);
    if(u<TL.fall[0]){cx=mix(HM.cam[0]+px*.16,px*.07,eb);cy=mix(HM.cam[1]+py*.05,HC+py*.05,eb);cz=mix(HM.cam[2]-.7*smooth(glow),CZ,eb);pitch=mix(Math.atan((cy-HM.aim[0])/HM.aim[1]),0,eb);if(b>0)pitch=mix(Math.atan((HM.cam[1]-HM.aim[0])/HM.aim[1]),0,smooth(clamp(b*1.6)));fov=mix(hf,FV,smooth(b));}
    else{const k=smooth(seg(y,TL.fall[0]*H,st.yTray-H));
      if(s<=-H){pitch=f0*k;cx=px*.07*(1-k);cy+=py*.05*(1-k);}
      else if(s<=0){pitch=50*D+Math.atan(2*TH*s/H);}
      else{const t=clamp(s/S3),g=2*TH*S3/H/(40*D);pitch=(50+40*((g-2)*t*t*t+(3-2*g)*t*t+g*t))*D;const al=pitch-Math.atan(2*TH*Math.min(s,S3)/H);cz=TRAY.z+4.9/Math.tan(al);
        if(s>S3){const q=clamp((y-st.yNews)/st.newsLen);cx=N.path(q);cz=N.zn+Math.max(0,y-st.yNews-st.newsLen)/st.ppu;}}}
    if(st.pt&&s<=S3){const w=smooth(seg(s,S3*.35,S3*.92));cx+=TRAY.x*smooth(seg(s,-H*1.2,-H*.55))*(1-w)+N.c0*w;}
    if(b>0&&b<1)cen.set(mix(HM.cen[0],0,eb),mix(HM.cen[1],HC,eb)+.25*Math.sin(Math.PI*b),mix(HM.cen[2],CZ,eb));else cen.set(0,HC,CZ);
    A.sh=pt&&!st.hf?A.hero.sh*(1-eb):0;cam.position.set(cx,cy,cz);cam.rotation.set(-pitch,0,0);cam.fov=fov;cam.aspect=asp;cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);A.pitch=pitch;
    const inHero=b<.5,inRing=u>TL.blast[0]&&s<0,inTray=u>TL.fall[0]&&s<S3+H*.4,inNews=s>-H*.2;A.stage=inNews&&s>S3*.7?'news':inTray?'tray':inRing?'ring':'hero';
    // ---- ring rotation: every game rests in the middle for a moment
    const raw=rp*(NRING-1),fl=Math.floor(raw),fr=raw-fl;A.idx=fl+mix(fr,smooth(smooth(fr)),.8);
    if(!A.drag||A.drag.kind!=='ring'){const inZ=u>TL.ring[0]&&u<TL.fall[0];if(!inZ)A.offT=Math.round(A.yawOff/NRING)*NRING;const near=!inZ||st.moving?A.offT:Math.round(A.idx)+A.offT-A.idx;const k=st.moving?60:36;A.yawV+=((near-A.yawOff)*k-A.yawV*2*Math.sqrt(k))*Math.min(dt,.033);A.yawOff+=A.yawV*dt;if(Math.abs(A.yawV)>.002||Math.abs(near-A.yawOff)>.0008)busy=true;else{A.yawOff=near;A.yawV=0;}}
    const ri=A.idx+A.yawOff,yaw=ri*22.5*D;
    // ---- bomb: spin around the neck
    if(!A.drag||A.drag.kind!=='bomb'){A.spinV*=Math.exp(-dt*1.5);A.spin+=A.spinV*dt;const tgt=Math.round(A.spin/(2*Math.PI))*2*Math.PI;if(Math.abs(A.spinV)<1.1){A.spinV+=(tgt-A.spin)*dt*5;A.spinV*=Math.exp(-dt*2.2);}if(Math.abs(A.spinV)>.002||Math.abs(tgt-A.spin)>.002)busy=true;else A.spin=tgt;}
    const E=(1-Math.exp(-4.4*b))/(1-Math.exp(-4.4)),news2=s>S3*.35;
    _q3.setFromAxisAngle(UP,A.spin);const bq=news2?N.bq:R0.clone().multiply(_q3);let bp=news2?N.bp:BP;
    let roll=0;A.bombGone=false;if(news2){const dd=y-st.yNews-st.newsLen,run=N.ze-N.bp.z+.10;const tr=seg(dd,H*.03,H*.03+run*st.ppu*1.02);roll=run*(tr<.12?tr*tr/.24:tr-.06)/.94;bp=N.bp.clone();bp.z+=roll;A.handD=H*.03+run*st.ppu*1.02;bq.copy(new THREE.Quaternion().setFromAxisAngle(V(1,0,0),roll/RB).multiply(N.bq));A.bombGone=dd>=A.handD;}
    A.bomb={p:bp,q:bq};
    const bombOn=(b<=0||news2)&&!A.bombGone,shellOn=bombOn||(b>0&&fall<1);
    const tremble=glow>0&&b<=0&&!news2?glow*glow*.004:0;
    for(const p of shell){const m=p.m;m.visible=shellOn;if(!shellOn)continue;
      if(bombOn||b<=0){_p.copy(p.n).multiplyScalar(news2?0:glow*glow*.030).applyQuaternion(bq).multiplyScalar(RB).add(bp);if(tremble)_p.x+=Math.sin(st.t*90+p.sp*9)*tremble;m.matrix.compose(_p,bq,_s.setScalar(RB));}
      else{const th=place(p.ps,yaw,_p,p.ps[3]*.6);const f=clamp((fall-p.dl*.5)/(1-p.dl*.5));if(!drop(_p,f,17))m.visible=false;const p1=_p.clone();face(th,_q).multiply(p.q1);const p0=V().copy(p.n).multiplyScalar(1.03*.95).applyQuaternion(bq).multiplyScalar(RB).add(bp);
        const e=E;p0.lerp(p1,e);p0.y+=Math.sin(Math.PI*clamp(e*1.0))*.5*(p.n.y+.3);keep(p0,1.5*(1-b)+.2);_q2.copy(bq).slerp(_q,smooth(clamp(e*1.05)));_q3.setFromAxisAngle(p.ax,p.sp*(1-e)*Math.sin(Math.PI*Math.min(1,e*1.4))*.9+f*5+ri*.10*p.sp*.25);_q2.multiply(_q3);
        const sc1=mix(RB,p.ps[3],smooth(b));m.matrix.compose(p0,_q2,_s.setScalar(sc1));_m.makeTranslation(-p.n.x*.95,-p.n.y*.95,-p.n.z*.95);m.matrix.multiply(_m);}
      const uu=m.userData.u;uu.uGlow.value=news2?A.glow2||0:(b<=0?glow*glow*22:22*Math.exp(-b*9));}
    heart.visible=bombOn;if(bombOn){heart.matrix.compose(bp,bq,_s.setScalar(RB));heart.userData.u.uGlow.value=front.m.userData.u.uGlow.value;}
    badge.m.visible=shellOn&&front.m.visible;if(shellOn)badge.m.matrix.copy(front.m.matrix);
    // ---- letters rock when pushed, fly with the blast
    for(const k in LET){const l=LET[k];l.m.visible=!news2&&fall<1;if(!l.m.visible)continue;
      for(let a=0;a<2;a++){if(l.a[a]||l.v[a]){const g=a?30:46;let x=l.a[a],v=l.v[a];const n=4,h=Math.min(dt,.04)/n;for(let i=0;i<n;i++){const sg=x>0?1:x<0?-1:0;v-=sg*g*(1-Math.min(.8,Math.abs(x)*(a?1.2:2.2)))*.35*h;const nx=x+v*h;if(x!==0&&Math.sign(nx)!==Math.sign(x)){v*=!a&&nx>0?.30:.52;}x=nx;}if(Math.abs(v)<.035&&Math.abs(x)<.004){x=0;v=0;}l.a[a]=x;l.v[a]=v;busy=true;}}
      const pv=(a,h)=>Math.sign(a)*h;_m.makeTranslation(l.x,0,l.z);_m2.makeRotationY(l.ry);_m.multiply(_m2);if(l.a[0]){const z=pv(l.a[0],.21);_m.multiply(_m2.makeTranslation(0,0,z)).multiply(_m2.makeRotationX(l.a[0])).multiply(_m2.makeTranslation(0,0,-z));}
      if(l.a[1]){const c=G[k].boundingBox||(G[k].computeBoundingBox(),G[k].boundingBox);const x=l.a[1]>0?c.min.x:c.max.x;_m.multiply(_m2.makeTranslation(x,0,0)).multiply(_m2.makeRotationZ(l.a[1])).multiply(_m2.makeTranslation(-x,0,0));}
      if(l.s!==1)_m.multiply(_m2.makeScale(l.s,l.s,l.s));
      if(b>0){const c=G[k].boundingSphere.center;_m.multiply(_m2.makeTranslation(c.x,c.y,c.z));_m.decompose(_p,_q,_s);const p0=_p.clone(),q0=_q.clone();const th=place(l.ps,yaw,_p,l.ps[3]*.62);const f=clamp((fall-.12)/.88);if(!drop(_p,f,17))l.m.visible=false;const e=(1-Math.exp(-3.2*b))/(1-Math.exp(-3.2));p0.lerp(_p,e);p0.y+=Math.sin(Math.PI*e)*.9;keep(p0,2.2*(1-b)+.2);
        face(th,_q2).multiply(Qe(.32*(l.ps[1]>0?1:-1),k==='O'?-.35:.3,k==='B'?.35:-.4));q0.slerp(_q2,smooth(e));q0.multiply(_q3.setFromAxisAngle(V(.4,.8,.2).normalize(),(1-e)*Math.sin(Math.PI*e)*3+f*3+ri*.05));_m.compose(p0,q0,_s.setScalar(mix(l.s,l.ps[3],smooth(b))));_m.multiply(_m2.makeTranslation(-c.x,-c.y,-c.z));}
      l.m.matrix.copy(_m);l.m.userData.u.uGlow.value=0;}
    // ---- coins and chips
    const bitsOn=b>.0&&fall<1&&!news2;tanW=Math.tan(fov*D/2)*asp;[coinF,coinFl,chips,chipL].forEach(m=>m.visible=bitsOn);
    if(bitsOn){const run=(q,m1,m2,n,col)=>{const th=place(q.ps,yaw,_p);const f=clamp((fall-q.dl)/(q.late?.58:1-q.dl));if(!drop(_p,f,18,q.late?2.3:3.2))return n;const p0=q.p0.clone().applyQuaternion(bq).add(BP);const e=(1-Math.exp(-(3.6+q.dl*3)*b))/(1-Math.exp(-(3.6+q.dl*3)));p0.lerp(_p,e);p0.y+=Math.sin(Math.PI*e)*.6*q.p0.y;keep(p0,.95*(1-b)+.1);if(!seen(p0,.35))return n;
        face(th,_q).multiply(q.q1);_q2.copy(q.q0).slerp(_q,smooth(clamp(e*1.02)));_q2.multiply(_q3.setFromAxisAngle(q.ax,(1-e)*q.sp+f*q.sp*.8+(ri)*q.roll*.35));const k=mix(.62,1,smooth(clamp(b*2)))*q.ps[3];inst(m1,n,p0,_q2,k);if(col)m1.userData.A.setXYZW(n,col[0],col[1],col[2],1);inst(m2,n,p0,_q2,k);return n+1;};
      let n=0;for(let i=0;i<NC;i++)n=run(bits[i],coinF,coinFl,n);flush(coinF,n);flush(coinFl,n);n=0;for(let i=0;i<NH;i++)n=run(cb[i],chips,chipL,n,CC[i%4]);flush(chips,n);flush(chipL,n);}
    // ---- the ring itself
    ring.visible=b>.02&&fall<1&&!news2;
    if(ring.visible){const er=easeOut(clamp((b-.05)/.8),2.6);let rn=0;for(let i=0;i<NRING;i++){let d=((i-ri)%NRING+NRING*1.5)%NRING-NRING/2;const q=rs[i];const w=Math.max(0,1-Math.abs(d)),wf=smooth(w)*smooth(clamp((b-.45)/.5))*(1-clamp(fall*5));
          const hv=A.hoverRing===i?1:0;q.h+=(hv-q.h)*Math.min(1,dt*10);if(Math.abs(hv-q.h)>.004)busy=true;
          const th=d*22.5*D,r=mix(4.95,3.12,wf);const f=clamp((fall-q.dl)/(1-q.dl));
          const ph=clamp(d,-2.25,2.25)*46*D,out=Math.abs(d)>2;if(pt)_p.set(cen.x,cen.y+REEL.y-REEL.r*Math.sin(ph)-(out?Math.sign(d)*2.2:0),cen.z-REEL.d-REEL.r*(1-Math.cos(ph)));else _p.set(cen.x+r*Math.sin(th),cen.y+Math.sin(i*2.4)*.12*(1-wf),cen.z-r*Math.cos(th));const alive=drop(_p,f,17)&&!(pt&&Math.abs(d)>1.5&&er>.30&&(out||er<.97));if(b<1)_p.lerp(BP,Math.pow(1-er,1.6));
          const tw=(1-er)*(3+i%3)*(i%2?1:-1);q.px+=((hv?st.hx||0:0)-q.px)*Math.min(1,dt*9);q.py+=((hv?st.hy||0:0)-q.py)*Math.min(1,dt*9);
          if(pt)_q.setFromAxisAngle(AX,ph).multiply(Qe(tw*.5+f*(3+i%4),tw,f*q.ax*2));else _q.setFromAxisAngle(UP,-th).multiply(Qe((1-wf)*Math.sin(i*1.7)*.10+tw*.5+f*(3+i%4)+q.py*.16,(1-wf)*Math.cos(i*2.3)*.10+tw+q.px*.22,(1-wf)*Math.sin(i*3.1)*.045+f*q.ax*2));if(alive&&seen(_p,1)){inst(ring,rn,_p,_q,mix(.10,1,smooth(er))*(1+.02*q.h));ring.userData.A.setXYZW(rn,...uvs[i]);rn++;}q.t.copy(_p);(q.q=q.q||new THREE.Quaternion()).copy(_q);q.th=th;q.wf=wf;q.d=d;}
      flush(ring,rn);ring.userData.u.uCool.value=.16;}
    // ---- glow of the blast
    const cg=b>0&&b<.75&&!news2;core.visible=cg||(glow>0&&b<=0);if(core.visible){coreM.uniforms.uP.value.copy(BP);coreM.uniforms.uR.value=b>0?mix(.9,3.4,easeOut(clamp(b*2.2))):.8;coreM.uniforms.uE.value=b>0?30*Math.exp(-b*13):glow*glow*2.2;coreM.uniforms.uH.value=clamp(b*3);}
    emb.visible=b>0&&b<1&&!news2;if(emb.visible){emb.material.uniforms.uP.value.copy(BP);emb.material.uniforms.uT.value=b*1.15;emb.material.uniforms.uC.value.copy(cam.position);emb.material.uniforms.uK.value=1;}
    A.flash=b>0?1.35*Math.exp(-Math.pow((b-.045)/.036,2)):0;const bs=proj(BP);A.rays=[bs[0]/W,1-bs[1]/H,b>0?(b<.45?1.25*Math.exp(-b*14):0):glow*glow*.9];
    if(b<=0&&!news2)U.uCore.value.set(BP.x,BP.y,BP.z,.05),U.uCoreC.value.set(1,.42,.12).multiplyScalar(glow*glow*1.2);
    else if(!news2&&s<0){const k=Math.exp(-b*5);U.uCore.value.set(mix(BP.x,0,eb),mix(BP.y,HC-2.6,eb),mix(BP.z,CZ-.4,eb),.5);const e=mix(4.2,120,k)*(1-smooth(clamp((s+H)/(H*.6))));U.uCoreC.value.set(1,mix(.74,.56,k),mix(.50,.24,k)).multiplyScalar(e);}
    else U.uCoreC.value.setScalar(0);
    // ---- hero cord and spark
    cord.visible=b<=0&&u<TL.blast[0]+.01;const sb=mix(cL,sNeck,smooth(burn)*.35+burn*.65);
    if(cord.visible){cord.userData.u.uRope.value.set(sb,-1,1,HM.cr);cord.matrix.identity();}
    let sp=A.spark;sp.on=0;U.uSparkE.value.setScalar(0);
    if(b<=0&&!news2){cC.getPointAt(clamp(sb/cL),_p);const tg=cC.getTangentAt(clamp(sb/cL));U.uSparkP.value.copy(_p).addScaledVector(tg,.03);const w=_p.clone(),P=proj(w);const ins=1-smooth(seg(burn,.93,1));sp.on=ins;sp.x=P[0];sp.y=P[1];const P2=proj(w.add(tg));sp.a=Math.atan2(P2[1]-P[1],P2[0]-P[0]);U.uSparkE.value.set(5.4,2.9,1.15).multiplyScalar(ins*.62);cord.userData.u.uRope.value.z=ins;}
    // ---- tray
    const trOn=u>TL.fall[0]+.05&&s<S3+H*.55;tray.visible=gland.visible=trOn;
    if(s>-(pt?.43:.60)*H&&trOn)tc.forEach((c,i)=>{if(!c.go){c.go=true;c.t=s>.55*H?9:-i*.095;}});
    const vy=Math.abs(y-(A.yp??y))/H/Math.max(dt,.001);A.yp=y;A.vy=(A.vy||0)+(vy-(A.vy||0))*Math.min(1,dt*12);const pace=clamp(A.vy/.47,1,2.4);
    if(s<-.97*H)tc.forEach(c=>{c.go=false;c.t=-1;c.led=0;c.on=false;});
    let locked=0;tc.forEach((c,i)=>{const on=trOn&&c.go;c.a.visible=c.b.visible=on;if(!on)return;if(c.t<4){c.t+=dt*pace;if(c.t<0)c.a.visible=c.b.visible=false;busy=true;}
      const t=Math.max(0,c.t),y0=6.2,g=42,tf=pt?.36:Math.sqrt(2*(y0-ty)/g);let yy,tilt=0,ox=0,oz=0;if(t<tf){if(pt){const k=t/tf,col=i%3-1;ox=(col||((i/3|0)%2?1:-1))*3.0*(1-k);oz=.62*(1-k);yy=ty+.92*(1-k*k);}else yy=y0-.5*g*t*t;tilt=(1-t/tf)*c.sp;}else{const q=t-tf;const v1=pt?4.4:6.2,t1=2*v1/g;if(q<t1){yy=ty+v1*q-.5*g*q*q;tilt=-.34*Math.sin(Math.PI*q/t1);}else{const w=q-t1;yy=ty;tilt=.16*Math.exp(-w*9)*Math.cos(w*34);yy+=Math.abs(tilt)*.36;}if(!c.on){c.on=true;A.onLock&&A.onLock(i);}}
      const lt=c.on?1:0;c.led+=(lt-c.led)*Math.min(1,dt*(lt?16:8));if(Math.abs(lt-c.led)>.01)busy=true;if(t>tf+.35)locked++;
      const hv=A.hoverCoin===i,se=A.sel===i&&c.t>1.0;const tl=(hv?.42:0)+(se?.20:0);const pl=c.lift;c.lift+=(tl-c.lift)*Math.min(1,dt*9);c.tx+=((hv?(st.hx||0):0)-c.tx)*Math.min(1,dt*9);c.ty+=((hv?(st.hy||0):0)-c.ty)*Math.min(1,dt*9);if(Math.abs(pl-c.lift)>.0006)busy=true;
      _p.set(c.x+ox,yy+c.lift,c.z+oz);_q.setFromAxisAngle(c.ax,tilt).multiply(Qe(-Math.PI/2,0,0));if(c.lift>.01)_q.premultiply(Qe(c.ty*.55+.30*c.lift*(hv?1:.6),0,-c.tx*.55));c.a.matrix.compose(_p,_q,_s.setScalar(CS));c.b.matrix.copy(c.a.matrix);c.w=_p.clone();
      tray.userData.u.uLedA.value[(2-(i/3|0))*3+i%3].set(1,.30,.16).multiplyScalar(c.led*(se||hv?7.5:2.6));});
    A.locked=locked;tu.uLeds.value=trOn?locked/9:0;
    // ---- table, second cord, plaques
    const tabOn=u>TL.fall[0]-.02;tu.uEdge.value=s>S3*.5?N.ze-.049:1e6;tu.uPat.value=tabOn?1:0;tu.uTray.value.set(TRAY.x,TRAY.z,1.99*KT,trOn?1:0);tu.uBall.value.set(bp.x,bp.y,bp.z,(b<=0||news2)&&!A.bombGone?RB:0.0001);
    const lit=N.ready&&s>H*.12&&(locked>=9||s>H*.45);cord2.visible=N.ready&&trOn||s>S3*.2;edge.visible=s>S3*.5;
    if(cord2.visible){cord2.matrix.identity();const tgt=lit?A.sparkAt(st):0;if(A.sc===sc&&A.s2===undefined)A.s2=tgt;if(Math.abs(tgt-A.s2)>6)A.s2=tgt+Math.sign(A.s2-tgt)*6;const ds=(tgt-A.s2)*(1-Math.exp(-dt*11));A.s2+=ds;if(Math.abs(tgt-A.s2)>.002)busy=true;else A.s2=tgt;
      const s2=A.s2,k=lit&&s2<cL2-.06?1:0;A.lit=(A.lit||0)+(k-(A.lit||0))*Math.min(1,dt*12);if(Math.abs(k-A.lit)>.01)busy=true;cord2.userData.u.uRope.value.set(s2>.0001?s2:-1,1,A.lit,.050);tu.uBurn.value=s2;tu.uEmber.value=A.lit;
      const i=clamp(s2/cL2)*1200,i0=Math.min(1199,Math.floor(i)),a=xs[i0],c=xs[i0+1],f=i-i0;_p.set(mix(a[0],c[0],f),mix(a[1],c[1],f),mix(a[2],c[2],f));A.sp2=_p.clone();if(A.lit>.01&&s>-H*.5){U.uSparkP.value.copy(_p);U.uSparkP.value.y+=.16;U.uSparkE.value.set(1.9,1.0,.40).multiplyScalar(A.lit);const P=proj(_p.clone());sp.on=A.lit;sp.x=P[0];sp.y=P[1];sp.a=Math.atan2(a[2]-c[2],a[0]-c[0]);}
      A.glow2=s2>cL2-.45?Math.pow(clamp((s2-cL2+.45)/.6),2)*10:0;if(A.glow2>0&&news2)U.uCore.value.set(bp.x,bp.y,bp.z,.05),U.uCoreC.value.set(1,.42,.12).multiplyScalar(A.glow2*.06);}
    else{A.s2=undefined;tu.uBurn.value=-1;}
    news.visible=s>S3*.05;let nb=0;const spx=A.sp2?A.sp2.x:-9;
    if(news.visible){ns.forEach((n,i)=>{const on=s>S3*.42&&(pt?spx>n.x-1.36||(i===0&&A.sp2&&A.sp2.z>n.z-.15):spx>n.x-1.02)||(s>S3*.42&&(y-st.yNews)>st.newsLen*.985);n.to=on?1:0;if(n.f!==n.to){n.f+=Math.sign(n.to-n.f)*Math.min(Math.abs(n.to-n.f),dt/(pt?.46:.62));busy=true;}const f=n.f,e=easeIO(f);const hv=A.hoverNews===i&&f>.99?1:0;const ph=n.h;n.h+=(hv-n.h)*Math.min(1,dt*9);if(Math.abs(ph-n.h)>.0006)busy=true;
        const land=f>.8?Math.sin((f-.8)/.2*Math.PI)*.03*(1-(f-.8)/.2):0;_p.set(n.x,.048+Math.sin(Math.PI*clamp(f/.88))*1.02*(f<.88?1:0)+land+n.h*.22,n.z);const an=mix(Math.PI/2,-Math.PI/2,clamp(e*1.0));_q.copy(Qe(an,0,0));if(n.h>.001)_q.premultiply(Qe((st.hy||0)*.22*n.h,0,-(st.hx||0)*.22*n.h));inst(news,i,_p,_q,N.k);n.p=_p.clone();
        if(Math.abs(n.x-cx)<4.4&&nb<NB){tu.uBox.value[nb].set(n.x,n.z,.75*N.k,.5*N.k);tu.uBoxH.value[nb]=_p.y-.048;nb++;}});flush(news);}
    tu.uNB.value=nb;
    // ---- light
    const rR=pt?rigRt:rigR;let rig=mixRig(pt?rigHt:rigH,rR,smooth(clamp(b*1.5)));A.floorC=pt&&b<.5?[.34,.105,.27]:null;tu.uSpk.value=pt?.3:1;if(u>TL.fall[0])rig=mixRig(rR,rigT,smooth(seg(s,-H*1.25,-H*.35)));if(s>0)rig=mixRig(rigT,rigN(cx,Math.max(N.zn,cz)),smooth(clamp(s/S3)));A.rig=rig;
    A.room=news2||s>-H*.75?roomT:b>.055?roomB:roomA;A.roomK=b>.055?1:1;
    A.shOn=b<.02||u>TL.fall[0]+.2;if(b<.5){A.shAt=[0,.4,0];A.shFov=48;}else if(s<S3*.6){A.shAt=[TRAY.x,.2,TRAY.z+.4];A.shFov=52;}else{A.shAt=[cx,0,Math.max(N.zn,cz)];A.shFov=58;}
    tu.uRef.value=pitch<.35?1:pitch<.62?1-smooth((pitch-.35)/.27):0;A.mirror=tu.uRef.value>0&&(cy<3||pitch>.12)&&u<TL.fall[1]+1;tu.uWall.value=1-smooth(seg(pitch,.5,1.1));
    {const k=1-eb,t=Math.tan(fov*D/2);if(pt)tu.uTan.value.set(mix(1,t*asp/.156,k),mix(1,t/.3376,k)),tu.uHaze.value.w=A.sh;else tu.uTan.value.set(mix(1,t*asp/.3886,k),mix(1,t/Math.tan(12*D),k));}
    tu.uHazeC.value.set(...[0,1,2].map(i=>mix([.0205,.0118,.066][i],[.030,.012,.075][i],smooth(clamp(b*2)))));tu.uWallC.value.set(...[0,1,2].map(i=>mix([.0058,.0040,.0215][i],[.0085,.0050,.0290][i],smooth(clamp(b*2)))));
    A.th=mix(1.15,1.75,smooth(clamp(b*1.4)));A.focus=b<.5?HM.focus:u<TL.fall[0]?(pt?REEL.d:3.1):7;A.lens=b<=0?.014:u<TL.fall[0]&&b>=1?.007:0;A.gold=b<.02&&!news2?.05:mix(.42,.07,smooth(seg(s,-H*1.2,-H*.3)));
    return busy;};
  // arc length the fuse should have reached for the current scroll
  A.sparkAt=st=>{const {y,H}=st,s=y-st.yTray,S3=st.yNews-st.yTray;const at=(f)=>{let lo=0,hi=1200;for(let k=0;k<12;k++){const m=(lo+hi)>>1;if(f(xs[m]))lo=m;else hi=m;}return lo/1200*cL2;};
    const corner=at(p=>p[2]<N.zn+(N.dz||0)+.02&&p[0]<N.cx+.4);if(s<S3){const zt=mix(glP.z+.1,N.zn+(N.dz||0),smooth(seg(s,H*.12,S3)));return Math.min(corner,at(p=>p[2]<zt&&p[0]<N.cx+.4));}
    const q=clamp((y-st.yNews)/st.newsLen);if(q>=.985)return cL2+.16;const cx=N.path(q),xt=cx+mix(N.cx+.12-N.c0,N.lead,smooth(clamp(q*5)));if(xt>N.xb-1.5){const s0=at(p=>p[0]<N.xb-1.5);const q0=(N.xb-1.5-N.lead-N.c0)/(N.end-N.c0);return mix(s0,cL2,clamp((q-q0)/(.985-q0)));}return Math.max(corner,at(p=>p[0]<xt&&!(p[0]>N.xb-1.4)));};
  // ---------- drawing
  const hide=[core,emb,floor,coinFl,chipL],flying=[coinF,chips,ring,badge.m,...shell.map(s=>s.m),...Object.values(LET).map(l=>l.m)];
  const setCam=(rt,n)=>{const w=S.pw,h=S.ph;let ox=S.jit[0],oy=S.jit[1]-A.sh*h;cam.position.copy(A.cp);if(n>1&&A.lens>0){const r=Math.sqrt(halton(n,5))*A.lens,a=halton(n,7)*6.283,lx=Math.cos(a)*r,ly=Math.sin(a)*r;cam.position.addScaledVector(V(1,0,0).applyQuaternion(cam.quaternion),lx).addScaledVector(V(0,1,0).applyQuaternion(cam.quaternion),ly);const k=h/2/Math.tan(cam.fov*D/2)/A.focus;ox-=lx*k;oy+=ly*k;}cam.setViewOffset(w,h,ox,oy,w,h);cam.updateMatrixWorld(true);};
  A.prepare=(rt,n)=>{A.cp=A.cp||V();if(!n||n===1)A.cp.copy(cam.position);sc.updateMatrixWorld(true);setCam(rt,n);
    S.rig(A.rig);S.setRoom(A.room,A.roomK);U.uGold.value=A.gold;U.uShOn.value=A.shOn?1:0;U.uFloor.value.set(...(A.floorC||[.024,.017,.073]),A.pitch>-1&&(A.b<.5||A.fall>0)?1:0);S.level(objs,2);// what flies close to the lamp would throw a giant shadow on the table
    if(A.shOn){const h=A.fall>0&&A.fall<1?[...hide,...flying]:[...hide];for(const c of tc)if(c.w&&c.w.y>1.5)h.push(c.a,c.b);S.shadow(sc,A.rig[0],A.shAt,A.shFov,n,h);}
    if(A.mirror){gl.setRenderTarget(S.T.mir);gl.setClearColor(new THREE.Color(.0062,.0043,.0225),1);gl.clear();sc.matrix.makeScale(1,-1,1);sc.matrixWorldNeedsUpdate=true;sc.updateMatrixWorld(true);S.rig(A.rig,-1);U.uSparkP.value.y*=-1;U.uCore.value.y*=-1;const on=U.uShOn.value,fw=U.uFloor.value.w;U.uShOn.value=0;U.uFloor.value.w=0;for(const o of objs)if(o.visible)bindFrame(o,cam);const cv=core.visible,ev=emb.visible;core.visible=emb.visible=floor.visible=false;gl.render(sc,cam);core.visible=cv;emb.visible=ev;floor.visible=true;U.uShOn.value=on;U.uFloor.value.w=fw;U.uSparkP.value.y*=-1;U.uCore.value.y*=-1;S.rig(A.rig);sc.matrix.identity();sc.matrixWorldNeedsUpdate=true;sc.updateMatrixWorld(true);gl.setClearColor(0,1);}
    tu.tR.value=S.T.mir.texture;};
  A.draw=(rt,n)=>{tu.iVP.value.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);tu.uCam.value.copy(cam.position);tu.uSeed.value=n*13.7;S.level(objs,S.rest?0:1);for(const o of objs)if(o.visible)bindFrame(o,cam);gl.setRenderTarget(rt);gl.render(sc,cam);};
  A.done=()=>{cam.position.copy(A.cp);cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);};
  // where the bomb leaves the table, in the coordinates of the next section
  A.hand=st=>{const {H,W}=st,run=N.ze-N.bp.z+.10,dE=H*.03+run*st.ppu*1.02,f=H/2/(TH*(HC-RB)),cz=N.zn+dE/st.ppu;const q=new THREE.Quaternion().setFromAxisAngle(V(1,0,0),-Math.PI/2).invert().multiply(new THREE.Quaternion().setFromAxisAngle(V(1,0,0),run/RB).multiply(N.bq));return{x:W/2+(N.xb-N.end)*f,y:H/2+(N.bp.z+run-cz)*f-(H-dE),r:RB*f,q,d:dE};};
  A.edgeY=st=>{const d=st.y-st.yNews-st.newsLen;return d<=0?st.H:st.H-d;}; // where the table top ends on screen
  A.shell=shell;A.badge=badge;A.RB=RB;return A;
}
