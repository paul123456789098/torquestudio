import {gl,initGL,tex2D,up2D,V} from './gl.js'; import {Engine,proj,look,ID,keyVP} from './engine.js'; import {state,T,cl,mix,ss,gate,EV,u_at,at_u,walk} from './story.js'; import P from './paths.json'; import {dom} from './dom.js'; import {typed} from './type.js'; import * as W from './words.js';
(async()=>{ // starts at once and takes the parts of the file as they come
const Q=new URLSearchParams(location.search), $=s=>document.querySelector(s), cv=$('#film'), dev=Q.has('dev'); window.__keep=dev;
const src=window.__src?await window.__src():await (async()=>{ const b=await (await fetch('assets.bin')).arrayBuffer(),n=new DataView(b).getUint32(0,true),ix=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))); return {ix,get:k=>Promise.resolve(new Uint8Array(b,4+n+ix[k].o,ix[k].n))}; })();
if(!initGL(cv)){ document.documentElement.classList.add('nogl'); throw new Error('no webgl2'); }
const E=new Engine(src); E.live={}; window.E=E; const M={mx:0,my:0,sx:0,sy:0,time:0,shut:0,stir:0,turn:0,lamp:0,reel:0,cut:0,cutv:0,drop:2.5,uo:0,hx:0,hy:0,open:1,op:0}; window.M=M;
const rotz=(a,t,s=1)=>{ const c=Math.cos(a)*s,q=Math.sin(a)*s; return new Float32Array([c,q,0,0,-q,c,0,0,0,0,s,0,t[0],t[1],t[2],1]); };
// ---- loading, in the order of the page
const live=async(n,ind)=>{ const a=await E.getFrame(n+':a'); const e=E.ix[n+':a']; if(!a) return; const m=e.m, f=e.f||(n==='bay16a'?P.bay.f:P.hall.f); E.live[n]={a,i:ind,m:keyVP(m,f,e.w/e.h,e.s||0),e:[1/e.e,ind&&ind.e?ind.e:1/.8,0,1]}; const ms=n==='hall_a'?'hall':n==='hall_s'?'hallS':null; if(ms) E.live[n].k=E.plate(n==='hall_a'?0:1,ms,E.live[n].m); };
async function atlas(pre='hall_i'){ const EL=[20,32,46],AZ=[-10,14,38]; if(!src.ix[`${pre}_20_-10`]) return null; let t=null; const L=EL.flatMap((e,y)=>AZ.map((a,x)=>[`${pre}_${e}_${a}`,x,y])); for(const [k,x,y] of L) t=await E.getFrame(k,{nx:3,ny:3,x,y,t}); return t; }
// somebody walks towards the light: as far as the page has been wound, step by step, the feet do not slide. twenty-four frames to a double step
const STEP=.68; function stroll(dt,s=0){ const g=-13.2+Math.round((walk(s)+13.2)/STEP)*STEP,d=g-M.wy; M.wv+=(cl(d*4,-1.75,1.55)-M.wv)*(1-Math.exp(-dt*7)); if(Math.abs(d)<.012&&Math.abs(M.wv)<.06){ M.wy=g; M.wv=0; } else M.wy+=M.wv*dt; const on=M.wy!==g,p=(((M.wy+13.2)/STEP*12+8)%24+24)%24,i=Math.floor(p),h=i>11; M.man=on?'w'+(i%12):'ws'; const a=rotz(Math.PI,[M.wx,M.wy,0]); if(on&&h){ a[0]=-a[0]; a[1]=-a[1]; } M.manM=a; return on; }
let ready=false; const still=matchMedia('(prefers-reduced-motion: reduce)').matches; const L=[P.bay.c[16][0]+P.lan[0],P.lan[1],P.bay.c[16][1]+P.lan[2]];
async function boot(){
  await Promise.all([E.getField(),E.getMesh('hall'),E.getSdf('hall'),document.fonts.load('600 20px "Special Gothic"'),document.fonts.load('40px "Special Gothic Condensed One"')]); const [ind]=await Promise.all([atlas(),E.getPlant('hall1'),E.getPlant('hall2')]); E.ind=ind; await live('hall_a',ind); await Promise.all([...Array(12).keys(),'s'].map(k=>E.getMesh('w'+k))); M.wx=6.3; M.wy=walk(D.scr())-1.36; M.wv=0; M.man='ws'; stroll(0);
  D.paint(); ready=true; E.on=1; document.documentElement.classList.add('live'); D.wake(); if(dev) document.title='ready';
  const masks=E.masks(); for(const m of ['slit','well','court','lantern','hallS']) await E.getMesh(m); const grow=(async()=>{ for(const k of ['slit_b','slit_g','slit_t','well_g','court_t']) await E.getPlant(k).catch(e=>console.error('plant',k,e.message)); })(); await E.getSdf('lantern'); await E.getGlass(); await E.job(()=>E.skyline(W.SKYLINE)); await D.more(f=>E.job(f)); await masks; E.want(want||[]);
  // the small frames: those of the place where the visitor is now come first, the lamp and the last dawn beside them
  const small=Object.values(E.keys),next=()=>small.splice(Math.max(0,small.findIndex(k=>(want||[]).includes(k.nm))),1)[0],seen_=()=>{ E.n=0; dirty=1; };
  const q=async()=>{ for(let k;k=next();) await E.small(k).catch(e=>console.error('small',k.nm,e.message)); };
  const rest_=async()=>{ const bi=await E.getFrame('bay16l'); await live('bay16a',bi); if(E.live.bay16a) E.live.bay16a.e[1]=1; seen_();
    await live('hall_s',await atlas('hall_j')||ind); seen_(); if(E.ix['court:o']){ const e=E.ix['court:o'],a=await E.getFrame('court:o'); await E.getPic('court:t'); E.live.old={a,i:a,m:keyVP(e.m,e.f||P.court.f,e.w/e.h,e.s||0),e:[1/e.e,1,0,0],g:1/e.e}; seen_(); } };
  await Promise.all([q(),q(),q(),rest_()]); await grow; window.__all=1; if(dev) document.title='ready all'; E.n=0; dirty=1; }
