// the pricing section: one fader, three units; the one that fits the load comes forward
import { U,V,view } from './gl.js'; import { PART } from './parts.js'; import { $,$$,clamp,lerp,ss,damp } from './util.js'; import { hw } from './hw.js';
const A=-70,B=210; let un,cap,t=.52,x=.52,out=[0,0,0],ins=[1,1,1],lamp=[],live=true;
export const plan=()=>{ const n=spans(); return n<=5e6?0:n<=2.5e8?1:2 }; const spans=()=>10**(6+3*t);
const say=()=>{ let n=spans(); const p=n>=1e9?'1B+':n>=1e8?Math.round(n/1e7)*10+'M':n>=1e7?Math.round(n/1e6)+'M':(n/1e6).toFixed(1).replace('.0','')+'M'; $('#sp').textContent=p; $$('.plan').forEach((e,i)=>e.classList.toggle('on',i===plan())) };
let cover; export function build(units,add,cv){ un=units; cover=cv; cap=PART.fcap.clone(true); add(cap,units.spans.z,units.spans.z+89);
  ['p0','p1','p2'].forEach((id,i)=>{ const u={value:0}; lamp.push(u); const m=hw({name:'lampp',col:[.5,.5,.48],rou:.3,un:{uOnP:u},extra:'uniform float uOnP;',surf:'col=mix(vec3(.10,.10,.10),vec3(.9,.5,.3),uOnP);em+=vec3(1.,.80,.52)*uOnP*3.2;'}); units[id].o.traverse(o=>{if(o.isMesh&&o.material.name==='led')o.material=m}) });
  const f=$('#spr'); f.oninput=()=>{ t=f.value/1000; live=true; say() }; $$('.plan').forEach((e,i)=>e.addEventListener('click',ev=>{ if(ev.target.closest('a'))return; t=[.12,.52,.93][i]; f.value=t*1000; live=true; say() })); say() }
export function update(z,dt,h){
  const top=un.spans.z+89,bot=un.p2.z; if(bot>z+h+60||top<z-h-460)return false; let mv=false; const S=(view.w-40)/568,D=view.h/2/S/Math.tan(7*Math.PI/180),Yc=z+390;
  x=damp(x,t,18,dt); if(Math.abs(x-t)>.0004)mv=true; else x=t; cap.position.copy(V(A+(B-A)*x,0,un.spans.z+34)); const p=plan();
  ['p0','p1','p2'].forEach((id,i)=>{ const u=un[id],zm=u.z+u.n*22.225; const want=1-ss(zm+h*.98,zm+h*.30,z); const w=want*430; ins[i]=damp(ins[i],w,11,dt); if(Math.abs(ins[i]-w)>.08)mv=true; else ins[i]=w; const o=i===p&&w<2?34:0; const n=damp(out[i],o,10,dt); if(Math.abs(n-o)>.05)mv=true; out[i]=Math.abs(n-o)>.05?n:o; lamp[i].value=damp(lamp[i].value,i===p&&w<2?1:0,14,dt); if(lamp[i].value<.003)lamp[i].value=0;
    const f=ins[i]+out[i]; u.o.position.z=f*U; const k=D/(D-f),el=$(`[data-u=${id}]`); f>7?cover(id,Yc+(u.z-Yc)*k-3,Yc+(u.z+u.n*44.45-Yc)*k+3):cover(id); el.style.transform=f>.02?`translateY(${(-(zm-Yc)*(k-1)*S).toFixed(2)}px) scale(${k.toFixed(5)})`:'none' });
  return mv }
