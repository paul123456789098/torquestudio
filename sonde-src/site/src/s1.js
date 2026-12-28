// the night: one rack in an empty hall, a camera that walks around it, then the morning inside its top unit
import * as THREE from 'three';
import { U,V,view,R } from './gl.js'; import { PART,copy,SERV,SPAN,uz,BED,CLOCK,BEDZ,UU } from './parts.js'; import { clamp,lerp,ss,damp,seg } from './util.js';
import { G,castShadow } from './hw.js'; import { hall,ROOM,LAMPG,REP } from './mats.js'; import * as LED from './led.js'; import * as CB from './cables.js'; import { Zero } from './zero.js'; import { NC } from './ropes.js'; import * as RACKS from './racks.js'; import { nightSky } from './tex.js';
export const scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(20,1,1,400), rack=new THREE.Group();
export const st={on:1,dm:1,T:0,yaw:0,pitch:0,vy:0,out:{},broken:false,q:0,lamp:1,lampTo:1}; export let zero;
const FOV=20,FOV2=14, tan=f=>Math.tan(f*Math.PI/360),WZ=uz(BED);
// b: beat, az/el degrees, mm: how many millimetres of the world the window height shows, t: target, ox: shift of the object in fractions of the window width, sh: lens shift in mm
const K=[
 {b:0,   az:28, el:5.5,mm:1165,t:[0,290,440],ox:.004},
 {b:1,   az:-8, el:1.5,mm:800, t:[0,0,545],  ox:.17},
 {b:2,   az:67, el:7.5, mm:1150,t:[0,40,440], ox:.17},
 {b:3,   az:20, el:13, mm:430, t:[24,-60,86], ox:.185},
 {b:4,   az:20, el:5,  mm:1090,t:[0,250,450],ox:.17},
 {b:4.3, az:20, el:5,  mm:1075,t:[0,250,450],ox:.17},
 {b:5,   az:0,  el:4,  mm:184, t:[0,330,WZ+121],ox:0,f:13},
 {b:6.1, az:0,  el:3.2,mm:177, t:[0,330,WZ+123],ox:0,f:13},
 {b:6.9, az:0,  el:0,  mm:0,   t:[0,0,BEDZ], ox:0,sh:390,f:FOV2}];
