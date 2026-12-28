// hands on the rack: turn it, pull the units, switch the lamp, throw the zero, wake or put to sleep any window of the last wall
import * as THREE from 'three'; import { U,view } from './gl.js'; import { SERV,uz,UU,BED,PART } from './parts.js'; import { $,clamp,damp } from './util.js'; import * as S1 from './s1.js'; import * as S3 from './s3.js';
const o=new THREE.Vector3(),d=new THREE.Vector3(); let hover=null,drag=null,vx=0,B=0,wake=()=>{};
/** ray through a point of the window in rack millimetres (x right, y back, z up) */
function ray(x,y,cam){ const f=view.h/2/Math.tan(cam.fov*Math.PI/360); d.set((x-view.w/2+(cam.userData.ox||0))/f,-(y-view.h/2+(cam.userData.oy||0))/f,-1).normalize().transformDirection(cam.matrixWorld); o.copy(cam.position); return [[o.x*100,-o.z*100,o.y*100],[d.x,-d.z,d.y]] }
function box([p,r],a,b){ let t0=0,t1=1e9; for(let i=0;i<3;i++){ const q=1/(r[i]||1e-9),u=(a[i]-p[i])*q,v=(b[i]-p[i])*q; t0=Math.max(t0,Math.min(u,v)); t1=Math.min(t1,Math.max(u,v)) } return t1>=t0?t0:0 }
/** what is under the pointer */
function pick(x,y){ const r=ray(x,y,S1.cam); let best=null,t=1e9; const see=(id,a,b)=>{ const h=box(r,a,b); if(h&&h<t){t=h;best=id} };
  if(S1.zero.state==='loose'){ const z=S1.zero.pos; see('zero',[z.x-30,z.y,z.z],[0,0,0]); const c=[z.x,-z.z,z.y]; best=null;t=1e9; see('zero',[c[0]-32,c[1]-32,Math.max(0,c[2]-32)],[c[0]+32,c[1]+32,c[2]+32]) }
  SERV.forEach((s,i)=>{ const e=PART.blades[s].position.z/U,z=uz(9-i); see(s,[-241,-e-14,z+.6],[241,Math.min(0,-e+440),z+43.8]) }); see('room',[-216,-15,uz(BED)+16],[216,40,uz(BED)+206]); see('rack',[-284,-13,36],[284,628,895]); return [best,r,t] }
export function bind(cam,dirty,beatOf){
  wake=dirty; const N=$('#night'); const cur=c=>{ if(N.style.cursor!==c)N.style.cursor=c };
  const over=e=>{ if(drag)return; B=beatOf(); if(B>4.25){ set(null); cur(''); return } const [id]=pick(e.clientX,e.clientY); set(id); cur(id==='room'||SERV.includes(id)?'pointer':id?'grab':'') };
  const set=id=>{ if(id===hover)return; if(SERV.includes(hover)&&!st[hover])S1.st.out[hover]=0; hover=id; if(SERV.includes(id)&&!st[id]&&B<4.25&&!(B>1.2&&B<3.6))S1.st.out[id]=15; wake() };
  N.addEventListener('pointermove',e=>{ if(!drag){ if(e.pointerType==='mouse')over(e); return } const dx=e.clientX-drag.x,dy=e.clientY-drag.y; if(!drag.on&&Math.hypot(dx,dy)>5){drag.on=true;N.setPointerCapture(e.pointerId);cur('grabbing')} if(!drag.on)return;
    if(drag.id==='zero'){ const [p,r]=ray(e.clientX,e.clientY,S1.cam),t=(drag.y0-p[1])/r[1]; S1.zero.grab=S1.zero.grab||new THREE.Vector3(); S1.zero.grab.set(p[0]+r[0]*t,Math.max(26,p[2]+r[2]*t),-drag.y0); S1.zero.sleep=0 } else { const g=.22; vx=(e.clientX-drag.lx)*-g/Math.max(.008,(e.timeStamp-drag.lt)/1000)*.5+vx*.5; S1.st.yaw=soft(drag.yaw-dx*g); S1.st.pitch=clamp(drag.pitch+dy*.10,-6,22) } drag.lx=e.clientX; drag.lt=e.timeStamp; wake() });
  const st={}; N.addEventListener('pointerdown',e=>{ if(e.target.closest('a')||e.button)return; B=beatOf(); if(B>4.25)return; const [id]=pick(e.clientX,e.clientY); if(!id)return; if(e.pointerType!=='mouse'&&id==='rack')return; vx=0; drag={id,x:e.clientX,y:e.clientY,lx:e.clientX,lt:e.timeStamp,yaw:S1.st.yaw,pitch:S1.st.pitch,on:false,y0:id==='zero'?-S1.zero.pos.z:0}; if(e.pointerType==='mouse')e.preventDefault() });
  const up=e=>{ if(!drag)return; const q=drag; drag=null; if(q.id==='zero')S1.zero.grab=null; if(!q.on&&e.type==='pointerup'){ vx=0; if(q.id==='room'){ S1.st.lampTo=S1.st.lampTo?0:1 } else if(SERV.includes(q.id)&&!(B>1.2&&B<3.6)){ st[q.id]=!st[q.id]; S1.st.out[q.id]=st[q.id]?150:0 } } cur(''); wake() }; N.addEventListener('pointerup',up); N.addEventListener('pointercancel',up); N.addEventListener('pointerleave',()=>{ if(!drag)set(null) });
  resetUnits=()=>{ let m=false; for(const k in st)if(st[k]){st[k]=false;m=true} for(const k in S1.st.out)if(S1.st.out[k]){S1.st.out[k]=0;m=true} return m };
  const E=$('#end'); E.addEventListener('click',e=>{ if(e.target.closest('a'))return; const [c,r]=S3.pick(e.clientX,e.clientY,S1.cam); S3.toggle(c,r); wake() }); E.style.cursor='pointer';
}
let resetUnits=()=>false; const LIM=52; const soft=y=>{ const s=Math.sign(y),a=Math.abs(y); return a<LIM?y:s*(LIM+14*(1-Math.exp(-(a-LIM)/40))) };
/** inertia after the hand lets go; scrolling brings the rack back to its pose */
export function update(b,dt,moved){ const s=S1.st; let m=false; if(!drag&&Math.abs(vx)>.4){ s.yaw=soft(s.yaw+vx*dt); vx*=Math.exp(-2.6*dt); m=true } if(!drag&&moved){ const k=Math.exp(-moved/170); if(Math.abs(s.yaw)>.02||Math.abs(s.pitch)>.02){ s.yaw*=k; s.pitch*=k; vx*=k; m=true } else s.yaw=s.pitch=0; if(b>1.15&&resetUnits())m=true } return m||!!drag }