// ---- the hand on the film
M.look=to=>{ const q=state(E,to,{...M,u:null}),w=q.want||[]; return q.set!=='wait'&&E.ready(w.slice(0,2))?true:w; };
let good=-1,hold=900,up_=0,want,dirty=1,last=0,ps=-1,vs=0,rest=0,pt=[.5,.5],turnV=0,drag=null,ema=8,q=1,lq=1,cs=0,idle=0,seen='',was=0,fast=16.7; const D=dom(E,M,()=>{ dirty=1; E.n=0; });
// the lamp never stands still under the hand: slowly while a line is read, quickly to the next building
const lampU=s=>{ const x=(s-T.L0)/T.lan*7-.7,i=Math.floor(x),f=x-i; return x<0?-.07+.62*x:x<5?i-.07+.24*f+.76*ss(.5,1,f):4.93+.24*(x-5); }; const inDay=s=>s>T.push-.15&&s<T.bend+.1, inLamp=s=>s>T.L0&&s<T.L1;
addEventListener('pointermove',e=>{ pt=[e.clientX/D.vw,(e.clientY-D.top)/D.vh]; if(drag){ const dx=e.clientX-drag.x,dy=e.clientY-drag.y; drag.x=e.clientX; drag.y=e.clientY; if(drag.lamp){ M.turn-=dx*.0052; turnV+=(-dx*.0052*60-turnV)*.4; } else{ const u=u_at(cs),i=Math.min(22,Math.max(0,Math.floor(u+(drag.last<0?-1e-4:1e-4)))),A=P.bay.c[i],B=P.bay.c[i+1],ex=Math.sign(B[0]-A[0]),ey=Math.sign(B[1]-A[1]),d=-(dx*ex-dy*ey); drag.last=d||drag.last; scrollBy(0,d/430*T.step*D.vh); } dirty=1; } },{passive:true});
cv.addEventListener('pointerdown',e=>{ if(e.pointerType==='touch') return; const s=cs; if(inLamp(s)||inDay(s)){ drag={x:e.clientX,y:e.clientY,lamp:inLamp(s),last:0}; if(drag.lamp){ M.held=1; turnV=0; } cv.setPointerCapture(e.pointerId); cv.classList.add('held'); } }); const drop=()=>{ drag=null; cv.classList.remove('held'); }; addEventListener('pointerup',drop); addEventListener('pointercancel',drop); addEventListener('blur',drop);
// arrows step from frame to frame, and from building to building at the lamp
const stops=()=>[...Array(24)].flatMap((_,i)=>i===16?[...Array(6)].map((_,k)=>T.L0+(k+.7+.3)/7*T.lan):[at_u(i)]); let glide=null;
// the other keys move the page with the same weight as the hand
const KEYS={ArrowDown:.055,ArrowUp:-.055,PageDown:.82,PageUp:-.82,' ':.82}; addEventListener('keydown',e=>{ if(e.target.closest&&e.target.closest('input')||e.metaKey||e.ctrlKey||e.altKey||!ready) return; if(e.key==='Home'||e.key==='End'){ e.preventDefault(); glide=null; D.go(e.key==='Home'?'top':'contact'); return; } let d=KEYS[e.key]; if(!d||e.key===' '&&e.target.closest&&e.target.closest('a')) return; if(e.key===' '&&e.shiftKey) d=-d; e.preventDefault(); const now=D.scr(),at=glide?glide.to:now,to=cl(at+d,Math.max(0,now-1.7),Math.min(T.end,now+1.7)); glide={p:now,to,soft:1}; });
addEventListener('keydown',e=>{ if(e.target.closest&&e.target.closest('input')) return; const k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!k||!(inDay(cs))) return; const L=stops(),s=glide?glide.to:cs,n=k>0?L.find(x=>x>s+.03):L.findLast(x=>x<s-.03); if(n==null) return; e.preventDefault(); glide={from:D.scr(),to:n,t:0}; });
addEventListener('wheel',()=>{ glide=null; },{passive:true}); addEventListener('touchstart',()=>{ glide=null; },{passive:true});
let ty=null; const setType=()=>{ const w=(M.full||'')+'|'+M.word; if(ty===w) return; ty=w; M.tsdf=typed(E,M.word||'',M.full); E.n=0; dirty=1; };
function tick(now){ requestAnimationFrame(tick); if(!ready||document.hidden) return; const real=now-last||16,dt=Math.min(.05,real/1000); last=now; const k=r=>1-Math.exp(-dt*r);
  if(glide&&glide.soft){ glide.p+=(glide.to-glide.p)*k(8.5); if(Math.abs(glide.to-glide.p)*D.vh<.5) glide.p=glide.to; scrollTo(0,glide.p*D.vh); if(glide.p===glide.to) glide=null; }
  else if(glide){ glide.t+=dt/.55; const t=cl(glide.t),z=t<.5?4*t*t*t:1-Math.pow(2-2*t,3)/2; scrollTo(0,mix(glide.from,glide.to,z)*D.vh); if(t>=1) glide=null; }
  // the lens has weight: it follows the page a little later, without steps
  const goal=M.force??D.scr(); if(M.snap||ps<0||Math.abs(goal-cs)>6&&!M.waits){ cs=goal; ps=goal; M.snap=0; } else{ cs+=(goal-cs)*k(M.force!=null?1e3:15); if(Math.abs(goal-cs)<2e-5) cs=goal; } let s=cs;
  const tx=cl((pt[0]-.5)*2,-1,1),tyy=cl((.5-pt[1])*2,-1,1); M.mx+=(tx-M.mx)*k(3.2); M.my+=(tyy-M.my)*k(3.2); M.sx+=(tx-M.sx)*k(2.2); M.sy+=(tyy-M.sy)*k(2.2);
  const ds=s-ps; vs+=((Math.abs(ds)/dt)-vs)*k(9); ps=s; M.time+=dt; M.stir+=(Math.min(1,vs*1.5)-M.stir)*k(3); idle=Math.abs(ds)>1e-5?0:idle+dt;
  // the film begins: the sun swings in and the letters of light come over the floor to their place
  if(E.shown!=null&&M.op<1){ M.op=Math.min(1,M.op+dt/4.4); M.open=still?0:1-ss(0,1,Math.pow(M.op,.72)); if(M.op===1) M.open=0; }
  // a camera carried by somebody: the faster it goes the more it breathes
  { const a=still?0:Math.min(1,vs*.9)*.0021,t=M.time; M.hx=a*(Math.sin(t*5.1)*.6+Math.sin(t*8.3+1.7)*.3+Math.sin(t*2.3+.4)*.7); M.hy=a*(Math.sin(t*6.7+2.1)*.6+Math.sin(t*3.1)*.7+Math.sin(t*11.3)*.22); }
  // between two frames the film does not stay: when the hand rests it slips onto the nearer one
  { const u=u_at(s),to=inDay(s)&&!inLamp(s)&&idle>.12&&!drag?Math.round(u)-u:0; M.uo+=(to-M.uo)*k(to?6:16); if(Math.abs(to-M.uo)<2e-4) M.uo=to; M.us=M.uo!==to; M.u=cl(u+M.uo,0,23); }
  // the lamp of ten o'clock: turns with the page, or by hand
  let spin=false; if(s>T.L0-1&&s<T.L1+1){ const off=P.lan[3]*Math.PI/180,go=lampU(s)*Math.PI/3-off; const old=M.turn; if(!drag){ if(M.held&&Math.abs(ds)>1e-4) M.held=0; if(M.held){ M.turn+=turnV*dt; turnV*=Math.exp(-dt*1.8); if(Math.abs(turnV)<.35){ const g=Math.round((M.turn+off)/(Math.PI/3))*Math.PI/3-off; M.turn+=(g-M.turn)*k(4); } } else M.turn+=(go-M.turn)*k(7); } spin=Math.abs(M.turn-old)>2e-4; M.lamp=30; M.lanM=rotz(-M.turn,L); } else M.held=0;
  // ten years: the hours run through every window, never faster than the eye likes
  { let to=s>T.back&&s<T.dusk?cl((s-T.back)/(T.years-T.back))*72:0; if(idle>.25) to=Math.round(to); let r=0; if(s>T.bend&&s<T.dusk){ const d=to-M.reel; r=Math.abs(d)>14?d-Math.sign(d)*14:Math.sign(d)*Math.min(Math.abs(d),dt*13); M.reel+=r; } else M.reel=0; if(r) spin=true; }
  if(s<T.hall&&!M.hold&&stroll(dt,s)) spin=true;
  M.days=D.days(s); { const x=(s-T.L0)/T.lan*7; M.intro=1-ss(.46,.64,x); M.names=ss(.66,.84,x); } D.type(dt,s); if(s>T.back-.4) setType();
  if(M.cut===2&&!M.waits&&(E.ready((want||[]).slice(0,3))||(M.cutt+=dt)>1.2)) M.cut=0; M.cutv+=((M.cut||0)>0?1-M.cutv:-M.cutv)*k(M.cut?22:9); if(M.cutv<.004&&!M.cut) M.cutv=0;
  const calm=Math.abs(ds)<2e-5&&Math.abs(tx-M.mx)<.004&&Math.abs(tyy-M.my)<.004&&(!drag||drag.lamp)&&!M.us&&M.open===0&&M.cutv===0||(M.force!=null&&!M.sim); if(E.work(M.cut?16:Math.min(40,Math.max(calm?5:2.2,real*.2)))){ dirty=1; if(E.n>0) E.n=0; } M.shut=calm?0:cl((1/60)/dt*.55,.15,1.1); let st=state(E,s,M); M.waits=st.set==='wait'; M.waitT=M.waits?(M.waitT||0)+dt:0; if(M.waitT>25) M.hurry=1; /* and never for ever */
  // what has not arrived yet is never shown as an empty screen: the film stays on its last frame until it can go on
  if(M.waits&&!M.cut){ dirty=1; if(good<0){ E.want(want=st.want||[]); D.frame(s,st); return; } const w=st.want||[]; cs=ps=s=good; st=state(E,s,M); st.want=[...w,...(st.want||[]).slice(0,3)]; } else if(!M.waits) good=s;
  st.still=calm; if(spin) st.wet=1;
  if(M.cutv>0){ const f=st.fade||[1,.985,.95,0],a=Math.max(f[3],M.cutv); st.fade=a===f[3]?f:[1,.985,.95,a]; }
  E.want(want=[...(M.ahead||[]),...(st.want||[])]); D.frame(s,st);
  const g=inDay(s)?(drag?'held':'grab'):''; if(g!==seen){ seen=g; cv.classList.toggle('grab',g==='grab'); }
  // at rest the film goes on at its own pace: air, water, nothing else
  if(calm&&!spin){ rest++; if(!dirty&&E.n>=32&&(!st.wet||rest%2)) return; } else rest=0; dirty=0;
  const dpr=Math.min(2,devicePixelRatio||1); { const d=now-was; was=now; if(d<60){ fast=Math.min(Math.max(6.9,Math.min(fast+.004,d)),17.2); if(!calm){ ema+=(d-ema)*.05; hold-=d; if(hold<0){ if(ema>fast*1.38&&q>.62){ q=q>.9?.84:q>.8?.72:.62; hold=1600; } else if(ema<fast*1.06&&q<1&&up_<2){ q=q<.7?.72:q<.8?.84:1; up_++; hold=5200; } } } } } const qq=dev&&!M.sim?1:q; lq=qq; const W=Math.round(D.vw*dpr),H=Math.round(D.vh*dpr),S=M.scale||1,cw=Math.round(W*S),ch=Math.round(H*S); if(cv.width!==cw||cv.height!==ch){ cv.width=cw; cv.height=ch; } const r=qq; E.size(cw*r,ch*r); st.time=M.time; E.render(st,[cw,ch]); if(E.shown==null) document.documentElement.classList.add('shown'); E.shown=s; }
