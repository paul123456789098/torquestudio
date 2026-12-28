import {ORDER} from './gl/row.js';
const $=(s,c=document)=>c.querySelector(s);
export const FL=[
 {n:['Sarsaparilla','and Birch'],t:'Root beer, grown up.',s:3,f:9,c:'#1F6B4C'},
 {n:['Elderflower','and Sorrel'],t:'Hedgerow, cut grass, lemon.',s:2,f:9,c:'#7FA83C'},
 {n:['Hibiscus','and Ginger'],t:'Sharp, red, faintly hot.',s:4,f:9,c:'#B3203F'},
 {n:['Chicory','and Cocoa Husk'],t:'Dark, dry, almost coffee.',s:2,f:10,c:'#4A2A1B'},
 {n:['Juniper','and Meadowsweet'],t:'Pine needles over cold stone.',s:3,f:9,c:'#3F5FC4'}];
const SHOPS=[[/^08/,'Colmado Verd','Barcelona'],[/^43/,'Botiga del Riu','Tortosa'],[/^25/,'La Despensa Nova','Lleida'],[/^50/,'Mercat del Ebro','Zaragoza'],[/^17/,'Forn Pla','Girona']];
export function ui(world,lenis,L,aim){
  const five=$('#fiveList'), mix=$('#mix'), sum=$('#sum');
  five.innerHTML=ORDER.map(f=>{ const q=FL[f]; return `<li data-f="${f}"><h3>${q.n[0]}<br>${q.n[1]}</h3><p>${q.t}</p><p class="n">${q.f} g fibre, ${q.s} g sugar</p><a href="#case" data-f="${f}">Fill a case</a></li>`; }).join('');
  mix.innerHTML=FL.map((q,f)=>`<li data-f="${f}"><span>${q.n.join(' ')}</span><div class="lids" aria-hidden="true">${`<i style="background:${q.c}"></i>`.repeat(12)}</div><button type="button" data-d="-1" aria-label="One ${q.n.join(' ')} less">&minus;</button><b>0</b><button type="button" data-d="1" aria-label="One more ${q.n.join(' ')}">+</button></li>`).join('');
  const show=()=>{ const n=world.crate.counts(); [...mix.children].forEach((e,f)=>{ $('b',e).textContent=n[f]; e.querySelectorAll('i').forEach((q,k)=>q.classList.toggle('on',k<n[f])); e.classList.toggle('no',!n[f]); }); const F=n.reduce((a,v,i)=>a+v*FL[i].f,0), S=n.reduce((a,v,i)=>a+v*FL[i].s,0); sum.textContent=`Twelve cans, ${F} grams of fibre, ${S} grams of sugar between them.`; };
  show();
  mix.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; world.crate.step(+b.closest('li').dataset.f,+b.dataset.d); show(); });
  five.addEventListener('click',e=>{ const a=e.target.closest('a'); if(a) world.crate.fill(+a.dataset.f); });
  addEventListener('click',e=>{ if(e.target.closest('a,button,input,label')) return; aim(e); const c=world.crate, r=world.row; if(c.hot>=0) c.set(c.hot,(c.mix[c.hot]+1)%5); else if(r.hot>=0&&scrollY>L.shut&&scrollY<L.unpin+40){ c.fill(ORDER[r.hot]); const l=lenis(); l?l.scrollTo(L.case,{duration:1.9,easing:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}):scrollTo(0,L.case); } });
  /* asked by the button and by Enter, not by the form's own submit: a preview pane may forbid that one */
  const out=$('#shopOut'), pc=$('#pc'); $('#shop').addEventListener('submit',e=>e.preventDefault()); const find=()=>{ const v=pc.value.trim(); if(!/^\d{5}$/.test(v)){ out.textContent='Five digits, the way it is written on an envelope.'; pc.focus(); return; } const s=SHOPS.find(q=>q[0].test(v)); out.textContent=s?`${s[1]}, ${s[2]}. They pack mixed cases, so show them this one.`:'No shelf near you yet. Colmado Verd posts cases from Barcelona.'; }; $('#shop button').addEventListener('click',find); pc.addEventListener('keydown',e=>{ if(e.key==='Enter'){ e.preventDefault(); find(); } });
  return { ready(){ world.crate.onchange=show; show(); } };
}
