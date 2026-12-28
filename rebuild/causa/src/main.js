import {M,X,measure} from './view.js';
import {S,initScroll,stepScroll,setMax} from './scroll.js';
import {A,sec,measureSections,track,pose,coin,moveCoin,placeCoin,stepBodies,body,WALL} from './story.js';
import {W,loadGeo,loadTex,initEngine,buildStage,sizeEngine,draw,plate,stats,warm,compileAll} from './engine.js';
import {buildWorld,placeWorld,weather,stepSpin,spin,stepWall} from './world.js';
import {clamp,$} from './lib.js';
import {initTouch,stepTouch,hero} from './touch.js';
import {initUi,updateUi} from './ui.js';
const cv=$('#gl'); let dpr=1,ready=false,raf=0,last=0,act=0,wt=0;
const TEX=['limeC','limeN','rockC','rockN','verm','woodC','woodN','giltC','giltN','azulC','azulN','sea','caus'];
// ring sources: whatever moves through the surface
const ring=Array.from({length:8},()=>({k:null,amp:0,ph:0,top:0,x:0,hw:1}));
function rings(dt){
  let busy=false; const src=[]; const add=(k,x,top,hw,hd,z=0)=>src.push([k,x,top,hw,hd,z]);
  A.pil.forEach((p,i)=>add('p'+i,p.x,p.top,1.05,.85)); add('plat',A.plat.x,A.plat.top,5.3,1.9); add('lift',A.lift.x,A.lift.top,1.05,.95,A.lift.z); add('cause',A.cause.x,A.cause.top,5,1.2,A.cause.z); add('arc',A.arc.x+20,A.arc.cy+380,4.2,.8); add('cols',756,A.col[11].top+200,6.4,.7); add('beam',756,A.beam.y+170,2.3,.9); add('lev',A.lev.x,A.lev.y+130,1.9,.5); add('wall',756,A.wall.top+WALL.h,6.4,.7); add('proof',A.proof.x,A.proof.top,4.8,1.5); add('mono',756,A.mono.top+120,5.4,.5); add('portal',756,A.portal.top+120,5.4,.9); A.ste.forEach((p,i)=>add('s'+i,p.x,p.top,1.5,.45)); A.fleet.forEach((p,i)=>add('f'+i,p.x,p.top,1.95,.5));
  for(const [k,x,top,hw,hd,z] of src){ let r=ring.find(r=>r.k===k); const wet=top<M.hz+330&&top>M.hz-560; const sp=r?Math.min(60,Math.hypot(top-r.top,(X(x)-r.x)*60))/Math.max(dt,.004):0;
    if(!r){ if(!wet||x<-300||x>1900)continue; r=ring.reduce((a,b)=>a.amp<=b.amp?a:b); if(r.amp>.05&&r.k)continue; Object.assign(r,{k,amp:0,ph:0,top}); }
    r.top=top; r.x=X(x); r.z=z; r.hw=hw; r.hd=hd; const tgt=wet?clamp(sp/900)*.42:0; if(tgt>r.amp){ if(r.amp<.01)r.ph=0; r.amp+=(tgt-r.amp)*(1-Math.exp(-dt*9)); } else r.amp*=Math.exp(-dt*1.35); if(r.amp>.004){r.ph+=dt*5.2;busy=true}else{r.amp=0;r.k=null} }
  for(const r of ring)if(r.k==='tap'){r.amp*=Math.exp(-dt*.95);r.ph+=dt*5.2;if(r.amp<.004){r.amp=0;r.k=null}else busy=true}
  ring.forEach((r,i)=>{W.rb.value[i].set(r.x,r.z||0,r.hw||1,r.hd||1);W.rw.value[i].set(r.amp,r.ph,6.4,.42)}); return busy;
}
// a touch on the open water
export function splash(x,sy){ const d=4800/Math.max(6,sy-M.hz); if(d>90)return; const r=ring.reduce((a,b)=>a.amp<=b.amp?a:b); Object.assign(r,{k:'tap',amp:.55,ph:0,top:0,x:(x-756)*.01*d/20,z:20-d,hw:.02,hd:.02}); wake() }
export function wake(){ if(!raf&&ready){last=performance.now();raf=requestAnimationFrame(tick)} }
export function frame(dt){
  let b=stepScroll(dt); track(S.s); b=moveCoin(S.s,dt)||b; b=stepBodies(dt)||b; pose(S.s,coin.c); b=stepTouch(dt)||b; placeCoin(); if(body.hop.hit){body.hop.hit=false;const l=spin.lift;if(l)l.dv+=.7} b=stepSpin(dt)||b; b=stepWall(dt)||b; b=rings(dt)||b; b=updateUi(S.s,dt)||b;
  const sv=Math.abs(S.v)>4; act=sv||b?Math.min(1,act+dt*3):act*Math.exp(-dt*1.1); if(act>.012)b=true; else act=0; wt+=dt*act; W.wav.value.x=.1+wt*.0062; W.wav.value.y=.2+wt*.0041;
  weather(S.s); placeWorld(); return b;
}
// on a slow card motion is drawn a little coarser, stillness always in full
let ema=0,hz=0,cnt=0,good=0,cap=.95,rose=false; stats.rs=cap;
function gauge(){ let a=0,m=1e9,c=0; const f=t=>{ if(a&&t-a>3.5)m=Math.min(m,t-a); a=t; if(++c<40)requestAnimationFrame(f); else if(m<40)hz=m }; requestAnimationFrame(f) }
function pace(ms){ if(ms>70)return; ema=ema?ema*.9+ms*.1:ms; if(++cnt<18||!hz)return;
  if(ema>hz*1.22+.4&&stats.rs>.55){ if(rose){cap=Math.max(.55,stats.rs-.05);rose=false} stats.rs=Math.max(.55,stats.rs-(ema>hz*1.7?.15:.08)); cnt=0; good=0; ema=0 }
  else if(ema<hz*1.06&&stats.rs<cap){ if(++good>360){stats.rs=Math.min(cap,stats.rs+.05);rose=true;good=0;cnt=0} } else if(rose&&++good>240){rose=false;good=0} }
