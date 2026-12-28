import {THREE,R,V,rt,canvas,clamp,lerp,ss,inv,ease,resize,present,jitter,resetAcc,accN,exposure,setSamples} from './gl/core.js';
import Lenis from 'lenis';
import {MAC,TRU,SL,ROOT0,GAP} from './gl/layout.js';
import {H,RAD} from './gl/can.js';
import {World} from './gl/world.js';
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const Q=new URLSearchParams(location.search), TEST=Q.has('t'); 
const FOV=20, TF=Math.tan(FOV*Math.PI/360);
const cam=new THREE.PerspectiveCamera(FOV,1,5,4000);
const L={}; let world, S=0, vel=0, lenis;
export const mouse={x:0,y:0,nx:0,ny:0,down:false,over:false};

function measure(){
  const w=document.documentElement.clientWidth,h=innerHeight; const top=e=>e.getBoundingClientRect().top+scrollY;
  L.w=w;L.h=h;L.k=w/58.3; for(const id of['open','plants','fibre','water','days','close','five','case']) L[id]=top($('#'+id));
  L.lock=L.plants-h;                                   /* the zoom has landed: from here one scrolled pixel is one pixel of the can */
  L.free=L.plants+(MAC.end-MAC.top)*L.k-h;             /* the can's bottom stands on the lower edge of the window */
  L.shut=L.five-h*.98;
  L.kh=Math.min(h*.882/235, w/440);                      /* pixels per millimetre on the paper sets */
}
const dist=k=>L.h/(2*k*TF);                            /* camera distance that gives k pixels per millimetre at z=0 */
const E0=.192, heroAim=()=>L.h*.462/L.kh/.98-6;         /* the paper sets are seen from 11 degrees above */
/* the camera: x,y in mm (y = depth from the top of the can at the middle of the window), k = scale */
function shot(s){
  const o={open:0,macro:1,phase:'in'}; const mid=L.h/2/L.k;
  const dMac=(MAC.top+(s-L.plants)/L.k)+mid;           /* depth at the middle of the window in the long layout */
  const heroD=H-heroAim(), heroK=L.kh;
  if(s<=L.lock){ const p=clamp(s/L.lock); o.p=p; o.phase='open'; o.open=ss(0,.5,p); const z=ss(.16,1,p), q=z*z*(3-2*z)*.35+z*.65; const lk=Math.log(heroK),l1=Math.log(L.k); o.k=Math.exp(lerp(lk,l1,q));
    /* move the aim so that the landing point travels in a straight line on the screen */
    const f=(1/heroK-1/o.k)/(1/heroK-1/L.k); const dl=(MAC.top+(L.lock-L.plants)/L.k)+mid; o.d=lerp(heroD,dl,f); o.e=E0*(1-ss(.04,.62,p)); o.macro=p>.72?1:0; }
  else if(s<=L.free){ o.open=1; o.k=L.k; o.d=dMac; o.p=(s-L.lock)/(L.free-L.lock); }
  else if(s<=L.shut){ const p=inv(L.free,L.shut,s); o.phase='close'; o.p=p; o.macro=0; const z=ss(0,.86,p), q=z*.7+.3*z*z*(3-2*z); const k1=L.kh*.94; o.k=Math.exp(lerp(Math.log(L.k),Math.log(k1),q)); const f=(1/L.k-1/o.k)/(1/L.k-1/k1); const d0=(MAC.top+(L.free-L.plants)/L.k)+mid-(MAC.bottom-H); o.d=lerp(d0,H/2-10,f); o.open=1-ss(.38,.95,p); }
  else { o.phase='five'; o.p=(s-L.shut)/(L.five+.7*L.h-L.shut); o.macro=0; o.k=L.kh*.94; o.d=H/2-10; o.open=0; const st=L.five+.7*L.h; if(s>st) o.d+=(s-st)/o.k; }
  return o;
}
let last=performance.now(), still=0, heroEl=$('#heroText'), nav=$('#nav'), prevKey='';
function applyCam(o){ const D=dist(o.k); cam.aspect=L.w/L.h; const e=o.e||0; cam.position.set(o.x||0,H-o.d+D*Math.sin(e),D*Math.cos(e)); cam.rotation.set(-e,0,0); cam.near=Math.max(4,D-200); cam.far=D+900; cam.updateMatrixWorld(); return D; }
function dom(o,D){
  if(S<L.lock){ /* the headline is printed on the wall 230 mm behind the can: follow that point through the lens */
    const W=230, D0=dist(L.kh), y0=heroAim()+D0*Math.sin(E0), z0=D0*Math.cos(E0), t0=(z0+W)/Math.cos(E0), yw=y0-t0*Math.sin(E0); const e=o.e||0, dy=yw-cam.position.y, dz=-W-cam.position.z; const dep=-dz*Math.cos(e)-dy*Math.sin(e), up=dy*Math.cos(e)-dz*Math.sin(e); const sc=t0/dep, sy=-(up/dep)*L.h/(2*TF);
    heroEl.style.visibility='visible'; heroEl.style.transform=`translate3d(0,${sy.toFixed(2)}px,0) scale(${sc.toFixed(5)})`; heroEl.style.transformOrigin='50% 50%'; heroEl.style.pointerEvents=S<40?'':'none'; }
  else heroEl.style.visibility='hidden';
  const lt=(S>L.lock+.35*L.h&&S<L.free+.38*(L.shut-L.free))||S>L.case+$('#case').offsetHeight-60; nav.classList.toggle('lt',lt);
  /* the 21 days */
  const p=clamp((S-L.days+L.h*.1)/(MAC.days*L.k-L.h*1.25)), d=Math.min(21,1+Math.floor(p*20.999)); world.day=p;
  if(d!==dom.d){ dom.d=d; $('#dN').textContent=d; const t=(d-1)/20, q=1-Math.exp(-3.1*t), g=6-3*q/(1-Math.exp(-3.1)); $('#dS').textContent=g.toFixed(1)+' g'; $('#dP').textContent=(6.1-2.6*(1-Math.exp(-4*t))/(1-Math.exp(-4))).toFixed(1)+' pH'; $('#dA').textContent=(.27*(6-g)/3).toFixed(2)+' %'; }
}
function frame(now,force){
  const dt=Math.min(.05,(now-last)/1000); last=now;
  const s0=S; S=scrollY; vel=lerp(vel,(S-s0)/Math.max(dt,.001),.3); if(Math.abs(vel)<.5) vel=0;
  const o=shot(S), D=applyCam(o); dom(o,D);
  const live=world.update(o,{S,L,dt,now,mouse,cam,D,vel,TF});
  world.shadows(o,live); const moving=S!==s0||live||force||world.more; if(moving){ still=0; resetAcc(); } else still++;
  if(!moving&&accN()>=32) return false;
  const n=moving?0:accN(); jitter(cam,n,world.aperture(o,D),D); R.info.reset();
  world.render(cam,o,n); present(moving); return true;
}
async function boot(){
  measure(); const dpr=+(Q.get('dpr')||Math.min(2,devicePixelRatio||1)); resize(L.w,L.h,dpr); world=new World(L); await world.init();
  addEventListener('resize',()=>{ const w=document.documentElement.clientWidth; if(w===L.w&&innerHeight===L.h)return; measure(); resize(L.w,L.h,dpr); world.layout(L); slices(); resetAcc(); });
  addEventListener('pointerdown',e=>{ if(world.over&&e.button===0&&!e.target.closest('a,button,input')){ mouse.grab=true; mouse.lx=e.clientX; mouse.dx=0; document.body.classList.add('grab'); e.preventDefault(); } }); addEventListener('pointerup',()=>{ mouse.grab=false; document.body.classList.remove('grab'); }); document.documentElement.addEventListener('pointerleave',()=>{ mouse.in=false; mouse.grab=false; });
  addEventListener('pointermove',e=>{ const n=performance.now(), q=Math.max(8,n-(mouse.t||n)); mouse.vx=(e.clientX-mouse.x)/q*1000; mouse.t=n; mouse.in=true; if(mouse.grab){ mouse.dx=(mouse.dx||0)+e.clientX-mouse.lx; mouse.lx=e.clientX; } mouse.x=e.clientX; mouse.y=e.clientY; mouse.nx=e.clientX/L.w*2-1; mouse.ny=1-e.clientY/L.h*2; },{passive:true});
  slices();
  if(TEST){ window.__go=async(y,n=1)=>{ scrollTo(0,y); S=y; for(let i=0;i<n;i++){ last=performance.now()-16; frame(performance.now(),i===0); } return JSON.stringify({y,H:document.documentElement.scrollHeight,L,shot:shot(S),tris:R.info.render.triangles,calls:R.info.render.calls}); }; window.__L=L; window.__world=world; window.__ready=true; return; }
  lenis=new Lenis({autoRaf:false,lerp:.13,smoothWheel:true,anchors:true});
  const loop=t=>{ lenis.raf(t); frame(t); requestAnimationFrame(loop); }; requestAnimationFrame(loop);
}
function slices(){ /* the captions stand next to their slices */
  const li=$$('#slices li'); let y=ROOT0-MAC.plants-MAC.top; li.forEach((e,i)=>{ const s=SL[i]; const c=ROOT0+s.c+GAP*i; e.style.top=((c-MAC.plants-MAC.top)*L.k)+'px'; const right=i%2===0; e.style[right?'right':'left']='var(--m)'; e.style.textAlign=right?'right':'left'; e.style.transform='translateY(-50%)'; });
}
boot();
