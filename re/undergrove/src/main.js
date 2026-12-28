import {THREE,R,V,rt,vp,S as Q0,canvas,clamp,lerp,ss,inv,ease,resize,present,jitter,resetAcc,accN,exposure,setSamples} from './gl/core.js';
import Lenis from 'lenis';
import {MAC,TRU,SL,ROOT0,GAP} from './gl/layout.js';
import {H,RAD} from './gl/can.js';
import {World} from './gl/world.js'; import {ORDER} from './gl/row.js'; import {ZC,TX} from './gl/crate.js'; import {ui} from './ui.js'; import {GK} from './gl/ground.js';
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const Q=new URLSearchParams(location.search), TEST=Q.has('t'), CALM=matchMedia('(prefers-reduced-motion:reduce)').matches; 
const FOV=20, TF=Math.tan(FOV*Math.PI/360);
const cam=new THREE.PerspectiveCamera(FOV,1,5,4000);
const L={}; let world, S=0, vel=0, lenis;
export const mouse={x:0,y:0,nx:0,ny:0,down:false,over:false};

function measure(){
  const w=document.documentElement.clientWidth,h=innerHeight; const top=e=>e.getBoundingClientRect().top+scrollY;
  L.w=w;L.h=h;L.k=w<820?Math.max(w/58.3,h/46):w/58.3; document.documentElement.style.setProperty('--k',L.k+'px'); for(const id of['open','plants','fibre','water','days','close','five','case']) L[id]=top($('#'+id));
  L.foot=top($('.tq-end')); L.lock=L.plants-h;                                   /* the zoom has landed: from here one scrolled pixel is one pixel of the can */
  L.free=L.plants+(MAC.end-MAC.top)*L.k-h;             /* the can's bottom stands on the lower edge of the window */
  L.k5=Math.min(h*.49/H,w*.184/98); L.k6=w<820?w*.86/250:Math.min(w*.50/250,h*.80/238); L.y5=h*.262/L.k5; L.unpin=L.five+.75*h; L.craneX=w<820?TX:TX-w*.201/L.k6; const tb=$('.case-t').offsetHeight+$('.case-t').offsetTop; document.documentElement.style.setProperty('--tb',tb+'px'); L.cy=w<820?62+(tb+285-h/2)/(L.k6*.489):62+Math.max(0,119-(h/2-110*L.k6))/(L.k6*.489);  /* the top lids stay clear of the menu */
  L.shut=L.five-h*.62; L.end=document.documentElement.scrollHeight-L.foot;   /* how much ground the page end needs */
  L.kh=w<820?h*.355/235:Math.min(h*.882/235, w/440);                      /* pixels per millimetre on the paper sets */
}
const dist=k=>L.h/(2*k*TF);                            /* camera distance that gives k pixels per millimetre at z=0 */
const E0=.192, E5=.150, E6=1.06, heroAim=()=>L.w<820?L.h*.262/L.kh:L.h*.462/L.kh/.98-6;         /* the paper sets are seen from 11 degrees above */
/* the camera: x,y in mm (y = depth from the top of the can at the middle of the window), k = scale */
function shot(s){
  const o={open:0,macro:1,phase:'in'}; const mid=L.h/2/L.k;
  const dMac=(MAC.top+(s-L.plants)/L.k)+mid;           /* depth at the middle of the window in the long layout */
  const heroD=H-heroAim(), heroK=L.kh;
  if(s<=L.lock){ const p=clamp(s/L.lock); o.p=p; o.phase='open'; o.open=ss(0,.5,p); const z=ss(.16,1,p), q=z*z*(3-2*z)*.35+z*.65; const lk=Math.log(heroK),l1=Math.log(L.k); o.k=Math.exp(lerp(lk,l1,q));
    /* move the aim so that the landing point travels in a straight line on the screen */
    const f=(1/heroK-1/o.k)/(1/heroK-1/L.k); const dl=(MAC.top+(L.lock-L.plants)/L.k)+mid; o.d=lerp(heroD,dl,f); o.e=E0*(1-ss(.04,.62,p)); o.macro=p>.72?1:0; o.spread=ss(.74,1,p); }
  else if(s<=L.free){ o.open=1; o.spread=1; o.k=L.k; o.d=dMac; o.p=(s-L.lock)/(L.free-L.lock); if(dMac-mid>TRU.level+MAC.bottom-H+.6){ o.macro=0; o.spread=0; o.d=dMac-(MAC.bottom-H); o.tail=1; } }
  else if(s<=L.shut){ const p=inv(L.free,L.shut,s); o.phase='close'; o.p=p; o.macro=0; const z=ss(0,.86,p), q=z*.7+.3*z*z*(3-2*z); const k1=L.k5; o.k=Math.exp(lerp(Math.log(L.k),Math.log(k1),q)); const f=(1/L.k-1/o.k)/(1/L.k-1/k1); const d0=(MAC.top+(L.free-L.plants)/L.k)+mid-(MAC.bottom-H); o.d=lerp(d0,H-L.y5,f); o.e=E5*ss(.25,1,p); o.open=1-ss(.38,.95,p); }
  else { /* the row stands still while it opens, then the camera climbs over it to the tray in front */
    o.phase='five'; o.macro=0; o.p=1; o.wave=inv(L.five-.42*L.h,L.five+.62*L.h,s); const run=Math.max(0,s-L.unpin), t=o.t=clamp(run/(L.case-L.unpin)), q=t*t*(3-2*t); o.k=Math.exp(lerp(Math.log(L.k5),Math.log(L.k6),q)); o.e=lerp(E5,E6,q); o.x=lerp(0,L.craneX,ss(.16,1,t)); o.z=lerp(0,ZC-22,q); o.gy=L.foot-s; let y=lerp(L.y5-run/L.k5,L.cy,q); o.open=0; const over=Math.max(0,s-L.case)/L.k6; if(over){ y-=over*Math.cos(o.e); o.z+=over*Math.sin(o.e); } o.d=H-y; }
  return o;
}
let last=performance.now(), still=0, awake=performance.now(), calm=1, slow=0, fast=0, heroEl=$('#heroText'), nav=$('#nav'), fiveEl=$('#fiveList'), feet=false;
/* where the foot of the middle can lands on the screen, from the centre of the window */
const foot=(px,py,pz,e)=>{ const dy=-py, dz=24.5-pz, dep=-dz*Math.cos(e)-dy*Math.sin(e), up=dy*Math.cos(e)-dz*Math.sin(e), f=L.h/(2*TF); return [-(px/dep)*f,-(up/dep)*f]; };
function applyCam(o){ const D=dist(o.k); cam.aspect=L.w/L.h; const e=o.e||0; cam.position.set(o.x||0,H-o.d+D*Math.sin(e),(o.z||0)+D*Math.cos(e)); cam.rotation.set(-e,0,0); cam.near=Math.max(4,D-(o.phase==='five'?420:200)); cam.far=D+1500; cam.updateMatrixWorld(); return D; }
function dom(o,D){
  if(S<L.lock){ /* the headline is printed on the wall 230 mm behind the can: follow that point through the lens */
    const W=230, D0=dist(L.kh), y0=heroAim()+D0*Math.sin(E0), z0=D0*Math.cos(E0), t0=(z0+W)/Math.cos(E0), yw=y0-t0*Math.sin(E0); const e=o.e||0, dy=yw-cam.position.y, dz=-W-cam.position.z; const dep=-dz*Math.cos(e)-dy*Math.sin(e), up=dy*Math.cos(e)-dz*Math.sin(e); const sc=t0/dep, sy=-(up/dep)*L.h/(2*TF);
    heroEl.style.visibility='visible'; heroEl.style.transform=`translate3d(0,${sy.toFixed(2)}px,0) scale(${sc.toFixed(5)})`; heroEl.style.transformOrigin='50% 50%'; heroEl.style.pointerEvents=S<40?'':'none'; }
  else heroEl.style.visibility='hidden';
  /* the captions of the five lie on the paper at the feet of the cans: they leave with them */
  if(o.phase==='five'){ const D5=dist(L.k5), run=Math.max(0,S-L.unpin), [,y0]=foot(0,L.y5+D5*Math.sin(E5),D5*Math.cos(E5),E5), [x,y]=foot(cam.position.x,cam.position.y,cam.position.z,o.e||0), ty=y-y0, top=.795*L.h+ty; feet=run>0&&ty<-.115*L.h&&top>-120; fiveEl.style.transform=run?`translate3d(${x.toFixed(1)}px,${(ty+run).toFixed(1)}px,0)`:''; fiveEl.style.visibility=top<-180||(L.w<820&&o.t>.84)?'hidden':''; } else feet=false;
  /* the menu gets a plain slab behind it whenever something other than bare paper passes under it: dark inside the can and in the ground, cream elsewhere */
  const lt=(S>L.plants+8.5*L.k&&S<L.free+.16*(L.shut-L.free))||S>L.foot-126; nav.classList.toggle('lt',lt); nav.classList.toggle('solid',S>60&&(feet||(S>L.lock*.42&&S<L.free+.69*(L.shut-L.free))||S>L.foot-126-.56*L.h||lines.some(q=>q[0]<S+118&&q[1]>S+44))); if(S<60) nav.classList.remove('up'); else if(vel>90) nav.classList.add('up'); else if(vel<-90) nav.classList.remove('up');
  /* the 21 days */
  const S0=L.days-L.h*.1, S1=L.days+MAC.days*L.k-L.h*1.35; { const d0=MAC.top+(S0-L.plants+L.h/2)/L.k, d1=MAC.top+(S1-L.plants+L.h/2)/L.k; world.dayStep=(d1-d0)/21*5; world.dayTop=d0-MAC.level+(L.h*.175)/L.k/.8-8+1; }
  const p=clamp((S-S0)/(S1-S0)), d=Math.min(21,1+Math.floor(p*20.999)); world.day=p; world.days=S>L.days-L.h*.9?d:0; world.leak=ss(L.days-1.15*L.h,L.days-.5*L.h,S);
  if(d!==dom.d){ dom.d=d; $('#dN').textContent=d; const t=(d-1)/20, q=1-Math.exp(-3.1*t), g=6-3*q/(1-Math.exp(-3.1)); $('#dS').textContent=g.toFixed(1)+' g'; $('#dP').textContent=(3.12+1.78*Math.exp(-1.15*(6-g))).toFixed(1)+' pH'; $('#dA').textContent=(.27*(6-g)/3).toFixed(2)+' %'; }
}
let soft=false;
function frame(now,force){
  if(soft&&!force&&!TEST&&now-last<12.5&&scrollY===S) return true;            /* quiet scenes draw sixty times a second, that is enough */
  const dt=Math.min(.05,(now-last)/1000); last=now;
  const s0=S; S=scrollY; vel=lerp(vel,(S-s0)/Math.max(dt,.001),.3); if(Math.abs(vel)<.5) vel=0;
  const o=shot(S), D=applyCam(o); dom(o,D);
  if(o.macro){ const hf=L.h/2/o.k; world.damps=boxes.filter(b=>b[3]>o.d-hf-6&&b[2]<o.d+hf+6).slice(0,4); }
  if(world.ground) world.ground.boxes=ends;
  if(S!==s0||mouse.t>now-120) awake=now; calm=TEST?1:CALM?0:clamp(1-(now-awake-7000)/2500); const live=world.update(o,{S,L,dt,now,mouse,cam,D,vel,TF,calm});
  world.shadows(o,live); const moving=S!==s0||(live&&world.hard)||force; soft=!moving&&(live||world.more); if(moving){ still=0; resetAcc(); } else still++;
  if(!moving&&!soft&&accN()>=32) return false;
  const n=moving?0:accN(); jitter(cam,moving?0:soft?1+n%16:n,soft?0:world.aperture(o,D),D); R.info.reset(); vp(moving);
  const over=world.render(cam,o,n,moving); present(moving,soft,dt,over); return moving||soft;
}
async function boot(){
  const mark=n=>{ if(typeof UG_DEBUG!=='undefined') (window.__marks=window.__marks||[]).push(n+' '+performance.now().toFixed(0)); }; mark('boot');
  measure(); const dpr=+(Q.get('dpr')||Math.min(2,devicePixelRatio||1)); resize(L.w,L.h,dpr); world=new World(L); await world.init(mark); mark('init');
  addEventListener('resize',()=>{ const w=document.documentElement.clientWidth; if(w===L.w&&innerHeight===L.h)return; measure(); resize(L.w,L.h,dpr); world.layout(L); row(); slices(); resetAcc(); });
  /* a press is judged by where it lands, not by the last drawn frame: on a busy machine that one can be old */
  const point=e=>{ mouse.x=e.clientX; mouse.y=e.clientY; mouse.nx=e.clientX/L.w*2-1; mouse.ny=1-e.clientY/L.h*2; mouse.in=true; return shot(S); };
  addEventListener('pointerdown',e=>{ const o=point(e); if(o.phase==='open'&&o.open<.02&&e.button===0&&!e.target.closest('a,button,input')&&world.hit({mouse,cam})){ mouse.grab=true; mouse.lx=e.clientX; mouse.dx=0; document.body.classList.add('grab'); e.preventDefault(); } }); addEventListener('click',()=>{ mouse.tap=true; setTimeout(()=>mouse.tap=false,300); }); addEventListener('pointerup',()=>{ mouse.grab=false; document.body.classList.remove('grab'); }); document.documentElement.addEventListener('pointerleave',()=>{ mouse.in=false; mouse.grab=false; });
  addEventListener('pointermove',e=>{ const n=performance.now(), q=Math.max(8,n-(mouse.t||n)); mouse.vx=(e.clientX-mouse.x)/q*1000; mouse.t=n; mouse.in=true; if(mouse.grab){ mouse.dx=(mouse.dx||0)+e.clientX-mouse.lx; mouse.lx=e.clientX; } mouse.x=e.clientX; mouse.y=e.clientY; mouse.nx=e.clientX/L.w*2-1; mouse.ny=1-e.clientY/L.h*2; },{passive:true});
  slices(); row(); const rest=()=>world.rest().then(async()=>{ UI.ready(); resetAcc(); if(!TEST) await warm(); }); const later=TEST?rest():0; const UI=ui(world,()=>lenis,L,e=>{ const o=point(e), c=world.crate, r=world.row; c.hot=c.reach&&c.g&&c.g.visible?c.seek(mouse,cam):-1; r.hot=o.phase==='five'&&world.ready?r.seek(mouse,o,L):-1; }); measure(); slices(); row();
  if(TEST){ $('#poster').remove(); window.__go=async(y,n=1)=>{ scrollTo(0,y); S=y; for(let i=0;i<n;i++){ last=performance.now()-16; frame(performance.now(),i===0); } return JSON.stringify({y,H:document.documentElement.scrollHeight,L,shot:shot(S),tris:R.info.render.triangles,calls:R.info.render.calls}); }; window.__L=L; window.__Q=Q0; window.__poster=async()=>{ scrollTo(0,0); S=0; for(let i=0;i<40;i++){ last=performance.now()-16; frame(performance.now(),i<3); } const k=L.kh*V.dpr, c=document.createElement('canvas'); c.width=Math.round(490*k); c.height=Math.round(266.6*k); c.getContext('2d').drawImage(canvas,-(V.W/2-150*k),-(V.H/2-133.3*k)); return c.toDataURL('image/webp',.9); }; window.__world=world; await later; window.__ready=true; return; }
  requestAnimationFrame(t=>{ frame(t,true); requestAnimationFrame(()=>{ $('#poster').remove(); if(location.hash) go(location.hash,true); setTimeout(rest,60); }); });
  lenis=new Lenis({autoRaf:false,lerp:.13,smoothWheel:!CALM,anchors:false});
  /* if frames come late while something moves, draw the moving ones smaller; stills are always full size */
  let tp=0, hot=0, hz=12, mid=0; const pace=(t,drew)=>{ const d=t-tp; tp=t; if(!drew||soft||d>200){ if(!drew&&d<40) hz+=(d-hz)*.08; hot=0; return; } if(++hot<6) return; if(d>19.5) slow++; else if(d<12.5) fast++; else if(hz<10) mid++;   /* a screen of 120 pictures a second should get them */
    const v=slow>12?Math.max(.6,Q0.v*.86):mid>36&&Q0.v>.74?Math.max(.74,Q0.v*.93):fast>420&&Q0.v<1?Math.min(1,Q0.v*1.06):0; if(v) Q0.v=v; if(v||slow+fast+mid>700) slow=fast=mid=0; };
  const loop=t=>{ lenis.raf(t); pace(t,frame(t)); const h=world.over?'grab':(world.row.hot>=0&&world.can&&S>L.shut&&S<L.unpin)||world.crate.hot>=0?'pointer':''; if(h!==loop.h){ loop.h=h; document.body.style.cursor=h; } requestAnimationFrame(loop); }; requestAnimationFrame(loop);
}
let ends=[];
const row=()=>{ ends=$$('.tq-end h2,.tq-end p,.foot-a,.foot-ls').map(e=>{ const r=e.getBoundingClientRect(), y=r.top+scrollY-L.foot; return [(r.left-L.w/2)/GK-2,(r.right-L.w/2)/GK+2,10+y/GK-2,10+(y+r.height)/GK+2]; }); world.row.gap=.184*L.w/L.k5; world.row.dist=L.h/(2*L.k5*TF); };
let boxes=[], lines=[];
/* after the first screen is up: compile everything off the main thread, then draw one stamp-sized picture of each part of the page to push its textures to the card */
async function warm(){
  await world.warm(null,cam); const w=V.W,h=V.H; for(const f of[.25,.6]) await stamp(L.lock*f); for(const s of[L.lock,L.plants,L.fibre+400,L.water,L.days+200,L.free-60,L.free+300,L.shut,L.five+.4*L.h,L.case-.4*L.h,L.case,L.foot]) await stamp(s);
}
const stamp=s=>new Promise(r=>setTimeout(()=>requestAnimationFrame(()=>{ if(scrollY>L.h*2){ r(); return; } const o=shot(s), D=applyCam(o); const day=world.day; world.day=.6; world.update(o,{S:s,L,dt:0,now:0,mouse:{nx:0,ny:0},cam,D,vel:0,TF,calm:0}); world.shadows(o); rt.viewport.set(0,0,48,27); rt.scissor.set(0,0,48,27); rt.scissorTest=true; world.render(cam,o,0); world.day=day; world.sig=''; resetAcc(); r(); }),30));
const spots=()=>({'#top':0,'#plants':L.plants-L.h*.02,'#fibre':L.fibre-Math.max(L.h*.36,5.6*L.k+150),'#water':L.water-L.h*.26,'#days':L.days+4,'#five':L.five+L.h*.58,'#case':L.case});
export function go(hash,quick){ const y=spots()[hash]; if(y===undefined) return false; const d=Math.abs(y-scrollY)/L.h; if(lenis&&!CALM&&!quick) lenis.scrollTo(y,{duration:clamp(.7+d*.22,.8,2.8),easing:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}); else if(lenis) lenis.scrollTo(y,{immediate:true}); else scrollTo(0,y); return true; }
addEventListener('click',e=>{ const a=e.target.closest('a[href^="#"]'); if(!a) return; if(go(a.getAttribute('href'))){ e.preventDefault(); try{ history.replaceState(null,'',a.getAttribute('href')==='#top'?location.pathname+location.search:a.getAttribute('href')); }catch(_){} } });
function slices(){ /* the captions stand next to their slices */
  const li=$$('#slices li'); let y=ROOT0-MAC.plants-MAC.top; li.forEach((e,i)=>{ const s=SL[i]; const c=ROOT0+s.c+GAP*i; e.style.top=((c-MAC.plants-MAC.top)*L.k)+'px'; const right=i%2===1; e.style[right?'right':'left']='var(--m)'; e.classList.toggle('r',right); e.style.transform='translateY(-50%)'; });
  /* every block of text the menu could land on */
  lines=$$('.plants h2,.plants p,.fibre h2,#slices li,.water h2,.water>p,.water dl,.case-t>*,.tq-end h2,.tq-end p,.tq-end a,.foot-a,.foot-ls,.foot-c').map(e=>{ const r=e.getBoundingClientRect(); return [r.top+scrollY-4,r.bottom+scrollY+4]; });
  boxes=$$('.plants p,#slices p,.fibre h2,.plants h2').map(e=>{ const r=e.getBoundingClientRect(), y=r.top+scrollY; return [(r.left-L.w/2)/L.k-1,(r.right-L.w/2)/L.k+1,MAC.top+(y-L.plants)/L.k-1,MAC.top+(y+r.height-L.plants)/L.k+1]; });
}
if(typeof UG_DEBUG!=='undefined') window.__ug={L,world:()=>world,Q:Q0,R,V,frame,lenis:()=>lenis,S:()=>S,acc:accN};
const fail=e=>{ console.warn(e); document.documentElement.classList.add('nogl'); };
requestAnimationFrame(()=>setTimeout(()=>{ try{ boot().catch(fail); }catch(e){ fail(e); } },0));
