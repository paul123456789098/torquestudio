import Lenis from 'lenis';
import { R,view,resize,draw,rest,post,U } from './gl.js'; import { load,PART,uz,BEDZ } from './parts.js'; import { material } from './mats.js'; import { initShadow,G } from './hw.js'; import { surfaces,roomLight } from './tex.js'; import * as REPORT from './report.js'; import { print } from './leaflet.js'; import * as S1 from './s1.js'; import * as S2 from './s2.js'; import * as S3 from './s3.js'; import { $,$$,clamp,lerp } from './util.js';
const root=document.documentElement; root.classList.add('js');
const Q=new URLSearchParams(location.search), lenis=new Lenis({lerp:.12,wheelMultiplier:1,smoothWheel:true}); window.lenis=lenis;
let beat=1,H1=0,pageH=1;
function layout(){ resize(); root.style.setProperty('--vh',view.h+'px'); beat=Math.round(view.h*1.05); H1=Math.round(beat*S1.END+view.h); $('#night').style.height=H1+'px'; S2.layout(); pageH=$('#page').offsetHeight; $('#end').style.height=Math.round(view.h*2.45)+'px'; $$('[data-beat]').forEach(e=>{e.style.top=Math.round(+e.dataset.beat*beat)+'px'}); lenis.resize(); dirty=2 }
let dirty=2,last=performance.now(),py=-1;
function frame(t){
  const dt=Math.min(.05,(t-last)/1000); last=t; lenis.raf(t); const y=Math.round(window.scrollY*view.dpr)/view.dpr;
  if(y!==py){dirty=2;py=y}
  step(y,dt); render(dirty<=0); if(dirty>0)dirty--; if(!TEST)requestAnimationFrame(frame);
}
let shadowed=false,lvl=0,lfp=0;
function render(still){ if(still&&rest.done())return; if(!still||!shadowed){ S1.isDay()?S2.light(lvl):S1.light(); shadowed=true } draw(S1.scene,S1.cam,still) }
const TEST=Q.has('test'); if(TEST)rest.N=+(Q.get('n')||1);
/** test hook: jump to a scroll position, run the clock, settle */
window.dbg=()=>({S3,G,post,view,rest,S1,S2,PART});
window.__go=(y,steps=30,dt=33)=>{y=Math.min(y,document.documentElement.scrollHeight-innerHeight);lenis.scrollTo(y,{immediate:true,force:true});window.scrollTo(0,y);for(let i=0;i<steps;i++)step(y,dt/1000);render(false);for(let i=0;i<rest.N;i++)render(true);return [y,(y/beat).toFixed(3)]};
function step(y,dt){
  const b=clamp(y/beat,0,S1.END), y2=beat*S1.END, y3=y2+pageH, day=y>y2-2, q=(y-y3)/view.h, end=q>0; S1.place(b); if((!day||!S1.isDay())&&S1.update(b,dt))dirty=2; if(S1.mode(day))dirty=2;
  if(day){ let z=BEDZ-(y-y2)/S2.S; if(end){ const r=S3.place(S1.cam,q,BEDZ-pageH/S2.S,S2.S); z=r.lv; if(S3.lamps(clamp((q-1.15)/1.05),dt))dirty=2 } else { S1.cam.position.y=(z+S2.SHIFT)*U; S1.cam.updateMatrixWorld(); if(S3.lamps(0,dt))dirty=2 } S3.tone(Math.max(0,q)); lvl=z; if(S2.update(z,dt))dirty=2; const pv=q<.86,lf=S3.lift(q); if(S2.page.visible!==pv){S2.page.visible=S1.rack.visible=S2.flip.mesh.visible=pv;dirty=2} S2.page.position.y=lf*view.h/S2.S*U; if(lf!==lfp){lfp=lf;$('#page').style.transform=lf?`translateY(${-lf*view.h}px)`:''} }
  else if(!S1.rack.visible)S1.rack.visible=S2.flip.mesh.visible=true;
  post.nk.value=end?lerp(.8,.45,clamp(q)):lerp(.35,.8,clamp((b-4.6)/.6)); post.bl.value=end?lerp(.04,.09,clamp(q)):.04;
  if(!day)S2.flip.set(S1.clock(b),'c'); else {const p=(y-y2)/view.h; S2.flip.set(p<.42?'44s':p<.72?'212':'0','c')} if(S2.flip.step(dt))dirty=2 }
addEventListener('resize',layout);
surfaces().then(()=>load(material)).then(roomLight).then(()=>{ initShadow(2048); S1.build(); S2.build(S1.scene,material('flip')); S1.mode(false); S3.build(S1.scene,S2.units.bottom); layout(); print(); REPORT.print().then(()=>{dirty=2}); post.bl.value=.04; window.__ready=true;window.__beat=()=>beat; window.S1=S1;window.S2=S2; requestAnimationFrame(frame) });
