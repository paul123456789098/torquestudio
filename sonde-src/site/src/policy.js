// the control panel: hours on a ring, nine services on switches, depth on a fader, a key that decides who presses the button
import * as THREE from 'three'; import { U,V,view } from './gl.js'; import { PART,copy,SERV } from './parts.js'; import { $,$$,clamp,lerp,damp } from './util.js';
export const NAMES=[...SERV,'ledger-db'],st={from:22,to:7,on:[0,0,1,0,0,0,0,1,1],depth:3,ask:false};
export const uHr={value:new THREE.Vector4(22,7,1,0)},uTg={value:new Float32Array(9)}; const RING=[-138,133,70],X0=-12,X1=142; let P,tog=[],a={from:22,to:7,depth:3,key:0,tag:0,tv:0,t:new Float32Array(9)},live=true;
const ang=h=>h*Math.PI/12,fmt=h=>String(Math.floor(h)%24).padStart(2,'0')+(h%1?':30':':00');
export function build(units,add){
  P=units.panel; const A=(o)=>add(o,P.z,P.z+270); PART.keytag.traverse(m=>{ if(m.isMesh&&/^tag/.test(m.material.name)){ const p=m.geometry.attributes.position; for(let i=0;i<p.count;i++)p.setY(i,p.getY(i)+.05); p.needsUpdate=true } }); for(const k of ['ringA','ringB','fcap','key','keytag'])A(PART[k]);
  for(let i=0;i<9;i++){ const t=i?copy('toggle'):PART.toggle; A(t); tog.push(t); t.position.copy(V(-20+i*27.6,-5,P.z+196)); a.t[i]=st.on[i]; uTg.value[i]=st.on[i] }
  wire(); say();
}
export function say(){ const on=NAMES.filter((n,i)=>st.on[i]),el=$('#pol'); const nb=on.map(n=>`<i>${n}</i>`),L=on.length===9?'any of the nine services':on.length>1?nb.slice(0,-1).join(', ')+' and '+nb.at(-1):nb[0]; const h=`<b>${fmt(st.from)}</b> and <b>${fmt(st.to)}</b>`, d=`<b>${st.depth} deploy${st.depth===1?'':'s'}</b>`; let s;
  if(!on.length||!st.depth)s='Sonde watches everything and touches nothing. <b>Every incident wakes a human.</b>'; else if(st.ask)s=`Between ${h} Sonde prepares a rollback of <b>${L}</b>, up to ${d} back, and <b>asks before it presses the button</b>.`; else s=`Between ${h} Sonde may roll back <b>${L}</b>, up to ${d}. Anything else wakes a human.`; if(el.innerHTML!==s)el.innerHTML=s;
  $('#hrs').innerHTML=`${fmt(st.from)}<br>${fmt(st.to)}` }
function wire(){ $('#tg').innerHTML=NAMES.map((n,i)=>`<button role="switch" aria-label="${n}"><span>${n}</span></button>`).join('');
  $$('#tg button').forEach((b,i)=>{ b.setAttribute('aria-checked',!!st.on[i]); b.onclick=()=>{ st.on[i]=+!st.on[i]; b.setAttribute('aria-checked',!!st.on[i]); live=true; say() } });
  const f=$('#dep'); f.oninput=()=>{ st.depth=+f.value; live=true; say() }; $('#key').onclick=()=>{ st.ask=!st.ask; a.tv+=st.ask?6:-6; $('#key').setAttribute('aria-checked',!st.ask); live=true; say() };
  const ring=$('#ring'); let which=null; const at=e=>{ const r=ring.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2; return [((Math.atan2(x,-y)*12/Math.PI)+24)%24,Math.hypot(x,y)/(r.width/2)] };
  const dist=(p,q)=>{ const d=Math.abs(p-q)%24; return Math.min(d,24-d) }; const set=h=>{ h=Math.round(h*2)/2%24; const o=which==='from'?'to':'from'; if(dist(h,st[o])<1)return; if(st[which]!==h){ st[which]=h; live=true; say(); lab() } };
  ring.onpointerdown=e=>{ const [h,r]=at(e); if(r<.62)return; which=dist(h,st.from)<dist(h,st.to)?'from':'to'; ring.setPointerCapture(e.pointerId); set(h); e.preventDefault() }; ring.onpointermove=e=>{ if(which)set(at(e)[0]); else ring.style.cursor=at(e)[1]>.62?'grab':'default' }; ring.onpointerup=ring.onpointercancel=()=>{which=null};
  const lab=()=>['from','to'].forEach(k=>{ const e=$('#h-'+k); e.setAttribute('aria-valuenow',st[k]); e.setAttribute('aria-valuetext',fmt(st[k])) }); ['from','to'].forEach(k=>$('#h-'+k).onkeydown=e=>{ const d={ArrowRight:.5,ArrowUp:.5,ArrowLeft:-.5,ArrowDown:-.5}[e.key]; if(!d)return; e.preventDefault(); which=k; set((st[k]+d+24)%24); which=null }); lab();
}
const near=(x,to)=>{ let d=(to-x)%24; if(d>12)d-=24; if(d<-12)d+=24; return x+d };
export function update(z,dt,h){
  if(P.z>z+h+60||P.z+270<z-h-60)return false; if(!live)return false; let mv=false; const go=(k,to,l)=>{ const n=damp(a[k],to,l,dt); if(Math.abs(n-to)>.002)mv=true; a[k]=Math.abs(n-to)>.002?n:to };
  go('from',near(a.from,st.from),16); go('to',near(a.to,st.to),16); go('depth',st.depth,16); go('key',st.ask?1:0,12); for(let i=0;i<9;i++){ const n=damp(a.t[i],st.on[i],26,dt); if(Math.abs(n-st.on[i])>.004)mv=true; a.t[i]=Math.abs(n-st.on[i])>.004?n:st.on[i]; tog[i].rotation.x=lerp(.32,-.32,a.t[i]); uTg.value[i]=a.t[i]>.5?1:0 }
  a.tv+=(-a.tag*120-a.tv*3.4)*dt; a.tag+=a.tv*dt; if(Math.abs(a.tv)>.02||Math.abs(a.tag)>.002)mv=true;
  for(const [k,o] of [['from',PART.ringA],['to',PART.ringB]]){ const t=ang(a[k]); o.position.copy(V(RING[0]+Math.sin(t)*RING[2],0,P.z+RING[1]+Math.cos(t)*RING[2])); o.rotation.z=-t } uHr.value.x=((a.from%24)+24)%24; uHr.value.y=((a.to%24)+24)%24;
  PART.fcap.position.copy(V(X0+(X1-X0)*a.depth/9,0,P.z+62)); PART.key.position.copy(V(196,-3,P.z+64)); PART.key.rotation.z=-a.key*Math.PI/2; const kr=-a.key*Math.PI/2; PART.keytag.position.copy(V(196+Math.sin(-kr)*0,-36,P.z+64)); PART.keytag.rotation.z=a.tag; live=mv; return true }
