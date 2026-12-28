import {THREE,R,V,rt,canvas,clamp,lerp,ss,inv,ease,resize,present,jitter,resetAcc,accN,exposure,setSamples} from './gl/core.js';
import Lenis from 'lenis';
import {MAC,TRU,SL,ROOT0,GAP} from './gl/layout.js';
import {H,RAD} from './gl/can.js';
import {World} from './gl/world.js'; import {ORDER} from './gl/row.js'; import {ZC,TX} from './gl/crate.js'; import {ui} from './ui.js'; import {GK} from './gl/ground.js';
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const Q=new URLSearchParams(location.search), TEST=Q.has('t'); 
const FOV=20, TF=Math.tan(FOV*Math.PI/360);
const cam=new THREE.PerspectiveCamera(FOV,1,5,4000);
const L={}; let world, S=0, vel=0, lenis;
export const mouse={x:0,y:0,nx:0,ny:0,down:false,over:false};

function measure(){
  const w=document.documentElement.clientWidth,h=innerHeight; const top=e=>e.getBoundingClientRect().top+scrollY;
  L.w=w;L.h=h;L.k=w/58.3; for(const id of['open','plants','fibre','water','days','close','five','case']) L[id]=top($('#'+id));
  L.foot=top($('.tq-end')); L.lock=L.plants-h;                                   /* the zoom has landed: from here one scrolled pixel is one pixel of the can */
  L.free=L.plants+(MAC.end-MAC.top)*L.k-h;             /* the can's bottom stands on the lower edge of the window */
  L.k5=Math.min(h*.49/H,w*.184/98); L.k6=Math.min(w*.50/250,h*.80/238); L.y5=h*.285/L.k5; L.unpin=L.five+.75*h; L.craneX=TX-w*.215/L.k6;
  L.shut=L.five-h*.62;
  L.kh=Math.min(h*.882/235, w/440);                      /* pixels per millimetre on the paper sets */
}
const dist=k=>L.h/(2*k*TF);                            /* camera distance that gives k pixels per millimetre at z=0 */
const E0=.192, E5=.150, E6=1.06, heroAim=()=>L.h*.462/L.kh/.98-6;         /* the paper sets are seen from 11 degrees above */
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
    o.phase='five'; o.macro=0; o.p=1; o.wave=inv(L.five-.42*L.h,L.five+.62*L.h,s); const run=Math.max(0,s-L.unpin), t=o.t=clamp(run/(L.case-L.unpin)), q=t*t*(3-2*t); o.k=Math.exp(lerp(Math.log(L.k5),Math.log(L.k6),q)); o.e=lerp(E5,E6,q); o.x=lerp(0,L.craneX,ss(.16,1,t)); o.z=lerp(0,ZC-22,q); o.gy=L.foot-s; let y=lerp(L.y5-run/L.k5,62,q); o.open=0; const over=Math.max(0,s-L.case)/L.k6; if(over){ y-=over*Math.cos(o.e); o.z+=over*Math.sin(o.e); } o.d=H-y; }
  return o;
}
let last=performance.now(), still=0, heroEl=$('#heroText'), nav=$('#nav'), prevKey='';
function applyCam(o){ const D=dist(o.k); cam.aspect=L.w/L.h; const e=o.e||0; cam.position.set(o.x||0,H-o.d+D*Math.sin(e),(o.z||0)+D*Math.cos(e)); cam.rotation.set(-e,0,0); cam.near=Math.max(4,D-(o.phase==='five'?420:200)); cam.far=D+1500; cam.updateMatrixWorld(); return D; }
function dom(o,D){
  if(S<L.lock){ /* the headline is printed on the wall 230 mm behind the can: follow that point through the lens */
    const W=230, D0=dist(L.kh), y0=heroAim()+D0*Math.sin(E0), z0=D0*Math.cos(E0), t0=(z0+W)/Math.cos(E0), yw=y0-t0*Math.sin(E0); const e=o.e||0, dy=yw-cam.position.y, dz=-W-cam.position.z; const dep=-dz*Math.cos(e)-dy*Math.sin(e), up=dy*Math.cos(e)-dz*Math.sin(e); const sc=t0/dep, sy=-(up/dep)*L.h/(2*TF);
    heroEl.style.visibility='visible'; heroEl.style.transform=`translate3d(0,${sy.toFixed(2)}px,0) scale(${sc.toFixed(5)})`; heroEl.style.transformOrigin='50% 50%'; heroEl.style.pointerEvents=S<40?'':'none'; }
  else heroEl.style.visibility='hidden';
  const lt=(S>L.plants+8.5*L.k&&S<L.free+.16*(L.shut-L.free))||S>L.foot-60; nav.classList.toggle('lt',lt); if(S<60) nav.classList.remove('up'); else if(vel>90) nav.classList.add('up'); else if(vel<-90) nav.classList.remove('up');
  /* the 21 days */
  const S0=L.days-L.h*.1, S1=L.days+MAC.days*L.k-L.h*1.35; { const d0=MAC.top+(S0-L.plants+L.h/2)/L.k, d1=MAC.top+(S1-L.plants+L.h/2)/L.k; world.dayStep=(d1-d0)/21*5; world.dayTop=d0-MAC.level+(L.h*.135)/L.k/.8-8+1; }
  const p=clamp((S-S0)/(S1-S0)), d=Math.min(21,1+Math.floor(p*20.999)); world.day=p; world.days=S>L.days-L.h*.9?d:0;
  if(d!==dom.d){ dom.d=d; $('#dN').textContent=d; const t=(d-1)/20, q=1-Math.exp(-3.1*t), g=6-3*q/(1-Math.exp(-3.1)); $('#dS').textContent=g.toFixed(1)+' g'; $('#dP').textContent=(6.1-2.6*(1-Math.exp(-4*t))/(1-Math.exp(-4))).toFixed(1)+' pH'; $('#dA').textContent=(.27*(6-g)/3).toFixed(2)+' %'; }
}
function frame(now,force){
  const dt=Math.min(.05,(now-last)/1000); last=now;
  const s0=S; S=scrollY; vel=lerp(vel,(S-s0)/Math.max(dt,.001),.3); if(Math.abs(vel)<.5) vel=0;
  const o=shot(S), D=applyCam(o); dom(o,D);
  if(o.macro){ const hf=L.h/2/o.k; world.damps=boxes.filter(b=>b[3]>o.d-hf-6&&b[2]<o.d+hf+6).slice(0,4); }
  if(world.ground) world.ground.boxes=ends;
  const live=world.update(o,{S,L,dt,now,mouse,cam,D,vel,TF});
  world.shadows(o,live); const moving=S!==s0||live||force||world.more; if(moving){ still=0; resetAcc(); } else still++;
  if(!moving&&accN()>=32) return false;
  const n=moving?0:accN(); jitter(cam,n,world.aperture(o,D),D); R.info.reset();
  world.render(cam,o,n); present(moving); return true;
}
async function boot(){
  measure(); const dpr=+(Q.get('dpr')||Math.min(2,devicePixelRatio||1)); resize(L.w,L.h,dpr); world=new World(L); await world.init();
  addEventListener('resize',()=>{ const w=document.documentElement.clientWidth; if(w===L.w&&innerHeight===L.h)return; measure(); resize(L.w,L.h,dpr); world.layout(L); row(); slices(); resetAcc(); });
  addEventListener('pointerdown',e=>{ if(world.over&&e.button===0&&!e.target.closest('a,button,input')){ mouse.grab=true; mouse.lx=e.clientX; mouse.dx=0; document.body.classList.add('grab'); e.preventDefault(); } }); addEventListener('click',()=>{ mouse.tap=true; setTimeout(()=>mouse.tap=false,60); }); addEventListener('pointerup',()=>{ mouse.grab=false; document.body.classList.remove('grab'); }); document.documentElement.addEventListener('pointerleave',()=>{ mouse.in=false; mouse.grab=false; });
  addEventListener('pointermove',e=>{ const n=performance.now(), q=Math.max(8,n-(mouse.t||n)); mouse.vx=(e.clientX-mouse.x)/q*1000; mouse.t=n; mouse.in=true; if(mouse.grab){ mouse.dx=(mouse.dx||0)+e.clientX-mouse.lx; mouse.lx=e.clientX; } mouse.x=e.clientX; mouse.y=e.clientY; mouse.nx=e.clientX/L.w*2-1; mouse.ny=1-e.clientY/L.h*2; },{passive:true});
  slices(); row(); const later=world.rest().then(()=>{ UI.ready(); resetAcc(); }); const UI=ui(world,()=>lenis,L);
  if(TEST){ window.__go=async(y,n=1)=>{ scrollTo(0,y); S=y; for(let i=0;i<n;i++){ last=performance.now()-16; frame(performance.now(),i===0); } return JSON.stringify({y,H:document.documentElement.scrollHeight,L,shot:shot(S),tris:R.info.render.triangles,calls:R.info.render.calls}); }; window.__L=L; window.__world=world; await later; window.__ready=true; return; }
  lenis=new Lenis({autoRaf:false,lerp:.13,smoothWheel:true,anchors:true});
  const loop=t=>{ lenis.raf(t); frame(t); const h=world.over?'grab':(world.row.hot>=0&&world.can&&S>L.shut&&S<L.unpin)||world.crate.hot>=0?'pointer':''; if(h!==loop.h){ loop.h=h; document.body.style.cursor=h; } requestAnimationFrame(loop); }; requestAnimationFrame(loop);
}
let ends=[];
const row=()=>{ ends=$$('.tq-end h2,.tq-end p,.foot-a,.foot-ls').map(e=>{ const r=e.getBoundingClientRect(), y=r.top+scrollY-L.foot; return [(r.left-L.w/2)/GK-2,(r.right-L.w/2)/GK+2,10+y/GK-2,10+(y+r.height)/GK+2]; }); world.row.gap=.184*L.w/L.k5; world.row.dist=L.h/(2*L.k5*TF); };
let boxes=[];
function slices(){ /* the captions stand next to their slices */
  const li=$$('#slices li'); let y=ROOT0-MAC.plants-MAC.top; li.forEach((e,i)=>{ const s=SL[i]; const c=ROOT0+s.c+GAP*i; e.style.top=((c-MAC.plants-MAC.top)*L.k)+'px'; const right=i%2===1; e.style[right?'right':'left']='var(--m)'; e.classList.toggle('r',right); e.style.transform='translateY(-50%)'; });
  boxes=$$('.plants p,#slices p,.fibre h2,.plants h2').map(e=>{ const r=e.getBoundingClientRect(), y=r.top+scrollY; return [(r.left-L.w/2)/L.k-1,(r.right-L.w/2)/L.k+1,MAC.top+(y-L.plants)/L.k-1,MAC.top+(y+r.height-L.plants)/L.k+1]; });
}
boot();