export const END=6.9;
const DUSK=.46; // how blue the bedroom gets once the lamp is out
const NIGHT={cn:new THREE.Color(.42,.57,1),cw:new THREE.Color(1,.58,.25),ca:new THREE.Color(1,.155,.012),sun:new THREE.Color(.45,.61,1).multiplyScalar(5.2/Math.PI),dir:new THREE.Vector3(-.40,.40,.80).normalize()};
export function build(){
  scene.add(rack);
  const put=(n,z,o=PART[n])=>{o.position.y=z*U;rack.add(o);return o};
  put('shell',0); for(const k of [1,-1]){ const p=new THREE.Mesh(new THREE.PlaneGeometry(22*U,18*UU*U),new THREE.MeshBasicMaterial()); p.position.copy(V(k*246,5,uz(9))); p.layers.set(1); PART.shell.add(p); for(const [y,z] of [[26.7,840.1],[26.7,90.8],[589.3,840.1],[589.3,90.8]]){ const q=new THREE.Mesh(new THREE.PlaneGeometry(18*U,18*U),p.material); q.position.copy(V(k*282.6,y,z)); q.rotation.y=Math.PI/2; q.layers.set(1); PART.shell.add(q) } } /* no sun through the threaded holes and the panel locks */ put('clock',uz(CLOCK)); put('ledger',uz(0)); for(const n of ['bedframe','room','props','globe','duvetN','duvetM','pillowN','pillowM','sock','mug'])put(n,uz(BED));
  PART.blades={}; SERV.forEach((s,i)=>{PART.blades[s]=put('blade',uz(9-i),i?copy('blade'):PART.blade)});
  rack.add(PART.d4,PART.d0); const bx=new THREE.Box3().setFromObject(PART.d0); zero=new Zero(PART.d0,bx.getCenter(new THREE.Vector3()));
  PART.props.traverse(o=>{if(o.isMesh&&/^slipper/.test(o.material.name))st.slip=o}); // from outside only their tips show over the sill
  st.steel=[]; PART.shell.traverse(o=>{if(o.isMesh&&o.material.name==='steel')st.steel.push(o)}); // stems of the feet: a lone bright spot in the floor
  // the hall
  const H={x0:-24,x1:27,y0:-30,y1:17.5,h:34},F=hall('floor'),W=hall('wall'),pl=(w,h,m,x,y,z,rx,ry)=>{const p=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);p.position.set(x,y,z);p.rotation.set(rx,ry,0);p.layers.set(0);scene.add(p);return p};
  st.hall=[pl(H.x1-H.x0,H.y1-H.y0,F,(H.x0+H.x1)/2,0,-(H.y0+H.y1)/2,-Math.PI/2,0),pl(H.x1-H.x0,H.h,W,(H.x0+H.x1)/2,H.h/2,-H.y1,0,0),pl(H.y1-H.y0,H.h,W,H.x0,H.h/2,-(H.y0+H.y1)/2,0,Math.PI/2),pl(H.y1-H.y0,H.h,W,H.x1,H.h/2,-(H.y0+H.y1)/2,0,-Math.PI/2)];
  const b=new THREE.Box3().setFromObject(PART.globe).getCenter(new THREE.Vector3()); G.uLampP.value.copy(b); st.lampP=b; G.uLed.value=LED.tex; CB.build(rack); person(false); st.hall.push(RACKS.build(scene));
}
/** asleep under the duvet, or up already */
let woke=null; function person(up){ if(woke===up)return false; woke=up; for(const n of ['duvetN','pillowN','sock'])PART[n].visible=!up; for(const n of ['duvetM','pillowM','mug'])PART[n].visible=up; REP.value=up&&!st.flat?1:0; nightSky(!up); return true }
/** eyes close for a moment and open in the morning: the bed changes in between, whatever the scroll does */
let bl=0; function blink(up,dt){ if(woke===null){person(up);return true} if(!bl&&up!==woke)bl=1; if(!bl)return false; if(bl===1){ st.dm=Math.max(0,st.dm-dt/.13); if(st.dm===0){person(up);bl=2} } else { st.dm=Math.min(1,st.dm+dt/.34); if(st.dm===1)bl=0; else if(up!==woke)bl=1 } return true }
let day=null; export const isDay=()=>day;
/** night parts and day parts swap while they are out of sight */
export function mode(d){ if(d===day)return false; day=d; st.cast=0; if(d){ person(true); bl=0; st.dm=1; st.slip.visible=true } LED.stale(); for(const n of [...SERV.map(s=>PART.blades[s]),PART.ledger,PART.d4,PART.d0,PART.shell])n.visible=!d; CB.show(!d); scene.children.forEach(o=>{if(o.userData.page)o.visible=d}); return true }
const tmp=new THREE.Vector3(),A={},ease=x=>x*x*x*(x*(x*6-15)+10);
export function keyAt(b){
  let i=0; while(i<K.length-2&&b>K[i+1].b)i++; const a=K[i],c=K[i+1],x=clamp((b-a.b)/(c.b-a.b)); const t=i===0?1-Math.pow(1-x,1.6)*(1-.25*x):c.b===6.1?x:ease(clamp((x-.05)/.9)); const s2=view.h/(view.w/566);
  const as=view.w/view.h,tall=as<1.15,g=k=>k.mm||s2,need={0:1010,1:720,2:1240,3:640,4:900,4.3:900}; const fit=k=>!k.mm?1:tall?(k.mm>300?Math.max(1,(need[k.b]||700)/(k.mm*as)):1.04):k.mm>300?Math.max(1,1.62/as):Math.max(1,(330/k.mm)/as*.95);
  A.az=lerp(a.az,c.az,t); A.el=lerp(a.el,c.el,t); A.mm=Math.exp(lerp(Math.log(g(a)*fit(a)),Math.log(g(c)*fit(c)),t)); A.ox=lerp(a.ox,c.ox,i===0?ss(.56,1.02,b):t); A.sh=lerp(a.sh||0,c.sh||0,t); A.up=tall?lerp(a.mm>300?.18:0,c.mm>300?.18:0,t):0; if(tall)A.ox=0; A.t=a.t.map((v,j)=>lerp(v,c.t[j],t)); A.fov=lerp(a.f||FOV,c.f||FOV,t); return A;
}
export function place(b){
  const free=1-ss(4.25,4.7,b), k=keyAt(b), az=(k.az+st.yaw*free)*Math.PI/180, el=clamp(k.el+st.pitch*free,-1,38)*Math.PI/180, d=k.mm*U/2/tan(k.fov);
  tmp.copy(V(...k.t)); tmp.y+=k.sh*U; cam.fov=k.fov; cam.aspect=view.w/view.h; cam.near=Math.max(.3,d*.10); cam.far=d+70; cam.position.set(tmp.x+Math.sin(az)*Math.cos(el)*d,tmp.y+Math.sin(el)*d,tmp.z+Math.cos(az)*Math.cos(el)*d); cam.lookAt(tmp); cam.userData.ox=-k.ox*view.w; cam.userData.oy=k.sh*view.h/k.mm+(k.up||0)*view.h; cam.userData.focus=d; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
}
/** the sleeper breathes and the latency line keeps running, whether the page moves or not */
export function life(t){ st.T=t; const k=(t/4.7)%1,u=k<.40?.5-.5*Math.cos(Math.PI*k/.40):k<.88?.5+.5*Math.cos(Math.PI*(k-.40)/.48):0; G.uBr.value=u }
export const alive=()=>!day&&B<4.5;
/** the part of the window that lives while everything else stands still, css px */
export function part(){ const r=[1e9,1e9,-1e9,-1e9],e=Math.max(...SERV.map(s=>PART.blades[s].position.z))/U; for(const x of [-243,243])for(const y of [4,-e-12])for(const z of [uz(2)-1,uz(18)+1]){ tmp.copy(V(x,y,z)).applyMatrix4(cam.matrixWorldInverse); const k=view.h/2/Math.tan(cam.fov*Math.PI/360)/-tmp.z,X=view.w/2+tmp.x*k-(cam.userData.ox||0),Y=view.h/2-tmp.y*k-(cam.userData.oy||0); r[0]=Math.min(r[0],X);r[1]=Math.min(r[1],Y);r[2]=Math.max(r[2],X);r[3]=Math.max(r[3],Y) } const a=Math.max(0,Math.floor(r[0])),b=Math.max(0,Math.floor(r[1])),c=Math.min(view.w,Math.ceil(r[2])),d=Math.min(view.h,Math.ceil(r[3])); return c-a>8&&d-b>8?[a,b,c-a,d-b]:null }
const SEC=[[0,7],[.45,8],[1.35,16],[2.4,28],[3.45,40],[4.2,51],[4.6,51]];
export function clock(b){ if(b>4.8)return '07:30:00'; let i=0; while(i<SEC.length-2&&b>SEC[i+1][0])i++; const s=Math.floor(lerp(SEC[i][1],SEC[i+1][1],clamp((b-SEC[i][0])/(SEC[i+1][0]-SEC[i][0])))); return '03:14:'+String(s).padStart(2,'0') }
let tq=0,B=0; export const ms={};
export function update(b,dt){
  B=b; let mv=false,geo=false; const list=[...SERV,'ledger-db'];
  list.forEach((s,i)=>{ const o=s==='ledger-db'?PART.ledger:PART.blades[s], L=s==='ledger-db', on=ss(1.36+i*.055,1.62+i*.055,b)*(1-ss(L?3.45:2.40+(8-i)*.02,L?3.75:2.70+(8-i)*.02,b)), to=(SPAN[s]*.1*on*(L&&b>2.4?lerp(1,.16,ss(2.4,2.9,b)):1)+(st.out[s]||0))*U; const z=damp(o.position.z,to,14,dt); if(Math.abs(z-to)>2e-4||o.position.z!==to)mv=geo=true; o.position.z=Math.abs(z-to)<2e-4?to:z; ms[s]=o.position.z/U*10 });
  G.uOut.value=clamp(PART.blades.edge.position.z/4.19); const lz=PART.ledger.position.z;
  // the zero and the cables
  const broken=b>2.62&&b<3.5; if(broken!==st.broken){st.broken=broken;st.q=0;tq=0; broken?zero.drop():zero.back()} tq+=dt;
  while(st.q<NC&&tq>(broken?.16:.10)+st.q*.021){ const c=(st.q*7+3)%NC; st.q++; if(broken){ if(![3,14,25,36].includes(c))CB.ropes.unplug(c,1) } else CB.ropes.replug(c); mv=true }
  if(b<4.62&&CB.ropes.step(dt,lz/U)){CB.write();mv=geo=true}
  PART.d4.position.set(-166*U,(uz(0)+UU-23.5)*U,lz+2*U); zero.home.set(-112+zero.c.x,uz(0)+UU-23.5+zero.c.y,lz/U+2+zero.c.z); if(zero.step(dt))mv=geo=true;
  // honeycomb: the graph, then the request, then the graph settling
  const head=lerp(-.4,11.5,seg(.16,1.12,b)), fix=seg(3.55,4.12,b), dim=b<2?1-ss(1.28,1.46,b):ss(3.42,3.58,b), pulse=b>1.42&&b<3.4?seg(1.44,2.06,b)*9:-1;
  if(!day&&LED.draw({T:st.T,head:b>2?15:head,fix:fix>0?fix:0,dim,pulse,hot:b>1.95&&pulse>6}))mv=true;
  st.al=ss(.8,5,head)*dim*(b>2?1-ss(.05,.5,fix):1);
  const lt=st.lampTo*(1-ss(4.53,4.69,b)); st.lamp=damp(st.lamp,lt,10,dt); if(Math.abs(st.lamp-lt)>.004)mv=true; else st.lamp=lt; if(blink(b>4.72,dt))mv=true; const sv=b>4.5; if(st.slip.visible!==sv){st.slip.visible=sv;mv=true} const hv=b<5.2; if(st.hall[0].visible!==hv)st.hall.forEach(h=>h.visible=hv);
  if(geo)st.moved=true; return mv;
}
const sc=new THREE.Vector3(0,4.3,2.0),dir=new THREE.Vector3(),c1=new THREE.Color();
/** direction towards the morning sun: it starts far on the right and comes round to the front */
export const SUN0=27; export const sunDir=(o,az,el)=>{az*=Math.PI/180;el*=Math.PI/180;return o.set(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el))};
export function light(){
  const b=B,night=b<4.72; G.uDay.value=0; G.uLedZ.value=154.3; const i1=ss(.30,1,st.on),i0=ss(0,.42,st.on); G.uCW.value.copy(NIGHT.cw).multiplyScalar(st.lamp*1.25*i0); LAMPG.value=9; G.uCA.value.copy(NIGHT.ca).multiplyScalar(st.al*5.2);
  G.uLedA.value.setRGB(.62,.80,1.0).multiplyScalar(2.6*ss(.2,.6,st.on)); G.uLedB.value.setRGB(1,.125,.006).multiplyScalar(3.5);
  if(night){ // a cloud takes the moon while the incident lasts
    const m=(1-.86*ss(.30,.85,b)*(1-ss(1.50,2.0,b)))*(1-ss(4.35,4.66,b)); const f=(.62+.38*m)*(.04+.96*i1); G.uCN.value.copy(NIGHT.cn).multiplyScalar(f); G.uCR.value.copy(NIGHT.cn).multiplyScalar(lerp(.24,DUSK,ss(4.5,4.68,b))*f); G.uSunC.value.copy(NIGHT.sun).multiplyScalar(m*i1); G.uGob.value=1; G.uGo.value.set(-1950,-3000,1260,520); G.uEnvM.value=0; G.uEnvI.value=(.55+.45*m)*(.05+.95*i1); G.uRise.value=0; const near=ss(2.35,2.8,b)*(1-ss(3.3,3.7,b)); if(st.moved||st.cast!==1||near!==st.near){ castShadow(R,scene,sc3.copy(sc).lerp(scN,near),lerp(8.6,4.7,near),NIGHT.dir,1.2,true); st.cast=1; st.moved=false; st.near=near } }
  else { st.cast=2; const r=ss(4.70,5.2,b); sunDir(dir,lerp(70,SUN0,seg(4.95,6.35,b)),3); G.uRise.value=1; G.uSunC.value.setRGB(1,.66,.38).multiplyScalar(1.9*r); c1.setRGB(.60,.74,1).multiplyScalar(.62); G.uCR.value.copy(NIGHT.cn).multiplyScalar(.62*DUSK).lerp(c1,r); G.uCN.value.copy(NIGHT.cn).multiplyScalar(.62).lerp(c1.multiplyScalar(2.2),r); G.uGob.value=0; G.uEnvM.value=r; G.uEnvI.value=lerp(.55,.62,r); const k=ss(6.1,6.8,b); sc2.set(0,lerp(WZ+111,BEDZ,k)*U,lerp(-1.4,.4,k)); castShadow(R,scene,sc2,lerp(2.9,3.75,k),dir,.9) }
}
const sc2=new THREE.Vector3(),sc3=new THREE.Vector3(),scN=V(-20,-140,70); // the close-up gets a tighter shadow map