window.__go=async(s,n=20,mx=0,my=0)=>{ M.force=s; pt=[(mx+1)/2,(1-my)/2]; M.mx=M.sx=mx; M.my=M.sy=my; if(!M.keepopen){ M.open=0; M.op=1; } ps=cs=s; M.snap=1; if(!inLamp(s)) M.held=0; if(inLamp(s)) M.turn=lampU(s)*Math.PI/3-P.lan[3]*Math.PI/180; if(s<T.hall&&!M.stay){ M.wy=-13.2+Math.round((walk(s)+13.2)/STEP)*STEP; M.wv=0; } for(let i=0;i<400;i++){ await new Promise(r=>requestAnimationFrame(r)); if(E.shown===s&&!E.up.length&&!E.busy&&!E.wait.length&&i>4) break; } E.n=0; for(let i=0;i<n;i++){ dirty=1; await new Promise(r=>requestAnimationFrame(r)); } return [E.n,lq]; };
// for checks: go along the page as a hand would, one step per frame
window.__ride=async(a,b,n)=>{ M.sim=1; for(let i=0;i<=n;i++){ M.force=a+(b-a)*i/n; await new Promise(r=>requestAnimationFrame(r)); } return E.shown; };
boot().catch(e=>{ console.error('boot',e.stack||e); document.title='fail'; }); requestAnimationFrame(tick);
})();
