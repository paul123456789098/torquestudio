import Lenis from 'lenis'; import * as THREE from 'three';
import { R,view,resize,draw,rest,post,pacing,rt,U } from './gl.js'; import { load,PART,uz,BEDZ } from './parts.js'; import { material } from './mats.js'; import { initShadow,G } from './hw.js'; import { surfaces,roomLight } from './tex.js'; import { print } from './leaflet.js'; import * as REPORT from './report.js';
import * as S1 from './s1.js'; import * as S2 from './s2.js'; import * as S3 from './s3.js'; import * as LAB from './labels.js'; import * as TICK from './ticker.js'; import * as MIR from './mirror.js'; import * as TOUCH from './touch.js'; import { $,$$,clamp,lerp,ss } from './util.js';
const root=document.documentElement; root.classList.add('js'); const Q=new URLSearchParams(location.search),TEST=Q.has('test'),CALM=matchMedia('(prefers-reduced-motion: reduce)').matches;
history.scrollRestoration='manual'; const lenis=new Lenis({lerp:CALM?1:.115,smoothWheel:!CALM,wheelMultiplier:1,anchors:false}); window.lenis=lenis;
let beat=1,END=S1.END,H1=0,pageH=1,dirty=2,last=performance.now(),py=-1,ly=0,lvl=0,lfp=0,shadowed=false,ready=false,on0=0,flat=false; const num={n:-1,pick:-1,y:0,b:$$('.nums button')};
function layout(){
  const y=window.scrollY,where=ready?mark(y):null; resize(); MIR.size(); flat=view.w<820; root.classList.toggle('flat',flat); root.style.setProperty('--vh',view.h+'px'); beat=Math.round(view.h*1.05); END=flat?6.1:S1.END; H1=Math.round(beat*END+(flat?view.h*.0:view.h)+(flat?view.h:0)); S1.st.flat=flat; $('#night').style.height=H1+'px'; S2.layout(); pageH=$('#page').offsetHeight; $('#end').style.height=Math.round(view.h*2.45)+'px'; $$('[data-beat]').forEach(e=>{e.style.top=Math.round(+e.dataset.beat*beat)+'px'}); lenis.resize(); if(where)lenis.scrollTo(unmark(where),{immediate:true,force:true}); dirty=3; py=-1 }