let moved=false;
function tick(now){ raf=0; const ms=now-last,dt=clamp(ms/1000,.001,.05); last=now; if(moved)pace(ms); const b=frame(dt),more=draw(b,28); moved=b; if(b||more)raf=requestAnimationFrame(tick) }
let wpx=0; function resize(){ if(wpx!==screen.width){wpx=screen.width;gauge()} dpr=Math.min(devicePixelRatio||1,2); sizeEngine(dpr); measureSections(); setMax(); S.s=S.y/M.k; wake() }
gauge(); if('scrollRestoration' in history)history.scrollRestoration='manual';
(async()=>{
  initEngine(cv); const flat={wrap:false},[,,,,,,,...ph]=await Promise.all([loadGeo(),document.fonts.load('500 40px Culture'),document.fonts.load('400 40px Culture'),document.fonts.load('600 40px Culture'),loadTex('cloudA','cloudA',{one:true}),loadTex('cloudL'),loadTex('logos','logos',flat),...['poster','maex','henrik','philip','shoreA','shoreB'].map(n=>loadTex(n,n,flat)),...TEX.map(n=>loadTex(n))]);
  buildStage(); measure(); plate(ph[4],{w:2000,up:210,down:150,line:[60,-.0168]}); plate(ph[5],{w:2000,up:210,down:150,line:[58,.018]}); buildWorld({poster:ph[0],maex:ph[1],henrik:ph[2],philip:ph[3]}); initUi(wake); await document.fonts.ready; resize(); initScroll(wake); initTouch(cv,wake,splash); addEventListener('resize',resize);
  S.y=S.t=scrollY; S.s=S.y/M.k; coin.c=S.s; frame(.016); await Promise.race([compileAll().catch(()=>{}),new Promise(r=>setTimeout(r,1600))]); S.s=S.y/M.k; coin.c=S.s; frame(.016); draw(true); ready=true; document.documentElement.classList.add('live'); if(!window.__hold)wake(); window.__ready=1;
  const w=warm(); const idle=window.requestIdleCallback||(f=>setTimeout(()=>f({timeRemaining:()=>6}),30)); const go=d=>{let t=performance.now();while(performance.now()-t<5){if(w.next().done){window.__warm=1;if(S.s<4&&!hero.drag&&!hero.x&&!hero.v)hero.v=105;wake();return}} idle(go,{timeout:400})}; if(!window.__hold)setTimeout(()=>idle(go,{timeout:600}),250);
})().catch(e=>console.error(e.stack||e));
if(process.env.DEV)window.__settle=(y,n=1)=>{window.__hold=1;cancelAnimationFrame(raf);raf=0;ready=false;scrollTo({top:y*M.k,behavior:'instant'});S.y=S.t=scrollY;S.s=S.y/M.k;S.v=0;coin.c=S.s;for(let i=0;i<150;i++)frame(.016);S.v=0;if(window.__freeze){body.arc.ph=1.12;body.lev.x=60;coin.c=S.s;pose(S.s,coin.c);placeCoin();placeWorld()}ring.forEach(r=>r.amp=0);act=0;if(window.__tap){W.rb.value[0].set(4.4,1.0,.02,.02);W.rw.value[0].set(.5,window.__tap,6.4,.42)}for(let i=0;i<n;i++)draw(i===0,n+1);return[M.Hd,document.documentElement.scrollHeight/M.k]};
if(process.env.DEV)window.__probe=(step=3)=>{const out=[];let p=null;const max=document.documentElement.scrollHeight/M.k-M.Hd;for(let s=0;s<max;s+=step){S.s=s;track(s);coin.c=s;pose(s,s);body.arc.ph=0;body.lev.x=0;body.fin.x=0;placeCoin();const q=[s,coin.x,coin.y,coin.z,coin.seg,coin.rot];if(p){const d=Math.hypot(q[1]-p[1],q[2]-p[2]);if(d>step*2.6+26||!isFinite(d)||Math.abs(q[5]-p[5])>.6)out.push([s,+d.toFixed(0),p[4],q[4],+p[1].toFixed(0),+p[2].toFixed(0),+q[1].toFixed(0),+q[2].toFixed(0),+(q[5]-p[5]).toFixed(2)])}p=q}return out};
if(process.env.DEV)Object.assign(window,{__sec:sec,__M:M,__coin:coin,__A:A,__body:body});