/** the same place of the story in another window size */
const mark=y=>{ const y2=beat*END,y3=y2+pageH; return y<y2?[0,y/beat]:y<y3?[1,(y-y2)/pageH]:[2,(y-y3)/view.h] },unmark=([k,v])=>k===0?v*beat:k===1?beat*END+v*pageH:beat*END+pageH+v*view.h;
function frame(t){
  const dt=Math.min(.05,(t-last)/1000),raw=(t-last)/1000; last=t; lenis.raf(t); const y=Math.round(window.scrollY*view.dpr)/view.dpr; if(y!==py){dirty=2;py=y}
  leaping(t); if(S1.st.on<1){ S1.st.on=CALM?1:Math.min(1,(t-on0)/1700); dirty=2 }
  if(TOUCH.update(clamp(y/beat,0,S1.END),dt,Math.abs(y-ly)))dirty=2; ly=y; step(y,dt); pacing(raw,dirty>0); render(dirty<=0); if(dirty>0)dirty--; requestAnimationFrame(frame);
}
function render(still){ if(still&&rest.done())return; if(!still||!shadowed){ S1.isDay()?S2.light(lvl):S1.light(); shadowed=true; const fl=!S1.isDay()&&S1.st.hall[0].visible&&view.k>.6; G.uMk.value=fl?1:0; if(fl)MIR.draw(S1.scene,S1.cam,[S1.st.hall[0],S1.st.hall[1],S1.st.hall[2],S1.st.hall[3],PART.duvetN,PART.sock]) } draw(S1.scene,S1.cam,still) }
function step(y,dt){
  const b=clamp(y/beat,0,END),y2=beat*END,y3=y2+pageH,day=flat?y>y2+pageH*.5:y>y2-2,q=(y-y3)/view.h,end=q>0; S1.place(b); if((!day||!S1.isDay())&&S1.update(b,dt))dirty=2; if(S1.mode(day)){dirty=2;TICK.reset();root.classList.toggle('day',day)} LAB.update(b,S1.cam); if(S3.show(b>5.2))dirty=2;
  if(day){ let z=BEDZ-(y-y2)/S2.S; if(end){ z=S3.place(S1.cam,q,BEDZ-pageH/S2.S,S2.S).lv; if(S3.lamps(clamp((q-.95)/.85),dt))dirty=2 } else { S1.cam.position.y=(z+S2.SHIFT)*U; S1.cam.updateMatrixWorld(); if(S3.lamps(0,dt))dirty=2 }
    S3.tone(Math.max(0,q)); lvl=z; if(!flat&&S2.update(z,dt))dirty=2; const pv=q<.86&&!flat,lf=S3.lift(q); if(S2.page.visible!==pv){S2.page.visible=S1.rack.visible=S2.flip.mesh.visible=pv;dirty=2} S2.page.position.y=lf*view.h/S2.S*U; G.uLift.value=lf*view.h/S2.S; if(lf!==lfp){lfp=lf;$('#page').style.transform=lf?`translateY(${-lf*view.h}px)`:''} }
  else if(!S1.rack.visible)S1.rack.visible=S2.flip.mesh.visible=true;
  post.nk.value=end?lerp(.8,.5,clamp(q)):lerp(.62,.8,clamp((b-4.6)/.6)); post.bl.value=end?lerp(.04,.09,clamp(q)):.04;
  if(!day)S2.flip.set(S1.clock(b),'c'); else { const p=(y-y2)/view.h; if(num.pick>=0&&Math.abs(y-num.y)>90)num.pick=-1; const n=num.pick>=0?num.pick:p<.40?0:p<.70?1:2; S2.flip.set(['44','212','0'][n],'c'); if(n!==num.n){num.n=n;num.b.forEach((e,i)=>e.classList.toggle('on',i===n))} } if(S2.flip.step(dt))dirty=2;
}
num.b.forEach((e,i)=>e.onclick=()=>{num.pick=i;num.y=window.scrollY;dirty=2});
/** links: a near one scrolls, a far one switches the light off, moves, and switches it on again */
let leap=null; function goTo(y){ y=clamp(y,0,root.scrollHeight-view.h); const d=Math.abs(y-window.scrollY); if(d<view.h*1.6&&!CALM){ lenis.scrollTo(y,{duration:.9+d/view.h*.3,easing:k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2}); return } if(leap)return; leap={y,t:performance.now(),down:true}; root.classList.add('leap') }
function leaping(t){ if(!leap)return; const k=(t-leap.t)/(leap.down?230:520); if(leap.down){ post.ex.value=Math.max(0,1-k)**2; if(k>=1){ leap.down=false; leap.t=t+30; lenis.scrollTo(leap.y,{immediate:true,force:true}); window.scrollTo(0,leap.y); for(let i=0;i<45;i++)step(leap.y,.033); root.classList.remove('leap') } } else { post.ex.value=ss(0,1,Math.max(0,k)); if(k>=1){ post.ex.value=1; leap=null } } dirty=2 }
document.addEventListener('click',e=>{ const a=e.target.closest('a[href^="#"]'); if(!a)return; const id=a.getAttribute('href').slice(1),t=id==='top'?0:document.getElementById(id); if(t===null)return; e.preventDefault(); goTo(t?t.getBoundingClientRect().top+window.scrollY-(t.dataset.u?view.h*.05:0):0); try{history.replaceState(null,'','#'+id)}catch(_){} });
/** draws every part of the page once behind the curtain, so nothing is compiled or uploaded while someone scrolls */
async function warm(){
  await R.compileAsync(S1.scene,S1.cam); const y2=beat*END,y3=y2+pageH; const list=[0,beat*2,beat*5.4]; for(let y=y2+4;y<y3;y+=view.h*.8)list.push(y); list.push(y3+view.h*.5,y3+view.h*2); for(const y of list){ for(let i=0;i<2;i++)step(y,.05); S1.isDay()?S2.light(lvl):S1.light(); S1.cam.setViewOffset(view.w,view.h,S1.cam.userData.ox||0,S1.cam.userData.oy||0,view.w,view.h); R.setRenderTarget(rt); rt.viewport.set(0,0,256,140); R.clear(); R.render(S1.scene,S1.cam); await new Promise(r=>setTimeout(r,0)) } rt.viewport.set(0,0,view.pw,view.ph); R.setRenderTarget(null);
}
let rz=0; addEventListener('resize',()=>{ cancelAnimationFrame(rz); rz=requestAnimationFrame(()=>{ if(Math.abs(innerWidth-view.w)<1&&Math.abs(innerHeight-view.h)<90&&matchMedia('(pointer:coarse)').matches)return; layout() }) });
R.domElement.addEventListener('webglcontextlost',e=>{ e.preventDefault() }); R.domElement.addEventListener('webglcontextrestored',()=>location.reload());
(async()=>{
  await surfaces(); await load(material); await roomLight(); initShadow(2048); S1.build(); LAB.build(); S2.build(S1.scene,material('flip')); S1.mode(false); S3.build(S1.scene,S2.units.bottom); root.classList.add('ok'); layout(); await Promise.all([print(),REPORT.print()]); if(!TEST)await warm(); window.__warm=Math.round(performance.now());
  TOUCH.bind(S1.cam,()=>{dirty=2},()=>clamp(window.scrollY/beat,0,S1.END)); ready=true; S1.st.on=TEST?1:0; on0=last=performance.now(); dirty=2; window.__ready=true; window.__beat=()=>beat; if(location.hash.length>1&&!TEST){ const t=document.getElementById(location.hash.slice(1)); if(t)lenis.scrollTo(t.getBoundingClientRect().top+window.scrollY,{immediate:true,force:true}) } if(!TEST)requestAnimationFrame(frame);
})();
if(TEST){ rest.N=+(Q.get('n')||1); window.__step=step; window.dbg=()=>({S3,G,post,view,rest,S1,S2,PART,R});
  /** test hook: jump to a scroll position, run the clock, settle */
  window.__go=(y,steps=30,dt=33)=>{ y=Math.min(y,root.scrollHeight-innerHeight); lenis.scrollTo(y,{immediate:true,force:true}); window.scrollTo(0,y); for(let i=0;i<steps;i++)step(y,dt/1000); if(window.__pre)window.__pre(); render(false); for(let i=0;i<rest.N;i++)render(true); return [y,(y/beat).toFixed(3)] } }
